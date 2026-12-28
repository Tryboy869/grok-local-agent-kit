#!/usr/bin/env python3
"""
ready_local_agent_v240.py — ready-to-run demo for grok-local-agent-kit v2.4.0

Fully offline (no LLM required). Demonstrates:
- Intent routing for compound plans
- Real tools (calculator, file ops, scaffolds)
- Multi-step automation + new workspace bootstrap

Run:
    python examples/ready_local_agent_v240.py
"""

from __future__ import annotations

import sys
from pathlib import Path

# Ensure local package is importable when run from repo root
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from grok_local_agent_kit.offline import run_offline


def main() -> None:
    print("=== grok-local-agent-kit Ready Local Agent (v2.4.0) ===")
    print("Mode: offline / scripted (no LLM required)")
    print()

    workspace = Path.cwd() / "demo_workspace_v240"
    workspace.mkdir(exist_ok=True)

    demos = [
        "What is 42 * 17?",
        "Calculate 2**10 and write the result to power.txt",
        "Create a simple MCP echo server",
        "Scaffold a Typer CLI named mycli",
        "Create a basic project bootstrap (README.md + .gitignore + requirements.txt)",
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
    print("          grok-agent doctor")


if __name__ == "__main__":
    main()
