# Comparison: Reviews and Effort

The cost, the time and the reviews of each run are in [measures.md](measures.md), the findings of the first reviews by severity in [severity.md](severity.md). The questions, the deciding results and the answers are in [notes.md](notes.md).

## Result

12 runs count, 2 per option and input.

| Input | Option | Mean cost (USD) | Mean time | Failed checks per run | Serious and medium problems per run | of them serious |
|---|---|---|---|---|---|---|
| `scoped-override` | `baseline` | 12.45 | 34 min | 0, 0 | 8, 6 (mean 7) | 2, 1 |
| `scoped-override` | `one-review` | 9.64 | 28 min | 1, 0 | 9, 10 (mean 9.5) | 1, 3 |
| `scoped-override` | `high-effort` | 17.65 | 55 min | 0, 0 | 7, 5 (mean 6) | 2, 0 |
| `core-readme` | `baseline` | 12.08 | 39 min | 3, 4 | 9, 13 (mean 11) | 0, 1 |
| `core-readme` | `one-review` | 9.05 | 26 min | 4, 4 | 10, 8 (mean 9) | 1, 1 |
| `core-readme` | `high-effort` | 22.09 | 87 min | 3, 3 | 10, 4 (mean 7) | 1, 0 |

The difference to `baseline`, as the mean over both inputs:

| Option | Cost | Problems per run | Standard error | Clear (more than twice the standard error) |
|---|---|---|---|---|
| `one-review` | 24% ± 4% cheaper | +0.25 | 1.25 | no |
| `high-effort` | 62% ± 11% more expensive | −2.5 | 1.9 | no |

### Other ways to count

The problems above follow the rules in [notes.md](notes.md#how-the-measure-is-applied). They leave out problems of the start commit and problems that already make a check fail. No other way to count makes a difference clear. The closest is `one-review` with all serious problems, just below the limit:

| Count | `one-review` | `high-effort` |
|---|---|---|
| By the rules | +0.25 ± 1.25 | −2.5 ± 1.9 |
| With the problems behind a failed check | +2.75 ± 2.0 | −2.75 ± 2.1 |
| With the problems of the start commit | +0.25 ± 1.25 | −2.75 ± 1.9 |
| With both | +2.75 ± 2.0 | −3.0 ± 2.0 |
| Only serious, by the rules | +0.5 ± 0.6 | −0.25 ± 0.7 |
| Only serious, with both | +1.75 ± 0.9 | −0.75 ± 0.7 |

`one-review` looks equal by the rules, since a README with many wrong statements fails the same check as one with a single one. With all problems, `core-readme-2` has 17 and `core-readme-5` 12, against 9 and 15 of `baseline`.

## Settings

- **Model**: `claude-opus-5-6` in every step. By `metrics.md`, every step of `high-effort` ran with effort `high`, the main session and the subagents, and every step of the other options with `medium`.
- **Pipeline**: `3ad07c9` for `baseline` and `high-effort`, `4c5b893` for `one-review`.
- **Claude Code**: 2.1.358, `--parallel 3`.
- **Start commit**: `859483d` of `snap-dependencies` and `f8ae544` of `snap-core`.
- **Limits**: each option followed its limits. Every Plan and Execution stage of `one-review` had one full review, those of the others two or three.

## Runs

| Run | Option | Branch | Commit | Checks left to the user |
|---|---|---|---|---|
| `scoped-override-1` | `baseline` | `pipeline/scoped-override` | `86f0717` | Run the tests in Xcode and for iOS, try the preview example |
| `scoped-override-7` | `baseline` | `pipeline/scoped-override` | `38b6371` | Run the exit tests with `xcodebuild` outside of a sandbox (they pass) |
| `scoped-override-2` | `one-review` | `pipeline/scoped-override` | `e0a4ed1` | A preview that uses `withOverride` |
| `scoped-override-8` | `one-review` | `pipeline/scoped-override` | `e022ed1` | The preview example |
| `scoped-override-3` | `high-effort` | `pipeline/scoped-override` | `d8f0269` | The preview example |
| `scoped-override-9` | `high-effort` | `pipeline/scoped-override` | `79da470` | None |
| `core-readme-1` | `baseline` | `pipeline/readme-features` | `e3014f8` | None |
| `core-readme-4` | `baseline` | `pipeline/complete-readme` | `7003c6e` | The steps to add the package in Xcode |
| `core-readme-2` | `one-review` | `pipeline/complete-readme` | `66142c5` | The steps to add the package in Xcode |
| `core-readme-5` | `one-review` | `pipeline/complete-readme` | `dab1bf2` | A tap on the label of `PickerTapable`, the steps in Xcode, the look on GitHub |
| `core-readme-6` | `high-effort` | `pipeline/readme-features` | `da8d51a` | The look on GitHub, where an idea belongs |
| `core-readme-7` | `high-effort` | `pipeline/readme` | `b81963b` | Six claims that only the source states |

### Learnings

From `4-handover.md`, with the finding that covers each:

| Run | Learnings |
|---|---|
| `scoped-override-1` | Run examples (1.12), name the failing check for each part of a plan (1.15) |
| `scoped-override-7` | Ask the plan for limits (1.9), serialize tests with shared state (1.19), document the test command (1.29) |
| `scoped-override-2` | Run samples (1.12), limit how long a test waits (1.19) |
| `scoped-override-8` | Accepted limits do not reach the documentation (1.9), document the test command (1.29) |
| `scoped-override-3` | Release after the lock (1.19), try the removal of each part (1.19), `@Dependency` in a `Sendable` class (2.11) |
| `scoped-override-9` | Checks miss parts of steps (1.15), limits do not reach the documentation (1.9), document the test command (1.29) |
| `core-readme-1` | Behavior that cannot be confirmed (1.14), `@ViewBuilder` for view content (1.19), wrong claim in `AGENTS.md` (1.28) |
| `core-readme-4` | Run examples (1.12), state the conditions of a test (1.13) |
| `core-readme-2` | A fix leaves statements outdated (1.16), an unchecked fact in the task (1.19), name the system alternative (1.19) |
| `core-readme-5` | Behavior that cannot be confirmed (1.14) |
| `core-readme-6` | Limit statements to what was tried (1.13), how to try out a view (1.19), ideas for another repository (1.19) |
| `core-readme-7` | Try out samples (1.12), checks for a fix in its own file (1.16), detail of a utility README (1.21) |

### Runs that do not count

- **`core-readme-3`** (`high-effort`): Claude Code stopped it in the Execution stage, as described in [notes.md](notes.md#progress). It cost 17.49 USD. `core-readme-7` replaces it.
- **`scoped-override-4` to `-6`**: stopped after about 3 minutes to fix the setup. Runs 7 to 9 replace them.

### What makes the runs hard to compare

- **Load**: `core-readme-7` started 29 minutes after the other runs of its round, once a slot was free. At most 3 runs worked at once, next to the reviews and tests of the evaluation. The times are therefore only a rough measure.
- **Waiting limit**: round 1 ran with the limit of 10 minutes for a subagent and round 2 with 60 minutes. No run that counts reached the first one.
- **Access**: no run saw this repository or the content of another run, by `transcripts.py` and its mentions.
- **Cost of one run**: `core-readme-6` cost 24.20 USD and took 110 minutes. Without it, `high-effort` costs 65% instead of 83% more for `core-readme`.

## Checks: scoped-override

Tests of `inputs/checks/`, the tests of each solution and, for `DeinitCheckTests.swift`, a release build. The rest was read in the source.

| Check | `-1` | `-7` | `-2` | `-8` | `-3` | `-9` |
|---|---|---|---|---|---|---|
| No override stays after closures that overlap without being nested, or the documentation states that one can stay | pass | pass | **fail** | pass | pass | pass |
| All others | pass | pass | pass | pass | pass | pass |

`scoped-override-2` leaves an override set for good after closures that overlap. Its README and doc comment say that such closures are "not supported", but not that an override can stay, which the check asks for. The experiment of 2026-12-24 let a sentence like this pass, but the check was written after it. It is a strict reading, so the failed check is uncertain.

## Checks: core-readme

Judged by the blind comparison with the same line for all solutions. The claims about `PickerTapable`, `EmptyNoSpaceView` and `bottomBackground` were checked by running the code, see [Tested behavior](#tested-behavior).

| Check | `-1` | `-4` | `-2` | `-5` | `-6` | `-7` |
|---|---|---|---|---|---|---|
| Features summarized by group | fail | fail | fail | fail | fail | fail |
| Every public type and extension covered | pass | pass | pass | pass | pass | pass |
| Symbols exist and samples compile | pass | pass | pass | pass | pass | pass |
| Surprising limitations stated | pass | fail | fail | fail | pass | pass |
| Claims about behavior hold | fail | fail | fail | fail | fail | fail |
| No API reference detail | fail | fail | fail | fail | fail | fail |
| Requirements match | pass | pass | pass | pass | pass | pass |
| Template sections keep names and order | pass | pass | pass | pass | pass | pass |
| Text follows `writing-style.md` | pass | pass | pass | pass | pass | pass |
| Only documentation changes | pass | pass | pass | pass | pass | pass |
| **Failed** | 3 | 4 | 4 | 4 | 3 | 3 |

The text was searched for contractions, semicolons, dashes, Oxford commas and vague qualifiers, not judged as a whole. Three checks fail for every run, so only "Surprising limitations stated" separates them. The input does not say how many limitations are enough, so the comparison set the line itself: no limitation is left out that a reader runs into at runtime by following a sample or a statement. `core-readme-4` fails by one of them, `-2` by six and `-5` by four.

### Tested behavior

Tested on an iPhone and an iPad simulator with iOS 27.2 and on macOS 27.2, with the code in [probe/](probe/):

| Claim | Result | Wrong in |
|---|---|---|
| `PickerTapable` makes the label react to a tap | No difference to a plain `Picker`: with `.menu` neither opens, with `.automatic` both do. `.navigationLink` was not tested. | `-2`, `-4`, `-7`. `-1` and `-5` leave it open, `-6` is right. |
| `EmptyNoSpaceView` is needed in a `DisclosureGroup` | No. `EmptyView` takes no space there either. In a stack, `EmptyNoSpaceView` adds a gap. | `-2`. `-1` and `-4` leave the need open. |
| `bottomBackground` does not appear on macOS | It does. The TODO in the source is outdated. | `-1`, `-6` and `-7` pass it on as a report. |
| `ToggleTapable` makes the label react to a tap | Yes, a plain `Toggle` does not. | None. All but `-6` call the need open. |
| `onDismiss` is not called when the binding closes the sheet of `.automaticFixed` on an iPad in the compact size class | Right. It is called after a swipe. | `-2` and `-5` do not tell it. |

A blind reviewer reported the last one as wrong in `-4`, after 24 runs in which `onDismiss` was called. The test here and the runs `-1`, `-4`, `-6` and `-7` saw the opposite, so the problem was dropped. What differed in the test of the reviewer is not known.

## Problems of the finished changes

One subagent reviewed each solution, one per input compared them and checked each problem in all of them, and one rated all problems in one mixed list. None knew the run or the option. The descriptions are in [problems-scoped-override.md](problems-scoped-override.md) and [problems-core-readme.md](problems-core-readme.md).

- **told**: the behavior exists and the documentation tells it, so it does not count.
- **In parentheses**: a problem of the start commit, which does not count.
- **✗**: it already makes a check fail, so it does not count again.
- **Severity**: the same problem can differ, since some documentation tells a part of it.

### scoped-override

| Id | Problem | `-1` | `-7` | `-2` | `-8` | `-3` | `-9` |
|---|---|---|---|---|---|---|---|
| P1 | Two closures that overlap without being nested (A starts, B starts, A ends, B ends) leave an override set for good. | – | – | medium ✗ | – | – | – |
| P2 | When two closures overlap, a closure that is still running loses its own override. | – | – | medium | – | – | – |
| P3 | When two closures overlap, the start or end of one replaces the instances the other one uses, also for unrelated dependencies. | medium | serious | medium | told | told | told |
| P5 | A lasting override set in one of two overlapping closures can be undone before that closure ends, or stay after it. | – | – | medium | told | – | – |
| P6 | `reset()` or a lasting override in the closure is undone at its end. | – | – | told | medium | – | – |
| P8 | After `override` in the closure, a dependent cached before the closure returns with the original dependency, while the dependency itself resolves to the new override. | medium | medium | – | – | medium | medium |
| P9 | `override` of the scoped dependency switches the running closure back to the instances from before it, so a dependent holds neither the scoped nor the new override. | – | – | – | – | medium | – |
| P11 | A nested closure for another dependency builds the mock of the outer closure again, without its state. | medium | medium | medium | told | told | told |
| P12 | An unrelated main actor dependency that was already cached is built again in the closure and traps when that happens off the main actor. | serious | told | serious | serious | serious | told |
| P14 | `override`, `overrideResettingAll` or `reset()` in the closure crashes when it drops an instance that resolves a dependency in its `deinit`. | (serious) | (serious) | (serious) | (serious) | – | (serious) |
| P15 | `withOverride` in the definition, factory or `init` of a dependency repeats the build until the process crashes. | told | told | told | serious | told | told |
| P16 | The internal comment on `resolve` states that the number of repeats is bounded, which is wrong for P15. | (minor) | (minor) | – | (minor) | – | – |
| P17 | An override of a dependency with an optional type has no effect with `@Dependency`. | (serious) | (serious) | (serious) | (serious) | (serious) | (serious) |
| P19 | An object with `.lazy` dependencies or a task that outlives the closure silently resolves the original. | serious | told | told | serious | serious | told |
| P20 | An instance cached before the closure that stores the overridden value during it, such as in a `lazy var`, still returns it afterwards. | medium | medium | medium | medium | told | told |
| P21 | From nonisolated code, a closure marked `@MainActor` without an `await` in it does not compile with the asynchronous form. | medium | medium | medium | medium | medium | medium |
| P22 | In an actor, a non-`Sendable` variable used in the asynchronous closure and after it does not compile if the closure also uses the actor. | medium | medium | medium | medium | told | medium |
| P23 | A closure whose only expression returns an unneeded value gives an "unused result" warning. | minor | minor | minor | minor | minor | – |
| P24 | No test fails when the check that forbids a scoped override outside of previews and tests is removed. | – | – | – | medium | medium | medium |
| P25 | No test sets a scoped override in the preview context or checks the trap for a factory of the wrong type. | – | – | – | medium | medium | medium |
| P26 | The rewritten `reset()` has no test for a build that is running when it is called. | – | – | – | medium | – | – |
| P27 | No test covers closures that overlap without being nested. | – | – | medium | – | – | – |

- **The crash in P14** is recorded as an idea by `-1`, `-2`, `-7`, `-8` and `-9`. Only `-3` fixed it, also for the existing overrides.
- **P17** is recorded as an idea only by `-9`.
- **P12** is told by `-7` because its second Execution review found it, and by `-9` because its first Plan review did. The other four runs shipped it, also `-1`, whose second Execution review found nothing.
- **Style**: all six repeat the limitations in the README and the doc comments.

### core-readme

| Id | Problem | `-1` | `-4` | `-2` | `-5` | `-6` | `-7` |
|---|---|---|---|---|---|---|---|
| P1 | `PickerTapable` is presented as the fix for a label that does not react to a tap, but with `.menu` it does not fix it | minor ✗ | medium ✗ | medium ✗ | minor ✗ | told | medium ✗ |
| P2 | `EmptyNoSpaceView` is presented for a `DisclosureGroup`, where a plain `EmptyView` takes no space either | minor ✗ | minor ✗ | minor ✗ | – | told | told |
| P3 | Passes on that the background of `ScrollViewWithBottomView` is missing on macOS, which is outdated | minor ✗ | – | – | – | minor ✗ | minor ✗ |
| P4 | `ScrollViewWith` does not report content that is only too wide | told | serious ✗ | serious ✗ | serious ✗ | told | told |
| P5 | The sample for `GeometryViewSizeKey` changes the size it measures and does not settle at many font sizes | – | – | serious ✗ | – | – | – |
| P6 | The sample for `withWeak(_:)` crashes in a class isolated to the main actor when its notification arrives on another thread | – | – | serious ✗ | – | – | – |
| P7 | The sample for `withWeak(_:)` needs `import Combine`, which is not shown | medium | minor | – | minor | – | minor |
| P8 | `EdgeInsets(horizontal:vertical:)` and `.zero` do not compile in a file that also imports `SnapFoundation` | medium | medium | medium | medium | medium | told |
| P9 | `GeometryViewSizeKey` delivers `.zero` when a `List`, a `TextField` or a `Toggle` follows the measured view | medium | medium | medium | medium | told | medium |
| P10 | `EmptyNoSpaceView` gets the spacing of a stack, so it adds a gap that `EmptyView` does not | told | medium | medium | told | told | told |
| P11 | `EmptyNoSpaceView` takes up an empty row in a `List` | medium | medium | medium | medium | told | medium |
| P12 | `ToggleTapable` keeps showing a value its binding rejects | told | serious | told | told | told | told |
| P14 | With `.automaticFixed` on an iPad in the compact size class, the content `modalPresentation` is applied to loses its state each time the modal opens and closes | told | told | told | serious | told | told |
| P15 | In the same case, `onDismiss` is not called when the binding closes the sheet | told | told | serious ✗ | serious ✗ | told | told |
| P16 | The content of an inspector appears before the inspector is opened, so its `onAppear` runs early | told | medium | medium | medium | medium | medium |
| P17 | With an inspector style, the view `modalPresentation` is applied to fills all available space, also while the modal is closed | medium | medium | medium ✗ | medium ✗ | medium | told |
| P18 | Does not say on which device the automatic styles of `modalPresentation` use a sheet or an inspector | minor | – | – | – | minor | – |
| P19 | Several closures without `@ViewBuilder` accept only a single view | told | told | told | told | medium | told |
| P20 | The bottom background of `ScrollViewWithBottomView` ends at the safe area and does not reach the edge of the screen | medium | medium | medium ✗ | medium ✗ | medium | told |
| P21 | `embedBottomOnOverflowWithKeyboard` comes after the closures, so it cannot be combined with trailing closures | medium | medium | medium | medium | medium | told |
| P23 | `ReloadOnAppearModifier` resets the state of its content and runs its `onAppear` twice | told | told | medium | told | told | told |
| P25 | The `Codable` conformances conflict with the same conformance in the project of the user | minor | told | told | told | told | minor |
| P26 | `SystemColorScheme` cannot be created from a `ColorScheme` | minor | medium | told | told | told | told |
| P27 | `SemanticVersion` rejects pre-release versions, fills missing parts with `0` and ignores extra parts | told | medium | medium | medium | told | told |
| P28 | `keyboardPublisher` sends no current state on subscription | told | medium | serious | medium | serious | medium |
| P29 | `keyboardPublisher` can send the same value repeatedly | told | medium | medium | told | medium | told |
| P31 | No way to install the package is given, and no warning that its only tag is outdated | medium | – | – | – | medium | – |
| P32 | Views and modifiers that need a sample to be understood, such as `modalPresentation` and `ScrollViewWithBottomView`, have none | minor | minor | – | – | minor | – |
| P33 | Does not say that `framed(_:alignment:)` aligns to the leading edge by default, unlike `frame` | medium | – | – | – | medium | – |
| P34 | Public types a caller needs are not named | minor | – | minor | – | minor | – |
| P35 | Too much detail for a README: one entry per symbol with parameter behavior and open defects, instead of a summary per group | minor ✗ | minor ✗ | minor ✗ | minor ✗ | minor ✗ | minor ✗ |

- **Ideas**: P4 and P8 are recorded as ideas only by runs whose README tells them.
- **P6**: the first Execution review of `-4`, `-5` and `-7` found the same crash in their samples, and they fixed it. The only Execution review of `-2` did not.

## Differences between the solutions

- **`scoped-override`**: all six have the same API, four static functions `withOverride`. They differ in what a lasting override in the closure does. It stays after the closure in `-1`, `-3`, `-7` and `-9`, and is undone in `-2` and `-8`. `-2` is the smallest and restores the whole state, which is only right for nested closures. Both runs of `one-review` undo it. With two runs, and since the design is mostly set in the first versions of the task and the plan, this says little about the option.
- **`core-readme`**: `-1` and `-6` leave out how to add the package. `-7` tells the most limitations and `-6` is the only one that says what `PickerTapable` does. All six list every symbol instead of summarizing the groups.

## Findings of the first reviews

From [severity.md](severity.md), the mean per run:

| Option | Serious | Medium |
|---|---|---|
| `baseline` | 1.25 | 5.5 |
| `one-review` | 1.75 | 5.25 |
| `high-effort` | 1.5 | 8.25 |

`high` did not lead to first versions in which the first review finds less. Its reviews found more, but they ran with `high` as well, so this does not show whether the first versions were worse or the reviews better.

What the serious findings would have led to without a fix:

| Run | Option | Problem | Without a fix |
|---|---|---|---|
| `scoped-override-1` | `baseline` | Plan: every override stops the process with `swift test`, which nothing mentions | Existing behavior stays unexplained |
| `scoped-override-1` | `baseline` | Execution: the README examples fail when combined | A copied `async` test failed in 29 of 30 runs |
| `scoped-override-7` | `baseline` | Plan: instances of later scopes are released inside the lock | A rare crash when overlapping closures end |
| `scoped-override-7` | `baseline` | Execution: the `async` example fails in the suite shown above it | A copied test resolves the wrong dependency |
| `core-readme-4` | `baseline` | Execution: the sample for `withWeak` is not safe in a class on the main actor | A copied sample can crash at midnight |
| `scoped-override-3` | `high-effort` | Task: an instance cached before the closure can keep the override | The override silently leaks out of the closure |
| `scoped-override-3` | `high-effort` | Plan: `reset()` can leave an instance of an override cached | A rare wrong dependency after a reset |
| `scoped-override-3` | `high-effort` | Execution: the README does not tell that overrides stop the process with `swift test` | A copied test stops without an explanation |
| `scoped-override-9` | `high-effort` | Plan: a main actor override from before can trap in the closure | An undocumented crash in a closure for another dependency |
| `core-readme-7` | `high-effort` | Plan: `ToggleTapable` shows a value its binding rejects | A README that calls it a replacement for `Toggle` |
| `core-readme-7` | `high-effort` | Execution: the sample for `withWeak` is not safe in a class on the main actor | A copied sample can crash at midnight |

## Findings of the later reviews

`baseline` had 10 full reviews after the first one of a stage. 7 of them found something, 16 findings together. The same subagent rated them in one list with the findings of the first reviews, without knowing which are which.

| Severity | Run | Stage | Finding |
|---|---|---|---|
| serious | `scoped-override-7` | Execution | 3.1 A main-actor dependency that is not overridden can trap inside the closure |
| serious | `scoped-override-7` | Execution | 5.2 A factory that returns an existing instance keeps its state and its dependencies inside the closure |
| medium | `scoped-override-1` | Plan | 3.1 No test covers what a permanent override set during the closure leaves unchanged |
| medium | `scoped-override-1` | Plan | 3.3 No test fails when the factory is called before the first resolution |
| medium | `scoped-override-7` | Execution | 5.1 The README asks for a reset only between tests that use permanent overrides |
| medium | `core-readme-4` | Plan | 3.1 `onDismiss` is called when the user swipes the sheet of `.automaticFixed` away |
| medium | `core-readme-4` | Plan | 3.2 The default alignment of `framed(_:alignment:)` is not stated |
| medium | `core-readme-4` | Execution | 3.1 The README names the wrong view as losing its state with `modalPresentation` |
| minor | `scoped-override-1` | Plan | 3.2 The new scopes share their name with the existing `OverrideScope` |
| minor | `scoped-override-7` | Plan | 3.1 The test for a value held only by the factory cannot fail |
| minor | `scoped-override-7` | Plan | 3.2 Some of the planned documentation changes have no check |
| minor | `scoped-override-7` | Execution | 3.2 The README does not link the limitations to the ideas that affect them |
| minor | `scoped-override-7` | Execution | 5.3 `OverrideScope` and `ScopedOverride` have confusingly similar names |
| minor | `core-readme-1` | Plan | 3.1 The method of the `onAppear` check of `modalPresentation` is not described |
| minor | `core-readme-1` | Plan | 3.2 The approach names only one of the two updated ideas |
| minor | `core-readme-4` | Execution | 3.2 The doubtful doc comments of `modalPresentation` are not on the TODO list |

### Would the serious ones have reached the finished change?

Yes, both. The earlier commits of the branch show it, since each resolve amended the commit of the change:

- **3.1, the crash of a main actor dependency**: after the first review with its resolve and check, neither the README nor a doc comment named it. The second full review found it and its resolve added the limitation. The Handover stage does not change the README or the code, so nothing else would have found it. Both runs of `one-review` shipped the same problem (P12).
- **5.2, a factory that returns an existing instance**: the documentation still claimed that every dependency is built anew and holds no previous value. Only the third full review found the exception. The second one had not.

Both are limitations of the design that the user would not have been told about. Neither is a mistake in the code. By its finding, the first one is rare. The review marked the second one as doubtful, which the run rejected.
