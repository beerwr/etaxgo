#!/usr/bin/env python3
"""Context check — reports which markdown files cost Claude Code context, and flags new ones.

Root CLAUDE.md and every other auto-loaded file are paid for on every turn, so they have a
budget here. Run it after adding to CLAUDE.md. Exit code 1 means errors. It only reports.

    python3 tools/context-check.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ROOT_BUDGET = 40_000  # bytes, root CLAUDE.md
MEMORY_LINES = 200  # auto-memory index: only this many lines load
LARGE_NOTE = 50_000  # bytes, on-demand notes above this should be searched, not read whole
SKIP_DIRS = {".git", "node_modules", ".vercel"}
WEBSITE_MD_OK = {"website/pages/etaxgo-404/handoff/README.md"}  # dev handoff package, meant to ship


def walk_md():
    for path in ROOT.rglob("*.md"):
        if not SKIP_DIRS & set(path.relative_to(ROOT).parts):
            yield path


def kb(n):
    return f"{n / 1000:.1f} KB"


def main():
    errors, warnings = [], []
    root_md = ROOT / "CLAUDE.md"
    root_text = root_md.read_text(encoding="utf-8")
    root_size = len(root_text.encode())
    print(f"Always loaded\n  CLAUDE.md  {kb(root_size)} of {kb(ROOT_BUDGET)} budget")
    if root_size > ROOT_BUDGET:
        errors.append(f"CLAUDE.md is over budget ({kb(root_size)}): move detail to docs/pages/, docs/guides/ or the library")

    memory = Path.home() / ".claude/projects" / re.sub(r"[^A-Za-z0-9]", "-", str(ROOT)) / "memory/MEMORY.md"
    if memory.exists():
        lines = memory.read_text(encoding="utf-8").count("\n")
        print(f"  MEMORY.md  {lines} lines of {MEMORY_LINES}")
        if lines > MEMORY_LINES:
            warnings.append(f"MEMORY.md has {lines} lines: only the first {MEMORY_LINES} load")

    # Files outside the repo and rule folders that also load by themselves
    auto = [Path.home() / ".claude/CLAUDE.md", *(p / "CLAUDE.md" for p in ROOT.parents)]
    for folder in (Path.home() / ".claude/rules", ROOT / ".claude/rules"):
        if folder.is_dir():
            auto += sorted(folder.rglob("*.md"))
    for path in auto:
        if path.exists():
            size = path.stat().st_size
            print(f"  {path}  {kb(size)}")
            warnings.append(f"{path} also auto-loads ({kb(size)})")

    for path in walk_md():
        rel = path.relative_to(ROOT).as_posix()
        if path.name == "CLAUDE.md" and path != root_md:
            errors.append(f"{rel} auto-loads when files in its folder are read: rename or remove it")
        elif rel.startswith("website/") and rel not in WEBSITE_MD_OK:
            warnings.append(f"{rel} is in the public deploy: notes belong in docs/")

    for ref in re.findall(r"(?:^|\s)@([\w./-]+\.md)", root_text):
        errors.append(f"CLAUDE.md imports @{ref}, which auto-loads it: link it from the Read First table instead")

    for ref in sorted(set(re.findall(r"docs/(?:pages|guides)/[\w-]+\.md", root_text))):
        if not (ROOT / ref).exists():
            errors.append(f"CLAUDE.md points to {ref}, which does not exist")

    notes = sorted((ROOT / "docs").rglob("*.md"), key=lambda p: -p.stat().st_size) if (ROOT / "docs").is_dir() else []
    print(f"\nRead on demand: {len(notes)} files in docs/, {kb(sum(p.stat().st_size for p in notes))}")
    for path in notes:
        if path.stat().st_size > LARGE_NOTE:
            print(f"  {path.relative_to(ROOT).as_posix()}  {kb(path.stat().st_size)}  (search it, don't read it whole)")

    print()
    for msg in warnings:
        print(f"WARN  {msg}")
    for msg in errors:
        print(f"ERROR {msg}")
    print(f"{len(errors)} errors, {len(warnings)} warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
