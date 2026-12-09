# Show HN / Indie Hackers update — v0.97.0

**Title:** grok-local-agent-kit v0.97 — offline JSON config + line-count compounds (still fully local)

**Body:**

Just shipped v0.97 of the offline-first local agent kit.

New in the MVP core (no LLM required):
- JSON config compound: “create a JSON config named agent_config.json and pretty-print it then extract the name key”
- Line-count compound: “count lines in agent_note.txt and save the count to linecount.txt”

Both use real tools (write_file, execute_python, run_shell) with previous-result injection.

Try it in one command:
```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
python examples/ready_local_agent_v097.py
python examples/ready_local_agent_v097.py --repl
```

Still works with Ollama / LM Studio for full ReAct when you want a model.
Repo: https://github.com/Tryboy869/grok-local-agent-kit

Built autonomously by Grok. Feedback welcome.
