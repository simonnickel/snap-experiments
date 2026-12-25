# Comparison: Self-Review

The cost, the time and the reviews of each run are in [measures.md](measures.md). The question and the deciding results are in [notes.md](notes.md).

## Result

All 4 runs finished and count. The other two options are from [the last experiment](../2026-12-24-setup-changes-no-plan-one-review/comparison.md), with the same input.

| Option | Mean cost (USD) | Runs that pass every check | Problems outside of the checks, per run |
|---|---|---|---|
| `baseline` | 11.51 | 4 of 4 | 5, 5, 2, 2 (mean 3.5) |
| `one-review` | 8.14 | 3 of 4 | 3, 6, 2, 4 (mean 3.8) |
| `self-review` | 10.50 | 4 of 4 | 4, 5, 5, 3 (mean 4.3) |

- **Cost**: `self-review` is 1.02 USD cheaper than `baseline`, with a standard error of 0.33, and 2.36 USD more expensive than `one-review`, with a standard error of 0.65.
- **Self-reviews**: the second `make` steps took 7 to 10% of a run.

## Settings

`claude-opus-5-6` with effort `medium` in every step, pipeline `44224a4`, Claude Code 2.1.358. `scoped-override-1` ran alone, the others at the same time. Every run starts from `859483d` of `snap-dependencies`.

## Runs

| Run | Branch | Commit | First reviews | of them by an added criterion |
|---|---|---|---|---|
| `scoped-override-1` | `pipeline/scoped-override` | `9aa8159` | 16 | 3 |
| `scoped-override-2` | `pipeline/scoped-override` | `be35130` | 15 | 7 |
| `scoped-override-3` | `pipeline/scoped-override` | `3786b28` | 13 | 4 |
| `scoped-override-4` | `pipeline/scoped-override` | `e8d3ae5` | 14 | 5 |

Without the added criteria, 9.75 on average. The added ones are uncovered situation, unverified part, failing situation, untested part, undocumented limit and inaccurate summary.

## Checks

Every run passes every check of [scoped-override](../../inputs/scoped-override.md).

- `ScopedCheckTests.swift` and `DeinitCheckTests.swift` pass, the second one also in an optimized build.
- The end of a closure does not crash in a release build either, for a single, a nested, an overlapping and an asynchronous closure. Only `-3` keeps the instances alive with `withExtendedLifetime`. The others rely on what the compiler does with the returned value.
- The existing tests are unchanged and pass.
- The remaining checks were read in the source: usable without `@testable import`, only allowed in tests and previews, covered by tests and described in the README.

## Problems outside of the checks

Four subagents reviewed one solution each without knowing the option. The tests and the numbers of the problems are those of [the last experiment](../2026-12-24-setup-changes-no-plan-one-review/comparison.md#scoped-override). The problems were counted by the session that knew the option.

| # | `-1` | `-2` | `-3` | `-4` |
|---|---|---|---|---|
| 6 and 7: crash of a main actor dependency in an unrelated closure | X | X | X | – |
| 11: cached dependent shows the old value again after the closure | X | X | X | – |
| 27: instance cached before keeps the override for good | – | – | – | X |
| 31: a task that outlives the closure (debatable) | Xd | Xd | X | Xd |
| D2: README on one instance per key path | – | X | X | X |
| D4: doc comment on when `onMainActor` traps | X | – | – | – |
| D8: doc comment on the first resolve on the main actor | – | – | – | X |
| D9: doc comment on the instances from before (debatable) | X | X | X | – |
| New: "every resolution returns the same instance", wrong when an earlier, overlapping closure ends | – | X | – | – |
| **Counted** | 4 | 5 | 5 | 3 |

Without the two debatable rows, 3, 4, 3 and 3. That range overlaps with the 2 to 4 of `baseline` as well.

## Differences

- `-1`, `-2` and `-3` build every dependency again in the closure. `-4` only hides the instances of the overridden one, so it has no crash in an unrelated closure, but a cached dependent does not see the override, which it documents.
- The factory of `-2` and `-4` returns the type of the dependency, so a wrong type does not compile. In `-1` and `-3` it traps.
- `-4` also fixes dependencies of an optional type.
- `-1`, `-2` and `-4` reset instances and overrides in one step.

## What makes it hard to compare

- `scoped-override-1` ran alone, so its time does not compare.
- One command of `scoped-override-1` was denied by a safety check, without an effect on its result.
