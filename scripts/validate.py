#!/usr/bin/env python3
"""Validate data/skills.json: required fields, unique ids, valid URLs, no fabricated stats."""
import json, pathlib, sys, urllib.parse
ROOT = pathlib.Path(__file__).resolve().parent.parent
data = json.loads((ROOT / "data" / "skills.json").read_text())
skills = data["skills"]
errors = []
ids = set()
for s in skills:
    for f in ["id", "name", "category", "subcategory", "type", "source", "license", "maintenance", "description", "compatibility", "best_use"]:
        if not s.get(f):
            errors.append(f"{s.get('id')}: missing {f}")
    if s["id"] in ids:
        errors.append(f"duplicate id {s['id']}")
    ids.add(s["id"])
    u = urllib.parse.urlparse(s["source"])
    if u.scheme not in ("http", "https") or not u.netloc:
        errors.append(f"{s['id']}: bad source URL {s['source']}")
    if s.get("stars") is not None or s.get("score") is not None:
        errors.append(f"{s['id']}: stars/score must be null (unverified)")
print(f"skills={len(skills)} errors={len(errors)}")
for e in errors:
    print("ERROR", e)
sys.exit(1 if errors else 0)
