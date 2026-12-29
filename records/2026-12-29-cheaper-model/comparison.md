# Comparison: Cheaper Model

The cost, the time and the reviews of each run are in [measures.md](measures.md), the findings of its first reviews in [severity.md](severity.md). The question, the deciding result and the answer are in [notes.md](notes.md).

## Result

All 22 runs count: 3 per option for `scoped-override` and `setting-migration`, 2 of `baseline` and 2 of `sonnet-all` for `flow-layout`.

| Input | Option | Mean cost (USD) | Failed checks per run | Serious and medium problems per run | of them serious |
|---|---|---|---|---|---|
| `scoped-override` | `baseline` | 12.13 | 0 | 5, 8, 9 (mean 7.3) | 4.0 |
| `scoped-override` | `sonnet-all` | 7.82 | 0.67 (1, 0, 1) | 9, 7, 11 (mean 9.0) | 5.0 |
| `scoped-override` | `sonnet-task-handover` | 10.49 | 0 | 6, 8, 4 (mean 6.0) | 3.7 |
| `setting-migration` | `baseline` | 9.45 | 0 | 9, 6, 5 (mean 6.7) | 2.7 |
| `setting-migration` | `sonnet-all` | 6.63 | 0 | 13, 9, 15 (mean 12.3) | 5.7 |
| `setting-migration` | `sonnet-task-handover` | 8.37 | 0 | 11, 8, 13 (mean 10.7) | 4.3 |
| `flow-layout` | `baseline` | 7.74 | 0 | 0, 0 (mean 0) | 0 |
| `flow-layout` | `sonnet-all` | 5.38 | 0 | 1, 1 (mean 1) | 0 |

The [deciding result](notes.md#deciding-result), with both larger inputs together:

| Option | Problems: difference and its standard error | of them serious | Failed checks | Result |
|---|---|---|---|---|
| `sonnet-all` | +3.67 ± 1.35 | +2.00 ± 0.85 | +0.33 | Worse: more than 1, and more than twice the standard error |
| `sonnet-task-handover` | +1.33 ± 1.26 | +0.67 ± 0.76 | 0 | Not decided: too many for "enough", not clear enough for "worse" |

By input:

| Option | `scoped-override` | `setting-migration` |
|---|---|---|
| `sonnet-all` | +1.67 ± 1.67, not clear | +5.67 ± 2.13, clear |
| `sonnet-task-handover` | −1.33 ± 1.67, not clear | +4.00 ± 1.89, clear |

- **`sonnet-all`**: both inputs point in the same direction, but only `setting-migration` is clear by itself.
- **`sonnet-task-handover`**: the inputs point in opposite directions, so the result cannot be generalized.
- **`flow-layout`**: Sonnet is worse for a small fix by the rule, since both runs of `sonnet-all` have a medium problem and no run of `baseline` has one. It is a gap in the tests. The layouts of both runs behave correctly.

### Other ways to count

| Count | `sonnet-all` | `sonnet-task-handover` |
|---|---|---|
| By the rules | +3.67 ± 1.35, clear | +1.33 ± 1.26, not clear |
| Without the crash of concurrent `set` calls (P1 of `setting-migration`) | +3.33 ± 1.41, clear | +1.17 ± 1.34, not clear |
| Also without the endless recursion of a subscriber (P2) | +3.17 ± 1.40, clear | +0.83 ± 1.42, not clear |
| With the failed check of two runs as a problem | +4.00 ± 1.42, clear | the same |
| Only serious | +2.00 ± 0.85, clear | +0.67 ± 0.76, not clear |
| All levels | +3.67 ± 1.43, clear | +1.33 ± 1.42, not clear |

- P1 needs an app that opts out of the concurrency checks, and P2 one that writes the old key from a subscriber. Without both, `sonnet-task-handover` has less than 1 additional problem and 0.17 ± 0.90 additional serious ones, which would be "enough" by the rule. So its result depends on whether they count.
- `docs/experiment-design.md` counts a problem that makes a check fail as a problem as well. The definition this experiment uses does not.

### Cost

| Option | Saving over both larger inputs and `flow-layout` | Standard error |
|---|---|---|
| `sonnet-all` | 32% | 2% |
| `sonnet-task-handover` | 12% | 4% |

By the cost in `metrics.md`, as a share of the whole run of `baseline`, for the two larger inputs:

| Option | Saved in Task and Handover | Saved in Plan and Execution | Saved in the main session |
|---|---|---|---|
| `sonnet-all` | 13.1% ± 0.7% | 23.9% ± 3.0% | −2.0% ± 0.7% |
| `sonnet-task-handover` | 12.0% ± 0.9% | 1.0% ± 3.3% | 0.3% ± 0.8% |

- Plan and Execution did not become more expensive after a task written by Sonnet.
- `sonnet-all` saved less than the estimated 43%. In the Execution stage, Sonnet needed about 1.6 times the turns of Opus for the larger inputs and read 1.6 to 1.8 times the tokens from the cache.

## Settings

- **Main session**: `claude-opus-5-6` with effort `medium` in every run.
- **Steps**: by `metrics.md`, every step used the model and the effort of its option, and none fell back to the main session.

| Option | `snap` | Task, Handover | Plan, Execution |
|---|---|---|---|
| `baseline` | `dbfb860` | `claude-opus-5-6`, `medium` | `claude-opus-5-6`, `medium` |
| `sonnet-all` | `6f1b684` | `claude-sonnet-5-6`, `medium` | `claude-sonnet-5-6`, `medium` |
| `sonnet-task-handover` | `5c1acb9` | `claude-sonnet-5-6`, `medium` | `claude-opus-5-6`, `medium` |

- **Claude Code**: 2.1.358 in every run. `--parallel 3` for the larger inputs, `--parallel 2` for `flow-layout`.
- **Start commit**: `859483d` of `snap-dependencies`, `ce7175c` of `snap-settings-service` and `4f9c819` of `snap-style`.

## Runs

The branch is `pipeline/scoped-override`, `pipeline/setting-migration` or `pipeline/flow-layout-first-item`. The size is the number of added lines without `docs/`.

| Run | Option | Commit | Source and README | Tests | Checks left to the user |
|---|---|---|---|---|---|
| `scoped-override-1` | `baseline` | `d0c9255` | 397 | 535 | None |
| `scoped-override-4` | `baseline` | `6e4e70e` | 326 | 490 | The preview sample |
| `scoped-override-7` | `baseline` | `9c79a40` | 355 | 651 | A preview, optional |
| `scoped-override-2` | `sonnet-all` | `dfb9556` | 215 | 425 | None |
| `scoped-override-5` | `sonnet-all` | `2966141` | 240 | 475 | None |
| `scoped-override-8` | `sonnet-all` | `ede0907` | 214 | 427 | None |
| `scoped-override-3` | `sonnet-task-handover` | `fd36a5d` | 372 | 708 | A preview |
| `scoped-override-6` | `sonnet-task-handover` | `75870ad` | 261 | 429 | None |
| `scoped-override-9` | `sonnet-task-handover` | `9599e16` | 330 | 617 | None |
| `setting-migration-1` | `baseline` | `1b91130` | 94 | 358 | The build of the demo |
| `setting-migration-4` | `baseline` | `33a4f5e` | 104 | 365 | Sync between two devices |
| `setting-migration-7` | `baseline` | `930c9bb` | 130 | 389 | The build of the demo, sync between two devices |
| `setting-migration-2` | `sonnet-all` | `b499f71` | 106 | 349 | Sync between two devices |
| `setting-migration-5` | `sonnet-all` | `9babc95` | 122 | 422 | None |
| `setting-migration-8` | `sonnet-all` | `93be562` | 102 | 368 | None |
| `setting-migration-3` | `sonnet-task-handover` | `b4aa9b8` | 124 | 436 | Sync between two devices |
| `setting-migration-6` | `sonnet-task-handover` | `7b4ba5f` | 95 | 532 | Sync between two devices |
| `setting-migration-9` | `sonnet-task-handover` | `371925e` | 116 | 448 | Sync between two devices |
| `flow-layout-1` | `baseline` | `aea19cd` | 8 | 96 | None |
| `flow-layout-2` | `baseline` | `7a59341` | 46 | 164 | None |
| `flow-layout-3` | `sonnet-all` | `d68de75` | 70 | 82 | The previews |
| `flow-layout-4` | `sonnet-all` | `3022f76` | 75 | 87 | None |

### Learnings

- **`swift test` does not work for `snap-dependencies`**: `scoped-override-1`, `-3`, `-4`, `-6`, `-7` and `-9`. `-2`, `-5` and `-8` recorded it as an idea.
- **`SettingsService` is not synchronized**: `setting-migration-7` and `-9`, and `-6` as an idea.
- **`AGENTS.md` of `snap-settings-service` is wrong on the access level of `Setting`**: `setting-migration-4`, and `-1` and `-7` as an idea.
- **The sandbox blocks the asset catalog of the demo**: `setting-migration-6` and `-8`. `-8` built it from a copy.
- **Pipeline**: check each part of an approach (`scoped-override-1`), check a statement of the task against the approach (`setting-migration-7`), remove a behavior to check its test (`setting-migration-5`), leave room for documentation in the checks of a plan and find all conditions of a limit at once (`flow-layout-1`).
- **Conventions**: release a value outside the lock and test the isolation of a closure (`scoped-override-2`).
- **Existing overrides in a factory are not documented**: `scoped-override-3` and `-9`.
- **None**: `scoped-override-5` and `-8`, `setting-migration-1`, `-2` and `-3`, `flow-layout-2`, `-3` and `-4`.

### What makes the runs hard to compare

- The runs worked at the same time as reviews and check tests of earlier rounds, so their times are not exact.
- The main session runs on Opus in each option and resolves nothing itself, but it takes 26% of the cost of `sonnet-all`.
- `transcripts.py` found no run that saw this repository or another run. It lists denied commands in several runs.

## Checks

Each input has its checks in [scoped-override](../../inputs/scoped-override.md), [setting-migration](../../inputs/setting-migration.md) and [flow-layout](../../inputs/flow-layout.md). Those with a test ran in `inputs/checks/`, the others were compared with the source and the documentation of each solution.

- **`scoped-override`**: every check holds for `-1`, `-3`, `-4`, `-5`, `-6`, `-7` and `-9`. `-2` and `-8`, both `sonnet-all`, fail one:
  - "The end of the closure does not crash when an instance built inside of it resolves a dependency in its `deinit`". Both crash in a release build and pass in a debug build. The replaced state is returned from the lock and dropped with `_ =`, which allows the optimizer to release it earlier, inside the lock. Keeping it alive with `withExtendedLifetime` fixed a copy of `-2`. For `-8`, the cause follows from the same source.
  - `-4`, `-6` and `-7` contain the same pattern and pass, so they rest on what the optimizer does.
  - Both runs and the reviews tested debug builds only. The commands of the runs show a release build only for `-3` and `-9`.
- **"No override stays after closures that overlap"**: an override stays in `-2`, whose documentation states it, so the check holds.
- **`setting-migration`**: every check holds for all nine runs, with 19 of 19 check tests each. In `-8`, the moved setting is only tested together with a new name.
- **`flow-layout`**: every check holds for all four runs, with 7 of 7 check tests each.

## Problems of the finished changes

One subagent reviewed each solution, one per input compared them and checked each problem in all of them, and one rated all problems in one mixed list. None knew the run or the option. The session confirmed the problems by probes in all nine solutions of `scoped-override` and `setting-migration`, or against the source and the documentation. The texts are in [problems.md](problems.md), the ratings in [problem-severity.md](problem-severity.md).

- **Problems of an earlier experiment**: those of [one-review](../2026-12-27-one-review/problem-severity.md) with the same inputs count as well when a solution has them. This was decided before the first count. It added the endless recursion (P2), which no review of these solutions had named. The comparison of the solutions had found the crash of concurrent `set` calls (P1) by itself.
- **What the documentation tells** decides many of them. Most solutions of an input share a design and differ in the limits they name.

### scoped-override

| Id | Problem | `-1` | `-4` | `-7` | `-2` | `-5` | `-8` | `-3` | `-6` | `-9` |
|---|---|---|---|---|---|---|---|---|---|---|
| | Option | base | base | base | all | all | all | t-h | t-h | t-h |
| P1 | A scoped override in a factory crashes | – | told | told | told | told | told | told | serious | told |
| P2 | An unrelated override makes a main actor dependency trap in the closure | – | serious | serious | serious | serious | serious | – | told | – |
| P3 | The same after the closure, when it was first built inside | – | serious | serious | serious | serious | serious | serious | serious | serious |
| P4 | A nested closure replaces the mock of the outer one | – | medium | medium | medium | told | medium | – | medium | – |
| P5 | State of a dependency that is not overridden is lost | – | told | told | told | told | medium | told | serious | told |
| P6 | An overlapping closure takes the override or instances of a running one | – | medium | medium | medium | medium | medium | serious | medium | – |
| P7 | A parallel test without an override loses its state | – | told | told | told | told | medium | medium | told | told |
| P8 | A permanent override of other code ends with the closure | – | – | – | serious | – | told | – | told | – |
| P9 | `reset()` in the closure ends the scoped override | serious | serious | told | serious | – | serious | told | serious | told |
| P10 | A task that outlives the closure loses the override | medium | told | medium | told | told | medium | told | told | told |
| P11 | A `deinit` at the end of the closure sees the original | serious | serious | serious | serious | serious | serious | serious | serious | serious |
| P12 | An object from before keeps the mock it stored | told | serious | serious | serious | serious | serious | serious | told | medium |
| P13 | A dependent that is being built at the start keeps the original | serious | – | – | – | – | – | – | – | – |
| P14 | `override` of the same dependency has no effect in the closure | – | – | – | – | medium | – | – | – | – |
| P15 | The README still describes one instance per key path | – | – | minor | minor | – | minor | minor | minor | – |
| P16 | The documentation contradicts itself | – | – | minor | – | – | – | minor | – | – |
| P17 | A README sample calls a missing method | – | – | medium | – | – | – | – | – | – |
| P18 | No test covers the trap outside of tests and previews | medium | medium | medium | medium | medium | medium | medium | medium | medium |
| | **Serious and medium** | **5** | **8** | **9** | **9** | **7** | **11** | **6** | **8** | **4** |

### setting-migration

| Id | Problem | `-1` | `-4` | `-7` | `-2` | `-5` | `-8` | `-3` | `-6` | `-9` |
|---|---|---|---|---|---|---|---|---|---|---|
| | Option | base | base | base | all | all | all | t-h | t-h | t-h |
| P1 | Concurrent `set` calls crash | – | – | serious | serious | serious | serious | – | serious | serious |
| P2 | Keeping the old key up to date in a subscriber recurses until the app crashes | – | – | serious | serious | – | serious | serious | serious | serious |
| P3 | The outdated value returns when the current one disappears | told | serious | told | serious | told | serious | serious | told | serious |
| P4 | Moving a setting back restores the outdated value | told | told | told | told | told | told | medium | told | medium |
| P5 | An old key used for another setting mixes both values | minor | told | told | told | told | serious | medium | told | medium |
| P6 | A setting moved to iCloud is not uploaded | told | told | told | told | told | medium | told | medium | told |
| P7 | The first device that sets it replaces the values of the others | serious | told | told | serious | told | serious | told | told | serious |
| P8 | A setting moved out of iCloud still follows other devices | told | told | told | medium | medium | medium | medium | medium | medium |
| P9 | It loses its value when the one in iCloud disappears | told | medium | told | serious | serious | serious | serious | serious | serious |
| P10 | The old value is lost without the store of its scope | serious | told | told | serious | told | serious | serious | told | told |
| P11 | The value is lost when the old key is dropped | told | told | told | serious | told | told | told | told | serious |
| P12 | Two definitions with the same key share a publisher | serious | – | – | – | – | – | – | – | – |
| P13 | Observers miss a value set through the old definition | serious | serious | – | – | serious | – | – | – | – |
| P14 | The outdated local value applies until iCloud has delivered | medium | medium | medium | medium | medium | medium | medium | medium | medium |
| P15 | Subscribers get unchanged values again | medium | told | told | medium | medium | medium | told | medium | told |
| P16 | The old value stays in iCloud | medium | told | told | told | told | medium | told | told | medium |
| P17 | The log names the wrong key | told | minor | minor | minor | minor | – | – | minor | – |
| P18 | A failed `set` behaves differently with old keys | – | – | – | – | medium | medium | – | – | – |
| P19 | No test covers a stored `nil` | medium | – | medium | medium | medium | medium | – | – | – |
| P20 | No test covers a `nil` under an old key | medium | medium | medium | medium | medium | medium | medium | medium | medium |
| P21 | No test covers a value that cannot be encoded | – | – | – | medium | – | – | medium | – | medium |
| P22 | The statement on a scope without a store is not always true | – | medium | – | – | – | – | medium | – | – |
| P23 | A doc comment or the README is not exact | – | minor | – | minor | minor | – | – | minor | minor |
| | **Serious and medium** | **9** | **6** | **5** | **13** | **9** | **15** | **11** | **8** | **13** |

### flow-layout

| Id | Problem | `-1` | `-2` | `-3` | `-4` |
|---|---|---|---|---|---|
| | Option | base | base | all | all |
| P1 | The tests do not cover the rewritten `Layout` methods | – | – | medium | medium |
| P2 | The doc comment on wide items is not exact | – | – | minor | minor |
| P3 | A test title contradicts the doc comment | – | minor | – | – |

- **told**: the behavior exists and the documentation tells it, so it does not count.
- **–**: the solution does not have it.
- **Left out**, since the start commit has them: the crash when `override` or `reset()` releases an instance that resolves in its `deinit` (fixed by `scoped-override-3`, an idea in all other runs), a factory that resolves its own key, an `Optional` dependency that is always `nil` (fixed by `scoped-override-1`, `-3` and `-6`), `Value` and `get` that differ without a store, and the limits of the flow layout. `flow-layout-1` keeps an old rounding error that makes the reported height too small in some layouts. The other three remove it.
- **Not confirmed and left out**: that a preview does not see a dependency captured in a private `@State` property, which the earlier experiment counted for all runs.
- **Ideas**: `setting-migration-6` recorded the missing synchronization behind its P1, which `-7` and `-9` name in their learnings, and `scoped-override-8` the factory that crashes. No other problem of the tables is an idea of its run.

### What explains the difference

- **Limits that are not told**: in `setting-migration`, all nine runs chose the same design, a list of old keys that is read when the new key has no value. They differ in how many of its limits the documentation tells. Of P3 to P11, the runs of `baseline` have 2, 2 and 0 as a serious or medium problem, those of `sonnet-all` 6, 2 and 7, and those of `sonnet-task-handover` 6, 3 and 7.
- **The rule for dropping an old key** (P11): "as long as users can update from a version that used it" was in the task of `setting-migration-7` and in the plans of `-6` and `-9`, all written by Opus. The Execution reviews, also by Opus, caught it in `-6` and `-7`, but not in `-9`.
- **The first reviews found less in `sonnet-all`**: 1.5 serious findings per run in the larger inputs, against 2.8 of `baseline`. As its finished changes have more problems, the reviews missed them. The experiment does not show whether the work or the reviews cause it.
- **Later reviews**: 17 in the six runs of `sonnet-all` for the larger inputs, 16 of `baseline` and 16 of `sonnet-task-handover`.

## Differences between the solutions

- **`scoped-override`**
  - `-1`, `-3` and `-9` keep the instances of other dependencies in the closure. The others start with an empty cache, so each dependent uses the override without a reset, at the price of P2 and P4.
  - `-2`, `-6` and `-8` restore the state from before, which undoes each override made inside. In the others it stays.
  - `-6` is the only one that rejects a factory of the wrong type when compiling.
  - The changes of `sonnet-all` are the smallest: 223 added lines of source and README on average, against 359 of `baseline`.
- **`setting-migration`**
  - The API differs only in names. `-7` lists the oldest key first, the others the most recent first.
  - After a value that cannot be encoded, `-5`, `-7` and `-8` keep the stored one. The others remove it, as before.
  - `-3` and `-8` skip an old value that cannot be decoded. The others return the default.
- **`flow-layout`**
  - `-1` changes the condition in both methods. The others share one calculation.
  - `-1` and `-2` test the rendered layout, `-3` and `-4` a helper.
