#!/usr/bin/env python3
"""Validate the Studio integration registry schema and metadata without network access."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "integrations/registry.json"
STRING_FIELDS = (
    "id", "name", "url", "kind", "role", "status",
    "license_review", "compatibility", "notes",
)


def main() -> int:
    try:
        data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read registry: {exc}", file=sys.stderr)
        return 1

    if not isinstance(data, dict) or data.get("schema_version") != 1:
        print("ERROR: unsupported or missing schema_version", file=sys.stderr)
        return 1
    for field in ("default_engine", "default_language"):
        if not isinstance(data.get(field), str) or not data[field].strip():
            print(f"ERROR: {field} must be a non-empty string", file=sys.stderr)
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

        for field in STRING_FIELDS:
            if not isinstance(item.get(field), str) or not item[field].strip():
                errors.append(f"entry {index} field {field} must be a non-empty string")

        if not isinstance(item.get("mutates_project"), bool):
            errors.append(f"entry {index} field mutates_project must be a boolean")

        identifier = item.get("id")
        if isinstance(identifier, str) and identifier.strip():
            if identifier in seen:
                errors.append(f"duplicate integration id: {identifier}")
            seen.add(identifier)

        url = item.get("url")
        if isinstance(url, str) and not url.startswith("https://github.com/"):
            errors.append(f"entry {index} has a non-canonical GitHub URL")

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print(f"OK: {len(integrations)} integration records passed schema validation.")
    print("NOTE: this validates local metadata only, not remote availability, license terms or runtime compatibility.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
