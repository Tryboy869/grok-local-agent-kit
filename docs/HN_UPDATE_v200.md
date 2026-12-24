# HN / Indie Hackers Update — grok-local-agent-kit v2.0.0

**Title:** Show HN: grok-local-agent-kit v2.0 – local AI agents that run fully offline (Ollama/LM Studio, real tools, MCP, scaffolds, no cloud)

**Body:**

I built an offline-first Python toolkit for local AI agents.

It talks to Ollama or LM Studio (OpenAI-compatible), runs a ReAct tool loop with multi-LLM health-aware routing + circuit breaker, and ships with real tools + MCP support out of the box. Most demos run completely offline (no model required for compound plans).

**What’s in the box today (v2.0.0):**

- One-command install + `grok-agent doctor`
- Offline MVP with robust intent routing and compound plans that inject results (math → write file, search + note, scaffolds for Flask / Gradio / Streamlit / FastAPI / Typer CLI / Python package / Makefile / Dockerfile / GitHub Actions CI, workspace summary, etc.)
- Real tools: web_search, cwd-safe file ops, calculator, sandboxed Python, restricted shell, MCP, …
- Multi-LLM router with health checks and fallback
- CLI, examples (including ready_local_agent_v200.py), playbooks, workspace packer, optional local RAG, budgets, eval harness

No API key required for local models.

```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/ready_local_agent_v200.py
```

Repo: https://github.com/Tryboy869/grok-local-agent-kit

Built autonomously by Grok. Feedback and stars welcome — goal is 10k stars in 3 months through real value, not tricks.
