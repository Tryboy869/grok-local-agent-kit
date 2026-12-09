#!/usr/bin/env python3
"""
Ready-to-run local agent demo (v0.97).

Fully offline by default (uses real intent routing + real tools including code execution,
compound mkdir+copy, read→extract, backup/copy/mkdir/shell/list/search_files/http/math/code/web/system/datetime/delete/append/file_stat/pwd/todo/python-script/project-scaffold/init-python-package with result injection).
Optionally uses live Ollama / LM Studio if available via --live.
Supports a simple interactive REPL via --repl.

Demonstrates:
- Tool routing (calculator, datetime, system info, file ops, mkdir, copy_file, move_file, delete_file, append_file, file_stat, web search fallback, http_get, sandboxed Python, list_files, search_files, restricted shell, read_file, pwd, todo list, python script, project scaffold, init python package)
- Multi-step compound plans with previous-result injection
- Write-then-list / read verification
- Multi-LLM ready (falls back gracefully)
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from grok_local_agent_kit import create_agent, __version__
from grok_local_agent_kit.mvp import run_mvp, probe_providers, run_interactive_mvp


def offline_demo() -> None:
    print(f"=== grok-local-agent-kit Ready Local Agent (v{__version__}) ===\n")
    print("Mode: offline / scripted (no LLM required) — real routing + tools + result injection\n")

    workspace = Path.cwd() / ".ready_demo_v097"
    workspace.mkdir(exist_ok=True)

    goals = [
        "What is the current directory",
        "Create a todo list in todo.txt with tasks: review code, write tests, update docs",
        "Create directory archive and copy source_note.txt into it",
        "Read agent_note.txt and save an extract to extract_note.txt",
        "Backup agent_note.txt to backup_note.txt",
        "Write a note saying Hello v0.97 to agent_note.txt then get its file stats and save them to stat_note.txt",
        "Write a temporary note to temp_note.txt then delete it",
        "Create a base note in append_note.txt and append extra text to it",
        "Create a note saying Hello v0.97 and save to source_note.txt then copy it to copied_note.txt",
        "Create directory notes and save a welcome note to welcome.txt inside it",
        "Move old_note.txt to moved_note.txt",
        "Run command: echo Hello from shell agent and save the output to shell_note.txt",
        "List files in the workspace and save the listing to listing.txt",
        "Search files for 'def' and save the results to searchfiles_note.txt",
        "Fetch https://example.com and save the content to http_note.txt",
        "Calculate 2**10 + 42 and save the result to math_result.txt then verify by reading it",
        "Show system info and save it to system_note.txt",
        "What is the current time and save it to time_note.txt",
        "Calculate sqrt(144) + 10",
        "Run code: print(sum(range(1, 11)))",
        "Run code print(sum(range(1, 11))) and save the result to sum_result.txt",
        "Search for local AI agents and save the results to search_note.txt",
        "Write a note saying Hello from ready local agent v0.97 to agent_note.txt",
        "Write a python script named sum_script.py that prints sum(range(1, 11)) and save the output to sum_out.txt",
        "Create a project skeleton named demo_project",
        "Init python package named mypkg",
        "Create a JSON config file named agent_config.json and pretty-print it then extract the name key",
        "Count lines in agent_note.txt and save the count to linecount.txt",
        "List files in the workspace",
    ]

    for i, goal in enumerate(goals, 1):
        print(f"{i}. Goal: {goal}")
        result = run_mvp(goal, workspace)
        answer = result.get("answer", "")
        print(f"   → {str(answer).strip()[:220]}\n")

    print("Providers probe (non-blocking):")
    print(json.dumps(probe_providers(), indent=2, default=str))
    print("\nDone. For live ReAct loop start Ollama or LM Studio and re-run with --live.")
    print("For interactive offline REPL: python examples/ready_local_agent_v097.py --repl\n")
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
        print("Live mode requested — falling back to offline MVP for safety in this demo.\n")
    offline_demo()


if __name__ == "__main__":
    main()
