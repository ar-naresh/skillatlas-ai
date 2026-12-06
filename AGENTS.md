# AGENTS.md — SkillAtlas AI

- Canonical catalogue: `data/skills.csv` (edit this) then run `python3 scripts/build_site.py` to regenerate `data/skills.json` and `website/` AI-native files.
- Validate with `python3 scripts/validate.py` before every commit. Stars/score must stay null — never fabricate stats.
- Website is a static SPA in `website/index.html` (hash routing, fetches `skills.json`). No build step, no paid APIs.
- MCP server: `mcp/server.py` (stdlib only). Test with a JSON line: `{"tool":"search_skills","arguments":{"query":"video"}}`
- New entries enter a review queue; do not mark Verified until the official source has been opened.
