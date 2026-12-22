# Production workflow

## 1. Task brief

Copy [task-brief.md](../templates/task-brief.md). Define target engine, renderer, device, objective, constraints, acceptance criteria, performance budgets and test plan.

## 2. Independent planning

For a major component, run three read-only planning passes:
- technical architecture and Godot implementation;
- environment/art/visual direction;
- gameplay/player experience.

Do not share plans until all passes return. The main agent compares disagreements and writes the selected plan.

## 3. Candidate creation

For a full competition task, create five isolated candidate workspaces:

```text
.studio/experiments/<task-id>/
  candidate-01/
  candidate-02/
  candidate-03/
  candidate-04/
  candidate-05/
```

Give each creator identical acceptance criteria and platform budgets. Candidates must not edit shared production files. If the task does not benefit from five materially different implementations, use fewer candidates and explain why.

## 4. Anonymous evaluation

Remove creator identity and planning/debate history from candidate packages. Give the same task brief, candidate artifacts and scorecard to the evaluator. It scores correctness, requirements, visual coherence, performance, robustness, maintainability and test evidence. Apply critical-failure rules before considering total scores. Require evidence rather than persuasive prose.

## 5. Refinement

The refiner receives the chosen candidate, scorecard and verified defects in a new isolated workspace. It must preserve the original candidate, fix blockers first, avoid scope creep and run before/after regression tests. If no material improvement can be justified, it should leave the candidate unchanged and explain why.

## 6. Integration

Integrate only the selected refined version. Keep changes scoped, preserve a rollback point and rerun focused scene/import checks before broader tests. Do not delete the other candidate evidence until regression passes.

## 7. Blind audit

Create a fresh reviewer context. Do not include author identity, candidate ID, evaluator ranking, vote totals, earlier discussions or winner status. Give it only the objective, acceptance criteria, anonymized result, reproduction steps, test evidence and rubric. If the result cannot be meaningfully anonymized, disclose that limitation rather than calling it blind.

## 8. Decision gate and regression

Verify each audit finding. Fix valid material defects in isolation and re-audit affected behavior. Then run relevant unit, integration, scene, runtime, performance and export checks. Record checks that could not run.

## 9. Stop conditions

Stop when acceptance criteria pass, the task budget is used, or an external blocker needs a decision. Never run indefinite autonomous loops. Do not commit, push, publish, buy assets or overwrite user work unless explicitly authorized.
