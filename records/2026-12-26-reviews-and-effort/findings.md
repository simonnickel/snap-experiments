# Findings: Reviews and Effort

## Review 1

- **Found**: 30

### 1.1 A slow subagent is stopped after 10 minutes

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/scripts/experiment.py`
- **Problem**: Claude Code stops the background subagents of a headless session 10 minutes after its last turn. It stopped `core-readme-3` in its Execution stage, for 17.49 USD, while a subagent was still testing in a simulator. The result says `completed` and `is_error: false`, so only the missing handover shows it. The limit hits slower options more often, so it can remove the slow runs of one option and bias the comparison.
- **Suggestion**: Let the script set `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS`, such as to 60 minutes. The later runs had this value and none was stopped, although `core-readme-6` waited longer than 10 minutes three times, up to 16.
- **Resolution**: Fixed as suggested, with 60 minutes.

### 1.2 Two runs per option could not answer the question about the effort

- **Kind**: Experiment
- **Location**: `notes.md`, `### Does effort `high` lead to better results than `medium`?`
- **Problem**: The difference of 2.5 problems per run has a standard error of 1.9. About 5 runs per option and input would be needed for a clear difference of this size. The 3 that are missing would cost about 190 USD for `baseline` and `high-effort`. The rule was set without checking which difference 3 or 4 runs could show, which Phase 1 of the skill asks for.
- **Suggestion**: Decide whether the answer is worth this price. If so, run more rounds of `baseline` and `high-effort` with the same commits and add them to these runs.
- **Resolution**: Rejected, since a confirmed result would leave open whether `high` is worth 62% more. The estimate was too optimistic as well: in a simulation with the spread of these runs, 5 runs per option and input show a difference of this size in 55% of the cases and 9 runs, for about 450 USD more, in 78%. `questions.md` names the corrected number.

### 1.3 The estimate of the usage limit was too high and cost a round

- **Kind**: Experiment
- **Location**: `notes.md`, `## Progress`
- **Problem**: Round 3 of `scoped-override` was not started, since the usage was expected to come close to 100% with the evaluation. In the end it was at 64%. From 62% to 64%, a blind review, a comparison and two ratings were done, which no earlier record states.
- **Suggestion**: Use these numbers for the next estimate: 20 to 25% for a call with three runs, one of them with effort `high`, and 1 to 2% for each step of the evaluation.
- **Doubt**: The shares also hold the evaluation that ran next to the calls, so they are rough.
- **Resolution**: Fixed. `pipeline-experiment` records what Phases 3 and 4 use and the estimate behind a round that is left out. The numbers stay in this record.

### 1.4 One option cannot be started alone

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/scripts/experiment.py`
- **Problem**: The replacement of a single lost run needs a call with one option, but the script always starts all options of `options.json`. The file was replaced for a few seconds and then restored.
- **Suggestion**: Add an argument `--option <label>`.
- **Resolution**: Fixed as suggested.

### 1.5 The evaluation needed scripts of its own

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/scripts/`
- **Problem**: The evaluation started while later rounds were still running, to use the time. `evaluate.py --solutions` needs a new folder on each call, so solutions were prepared by a script of the session. `severity.py` does not know the findings of later reviews, and nothing rates the problems of the finished changes or counts them by the rules. All of this was written by hand in this experiment. The record of 2026-12-24 rejected a part of this until solutions have to be compared while other runs are going, which was the case here.
- **Suggestion**: Let `evaluate.py --solutions` add runs to an existing folder, and let `severity.py` read the later reviews with an argument. Decide on a script for the problems of the finished changes once another experiment needs it.
- **Resolution**: Fixed in part. `evaluate.py --solutions` adds runs to an existing folder and keeps its solutions. Reading later reviews in `severity.py` was left out, since the skill rates only the first reviews. A script for the problems of the finished changes waits until another experiment needs it.

### 1.6 A single test of a blind reviewer was wrong

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/SKILL.md`, `## Phase 3: Compare`
- **Problem**: The reviewer of `core-readme-4` reported as its most severe problem that a claim about `onDismiss` is wrong, after 24 runs of its own test. Another test and four runs saw the opposite. Without the check it would have counted as a wrong statement of the README. It was only noticed because the claim came from a finding of a later review.
- **Suggestion**: Keep the step that confirms each problem, and test again when the finished change states a result of its own test.
- **Resolution**: Fixed in the step that confirms each problem: the session does it itself, so a test of a reviewer is not enough.

### 1.7 The auto mode blocks harmless reads of the runs

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/scripts/experiment.py`
- **Problem**: Auto mode denied 17 commands in 9 runs that count or were lost. Most of them only read files, such as the template of a package README in the run's own worktree of `snap/`. Most denials name no rule. `core-readme-1` and `-6` were denied this template and are the two whose README does not say how to add the package. `core-readme-2` and `-3` were denied it as well, and `-2` has the section. Finding 2.10 of the [second experiment of 2026-12-24](../2026-12-24-setup-changes-no-plan-one-review/findings.md) accepted such denials until one stops a run. None did here.
- **Suggestion**: Check why reading the worktree of `snap/` is denied, and allow it in the settings of a run.
- **Doubt**: Two runs are no proof that the denial caused the gap.
- **Resolution**: Rejected. The decision of 2.10 of 2026-12-24 stays, since no denial stopped a run and more access is the greater risk.

### 1.8 One failed check decides whether an option is worse

- **Kind**: Experiment
- **Location**: `notes.md`, `## Deciding results`
- **Problem**: By the rule, more failed checks make an option worse, without a margin. For `core-readme`, 8 against 7 failed checks kept the question open although no later finding was serious. The checks are also few and coarse: a README with six wrong statements fails the same check as one with one, and by the rules none of the six counts as a problem any more.
- **Suggestion**: Let a problem behind a failed check still count as a problem, and treat a difference of a single failed check as equal unless it is serious.
- **Doubt**: A stricter rule protects against taking over an option that is worse.
- **Resolution**: Fixed in part. A problem behind a failed check counts as a problem. The six are limitations that `core-readme-2` leaves out, not wrong statements. A margin of one failed check was rejected, since `experiment-design.md` already calls such a result uncertain and a margin would make it easier to take over an option that is worse.

### 1.9 The later Execution reviews find limitations the documentation leaves out

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/pipeline/stages/2-plan.md` and `3-execution.md`
- **Problem**: Both serious findings of the later reviews are limitations that follow from the design and were not documented. `scoped-override-9` had five findings of this kind in three reviews, four of them stated in an earlier document of the item. `scoped-override-7`, `-8` and `-9` each suggest a change on their own. "Undocumented limit" is a review criterion of the Execution stage only, so nothing collects these limitations before. The criterion was added for finding 1.14 of the [second experiment of 2026-12-24](../2026-12-24-setup-changes-no-plan-one-review/findings.md), so it finds these problems but does not prevent them.
- **Suggestion**: Let the Plan stage list the limitations that its design puts on users, including the accepted ones of the task, and let the Execution stage compare the documentation with this list before its first review. Then test one review again.
- **Resolution**: Fixed differently. The Execution stage states the known limits in the documentation. A list of limits in the plan was left out, since the user does not want the plan to become more formal.

### 1.10 A second review does not reliably find what the first one missed

- **Kind**: Pipeline
- **Location**: `snap/agents/skills/snap-pipeline-stage/SKILL.md`
- **Problem**: The second Execution review of `scoped-override-1` found nothing, but the change has 8 serious and medium problems, among them the crash the second review of `scoped-override-7` found. 3 of the 10 later reviews in `baseline` found nothing. None of the 12 in `high-effort` did.
- **Suggestion**: Prefer a more specific search, such as the list of limitations above, over more reviews of the same kind.
- **Resolution**: Rejected. The current limits of the reviews stay, since the later ones still find limits that no earlier document names.

### 1.11 The review of the handover finds nothing serious

- **Kind**: Pipeline
- **Location**: `snap/agents/skills/snap-pipeline-stage/SKILL.md`
- **Problem**: The first reviews of the 12 handovers found nothing serious, 2 medium and 10 minor problems. They took about 6% of the cost with their resolve and check. The record of 2026-12-25 had the same result. Finding 1.10 there kept the review until the findings of real items show only minor problems for this stage. These runs are no real items.
- **Suggestion**: Test the pipeline without the review of the Handover stage, or limit it to the self-review.
- **Resolution**: Rejected. The decision of 1.10 of 2026-12-25 stays, since both medium findings are wrong summaries, which mislead the user when they decide about the change. Of the real items, only `agent-setup` has a findings file for this stage so far, without a finding.

### 1.12 Code samples are compiled but not run

- **Kind**: Pipeline
- **Location**: `snap/docs/documentation.md`, `## Adding and changing entries`
- **Problem**: In 6 runs the first Execution review found samples that compiled but failed: a test example that failed in 29 of 30 runs, one that resolved the wrong dependency, a way to keep a store that left an override behind and a `withWeak` sample that can crash in three runs. `core-readme-2` shipped such a crash. Four runs name it as a learning: `scoped-override-1`, `-2`, `core-readme-4` and `-7`. It is the clearest shared learning of this experiment. Finding 2.7 of the [second experiment of 2026-12-24](../2026-12-24-setup-changes-no-plan-one-review/findings.md) left out compiling the samples as a single case. Here, compiling was not enough.
- **Suggestion**: Ask to run a sample in the context a reader would use it in, not only to compile it, and add it to "Wrong effect" in `snap/docs/conventions/review.md`.
- **Resolution**: Fixed by extending "Wrong effect" in `review.md`, which the author and the reviewer use. A rule in `documentation.md` was left out, since it would repeat it.

### 1.13 Tested statements are written more general than the test

- **Kind**: Pipeline
- **Location**: `snap/docs/documentation.md`, `## Adding and changing entries`
- **Problem**: `core-readme-4` stated that `onDismiss` is not called, but had only closed the sheet through the binding and not by a swipe. `core-readme-6` had five such statements, three of them from resolving an earlier finding.
- **Suggestion**: Ask to state the conditions a behavior was tried out in and to claim nothing beyond them.
- **Resolution**: Fixed by extending the rule about confirming behavior in `documentation.md`: only what was confirmed is stated. The conditions of a test are not asked for, since they would make the text longer and go out of date.

### 1.14 No rule for behavior that cannot be confirmed

- **Kind**: Pipeline
- **Location**: `snap/docs/documentation.md`, `## Adding and changing entries`
- **Problem**: The rule asks to confirm behavior by trying it out, but not what to write when this fails. `core-readme-1` and `-5` name it as a learning. Three READMEs pass on the outdated claim about the macOS background as a report, and three present `PickerTapable` as working.
- **Suggestion**: Ask to attribute such a statement to its source, or to leave it out when it would only make a reader unsure.
- **Resolution**: Fixed in the same rule: a claim that cannot be confirmed is marked as such or left out. Naming its source is not enough, since three runs passed on a wrong claim that way.

### 1.15 The checks of a plan miss parts of its steps

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/pipeline/stages/2-plan.md`
- **Problem**: In `scoped-override-1` five of seven and in `scoped-override-9` seven of twelve findings of the Plan stage are about a part without a check, although the self-review uses the same criterion. Both suggest the same change.
- **Suggestion**: Ask to go through the approach part by part and to name the check that fails without each one.
- **Resolution**: Fixed the other way around. The criterion "Unverified part" was relaxed instead of asking for a check of each part, since not everything can be judged by a check. Of the 23 rated findings about missing checks in the first reviews of the Plan stage, 2 were serious.

### 1.16 A fix makes other statements of the same file outdated

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/resolving-findings.md`, `## Resolve`
- **Problem**: `core-readme-2` and `-7` had seven such cases. The rule names the "Across files" checks of `review.md`, but not those for the file itself, and does not ask to repeat a check whose result the fix changes. The check after the resolve found each case, so the gain is fewer steps and not a better result.
- **Suggestion**: Name the "Each file" checks as well and ask to repeat the affected checks of `## Verification`.
- **Resolution**: Fixed by naming all content checks of `review.md` in the rule about fitting in a fix. Repeating the checks of `## Verification` was left out, since the check after the resolve found each case.

### 1.17 Decisions refer to a description that no document holds

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/pipeline/stages/1-task.md`
- **Problem**: The first review of the task found this in 3 of 6 runs of `core-readme` (`-1`, `-4` and `-7`). The task was made from the text of the request, and its decisions argue with "the description", which a later reader cannot find.
- **Suggestion**: Ask the Task stage to quote what the request asks for in `## Motivation` when no idea or item holds it, and add it to the self-review.
- **Doubt**: Each case was found and fixed in the first review.
- **Resolution**: Rejected. The first review found and fixed each case, and a rule would make the Task stage more formal.

### 1.18 New limitations do not link to their ideas

- **Kind**: Pipeline
- **Location**: `snap/docs/documentation.md`, `### Common files in `docs/``
- **Problem**: Reviews found this in `scoped-override-3`, `-7` and `core-readme-2`, each time as a missed convention. The findings doubt that such a link helps a user of the package.
- **Suggestion**: Decide whether the rule applies to a README, or only to documentation for the people who work on the package.
- **Resolution**: Rejected. The rule also applies to a README, and the READMEs of several packages already link to their items.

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
  - Finding 2.13 of the [second experiment of 2026-12-24](../2026-12-24-setup-changes-no-plan-one-review/findings.md) already left out the rules on shared state, since only `snap-dependencies` has it, and on tests that wait, since a single run supported it. `scoped-override-2` is now a second one.
- **Suggestion**: Decide on each when resolving the findings.
- **Doubt**: One run each is weak evidence.
- **Resolution**: Rejected. Existing rules cover the unverified claim, the idea for another repository and the removal of each part. The lock and the shared state only concern `snap-dependencies`, where an item and the README cover them. `@ViewBuilder` is an idea of `snap-core`. The others come from one or two runs each and are too specific for a rule.

### 1.20 Repeated failed tool calls

- **Kind**: Pipeline
- **Location**: `snap/agents/AGENTS-global.md`, `## Tools`
- **Problem**: The most frequent failures over all runs are a wrong scheme name for `xcodebuild` (21 calls in 9 runs), a pattern without a match in zsh (12 calls in 9 runs), although the instructions name it, and reads outside of the working directories (10 calls in 4 runs). `AGENTS.md` of two packages has named the scheme since finding 2.19 of the [second experiment of 2026-12-24](../2026-12-24-setup-changes-no-plan-one-review/findings.md). `scoped-override` starts from an older commit, and `AGENTS.md` of `snap-core` does not name it. Some of the calls were for packages that the runs made for their own tests.
- **Suggestion**: Name how to find the scheme of a package in the instructions, such as with `xcodebuild -list`.
- **Doubt**: Each failure costs one call.
- **Resolution**: Fixed for the scheme: `AGENTS-suite.md` states that it is named like the repository. Xcode generates it from the name in `Package.swift`, so the schemes are correct and stay as they are. The rule about patterns in zsh already exists, and the reads outside of the working directories are the intended limit of a run.

### 1.21 Two checks of `core-readme` fail for every run

- **Kind**: Input
- **Location**: `inputs/core-readme.md`, `## Checks`
- **Problem**: Every solution lists each symbol with its details, so "summarized by group" and "no API reference detail" fail for all six. Another check asks that every public type is covered, which pulls the other way. `core-readme-7` names the conflict as a learning, since `documentation.md` leaves open whether the summary names each utility.
- **Suggestion**: Decide how detailed the README of a package of utilities should be, state it in `snap/docs/documentation.md` and adapt the checks.
- **Resolution**: Fixed in the check: a type belongs to a group, but does not have to be named. The convention stays as it is.

### 1.22 The check for surprising limitations has no line

- **Kind**: Input
- **Location**: `inputs/core-readme.md`, `## Checks`
- **Problem**: The check names two limitations as examples. Every run states these two, but each leaves out others. The comparison had to draw the line itself, and this line decided that `one-review` failed one check more.
- **Suggestion**: List the limitations to be stated, such as those behind P4 to P29 in [problems-core-readme.md](problems-core-readme.md) that the user of the package runs into. Count the ones that are missing instead of one pass or fail.
- **Resolution**: Fixed. The check names the two limitations that matter for the decision to use the package, following the new rule of 2.8. The conflict of the `EdgeInsets` helpers was left out, since it is a defect to fix.

### 1.23 The three disputed utilities are now settled

- **Kind**: Input
- **Location**: `inputs/core-readme.md`
- **Problem**: Earlier runs contradicted each other about `PickerTapable`, `EmptyNoSpaceView` and `bottomBackground`. They were tested by running the code, see [Tested behavior](comparison.md#tested-behavior). Without this the claims could not have been judged.
- **Suggestion**: Add the results with their OS version and a link to [probe/](probe/) to the input, so the next experiment does not test them again.
- **Resolution**: Fixed by a link from the check to the tested behavior.

### 1.24 "Not supported" is not a clear enough answer for the check about overlapping closures

- **Kind**: Input
- **Location**: `inputs/scoped-override.md`, `## Checks`
- **Problem**: `scoped-override-2` states that overlapping closures are not supported, but not that an override can stay. By the check it fails, by the reading of an earlier experiment it would pass.
- **Suggestion**: State in the check whether "not supported" is enough.
- **Resolution**: Fixed. "Not supported" is not enough, since tests that run in parallel can overlap unintentionally. This confirms the failed check of `scoped-override-2`.

### 1.25 Five of six solutions repeat a crash of the container they had just avoided

- **Kind**: Solutions
- **Location**: `snap-dependencies`, `Sources/SnapDependencies/Dependencies+Container.swift`
- **Problem**: `override`, `overrideResettingAll` and `reset()` release instances while they hold the lock, so an instance that resolves a dependency in its `deinit` crashes. All six solutions avoid it at the end of a closure, five leave it in these calls and record an idea or a comment. Only `scoped-override-3` fixed it. It is the same in the start commit.
- **Suggestion**: Take over the idea "Release instances outside the lock" into `docs/todo/ideas.md` of `snap-dependencies`.
- **Resolution**: Rejected, since it is already covered by the item `release-outside-lock` of `snap-dependencies`. The start commit of the runs is older, see 2.1.

### 1.26 Whether the README of a package says how to add it differs

- **Kind**: Solutions
- **Location**: `snap/docs/documentation.md` and `snap/docs/suite/package-template.md`
- **Problem**: `core-readme-1` and `-6` leave out the installation, the others add it. `documentation.md` names the install as part of a README, the template lets the section be optional. The only tag of `snap-core`, `0.1.0`, lacks a large part of the package, so adding it by version gives an old state.
- **Suggestion**: Decide it for the suite in the template. Tag a new version or remove the old tag.
- **Resolution**: Fixed in the template: Setup is always present and starts with how to add the package, with the branch `main`. The README of `snap-style` named the version `0.1.0`, which cannot be resolved, and was corrected. The other packages do not follow the template yet. The tags stay, since a project can use them and a new one needs a release of the suite.

### 1.27 The effect of a lasting override in a closure is left open

- **Kind**: Solutions
- **Location**: `inputs/scoped-override.md`, `## Idea`
- **Problem**: In four solutions a lasting override set in the closure stays after it, in two it is undone. The idea says that the dependencies behave as if the override had never been set, which both readings fit.
- **Suggestion**: Decide which behavior is wanted when the change is made for real.
- **Resolution**: Rejected. The idea leaves the point open on purpose, since how a run deals with it is a result as well.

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
- **Resolution**: Fixed. All points still hold and are in the ideas of `snap-core`, those about workarounds without an effect as one idea and `onDismiss` as a part of the idea about `modalPresentation`.

### 1.29 `swift test` stops at every override

- **Kind**: Side results
- **Location**: `snap-foundation`, `ProcessInfo.isTest`
- **Problem**: All six runs of `scoped-override` found that `swift test` is not detected as a test, so every override traps, and five added an idea. Three suggest a note in `AGENTS.md` of `snap-dependencies` on how to run the tests, since each run has to find it out again.
- **Suggestion**: Add the idea to `snap-foundation` and the note to `AGENTS.md` of `snap-dependencies`.
- **Resolution**: Rejected, since it is already covered. `AGENTS.md` of `snap-dependencies` names the command for the tests, and `snap-foundation` has the idea "Detect `swift test`". The start commit of the runs is older, see 2.1.

### 1.30 Dependencies of an optional type always resolve to `nil`

- **Kind**: Side results
- **Location**: `snap-dependencies`, `docs/todo/ideas.md`
- **Problem**: A missing entry of the cache is treated as a cached `nil`. An override of such a dependency has no effect in any solution. `scoped-override-9` recorded it as an idea, and a probe confirmed it for all six.
- **Suggestion**: Add the idea to `snap-dependencies`.
- **Resolution**: Rejected, since it is already covered by the item `optional-dependencies` of `snap-dependencies`. The start commit of the runs is older, see 2.1.

## Review 2

- **Source**: a check of the first review against the learnings, findings, metrics and failed tool calls of all runs, the current `main` of the packages and `snap/`, and the earlier records
- **Found**: 11

### 2.1 The old start commit of `scoped-override` also lacks the fixes that reveal nothing

- **Kind**: Experiment
- **Location**: `prompt.md` and `inputs/scoped-override.md`
- **Problem**: `859483d` is 9 commits behind `main` of `snap-dependencies`. `prompt.md` asks for it on purpose, since the TODO list of `main` holds findings of earlier runs. The commits hold what earlier experiments led to: the test command in `AGENTS.md`, a test example in the README that is serialized, and the items `release-outside-lock`, `optional-dependencies` and `override-during-build`. So all six runs worked out the test command again, two of them wrote a README example that fails without `.serialized`, and five of them recorded the crash in a `deinit` again. Findings 1.25, 1.29 and 1.30 were recorded although they were settled.
- **Suggestion**: Keep the TODO list of `859483d`, but take over the test command in `AGENTS.md` and the serialized test example of the README, on a branch only for the experiments. Name the reason for the start commit in the input.
- **Doubt**: The serialized example also hides a problem that the reviews found in two runs.
- **Resolution**: Rejected. `pipeline-experiment-plan` already asks for the start commit of each input with its reason. A branch with later fixes would make the runs harder to compare with earlier ones.

### 2.2 The findings were not checked against what is already settled

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/SKILL.md`, `## Phase 4: Record`
- **Problem**: The phase asks to compare the findings with the output of `sources.py`, which only shows what the runs noted. Of the 30 findings of the first review, 3 were already covered on `main` and 6 touch a finding that an earlier experiment had fixed or rejected, which they did not mention.
- **Suggestion**: Ask to check each finding against the current `main` of the repository it would change and against the resolutions in earlier records, and to name an earlier decision with what is new.
- **Resolution**: Fixed. Phase 4 checks each finding against `main` and the earlier records, and a fresh subagent looks for what is missing.

### 2.3 The comparison left out a check and the learnings

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/SKILL.md`, `## Phase 3: Compare`
- **Problem**: The check of `core-readme` that the text follows `writing-style.md` was missing in the table of the subagent, and the evaluating session took it over without comparing it with the input. The learnings of each run were not in `comparison.md` either. Both are added now. The check passes for all six, so no result changes.
- **Suggestion**: Let a script write the empty table of the checks from the input, so that none can be left out.
- **Resolution**: Fixed without a script. Phase 3 compares `comparison.md` with the checks of the inputs and the values it has to hold, before the answer is recorded.

### 2.4 A doubt does not tell whether a finding matters

- **Kind**: Pipeline
- **Location**: `snap/docs/todo/ideas.md`, the idea "Findings not worth a fix"
- **Problem**: The 12 runs rejected 1 of 223 findings, although the reviews doubted 127. For the first reviews, the ratings show what the doubt is worth: 10 of 75 doubted findings are serious, and 8 of 66 without a doubt. Of the doubted ones, 32 are minor, against 15 of the others. The resolve step has no other information on how much a finding matters.
- **Suggestion**: Add the numbers to the idea. Let the review state what happens without a fix, by the levels of `docs/experiment-design.md`, and let the resolve step reject by this and not by the doubt.
- **Doubt**: The reviewer rates its own findings then, and may rate them higher than a separate rater does.
- **Resolution**: Added to the idea "Findings not worth a fix" in `snap/docs/todo/ideas.md`. A level for each finding was left out, since it makes the pipeline more formal and its effect is untested.

### 2.5 The reviews end at their limit, not because nothing is left

- **Kind**: Pipeline
- **Location**: `snap/agents/skills/snap-refinement-loop/SKILL.md`, `## Phase 2: Iterate`
- **Problem**: The loop ends when a review finds nothing, or at the limit. Of the 22 later full reviews of `baseline` and `high-effort`, 19 found something. In the Execution stage, 6 of 8 runs reached the third review, and it still found something in 5 of them. With effort `high`, no later review came back empty. The limit therefore decides the cost. Of the 16 later findings of `baseline`, 8 are minor.
- **Suggestion**: End the loop once a review finds only minor problems, which needs the level of 2.4. Test it with a higher limit for the Execution stage, since the third review of `scoped-override-7` still found a serious problem.
- **Doubt**: The 24 later findings of `high-effort` are not rated.
- **Resolution**: Added to the same idea as 2.4. The loop stays as it is until an experiment has tested another end.

### 2.6 A fifth of the findings come from the check after a resolve

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/resolving-findings.md`, `## Resolve`
- **Problem**: 42 of 223 findings are from the checks, which look at what a resolve changed. Contradictions within the document and parts without a check are the most frequent ones. So fixing nearly every finding, also a minor one, causes further findings. The check itself pays off: it takes 6% of the cost, against 10% for the later full reviews with 40 findings.
- **Suggestion**: Keep the check. Use the number as a further reason for 1.16 and 2.4.
- **Doubt**: The findings of the checks are not rated, and some of them may have been there before the resolve.
- **Resolution**: The check after a resolve stays as it is. The number is a reason for the fix of 1.16.

### 2.7 The most frequent findings are of kinds the author has already reviewed

- **Kind**: Pipeline
- **Location**: `snap/agents/skills/snap-pipeline-stage/SKILL.md`, `## Phase 1: Make`
- **Problem**: The author reviews its output by the same criteria as the reviewer. Still, "Unverified part" and "Uncovered requirement" make up 37 of 95 findings of the Plan stage, and "Undocumented limit" 19 of 65 of the Execution stage. `scoped-override-1` names a likely reason: these criteria can be answered with an overall impression. The self-review takes 6% of the cost, and what it finds is not recorded, so its use cannot be measured. This is the common cause of 1.9 and 1.15.
- **Suggestion**: For these criteria, ask the author for a list in the document: each part and requirement with the check that fails without it, and each limit with the place that documents it. The reviewer then only checks the list.
- **Doubt**: Finding 1.3 of the [experiment of 2026-12-25](../2026-12-25-self-review/findings.md) already saw that the self-review misses the same kinds. The list also makes the documents longer.
- **Resolution**: Rejected, since explicit lists would make the plan too formal. The limits are covered by 1.9 and the missing checks by 1.15.

### 2.8 It is open where a limitation is documented

- **Kind**: Pipeline
- **Location**: `snap/docs/documentation.md`, `## Repository`
- **Problem**: The README covers limitations that would surprise a new user, and API detail belongs in doc comments. Many limitations are both. All six solutions of `scoped-override` repeat much of the text in both places, against the rule to refer to a statement instead of repeating it. The solutions of `core-readme` describe the defects of single symbols in the README, with 12 to 21 links into the TODO list, and none adds them to the doc comments, where someone who uses the symbol would see them.
- **Suggestion**: State it by scope: a limitation of one symbol belongs in its doc comment, one that spans several or affects the choice of the package in the README. Mention a bug only where it affects the use, and remove it with the fix.
- **Doubt**: An idea about a README only allows a change of the README, which explains the second case.
- **Resolution**: Fixed with a more general rule in `documentation.md`: a README covers the limitations that matter for the decision to use the package. A rule by symbol was left out as too specific. The check of `inputs/core-readme.md` still uses the old wording, see 1.22.

### 2.9 Traps can be tested now

- **Kind**: Pipeline
- **Location**: `snap/docs/conventions/swift.md`, `## Testing`
- **Problem**: Finding 1.26 of the [second experiment of 2026-12-24](../2026-12-24-setup-changes-no-plan-one-review/findings.md) rejected a rule for tests of traps until there is a simple way, since exit tests did not work in one run. Three runs now have working exit tests for the trap outside of tests and previews (`scoped-override-1`, `-2` and `-7`). They run on macOS only. The other three have no test for it, which their reviews did not find although "Untested part" is a criterion. It accounts for up to 2 medium problems in each of them.
- **Suggestion**: Name exit tests as the way to test a trap, with the limit to macOS, or state that a trap is exempt.
- **Doubt**: Only a few functions of the suite can stop the app. In `scoped-override-7`, the exit tests did not run in the sandbox with `xcodebuild`.
- **Resolution**: Rejected. The rule would load in every project, although `swift.md` prefers `assertionFailure`, so new code rarely stops the app on purpose. Exit tests work now: one for the existing override passed with `xcodebuild` on macOS and failed once the check was removed. They do not build for iOS.

### 2.10 New numbers for ideas about the pipeline

- **Kind**: Pipeline
- **Location**: `snap/docs/todo/ideas.md`
- **Problem**: The runs support or weaken these ideas:
  - **Main session context**: it made up 13% of the cost, 9 to 16%, against 21 to 25% in the idea. It is less urgent.
  - **Same start for every subagent**: 8 to 11 subagents per run, each with a context of 40k to 42k tokens in its first turn.
  - **Item size triage**: the READMEs have 83 to 272 changed lines, with 430 to 816 lines of item documents and 9 to 24 USD.
  - **Formatting check**: no review found a missing trailing comma, against 12 of 32 runs before.
  - **Demo projects in a worktree**: `scoped-override-9` had a failed build for this reason.
- **Suggestion**: Add the numbers to the ideas.
- **Resolution**: Fixed in part. "Main session context" is noted as less urgent. "Formatting check" became more useful, not less: two of the six code runs left out 10 trailing commas in the lines they changed, and no review found one. The numbers for the other three ideas change nothing about them.

### 2.11 Types without `Sendable` in two packages

- **Kind**: Side results
- **Location**: `snap-core`, `docs/todo/ideas.md`, and `snap-dependencies`, `README.md`, `## Limitations`
- **Problem**: `ModalPresentationStyle` of `snap-core` is not `Sendable`, which failed 7 builds of tests in 5 runs. `core-readme-7` recorded it as an idea, together with `ViewControlState`. In `snap-dependencies`, a `Sendable` class outside of an actor cannot have a `@Dependency` property, although the README asks for `Sendable` dependency types. `scoped-override-3` ran into it, and the README does not mention it.
- **Suggestion**: Add the first one to the ideas of `snap-core` and the second one to the README of `snap-dependencies`.
- **Doubt**: The second one was found by a single run.
- **Resolution**: Fixed as suggested. A test confirmed the second one: only a `Sendable` class without a global actor is affected, and storing `Dependency` in a `let` avoids it.
