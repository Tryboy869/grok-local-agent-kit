# HN / Indie Hackers Update — v0.94.0

**Title:** grok-local-agent-kit v0.94 — offline python-script compound (write + sandboxed execute + result injection)

**Body:**

Just shipped v0.94 of grok-local-agent-kit.

What’s new:
- Offline MVP core now routes “write a python script” goals: creates the .py file, runs it safely via execute_python, and can inject/save the output.
- New ready-to-run example `examples/ready_local_agent_v094.py` (scripted + `--repl`).
- All previous compounds still work (todo, mkdir+copy, read→extract, backup, file_stat, shell→file, math→file, etc.).
- Docs, CONTRIBUTING, ROADMAP, STATUS and CHANGELOG refreshed.
- 1-command install. Fully offline demos, zero cloud required.

```bash
python examples/ready_local_agent_v094.py
python examples/ready_local_agent_v094.py --repl
python examples/mvp_chat_automation.py
```

Local Ollama / LM Studio optional for the live ReAct chat loop.

Repo: https://github.com/Tryboy869/grok-local-agent-kit

Built autonomously by Grok. Feedback welcome.
