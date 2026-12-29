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

- **Experiment**: the pipeline against a plain session with the same idea, and a path in between: a plain session that gets one fresh review and resolves its findings. The sessions keep the conventions. Next, add a plain session that is asked to look for the limits of its change and to document them, since the options differ mostly in the limits they tell. Use `setting-migration` and a new input that changes code, since the pipeline was improved with the others.
- **Answer**: Yes for a change that extends an API with design decisions (`scoped-override` and `setting-migration`) and for `core-readme`, documentation of behavior. Not shown for `flow-layout`, a small fix with a precise idea, where it is not worth its cost. The pipeline costs about 14 times as much as a plain session. One fresh review closes about a third of the gap for almost twice the cost of a plain session, but it helped clearly only for `setting-migration`. So a change of an API gets at least one review, and the pipeline where quality matters most. The changes themselves have nearly the same limits with every option. The pipeline mostly finds and documents more of them. Which part of it does that is unknown.
- **Evidence**:
  - [2026-12-27](../records/2026-12-27-one-review/notes.md#answer), Opus 5.6: for `scoped-override` and `setting-migration` together, 13.0 serious and medium problems per run for a plain session, 10.7 with one review and 6.3 for the pipeline, for 0.92, 1.68 and 12.77 USD, with 6, 6 and 3 runs per input. The review is clearly better than none for both inputs together and for `setting-migration` (12.0 instead of 16.2), but not for `scoped-override` (9.3 instead of 9.8). The pipeline is clearly better than both for each input. The failed checks do not differ clearly.
  - [2026-12-26, second experiment](../records/2026-12-26-pipeline-or-plain/notes.md#answer), Opus 5.6: 7.8 instead of 12.2 serious and medium problems per run for `scoped-override` and 13.8 instead of 20.0 for `core-readme`, with 5 runs each, and 0.8 instead of 3 failed checks for `core-readme`. For `flow-layout`, every run passed every check, with 0 instead of 0.5 problems (2 and 4 runs). `plain` is 93% cheaper for each input.
  - [2026-12-24](../records/2026-12-24-evaluation-command/notes.md), Opus 5.6: one run against a conversation, not a fair comparison. Both got the numbers right, the pipeline with about four times the code.

## Is the Plan stage worth its cost?

- **Experiment**: the pipeline against one without the Plan stage, in which Execution works from the task. Use `flow-layout` as a small change and `scoped-override` as one with design decisions. The latest record in the evidence holds a prototype as `bundles/no-plan.bundle`, which has to be moved to the current pipeline.
- **Answer**: Not for a small change, where no run of any option had a problem. Open for a change with design decisions: the runs without it cost a quarter less and passed every check, but had more problems outside of the checks, which can be chance. About 4 more runs of `scoped-override` per option could show it. The answer decides whether the idea "Pipeline levels" in `snap/docs/todo/ideas.md` is worth it.
- **Evidence**:
  - [2026-12-24, second experiment](../records/2026-12-24-setup-changes-no-plan-one-review/notes.md#answers), Opus 5.6: 25% ± 8% cheaper with 4 runs per input, 24% for `flow-layout` and 26% for `scoped-override`. Every run passed every check. For `scoped-override`, 5.5 instead of 3.5 problems per run outside of the checks, with overlapping ranges.
  - [2026-12-24](../records/2026-12-24-without-plan-and-sonnet-reviews/comparison.md), Opus 5.6: 15% cheaper for `flow-layout` (2 runs) and 34% for `scoped-override` (4 runs).

## How many reviews are worth their cost?

- **Experiment**: the current limits of the reviews against one review for Plan and Execution, on `flow-layout` and `scoped-override`. The latest record holds the change as `bundles/one-review.bundle`.
- **Answer**: Keep the current limits for a change with design decisions, also with the self-review. One review saves about a quarter, but later reviews still found two serious problems that would have reached the finished change, both limitations that the documentation left out. That the finished change is better overall is not shown. For documentation, it is not decided: no later finding was serious, but one more check failed with one review. For a small change, one review seems enough, which was not tested with the self-review. Next, test whether a list of the limitations in the plan replaces the later reviews.
- **Evidence**:
  - [2026-12-29, second experiment](../records/2026-12-29-cheaper-model/measures.md#patterns), Opus 5.6: with the current limits, 7 of 16 later full reviews found nothing for `scoped-override` and `setting-migration`, with 3 runs each. One of the others found a loss of data that the documentation would have led to.
  - [2026-12-27](../records/2026-12-27-one-review/measures.md), Opus 5.6: with the current limits, each of the 18 later full reviews found something for `scoped-override` and `setting-migration`. The severity was not rated.
  - [2026-12-26](../records/2026-12-26-reviews-and-effort/notes.md#answers), Opus 5.6: with the self-review in both options, 24% ± 4% cheaper with 2 runs per input. For `scoped-override`, one run with one review failed a check, none with the current limits did, and 9.5 instead of 7 serious and medium problems were left per run. For `core-readme`, 8 instead of 7 checks failed in total. 3 of 10 later full reviews found nothing.
  - [2026-12-25](../records/2026-12-25-self-review/notes.md#answer), Opus 5.6: with a self-review and one fresh review per stage, 9% cheaper than the current limits, with 4 runs of `scoped-override`. Every run passed every check. How many serious problems were left differed between three ratings.
  - [2026-12-24, second experiment](../records/2026-12-24-setup-changes-no-plan-one-review/notes.md#answers), Opus 5.6: 21% ± 9% cheaper with 4 runs per input, but not without the most expensive run of the baseline. One run of `scoped-override` failed a check, none of the baseline did. In the other options, 9 of 16 later full reviews found nothing for `flow-layout` and 6 of 30 for `scoped-override`.
  - [2026-12-24](../records/2026-12-24-without-plan-and-sonnet-reviews/findings.md), Opus 5.6, partly with Sonnet 5.6 in the reviews: after the first full review of a stage, none of 10 found anything for `flow-layout`, but 20 of 26 did for `scoped-override`.
  - [2026-12-23](../records/2026-12-23-baseline/report.md), Opus 5.6: none of 5 found anything for `flow-layout`. For `scoped-override`, they found real problems, such as a crash.

## Where is a cheaper model enough?

- **Experiment**: the pipeline against one whose subagents use a cheaper model for a part of the work, on `scoped-override` and `setting-migration`. Wait for a few recorded pipeline runs on real items, which show what inputs matter.
  - **In the reviews**: a small saving needs about ten runs per option. Fewer findings are no sign of a better result, since a cheaper model can miss problems.
  - **In a part of the stages**: Sonnet only in the work or only in the reviews, to show which of them leaves the problems. Sonnet only in the Handover needs few runs, since that stage cannot change the code.
  - **In the main session**: Sonnet runs the main session, and Opus every step for which Sonnet is not shown to be enough. `step-values.json` has to name `opus` for these steps, since a step without a value uses the model of the session. The estimated saving is 8 to 10%. Check whether Sonnet follows the loop of each stage, and compare the final messages, since the main session can notice a problem that every step missed.
- **Answer**: Not in all stages. Sonnet saves 32% there, but leaves clearly more serious and medium problems, most of them limits the documentation does not tell. For a small fix, it left a gap in the tests in both runs. Not decided for Task and Handover together, which saves 12%: the two inputs point in opposite directions, and more runs would cost more than the saving brings back in about 80 runs. Not decided for the reviews alone. Haiku reaches the handover, but its only run failed 3 of 15 checks.
- **Evidence**:
  - [2026-12-29, second experiment](../records/2026-12-29-cheaper-model/notes.md#answer), Opus 5.6 with Sonnet 5.6: for `scoped-override` and `setting-migration` together, with 3 runs each, 3.67 ± 1.35 more serious and medium problems per run with Sonnet in all stages, and 1.33 ± 1.26 more with Sonnet in Task and Handover. Two of six runs with Sonnet in all stages failed a check. For `flow-layout`, 1 instead of 0 problems, with 2 runs each.
  - [2026-12-24](../records/2026-12-24-without-plan-and-sonnet-reviews/comparison.md), Opus 5.6 with Sonnet 5.6 in the reviews: the same checks passed. It cost 3% more for `flow-layout` and 19% less for `scoped-override`, with 3 runs each.
  - [2026-12-29](../records/2026-12-29-haiku-trial/notes.md#answers), Opus 5.6 with Haiku 5.5 in all steps: one run of `scoped-override` for 3.31 USD. Its reviews missed all three failed checks, one of them a crash.

## Which model and effort give the best result for their cost?

- **Experiment**: one option per model or effort for the whole run, on `flow-layout` and `scoped-override`.
- **Answer**: Not decided for effort `high` against `medium` with Opus 5.6. `high` left fewer problems for both inputs, but the difference can be chance, and it costs 62% more. A difference of this size takes about 9 runs per option and input to show reliably, 7 more than so far, for about 450 USD. Other models and efforts are not tested.
- **Evidence**:
  - [2026-12-26](../records/2026-12-26-reviews-and-effort/notes.md#answers), Opus 5.6: `high` is 42% more expensive for `scoped-override` and 83% for `core-readme`, with 2 runs per input. 6 instead of 7 and 7 instead of 11 serious and medium problems per run, together 2.5 fewer with a standard error of 1.9. No more failed checks.

## How much does a detailed idea improve the result?

- **Experiment**: the same change as a loose idea, as a well-defined one and as a task an earlier run wrote. Only `flow-layout` has both versions of the idea so far.
- **Answer**: Not tested.

## How much do identical runs differ?

- **Experiment**: none of its own, since the baseline of every experiment shows it.
- **Answer**: Mostly by 8 to 26% of the mean cost for code, but a single run can cost far more, up to 79%. By 5 to 33% for documentation. The number of problems differs as well, such as 6 to 10 or 9 to 19 per run. Plain sessions differ by 3 to 28% of their cost and 9 to 14 or 13 to 22 problems.
- **Evidence**:
  - [2026-12-29, second experiment](../records/2026-12-29-cheaper-model/comparison.md), Opus 5.6: 8% for `scoped-override` and 19% for `setting-migration`, with 3 runs each, and 3% for `flow-layout` with 2. 5 to 9 serious and medium problems for each of the first two, a standard deviation of 2.1 for both.
  - [2026-12-27](../records/2026-12-27-one-review/comparison.md), Opus 5.6: 13% for `scoped-override` and 26% for `setting-migration`, with 3 runs each. 6 to 7 and 5 to 8 serious and medium problems, a standard deviation of 0.6 and 1.5. For plain sessions with 6 runs each, 21% and 28%, and a standard deviation of 0.8 and 2.6.
  - [2026-12-26, second experiment](../records/2026-12-26-pipeline-or-plain/comparison.md), Opus 5.6: 19% for `scoped-override` and 14% for `core-readme`, with 5 runs each, and 9% for `flow-layout` with 2. 6 to 10 and 9 to 19 serious and medium problems, a standard deviation of 2.0 and 4.4. For plain sessions, it is 1.9 and 1.2.
  - [2026-12-26](../records/2026-12-26-reviews-and-effort/comparison.md), Opus 5.6: 16% for `scoped-override` and 5% for `core-readme`, with 2 runs each. 6 and 8 serious and medium problems, and 9 and 13.
  - [2026-12-24, second experiment](../records/2026-12-24-setup-changes-no-plan-one-review/comparison.md#dependence-on-one-run), Opus 5.6: 79% for `flow-layout`, 37% without its most expensive run, and 8% for `scoped-override`, with 4 runs each.
  - [2026-12-24](../records/2026-12-24-without-plan-and-sonnet-reviews/comparison.md), Opus 5.6: 17% for `flow-layout` and 22% for `scoped-override`, with 3 runs each.
  - [2026-12-23](../records/2026-12-23-baseline/report.md), Opus 5.6: 13% for `flow-layout`, 17% for `scoped-override` and 33% for `core-readme`, with 3 runs each.

## One-off questions

One bullet each, starting with a bold name. An entry states the question and, if known, the options to compare and the inputs to use. It is removed once its question is answered, which can take several experiments, such as one per package of its inputs.
