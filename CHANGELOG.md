## [0.95.0] - 2026-12-07

### Added
- Offline MVP now supports project scaffold compound: creates a directory with README.md, main.py and requirements.txt, then lists the contents.
- New ready-to-run example `examples/ready_local_agent_v095.py` (scripted + `--repl`).

### Changed
- Version bump to 0.95.0.
- README, CONTRIBUTING, ROADMAP, STATUS and HN update refreshed.
- Offline demos now exercise project scaffolding.

## [0.94.0] - 2026-12-06

### Added
- Offline MVP now supports python-script compound: write a .py file, execute it via sandboxed execute_python, optionally inject and save the output.
- New ready-to-run example `examples/ready_local_agent_v094.py` (scripted + `--repl`).

### Changed
- Version bump to 0.94.0.
- README, CONTRIBUTING, ROADMAP, STATUS and HN update refreshed.
- Offline demos now exercise script write + execute.

## [0.93.0] - 2026-12-05

### Added
- Fully restored and strengthened offline MVP core (`grok_local_agent_kit/mvp.py`): complete `route_intent` + `run_mvp` with result injection for all compounds including todo-list creation (write + append + read-back).
- New ready-to-run example `examples/ready_local_agent_v093.py` (scripted + `--repl`).
- Stronger natural-language path/task extraction.

### Changed
- Version bump to 0.93.0.
- README, CONTRIBUTING, ROADMAP, STATUS and HN update refreshed.
- Offline demos now exercise the restored MVP core end-to-end.

## [0.92.0] - 2026-12-04

### Added
- Offline MVP todo-list compound (write + append + read-back) with result injection.
- New ready-to-run example `examples/ready_local_agent_v092.py`.

### Changed
- Version bump to 0.92.0.
- Docs refreshed.

## [0.91.0] - 2026-12-03

### Added
- Offline MVP now supports current-directory / pwd intent (via restricted shell).
- Stronger interactive REPL messaging with new examples.
- New ready-to-run example `examples/ready_local_agent_v091.py` (scripted + `--repl` mode) exercising the new intent.

### Changed
- Version bump to 0.91.0.
- README, CONTRIBUTING, ROADMAP, STATUS, SHOW_HN and HN update refreshed.
- Offline demos now exercise pwd / current dir.
