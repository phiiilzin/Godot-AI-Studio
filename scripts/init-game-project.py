#!/usr/bin/env python3
"""Safely add or refresh the Studio-managed AGENTS.md block in a Godot project."""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "AGENTS.md"
BEGIN = "<!-- BEGIN GODOT AI STUDIO MANAGED BLOCK -->"
END = "<!-- END GODOT AI STUDIO MANAGED BLOCK -->"


def make_block(source: str) -> str:
    return f"{BEGIN}\n{source.rstrip()}\n{END}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", nargs="?", default=".", help="Path to a Godot project containing project.godot")
    parser.add_argument("--yes", action="store_true", help="Skip the confirmation prompt")
    args = parser.parse_args()

    project = Path(args.project).expanduser().resolve()
    target = project / "AGENTS.md"

    if not project.is_dir() or not (project / "project.godot").is_file():
        print(f"ERROR: {project} is not a Godot project root (project.godot was not found).", file=sys.stderr)
        return 2
    if not SOURCE.is_file():
        print(f"ERROR: Studio instructions are missing: {SOURCE}", file=sys.stderr)
        return 2

    source_text = SOURCE.read_text(encoding="utf-8")
    block = make_block(source_text)
    existed = target.exists()
    original = target.read_text(encoding="utf-8") if existed else ""

    begin_count = original.count(BEGIN)
    end_count = original.count(END)
    if begin_count != end_count or begin_count > 1:
        print("ERROR: AGENTS.md contains unmatched or duplicate Studio markers. No file was changed.", file=sys.stderr)
        return 2

    if begin_count == 1:
        start = original.index(BEGIN)
        finish = original.index(END, start) + len(END)
        updated = original[:start] + block + original[finish:]
    else:
        separator = "\n\n" if original and not original.endswith("\n\n") else ""
        updated = original + separator + block + "\n"

    if updated == original:
        print(f"Already up to date: {target}")
        return 0

    print(f"Project: {project}")
    print(f"Target:  {target}")
    print("Existing AGENTS.md content will be preserved; only the Studio-managed block will be added or refreshed.")
    if not args.yes:
        answer = input("Apply this change? [y/N] ").strip().lower()
        if answer not in {"y", "yes"}:
            print("Cancelled. No file was changed.")
            return 0

    if existed:
        digest = hashlib.sha256(str(project).encode("utf-8")).hexdigest()[:12]
        backup_dir = Path.home() / ".local" / "state" / "godot-ai-studio" / "backups" / digest
        backup_dir.mkdir(parents=True, exist_ok=True)
        stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
        backup = backup_dir / f"AGENTS.md.{stamp}.bak"
        backup.write_text(original, encoding="utf-8")
        print(f"Backup: {backup}")

    temp = target.with_name(f".{target.name}.godot-ai-studio.tmp")
    mode = (target.stat().st_mode & 0o777) if existed else 0o644
    try:
        temp.write_text(updated, encoding="utf-8")
        temp.chmod(mode)
        os.replace(temp, target)
    finally:
        if temp.exists():
            temp.unlink()

    print("Done. Restart Codex in this game project so it reads the updated instructions.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
