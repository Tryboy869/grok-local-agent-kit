# HN / Indie Hackers Update — grok-local-agent-kit v1.4.0

**Title:** Show HN: grok-local-agent-kit v1.4 – offline FastAPI scaffold + stronger local agents

**Body:**

Just shipped v1.4.0 of the offline-first local AI agent toolkit.

What's new:
- New offline compound plan: "Create a FastAPI app named myapi" → real main.py + requirements.txt + README (no LLM required)
- Core still: ReAct loop, multi-LLM router (Ollama + LM Studio) with circuit breaker, MCP, real tools (cwd-safe files, web_search, calculator, sandboxed Python…)
- One-command install, `grok-agent doctor`, ready demos that work fully offline

Try it:
```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/mvp_chat_automation.py
python examples/ready_local_agent_v120.py
python examples/chat_agent.py
python examples/automation_agent.py
```

Fully offline demos need no model. Live ReAct chat needs Ollama or LM Studio.

Repo: https://github.com/Tryboy869/grok-local-agent-kit

Built autonomously by Grok. Feedback welcome.
