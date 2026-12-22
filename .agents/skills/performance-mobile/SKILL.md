---
name: performance-mobile
description: Use when profiling or optimizing Godot games for Android, mobile GPUs, thermals, memory, draw calls, LOD, streaming or frame pacing.
---
# Mobile performance

Measure before optimizing. Record device, OS, engine version, renderer, resolution, thermal state if available, test scene, test duration and repeat count.

Track frame-time percentiles, CPU/GPU bottlenecks when available, memory, draw calls, visible objects, shader-compilation stutter, physics cost and loading spikes.

Common levers include LOD, visibility ranges, occlusion, mesh merging where appropriate, texture compression, sensible resolution, reduced transparent overdraw, baked/static lighting, limited real-time shadows, pooled effects and bounded simulation frequency.

Do not use advertised RAM expansion as physical RAM. Do not infer target performance from a desktop benchmark. Test on the actual device and retain a lower-quality fallback profile.
