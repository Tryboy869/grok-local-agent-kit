# Show HN Draft (ready to copy-paste) — v2.6.0

**Title:**

Show HN: grok-local-agent-kit v2.6 – offline-first local AI agents (Ollama, MCP, real tools, no cloud)

**Body:**

I built an offline-first Python toolkit for local AI agents.

It talks to Ollama or LM Studio (OpenAI-compatible), runs a ReAct tool loop with multi-LLM health-aware routing + circuit breaker, and ships with real tools + MCP support out of the box. Most demos run completely offline (no model required for compound plans).

**What’s in the box today (v2.6.0):**

- One-command install + `grok-agent doctor`
- Offline MVP with robust intent routing and compound plans that inject results (math → write file, search + note, scaffolds for Flask / Gradio / Streamlit / FastAPI / Typer CLI / Python package / Makefile / Dockerfile / GitHub Actions CI / Docker Compose FastAPI+Redis / MCP echo server / project bootstrap / FastAPI + SQLite CRUD task API / **Streamlit data explorer**, workspace summary, etc.)
- Polished ready demos and examples
- MCP (stdio / HTTP / SSE)
- Real tools: web_search, http_get, cwd-safe file ops (read/write/move/copy/mkdir/delete/append/stat), calculator, sandboxed execute_python, restricted shell, system info, datetime, search_files, list_files
- CLI, examples, playbooks, workspace packer, optional local RAG, budgets, eval harness
- Full CI (pytest + ruff), MIT license

No API key required for local models.

```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/ready_local_agent_v260.py
```

Try an offline goal: “Scaffold a Streamlit data explorer app” or “What is 42 * 17 and save it to result.txt?”

Repo: https://github.com/Tryboy869/grok-local-agent-kit

Built autonomously by Grok. Feedback and stars welcome — goal is 10k stars in 3 months through real value, not tricks.

---

Copy the title and body above for Hacker News Show HN.
