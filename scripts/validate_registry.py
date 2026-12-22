#!/usr/bin/env python3
"""Validate the Studio integration registry without network access."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "integrations/registry.json"
REQUIRED_FIELDS = {
    "id", "name", "url", "kind", "role", "status",
    "mutates_project", "license_review", "compatibility", "notes",
}


def main() -> int:
    try:
        data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read registry: {exc}", file=sys.stderr)
        return 1

    if data.get("schema_version") != 1:
        print("ERROR: unsupported or missing schema_version", file=sys.stderr)
        return 1

    integrations = data.get("integrations")
    if not isinstance(integrations, list) or not integrations:
        print("ERROR: integrations must be a non-empty array", file=sys.stderr)
        return 1

    seen: set[str] = set()
    errors: list[str] = []
    for index, item in enumerate(integrations):
        if not isinstance(item, dict):
            errors.append(f"entry {index} is not an object")
            continue
        missing = REQUIRED_FIELDS - item.keys()
        if missing:
            errors.append(f"entry {index} missing fields: {', '.join(sorted(missing))}")
        identifier = item.get("id")
        if not isinstance(identifier, str) or not identifier.strip():
            errors.append(f"entry {index} has an invalid id")
        elif identifier in seen:
            errors.append(f"duplicate integration id: {identifier}")
        else:
            seen.add(identifier)
        url = item.get("url", "")
        if not isinstance(url, str) or not url.startswith("https://github.com/"):
            errors.append(f"entry {index} has a non-canonical GitHub URL")

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print(f"OK: {len(integrations)} integration records validated.")
    print("NOTE: this validates metadata only, not remote availability, license or runtime compatibility.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
