# Notes: Self-Check

## Question

Does the output of a stage get better when its author checks it against the criteria of the review first? This experiment tests only the Task stage, to decide whether a test of all stages is worth its cost.

It follows from the findings 1.13, 2.2 and 2.5 to 2.7 of [the last experiment](../2026-12-24-setup-changes-no-plan-one-review/findings.md). The criteria cover nearly all of its 356 stage findings, but only the reviewer is told to use them.

## Deciding results

Written before the first run and not changed afterwards. The line is worth a test of all stages when both hold:

1. The first review of the task finds clearly less than in the runs of the comparison: the difference of the means is more than twice its standard error.
2. The Task stage does not cost clearly more, by the same measure.

If the first does not hold, the idea is dropped. Reported as well, without deciding: in how many runs the first review still finds that an existing override or a reset in the closure is not covered or contradicts another requirement.

## Setup

- **Option**: `self-check`, `295233a` on the branch `experiment/self-check` of `snap/`, which adds one line to `### Working on a stage` of `pipeline-overview.md` at `aa3c939`. Its runs are told to end after the Task stage.
- **Comparison**: the 12 runs of `scoped-override` of the last experiment with the options `baseline`, `no-plan` and `one-review`. Their Task stage has the same instructions, apart from the names of the later stages in `no-plan`.
  - Findings of the first review: 4, 3, 3, 4, 5, 7, 5, 3, 5, 3, 3 and 3, mean 4.0.
  - Cost of the stage: mean 1.30 USD, 1.03 to 1.59, from its share in `metrics.md` and the cost of the run.
  - The first review found the gap with the existing override or a reset in 11 of the 12.
- **Input**: [scoped-override](../../inputs/scoped-override.md) from `859483d`. `flow-layout` is left out, since its first review finds only 1.9 problems on average.
- **Runs**: 6, one first to check the setup, then 5, with `--parallel 4` as in the comparison.

## Limits

- Problems of the other stages, such as a missing trailing comma or test, do not show here.
- The runs of the comparison were not told to end early.
- The number of findings is a measure of the review as well, not only of the task.

## Progress

- **`scoped-override-1`**: ended after the Task stage as told. The first review found 4 problems, the gap with the existing functions among them. The stage cost 1.83 USD of 2.23 for the run. The prompt of the author named the check, but its transcript shows none: it wrote the document in one call and replied `done`, without reading it again. The other 5 runs are not started, since the option does not visibly do what it should.
- **Ended after this run**: the question continues in [the self-review](../2026-12-25-self-review/notes.md), where the check is a step of its own and replaces reviews. The run does not show that a self-check is useless, only that the sentence was not visibly followed.
