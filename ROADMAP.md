# Roadmap — grok-local-agent-kit

Public roadmap. Contributions that advance any item are welcome (see CONTRIBUTING.md).

## Done (v1.9)

- Core ReAct agent loop with hooks, sessions, parallel tools
- **Flask app scaffold** in offline compound plans
- **Gradio app scaffold** in offline compound plans
- Multi-LLM router (Ollama native + OpenAI-compatible: LM Studio, vLLM…) + health-aware fallback + circuit breaker
- MCP (stdio / HTTP / SSE) clients + manager
- Real offline tools (web_search, http_get, cwd-safe file ops, calculator, sandboxed execute_python, restricted shell, system info, datetime, search_files, list_files…)
- Offline MVP intent routing with compound plans & previous-result injection (todo, Dockerfile, CI workflow, Makefile, Python package scaffold, FastAPI app scaffold, Typer CLI scaffold, **Streamlit app scaffold**, **Gradio app scaffold**, **Flask app scaffold**, workspace summary, math→file, etc.)
- CLI (`grok-agent`), doctor, playbooks, ready examples, budgets, eval harness, workspace packer, approvals / guardrails
- CI, MIT license, docs, one-command install

## Near-term

- [ ] Polished local RAG / optional vector memory with local embeddings
- [ ] More ready-to-run MCP server examples (filesystem, git, browser)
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
