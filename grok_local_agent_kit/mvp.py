"""Offline-first MVP core: intent routing + multi-step plans with result injection.

No LLM required. Powers the ready_local_agent_* demos and interactive REPL.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional

from .tools import TOOL_FUNCS, execute_tool


def probe_providers() -> Dict[str, Any]:
    """Lightweight probe of local LLM providers (non-blocking)."""
    info: Dict[str, Any] = {"ollama": "not checked", "lmstudio": "not checked"}
    try:
        import httpx
        try:
            r = httpx.get("http://localhost:11434/api/tags", timeout=1.5)
            info["ollama"] = "ok" if r.status_code == 200 else f"HTTP {r.status_code}"
        except Exception:
            info["ollama"] = "unreachable"
        try:
            r = httpx.get("http://localhost:1234/v1/models", timeout=1.5)
            info["lmstudio"] = "ok" if r.status_code == 200 else f"HTTP {r.status_code}"
        except Exception:
            info["lmstudio"] = "unreachable"
    except Exception:
        pass
    return info


def _extract_path(text: str, keywords: List[str]) -> Optional[str]:
    """Best-effort filename / path extraction after a keyword."""
    low = text.lower()
    for kw in keywords:
        idx = low.find(kw)
        if idx == -1:
            continue
        rest = text[idx + len(kw) :].strip(" :\"'")
        m = re.search(r"([A-Za-z0-9_./\\-]+\\.[A-Za-z0-9]+|[A-Za-z0-9_./\\-]+)", rest)
        if m:
            return m.group(1).strip(".,;")
    m = re.search(r"([A-Za-z0-9_./\\-]+\\.(txt|py|md|json|yml|yaml))", text)
    return m.group(1) if m else None


def route_intent(goal: str) -> List[Dict[str, Any]]:
    """
    Turn a natural-language goal into a list of tool steps.
    Each step: {\"tool\": str, \"arguments\": dict, \"inject_from_previous\": bool}
    """
    g = goal.lower().strip()
    steps: List[Dict[str, Any]] = []

    # simple intents
    if any(k in g for k in ["current directory", "pwd", "where am i", "cwd"]):
        steps.append({"tool": "run_shell", "arguments": {"command": "pwd"}, "inject_from_previous": False})
        return steps

    if any(k in g for k in ["list tools", "available tools", "what tools"]):
        steps.append({"tool": "list_tools", "arguments": {}, "inject_from_previous": False})
        return steps

    if "datetime" in g or "what time" in g or "date and time" in g:
        steps.append({"tool": "get_datetime", "arguments": {}, "inject_from_previous": False})
        return steps

    if "system info" in g or "system information" in g or "os info" in g:
        steps.append({"tool": "get_system_info", "arguments": {}, "inject_from_previous": False})
        return steps

    if "calculator" in g or re.search(r"\d+\s*[\+\-\*/]\s*\d+", g):
        expr = re.search(r"([\d\.\s\+\-\*/\(\)]+)", goal)
        steps.append({
            "tool": "calculator",
            "arguments": {"expression": (expr.group(1).strip() if expr else "2+2")},
            "inject_from_previous": False,
        })
        return steps

    # todo list
    if "todo list" in g or "todo.txt" in g or "create a todo" in g:
        path = _extract_path(goal, ["in ", "to ", "as "]) or "todo.txt"
        tasks_m = re.search(r"(?:tasks?|items?)[:\s]+(.+)", goal, re.I)
        tasks = tasks_m.group(1).strip() if tasks_m else "review code\nwrite tests\nupdate docs"
        if "," in tasks:
            tasks = "\n".join(t.strip() for t in tasks.split(","))
        steps.append({"tool": "write_file", "arguments": {"path": path, "content": "# TODO\n"}, "inject_from_previous": False})
        steps.append({"tool": "append_file", "arguments": {"path": path, "content": tasks + "\n"}, "inject_from_previous": False})
        steps.append({"tool": "read_file", "arguments": {"path": path}, "inject_from_previous": False})
        return steps

    # Dockerfile compound
    if any(k in g for k in ["dockerfile", "dockerize", "create docker", "docker file"]):
        path = _extract_path(goal, ["to ", "named ", "called ", "as "]) or "Dockerfile"
        dockerfile = """FROM python:3.11-slim

WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir -e .
CMD ["grok-agent", "chat"]
"""
        steps.append({"tool": "write_file", "arguments": {"path": path, "content": dockerfile}, "inject_from_previous": False})
        steps.append({"tool": "file_stat", "arguments": {"path": path}, "inject_from_previous": False})
        return steps

    # GitHub Actions CI compound (v1.2)
    if any(k in g for k in ["github actions", "ci workflow", "ci.yml", "create ci", "add ci"]):
        path = _extract_path(goal, ["to ", "named ", "called ", "as "]) or ".github/workflows/ci.yml"
        ci = """name: CI

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - run: pip install -e ".[dev]"
      - run: pytest -q
"""
        steps.append({"tool": "mkdir", "arguments": {"path": str(Path(path).parent)}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": path, "content": ci}, "inject_from_previous": False})
        steps.append({"tool": "read_file", "arguments": {"path": path}, "inject_from_previous": False})
        return steps

    # Makefile compound (v1.3)
    if any(k in g for k in ["makefile", "create makefile", "make file", "create make"]):
        path = _extract_path(goal, ["to ", "named ", "called ", "as "]) or "Makefile"
        makefile = """.PHONY: install test clean

install:
\tpip install -e ".[dev]"

test:
\tpytest -q

clean:
\trm -rf *.egg-info build dist .pytest_cache
"""
        steps.append({"tool": "write_file", "arguments": {"path": path, "content": makefile}, "inject_from_previous": False})
        steps.append({"tool": "read_file", "arguments": {"path": path}, "inject_from_previous": False})
        return steps

    # Python package scaffold compound (v1.3)
    if any(k in g for k in ["scaffold package", "create package", "scaffold python", "package scaffold"]):
        name = "mypkg"
        m = re.search(r"(?:named|called|as)\s+([A-Za-z0-9_]+)", goal, re.I)
        if m:
            name = m.group(1)
        pyproject = f"""[build-system]
requires = ["setuptools>=61"]
build-backend = "setuptools.build_meta"

[project]
name = "{name}"
version = "0.1.0"
description = "Scaffolded by grok-local-agent-kit"
requires-python = ">=3.10"
"""
        steps.append({"tool": "mkdir", "arguments": {"path": name}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": f"{name}/__init__.py", "content": f'"""{name} package."""\n__version__ = "0.1.0"\n'}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": "pyproject.toml", "content": pyproject}, "inject_from_previous": False})
        steps.append({"tool": "list_files", "arguments": {"path": "."}, "inject_from_previous": False})
        return steps


    # FastAPI scaffold compound (v1.4)
    if any(k in g for k in ["fastapi", "create api", "scaffold api", "rest api", "create fastapi", "flask api"]):
        name = "app"
        m = re.search(r"(?:named|called|as)\s+([A-Za-z0-9_]+)", goal, re.I)
        if m:
            name = m.group(1)
        main_py = """from fastapi import FastAPI

app = FastAPI(title=\"{name}\")

@app.get(\"/\")
def read_root():
    return {{\"message\": \"Hello from {name}\", \"status\": \"ok\"}}

@app.get(\"/health\")
def health():
    return {{\"status\": \"healthy\"}}
""".format(name=name)
        reqs = "fastapi>=0.100\nuvicorn[standard]>=0.20\n"
        readme = f"""# {name}

Simple FastAPI app scaffolded by grok-local-agent-kit.

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```
"""
        steps.append({"tool": "write_file", "arguments": {"path": "main.py", "content": main_py}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": "requirements.txt", "content": reqs}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": "README.md", "content": readme}, "inject_from_previous": False})
        steps.append({"tool": "list_files", "arguments": {"path": "."}, "inject_from_previous": False})
        return steps

    # workspace summary compound
    if any(k in g for k in ["workspace summary", "project summary", "summarize workspace", "summary.md", "create summary"]):
        path = _extract_path(goal, ["to ", "named ", "called ", "as "]) or "summary.md"
        code = """import platform, os, datetime
print("# Workspace Summary\\n")
print(f"Generated: {datetime.datetime.now().isoformat()}")
print(f"Platform: {platform.platform()}")
print(f"Python: {platform.python_version()}")
print(f"CWD: {os.getcwd()}")
print("\\n## Top files")
for root, dirs, files in os.walk("."):
    for f in files[:15]:
        print(f"- {os.path.join(root, f)}")
    break
"""
        steps.append({"tool": "execute_python", "arguments": {"code": code}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": path, "content": "{{PREVIOUS}}"}, "inject_from_previous": True})
        return steps

    # Typer CLI scaffold compound (v1.5)
    if any(k in g for k in ["typer", "cli tool", "scaffold cli", "create cli", "command line tool"]):
        name = "mycli"
        m = re.search(r"(?:named|called|as)\s+([A-Za-z0-9_]+)", goal, re.I)
        if m:
            name = m.group(1)
        cli_py = '''import typer

app = typer.Typer(help="Simple CLI scaffolded by grok-local-agent-kit")

@app.command()
def hello(name: str = "world"):
    """Say hello."""
    print(f"Hello {name}!")

@app.command()
def version():
    """Show version."""
    print("0.1.0")

if __name__ == "__main__":
    app()
'''
        reqs = "typer>=0.9\n"
        readme = f"""# {name}

Simple Typer CLI scaffolded by grok-local-agent-kit.

```bash
pip install -r requirements.txt
python main.py hello --name You
python main.py version
```
"""
        steps.append({"tool": "write_file", "arguments": {"path": "main.py", "content": cli_py}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": "requirements.txt", "content": reqs}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": "README.md", "content": readme}, "inject_from_previous": False})
        steps.append({"tool": "list_files", "arguments": {"path": "."}, "inject_from_previous": False})
        return steps

    # Streamlit app scaffold compound (v1.6)
    if any(k in g for k in ["streamlit", "create streamlit", "scaffold streamlit", "streamlit app", "dashboard"]):
        name = "app"
        m = re.search(r"(?:named|called|as)\s+([A-Za-z0-9_]+)", goal, re.I)
        if m:
            name = m.group(1)
        streamlit_py = f'''import streamlit as st

st.set_page_config(page_title="{name}", page_icon="\U0001f680")

st.title("{name}")
st.write("Simple Streamlit app scaffolded by grok-local-agent-kit.")

name_input = st.text_input("Your name", "world")
if st.button("Greet"):
    st.success(f"Hello {{name_input}}!")

st.metric("Status", "Ready")
'''
        reqs = "streamlit>=1.28\n"
        readme = f"""# {name}

Simple Streamlit app scaffolded by grok-local-agent-kit.

```bash
pip install -r requirements.txt
streamlit run main.py
```
"""
        steps.append({"tool": "write_file", "arguments": {"path": "main.py", "content": streamlit_py}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": "requirements.txt", "content": reqs}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": "README.md", "content": readme}, "inject_from_previous": False})
        steps.append({"tool": "list_files", "arguments": {"path": "."}, "inject_from_previous": False})
        return steps

    # fallback
    steps.append({"tool": "list_tools", "arguments": {}, "inject_from_previous": False})
    return steps


def run_mvp(goal: str, workspace: Optional[Path] = None) -> Dict[str, Any]:
    """Execute a routed plan with previous-result injection. Returns {answer, steps, results}."""
    if workspace is not None:
        import os
        old = os.getcwd()
        try:
            os.chdir(workspace)
            return _run(goal)
        finally:
            os.chdir(old)
    return _run(goal)


def _run(goal: str) -> Dict[str, Any]:
    plan = route_intent(goal)
    results: List[str] = []
    previous = ""
    for step in plan:
        args = dict(step["arguments"])
        if step.get("inject_from_previous") and previous:
            for k, v in args.items():
                if isinstance(v, str) and "{{PREVIOUS}}" in v:
                    args[k] = v.replace("{{PREVIOUS}}", previous)
        out = execute_tool(step["tool"], args, TOOL_FUNCS)
        results.append(out)
        previous = out
    answer = results[-1] if results else "No steps executed."
    return {
        "answer": answer,
        "steps": plan,
        "results": results,
        "goal": goal,
    }


def run_interactive_mvp() -> None:
    """Simple offline REPL."""
    print("=== Offline MVP REPL (no LLM required) ===")
    print("Type a goal (or 'quit' to exit). Examples:")
    print("  What is the current directory")
    print("  Create a todo list in todo.txt with tasks: a, b, c")
    print("  Create a Dockerfile")
    print("  Create a GitHub Actions CI workflow")
    print("  Create a Makefile")
    print("  Scaffold a Python package named mypkg")
    print("  Create a FastAPI app named myapi")
    print("  Create a Typer CLI named mytool")
    print("  Create a Streamlit app named mydash")
    print("  Create a workspace summary named summary.md")
    print()
    while True:
        try:
            goal = input("goal> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye.")
            return
        if not goal or goal.lower() in {"quit", "exit", "q"}:
            print("Bye.")
            return
        res = run_mvp(goal)
        print(res["answer"])
        print()
