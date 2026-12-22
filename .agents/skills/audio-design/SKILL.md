---
name: audio-design
description: Use when creating, integrating, mixing, spatializing or optimizing music, ambience, sound effects, voice and adaptive audio in Godot.
---
# Game audio design

Define the soundscape by gameplay purpose: ambience, location identity, interaction, movement, feedback, threat cues, music and accessibility.

- Inspect supplied audio and project buses before creating replacements.
- Check source license, attribution and redistribution rights before shipping external audio.
- Set loudness and peak targets consistently; avoid clipping and harsh sudden level jumps.
- Use spatial audio and attenuation for world sounds; keep essential UI and accessibility cues clear.
- Use AudioStreamPlayer2D/3D or project-appropriate routing; avoid unnecessary player nodes and duplicate streams.
- Use buses, sends, effects and snapshots for coherent mixing.
- Stream long music/ambience where appropriate; keep short effects efficiently imported.
- Pool or reuse frequently triggered sounds only when profiling shows a need.
- Test transitions, loops, concurrency, pause/resume, device output changes and low-volume clarity.

Do not claim an audio asset is free without verifying its exact license. Record source, format, sample rate, loop points and import settings.
