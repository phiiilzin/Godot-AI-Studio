#!/usr/bin/env python3
"""Read-only diagnostics for Godot AI Studio and its local development environment."""

from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "AGENTS.md",
    "README.md",
    ".codex/config.toml",
    "integrations/registry.json",
    "scripts/validate_registry.py",
    "scripts/setup-godot-mcp.sh",
    "scripts/init-game-project.py",
    "scripts/init-game-project.sh",
]


def run_version(command: str, args: list[str]) -> str | None:
    executable = shutil.which(command)
    if not executable:
        return None
    try:
        result = subprocess.run(
            [executable, *args],
            capture_output=True,
            text=True,
            timeout=8,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return "found, but version query failed"
    output = (result.stdout + "\n" + result.stderr).strip()
    return output.splitlines()[0][:180] if output else f"exit code {result.returncode}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ci", action="store_true", help="CI mode; do not warn about optional local tools.")
    args = parser.parse_args()

    failures: list[str] = []
    warnings: list[str] = []
    print("Godot AI Studio doctor")
    print(f"OS: {platform.platform()}")
    print(f"Architecture: {platform.machine()}")
    print(f"Python: {platform.python_version()}")

    for relative in REQUIRED:
        path = ROOT / relative
        if path.is_file():
            print(f"OK   required file: {relative}")
        else:
            print(f"FAIL required file missing: {relative}")
            failures.append(relative)

    skills_dir = ROOT / ".agents/skills"
    agents_dir = ROOT / ".codex/agents"
    skill_count = sum(1 for path in skills_dir.glob("*/SKILL.md")) if skills_dir.exists() else 0
    agent_count = sum(1 for path in agents_dir.glob("studio-*.toml")) if agents_dir.exists() else 0
    print(f"INFO skills in repository: {skill_count}")
    print(f"INFO custom agents in repository: {agent_count}")
    if skill_count != 17:
        failures.append(f"expected 17 skills; found {skill_count}")
    if agent_count != 13:
        failures.append(f"expected 13 custom agent profiles; found {agent_count}")

    registry_path = ROOT / "integrations/registry.json"
    if registry_path.exists():
        try:
            data = json.loads(registry_path.read_text(encoding="utf-8"))
            count = len(data.get("integrations", []))
            print(f"OK   integration registry: {count} entries")
        except (OSError, json.JSONDecodeError) as exc:
            print(f"FAIL integration registry: {exc}")
            failures.append("integrations/registry.json")

    for command, label, version_args in [
        ("git", "Git", ["--version"]),
        ("codex", "Codex CLI", ["--version"]),
        ("node", "Node.js", ["--version"]),
        ("npx", "npx", ["--version"]),
        ("godot", "Godot", ["--version"]),
        ("blender", "Blender", ["--version"]),
    ]:
        version = run_version(command, version_args)
        if version:
            print(f"OK   {label}: {version}")
        elif label in ("Codex CLI", "Node.js", "npx", "Godot", "Blender"):
            warnings.append(f"{label} not found on PATH")
            if not args.ci:
                print(f"WARN {label} not found on PATH (optional for validating this scaffold)")
        else:
            failures.append("git")
            print("FAIL Git not found on PATH")

    if os.name != "posix":
        warnings.append("Installer is intended for a POSIX shell environment.")

    if warnings and not args.ci:
        print("\nOptional/setup notes:")
        for warning in warnings:
            print(f"- {warning}")

    if failures:
        print("\nRESULT: FAIL")
        return 1
    print("\nRESULT: scaffold checks passed. Optional tools still require separate compatibility tests.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
