# HN / Indie Hackers Update — grok-local-agent-kit v2.5.0

**Title:** Show HN: grok-local-agent-kit v2.5 – local AI agents that run fully offline (Ollama/LM Studio, real tools, MCP, scaffolds, no cloud)

**Body:**

I built an offline-first Python toolkit for local AI agents.

It talks to Ollama or LM Studio (OpenAI-compatible), runs a ReAct tool loop with multi-LLM health-aware routing + circuit breaker, and ships with real tools + MCP support out of the box. Most demos run completely offline (no model required for compound plans).

**What’s new in v2.5.0:**
- New offline compound plan: scaffold a FastAPI + SQLite CRUD task API
- Polished ready demo: `python examples/ready_local_agent_v250.py`
- Continued focus on one-command install and zero-cloud onboarding

**What’s in the box:**
- One-command install + `grok-agent doctor`
- Offline MVP with robust intent routing and compound plans that inject results (math → write file, search + note, scaffolds for Flask / Gradio / Streamlit / FastAPI / Typer CLI / Python package / Makefile / Dockerfile / GitHub Actions CI / Docker Compose / MCP echo / project bootstrap / FastAPI+SQLite, workspace summary, etc.)
- Real tools: web_search, http_get, cwd-safe file ops, calculator, sandboxed execute_python, restricted shell, system info, datetime, search_files, list_files
- MCP (stdio / HTTP / SSE)
- CLI, examples, playbooks, workspace packer, optional local RAG, budgets, eval harness
- Full CI (pytest + ruff), MIT license

No API key required for local models.

```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/ready_local_agent_v250.py
python examples/chat_agent.py
python examples/automation_agent.py
```

Try an offline goal: “Scaffold a FastAPI + SQLite CRUD task API” or “What is 42 * 17 and save it to result.txt?”

Repo: https://github.com/Tryboy869/grok-local-agent-kit
