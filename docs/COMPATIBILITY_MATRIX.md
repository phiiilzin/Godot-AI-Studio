# Compatibility matrix

No external tool is considered production-compatible until it has been tested on the actual target setup. The entries below distinguish upstream-declared requirements from local verification. Fill the test date and observed result after running each tool on the target machine.

| Component | Version/tag/commit | OS / CPU | Engine/runtime | Status | Last tested |
|---|---|---|---|---|---|
| Codex CLI | local version pending | Debian / ARM64 target | n/a | not verified here | pending local run |
| Godot editor | 4.8 target | Debian / ARM64 target | Godot 4.8 | target install reported by project owner; runtime MCP compatibility still untested | pending MCP check |
| Godot MCP Runtime | current npm release; pin after first successful test | Node.js 20+; ARM64 support must be confirmed locally | Godot 4.5+ | recommended first candidate; not locally verified | pending local run |
| Blender | local version pending | Debian / target architecture pending | n/a | not verified here | pending |
| MCP for Blender | current npm/PyPI package | depends on Blender, Python and uvx environment | Blender version per upstream docs | optional candidate | pending |
| DCC MCP Godot CLI | current release | published Linux standalone CLI is x86-64; ARM64 not assumed | Python adapter and Godot 4 project | ARM64 compatibility unverified; optional only | pending |
| Terrain3D | pin exact tested release | OS / architecture dependent | Godot release and renderer dependent | optional candidate; mobile requires device test | pending |
| Godot Voxel Tools | pin exact tested release | native binaries/build target dependent | exact Godot release | optional alternative | pending |

## Required local checks

Run the doctor from the Studio repository:

```bash
python3 scripts/doctor.py
python3 scripts/validate_registry.py
```

For Godot MCP Runtime, also confirm:
- `node --version` is v20 or newer;
- `godot --version` or the configured Godot executable reports 4.5 or newer;
- `npx` is available;
- Codex reports the server connected in `/mcp`;
- the MCP `check_project` operation returns the expected engine version;
- a disposable project can be opened, executed, inspected and stopped;
- screenshots and runtime input work in the actual display/headless setup;
- the local user understands that the server does not sandbox project code.

## Test record template

For every tested version, record:
- exact release/tag or commit;
- install and startup command;
- OS, CPU architecture and available native binaries;
- engine/editor version, renderer and display backend;
- success/failure logs, exit codes and reproduction steps;
- whether it modifies project files or network data;
- license and attribution review;
- known limitations, rollback instructions and last verification date.

Do not mark a component production-ready because it installed, because its README claims support, or because it worked on a different CPU architecture.
