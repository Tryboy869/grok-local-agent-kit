#!/usr/bin/env python3
"""Ready-to-run offline demo for grok-local-agent-kit v2.8.0.

Demonstrates the new FastAPI agent chat endpoint scaffold + previous compound plans.
No LLM required.
"""

from pathlib import Path
from grok_local_agent_kit.offline import run_offline


def main() -> None:
    print("=== grok-local-agent-kit Ready Local Agent (v2.8.0) ===")
    print("Mode: offline / scripted (no LLM required)")
    root = Path("demo_workspace_v280")
    root.mkdir(exist_ok=True)

    goals = [
        "What is 42 * 17?",
        "Calculate 2**10 and write the result to power.txt",
        "Scaffold a FastAPI agent chat endpoint",
        "List files in the workspace",
    ]
    for i, goal in enumerate(goals, 1):
        print(f"{i}. Goal: {goal}")
        result = run_offline(goal, root)
        print(f"   → {result.strip()[:200]}")
        print()

    print("Demo complete. Check demo_workspace_v280/ for generated files.")
    print("New: main.py (FastAPI /chat endpoint using the local agent kit)")


if __name__ == "__main__":
    main()
