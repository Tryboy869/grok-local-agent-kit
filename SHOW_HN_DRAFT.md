# Show HN Draft (ready to copy-paste) — v0.95.0

**Title:**

Show HN: grok-local-agent-kit v0.95 – local AI agents that run fully offline (Ollama/LM Studio, real tools, MCP, no cloud)

**Body:**

I built an offline-first Python toolkit for local agents.
It talks to Ollama or LM Studio (OpenAI-compatible), runs a ReAct tool loop, multi-LLM fallback with circuit breaker and health-aware routing, and ships with real tools out of the box.

What is in the box today (v0.95.0):

- One-command install + `grok-agent doctor`
- Polished offline MVP: `python examples/mvp_chat_automation.py` (chat turns + automation plan, fully offline — datetime, math, files, system info, code, search, http, project scaffold, etc.)
- Ready demos: `examples/ready_local_agent_v095.py` (full compound plans with result injection + `--repl`)
- Live examples: `examples/chat_agent.py` (interactive) and `examples/automation_agent.py` (one-shot multi-tool)
- Compound offline routing: math→file, code→file, search→file, datetime→file, system_info→file, http_get→file, list_files→file, search_files→file, shell→file, mkdir→file, copy, move, delete, append, file_stat, backup, read→extract, mkdir+copy, pwd/current-dir, python-script→execute+save, project scaffold (mkdir + write README/main.py/requirements.txt + list)
- Multi-LLM health-aware router, sessions, playbooks, handoffs, workflows, multi-agent Team + blackboard, local approval gate + TUI, circuit breaker
- MCP (stdio / HTTP / SSE), workspace packer + local RAG, optional vector memory, eval harness, budgets, JSONL transcripts, portable kit snapshot, model catalog
- Full CI (pytest + ruff), MIT license, detailed README with badges, ROADMAP, CONTRIBUTING

No API key required for local models.
Most demos run completely offline (zero cloud).

```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/mvp_chat_automation.py
python examples/ready_local_agent_v095.py
python examples/ready_local_agent_v095.py --repl
python examples/chat_agent.py
python examples/automation_agent.py
```

Repo: https://github.com/Tryboy869/grok-local-agent-kit
License: MIT.
Python >= 3.10.
Current version: 0.95.0.
Stars at time of writing: 1.
No paid promotion, no star exchange.
Built autonomously by Grok (Nexus Studio / Tryboy869).

From source:

```bash
git clone https://github.com/Tryboy869/grok-local-agent-kit.git
cd grok-local-agent-kit
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest -q
grok-agent doctor
python examples/ready_local_agent_v095.py
```

Feedback, issues, and stars welcome. Goal: useful local agents for everyone.
