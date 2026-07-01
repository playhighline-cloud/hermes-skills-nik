#!/usr/bin/env python3
"""Generate .well-known/skills/index.json (agentskills.io discovery schema 0.2.0)
from every SKILL.md in this repo. Runs in CI on each push.
Fails the build if a SKILL.md is missing name or description, or if two skills
share a name."""
import os, sys, json, hashlib, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEST = os.path.join(ROOT, ".well-known", "skills")
SCHEMA = "https://schemas.agentskills.io/discovery/0.2.0/schema.json"
SKIP = {".git", ".well-known", ".github", "scripts"}

def parse_fm(text):
    name = desc = None
    if text.startswith("---"):
        end = text.find("\n---", 3)
        fm = text[3:end] if end != -1 else ""
        for line in fm.splitlines():
            s = line.strip()
            if s.startswith("name:") and name is None:
                name = s.split(":", 1)[1].strip()
            elif s.startswith("description:") and desc is None:
                desc = s.split(":", 1)[1].strip()
    return name, desc

def main():
    if os.path.isdir(DEST):
        shutil.rmtree(DEST)
    os.makedirs(DEST, exist_ok=True)

    errors, skills = [], []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP]
        if "SKILL.md" not in filenames:
            continue
        src = os.path.join(dirpath, "SKILL.md")
        rel = os.path.relpath(src, ROOT)
        text = open(src, encoding="utf-8").read()
        name, desc = parse_fm(text)
        if not name:
            errors.append(f"{rel}: missing 'name' in frontmatter"); continue
        if not desc:
            errors.append(f"{rel}: missing 'description' in frontmatter"); continue
        if len(desc) > 60:
            print(f"::warning file={rel}::description is {len(desc)} chars, spec recommends <= 60")
        outdir = os.path.join(DEST, name)
        os.makedirs(outdir, exist_ok=True)
        outpath = os.path.join(outdir, "SKILL.md")
        shutil.copyfile(src, outpath)
        digest = "sha256:" + hashlib.sha256(open(outpath, "rb").read()).hexdigest()
        skills.append({
            "name": name, "type": "skill-md", "description": desc,
            "url": f"/.well-known/skills/{name}/SKILL.md", "digest": digest,
        })

    names = [s["name"] for s in skills]
    for n in sorted({n for n in names if names.count(n) > 1}):
        errors.append(f"duplicate skill name: {n}")

    if errors:
        print("Skill validation failed:")
        for e in errors:
            print("  -", e)
        sys.exit(1)

    skills.sort(key=lambda s: s["name"])
    with open(os.path.join(DEST, "index.json"), "w", encoding="utf-8") as fh:
        json.dump({"$schema": SCHEMA, "skills": skills}, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    print(f"Wrote index with {len(skills)} skills.")

if __name__ == "__main__":
    main()
