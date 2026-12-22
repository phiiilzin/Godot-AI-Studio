---
name: procedural-worlds
description: Use when designing deterministic procedural terrain, biomes, vegetation, roads, rivers, caves, points of interest, chunk streaming or world simulation.
---
# Procedural world generation

- Translate the desired world into measurable rules: world scale, biome graph, height ranges, slope limits, water flow, vegetation density, points of interest and streaming distance.
- Use deterministic seeds and separate generation stages (height, erosion or shaping, biomes, roads/rivers, foliage, structures and gameplay markers).
- Keep world generation data-driven. Make seeds and generation parameters saveable.
- Define chunk ownership, neighbor boundaries, seams, LOD, culling, async generation limits and unload rules before implementation.
- Never allocate or instantiate an unbounded world in one frame. Profile generation time, memory and draw calls.
- Test the same seed twice, boundary continuity, save/load, missing chunks, player teleport and low-memory conditions.
- Keep gameplay navigation separate from decorative randomness.
