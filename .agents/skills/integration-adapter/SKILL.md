---
name: integration-adapter
description: Use when evaluating, installing, wrapping, updating or removing MCP servers, Godot addons, Blender extensions or external asset pipelines.
---
# Integration adapter and dependency review

Before enabling a tool, record its canonical repository, release/commit, maintenance status, license, required runtime, OS/CPU support, Godot/Blender version range, install method, network behavior, data access and mutating capabilities.

Prefer a small adapter layer over modifying upstream source. Pin versions and keep a known-good configuration. Never let two tools edit the same live project concurrently.

Lifecycle:
1. discover and verify upstream source;
2. inspect license and setup instructions;
3. test in an isolated workspace;
4. verify expected output and failure behavior;
5. record compatibility results;
6. enable only the needed capabilities;
7. revalidate after updates.

Do not add tools with explicit restrictions against AI use. Do not describe a plugin or asset as free unless its current license and distribution terms support the claim.
