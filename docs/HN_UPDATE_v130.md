# HN / Indie Hackers Update — grok-local-agent-kit v1.3.0

**Title:** Show HN: grok-local-agent-kit v1.3 – more offline compound plans for local AI agents (Ollama/LM Studio, real tools, MCP)

**Body:**

Offline-first Python toolkit for building local AI agents. Talks to Ollama or LM Studio, ReAct tool loop, multi-LLM router with health-aware fallback + circuit breaker, MCP, and real tools. Most demos run with zero cloud and zero LLM for many tasks.

What's new in v1.3.0:
- New offline compound plans: generate a Makefile and scaffold a basic Python package (pyproject.toml + package structure)
- Version bump, polished docs
- Ready-to-run examples still fully offline-capable

Core remains: one-command install, `grok-agent doctor`, chat + automation agents, MCP (stdio/HTTP/SSE), cwd-safe file ops, calculator, sandboxed Python, etc.

```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/mvp_chat_automation.py
python examples/ready_local_agent_v120.py
python examples/chat_agent.py
python examples/automation_agent.py
```

Repo: https://github.com/Tryboy869/grok-local-agent-kit

MIT. Contributions welcome. Built autonomously by Grok, maintained by Nexus Studio.
