#!/usr/bin/env python3
"""
ready_local_agent_v200.py — polished ready-to-run demo for grok-local-agent-kit v2.0.0

Fully offline (no LLM required). Demonstrates:
- Intent routing
- Real tools (calculator, file ops, scaffolds)
- Compound plans with result injection
- Multi-step automation

Run:
    python examples/ready_local_agent_v200.py
"""

from __future__ import annotations

import sys
from pathlib import Path

# Ensure local package is importable when run from repo root
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from grok_local_agent_kit import create_agent, KitConfig


def main() -> None:
    print("=== grok-local-agent-kit Ready Local Agent (v2.0.0) ===")
    print("Mode: offline / scripted (no LLM required)")
    print()

    config = KitConfig()
    # Force offline mode for this demo
    agent = create_agent(config, offline=True)

    demos = [
        "What is 42 * 17?",
        "Calculate 2**10 and write the result to power.txt",
        "Create a Flask app named myflask",
        "Scaffold a simple FastAPI app named myapi",
        "List files in the current directory",
    ]

    for i, goal in enumerate(demos, 1):
        print(f"{i}. Goal: {goal}")
        try:
            result = agent.run(goal)
            print(f"   → {str(result)[:400]}...")
        except Exception as e:
            print(f"   → Error: {e}")
        print()

    print("Demo complete. Workspace artifacts may have been written under cwd.")
    print("Try also: python examples/chat_agent.py  (needs Ollama or LM Studio)")
    print("          python examples/automation_agent.py")


if __name__ == "__main__":
    main()
