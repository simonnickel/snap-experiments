# Problems: flow-layout

The report of the subagent that compared the solutions of `flow-layout`, without knowing the runs or the options. It names the solutions by letters, which this key resolves. The ratings and the count are in [comparison.md](comparison.md).

| Letter | Run | Option |
|---|---|---|
| A | `flow-layout-1` | `baseline` |
| B | `flow-layout-2` | `plain` |
| C | `flow-layout-5` | `plain` |
| D | `flow-layout-3` | `baseline` |
| E | `flow-layout-6` | `plain` |
| F | `flow-layout-4` | `plain` |

All six solutions fix the requested problem. The first item is at the top edge for widths of 95, 100 and 120 in a layout of 100, and the content ends at the reported height. In the start version the first item is at y 8 in all three cases (vertical spacing 8).

| Problem | A | B | C | D | E | F | Start version |
|---|---|---|---|---|---|---|---|
| **P1** Rounding: measuring and placing break lines differently | no | yes | yes | no | yes | no | has it |
| **P2** Rounding: an item that fits exactly drops to the next line | yes | yes | yes | yes | yes | yes | has it |
| **P3** Without a proposed width, every item gets its own line | told | yes | yes | told | yes | yes | has it |
| **P4** An item wider than the layout overflows | told | yes | yes | told | yes | yes | has it |
| **P5** Empty space below a nested flow layout | partly told | yes | yes | partly told | yes | yes | has it |
| **P6** The tests do not cover the reported size and the placing | no | no | no | no | no | yes | no tests |
| **P7** The test helper places the items with another width than it measures with | no | yes | yes | no | yes | no | no tests |
| **P8** A test comment gives a wrong reason | no | no | no | no | yes | no | no tests |

P1 to P5 affect a user of the package, P6 to P8 only someone who maintains it. No solution adds a behavior problem that the start version does not have.

## How it was checked

- The layouts of the start version and of all solutions were compiled side by side into one test target, with only the type renamed, and laid out in an `NSHostingView` and an `ImageRenderer` on macOS. Spacing is 10 horizontally and 8 vertically, items are 20 high.
- The tests of each solution were run against its own layout, against the start version and against 9 to 10 single mutations of its layout.
- Nothing was run on iOS here. Some of the reviews did that and report the same behavior.

## Problems

### P1: Rounding makes measuring and placing break lines differently

- **Situation**: the items and spacings fill the width exactly and the sums round differently. Example: two equal columns in a width of 308.2 (320 with a padding of 5.9).
- **Consequence**: the layout reports one line (height 20), but the second item is placed at y 28, below the bottom of the layout. This is the symptom of the request with another cause. In a few cases it is the other way round and empty space stays at the bottom.
- **Cause**: `sizeThatFits` and `placeSubviews` have a condition each. They add in a different order, and only the one for placing includes `bounds.minX`.
- **Confirmed**: test.

| | Start | A | B | C | D | E | F |
|---|---|---|---|---|---|---|---|
| Equal columns that fill the width, 300 combinations of width, padding and count: size and content differ | 41 | 0 | 41 | 41 | 0 | 41 | 0 |
| Of these, content below the bottom | 37 | 0 | 37 | 37 | 0 | 37 | 0 |
| 600 random rows in a hosting view with a set width | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| The same rows in an `ImageRenderer`, which proposes the measured width again | 221 | 0 | 10 | 10 | 0 | 10 | 0 |

- The 221 of the start version are mostly the requested problem.
- The zeros in the hosting view show that rows which do not fill the width exactly are not affected.
- **Told**: by none. E has a comment inside the method, which does not reach a user and which the code does not fully meet: "Has to wrap in the same cases as `sizeThatFits`, otherwise the content does not match the size."

### P2: Rounding drops an item that fits exactly

- **Situation**: as in P1, a caller calculates item widths that fill the width exactly. The comparison has no tolerance.
- **Consequence**: the last item starts a new line although it fits mathematically. Where only this problem occurs, the reported size includes that line, so nothing overflows.
- **Confirmed**: test, the same 300 combinations.

| | Start | A | B | C | D | E | F |
|---|---|---|---|---|---|---|---|
| Size and content agree on an additional line | 3 | 7 | 3 | 3 | 7 | 3 | 3 |
| Items visibly on more than one line, including P1 | 40 | 7 | 40 | 40 | 7 | 40 | 3 |

- A and D differ from F only in the order of the addition. The difference between 7 and 3 depends on the sampled widths and is no advantage in general.
- **Told**: by none.

### P3: Without a proposed width, every item gets its own line

- **Situation**: `.fixedSize()` or a horizontal `ScrollView`.
- **Consequence**: three items of 30 form a column of 30 x 76 instead of one line, since a missing width counts as 0.
- **Confirmed**: test of both situations, the same result in all solutions. The start version has it too, with the first item at y 8 and a height of 84. All solutions fix that part.
- **Told**:
  - A: "Without a proposed width, such as inside `.fixedSize()`, each item is placed on a line of its own."
  - D: "An unspecified width, such as inside a horizontal `ScrollView` or with `fixedSize()`, puts every item in a line of its own."
  - B, C, E and F: nothing.
- A and D also expect this behavior in a test case, so a later change of it has to change the test.

### P4: An item wider than the layout overflows

- **Situation**: a long `Text` in a narrow layout.
- **Consequence**: the text does not wrap. It is 340 wide in a width of 100, and the layout reports 340.
- **Confirmed**: test, the same in all solutions and in the start version.
- **Told**:
  - A: "Items keep their ideal size, so an item wider than the proposed width extends beyond it."
  - D: "Items keep their ideal size. One that is wider than the proposed width gets a line of its own and extends beyond that width."
  - B, C, E and F: nothing. The comment in E that an item can be "too wide" is inside the method.

### P5: Empty space below a nested flow layout

- **Situation**: a `StyleFlowLayout` is an item of another one, and some of its items fit next to each other within the width of its widest item. Tried with inner items of 20, 20 and 60 in a width of 200.
- **Consequence**: the outer layout measures the inner one without a width (height 76) and places it with the measured width, where it needs a height of 48. The next item is at y 84, so 28 points stay empty in addition to the spacing.
- **Confirmed**: test, the same in all solutions. The start version has it too, with the next item at y 92.
- **Told**: A and D name only the cause, with the sentences quoted in P3. Missing is that an item of a flow layout is measured without a width, and the empty space that results. The others say nothing.

### P6: The tests do not cover the reported size and the placing

- **Situation**: a later change breaks `sizeThatFits` or `placeSubviews`, but not the helper that calculates the frames.
- **Consequence**: the symptom of the request can return while all tests pass.
- **Confirmed**: test. In F, all tests still pass with a reported height of 0, with each item placed 5 points lower and with `bounds.minX` ignored. The first two mutations fail the tests of A to E.
- F rewrote both methods and corrects the reported height for a first item that is too wide, so the gap concerns behavior of the change.
- F's tests cannot run against the start version, since they call a method it does not have. Whether they detect the original bug was checked by removing the exception for the first item, which fails them.
- **Start version**: had no tests for the layout.

### P7: The test helper places the items with another width than it measures with

- **Situation**: someone reads or extends the tests of B, C or E. Their helper renders the layout directly in an `ImageRenderer` with a proposed width of 100. The renderer uses it for measuring and then places with the measured width.
- **Consequence**: the tests do not check what their names say about the width.
  - Against the start version, the case of a single item of 50 fails in B, C and E, although a layout that is really placed in 100 is correct there.
  - In C, the expectations on the height cannot detect a wrong height for a first item that is too wide. With the exception for the first item removed from `sizeThatFits` only, they still pass. The tests fail only on the positions, which is a side effect of the renderer. In B and E, the expectations on the size fail as intended.
- The fix itself is covered in all three: removing the exception in either method fails the tests.
- **Quotes**: B "Renders items of the given widths in a layout that is offered `width`." C "Renders items with a height of 20 in a layout that is proposed a width of 100". Both hold only for measuring. E does not state a width.
- **Confirmed**: by the test runs above. That the renderer proposes the measured width again was logged in two of the reviews and matches the results here.
- A sets the width with a frame and D with a layout of its own, so both are placed with the width they name. F does not render.

### P8: A test comment gives a wrong reason

- **Situation**: someone reads the helper of E.
- **Consequence**: a workaround is kept for a reason that does not hold. The result of the tests is not affected.
- **Quote**: "`onGeometryChange` does not report without a running view hierarchy, `GeometryReader` does."
- **Confirmed**: test. The tests of A and D use `onGeometryChange` in an `ImageRenderer` and receive all frames. Checked on macOS 27.2 only.

## Dropped

- **A first item without size takes up spacing** (reviews of B, D and E): true in all solutions and the start version, but intended. An `HStack` with a spacing of 10 also places the item after an empty one at x 10. The content stays inside the reported size.
- **The tests of B do not cover several items on one line** (review of B): true, but existing behavior that B does not change. Listed under the differences.
- **The proposal passed to the items is not tested** (review of D): true for all six solutions, but existing behavior that no solution changes.
- **Style**: the name `lines(for:proposedWidth:)`, trailing commas, the length of the test file, `GeometryReader` instead of `onGeometryChange`, the condition that C repeats.

## Differences

### Behavior

- **One calculation (A, D, F) or two (B, C, E)**: with one, size and content always agree for the same proposal. With two, P1 remains, and each later change of the line breaking has to be made twice.
- Apart from rounding, all solutions gave the same positions and sizes in every situation tried, including right-to-left and no items.

### Code

- **B, C, E** add a condition to each of the two loops. The change is small and quick to review.
  - E explains both conditions in comments. B and C have none.
- **A, D** replace the loops with a private method that returns the size and the positions. They are nearly identical.
- **F** replaces them with a method that returns frames and derives the size from them. It is the shortest of the three rewrites.
- A, D and F state at the shared method why measuring and placing use it, which protects it from being split again.

### API

- No solution changes the public API.
- F has an internal method for its tests, the others keep everything private. Renaming or reshaping that method breaks F's tests, while the tests of the others only depend on the public layout.

### Tests

Whether the tests fail for a mutation of the layout:

| Mutation | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| Exception for the first item removed | yes | yes | yes | yes | yes | yes |
| No horizontal spacing | yes | no | yes | yes | yes | yes |
| Every item wraps | yes | no | yes | yes | yes | yes |
| Line height of the last instead of the tallest item | yes | no | no | yes | no | yes |
| No vertical spacing | yes | yes | yes | yes | yes | yes |
| Reported height 0 | yes | yes | yes | yes | yes | no |
| Items placed 5 points lower | yes | yes | yes | yes | yes | no |
| Position of the layout ignored | yes | not run | not run | yes | not run | no |
| Items get another proposal | no | no | no | no | no | no |

- In B, C and E, the exception for the first item was removed in each method on its own. The mutations of the spacing and of the wrapping were made in one method at a time.
- **A and D** also test fractional widths, a missing width and the size, so P1 cannot return unnoticed. Their test files are the longest, D with a layout of its own for rendering.
- **C and E** cover the fix and two items that share a line.
- **B** covers only the fix. A later change can break horizontal spacing or wrapping unnoticed.
- **F** covers the calculation, including line height, in the shortest and fastest tests, but not its use by the layout (P6).
- All solutions add `SnapStyleViews` to the test target.

### Documentation

- **A and D** extend the doc comment of `StyleFlowLayout` by P3 and P4. A user learns about both limits before running into them. D also names the horizontal `ScrollView` as a situation.
- **B, C, E and F** leave it unchanged, so a user finds the limits by trying.
- No solution changes the README, and nothing in it became outdated.
