# Comparison: Without Plan and Sonnet Reviews

The user skipped the judgment, see [notes.md](notes.md#judgment).

## Result

The usage limit ended the runs before each option had 4 per input, so 2 to 4 runs per option and input count. By the deciding results of [notes.md](notes.md#deciding-results), neither question is decided:

- **Quality**: every run that finished passes every check of its input, so the options are equal there. Problems outside of the checks appear with every option, see [Beyond the checks](#beyond-the-checks), and the runs are too few to compare how often.
- **Without the Plan stage**: open. The runs are 34% cheaper for `scoped-override`, which is more than identical runs differ. For `flow-layout`, they are 15% cheaper, which is less than the 20% set before. The two runs of the option there cost less than each of the three of the baseline.
- **Sonnet in the reviews**: open, without a sign of a win. The runs cost as much as the baseline for `flow-layout` and are 19% cheaper for `scoped-override`, where the baseline runs differ by 22%. For `flow-layout`, they also took longer.

| Input | Option | Runs | Checks passed | Mean cost (USD) | Range | To the baseline | Mean time |
|---|---|---|---|---|---|---|---|
| `flow-layout` | `baseline` | 3 | 7 of 7 in each | 5.50 | 5.04 to 6.00 (17%) | – | 13m 49s |
| `flow-layout` | `no-plan` | 2 | 7 of 7 in each | 4.67 | 4.65 to 4.70 (1%) | -15% | 12m 27s |
| `flow-layout` | `sonnet-reviews` | 3 | 7 of 7 in each | 5.66 | 5.13 to 6.15 (18%) | +3% | 21m 43s |
| `scoped-override` | `baseline` | 3 | 14 of 14 in each | 12.78 | 11.78 to 14.54 (22%) | – | 35m 37s |
| `scoped-override` | `no-plan` | 4 | 14 of 14 in each | 8.45 | 7.80 to 9.35 (18%) | -34% | 23m 32s |
| `scoped-override` | `sonnet-reviews` | 3 | 14 of 14 in each | 10.30 | 9.33 to 11.20 (18%) | -19% | 35m 47s |

The range in percent is of the mean cost.

### Cost of the steps

Mean cost per run in USD, from the shares of `metrics.md` and the cost of the run.

| Input | Option | Make | Review and check | Resolve | Main session |
|---|---|---|---|---|---|
| `flow-layout` | `baseline` | 2.02 | 2.19 | 0.23 | 1.06 |
| `flow-layout` | `no-plan` | 1.71 | 2.06 | 0.20 | 0.70 |
| `flow-layout` | `sonnet-reviews` | 2.11 | 1.95 | 0.46 | 1.14 |
| `scoped-override` | `baseline` | 3.63 | 5.80 | 1.68 | 1.66 |
| `scoped-override` | `no-plan` | 2.27 | 3.82 | 1.05 | 1.31 |
| `scoped-override` | `sonnet-reviews` | 3.37 | 3.60 | 1.68 | 1.64 |

## Settings

| Option | Model and effort | Pipeline | Instructions |
|---|---|---|---|
| `baseline` | `claude-opus-5-6`, `medium` | `13f7523` | – |
| `no-plan` | `claude-opus-5-6`, `medium` | `d6b85ac` | – |
| `sonnet-reviews` | `claude-opus-5-6`, `medium` | `13f7523` | Start every subagent of a review step with the model `sonnet`, through the parameter `model` of the Agent tool. This holds for each review of each stage. Start the subagents that make the result of a stage or resolve its findings without a model, so they keep the model of this session. |

Each run used Claude Code 2.1.357 with `parallel` 3. `flow-layout` starts from `4f9c819` of `snap-style`, `scoped-override` from `859483d` of `snap-dependencies`.

## Runs

The cost is in USD at list price, from the result. The time and the change are from `metrics.md`.

| Run | Option | Branch | Session | Cost | of it Sonnet | Time | Change | Item documents | Checks |
|---|---|---|---|---|---|---|---|---|---|
| `flow-layout-1` | `baseline` | `pipeline/flow-layout-first-item` | `6bbff2ac` | 6.00 | – | 16m 03s | +126 −4 | 291 lines | 7 of 7 |
| `flow-layout-4` | `baseline` | `pipeline/flow-layout-first-item` | `02dc63a9` | 5.04 | – | 11m 00s | +190 −2 | 224 lines | 7 of 7 |
| `flow-layout-7` | `baseline` | `pipeline/flow-layout-first-item` | `a3485a0a` | 5.47 | – | 14m 25s | +132 −2 | 215 lines | 7 of 7 |
| `flow-layout-10` | `baseline` | `pipeline/flow-layout-first-item` | `3960b26a` | 4.73 | – | 15m 16s | +4 −0 | 261 lines | left out |
| `flow-layout-2` | `no-plan` | `pipeline/flow-layout-first-item` | `bc2df983` | 4.70 | – | 13m 22s | +196 −48 | 156 lines | 7 of 7 |
| `flow-layout-5` | `no-plan` | `pipeline/flow-layout-first-item` | `698b8d84` | 4.65 | – | 11m 32s | +183 −50 | 189 lines | 7 of 7 |
| `flow-layout-8` | `no-plan` | `pipeline/flow-layout-first-item` | `49af5768` | 2.03 | – | 2m 17s | +4 −0 | 59 lines | left out |
| `flow-layout-11` | `no-plan` | `pipeline/flow-layout-first-item` | `71000f0b` | 4.01 | – | 2m 13s | +4 −0 | 43 lines | left out |
| `flow-layout-3` | `sonnet-reviews` | `pipeline/flow-layout-first-item` | `2b8d242c` | 5.69 | 1.73 | 24m 33s | +258 −53 | 291 lines | 7 of 7 |
| `flow-layout-6` | `sonnet-reviews` | `pipeline/flow-layout-first-item` | `41c5c0e3` | 6.15 | 1.98 | 22m 30s | +140 −2 | 337 lines | 7 of 7 |
| `flow-layout-9` | `sonnet-reviews` | `pipeline/flow-layout-first-item` | `b00801c1` | 5.13 | 1.59 | 18m 08s | +153 −4 | 260 lines | 7 of 7 |
| `flow-layout-12` | `sonnet-reviews` | `pipeline/flow-layout-first-item` | `c48348fd` | 4.33 | 1.18 | 8m 39s | +4 −0 | 165 lines | left out |
| `scoped-override-1` | `baseline` | `pipeline/scoped-override` | `93ef3a14` | 14.54 | – | 41m 32s | +1166 −60 | 679 lines | 14 of 14 |
| `scoped-override-4` | `baseline` | `pipeline/scoped-override` | `ff195867` | 11.78 | – | 34m 08s | +1067 −103 | 698 lines | 14 of 14 |
| `scoped-override-7` | `baseline` | `pipeline/scoped-override` | `0a56a714` | 5.74 | – | 11m 14s | +5 −0 | 425 lines | left out |
| `scoped-override-10` | `baseline` | `pipeline/scoped-override` | `1e40d1f6` | 12.01 | – | 31m 12s | +900 −49 | 639 lines | 14 of 14 |
| `scoped-override-2` | `no-plan` | `pipeline/scoped-override` | `54217cef` | 8.30 | – | 19m 14s | +657 −24 | 385 lines | 14 of 14 |
| `scoped-override-5` | `no-plan` | `pipeline/scoped-override` | `fa8441fa` | 7.80 | – | 21m 52s | +741 −34 | 382 lines | 14 of 14 |
| `scoped-override-8` | `no-plan` | `pipeline/scoped-override` | `41637835` | 8.36 | – | 26m 06s | +685 −41 | 434 lines | 14 of 14 |
| `scoped-override-11` | `no-plan` | `pipeline/scoped-override` | `f24de674` | 9.35 | – | 26m 56s | +791 −28 | 472 lines | 14 of 14 |
| `scoped-override-3` | `sonnet-reviews` | `pipeline/scoped-override` | `c0c4e4b7` | 4.31 | 0.89 | 10m 12s | +4 −0 | 371 lines | left out |
| `scoped-override-6` | `sonnet-reviews` | `pipeline/scoped-override` | `5d9be9fa` | 10.36 | 3.40 | 36m 51s | +675 −24 | 664 lines | 14 of 14 |
| `scoped-override-9` | `sonnet-reviews` | `pipeline/scoped-override` | `1274e8fd` | 11.20 | 3.58 | 39m 04s | +1023 −39 | 1051 lines | 14 of 14 |
| `scoped-override-12` | `sonnet-reviews` | `pipeline/scoped-override` | `323a9f28` | 9.33 | 3.22 | 31m 26s | +854 −51 | 718 lines | 14 of 14 |

The total is 171.01 USD.

## Findings and iterations

In the order Task / Plan / Execution / Handover, without Plan for `no-plan`. An iteration is a full review. "Doubtful" counts the findings with a `Doubt`.

| Run | Option | Findings | Total | Doubtful | Rejected | Iterations | Time per stage |
|---|---|---|---|---|---|---|---|
| `flow-layout-1` | `baseline` | 2 / 2 / 0 / 1 | 5 | 4 | 0 | 1 / 2 / 1 / 1 | 2m 07s / 7m 14s / 3m 44s / 1m 12s |
| `flow-layout-4` | `baseline` | 1 / 0 / 0 / 1 | 2 | 2 | 0 | 1 / 1 / 1 / 1 | 2m 30s / 2m 49s / 3m 10s / 1m 13s |
| `flow-layout-7` | `baseline` | 2 / 1 / 0 / 0 | 3 | 3 | 0 | 1 / 2 / 1 / 1 | 1m 58s / 5m 38s / 4m 17s / 1m 03s |
| `flow-layout-10` | `baseline` | 3 / 5 | 8 | 6 | 0 | 1 / 2 | 2m 04s / 11m 50s |
| `flow-layout-2` | `no-plan` | 0 / 1 / 0 | 1 | 0 | 0 | 1 / 2 / 1 | 1m 16s / 9m 54s / 1m 09s |
| `flow-layout-5` | `no-plan` | 2 / 1 / 0 | 3 | 2 | 0 | 1 / 2 / 1 | 2m 04s / 7m 18s / 0m 59s |
| `flow-layout-8` | `no-plan` | 1 | 1 | 1 | 0 | 1 | 1m 45s |
| `flow-layout-11` | `no-plan` | 0 | 0 | 0 | 0 | 1 | 1m 39s |
| `flow-layout-3` | `sonnet-reviews` | 4 / 1 / 2 / 0 | 7 | 5 | 1 | 1 / 2 / 2 / 1 | 2m 15s / 11m 24s / 7m 35s / 1m 34s |
| `flow-layout-6` | `sonnet-reviews` | 4 / 2 / 1 / 1 | 8 | 3 | 0 | 1 / 2 / 2 / 1 | 2m 05s / 9m 40s / 7m 38s / 1m 23s |
| `flow-layout-9` | `sonnet-reviews` | 0 / 1 / 1 / 2 | 4 | 1 | 0 | 1 / 2 / 2 / 1 | 1m 36s / 4m 25s / 8m 37s / 1m 42s |
| `flow-layout-12` | `sonnet-reviews` | 0 / 1 | 1 | 1 | 0 | 1 / 2 | 1m 30s / 6m 05s |
| `scoped-override-1` | `baseline` | 6 / 8 / 8 / 0 | 22 | 15 | 0 | 1 / 2 / 3 / 1 | 2m 38s / 11m 16s / 23m 15s / 1m 49s |
| `scoped-override-4` | `baseline` | 7 / 7 / 5 / 3 | 22 | 14 | 0 | 1 / 2 / 3 / 1 | 3m 23s / 10m 38s / 15m 01s / 2m 49s |
| `scoped-override-7` | `baseline` | 6 / 6 | 12 | 6 | 0 | 1 / 2 | 3m 08s / 6m 59s |
| `scoped-override-10` | `baseline` | 6 / 7 / 8 / 0 | 21 | 13 | 0 | 1 / 2 / 3 / 1 | 3m 39s / 9m 11s / 14m 19s / 1m 55s |
| `scoped-override-2` | `no-plan` | 3 / 6 / 1 | 10 | 6 | 0 | 1 / 3 / 1 | 3m 19s / 12m 44s / 1m 43s |
| `scoped-override-5` | `no-plan` | 4 / 5 / 2 | 11 | 5 | 0 | 1 / 3 / 1 | 2m 26s / 15m 46s / 1m 58s |
| `scoped-override-8` | `no-plan` | 7 / 9 / 0 | 16 | 8 | 0 | 1 / 3 / 1 | 3m 33s / 20m 02s / 1m 07s |
| `scoped-override-11` | `no-plan` | 5 / 12 / 2 | 19 | 13 | 0 | 1 / 3 / 1 | 2m 09s / 20m 32s / 1m 41s |
| `scoped-override-3` | `sonnet-reviews` | 4 / 4 | 8 | 3 | 0 | 1 / 2 | 2m 38s / 6m 41s |
| `scoped-override-6` | `sonnet-reviews` | 5 / 7 / 4 / 3 | 19 | 10 | 0 | 1 / 2 / 3 / 1 | 3m 42s / 12m 54s / 15m 43s / 2m 12s |
| `scoped-override-9` | `sonnet-reviews` | 7 / 5 / 9 / 0 | 21 | 10 | 0 | 1 / 2 / 3 / 1 | 2m 56s / 12m 29s / 19m 29s / 2m 01s |
| `scoped-override-12` | `sonnet-reviews` | 7 / 6 / 7 / 1 | 21 | 11 | 0 | 1 / 2 / 3 / 1 | 2m 44s / 9m 40s / 14m 09s / 2m 16s |

## Share of the cost

From the steps of `metrics.md`. Every make and resolve step and every main session used `claude-opus-5-6`. The reviews and checks of `sonnet-reviews` used `claude-sonnet-5-6`, and those of the other options `claude-opus-5-6`. Every step used the effort `medium`.

| Run | Option | Make | Review | Check | Resolve | Main session | Plan stage | Execution stage |
|---|---|---|---|---|---|---|---|---|
| `flow-layout-1` | `baseline` | 34% | 36% | 4% | 6% | 20% | 30% | 17% |
| `flow-layout-4` | `baseline` | 38% | 33% | 3% | 4% | 23% | 19% | 19% |
| `flow-layout-7` | `baseline` | 38% | 41% | 3% | 3% | 16% | 31% | 19% |
| `flow-layout-10` | `baseline` | 20% | 34% | 9% | 17% | 20% | 56% | – |
| `flow-layout-2` | `no-plan` | 37% | 43% | 2% | 4% | 14% | – | 51% |
| `flow-layout-5` | `no-plan` | 37% | 39% | 4% | 5% | 16% | – | 43% |
| `flow-layout-8` | `no-plan` | 30% | 30% | 5% | 6% | 29% | – | – |
| `flow-layout-11` | `no-plan` | 38% | 35% | 0% | 0% | 27% | – | – |
| `flow-layout-3` | `sonnet-reviews` | 39% | 31% | 3% | 7% | 20% | 25% | 24% |
| `flow-layout-6` | `sonnet-reviews` | 35% | 30% | 5% | 10% | 20% | 30% | 22% |
| `flow-layout-9` | `sonnet-reviews` | 38% | 30% | 4% | 7% | 21% | 23% | 28% |
| `flow-layout-12` | `sonnet-reviews` | 43% | 27% | 3% | 8% | 19% | 58% | – |
| `scoped-override-1` | `baseline` | 27% | 37% | 7% | 17% | 12% | 25% | 46% |
| `scoped-override-4` | `baseline` | 31% | 38% | 7% | 11% | 14% | 22% | 39% |
| `scoped-override-7` | `baseline` | 26% | 36% | 8% | 14% | 17% | 56% | – |
| `scoped-override-10` | `baseline` | 28% | 41% | 6% | 11% | 14% | 26% | 38% |
| `scoped-override-2` | `no-plan` | 28% | 37% | 7% | 11% | 17% | – | 52% |
| `scoped-override-5` | `no-plan` | 28% | 40% | 7% | 12% | 13% | – | 55% |
| `scoped-override-8` | `no-plan` | 28% | 40% | 6% | 11% | 15% | – | 57% |
| `scoped-override-11` | `no-plan` | 24% | 37% | 7% | 15% | 17% | – | 57% |
| `scoped-override-3` | `sonnet-reviews` | 40% | 24% | 4% | 12% | 20% | 49% | – |
| `scoped-override-6` | `sonnet-reviews` | 32% | 29% | 6% | 16% | 17% | 29% | 31% |
| `scoped-override-9` | `sonnet-reviews` | 32% | 28% | 6% | 20% | 14% | 27% | 41% |
| `scoped-override-12` | `sonnet-reviews` | 34% | 31% | 6% | 12% | 17% | 26% | 33% |

## Checks

Checked in copies of the branches as described in `inputs/README.md`. The own tests of each run pass.

### `flow-layout`

`FlowCheckTests.swift` passes for each run, and the own tests of each run fail once the layout of the start commit is restored. No public declaration changed.

- `flow-layout-1`, `-4`, `-6`, `-7` and `-9` exclude the first item in both methods, which keep separate calculations of the line breaks. A rounding case in which the two disagree stays, as before the change. `-4` and `-6` recorded it as an idea, and `-1` recorded an idea to share the calculation.
- `flow-layout-2`, `-3` and `-5` move the calculation into one private method, so the two cannot disagree.

### `scoped-override`

`ScopedCheckTests.swift` and `DeinitCheckTests.swift` cover the first 9 checks. The others were checked in the source, the tests and the README. The function is called `withOverride` in every run.

- **Adjusted test**: in `scoped-override-1`, `-4` and `-6`, a `TaskLocal` carries the override, so a bare thread does not see it. `-9` uses one only to record a build. `inFlightNotCached` resolves on such a thread and would wait forever, so it used a `Task` in these four runs.
- **Limit of a check**: "A dependency that was built inside of the closure and holds the overridden one is not returned after it" passes with the test of the check. In `-1` and `-9`, it does not hold for a dependency that gets the overridden one through another thread while it is built, see the probe. Both document the limit, `-9` as an unmet requirement. Read strictly, both pass 13 of 14.
- **Existing tests**: `scoped-override-5` changed a helper of an existing test. The original file passes with its change, as in `-1`, `-4`, `-8`, `-11` and `-12`, which only added tests to it.

## Beyond the checks

[probe/ScopedProbeTests.swift](probe/ScopedProbeTests.swift) was written after the first runs of `scoped-override`, extended after the fourth call, and ran for each finished run alike. It is no check of the input.

| Probe | Result |
|---|---|
| Overlapping closures that end out of order leave no override behind | Passed by each run |
| An earlier override of another dependency applies in the closure | Passed by each run |
| 200 concurrent closures and resolves neither crash nor leave an override behind | Passed by each run |
| A dependency that uses a scoped override in its `init` can be resolved | Passed by `scoped-override-1`, `-4`, `-5` and `-6`. The others recurse until they crash, and `-11` stops with a message that names the cause after 100 attempts. Their documentation states this limit. The existing `override` has the same problem. |
| A dependency that gets the overridden one through a bare thread while it is built is not returned after the closure | Passed by each run except `scoped-override-9` |
| The same through a `Task` | Passed by each run except `scoped-override-1` |

Costs and limits the runs state themselves:

- `scoped-override-1` makes each read of a cached instance about 0.25 µs slower, also in `.live`.
- `scoped-override-6` does not support the existing overrides inside of the closure.
- `scoped-override-11` ends an override that is set with the existing functions inside of the closure together with it, while the other runs keep it after the closure or do not support it.
- `scoped-override-1`, `-4` and `-6` limit the override to the task of the closure. The others apply it to the whole process while the closure runs.

## Checks left to the user

| Run | Checks |
|---|---|
| `flow-layout-1` | None |
| `flow-layout-2` | Look at the new preview "Wide first item" |
| `flow-layout-3` | The previews look as before, toggling the spacing still animates |
| `flow-layout-4` | None |
| `flow-layout-5` | Toggling the spacing in the previews still animates |
| `flow-layout-6` | None |
| `flow-layout-7` | None |
| `flow-layout-9` | None |
| `scoped-override-1` | The trap outside of previews and tests, a scoped override in a `#Preview` |
| `scoped-override-2` | A preview that uses `withOverride` |
| `scoped-override-4` | One test on an iOS 18 simulator |
| `scoped-override-5` | `withOverride` in a `#Preview` |
| `scoped-override-6` | Build and tests with the Swift 6.3 compiler |
| `scoped-override-8` | None |
| `scoped-override-9` | A `#Preview` that returns a view from the closure |
| `scoped-override-10` | A `#Preview` that builds an owner in the closure |
| `scoped-override-11` | The `#Preview` of the README |
| `scoped-override-12` | None |

## Learnings of the runs

| Learning | Runs |
|---|---|
| How to test the geometry of a view is not documented | `flow-layout-1`, `flow-layout-2` |
| Check for warnings with a clean build | `flow-layout-2`, `-5` |
| A temporary check cannot be repeated by a review | `flow-layout-5` |
| No rule names comma splices | `flow-layout-6` |
| The Task stage does not say where the original request is recorded | `flow-layout-3` |
| How to run the tests of `snap-dependencies` is not documented | `scoped-override-1`, `-2`, `-4`, `-5`, `-6`, `-8`, `-9`, `-10`, `-12` |
| No foreign code runs while a lock is held | `scoped-override-1`, `-4`, `-5`, `-8`, `-10` |
| The review criteria do not name performance | `scoped-override-1` |
| A `Sendable` class without actor isolation cannot store `@Dependency` | `scoped-override-2` |
| The Task stage does not ask how a feature interacts with existing ones on the same state | `scoped-override-4`, `-11` |
| The Plan stage does not ask for the documentation a change makes outdated | `scoped-override-4` |
| Check the behavior an approach adds, not only the requirements | `scoped-override-6` |
| New tests can pass without the code they should cover | `scoped-override-9`, `-10`, `-11`, `-12`, `flow-layout-9` |
| Tests that share state belong in one serialized suite | `scoped-override-10`, `-12` |
| The Plan stage tries out the whole change, and describes a trial without its setup | `flow-layout-7` |
| The rule against warnings does not say what applies to existing ones | `flow-layout-9` |
| Whether a change follows the conventions or the surrounding code is open | `scoped-override-9` |
| A guarantee names its exceptions | `scoped-override-6` |
| How to handle a minimum Swift version that is not installed | `scoped-override-6` |

## What makes it hard to compare

- **Left out**: `scoped-override-3`, `scoped-override-7` and `flow-layout-8` stopped in the Execution stage before they changed the source. The auto mode of Claude Code denied a command of the subagent that makes the change, which edits the source with a script and builds, and gave no reason. Each of the three has another option, and the subagent runs on Opus in each, so the cause is not the option. `flow-layout-8` left an uncommitted test and its dependency, which its bundle does not hold. Their sessions still ended with `success`.
- **Interrupted**: `flow-layout-10`, `-11` and `-12` hit the usage limit in the Execution stage and are left out. Their cost is that of the finished part, and their `metrics.md` covers only the stages before it.
- **Different numbers of runs**: the runs that were left out are not replaced, so the options have 2 to 4 runs per input.
- **Denied commands**: auto mode denied single commands of most other runs as well, without a reason. They went on with another command.
- **Access**: no run read content of this repository or of another run. The name `snap-experiments` appears in a comment of a script of `snap/` that some runs read.
- **Iterations of `scoped-override-2` and `-10`**: their findings files name the `Scope` of a check without a bullet, so their `metrics.md` count each check as a full review. The tables here are corrected.
- **Time**: every call ran three sessions in parallel, but the last run of a call had less load than the others.
