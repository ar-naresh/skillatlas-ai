# MCP Server

Local implementation: `mcp/server.py` (Python stdlib only, JSON-RPC over stdio). Tools: search_skills, get_skill_details, compare_skills, recommend_skills, resolve_project_requirements, get_installation_instructions, check_compatibility, get_required_permissions. Run: `python3 mcp/server.py` and send one JSON object per line, e.g. `{"tool":"search_skills","arguments":{"query":"video"}}`. No hosted MCP endpoint is deployed on the static site; run it locally.
