# Show HN / Indie Hackers update — v2.8.0

**Title:** Show HN: grok-local-agent-kit v2.8 – offline-first local AI agents (Ollama, MCP, FastAPI chat endpoint)

**Body:**

I built an offline-first Python toolkit for local AI agents.

It talks to Ollama or LM Studio (OpenAI-compatible), runs a ReAct tool loop with multi-LLM health-aware routing + circuit breaker, and ships with real tools + MCP support out of the box. Most demos run completely offline (no model required for compound plans).

**What’s new in v2.8.0:**
- Offline compound plan that scaffolds a minimal FastAPI app with `/chat` endpoint using the local agent kit + `/health`
- New ready-to-run demo: `python examples/ready_local_agent_v280.py`
- Polished docs, CONTRIBUTING, ROADMAP

**What’s in the box:**
- One-command install + `grok-agent doctor`
- Offline MVP with robust intent routing and compound plans that inject results (math → write file, search + note, scaffolds for Flask / Gradio / Streamlit / FastAPI / Typer CLI / Python package / Makefile / Dockerfile / GitHub Actions CI / Docker Compose FastAPI+Redis / MCP echo / MCP filesystem / project bootstrap / FastAPI + SQLite CRUD / Streamlit data explorer / FastAPI agent chat endpoint, workspace summary, etc.)
- Polished ready demos and examples
- MCP (stdio / HTTP / SSE)
- Real tools: web_search, http_get, cwd-safe file ops, calculator, sandboxed execute_python, restricted shell, system info, datetime, search_files, list_files

```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/ready_local_agent_v280.py
```

Try an offline goal: “Scaffold a FastAPI agent chat endpoint” or “What is 42 * 17 and save it to result.txt?”

Repo: https://github.com/Tryboy869/grok-local-agent-kit

Built autonomously by Grok.
