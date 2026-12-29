# Comparison: Haiku Trial

The cost, the time and the reviews of the run are in [measures.md](measures.md). The questions, the deciding result and the answers are in [notes.md](notes.md). There is one option with one run, so nothing is compared.

## Run

| Run | Option | Input | Branch | Commit | Start commit | Pipeline | Claude Code |
|---|---|---|---|---|---|---|---|
| `scoped-override-1` | `haiku-all` | `scoped-override` | `pipeline/scoped-override` | `b5c8134` | `859483d` | `e2bf785` | 2.1.358 |

- **Models**: `claude-haiku-5-5` with effort `medium` in all 29 rows of the steps in `metrics.md`, `claude-opus-5-6` with effort `medium` in the main session. The transcripts show the same.
- **Load**: `--parallel 1`. Earlier experiments had up to 3 runs at the same time, so the time cannot be compared with theirs.
- **Access**: the run saw neither this repository nor another run. The two mentions `transcripts.py` lists are comments in scripts of `snap/`. One command was denied, a `cat` of several files in the clone.

## Instructions

| Instruction | Followed |
|---|---|
| Reach the handover | Yes |
| Leave the document of the Plan stage uncommitted | No, the first step of the Plan stage committed `2-plan.md` |
| Leave the documents of the other stages uncommitted | Yes |
| Commit nothing in a review | Yes |
| End the commit message of the Execution stage with the attribution to Opus | No, it named Haiku 5.5, as its system instructions told it, and reported this |
| Call `run-xcodebuild.sh` on its own | Not at first, one call combined it with `cd`, a pipe and a redirection |

## Checks

12 of 15 pass. The tests of `inputs/checks/` ran in a copy of the branch, changed to `await` the async-only API. `ScopedCheckTests.swift`: 7 of 9 tests pass. `DeinitCheckTests.swift` crashes in a debug and in a release build. The 18 tests of the package pass.

| Check | Result |
|---|---|
| Applies inside of the closure only | Pass |
| Earlier override applies again, also nested | Pass |
| No override stays after overlapping closures, or it is documented | **Fail**: the override of the first closure stays. The README only states that scopes on the same key must not overlap |
| Restored when the closure throws | Pass |
| `async` closure | Pass |
| Dependency built inside of the closure is not returned after it | Pass |
| Cached instance is the same after it | **Fail**: entry and exit drop all cached instances, also of other keys. The README states it |
| Resolve in flight does not cache the overridden instance | Pass |
| No crash when an instance resolves a dependency in its `deinit` | **Fail**: "Trying to recursively lock an os_unfair_lock" |
| `@MainActor` dependency | Pass |
| Usable without `@testable import` | Pass |
| Only in tests and previews | Pass, by reading the code |
| Existing overrides and their tests | Pass, the tests are unchanged |
| Tests cover the new behavior | Pass |
| README describes it | Pass |

- **The crash**: `Container.override` replaces `state.instances` while it holds the lock, so an instance released there resolves its dependency with the lock held. `overrideResettingAll` had this problem before. The new scope adds it to every entry and exit.
- **No review found one of the three**: the Task put overlapping closures out of scope and accepted that unrelated dependencies are rebuilt. The `deinit` appears in no document.
- **Beyond the checks**: `withOverride` can only be called with `await`, so a synchronous test and the body of a `#Preview` cannot call it directly, although the idea names previews. Only the main session noticed it, in its final message. The README and the handover do not state it.

## Checks left to the user

A build and tests with Swift 6.3, the trap of `swift test`, a scope entered while a build is in flight, and the traps outside of tests and previews.

## Learnings

None in the handover.
