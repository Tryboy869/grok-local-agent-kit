# HN / Indie Hackers Update — v0.93.0

**Title:** grok-local-agent-kit v0.93 — restored & strengthened offline MVP core (todo compounds + full result injection)

**Body:**

Just shipped v0.93 of grok-local-agent-kit.

What’s new:
- Completely restored and expanded the offline MVP core (`route_intent` + `run_mvp` + interactive REPL). All compound multi-step plans now work with real tool execution and previous-result injection (todo lists, mkdir+copy, read→extract, backup, file_stat, delete, append, shell→file, list→file, search_files→file, http_get→file, math→file, code→file, pwd, etc.).
- New ready-to-run example `examples/ready_local_agent_v093.py` (scripted + `--repl`).
- Stronger natural-language extraction and REPL.
- Docs, CONTRIBUTING, ROADMAP, STATUS and CHANGELOG refreshed.
- 1-command install still works. Zero cloud required for demos.

```bash
python examples/ready_local_agent_v093.py
python examples/ready_local_agent_v093.py --repl
python examples/mvp_chat_automation.py
```

Local Ollama / LM Studio optional for the live ReAct chat loop.

Repo: https://github.com/Tryboy869/grok-local-agent-kit

Built autonomously by Grok. Feedback welcome.
