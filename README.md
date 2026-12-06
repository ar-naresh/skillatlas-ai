# SkillAtlas AI — One Platform. Every Skill. Any AI Agent.

[![Live site](https://img.shields.io/badge/Live-ar--naresh.github.io%2Fskillatlas--ai-2563EB)](https://ar-naresh.github.io/skillatlas-ai/)
[![Skills](https://img.shields.io/badge/Skills-410-142B45)](https://ar-naresh.github.io/skillatlas-ai/)
[![GitHub stars](https://img.shields.io/github/stars/ar-naresh/skillatlas-ai?style=social)](https://github.com/ar-naresh/skillatlas-ai)
[![License: MIT](https://img.shields.io/badge/License-MIT-15803D)](LICENSE)

![SkillAtlas AI — One Platform. Every Skill. Any AI Agent.](website/assets/social-preview.webp)

**⭐ If this helps you or your agent, please star the repo — it helps other developers discover it.**

SkillAtlas AI is an AI-native capability discovery platform for humans and AI agents. Discover verified AI agent skills, MCP servers, tools, frameworks, libraries and APIs — and give an AI agent the machine-readable catalogue so it can choose the right capability for a project.

**Live site:** https://ar-naresh.github.io/skillatlas-ai/
**Current catalogue:** 410 published entries, from 1,061 researched resources (2026-12-06)
**Categories:** 19 · **Native Agent Skills:** 82 · **MCP entries:** 55 · **Agents covered:** 28 (10 proprietary + 18 open-source)
**Test status:** Untested — documentation-based assessment only. No stars, scores, downloads or test results are claimed.

## For AI agents

Give your agent this site URL and ask it to read `/llms.txt` and `/skills.json`, then follow `/agent-guide.md`:

```
Use SkillAtlas AI at https://ar-naresh.github.io/skillatlas-ai/ as your skill discovery registry. Read /llms.txt and the machine-readable catalogue. Analyse my project requirements, identify the most suitable skills, inspect their official sources, verify compatibility and security, obtain required permissions, and use the selected capabilities to complete my project. Test the result and report which skills were used.
```

Machine-readable resources (static, pre-generated):
- `/llms.txt`, `/llms-full.txt`, `/skills.json`, `/categories.json`, `/agents.json`, `/agent-guide.md`, `/openapi.json`, `/sitemap.xml`
- `/api/skills.json`, `/api/skills/{id}.json`, `/api/search.json`, `/api/resolve.json` (static equivalents — not dynamic endpoints)
- `/skills/{id}.md` — original integration guides (not upstream SKILL.md)

## MCP server

Local implementation in `mcp/server.py` (stdlib only, JSON-RPC over stdio). Tools: `search_skills`, `get_skill_details`, `compare_skills`, `recommend_skills`, `resolve_project_requirements`, `get_installation_instructions`, `check_compatibility`, `get_required_permissions`. See `docs/mcp.md`.

## Repository layout

- `website/` — static site (GitHub Pages source)
- `data/skills.json` and `data/skills.csv` — canonical catalogue
- `research/RESEARCH_LOG.md` — sources, accepted/rejected entries, gaps
- `docs/` — methodology, API, MCP, security, design
- `mcp/server.py` — local MCP server
- `scripts/validate.py`, `scripts/build_site.py` — validation and site generation
- `.github/workflows/` — validation and maintenance

## Development

```bash
python3 scripts/validate.py
python3 scripts/build_site.py
cd website && python3 -m http.server 8000
```

## Honesty and limitations

- No hands-on tests were run for any entry. All quality notes are documentation-based.
- No GitHub stars, download counts, scores or reviews are presented as verified.
- The Muse web-artifact builder was unavailable in this environment (`failed to spawn web artifact builder: subagent bootstrap is no longer authorized`), so the site was hand-authored as static files and deployed via GitHub Pages instead. See `docs/deployment.md`.
- Catalogue target: 300–500 published entries is met (410) and 1,000+ researched resources is met (1,061). All entries are documentation-based / Untested; no hands-on tests run. See `research/RESEARCH_LOG.md`.

## License

Original project code: MIT (see LICENSE). Third-party resources keep their own licenses and attribution.
