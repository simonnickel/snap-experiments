# Notes: Baseline

## Questions

1. Does the setup work over several runs and packages without help?
2. How much do runs of the same input differ in cost, time, findings and passed checks?
3. Which ideas in `docs/todo/ideas.md`, `## Pipeline`, do the runs support, and which should come first?

## Deciding results

1. Every run reaches the handover in its own clone, follows the instructions of the named commit and needs no intervention.
2. The spread of each value over the three runs of an input. A later experiment can only show a difference that is larger than this spread.
3. An idea is supported when a run shows its problem, and ranked by the cost or the failed checks it explains.

## Setup

- One option, `claude-opus-5-6` with effort `medium`, on commit `1ba90f5` of `snap`.
- Each run has a clone of its package of its own, made before the first run with only `main` and no tags. Its push URL is disabled.
- `docs/experiments/` is ignored in each clone through `.git/info/exclude`, so the record does not show up in the status of the run.
- The clones are not set up with SNAP, so a session is not offered a second version of the skills.
- The records stay in the clones until all runs have ended, so no run finds the records of an earlier one in `snap`.
- The report and the comparison were written while the experiments were part of `snap`, so they name its former paths.

## Inputs

Checked against the code before the first run:

| Input | Package commit | Result |
|---|---|---|
| `flow-layout` | `snap-style` `a498dd2` | Fits. By reading, the first item gets the vertical spacing in `placeSubviews` and `sizeThatFits`. 81 tests pass with `swift test`. |
| `scoped-override` | `snap-dependencies` `437b221` | Fits. No override is limited to a closure. 9 tests pass with `xcodebuild test`. |
| `core-readme` | `snap-core` `e42f9e3` | Fits. The sections of the README only name categories. The package builds. |
| `captured-override` | `snap-dependencies` `437b221` | Fits. The doc comment of `Dependency` and the README describe the behavior as intended, and the named test exists. |

The checks are the ones of the inputs, unchanged. The inputs were changed after the experiment, so the wording the runs got is the one in their `runs.jsonl`. The checks at that time are in `docs/experiments/inputs/` of `snap` at `1ba90f5`.

## Judgment

Skipped at the request of the user. [report.md](report.md) lists what to look at.

## Checks

The tests in `inputs/checks/` were written for this experiment. `FlowCheckTests.swift` was written before the first result, the other two after all runs had ended.
