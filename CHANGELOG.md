# Changelog

## 2026-12-06 — v0.2.1
- Catalogue expansion: +42 verified entries, 368 → 410 published entries, from 1,061 researched resources (the Productivity/Business/Documents/Design batch that arrived after v0.2.0). Biggest gains: Business 17 → 32, Productivity 11 → 23, Documents 10 → 20, Design 12 → 17. Duplicates of existing entries (penpot, excalidraw, inkscape) were dropped.
- Both catalogue targets now met: 410 published (300–500) and 1,061 researched (1,000+).
- Validation passes with 0 errors. Still untested — documentation-based assessment only.

## 2026-12-06 — v0.2.0
- Catalogue expansion: +236 verified entries, 132 → 368 published entries, from 940 researched resources. 19 categories, 82 Native Agent Skills, 55 MCP entries. New categories: Security (6) and Testing (5).
- All-agents compatibility: agents.json lists 28 agents (10 proprietary + 18 open-source: LangChain, LlamaIndex, CrewAI, Microsoft AutoGen, OpenHands, AutoGPT, MetaGPT, SmolAgents, Ollama, llama.cpp, vLLM, Hugging Face Transformers, Open Interpreter, Aider, Continue, Roo Code, Goose, OpenClaw). Explore gained an Agent filter; agent-guide.md documents MCP, native SKILL.md and plain API/JSON integration routes; MCP check_compatibility / resolve_project_requirements handle open-source agent names. Compatibility coverage: 258 of 368 entries carry specific verified compatibility; 110 say See official source (no agent support verified).
- Validation passes with 0 errors. Still untested — documentation-based assessment only; no stars, scores, downloads or test results claimed. See `research/RESEARCH_LOG.md` for the accepted/rejected lists.

## 2026-12-06 — v0.1.1 (local only, not yet pushed or deployed)
- Catalogue expansion: +59 verified entries, 73 → 132 published entries, from 154 researched resources (was 79). 17 categories, 38 Native Agent Skills, 15 MCP entries.
- Biggest gains in the thinnest categories: Video 2 → 9, Image 2 → 8, Documents 2 → 8, Browser 4 → 10, Computer-use 5 → 10, DevOps 5 → 12.
- Validation passes with 0 errors. Still untested — documentation-based assessment only; no stars, scores, downloads or test results claimed. See `research/RESEARCH_LOG.md` for the accepted/rejected lists.

## 2026-12-06 — v0.1.0
- Initial release: 73 verified entries from 79 researched resources, 17 categories, 38 Native Agent Skills, 13 MCP entries.
- AI-native resources, AI Skill Finder, comparison, Use with AI Agent / Copy Agent Prompt, corporate design system.
- MCP server implementation, GitHub Actions validation and maintenance workflows.
- Known limitation: no hands-on tests run; all entries documentation-based / Untested. Artifact builder unavailable in this environment; site built as hand-authored static files and deployed via GitHub Pages.
