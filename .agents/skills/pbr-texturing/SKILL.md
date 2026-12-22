---
name: pbr-texturing
description: Use when creating UVs, PBR materials, texture sets, trim sheets, decals, procedural surfaces or texture atlases for Godot.
---
# PBR materials and texture authoring

Define the surface response before painting: base color, roughness, metallic response, normal detail, ambient occlusion use, emission and optional height/depth. Keep material behavior physically plausible unless the art direction intentionally stylizes it.

- Reuse and inspect existing materials before creating duplicates.
- Set a consistent texel density and UV scale across related assets.
- Avoid stretching, accidental mirrored seams and unnecessary material slots.
- Use texture resolution and compression appropriate to the target platform.
- Use tiling, trim sheets, atlases and procedural textures when they reduce memory and draw overhead without damaging quality.
- Check color space, normal-map import settings, mipmaps, filtering and anisotropy.
- Inspect assets under the game's actual lighting, not only in Blender's material preview.
- Keep source graphs and texture provenance. Verify licenses for every external source.

Measure memory, shader variants and material count on the target renderer. Avoid creating large textures just because the editor permits them.
