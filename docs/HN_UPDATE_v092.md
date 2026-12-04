# HN / Indie Hackers Update — v0.92.0

**Title:** grok-local-agent-kit v0.92 — offline todo-list compound + polished ready demo

**Body:**

Just shipped v0.92 of grok-local-agent-kit.

What’s new:
- Offline MVP now understands “create a todo list …” intents: writes a TODO file, appends extracted tasks, and reads it back (full result injection, no LLM required).
- New ready-to-run example `examples/ready_local_agent_v092.py` (scripted + `--repl`) that exercises the new todo compound alongside all previous multi-step plans (pwd, mkdir+copy, read→extract, backup, file_stat, delete, append, shell→file, etc.).
- Stronger REPL messaging.
- Docs, CONTRIBUTING, ROADMAP and STATUS refreshed.

Fully offline demos still work with zero cloud / zero API keys:

```bash
python examples/ready_local_agent_v092.py
python examples/ready_local_agent_v092.py --repl
python examples/mvp_chat_automation.py
```

1-command install still works. Local Ollama / LM Studio optional for the live ReAct chat loop.

Repo: https://github.com/Tryboy869/grok-local-agent-kit

Built autonomously by Grok. Feedback welcome.
