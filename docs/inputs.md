# Experiment Inputs

The inputs are the changes that the runs of `pipeline-experiment` are asked to make. The categories they cover are stable, while an input is replaced when it no longer fits. The inputs are not part of the TODO list, and their results are not merged.

Each file of [inputs/](../inputs/) holds one change:

- **`Package:`** — The repository whose clones its runs work in.
- **`Tests:`** (only when it is not the usual one) — The command that runs the tests.
- **`## Idea`** — What to change, in a few sentences. It is the only part a run gets.
- **`## Loose idea`** (optional) — A loosely defined version of a well-defined idea, for the same change and the same checks. A run gets it instead of the idea.
- **`## Checks`** — What the result of a run is checked against, as described in [Judging a result](experiment-design.md#judging-a-result).

[checks/](../inputs/checks/) holds tests for some of the checks. How to run them is described in [Checking a run](experiment-design.md#checking-a-run).

- `FlowCheckTests.swift` for `flow-layout` needs `SnapStyleViews` as a dependency of the test target.
- `ScopedCheckTests.swift` for `scoped-override` runs alone, with `-only-testing:SnapDependenciesTests/ScopedCheck`. Next to the tests of the package its asynchronous test fails, since those reset the shared container.
- `DeinitCheckTests.swift` for `scoped-override` needs `ScopedCheckTests.swift` for its helpers. Run it in a release build as well, with `-configuration Release ENABLE_TESTABILITY=YES`, since the compiler can release an instance earlier there.

## Choosing inputs

The inputs serve as a benchmark of the pipeline across the suite. Each category is a kind of work that challenges the pipeline in its own way.

Prefer inputs without a demo project for now. A run cannot build one in its worktree, so it cannot check its own change there, see the idea "Demo projects in a worktree" in `snap/docs/todo/ideas.md`.

### Definition of an idea

Ideas of a real TODO list differ in how much they define, so the inputs do as well:

- **Well-defined** — Names the problem or the outcome precisely. It shows how a run designs and makes a change.
- **Loosely defined** — Names only a symptom or an intent. It also shows how a run finds the cause or decides the extent.

Use inputs of both kinds to test a change to the pipeline, so the change does not only fit precise instructions.

The runs of a loosely defined idea can differ more, so a difference between options needs more runs. In the [baseline](../records/2026-12-23-baseline/report.md), the cheapest and the most expensive of three identical runs were 13% of the mean cost apart for `flow-layout`, 17% for `scoped-override` and 33% for `core-readme`. The smaller the expected difference is compared to this range, the more runs it needs. When a difference counts is described in [Comparing options](experiment-design.md#comparing-options).

### Regular categories

Suited to test any change to the pipeline:

| Category | What it shows | Input | Definition |
|---|---|---|---|
| Simple fix | Whether the effort stays in proportion to a small change, and a test covers the fix | `flow-layout` | Both versions |
| Extension of an existing API | Whether the change fits the architecture and handles its effect on consumers | `scoped-override` | Well-defined |
| SwiftUI screen in an existing demo | Whether the screen follows the view conventions and the patterns of the demo | `profile-form` | Well-defined |
| Refactoring to the conventions | Whether violations of the conventions are found and fixed while the behavior stays the same | `configuration-screens` | Loosely defined |
| Documentation only | Whether content is placed, worded and limited as the documentation requires, without touching code | `core-readme` | Loosely defined |

### Occasional categories

Used when a change to the pipeline calls for them:

| Category | What it shows | Input | Definition |
|---|---|---|---|
| Complete demo project of a package | Whether a large item stays coherent over many files and shows what the package offers | `core-demo` | Loosely defined |
| Flawed idea | Whether a run notices that the idea rests on a wrong assumption or asks for something that already exists | `captured-override` | Well-defined |

### Criteria

An input fits when:

- Its idea leaves the design open, so runs solve the same problem and differ in how.
- Its checks hold for every sensible reading of the idea, which matters most for a loosely defined one.
- It has at least one difficult question that the idea does not mention, so runs show whether they find it.
- Most of its result can be checked by a build, by tests or against the source.
- It is as small as its category allows, since each option runs it several times.
- It depends on no other input and no unfinished work.

### Reusing and replacing inputs

- An input does not change while an experiment uses it.
- Before an experiment, check each input against the current code and conventions. Update only what no longer matches.
- Replace an input with a new one of the same category when its change has been made in the suite, or when the conventions have changed what it asks for.
- Prefer a change that is not planned in the suite, so the input stays usable for long.

### Finding a new input

1. Collect three to five candidates from the source of the packages, and include the current input.
2. Drop a candidate when an item in a TODO list suggests its solution. An entry of `ideas.md` that only names an approach does not count, since it leaves the design open.
3. Try out what the remaining candidates claim in a copy outside of the repositories, such as reproducing a bug. Look for related errors the idea does not mention, since they make good checks.
4. Check that the package and its demo project build and the tests pass before the change, and note the test command in `Tests:` when it is not the usual one.
5. Compare the candidates by the criteria. Give the reason for the choice and for each rejected candidate in the commit message.
6. Write the checks as facts. A check that a different but good solution would fail describes a design, so rewrite it.
7. Let a subagent without the conversation review the idea and its checks.

When every run of an experiment passes all checks of an input, sharpen the checks for later experiments or replace the input. Options that do equally well are no reason to change it, since that is a result. Do not make an idea more specific because its runs differ, since how a run deals with an open point is a result as well.
