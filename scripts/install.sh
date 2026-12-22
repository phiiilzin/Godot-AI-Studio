#!/usr/bin/env bash
set -Eeuo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SKILLS_SOURCE="$ROOT/.agents/skills"
AGENTS_SOURCE="$ROOT/.codex/agents"
SKILLS_TARGET="$HOME/.agents/skills"
AGENTS_TARGET="$HOME/.codex/agents"

echo "Godot AI Studio installer"
echo "Source: $ROOT"

if ! command -v python3 >/dev/null 2>&1; then
  echo "ERROR: python3 is required. Install Python 3 and run this script again." >&2
  exit 1
fi
if ! command -v git >/dev/null 2>&1; then
  echo "ERROR: git is required. Install Git and run this script again." >&2
  exit 1
fi

mkdir -p "$SKILLS_TARGET" "$AGENTS_TARGET"

installed_skills=0
for source_dir in "$SKILLS_SOURCE"/*; do
  [ -d "$source_dir" ] || continue
  skill_name="$(basename "$source_dir")"
  target_dir="$SKILLS_TARGET/godot-ai-studio--$skill_name"

  if [ -e "$target_dir/.studio-managed-skill" ]; then
    rm -rf -- "$target_dir"
  elif [ -e "$target_dir" ]; then
    echo "SKIP: preserving existing user directory: $target_dir"
    continue
  fi

  mkdir -p "$target_dir"
  cp -a "$source_dir/." "$target_dir/"
  touch "$target_dir/.studio-managed-skill"
  installed_skills=$((installed_skills + 1))
done

installed_agents=0
for source_file in "$AGENTS_SOURCE"/studio-*.toml; do
  [ -f "$source_file" ] || continue
  target_file="$AGENTS_TARGET/$(basename "$source_file")"
  first_line="$(head -n 1 "$source_file")"

  if [ -e "$target_file" ] && ! head -n 1 "$target_file" | grep -q "Managed by Godot AI Studio"; then
    echo "SKIP: preserving existing custom agent: $target_file"
    continue
  fi

  if ! printf '%s' "$first_line" | grep -q "Managed by Godot AI Studio"; then
    echo "ERROR: missing ownership marker in $source_file" >&2
    exit 1
  fi

  cp "$source_file" "$target_file"
  installed_agents=$((installed_agents + 1))
done

echo
echo "Installed or refreshed $installed_skills skills and $installed_agents agent profiles."
echo "No system packages, Godot binaries, Blender binaries or MCP servers were installed."
echo "The base install preserves your Codex config; the optional MCP step below asks before adding one entry and makes a backup."
echo
echo "Next checks:"
echo "  python3 scripts/validate_registry.py"
echo "  python3 scripts/doctor.py"
echo
echo "Then open your GAME repository in Codex. The Studio skills and custom agents are user-scoped."
echo "For concurrent subagents, inspect config-snippets/codex-agents.toml and merge it manually if needed."
echo
if [ "${GODOT_AI_STUDIO_SKIP_MCP:-0}" != "1" ] && [ -f "$ROOT/scripts/setup-godot-mcp.sh" ]; then
  bash "$ROOT/scripts/setup-godot-mcp.sh" || {
    echo "Optional Godot MCP setup was skipped or failed. Skills and agents remain installed."
  }
fi
