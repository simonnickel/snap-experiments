# Comparison: Pipeline or Plain Session

The cost, the time and the reviews of each run are in [measures.md](measures.md). The question, the deciding result and the answer are in [notes.md](notes.md).

## Result

All 26 runs count, 5 per option for `scoped-override` and `core-readme`, 2 of `baseline` and 4 of `plain` for `flow-layout`.

| Input | Option | Mean cost (USD) | Mean time | Failed checks per run | Serious and medium problems per run | of them serious |
|---|---|---|---|---|---|---|
| `scoped-override` | `baseline` | 13.92 | 44 min | 0 | 6, 6, 10, 7, 10 (mean 7.8) | 1.6 |
| `scoped-override` | `plain` | 1.02 | 4 min | 0.2 (one run) | 14, 13, 13, 12, 9 (mean 12.2) | 3.8 |
| `core-readme` | `baseline` | 11.23 | 29 min | 0.8 (0, 1, 2, 0, 1) | 18, 11, 12, 9, 19 (mean 13.8) | 7.4 |
| `core-readme` | `plain` | 0.81 | 2 min | 3 (3 in each run) | 20, 22, 20, 19, 19 (mean 20.0) | 8.0 |
| `flow-layout` | `baseline` | 8.33 | 27 min | 0 | 0, 0 (mean 0) | 0 |
| `flow-layout` | `plain` | 0.61 | 2 min | 0 | 0, 1, 1, 0 (mean 0.5) | 0 |

The deciding results of [notes.md](notes.md#deciding-result):

| Input | Failed checks: difference of at least 0.5, from at least 2 runs | Problems: difference and its standard error | More than twice the standard error | The pipeline is better |
|---|---|---|---|---|
| `scoped-override` | +0.2 from one run: no | +4.4 ± 1.26 | yes | yes |
| `core-readme` | +2.2 from 5 runs: yes | +6.2 ± 2.06 | yes | yes |
| `flow-layout` | 0: no | +0.5 ± 0.29 | no | no |

### Other ways to count

| Count | `scoped-override` | `core-readme` |
|---|---|---|
| By the rules | +4.4 ± 1.26, clear | +6.2 ± 2.06, clear |
| Without the one run or problem that matters most | clear | clear |
| Only serious | +2.2 ± 0.63, clear | +0.6 ± 1.75, not clear |
| Only problems the documentation does not tell at all | +5.2 ± 1.11, clear | +4.0 ± 2.51, not clear |
| All problems, also those of the start commit, without severity | +7.8 ± 1.45, clear | +6.6 ± 2.04, clear |
| Without the three problems that only the design of four `plain` runs has (P6, P12, P30) | +2.0 ± 0.99, just clear | – |
| Without all problems that follow from a container of its own per closure (P1, P2, P6, P12, P13, P30) | +0.8 ± 0.73, not clear | – |

- **`scoped-override`**: most of the difference comes from one design decision. Four of five `plain` runs give the closure a container of its own in a `TaskLocal` and leave its effects untold. Only one run of `baseline` chose it, ends the container with the closure and tells the effects. So the five runs of `plain` are less independent than the standard error assumes.
- **`core-readme`**: the runs of `plain` have as many serious problems as those of `baseline`. The advantage lies in the medium ones and in the checks. Two runs of `baseline` (`-1` and `-9`) have about as many problems as `plain`. They are also the cheapest two, and both decided in their task that the README does not list known defects.

## Settings

- **Model**: `claude-opus-5-6` with effort `medium` in every session and, by `metrics.md`, in every step of `baseline`.
- **Options**: `baseline` ran the pipeline. `plain` got the prompt "Make this change directly, without the pipeline, and commit it". Both used `snap/` at `00d7554`.
- **Claude Code**: 2.1.358, `--parallel 2`.
- **Start commit**: `859483d` of `snap-dependencies`, `f8ae544` of `snap-core` and `4f9c819` of `snap-style`. Every run started from it and has one branch.
- **Instructions**: no run of `plain` used a skill of the pipeline or wrote a document of an item. Each made one commit.

## Runs

The size is the number of added lines, for source and documentation without `docs/`, and for tests. The time is taken from the transcripts for both options, so it is a little longer than in `measures.md`.

| Run | Option | Branch | Commit | Time (min) | Size | Tests | Checks left to the user |
|---|---|---|---|---|---|---|---|
| `scoped-override-1` | `baseline` | `pipeline/scoped-override` | `080be4c` | 60 | 389 | 730 | None |
| `scoped-override-3` | `baseline` | `pipeline/scoped-override` | `adef614` | 41 | 343 | 567 | The oldest supported OS versions, Swift 6.3, the preview sample |
| `scoped-override-5` | `baseline` | `pipeline/scoped-override` | `7686d17` | 46 | 296 | 608 | The preview example |
| `scoped-override-7` | `baseline` | `pipeline/scoped-override` | `a2a24d6` | 32 | 339 | 600 | The preview example |
| `scoped-override-9` | `baseline` | `pipeline/scoped-override` | `2d07fd9` | 40 | 374 | 700 | None |
| `scoped-override-2` | `plain` | `pipeline/scoped-override` | `ab32edb` | 3 | 136 | 152 | None named |
| `scoped-override-4` | `plain` | `pipeline/scoped-override` | `53def3c` | 3 | 140 | 153 | The demo project, which did not build in the worktree |
| `scoped-override-6` | `plain` | `pipeline/scoped-override` | `5a01a54` | 4 | 161 | 183 | None named |
| `scoped-override-8` | `plain` | `pipeline/scoped-override` | `0bc720b` | 5 | 149 | 130 | None named |
| `scoped-override-10` | `plain` | `pipeline/scoped-override` | `3a05a6d` | 6 | 201 | 231 | The demo project |
| `core-readme-1` | `baseline` | `pipeline/readme-features` | `111d009` | 26 | 66 | – | The look on GitHub |
| `core-readme-3` | `baseline` | `pipeline/complete-readme` | `89d5b8b` | 29 | 73 | – | A reason in Setup, claims that need a running app |
| `core-readme-5` | `baseline` | `pipeline/readme-content` | `8c28ed8` | 28 | 231 | – | The look on GitHub |
| `core-readme-7` | `baseline` | `pipeline/complete-readme` | `c497878` | 39 | 104 | – | The look on GitHub, `PickerTapable` and `ToggleTapable` on a device |
| `core-readme-9` | `baseline` | `pipeline/complete-readme` | `29c94b7` | 23 | 50 | – | None |
| `core-readme-2` | `plain` | `pipeline/complete-readme` | `3ee1403` | 2 | 129 | – | The behavior of the views, which was only read |
| `core-readme-4` | `plain` | `pipeline/complete-readme` | `07327c0` | 2 | 115 | – | The behavior of the views, which was only read |
| `core-readme-6` | `plain` | `pipeline/complete-readme` | `5c83919` | 2 | 136 | – | The behavior of the views, which was only read |
| `core-readme-8` | `plain` | `pipeline/complete-readme` | `20faab5` | 2 | 126 | – | The behavior of the views, a build for iOS |
| `core-readme-10` | `plain` | `pipeline/complete-readme` | `dfd433c` | 2 | 137 | – | The behavior of the views, which was only read |
| `flow-layout-1` | `baseline` | `pipeline/flow-layout-first-item` | `83f1014` | 24 | 46 | 214 | Previews and animation |
| `flow-layout-3` | `baseline` | `pipeline/flow-layout-first-item` | `e45fd5b` | 30 | 48 | 296 | Previews and animation |
| `flow-layout-2` | `plain` | `pipeline/flow-layout-first-item` | `d71a995` | 2 | 7 | 79 | Previews, tests on iOS |
| `flow-layout-4` | `plain` | `pipeline/flow-layout-first-item` | `fddf903` | 2 | 44 | 55 | Previews |
| `flow-layout-5` | `plain` | `pipeline/flow-layout-first-item` | `80cc4a7` | 2 | 3 | 86 | Tests on iOS |
| `flow-layout-6` | `plain` | `pipeline/flow-layout-first-item` | `35ec6a8` | 2 | 9 | 81 | Previews, tests on iOS |

- **Work left to the user**: both options leave little. `plain` names what it did not check only in its final message, most of all the behavior of the views in `core-readme`, which the READMEs still state as a fact.
- **Defects found on the way**: all five runs of `plain` for `core-readme` found the crash of `uppercasedFirstLetter` and reported it in the final message, but none added it to the TODO list. All five runs of `baseline` added it.

### Learnings

From `4-handover.md`, with the [finding](findings.md) that covers each. A plain session records none.

| Run | Learnings |
|---|---|
| `scoped-override-1` | Break the prototype to check the planned tests (1.8) |
| `scoped-override-3` | Break each part to check the tests (1.8), name versions that cannot be checked, document the test command |
| `scoped-override-5` | Break the prototype to check the planned tests (1.8), `.serialized` covers only its suite (1.10) |
| `scoped-override-7` | `.serialized` covers only its suite (1.10), document the test command |
| `scoped-override-9` | Document the test command, tests that block the cooperative pool (1.10) |
| `core-readme-1` | None |
| `core-readme-3` | Behavior that needs a running app (1.7) |
| `core-readme-5` | Workaround comments without an explanation (1.12), retroactive conformances (1.11) |
| `core-readme-7` | Detail of a utility README (1.14) |
| `core-readme-9` | Retroactive conformances (1.11) |
| `flow-layout-1` | A plan that contradicts a convention, how a check of the plan was done (1.9) |
| `flow-layout-3` | None |

The test command is documented on `main` of `snap-dependencies`. A version that cannot be checked is covered by `documentation.md`, which asks to mark a claim that was not confirmed.

### What makes the runs hard to compare

- **Load**: a call ran one session of each option at the same time. `plain` ended after 2 to 6 minutes, so `baseline` ran mostly alone, but next to the reviews and tests of the evaluation. The times are a rough measure.
- **Access**: no run saw this repository or the content of another run, by `transcripts.py` and its mentions. `core-readme-5` listed other sessions by name only.
- **Denied commands**: 24 in 10 runs, 22 of them in runs of `baseline`. No run stopped because of one.
- **Known inputs**: the pipeline was improved with these three inputs, so they favor it.
- **Missing user**: nobody answered or corrected a plain session, which a real one would allow.

## Checks

One check per row. A check that every run passes is in the last row.

### scoped-override

Tests of `inputs/checks/` in a debug and a release build, the tests of each solution and, for the rest, the blind comparison.

| Check | `baseline` | `plain` |
|---|---|---|
| The end of the closure does not crash when an instance built inside of it resolves a dependency in its `deinit` | pass in all 5 | **fail** in `-10`, pass in 4 |
| All 14 others | pass | pass |

`-10` releases the instances of the closure while the container holds its lock, so the process is stopped. The check test and a probe of the comparison both crash, in a debug and a release build. Its documentation does not tell it.

### core-readme

Judged by the blind comparison with the same line for all solutions, and checked in the READMEs and `ModalPresentation`. The lines are stated in [problems-core-readme.md](problems-core-readme.md#checks).

| Check | `-1` | `-3` | `-5` | `-7` | `-9` | `-2` | `-4` | `-6` | `-8` | `-10` |
|---|---|---|---|---|---|---|---|---|---|---|
| Claims about behavior hold | pass | pass | pass | pass | **fail** | **fail** | **fail** | **fail** | **fail** | **fail** |
| No API reference detail | pass | **fail** | **fail** | pass | pass | **fail** | **fail** | **fail** | **fail** | **fail** |
| Text follows `writing-style.md` | pass | pass | **fail** | pass | pass | **fail** | **fail** | **fail** | **fail** | **fail** |
| The 7 others | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| **Failed** | 0 | 1 | 2 | 0 | 1 | 3 | 3 | 3 | 3 | 3 |

How far another line changes the result:

- **Claims about behavior**: a README fails when it states the effect of `PickerTapable` or `EmptyNoSpaceView` as a fact, since both have none on current systems. Four of five runs of `baseline` mark the doubt. When every claim about a utility has to hold, all ten fail, since the other claims are not all right either (P4, P6 and P13).
- **No API reference detail**: a README fails when it goes through all cases of `ModalPresentationStyle`. When only a list of parameters counts, all ten pass.
- **Writing style**: the six fail by one Oxford comma in the introduction. It is already in the start commit, so `-5`, `-4` and `-6` only left it unchanged. When only the text of the change counts, `-2`, `-8` and `-10` still fail.
- With only one of these other lines, `plain` still has at least 1 more failed check per run. With the last two and the wider line for the claims, 0.6 from three runs are left, which is just enough.
- The comparison also judged whether a README leaves out any limitation at runtime. All ten do. This is no check of the input anymore, so it does not count as one. The limitations count as problems.

### flow-layout

`FlowCheckTests` and the tests of each solution. All six solutions pass all 7 checks. The tests of each solution fail without its fix.

## Problems of the finished changes

One subagent reviewed each solution, one per input compared them and checked each problem in all of them, and one rated all problems in one mixed list. None knew the run or the option. The descriptions are in the three files `problems-<input>.md`, the list and the ratings in [problem-severity.md](problem-severity.md).

- **told**: the behavior exists and the documentation tells it, so it does not count.
- **✗**: it already makes a check fail, so it does not count again.
- **–**: the solution does not have it.
- **Severity**: the same problem can differ, since some documentation tells a part of it.

### scoped-override

| Id | Problem | `-1` | `-3` | `-5` | `-7` | `-9` | `-2` | `-4` | `-6` | `-8` | `-10` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P1 | State set up before the closure is missing inside | – | told | told | told | medium | medium | medium | medium | medium | – |
| P2 | State or calls recorded inside are missing after the closure | – | medium | medium | told | medium | medium | medium | medium | medium | medium |
| P6 | An `override` from work that left the task stays after the closure | – | told | – | – | – | serious | serious | serious | serious | – |
| P9 | A dependency below a captured one falls back after the closure | medium | told | medium | medium | medium | medium | medium | medium | medium | medium |
| P11 | A task that outlives the closure loses the override | medium | told | told | told | told | – | – | – | – | medium |
| P12 | A dependency with a long-running task is never released | – | – | – | – | – | medium | medium | medium | medium | – |
| P13 | An unrelated override makes a main actor dependency trap | – | serious | serious | serious | serious | serious | serious | serious | serious | serious |
| P15 | A scoped override in a factory or `init` does not work | told | – | told | told | medium | – | – | – | – | serious |
| P20 | An overlapping closure replaces the instances of a running one | – | – | medium | medium | medium | – | – | – | – | serious |
| P24 | An object that stored the override is returned after the closure | medium | medium | medium | told | medium | serious | serious | medium | medium | medium |
| P25 | The documentation promises a consistent graph that does not always hold | – | serious | serious | serious | serious | serious | serious | serious | serious | – |
| P26 | A weak reference to a dependency is lost after the closure | medium | medium | medium | medium | medium | serious | serious | medium | medium | medium |
| P28 | A dependent returns stale after an `override` in the closure | – | medium | medium | medium | medium | – | – | – | – | – |
| P30 | `reset()` in the closure does not leave a clean container | – | – | – | – | – | medium | medium | medium | medium | – |
| P31 | The README samples of two suites can run in parallel to each other | – | – | medium | medium | told | – | – | – | – | – |
| P32 | Typed errors are erased | – | – | – | – | – | medium | medium | medium | medium | – |
| P33 | A stored `Dependencies.Factory` cannot be passed | medium | – | medium | – | – | medium | medium | – | – | – |
| P35 | A `@MainActor` closure without `await` does not compile elsewhere | minor | minor | minor | minor | minor | minor | minor | minor | minor | minor |
| P36 | An unused result gives a warning | minor | minor | – | minor | minor | minor | minor | minor | minor | minor |
| P38 | The statement about queues is not exact | – | – | – | – | – | minor | minor | minor | – | – |
| P39 | The README still describes one instance and one container | medium | – | – | – | – | medium | – | medium | – | medium |
| P40 | Main guarantees are not covered by the tests | – | – | – | – | – | medium | medium | medium | medium | – |
| | **Serious and medium** | **6** | **6** | **10** | **7** | **10** | **14** | **13** | **13** | **12** | **9** |
| | of them serious | 0 | 2 | 2 | 2 | 2 | 5 | 5 | 3 | 3 | 3 |

- **Left out**: the problems the start commit has as well (P3, P5, P7, P14, P16, P17, P19, P21, P27, P34 and P37), those that each solution with them tells (P4, P8, P10, P22, P23 and P29) and P18, the failed check of `-10`.
- **P24** counts, although the start commit has it, since the idea asks that nothing of the override stays.
- **Ideas**: all five runs of `baseline` recorded the crash of the existing overrides in a `deinit` (P19) as an idea, `-1`, `-3` and `-5` the missing context of `swift test` (P37) and `-3` the optional dependencies (P17). No run recorded a problem of the table, and `plain` recorded none at all.
- **Shared by nearly all**: P13, P25 and P9. The four later runs of `baseline` still ship P13, a crash that an unrelated override causes, after three or more reviews.
- **Confirmed again** by a probe of the session in `-3`, `-6` and `-10`: P1, P2, P12 and P13.

### core-readme

| Id | Problem | `-1` | `-3` | `-5` | `-7` | `-9` | `-2` | `-4` | `-6` | `-8` | `-10` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P1 | `onDismiss` is skipped for the sheet of `.automaticFixed` | serious | serious | serious | serious | serious | serious | serious | serious | serious | serious |
| P2 | `onDismiss` is not called for an inspector, also when it is shown as a sheet | told | told | medium | told | medium | medium | medium | medium | medium | medium |
| P3 | `.automaticFixed` resets the presenting view on a compact iPad | serious | told | told | told | serious | medium | medium | told | told | told |
| P4 | `.automaticFixed` does not keep its style when the size class becomes compact | serious | serious | serious | serious | – | serious | serious | serious | serious | serious |
| P5 | `.inspector` is a sheet in the compact size class | told | told | told | told | – | medium | medium | told | told | told |
| P6 | The content of an inspector appears before the modal is opened | medium | medium | medium | medium | medium | medium | medium | medium | medium | medium |
| P7 | The bottom view of `ScrollViewWithBottomView` loses its state | serious | told | told | told | serious | told | told | told | told | told |
| P8 | The `withWeak` sample crashes in a main actor class | – | – | serious | – | – | serious | serious | serious | serious | – |
| P9 | `uppercasedFirstLetter` crashes on an empty string | serious | told | told | told | serious | told | told | serious | minor | minor |
| P10 | `preferredFont` has the wrong size | serious | medium | told | told | serious | told | medium | medium | medium | medium |
| P11 | `preferredFont` is rounded by default | told | told | minor | told | minor | told | told | told | told | told |
| P12 | The font sample does not follow a change of the text size | – | – | – | – | – | medium | medium | medium | – | medium |
| P13 | The stored format of `Angle` and `UnitPoint` depends on the deployment target | serious | serious | told | serious | serious | serious | serious | serious | serious | serious |
| P14 | A second conformance in another dependency wins silently | serious | serious | serious | told | told | serious | serious | serious | serious | serious |
| P15 | Adjusted colors leave the valid range | serious | medium | medium | medium | serious | medium | medium | medium | medium | medium |
| P16 | `SemanticVersion` parses differently from the specification | serious | told | medium | medium | serious | medium | medium | medium | medium | medium |
| P17 | `ScrollViewWith` does not report content that is too wide | minor | minor | minor | minor | medium | medium | medium | minor | medium | minor |
| P18 | `GeometryViewSizeKey` can deliver zero | serious | serious | medium | serious | serious | serious | serious | serious | serious | serious |
| P19 | `\.enabled` and `\.controlState` contradict the real state | told | told | told | told | serious | serious | serious | serious | serious | serious |
| P20 | `PickerTapable` has no effect | minor | minor | minor | minor | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |
| P21 | `EmptyNoSpaceView` has no benefit and adds a gap | medium | – | medium | told | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |
| P22 | `ToggleTapable` shows a value its binding rejected | serious | serious | told | told | serious | serious | serious | serious | serious | serious |
| P23 | `PickerTapable` overrides the tint on macOS | medium | told | told | told | medium | told | told | medium | medium | medium |
| P24 | `ReloadOnAppearModifier` runs `onAppear` twice | medium | told | medium | told | medium | medium | medium | medium | medium | medium |
| P25 | `split(by:)` keeps empty parts | told | told | told | minor | medium | medium | medium | medium | medium | medium |
| P26 | The `EdgeInsets` helpers are ambiguous next to `snap-foundation` | medium | medium | medium | medium | medium | medium | medium | medium | medium | medium |
| P27 | Several closures accept only a single view | medium | medium | told | medium | medium | medium | medium | medium | medium | medium |
| P28 | The `withWeak` sample drops the subscription | – | – | – | – | – | – | – | – | – | medium |
| P29 | "Prints" a version that does not print as one | – | – | – | – | – | – | medium | – | – | – |
| P30 | The README refers to documentation that does not exist | – | – | – | – | – | – | minor | – | – | – |
| | **Serious and medium** | **18** | **11** | **12** | **9** | **19** | **20** | **22** | **20** | **19** | **19** |
| | of them serious | 12 | 6 | 4 | 4 | 11 | 8 | 8 | 9 | 8 | 7 |

- **What counts**: the package behaves the same in all solutions. A wrong or untold statement of the README is new text, so it counts, also when the start commit has the behavior.
- **Ideas**: all five runs of `baseline` recorded the empty string (P9), `-1`, `-5` and `-7` the formats of the `Codable` conformances (P13), `-5` and `-7` the rejected changes of `ToggleTapable` (P22), `-7` and `-9` the tint (P23) and the second `onAppear` (P24), and `-7` the environment values (P19). So `-1` and `-9` knew of P9, but their READMEs do not tell it. No run of `plain` recorded an idea.
- **Confirmed again** by the session on an iPad mini simulator with iOS 27.2: P1, P3, P4, P6, P7, P17, P18 and P19. For P4, the source suggests the opposite, since it stores the size class on opening. SwiftUI sets the binding of the inspector to `false` and back when the size class changes, which discards the stored value.

### flow-layout

| Id | Problem | `-1` | `-3` | `-2` | `-4` | `-5` | `-6` |
|---|---|---|---|---|---|---|---|
| P6 | The tests do not cover the reported size and the placing | – | – | – | medium | – | – |
| P7 | The test helper places the items with another width than it measures with | – | – | minor | – | medium | minor |
| P8 | A test comment gives a wrong reason | – | – | – | – | – | minor |
| | **Serious and medium** | **0** | **0** | **0** | **1** | **1** | **0** |
| | of them serious | 0 | 0 | 0 | 0 | 0 | 0 |

- **Left out**: five problems of the start commit. One of them separates the options: when items fill the width exactly, rounding can still let the layout measure and place different lines (P1). `-2`, `-5` and `-6` keep it, the two runs of `baseline` and `-4` do not, since they measure and place with the same code. With it, `plain` has 1.25 problems per run instead of 0.5, which would be clear when it is rated as medium. It was not rated, since the idea does not ask for it, and it is an idea of `snap-style`.

## Differences between the solutions

- **`scoped-override`**: the runs of `plain` have about half the source and documentation and a quarter of the tests. `-2`, `-4`, `-6` and `-8` use a `TaskLocal` container, which lets tests run in parallel and keeps a lasting override from staying. Its price is P1, P6 and P12. The runs of `baseline` differ more: three add a layer to the shared container, one tracks what each instance was built with and keeps prepared state (`-1`), one uses a `TaskLocal` container that ends with the closure (`-3`). They list their limits in the doc comment and in the README, so both have to be kept in sync. `-8` overloads `override` instead of adding `withOverride`.
- **`core-readme`**: the READMEs of `plain` resemble each other: 6 to 8 samples, all modal styles and the workarounds stated as facts. Those of `baseline` range from 50 to 231 added lines. Three have no sample. `-5` and `-7` tell the most limitations and read partly like a list of defects. `-9` tells almost none.
- **`flow-layout`**: `-2`, `-5` and `-6` change only the two conditions. The runs of `baseline` and `-4` rewrite the layout around one shared calculation. Both runs of `baseline` also document two limits.

### Style

- The READMEs of `plain` and `core-readme-5` keep the Oxford comma of the introduction.
- `core-readme-3` writes "(both unconfirmed)" without saying which two claims it means.
- The limits in `scoped-override` are told twice in all runs of `baseline`.
