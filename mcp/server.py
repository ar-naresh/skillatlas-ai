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
import json, pathlib, sys, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS = json.loads((ROOT / "data" / "skills.json").read_text())["skills"]

# Agent families SkillAtlas is built for — proprietary and open-source.
# Keys are lowercase aliases as a user might type them; values are the
# canonical names as they appear in skills' compatibility fields.
AGENT_ALIASES = {
    "claude code": "Claude Code", "claude": "Claude Code", "anthropic": "Claude Code",
    "openai codex": "OpenAI Codex", "codex": "OpenAI Codex", "openai": "OpenAI Codex",
    "cursor": "Cursor", "gemini cli": "Gemini CLI", "gemini": "Gemini CLI",
    "github copilot": "GitHub Copilot", "copilot": "GitHub Copilot",
    "opencode": "OpenCode", "muse": "Muse", "windsurf": "Windsurf",
    "vs code": "VS Code", "antigravity": "Antigravity",
    "langchain": "LangChain", "llamaindex": "LlamaIndex", "llama-index": "LlamaIndex",
    "crewai": "CrewAI", "crew ai": "CrewAI",
    "autogen": "Microsoft AutoGen", "microsoft autogen": "Microsoft AutoGen", "ag2": "Microsoft AutoGen",
    "openhands": "OpenHands", "open hands": "OpenHands",
    "autogpt": "AutoGPT", "auto-gpt": "AutoGPT", "metagpt": "MetaGPT", "meta-gpt": "MetaGPT",
    "smolagents": "SmolAgents", "ollama": "Ollama", "llama.cpp": "llama.cpp", "llama cpp": "llama.cpp",
    "vllm": "vLLM", "transformers": "Hugging Face Transformers",
    "open interpreter": "Open Interpreter", "aider": "Aider", "continue": "Continue",
    "roo code": "Roo Code", "goose": "Goose", "openclaw": "OpenClaw",
    "any mcp client": "Any MCP client", "mcp": "Any MCP client",
}
OPEN_SOURCE_AGENTS = ["LangChain", "LlamaIndex", "CrewAI", "Microsoft AutoGen", "OpenHands",
                      "AutoGPT", "MetaGPT", "SmolAgents", "Ollama", "llama.cpp", "vLLM",
                      "Hugging Face Transformers", "Open Interpreter", "Aider", "Continue",
                      "Roo Code", "Goose", "OpenClaw"]

def canonical_agent(agent):
    a = (agent or "").strip().lower()
    if a in AGENT_ALIASES:
        return AGENT_ALIASES[a]
    return agent

def compatibility_matches(compatibility, agent):
    """True only if the compatibility field names the agent (or an alias),
    a compatible route (MCP / SKILL.md / API / CLI), or 'any' agent.
    Never claims support that is not in the field."""
    comp = (compatibility or "").lower()
    canon = canonical_agent(agent)
    if not canon:
        return False
    if canon.lower() in comp:
        return True
    for alias, name in AGENT_ALIASES.items():
        if name == canon and alias in comp:
            return True
    if "any mcp client" in comp and canon in OPEN_SOURCE_AGENTS + ["Claude Code", "OpenAI Codex", "Cursor", "Gemini CLI", "GitHub Copilot", "VS Code", "OpenCode", "Muse", "Windsurf", "Antigravity"]:
        return True
    if "any agent" in comp or "any ai agent" in comp:
        return True
    return False

def detect_agent(requirements):
    req = (requirements or "").lower()
    for alias, name in AGENT_ALIASES.items():
        if alias in req:
            return name
    return None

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
    agent = detect_agent(requirements)
    recs = recommend_skills(requirements)
    if agent:
        # Prefer skills whose compatibility field names the requested agent
        # (proprietary or open-source) or a compatible route; keep the rest
        # below, clearly separated, so nothing is silently dropped.
        matched = [s for s in recs if compatibility_matches(s["compatibility"], agent)]
        rest = [s for s in recs if s not in matched]
        recs = matched + rest
        return {"requirements": requirements, "agent": agent,
                "agent_is_open_source": agent in OPEN_SOURCE_AGENTS,
                "compatible_first": matched, "recommended": recs,
                "note": "Deterministic keyword matcher. Compatible-first ordering uses each skill's compatibility field only; verify every recommendation against its official source."}
    return {"requirements": requirements, "agent": None, "recommended": recs,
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
    canon = canonical_agent(agent)
    matches = compatibility_matches(s["compatibility"], agent)
    return {"id": skill_id, "agent": agent, "canonical_agent": canon,
            "agent_is_open_source": canon in OPEN_SOURCE_AGENTS,
            "compatibility": s["compatibility"],
            "matches": matches,
            "verified": matches,
            "note": ("Compatibility is as documented in the skill's official source; this result only checks the compatibility field. " + ("Match found in the compatibility field." if matches else "No match in the compatibility field — do not assume this skill works with this agent; check the official source. The skill may still work via a documented MCP, SKILL.md or API route if the source says so."))}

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
