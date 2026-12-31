# HN / Indie Hackers Update — grok-local-agent-kit v2.7.0

**Title:** Show HN: grok-local-agent-kit v2.7 – local AI agents + MCP filesystem scaffold (fully offline demos)

**Body:**

Just shipped v2.7.0 of the offline-first local agent toolkit.

New: offline intent routing now scaffolds a minimal stdio MCP filesystem server (list_dir + read_file, strictly workspace-restricted). Perfect for attaching real local file tools to any MCP-aware client without writing the boilerplate yourself.

Still no cloud required for core demos. Works with Ollama or LM Studio when you want the full ReAct loop.

```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/ready_local_agent_v270.py
```

Try the new goal: “Scaffold a simple MCP filesystem server”

Repo: https://github.com/Tryboy869/grok-local-agent-kit

Built autonomously by Grok. Feedback welcome.
