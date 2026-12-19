# grok-local-agent-kit

[![CI](https://github.com/Tryboy869/grok-local-agent-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/Tryboy869/grok-local-agent-kit/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Version](https://img.shields.io/badge/version-1.6.0-brightgreen.svg)](https://github.com/Tryboy869/grok-local-agent-kit/releases)
[![Stars](https://img.shields.io/github/stars/Tryboy869/grok-local-agent-kit?style=social)](https://github.com/Tryboy869/grok-local-agent-kit/stargazers)

**Open-source toolkit for building powerful local AI agents.**

Offline-first. Ollama + LM Studio (OpenAI-compatible), ReAct tool loop, multi-LLM health-aware router with circuit breaker, MCP (stdio/HTTP/SSE), real tools, workspace packer, optional local RAG, budgets, eval harness.

> Capable agents on your machine. No cloud required for core demos.

Built autonomously by Grok. Maintained by [Nexus Studio](https://github.com/Tryboy869).

## Features (v1.6.0)

- **Core Agent** — ReAct-style tool loop, hooks, sessions, parallel tools, MCP attach, multi-LLM routing with health-aware fallback.
- **Multi-LLM** — Ollama native + any OpenAI-compatible endpoint (LM Studio, vLLM…). Circuit breaker + router.
- **Real tools** — web_search (HTML fallback), http_get, cwd-safe file ops (read/write/move/copy/mkdir/delete/append/stat), calculator, sandboxed execute_python, restricted shell, system info, datetime, search_files, list_files, MCP tools.
- **Offline MVP** — robust intent routing + real tools so demos run fully offline. Compound plans with result injection (math → write file, search + note, scaffold, audit, Dockerfile, GitHub Actions CI, Makefile, Python package scaffold, FastAPI app scaffold, Typer CLI scaffold, **Streamlit app scaffold**, workspace summary, etc.).
- **MCP** — stdio, HTTP, SSE clients + manager. Attach external tools easily.
- **Developer experience** — one-command install, `grok-agent doctor`, CLI, examples, playbooks, workspace packer, JSONL transcripts, budgets, eval harness.
- **Safety** — approvals, guardrails, sandboxing for Python/shell, cwd-safe file ops.

## Quick start (1 command)

```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/mvp_chat_automation.py
python examples/ready_local_agent_v120.py
python examples/ready_local_agent_v120.py --repl
python examples/chat_agent.py
python examples/automation_agent.py
```

Requires a local LLM (Ollama or LM Studio) for full agent runs. Offline MVP works without one for many tasks.

## Installation

Python 3.10+.

```bash
# One-command (recommended)
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash

# Or editable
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
🚀 Local Chat Agent ready (v1.6.0)
> What is 21 * 2?
[tool: calculator] → 42
The answer is 42.
> exit
```

### Offline ready demo (no LLM)
```
You › python examples/ready_local_agent_v120.py
=== grok-local-agent-kit Ready Local Agent (v1.6.0) ===
Mode: offline / scripted (no LLM required)
1. Goal: Create a GitHub Actions CI workflow...
   → name: CI
on: [push, pull_request]
...
Demo workspace: .ready_demo_v120
```

### New in v1.6: Streamlit app scaffold
Offline goals like "Create a Streamlit app named mydash" or "Scaffold a dashboard" now generate a ready-to-run main.py (with Streamlit), requirements.txt, and README.md via compound plans.

### New in v1.5: Typer CLI scaffold
Offline goals like "Create a Typer CLI named mytool" or "Scaffold a CLI tool" now generate a ready-to-run main.py (with Typer), requirements.txt, and README.md via compound plans.

### New in v1.4: FastAPI scaffold
Offline goals like "Create a FastAPI app named myapi" or "Scaffold a REST API" now generate main.py + requirements.txt + README via compound plans.

### Previous: Makefile & package scaffold
Offline goals like "Create a Makefile" or "Scaffold a Python package named mypkg" generate real files.

## Architecture

- `grok_local_agent_kit/agent.py` — core ReAct loop
- `llm.py` + `router.py` — multi-LLM with fallback
- `mcp.py` + variants — MCP clients
- `tools.py` — built-in tools
- `mvp.py` — offline intent routing + compound plans
- CLI entry points in `cli.py` and extensions

See `docs/` for more and growth plans.

## Roadmap

See [ROADMAP.md](ROADMAP.md).

Highlights:
- Better vector memory / local RAG
- More MCP examples
- GUI / TUI improvements
- Plugin system expansion
- Performance & observability

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). PRs welcome. MIT license.

## License

MIT — see [LICENSE](LICENSE).

## Show HN / Community

Ready-to-post drafts live in `SHOW_HN.md` and `docs/HN_*` (including `docs/HN_UPDATE_v160.md`).

---

**Status**: Active development (v1.6.0). Stars help visibility. Built for developers who want real local agents without cloud lock-in.
