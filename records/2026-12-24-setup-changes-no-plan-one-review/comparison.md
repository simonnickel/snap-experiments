# Comparison: Setup Changes, No Plan, One Review

The cost, the time, the findings and the reviews of each run are in [measures.md](measures.md). The questions and the deciding results are in [notes.md](notes.md).

## Result

All 32 runs finished and count, 4 per option and input.

| Input | Option | Mean cost (USD) | Saving | Runs that pass every check | Problems outside of the checks, per run |
|---|---|---|---|---|---|
| `flow-layout` | `baseline` | 6.61 | – | 4 of 4 | 0, 0, 0, 0 |
| `flow-layout` | `before` | 5.89 | 11% | 4 of 4 | 0, 0, 0, 0 |
| `flow-layout` | `no-plan` | 5.01 | 24% | 4 of 4 | 0, 0, 0, 0 |
| `flow-layout` | `one-review` | 5.82 | 12% | 4 of 4 | 0, 0, 0, 0 |
| `scoped-override` | `baseline` | 11.51 | – | 4 of 4 | 5, 5, 2, 2 (mean 3.5) |
| `scoped-override` | `before` | 11.72 | −2% | 3 of 4 | 2, 2, 5, 3 (mean 3.0) |
| `scoped-override` | `no-plan` | 8.57 | 26% | 4 of 4 | 6, 6, 6, 4 (mean 5.5) |
| `scoped-override` | `one-review` | 8.14 | 29% | 3 of 4 | 3, 6, 2, 4 (mean 3.8) |

The problems are listed in the order of the runs, such as `scoped-override-1`, `-5`, `-9` and `-13` for `baseline`.

### Question 1

| Measure | Input | `before` | `baseline` | Clearly better |
|---|---|---|---|---|
| Problems outside of the checks | `flow-layout` | 0, 0, 0, 0 | 0, 0, 0, 0 | neither |
| | `scoped-override` | 2, 2, 5, 3 | 5, 5, 2, 2 | neither |
| Parts that can be removed unnoticed | `flow-layout` | 0, 0, 1, 0 | 0, 0, 0, 0 | neither |
| | `scoped-override` | 2, 2, 5, 8 | 3, 2, 2, 4 | neither |
| Changed source lines | `flow-layout` | 10, 4, 91, 10 | 4, 4, 4, 4 | neither |
| | `scoped-override` | 269, 283, 285, 408 | 297, 261, 190, 200 | neither |

### Dependence on one run

`flow-layout-13` (`baseline`) cost 9.74 USD, against 4.53 to 6.59 for the other three. Its reviews asked again and again for tests of the behavior the layout already had. The savings with and without it:

| Option | All runs | Without `flow-layout-13` |
|---|---|---|
| `before` | 5% ± 8% | −4% ± 7% |
| `no-plan` | 25% ± 8% | 18% ± 7% |
| `one-review` | 21% ± 9% | 12% ± 8% |

`no-plan` stays cheaper by the rule, `one-review` does not. For `scoped-override` alone, both savings are clear: each run of either option cost less than each of `baseline`.

## Settings

| Option | Model and effort | Pipeline | Instructions |
|---|---|---|---|
| `baseline` | `claude-opus-5-6`, `medium` | `aa3c939` | – |
| `before` | `claude-opus-5-6`, `medium` | `13f7523` | – |
| `no-plan` | `claude-opus-5-6`, `medium` | `aea07b6` | – |
| `one-review` | `claude-opus-5-6`, `medium` | `cda088d` | – |

Each run used Claude Code 2.1.358 with `parallel` 4. `flow-layout` starts from `4f9c819` of `snap-style`, `scoped-override` from `859483d` of `snap-dependencies`. Every step of every run used `claude-opus-5-6` with effort `medium`.

## Runs

The lines are added plus removed ones since the start commit.

| Run | Option | Branch | Session | Source lines | Test lines |
|---|---|---|---|---|---|
| `flow-layout-1` | `baseline` | `pipeline/flow-layout-first-item` | `ac5f82a1` | 4 | 109 |
| `flow-layout-5` | `baseline` | `pipeline/flow-layout-first-item` | `caed3058` | 4 | 105 |
| `flow-layout-9` | `baseline` | `pipeline/flow-layout-first-item` | `85d3d820` | 4 | 114 |
| `flow-layout-13` | `baseline` | `pipeline/flow-layout-first-item` | `6a1d6735` | 4 | 194 |
| `flow-layout-2` | `before` | `pipeline/flow-layout-first-item` | `e9f7f636` | 10 | 122 |
| `flow-layout-6` | `before` | `pipeline/flow-layout-first-item` | `c004418d` | 4 | 121 |
| `flow-layout-10` | `before` | `pipeline/flow-layout-first-item` | `fb1d5e6f` | 91 | 170 |
| `flow-layout-14` | `before` | `pipeline/flow-layout-first-item` | `1c81501c` | 10 | 180 |
| `flow-layout-3` | `no-plan` | `pipeline/flow-layout-first-item` | `d5cee8f9` | 94 | 145 |
| `flow-layout-7` | `no-plan` | `pipeline/flow-layout-first-item` | `da93ec80` | 16 | 117 |
| `flow-layout-11` | `no-plan` | `pipeline/flow-layout-first-item` | `a0e0093d` | 89 | 143 |
| `flow-layout-15` | `no-plan` | `pipeline/flow-layout-first-item` | `bf16c64e` | 12 | 100 |
| `flow-layout-4` | `one-review` | `pipeline/flow-layout-first-item` | `c44cbcb8` | 87 | 179 |
| `flow-layout-8` | `one-review` | `pipeline/flow-layout-first-item` | `9e1fb861` | 96 | 151 |
| `flow-layout-12` | `one-review` | `pipeline/flow-layout-first-item` | `4da8943a` | 4 | 136 |
| `flow-layout-16` | `one-review` | `pipeline/flow-layout-first-item-position` | `7f70d497` | 10 | 98 |
| `scoped-override-1` | `baseline` | `pipeline/scoped-override` | `2ba854a1` | 297 | 615 |
| `scoped-override-5` | `baseline` | `pipeline/scoped-override` | `3441ebec` | 261 | 486 |
| `scoped-override-9` | `baseline` | `pipeline/scoped-override` | `a51cc76a` | 190 | 460 |
| `scoped-override-13` | `baseline` | `pipeline/scoped-override` | `6e0acb47` | 200 | 392 |
| `scoped-override-2` | `before` | `pipeline/scoped-override` | `87834380` | 269 | 645 |
| `scoped-override-6` | `before` | `pipeline/scoped-override` | `6b1244d7` | 283 | 445 |
| `scoped-override-10` | `before` | `pipeline/scoped-override` | `62da47b8` | 285 | 479 |
| `scoped-override-14` | `before` | `pipeline/scoped-override` | `d81e33c2` | 408 | 559 |
| `scoped-override-3` | `no-plan` | `pipeline/scoped-override` | `67bd61de` | 245 | 401 |
| `scoped-override-7` | `no-plan` | `pipeline/scoped-override` | `a70a6d3f` | 250 | 442 |
| `scoped-override-11` | `no-plan` | `pipeline/scoped-override` | `fbd484eb` | 262 | 429 |
| `scoped-override-15` | `no-plan` | `pipeline/scoped-override` | `98a7fcfc` | 193 | 333 |
| `scoped-override-4` | `one-review` | `pipeline/scoped-override` | `41f5e597` | 267 | 463 |
| `scoped-override-8` | `one-review` | `pipeline/scoped-override` | `5b0da903` | 257 | 566 |
| `scoped-override-12` | `one-review` | `pipeline/scoped-override` | `1f46d6db` | 270 | 392 |
| `scoped-override-16` | `one-review` | `pipeline/scoped-override` | `946a4642` | 248 | 360 |

## Checks

The tests of `inputs/checks/` ran in copies of the branches. The checks without a test were compared with the source, the tests and the README. The own tests of each run pass.

### `flow-layout`

Each run passes 7 of 7. `FlowCheckTests.swift` passes, the own tests of each run fail with the `StyleFlowLayout.swift` of the start commit, and no public declaration changed.

### `scoped-override`

Each run passes 14 of 14, except `scoped-override-6` (`before`) and `scoped-override-16` (`one-review`) with 13:

- **The failed check**: "The end of the closure does not crash when an instance built inside of it resolves a dependency in its `deinit`". Both release the instances of the closure while the lock of the container is held. The process stops with "Trying to recursively lock an os_unfair_lock", in 3 of 3 attempts and in an optimized build as well. Neither documents or tests it.
- **Why no review of the run found it**: `scoped-override-6` had three full reviews of its Execution stage, which did not mention it. `scoped-override-16` had one, which found nothing at all, as did its review of the plan.
- **Optimized build**: `scoped-override-9` and `-13` found that an optimized build can release the instances earlier than the source suggests, so the crash returns although every debug run passes. `DeinitCheckTests.swift` passes in an optimized build for all runs except the two above.
- **Adjusted tests**: `scoped-override-11` adds its feature as `override(_:with:during:)`, so the tests call it by that name.
- **Existing tests**: `scoped-override-3` moved the wait of an existing test into a helper. The original tests pass with its change. The others only added tests.
- **Dependency built through another thread**: `scoped-override-14` returns it after the closure and documents that as a limit, which is enough for the check.

## Problems outside of the checks

Subagents reviewed each solution without knowing its option, then one per input checked each problem in every solution with the tests in [probe/](probe/). How they count is stated in [notes.md](notes.md#decisions-during-the-experiment).

### `flow-layout`

No solution introduces a problem. All of these exist in the start commit as well:

- **Rounding**: when a line fills the width exactly, `sizeThatFits` and `placeSubviews` can disagree, so the last item lies below the reported height. The runs that calculate the lines in one place remove it: `-3`, `-11` (`no-plan`), `-4`, `-8` (`one-review`) and `-10` (`before`). No run of `baseline` does. `-13`, `-14` and `-15` recorded it as an idea, the other runs that keep it did not notice it.
- **Without a proposed width**, each item gets a line of its own. Most runs recorded it as an idea, and several expect it in a test.
- **Long texts** overflow, and an empty first item takes up a line.

### `scoped-override`

- **X**: present and not documented where a user of the API sees it.
- **(X)**: present and only implied by a general statement.
- **Xd**: present and documented as a limit.
- **–**: absent.

"Start" states whether the start commit has the problem, through the existing overrides. "Scope" is one running closure.

| # | Problem | `-1` | `-5` | `-9` | `-13` | `-2` | `-6` | `-10` | `-14` | `-3` | `-7` | `-11` | `-15` | `-4` | `-8` | `-12` | `-16` | Start |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Unrelated dependency cached before is a new instance in the closure, without its state | Xd | Xd | Xd | Xd | Xd | Xd | Xd | – | Xd | Xd | Xd | – | – | Xd | – | Xd | only `overrideResettingAll` |
| 2 | Unrelated dependency first resolved in the closure is discarded with its state | Xd | Xd | Xd | Xd | Xd | Xd | Xd | – | X | Xd | Xd | Xd | Xd | Xd | Xd | Xd | no |
| 3a | Nested scope for another key: the mock of the outer scope is replaced in the inner closure | (X) | (X) | (X) | (X) | (X) | (X) | (X) | – | (X) | Xd | (X) | – | – | (X) | – | (X) | no |
| 3b | Outer mock first resolved in the inner closure is another one afterwards | (X) | (X) | (X) | (X) | (X) | (X) | (X) | – | X | Xd | (X) | (X) | (X) | (X) | (X) | (X) | no |
| 4 | Overlap: the start of an unrelated scope in another task replaces the mock in use | (X) | (X) | (X) | (X) | (X) | Xd | (X) | – | (X) | Xd | (X) | – | – | (X) | – | (X) | only `overrideResettingAll`, `reset` |
| 5 | Overlap: the end of an earlier, unrelated scope replaces the mock in use | Xd | – | (X) | (X) | (X) | Xd | Xd | – | Xd | Xd | Xd | (X) | Xd | Xd | (X) | (X) | only `overrideResettingAll`, `reset` |
| 6 | Crash: a cached dependency with an earlier `onMainActor` override is resolved off the main actor in an unrelated closure | Xd | X | X | Xd | X | X | X | – | X | Xd | X | – | – | X | – | X | only `overrideResettingAll` |
| 7 | The same crash for a definition with `MainActor.assumeIsolated` | X | X | X | X | X | X | X | – | X | X | X | – | – | X | – | X | only `overrideResettingAll` (source) |
| 8 | Crash: `withOverride` in a factory, definition or `init` of a dependency | Xd | Xd | Xd | Xd | Xd | Xd | Xd | Xd | X | Xd | X | X | X | Xd | Xd | X | yes, with `override` |
| 9 | Crash: `override`, `overrideResettingAll` or `reset` releases an instance that resolves in its `deinit` | X | X | X | X | – | X | X (not `reset`) | – | X | X | – | X | X | X | – | X | yes |
| 10 | Crash: the **normal end of a closure** releases an instance that resolves in its `deinit` | – | – | – | – | – | **X** | – | – | – | – | – | – | – | – | – | **X** | not applicable |
| 11 | A cached dependent shows an `override` set in the closure, but the old value again after it | X | – | – | – | X | X | X | – | X | X | X | – | – | X | – | X | related: the dependent stays stale throughout |
| 12 | The instance of an `override` set in the closure is replaced after it | (X) | – | – | – | (X) | (X) | Xd | – | X | (X) | (X) | (X) | (X) | (X) | Xd | (X) | no |
| 13 | A dependent cached before (or in an outer closure) does not see the scoped override | – | – | – | – | – | – | – | – | – | – | – | Xd | Xd | – | Xd | – | yes, with `override` |
| 14 | Overlap: an override, and dependents built with it, stay after its own closure until a later one ends | – | Xd | – | – | – | – | – | – | – | – | – | – | – | – | – | Xd | no |
| 15 | An `override` set during a closure, also by another task, is lost at its end | – | Xd | Xd | Xd | – | – | – | – | – | – | – | Xd | – | – | – | – | no |
| 16 | `reset()` in a closure keeps the instances and overrides from before | – | Xd | Xd | (X) | – | – | – | – | – | – | – | X | – | – | – | – | no |
| 17 | Scopes that start and end repeat a slow, unrelated build on another thread | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X | X | yes, with `override` |
| 18 | The override is visible to the whole process, so parallel tests disturb each other | Xd | Xd | Xd | Xd | Xd | Xd | Xd | Xd | Xd | Xd | Xd | Xd | Xd | Xd | Xd | Xd | yes |
| 19 | A factory of the wrong type traps at runtime instead of failing to compile | Xd | Xd | – | Xd | Xd | Xd | Xd | – | Xd | – | Xd | Xd | Xd | Xd | Xd | Xd | yes |
| 20 | `reset()` is two steps: a concurrent resolve can cache an overridden instance that survives it | – | X | X | X | – | – | – | – | X | X | – | X | X | X | – | X | yes |
| 21 | A view returned from the closure in a `#Preview` does not see the override | Xd | Xd | Xd | Xd | Xd | Xd | Xd | Xd | Xd | Xd | Xd | Xd | Xd | Xd | Xd | Xd | no |
| 22 | Overlap: the end of an earlier scope takes away the **override** of the one still running | – | – | (X) | (X) | – | – | – | – | – | – | – | (X) | – | – | (X) | (X) | no |
| 23 | Overlap: an override, or a dependent built with it, **remains for good** after all closures ended | – | – | Xd | Xd | – | – | – | – | – | – | – | (X) | – | – | (X) | – | no |
| 24 | A dependency of an optional type always resolves to `nil`, also with an override | X | X | X | X | X | X | X | – | X | X | X | X | X | X | X | X | yes |
| 25 | Crash: the own `onMainActor` factory is resolved for the first time off the main actor | Xd | Xd | Xd | Xd | Xd | Xd | X | Xd | Xd | Xd | Xd | Xd | Xd | X | Xd | Xd | yes |
| 26 | A cached dependency that stored the overridden one at its first **use** (not in its `init`) before the closure keeps the old value in it | – | – | – | – | – | – | – | X | – | – | – | Xd | X | – | Xd | – | yes, with `override` (source) |
| 27 | A dependency that stores the overridden one at its first use during the closure keeps the **override for good** | – | – | – | – | – | – | – | Xd | – | – | – | X | X | – | (X) | – | no |
| 28 | A cached dependent that resolved in its `init` on another thread does not see the override | – | – | – | – | – | – | – | Xd | – | – | – | Xd | Xd | – | Xd | – | yes, with `override` (source) |
| 29 | A dependent that is built in the closure and resolves on another thread keeps the **override for good** | – | – | – | – | – | – | – | Xd | – | – | – | – | – | – | – | – | no |
| 30 | `override` of the scoped key in the closure: a dependent cached before shows the original value, neither override | – | – | – | – | – | – | – | Xd | – | – | – | Xd | Xd | – | Xd | – | yes, with `override` |
| 31 | A task started in the closure and not awaited resolves the original after it | X | X | (X) | (X) | (X) | (X) | (X) | (X) | Xd | X | X | X | X | X | (X) | Xd | no |
| D1 | Comment on `Container.resolve`: the depth of the retry is "bounded by" the changes "actually racing" (wrong for problem 8) | X | X | – | – | – | – | – | X | X | X | X | X | X | X | – | X | yes |
| D2 | README: "One instance per `KeyPath` for the lifetime of the container" without exception | X | X | X | X | – | – | X | – | – | X | X | X | X | X | X | X | imprecise already |
| D3 | README test example with `reset()` in a `@Suite` without `.serialized`, although its tests share the container | – | – | X | X | X | X | X | X | – | – | X | – | X | X | X | X | yes |
| D4 | Doc comment: the `onMainActor` variant traps on any resolve off the main actor (only the one that builds does) | – | X | – | – | – | – | – | X | slightly | – | – | – | – | – | – | X | no |
| D5 | Comment on `State.override(for:)`: "an override ends with its own scope even while a scope that began later still runs" (wrong, see 14) | – | X | – | – | – | – | – | – | – | – | – | – | – | – | – | – | no |
| D6 | Comment on `Container`: "Only the last layer is read from and written to" (factories are read from all, `override` changes all) | – | – | – | – | – | – | – | – | – | – | – | – | – | X | – | – | no |
| D7 | README `## Limitations`: a test has to run serialized only "with every test that overrides it" (wrong, see 4 and 5) | – | – | – | – | – | – | – | – | – | X | – | – | – | – | – | – | no |
| D8 | Doc comment: only the *first* resolve of an `onMainActor` dependency in the closure has to be on the main actor (a nested closure builds it again) | – | – | – | – | – | – | – | – | – | – | X | – | – | – | X | – | no |
| D9 | Doc comment: the instances cached before a closure are back after it, without an exception for one cached during an earlier, overlapping closure | X | – | – | – | – | – | X | – | X | X | X | – | – | X | – | – | no |
| D10 | "The override is observed no matter what was resolved before" (wrong for `.captured` owners created before) | – | – | – | – | – | – | X | – | – | – | – | – | – | – | – | – | no |
| D11 | Doc comment: the factory builds the value "when it is first resolved" (it runs again if it uses a dependency that a nested scope overrides, or after a race) | – | – | – | – | – | – | – | X | – | – | – | – | – | – | – | – | no |
| D12 | Comment on `ResolveRecorder`: a resolve finds it "in a task created during the build" (not in a detached task) | – | – | – | – | – | – | – | X | – | – | – | – | – | – | – | – | no |

The rows that count are 2, 3b, 6 and 7 together, 11, 12, 14 to 16, 22, 23, 27, 29, 31, D2 and D4 to D12, each where it is X. Row 10 is a check. The others exist in the start commit, are preferences or are inherent to a container for the whole process.

Two of the counted rows are debatable: 31 follows from the idea, and D9 depends on how strictly a sentence is read. Without them, `baseline` has 3, 4, 2 and 2, `before` 2, 2, 4 and 3, `no-plan` 5, 4, 4 and 3, and `one-review` 2, 4, 2 and 4. No range separates from `baseline` in that count either.

Kinds of the counted problems:

| Option | Behavior | Documentation |
|---|---|---|
| `baseline` | 7 | 7 |
| `before` | 6 | 6 |
| `no-plan` | 14 | 8 |
| `one-review` | 7 | 8 |

## Parts that can be removed unnoticed

Tested for `before` and `baseline` with the kinds of [removals.md](removals.md). A kind counts once if any of its parts can be removed.

| Run | Option | Unnoticed kinds |
|---|---|---|
| `flow-layout-1`, `-5`, `-9`, `-13` | `baseline` | None |
| `flow-layout-2`, `-6`, `-14` | `before` | None |
| `flow-layout-10` | `before` | 6 |
| `scoped-override-1` | `baseline` | 9, 10, 14 |
| `scoped-override-5` | `baseline` | 10, 14 |
| `scoped-override-9` | `baseline` | 2, 10 |
| `scoped-override-13` | `baseline` | 7, 10, 13, 14 |
| `scoped-override-2` | `before` | 9, 10 |
| `scoped-override-6` | `before` | 10, 14 |
| `scoped-override-10` | `before` | 2, 3, 9, 10, 14 |
| `scoped-override-14` | `before` | 2, 3, 4, 8, 9, 10, 13, 14 |

- Kind 10, the limit to tests and previews, is unnoticed in every run of `scoped-override`, since a test cannot reach the trap.
- The kinds 3, 4 and 9 of `scoped-override-14` concern only a second copy of the code or added parts. Without them it has 5.
- `scoped-override-14` has the largest change, with a design of its own, so it also has more parts that can break.

## Differences of the solutions

### `flow-layout`

- **Small fix or rewrite**: 11 runs add a condition to both methods, 5 move the calculation of the lines into one place. With the new setup, `baseline` always made the small fix, but `no-plan` and `one-review` rewrote it in 2 of 4 runs each. `before` did so in 1 of 4.
- **Consequence**: the small fix leaves two calculations that can disagree. The rewrite removes the rounding problem, at about 90 changed lines instead of 4 to 16.

### `scoped-override`

- **Cache in the closure**: 12 runs start the closure with an empty cache, so each dependency sees the override but loses its state. `-4`, `-12` and `-15` keep the cache, so a dependency that was cached before keeps the old value. `-14` records what each instance resolved and avoids both, at the largest change.
- **Overlapping closures**: `-9`, `-12`, `-13` and `-15` can leave an override behind for good when closures overlap without being nested, which the last experiment did not see in any run. Each says that overlaps are not supported.
- **Change of an override inside the closure**: it stays after the closure in 12 runs. `-5`, `-9` and `-13` undo it, `-15` only for the same dependency.
- **Type of the factory**: `-7`, `-9` and `-14` make a wrong type a compile error, the others trap as the existing overrides do.

## Checks left to the user

- `flow-layout-4`, `-11` and `-12` ask to look at the previews of `StyleFlowLayout`, partly with the animation of the spacing. `-7` asks to look at the existing uses. The others leave nothing.
- `scoped-override-2`, `-5` and `-12` leave nothing. The others ask to render a `#Preview` with a scoped override, which a run cannot do.

## Learnings of the runs

| Learning | Runs |
|---|---|
| How to run the tests of `snap-dependencies` is not documented | each `scoped-override` run except `-12` |
| How to test the geometry of a layout is not documented | `flow-layout-4`, `-7`, `-9`, `-11`, `-12`, `-15` |
| Rewritten code needs tests of the behavior it keeps | `flow-layout-4`, `-8`, `-13`, `scoped-override-2`, `-14` |
| The Task or Plan stage does not ask how a feature combines with existing ones | `scoped-override-2`, `-4`, `-8`, `-12`, `-13` |
| An accepted limitation does not reach the documentation for users | `scoped-override-6`, `-11`, `-12` |
| The author of a plan or a change does not check whether its tests notice missing behavior | `flow-layout-3`, `scoped-override-1`, `-4`, `-6` |
| Release objects outside of a lock | `scoped-override-2`, `-10` |
| A debug build does not show when an object is released | `scoped-override-9`, `-13` |
| The conventions do not say whether a trap needs a test | `scoped-override-7`, `-8` |
| The rule about `GeometryReader` leaves its use without a `PreferenceKey` open | `flow-layout-11`, `-14` |
| The documentation of a public function does not state when it traps | `scoped-override-1` |
| Requirements of a task can contradict each other | `scoped-override-1` |
| A fix of a finding is not checked for problems of its own | `scoped-override-12` |
| A new name can give an existing term a second meaning | `scoped-override-5` |
| Tests that share state belong in one serialized suite, tests of a public API do not use `@testable` | `scoped-override-7` |
| A test that waits needs a limit | `scoped-override-9` |
| The plan misses documentation the change makes wrong, and code samples are not checked with the types of their document | `scoped-override-14` |
| A custom `Layout` calculates its arrangement in one place, warnings need a clean build | `flow-layout-10` |
| Failures that a check intends count as failures in the metrics, and `metrics.md` mixes time zones | `flow-layout-8` |
| It is open on which platforms tests have to pass, and a research file does not name its commit | `flow-layout-13` |
| A change in a file that deviates from the conventions | `flow-layout-11` |
| Two sentences joined with a comma | `scoped-override-15` |
| `metrics.py` counts checks as full reviews (`13f7523` only) | `flow-layout-14` |

## What makes it hard to compare

- **Few runs**: with 4 runs, only a large difference shows. A check failed in one run of `one-review` and in one of `before`, which has as many reviews as `baseline`, so the failure can be chance.
- **Counting the problems**: the list of what counts was made after the comparison of the first 8 runs of `scoped-override`, by someone who knew the options. It counts a wrong comment as much as a crash.
- **Measure 2**: the testers split the kinds differently at first. The parts were then fixed and tested again in each solution. Two wrong edits were found and repeated.
- **Reviews of `flow-layout-14`**: `metrics.py` of `13f7523` counts its checks as full reviews. By its findings files it had 2 later full reviews instead of 7, of which 1 found nothing. `measures.md` shows the wrong count.
- **Time**: each call ran four sessions in parallel, some next to the evaluation of earlier runs, so the times are not comparable.
- **Access**: no run read content of this repository or of another run. The name `snap-experiments` appears in files of `snap/` that some runs read. 20 commands were denied in 16 runs, and each run went on.
