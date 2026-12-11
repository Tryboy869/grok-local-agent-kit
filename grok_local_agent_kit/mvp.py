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
        m = re.search(r"([A-Za-z0-9_./\\-]+\.[A-Za-z0-9]+|[A-Za-z0-9_./\\-]+)", rest)
        if m:
            return m.group(1).strip(".,;")
    m = re.search(r"([A-Za-z0-9_./\\-]+\.(txt|py|md|json))", text)
    return m.group(1) if m else None


def route_intent(goal: str) -> List[Dict[str, Any]]:
    """
    Turn a natural-language goal into a list of tool steps.
    Each step: {"tool": str, "arguments": dict, "inject_from_previous": bool}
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

    # mkdir + copy
    if ("mkdir" in g or "create directory" in g or "create dir" in g) and ("copy" in g or "into it" in g):
        dest_dir = _extract_path(goal, ["directory ", "dir ", "folder "]) or "archive"
        src = _extract_path(goal, ["copy ", "of "]) or "source_note.txt"
        steps.append({"tool": "mkdir", "arguments": {"path": dest_dir}, "inject_from_previous": False})
        steps.append({"tool": "copy_file", "arguments": {"src": src, "dest": f"{dest_dir}/{Path(src).name}"}, "inject_from_previous": False})
        return steps

    # read -> extract
    if ("read" in g or "open" in g) and ("extract" in g or "save" in g or "write" in g):
        src = _extract_path(goal, ["read ", "open "]) or "agent_note.txt"
        dest = _extract_path(goal, ["to ", "into ", "as "]) or "extract_note.txt"
        steps.append({"tool": "read_file", "arguments": {"path": src}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": dest, "content": "{{PREVIOUS}}"}, "inject_from_previous": True})
        return steps

    # backup
    if "backup" in g:
        src = _extract_path(goal, ["backup "]) or "agent_note.txt"
        dest = _extract_path(goal, ["to "]) or "backup_note.txt"
        steps.append({"tool": "copy_file", "arguments": {"src": src, "dest": dest}, "inject_from_previous": False})
        steps.append({"tool": "file_stat", "arguments": {"path": dest}, "inject_from_previous": False})
        return steps

    # write then file_stat
    if "file stat" in g or "file stats" in g or "stats of" in g:
        path = _extract_path(goal, ["to ", "of ", "for "]) or "agent_note.txt"
        content = "Hello from offline MVP"
        if "saying" in g:
            m = re.search(r"saying\s+(.+?)(?:\s+to|\s+and|$)", goal, re.I)
            if m:
                content = m.group(1).strip()
        steps.append({"tool": "write_file", "arguments": {"path": path, "content": content}, "inject_from_previous": False})
        steps.append({"tool": "file_stat", "arguments": {"path": path}, "inject_from_previous": False})
        if "save" in g:
            stat_path = _extract_path(goal, ["to "]) or "stat_note.txt"
            steps.append({"tool": "write_file", "arguments": {"path": stat_path, "content": "{{PREVIOUS}}"}, "inject_from_previous": True})
        return steps

    # write then delete
    if "delete" in g and ("write" in g or "temporary" in g or "temp" in g):
        path = _extract_path(goal, ["to ", "note "]) or "temp_note.txt"
        steps.append({"tool": "write_file", "arguments": {"path": path, "content": "temporary"}, "inject_from_previous": False})
        steps.append({"tool": "delete_file", "arguments": {"path": path}, "inject_from_previous": False})
        return steps

    # write then append
    if "append" in g:
        path = _extract_path(goal, ["in ", "to "]) or "append_note.txt"
        steps.append({"tool": "write_file", "arguments": {"path": path, "content": "base note\n"}, "inject_from_previous": False})
        extra = "extra text"
        m = re.search(r"append\s+(.+)", goal, re.I)
        if m:
            extra = m.group(1).strip()
        steps.append({"tool": "append_file", "arguments": {"path": path, "content": extra + "\n"}, "inject_from_previous": False})
        return steps

    # write then copy
    if "copy" in g and ("write" in g or "create a note" in g or "save to" in g):
        src = _extract_path(goal, ["to "]) or "source_note.txt"
        dest = _extract_path(goal, ["copy it to ", "to "]) or "copied_note.txt"
        content = "Hello from offline MVP"
        if "saying" in g:
            m = re.search(r"saying\s+(.+?)(?:\s+and|\s+to|$)", goal, re.I)
            if m:
                content = m.group(1).strip()
        steps.append({"tool": "write_file", "arguments": {"path": src, "content": content}, "inject_from_previous": False})
        steps.append({"tool": "copy_file", "arguments": {"src": src, "dest": dest}, "inject_from_previous": False})
        return steps

    # mkdir then write inside
    if "mkdir" in g or "create directory" in g or "create dir" in g:
        d = _extract_path(goal, ["directory ", "dir ", "folder "]) or "notes"
        fpath = _extract_path(goal, ["to ", "save "]) or f"{d}/welcome.txt"
        if "/" not in fpath:
            fpath = f"{d}/{fpath}"
        steps.append({"tool": "mkdir", "arguments": {"path": d}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": fpath, "content": "welcome"}, "inject_from_previous": False})
        return steps

    # move
    if "move" in g or "rename" in g:
        src = _extract_path(goal, ["move "]) or "old_note.txt"
        dest = _extract_path(goal, ["to "]) or "moved_note.txt"
        steps.append({"tool": "move_file", "arguments": {"src": src, "dest": dest}, "inject_from_previous": False})
        return steps

    # shell -> file
    if "shell" in g or "run command" in g or "echo " in g:
        cmd_m = re.search(r"(?:command[:\s]+|run\s+)(.+?)(?:\s+and|\s+save|$)", goal, re.I)
        cmd = cmd_m.group(1).strip() if cmd_m else "echo Hello from shell agent"
        dest = _extract_path(goal, ["to ", "save "]) or "shell_note.txt"
        steps.append({"tool": "run_shell", "arguments": {"command": cmd}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": dest, "content": "{{PREVIOUS}}"}, "inject_from_previous": True})
        return steps

    # list_files -> file
    if "list files" in g or "list the files" in g:
        dest = _extract_path(goal, ["to ", "save "]) or "listing.txt"
        steps.append({"tool": "list_files", "arguments": {"path": "."}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": dest, "content": "{{PREVIOUS}}"}, "inject_from_previous": True})
        return steps

    # search_files -> file
    if "search files" in g or ("search for" in g and "file" in g):
        q_m = re.search(r"for\s+['\"]?([^'\"]+)", goal, re.I)
        query = q_m.group(1).strip() if q_m else "def"
        dest = _extract_path(goal, ["to ", "save "]) or "searchfiles_note.txt"
        steps.append({"tool": "search_files", "arguments": {"query": query}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": dest, "content": "{{PREVIOUS}}"}, "inject_from_previous": True})
        return steps

    # http_get -> file
    if "fetch" in g or "http" in g or "url" in g or "example.com" in g:
        url_m = re.search(r"(https?://[^\s]+)", goal)
        url = url_m.group(1) if url_m else "https://example.com"
        dest = _extract_path(goal, ["to ", "save "]) or "http_note.txt"
        steps.append({"tool": "http_get", "arguments": {"url": url}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": dest, "content": "{{PREVIOUS}}"}, "inject_from_previous": True})
        return steps

    # math -> file
    if any(k in g for k in ["math", "calculate", "compute"]) and ("save" in g or "file" in g or "write" in g):
        expr = re.search(r"([\d\.\s\+\-\*/\(\)]+)", goal)
        dest = _extract_path(goal, ["to ", "save "]) or "math_note.txt"
        steps.append({"tool": "calculator", "arguments": {"expression": (expr.group(1).strip() if expr else "2+2")}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": dest, "content": "{{PREVIOUS}}"}, "inject_from_previous": True})
        return steps

    # code / execute_python -> file
    if "code" in g or "python" in g or "execute" in g:
        code = "print(2 + 2)"
        if "print" in g:
            m = re.search(r"print\(.+\)", goal)
            if m:
                code = m.group(0)
        dest = _extract_path(goal, ["to ", "save "])
        steps.append({"tool": "execute_python", "arguments": {"code": code}, "inject_from_previous": False})
        if dest:
            steps.append({"tool": "write_file", "arguments": {"path": dest, "content": "{{PREVIOUS}}"}, "inject_from_previous": True})
        return steps

    # web search -> file
    if "search" in g and ("web" in g or "internet" in g or "online" in g):
        q = goal
        dest = _extract_path(goal, ["to ", "save "]) or "search_note.txt"
        steps.append({"tool": "web_search", "arguments": {"query": q}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": dest, "content": "{{PREVIOUS}}"}, "inject_from_previous": True})
        return steps

    # write python script then execute and optionally save output
    if any(k in g for k in ["python script", "write a script", "create a python", "write python"]):
        path = _extract_path(goal, ["to ", "as ", "named ", "called "]) or "agent_script.py"
        code = "print('Hello from local agent script v0.97')"
        if "print(" in g:
            # simple extraction
            start_idx = g.find("print(")
            if start_idx != -1:
                end_idx = g.find(")", start_idx)
                if end_idx != -1:
                    code = goal[start_idx:end_idx+1]
        elif "sum(" in g or "range(" in g:
            code = "print(sum(range(1, 11)))"
        steps.append({"tool": "write_file", "arguments": {"path": path, "content": code + "\n"}, "inject_from_previous": False})
        steps.append({"tool": "execute_python", "arguments": {"code": code}, "inject_from_previous": False})
        dest = _extract_path(goal, ["save output to ", "save result to ", "to "])
        if dest and dest != path:
            steps.append({"tool": "write_file", "arguments": {"path": dest, "content": "{{PREVIOUS}}"}, "inject_from_previous": True})
        return steps

    # project scaffold
    if any(k in g for k in ["scaffold", "project skeleton", "new project", "create a project", "init project", "scaffold project"]):
        name = _extract_path(goal, ["named ", "called ", "name ", "for "]) or "my_project"
        if not name or name in ["project", "skeleton", "a", "the"]:
            name = "my_project"
        steps.append({"tool": "mkdir", "arguments": {"path": name}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": f"{name}/README.md", "content": f"# {name}\n\nScaffolded by grok-local-agent-kit offline MVP (v0.96).\n"}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": f"{name}/main.py", "content": "def main():\n    print('Hello from scaffolded project')\n\nif __name__ == '__main__':\n    main()\n"}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": f"{name}/requirements.txt", "content": "# Add dependencies here\n"}, "inject_from_previous": False})
        steps.append({"tool": "list_files", "arguments": {"path": name}, "inject_from_previous": False})
        return steps

    # init python package
    if any(k in g for k in ["init python package", "create a package", "python package", "init package", "package named"]):
        name = _extract_path(goal, ["named ", "called ", "name ", "for "]) or "mypkg"
        if not name or name in ["package", "python", "a", "the"]:
            name = "mypkg"
        steps.append({"tool": "mkdir", "arguments": {"path": name}, "inject_from_previous": False})
        steps.append({"tool": "mkdir", "arguments": {"path": f"{name}/tests"}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": f"{name}/__init__.py", "content": f'"""{name} package."""\n__version__ = "0.1.0"\n' }, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": f"{name}/tests/test_sample.py", "content": "def test_placeholder():\n    assert True\n"}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": f"{name}/README.md", "content": f"# {name}\n\nPython package scaffolded by grok-local-agent-kit offline MVP (v0.96).\n"}, "inject_from_previous": False})
        steps.append({"tool": "list_files", "arguments": {"path": name}, "inject_from_previous": False})
        return steps

    # json config compound (v0.97)
    if any(k in g for k in ["json config", "create json", "json file", "pretty-print json", "config.json"]):
        path = _extract_path(goal, ["to ", "named ", "called ", "as "]) or "config.json"
        content = '{\n  "name": "local-agent",\n  "version": "0.97.0",\n  "offline": true,\n  "tools": ["file", "shell", "python"]\n}'
        steps.append({"tool": "write_file", "arguments": {"path": path, "content": content}, "inject_from_previous": False})
        steps.append({"tool": "read_file", "arguments": {"path": path}, "inject_from_previous": False})
        if "extract" in g or "key" in g:
            steps.append({"tool": "execute_python", "arguments": {"code": "import json; print(json.loads( + content + ).get('name', 'missing'))"}, "inject_from_previous": False})
        return steps

    # count lines compound
    if any(k in g for k in ["count lines", "line count", "wc ", "how many lines"]):
        path = _extract_path(goal, ["in ", "of ", "for "]) or "agent_note.txt"
        steps.append({"tool": "run_shell", "arguments": {"command": f"wc -l {path} || echo 0"}, "inject_from_previous": False})
        if "save" in g or "to " in g:
            dest = _extract_path(goal, ["to ", "into "]) or "linecount.txt"
            steps.append({"tool": "write_file", "arguments": {"path": dest, "content": "{{PREVIOUS}}"}, "inject_from_previous": True})
        return steps


    # markdown report compound (v0.98)
    if any(k in g for k in ["markdown report", "create report", "system report", "report.md", "generate report", "local report"]):
        path = _extract_path(goal, ["to ", "named ", "called ", "as "]) or "report.md"
        code = """import platform, datetime, os
info = f"System: {platform.platform()}\nPython: {platform.python_version()}\nCWD: {os.getcwd()}\nTime: {datetime.datetime.now().isoformat()}\n"
try:
    files = "\n".join(os.listdir("."))[:800]
except Exception:
    files = "(cannot list)"
print(f"# Local Agent Report (v0.99)\n\n{info}\n## Workspace files\n```\n{files}\n```\nGenerated offline by grok-local-agent-kit.")
"""
        steps.append({"tool": "execute_python", "arguments": {"code": code}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": path, "content": "{{PREVIOUS}}"}, "inject_from_previous": True})
        return steps

    # quick audit compound (v0.99)
    if any(k in g for k in ["quick audit", "workspace audit", "audit report", "status audit", "local audit"]):
        path = _extract_path(goal, ["to ", "named ", "called ", "as "]) or "audit.md"
        code = """import platform, datetime, os, subprocess
info = f"System: {platform.platform()}\nPython: {platform.python_version()}\nCWD: {os.getcwd()}\nTime: {datetime.datetime.now().isoformat()}\n"
try:
    files = "\n".join(sorted(os.listdir("."))[:40])
except Exception:
    files = "(cannot list)"
try:
    git = subprocess.getoutput("git status -sb 2>/dev/null || echo no-git")[:300]
except Exception:
    git = "no-git"
print(f"# Quick Audit (v0.99)\n\n{info}\n## Top files\n```\n{files}\n```\n## Git\n```\n{git}\n```\nGenerated offline by grok-local-agent-kit.")
"""
        steps.append({"tool": "execute_python", "arguments": {"code": code}, "inject_from_previous": False})
        steps.append({"tool": "write_file", "arguments": {"path": path, "content": "{{PREVIOUS}}"}, "inject_from_previous": True})
        return steps

    # plain write
    if "write" in g or "create a note" in g or "save to" in g:
        path = _extract_path(goal, ["to ", "as ", "in "]) or "note.txt"
        content = "Hello from offline MVP"
        if "saying" in g:
            m = re.search(r"saying\s+(.+?)(?:\s+to|\s+and|$)", goal, re.I)
            if m:
                content = m.group(1).strip()
        steps.append({"tool": "write_file", "arguments": {"path": path, "content": content}, "inject_from_previous": False})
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
    print("  Write a note saying hello to note.txt")
    print("  Write a python script named hello.py that prints sum(range(5))")
    print("  Create a project skeleton named demo_project")
    print("  Init python package named mypkg\n  Generate a local report to report.md\n  Create a quick audit report named audit.md")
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

