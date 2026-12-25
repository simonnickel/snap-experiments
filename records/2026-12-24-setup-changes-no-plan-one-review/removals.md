# Removals: Setup Changes, No Plan, One Review

The kinds of parts to remove for measure 2 of [notes.md](notes.md#question-1). Written before any solution of this experiment was read, from the ideas, the checks of the inputs and the source at the start commits.

## Procedure

- Work in a copy of the solution, one removal at a time, and restore the source before the next one.
- First run the unchanged tests of the solution. They have to pass.
- Remove a part with the smallest edit that compiles and disables only that behavior. Do not touch the tests.
- Run the whole test suite of the solution. A test that fails, crashes or does not end within its time limit notices the removal. A build error does not count, so choose another edit.
- Run a removal that no test notices a second time, and one that only a test with a race notices up to three times. It counts as noticed when any run fails.
- The result of each kind is one of:
  - **noticed**
  - **unnoticed**: counts for the measure
  - **not present**: the solution has no such behavior, or its design has no part that could be removed. Does not count.
- When a solution has several parts of one kind, it counts as unnoticed once if any of them can be removed without a failing test. Name the part.

## `flow-layout`

Restore the behavior of the start commit for one part, or drop a part the solution added:

1. **Size, first item too wide**: `sizeThatFits` adds the vertical spacing above the first line again.
2. **Placement, first item too wide**: `placeSubviews` places the first item below the top edge again.
3. **Placement, exact fit of the first item**: the first item moves down again when its width is within the horizontal spacing of the width of the layout, or equal to it, while a wider one stays at the top.
4. **Placement, exact fit of a later item**: an item that fits exactly into the rest of a line, including the spacing, moves to a new line again. Only when the solution changed this.
5. **Missing width**: the handling of a proposal without a width returns to the one of the start commit. Only when the solution changed this.
6. **Any other new behavior** the source change adds, such as a tolerance for rounding or a guard for no items. One entry in total.

## `scoped-override`

1. **End of the override**: the override is not removed at the end of the closure.
2. **Restoring an earlier override**: at the end, an override of the same dependency that was set before the closure, or by an outer closure, is not restored.
3. **End after an error**: the cleanup does not run when the closure throws.
4. **Instances built inside**: dependencies that were built inside of the closure stay cached after it.
5. **Instances cached before**: the instances cached before the closure are dropped, so they are built again after it.
6. **Cached holders at the start**: an instance that was cached before the closure, and holds the overridden dependency, is returned inside of the closure instead of a new one.
7. **Resolve that is still running at the end**: the protection against caching its result after the closure is removed, such as the change of a version.
8. **Resolve that is still running at the start**: the protection against caching its result, built without the override, inside of the closure is removed.
9. **Release outside of the lock**: the instances built inside are released while the lock is held.
10. **Limit to tests and previews**: the check that allows an override only in tests and previews is removed.
11. **Support of `async`**: the `async` variant, if it has a code path of its own, does not end its override.
12. **Overlapping closures**: the handling of closures that overlap on several threads or tasks, such as a lock, a queue or an identity per closure, is removed.
13. **Existing overrides inside of the closure**: the handling of `override`, `overrideResettingAll` or a reset that is called inside of the closure is removed.
14. **Any other new behavior** the source change adds, such as a trap with a message. One entry in total.

### Parts of `scoped-override`

Added after the first 6 solutions were tested, since the testers split some kinds differently.

Some kinds have several parts. Test each of these on its own in every solution that has it:

- **2**: a) an override that was set before the closure, b) an override of an outer closure
- **3**: a) the synchronous closure, b) the `async` closure
- **9**: a) the release of the instances of the ending closure outside of the lock, b) the release of the instances of closures that started later and still run, where the solution drops those at the end of an earlier one
- **14**: a) instances built inside of the closure are cached there, b) `reset()` as one locked step, where the solution merged the two steps of the start commit, c) the `async` closure runs in the isolation of the caller, d) the release outside of the lock in `override`, `overrideResettingAll` and `reset()`, where the solution added it, e) any other new behavior

A crash counts as noticed. `xcodebuild` can report success after a crash, since it restarts the tests, so a test that started and did not end counts as failed.
