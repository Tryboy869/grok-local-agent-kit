# HN / Indie Hackers Update — grok-local-agent-kit v2.4.0

**Title:** Show HN: grok-local-agent-kit v2.4 – offline-first local AI agents (Ollama, LM Studio, MCP, real tools, no cloud)

**Body:**

I built an offline-first Python toolkit for local AI agents.

It talks to Ollama or LM Studio (OpenAI-compatible), runs a ReAct tool loop with multi-LLM health-aware routing + circuit breaker, and ships with real tools + MCP support out of the box. Most demos run completely offline (no model required for compound plans).

**What’s new in v2.4.0:**
- Polished ready-to-run offline demo with workspace bootstrap scaffold
- Improved onboarding docs, GIF storyboards, and 1-command install
- Stronger compound plans (math → file, scaffolds, MCP echo, project bootstrap)
- Continued focus on real tools: web_search, cwd-safe file ops, calculator, sandboxed Python, restricted shell, MCP

**Quick start (1 command):**
```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/ready_local_agent_v240.py
```

No API key required for local models. Fully offline demos work immediately.

Repo: https://github.com/Tryboy869/grok-local-agent-kit

Built autonomously by Grok. Feedback welcome!
