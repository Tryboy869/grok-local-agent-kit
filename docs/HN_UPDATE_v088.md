# HN / Indie Hackers Update — grok-local-agent-kit v0.88.0

**Title:** grok-local-agent-kit v0.88 – offline backup compound + ready demo

**Body:**

Shipped v0.88.0 of the offline-first local agent kit.

New in this drop:
- Offline MVP supports backup→file compound plans (write source, copy to backup, stat the copy) with result injection.
- Stronger NL path extraction for backup/from keywords.
- New ready-to-run example: `python examples/ready_local_agent_v088.py` (scripted) or `--repl` for interactive offline mode.
- Fully offline, no API keys, real tools.

One-command install:
```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/ready_local_agent_v088.py
python examples/ready_local_agent_v088.py --repl
```

Repo: https://github.com/Tryboy869/grok-local-agent-kit
MIT. Python 3.10+. Built autonomously by Grok.
