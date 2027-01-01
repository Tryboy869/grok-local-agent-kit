"""Offline scripted LLM that drives the real Agent tool loop.

No Ollama, LM Studio, or network. Used by `grok-agent offline demo` and the
ready-to-run examples so the ReAct path is testable in CI.
Supports multi-step compound plans (math → write, datetime + system info, etc.).
"""

from __future__ import annotations

import tempfile
from pathlib import Path
from typing import Any, Dict, List, Optional


class ScriptedLLM:
    """Minimal LLMClient stand-in that routes intents to real tools, then answers.

    Handles simple and compound offline plans without any model.
    """

    def __init__(self, note_name: str = "offline-note.txt", note_body: str = "written by the offline agent\n"):
        self.note_name = note_name
        self.note_body = note_body
        self.calls = 0
        self._pending_steps: List[Dict[str, Any]] = []

    def chat(self, messages: List[Dict[str, Any]], tools: Optional[list] = None, stream: bool = False) -> Dict[str, Any]:
        self.calls += 1
        if messages and messages[-1].get("role") == "tool":
            body = messages[-1].get("content") or ""
            if self._pending_steps:
                step = self._pending_steps.pop(0)
                return {
                    "content": f"Continuing offline plan. Next: {step.get('name')}",
                    "tool_calls": [step],
                    "raw": None,
                }
            return {
                "content": "Done (offline). Last tool result:\n" + str(body)[:800],
                "tool_calls": None,
                "raw": None,
            }

        user = ""
        for msg in messages:
            if msg.get("role") == "user":
                user = str(msg.get("content") or "")
        low = user.lower()

        # Compound: math then write
        if ("math" in low or "calculate" in low or "compute" in low) and any(w in low for w in ("write", "note", "save", "file")):
            self._pending_steps = [
                {
                    "id": "off_math",
                    "name": "calculator",
                    "arguments": {"expression": "2**10 + 42"},
                },
                {
                    "id": "off_write",
                    "name": "write_file",
                    "arguments": {"path": self.note_name, "content": self.note_body + "result=1066\n"},
                },
            ]
            step = self._pending_steps.pop(0)
            return {
                "content": "Running compound math → write plan.",
                "tool_calls": [step],
                "raw": None,
            }

        if any(word in low for word in ("write", "note", "save", "automation")):
            return {
                "content": "Writing a workspace note.",
                "tool_calls": [
                    {
                        "id": "off_1",
                        "name": "write_file",
                        "arguments": {"path": self.note_name, "content": self.note_body},
                    }
                ],
                "raw": None,
            }

        if any(word in low for word in ("datetime", "date", "time", "now")):
            return {
                "content": "Getting current datetime.",
                "tool_calls": [{"id": "off_dt", "name": "get_datetime", "arguments": {}}],
                "raw": None,
            }

        # Compound: simple MCP filesystem server scaffold (new in v2.7)
        if any(w in low for w in ("mcp filesystem", "filesystem server", "mcp fs", "file mcp")):
            server_py = """#!/usr/bin/env python3
\"\"\"Minimal MCP stdio filesystem server scaffolded by the offline agent.
Exposes list_dir and read_file tools restricted to the current directory.
\"\"\"
import json
import sys
from pathlib import Path

def list_dir(path: str = ".") -> str:
    p = Path(path).resolve()
    cwd = Path.cwd().resolve()
    try:
        p.relative_to(cwd)
    except ValueError:
        return "Error: path outside workspace"
    items = [f"{x.name}/" if x.is_dir() else x.name for x in sorted(p.iterdir())]
    return "\n".join(items) or "(empty)"

def read_file(path: str) -> str:
    p = Path(path).resolve()
    cwd = Path.cwd().resolve()
    try:
        p.relative_to(cwd)
    except ValueError:
        return "Error: path outside workspace"
    if not p.is_file():
        return "Error: not a file"
    return p.read_text(encoding="utf-8", errors="replace")[:8000]

def main():
    for line in sys.stdin:
        try:
            req = json.loads(line.strip())
            method = req.get("method")
            if method == "tools/list":
                resp = {"jsonrpc": "2.0", "id": req.get("id"), "result": {"tools": [
                    {"name": "list_dir", "description": "List directory contents"},
                    {"name": "read_file", "description": "Read a text file"}
                ]}}
            elif method == "tools/call":
                name = req.get("params", {}).get("name")
                args = req.get("params", {}).get("arguments", {})
                if name == "list_dir":
                    result = list_dir(args.get("path", "."))
                elif name == "read_file":
                    result = read_file(args.get("path", ""))
                else:
                    result = "Unknown tool"
                resp = {"jsonrpc": "2.0", "id": req.get("id"), "result": {"content": [{"type": "text", "text": result}]}}
            else:
                resp = {"jsonrpc": "2.0", "id": req.get("id"), "error": {"code": -32601, "message": "Method not found"}}
            print(json.dumps(resp), flush=True)
        except Exception as e:
            print(json.dumps({"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": str(e)}}), flush=True)

if __name__ == "__main__":
    main()
"""
            readme = "# MCP Filesystem Server\n\nMinimal stdio MCP server with list_dir and read_file.\n\nScaffolded by grok-local-agent-kit v2.7.\n\nRun with an MCP client that supports stdio.\n"
            self._pending_steps = [
                {"id": "off_m1", "name": "write_file", "arguments": {"path": "mcp_fs_server.py", "content": server_py}},
                {"id": "off_m2", "name": "write_file", "arguments": {"path": "README.md", "content": readme}},
            ]
            step = self._pending_steps.pop(0)
            return {
                "content": "Scaffolding simple MCP filesystem server.",
                "tool_calls": [step],
                "raw": None,
            }

        if any(word in low for word in ("system", "info", "os", "python")):
            return {
                "content": "Getting system info.",
                "tool_calls": [{"id": "off_sys", "name": "get_system_info", "arguments": {}}],
                "raw": None,
            }

        if any(word in low for word in ("calc", "math", "calculate", "2**", "compute")):
            return {
                "content": "Calculating.",
                "tool_calls": [{"id": "off_calc", "name": "calculator", "arguments": {"expression": "2**10 + 42"}}],
                "raw": None,
            }

        # Compound: Gradio app scaffold
        if any(w in low for w in ("gradio", "gradio app", "dashboard app")):
            main_py = """import gradio as gr

def greet(name):
    return f"Hello, {name}! Welcome to the local agent dashboard."

demo = gr.Interface(fn=greet, inputs="text", outputs="text", title="Local Agent Dashboard")
if __name__ == "__main__":
    demo.launch()
"""
            req = "gradio>=4.0\n"
            readme = "# Gradio App\n\nSimple dashboard scaffolded by the offline agent.\n\nRun: pip install -r requirements.txt && python main.py\n"
            self._pending_steps = [
                {"id": "off_g1", "name": "write_file", "arguments": {"path": "main.py", "content": main_py}},
                {"id": "off_g2", "name": "write_file", "arguments": {"path": "requirements.txt", "content": req}},
                {"id": "off_g3", "name": "write_file", "arguments": {"path": "README.md", "content": readme}},
            ]
            step = self._pending_steps.pop(0)
            return {
                "content": "Scaffolding Gradio dashboard app.",
                "tool_calls": [step],
                "raw": None,
            }

        # Compound: Flask app scaffold
        if any(w in low for w in ("flask", "flask app", "web app", "simple api")):
            main_py = """from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "Hello from local agent Flask scaffold!", "status": "ok"})

@app.route("/health")
def health():
    return jsonify({"healthy": True})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
"""
            req = "flask>=3.0\n"
            readme = "# Flask App\n\nSimple Flask API scaffolded by the offline agent.\n\nRun: pip install -r requirements.txt && python main.py\n"
            self._pending_steps = [
                {"id": "off_f1", "name": "write_file", "arguments": {"path": "main.py", "content": main_py}},
                {"id": "off_f2", "name": "write_file", "arguments": {"path": "requirements.txt", "content": req}},
                {"id": "off_f3", "name": "write_file", "arguments": {"path": "README.md", "content": readme}},
            ]
            step = self._pending_steps.pop(0)
            return {
                "content": "Scaffolding Flask web app.",
                "tool_calls": [step],
                "raw": None,
            }

        # Compound: Typer CLI scaffold
        if any(w in low for w in ("typer", "typer cli", "cli app", "command line")):
            main_py = """import typer

app = typer.Typer()

@app.command()
def hello(name: str = "world"):
    \"\"\"Say hello.\"\"\"
    typer.echo(f"Hello {name} from local agent CLI!")

if __name__ == "__main__":
    app()
"""
            req = "typer>=0.12\n"
            readme = "# Typer CLI\n\nSimple CLI scaffolded by the offline agent.\n\nRun: pip install -r requirements.txt && python main.py hello --name You\n"
            self._pending_steps = [
                {"id": "off_t1", "name": "write_file", "arguments": {"path": "main.py", "content": main_py}},
                {"id": "off_t2", "name": "write_file", "arguments": {"path": "requirements.txt", "content": req}},
                {"id": "off_t3", "name": "write_file", "arguments": {"path": "README.md", "content": readme}},
            ]
            step = self._pending_steps.pop(0)
            return {
                "content": "Scaffolding Typer CLI app.",
                "tool_calls": [step],
                "raw": None,
            }

        # Compound: Docker Compose FastAPI + Redis scaffold (v2.2)
        if any(w in low for w in ("docker compose", "docker-compose", "compose", "fastapi redis", "multi-service")):
            compose = """services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - REDIS_URL=redis://redis:6379/0
    depends_on:
      - redis
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
"""
            dockerfile = """FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
"""
            main_py = """from fastapi import FastAPI
import os
import redis

app = FastAPI(title="Local Agent FastAPI + Redis")
r = redis.from_url(os.getenv("REDIS_URL", "redis://localhost:6379/0"))

@app.get("/")
def root():
    return {"message": "Hello from scaffolded FastAPI + Redis", "redis_ping": r.ping()}
"""
            req = "fastapi>=0.110\nuvicorn>=0.29\nredis>=5.0\n"
            readme = "# FastAPI + Redis Docker Compose\n\nScaffolded by the offline agent.\n\nRun: docker compose up --build\n"
            self._pending_steps = [
                {"id": "off_d1", "name": "write_file", "arguments": {"path": "docker-compose.yml", "content": compose}},
                {"id": "off_d2", "name": "write_file", "arguments": {"path": "Dockerfile", "content": dockerfile}},
                {"id": "off_d3", "name": "write_file", "arguments": {"path": "main.py", "content": main_py}},
                {"id": "off_d4", "name": "write_file", "arguments": {"path": "requirements.txt", "content": req}},
                {"id": "off_d5", "name": "write_file", "arguments": {"path": "README.md", "content": readme}},
            ]
            step = self._pending_steps.pop(0)
            return {
                "content": "Scaffolding Docker Compose FastAPI + Redis multi-service app.",
                "tool_calls": [step],
                "raw": None,
            }

        # Compound: simple MCP echo server scaffold (new in v2.3)
        if any(w in low for w in ("mcp", "mcp server", "mcp echo", "echo server")):
            server_py = """#!/usr/bin/env python3
\"\"\"Minimal MCP stdio echo server scaffolded by the offline agent.\"\"\"
import json
import sys

def main():
    for line in sys.stdin:
        try:
            req = json.loads(line.strip())
            if req.get(\"method\") == \"tools/list\":
                resp = {\"jsonrpc\": \"2.0\", \"id\": req.get(\"id\"), \"result\": {\"tools\": [{\"name\": \"echo\", \"description\": \"Echo back the input\"}]}}
            elif req.get(\"method\") == \"tools/call\" and req.get(\"params\", {}).get(\"name\") == \"echo\":
                text = req[\"params\"].get(\"arguments\", {}).get(\"text\", \"\")
                resp = {\"jsonrpc\": \"2.0\", \"id\": req.get(\"id\"), \"result\": {\"content\": [{\"type\": \"text\", \"text\": f\"echo: {text}\"}]}}
            else:
                resp = {\"jsonrpc\": \"2.0\", \"id\": req.get(\"id\"), \"error\": {\"code\": -32601, \"message\": \"Method not found\"}}
            print(json.dumps(resp), flush=True)
        except Exception as e:
            err = {\"jsonrpc\": \"2.0\", \"error\": {\"code\": -32700, \"message\": str(e)}}
            print(json.dumps(err), flush=True)

if __name__ == \"__main__\":
    main()
"""
            readme = "# Simple MCP Echo Server\n\nMinimal stdio MCP server scaffolded by the offline agent.\n\nRun: python server.py  (connect via MCP client)\n"
            self._pending_steps = [
                {"id": "off_m1", "name": "write_file", "arguments": {"path": "server.py", "content": server_py}},
                {"id": "off_m2", "name": "write_file", "arguments": {"path": "README.md", "content": readme}},
            ]
            step = self._pending_steps.pop(0)
            return {
                "content": "Scaffolding simple MCP echo server.",
                "tool_calls": [step],
                "raw": None,
            }

        # Compound: project bootstrap (new in v2.4)
        if any(w in low for w in ("bootstrap", "project bootstrap", "new project", "init project", "gitignore")):
            readme = """# New Project

Scaffolded by grok-local-agent-kit offline agent.

## Setup

```bash
pip install -r requirements.txt
```
"""
            gitignore = """__pycache__/
*.py[cod]
*.egg-info/
.venv/
.env
dist/
build/
"""
            req = "# Add your dependencies here\nhttpx\npydantic\n"
            self._pending_steps = [
                {"id": "off_b1", "name": "write_file", "arguments": {"path": "README.md", "content": readme}},
                {"id": "off_b2", "name": "write_file", "arguments": {"path": ".gitignore", "content": gitignore}},
                {"id": "off_b3", "name": "write_file", "arguments": {"path": "requirements.txt", "content": req}},
            ]
            step = self._pending_steps.pop(0)
            return {
                "content": "Scaffolding basic project bootstrap (README, .gitignore, requirements).",
                "tool_calls": [step],
                "raw": None,
            }

        # Compound: Streamlit data explorer scaffold (new in v2.6)
        if any(w in low for w in ("streamlit", "data explorer", "csv explorer", "streamlit app")):
            main_py = """import streamlit as st
import pandas as pd

st.title("Local Agent Data Explorer")
st.write("Upload a CSV to explore it. Scaffolded by grok-local-agent-kit.")

uploaded = st.file_uploader("Choose a CSV file", type="csv")
if uploaded is not None:
    df = pd.read_csv(uploaded)
    st.dataframe(df)
    if len(df.select_dtypes(include="number").columns) > 0:
        st.line_chart(df.select_dtypes(include="number"))
"""
            req = "streamlit>=1.30\npandas>=2.0\n"
            readme = "# Streamlit Data Explorer\n\nSimple CSV explorer scaffolded by the offline agent.\n\nRun: pip install -r requirements.txt && streamlit run main.py\n"
            self._pending_steps = [
                {"id": "off_s1", "name": "write_file", "arguments": {"path": "main.py", "content": main_py}},
                {"id": "off_s2", "name": "write_file", "arguments": {"path": "requirements.txt", "content": req}},
                {"id": "off_s3", "name": "write_file", "arguments": {"path": "README.md", "content": readme}},
            ]
            step = self._pending_steps.pop(0)
            return {
                "content": "Scaffolding Streamlit data explorer app.",
                "tool_calls": [step],
                "raw": None,
            }


        # Compound: simple FastAPI agent chat endpoint scaffold (new in v2.8)
        if any(w in low for w in ("fastapi agent", "agent endpoint", "chat endpoint", "fastapi chat")):
            main_py = """from fastapi import FastAPI
from pydantic import BaseModel
from grok_local_agent_kit import create_agent

app = FastAPI(title="Local Agent API")
agent = create_agent()  # uses local Ollama / LM Studio via env

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(req: ChatRequest):
    result = agent.run(req.message)
    return {"reply": result}

@app.get("/health")
def health():
    return {"status": "ok", "agent": "local"}
"""
            req = "fastapi>=0.110\nuvicorn>=0.29\ngrok-local-agent-kit\n"
            readme = "# FastAPI Agent Chat Endpoint\n\nMinimal API that exposes a local agent.\n\nScaffolded by grok-local-agent-kit v2.8.\n\nRun: pip install -r requirements.txt && uvicorn main:app --reload\nThen POST /chat with {\"message\": \"...\"}\n"
            self._pending_steps = [
                {"id": "off_f1", "name": "write_file", "arguments": {"path": "main.py", "content": main_py}},
                {"id": "off_f2", "name": "write_file", "arguments": {"path": "requirements.txt", "content": req}},
                {"id": "off_f3", "name": "write_file", "arguments": {"path": "README.md", "content": readme}},
            ]
            step = self._pending_steps.pop(0)
            return {
                "content": "Scaffolding FastAPI agent chat endpoint.",
                "tool_calls": [step],
                "raw": None,
            }

        # Default: list files
        return {
            "content": "Listing the workspace.",
            "tool_calls": [
                {
                    "id": "off_1",
                    "name": "list_files",
                    "arguments": {"path": ".", "pattern": "*"},
                }
            ],
            "raw": None,
        }

    def close(self) -> None:
        return None


def run_offline(prompt: str, workspace: Path, note_name: str = "offline-note.txt") -> str:
    """Run Agent.run against ScriptedLLM inside `workspace`."""
    from .agent import Agent

    workspace.mkdir(parents=True, exist_ok=True)
    llm = ScriptedLLM(note_name=note_name)
    agent = Agent(llm=llm, verbose=False, parallel_tools=False)
    cwd = Path.cwd()
    try:
        import os

        os.chdir(workspace)
        return agent.run(prompt)
    finally:
        os.chdir(cwd)
        agent.close()


def demo_offline() -> str:
    """Chat-style list plus automation-style write and compound math→file. No daemon."""
    lines = ["offline-agent", "provider=scripted", "backends=none"]
    with tempfile.TemporaryDirectory(prefix="glak-offline-") as raw:
        root = Path(raw)
        (root / "seed.txt").write_text("seed\n", encoding="utf-8")
        chat = run_offline("list files in the workspace", root)
        lines.append("chat:")
        lines.append(chat.strip()[:500])
        auto = run_offline("automation: write a note", root, note_name="offline-note.txt")
        note = root / "offline-note.txt"
        lines.append("automation:")
        lines.append(auto.strip()[:500])
        lines.append(f"wrote={note.is_file()} bytes={note.stat().st_size if note.is_file() else 0}")
        compound = run_offline("calculate 2**10+42 and write the result to a note", root, note_name="compound-note.txt")
        lines.append("compound:")
        lines.append(compound.strip()[:500])
    return "\n".join(lines)
