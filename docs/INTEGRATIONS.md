# Integrations and compatibility

This document lists candidate tools, not installed or certified dependencies. Verify the current upstream release and target machine before enabling anything. See [registry.json](../integrations/registry.json).

## Recommended layered approach

1. **Godot authoring/editor MCP:** choose one primary server for scene, script and resource operations.
2. **Runtime verification MCP:** optionally add a second server for screenshots, input simulation and profiling, after confirming it does not mutate the project.
3. **Blender MCP:** use for Blender scene inspection and controlled Python operations.
4. **Terrain and content tools:** install as project addons only when the project requires them.
5. **Automated tests:** use Godot's CLI and a compatible test framework.

## Candidate projects

- [DCC MCP for Godot](https://github.com/dcc-mcp/dcc-mcp-godot): candidate primary Godot editor/authoring bridge. Verify current tool list and Godot support before use.
- [Godot MCP Runtime](https://github.com/Erodenn/godot-mcp-runtime): candidate runtime testing, screenshots and profiling bridge. Keep it separate from simultaneous editor mutation.
- [MCP for Blender](https://github.com/ahujasid/mcp-for-blender): candidate Blender automation bridge. Review its current setup, supported Blender version and optional service/provider requirements.
- [Terrain3D](https://github.com/TokisanGames/Terrain3D): terrain addon, not an MCP server. Verify engine release, renderer, CPU architecture and mobile support. Test on-device early.
- [Godot Voxel Tools](https://github.com/Zylann/godot_voxel): optional alternative for volumetric terrain, caves or destructible voxel worlds. Do not combine with Terrain3D by default.
- [Material Maker](https://github.com/RodZill4/material-maker): procedural material authoring candidate.
- [LimboAI](https://github.com/limbonaut/limboai): behavior-tree/state-machine candidate; verify exact release compatibility.
- [Dialogic](https://github.com/dialogic-godot/dialogic): dialogue and narrative workflow candidate.
- [GdUnit4](https://github.com/godot-gdunit-labs/gdUnit4): automated testing candidate; pin a release that supports the project's exact Godot version.

## Known exclusions and caveats

- Phantom Camera is not included. Its repository has published an explicit restriction on AI/LLM use; do not integrate it into an AI workflow unless the maintainers provide written permission that covers the intended use.
- The Poly Haven Blender addon is not assumed to be free. Review its current distribution terms separately; the availability of free assets does not make every downloader addon free.
- Never use a tool just because it is on this list. Check license, release date, maintenance, binaries for Linux ARM64 if needed, renderer support and project version.

## MCP installation policy

The installer deliberately does not write to `~/.codex/config.toml` or launch unknown package install commands. After local evaluation, configure the chosen MCP server using its official instructions and Codex's current MCP configuration documentation. Keep credentials out of config files and version control.

## Compatibility record

For every integration actually tested, add:
- exact upstream URL, release/tag/commit and license;
- Codex, Godot, Blender, OS and CPU architecture;
- renderer and device where relevant;
- installation and startup commands;
- test cases and observed results;
- limitations and last verification date.

Do not mark a tool compatible based solely on its README.
