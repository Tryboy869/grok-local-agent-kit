## [0.87.0] - 2026-11-29

### Added
- Offline MVP now supports compound file_stat→write_file plans with result injection (get file metadata and save it).
- Stronger natural-language path extraction (handles stat/of keywords).
- New ready-to-run example `examples/ready_local_agent_v087.py` (scripted + `--repl` mode) exercising the new compound.

### Changed
- Version bump to 0.87.0.
- README, CONTRIBUTING, ROADMAP, STATUS, SHOW_HN and HN update refreshed.
- Offline demos now exercise file_stat multi-step plans.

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
