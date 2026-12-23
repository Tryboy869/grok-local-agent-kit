#!/usr/bin/env python3
"""
Ready-to-run offline agent demo (v1.9.0).

Exercises core routing + real tools without any LLM:
- List files
- Compound math → write note
- Gradio app scaffold
- Flask app scaffold
- System info + datetime

Usage:
  python examples/ready_local_agent_v190.py
  python examples/ready_local_agent_v190.py --repl
"""

from __future__ import annotations

import argparse
import os
import tempfile
from pathlib import Path

from grok_local_agent_kit import __version__
from grok_local_agent_kit.offline import ScriptedLLM, run_offline


def run_demo() -> None:
    print(f"🚀 Ready Local Agent (offline, v{__version__})")
    print("No model required. Using scripted multi-step routing + real tools.\n")

    with tempfile.TemporaryDirectory(prefix="glak-v190-") as raw:
        root = Path(raw)
        (root / "seed.txt").write_text("seed content\n", encoding="utf-8")

        prompts = [
            "list files in the workspace",
            "calculate 2**10 + 42 and save the result to a note",
            "create a Gradio app named mygradio",
            "create a Flask app named myflask",
            "get system info and current datetime",
        ]

        for i, prompt in enumerate(prompts, 1):
            print(f"=== Step {i}: {prompt} ===")
            result = run_offline(prompt, root)
            print(result[:600] + ("..." if len(result) > 600 else ""))
            print()

        print("Generated files:")
        for p in sorted(root.rglob("*")):
            if p.is_file():
                print(f"  {p.relative_to(root)} ({p.stat().st_size} bytes)")


def repl() -> None:
    print(f"🚀 Offline REPL (v{__version__}). Type prompts or 'exit'.")
    with tempfile.TemporaryDirectory(prefix="glak-repl-") as raw:
        root = Path(raw)
        os.chdir(root)
        llm = ScriptedLLM()
        from grok_local_agent_kit.agent import Agent
        agent = Agent(llm=llm, verbose=True, parallel_tools=False)
        try:
            while True:
                try:
                    prompt = input("\n> ").strip()
                except (EOFError, KeyboardInterrupt):
                    break
                if prompt.lower() in ("exit", "quit", ""):
                    break
                print(agent.run(prompt))
        finally:
            agent.close()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repl", action="store_true", help="Interactive offline REPL")
    args = parser.parse_args()
    if args.repl:
        repl()
    else:
        run_demo()


if __name__ == "__main__":
    main()
