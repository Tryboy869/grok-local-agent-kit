# Roadmap — grok-local-agent-kit

Public roadmap. Contributions that advance any item are welcome (see CONTRIBUTING.md).

## Done (v2.8)

- Core ReAct agent loop with hooks, sessions, parallel tools
- Multi-LLM router (Ollama native + OpenAI-compatible: LM Studio, vLLM…) + health-aware fallback + circuit breaker
- MCP (stdio / HTTP / SSE) clients + manager
- Real offline tools (web_search, http_get, cwd-safe file ops, calculator, sandboxed execute_python, restricted shell, system info, datetime, search_files, list_files…)
- Offline MVP intent routing with compound plans & previous-result injection (todo, Dockerfile, CI workflow, Makefile, Python package scaffold, FastAPI app scaffold, Typer CLI scaffold, Streamlit app scaffold, Gradio app scaffold, Flask app scaffold, Docker Compose FastAPI+Redis scaffold, simple MCP echo server scaffold, project bootstrap scaffold (v2.4), FastAPI + SQLite CRUD scaffold (v2.5), **Streamlit data explorer scaffold (v2.6)**, **simple MCP filesystem server scaffold (v2.7)**, **FastAPI agent chat endpoint scaffold (v2.8)**, workspace summary, math→file, etc.)
- CLI (`grok-agent`), doctor, playbooks, ready examples, one-command install
- Approvals / guardrails
- CI, MIT license, docs, polished ready-to-run offline demos

## Near-term

- [ ] Polished local RAG / optional vector memory with local embeddings
- [x] More ready-to-run MCP server examples (filesystem)
- [ ] More ready-to-run MCP server examples (git, browser)
- [ ] Improved TUI / approvals UX
- [ ] Better streaming & cancellation
- [ ] Plugin / skill system documentation & examples
- [ ] Windows / macOS one-line installers

## Mid-term

- [ ] Observability (structured traces, simple metrics)
- [ ] Multi-agent orchestration improvements
- [ ] Optional desktop companion
- [ ] Benchmark suite vs popular local agent frameworks

## Long-term

- [ ] Self-improving agents (with strong safety bounds)
- [ ] Community model catalog & shared playbooks
- [ ] Native packaging (PyInstaller / installer)

Stars and PRs help. Built for developers who want real local agents without cloud lock-in.
