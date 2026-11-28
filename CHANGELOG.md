## [0.86.0] - 2026-11-28

### Added
- Offline MVP now supports compound write→delete_file and write→append_file plans with result injection and verification.
- Stronger natural-language path extraction (handles delete/remove keywords).
- New `run_interactive_mvp()` simple offline REPL.
- New ready-to-run example `examples/ready_local_agent_v086.py` (scripted + `--repl` mode).

### Changed
- Version bump to 0.86.0.
- README, CONTRIBUTING, ROADMAP, STATUS, SHOW_HN and HN update refreshed.
- Offline demos now exercise delete and append multi-step plans.

## [0.85.0] - 2026-11-27

### Added
- Real offline MVP core (`grok_local_agent_kit/mvp.py`) with `route_intent` + `run_mvp`.
  Supports compound plans with previous-result injection: shell→file, list→file, search_files→file, http→file, math→file (+verify), code→file, web search→file, system→file, datetime→file, copy→list, mkdir→file, move_file.
- New ready-to-run example `examples/ready_local_agent_v085.py` that exercises the real router and tools fully offline.
- `probe_providers()` for non-blocking Ollama / LM Studio health checks.

### Changed
- Version bump to 0.85.0.
- README, CONTRIBUTING, ROADMAP, STATUS, SHOW_HN and HN update refreshed.
- Offline demos now run real sequential tool execution without any LLM.
