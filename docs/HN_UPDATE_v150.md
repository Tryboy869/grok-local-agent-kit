# Show HN / Indie Hackers Update — grok-local-agent-kit v1.5.0

**Title:** Show HN: grok-local-agent-kit v1.5 – offline-first local AI agents (Ollama/LM Studio, real tools, MCP, new Typer CLI scaffold)

**Body:**

I built an open-source Python toolkit for powerful **local** AI agents that can run fully offline for core demos.

Highlights of v1.5.0:
- ReAct-style tool loop with multi-LLM routing (Ollama native + any OpenAI-compatible endpoint like LM Studio) and health-aware fallback + circuit breaker
- Real tools out of the box: web_search, cwd-safe file ops, calculator, sandboxed Python/shell, MCP (stdio/HTTP/SSE), system info, etc.
- **New:** Offline compound plan that scaffolds a ready-to-run Typer CLI (main.py + requirements + README) from a natural language goal — no LLM required
- One-command install, `grok-agent doctor`, ready examples (chat + automation), budgets, eval harness

Try it:
```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/mvp_chat_automation.py
```

No cloud lock-in. MIT. Stars and feedback welcome.

Repo: https://github.com/Tryboy869/grok-local-agent-kit
