# Contributing

Thanks for helping build local-first agents. This kit is offline-first by design.

## Setup

```bash
git clone https://github.com/Tryboy869/grok-local-agent-kit.git
cd grok-local-agent-kit
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest -q
```

## Rules of the road

- Python 3.10+, no required cloud APIs for core functionality.
- New behavior needs tests that run **without a live LLM**.
- Prefer offline-first demos so newcomers can try immediately:
  - `python examples/mvp_chat_automation.py`
  - `python examples/ready_local_agent_v280.py`
  - `python examples/chat_agent.py`
  - `python examples/automation_agent.py`
- Keep the public surface in `grok_local_agent_kit/__init__.py` intentional.
- Prefer small modules over growing god-files.
- File tools stay workspace-scoped. Do not weaken `_safe_path`.
- Do not commit secrets, model weights, or large binaries.

## Pull requests

1. Open an issue if the change is bigger than a small fix.
2. One concern per PR.
3. Update `CHANGELOG.md` and bump version in `pyproject.toml` + `__init__.py` when you add a feature.
4. Run `pytest -q` and `ruff check grok_local_agent_kit tests` if you have ruff.

## Code of conduct

See `CODE_OF_CONDUCT.md`. Security reports: `SECURITY.md`.

## MVP core

Start with the offline demos above. They exercise real routing + tools without any local model.
Try the interactive REPL and compound plans (CI workflow, Dockerfile, Makefile, package scaffold, FastAPI app, Typer CLI, Streamlit app, Gradio app, Flask app, Docker Compose FastAPI+Redis, simple MCP echo server, FastAPI+SQLite CRUD, **Streamlit data explorer**, **MCP filesystem server**, **FastAPI agent chat endpoint**, summary, etc.).
Add tests that also run offline.
