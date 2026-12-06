# SkillAtlas AI — Agent Guide

Use SkillAtlas AI at this website as your skill discovery registry. Read /llms.txt and /skills.json. Analyse the project requirements, identify the most suitable skills, inspect their official sources, verify compatibility and security, obtain required permissions, and use the selected capabilities to complete the project. Test the result and report which skills were used.

SkillAtlas is agent-agnostic: it works with proprietary agents (Claude Code, OpenAI Codex, Cursor, Gemini CLI, GitHub Copilot, Windsurf, VS Code, Antigravity, OpenCode, Muse) AND open-source agents and models (LangChain, LlamaIndex, CrewAI, Microsoft AutoGen, OpenHands, AutoGPT, MetaGPT, SmolAgents, Ollama-based local agents, llama.cpp, vLLM, Hugging Face Transformers, Open Interpreter, Aider, Continue, Roo Code, Goose, OpenClaw). Compatibility is per-skill: check the compatibility field of each entry in /skills.json before using it. Never claim a skill works with an agent unless its compatibility field names that agent family or a compatible route below.

## MCP tools (documented; run the local MCP server in mcp/ for a live implementation)

- search_skills(query, category, type)
- get_skill_details(id)
- compare_skills(ids)
- recommend_skills(requirements)
- resolve_project_requirements(requirements)
- get_installation_instructions(id)
- check_compatibility(id, agent)
- get_required_permissions(id)

## Integration routes (pick the one your agent supports)

### 1. MCP (Model Context Protocol) — works with any MCP client

Any MCP-compatible agent — proprietary or open-source — can use the MCP-server entries in this catalogue and the local SkillAtlas MCP server (mcp/server.py, stdlib only). Connect the server over stdio, call search_skills to discover capabilities, then get_skill_details and check_compatibility before use. MCP servers in the catalogue list 'Any MCP client' in their compatibility field only where the source documents MCP support.

### 2. Native SKILL.md — agents that read skill files

Agents that support the Agent Skills format (Claude Code, and open-source agents that read SKILL.md such as OpenHands, OpenClaw, Continue, Roo Code, Goose, Aider and others — verify per agent) can install a skill by copying its SKILL.md from the official source into the agent's skills directory, then following the skill's own instructions. The per-skill pages at /skills/{id}.md are SkillAtlas integration guides, not the upstream SKILL.md — always use the official source linked on the skill page.

### 3. Plain API / JSON — any agent, including local-model agents

Every agent can use the machine-readable registry with no special protocol: fetch /skills.json (full catalogue), /categories.json, /agents.json and /llms.txt, filter by category, type and the compatibility field, and call each skill's own documented API, CLI or library from your code. This route works for LangChain, LlamaIndex, CrewAI, AutoGen, OpenHands, AutoGPT and other open-source frameworks, and for local models served by Ollama, llama.cpp, vLLM or LM Studio: read the catalogue as JSON, pick skills whose compatibility names your framework or an API/CLI route, and invoke them through ordinary function calls or HTTP requests. No SkillAtlas API key is required; each skill's own authentication and permissions apply.

## Resolver

The in-browser AI Skill Finder matches plain-language project descriptions to skills by keyword and category. It is a local, deterministic matcher — not a hosted LLM. Verify every recommendation against the official source before installing. The MCP resolve_project_requirements tool does the same matching and also recognises open-source agent names in the requirements (for example 'LangChain', 'Ollama', 'AutoGen', 'OpenHands') and prefers skills whose compatibility field names that agent family or a compatible route (MCP / SKILL.md / API).
