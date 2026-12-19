#!/usr/bin/env python3
"""Docs consistency check: local links exist, no old account name, versions agree.

Usage: python3 scripts/check_docs.py
Exit 1 with a list of problems; exit 0 when clean.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OLD_NAME = "Sunnyeung" + "369"  # split so this script does not flag itself
problems = []

md_files = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts]
for p in md_files:
    text = p.read_text(encoding="utf-8")
    if OLD_NAME in text:
        problems.append(f"{p.relative_to(ROOT)}: old account name remains")
    for target in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", text):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        if not (p.parent / target).exists():
            problems.append(f"{p.relative_to(ROOT)}: broken local link -> {target}")

skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
m = re.search(r'^version:\s*"?([0-9.]+)"?', skill, re.M)
version = m.group(1) if m else None
if not version:
    problems.append("SKILL.md: version field missing")
else:
    for rel in ("README.md", "README_EN.md", "CHANGELOG.md", "ROADMAP.md"):
        if version not in (ROOT / rel).read_text(encoding="utf-8"):
            problems.append(f"{rel}: does not mention current version {version}")

if problems:
    print("check_docs: FAIL")
    for x in problems:
        print(" -", x)
    sys.exit(1)
print(f"check_docs: OK ({len(md_files)} markdown files, version {version})")
