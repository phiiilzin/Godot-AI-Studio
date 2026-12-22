---
name: gameplay-ai
description: Use when building NPC behavior, behavior trees, state machines, navigation, schedules, dialogue or simulation.
---
# Gameplay AI and simulation

- Define observable states, transitions, priorities, interruption rules and recovery behavior first.
- Prefer deterministic state machines for simple behavior. Add behavior trees or planners only when complexity justifies them.
- Separate decision-making from movement, animation, perception and presentation.
- Define perception range, update frequency, memory and off-screen simulation policy.
- Use navigation and physics APIs appropriate to the pinned Godot release.
- Test stuck agents, unreachable targets, invalid references, scene unload, save/load and large NPC counts.
- Use fixed seeds and reproducible scenarios for tuning.
- Avoid running full-frequency AI for distant entities; define a cheaper abstract simulation and verify that it preserves important outcomes.
