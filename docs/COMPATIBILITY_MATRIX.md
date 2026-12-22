# Compatibility matrix

No external tool is considered production-compatible until it has been tested on the actual target setup. Fill this table with observed results rather than claims from project descriptions.

| Component | Version/tag/commit | OS / CPU | Godot / Blender | Renderer / device | Status | Last tested |
|---|---|---|---|---|---|---|
| Codex CLI | pending local check | Debian / pending | n/a | n/a | not verified | pending |
| Godot editor | 4.8 target | Debian / ARM64 target | 4.8 | renderer pending | not verified | pending |
| Blender | pending local check | Debian / pending | n/a | n/a | not verified | pending |
| Godot authoring MCP | pending selection | pending | pending | n/a | candidate only | pending |
| Runtime test MCP | pending selection | pending | pending | pending | candidate only | pending |
| Terrain3D | pending pinned release | pending | pending | pending | optional candidate | pending |

## Test record template

For every tested version, record:
- exact release/tag or commit;
- install and startup command;
- OS, CPU architecture and available native binaries;
- engine/editor version and renderer;
- success/failure logs and reproduction steps;
- whether it modifies project files or network data;
- license and attribution review;
- known limitations and rollback instructions.
