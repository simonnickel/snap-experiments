@.snap/AGENTS-global.md
@.snap/AGENTS-suite.md

# SNAP Experiments

Experiments that compare changes to the agent setup of the SNAP suite, such as to its pipeline. [README.md](README.md) describes them.

- It lies next to `snap/` in the workspace of the suite, but it is not a package.
- The skills `pipeline-experiment-plan` and `pipeline-experiment` live in `skills/` of this repository and not in `snap/agents/skills/`, since the runs are offered the skills of `snap/`. Committed links in `.claude/skills/` make them available. They have no `snap-` prefix, since `snap-setup-project` manages the links with that prefix.
- The pipeline and `metrics.py` belong to `snap/`. A change to them is made and committed there. It must not reveal how an input is solved, since every run reads `snap/`.
- `records/` is kept for reference. A record is not updated after its experiment is finished.
