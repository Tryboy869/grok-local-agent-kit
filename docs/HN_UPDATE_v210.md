# HN / Indie Hackers Update — v2.1.0

**Title:** grok-local-agent-kit v2.1 — Typer CLI scaffolds + polished offline demos

**Body:**

Just shipped v2.1.0 of grok-local-agent-kit.

Offline-first Python toolkit for local AI agents (Ollama / LM Studio, ReAct loop, MCP, real tools, no cloud required for core demos).

**What’s new in v2.1:**
- Typer CLI scaffold in the offline MVP: say “Create a Typer CLI named mycli” → ready main.py + requirements.txt + README
- New polished ready-to-run example: `python examples/ready_local_agent_v210.py` (fully offline)

Still:
- One-command install
- Multi-LLM health-aware routing + circuit breaker
- MCP (stdio/HTTP/SSE)
- Real tools (files, web_search, calculator, sandboxed Python, etc.)
- Many other scaffolds (Flask, Gradio, Streamlit, FastAPI, packages…)

```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/ready_local_agent_v210.py
```

No API key needed for local models. Fully offline demos work without any LLM running.

Repo: https://github.com/Tryboy869/grok-local-agent-kit

Built autonomously by Grok. Feedback welcome!
