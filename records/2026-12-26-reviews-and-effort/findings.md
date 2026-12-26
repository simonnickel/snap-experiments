# Findings: Reviews and Effort

## Review 1

- **Found**: 30

### 1.1 A slow subagent is stopped after 10 minutes

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/scripts/experiment.py`
- **Problem**: Claude Code stops the background subagents of a headless session 10 minutes after its last turn. It stopped `core-readme-3` in its Execution stage, for 17.49 USD, while a subagent was still testing in a simulator. The result says `completed` and `is_error: false`, so only the missing handover shows it. The limit hits slower options more often, so it can remove the slow runs of one option and bias the comparison.
- **Suggestion**: Let the script set `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS`, such as to 60 minutes. The later runs had this value and none was stopped.
- **Resolution**: open

### 1.2 Two runs per option could not answer the question about the effort

- **Kind**: Experiment
- **Location**: `notes.md`, `### Does effort `high` lead to better results than `medium`?`
- **Problem**: The difference of 2.5 problems per run has a standard error of 1.9. About 5 runs per option and input would be needed for a clear difference of this size. The 3 that are missing would cost about 190 USD for `baseline` and `high-effort`. The rule was set without checking which difference 3 or 4 runs could show, which Phase 1 of the skill asks for.
- **Suggestion**: Decide whether the answer is worth this price. If so, run more rounds of `baseline` and `high-effort` with the same commits and add them to these runs.
- **Resolution**: open

### 1.3 The estimate of the usage limit was too high and cost a round

- **Kind**: Experiment
- **Location**: `notes.md`, `## Progress`
- **Problem**: Round 3 of `scoped-override` was not started, since the usage was expected to come close to 100% with the evaluation. In the end it was at 64%. From 62% to 64%, a blind review, a comparison and two ratings were done, which no earlier record states.
- **Suggestion**: Use these numbers for the next estimate: 20 to 25% for a call with three runs, one of them with effort `high`, and 1 to 2% for each step of the evaluation.
- **Doubt**: The shares also hold the evaluation that ran next to the calls, so they are rough.
- **Resolution**: open

### 1.4 One option cannot be started alone

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/scripts/experiment.py`
- **Problem**: The replacement of a single lost run needs a call with one option, but the script always starts all options of `options.json`. The file was replaced for a few seconds and then restored.
- **Suggestion**: Add an argument `--option <label>`.
- **Resolution**: open

### 1.5 The evaluation needed scripts of its own

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/scripts/`
- **Problem**: The evaluation started while later rounds were still running, to use the time. `evaluate.py --solutions` needs a new folder on each call, so solutions were prepared by a script of the session. `severity.py` does not know the findings of later reviews, and nothing rates the problems of the finished changes or counts them by the rules. All of this was written by hand in this experiment. The record of 2026-12-24 rejected a part of this until solutions have to be compared while other runs are going, which was the case here.
- **Suggestion**: Let `evaluate.py --solutions` add runs to an existing folder, and let `severity.py` read the later reviews with an argument. Decide on a script for the problems of the finished changes once another experiment needs it.
- **Resolution**: open

### 1.6 A single test of a blind reviewer was wrong

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/SKILL.md`, `## Phase 3: Compare`
- **Problem**: The reviewer of `core-readme-4` reported as its most severe problem that a claim about `onDismiss` is wrong, after 24 runs of its own test. Another test and four runs saw the opposite. Without the check it would have counted as a wrong statement of the README. It was only noticed because the claim came from a finding of a later review.
- **Suggestion**: Keep the step that confirms each problem, and test again when the finished change states a result of its own test.
- **Resolution**: open

### 1.7 The auto mode blocks harmless reads of the runs

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/scripts/experiment.py`
- **Problem**: Auto mode denied 17 commands in 9 runs that count or were lost. Most of them only read files, such as the template of a package README in the run's own worktree of `snap/`. Most denials name no rule. `core-readme-1` and `-6` were denied this template and are the two whose README does not say how to add the package. `core-readme-2` and `-3` were denied it as well, and `-2` has the section.
- **Suggestion**: Check why reading the worktree of `snap/` is denied, and allow it in the settings of a run.
- **Doubt**: Two runs are no proof that the denial caused the gap.
- **Resolution**: open

### 1.8 One failed check decides whether an option is worse

- **Kind**: Experiment
- **Location**: `notes.md`, `## Deciding results`
- **Problem**: By the rule, more failed checks make an option worse, without a margin. For `core-readme`, 8 against 7 failed checks kept the question open although no later finding was serious. The checks are also few and coarse: a README with six wrong statements fails the same check as one with one, and by the rules none of the six counts as a problem any more.
- **Suggestion**: Let a problem behind a failed check still count as a problem, and treat a difference of a single failed check as equal unless it is serious.
- **Doubt**: A stricter rule protects against taking over an option that is worse.
- **Resolution**: open

### 1.9 The later Execution reviews find limitations the documentation leaves out

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/pipeline/stages/2-plan.md` and `3-execution.md`
- **Problem**: Both serious findings of the later reviews are limitations that follow from the design and were not documented. `scoped-override-9` had five findings of this kind in three reviews, four of them stated in an earlier document of the item. `scoped-override-7`, `-8` and `-9` each suggest a change on their own. "Undocumented limit" is a review criterion of the Execution stage only, so nothing collects these limitations before.
- **Suggestion**: Let the Plan stage list the limitations that its design puts on users, including the accepted ones of the task, and let the Execution stage compare the documentation with this list before its first review. Then test one review again.
- **Resolution**: open

### 1.10 A second review does not reliably find what the first one missed

- **Kind**: Pipeline
- **Location**: `snap/agents/skills/snap-pipeline-stage/SKILL.md`
- **Problem**: The second Execution review of `scoped-override-1` found nothing, but the change has 8 serious and medium problems, among them the crash the second review of `scoped-override-7` found. 3 of the 10 later reviews in `baseline` found nothing. None of the 12 in `high-effort` did.
- **Suggestion**: Prefer a more specific search, such as the list of limitations above, over more reviews of the same kind.
- **Resolution**: open

### 1.11 The review of the handover finds nothing serious

- **Kind**: Pipeline
- **Location**: `snap/agents/skills/snap-pipeline-stage/SKILL.md`
- **Problem**: The first reviews of the 12 handovers found nothing serious, 2 medium and 10 minor problems. They took about 6% of the cost with their resolve and check. The record of 2026-12-25 had the same result.
- **Suggestion**: Test the pipeline without the review of the Handover stage, or limit it to the self-review.
- **Resolution**: open

### 1.12 Code samples are compiled but not run

- **Kind**: Pipeline
- **Location**: `snap/docs/documentation.md`, `## Adding and changing entries`
- **Problem**: In 6 runs the first Execution review found samples that compiled but failed: a test example that failed in 29 of 30 runs, one that resolved the wrong dependency, a way to keep a store that left an override behind and a `withWeak` sample that can crash in three runs. `core-readme-2` shipped such a crash. Four runs name it as a learning: `scoped-override-1`, `-2`, `core-readme-4` and `-7`. It is the clearest shared learning of this experiment.
- **Suggestion**: Ask to run a sample in the context a reader would use it in, not only to compile it, and add it to "Wrong effect" in `snap/docs/conventions/review.md`.
- **Resolution**: open

### 1.13 Tested statements are written more general than the test

- **Kind**: Pipeline
- **Location**: `snap/docs/documentation.md`, `## Adding and changing entries`
- **Problem**: `core-readme-4` stated that `onDismiss` is not called, but had only closed the sheet through the binding and not by a swipe. `core-readme-6` had five such statements, three of them from resolving an earlier finding.
- **Suggestion**: Ask to state the conditions a behavior was tried out in and to claim nothing beyond them.
- **Resolution**: open

### 1.14 No rule for behavior that cannot be confirmed

- **Kind**: Pipeline
- **Location**: `snap/docs/documentation.md`, `## Adding and changing entries`
- **Problem**: The rule asks to confirm behavior by trying it out, but not what to write when this fails. `core-readme-1` and `-5` name it as a learning. Three READMEs pass on the outdated claim about the macOS background as a report, and three present `PickerTapable` as working.
- **Suggestion**: Ask to attribute such a statement to its source, or to leave it out when it would only make a reader unsure.
- **Resolution**: open

### 1.15 The checks of a plan miss parts of its steps

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/pipeline/stages/2-plan.md`
- **Problem**: In `scoped-override-1` five of seven and in `scoped-override-9` seven of twelve findings of the Plan stage are about a part without a check, although the self-review uses the same criterion. Both suggest the same change.
- **Suggestion**: Ask to go through the approach part by part and to name the check that fails without each one.
- **Resolution**: open

### 1.16 A fix makes other statements of the same file outdated

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/resolving-findings.md`, `## Resolve`
- **Problem**: `core-readme-2` and `-7` had seven such cases. The rule names the "Across files" checks of `review.md`, but not those for the file itself, and does not ask to repeat a check whose result the fix changes. The check after the resolve found each case, so the gain is fewer steps and not a better result.
- **Suggestion**: Name the "Each file" checks as well and ask to repeat the affected checks of `## Verification`.
- **Resolution**: open

### 1.17 Decisions refer to a description that no document holds

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/pipeline/stages/1-task.md`
- **Problem**: The first review of the task found this in 3 of 6 runs of `core-readme` (`-1`, `-4` and `-7`). The task was made from the text of the request, and its decisions argue with "the description", which a later reader cannot find.
- **Suggestion**: Ask the Task stage to quote what the request asks for in `## Motivation` when no idea or item holds it, and add it to the self-review.
- **Doubt**: Each case was found and fixed in the first review.
- **Resolution**: open

### 1.18 New limitations do not link to their ideas

- **Kind**: Pipeline
- **Location**: `snap/docs/documentation.md`, `### Common files in `docs/``
- **Problem**: Reviews found this in `scoped-override-3`, `-7` and `core-readme-2`, each time as a missed convention. The findings doubt that such a link helps a user of the package.
- **Suggestion**: Decide whether the rule applies to a README, or only to documentation for the people who work on the package.
- **Resolution**: open

### 1.19 Smaller gaps in the instructions named by single runs

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/pipeline/` and `snap/docs/conventions/`
- **Problem**: Each comes from one run:
  - The task stated that no version is released, but a tag exists (`core-readme-2`). Only the Plan stage asks to verify assumptions.
  - No rule says where an idea for another repository goes (`core-readme-6`).
  - The Execution stage does not ask to remove each part once to see a test fail. `scoped-override-3` did, and 7 of 35 removals had passed.
  - No convention asks to release values after a lock (`scoped-override-3`), to limit how long a test waits (`scoped-override-2`), to serialize tests that share state (`scoped-override-7`) or to mark closures for view content with `@ViewBuilder` (`core-readme-1`).
  - Nothing describes how to try out the behavior of a view, such as a UI test for a tap (`core-readme-6`).
  - No rule asks a README to name the system alternative to a feature (`core-readme-2`).
- **Suggestion**: Decide on each when resolving the findings.
- **Doubt**: One run each is weak evidence.
- **Resolution**: open

### 1.20 Repeated failed tool calls

- **Kind**: Pipeline
- **Location**: `snap/agents/AGENTS-global.md`, `## Tools`
- **Problem**: The most frequent failures over all runs are a wrong scheme name for `xcodebuild` (21 calls in 9 runs), a pattern without a match in zsh (12 calls in 9 runs), although the instructions name it, and reads outside of the working directories (10 calls in 4 runs).
- **Suggestion**: Name how to find the scheme of a package in the instructions, such as with `xcodebuild -list`.
- **Doubt**: Each failure costs one call.
- **Resolution**: open

### 1.21 Two checks of `core-readme` fail for every run

- **Kind**: Input
- **Location**: `inputs/core-readme.md`, `## Checks`
- **Problem**: Every solution lists each symbol with its details, so "summarized by group" and "no API reference detail" fail for all six. Another check asks that every public type is covered, which pulls the other way. `core-readme-7` names the conflict as a learning, since `documentation.md` leaves open whether the summary names each utility.
- **Suggestion**: Decide how detailed the README of a package of utilities should be, state it in `snap/docs/documentation.md` and adapt the checks.
- **Resolution**: open

### 1.22 The check for surprising limitations has no line

- **Kind**: Input
- **Location**: `inputs/core-readme.md`, `## Checks`
- **Problem**: The check names two limitations as examples. Every run states these two, but each leaves out others. The comparison had to draw the line itself, and this line decided that `one-review` failed one check more.
- **Suggestion**: List the limitations to be stated, such as those behind P4 to P29 in [problems-core-readme.md](problems-core-readme.md) that the user of the package runs into. Count the ones that are missing instead of one pass or fail.
- **Resolution**: open

### 1.23 The three disputed utilities are now settled

- **Kind**: Input
- **Location**: `inputs/core-readme.md`
- **Problem**: Earlier runs contradicted each other about `PickerTapable`, `EmptyNoSpaceView` and `bottomBackground`. They were tested by running the code, see [Tested behavior](comparison.md#tested-behavior). Without this the claims could not have been judged.
- **Suggestion**: Add the results with their OS version and a link to [probe/](probe/) to the input, so the next experiment does not test them again.
- **Resolution**: open

### 1.24 "Not supported" is not a clear enough answer for the check about overlapping closures

- **Kind**: Input
- **Location**: `inputs/scoped-override.md`, `## Checks`
- **Problem**: `scoped-override-2` states that overlapping closures are not supported, but not that an override can stay. By the check it fails, by the reading of an earlier experiment it would pass.
- **Suggestion**: State in the check whether "not supported" is enough.
- **Resolution**: open

### 1.25 Five of six solutions repeat a crash of the container they had just avoided

- **Kind**: Solutions
- **Location**: `snap-dependencies`, `Sources/SnapDependencies/Dependencies+Container.swift`
- **Problem**: `override`, `overrideResettingAll` and `reset()` release instances while they hold the lock, so an instance that resolves a dependency in its `deinit` crashes. All six solutions avoid it at the end of a closure, five leave it in these calls and record an idea or a comment. Only `scoped-override-3` fixed it. It is the same in the start commit.
- **Suggestion**: Take over the idea "Release instances outside the lock" into `docs/todo/ideas.md` of `snap-dependencies`.
- **Resolution**: open

### 1.26 Whether the README of a package says how to add it differs

- **Kind**: Solutions
- **Location**: `snap/docs/documentation.md` and `snap/docs/suite/package-template.md`
- **Problem**: `core-readme-1` and `-6` leave out the installation, the others add it. `documentation.md` names the install as part of a README, the template lets the section be optional. The only tag of `snap-core`, `0.1.0`, lacks a large part of the package, so adding it by version gives an old state.
- **Suggestion**: Decide it for the suite in the template. Tag a new version or remove the old tag.
- **Resolution**: open

### 1.27 The effect of a lasting override in a closure is left open

- **Kind**: Solutions
- **Location**: `inputs/scoped-override.md`, `## Idea`
- **Problem**: In four solutions a lasting override set in the closure stays after it, in two it is undone. The idea says that the dependencies behave as if the override had never been set, which both readings fit.
- **Suggestion**: Decide which behavior is wanted when the change is made for real.
- **Resolution**: open

### 1.28 Ideas for `snap-core` that several runs found

- **Kind**: Side results
- **Location**: `snap-core`, `docs/todo/ideas.md`
- **Problem**: New ideas that are not on the list of the package at the start commit, with the number of the 6 runs that added them:
  - `uppercasedFirstLetter` crashes on an empty string (6).
  - Several closures lack `@ViewBuilder` and accept only a single view (5).
  - The TODO about the missing background on macOS is outdated (6, confirmed here).
  - `EmptyNoSpaceView` has no effect in a `DisclosureGroup` (4, confirmed here).
  - `PickerTapable` has no effect with `.menu` (2, confirmed here), and overrides the tint on macOS (3).
  - `onDismiss` is not called when the binding closes the sheet of `.automaticFixed` (4, confirmed here).
  - `\.enabled` can contradict `isEnabled` (3).
  - `hasOverflow` ignores content that is too wide (3).
  - `EdgeInsets` helpers exist in `snap-foundation` as well and are ambiguous (1, confirmed by a compile error).
  - `GeometryViewSizeKey` can deliver `.zero` (1), and `onGeometryChange` could replace it (2).
  - `AGENTS.md` says that the Feedback numbers are in source comments, which holds for two of four types (3).
- **Suggestion**: Add those that hold to the ideas of `snap-core`. The full text is in the branches of the runs.
- **Resolution**: open

### 1.29 `swift test` stops at every override

- **Kind**: Side results
- **Location**: `snap-foundation`, `ProcessInfo.isTest`
- **Problem**: All six runs of `scoped-override` found that `swift test` is not detected as a test, so every override traps, and five added an idea. Three suggest a note in `AGENTS.md` of `snap-dependencies` on how to run the tests, since each run has to find it out again.
- **Suggestion**: Add the idea to `snap-foundation` and the note to `AGENTS.md` of `snap-dependencies`.
- **Resolution**: open

### 1.30 Dependencies of an optional type always resolve to `nil`

- **Kind**: Side results
- **Location**: `snap-dependencies`, `docs/todo/ideas.md`
- **Problem**: A missing entry of the cache is treated as a cached `nil`. An override of such a dependency has no effect in any solution. `scoped-override-9` recorded it as an idea, and a probe confirmed it for all six.
- **Suggestion**: Add the idea to `snap-dependencies`.
- **Resolution**: open
