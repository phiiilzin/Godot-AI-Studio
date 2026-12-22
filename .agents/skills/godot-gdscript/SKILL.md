---
name: godot-gdscript
description: Use when designing, implementing, debugging, reviewing or optimizing Godot 4.x projects written in GDScript.
---
# Godot and GDScript engineering

- Read project.godot, scene files, input map, autoloads and related scripts before editing.
- Confirm the pinned engine version. Default Studio baseline is Godot 4.8; do not migrate versions casually.
- Prefer native nodes, Resources, signals, AnimationPlayer, AnimationTree, NavigationServer, physics and particles before addons.
- Use typed GDScript where helpful. Check node paths, signal signatures, resource paths, enum names and lifecycle callbacks against the project's exact engine version.
- Keep systems testable and scenes modular. Avoid giant scripts and hidden scene-tree assumptions.
- Use deterministic test seeds for procedural or simulation systems.
- For every fix, state a reproduction path and run parse/import checks plus a focused runtime test.
- Do not confuse editor import success with gameplay correctness.
- Record unverified platform, renderer and export behavior explicitly.
