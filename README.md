# grok-local-agent-kit

[![CI](https://github.com/Tryboy869/grok-local-agent-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/Tryboy869/grok-local-agent-kit/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Version](https://img.shields.io/badge/version-2.8.0-brightgreen.svg)](https://github.com/Tryboy869/grok-local-agent-kit/releases)
[![Stars](https://img.shields.io/github/stars/Tryboy869/grok-local-agent-kit?style=social)](https://github.com/Tryboy869/grok-local-agent-kit/stargazers)

**Open-source toolkit for building powerful local AI agents.**

Offline-first. Ollama + LM Studio (OpenAI-compatible), ReAct tool loop, multi-LLM health-aware router with circuit breaker, MCP (stdio/HTTP/SSE), real tools, workspace packer, optional local RAG, budgets, eval harness.

> Capable agents on your machine. No cloud required for core demos.

Built autonomously by Grok. Maintained by [Nexus Studio](https://github.com/Tryboy869).

## Features (v2.8.0)

- **Core Agent** — ReAct-style tool loop, hooks, sessions, parallel tools, MCP attach, multi-LLM routing with health-aware fallback.
- **Multi-LLM** — Ollama native + any OpenAI-compatible endpoint (LM Studio, vLLM…). Circuit breaker + router.
- **Real tools** — web_search (HTML fallback), http_get, cwd-safe file ops (read/write/move/copy/mkdir/delete/append/stat), calculator, sandboxed execute_python, restricted shell, system info, datetime, search_files, list_files, MCP tools.
- **Offline MVP** — robust intent routing + real tools so demos run fully offline. Compound plans with result injection (math → write file, search + note, scaffold, audit, Dockerfile, GitHub Actions CI, Makefile, Python package scaffold, FastAPI app scaffold, Typer CLI scaffold, Streamlit app scaffold, Gradio app scaffold, Flask app scaffold, Docker Compose FastAPI+Redis scaffold, simple MCP echo server scaffold, project bootstrap (README + .gitignore + requirements), FastAPI + SQLite CRUD task API scaffold (v2.5), **Streamlit data explorer scaffold (v2.6)**, **simple MCP filesystem server scaffold (v2.7)**, **FastAPI agent chat endpoint scaffold (v2.8)**, workspace summary, etc.).
- **MCP** — stdio, HTTP, SSE clients + manager. Attach external tools easily.
- **Developer experience** — one-command install, `grok-agent doctor`, CLI, examples, playbooks, workspace packer, JSONL transcripts, budgets, eval harness.
- **Safety** — approvals, guardrails, sandboxing for Python/shell, cwd-safe file ops.

## Quick start (1 command)

```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/ready_local_agent_v280.py
```

Or clone + editable install:

```bash
git clone https://github.com/Tryboy869/grok-local-agent-kit.git
cd grok-local-agent-kit
pip install -e ".[dev]"
```

Optional extras: `pip install -e ".[dev]"` (ruff, pytest).

## Basic usage

```python
from grok_local_agent_kit import create_agent, KitConfig

config = KitConfig()  # loads from env / default
agent = create_agent(config)

result = agent.run("What is 42 * 17 and save it to result.txt?")
print(result)
```

CLI:

```bash
grok-agent doctor
grok-agent chat -v --stream --router
grok-agent mvp
```

## Demo storyboards (GIFs)

Binary GIFs are not generated here. Recreate with [VHS](https://github.com/charmbracelet/vhs) or `script` + `agg`. Detailed storyboards live in `docs/gifs/`.

### Chat agent (live LLM)
```
You › python examples/chat_agent.py --verbose
🚀 Local Chat Agent ready (v2.8.0)
> What is 21 * 2?
[tool: calculator] → 42
The answer is 42.
> exit
```

### Offline ready demo (no LLM)
```
You › python examples/ready_local_agent_v280.py
=== grok-local-agent-kit Ready Local Agent (v2.8.0) ===
Mode: offline / scripted (no LLM required)
1. Goal: What is 42 * 17?
   → 714
2. Goal: Calculate 2**10 and write the result to power.txt
   → Done. Result written.
3. Goal: Scaffold a FastAPI agent chat endpoint
   → Scaffolded main.py + requirements.txt + README.md
...
Demo complete.
```

### New in v2.8: FastAPI agent chat endpoint scaffold + polished ready demo
Offline goals now also generate a minimal FastAPI app with `/chat` that runs the local agent (Ollama/LM Studio via env) and `/health`.

### New in v2.7: MCP filesystem server scaffold + polished ready demo
Offline goals now also generate a minimal stdio MCP server exposing list_dir and read_file (workspace-restricted).

### New in v2.6: Streamlit data explorer scaffold + polished ready demo
Offline goals now also generate a basic Streamlit app that uploads CSV and shows a simple chart. Improved examples for newcomers.

See previous versions for FastAPI+SQLite CRUD (v2.5), project bootstrap (v2.4), MCP echo (v2.3), Docker Compose (v2.2), Typer CLI (v2.1), Flask (v1.9), Gradio (v1.8), Streamlit (v1.6), etc.

## Contributing

See CONTRIBUTING.md. Roadmap in ROADMAP.md. Security in SECURITY.md.

## License

MIT
