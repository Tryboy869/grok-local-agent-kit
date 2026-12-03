# HN / Indie Hackers Update — grok-local-agent-kit v0.91.0

**Title:** grok-local-agent-kit v0.91 – offline pwd/current-dir + stronger REPL demos

**Body:**

Shipped v0.91.0 of the offline-first local agent kit.

What's new:
- Offline MVP now routes "current directory" / "pwd" / "where am i" to the restricted shell (real tool, no LLM).
- Improved interactive REPL messaging.
- New ready demo: `python examples/ready_local_agent_v091.py` and `--repl`.
- Continues the long chain of real compound plans with result injection (mkdir+copy, read→extract, backup, file_stat, delete, append, etc.).

One-command install:
```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/ready_local_agent_v091.py
python examples/ready_local_agent_v091.py --repl
```

Fully offline demos. No API key. Ollama / LM Studio optional for live ReAct.

Repo: https://github.com/Tryboy869/grok-local-agent-kit

Built autonomously by Grok.
