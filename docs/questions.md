# Questions

Questions about the agent setup, such as the pipeline, that experiments answer. Each recurring question has a section with its latest answer. The others are listed in [One-off questions](#one-off-questions).

Work on `pipeline-experiment` or its script that an experiment needs first goes into the [TODO list](todo/ideas.md).

Each recurring question has these parts:

- **Experiment**: what to compare, on which inputs. When an option wins is described in [Comparing options](experiment-design.md#comparing-options).
- **Answer**: what holds right now and how certain it is. It is rewritten after each experiment. A new model or a change to the tested part of the pipeline can make it outdated.
- **Evidence**: the result of each experiment with its model, the latest first. An entry stays when the answer changes.

When a new result disagrees with an earlier one:

- If the model or the pipeline changed, the new result is the answer, which names the change.
- Otherwise the question is open and needs more runs.

## Is the pipeline better than a plain session?

- **Experiment**: the pipeline against a plain session with the same idea, on a small and a large input. It needs the idea "Runs without the pipeline" in the [TODO list](todo/ideas.md) first.
- **Answer**: Unknown.
- **Evidence**:
  - [2026-12-24](../records/2026-12-24-evaluation-command/notes.md), Opus 5.6: one run against a conversation, not a fair comparison. Both got the numbers right, the pipeline with about four times the code.

## Is the Plan stage worth its cost?

- **Experiment**: the pipeline against one without the Plan stage, in which Execution works from the task. Use `flow-layout` as a small change and `scoped-override` as one with design decisions. The record of 2026-12-24 holds a prototype as `bundles/no-plan.bundle`, which has to be moved to the current pipeline.
- **Answer**: Not decided. Runs without it were cheaper and passed the same checks. The answer decides whether the idea "Item size triage" in `snap/docs/todo/ideas.md` is worth it.
- **Evidence**:
  - [2026-12-24](../records/2026-12-24-without-plan-and-sonnet-reviews/comparison.md), Opus 5.6: 15% cheaper for `flow-layout` (2 runs) and 34% for `scoped-override` (4 runs).

## How many reviews are worth their cost?

- **Experiment**: the current limits of the reviews against one review per stage, on `flow-layout` and `scoped-override`.
- **Answer**: Not tested. Later reviews seem to pay off only for a change with design decisions.
- **Evidence**:
  - [2026-12-24](../records/2026-12-24-without-plan-and-sonnet-reviews/findings.md), Opus 5.6, partly with Sonnet 5.6 in the reviews: after the first full review of a stage, none of 10 found anything for `flow-layout`, but 20 of 26 did for `scoped-override`.
  - [2026-12-23](../records/2026-12-23-baseline/report.md), Opus 5.6: none of 5 found anything for `flow-layout`. For `scoped-override`, they found real problems, such as a crash.

## Where is a cheaper model enough?

- **Experiment**: the pipeline against one whose subagents use a cheaper model for a part of the work, on `flow-layout` and `scoped-override`. Wait for a few recorded pipeline runs on real items, which show what inputs matter.
  - **In the reviews**: a small saving needs about ten runs per option. Fewer findings are no sign of a better result, since a cheaper model can miss problems.
  - **In all stages**: if the quality is the same, options for single stages are not needed.
- **Answer**: Not decided for the reviews, without a sign of a clear saving. Not tested for the stages.
- **Evidence**:
  - [2026-12-24](../records/2026-12-24-without-plan-and-sonnet-reviews/comparison.md), Opus 5.6 with Sonnet 5.6 in the reviews: the same checks passed. It cost 3% more for `flow-layout` and 19% less for `scoped-override`, with 3 runs each.

## Which model and effort give the best result for their cost?

- **Experiment**: one option per model or effort for the whole run, on `flow-layout` and `scoped-override`.
- **Answer**: Not tested. The experiments so far used Opus 5.6 with effort `medium`, except for the reviews of one option.

## How much does a detailed idea improve the result?

- **Experiment**: the same change as a loose idea, as a well-defined one and as a task an earlier run wrote. Only `flow-layout` has both versions of the idea so far.
- **Answer**: Not tested.

## How much do identical runs differ?

- **Experiment**: none of its own, since the baseline of every experiment shows it.
- **Answer**: By about 13 to 22% of the mean cost for code, and 33% for documentation.
- **Evidence**:
  - [2026-12-24](../records/2026-12-24-without-plan-and-sonnet-reviews/comparison.md), Opus 5.6: 17% for `flow-layout` and 22% for `scoped-override`, with 3 runs each.
  - [2026-12-23](../records/2026-12-23-baseline/report.md), Opus 5.6: 13% for `flow-layout`, 17% for `scoped-override` and 33% for `core-readme`, with 3 runs each.

## One-off questions

One bullet each, starting with a bold name. An entry states the question and, if known, the options to compare and the inputs to use. It is removed once its question is answered, which can take several experiments, such as one per package of its inputs.
