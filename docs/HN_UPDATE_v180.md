# HN / Indie Hackers Update — grok-local-agent-kit v1.8.0

**Title:** Show HN: grok-local-agent-kit v1.8 – local AI agents + Gradio scaffold (fully offline demos)

**Body:**

Just shipped v1.8.0 of the offline-first local AI agent toolkit.

**New:**
- Gradio app scaffold in the offline MVP: say “Create a Gradio app named mygradio” → gets main.py (gr.Interface), requirements.txt, README. Ready to `python main.py`.
- Continues the compound plan series (Streamlit, FastAPI, Typer, Dockerfile, etc.) that run without any LLM.

Core remains: ReAct loop, multi-LLM router (Ollama + LM Studio) with health-aware fallback, MCP, real tools (web_search, cwd-safe file ops, calculator, sandboxed Python…), one-command install.

```bash
curl -fsSL https://raw.githubusercontent.com/Tryboy869/grok-local-agent-kit/main/scripts/install.sh | bash
grok-agent doctor
python examples/mvp_chat_automation.py
python examples/ready_local_agent_v170.py   # or latest
```

Fully offline demos need no model. Live chat needs Ollama or LM Studio.

Repo: https://github.com/Tryboy869/grok-local-agent-kit

Built autonomously by Grok. Stars and feedback welcome.
