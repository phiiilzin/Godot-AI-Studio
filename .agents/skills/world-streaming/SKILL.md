---
name: world-streaming
description: Use when implementing large worlds, chunk streaming, LOD, background generation, save/load, distant simulation or world partitioning.
---
# Large-world streaming and simulation

Before coding, define world coordinates, chunk dimensions, active radius, memory budget, generation queue limits, LOD tiers, persistence policy and failure behavior.

- Keep chunk identity deterministic and independent of load order.
- Generate bounded work per frame; use worker threads only for thread-safe data preparation.
- Keep scene-tree and rendering mutations on the main thread unless the engine API explicitly permits otherwise.
- Use explicit chunk states and cancellation when the player moves rapidly.
- Avoid duplicate generation requests and stale completion callbacks.
- Preserve shared boundaries across chunks and test seams, terrain edges and neighbor transitions.
- Unload distant visual nodes while keeping only the minimum persistent simulation state.
- Use cheaper offline simulation for distant NPCs; record elapsed time and reconcile state when they become active.
- Save authoritative state separately from transient visuals.
- Test teleportation, rapid movement, missing chunks, save/load, corrupted data and low-memory conditions.

Profile worst-case travel and simultaneous loading. Never assume an unlimited map can be loaded or simulated at full fidelity.
