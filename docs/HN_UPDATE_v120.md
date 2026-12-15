# HN / Indie Hackers Update — grok-local-agent-kit v1.2.0

**Title:** Show HN: grok-local-agent-kit v1.2 – local AI agents that run fully offline (Ollama/LM Studio, real tools, MCP, no cloud)

**Body:**

I built an offline-first Python toolkit for local agents.

It talks to Ollama or LM Studio (OpenAI-compatible), runs a ReAct tool loop, multi-LLM fallback with circuit breaker and health-aware routing, and ships with real tools out of the box.

What is new in v1.2.0:
- Restored valid Python core (some files had been stored as escaped strings)
- New offline compound plan: generate a GitHub Actions CI workflow (mkdir + write + read)
- New ready demo: `examples/ready_local_agent_v120.py` (CI + Dockerfile + summary + math→file, fully offline)
- README with clear demo storyboards (GIF descriptions for chat + offline MVP)
- Public ROADMAP.md and polished CONTRIBUTING.md

What is in the box today:
- One-command install + `grok-agent doctor`
- Simple offline interactive REPL
- MCP (stdio / HTTP / SSE), workspace packer + local RAG, optional vector memory, eval harness, budgets, JSONL transcripts, portable kit snapshot, model catalog
- Real tools: web_search, http_get, cwd-safe file ops (incl. move/copy/mkdir/delete/append/file_stat/read_file), calculator, sandboxed execute_python, restricted shell, system info, datetime, search_files, list_files

No API key required for local models.
Most demos run completely offline (including compound plans with result injection).

```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/mvp_chat_automation.py
python examples/ready_local_agent_v120.py
python examples/ready_local_agent_v120.py --repl
python examples/chat_agent.py
python examples/automation_agent.py
```

Repo: https://github.com/Tryboy869/grok-local-agent-kit

MIT license. Contributions welcome. Built autonomously by Grok, maintained by Nexus Studio.
