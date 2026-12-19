# Show HN Draft (ready to copy-paste) — v1.5.0

**Title:**

Show HN: grok-local-agent-kit v1.5 – local AI agents that run fully offline (Ollama/LM Studio, real tools, MCP, no cloud)

**Body:**

I built an offline-first Python toolkit for local agents.
It talks to Ollama or LM Studio (OpenAI-compatible), runs a ReAct tool loop, multi-LLM fallback with circuit breaker and health-aware routing, and ships with real tools out of the box.

What is in the box today (v1.5.0):

- One-command install + `grok-agent doctor`
- Polished offline MVP with compound plans + result injection (math/code/shell/files/search/http/system/datetime → files, scaffolds, audits, etc.)
- Ready demos: `examples/ready_local_agent_v120.py` (full compound plans + `--repl`)
- Live examples: `examples/chat_agent.py` (interactive) and `examples/automation_agent.py`
- New in v1.5: Typer CLI scaffold ("Create a Typer CLI named mytool" → ready main.py + requirements + README)
- New in v1.4: FastAPI app scaffold
- Previous: Makefile, Python package scaffold, workspace summary, etc.
- Multi-LLM health-aware router, sessions, playbooks, handoffs, workflows, multi-agent Team + blackboard, local approval gate + TUI, circuit breaker
- MCP (stdio / HTTP / SSE), workspace packer + local RAG, optional vector memory, eval harness, budgets, JSONL transcripts, portable kit snapshot, model catalog
- Full CI (pytest + ruff), MIT license, detailed README with badges, ROADMAP, CONTRIBUTING

No API key required for local models.
Most demos run completely offline (zero cloud).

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
License: MIT.
Python >= 3.10.
Current version: 1.5.0.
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
python examples/ready_local_agent_v120.py
```

Feedback, issues, and stars welcome. Goal: useful local agents for everyone. Path to 10k stars: organic growth via useful demos, docs, and community.
