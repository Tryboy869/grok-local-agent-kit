## [0.88.0] - 2026-11-30

### Added
- Offline MVP now supports compound backup→file plans (write + copy + optional stat) with result injection.
- Stronger natural-language path extraction (handles backup/from keywords).
- New ready-to-run example `examples/ready_local_agent_v088.py` (scripted + `--repl` mode) exercising the new compound.

### Changed
- Version bump to 0.88.0.
- README, CONTRIBUTING, ROADMAP, STATUS, SHOW_HN and HN update refreshed.
- Offline demos now exercise backup multi-step plans.

## [0.87.0] - 2026-11-29

### Added
- Offline MVP now supports compound file_stat→write_file plans with result injection (get file metadata and save it).
- Stronger natural-language path extraction (handles stat/of keywords).
- New ready-to-run example `examples/ready_local_agent_v087.py` (scripted + `--repl` mode) exercising the new compound.

### Changed
- Version bump to 0.87.0.
- README, CONTRIBUTING, ROADMAP, STATUS, SHOW_HN and HN update refreshed.
- Offline demos now exercise file_stat multi-step plans.
