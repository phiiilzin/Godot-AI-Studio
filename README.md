# Godot AI Studio

**An evidence-driven AI game-development workspace for Godot, Blender and procedural 3D production.**

This repository equips Codex with reusable project guidance, specialized skills, custom subagents, integration records, validation tools and a repeatable production workflow. The initializer copies the Studio rules into the actual game repository so Codex loads them while working on that game. It is a development framework, not a one-click game generator: it helps agents plan, create, test and improve real projects while keeping decisions, compatibility and evidence visible.

## Supported baseline

- Godot 4.8 projects using GDScript (the configured default; project-specific versions can differ).
- Blender as the general-purpose 3D creation tool.
- Linux/Debian as the primary automation environment.
- Android/mobile and desktop targets, selected per game.
- Codex CLI with project skills and custom subagents.

## Install

From your Debian terminal:

```bash
git clone https://github.com/phiiilzin/Godot-AI-Studio.git
cd Godot-AI-Studio
bash scripts/install.sh
```

Then run:

```bash
python3 scripts/doctor.py
codex
```

The installer copies the 11 Studio skills into `~/.agents/skills` and the 11 custom agent profiles into `~/.codex/agents`, using managed paths so it preserves unrelated user files. If Codex CLI, Node.js 20+ and Godot 4.5+ are detected, it offers to register Godot MCP Runtime in your user Codex config. That optional step makes a timestamped backup first and asks permission; it does not download the MCP package until Codex launches it through `npx`. The base installer never replaces your Codex config, installs Godot/Blender binaries, silently installs Blender addons, or changes system packages. Use `GODOT_AI_STUDIO_SKIP_MCP=1 bash scripts/install.sh` to skip the optional MCP prompt.

To check the repository without installing anything:

```bash
python3 scripts/validate_registry.py
python3 scripts/doctor.py
```

## Start using it in a game repository

Open Codex in the actual game repository and give it a bounded task. Example:

> Read the installed Godot AI Studio skills and agents. First inspect this project and its constraints. For this major system, use three independent planning passes, then five isolated candidate implementations if the alternatives are meaningfully different. Compare them against the written acceptance criteria, integrate only the best candidate, run the available Godot tests and runtime checks, then request a blind audit that receives only the specification, anonymized result and scoring rubric. Do not claim success without test evidence. Stop before destructive operations or external purchases.

Use the full production process for substantial components. Small bug fixes should use a lighter path so the workflow does not burn time and tokens needlessly.

## What is included

- `AGENTS.md`: permanent project rules and definition of done.
- `.agents/skills/`: task-specific workflows for Godot, Blender, terrain, procedural worlds, VFX, AI, QA and performance.
- `.codex/agents/`: planning, creator, integration, runtime QA and blind-audit agent profiles.
- `integrations/registry.json`: candidate integrations with purpose, status, constraints and license review notes.
- `scripts/`: safe installer, optional MCP setup, game-project initializer and local validation/diagnostic tools.
- `docs/`: architecture, workflow, compatibility, licensing and benchmark guidance.
- `benchmarks/`: a repeatable vertical-slice benchmark to validate the studio before trusting it with a full game.

## Important limits

No repository can guarantee a perfect game or unlimited autonomous work. Codex subagents consume additional tokens, share the parent session's permission policy, and can conflict if multiple agents edit the same files. The workflow therefore separates planning, isolated candidates, integration and review. Subjective qualities such as fun, fear, pacing and visual taste still need human judgement.

The installer does not silently install every external integration. MCP servers and Godot add-ons have different runtimes, licenses, operating-system support and version requirements. Review `docs/INTEGRATIONS.md` before enabling one.

## Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [Production workflow](docs/WORKFLOW.md)
- [Integration setup and compatibility](docs/INTEGRATIONS.md)
- [License and security rules](docs/SAFETY_AND_LICENSES.md)
- [Studio benchmark](docs/BENCHMARK.md)
- [Compatibility matrix](docs/COMPATIBILITY_MATRIX.md)

## Repository status

This is the initial framework scaffold. The Godot runtime MCP is an opt-in setup, and every external integration still requires compatibility testing on the machine that will run it. A repository validation workflow checks the framework files; it does not certify an external tool, a target-device build or a finished game.
