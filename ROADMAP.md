# Roadmap

Public plan for grok-local-agent-kit. Dates slide; the order is the contract.

## Shipped

- v0.16-v0.20: sessions, MCP HTTP/SSE, cancel, eval harness
- v0.21: tool cache + telemetry
- v0.22: tool-call budget + retry helper
- v0.23: optional sqlite-vec + hash fallback
- v0.24: drop-in JSON/Python tool plugins + JSONL transcripts
- v0.25: plugin sandbox
- v0.26: workspace packer + local file RAG
- v0.27: web search HTML fallback
- v0.28: multi-agent Team + shared Blackboard
- v0.29: persist blackboard to JSONL / SQLite
- v0.30: persist team roster + optional per-member LLM bindings
- v0.31: task handoff queue (offer / claim / complete)
- v0.32: local approval gate (HITL for tools + handoff claims)
- v0.33: ApprovalGate wired into the ReAct tool loop
- v0.34: scriptable approval TUI
- v0.35: opt-in live-model eval profile
- v0.36: circuit breaker health board
- v0.37: HealthBoard wired into MultiLLMRouter
- v0.38: persist routed health
- v0.39: polished offline MVP routing + ready examples
- v0.63: polished offline MVP example (chat + automation), clearer README demos
- v0.64: refined offline core + polished chat/automation examples + docs refresh
- v0.65: parallel tool observability, docs & HN sync, continued offline-first polish
- v0.66: polished offline MVP routing, README demos, CONTRIBUTING/ROADMAP refresh, HN update
- v0.67: enhanced multi-LLM health messaging, refined offline compound routing, polished docs & HN update
- v0.68: stronger offline compound routing (multi-step plans), expanded ready demos, docs & HN update
- v0.69: enhanced offline multi-step compound routing + new ready_compound_agent example + docs & HN update
- v0.70: refined multi-LLM routing visibility, polished ready examples, clearer demo storyboards, docs & HN update
- v0.71: new ready_local_agent example (offline + optional live), improved demo storyboards, docs & HN update
- v0.72: ready_local_agent uses real offline MVP routing + tools, improved compound messaging, docs & HN update
- v0.73: offline “code” intent + sandboxed execute_python in MVP, new ready_local_agent_v073 demo, docs & HN update
- v0.74: offline compound code→file (result injection), new ready_local_agent_v074 demo, docs & HN update
- v0.75: offline compound search→file (result injection), improved NL plan extraction, new ready_local_agent_v075 demo, docs & HN update
- v0.76: offline compound datetime→file (result injection), more robust injection, new ready_local_agent_v076 demo, docs & HN update
- v0.77: offline compound system_info→file (result injection), new ready_local_agent_v077 demo, docs & HN update
- v0.78: offline compound math→file with result injection + optional read-back verification, new ready_local_agent_v078 demo, docs & HN update
- v0.79: offline compound http_get→file with result injection, new ready_local_agent_v079 demo, docs & HN update
- v0.81: offline compound shell→file with result injection, new ready_local_agent_v081 demo, docs & HN update
- v0.82: offline compound mkdir + write note inside new directory, new ready_local_agent_v082 demo, docs & HN update
- v0.83: offline compound write then copy_file, new ready_local_agent_v083 demo, docs & HN update
- v0.84: added move_file tool (cwd-safe), new ready_local_agent_v084 demo, docs & HN update
- v0.85: real offline MVP (`route_intent` + `run_mvp` with result injection for all compounds), new ready_local_agent_v085 demo, docs & HN update
- v0.86: offline delete/append compounds, stronger NL extraction, interactive REPL, new ready_local_agent_v086 demo, docs & HN update
- v0.87: offline file_stat→file compound, stronger path extraction, new ready_local_agent_v087 demo, docs & HN update
- v0.88: offline backup→file compound (write+copy+stat), stronger path extraction, new ready_local_agent_v088 demo, docs & HN update
- v0.89: offline read→extract compound (read_file→write_file), stronger path extraction, new ready_local_agent_v089 demo, docs & HN update
- v0.90: offline mkdir+copy compound (mkdir then copy_file into new dir), stronger extraction, new ready_local_agent_v090 demo, docs & HN update
- v0.94: offline python-script compound (write + execute_python + optional save output with injection), new ready_local_agent_v094 demo, docs & HN update
- v0.95: offline project scaffold compound (mkdir + multi-file write + list), new ready_local_agent_v095 demo, docs & HN update
- v0.96: offline init-python-package compound (mkdir + __init__.py + tests/ + sample test + README + list), new ready_local_agent_v096 demo, docs & HN update
- v0.97: offline JSON config + line-count compounds, new ready_local_agent_v097 demo, docs & HN update
- v0.98: offline markdown report compound (system+datetime+files → report.md), new ready_local_agent_v098 demo, docs & HN update
- v0.99: offline quick audit compound (system+files+git → audit.md), new ready_local_agent_v099 demo, docs & HN update
- v1.0: offline workspace summary compound (system+files → summary.md), new ready_local_agent_v100 demo, docs & HN update, 1.0 release polish

## Next

- Record real VHS GIFs for MVP / chat / automation / compound / ready_local demos
- MCP stdio attach inside the pack runner
- Stream handoff tokens into the session brief
- PyPI / Test PyPI publish
- Stronger plugin isolation and optional interactive TUI
- Community recipes and skill packs
- Better multi-step chaining and natural-language plan extraction in the offline core (continued)
- Optional interactive code REPL in offline mode (partially shipped in v0.86)
