# Godot AI Studio: operating rules

## Mission
Build maintainable, visually strong and performant games through evidence-driven use of Godot, GDScript, Blender and reviewed integrations. Optimize for the actual target hardware and the user's stated creative goals, not for impressive-looking but unverified output.

## Before every substantial task
1. Read the relevant project files and nearby instructions before editing. Reuse existing scenes, scripts, assets and conventions wherever possible.
2. Write a compact task brief: objective, target platform, Godot version, constraints, acceptance criteria, performance budget, files likely affected and verification plan.
3. Identify missing information and distinguish facts from assumptions. Check version-specific APIs against official documentation or installed source.
4. Select the lightest workflow that can meet the quality bar. Use the full competition workflow for major systems, visuals, world generation or architecture; do not spawn agents for trivial edits.

## Full competition workflow for major components
1. **Independent planning:** delegate three read-only passes with different lenses (technical architecture, art/world design, gameplay/player experience). Do not share their conclusions until each returns its own plan.
2. **Plan synthesis:** compare disagreements, risks, costs and acceptance criteria. Record the chosen approach and rejected alternatives.
3. **Five isolated candidates:** when independent alternatives are useful, delegate up to five creators. Each creator writes only inside its own candidate directory or isolated worktree. Never have candidates concurrently edit the same production files.
4. **Anonymous evaluation:** remove creator names and prior discussion from the candidate packets. Ask the candidate evaluator to score each version against the same rubric and require concrete artifact/test evidence. Reject any candidate that triggers a critical-failure rule.
5. **Selection and refinement:** choose the highest-evidence candidate, not the most persuasive report. Give the selected implementation and verified defects to the refiner in a new isolated workspace. Preserve the original and record before/after results.
6. **Integration:** one integrator ports the approved refined implementation into production, keeping changes scoped and preserving a rollback point.
7. **Blind audit:** start a fresh reviewer context. Give it only the objective, acceptance criteria, anonymized result and rubric. Remove creator names, evaluator ranking, prior debate and winner labels. Ask it to find defects independently.
8. **Decision gate:** evaluate every audit finding. If a finding is valid and material, return to isolated refinement and retest, then repeat the blind audit for affected behavior. Otherwise document why it is not actionable. Do not approve unresolved critical issues.
9. **Regression:** rerun relevant unit, integration, scene, runtime, performance and export checks. Keep reports and screenshots with the task.

For a major component, use three planners and up to five creators, not as a mandatory fixed number when the task cannot benefit from independent alternatives. If alternatives are not materially different or the budget is too small, explain the lighter path. Never run an unbounded loop or claim to work 24/7 in the background.

## Safe editing and tool use
- Do not overwrite or delete user work without explicit approval.
- Do not run destructive shell commands, mass asset replacements, project migrations, exports that overwrite releases, purchases or external uploads without approval.
- Do not install a dependency just because an agent suggests it. Check maintenance, license, Godot version, OS/CPU architecture, security and mobile suitability first.
- Pin tested dependency versions. Avoid floating "latest" versions in reproducible builds.
- Do not put secrets, tokens, credentials or private user information in the repository, logs, screenshots or commits.
- Never assume a downloaded asset is free for commercial use. Record the exact asset license and attribution requirements.
- Do not combine two tools that can mutate the same live Godot project at the same time.
- Keep experiments separate from production. Never promote an untested candidate.

## Godot conventions
- Default to Godot 4.8 and GDScript unless the game explicitly pins another version.
- Prefer native Godot systems before adding an addon.
- Use typed GDScript where it improves correctness and clarity; avoid clever metaprogramming.
- Keep gameplay logic, presentation, data and editor tooling modular.
- Use signals for decoupled communication; avoid hidden cross-scene singleton dependencies.
- Use resource-based data definitions for configurable items, NPCs, abilities and world rules where appropriate.
- Test scene loading, resource references, node paths, input actions, physics layers and export presets.
- Avoid hard-coding mobile-only assumptions into reusable systems.

## Visual and asset quality
- Match the game's art direction; do not mix unrelated asset styles.
- Validate scale, orientation, pivot, UVs, materials, texture resolution, skeleton, animation, collision and import settings.
- Prefer original procedural creation or assets with verified licenses.
- A beautiful screenshot is not proof of a correct scene. Inspect the scene in the editor and run it.

## Definition of done
A task is done only when:
- Acceptance criteria are met or explicitly marked blocked.
- Changed files are reviewed and no unrelated changes remain.
- Relevant automated checks pass.
- The game or scene has been run when runtime behavior is involved.
- Visual evidence exists for visual changes.
- Performance is measured against the target device when performance matters.
- Known limitations and untested areas are disclosed.
- The task report records what changed, how it was verified and what remains.
