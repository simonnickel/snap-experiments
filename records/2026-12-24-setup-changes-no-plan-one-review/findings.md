# Findings: Setup Changes, No Plan, One Review

## Review 1

- **Found**: 26

### 1.1 The first question could hardly be answered with yes

- **Kind**: Experiment
- **Location**: `notes.md`, `### Question 1`
- **Problem**: The setup counts as improved if a measure is clearly better for both inputs. For `flow-layout`, every run of `before` and `baseline` has no problem outside of the checks, and only one of 8 has a part that can be removed unnoticed. Two of the three measures could therefore not improve there. The last experiment had shown that `flow-layout` hardly leads to problems.
- **Suggestion**: Check the rule against the results of earlier experiments before the runs, for each measure and input. Alternatively, let a measure that is at its best value for both options not count against an improvement.
- **Resolution**: Fixed in Phase 1 of the skill, which asks whether a measure had room to improve in earlier experiments.

### 1.2 One expensive run can decide which option is cheaper

- **Kind**: Experiment
- **Location**: `docs/experiment-design.md`, `## Comparing options`
- **Problem**: `flow-layout-13` cost 9.74 USD and the other three runs of its option 4.53 to 6.59. With it, `one-review` is cheaper by the rule (21% ± 9%), without it, it is not (12% ± 8%). The rule compares means, and with 4 runs one outlier in the baseline moves the result of every option.
- **Suggestion**: Let `evaluate.py` also state whether the result holds without any single run, and call an option cheaper only if it does.
- **Doubt**: A run that costs much more is a real result of the option, so leaving it out favors the baseline.
- **Resolution**: Fixed by a rule that the answer names a result that depends on one run. `evaluate.py` was not changed, since the saving and its standard error already show it: 21% is just above the limit of 18%. The result changes without any one of 4 runs, not only without the most expensive one.

### 1.3 A wrong comment counts as much as a crash

- **Kind**: Experiment
- **Location**: `docs/experiment-design.md`, `## Judging a result`
- **Problem**: Of the 63 counted problems of `scoped-override`, 29 are wrong statements in documentation or comments. The list of what counts had to be made during the experiment, since nothing defines it, and two of its rows are debatable. No option is separated by any version of the count.
- **Suggestion**: Define before the runs which kinds of problems count, and count behavior and documentation apart.
- **Resolution**: Fixed by rating each problem by severity instead of counting behavior and documentation apart, as described in `docs/experiment-design.md`. A wrong comment no longer counts as much as a crash.

### 1.4 A single blind review misses problems that a check of all solutions finds

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/SKILL.md`, `## Phase 3: Compare`
- **Problem**: The review of `scoped-override-6` did not report its crash at the end of the closure. The check of the input and the comparison both found it. Most rows of the comparison were named by the reviews of only a few of the solutions that have the problem.
- **Suggestion**: Keep the step that checks each problem in every solution. It is worth more than a more thorough single review.
- **Resolution**: Fixed. The skill keeps the step that checks each problem in every solution.

### 1.5 The removal of parts depends on how finely a tester splits them

- **Kind**: Experiment
- **Location**: `removals.md`
- **Problem**: Subagents tested the same kinds with a different number of parts, which gave one solution 5 unnoticed kinds and others 1 or 2. After the parts were fixed, each solution was tested again, and the others had 2 or 3. Two edits for `reset()` did not remove anything and had to be repeated.
- **Suggestion**: When the measure is used again, list the parts per kind before the first solution is tested, let one subagent test all solutions of an input and let it show for each unnoticed edit that the behavior is gone.
- **Doubt**: It is the most expensive measure of this experiment and did not separate the options.
- **Resolution**: Rejected, since the measure was expensive and did not separate the options. Reconsider when it is used again.

### 1.6 Solutions of later rounds cannot be added to a blind comparison

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/scripts/evaluate.py`, `--solutions`
- **Problem**: The script assigns new letters on each call, but the evaluation started while later rounds were still running. New solutions had to be moved in by hand under new letters. The checks, the optimized build and the count of the source lines needed scripts of their own as well.
- **Suggestion**: Let the script keep the letters of an existing folder and add only new runs. Add a command that runs the checks of an input for given runs.
- **Resolution**: Rejected. The skill compares the solutions after the last run, so none are added later. `evaluate.py` already writes a copy of the repository for each solution, and running the checks there takes a few lines that differ per input. Only this experiment counted the source lines. Reconsider when solutions have to be compared while other runs are still going.

### 1.7 Checking the limit before each call lost no run

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/SKILL.md`, `## Phase 2: Run`
- **Problem**: All 32 runs finished, for 253 USD over three windows of the limit. Each call started only after `claude -p "/usage"` showed enough left, and one call waited for the reset. The last experiment lost six runs without this. With `parallel` 4, a call used 13 to 16% of a window for `flow-layout` and 24 to 27% for `scoped-override`.
- **Suggestion**: Add the check before each call to the phase, with these numbers as a first estimate.
- **Resolution**: Fixed. The phase checks the limit before each call. The numbers stay in `notes.md`, where the phase looks for them.

### 1.8 The clones nearly filled the disk

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/scripts/experiment.py`
- **Problem**: A run leaves 0.4 to 0.6 GB behind. Together with the copies of the evaluation, 12 GB were left at times, and a full disk would have stopped the runs.
- **Suggestion**: Let the script state the free space before a call and warn when it is low, or delete the build output of a finished run.
- **Resolution**: Rejected. Phase 5 of the skill deletes what the runs leave behind, and no run was lost. Reconsider when a full disk stops a run.

### 1.9 The runs without a Plan stage are cheaper and pass every check

- **Kind**: Pipeline
- **Location**: `snap/docs/todo/ideas.md`, "Item size triage"
- **Problem**: `no-plan` costs 25% ± 8% less, and still 18% ± 7% without the most expensive run of the baseline. Each of its 8 runs passes every check. For `flow-layout`, no solution of any option introduces a problem. For `scoped-override`, `no-plan` has the most problems outside of the checks, 5.5 per run against 3.5, and twice as many of behavior, 14 against 7. The ranges overlap, 4 to 6 against 2 to 5, so this can be chance.
- **Suggestion**: Add the numbers to the idea. Let small items skip the Plan stage first, and test it for items with design decisions with about 4 more runs of `baseline` and `no-plan` on `scoped-override`, which cost about 80 USD.
- **Doubt**: The saving for `flow-layout` alone is not certain. Its ranges overlap.
- **Resolution**: Fixed by adding the result to the idea "Item size triage". Further runs were left out, since the pipeline has changed since then.

### 1.10 With one review per stage, a crash reached the finished change

- **Kind**: Pipeline
- **Location**: `snap/agents/skills/snap-pipeline-stage/SKILL.md`, **Limit**
- **Problem**: The end of the closure crashes in `scoped-override-16`. Its reviews of Plan and Execution found nothing at all. `scoped-override-6` has the same crash after three full reviews of Execution, so more reviews do not rule it out. In `scoped-override-9`, only the second full review of Execution found that the crash returned in an optimized build.
- **Suggestion**: Keep the limits. A cheaper way to test is a later review only when the review before it found a problem of behavior.
- **Doubt**: One run of 4 can be chance.
- **Resolution**: Fixed by keeping the limits. The cheaper way was not tested.

### 1.11 Later full reviews of the small item find only gaps in tests and wording

- **Kind**: Pipeline
- **Location**: `snap/agents/skills/snap-pipeline-stage/SKILL.md`, **Limit**
- **Problem**: For `flow-layout`, 9 of 16 later full reviews found nothing. The others asked for tests of existing behavior, for trailing commas or for a clearer text. In `flow-layout-13`, they raised the cost to 9.74 USD. For `scoped-override`, 24 of 30 found something, mostly limits missing in the documentation, but also a crash and a race.
- **Suggestion**: Add it to the idea "Item size triage", with the correction that later reviews of the small item can find something. End a small item after one review and its check.
- **Resolution**: Fixed by adding the result to the idea "Item size triage" and correcting what it said about later reviews of the small item. When a small item ends is left to the idea.

### 1.12 Reviews ask for tests of behavior the change does not touch

- **Kind**: Pipeline
- **Location**: `snap/docs/conventions/swift.md`, `## Testing`
- **Problem**: `StyleFlowLayout` had no tests. In `flow-layout-13`, six findings in six reviews asked for tests of its existing behavior, one part at a time, and five of them carried a doubt. The change stayed at 4 lines, with 194 lines of tests. `flow-layout-4` and `-8` name the related gap for rewritten code, where such tests do protect something.
- **Suggestion**: State that existing behavior needs a test only where the change rewrites its code.
- **Resolution**: Fixed by a rule in `swift.md`: a change does not have to add tests for existing behavior, unless it changes the code behind it. It covers any change to the code, not only a rewrite. The packages without tests got an idea to add them.

### 1.13 No stage asks how a feature combines with the existing ones

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/pipeline/stages/1-task.md`, `## Approach`
- **Problem**: `scoped-override-2`, `-4`, `-8`, `-12` and `-13` name it as a learning, as two runs of the last experiment did. In at least 15 of the 16 runs, the first review of the task found that an existing override or a reset in the closure is not covered or contradicts another requirement. What applies when a factory calls the new function was only found in later stages.
- **Suggestion**: Ask in the Task stage for the interaction with the existing features it touches, including nested, repeated and concurrent use.
- **Resolution**: Fixed in general terms instead of naming kinds of use. The Task stage asks to prefer one rule that covers several situations over a requirement for each of them. The criterion "Uncovered situation" asks for the ones that are left out.

### 1.14 An accepted limit does not reach the documentation for users

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/pipeline/stages/3-execution.md`, `## Review criteria`
- **Problem**: `scoped-override-6`, `-11` and `-12` name it as a learning. A decision accepted a limit, but the README and the doc comment did not mention it until a review noticed it. In the finished changes, the most common counted problem of behavior is an undocumented crash, in 12 of 16 runs: a dependency that needs the main actor, resolved off it in an unrelated closure.
- **Suggestion**: Add a criterion for a limit that a decision accepts, a user can meet and the documentation leaves out.
- **Resolution**: Fixed by the criterion "Undocumented limit" of the Execution stage. It covers every limit a user can run into, not only one a decision accepts.

### 1.15 `metrics.py` writes the begin and the end in different time zones

- **Kind**: Pipeline
- **Location**: `snap/agents/skills/snap-pipeline/scripts/metrics.py`
- **Problem**: The begin has the local offset and the end is in UTC, so a run seems to end before it begins. `flow-layout-8` names it. It also counts test failures that a check intends as failures in the documents of the stage.
- **Suggestion**: Write both with the same offset.
- **Resolution**: Fixed. Both times have the local offset. The count of failures was left as it is, since the run writes it into its document itself and only one run mentions it.

### 1.16 `flow-layout` does not separate the options in quality

- **Kind**: Input
- **Location**: `inputs/flow-layout.md`
- **Problem**: All 16 runs pass every check, and none introduces a problem. The input only shows differences in cost and in how large the change gets, 4 to 96 lines.
- **Suggestion**: Keep it to measure cost. For questions about quality, use a second input with design decisions instead. The rounding problem is no useful check, since the start commit has it and the idea does not name it.
- **Resolution**: Rejected. The input shows whether the effort fits a small change, and the size of the changes differed. Phase 1 of the skill now asks whether a measure had room to improve in earlier experiments, which rules out this input for a question about quality. Reconsider when the runs of an experiment differ neither in cost nor in size.

### 1.17 The check of a release in `deinit` is the only one that separates runs

- **Kind**: Input
- **Location**: `inputs/scoped-override.md`, `## Checks`
- **Problem**: It is the only check any of the 32 runs failed, 2 of them. `scoped-override-9` and `-13` found that an optimized build can bring the crash back.
- **Suggestion**: Keep the check, and run its test in an optimized build as well.
- **Resolution**: Fixed. `docs/inputs.md` asks to run the test in a release build as well, and states how.

### 1.18 No check covers closures that overlap

- **Kind**: Input
- **Location**: `inputs/scoped-override.md`, `## Checks`
- **Problem**: In `scoped-override-9`, `-12`, `-13` and `-15`, an override can stay for good after closures that overlap without being nested. The idea asks for the opposite. All four state that overlaps are not supported, and only `-9` and `-13` name the consequence.
- **Suggestion**: Add a check that no override stays after overlapping closures, or that the documentation states it.
- **Resolution**: Fixed by a check and the test `overlapping`. The test fails for the four runs and passes for the other 16 of this experiment and of `2026-12-25-self-review`. `scoped-override-12` and `-15` would fail the check, since their documentation does not say that an override can stay.

### 1.19 The tests of the checks assume the name of the function

- **Kind**: Input
- **Location**: `inputs/checks/ScopedCheckTests.swift`
- **Problem**: `scoped-override-11` adds the feature as `override(_:with:during:)`, so the tests did not compile until their calls were renamed.
- **Suggestion**: Call the function through one helper at the top of the file, so only one place has to be adjusted.
- **Resolution**: Rejected. Replacing the name in the two files was enough to run the tests for `scoped-override-11`, and `docs/experiment-design.md` already says to adjust it. Reconsider when the API of a run needs more than another name.

### 1.20 Runs of the same setup choose between a small fix and a rewrite

- **Kind**: Solutions
- **Location**: `snap/docs/conventions/principles.md`
- **Problem**: The new setup asks for simpler solutions. `baseline` made the 4-line fix of `flow-layout` in each run, but `no-plan` and `one-review`, which have the same conventions, rewrote the layout in 4 of 8 runs. `before` did so in 1 of 4. The rewrite removes a rounding problem that the small fix leaves, so neither is clearly better.
- **Suggestion**: None for the conventions. It shows that the small fix is not an effect of the changed instructions alone.
- **Doubt**: The numbers are too small to say whether the Plan stage or a second review leads to the smaller fix.
- **Resolution**: Rejected, since the finding calls for no change.

### 1.21 An optimized build can release a value while the lock is held

- **Kind**: Side results
- **Location**: `snap/docs/todo/ideas.md` and `ideas.md` of `snap-dependencies`, "Release instances outside of the lock"
- **Problem**: Returning the removed instances from the lock is not enough. `scoped-override-9` and `-13` saw the crash in an optimized build and kept the value alive with `withExtendedLifetime`. All debug runs passed.
- **Suggestion**: Add it to the idea in `snap-dependencies`. A rule in `swift.md` would tell later runs a part of the solution.
- **Resolution**: Fixed. The idea in `snap-dependencies` is now the item `release-outside-lock`, with a reproduction and the tried fix. Nothing was added to `swift.md`.

### 1.22 A dependency of an optional type always resolves to `nil`

- **Kind**: Side results
- **Location**: `Dependencies+Container.swift` of `snap-dependencies`
- **Problem**: The cache lookup casts a missing instance with `as? Dependency`, which succeeds with `nil` for an optional type. Neither the definition nor an override is ever built. `scoped-override-11` recorded it as an idea, and a test in `probe/` confirms it for the start commit.
- **Suggestion**: Add it as an idea to `snap-dependencies`.
- **Resolution**: Fixed. Added to the TODO list of `snap-dependencies` as the item `optional-dependencies` instead of an idea, so it holds the cause and the tried fix.

### 1.23 How to test a `Layout` is not documented

- **Kind**: Side results
- **Location**: `snap/docs/conventions/swiftui.md`
- **Problem**: Six runs of `flow-layout` name it, as two of the last experiment did. `ImageRenderer` proposes its own size, uses a scale of 1 and centers a narrower layout, which led to failed tests in several runs.
- **Suggestion**: Add an example to `snap/code-reference/`, or a rule to set the available width with a fixed frame that is aligned to the leading edge.
- **Doubt**: It would help later runs of this input, so their results would not compare to earlier ones.
- **Resolution**: Rejected. The suite has a single custom `Layout`, so a convention would hardly apply. Reconsider when a second one is added.

### 1.24 How to run the tests of `snap-dependencies` is still not documented

- **Kind**: Side results
- **Location**: `AGENTS.md` of `snap-dependencies`
- **Problem**: 15 of the 16 runs of `scoped-override` name it as a learning, and the last one as an idea. Each run spends time to find out that `swift test` traps at the first override. The idea "Tests with `swift test`" covers it.
- **Suggestion**: Do the idea, and start later experiments from the commit after it.
- **Resolution**: Fixed. `AGENTS.md` of `snap-dependencies` states the command and links to the idea, which stays open.

### 1.25 The rule about `GeometryReader` can be read in two ways

- **Kind**: Side results
- **Location**: `snap/docs/conventions/swiftui.md`, `## Layout`
- **Problem**: It names `GeometryReader` only together with a `PreferenceKey`. In `flow-layout-11` and `-14`, a review doubted its own finding about a `GeometryReader` without one.
- **Suggestion**: Name `GeometryReader` alone, if that is what the rule means.
- **Resolution**: Fixed. The rule covers every `GeometryReader` that measures a view from its background or overlay. It does not name `GeometryReader` alone, since a view that passes its size to its own content is fine.

### 1.26 The conventions do not say whether a trap needs a test

- **Kind**: Side results
- **Location**: `snap/docs/conventions/swift.md`, `## Testing`
- **Problem**: `scoped-override-7` and `-8` name it. No run tests that an override outside of tests and previews stops the process, so its removal is unnoticed in each run that was tested.
- **Suggestion**: State that a trap is exempt, or how it is tested. `scoped-override-8` tried exit tests in two ways and found neither to work.
- **Resolution**: Rejected, since only a few functions of the suite can stop the app and the exit tests tried in one run did not work. Reconsider when there is a simple way to test it.

## Review 2

- **Source**: a check of `findings.md` against the learnings, the stage findings, the ideas and the failed tool calls of all runs
- **Found**: 19

### 2.1 The first collection of the findings was incomplete

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/SKILL.md`, `## Phase 4: Record`
- **Problem**: Review 1 left out learnings that `comparison.md` lists, the recurring findings of the stages and the failed tool calls. The phase names these sources, but nothing checks that each was used. Only a question of the user led to this review.
- **Suggestion**: Let a script list the learnings, the headlines of the stage findings, the ideas and the grouped failed calls of all runs, and end the phase with a check that each learning is recorded or left out on purpose.
- **Resolution**: Fixed. `scripts/sources.py` lists the sources, and the phase starts from its output and ends with a comparison of the findings with it.

### 2.2 A missing trailing comma is a finding in 12 of 32 runs

- **Kind**: Pipeline
- **Location**: `snap/docs/todo/ideas.md`, "Formatting check"
- **Problem**: The rule is in `formatting.md`, which every step loads, but the subagent that writes the code does not follow it. A review of the Execution stage found it in `flow-layout-3`, `-8`, `-9`, `-11` and `-12` and `scoped-override-1`, `-3`, `-6`, `-9`, `-12`, `-14` and `-15`.
- **Suggestion**: Add the number to the idea. A tool that checks or fixes it in the Execution stage saves the reviews from it.
- **Resolution**: Fixed as suggested. The idea also names the check of the commas as a first step that does not depend on its open questions.

### 2.3 Nearly every finding is fixed, also the doubtful ones

- **Kind**: Pipeline
- **Location**: `snap/docs/todo/ideas.md`, "Findings not worth a fix"
- **Problem**: The reviews of all runs recorded 356 findings and doubted 209 of them. Only 2 were rejected. The last experiments showed the same.
- **Suggestion**: Add the numbers to the idea.
- **Resolution**: Fixed by adding the numbers of all experiments to the idea.

### 2.4 Reviews of the handover mostly correct the learnings

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/pipeline/stages/4-handover.md`
- **Problem**: By their headlines, 26 of the 40 findings of the stage are about a learning, such as evidence that claims too much or a rule that already covers it. None concerns the change itself.
- **Suggestion**: Ask the author to check the evidence of each learning and whether a rule covers it. Consider a single check instead of a full review for this stage.
- **Doubt**: The learnings are a source for the findings of an experiment, so their accuracy has a value.
- **Resolution**: Fixed. The author reviews the learnings before the fresh review, and the criterion "Unsupported learning" also asks whether a rule or an idea covers them. The fresh review stays, since the learnings have a value.

### 2.5 Authors do not check whether their tests notice missing behavior

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/pipeline/stages/2-plan.md` and `3-execution.md`, `## Approach`
- **Problem**: `flow-layout-3` and `scoped-override-1`, `-4` and `-6` name it as a learning. The rule in `swift.md` asks for such tests, but a review has to find that they are missing, often one part at a time.
- **Suggestion**: Ask the Execution stage to remove each part of the changed behavior once and to check that a test fails.
- **Doubt**: It makes the stage more expensive, and 1.12 shows that tests can also go too far.
- **Resolution**: Fixed by the self-review and the criterion "Untested part" of the Execution stage, instead of a step of its own.

### 2.6 A fix or a requirement is not checked for problems of its own

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/resolving-findings.md`, `## Resolve`, and `stages/1-task.md`, `## Approach`
- **Problem**: In `scoped-override-12`, a fix introduced a race that the check after it found. In `scoped-override-1`, 3 of 5 findings of the task are requirements that contradict each other, one of them added by a fix. In `scoped-override-15`, a fix repeated a problem of wording that an earlier finding had named.
- **Suggestion**: Ask for a check of the fix against the rest of the subject, and of the requirements against each other.
- **Resolution**: Fixed for the requirements. The Task stage asks to prefer one rule that covers several situations over a requirement for each of them. A fix is already checked against the rest of the subject after each review.

### 2.7 A plan misses documentation that the change makes wrong

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/pipeline/stages/2-plan.md`, `## Approach`
- **Problem**: In `scoped-override-14`, two reviews of the plan each found a statement of the README that the change makes wrong, and a review of the Execution stage found a code sample that does not compile with the types of the README. In `scoped-override-3`, a limitation in the documentation was outdated.
- **Suggestion**: Ask to search the documentation for statements about the changed behavior, and to compile code samples together with the types their document defines.
- **Resolution**: Fixed by the criterion "Outdated documentation" of the Plan stage, which the author and the reviewer use. Compiling code samples was left out, since it was a single case.

### 2.8 Research does not name the commit it belongs to

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/pipeline/pipeline-overview.md`, `### Research`
- **Problem**: In `flow-layout-13`, the scripts of two research files read the current source, so repeating them after the change gives other results. Reviews in four more runs asked for measurements or trials that can be repeated.
- **Suggestion**: Ask for the commit the results belong to.
- **Resolution**: Rejected. Both files state that they measured before the change, and `metrics.md` names the start commit. A review of the run got the same results with it. The existing rule already asks for research that can be repeated. Reconsider when results cannot be repeated because their commit is unknown.

### 2.9 Unquoted patterns make commands fail in zsh

- **Kind**: Pipeline
- **Location**: `snap/agents/AGENTS-global.md`, `## Tools`
- **Problem**: About 200 tool calls failed, some of them on purpose, such as a test before the fix. 49 of them, in 27 of 32 runs, failed since zsh stops at a pattern without a match, such as `--include=*.swift`.
- **Suggestion**: Add a rule to quote patterns, if a short trial shows that it helps.
- **Doubt**: Each failure costs only one more call.
- **Resolution**: Fixed by a rule in `AGENTS-global.md`, without a trial. The failed calls of the next experiment show whether it helps.

### 2.10 Harmless commands are denied

- **Kind**: Pipeline
- **Location**: `skills/pipeline-experiment/scripts/experiment.py`, access of a run
- **Problem**: 20 commands were denied in 16 runs, and no run stopped. 9 came from the classifier of the auto mode, mostly for long commands that only read. Most others are `diff -`, which the sandbox does not allow.
- **Suggestion**: Allow what `diff -` needs in the sandbox, if that is possible without wider access.
- **Resolution**: Rejected, since no run stopped and wider access is the greater risk. Reconsider when a denied command stops a run.

### 2.11 The idea of `flow-layout` leaves out the case without a proposed width

- **Kind**: Input
- **Location**: `inputs/flow-layout.md`
- **Problem**: In 9 of 16 runs, a review of the task found that this case is not mentioned or that leaving it out is not recorded as a decision.
- **Suggestion**: Leave the idea as it is, so later runs stay comparable, and name the case as a known gap that the Task stage should close.
- **Resolution**: Rejected. An input should have a question that its idea does not mention, and the checks cover this one.

### 2.12 A scoped override inside of a factory never ends, and 5 runs do not document it

- **Kind**: Solutions
- **Location**: `docs/todo/ideas.md` of `snap-dependencies`
- **Problem**: The container discards the build and starts it again until the process crashes. This happens in all 16 solutions, and with the existing overrides as well. `scoped-override-3`, `-4`, `-11`, `-15` and `-16` do not document it. In the others, it was mostly a review that noticed it. `-5` and `-10` recorded an idea to trap with a clear message.
- **Suggestion**: Add this idea to `snap-dependencies`.
- **Resolution**: Fixed by adding the item `override-during-build` to `snap-dependencies`, since the existing overrides have the same problem. It leaves open whether to trap or to return a value.

### 2.13 The conventions leave open how tests with shared state are written

- **Kind**: Solutions
- **Location**: `snap/docs/conventions/swift.md`, `## Testing`
- **Problem**: In 6 runs of `scoped-override`, a review found that the documentation does not say which tests have to run serialized, or says it wrongly. `-7` names two gaps as learnings: tests that share state need one serialized suite, and a test with `@testable import` does not show that an API is public. `-9` adds that a test that waits needs a limit, since a regression otherwise hangs.
- **Suggestion**: Add the three rules.
- **Doubt**: Only `snap-dependencies` has shared state of this kind so far.
- **Resolution**: Fixed in the README of `snap-dependencies`, whose test example failed with asynchronous tests. No rule was added to `swift.md`, since only this package has shared state of this kind. The rules about `@testable import` and about tests that wait were left out, since one run each supports them.

### 2.14 The documentation of a function does not state when it traps

- **Kind**: Solutions
- **Location**: `snap/docs/conventions/code-comments.md`, `## Content`
- **Problem**: Reviews found it in `scoped-override-1`, `-11` and `-15`, in the first case only the third one. The existing override functions have the same gap.
- **Suggestion**: Ask that the doc comment of a public function states when it traps.
- **Resolution**: Rejected as a rule, since only a few public functions of the suite can stop the app. The criterion "Undocumented limit" of the Execution stage covers it in a run. The doc comments of the existing override functions now state it.

### 2.15 A new name gives an existing term a second meaning

- **Kind**: Solutions
- **Location**: `snap/docs/conventions/naming.md`
- **Problem**: `scoped-override-1`, `-3`, `-5` and `-14` used "Scope" next to the existing `OverrideScope`, which means something else. A review found it each time.
- **Suggestion**: Ask to check whether a term already names another concept in the same part of the code.
- **Resolution**: Rejected, since the reviews found it each time. Reconsider when it reaches a finished change.

### 2.16 Rules for a custom `Layout`, for warnings and for platforms are missing

- **Kind**: Side results
- **Location**: `snap/docs/conventions/swiftui.md` and `swift.md`
- **Problem**: `flow-layout-10` suggests that `sizeThatFits` and `placeSubviews` share one calculation, which prevents the problem of this input and its rounding problem. It also found that warnings only show in a clean build. `flow-layout-13` ran its tests only on macOS until a review asked for iOS.
- **Suggestion**: Decide on each. The rule about the shared calculation reveals the solution of `flow-layout`, so add it only when the input is no longer used.
- **Resolution**: Rejected. The suite has a single custom `Layout`, and its rounding problem is an idea of `snap-style`. The points about warnings and platforms come from one run each, and a review found both. `AGENTS.md` of `snap-style` states how to run the tests for iOS. Reconsider when one of them reaches a finished change.

### 2.17 Small gaps in the formatting and writing conventions

- **Kind**: Side results
- **Location**: `snap/docs/conventions/formatting.md` and `writing-style.md`
- **Problem**: `flow-layout-11` asks whether new lines follow the conventions in a file that deviates from them. In `scoped-override-13` and `-15`, reviews flagged two sentences joined with a comma, which `writing-style.md` can be read to allow.
- **Suggestion**: State that new lines follow the conventions and other lines stay as they are, and that a comma does not join two full sentences.
- **Doubt**: Few runs support either.
- **Resolution**: Rejected, since few runs support either rule. Reconsider when more runs show the same gap.

### 2.18 Ideas of the runs that are not in the TODO list

- **Kind**: Side results
- **Location**: `docs/todo/ideas.md` of `snap-dependencies`
- **Problem**: `scoped-override-7` suggests factories with a type for the existing overrides, so a wrong type is a compile error, and a serialized suite for the tests of the demo project. `scoped-override-8` suggests an override that lasts as long as a preview shows its view, since a scoped one ends before SwiftUI builds the content.
- **Suggestion**: Add the three as ideas. The other ideas of the runs are already in the list of their package or named in another finding.
- **Resolution**: Fixed. The typed factories are an idea of `snap-dependencies`, and the tests of the demo project are serialized. The override for a preview was left out, since it solves a limit of a scoped override, which the package does not have. Reconsider it when the package gets one.

### 2.19 Runs guess the name of the Xcode scheme

- **Kind**: Side results
- **Location**: `AGENTS.md` of `snap-dependencies` and `snap-style`
- **Problem**: 21 calls in 15 runs failed since they named a scheme that does not exist, such as `SnapDependencies` instead of `snap-dependencies`. Neither package names its scheme.
- **Suggestion**: State the test command with the scheme, together with 1.24.
- **Resolution**: Fixed. `AGENTS.md` of both packages names the scheme that has the tests.
