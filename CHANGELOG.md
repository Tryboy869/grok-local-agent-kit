## [0.91.0] - 2026-12-03

### Added
- Offline MVP now supports current-directory / pwd intent (via restricted shell).
- Stronger interactive REPL messaging with new examples.
- New ready-to-run example `examples/ready_local_agent_v091.py` (scripted + `--repl` mode) exercising the new intent.

### Changed
- Version bump to 0.91.0.
- README, CONTRIBUTING, ROADMAP, STATUS, SHOW_HN and HN update refreshed.
- Offline demos now exercise pwd / current dir.

## [0.90.0] - 2026-12-02

### Added
- Offline MVP now supports compound mkdir + copy_file into new directory with result injection.
- Stronger natural-language extraction for directory + copy intents.
- New ready-to-run example `examples/ready_local_agent_v090.py` (scripted + `--repl` mode) exercising the new compound.

### Changed
- Version bump to 0.90.0.
- README, CONTRIBUTING, ROADMAP, STATUS, SHOW_HN and HN update refreshed.
- Offline demos now exercise mkdir+copy multi-step plans.

## [0.89.0] - 2026-12-01

### Added
- Offline MVP now supports compound read_file → write_file plans with result injection (read a note then save an extract/summary-style result).
- Stronger natural-language path extraction (handles read/open/extract keywords).
- New ready-to-run example `examples/ready_local_agent_v089.py` (scripted + `--repl` mode) exercising the new compound.

### Changed
- Version bump to 0.89.0.
- README, CONTRIBUTING, ROADMAP, STATUS, SHOW_HN and HN update refreshed.
- Offline demos now exercise read→extract multi-step plans.
