## [1.0.0] - 2026-12-12

### Added
- Offline MVP now supports workspace summary compound: gathers system info + top files via execute_python, then injects into a formatted summary.md.
- New ready-to-run example `examples/ready_local_agent_v100.py` (scripted + `--repl`).
- Release polish for 1.0 milestone.

### Changed
- Version bump to 1.0.0.
- README, CONTRIBUTING, ROADMAP, STATUS and HN update refreshed.
- Offline demos now exercise workspace summary generation.

## [0.99.0] - 2026-12-11

### Added
- Offline MVP now supports quick audit compound: gathers system info, top files and git status via execute_python, then injects into a formatted audit.md.
- New ready-to-run example `examples/ready_local_agent_v099.py` (scripted + `--repl`).

### Changed
- Version bump to 0.99.0.
- README, CONTRIBUTING, ROADMAP, STATUS and HN update refreshed.
- Offline demos now exercise audit generation.
- Markdown report version string updated to v0.99.

## [0.98.0] - 2026-12-10

### Added
- Offline MVP now supports markdown report compound: gathers system info, datetime and workspace files via execute_python, then injects into a formatted report.md.
- New ready-to-run example `examples/ready_local_agent_v098.py` (scripted + `--repl`).

### Changed
- Version bump to 0.98.0.
- README, CONTRIBUTING, ROADMAP, STATUS and HN update refreshed.
- Offline demos now exercise report generation.

## [0.97.0] - 2026-12-09

### Added
- Offline MVP now supports JSON config compound (write pretty JSON + read-back, optional key extract).
- Offline MVP now supports line-count compound (`wc -l` + optional save with injection).
- New ready-to-run example `examples/ready_local_agent_v097.py` (scripted + `--repl`).
- Fixed syntax errors in offline intent router (python-script regex).

### Changed
- Version bump to 0.97.0.
- README, CONTRIBUTING, ROADMAP refreshed.
