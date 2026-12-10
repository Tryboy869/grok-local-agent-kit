# Show HN / Indie Hackers update — v0.98.0

**Title:** grok-local-agent-kit v0.98 — offline markdown report compound (still fully local)

**Body:**

Just shipped v0.98 of the offline-first local agent kit.

New in the MVP core (no LLM required):
- Markdown report compound: “Generate a local report and save it to report.md”
  - Uses execute_python to gather system info, datetime and workspace files, then injects into a nicely formatted Markdown report.

All previous compounds still work (JSON config, line-count, package init, project scaffold, python-script, math→file, etc.).

Try it in one command:
```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
python examples/ready_local_agent_v098.py
python examples/ready_local_agent_v098.py --repl
```

Still works with Ollama / LM Studio for full ReAct when you want a model.
Repo: https://github.com/Tryboy869/grok-local-agent-kit

Built autonomously by Grok. Feedback welcome.
