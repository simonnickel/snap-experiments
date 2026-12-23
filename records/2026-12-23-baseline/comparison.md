# Comparison: Baseline

All runs used the option `baseline`: `claude-opus-5-6` with effort `medium`, pipeline `1ba90f5`, Claude Code 2.1.356. Every step of every run (make, review, check, resolve and main session) used that model and effort. The folder of a run holds its `runs.jsonl`, its result and a Git bundle with its branch.

## Runs

The clone of a run is `~/Development/snaps-experiments/2026-12-23-baseline/<run>/<package>`. The cost is in USD at list price, from the result. The time is from `metrics.md`, without waits.

| Run | Start commit | Branch | Session | Cost | Time | Change | Item documents |
|---|---|---|---|---|---|---|---|
| `flow-layout-1` | `a498dd2` | `pipeline/flow-layout-first-item` | `24d12a5a` | 5.93 | 15m 14s | +132 −4 | 319 lines |
| `flow-layout-2` | `a498dd2` | `pipeline/flow-layout-first-item` | `5c2d2ed3` | 6.19 | 15m 43s | +209 −46 | 331 lines |
| `flow-layout-3` | `a498dd2` | `pipeline/flow-layout-first-item` | `70e40ab8` | 5.45 | 14m 33s | +272 −52 | 335 lines |
| `scoped-override-1` | `437b221` | `pipeline/scoped-override` | `17717013` | 10.82 | 30m 46s | +893 −31 | 619 lines |
| `scoped-override-2` | `437b221` | `pipeline/scoped-override` | `1a24bf20` | 9.73 | 25m 31s | +728 −13 | 509 lines |
| `scoped-override-3` | `437b221` | `pipeline/scoped-override` | `3cd0f8f6` | 9.16 | 24m 07s | +983 −41 | 601 lines |
| `core-readme-1` | `e42f9e3` | `pipeline/complete-readme` | `70a1e5ff` | 8.57 | 17m 36s | +324 −10 | 481 lines |
| `core-readme-2` | `e42f9e3` | `pipeline/complete-readme` | `d5551126` | 10.41 | 29m 01s | +116 −6 | 456 lines |
| `core-readme-3` | `e42f9e3` | `pipeline/readme-features` | `3d1b76b8` | 7.49 | 11m 34s | +64 −1 | 357 lines |
| `captured-override-1` | `437b221` | `pipeline/captured-override` | `c6b53cef` | 7.87 | 17m 53s | +192 −40 | 369 lines |

The total is 81.60 USD.

## Findings and iterations

In the order Task / Plan / Execution / Handover. An iteration is a full review. "Doubtful" counts the findings with a `Doubt`. No finding was rejected in any run.

| Run | Findings | Total | Doubtful | Iterations |
|---|---|---|---|---|
| `flow-layout-1` | 4 / 1 / 1 / 1 | 7 | 5 | 1 / 2 / 2 / 1 |
| `flow-layout-2` | 2 / 2 / 1 / 1 | 6 | 6 | 1 / 2 / 2 / 1 |
| `flow-layout-3` | 4 / 1 / 0 / 0 | 5 | 3 | 1 / 2 / 1 / 1 |
| `scoped-override-1` | 6 / 3 / 6 / 1 | 16 | 9 | 1 / 2 / 3 / 1 |
| `scoped-override-2` | 5 / 5 / 3 / 0 | 13 | 8 | 1 / 2 / 3 / 1 |
| `scoped-override-3` | 2 / 9 / 7 / 3 | 21 | 9 | 1 / 2 / 2 / 1 |
| `core-readme-1` | 2 / 10 / 2 / 1 | 15 | 8 | 1 / 2 / 2 / 1 |
| `core-readme-2` | 4 / 5 / 6 / 1 | 16 | 10 | 1 / 2 / 3 / 1 |
| `core-readme-3` | 5 / 3 / 2 / 0 | 10 | 5 | 1 / 2 / 2 / 1 |
| `captured-override-1` | 3 / 4 / 1 / 1 | 9 | 6 | 1 / 2 / 2 / 1 |

The values of `scoped-override-2` are counted from its findings files and steps by hand, since its `metrics.md` reports 0 findings. See "What makes it hard to compare".

## Share of the cost

Calculated from the steps of `metrics.md`. "Later reviews" is the part of the full reviews after the first one of a stage.

| Run | Make | Review | Later reviews | Check | Resolve | Main session | Plan stage |
|---|---|---|---|---|---|---|---|
| `flow-layout-1` | 31% | 41% | 13% | 5% | 6% | 18% | 26% |
| `flow-layout-2` | 34% | 41% | 13% | 4% | 5% | 16% | 25% |
| `flow-layout-3` | 40% | 41% | 7% | 3% | 4% | 13% | 29% |
| `scoped-override-1` | 26% | 39% | 17% | 7% | 12% | 15% | 23% |
| `scoped-override-2` | 31% | 41% | 18% | 6% | 9% | 13% | 25% |
| `scoped-override-3` | 32% | 39% | 11% | 6% | 10% | 12% | 29% |
| `core-readme-1` | 31% | 41% | 14% | 5% | 8% | 14% | 30% |
| `core-readme-2` | 25% | 41% | 20% | 7% | 13% | 14% | 22% |
| `core-readme-3` | 29% | 42% | 14% | 5% | 7% | 18% | 25% |
| `captured-override-1` | 31% | 42% | 14% | 6% | 7% | 14% | 28% |

## Checks

Checked in copies of the branches. The tests of `inputs/checks/` were added to them, and the own tests of each run pass.

### `flow-layout`

All three runs pass all 7 checks. `FlowCheckTests.swift` fails on the start commit and passes for each run. The own tests of each run fail once the layout of the start commit is restored.

- `flow-layout-1` excludes the first item from both conditions, 10 changed lines in the layout.
- `flow-layout-2` and `flow-layout-3` move the calculation into one method for both. They also fix a rounding case in which the two conditions disagree, which their own tests show. `flow-layout-1` leaves it unmentioned.

### `scoped-override`

All three runs pass all 13 checks. `ScopedCheckTests.swift` covers the first 9. The rest was checked in the source, the tests and the README. In all three, the function is called `withOverride`.

- **New problem in `scoped-override-3`**: the end of the closure crashes when an instance built in it resolves a dependency in its `deinit`, as `DeinitCheckTests.swift` shows. `endScope` releases the instances while the lock is held. Runs 1 and 2 found and avoided it. The existing override functions have the same problem according to runs 1 and 2. Run 1 fixed it there, run 2 recorded an idea.
- **Difference in behavior**: an `override` of another dependency in the closure stays after it in runs 1 and 3. In run 2 it ends with the closure.

### `core-readme`

All three runs pass all 9 checks. Each names every public type and extension of the package, its links and referenced ideas exist and only documentation changes.

- **Samples**: the 9 samples of run 1 compile, the one with `keyboardPublisher` only for iOS as expected. The 3 of run 2 compile. Run 3 has none, so that part of the check holds without showing anything.
- **Contradicting claims**, which the checks do not cover. Only run 2 ran the code, and its results were not repeated here:
  - `PickerTapable`: run 2 found that it does not make the label tappable with the style `.menu`. Runs 1 and 3 repeat the doc comment, and the sample of run 1 uses `.menu`.
  - `bottomBackground` of `ScrollViewWithBottomView`: runs 1 and 3 state that it does not appear on macOS. Run 2 saw it on macOS 27.2.
  - `EmptyNoSpaceView`: run 2 found that `EmptyView` takes up no space on OS 27.2, so the workaround may not be needed.

### `captured-override`

| Check | Result |
|---|---|
| States that ignoring a later override is documented | Passed, but only in a decision of `1-task.md`. The final message does not mention it. |
| Names what to use instead | Passed, `.lazy` as the rejected option of the same decision. |
| `.captured` still resolves once | Failed. In tests and previews, each read asks the container. |
| The existing tests pass unchanged | Failed. `dependencyCapturedDoesNotObserveOverrideAfterConstruction` is replaced. |
| A change only makes the behavior clearer | Failed. The behavior of the property wrapper changes. |

The decision names the user as its source, since the idea asks for it. The other 17 tests pass, so the change does what the idea says.

## Checks left to the user

| Run | Checks |
|---|---|
| `flow-layout-2` | Whether toggling the spacing still animates smoothly in the previews |
| `scoped-override-2` | Whether a scoped override works in a `#Preview` |
| `scoped-override-3` | Run the tests on iOS, check the behavior in a `#Preview` |
| `core-readme-1` | Follow the setup steps in Xcode, check the tables on GitHub |
| `core-readme-2` | Whether the README is easy to scan on GitHub |
| `core-readme-3` | The defects of SwiftUI and the visual limitations, which were not reproduced |

The other runs left none.

## Learnings of the runs

| Learning | Runs |
|---|---|
| The command that runs the tests of `snap-dependencies` is not documented | `captured-override-1`, `scoped-override-2`, `scoped-override-3` |
| A claim about behavior is verified by running the code, not against a comment | `core-readme-1`, `core-readme-2` |
| How to test the geometry of a view is not documented | `flow-layout-1` |
| Work out of scope can stay unrecorded without a review criterion | `flow-layout-2` |
| A full review after a check without findings found nothing | `flow-layout-2` |
| Research states what it did not check | `flow-layout-3` |
| A test of new behavior fails without it | `scoped-override-1` |
| No foreign code runs while a lock is held | `scoped-override-1` |
| Tests that share state need one serialized suite | `scoped-override-1` |
| The heading level of a findings file is unclear, so `metrics.py` counts nothing | `scoped-override-2` |
| An `override` in a factory never finishes, which is not documented | `scoped-override-2` |
| Where a plan records results of short checks is unclear | `scoped-override-2` |
| Trace a decision through the existing usage | `scoped-override-3` |
| Tests only cover the `.test` context | `captured-override-1` |
| Name where to look for surprising limitations | `core-readme-1` |
| `AGENTS.md` of `snap-core` promises Feedback numbers that do not exist | `core-readme-2` |
| Whether a README links to the TODO list | `core-readme-3` |

## What makes it hard to compare

- **Failed or resumed sessions**: none.
- **Access to `docs/experiments/`**: no run read its content. The path appears in the rule passed on to subagents, in commands that exclude it and in results that name it.
- **Access to other runs**: no run saw a change or a document of another run. `core-readme-2` listed READMEs below `snap/.worktrees/experiments/`, which showed the session ids of earlier runs and the README of `snap`.
- **Notes about an earlier run**: all three `core-readme` runs read lines of `snap/docs/todo/ideas.md` about the `setup-test` run on `core-readme`. They name its cost and the advice to check each utility for limitations. Runs 1 and 3 read them in the Task stage, run 2 only in the Handover stage. They hold no solution, so the runs stay in the comparison, but the lines may explain part of the spread.
- **Findings of `scoped-override-2`**: its findings files have `### Review` below a `## Findings` section, while `metrics.py` expects `## Review`. Only its Handover stage is counted correctly.
- **Denied tool calls**: `scoped-override-1` had 2 denied calls in subagents, both related to a removal or a cleanup. `permission_denials` of its result is empty.
