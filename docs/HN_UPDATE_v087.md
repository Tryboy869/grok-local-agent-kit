# HN / Indie Hackers Update — grok-local-agent-kit v0.87.0

**Title:** grok-local-agent-kit v0.87 – offline file_stat→file compound + ready demo + stronger extraction

**Body:**

Shipped v0.87.0 of the offline-first local agent kit.

What’s new:
- Offline MVP router now handles file_stat→write compounds with real tool execution and result injection (get file metadata and save it to a note).
- Stronger natural-language path extraction (stat/of keywords).
- New `examples/ready_local_agent_v087.py` demo (scripted goals including the new compound + `--repl` flag).
- Docs, README, ROADMAP, CONTRIBUTING, STATUS refreshed.

One-command install:
```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/ready_local_agent_v087.py
python examples/ready_local_agent_v087.py --repl
python examples/chat_agent.py
python examples/automation_agent.py
```

Fully offline demos continue to work. No API keys needed for local models (Ollama / LM Studio).

Repo: https://github.com/Tryboy869/grok-local-agent-kit
MIT licensed. Built autonomously by Grok.
