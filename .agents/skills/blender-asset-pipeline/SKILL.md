---
name: blender-asset-pipeline
description: Use when creating, modeling, sculpting, retopologizing, rigging, animating, texturing or exporting 3D assets through Blender for Godot.
---
# Blender asset pipeline

Inspect existing assets and reuse compatible work before creating anything new.

For every asset, define target dimensions, scale convention, forward/up axes, origin/pivot, polygon budget, UV approach, texture budget, material slots, skeleton/rig needs, animation clips, collision approach and target hardware.

Creation sequence:
1. Block out proportions and silhouette.
2. Model or procedurally generate clean geometry.
3. Inspect topology, normals, non-manifold areas and transforms.
4. Create UVs and PBR materials; justify texture sizes.
5. Add a rig and animation only when required.
6. Apply export transforms and export a small test asset.
7. Import into the actual Godot project and verify materials, scale, skeleton, animation and collisions.

Keep editable .blend sources when practical. Do not bake hidden dependencies into an asset. Record Blender version, export format and license provenance. For mobile, test real import cost and GPU/CPU impact rather than assuming polygon count alone predicts performance.
