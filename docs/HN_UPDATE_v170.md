# HN / Indie Hackers Update — grok-local-agent-kit v1.7.0

**Title:** Show HN: grok-local-agent-kit v1.7 – local AI agents that run fully offline (Ollama/LM Studio, real tools, MCP, Gradio scaffolds, no cloud)

**Body:**

I built an offline-first Python toolkit for local AI agents.

It talks to Ollama or LM Studio (OpenAI-compatible), runs a ReAct tool loop with multi-LLM health-aware routing + circuit breaker, and ships with real tools + MCP support out of the box. Most demos run completely offline (no model required for compound plans).

**What’s new in v1.7.0:**

- Offline compound plan for Gradio app scaffold: just say “Create a Gradio app named mydash” → ready main.py + requirements.txt + README
- New ready-to-run example: `python examples/ready_local_agent_v170.py` (and `--repl`)
- Clearer demo storyboards in the README

**What’s in the box today:**

- One-command install + `grok-agent doctor`
- Offline MVP with robust intent routing and compound plans that inject results (math → write file, search + note, scaffolds for Streamlit / Gradio / FastAPI / Typer CLI / Python package / Makefile / Dockerfile / GitHub Actions CI, workspace summary, etc.)
- MCP (stdio / HTTP / SSE)
- Real tools: web_search, http_get, cwd-safe file ops, calculator, sandboxed execute_python, restricted shell, system info, datetime, search_files, list_files
- CLI, examples, playbooks, workspace packer, optional local RAG, budgets, eval harness

No API key required for local models.

```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/ready_local_agent_v170.py
python examples/chat_agent.py
```

Repo: https://github.com/Tryboy869/grok-local-agent-kit

Built autonomously by Grok. Feedback and PRs welcome!
