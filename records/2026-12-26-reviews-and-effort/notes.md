# Notes: Reviews and Effort

The request of the user is kept in [prompt.md](prompt.md). The experiment ran unattended.

## Questions

1. **Reviews**: [How many reviews are worth their cost?](../../docs/questions.md#how-many-reviews-are-worth-their-cost), now that each stage has a self-review. The self-review was never tested together with the current limits of the reviews.
2. **Effort**: [Which model and effort give the best result for their cost?](../../docs/questions.md#which-model-and-effort-give-the-best-result-for-their-cost), limited to one part: does the effort `high` lead to better results than `medium`, and at what cost?

## Deciding results

Written before the first run and not changed afterwards. Quality comes first, cost second.

- **Measure**: the failed checks, and the number of serious and medium problems of the finished change per run. An option has clearly fewer or more problems when the difference to `baseline`, as the mean over both inputs, is more than twice its standard error.
- **Worse**: an option is worse than `baseline` when it has more failed checks or clearly more problems. A result that rests on a single failed check is uncertain.
- **Question 1**: the findings of the later reviews in `baseline` are rated. For each serious one, the comparison states whether the problem would have reached the finished change without that review, and why.
  - One review is enough for an input when none would have and `one-review` is not worse.
  - When one would have, the current limits stay for that input.
  - Any other result, also when this cannot be told, is not decided.
- **Question 2**: `high` is better when it has clearly fewer problems and no more failed checks. Its additional cost is stated, and whether it is worth it is left to the user.
- The findings of the first reviews support the answer to question 2, but do not decide it.
- The quality of the problems matters, not only their number. The serious ones are named, with what would have happened without a fix.
- "Not decided" is a valid result. With 4 runs per option, only a large difference shows, and no difference is no proof of equal quality.

### How the measure is applied

Also written before the first run:

- **Difference**: per input, the mean of the option minus the mean of `baseline`, in problems per run. The difference over both inputs is the mean of the two. Its standard error is half the root of the summed squares of the standard errors of the four means.
- **Room for a difference**: the problems of `scoped-override` had a standard deviation of about 1.5 per run in the last experiment, by another way to count. With 4 runs per option and input, a difference of about 1.5 problems per run would be clear, with 2 runs one of about 2. The baseline had 3.5, so an option can improve by that much for this input. For `core-readme`, no such number exists.
- **What counts as a problem**: one that is confirmed by a test or against the source, and that the change introduces or leaves in what it claims to describe or solve.
  - A problem several solutions share counts once in each. Each problem is checked in every solution of its input.
  - A problem the start commit has as well does not count, unless the idea asks to solve it. A limit that the solution documents where a user sees it does not count.
  - New behavior without a test counts, since the severity levels name it as medium.
  - A failed check of the input does not count again as a problem.
- **Later review**: a full review of a stage after its first one. The check after a resolve is part of the review it belongs to, since `one-review` keeps it.
- **Would have reached the finished change**: judged from the problem at the end of the first review with its resolve and check, and from the later stages, which also run with one review. A problem that only concerns a document of the item does not reach the change by itself.

## Options

All use `claude-opus-5-6`. The commits of `snap/` are pinned in `options.json`.

- **`baseline`**: `3ad07c9` with effort `medium`, the current setup.
- **`one-review`**: `4c5b893` on the branch `experiment/one-review` with effort `medium`. It is `3ad07c9` with a limit of 1 instead of 2 for Plan and 1 instead of 3 for Execution. Those of Task and Handover are 1 already. The self-review and the check after a resolve stay.
- **`high-effort`**: `3ad07c9` with effort `high`.

## Inputs

Both with the text of `## Idea`.

| Input | Package commit | Start |
|---|---|---|
| [scoped-override](../../inputs/scoped-override.md) | `snap-dependencies` `859483d` | A detached worktree, since the current TODO list holds findings of earlier runs |
| [core-readme](../../inputs/core-readme.md) | `snap-core` `f8ae544` | The main checkout, which is at this commit |

The three utilities whose behavior earlier runs of `core-readme` disagreed about are `PickerTapable`, `EmptyNoSpaceView` and `bottomBackground` of `ScrollViewWithBottomView`. The claims about them are checked by running the code.

## Plan of the runs

- The goal is 4 rounds. A round is one call of `scoped-override` and one of `core-readme`, each with `--runs 1 --parallel 3`.
- No round or replacement run starts after 04:45.
- Before each call, `claude -p "/usage"` has to show enough of the session limit. The session limit resets at 02:50.
- First estimates of a call, from about 0.65% of the session limit per USD in the last experiment: 20% to 25%.

## Progress

| Round | Input | Runs | Time | Session limit | Problems |
|---|---|---|---|---|---|
| 1 | `scoped-override` | 1 to 3 | 00:25 to 01:25 | 6% to 31%, with a part of the preparation | None. Each option did what it should. |
| 1 | `core-readme` | 1 to 3 | 01:25 to 02:32 | 31% to 57%, with three reviews of solutions | `core-readme-3` (`high-effort`) is lost, see below. |
| 2 | `scoped-override` | 4 to 6 | 02:32 to 02:36 | – | Stopped by the evaluating session to fix the setup, see below. |
| 2 | `scoped-override` | 7 to 9 | 02:36 to 03:28 | 59% to the reset at 02:50, then up to 16%, with two reviews of solutions | None. |
| 2 | `core-readme` | 4 to 6 | 03:28 to 05:19 | 16% to 62%, with run 7, a comparison and six reviews of solutions | None. `core-readme-6` (`high-effort`) alone took until 05:19. |
| – | `core-readme` | 7 | 03:57 to 05:01 | part of the row above | None. Replacement for `core-readme-3`, started once a run of the call before had ended. For its start, `options.json` held only `high-effort` for a few seconds. |

After the first call:

- **Setup**: every step of `high-effort` ran with effort `high`, the main session and the subagents, by its `metrics.md`. The Plan and Execution stages of `one-review` ended after one review with its check.
- **Estimate**: `high-effort` cost 18.62 USD and took 60 minutes, against 11.46 USD and 28 minutes for `baseline`. It decides how long a call takes, so 3 rounds fit before 04:45 and not 4.

After the second call:

- **Lost run**: Claude Code stopped `core-readme-3` in the Execution stage. A headless session waits at most 10 minutes for a background subagent after its last turn, and the step that resolved the finding of the third Execution review took longer. By its transcript it was not stuck but tried to reproduce the finding in a simulator. The message was "Background tasks still running 10m after the last turn (subagent "Execution stage: make"); stopping them".
- **Fix**: the later calls run with `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=3600000`, which `experiment.py` passes on to the runs. The limit hits a slower option more often, so without the fix it would have removed the slow runs of `high-effort` from the comparison. It changes nothing for a run that did not reach it, so the other runs of round 1 stay.
- **Restart**: round 2 of `scoped-override` had run for about 3 minutes without the fix. It was stopped and started again as runs 7 to 9. Runs 4 to 6 are left out.
- **Estimate**: a round takes about 45% of the session limit, so rounds 2 and 3 together would leave nothing for the evaluation. The plan is round 2 and a replacement for `core-readme-3`.

After the two `medium` runs of round 2 of `core-readme`, at 04:12:

- **Usage**: 41% of the session limit that started at 02:50, with `core-readme-6` and the replacement still running.
- **No round 3**: a third round of `scoped-override` would have fit before 04:45, but not together with the evaluation, so it was not started.

After the last run, at 05:28:

- **Usage**: 64% of the session limit, with every review, comparison and rating done. So the estimate at 04:12 was too high, and round 3 of `scoped-override` would have fit after all.

## Answers

12 runs, 2 per option and input, on Opus 5.6. The numbers are in [comparison.md](comparison.md).

### How many reviews are worth their cost?

**For `scoped-override`, the current limits stay.** Two findings of later reviews in `baseline` were rated serious, both in the Execution stage of `scoped-override-7`, and both would have reached the finished change with one review. The earlier commits of the branch show that neither was documented after the first review, and no later step works on the README or the code. One of the two is a crash that nobody would have been told about. Both runs of `one-review` shipped exactly this problem.

- **Certainty**: medium that later reviews find such problems, since the commits show it directly. Low that the finished change is better overall. One of two baseline runs shipped the same crash, although it had a second review. The difference in problems is not clear (9.5 against 7 per run), and the failed check of `one-review` is a single one that rests on a strict reading.
- **Kind of the problems**: both are limitations of the design that the documentation left out, not mistakes in the code. Three runs suggest on their own to collect these limitations earlier. That could make the later reviews less important, which is not tested.

**For `core-readme`, it is not decided.** None of the 6 findings of later reviews in `core-readme-1` and `-4` was serious, which speaks for one review. But `one-review` failed 8 checks and `baseline` 7, so by the rule it is worse. This rests on a single failed check, whose line the comparison had to draw itself. Without that check, the rule would say that one review is enough. Against it speaks that `core-readme-2` shipped a sample that can crash, which the first review of three other runs found in theirs.

**Cost**: one review saves 24% ± 4%, about 2.80 USD for `scoped-override` and 3 USD for `core-readme`.

### Does effort `high` lead to better results than `medium`?

**Not decided.** `high-effort` has 2.5 fewer serious and medium problems per run, with a standard error of 1.9, so the difference is not clear. It has no more failed checks (0 against 0 and 6 against 7).

- **Direction**: it is better in both inputs and with every way to count, 6 against 7 problems for `scoped-override` and 7 against 11 for `core-readme`. This is a sign and no result. With the same spread, about 5 runs per option and input could show a difference of this size.
- **Cost**: 62% ± 11% more, 5.20 USD for `scoped-override` (42%) and 10 USD for `core-readme` (83%). A run takes 1.6 and 2.2 times as long.
- **First reviews**: they do not show that the first versions are better. They found 1.5 serious problems per run against 1.25, and 8.25 medium ones against 5.5. The reviewers had effort `high` as well, so this can also mean that they look more closely.
- **What the serious findings were**: with `high`, among others an override that leaks out of the closure, an undocumented crash and a sample that can crash. With `medium`, among others two README samples that fail when copied and a sample that can crash. All were fixed before the end. The list is in [comparison.md](comparison.md#findings-of-the-first-reviews).

Equal results are not proven for either question. The small number of runs can hide a real difference.

