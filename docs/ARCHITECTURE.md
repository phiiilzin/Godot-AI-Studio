# Architecture

## Design

Godot AI Studio is a set of portable instructions, skills, profiles and checks. It does not attempt to replace Godot, Blender or Codex.

| Layer | Responsibility |
|---|---|
| Project guidance | Persistent rules, conventions and definition of done |
| Skills | Repeatable workflows with detailed domain instructions |
| Custom agents | Bounded specialist roles delegated by the primary Codex agent |
| Integration registry | Candidate tools, compatibility evidence and license notes |
| Adapters | Small project-owned wrappers around external tools |
| Experiments | Isolated candidates and prototypes |
| Evaluation | Tests, screenshots, benchmarks and blind audit reports |
| Installer/doctor | Safe setup and environment diagnostics |

## Repository vs. game project

Keep this repository separate from the actual game. The installer places the skills and agent profiles in Codex's user-level discovery paths so they can be used while Codex is opened in another game repository. The game project remains the source of truth for its scenes, scripts, assets, engine version and export presets.

## Concurrency model

Read-heavy planning, source research and test analysis are good candidates for parallel delegation. Write-heavy candidates must use isolated directories or worktrees. Only one integrator should write to production files during integration.

Codex subagents inherit the parent session's sandbox and approval settings. Their profile instructions do not create a separate security boundary. Treat candidate isolation as a workflow rule and use Git/worktrees or filesystem boundaries when stronger isolation is needed.

## Evidence model

Every substantial change should have:
- a task brief and acceptance criteria;
- a decision record for selected architecture;
- candidate comparison when competition is used;
- test commands, exit codes and concise logs;
- screenshots or recordings for visual behavior;
- measurements for performance-sensitive changes;
- an anonymized audit report;
- a final status with known limitations.

## Extensibility

Add a new integration only after it passes the integration-adapter skill. Add a new skill when a repeated workflow has clear entry conditions, reliable steps and a measurable output. Avoid skill duplication and bloated agent profiles.
