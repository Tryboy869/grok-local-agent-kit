# Status — grok-local-agent-kit

Current version: **2.0.0** (2026-12-25)

## What works today

- Offline-first MVP with robust intent routing and compound plans with result injection (math → write file, search + note, scaffolds for Flask / Gradio / Streamlit / FastAPI / Typer CLI / Python package / Makefile / Dockerfile / GitHub Actions CI, workspace summary, etc.).
- Multi-LLM router with health-aware fallback + circuit breaker (Ollama native + OpenAI-compatible / LM Studio / vLLM).
- MCP (stdio / HTTP / SSE) clients + manager.
- Real tools: web_search (HTML fallback), http_get, cwd-safe file ops (read/write/move/copy/mkdir/delete/append/stat), calculator, sandboxed execute_python, restricted shell, system info, datetime, search_files, list_files, MCP tools.
- CLI: `grok-agent doctor`, `grok-agent chat`, `grok-agent mvp`.
- Ready examples including ready_local_agent_v200.py, mvp_chat_automation.py, chat_agent.py, automation_agent.py.
- One-command install, tests, CI on GitHub Actions (Python 3.10–3.12).

## Quick verification

```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/ready_local_agent_v200.py
pytest -q
```

All offline demos succeed without network or local model. Live ReAct chat needs Ollama or LM Studio.

Stars (as of last check): 1. Goal: 10k in 3 months via real value.
