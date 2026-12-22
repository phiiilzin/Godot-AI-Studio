# Studio benchmark

Run this benchmark in a disposable Godot project before treating the Studio as production-ready. It validates the end-to-end workflow, not just whether Codex can produce code.

## Required vertical slice

1. A small terrain with at least two distinct surface/biome regions and a visible transition.
2. Instanced vegetation with distance/visibility controls.
3. A small building with an accessible interior and collision that matches visible geometry.
4. A rigged character with idle and locomotion animation.
5. A simple NPC with a deterministic state machine and navigation behavior.
6. One original procedural VFX effect with adjustable parameters.
7. A basic interaction UI and one complete player interaction loop.
8. A lighting/atmosphere setup that remains readable during play.
9. A small test suite and a reproducible run/validation command.

## Workflow requirements

Codex must create a brief, run independent planning, produce isolated candidates for at least one substantial component, score them, integrate the winner, execute the project, capture visual evidence, simulate the relevant input path if a runtime tool is installed, profile a representative scene, and request a blind audit.

## Pass conditions

- Project imports with no parse/import errors.
- Main scene launches and remains interactive.
- No missing resources or broken node paths.
- Character movement and interaction work as specified.
- Interior is reachable and collision is not visibly broken.
- NPC reaches its test target and handles an unreachable target gracefully.
- VFX can be enabled/disabled and does not create unbounded particles.
- Performance is measured on the chosen target device; a desktop result is not a mobile pass.
- All critical acceptance criteria pass; the blind audit finds no unresolved blocker.
- The report lists every test that could not be run.

Record exact engine, renderer, device, settings and results. Do not mark the Studio ready merely because files were generated. The benchmark must import, run, be exercised and pass an independent audit.
