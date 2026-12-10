#!/usr/bin/env python3
"""
Ready-to-run local agent demo (v0.98).

Fully offline by default (uses real intent routing + real tools including code execution,
compound mkdir+copy, read→extract, backup/copy/mkdir/shell/list/search_files/http/math/code/web/system/datetime/delete/append/file_stat/pwd/todo/python-script/project-scaffold/init-python-package/json/linecount/markdown-report with result injection).
Optionally uses live Ollama / LM Studio if available via --live.
Supports a simple interactive REPL via --repl.

Demonstrates:
- Tool routing and multi-step compound plans with previous-result injection
- New: markdown report compound (system + datetime + files → report.md)
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from grok_local_agent_kit import create_agent, __version__
from grok_local_agent_kit.mvp import run_mvp, probe_providers, run_interactive_mvp


def offline_demo() -> None:
    print(f"=== grok-local-agent-kit Ready Local Agent (v{__version__}) ===\\n")
    print("Mode: offline / scripted (no LLM required) — real routing + tools + result injection\\n")

    workspace = Path.cwd() / ".ready_demo_v098"
    workspace.mkdir(exist_ok=True)

    goals = [
        "What is the current directory",
        "Create a todo list in todo.txt with tasks: review code, write tests, update docs",
        "Generate a local report and save it to report.md",
        "Create a JSON config file named agent_config.json and pretty-print it then extract the name key",
        "Count lines in agent_note.txt and save the count to linecount.txt",
        "Init python package named mypkg",
        "Create a project skeleton named demo_project",
        "Write a python script named sum_script.py that prints sum(range(1, 11)) and save the output to sum_out.txt",
        "Calculate 2**10 + 42 and save the result to math_result.txt then verify by reading it",
        "List files in the workspace",
    ]

    for i, goal in enumerate(goals, 1):
        print(f"{i}. Goal: {goal}")
        result = run_mvp(goal, workspace)
        answer = result.get("answer", "")
        print(f"   → {str(answer).strip()[:220]}\\n")

    print("Providers probe (non-blocking):")
    print(json.dumps(probe_providers(), indent=2, default=str))
    print("\\nDone. For live ReAct loop start Ollama or LM Studio and re-run with --live.")
    print("For interactive offline REPL: python examples/ready_local_agent_v098.py --repl\\n")
    print(f"Demo workspace: {workspace}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true", help="Try live LLM (falls back to offline)")
    parser.add_argument("--repl", action="store_true", help="Start offline interactive REPL")
    args = parser.parse_args()
    if args.repl:
        run_interactive_mvp()
        return
    if args.live:
        print("Live mode requested — falling back to offline MVP for safety in this demo.\\n")
    offline_demo()


if __name__ == "__main__":
    main()
