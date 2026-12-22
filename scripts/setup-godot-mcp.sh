#!/usr/bin/env bash
set -Eeuo pipefail

echo "Optional Godot MCP Runtime setup"
echo "This adds a third-party MCP server to your user-level Codex configuration."
echo "The server can launch projects and execute live GDScript with your OS user permissions."
echo

if ! command -v python3 >/dev/null 2>&1; then\n  echo "Python 3 is required for the version check. Skipping MCP setup."\n  exit 0\nfi\nif ! command -v codex >/dev/null 2>&1; then
  echo "Codex CLI was not found on PATH. Install/enable Codex CLI, then rerun this script."
  exit 0
fi
if ! command -v node >/dev/null 2>&1 || ! command -v npx >/dev/null 2>&1; then
  echo "Node.js 20+ and npx are required. Install Node.js 20 or newer, then rerun."
  exit 0
fi

NODE_MAJOR="$(node -p 'Number(process.versions.node.split(".")[0])' 2>/dev/null || echo 0)"
if [ "$NODE_MAJOR" -lt 20 ]; then
  echo "Node.js 20+ is required; found: $(node --version 2>/dev/null || true)"
  exit 0
fi

GODOT_BIN="${GODOT_PATH:-}"
if [ -z "$GODOT_BIN" ]; then
  GODOT_BIN="$(command -v godot || command -v godot4 || true)"
fi
if [ -z "$GODOT_BIN" ]; then
  read -r -p "Absolute path to your Godot 4.5+ executable (blank to skip): " GODOT_BIN
fi
if [ -z "$GODOT_BIN" ]; then
  echo "Skipped: Godot executable path was not provided."
  exit 0
fi
if [ ! -x "$GODOT_BIN" ]; then
  echo "Skipped: not an executable file: $GODOT_BIN"
  exit 0
fi

GODOT_VERSION="$("$GODOT_BIN" --version 2>&1 | head -n 1 || true)"
GODOT_MAJOR_MINOR="$(printf '%s' "$GODOT_VERSION" | grep -oE '^[0-9]+\.[0-9]+' | head -n 1 || true)"
if [ -z "$GODOT_MAJOR_MINOR" ]; then
  echo "Skipped: could not parse Godot version from: $GODOT_VERSION"
  exit 0
fi
if ! python3 - "$GODOT_MAJOR_MINOR" <<'PY'
import sys
major, minor = (int(part) for part in sys.argv[1].split("."))
raise SystemExit(0 if (major, minor) >= (4, 5) else 1)
PY
then
  echo "Skipped: Godot 4.5+ is required. Found: $GODOT_VERSION"
  exit 0
fi

EXISTING="$(codex mcp list 2>/dev/null || true)"
if printf '%s\n' "$EXISTING" | grep -Eiq '(^|[[:space:]])godot([[:space:]]|$)'; then
  echo "A Codex MCP entry named 'godot' already exists. Preserving it."
  echo "Inspect it with: codex mcp get godot"
  exit 0
fi

echo
echo "Detected:"
echo "  Node.js: $(node --version)"
echo "  Godot:   $GODOT_VERSION"
echo "  Binary:  $GODOT_BIN"
echo
read -r -p "Add Godot MCP Runtime to ~/.codex/config.toml? [y/N] " ANSWER
case "$ANSWER" in
  y|Y|yes|YES)
    ;;
  *)
    echo "Skipped. No Codex MCP configuration was changed."
    exit 0
    ;;
esac

CONFIG="$HOME/.codex/config.toml"
if [ -f "$CONFIG" ]; then
  mkdir -p "$HOME/.codex/backups"
  BACKUP="$HOME/.codex/backups/config.toml.$(date +%Y%m%d-%H%M%S).bak"
  cp -p "$CONFIG" "$BACKUP"
  echo "Backup created: $BACKUP"
fi

codex mcp add godot --env "GODOT_PATH=$GODOT_BIN" -- npx -y godot-mcp-runtime

echo
echo "Current MCP registrations:"
codex mcp list
echo
echo "Restart Codex and verify the server with /mcp before using it on a game project."
echo "Keep confirmation prompts enabled. Do not use this MCP with untrusted projects."
