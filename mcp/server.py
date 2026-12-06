#!/usr/bin/env python3
"""SkillAtlas AI MCP server (local, stdlib only).
Implements the documented tools over data/skills.json:
search_skills, get_skill_details, compare_skills, recommend_skills,
resolve_project_requirements, get_installation_instructions,
check_compatibility, get_required_permissions.
Protocol: JSON-RPC over stdio, one request per line. This is a minimal
local implementation for documentation/testing; for production use,
port it to the official MCP SDK.
Run: python3 mcp/server.py < data/skills.json  (no — it loads the file itself)
"""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS = json.loads((ROOT / "data" / "skills.json").read_text())["skills"]

def search_skills(query="", category=None, type_=None):
    q = query.lower()
    out = [s for s in SKILLS if (not q or q in (s["name"] + " " + s["description"] + " " + s["category"] + " " + s["subcategory"] + " " + s["best_use"]).lower())
           and (not category or s["category"] == category) and (not type_ or s["type"] == type_)]
    return out

def get_skill_details(skill_id):
    return next((s for s in SKILLS if s["id"] == skill_id), {"error": "not found"})

def compare_skills(ids):
    return [get_skill_details(i) for i in ids]

def recommend_skills(requirements):
    words = [w for w in requirements.lower().split() if len(w) > 2]
    scored = []
    for s in SKILLS:
        text = (s["name"] + " " + s["description"] + " " + s["category"] + " " + s["best_use"]).lower()
        score = sum(1 for w in words if w in text)
        if score:
            scored.append((score, s))
    return [s for _, s in sorted(scored, key=lambda x: -x[0])[:10]]

def resolve_project_requirements(requirements):
    return {"requirements": requirements, "recommended": recommend_skills(requirements),
            "note": "Deterministic keyword matcher. Verify every recommendation against its official source."}

def get_installation_instructions(skill_id):
    s = get_skill_details(skill_id)
    if "error" in s:
        return s
    return {"id": skill_id, "source": s["source"],
            "instructions": f"Follow the official source: {s['source']}. Inspect any script before running it. Check dependencies, permissions and licensing first."}

def check_compatibility(skill_id, agent):
    s = get_skill_details(skill_id)
    if "error" in s:
        return s
    return {"id": skill_id, "agent": agent, "compatibility": s["compatibility"],
            "matches": agent.lower() in s["compatibility"].lower() or "any" in s["compatibility"].lower()}

def get_required_permissions(skill_id):
    s = get_skill_details(skill_id)
    if "error" in s:
        return s
    return {"id": skill_id, "permissions": "See the official source. Computer-use and MCP skills may request filesystem, terminal, browser or network access — grant least privilege only."}

TOOLS = {"search_skills": search_skills, "get_skill_details": get_skill_details,
         "compare_skills": compare_skills, "recommend_skills": recommend_skills,
         "resolve_project_requirements": resolve_project_requirements,
         "get_installation_instructions": get_installation_instructions,
         "check_compatibility": check_compatibility, "get_required_permissions": get_required_permissions}

if __name__ == "__main__":
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
            fn = TOOLS[req["tool"]]
            print(json.dumps({"ok": True, "result": fn(**req.get("arguments", {}))}))
        except Exception as e:
            print(json.dumps({"ok": False, "error": str(e)}))
        sys.stdout.flush()
