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

- **Experiment**: the pipeline against one without the Plan stage, in which Execution works from the task. Use `flow-layout` as a small change and `scoped-override` as one with design decisions. The latest record in the evidence holds a prototype as `bundles/no-plan.bundle`, which has to be moved to the current pipeline.
- **Answer**: Not for a small change, where no run of any option had a problem. Open for a change with design decisions: the runs without it cost a quarter less and passed every check, but had more problems outside of the checks, which can be chance. About 4 more runs of `scoped-override` per option could show it. The answer decides whether the idea "Item size triage" in `snap/docs/todo/ideas.md` is worth it.
- **Evidence**:
  - [2026-12-24, second experiment](../records/2026-12-24-setup-changes-no-plan-one-review/notes.md#answers), Opus 5.6: 25% ± 8% cheaper with 4 runs per input, 24% for `flow-layout` and 26% for `scoped-override`. Every run passed every check. For `scoped-override`, 5.5 instead of 3.5 problems per run outside of the checks, with overlapping ranges.
  - [2026-12-24](../records/2026-12-24-without-plan-and-sonnet-reviews/comparison.md), Opus 5.6: 15% cheaper for `flow-layout` (2 runs) and 34% for `scoped-override` (4 runs).

## How many reviews are worth their cost?

- **Experiment**: the current limits of the reviews against one review per stage, on `flow-layout` and `scoped-override`.
- **Answer**: Keep the current limits for a change with design decisions, with low certainty, also with the self-review the pipeline has since then. One review per stage saved a fifth, but a crash reached the finished change in one of 4 runs. One run with the current limits had the same crash. Second reviews nearly always found something, also serious problems. What they find after a self-review is open. For a small change, later reviews found only gaps in tests and wording, so one review seems enough.
- **Evidence**:
  - [2026-12-25](../records/2026-12-25-self-review/notes.md#answer), Opus 5.6: with a self-review and one fresh review per stage, 9% cheaper than the current limits, with 4 runs of `scoped-override`. Every run passed every check. How many serious problems were left differed between three ratings.
  - [2026-12-24, second experiment](../records/2026-12-24-setup-changes-no-plan-one-review/notes.md#answers), Opus 5.6: 21% ± 9% cheaper with 4 runs per input, but not without the most expensive run of the baseline. One run of `scoped-override` failed a check, none of the baseline did. In the other options, 9 of 16 later full reviews found nothing for `flow-layout` and 6 of 30 for `scoped-override`.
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
- **Answer**: Mostly by 8 to 22% of the mean cost for code, but a single run can cost far more, up to 79%. By 33% for documentation. The number of problems differs as well, such as 2 to 5 per run.
- **Evidence**:
  - [2026-12-24, second experiment](../records/2026-12-24-setup-changes-no-plan-one-review/comparison.md#dependence-on-one-run), Opus 5.6: 79% for `flow-layout`, 37% without its most expensive run, and 8% for `scoped-override`, with 4 runs each.
  - [2026-12-24](../records/2026-12-24-without-plan-and-sonnet-reviews/comparison.md), Opus 5.6: 17% for `flow-layout` and 22% for `scoped-override`, with 3 runs each.
  - [2026-12-23](../records/2026-12-23-baseline/report.md), Opus 5.6: 13% for `flow-layout`, 17% for `scoped-override` and 33% for `core-readme`, with 3 runs each.

## One-off questions

One bullet each, starting with a bold name. An entry states the question and, if known, the options to compare and the inputs to use. It is removed once its question is answered, which can take several experiments, such as one per package of its inputs.
