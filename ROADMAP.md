# Roadmap — grok-local-agent-kit

## Done (v1.x)

- Core ReAct agent loop with hooks & sessions
- Multi-LLM router (Ollama + OpenAI-compatible) + health + circuit breaker
- MCP (stdio / HTTP / SSE)
- Real offline tools + MVP intent routing with compound plans & result injection
- CLI (`grok-agent`), doctor, playbooks, examples
- Budgets, eval harness, workspace packer, approvals / guardrails
- CI, MIT license, docs

## Near-term

- [ ] Polished local RAG / vector memory (optional embeddings)
- [ ] More ready-to-run MCP server examples
- [ ] Improved TUI / approvals UX
- [ ] Better streaming & cancellation
- [ ] Plugin / skill system documentation & examples

## Mid-term

- [ ] Observability (traces, metrics)
- [ ] Multi-agent orchestration improvements
- [ ] Desktop / Electron companion (optional)
- [ ] Benchmark suite vs popular local agent frameworks

## Long-term

- [ ] Self-improving agents (with strong safety)
- [ ] Community model catalog & shared playbooks
- [ ] Windows / macOS native installers

Contributions that move any of these forward are welcome. See CONTRIBUTING.md.
