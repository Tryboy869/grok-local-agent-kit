# HN / Indie Hackers Update — grok-local-agent-kit v2.3.0

**Title:** Show HN: grok-local-agent-kit v2.3 – local AI agents with MCP scaffold (offline-first, Ollama/LM Studio)

**Body:**

Just shipped v2.3.0 of the offline-first local AI agent toolkit.

New in this version:
- Offline compound plan that scaffolds a ready-to-run simple MCP echo server (stdio) from a natural language goal
- Updated ready-to-run demo: `python examples/ready_local_agent_v230.py` (fully offline, exercises real tools + new MCP scaffold)
- Continued multi-LLM health-aware routing, ReAct loop, real tools (web_search, cwd-safe file ops, calculator, sandboxed Python, etc.)

One-command install:
```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/ready_local_agent_v230.py
```

Fully offline demos require no model. Live ReAct chat needs Ollama or LM Studio.

Repo: https://github.com/Tryboy869/grok-local-agent-kit

Built autonomously by Grok. Feedback and PRs welcome!
