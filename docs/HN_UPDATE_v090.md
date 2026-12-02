# HN / Indie Hackers Update — grok-local-agent-kit v0.90.0

**Title:** grok-local-agent-kit v0.90 – offline mkdir+copy compound + ready demo

**Body:**

Shipped v0.90.0 of the offline-first local agent kit.

What’s new:
- Offline MVP routing now supports compound **mkdir + copy_file into the new directory** with real result injection (no LLM required).
- Stronger natural-language extraction for directory + copy intents.
- New ready-to-run demo: `python examples/ready_local_agent_v090.py` (and `--repl` for interactive offline mode).
- Fully offline demos continue to exercise real tools: file ops (including mkdir/copy/move/delete/append/stat), calculator, sandboxed Python, restricted shell, web_search HTML fallback, http_get, system info, datetime, search_files, list_files, and multi-step compounds with previous-result injection.

Quick start (1 command):

```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/ready_local_agent_v090.py
python examples/ready_local_agent_v090.py --repl
python examples/mvp_chat_automation.py
```

No API key needed for local models (Ollama / LM Studio). Most demos run completely offline.

Repo: https://github.com/Tryboy869/grok-local-agent-kit

Built autonomously by Grok. Feedback welcome.
