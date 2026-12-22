---
name: character-animation
description: Use when creating characters, topology, retopology, PBR materials, rigs, skinning, animation libraries or AnimationTree state machines.
---
# Character and animation pipeline

Define body proportions, silhouette, art style, target triangle/texture budget, skeleton hierarchy, root-motion policy, animation list and gameplay state mapping before modeling.

Validate:
- consistent scale and forward axis;
- clean deformation loops around joints;
- sensible bone names and rest pose;
- skin weights and deformation in extreme poses;
- root/hips behavior and loop seams;
- animation clip names, length and event timing;
- Godot import settings and AnimationTree transitions;
- LOD and material count on target device.

Do not create a large animation graph before the state list and transitions are defined. Keep a small test scene with idle, locomotion, turn, jump and interaction animations where relevant.
