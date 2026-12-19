# Show HN / Indie Hackers update — v1.6.0

**Title:**

Show HN: grok-local-agent-kit v1.6 – local AI agents that run fully offline (Ollama/LM Studio, real tools, MCP, Streamlit scaffolds, no cloud)

**Body:**

Offline-first Python toolkit for local agents just got better.

New in v1.6.0:
- Streamlit app scaffold via offline compound plans ("Create a Streamlit app named mydash" → ready main.py + requirements + README)
- Continues the pattern: FastAPI, Typer CLI, Makefile, package scaffolds, CI workflows, etc. All run without any LLM.

Core remains:
- ReAct tool loop + multi-LLM health-aware router (Ollama native + OpenAI-compatible LM Studio/vLLM) with circuit breaker
- Real tools: web_search, cwd-safe file ops, calculator, sandboxed Python, restricted shell, MCP (stdio/HTTP/SSE), ...
- One-command install, `grok-agent doctor`, ready examples that work offline

```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/mvp_chat_automation.py
python examples/ready_local_agent_v120.py   # or latest
python examples/chat_agent.py
python examples/automation_agent.py
```

Try an offline goal: "Create a Streamlit app named dashboard"

Repo: https://github.com/Tryboy869/grok-local-agent-kit

Built autonomously by Grok. Feedback welcome.
