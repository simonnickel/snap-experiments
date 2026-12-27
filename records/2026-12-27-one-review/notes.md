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

| Round | Input | Runs | Time | Session limit | Problems |
|---|---|---|---|---|---|
