---
name: shader-vfx
description: Use when creating Godot shaders, particle systems, magical effects, weather, destruction visuals, trails, impacts or procedural materials.
---
# Shaders and visual effects

1. Identify the visual purpose, gameplay readability and timing of the effect.
2. Decide whether native particles, shader animation, procedural meshes, decals, lights or compositing are appropriate.
3. Build a small parameterized effect scene with exposed controls.
4. Add deterministic or controllable randomness for reproducible tests.
5. Check overdraw, transparent layers, particle count, texture fetches, shader variants, light count and mobile renderer support.
6. Test in motion and at gameplay camera distance; a still screenshot is not enough.
7. Provide reduced-quality settings and disable expensive options on weaker devices.
8. Record renderer/device combinations not actually tested.

Do not copy third-party effects without checking source license and attribution. The goal is to teach the agent to create original effects, not merely download a pack.
