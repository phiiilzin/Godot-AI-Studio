---
name: modeling-sculpting-retopology
description: Use when creating or reviewing 3D geometry, blockouts, hard-surface or organic models, sculpting, retopology, topology and LODs for Godot.
---
# 3D modeling, sculpting and retopology

Start from the asset brief: silhouette, dimensions, camera distance, art direction, intended deformation, target triangle budget and platform.

Workflow:
1. Inspect reusable project assets and references before creating geometry.
2. Block out the silhouette and validate scale in a Godot test scene.
3. Model or sculpt primary, secondary and tertiary forms in that order.
4. Retopologize for the actual use: deformation loops for characters, clean planar flow for hard-surface assets, and controlled density for static props.
5. Check normals, non-manifold geometry, intersections, thin surfaces, transforms and origin.
6. Generate LODs or simplified collision meshes only where they improve measured performance.
7. Export a small test asset and verify it in the real Godot project.

Do not equate polygon count with visual quality. Optimize the silhouette and normal/texture contribution at the intended camera distance. Keep editable sources and record the Blender version and any external asset provenance.
