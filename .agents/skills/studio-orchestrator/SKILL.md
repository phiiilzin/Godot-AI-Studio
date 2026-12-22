---
name: studio-orchestrator
description: Use for substantial game-development tasks that need planning, multiple independent candidates, objective selection, integration, blind audit and regression testing.
---
# Studio orchestrator

1. Convert the request into a bounded task brief using templates/task-brief.md.
2. Inspect the actual game repository. Do not assume the Studio repository is the game.
3. Decide workflow size:
   - Fast: small localized change; one implementer and one independent review.
   - Standard: meaningful feature; three planning perspectives, up to three candidates and one audit.
   - Full competition: major gameplay, world/terrain, character, environment, VFX system or architecture; three independent planners and five isolated creator candidates, followed by selection, integration and blind audit.
4. Ask planners to return before revealing peer plans. Use technical, world/art and gameplay/player-experience lenses.
5. Give each creator a separate candidate folder. Provide identical requirements and target constraints. Do not let candidates edit shared production files.
6. Compare candidates against the same rubric. Prefer runnable artifacts and measured results over prose.
7. Integrate one winner only after recording the selection. Preserve other candidates until regression is complete.
8. Prepare a blind audit packet with creator names, candidate labels, rankings and previous discussion removed.
9. Evaluate audit findings. Fix valid material defects, then rerun regression and re-audit affected behavior.
10. Produce a report with changed files, test commands/results, screenshots, performance measurements, limitations and remaining risks.

Never claim subagents ran unless the session actually spawned them. Never claim a game is perfect. Never loop indefinitely. Stop when acceptance criteria pass, the budget is exhausted, or a blocker requires user input.
