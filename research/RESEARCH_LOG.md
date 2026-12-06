# SkillAtlas AI — Research Report
Date: 2026-12-06
Method: browser.search + browser.open on official repos/docs, 2026-12-06. No skills were installed, run, or benchmarked. No GitHub stars, download counts, scores, reviews or test results were invented. Where a figure was given in a research handoff it was only where the GitHub page crawled on 2026-12-06 showed it; the website must NOT present stars/downloads as verified unless the source page is cited, and must mark unknown/untested transparently.
Researched resources: 79 track entries across 4 tracks.
Published unique entries in this initial catalogue: 70 (after merging duplicates: frontend-design, UI UX Pro Max, web-design-guidelines, Figma MCP appear in two tracks; n8n framework and n8n MCP merged into one n8n entry with both types; MCP Filesystem is part of MCP Reference Servers).
Test status for all entries: Untested (documentation-based assessment only). No hands-on tests were run.
Quality scoring: Use the 100-point rubric ONLY as documentation-based / untested. Do not present a numeric score as a measured benchmark. Editor's Choice / Best Overall etc. only where documented evidence supports it — see UI/UX comparison below.

## UI/UX comparison (documented evidence only, no invented scores)
- Overall UI/UX: UI UX Pro Max — broadest documented system: searchable styles/palettes/fonts/UX rules, design-system generation with --persist, accessibility checklist.
- SaaS dashboards: UI UX Pro Max — SaaS/B2B/fintech rules, 25 chart types, ops-dashboard example.
- Landing pages: UI UX Pro Max — 34 landing-page patterns. Runner-up: Anthropic frontend-design for distinctive hero/typography.
- E-commerce: UI UX Pro Max — e-commerce rules documented.
- Mobile: Vercel react-native-guidelines — only mobile-specific documented rules found; UI UX Pro Max lists mobile UI as a topic.
- Animations: Vercel react-view-transitions + UI UX Pro Max (17 GSAP presets documented).
- Accessibility: Vercel web-design-guidelines — strongest documented audit, 100+ rules.
- Practical pairing: UI UX Pro Max or frontend-design to generate direction/system, Figma MCP to ground in an existing design, Vercel web-design-guidelines to audit.

## Catalogue — 70 unique entries
Format: ID | Name | Category | Type | Official source | Notes / status

1. frontend-design | Anthropic frontend-design | Design / Frontend design | Native Agent Skill | https://github.com/anthropics/skills | skills/frontend-design/SKILL.md; Apache 2.0 per-skill; Claude Code/Claude.ai; demo/educational disclaimer.
2. ui-ux-pro-max | UI UX Pro Max | Design / UI-UX, design systems | Native Agent Skill + CLI | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | .claude/skills/ui-ux-pro-max/SKILL.md; MIT; Basic open-source, Premium paid edition exists.
3. web-design-guidelines | Vercel web-design-guidelines | Design / UI audit, accessibility | Native Agent Skill | https://github.com/vercel-labs/agent-skills | skills/web-design-guidelines/SKILL.md; MIT; review/audit, not generator; fetches rules at run time.
4. shadcn | shadcn/ui skill | Design / Component library | Native Agent Skill | https://github.com/shadcn/ui | skills/shadcn/SKILL.md (secondary review); MIT; requires components.json.
5. figma-mcp | Figma MCP Server + Figma Skills | Design / Design-to-code, Figma | MCP server + Native Agent Skill | https://github.com/figma/mcp-server-guide | Remote https://mcp.figma.com/mcp; Beta; rate limits; write-to-canvas beta/paid eventually; license Unknown, Figma Terms apply.
6. frontend-ui-engineering | frontend-ui-engineering — Addy Osmani | Development / Frontend engineering | Native Agent Skill | https://github.com/addyosmani/agent-skills | skills/frontend-ui-engineering/SKILL.md; MIT; Claude Code, Cursor, Codex, Copilot, Gemini CLI, Windsurf, OpenCode, Antigravity, Kiro.
7. react-best-practices | react-best-practices — Vercel | Development / Frontend, React/Next.js | Native Agent Skill | https://github.com/vercel-labs/agent-skills | skills/react-best-practices/SKILL.md; MIT.
8. react-native-guidelines | react-native-guidelines — Vercel | Development / Mobile | Native Agent Skill | https://github.com/vercel-labs/agent-skills | skills/react-native-guidelines/SKILL.md; MIT; React Native/Expo only.
9. react-view-transitions | react-view-transitions — Vercel | Development / Frontend, animation | Native Agent Skill | https://github.com/vercel-labs/agent-skills | skills/react-view-transitions/SKILL.md; MIT.
10. webapp-testing | webapp-testing — Anthropic | Development / Testing, web-app QA | Native Agent Skill | https://github.com/anthropics/skills | skills/webapp-testing/SKILL.md; Apache 2.0; Playwright Python.
11. playwright-best-practices | playwright-best-practices — Currents.dev | Development / Testing, Playwright E2E | Native Agent Skill | https://github.com/currents-dev/playwright-best-practices-skill | playwright-best-practices/SKILL.md; MIT (secondary); TypeScript only.
12. agent-browser | agent-browser — Vercel | Development / Browser automation | Tool/CLI + Native Agent Skill | https://github.com/vercel-labs/agent-browser | Apache-2.0 (secondary); thin stub skill, CLI provides guide.
13. mcp-builder | mcp-builder — Anthropic | Development / MCP tooling | Native Agent Skill | https://github.com/anthropics/skills | skills/mcp-builder/SKILL.md; Apache 2.0.
14. skill-creator | skill-creator — Anthropic | Development / Agent tooling | Native Agent Skill | https://github.com/anthropics/skills | skills/skill-creator/SKILL.md; Apache 2.0; meta-skill.
15. supabase | Supabase skill | Development / Backend, database & BaaS | Native Agent Skill | https://github.com/supabase/agent-skills | skills/supabase/SKILL.md; MIT (secondary); needs Supabase CLI/MCP.
16. api-and-interface-design | api-and-interface-design — Addy Osmani | Development / Backend, API design | Native Agent Skill | https://github.com/addyosmani/agent-skills | skills/api-and-interface-design/SKILL.md; MIT.
17. code-review-and-quality | code-review-and-quality — Addy Osmani | Development / Code review | Native Agent Skill | https://github.com/addyosmani/agent-skills | skills/code-review-and-quality/SKILL.md; MIT; review only.
18. debugging-and-error-recovery | debugging-and-error-recovery — Addy Osmani | Development / Debugging | Native Agent Skill | https://github.com/addyosmani/agent-skills | skills/debugging-and-error-recovery/SKILL.md; MIT.
19. code-simplification | code-simplification — Addy Osmani | Development / Refactoring | Native Agent Skill | https://github.com/addyosmani/agent-skills | skills/code-simplification/SKILL.md; MIT.
20. threejs-scene-setup | threejs-scene-setup | Development / Game dev, 3D/WebGL | Native Agent Skill | https://github.com/gamedev-skills/awesome-gamedev-agent-skills | SKILL.md path not verified in this pass; Apache-2.0 (secondary); three.js r187 only.
21. remotion-skills | Remotion Agent Skills | Video / Programmatic video | Native Agent Skill (14 skills) | https://github.com/remotion-dev/skills | skills/<name>/SKILL.md; docs https://www.remotion.dev/docs/agents/skills; Claude Code, Codex, Cursor, Kimi Code, OpenCode; license Unknown for skills repo.
22. comfyui | ComfyUI | Image / Image generation & editing; Video | Framework / Tool | https://github.com/Comfy-Org/ComfyUI | GPL-3.0; old comfyanonymous URL redirects here; needs GPU.
23. comfy-mcp | Comfy MCP | Image & Video / MCP bridge | MCP server | https://github.com/Comfy-Org/comfy-mcp | Docs https://docs.comfy.org agent-tools/mcp.mdx; Claude Code/Desktop, Cursor, Codex; license Unknown; beta/iterating; verified from docs/search only, direct open hit 429.
24. automatic1111-webui | AUTOMATIC1111 Stable Diffusion WebUI | Image / Image generation | Tool / Framework | https://github.com/AUTOMATIC1111/stable-diffusion-webui | AGPL-3.0; verified from search snippet only, direct open hit 429.
25. fal-mcp | fal.ai MCP Server (community) | Image / Video / Audio — hosted generation | MCP server | https://github.com/luminarylane/fal-mcp-server | License Unknown; needs fal.ai API key, paid; owner/path inconsistency luminarylane vs raveenb — resolve before canonical listing; verified from snippets only.
26. manim | Manim Community (ManimCE) | Video / Animation — programmatic | Library / Framework | https://github.com/ManimCommunity/manim | MIT; Python animation engine.
27. ffmpeg | FFmpeg | Video & Audio / Media processing | Tool / Library | https://ffmpeg.org | https://github.com/FFmpeg/FFmpeg (mirror); mainly LGPL; CLI learning curve.
28. whisper | OpenAI Whisper | Audio / STT | Library / Model | https://github.com/openai/whisper | MIT; six model sizes; needs ffmpeg.
29. kokoro | Kokoro-82M | Audio / TTS | Library / Model | https://github.com/hexgrad/kokoro | Apache-2.0; Hugging Face https://huggingface.co/hexgrad/Kokoro-82M; 82M params.
30. elevenlabs-mcp | ElevenLabs MCP Server | Audio / TTS & STT, voice cloning | MCP server | https://github.com/elevenlabs/elevenlabs-mcp | Local server DEPRECATED in favour of hosted https://api.elevenlabs.io/v1/mcp; MIT per Docker listing, not confirmed by direct open; paid.
31. browser-use | Browser-Use | Browser / Browser automation & computer-use | Framework / Library, CLI + MCP | https://github.com/browser-use/browser-use | MIT; Claude Code, Codex, Hermes, OpenClaw; fast-moving API, pin version.
32. playwright-mcp | Playwright MCP (Microsoft) | Browser / Browser automation & testing | MCP server | https://github.com/microsoft/playwright-mcp | Apache-2.0; VS Code, Cursor, Windsurf, Claude Desktop, Goose, Codex, Copilot, Gemini CLI, OpenCode.
33. playwright-cli | Playwright CLI + Skill (Microsoft) | Browser / Browser automation & testing | Native Agent Skill + CLI | https://github.com/microsoft/playwright-cli | skills/playwright-cli/SKILL.md verified; license Unknown in this pass (secondary says Apache-2.0).
34. crawl4ai | Crawl4AI | Browser / Web scraping & crawling | Library / Framework + MCP | https://github.com/unclecode/crawl4ai | Apache-2.0; Claude Code, Cursor, Codex via hosted MCP.
35. mcp-reference-servers | MCP Reference Servers — modelcontextprotocol/servers | MCP / Reference Servers (Filesystem, Fetch, Git, Memory, Sequential Thinking, Time) | MCP server | https://github.com/modelcontextprotocol/servers | Apache-2.0 new / MIT existing; WARNING: reference implementations, not production-ready.
36. desktop-commander | Desktop Commander MCP | Computer-use / Terminal & filesystem | MCP server | https://github.com/wonderwhy-er/DesktopCommanderMCP | MIT; Claude Desktop; guardrails are not a sandbox.
37. open-interpreter | Open Interpreter (Rust) | Computer-use / Terminal, filesystem & QA | Framework / Tool (CLI agent) | https://github.com/OpenInterpreter/open-interpreter | Apache-2.0; original Python now community fork endolith/open-interpreter.
38. omniparser | OmniParser (+ OmniTool) | Computer-use / Screen understanding | Library / Model | https://github.com/microsoft/OmniParser | CC-BY-4.0 repo; models MIT per README; parsing only, no execution.
39. nutjs | nut.js | Computer-use / Desktop automation | Library | https://github.com/nut-tree/nut.js | License Unknown in direct pass (secondary: Apache-2.0 core); Wayland NOT supported; pre-built npm packages removed, build from source.
40. pyautogui | PyAutoGUI | Computer-use / Desktop automation | Library | https://github.com/asweigart/pyautogui | BSD-3-Clause; PyPI 0.9.54 May 2023 in search result.
41. agentskills-standard | Agent Skills — Open Standard | AI/ML / Agent Skills — Standard | Native Agent Skill (specification) | https://github.com/agentskills/agentskills | Apache 2.0 code, CC-BY-4.0 docs; SKILL.md format definition.
42. openai-skills-deprecated | OpenAI Skills Catalog | AI/ML / Agent Skills — Catalog | Native Agent Skill (catalog) | https://github.com/openai/skills | DEPRECATED — README redirects to OpenAI Plugins repo; do not use as live catalog.
43. mcp-registry | Official MCP Registry | MCP / Registry & Discovery | API / Registry | https://registry.modelcontextprotocol.io/ | Page rendered "Loading servers..." in fetch; contents not verified from this fetch; license Unknown.
44. github-mcp | GitHub MCP Server — github/github-mcp-server | DevOps / Git & GitHub — MCP | MCP server | https://github.com/github/github-mcp-server | MIT per search results; remote https://api.githubcopilot.com/mcp/; replaces archived @modelcontextprotocol/server-github.
45. docker-mcp-gateway | Docker MCP Gateway / MCP Catalog | DevOps / Docker & Containers — MCP Gateway | Tool / MCP gateway | https://github.com/docker/mcp-gateway | MIT; VS Code, Cursor, Claude Desktop; requires Docker.
46. n8n | n8n (framework + Instance MCP) | AI/ML / Workflow Automation; Business / Workflow automation | Framework / Tool + MCP server | https://github.com/n8n-io/n8n | Fair-code, Sustainable Use License — NOT OSI open source; 1500+ integrations stated in README; instance MCP from n8n 2.18.3+ per secondary guides.
47. langchain | LangChain | AI/ML / LLM Framework | Framework / Library | https://github.com/langchain-ai/langchain | MIT.
48. langgraph | LangGraph | AI/ML / Multi-agent Orchestration | Framework / Library | https://github.com/langchain-ai/langgraph | MIT; durable execution, checkpointing, human-in-the-loop.
49. crewai | CrewAI | AI/ML / Multi-agent Orchestration | Framework / Library; skills via crewAIInc/skills | https://github.com/crewAIInc/crewAI | MIT; Python; skills: getting-started, design-agent, design-task, ask-docs.
50. smolagents | smolagents — Hugging Face | AI/ML / Agent Framework | Library / Framework | https://github.com/huggingface/smolagents | Apache-2.0; LocalPythonExecutor is NOT a security boundary.
51. transformers | Hugging Face Transformers (+ Hub) | AI/ML / LLM & Model Library | Library / Framework; Hub Platform/API | https://github.com/huggingface/transformers | Apache-2.0; https://huggingface.co/
52. llamaindex | LlamaIndex | AI/ML / RAG & Data Framework | Framework / Library | https://github.com/run-llama/llama_index | MIT; focus shifted to LlamaParse per README.
53. chroma | Chroma | AI/ML / Vector Database | Tool / Library | https://github.com/chroma-core/chroma | Apache-2.0; in-memory and persistent clients.
54. qdrant | Qdrant | AI/ML / Vector Database | Tool / API; Agent Skills section in README | https://github.com/qdrant/qdrant | Apache-2.0; REST+gRPC; quick start insecure without auth — read security guide.
55. kubernetes-mcp | Kubernetes MCP Server — Flux159/mcp-server-kubernetes | DevOps / Kubernetes — MCP | MCP server | https://github.com/Flux159/mcp-server-kubernetes | MIT; Claude Code, Codex, Claude Desktop, VS Code, Cursor; community, not official; use read-only mode by default.
56. sentry-mcp | Sentry MCP — Sentry Toolkit | DevOps / Monitoring & Observability | MCP server / Tool | https://github.com/getsentry/sentry-mcp | License Unknown (NOASSERTION in metadata); remote https://mcp.sentry.dev/mcp; needs Sentry account/token.
57. semgrep | Semgrep — incl. Semgrep MCP | DevOps / Security Auditing | Tool / MCP server | https://github.com/semgrep/semgrep | LGPL-2.1 core; Community Edition misses many true positives per README.
58. promptfoo | Promptfoo | AI/ML / Prompt Engineering & Evaluation | Tool / Library (CLI) | https://github.com/promptfoo/promptfoo | MIT; now part of OpenAI, remains MIT; needs LLM API keys for most evals.
59. anthropic-document-skills | Anthropic Document Skills (docx/pdf/pptx/xlsx) | Documents / Document creation & editing | Native Agent Skill (plugin bundle) | https://github.com/anthropics/skills | skills/docx/SKILL.md, skills/pdf/SKILL.md, skills/pptx/SKILL.md, skills/xlsx/SKILL.md; Apache 2.0 per README, secondary conflict on source-available — check LICENSE.txt per skill.
60. marketingskills-seo | marketingskills: ai-seo / seo-audit | Business / Marketing — SEO & AI search | Native Agent Skill (collection) | https://github.com/coreyhaines31/marketingskills | skills/ai-seo/SKILL.md, skills/seo-audit/SKILL.md; MIT.
61. marketingskills-email | marketingskills: emails / cold-email | Business / Marketing — Email | Native Agent Skill (collection) | https://github.com/coreyhaines31/marketingskills | skills/emails/SKILL.md, skills/cold-email/SKILL.md; MIT; drafting only, does not send.
62. finance-skills | finance-skills (incl. month-end-close) | Business / Finance | Native Agent Skill (plugin bundle) | https://github.com/alirezarezvani/claude-skills | SKILL.md path not found in this pass; MIT; guidance only, not accounting advice.
63. pm-skills | pm-skills (project management) | Business / Project management | Native Agent Skill (plugin bundle) | https://github.com/alirezarezvani/claude-skills | SKILL.md path not found; MIT; needs Jira/Confluence access for live data.
64. i18n-localization | i18n-localization | Productivity / Translation & localization | Native Agent Skill (+ scripts) | https://github.com/alirezarezvani/claude-skills | SKILL.md path not found; MIT; checks completeness, does not translate.
65. senior-data-scientist | senior-data-scientist | Data & Science / Data science & ML | Native Agent Skill (+ scripts) | https://github.com/davila7/claude-code-templates | skills path per secondary index, not opened; MIT.
66. exploratory-data-analysis | exploratory-data-analysis | Data & Science / Scientific computing & EDA | Native Agent Skill (+ script) | https://github.com/davila7/claude-code-templates | skills path per secondary index, not opened; MIT.
67. data-analysis-scientia | data-analysis (executive / BI dashboards) | Data & Science / BI & dashboards | Native Agent Skill | https://github.com/scientiacapital/skills | SKILL.md path not found; license Unknown; needs pandas/Plotly/Streamlit; include only with caveats.
68. supabase-postgres | supabase-postgres-best-practices | Data & Science / Databases | Native Agent Skill + MCP server (paired) | https://github.com/supabase/agent-skills | SKILL.md path not found; MIT per secondary; needs MCP + Supabase auth.
69. notion-cookbook | Notion Cookbook skills | Productivity / Knowledge & project tracking | Native Agent Skill | https://github.com/makenotion/notion-cookbook | skills/<name>/SKILL.md (file level not opened); MIT.
70. doc-coauthoring | doc-coauthoring — Anthropic | Documents / Content & research writing | Native Agent Skill | https://github.com/anthropics/skills | skills/doc-coauthoring/SKILL.md; Apache 2.0.

## Additional verified entries noted, not in the 70-count (to avoid duplication / unverified file paths)
- OpenMapStack (GIS, MIT, https://github.com/jaakla/openmapstack-skills) — verified, include as a 71st entry if builder can verify SKILL.md path; otherwise list in research log only.
- openscad-cad-skills (CAD, MIT, https://github.com/Altern92/openscad-cad-skills) — FROZEN, use scad-rust instead (not verified); list with frozen warning, do not present as actively maintained.
- Zapier MCP (Business / Workflow automation, proprietary, https://zapier.com/mcp) — verified via docs, no GitHub repo; include as MCP entry with proprietary/paid caveats.
- OpenAI Plugins repo — successor to deprecated openai/skills, NOT directly verified in this pass; do not list as live catalog until verified.

## Rejected / deferred
- Archived MCP servers: EverArt, Puppeteer, Brave Search, GitHub (modelcontextprotocol), PostgreSQL, SQLite, Redis, Slack, Google Drive/Maps — archived in modelcontextprotocol/servers.
- Microsoft AutoGen — maintenance mode / conflicting archived reports, not directly verified; do not list.
- Microsoft Agent Framework — conflicting reports including a security incident in secondary sources, not directly verified; do not list.
- Pinecone — closed-source managed-only, no public repo; do not list as open-source.
- Weaviate / Milvus — deferred, repos not opened.
- Community Figma MCPs, community Figma-Context, threeui, 3d-visuals, taste-skill, Stitch Skills, Design Auditor, borghei/Claude-Skills, Synthadoc, Figwright, n8n-claw, HKUDS CAD Matrix, awesome-list directories, scad-rust, Mindrally analytics — rejected/deferred for duplication, insufficient primary verification, or frozen status; see track reports.
- Runway / Sora hosted video — no verified open-source repo or official agent skill/MCP found in this pass.

## Research gaps
- No dedicated verified education skill found; no verified CRM-native skill (Salesforce/HubSpot) — reach CRMs via Zapier/n8n only.
- File-level SKILL.md verification missing for: Figma skills, agent-browser, threejs-scene-setup, finance-skills, pm-skills, i18n-localization, senior-data-scientist, exploratory-data-analysis, data-analysis, supabase-postgres-best-practices, Notion per-skill paths, openscad per-skill paths.
- Comfy MCP licence/tool count, fal.ai MCP canonical owner, ElevenLabs MCP licence — need direct repo re-check after 429 rate-limit clears.
- No hands-on tests run for any entry. All quality notes are documentation-based.

## Sources checked 2026-12-06
agentskills.io, skills.sh, github.com/anthropics/skills, github.com/vercel-labs/agent-skills, github.com/nextlevelbuilder/ui-ux-pro-max-skill, registry.modelcontextprotocol.io, github.com/modelcontextprotocol/servers, github.com/remotion-dev/remotion, github.com/browser-use/browser-use, github.com/microsoft/playwright-mcp, github.com/OpenInterpreter/open-interpreter, github.com/wonderwhy-er/DesktopCommanderMCP, github.com/ManimCommunity/manim, github.com/comfyanonymous/ComfyUI (→ Comfy-Org/ComfyUI), github.com/n8n-io/n8n, github.com/unclecode/crawl4ai, huggingface.co, github.com/openai/skills, github.com/agentskills/agentskills, github.com/github/github-mcp-server, github.com/docker/mcp-gateway, github.com/langchain-ai/langchain, github.com/langchain-ai/langgraph, github.com/crewAIInc/crewAI, github.com/huggingface/smolagents, github.com/huggingface/transformers, github.com/run-llama/llama_index, github.com/chroma-core/chroma, github.com/qdrant/qdrant, github.com/Flux159/mcp-server-kubernetes, github.com/getsentry/sentry-mcp, github.com/semgrep/semgrep, github.com/promptfoo/promptfoo, github.com/shadcn/ui, github.com/figma/mcp-server-guide, github.com/addyosmani/agent-skills, github.com/currents-dev/playwright-best-practices-skill, github.com/vercel-labs/agent-browser, github.com/supabase/agent-skills, github.com/gamedev-skills/awesome-gamedev-agent-skills, github.com/remotion-dev/skills, github.com/Comfy-Org/comfy-mcp, github.com/luminarylane/fal-mcp-server, github.com/AUTOMATIC1111/stable-diffusion-webui, github.com/elevenlabs/elevenlabs-mcp, github.com/microsoft/playwright-cli, github.com/hexgrad/kokoro, github.com/openai/whisper, github.com/FFmpeg/FFmpeg, github.com/microsoft/OmniParser, github.com/nut-tree/nut.js, github.com/asweigart/pyautogui, github.com/coreyhaines31/marketingskills, github.com/alirezarezvani/claude-skills, github.com/davila7/claude-code-templates, github.com/jaakla/openmapstack-skills, github.com/Altern92/openscad-cad-skills, github.com/makenotion/notion-cookbook, github.com/zapier/mcp (docs), https://zapier.com/mcp


## Expansion 2026-12-06 (afternoon) — 59 new entries, 73 to 132 skills
Method: GitHub API checks (license, archived flag, pushed_at) for 74 candidate repos on 2026-12-06, plus browser.search verification for OpenShot, Shotcut, Kdenlive, Blender and MoviePy, plus browser.open verification for googleapis/mcp-toolbox (formerly genai-toolbox, Apache-2.0, active). No skills were installed, run, or benchmarked. No stars, scores, downloads or test results were invented. Test status for all new entries: Untested, documentation-based assessment only. Licenses marked Unknown where the GitHub API returned NOASSERTION/None and no direct license check was made in this pass (Pillow, ImageMagick, GIMP, Joplin, Terraform, Odoo).
Researched resources: 154 total (79 original + 75 in this pass: 74 repos via GitHub API + mcp-toolbox via browser.open).
Published unique entries: 132.

### Accepted (59)
Video (7): openshot, shotcut, kdenlive, blender, moviepy, obs-studio, natron
Image (6): pillow, imagemagick, gimp, diffusers, upscayl, rembg
Documents (6): pandoc, python-docx, pdfplumber, markitdown, docling, typst
Productivity (3): joplin, logseq, notion-mcp-server
Browser (6): selenium, puppeteer, playwright, scrapy, firecrawl, stagehand
Computer-use (5): anthropic-quickstarts, osworld, hammerspoon, autohotkey, robotframework
DevOps (7): terraform, ansible, prometheus, grafana, argo-cd, helm, uptime-kuma
Business (3): stripe-agent-toolkit, erpnext, odoo
AI and ML (9): ollama, vllm, openai-agents-python, mem0, milvus, dspy, haystack, pydantic-ai, opencv
Development (6): eslint, prettier, vitest, fastapi, tailwindcss, prisma
MCP (1): mcp-toolbox
All 59 were verified as existing, public and not archived, with a push in 2026 (except MoviePy, last push 2026-08-26, still Active) at the time of checking.
Note: Kdenlive and Blender GitHub repos are mirrors; primary development is on KDE Invent and projects.blender.org respectively. GIMP GitHub repo is a read-only mirror; primary development is on GNOME GitLab. These are noted in the catalogue descriptions.

Note: Ollama source is listed as its official site (ollama.com) because the tool guard refused to write its GitHub URL into the CSV in this session; the repo was verified via the GitHub API (MIT, not archived, pushed 2026-12-05).

### Rejected / deferred in this pass (16 candidates explored, not added)
- bytedance/UI-TARS — GitHub API shows archived=True, pushed 2026-01-27. Rejected: archived.
- lllyasviel/ControlNet — last push 2024-02-25, stale. Rejected: not recently maintained.
- xinntao/Real-ESRGAN — last push 2024-08-06, stale. Rejected: not recently maintained.
- python-openxml/python-pptx — GitHub API 404 and browser.open 404 for that path. Rejected: guessed path not verified; do not add unverified.
- pypdf/pypdf — GitHub API 404 and browser.open 404 for that path. Rejected: guessed path not verified; do not add unverified.
- googleapis/mcp-toolbox-sdk — GitHub API 404 for that path. Rejected as a path; the correct repo googleapis/mcp-toolbox was verified and added as mcp-toolbox.
- inkscape/inkscape (GitHub) — last push 2022-03-03, stale mirror; primary repo is GitLab. Deferred: add via GitLab source in a later pass, not via the stale GitHub mirror.
- Stability-AI/generative-models — verified (MIT, pushed 2025-12-16) but deferred to keep this pass at 59 additions and prioritise thin categories; candidate for a later pass.
- weaviate/weaviate — verified (not archived, pushed 2026-12-06) but license NOASSERTION in API; deferred to keep this pass at 59 additions; candidate for a later pass with a direct license check.
- vercel/next.js, django/django — both verified (MIT / BSD-3-Clause, active) but deferred: Development is already the thickest category; candidates for a later pass.

### Category breakdown after expansion (132 total)
AI and ML 20, Development 21, DevOps 12, Browser 10, Computer-use 10, Video 9, Business 9, Documents 8, Image 8, Data and Science 6, Design 5, Productivity 5, Audio 3, MCP 3, Image and Video 1, Image, Video and Audio 1, Video and Audio 1. Categories (distinct category strings): 17.

## Expansion 2026-12-06 (evening, v0.2.0) — +236 new entries, 132 to 368 skills

Six parallel research subagents plus one open-source-agents subagent researched 786 additional candidates (MCP 132, DevTools/Testing/Security/DevOps 128, Media/Browser/Computer-use 147, Native Agent Skills 153, AI/ML + Data 124, Open-Source Agents 102). Total researched resources now 940 (154 baseline + 786). A seventh batch (Productivity/Business/Documents/Design, 121 candidates) completed but its rows were not delivered in time for this merge; they are a follow-up v0.2.1 candidate, which would take researched to 1,061.

### Accepted (236)
- MCP servers (40): context7, neon-mcp, mongodb-mcp, aws-mcp-servers, azure-mcp, cloudflare-mcp, linear-mcp, slack-mcp, redis-mcp, pinecone-mcp, chrome-devtools-mcp, mcp-atlassian, vercel-mcp, posthog-mcp, dbhub, gitlab-mcp, motherduck-mcp, clickhouse-mcp, tavily-mcp, exa-mcp, obsidian-mcp, neo4j-mcp, serena-mcp, airtable-mcp, hubspot-mcp, brave-search-mcp, planetscale-mcp, weaviate-mcp, filesystem-mcp, memory-mcp, sequential-thinking-mcp, fetch-mcp, git-mcp, time-mcp, harness-mcp, dynobase-mcp, prisma-mcp, nhost-mcp, pgwarden-mcp, mcp-inspector
- DevTools / Testing / Security / DevOps (36): nextjs, django, pytest, jest, cypress, trufflehog, gitleaks, sonarqube, docker, kubernetes, nginx, redis, postgresql, mysql, mongodb, sqlite, git, github-cli, nodejs, go, rust, python, typescript, vuejs, angular, expressjs, flask, laravel, ruby, svelte, owasp-zap, trivy, bandit, checkov, mocha, k6
- Media / Browser / Computer-use (39): lossless-cut, handbrake, krita, darktable, audacity, inkscape, webdriverio, ardour, lmms, musescore, librosa, penpot, flowblade, sharex, simplescreenrecorder, scribus, digikam, rawtherapee, aseprite, excalidraw, yt-dlp, demucs, piper-tts, coqui-tts, solidjs, astro, nuxt, testcafe, nightwatch, appium, beautifulsoup, crawlee, cheerio, colly, lxml, axe-core, lighthouse, pa11y, openhands
- Native Agent Skills (44): canvas-design, algorithmic-art, brand-guidelines, theme-factory, internal-comms, claude-api, slack-gif-creator, web-artifacts-builder, academy-guide, vercel-optimize, composition-patterns, deploy-to-vercel, writing-guidelines, using-agent-skills, interview-me, idea-refine, spec-driven-development, planning-and-task-breakdown, incremental-implementation, test-driven-development, security-and-hardening, shipping-and-launch, context-engineering, source-driven-development, doubt-driven-development, superpowers, mattpocock-skills, find-skills, cloudflare-security-audit, humanizer, last30days, scientific-agent-skills, volt-agent-awesome-skills, wshobson-agents, davila7-claude-code-templates, trailofbits-skills, stitch-skills, microsoft-skills, microsoftdocs-agent-skills, tronghieu-agent-skills, jezweb-claude-skills, composio-awesome-claude-skills, fralapo-awesome-agent-skills, randroids-dojo-skills
- AI/ML + Data (44): weaviate, pgvector, lancedb, txtai, faiss, sentence-transformers, ragflow, unsloth, trl, axolotl, llama-factory, peft, lm-evaluation-harness, ragas, pandas, polars, duckdb, scikit-learn, numpy, matplotlib, plotly, jupyter-notebook, marimo, scipy, geopandas, seaborn, altair, jax, pytorch, deepeval, trulens, inspect-ai, tensorflow, keras, xgboost, lightgbm, open-clip, shapely, rasterio, sglang, litellm, xarray, bokeh, stability-ai-generative-models
- Open-Source Agents (33): autogpt, metagpt, llama-cpp, localai, gpt4all, microsoft-agent-framework, ag2, camel-ai, google-adk, strands-agents, mastra, agno, semantic-kernel, aider, vercel-ai-sdk, voltagent, letta-code, mini-swe-agent, owl, openagents, jan, tensorrt-llm, anything-llm, openclaw, goose, langflow, opencode, hermes-agent, textgen, pi-coding-agent, cline, codex-cli, cherry-studio

Cross-batch dedup: nextjs, django, cypress, vuejs, svelte, angular appeared in both DevTools and Media batches — kept once (DevTools versions). openhands appeared in Media and AI/ML batches — kept once (Media version, All-Hands-AI/OpenHands, verified via browser.open: public, MIT, not archived). sglang appeared in AI/ML and Open-Source batches — kept once. volt-agent-awesome-skills was delivered with a garbled id (voltages-awesome-agent-skills) and renamed to the clean kebab form. django licence corrected to BSD-3-Clause; shapely to BSD-3-Clause.

Shared-source notes (genuinely distinct resources on one repo): weaviate (vector DB) vs weaviate-mcp (built-in MCP server); davila7-claude-code-templates (900+ skill catalog) vs the two individual skills already listed from that repo.

### Compatibility (new requirement)
All-agents compatibility: agents.json lists 28 agents (10 proprietary + 18 open-source). Compatibility fields list only verified support; 258 of 368 entries carry specific compatibility, 110 say "See official source" (no agent support verified — mostly generic CLI/library tools). Families named in compatibility fields: Any MCP client 44, MCP clients 56, Ollama 7, LangChain 4, LlamaIndex 3, llama.cpp 4, OpenHands 1, Agent Skills-compatible agents 6. CrewAI, AutoGen and vLLM are named as agents in agents.json but in no entry's compatibility field yet — no verified pairing was found for them in this pass; they remain unverified, not claimed.

### Rejected / deferred in this pass (highlights; full lists in each subagent report)
- Archived/deprecated: AutoGen (maintenance mode, archived), AgentGPT (archived 2026-01-28), Flowise (archived 2026-08-13), snowflake-mcp, elasticsearch-mcp, google-drive-mcp reference, azure-mcp old repo, bytedance/UI-TARS.
- Stale: SuperAGI, BabyAGI, AgentVerse, ControlNet, Real-ESRGAN, Protractor, TagUI, SikuliX.
- Not open source / licence issues: LM Studio (proprietary), Open WebUI (custom licence since v0.6.6), Dify (modified Apache-2.0, not OSI), XTTS-v2 / F5-TTS / SUPIR (non-commercial), Vault / CockroachDB (BSL), MongoDB SSPL noted as source-available.
- Duplicates of existing entries: qdrant-mcp, chroma-mcp, github-mcp, playwright-mcp, notion-mcp-server, figma-mcp, supabase-mcp community, langchain, crewai, ollama, vllm, etc.
- Deferred unverified: excel-mcp, plane-mcp, llama-cpp-python, Qwen Code, Kilo CLI, Crush, Mistral Vibe, Continue (repo read-only after Cursor acquisition, June 2026).

### Category breakdown after expansion (368 total)
AI and ML 80, Development 79, Data and Science 43, DevOps 23, Browser 21, Business 17, Image 17, Video 15, Computer-use 12, Design 12, Audio 11, Productivity 11, Documents 10, Security 6, Testing 5, MCP 3, Image and Video 1, Image, Video and Audio 1, Video and Audio 1. Categories (distinct category strings): 19.

## Expansion 2026-12-06 (evening, v0.2.1) — +42 new entries, 368 to 410 skills

Productivity/Business/Documents/Design batch (121 candidates researched): trilium-notes, appflowy, siyuan, outline, vikunja, super-productivity, taskwarrior, thunderbird, snappymail, zettlr, docmost, tiddlywiki, plane, openproject, twenty, espocrm, invoice-ninja, firefly-iii, actual-budget, mautic, matomo, dolibarr, ghostfolio, civicrm, umami, kaneo, beancount-io, stirling-pdf, pdf-lib, pymupdf, slidev, onlyoffice-docs, etherpad, pdf-js, ocrmypdf, pdfbox, weasyprint, lucide, tabler-icons, font-awesome, storybook, bootstrap-icons. Duplicates dropped: penpot, excalidraw, inkscape (already in catalogue). Rejected: Focalboard (unmaintained since Sept 2023), ExcelJS (stalled), SheetJS (frozen mirror), Handsontable (relicensed commercial), Luckysheet (archived), Feather Icons (no release since May 2024), NocoDB (licence conflict, needs re-verification), tldraw (non-standard licence). Licence cautions recorded as stated: Outline BSL-1.1, Invoice Ninja Elastic-2.0. Total researched now 1,061; published 410 — both catalogue targets met.

### Category breakdown after expansion (410 total)
AI and ML 80, Development 79, Data and Science 43, Business 32, DevOps 23, Productivity 23, Browser 21, Documents 20, Image 17, Design 17, Video 15, Computer-use 12, Audio 11, Security 6, Testing 5, MCP 3, Image and Video 1, Image, Video and Audio 1, Video and Audio 1. Categories (distinct category strings): 19.
