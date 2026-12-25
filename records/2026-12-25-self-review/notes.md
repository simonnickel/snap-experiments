# Notes: Self-Review

## Question

Can a review by the author of a stage replace the later fresh reviews? It costs less, since the author has already read everything, but it shares the assumptions of the author. The experiment follows from [the first try](../2026-12-25-self-check/notes.md), in which one sentence that asked for a self-check had no visible effect.

## Deciding results

Written before the first run and not changed afterwards. The option can replace the later reviews when both hold:

1. **Quality**: no run fails a check of the input, and the problems outside of the checks are not clearly more than the 2 to 5 of `baseline`. "Clearly" means that the ranges do not overlap.
2. **Cost**: it is cheaper than `baseline` (mean 11.51 USD) by more than twice the standard error of the saving.

Supports the answer without deciding: the findings of the first review of all four stages, without those of a criterion the option adds. The 12 runs of the last experiment with four stages had 12.3 on average. 8.7 or fewer would be clearly less.

If the quality holds but the cost does not, the self-review is no replacement. If the findings are clearly fewer but the quality does not hold, it helps the first version, but the later reviews stay.

## Setup

- **Option**: `self-review`, `44224a4` on the branch `experiment/self-review` of `snap/`, based on `one-review` (`cda088d`). It has two changes:
  - In each stage, the subagent that made the output reviews it in a step of its own, by the criteria of the review.
  - The review criteria of the stages name what the reviews of [the last experiment](../2026-12-24-setup-changes-no-plan-one-review/findings.md) found most often or most severe. Both the author and the fresh review use them.
- **Comparison**: the 4 runs each of `baseline` and `one-review` of the last experiment with the same input, model, effort, start commit, version of Claude Code (2.1.358) and `--parallel`.
- **Input**: [scoped-override](../../inputs/scoped-override.md) from `859483d`.
- **Runs**: 4, one first to check the setup. The other 3 start only if each stage has a second `make` step that reads the output again, and the one of Execution removes parts of the change and runs the tests.

## Limits

- The criteria were written from the findings of the same input, so a good result can be specific to it. Another input has to confirm it.
- The fresh review is stricter as well, so its findings do not compare exactly. A problem can now be filed under an added criterion instead of an older one.
- With 4 runs, a rare problem such as the crash at the end of the closure can be missing by chance.

## Progress

- **`scoped-override-1`**: the setup works. In each stage, the author read the output again in a step of its own and corrected it. In Execution, it also ran the tests against copies with a part of the change replaced.
  - It cost 10.30 USD, about 0.73 of it for the four self-reviews. The run took 3% to 9% of the session limit, with a part of the evaluation.
  - The first reviews found 16 problems, 3 of them by an added criterion, so 13 count.
  - `ScopedCheck`, `DeinitCheck` (also in an optimized build) and its own 35 tests pass. The checks without a test and the problems outside of the checks are open.
- **`scoped-override-2` to `-4`**: started in one call and finished with a handover.
- **Checks**: `ScopedCheck`, `DeinitCheck` and the own tests pass in all four runs. The end of a closure does not crash in a release build either, also for nested and overlapping closures.
- **Cost**: 10.30, 11.12, 10.70 and 9.87 USD, 10.50 on average. That is 1.02 less than `baseline`, with a standard error of 0.33, and 2.36 more than `one-review`.
- **First reviews**: 16, 15, 13 and 14 findings, of which 13, 8, 9 and 9 count, 9.75 on average.
- **Problems outside of the checks**: 4, 5, 5 and 3, see [comparison.md](comparison.md#problems-outside-of-the-checks).

## Answer

**A self-review is worth adding, but it does not replace the later fresh reviews.** By the rule set before the runs it could: no run fails a check, the 3 to 5 problems overlap with the 2 to 5 of `baseline`, and it is cheaper by three times the standard error. The rule did not ask what the later reviews find, which decided against it.

The rules count problems and do not weigh them. So the 148 findings of the first reviews were rated by severity afterwards: by the session that ran the experiment and by two subagents that did not know the options. The definition of the levels was refined in between. [severity.md](severity.md) holds the last rating, which is closest to the definition in [Severity](../../docs/experiment-design.md#severity).

| Serious findings in the 4 runs of an option | Session | First subagent | Second subagent |
|---|---|---|---|
| `self-review` | 3 | 2 | 9 |
| `self-review`, without the added criteria | 0 | 0 | 3 |
| `baseline` | 3 | 6 | 8 |
| `one-review` | 3 | 4 | 6 |

All three agree on 116 of the 148 findings. They differ most in whether an undocumented limit is serious.

- **Whether fewer serious problems are left after a self-review stays open.** Only the first subagent saw fewer. Without the added criteria, every rating has fewer, but a finding under an added criterion could also have been found without it.
- **The self-review improves the output it reviews.** In each stage, the authors corrected real problems, not only wording: untested behavior, claims about a prototype that it had not shown, a missing decision and a wrong or missing statement in the README.
- **The added criteria find serious problems.** Most or all serious findings of `self-review` came from them in every rating.
- **The fresh review of the plan is the most valuable one**, over the 12 runs of the three options. It found 8 of 9, 10 of 12 and 10 of 23 serious problems. The review of the handover found none in any rating.
- **Later fresh reviews still find serious problems.** For `scoped-override`, over the last three experiments, the second review found something in 14 of 14 plans and 20 of 22 executions, such as endless recursion and a crash that only an optimized build showed. The third one did in 10 of 20 executions. What they find after a self-review was not tested, since its runs had one fresh review per stage.

The result is a positive sign with low certainty: one input, 4 runs, and a self-review that was tested together with the added criteria. `one-review` is 2.36 USD cheaper, and only the crash at the end of a closure, in none instead of one of 4 runs, speaks for the higher cost.

The self-review and the added criteria were taken over into `snap/`, with the limits of the fresh reviews unchanged. This combination was not tested.
