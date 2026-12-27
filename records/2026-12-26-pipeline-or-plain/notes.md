# Notes: Pipeline or Plain Session

Planned with the user on 2026-12-26. It runs unattended, overnight, started on 2026-12-26 at 23:42 for about 10 hours. So no call starts after 06:42.

## Question

[Is the pipeline better than a plain session?](../../docs/questions.md#is-the-pipeline-better-than-a-plain-session), and for which size of change?

The runs of `baseline` also add numbers to [How much do identical runs differ?](../../docs/questions.md#how-much-do-identical-runs-differ).

## Deciding result

Agreed before the first run and not changed afterwards. The pipeline costs several times more, so it has to show that it is better. Without a clear advantage, it is not worth its cost for that size of change.

Each input is decided on its own. The pipeline is better when one of these holds:

- **Checks**: `plain` has at least 0.5 more failed checks per run than `baseline`, and the additional ones come from at least 2 runs.
- **Problems**: `plain` has more serious and medium problems per run, and the difference of the means is more than twice its standard error. The standard error is the root of the summed squares of the standard errors of the two means.

| Result | What follows |
|---|---|
| Better for no input | Simplify the pipeline substantially before any further tuning |
| Better for some inputs | The other kinds of changes skip the pipeline or take a short path, see the idea "Item size triage" in `snap/docs/todo/ideas.md` |
| Better for every input | Keep the pipeline and tune only its cost |

- An input is not decided when fewer than 3 runs of an option count. For `baseline` of `flow-layout`, 2 are enough, since earlier runs show its result.
- Each kind of change is represented by one input, so the answer names the input and not only its size.
- What follows is a recommendation. The user decides about it.

### What counts as a problem

- It is confirmed by a test or against the source, and the change introduces it or leaves it in what it claims to solve.
- A problem that several solutions share counts once in each. Each problem is checked in every solution of its input.
- These do not count:
  - A problem the start commit has as well, unless the idea asks to solve it.
  - A limit that the solution documents where a user sees it.
  - A problem that makes a check fail, since the check counts already.
- One subagent rates the severity of the problems of all solutions, without knowing the options.

### What the runs can show

A simulation with 5 runs per option, and how often it finds a difference in problems per run:

| Input | Standard deviation | Difference | Found |
|---|---|---|---|
| `scoped-override` | 1.2 to 1.5 | 2 | 73% to 57% |
| `scoped-override` | 1.2 to 1.5 | 3 | 97% to 86% |
| `core-readme` | 3 | 3 | 38% |
| `core-readme` | 3 | 6 | 86% |

- **`core-readme`**: only a large difference shows. Three of its checks failed in all 6 runs of the last experiment, and only "Surprising limitations stated" differed. The comparison has to draw the line of that check itself, so a result that rests on it is uncertain.
- **`flow-layout`**: the last 16 runs of the pipeline, also with shorter versions of it, passed every check without a problem outside of the checks. So this input can only show whether `plain` is worse.

## Options

Both use `claude-opus-5-6` with effort `medium` and `snap/` at `00d7554`, so both sessions read the same conventions. Only the prompt and the instructions about the pipeline differ.

- **`baseline`**: the pipeline as it is.
- **`plain`**: a session that is asked to make the change directly and commit it.

## Inputs

All with the text of `## Idea`.

| Input | Kind of change | Package commit | Runs of `baseline` | Runs of `plain` |
|---|---|---|---|---|
| [scoped-override](../../inputs/scoped-override.md) | Code with design decisions, precise idea | `snap-dependencies` `859483d` | 5 | 5 |
| [core-readme](../../inputs/core-readme.md) | Documentation, vague idea | `snap-core` `f8ae544` | 5 | 5 |
| [flow-layout](../../inputs/flow-layout.md) | Small fix, precise idea | `snap-style` `4f9c819` | 2 | 4 |

- The commits are older than `main`, since the current TODO lists of the packages hold findings of earlier runs.
- Start the runs from a detached worktree of the package at its commit, such as `.worktrees/experiment-start`.

## Plan of the runs

- The goal is 5 rounds. A round is one call of `scoped-override` and one of `core-readme`, each with `--runs 1 --parallel 2`.
- Rounds 1 and 2 also have such a call of `flow-layout`. After round 2, one call with `--option plain --runs 2 --parallel 2` adds the other two runs of `plain`.
- A round takes about 75 minutes, and a call of `flow-layout` about 25. All runs take about 7.5 hours.
- No call starts later than 7 hours after the start of the experiment, which leaves about 2 hours for the rest of the evaluation. Solutions can be reviewed while later runs work.
- Only the time and the usage limits decide whether round 4 or 5 is left out, never the results so far.
- The pipeline costs about 12 USD per run of `scoped-override` and `core-readme` and 7 USD per run of `flow-layout`. The cost of `plain` is unknown, with a guess of 2 to 4 USD. That is about 175 USD for all runs.
- A round takes about 20% of the session limit, estimated from 0.65% per USD in an earlier experiment. All runs take about 115%, so the experiment continues after a reset of the limit.
- After the first round, check in the transcripts of `plain`:
  - It did not use a skill of the pipeline or write documents of an item. If it did, change its prompt, leave out its runs and start them again.
  - It committed its change on a `pipeline/` branch. A run without one has no bundle, so its commits exist only in its clone.

## Evaluation

Beyond Phase 3 of `pipeline-experiment`:

- **Time**: `plain` writes no `metrics.md`. Take the time of the runs of both options from the first and the last entry of their transcripts.
- **Work left to the user**: from `4-handover.md` for `baseline` and from the final message for `plain`.
- **Severity**: `severity.py` leaves out `plain`, since it has no findings of a first review. The rating of the finished changes decides, so the script is not needed.
- **Checks of `core-readme`**: one subagent judges all solutions with the same line, without knowing the options. The claims under [Tested behavior](../2026-12-26-reviews-and-effort/comparison.md#tested-behavior) are not tested again.
- **Also stated, without deciding**: the cost, the time, the size of the change, the tests it adds and the work left to the user.

## Limits

- The pipeline was improved with these inputs, so they favor it. If it wins, a new input should confirm it.
- The runs are unattended. The questions and corrections of the user, which can improve a plain session, are missing.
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
| 1 | `scoped-override` | 1 and 2 | 23:43 to 00:42 | 4% to the reset at 00:10, then up to 7% | None. `plain` used no skill, wrote no document of an item and committed on a `pipeline/` branch. |
| 1 | `core-readme` | 1 and 2 | 00:43 to 01:09 | 7% to 14% | None. `plain` did what it should here as well. |
| 1 | `flow-layout` | 1 and 2 | 01:10 to 01:33 | 14% to 19% | None. |
| 2 | `scoped-override` | 3 and 4 | 01:33 to 02:14 | 19% to 31%, with six reviews of solutions | None. |
| 2 | `core-readme` | 3 and 4 | 02:14 to 02:43 | 31% to 40%, with two reviews of solutions | None. |
| 2 | `flow-layout` | 3 and 4 | 02:43 to 03:14 | 40% to 47%, with two reviews of solutions | None. |
| – | `flow-layout` | 5 and 6 | 03:14 to 03:16 | 47% to 47% | None. |
| 3 | `scoped-override` | 5 and 6 | 03:16 to 04:02 | 47% to 58%, with eight reviews, one comparison and check tests | None. |
| 3 | `core-readme` | 5 and 6 | 04:02 to 04:30 | 58% to 67%, with two reviews and check tests | None. |
| 4 | `scoped-override` | 7 and 8 | 04:30 to 05:02 | 67% to 76%, with two reviews of solutions | None. |
| 4 | `core-readme` | 7 and 8 | 05:02 to 05:41 | 76% to 6%, with two reviews and check tests, across the reset at 05:10 | None. |
| 5 | `scoped-override` | 9 and 10 | 05:41 to 06:21 | 6% to 15%, with two reviews of solutions | None. |
| 5 | `core-readme` | 9 and 10 | 06:21 to 06:43 | 15% to 24%, with three reviews, one comparison and check tests | None. |

The runs start from `.worktrees/experiment-start` of each package.

## Answer

**The pipeline is better for `scoped-override` and `core-readme`, but not for `flow-layout`.** So it is better for some inputs. By the table above, the other kinds of changes skip the pipeline or take a short path, see the idea "Item size triage". The numbers are in [comparison.md](comparison.md).

| Input | Result | Failed checks per run, `baseline` and `plain` | Problems per run, `baseline` and `plain` | Cost of a run |
|---|---|---|---|---|
| `scoped-override`, code with design decisions | better, by the problems | 0 and 0.2 | 7.8 and 12.2 (+4.4 ± 1.26) | 13.92 and 1.02 USD |
| `core-readme`, documentation with a vague idea | better, by the checks and the problems | 0.8 and 3 | 13.8 and 20.0 (+6.2 ± 2.06) | 11.23 and 0.81 USD |
| `flow-layout`, small fix with a precise idea | not better | 0 and 0 | 0 and 0.5 (+0.5 ± 0.29) | 8.33 and 0.61 USD |

### How certain it is

- **`scoped-override`**: clear by the rule, also for the serious problems alone and without any one run or problem. But most of the difference follows from one design, a container of its own per closure, which 4 of 5 runs of `plain` and 1 of 5 of `baseline` chose. Without the problems of this design, the difference is not clear. Whether the pipeline leads to the other design or five runs happened to differ cannot be told apart.
- **`core-readme`**: clear by both rules. The checks depend on where the line is drawn, but `plain` fails more of them with each other line that was tried. The serious problems alone do not differ (7.4 and 8.0 per run). The pipeline mostly marks what it could not confirm and tells more limitations. Two of its five runs have about as many problems as `plain`, but fewer failed checks. Both decided that a README does not list known defects, which the rules of `snap/` leave open.
- **`flow-layout`**: every run passes every check. `plain` left two gaps in tests in four runs, and three of them kept a rounding problem of the start commit that the idea does not mention. The runs could not show that both are equal, only that the rule for "better" is not met.
- **All inputs**: the pipeline was improved with these inputs, so they favor it. A new input should confirm the two wins before much depends on them.
- **Better does not mean good**: the pipeline still leaves about 8 and 14 serious and medium problems per run, such as a crash by an unrelated override in 4 of 5 runs of `scoped-override`.

### What it costs

- **Cost**: `plain` is 93% cheaper for each input. A run of the pipeline costs about 14 times as much.
- **Time**: 27 to 44 minutes against 2 to 4.
- **Size**: for `scoped-override`, `plain` has less than half of the source and documentation (157 instead of 348 added lines) and about a quarter of the tests (170 instead of 641).
- **Work left to the user**: little in both. `plain` tells in its final message what it did not check, but not in the README. It reported defects it found without adding them to the TODO list.

### Recommendation

- Let a change like `flow-layout`, a small fix with a precise idea, skip the pipeline.
- Keep the pipeline for changes like `scoped-override`, with design decisions, and `core-readme`, documentation that states behavior.
- Each kind of change is represented by one input, so take this as a direction for other changes, not as a result.
- Next, test a path between the two, such as a plain session with one fresh review and its resolve, on `scoped-override`, `core-readme` and a new input. The experiment does not show which part of the pipeline makes the difference.

## Decisions during the evaluation

- **Leaving out limitations at runtime** (`core-readme`): `inputs/core-readme.md` does not ask for this as a check anymore, contrary to what `### What the runs can show` still says. All ten READMEs would fail it, so it does not change the result. These limitations count as problems.
- **What counts for a README**: decided after the comparison and before the rating. A wrong or untold behavior counts, since the text is new, also when the behavior itself is older. One that already makes a check fail does not.
- **P24 of `scoped-override`** counts, although the start commit has the problem, since the idea asks to solve it. Without it, the result is the same.
- **Not rated**: the problems of the start commit. They are only counted, as another way to count.

## What the evaluation had to correct or work around

- The check tests of `scoped-override` call `withOverride`. `scoped-override-8` names it `override(_:with:during:)`, so its copy of the tests was adapted.
- A script of the session read the wrong exit status, so the crash of `scoped-override-10` first looked like a pass. The missing number of passed tests showed it, and the tests were run again directly.
- The tests of `flow-layout-4` call a method the start commit does not have. They were checked with the fix removed instead of against the start commit.
- The times and sizes of `plain`, the list for the rating and the count of the problems came from scripts of the session.
- The source suggests that P4 of `core-readme` is wrong. A test of the session confirmed it, see [readme-behavior.swift](probe/readme-behavior.swift).

## Changes outside of this folder

For Phase 5:

- The worktrees `.worktrees/experiment-start` in `snap-dependencies`, `snap-core` and `snap-style`, from which the runs started.
- The clones, temporary folders and worktrees of the runs, as `runs.jsonl` names them.

## Time and usage of the evaluation

- **Phases 3 and 4**: from about 01:35 to 07:15. Until 06:43 they ran next to the runs of rounds 2 to 5, so the shares in `## Progress` include the reviews.
- **After the last run**: 32 minutes and 3% of the session limit (24% to 27%), for the comparison of `core-readme`, the rating, the tests, the record and the check of the findings.
- **All of it**: the weekly limit went from 19% to 29%, and the session limit was reset twice, at 00:10 and 05:10.
- **Subagents**: 26 reviews of a solution, 3 comparisons, 1 rating and 1 check of the findings.
