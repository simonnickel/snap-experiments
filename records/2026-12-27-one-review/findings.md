# Findings: One Review

The findings of the experiment, from the learnings of its runs, their comparison and the evaluation. The kinds are those of Phase 4 of `pipeline-experiment`.

## Review 1

**Source**: the records of the runs and the comparison
**Found**: 17 findings, 9 of them of doubtful value

### 1.1 One call of a demo project cost two rounds of the deciding inputs

- **Kind**: Experiment
- **Location**: `docs/inputs.md`, `### Occasional categories`, and `inputs/core-demo.md`
- **Problem**: `core-demo` was guessed at 60 to 90 minutes per call and took 217. So `pipeline` has 3 instead of 5 runs for each deciding input. Its runs took 45, 55 and more than 217 minutes, most of it for builds and UI tests in the simulator. The compiler of the asset catalog was blocked in `core-demo-1` and `core-demo-2`, so they could not build the finished project.
- **Suggestion**: Note the time in `inputs/core-demo.md` and that it needs an experiment of its own. In `pipeline-experiment-plan`, let a new input whose time is unknown run last.
- **Resolution**: Rejected. The time is now known from `notes.md`, which the next plan reads, and `core-demo` is the only input of its size.

### 1.2 The limit of one hour stops a subagent that still works

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/scripts/experiment.py`, `SUBAGENT_WAIT`
- **Repeats**: 1.1 of [2026-12-26](../2026-12-26-reviews-and-effort/findings.md)
- **Problem**: `core-demo-3` was stopped in its Execution stage, for 29.28 USD, while a subagent was still running UI tests. The limit was raised from 10 to 60 minutes for the same reason. For the code inputs, no run came near it.
- **Suggestion**: Raise it to 3 hours. A run that hangs is then noticed later, but `--parallel` keeps the others going.
- **Doubt**: It matters only for an input as large as `core-demo`.
- **Resolution**: Fixed with 90 minutes instead of 3 hours. The subagent was waiting for its last UI tests when it was stopped, so a little more time is enough.

### 1.3 A check of `setting-migration` can be read in two ways, and the others separate nothing

- **Kind**: Input
- **Location**: `inputs/setting-migration.md`, `## Checks`
- **Problem**: "Settings that are neither renamed nor moved behave as before" fails for 12 of 15 solutions when read strictly: 11 crash when several threads call `set` at the same time, and 6 keep the stored value when a new one cannot be encoded, which is an improvement. Every solution passes the 19 check tests, and only two fail another check. So the checks do not separate the options, although their numbers of problems differ clearly.
- **Suggestion**: Let the check allow a documented improvement and name the calls from several threads. Add a check that separates the options: a value that cannot be encoded does not bring back the old value, or the documentation states that it does. Keep the tests of `probe/MigrationCheckTests.swift` in `inputs/checks/`.
- **Doubt**: Options that do equally well are no reason to change an input. All six runs of `plain` and no other would fail the new check, so it favors the other options and repeats a problem that is counted already.
- **Resolution**: Fixed for the unclear check, and the tests are kept in `inputs/checks/`. The new check is rejected for the reason of the doubt.

### 1.4 One fresh review closes about a third of the gap to the pipeline

- **Kind**: Pipeline
- **Location**: `snap/docs/todo/ideas.md`, idea "Item size triage"
- **Problem**: The idea names only a plain session as a way without the pipeline. With one fresh review and its resolve, such a session had 10.7 instead of 13.0 serious and medium problems per run, for 1.68 instead of 0.92 USD. The pipeline had 6.3 for 12.77 USD. The help of the review is shown for `setting-migration` only.
- **Suggestion**: Add the path to the idea, with the numbers: a small item without the pipeline, a change of an API with one review, the pipeline where quality matters most.
- **Resolution**: Fixed by adding the evidence to the idea. Which change gets which path is decided when the idea becomes an item.

### 1.5 The options differ in the limits they tell, not in the limits they have

- **Kind**: Pipeline
- **Location**: `docs/questions.md`, "Is the pipeline better than a plain session?"
- **Problem**: When the limits count that the documentation tells as well, `plain`, `baseline` and `pipeline` have nearly the same number of them: 12.7, 12.8 and 13.0 for `scoped-override`, 20.5, 19.3 and 17.7 for `setting-migration`. So most of what the pipeline brings for 12 USD is that it finds limits and documents them. A cheaper step may reach that.
- **Suggestion**: Test a plain session that is asked to look for the limits of its change and to document them. `docs/questions.md` names it as the next experiment, so only the decision about it is open.
- **Resolution**: No further change. `docs/questions.md` names the experiment, and it is planned separately.

### 1.6 The fixes of a single review are not checked, and three of them do not hold

- **Kind**: Pipeline
- **Location**: a path with one review, see 1.4
- **Problem**: `scoped-override-7` and `-11` fixed a crash with a `deinit` after their review. Both fixes and their tests work in a debug build only. `setting-migration-1` solved a finding by copying the value of a setting that leaves iCloud, which caused three new problems (P17 to P19). The final messages say that nobody checked the fixes. In the pipeline, a check follows each resolve.
- **Suggestion**: Let the path of 1.4 end with a check of the fixes by the reviewer, limited to the changed parts.
- **Doubt**: It was not tested, and a check in a debug build would not have found the first two.
- **Resolution**: Rejected. No instruction describes the path yet, and the check would have missed two of the three cases.

### 1.7 A review rarely tries the change together with what exists

- **Kind**: Rules
- **Location**: `snap/docs/conventions/review.md`, `## Code`, "Correctness"
- **Repeats**: 1.13 of the [second experiment of 2026-12-24](../2026-12-24-setup-changes-no-plan-one-review/findings.md)
- **Problem**: The reviews of `baseline` found errors in the change itself, but nearly all missed what happens together with another function of the package: a `reset()` in the closure (left in 6 of 6 runs), an unrelated dependency for the main actor (6 of 6), a subscriber that writes back to the old key (5 of 6) and iCloud data that goes away (6 of 6). `pipeline` has the first in 1 of 3 runs and the third in 1 of 3, but the other two in 2 and 3 of 3.
- **Suggestion**: Extend the bullet: "wrong or incomplete behavior, also together with the existing functions of the package, …".
- **Doubt**: Whether a reviewer finds more with it was not tested. The earlier finding was about the Task stage and resolved in general terms, without naming kinds of use. New is that a review without the pipeline misses them as well.
- **Resolution**: Fixed with shorter words that fit any project: "also together with existing code".

### 1.8 The documentation is checked only against the limits that are already known

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/pipeline/stages/3-execution.md`, `## Approach`
- **Repeats**: 1.9 of [2026-12-26](../2026-12-26-reviews-and-effort/findings.md)
- **Problem**: The rule added for the earlier finding asks to state the limits, "also those that the task and the plan mention only in passing". In `scoped-override-9`, each of the five full reviews of Plan and Execution still found a limit that no document named. The run suggests that a check of the documentation starts from the behavior of the change and not from a list in the plan.
- **Suggestion**: Extend the rule of the approach: look for limits by using the change together with the existing functions, before the first review.
- **Doubt**: The user does not want the pipeline to become more formal. The later reviews found these limits, so the finished change has them documented.
- **Resolution**: Rejected. The reviews find these limits, and since finding 1.7 they check a change together with existing code. The next experiment tests a search for limits in a plain session first.

### 1.9 Tests that share global state crash in a second package

- **Kind**: Rules
- **Location**: `snap/docs/conventions/swift.md`, `## Testing`
- **Repeats**: 1.10 of the [second experiment of 2026-12-26](../2026-12-26-pipeline-or-plain/findings.md)
- **Problem**: The earlier finding was rejected, since only `snap-dependencies` has such tests. Now it happened in `snap-settings-service`: tests that post a notification to `NotificationCenter.default` reach the services of tests that run in parallel. In a stress test of `setting-migration-3` each of 4 runs crashed, and in `setting-migration-6` 14 of 40 runs crashed or failed. The first review of the plan of `-6` missed it. The finished tests of `setting-migration-4` and `-8` still have the race, and a single run passes. Two of the three runs of `pipeline` name it as a learning.
- **Suggestion**: Add to `## Testing`: "Tests run in parallel, so a test stays correct when others change global state, such as a posted notification, at the same time."
- **Resolution**: Fixed with a rule that such tests belong in one `.serialized` suite. It leaves out the example, which would hint at the input.

### 1.10 Tests pass although a condition lets too much through

- **Kind**: Pipeline
- **Location**: `snap/docs/conventions/swift.md`, `## Testing`
- **Repeats**: 1.8 of the [second experiment of 2026-12-26](../2026-12-26-pipeline-or-plain/findings.md)
- **Problem**: All three runs of `pipeline` for `setting-migration` had tests that passed when a change triggers every publisher instead of the affected ones (1.2 of `-3`, 3.1 of `-6` and 1.1 of `-9`). Removing a part, as `swift.md` and "Untested part" ask, does not show it, but replacing a condition by `true` does. In `scoped-override-6`, 4 of 11 findings of the Execution stage are parts that no test covers.
- **Suggestion**: Extend the rule in `swift.md`: tests fail "when any part of it is removed or a condition is left out".
- **Doubt**: The earlier finding was rejected, since the reviews find such tests. They did here as well.
- **Resolution**: Rejected. A condition is a part of the behavior, so the rule covers it, and a review of each run found the gap that way.

### 1.11 A test with `@testable import` does not notice a missing `public`

- **Kind**: Rules
- **Location**: `snap/docs/conventions/swift.md`, `## Testing`
- **Repeats**: 2.13 of the [second experiment of 2026-12-24](../2026-12-24-setup-changes-no-plan-one-review/findings.md)
- **Problem**: In `setting-migration-3`, all tests passed without `public` on the initializer an app needs. The review found it. The earlier finding left this rule out, since a single run supported it. This is a second one, in another package.
- **Suggestion**: Add: "Tests of public behavior use a plain `import`. A test uses `@testable` only when it needs an internal declaration."
- **Resolution**: Fixed with one shorter rule that gives the reason. The existing tests keep their imports for now.

### 1.12 A check left to the user does not say what to do

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/pipeline/stages/2-plan.md`, `### Document`, `## Verification`
- **Problem**: Two reviews of the plan of `setting-migration-9` and one of its handover found the same check on two devices incomplete. It would have failed with a correct change, and later could pass without checking anything. Its final version has the setup, the steps and the expected results. The other runs of `pipeline` leave a check in one sentence.
- **Suggestion**: Add that a check left to the user states the setup, the steps and the expected result.
- **Doubt**: One run reports it, and its reviews corrected the check.
- **Resolution**: Fixed in the Handover stage instead of the Plan stage, since the user reads the checks there.

### 1.13 Every demo project started with the private file in its target

- **Kind**: Rules
- **Location**: `snap/docs/suite/package-template.md`, `## Demo project`
- **Problem**: All three runs of `core-demo` added `config-private.xcconfig` with the team id to the target, so it is copied into the app. The template says to add only `Assets.xcassets` of the folder. The project file holds a list named `membershipExceptions`, which reads as if it excluded its files, but adds them when the folder is no member of the target. The review of `core-demo-1` found it, `core-demo-2` shipped it. The demo project of `snap-dependencies` has the same mistake.
- **Suggestion**: Add the reason and the pitfall to the step: a file listed in `membershipExceptions` is part of the target, and the private file must not be.
- **Resolution**: Fixed differently. The template keeps the assets in a folder of their own, `Resources`, so no file of `Project` is in the target. The demo project of `snap-dependencies` follows it.

### 1.14 Most solutions let concurrent calls of `set` crash

- **Kind**: Solutions
- **Location**: `snap-settings-service`, `SettingsService`
- **Problem**: 11 of 15 solutions remove released publishers on each `set`, so calls from several threads crash, which the start version survives. Nothing states whether the service can be used from several threads. The compiler prevents it in Swift 6, but not in an app in Swift 5 mode.
- **Suggestion**: Document in `AGENTS.md` and the README of the package from where the service can be used, or add an idea to decide it.
- **Resolution**: Added as the idea "Use from several threads" of `snap-settings-service`, since the answer affects the API.

### 1.15 Defects the runs found next to their change

- **Kind**: Side results
- **Location**: `snap-settings-service` and `snap-core`
- **Problem**: Not on the TODO list of the package on its `main`:
  - `AGENTS.md` of `snap-settings-service` says that `Setting<T>` is "intentionally not marked `public`" and never named by a consumer. It is in a `public extension`, and the README names it (`setting-migration-3`).
  - The build of `snap-settings-service` warns that the `@Entry` in `Environment.swift` creates its default value on each access. The idea "Suite check" of `snap/` mentions the warnings of the package only in general.
  - `set` of `snap-settings-service` removes the stored value when the new one cannot be encoded, such as an infinite `Double`. Every review of `baseline` led to keeping the stored value, for every setting.
  - The ideas of `snap-core` lack details that one run each reports and the evaluation did not test: on iOS, `EmptyNoSpaceView` takes a whole row when its `DisclosureGroup` is a row of a `Form`, some workarounds have no effect on iOS 26.5 either, and resizing the window on iPadOS closes a modal with `.automaticDevice` (`core-demo-3`). In a `Form`, tapping the label of `PickerTapable` does not open the menu (`core-demo-2`).
- **Suggestion**: Correct `AGENTS.md`, add the warning and the failed encoding to the ideas of `snap-settings-service`, and extend "Outdated workarounds" and the idea about `modalPresentation` of `snap-core`.
- **Resolution**: Fixed as suggested. The tap on the label of `PickerTapable` is left out, since the idea already says that it behaves like `Picker`.

### 1.16 A corrected row of `problems.md` loses its rating

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/scripts/problems.py`
- **Problem**: The id of a problem follows from its text and its runs, so a corrected run or word changes it, and the ratings have to be moved by hand. An input without rows also shows as 0.0 problems, which reads as a result.
- **Suggestion**: Let `table` report an input without rows. Leave the ids as they are.
- **Doubt**: The changed id is intended, so that a changed problem is rated again.
- **Resolution**: Rejected. The changed id is intended, and an input without rows can also mean that its runs have no problem.

### 1.17 Failed calls that repeat

- **Kind**: Pipeline
- **Location**: `skills/pipeline-experiment/scripts/experiment.py` and the prompt of an option
- **Repeats**: 1.5 of the [first experiment of 2026-12-24](../2026-12-24-without-plan-and-sonnet-reviews/findings.md)
- **Problem**: 209 calls failed. Most are builds and tests that fail on purpose. Others repeat: the main session of six runs of `baseline` looked for the file of `snap-pipeline-review` in the folder of the package, and 20 reads outside of the working directories were blocked in `core-demo`. The earlier finding was resolved by a sentence of `experiment.py` that names the folder of the skills, which did not prevent it.
- **Suggestion**: None for the reads, see the decision of 1.7 of [2026-12-26](../2026-12-26-reviews-and-effort/findings.md). For a prompt that names a skill, say that it is a skill to invoke and not a file.
- **Doubt**: No run failed because of one, and each cost seconds.
- **Resolution**: Rejected. The calls cost seconds, and `experiment.py` already names the folder of the files.

## Review 2

**Source**: a fresh subagent that compared the findings with the records and the output of `sources.py`
**Found**: 1 finding. The others corrected or extended findings of the first review.

### 2.1 A crash of a check test looked like a pass again

- **Kind**: Experiment
- **Location**: `docs/experiment-design.md`, `## Checking a run`
- **Repeats**: 2.4 of the [second experiment of 2026-12-26](../2026-12-26-pipeline-or-plain/findings.md)
- **Problem**: A script of the evaluation printed the wrong exit status, so the crash of `scoped-override-5` showed as "0 tests passed" and was first missed. The earlier finding was rejected as a mistake in a script of the session. It has now happened in two experiments in a row, on the only check of `scoped-override` that any run fails.
- **Suggestion**: Add that a check test counts as passed only when the output names the expected number of passed tests.
- **Resolution**: Fixed as suggested, since the script is written anew for each experiment.
