# Notes: Cheaper Model

Planned with the user on 2026-12-29. It does not run unattended: ask the user before the first run and present the comparison. The runs themselves ask nothing.

## Question

[Where is a cheaper model enough?](../../docs/questions.md#where-is-a-cheaper-model-enough) The goal is a lower cost at the same quality: can Sonnet do all stages, or only Task and Handover, without leaving more problems in the change?

The runs of `baseline` also add numbers to [How much do identical runs differ?](../../docs/questions.md#how-much-do-identical-runs-differ) and to the benchmark.

## Deciding result

Agreed before the first run and not changed afterwards.

Each option is compared with `baseline`, and `scoped-override` and `setting-migration` are decided together. The difference is the mean of the differences of both inputs. Its standard error is half the root of the summed squares of the standard errors of the four means.

| Result for an option | When |
|---|---|
| Sonnet is enough | At most 1 more serious or medium problem per run, at most 0.5 more serious ones, and less than 0.5 more failed checks |
| Sonnet is worse | More than 1 more serious or medium problem per run, and more than twice its standard error. Or at least 0.5 more failed checks per run, from at least 2 runs |
| Not decided | Everything else |

- **More runs**: when an option is not decided after 3 rounds, the user decides about 2 more rounds with all options. The same table then applies to all 5 rounds. No other number of rounds is added.
- **Cost**: an option that is enough also has to be cheaper, as described in [Comparing options](../../docs/experiment-design.md#comparing-options). For `sonnet-task-handover`, about 12% is expected, which is less than identical runs often differ. So its saving is also stated from the cost of the Task and Handover stages alone, together with whether Plan and Execution became more expensive after a task written by Sonnet.
- **Both enough**: `sonnet-all` saves more. `sonnet-task-handover` is the setting the user would like to use, so its result is stated in any case.
- **`flow-layout`** is decided on its own. Sonnet is worse for a small fix when a run of `sonnet-all` fails a check or has a serious or medium problem and none of `baseline` does. Otherwise, no difference is shown.
- State the result of each input as well. If the two point in opposite directions, say so and do not generalize.
- `scoped-override` and `setting-migration` need at least 2 runs per option that count. Otherwise nothing is decided.
- What follows is a recommendation. The user decides about it.

### What counts as a problem

As in an [earlier experiment](../2026-12-26-pipeline-or-plain/notes.md#what-counts-as-a-problem).

### What the runs can show

A simulation of one option against `baseline`. The standard deviation of earlier runs of the pipeline was 0.6 to 2.0 problems per run, and the ranges cover 1.5 and 2.0. For the serious problems, 1.0 is assumed, and that their number rises by 0.3 per additional problem. The failed checks are left out.

| Real difference in problems per run | 3 rounds: enough | worse | not decided | 5 rounds: enough | worse | not decided |
|---|---|---|---|---|---|---|
| 0 | 66 to 71% | 4% | 25 to 31% | 76 to 81% | 3 to 4% | 16 to 21% |
| 1 | 32% | 17 to 23% | 45 to 51% | 35% | 22 to 31% | 33 to 43% |
| 2 | 6 to 9% | 43 to 62% | 33 to 48% | 3 to 5% | 61 to 83% | 14 to 34% |
| 3 | 0 to 1% | 73 to 92% | 8 to 26% | 0% | 91 to 99% | 1 to 9% |

- Looking at the result after 3 rounds and then adding 2 makes a wrong answer slightly more likely than the numbers for 5 rounds. State it when it happens.
- "Enough" does not mean equal. State the measured difference with its standard error.
- The first draft of the rule allowed no additional serious problem. It would have rejected Sonnet in about half of the cases without a real difference.

## Options

The main session of each option uses `claude-opus-5-6` with effort `medium`, and so does every step that is not named. Each commit is `dbfb860` of `snap` with other values in `agents/workflow/pipeline/step-values.json`.

| Option | Steps on Sonnet | Commit | Estimated saving |
|---|---|---|---|
| `baseline` | None | `dbfb860` | – |
| `sonnet-all` | All stages, their work and their reviews | `6f1b684` | 43% |
| `sonnet-task-handover` | Task and Handover, their work and their reviews | `5c1acb9` | 12% |

- **Work** is making a stage, its self-review and resolving findings. **Reviews** are the reviews and the checks of a resolve.
- The commits are on the branches `experiment/<option>`, each with a worktree in `.worktrees/experiment/` of `snap`.
- If `sonnet-all` is worse, the experiment does not show whether the work or the reviews cause it.
- The configuration names the family `sonnet`, and Claude Code chooses the version. The effort of the session is passed on, so the steps on Sonnet run with `medium` as well.
- The savings are estimated from the 6 runs of the pipeline in [one-review](../2026-12-27-one-review/measures.md), if Sonnet needs as many tokens as Opus. In an [earlier experiment](../2026-12-24-without-plan-and-sonnet-reviews/comparison.md), Sonnet in the reviews found more for a small fix, which led to more reviews and used up its saving.

### Considered and left out

- **Sonnet only in the reviews (22%) or only in the work (21%)**: would show which of them can move to Sonnet, but needs 12 more runs. The user wants to know first what can be set right now. More runs of fewer options answer that better. Next if `sonnet-all` is worse.
- **Haiku for everything or the reviews**: would save 82% or 42%. Only tried in one run, see [haiku-trial](../2026-12-29-haiku-trial/notes.md).
- **Effort `high` in the Execution reviews**: `high` for the whole run cost 62% more and was not decided. A part of it needs even more runs.
- **Effort `low`, or Fable for the Plan stage**: no data yet, better as an experiment of its own.
- **Starting from an approved task**: the user does not want to approve anything. The Task stage is tested as well this way.

## Inputs

All with the text of `## Idea`.

| Input | Kind of change | Package commit | Runs |
|---|---|---|---|
| [scoped-override](../../inputs/scoped-override.md) | Code with design decisions, precise idea | `snap-dependencies` `859483d` | 3 per option |
| [setting-migration](../../inputs/setting-migration.md) | Code with design decisions, precise idea | `snap-settings-service` `ce7175c` | 3 per option |
| [flow-layout](../../inputs/flow-layout.md) | Small fix, precise idea | `snap-style` `4f9c819` | 2 each of `baseline` and `sonnet-all` |

- The commits are those of the earlier experiments. They are older than `main`, whose TODO lists and documentation hold what earlier runs found.
- Start the runs from a detached worktree of the package at its commit, such as `.worktrees/experiment-start`.
- The first two left about 6 serious and medium problems per run before, so more or fewer can show. `flow-layout` left none, so it can only show whether Sonnet is worse.

## Plan of the runs

1. The run of [haiku-trial](../2026-12-29-haiku-trial/notes.md), which also tests the setup.
2. Round 1: `scoped-override`, `setting-migration`, each with `--runs 1 --parallel 3`.
3. `flow-layout`: one call with `--option baseline --runs 2 --parallel 2` and one with `--option sonnet-all --runs 2 --parallel 2`. Run them one after the other, since calls of the same input number their runs by what is already recorded.
4. Rounds 2 and 3: as round 1.
5. The evaluation. Then rounds 4 and 5, only if the user decides so, see [Deciding result](#deciding-result).

- With less time, round 3 is left out first. Only the time and the usage limits decide about it, never the results so far.
- **Load**: 3 runs at the same time, as in the earlier experiments. The machine has 16 GB of memory.
- **After round 1**, check in `metrics.md` that every step ran with the model and the effort of its option, and in its report that no step fell back to the main session. Otherwise fix the setup and leave out the runs it affected.
- **Cost**: about 215 USD for 22 runs, and about 125 USD for rounds 4 and 5. `baseline` is known: about 14 USD for `scoped-override`, 11.50 for `setting-migration` and 8.30 for `flow-layout`.
- **Time**: about 6 to 7 hours with the evaluation, and about 4 hours for rounds 4 and 5. A call of the first two inputs with 3 runs took 32 to 53 minutes before. Solutions can be reviewed while later runs work.
- **Usage**: about 0.65% of the session limit per USD, so about 140% in total for 3 rounds. The session limit has to reset once.
- **Disk**: about 35 GB, by the 16 GB of clones and 18 GB of temporary files of the last experiments. On 2026-12-29, 109 GB were free. Check it before the first run.

## Evaluation

Beyond Phase 3 of `pipeline-experiment`:

- **Differences**: calculate the mean over both inputs and its standard error from `## Differences` of `problem-severity.md`.
- **Check tests of `setting-migration`**: `inputs/checks/MigrationCheckTests.swift` exists now. Adjust its section "Adapter" to the API of each solution.
- **What the reviews found**: the number of findings and later reviews per option, and which problems of the finished change the reviews missed. It explains a result but does not decide it.
- **Tokens**: whether Sonnet needed more of them than Opus for the same kind of step, since that decides how much it saves.
- **Benchmark**: add the runs of `baseline`.

## Limits

- The pipeline was improved with these inputs, on Opus. That can favor `baseline`.
- The main session stays on Opus, so the experiment says nothing about a run started on Sonnet.
- The evaluation uses Opus and the same criteria as the reviews, which can favor the options with Opus in the reviews.

## Progress

- **`haiku-trial`**: done on 2026-12-29. Every step used the model and the effort of `step-values.json`, so the setup works.
- **Start commits**: the worktrees `.worktrees/experiment-start` of `snap-dependencies`, `snap-settings-service` and `snap-style` exist, at the commits of [Inputs](#inputs).
- **Rounds**: started on 2026-12-29 at 01:11, after the user confirmed all 22 runs. The session limit was at 10% and the weekly limit at 43%.

| Round | Input | Runs | Time | Session limit | Problems |
|---|---|---|---|---|---|
| 1 | `scoped-override` | 1 to 3 | 01:11 to 01:52 | 10% to 31%, the weekly limit 43% to 45% | None. By `metrics.md`, every step used the model and the effort of its option, and none fell back to the main session. |
| 1 | `setting-migration` | 1 to 3 | 01:52 to 02:21 | 31% to 49%, with three reviews of `scoped-override` | None. The models and the efforts are right here as well. |
| – | `flow-layout`, `baseline` | 1 to 2 | 02:21 to 02:46 | 49% to the reset at 02:30, then up to 6%, with three reviews of `setting-migration` | None. |
| – | `flow-layout`, `sonnet-all` | 3 to 4 | 02:46 to 03:10 | 6% to 14%, the weekly limit at 48% | None. |
| 2 | `scoped-override` | 4 to 6 | 03:11 to 03:47 | 14% to 37%, with four reviews and the check tests of `flow-layout` | None. |
| 2 | `setting-migration` | 4 to 6 | 03:47 to 04:15 | 37% to 54%, with three reviews of `scoped-override`, the weekly limit at 51% | None. |
| 3 | `scoped-override` | 7 to 9 | 04:15 to 05:02 | 54% to 77%, with three reviews of `setting-migration` and the check tests of both inputs, the weekly limit at 53% | None. |
| 3 | `setting-migration` | 7 to 9 | 05:03 to 05:33 | 77% to 94%, with the check tests of `scoped-override`, the weekly limit at 55% | None. |

All 22 runs count so far: each reached the handover with the models and the efforts of its option, and none saw content of this repository or of another run. The reviews of the six solutions of round 3 waited for the reset at 07:30.

- **Evaluation**: the comparison was done at 07:57 on 2026-12-29. From 07:31, it took 26 minutes and 6% of the session limit, with the last six reviews. Recording the findings ended at about 10:05, with a wait for the user before it, and took about 2% of the session limit. The weekly limit rose from 55% to 56% over both. No run was still going.

## Answer

After 3 rounds, by the rule of [Deciding result](#deciding-result). The numbers are in [comparison.md](comparison.md#result).

- **`sonnet-all` is worse**: 3.67 ± 1.35 more serious or medium problems per run than `baseline`, 2.00 ± 0.85 of them serious. It saves 32%. The result holds in each other way to count that was tried. It is clear in `setting-migration` and not in `scoped-override`. Two of its three changes in `scoped-override` also fail a check, a crash in a release build.
- **`sonnet-task-handover` is not decided**: 1.33 ± 1.26 more serious or medium problems, 0.67 ± 0.76 of them serious, and no failed check. The inputs point in opposite directions: −1.33 ± 1.67 in `scoped-override` and +4.00 ± 1.89 in `setting-migration`. It saves 12% ± 4%, and 12.0% ± 0.9% from Task and Handover alone. Plan and Execution did not become more expensive.
- **`flow-layout`**: Sonnet is worse for a small fix by the rule, with a medium problem in both runs and none in `baseline`. It is one gap in the tests, and the layouts behave correctly.
- **Certainty**: 3 runs per option and input. Most problems are limits the documentation does not tell, so the result says more about how complete the work is than about how often it is wrong.

- **Rounds 4 and 5**: the user decided against them on 2026-12-29. They would cost about 110 USD, while `sonnet-task-handover` saves about 1.40 USD per run.

### What the evaluation had to correct

- The first check of the end of a closure ran two suites together and showed a failure that was none. Each suite runs alone since then.
- The adapters of the check tests for `setting-migration-7` and `-9` had to be changed, since one lists the oldest key first and one names the arguments of a key.
- The comparison of `setting-migration` said that `-2` does not test two definitions with the same key. It does.
- `findings.md` first said that no run tested a release build and that the sandbox always blocks the asset catalog. The transcripts show otherwise.
- The reviews ran debug builds only, so none saw the crash in the release build.
- `docs/experiment-design.md` counts a problem that makes a check fail as a problem, while the definition linked in [What counts as a problem](#what-counts-as-a-problem) does not. Both counts give the same result.
