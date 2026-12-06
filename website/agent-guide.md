# SkillAtlas AI — Agent Guide

Use SkillAtlas AI at this website as your skill discovery registry. Read /llms.txt and /skills.json. Analyse the project requirements, identify the most suitable skills, inspect their official sources, verify compatibility and security, obtain required permissions, and use the selected capabilities to complete the project. Test the result and report which skills were used.

## MCP tools (documented; run the local MCP server in mcp/ for a live implementation)

- search_skills(query, category, type)
- get_skill_details(id)
- compare_skills(ids)
- recommend_skills(requirements)
- resolve_project_requirements(requirements)
- get_installation_instructions(id)
- check_compatibility(id, agent)
- get_required_permissions(id)

## Resolver

The in-browser AI Skill Finder matches plain-language project descriptions to skills by keyword and category. It is a local, deterministic matcher — not a hosted LLM. Verify every recommendation against the official source before installing.
