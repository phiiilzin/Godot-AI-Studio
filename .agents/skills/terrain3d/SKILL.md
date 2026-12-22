---
name: terrain3d
description: Use when evaluating or implementing Terrain3D, heightmap terrain, terrain materials, LOD, foliage or terrain streaming in Godot.
---
# Terrain systems

Terrain3D is a candidate, not a mandatory dependency. Before using it, verify the exact release supports the project's Godot version, renderer, operating system and CPU architecture. Check whether a matching native binary is available or whether it must be built locally.

Plan:
- Define coordinate system, world dimensions, height range and terrain resolution.
- Validate terrain import path and heightmap scale.
- Check material layers, texture tiling, normals, splat masks and transitions.
- Configure LOD and culling for the actual camera range.
- Keep foliage density and shadows within the device budget.
- Verify collision, navigation and physics around steep slopes, holes and water edges.
- Test on target mobile hardware early. "Mobile experimental" is not a production guarantee.
- Keep a rollback route to a simpler native terrain representation.
