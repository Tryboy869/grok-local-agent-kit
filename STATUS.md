# Status — grok-local-agent-kit

Current version: **0.99.0** (2026-12-10)

## What works today

- Offline-first MVP with real intent routing (`route_intent` + `run_mvp`) and real tools (no LLM required for demos). Full compound multi-step plans with result injection: todo lists, math→file, code→file, search→file, datetime→file, system→file, http_get→file, list_files→file, search_files→file, shell→file, mkdir→file, copy→list, move_file, write→delete, write→append, file_stat→file, backup→copy+stat, read→extract, mkdir+copy, pwd/current-dir, python-script→execute+save, project scaffold, init-python-package, JSON config, line-count, markdown report.
- Simple offline interactive REPL (`run_interactive_mvp` / `--repl`).
- Multi-LLM router with health-aware fallback (Ollama native + OpenAI-compatible / LM Studio).
- MCP (stdio / HTTP / SSE).
- Ready-to-run examples: `mvp_chat_automation.py`, `ready_local_agent_v098.py`, `chat_agent.py`, `automation_agent.py`.
- CLI: `grok-agent doctor`, `grok-agent chat`.
- Tests that run offline.

## Quick verification

```bash
python examples/ready_local_agent_v098.py
python examples/ready_local_agent_v098.py --repl
python examples/mvp_chat_automation.py
pytest -q
```

All offline demos succeed without network or local model.
