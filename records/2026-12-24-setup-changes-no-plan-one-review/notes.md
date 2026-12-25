# Notes: Setup Changes, No Plan, One Review

## Questions

1. **Setup changes**: Did the changes to `snap/` in `13f7523..aa3c939` improve the results? They mainly ask for simpler solutions, for tests that notice missing new behavior and for nothing beyond the plan.
2. **Plan stage**: [Is the Plan stage worth its cost?](../../docs/questions.md#is-the-plan-stage-worth-its-cost)
3. **Reviews**: [How many reviews are worth their cost?](../../docs/questions.md#how-many-reviews-are-worth-their-cost)

## Answers

The values are in [comparison.md](comparison.md), the findings in [findings.md](findings.md).

1. **Setup changes: not decided.** No measure is clearly better or worse for either input, so the runs do not show an improvement.
   - For `flow-layout`, two of the three measures are at zero for nearly every run, so they could not improve.
   - The means lean toward the new setup in two measures: fewer changed source lines (4 against 29 and 237 against 311) and fewer parts that can be removed unnoticed (0 against 0.25 and 2.8 against 4.3). The problems outside of the checks lean the other way (3.5 against 3.0 for `scoped-override`).
   - A check failed in one run of `before` and in none of `baseline`, which can be chance.
   - The cost is the same, with a difference of 5% ± 8%.
2. **Plan stage: not worth its cost by the rule, with a doubt for items with design decisions.** Without it, the runs cost 25% ± 8% less, pass every check and do not have clearly more problems.
   - The saving is certain for `scoped-override`, where each run cost less than each of `baseline`. For `flow-layout` alone, it is not.
   - Equal quality is not certain. For `scoped-override`, the runs without the stage have the most problems of all options (4 to 6 against 2 to 5, mean 5.5 against 3.5), and twice as many of behavior.
   - For `flow-layout`, no run of any option has a problem, so nothing speaks for the stage there.
3. **Reviews: one per stage is worse by the rule, with low certainty.** One of its 8 runs fails a check, the crash at the end of the closure, and none of `baseline` does. Quality comes first, so its saving of 21% ± 9% does not decide.
   - It rests on one run of 4. A run of `before`, with the full number of reviews, fails the same check.
   - The number of problems outside of the checks is about the same (mean 3.8 against 3.5).
   - The saving is clear for `scoped-override` (29%), but over both inputs it depends on the one expensive run of `baseline`.

## Deciding results

Written before the first run and not changed afterwards.

### Question 1

`before` and `baseline` are compared by the mean per run of these measures. Fewer is better for each:

1. confirmed problems outside of the checks
2. parts of the new behavior that can be removed without a test failing
3. lines of the source change, without tests and documents

The setup improved if at least one of them is clearly better for both inputs, none is clearly worse for either and no more checks fail. "Clearly" means that the ranges of the runs do not overlap. The cost is reported, but does not decide.

### Questions 2 and 3

`no-plan` and `one-review` are each compared with `baseline`, as described in [Comparing options](../../docs/experiment-design.md#comparing-options):

- **Quality** comes first. It is the checks and the confirmed problems outside of them, without problems of style. The option is worse when more checks fail, or when its problems are clearly more for an input, with "clearly" as above.
- **Cost** decides with equal quality. The option is cheaper when its mean saving over both inputs is more than twice the standard error of that saving.
- With a few runs per option, only a large difference in the problems shows. Equal quality by this rule is no proof that the quality is the same, so the answer states the kinds of problems as well.

"Not decided" is a valid result for each question.

## Options

All use `claude-opus-5-6` with effort `medium`. The commits of `snap` are pinned in `options.json`.

- **`baseline`**: `aa3c939`, the current setup.
- **`before`**: `13f7523`, the baseline of the last experiment, run again.
- **`no-plan`**: `aea07b6` on the branch `experiment/no-plan`. The prototype of the last experiment, moved to `aa3c939`.
- **`one-review`**: `cda088d` on the branch `experiment/one-review`. The limits of Plan and Execution are 1 instead of 2 and 3. Those of Task and Handover are 1 already.

## Inputs

Both as the well-defined idea. The runs start from a detached worktree, since the current `docs/todo/ideas.md` of both packages holds findings of earlier runs. The current commits differ from the start commits only in that file.

| Input | Package commit |
|---|---|
| `flow-layout` | `snap-style` `4f9c819` |
| `scoped-override` | `snap-dependencies` `859483d` |

## Plan of the runs

- The goal is 4 rounds. A round is one call of `flow-layout` and one of `scoped-override`, each with `--runs 1 --parallel 4`.
- No round or replacement run starts after 06:15.
- Before each call, `claude -p "/usage"` has to show enough of the session limit. First estimates are 12% for `flow-layout` and 25% for `scoped-override`.

## Decisions during the experiment

The user was away and asked for decisions without questions.

- **How does the criterion "Beyond the plan" read in `no-plan`?** "Beyond the task: a part of the change that the task and the conventions do not call for."
- **Which problem counts as a confirmed problem outside of the checks?** Decided after round 1, before a solution was read. It is confirmed by a test or against the source, and the change introduces it or claims to solve it. It concerns the behavior, the public API or a wrong statement in the documentation. The following do not count and are listed apart:
  - style, wording and structure
  - missing tests, which measure 2 covers
  - a problem that the start commit has as well and the change does not make worse
  - a limit that the solution documents where a user of the API sees it
- **How is a problem that several solutions share counted?** Once per solution, and all solutions of an input are checked for it.
- **Which problems of `scoped-override` count?** Decided per problem, not per solution, after the comparison of rounds 1 and 2, whose options were known to the one who decided. Rounds 3 and 4 are counted by the same list. Each counts once per solution where it is present and not documented, also not by a general statement:
  - An unrelated dependency that is first resolved in the closure is discarded after it.
  - A mock of an outer closure is another instance after a nested closure for another key.
  - An unrelated dependency that needs the main actor crashes when it is resolved off the main actor in the closure, with or without an earlier `onMainActor` override. One problem, since it has one cause.
  - A dependent cached in the closure after an `override` in it shows another value after the closure than in it.
  - The instance of an `override` set in the closure is replaced after it.
  - Any other row of the comparison that the start commit does not have, such as an override that outlives its closure.
  - A statement of the documentation that the change adds and that is wrong, or that the change makes wrong, such as "One instance per `KeyPath`" in the README.

  Not counted, since the start commit has them as well: a scoped override while a dependency is built, `override` and `reset` that release instances under the lock, an endless repetition of slow builds, the visibility in the whole process, a wrong type of a factory, a `reset()` in two steps, the comment on the depth of `resolve` and README examples without `.serialized`. The crash at the end of the closure is a check of the input, so it does not count twice.
- **How finely are the kinds of `removals.md` split?** Decided after 6 solutions of `scoped-override` were tested, since the testers split the kinds 9 and 14 differently. The section "Parts of `scoped-override`" of `removals.md` lists the parts, and each solution is tested for all of them. A kind still counts once.
- **Do the statement D9 and the task of row 31 count?** Both are in the comparison of [comparison.md](comparison.md#scoped-override-1), and the list above includes them, so they count. They are debatable, so the numbers without them are stated as well. No answer depends on them.
- **How is `one-review` judged after a single failed check?** As the rule states: more checks fail, so it is worse. The answer names how little supports it.

## Progress

The helper scripts are not part of the record. Each call is the `run` command of `experiment.py` with the text of the idea, started in `.worktrees/experiment-start` of the package.

| Round | Input | Runs | Time | Session limit | Problems |
|---|---|---|---|---|---|
| 1 | `flow-layout` | 1 to 4 | 23:31 to 23:59 | 4% to 20% | None. Each option did what it should. |
| 1 | `scoped-override` | 1 to 4 | 00:00 to 00:31 | 0% to 26% | None. Each option did what it should. |
| 2 | `flow-layout` | 5 to 8 | 00:32 to 00:52 | 26% to 39% | None |
| 2 | `scoped-override` | 5 to 8 | 00:52 to 01:23 | 39% to 63% | None |
| 3 | `flow-layout` | 9 to 12 | 01:24 to 01:47 | 63% to 77% | None |
| 3 | `scoped-override` | 9 to 12 | 05:01 to 05:38 | 0% to 27% | None |
| 4 | `flow-layout` | 13 to 16 | 05:39 to 06:14 | 27% to 48%, with a part of the evaluation | None |
| 4 | `scoped-override` | 13 to 16 | 06:14 to 06:56 | 48% to 73%, with a part of the evaluation | None |

All 32 planned runs finished, and none was lost.

After round 1, the estimates are 16% of the session limit for `flow-layout` and 26% for `scoped-override`.

The results of the evaluation are in [comparison.md](comparison.md). The runs of rounds 1 to 3 were evaluated while later rounds were still running.
