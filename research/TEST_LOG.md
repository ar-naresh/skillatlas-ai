
## 2026-12-06 14:02 IST — local test run (main agent)
- validate.py: skills=73 errors=0; skills.json parses OK
- Local http.server on website/: / , /skills.json, /llms.txt, /llms-full.txt, /categories.json, /agents.json, /agent-guide.md, /openapi.json, /sitemap.xml, /api/skills.json, /api/search.json, /api/resolve.json — all HTTP 200
- MCP server.py search_skills "video": ok, returned remotion-skills, comfy-mcp, etc.
- index.html contains Search, Skill Finder, Compare, Use with AI Agent, Dark theme; hash routes for explore/categories/trending/top-rated/finder/compare/mcp/computer-use/recent/docs/api/submit/about/methodology/security/changelog
- website/skills/*.md: 73 files; website/api/skills/*.json: 73 files
- Not tested: live GitHub Pages URL (blocked — no repo/push yet), real browser rendering, Lighthouse scores

## 2026-12-06 14:46 IST — docs consistency fix + re-check (proactivity research)
- validate.py: skills=132 errors=0; website/skills.json count 132
- Local http.server on website/: / , /skills.json, /llms.txt, /llms-full.txt, /categories.json, /agents.json, /agent-guide.md, /openapi.json, /sitemap.xml, /api/skills.json, /api/search.json, /api/resolve.json, /skills/ui-ux-pro-max.md — all HTTP 200
- MCP server.py search_skills "video": ok, returned remotion-skills, etc.
- Fixed stale 73/79 counts in README, CHANGELOG (new v0.1.1 entry) and website/index.html footer / About / Changelog; v0.1.0 history kept at 73 entries, 79 resources, 13 MCP entries
- website/skills/*.md: 132 files; website/api/skills/*.json: 132 files
- Not tested: live GitHub Pages URL (blocked — no repo/push yet), real browser rendering, Lighthouse scores
