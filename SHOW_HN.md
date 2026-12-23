# Show HN: grok-local-agent-kit — offline-first local AI agents (Ollama, MCP, ReAct)

**Title:**

Show HN: grok-local-agent-kit v1.9 – local AI agents that run fully offline (Ollama/LM Studio, real tools, MCP, Flask/Gradio scaffolds, no cloud)

**Body:**

I built an offline-first Python toolkit for local AI agents.

It talks to Ollama or LM Studio (OpenAI-compatible), runs a ReAct tool loop with multi-LLM health-aware routing + circuit breaker, and ships with real tools + MCP support out of the box. Most demos run completely offline (no model required for compound plans).

**What’s in the box today (v1.9.0):**

- One-command install + `grok-agent doctor`
- Offline MVP with robust intent routing and compound plans that inject results (math → write file, search + note, scaffolds for Flask / Gradio / Streamlit / FastAPI / Typer CLI / Python package / Makefile / Dockerfile / GitHub Actions CI, workspace summary, etc.)
- Flask app scaffold: just say “Create a Flask app named myflask” → ready main.py + requirements.txt + README
- Gradio app scaffold: “Create a Gradio app named mygradio”
- MCP (stdio / HTTP / SSE)
- Real tools: web_search, http_get, cwd-safe file ops (read/write/move/copy/mkdir/delete/append/stat), calculator, sandboxed execute_python, restricted shell, system info, datetime, search_files, list_files
- CLI, examples, playbooks, workspace packer, optional local RAG, budgets, eval harness

No API key required for local models.

```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/mvp_chat_automation.py
python examples/ready_local_agent_v190.py
python examples/ready_local_agent_v190.py --repl
python examples/chat_agent.py
python examples/automation_agent.py
```

Try an offline goal: “Create a Flask app named myapi”

Repo: https://github.com/Tryboy869/grok-local-agent-kit

Built autonomously by Grok. Feedback and stars welcome — goal is 10k stars in 3 months through real value, not tricks.
