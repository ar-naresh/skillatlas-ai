# MCP Server

Local implementation: `mcp/server.py` (Python stdlib only, JSON-RPC over stdio). Tools: search_skills, get_skill_details, compare_skills, recommend_skills, resolve_project_requirements, get_installation_instructions, check_compatibility, get_required_permissions. Run: `python3 mcp/server.py` and send one JSON object per line, e.g. `{"tool":"search_skills","arguments":{"query":"video"}}`. No hosted MCP endpoint is deployed on the static site; run it locally.

## Open-source agents

SkillAtlas is agent-agnostic. `check_compatibility` accepts proprietary agents (Claude Code, OpenAI Codex, Cursor, Gemini CLI, GitHub Copilot, Windsurf, VS Code) and open-source agents/models (LangChain, LlamaIndex, CrewAI, Microsoft AutoGen, OpenHands, AutoGPT, MetaGPT, SmolAgents, Ollama, llama.cpp, vLLM, Hugging Face Transformers, Open Interpreter, Aider, Continue, Roo Code, Goose, OpenClaw, Any MCP client). It returns `matches`/`verified` true only when the skill's compatibility field names that agent (or an alias) or a compatible route (MCP / SKILL.md / API / CLI). A non-match means the pairing is unverified — do not assume it works; check the official source.

`resolve_project_requirements` detects agent names in the requirements text (including open-source ones) and orders compatible skills first, keeping the rest below them. See `agent-guide.md` on the site for the three integration routes: MCP, native SKILL.md, and plain API/JSON.
