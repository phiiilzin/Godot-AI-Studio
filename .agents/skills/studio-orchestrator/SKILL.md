---
name: studio-orchestrator
description: Use for substantial game-development tasks that need independent planning, competing candidates, evidence-based evaluation, refinement, integration, blind audit and regression testing.
---
# Studio orchestrator

1. Convert the request into a bounded task brief using templates/task-brief.md.
2. Inspect the actual game repository. Do not assume the Studio repository is the game.
3. Decide workflow size:
   - Fast: small localized change; one implementer and one independent review.
   - Standard: meaningful feature; three planning perspectives, up to three isolated candidates and one review.
   - Full competition: major gameplay, world/terrain, character, environment, VFX or architecture; three independent planners and up to five isolated creator candidates.
4. Ask planners to return before revealing peer plans. Use technical, world/art and gameplay/player-experience lenses.
5. Give each creator a separate candidate folder and identical requirements/target constraints. Never let candidates edit shared production files.
6. Send anonymized candidate packages to studio_candidate_evaluator. Require scores to cite artifacts and evidence. Ignore unsupported claims.
7. Give the selected implementation and verified issues to studio_refiner in a new isolated workspace. Preserve the original candidate and compare before/after evidence.
8. Ask studio_integrator to port only the approved refined implementation into production with a rollback point.
9. Prepare a blind audit packet for studio_blind_auditor with creator names, candidate labels, evaluator ranking and previous discussion removed.
10. Verify each audit finding. Refine material defects in isolation and repeat targeted audit/regression as needed.
11. Produce a report with changed files, test commands/results, screenshots, performance measurements, limitations and remaining risks.

Never claim subagents ran unless the session actually spawned them. Never claim a game is perfect. Never loop indefinitely. Stop when acceptance criteria pass, the budget is exhausted, or a blocker requires user input.
