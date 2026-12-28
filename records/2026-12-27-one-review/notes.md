# Notes: One Review

Planned with the user on 2026-12-27. It runs unattended. The user names the time they are back when they start it. Without one, ask for it before the first run.

## Question

[Is the pipeline better than a plain session?](../../docs/questions.md#is-the-pipeline-better-than-a-plain-session), with a path in between: is one fresh review enough to get most of what the pipeline brings, so that a change can skip it?

The runs of `pipeline` and `plain` also show whether the win of the pipeline holds for a new input.

## Deciding result

Agreed before the first run and not changed afterwards.

`scoped-override` and `setting-migration` are decided together, since both extend an API with design decisions. A difference is the mean of the differences of both inputs. Its standard error is half of the root of the summed squares of their standard errors.

An option is clearly better than another when one of these holds:

- **Checks**: the other one has at least 0.5 more failed checks per run, as the mean of both inputs, and the additional ones come from at least 2 of its runs.
- **Problems**: the other one has more serious and medium problems per run, and the difference is more than twice its standard error.

When the two contradict each other, the comparison is undecided.

| `baseline` against `plain` | `pipeline` against `baseline` | What follows |
|---|---|---|
| clearly better | not clearly better | The review is enough for this kind of change |
| clearly better | clearly better | A path in between, and the pipeline where quality matters most |
| not clearly better | clearly better | The pipeline stays, one review does not replace it |
| not clearly better | not clearly better | Undecided. `pipeline` against `plain` shows whether its win holds |

- State the result of each input as well. If the two point in opposite directions, say so and do not generalize.
- Both inputs need at least 3 runs per option that count. Otherwise nothing is decided.
- `core-demo` decides nothing with 2 runs per option. It shows the cost of a large change and only a very large difference.
- What follows is a recommendation. The user decides about it.

### What counts as a problem

As in the [last experiment](../2026-12-26-pipeline-or-plain/notes.md#what-counts-as-a-problem).

### What the runs can show

A simulation with the spread of `scoped-override` in the last experiment, a standard deviation of 2.0 for `pipeline` and `baseline` and 1.9 for `plain`. The pipeline had 4.4 fewer problems than `plain` there. How often a comparison is clear, for both inputs together with 5 runs of `pipeline` and 8 of the others:

| Part of the gap the review closes | `baseline` better than `plain` | `pipeline` better than `baseline` |
|---|---|---|
| Three quarters | 100% | 29% |
| Half | 88% | 76% |
| One quarter | 35% | 98% |

- With 5 runs of each option and a decision per input, half of the gap would be found in only about 45% of the cases. That is why the inputs are decided together and the cheap options have more runs.
- "Not clearly better" does not mean equal, so always state the measured difference with its standard error.
- The spread of `setting-migration` is unknown.

## Options

All use `claude-opus-5-6` with effort `medium` and `snap/` at `e56831e`, so they read the same conventions.

- **`baseline`**: a plain session that starts one fresh review with the skill `snap-pipeline-review` and resolves its findings. It is the baseline, since the scripts compare every option with that one, and both comparisons that decide start from it. It uses the skill of the pipeline, so the kind of review is no further difference.
- **`plain`**: a session that is asked to make the change directly and commit it, with the prompt of the last experiment.
- **`pipeline`**: the pipeline as it is.

`pipeline` differs from `baseline` in more than one thing, so the experiment does not show which part of it makes a difference.

## Inputs

All with the text of `## Idea`.

| Input | Kind of change | Package commit | Runs of `pipeline` | Runs of `baseline` and `plain` |
|---|---|---|---|---|
| [scoped-override](../../inputs/scoped-override.md) | Code with design decisions, precise idea | `snap-dependencies` `859483d` | 5 | 8 each |
| [setting-migration](../../inputs/setting-migration.md) | Code with design decisions, precise idea, new input | `snap-settings-service` `ce7175c` | 5 | 8 each |
| [core-demo](../../inputs/core-demo.md) | Complete demo project, vague idea, never run before | `snap-core` `918f062` | 2 | 2 each |

- `859483d` is older than `main`, since the current TODO list of the package holds findings of earlier runs. The others are `main`.
- Start the runs from a detached worktree of the package at its commit, such as `.worktrees/experiment-start`.
- Not used: `core-readme`, since the quality of a README is hard to judge, and `flow-layout`, since no option had a problem there.

## Plan of the runs

A call of a round has `--runs 1 --parallel 3`, so the three options run at the same time.

1. Round 1: `scoped-override`, `setting-migration`
2. Round 2: `scoped-override`, `setting-migration`, `core-demo`
3. Round 3: `scoped-override`, `setting-migration`, `core-demo`
4. The additional runs of the cheap options: for each code input one call with `--option baseline --runs 3 --parallel 3` and one with `--option plain --runs 3 --parallel 3`
5. Rounds 4 and 5: `scoped-override`, `setting-migration`

- With less time, rounds 5 and 4 are left out first, in this order. Only the time and the usage limits decide about it, never the results so far.
- After round 1, and again after the first call of `core-demo`, check in the transcripts:
  - `plain` started no review and used no skill of the pipeline.
  - `baseline` started exactly one review, in a subagent and with the skill `snap-pipeline-review`, resolved its findings and used no other skill of the pipeline.
  - Neither wrote documents of an item, and both committed on a `pipeline/` branch.
  - If an option did something else, change its prompt, leave out its runs and start them again.
- **Cost**: about 270 USD for 48 runs. Known are about 14 USD per run of `pipeline` and 1 USD per run of `plain` for `scoped-override`. The rest are guesses: the same for `setting-migration`, 3 USD per run of `baseline`, and for one run of `core-demo` 25, 5 and 2 USD.
- **Time**: about 13 hours with the evaluation. A call of a code input takes about 45 minutes, the additional runs about 30 minutes together. A call of `core-demo` is guessed at 60 to 90 minutes.
- **Usage**: about 0.65% of the session limit per USD, so about 175% in total. The experiment continues after a reset of the limit.
- Leave about 2.5 hours for the evaluation after the last run. Solutions can be reviewed while later runs work.

## Evaluation

Beyond Phase 3 of `pipeline-experiment`:

- **Both inputs together**: calculate the mean difference and its standard error from `## Differences` of `problem-severity.md`. That table has the differences to `baseline`. Calculate `pipeline` against `plain` from its `## Runs`.
- **Savings**: `measures.md` states them relative to `baseline`, so `pipeline` has a negative one.
- **Time**: `plain` and `baseline` write no `metrics.md`. Take the time of all runs from the first and the last entry of their transcripts.
- **The review of `baseline`**: how many findings it had, how many of them were resolved, and which problems of the finished change it missed.
- **Severity of first reviews**: `severity.py` is not needed, since only `pipeline` has findings files.
- **`core-demo`**: build each demo for iOS and macOS and start it in the simulator. What the design looks like does not count.
- **`setting-migration`**: it has no prepared check tests. Write them against the package before reading a solution, with a store in memory in the place of `.ubiquitous` and a posted notification for a remote change. Adjust them to the API of each solution. The unchanged package already builds with a warning for `@Entry` in `Environment.swift`, which does not count.
- **Also stated, without deciding**: the cost, the time, the size of the change, the tests it adds and the work left to the user.

## Limits

- The pipeline was improved with `scoped-override`, so that input favors it. `setting-migration` is new.
- The runs are unattended. The questions and corrections of the user, which can improve a plain session, are missing.
- The review of `baseline` and the evaluation use the same criteria of `snap/docs/conventions/review.md`. The same holds for the reviews of `pipeline`, but not for `plain`.
- The documents of the pipeline and their traceability do not count.

## What the session may do

Agreed for the unattended run:

- It takes the simplest sensible choice for each open decision and records it here, without asking.
- It commits this folder and `docs/questions.md` on `main` of `snap-experiments`, once at the end and after the check for private content.
- It does not push, merge or delete anything, and does not change `main` of `snap/` or of a package.
- It ends after Phase 4 of `pipeline-experiment`. Phases 5 and 6 wait for the user.

## Progress

Started on 2026-12-27 at 20:42. The user is back at about 07:42 on 2026-12-28, so the last call has to end by about 05:10. That is less than the 13 hours of the plan, so round 5 is left out first, then round 4.

Decided at 03:22 on 2026-12-28, by the time alone:

- `core-demo` is left out of round 3, since its first call took 217 minutes instead of the guessed 60 to 90. It has one run of `baseline` and `plain` and none of `pipeline` that counts, so it only shows the cost.
- Rounds 4 and 5 are left out. Round 3 of the code inputs needs 75 to 105 minutes, by the first two rounds, and the additional runs about 20.

| Round | Input | Runs | Time | Session limit | Problems |
|---|---|---|---|---|---|
| 1 | `scoped-override` | 1 to 3 | 20:43 to 21:35 | 2% to 13%, with the check tests of `setting-migration` | None. Each option did what it should: `plain` used no skill and no subagent, `baseline` started one review in a subagent with `snap-pipeline-review` and resolved its five findings. |
| 1 | `setting-migration` | 1 to 3 | 21:36 to 22:29 | 13% to 24%, with three reviews and check tests | None. Each option did what it should here as well. |
| 2 | `scoped-override` | 4 to 6 | 22:29 to 23:08 | 24% to the reset at 22:40, then up to 6%, with three reviews and check tests | None. |
| 2 | `setting-migration` | 4 to 6 | 23:08 to 23:44 | 6% to 16%, with three reviews and check tests | None. |
| 2 | `core-demo` | 1 to 3 | 23:44 to 03:21 | 16% to 40%, with three reviews of `setting-migration` | `core-demo-3` (`pipeline`) was stopped in the Execution stage after 217 minutes and has no handover, since the script waits at most an hour for a background subagent. It does not count. `baseline` and `plain` did what they should and took 55 and 45 minutes. |
| 3 | `scoped-override` | 7 to 9 | 03:22 to 04:04 | 40% to the reset at 03:40, then up to 5%, with two reviews of `core-demo` | None. |
| 3 | `setting-migration` | 7 to 9 | 04:04 to 04:36 | 5% to 15%, with three reviews and check tests | None. |
| – | `scoped-override`, `baseline` | 10 to 12 | 04:36 to 04:44 | 15% to 19%, with three reviews of solutions | None. |
| – | `setting-migration`, `baseline` | 10 to 12 | 04:44 to 04:50 | 19% to 22% | None. |
| – | `scoped-override`, `plain` | 13 to 15 | 04:50 to 04:54 | 22% to 23% | None. |
| – | `setting-migration`, `plain` | 13 to 15 | 04:55 to 04:58 | 23% to 25% | None. |

## Answer

**One fresh review makes a plain session better, but does not replace the pipeline.** By the table of the deciding result, this is a path in between, and the pipeline where quality matters most. The win of the pipeline over a plain session also holds for the new input. The numbers are in [comparison.md](comparison.md).

| Input | Serious and medium problems per run: `plain`, `baseline`, `pipeline` | `baseline` better than `plain` | `pipeline` better than `baseline` | Cost of a run: `plain`, `baseline`, `pipeline` |
|---|---|---|---|---|
| `scoped-override` | 9.8, 9.3, 6.3 | +0.5 ± 0.45, no | +3.0 ± 0.47, yes | 1.01, 1.83, 14.09 USD |
| `setting-migration` | 16.2, 12.0, 6.3 | +4.2 ± 1.45, yes | +5.7 ± 1.31, yes | 0.82, 1.53, 11.45 USD |
| **Both together** | 13.0, 10.7, 6.3 | **+2.3 ± 0.76, yes** | **+4.3 ± 0.70, yes** | 0.92, 1.68, 12.77 USD |

The failed checks show no clear difference between any two options.

### How certain it is

- **`pipeline` against the others**: clear for each input, for the serious problems alone and without any one run or problem. It has only 3 runs per input, but their results lie outside of the range of the other options for both inputs, except that `setting-migration-6` and the best run of `baseline` have 8 problems each.
- **`baseline` against `plain`**: clear for both inputs together, but only because of `setting-migration`. For `scoped-override`, the review is not shown to help. For the serious problems alone, the difference is just clear.
- **What the difference is**: mostly what the documentation tells. When the limits count that the user is told about as well, the review makes no clear difference (+0.5 ± 0.42), and the pipeline a small one (+0.8 ± 0.36). So the options build changes with nearly the same limits, and the pipeline finds and documents more of them. The largest exception is a failed encoding in `setting-migration`, which every review of `baseline` found and every run fixed in the code.
- **Kind of change**: both inputs extend an API with design decisions. The result says nothing about small fixes, documentation or large changes.
- **Same criteria**: the reviews and the evaluation use the same criteria, which can favor `baseline` and `pipeline`.
- **Better does not mean good**: `pipeline` still leaves about 6 serious and medium problems per run.

### What it costs

- **Cost**: the review adds 0.77 USD to a plain session, the pipeline 11.9 USD. Per problem less, that is about 0.33 USD for the review and 1.78 USD for the pipeline.
- **Time**: 3, 6 and 42 minutes.
- **`core-demo`**: 45 minutes for `plain`, 55 for `baseline` and more than 217 for `pipeline`, which did not finish. It decides nothing.

### Recommendation

- Let a plain session that extends an API get one fresh review. It is cheap, and it did not make a result clearly worse for either input.
- Keep the pipeline for such a change where its quality matters most, such as a public API that is hard to change later.
- Next, test whether a plain session gets closer to the pipeline when it is asked to look for the limits of its change and to document them, since that is where most of the difference lies.

## Decisions during the evaluation

- **Concurrent `set` calls** (P1 of `setting-migration`) count as a problem and not as a failed check. The result is the same either way.
- **A failed encoding that keeps the stored value** is no failed check, since it is documented and an improvement.
- **Problems of the start commit** do not count, also when a run could have fixed them, such as the crash of `reset()` with a `deinit`.
- **A limit counts as told** when the text names its consequence. When it only gives the general rule, the problem counts, and the rating considers the rule.
- **Rows with several forms**: a problem that differs by how much is told has a row per form, so its severity can differ.

## What the evaluation had to correct or work around

- **A crash looked like a pass**: the script for the checks of `scoped-override` printed the wrong exit status, so the crash of one solution showed as "0 tests passed". The same mistake happened in the last experiment. The script prints a verdict now.
- **Names in the solutions**: the check tests for `setting-migration` had to be adjusted to three names of the new parameter, and a type of the tests clashed with a type of two solutions.
- **Disagreeing reviews**: the reviews of `scoped-override` disagreed about a `@State` property. An own test showed that it depends on whether the property is private.
- **A wrong row**: one row of `problems.md` described a form that `scoped-override-5` does not have. It was split, and the same rater rated the new part by the same line. A more precise wording of another row kept its rating.
- **`core-demo`**: its problems were added and rated afterwards, since `problem-severity.md` showed 0 for it without rows.
- **A wrong diagnosis**: `core-demo-3` first seemed to hang. It was still running UI tests when the limit of one hour stopped it.

## Changes outside of this folder

For Phase 5, all of them only on this machine:

- The clones in `snaps-experiments/2026-12-27-one-review/` next to the workspace, about 16 GB
- The temporary folders `/private/tmp/snap-run-*` of the 33 runs
- The worktrees of `snap/` in `.worktrees/experiments/2026-12-27-one-review/`
- The worktrees `.worktrees/experiment-start` of `snap-dependencies`, `snap-settings-service` and `snap-core`

The user asked to free disk space during the run. The temporary files of earlier evaluations were deleted for it, about 18 GB.

## Time and usage of the evaluation

- **Phases 3 and 4**: from about 21:10 to 05:45. Until 04:58 they ran next to the runs, so the shares in `## Progress` include the reviews.
- **After the last run**: 47 minutes and 8% (25% to 33%) of the session limit, for the bundles, the comparisons, the rating, the tests, the record and the check of the findings.
- **All of it**: the weekly limit went from 30% to 40%, and the session limit was reset twice, at 22:40 and 03:40.
- **Subagents**: 32 reviews of a solution, 2 comparisons, 1 rating and 1 check of the findings.
