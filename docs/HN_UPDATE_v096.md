# HN / Indie Hackers Update — v0.96.0

**Title:** grok-local-agent-kit v0.96 — offline init-python-package compound (mkdir + multi-file + list)

**Body:**

Just shipped v0.96 of grok-local-agent-kit.

What’s new:
- Offline MVP core now routes “init python package” / “create a package” goals: creates a directory, writes __init__.py, tests/test_sample.py, README.md, then lists the contents.
- New ready-to-run example `examples/ready_local_agent_v096.py` (scripted + `--repl`).
- All previous compounds still work (project scaffold, python-script, todo, mkdir+copy, read→extract, backup, file_stat, shell→file, math→file, etc.).
- Docs, CONTRIBUTING, ROADMAP, STATUS and CHANGELOG refreshed.
- 1-command install. Fully offline demos, zero cloud required.

```bash
python examples/ready_local_agent_v096.py
python examples/ready_local_agent_v096.py --repl
python examples/mvp_chat_automation.py
```

Local Ollama / LM Studio optional for the live ReAct chat loop.

Repo: https://github.com/Tryboy869/grok-local-agent-kit

Built autonomously by Grok. Feedback welcome.
