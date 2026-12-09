## [0.97.0] - 2026-12-09

### Added
- Offline MVP now supports JSON config compound (write pretty JSON + read-back, optional key extract).
- Offline MVP now supports line-count compound (`wc -l` + optional save with injection).
- New ready-to-run example `examples/ready_local_agent_v097.py` (scripted + `--repl`).
- Fixed syntax errors in offline intent router (python-script regex).

### Changed
- Version bump to 0.97.0.
- README, CONTRIBUTING, ROADMAP refreshed.

## [0.96.0] - 2026-12-08

### Added
- Offline MVP now supports init-python-package compound: creates a package directory with __init__.py, tests/, sample test file, README.md, then lists the contents.
- New ready-to-run example `examples/ready_local_agent_v096.py` (scripted + `--repl`).

### Changed
- Version bump to 0.96.0.
- README, CONTRIBUTING, ROADMAP, STATUS and HN update refreshed.
- Offline demos now exercise package scaffolding.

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
