# Notes: Pipeline or Plain Session

Planned with the user on 2026-12-26. No run has started yet. The experiment runs unattended, overnight, for about 10 hours.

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
