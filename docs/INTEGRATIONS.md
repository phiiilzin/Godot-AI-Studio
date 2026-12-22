# Integrations and compatibility

This document lists candidate tools, not installed or certified dependencies. Verify the current upstream release and the target machine before enabling anything. See [registry.json](../integrations/registry.json).

## Recommended layered approach

1. **Godot authoring/editor MCP:** choose one primary server for scene, script and resource operations.
2. **Runtime verification:** use the same primary server's runtime/testing tools where adequate. Add a second runtime MCP only if it provides a needed capability and is verified not to conflict.
3. **Blender MCP:** use for Blender scene inspection and controlled Python operations.
4. **Terrain and content tools:** install as project addons only when the project requires them.
5. **Automated tests:** use Godot's CLI and a compatible test framework.

## Godot MCP: recommended first integration

[DCC MCP for Godot](https://github.com/dcc-mcp/dcc-mcp-godot) is the first authoring candidate. Its current upstream instructions describe a Python adapter, an EditorPlugin inside the target Godot project, a local MCP gateway and a verification lifecycle. The adapter requires Python 3.9+, a Godot 4 project containing project.godot, and the DCC MCP core dependency. Use its current [installation guide](https://github.com/dcc-mcp/dcc-mcp-godot/blob/main/install.md) rather than guessing install flags.

Its current Codex plugin path is:

```bash
codex plugin marketplace add dcc-mcp/dcc-mcp-agent-plugins
codex plugin add dcc-mcp@dcc-mcp
```

The DCC CLI is a separate component from the Godot adapter. Follow the upstream [CLI installation instructions](https://github.com/dcc-mcp/dcc-mcp-cli) and verify that the `dccmcp` command is available. Then, in the actual game project (not this Studio repository), create an isolated Python environment, install the adapter and preview the change first:

```bash
python3 -m venv ~/.local/share/godot-ai-studio/dcc-mcp-venv
~/.local/share/godot-ai-studio/dcc-mcp-venv/bin/python -m pip install dcc-mcp-godot

~/.local/share/godot-ai-studio/dcc-mcp-venv/bin/dcc-mcp-godot install /path/to/game-project \
  --dcc-path /path/to/Godot --python ~/.local/share/godot-ai-studio/dcc-mcp-venv/bin/python \
  --dry-run --json
```

Read the dry-run output before repeating the command with `--yes`. Start Godot, enable/verify the project adapter as directed by its receipt, then use the documented serve/verify commands and confirm the instance with `dccmcp list`. On Linux ARM64, verify the actual Godot binary and Python package dependencies on the target environment; do not assume every native component has an ARM64 build.

## Blender MCP

[MCP for Blender](https://github.com/ahujasid/mcp-for-blender) currently documents setup via `uvx mcp-for-blender setup`. This can configure Codex and install/enable its Blender addon. Run it only after Blender and `uvx` are installed and after reviewing the current upstream instructions. It changes local Codex configuration and Blender addon state, so it is intentionally not run by the Studio bootstrap installer.

```bash
uvx mcp-for-blender setup
```

Use one MCP server instance at a time for a given Blender session. Review all optional providers, network calls and costs before enabling them.

## Other candidate projects

- [Godot MCP Runtime](https://github.com/Erodenn/godot-mcp-runtime): optional runtime testing, screenshots, input simulation and profiling bridge. Avoid overlapping edit operations with the primary authoring MCP.
- [Terrain3D](https://github.com/TokisanGames/Terrain3D): terrain addon, not an MCP server. Verify engine release, renderer, CPU architecture and mobile support. Test on-device early.
- [Godot Voxel Tools](https://github.com/Zylann/godot_voxel): optional alternative for volumetric terrain, caves or destructible voxel worlds. Do not combine with Terrain3D by default.
- [Material Maker](https://github.com/RodZill4/material-maker): procedural material authoring candidate.
- [LimboAI](https://github.com/limbonaut/limboai): behavior-tree/state-machine candidate; verify exact release compatibility.
- [Dialogic](https://github.com/dialogic-godot/dialogic): dialogue and narrative workflow candidate.
- [GdUnit4](https://github.com/godot-gdunit-labs/gdUnit4): automated testing candidate; pin a release that supports the project's exact Godot version.

## Known exclusions and caveats

- Phantom Camera is not included. Its repository has published an explicit restriction on AI/LLM use; do not integrate it into an AI workflow unless the maintainers provide written permission that covers the intended use.
- The Poly Haven Blender addon is not assumed to be free. Review its current distribution terms separately; the availability of free assets does not make every downloader addon free.
- Never use a tool just because it is on this list. Check license, release, maintenance, Linux ARM64 binaries, renderer support and project version.

## MCP installation policy

The Studio installer deliberately does not modify `~/.codex/config.toml`, install unknown native binaries, or run remote scripts. This avoids damaging an existing Codex setup and prevents incompatible binaries from being installed blindly. Configure optional tools only after checking their current official instructions and local prerequisites. Keep credentials out of config files and version control.

## Compatibility record

For every integration actually tested, add:
- exact upstream URL, release/tag/commit and license;
- Codex, Godot, Blender, OS and CPU architecture;
- renderer and device where relevant;
- installation and startup commands;
- test cases and observed results;
- limitations and last verification date.

Do not mark a tool compatible based solely on its README.
