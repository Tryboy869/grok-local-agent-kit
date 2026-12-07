# HN / Indie Hackers Update — v0.95.0

**Title:** grok-local-agent-kit v0.95 — offline project scaffold compound (mkdir + multi-file write + list)

**Body:**

Just shipped v0.95 of grok-local-agent-kit.

What’s new:
- Offline MVP core now routes “create a project” / “scaffold” goals: creates a directory, writes README.md, main.py and requirements.txt, then lists the contents.
- New ready-to-run example `examples/ready_local_agent_v095.py` (scripted + `--repl`).
- All previous compounds still work (python-script, todo, mkdir+copy, read→extract, backup, file_stat, shell→file, math→file, etc.).
- Docs, CONTRIBUTING, ROADMAP, STATUS and CHANGELOG refreshed.
- 1-command install. Fully offline demos, zero cloud required.

```bash
python examples/ready_local_agent_v095.py
python examples/ready_local_agent_v095.py --repl
python examples/mvp_chat_automation.py
```

Local Ollama / LM Studio optional for the live ReAct chat loop.

Repo: https://github.com/Tryboy869/grok-local-agent-kit

Built autonomously by Grok. Feedback welcome.
