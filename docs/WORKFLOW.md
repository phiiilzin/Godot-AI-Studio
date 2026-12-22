# Production workflow

## 1. Task brief

Copy [task-brief.md](../templates/task-brief.md). Define target engine, renderer, device, objective, constraints, acceptance criteria, performance budgets and test plan.

## 2. Planning

For a major component, run three independent read-only planning passes:
- technical architecture and Godot implementation;
- environment/art/visual direction;
- gameplay/player experience.

Do not share plans until all passes return. The main agent compares disagreements and writes the selected plan.

## 3. Candidate creation

For a full competition task, create five candidate workspaces, for example:

```text
.studio/experiments/<task-id>/
  candidate-01/
  candidate-02/
  candidate-03/
  candidate-04/
  candidate-05/
```

Give each creator identical acceptance criteria and platform budgets. Candidates must not edit shared production files. If the task does not benefit from five materially different implementations, use the standard path instead and explain why.

## 4. Evaluation and integration

Score each candidate using the same rubric. Require artifacts and test evidence. A candidate with impressive prose but broken scenes loses to one that opens and passes checks. Integrate only the selected candidate and keep the others until regression is complete.

## 5. Blind audit

Create a sanitized review packet. Do not include author identity, candidate ID, vote total, earlier discussions or winner status. Ask a fresh auditor to inspect the output against the specification. If the result cannot be meaningfully anonymized, disclose that limitation rather than calling it blind.

## 6. Regression and approval

Run the smallest relevant checks first, then broader checks. Use Godot headless import/scene checks where supported, the project's automated tests, runtime playthrough and target-device profiling. Record checks that could not run.

## 7. Stop conditions

Stop when acceptance criteria pass, the task budget is used, or an external blocker needs a decision. Never run indefinite autonomous loops. Do not commit, push, publish, buy assets or overwrite user work unless explicitly authorized.
