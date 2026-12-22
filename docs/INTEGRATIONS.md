# Integrations and compatibility

This document lists candidate tools, not installed or certified dependencies. Verify the current upstream release and target machine before enabling anything. See [registry.json](../integrations/registry.json).

## Recommended order

1. Start with **Godot MCP Runtime** for real project inspection, headless scene/script operations, launching the game, screenshots, input simulation and profiling.
2. Add **Blender MCP** after Blender is installed and its local setup changes have been reviewed.
3. Consider **DCC MCP for Godot** as an advanced editor integration only after verifying the CLI and native dependencies on the target CPU architecture.
4. Add terrain, AI, dialogue, material and test addons only when a specific game needs them.

## Godot MCP Runtime: first integration to try

[Godot MCP Runtime](https://github.com/Erodenn/godot-mcp-runtime) is a TypeScript MCP server with no Godot addon to commit to the project. Its current README requires **Node.js 20+** and **Godot 4.5+**. It provides project/scene/script operations, runtime launch, screenshots, input simulation and profiling. It is MIT licensed.

Check prerequisites:

```bash
node --version
npm --version
godot --version
command -v npx
```

If Godot is not on PATH, use the full path to the executable. Add the MCP server to Codex (replace the sample path):

```bash
codex mcp add godot --env GODOT_PATH=/absolute/path/to/Godot -- npx -y godot-mcp-runtime
```

Alternatively, add a project-scoped entry to the game's `.codex/config.toml` (or merge it into your existing Codex config):

```toml
[mcp_servers.godot]
command = "npx"
args = ["-y", "godot-mcp-runtime"]
env = { GODOT_PATH = "/absolute/path/to/Godot" }
```

Restart Codex and check `/mcp` or `codex mcp list`. Ask the agent to call the server's project check and confirm that it reports the expected Godot version before attempting edits.

**Security:** this server does not sandbox the game. The project and live GDScript operations run with the local user's operating-system permissions. Keep Codex's normal approval prompts enabled; do not set `GODOT_MCP_DISABLE_ELICITATION=true` just to avoid confirmations. Do not run an untrusted game project through this server.

The MCP package is designed for Node.js, but that does not certify every Android/proot/ARM64 environment. Test the exact Node, Godot executable, display/headless behavior and file permissions locally before relying on it for production.

## Blender MCP

[MCP for Blender](https://github.com/ahujasid/mcp-for-blender) documents setup through `uvx mcp-for-blender setup`. It can configure Codex and install/enable its Blender addon. Run it only after Blender and `uvx` are installed and after reviewing the current upstream instructions. It changes local Codex configuration and Blender addon state, so it is intentionally not run by the Studio bootstrap installer.

```bash
uvx mcp-for-blender setup
```

The repository is GPL-3.0 licensed. Review its license and the terms of any optional provider before using it. Use one MCP server instance at a time for a given Blender session. Review optional providers, network calls and costs before enabling them.

## DCC MCP for Godot: advanced/architecture-dependent option

[DCC MCP for Godot](https://github.com/dcc-mcp/dcc-mcp-godot) is an alternative authoring/editor bridge. Its upstream instructions describe a Python adapter, an EditorPlugin inside the target Godot project, a local MCP gateway and a verification lifecycle. The adapter requires Python 3.9+, a Godot 4 project containing `project.godot`, and the DCC MCP core dependency. Use its current [installation guide](https://github.com/dcc-mcp/dcc-mcp-godot/blob/main/install.md).

Its Codex plugin path is:

```bash
codex plugin marketplace add dcc-mcp/dcc-mcp-agent-plugins
codex plugin add dcc-mcp@dcc-mcp
```

The standalone DCCMCP CLI is a separate component from the Python adapter. Current published Linux standalone CLI binaries are x86-64; do not assume they run on Linux ARM64. A Python adapter being installable does not prove the separate CLI/control plane and native dependencies are compatible. On ARM64, leave this integration disabled until a verified source-build or compatible wheel/binary has been tested on the actual machine.

On a verified supported machine, follow upstream instructions in an isolated Python environment and preview project changes first. Do not copy installation flags from an old tutorial. Avoid running this authoring MCP concurrently with another server that edits the same Godot project.

## Other candidate projects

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
