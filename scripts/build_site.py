#!/usr/bin/env python3
"""Build SkillAtlas AI static site from data/skills.csv.
Generates data/skills.json, website/ (SPA + AI-native static files), docs.
No fabricated stars/scores. All entries marked documentation-based / Untested.
"""
import csv, json, pathlib, html, re
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT/"data"/"skills.csv"
OUT = ROOT/"website"
OUT.mkdir(parents=True, exist_ok=True)
rows = list(csv.DictReader(open(DATA), delimiter='|'))
for r in rows:
    r['verified'] = r['maintenance'] not in ('Unknown',)
    r['test_status'] = 'Untested'
    r['assessment'] = 'Documentation-based'
    r['stars'] = None
    r['score'] = None
# JSON catalogue
(ROOT/"data"/"skills.json").write_text(json.dumps({"generated":"2026-12-06","count":len(rows),"researched_resources":154,"test_status":"Untested — documentation-based assessment only","skills":rows}, indent=2))
cats = Counter(r['category'] for r in rows)
types = Counter(r['type'] for r in rows)
skills_json = json.dumps(rows)
# AI-native files
(OUT/"skills.json").write_text(json.dumps({"count":len(rows),"skills":rows}, indent=2))
(OUT/"categories.json").write_text(json.dumps([{"name":k,"count":v} for k,v in sorted(cats.items())], indent=2))
agents = ["Claude Code","OpenAI Codex","Antigravity","Cursor","Gemini CLI","GitHub Copilot","OpenCode","Muse","Windsurf","VS Code"]
(OUT/"agents.json").write_text(json.dumps({"agents":agents,"note":"Compatibility is as documented in each skill source; verify per-skill before use."}, indent=2))
llms = ["# SkillAtlas AI\n\n> One Platform. Every Skill. Any AI Agent.\n\nSkillAtlas AI is an AI-native capability discovery platform. Humans and AI agents can discover, compare and use verified AI agent skills, MCP servers, tools, frameworks, libraries and APIs.\n\n## Catalogue\n\n- Total published skills in this initial catalogue: %d\n- Researched resources: 154 (2026-12-06)\n- Test status: Untested — documentation-based assessment only. No stars, scores, downloads or test results are claimed unless a source is cited.\n- Categories: %s\n\n## Machine-readable resources\n\n- /skills.json — full catalogue\n- /categories.json — categories and counts\n- /agents.json — supported agents\n- /llms-full.txt — full catalogue in text\n- /agent-guide.md — how an AI agent should use this registry\n- /openapi.json — API description (static pre-generated files; dynamic API endpoints are not hosted on the static site)\n- /sitemap.xml — site map\n\n## How an AI agent should use SkillAtlas AI\n\n1. Read /llms.txt and /skills.json.\n2. Analyse the user's project requirements.\n3. Identify the most suitable skills, inspect their official sources, verify compatibility and security, obtain required permissions, and use the selected capabilities to complete the project.\n4. Test the result and report which skills were used.\n5. Do not assume a URL alone gives an agent new execution capabilities — installation, integration or authorisation may be required.\n" % (len(rows), ", ".join(sorted(cats)))]
(OUT/"llms.txt").write_text("".join(llms))
full = ["# SkillAtlas AI — Full catalogue\n\n"] + [f"## {r['name']}\n- ID: {r['id']}\n- Category: {r['category']} / {r['subcategory']}\n- Type: {r['type']}\n- Source: {r['source']}\n- License: {r['license']}\n- Maintenance: {r['maintenance']}\n- Compatibility: {r['compatibility']}\n- Description: {r['description']}\n- Best use: {r['best_use']}\n- Test status: Untested — documentation-based assessment only.\n\n" for r in rows]
(OUT/"llms-full.txt").write_text("".join(full))
(OUT/"agent-guide.md").write_text("# SkillAtlas AI — Agent Guide\n\nUse SkillAtlas AI at this website as your skill discovery registry. Read /llms.txt and /skills.json. Analyse the project requirements, identify the most suitable skills, inspect their official sources, verify compatibility and security, obtain required permissions, and use the selected capabilities to complete the project. Test the result and report which skills were used.\n\n## MCP tools (documented; run the local MCP server in mcp/ for a live implementation)\n\n- search_skills(query, category, type)\n- get_skill_details(id)\n- compare_skills(ids)\n- recommend_skills(requirements)\n- resolve_project_requirements(requirements)\n- get_installation_instructions(id)\n- check_compatibility(id, agent)\n- get_required_permissions(id)\n\n## Resolver\n\nThe in-browser AI Skill Finder matches plain-language project descriptions to skills by keyword and category. It is a local, deterministic matcher — not a hosted LLM. Verify every recommendation against the official source before installing.\n")
(OUT/"openapi.json").write_text(json.dumps({"openapi":"3.0.3","info":{"title":"SkillAtlas AI API (static)","version":"1.0.0","description":"Static pre-generated files. These are not dynamic endpoints on the static host. /api/skills, /api/search and /api/resolve are documented here and implemented by the local MCP server and the in-browser finder."},"paths":{"/skills.json":{"get":{"summary":"Full catalogue"}},"/api/skills":{"get":{"summary":"List skills (static equivalent: /skills.json)"}},"/api/search":{"get":{"summary":"Search skills (static equivalent: client-side search over /skills.json)"}},"/api/resolve":{"get":{"summary":"Resolve project requirements (static equivalent: in-browser AI Skill Finder)"}},"/api/skills/{id}":{"get":{"summary":"One skill (static equivalent: /skills/{id} via skills.json)"}}}}, indent=2))
(OUT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>https://skillatlas-ai.example/{p}</loc></url>\n" for p in ["","#/explore","#/categories","#/trending","#/top-rated","#/finder","#/compare","#/collections","#/agents","#/mcp","#/computer-use","#/recent","#/docs","#/api","#/submit","#/about","#/methodology","#/security","#/changelog"]) + "</urlset>\n")
# per-skill SKILL.md stubs (clearly labelled integration guides, not upstream SKILL.md)
skills_dir = OUT/"skills"
skills_dir.mkdir(exist_ok=True)
for r in rows:
    (skills_dir/f"{r['id']}.md").write_text(f"# {r['name']}\n\n> SkillAtlas AI integration guide — this file is an original summary, NOT the upstream SKILL.md. See the official source for the authoritative skill.\n\n- Official source: {r['source']}\n- Category: {r['category']} / {r['subcategory']}\n- Type: {r['type']}\n- License: {r['license']}\n- Maintenance: {r['maintenance']}\n- Compatibility: {r['compatibility']}\n- Test status: Untested — documentation-based assessment only.\n\n## Description\n\n{r['description']}\n\n## Best use\n\n{r['best_use']}\n\n## Installation\n\nFollow the official source ({r['source']}). Do not run scripts without inspecting them. Check permissions, dependencies and licensing before installing.\n")
# api static equivalents
api = OUT/"api"; (api/"skills").mkdir(parents=True, exist_ok=True)
(api/"skills.json").write_text((OUT/"skills.json").read_text())
(api/"search.json").write_text(json.dumps({"note":"Static equivalent. Use client-side search over /skills.json with query, category and type filters."}))
(api/"resolve.json").write_text(json.dumps({"note":"Static equivalent. Use the in-browser AI Skill Finder on #/finder."}))
for r in rows:
    (api/"skills"/f"{r['id']}.json").write_text(json.dumps(r, indent=2))
print(f"skills={len(rows)} categories={len(cats)} types={len(types)}")
print("categories:", dict(sorted(cats.items())))
print("types:", dict(types))
