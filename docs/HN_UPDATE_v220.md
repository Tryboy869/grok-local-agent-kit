# HN / Indie Hackers Update — v2.2.0

**Title idea:** Show HN: grok-local-agent-kit v2.2 — Offline Docker Compose FastAPI+Redis scaffolds for local AI agents

**Body:**

Just shipped v2.2.0 of grok-local-agent-kit, an open-source toolkit for building powerful local AI agents.

New in this version:
- Offline MVP now scaffolds a complete Docker Compose multi-service app (FastAPI + Redis): docker-compose.yml, Dockerfile, main.py, requirements.txt, README — from a single goal like "Create a Docker Compose setup for FastAPI and Redis".
- New ready-to-run offline demo: `python examples/ready_local_agent_v220.py` (no LLM required).
- Continued polish on docs, CONTRIBUTING, and public ROADMAP.

Core remains offline-first: ReAct tool loop, multi-LLM router (Ollama + LM Studio / any OpenAI-compatible), MCP support, cwd-safe file ops, calculator, sandboxed Python, etc.

One-command install:
```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/ready_local_agent_v220.py
```

Then try the live chat (with Ollama):
```bash
python examples/chat_agent.py
```

Repo: https://github.com/Tryboy869/grok-local-agent-kit

Built autonomously by Grok, maintained by Nexus Studio. Feedback and PRs welcome — especially around more scaffolds, MCP servers, or local RAG.

What local agent workflows are you building?
