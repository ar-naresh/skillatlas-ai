#!/usr/bin/env python3
import json, subprocess, sys, os
BASE = "/home/hatch/workspace/skillatlas-ai"
idx = int(sys.argv[1])
size = int(sys.argv[2]) if len(sys.argv) > 2 else 25
files = []
for root, dirs, names in os.walk(BASE):
    dirs.sort()
    for n in sorted(names):
        p = os.path.join(root, n)
        files.append(os.path.relpath(p, BASE))
files.sort()
total = (len(files) + size - 1) // size
batch = files[idx*size:(idx+1)*size]
paths_file = f"/tmp/push_paths_{idx+1}.txt"
with open(paths_file, "wb") as fh:
    for rel in batch:
        fh.write(rel.encode() + b"\x00")
print(f"Batch {idx+1}/{total}: {len(batch)} files")
for f in batch:
    print(" ", f)
msg = f"SkillAtlas AI v0.2.0 — catalogue (132 skills) — batch {idx+1}/{total}"
result = subprocess.run(
    ["/opt/hatch/bin/github", "push-files",
     "--owner", "ar-naresh", "--repo", "skillatlas-ai", "--branch", "main",
     "--message", msg, "--source-dir", BASE, "--paths-file", paths_file],
    capture_output=True, text=True, timeout=1200,
)
print("STDOUT:", result.stdout[:5000])
print("STDERR:", result.stderr[:2000])
print("EXIT:", result.returncode)
with open("/tmp/push_progress.jsonl", "a") as log:
    log.write(json.dumps({"batch": idx+1, "total": total, "files": batch, "exit": result.returncode, "stdout": result.stdout[:5000]}) + "\n")
