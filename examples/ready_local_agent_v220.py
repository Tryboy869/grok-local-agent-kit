#!/usr/bin/env python3
"""
ready_local_agent_v220.py — ready-to-run demo for grok-local-agent-kit v2.2.0

Fully offline (no LLM required). Demonstrates:
- Intent routing for compound plans
- Real tools (calculator, file ops, scaffolds including new Docker Compose FastAPI+Redis)
- Multi-step automation

Run:
    python examples/ready_local_agent_v220.py
"""

from __future__ import annotations

import sys
from pathlib import Path

# Ensure local package is importable when run from repo root
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from grok_local_agent_kit.offline import run_offline


def main() -> None:
    print("=== grok-local-agent-kit Ready Local Agent (v2.2.0) ===")
    print("Mode: offline / scripted (no LLM required)")
    print()

    workspace = Path.cwd() / "demo_workspace_v220"
    workspace.mkdir(exist_ok=True)

    demos = [
        "What is 42 * 17?",
        "Calculate 2**10 and write the result to power.txt",
        "Create a Typer CLI named mycli",
        "Create a Docker Compose setup for FastAPI and Redis named myapi",
        "Scaffold a Flask app named myflask",
        "List files in the current directory",
    ]

    for i, goal in enumerate(demos, 1):
        print(f"{i}. Goal: {goal}")
        try:
            result = run_offline(goal, workspace)
            print(f"   → {str(result)[:400]}...")
        except Exception as e:
            print(f"   → Error: {e}")
        print()

    print(f"Demo complete. Artifacts written under: {workspace.resolve()}")
    print("Try also: python examples/chat_agent.py  (needs Ollama or LM Studio)")
    print("          python examples/automation_agent.py")


if __name__ == "__main__":
    main()
