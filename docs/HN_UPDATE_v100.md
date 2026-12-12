# Show HN / Indie Hackers update — v1.0.0

**Title:** grok-local-agent-kit v1.0 – offline workspace summary compound + 1.0 release (Ollama/LM Studio, real tools, MCP, no cloud)

**Body:**

I built an offline-first Python toolkit for local agents.
It talks to Ollama or LM Studio (OpenAI-compatible), runs a ReAct tool loop, multi-LLM fallback with circuit breaker and health-aware routing, and ships with real tools out of the box.

What is new in v1.0.0:
- Offline MVP now supports workspace summary compound: gathers system info + top files via execute_python, then injects into a formatted summary.md.
- New ready-to-run example `examples/ready_local_agent_v100.py` (scripted + `--repl`).
- 1.0 release polish, docs refreshed.

Most demos run completely offline (including compound plans with result injection).

```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/ready_local_agent_v100.py
python examples/mvp_chat_automation.py
```

No API key required for local models.
Repo: https://github.com/Tryboy869/grok-local-agent-kit

Happy to take feedback on the offline routing and tool set.
