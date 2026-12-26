#!/usr/bin/env python3
"""Check the collection before a pull request: python3 scripts/check.py

- every SKILL.md and agent has valid frontmatter (name matches folder, description)
- nothing points at one person's machine, or at a skill or agent that isn't here
- no school's branding is built in (the project credit is fine)
- Word templates carry no author name, and every Python file compiles
Needs PyYAML. Exits 1 on any problem.
"""
import re, subprocess, sys, zipfile
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
CREDIT = re.compile(r"Penn Carey Law AI Project|law-faculty-skills|pennai\S*")
BANNED = {
    "a personal path": re.compile(r"/Users/|~/code/|Dropbox|Library/CloudStorage"),
    "built-in school branding": re.compile(r"\bPenn\b|University of Pennsylvania|upenn", re.I),
    "an email address": re.compile(r"[\w.+-]+@[\w-]+\.\w+"),
}
OPTIONAL = {"factual-reviewer", "fact-verifier", "voice-style-checker", "dataviz"}  # named, but only "if available"

def main():
    bad = []
    skills = sorted(p.parent for p in ROOT.glob("*/SKILL.md"))
    agents = sorted(p for p in ROOT.glob("agents/*/*.md") if p.stem == p.parent.name)
    names = {p.name for p in skills} | {p.stem for p in agents} | OPTIONAL
    for f, want in [(s / "SKILL.md", s.name) for s in skills] + [(a, a.stem) for a in agents]:
        m = re.match(r"---\n(.*?)\n---\n", f.read_text(), re.S)
        try:
            meta = yaml.safe_load(m[1]) if m else {}
        except yaml.YAMLError as e:
            bad.append(f"{f.relative_to(ROOT)}: frontmatter doesn't parse: {e}"); continue
        if (meta or {}).get("name") != want:
            bad.append(f"{f.relative_to(ROOT)}: name should be {want}")
        if not (meta or {}).get("description"):
            bad.append(f"{f.relative_to(ROOT)}: no description")
    for top in skills + [ROOT / "agents"]:
        for f in sorted(top.rglob("*")):
            rel = f.relative_to(ROOT)
            if f.suffix in {".md", ".py", ".json", ".txt"}:
                for n, line in enumerate(f.read_text().splitlines(), 1):
                    for what, rx in BANNED.items():
                        if rx.search(CREDIT.sub("", line)):
                            bad.append(f"{rel}:{n}: {what}: {line.strip()[:90]}")
                    for ref in re.findall(r"`([a-z][a-z0-9-]+)` (?:skill|agent)\b", line):
                        if ref not in names:
                            bad.append(f"{rel}:{n}: names `{ref}`, which isn't here")
            if f.suffix == ".py":
                try:
                    compile(f.read_text(), str(f), "exec")
                except SyntaxError as e:
                    bad.append(f"{rel}: {e}")
            if f.suffix == ".docx":
                core = zipfile.ZipFile(f).read("docProps/core.xml").decode()
                for who in re.findall(r"<(?:dc:creator|cp:lastModifiedBy)>([^<]+)<", core):
                    bad.append(f"{rel}: author name in the file: {who}")
    print("\n".join(bad) or f"OK: {len(skills)} skills, {len(agents)} agents")
    return bool(bad)

if __name__ == "__main__":
    sys.exit(main())
