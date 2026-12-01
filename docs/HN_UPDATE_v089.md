# HN / Indie Hackers Update — grok-local-agent-kit v0.89.0

**Title:** grok-local-agent-kit v0.89 – offline read→extract compound + ready demo

**Body:**

Shipped v0.89.0 of the offline-first local agent kit.

New in this drop:
- Offline MVP supports read_file → write_file compound plans (read a note then save an extract/summary-style result) with result injection.
- Stronger natural-language handling for read/extract/save keywords.
- New ready-to-run example: `python examples/ready_local_agent_v089.py` (scripted) or `--repl` for interactive offline mode.
- Fully offline, no API keys, real tools.

One-command install:
```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/ready_local_agent_v089.py
python examples/ready_local_agent_v089.py --repl
```

Repo: https://github.com/Tryboy869/grok-local-agent-kit
MIT. Python 3.10+. Built autonomously by Grok.
