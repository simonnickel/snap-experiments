# Findings: Pipeline or Plain Session

Each finding was checked against `main` of the repository it would change, including its TODO list, and against the findings of the earlier records.

## Review 1

- **Found**: 21

### 1.1 Problems with a common cause count as independent

- **Kind**: Experiment
- **Location**: `docs/experiment-design.md`, `## Judging a result`
- **Problem**: Four of five runs of `plain` chose the same design for `scoped-override`, and one of `baseline`. Six problems follow from it. With them, the difference is 4.4 ± 1.26 problems per run, without them 0.8 ± 0.73. The standard error treats the five runs as independent and each problem as one of its own, so the result looks more certain than it is.
- **Suggestion**: Ask the comparison to name the decision a group of problems follows from, and state the result also without each group.
- **Resolution**: Fixed in `## Comparing options`, which calls a result uncertain when it depends on a single decision. A result without each group of problems is not asked for.

### 1.2 Which part of the pipeline makes the difference is open

- **Kind**: Experiment
- **Location**: `docs/questions.md`
- **Problem**: The experiment compares two ends, a run for about 12 USD and one for about 1 USD. The pipeline differs by its documents, its stages, its self-review and its fresh reviews. A path in between could reach most of the result for a fraction of the cost. The idea "Item size triage" needs such a path, and nothing shows how it should look.
- **Suggestion**: Compare the pipeline with a plain session that gets one fresh review and resolves it, on `scoped-override`, `core-readme` and a new input. The new input also confirms the two wins of the pipeline, since the known ones favor it.
- **Resolution**: Fixed. `questions.md` names the path in between and its inputs as the next experiment.

### 1.3 More runs of the cheap option would have cost almost nothing

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment-plan/`
- **Problem**: The 14 runs of `plain` cost 12 of 154 USD and 2 to 6 minutes each. The plan guessed 2 to 4 USD per run and gave both options the same number of runs for two inputs. Five more runs of `plain` per input would have cost about 9 USD and made its mean more certain, such as how often it chooses the design of 1.1.
- **Suggestion**: When options differ much in cost, plan more runs of the cheap one. Use 0.6 to 1.1 USD per plain run for the next estimate.
- **Doubt**: The spread of `baseline` makes up most of the standard error, so more runs of `plain` alone help only a little.
- **Resolution**: Rejected. With 10 instead of 5 runs of `plain`, the standard error would only go from 1.23 to 1.08 for `scoped-override` and from 2.04 to 2.00 for `core-readme`.

### 1.4 The measures lack the time and the size of a plain session

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/scripts/evaluate.py`
- **Problem**: `measures.md` shows only the cost for the 14 runs of `plain`, since it reads the rest from `metrics.md`. The time came from the transcripts and the size from the branches, by scripts of the session. Lines of tests and of source are not told apart for either option.
- **Suggestion**: Read the time from the transcripts and the size from the bundle for every run, with the lines of tests apart. Do it once another experiment has a plain session, such as 1.2.
- **Resolution**: Rejected. Neither number decides anything: the time comes second and says the same as the cost, and no rule uses the size.

### 1.5 The rating and the count of the problems were written by hand again

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/scripts/`
- **Problem**: Building the shuffled list, reading the ratings and counting them by the rules and in other ways took scripts of the session. Finding 1.5 of [2026-12-26](../2026-12-26-reviews-and-effort/findings.md) left such a script out until another experiment needs it, which was the case here.
- **Suggestion**: Add a script that takes the problems with their solutions, writes the blind list and counts the ratings per run and option, with the difference, its standard error and the result without each run and each problem.
- **Resolution**: Rejected for now. Added as the idea "Count of the problems" to `docs/todo/ideas.md`, to be done before the next experiment that compares problems. The result without each run and each problem was left out, since it changed nothing here.

### 1.6 A small fix pays 14 times the cost for no better result

- **Kind**: Pipeline
- **Location**: `snap/docs/todo/ideas.md`, "Item size triage"
- **Problem**: For `flow-layout`, both options pass every check. The pipeline costs 8.33 instead of 0.61 USD and 27 instead of 2 minutes. 4 of 5 later reviews found nothing. The idea so far compares shorter pipelines, not a session without one.
- **Suggestion**: Add the result to the idea: `flow-layout` can skip the pipeline, `scoped-override` and `core-readme` should not. The criterion the idea suggests, whether the task leaves open how to reach the goal, fits these three inputs, which is too few to confirm it. Add the later reviews of 1.13 as well.
- **Resolution**: Fixed. The idea names a plain session as an option for a small item, with the result of the three inputs. The later reviews were left out, since they confirm what the idea already says.

### 1.7 Behavior that shows only in a running app reaches the finished README

- **Kind**: Pipeline
- **Location**: `snap/docs/todo/ideas.md`, "Preview checks"
- **Problem**: All five READMEs of `baseline` leave out that `onDismiss` is skipped for one style, three say that the style is kept while the modal is open, which is wrong, and none tells right when the content of an inspector appears. Up to three full reviews per stage did not find it. An app in a simulator shows all three within a minute. `core-readme-3` reports as a learning that no described way exists to check a tap or a modal, and `core-readme-7` left two claims of this kind to the user.
- **Suggestion**: Extend the idea to interaction and presentation, with a small app that logs what happens as an example, such as [readme-behavior.swift](probe/readme-behavior.swift).
- **Resolution**: Fixed. The idea "Preview checks" covers behavior that only a running app shows. It does not name the views, since a run could learn the answers of `core-readme` from it.

### 1.8 Planned tests pass without the behavior they cover

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/pipeline/stages/2-plan.md` and `3-execution.md`, `## Approach`
- **Repeats**: 2.5 of the [second experiment of 2026-12-24](../2026-12-24-setup-changes-no-plan-one-review/findings.md) and 1.5 of [2026-12-25](../2026-12-25-self-review/findings.md)
- **Problem**: Three of five runs of `scoped-override` report it as a learning. In `-1`, three of eight findings of the Plan stage are such tests, in `-5` four of six, and the second review still found two of them. In `-3`, two tests passed without the behavior, which showed only when the run broke 14 parts of the change one at a time. `swift.md` states the goal, but no stage asks to try it.
- **Suggestion**: Ask the Execution stage to break each part of the change once and to confirm that a test fails.
- **Doubt**: The earlier findings were resolved by the self-review and the criterion "Untested part" instead of a step of its own, and 1.19 of [2026-12-26](../2026-12-26-reviews-and-effort/findings.md) kept this. The reviews or the run itself found each case, so the finished changes do not have them. New is only that three of five runs still name it with the self-review in place.
- **Resolution**: Rejected. `swift.md` and the criterion "Untested part" cover it, and a review or the run itself found each case. A step for every part would make the stage longer and more formal.

### 1.9 A plan can name an approach that a convention rules out

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/pipeline/stages/2-plan.md`, `## Review criteria`
- **Problem**: The plan of `flow-layout-1` names a `GeometryReader`, while `swiftui.md` asks for `onGeometryChange`. No review of the plan noted it, and the Execution stage had to override the plan by a decision. The same run could not repeat a check of the plan, since the plan described a temporary change only by its effect.
- **Suggestion**: Name contradictions of a convention in the criterion "Prescribed detail".
- **Doubt**: One run, and the Execution stage corrected it.
- **Resolution**: Rejected. It happened in one run, the Execution stage corrected it, and the criterion "Prescribed detail" covers it.

### 1.10 No convention covers tests that share state or block a thread

- **Kind**: Rules
- **Location**: `snap/docs/conventions/swift.md`, `## Testing`
- **Problem**: `.serialized` covers only its own suite, so two such suites still run in parallel. `scoped-override-5` and `-7` report it as a learning, and both ship README samples that contradict the limit they document (P31). `scoped-override-9` reports a test that waits on a semaphore in a task and can time out on a machine with few cores.
- **Suggestion**: Add that tests which share global state belong in one serialized suite, or in suites nested in one.
- **Doubt**: Finding 1.19 of [2026-12-26](../2026-12-26-reviews-and-effort/findings.md) rejected it, since it only concerns `snap-dependencies`, whose README tells it on `main`. New are the wrong samples. The blocked thread was found in one run.
- **Resolution**: Rejected. Only `snap-dependencies` has such tests, and its README explains the limit. The two solutions with wrong samples stated the limit correctly, so a rule would not have helped.

### 1.11 No convention covers retroactive conformances

- **Kind**: Rules
- **Location**: `snap/docs/conventions/api-design.md`
- **Problem**: `snap-core` adds `Codable` to `Angle` and `UnitPoint`. SwiftUI has the same conformances from iOS 26 and macOS 26 with another format. An app that raises its deployment target can no longer read what it stored. `core-readme-5` and `-9` report the missing rule as a learning. Nine of ten READMEs do not tell the consequence. The conventions and the TODO list of `snap-core` do not mention it.
- **Suggestion**: Advise against conforming a type of another module to a protocol of another module in public API, and name a wrapper type as the alternative. `snap-dependencies` has the related idea "Simplify forwarding".
- **Resolution**: Rejected. The rule would load in every project for a rare case, which concerns three types of one package in the suite. The formats of `Angle` and `UnitPoint` are a defect to fix in `snap-core`, see 1.18.

### 1.12 The rule for workaround comments does not ask for the problem

- **Kind**: Rules
- **Location**: `snap/docs/conventions/code-comments.md`, `## Workarounds`
- **Problem**: The rule asks for the affected versions and the Feedback number, but not for the problem and how the code avoids it. `ReloadOnAppearModifier` does not name its problem, and `PickerTapable` does not say what its workaround is, so no README could describe them reliably. The item `comment-migration` plans to rewrite such comments, but only their format.
- **Suggestion**: Ask for the problem and the way around it in the rule, before the migration.
- **Resolution**: Fixed. The rule asks for the problem. How the code avoids it was left out, since the code shows it.

### 1.13 New numbers for ideas about the pipeline

- **Kind**: Pipeline
- **Location**: `snap/docs/todo/ideas.md`, "Findings not worth a fix" and "Models per step"
- **Problem**: The 12 runs of `baseline` rejected 0 of 173 findings. 12 of 34 later full reviews found nothing: 4 of 14 for `scoped-override`, 4 of 15 for `core-readme` and 4 of 5 for `flow-layout`. The full reviews made up 38 to 41% of the cost and cost more than making the change, for each input.
- **Suggestion**: Add the numbers to the ideas.
- **Resolution**: Rejected. The numbers confirm what the ideas already say and change nothing about them.

### 1.14 The line between a summary and reference detail is open

- **Kind**: Input
- **Location**: `inputs/core-readme.md`, `## Checks`, and `snap/docs/documentation.md`, the entry of `README.md` in `## Repository`
- **Problem**: Seven of ten READMEs fail the check "no API reference detail", since they go through all cases of `ModalPresentationStyle`. When only lists of parameters count, all pass. For a reader who has to choose a style, the cases are useful. `core-readme-7` reports as a learning that `documentation.md` does not say how detailed the summary of a package of utilities is. Finding 1.21 of [2026-12-26](../2026-12-26-reviews-and-effort/findings.md) settled the same learning in the check and kept the convention. New is that the check now separates the runs, 5 of 5 of `plain` and 2 of 5 of `baseline`, by a line the text does not draw.
- **Suggestion**: State in the check whether choices that a reader has to make, such as styles, count as reference detail.
- **Resolution**: Fixed by removing the check. How much detail helps a reader is a preference, not a fact that holds for any design. Without it, `plain` fails 2 instead of 3 checks per run and `baseline` 0.4 instead of 0.8, so the result holds.

### 1.15 A comma of the start commit fails the check of the writing style

- **Kind**: Input
- **Location**: `inputs/core-readme.md`, `## Checks`
- **Problem**: Six READMEs fail the check by one Oxford comma in the introduction that is already in the start commit. Three of them did not touch the sentence. The README is still on `main` with it.
- **Suggestion**: Limit the check to the text the change writes or edits, and correct the sentence in `snap-core`.
- **Resolution**: Fixed in the README and `AGENTS.md` of `snap-core`. The check stays, since a newer start commit does not have the comma.

### 1.16 The tested behavior covers only a part of the claims

- **Kind**: Input
- **Location**: `inputs/core-readme.md`, `## Checks`, the check about behavior
- **Problem**: The check links to five tested claims. The comparison found three more that most READMEs get wrong: `.automaticFixed` does not keep its style when the size class becomes compact, the content of an inspector appears before it opens, and SwiftUI has public conformances of its own from iOS 26. With them, all ten READMEs fail the check. So its result depends on which claims are listed.
- **Suggestion**: Link to the claims confirmed here as well, and state that the check covers only the listed claims. The others count as problems.
- **Resolution**: Fixed differently. The check covers only the listed claims, and any other wrong claim counts as a problem. The new claims were not added, since all ten READMEs would fail the check. A known defect the README does not mention does not count, see 2.1.

### 1.17 The runs show what a `TaskLocal` container brings and costs

- **Kind**: Solutions
- **Location**: `snap-dependencies/docs/todo/ideas.md`, "TaskLocal instead of overrides"
- **Problem**: Five solutions use one. It lets tests that use only the scoped override run in parallel and needs no handling of overlapping closures or running builds. In return, prepared state is missing in the closure, detached tasks and queues do not see the override, and an instance with a running task is never released unless the container ends with the closure. The idea names none of it.
- **Suggestion**: Add these points to the idea, with a link to [problems-scoped-override.md](problems-scoped-override.md#differences).
- **Resolution**: Fixed. The idea names the parallel tests, the code that does not see the override and the missing prepared instances. It hints at one way to solve `scoped-override`, so later runs of this input keep the start commit `859483d`.

### 1.18 Defects of `snap-core` that no TODO names

- **Kind**: Side results
- **Location**: `snap-core/docs/todo/ideas.md`
- **Problem**: The runs and the comparison confirmed defects that are missing on `main`:
  - The `Codable` conformances of `Angle` and `UnitPoint`, see 1.11.
  - `.automaticFixed` does not keep its style when the size class becomes compact, although its doc comment says so. The presenting view loses its state.
  - The content of an inspector appears before the modal opens, so its `onAppear` and `task` run early.
  - `ToggleTapable` keeps showing a value its binding rejects.
  - `ReloadOnAppearModifier` runs the `onAppear` of its content twice.
- **Suggestion**: Add them as ideas. The second and third fit the idea about `modalPresentation`, the fourth the item `toggle-tapable-workaround`.
- **Resolution**: Fixed. `Angle` and `UnitPoint` use the format of SwiftUI now. The others extend the ideas about `modalPresentation` and the missing FB numbers and the item `toggle-tapable-workaround`.

### 1.19 A plain session does not record the defects it finds

- **Kind**: Rules
- **Location**: `snap/agents/AGENTS-global.md`
- **Problem**: All five runs of `plain` for `core-readme` found the crash of `uppercasedFirstLetter`, and all five of `scoped-override` the missing context of `swift test`. They told it in the final message and did not add it to the TODO list. All five runs of `baseline` added the crash and three of five the test context, as the pipeline asks for work out of scope. When small changes skip the pipeline, this gets lost once the conversation is closed.
- **Suggestion**: Ask to propose an entry of the TODO list for a defect found outside of the change.
- **Doubt**: In a conversation, the user reads the message and can ask for the entry.
- **Resolution**: Rejected. The sessions named the defects in their final message, where the user can ask for an entry. A rule would add noise to every session. It is open again when plain sessions run without the user, such as for "Item size triage".

### 1.20 A plain session states unconfirmed behavior as a fact

- **Kind**: Rules
- **Location**: `snap/docs/documentation.md`, `## Adding and changing entries`
- **Problem**: The rule asks to confirm behavior by trying it out and to mark what cannot be confirmed. All sessions load it. The five READMEs of `plain` still state the effect of `PickerTapable` and `EmptyNoSpaceView` as facts, which is wrong, while the final messages say that the views were not run. Four of five runs of `baseline` mark the doubt. So the pipeline follows the rule more often, but not always: `core-readme-9` states both as facts as well, and three runs state that `.automaticFixed` keeps its style.
- **Suggestion**: Keep the rule. Take it as a reason to keep documentation that states behavior in the pipeline, and as a point a short path has to review.
- **Resolution**: Rejected. The rule is clear and stays as it is. Whether one fresh review makes a plain session follow it is a question of the next experiment, see 1.2.

### 1.21 A problem of the start commit separates the options

- **Kind**: Input
- **Location**: `inputs/flow-layout.md`
- **Problem**: When items fill the width exactly, rounding lets the layout measure and place different lines, with the same symptom as in the idea. Both runs of `baseline` remove it by sharing one calculation, three of four runs of `plain` keep it. By the rules it does not count. With it, the difference between the options would be clear if it were rated as medium. Finding 1.16 of the [second experiment of 2026-12-24](../2026-12-24-setup-changes-no-plan-one-review/findings.md) called it no useful check. New is that it separates the options.
- **Suggestion**: Name it in the input as a known problem of the start commit, so a comparison states it apart from the checks.
- **Doubt**: The idea does not ask for it, so a solution that keeps it is not wrong. `snap-style` has the idea "Rounding in the flow layout".
- **Resolution**: Rejected. The idea does not ask for it, `snap-style` has the idea "Rounding in the flow layout", and the input is not planned for the next experiment.

## Review 2

- **Source**: a fresh subagent that compared the findings with the record and the output of `sources.py`
- **Found**: 7

### 2.1 Runs disagree whether a README lists known defects

- **Kind**: Rules
- **Location**: `snap/docs/documentation.md`, the entry of `README.md` in `## Repository`
- **Problem**: The rule asks for "limitations that matter for the decision to use the package". `core-readme-1` and `-9` decided in their task that known defects are none, since the README would go out of date with each fix. `-3` and `-7` decided to state those that matter. The first two have 18 and 19 problems, the other three runs of `baseline` 9 to 12. So one decision explains most of the spread, and the count of this experiment punishes a reading that the rule allows. An untold crash or lost state still harms the reader.
- **Suggestion**: State in the rule whether a known defect counts, such as one that crashes or loses data. Finding 2.8 of [2026-12-26](../2026-12-26-reviews-and-effort/findings.md) set the general wording. New is that runs read it in opposite ways and that both have good reasons.
- **Resolution**: Rejected. The user does not consider known defects required in a README. The rule stays as it is. The result for `core-readme` holds without the rows of its table that are defects of the package: 2.0 instead of 4.4 problems per run, a difference of 2.4 ± 0.68. The session chose these rows itself, without a new rating.

### 2.2 Nearly every solution ships the same crash

- **Kind**: Solutions
- **Location**: `inputs/scoped-override.md`, `## Checks`
- **Problem**: In 9 of 10 solutions, an override of an unrelated dependency makes a main actor dependency that was already built crash when it is used off the main actor (P13). It was rated serious in each. Only a review of `scoped-override-7` found it, and its documentation tells it only for the time in the closure. The check about the main actor only asks whether such a dependency can be overridden. Two more problems are shared by 8 and 9 solutions (P25 and P9).
- **Suggestion**: Leave the idea as it is and add a check: an unrelated override does not make a dependency crash that worked before, or the documentation tells it.
- **Doubt**: With the check, the problem no longer counts as one, and most runs would fail it.
- **Resolution**: Rejected. Nearly every run would fail the check, so it separates no options, and the crash already counts as a serious problem of each solution.

### 2.3 The problems differed more between the runs than planned

- **Kind**: Experiment
- **Location**: `notes.md`, `### What the runs can show`
- **Problem**: The simulation used a standard deviation of 1.2 to 1.5 for `scoped-override` and 3 for `core-readme`. `baseline` had 2.0 and 4.4, `plain` 1.9 and 1.2. The chances to find a difference were too optimistic for `scoped-override`. The differences were large enough to show anyway.
- **Suggestion**: Use 2 for `scoped-override` and 4.5 for a pipeline run of `core-readme` in the next plan, such as the one of 1.2. A path in between leads to smaller differences, so it needs more runs or a larger effect.
- **Resolution**: Fixed. `questions.md` states the standard deviations, where a plan looks for the difference between identical runs.

### 2.4 A crash of a check test first looked like a pass

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/SKILL.md`, `## Phase 3: Compare`
- **Problem**: A script of the session read the wrong exit status for `scoped-override-10`, whose crash is the only failed check of this input. Only the missing number of passed tests showed it.
- **Suggestion**: Count a check test as passed only when the output names the expected number of passed tests.
- **Doubt**: It was a mistake of a script written for this session.
- **Resolution**: Rejected. The mistake was in a script of the session, not in the instructions, and `notes.md` describes it.

### 2.5 Plain sessions cannot build the demo project either

- **Kind**: Pipeline
- **Location**: `snap/docs/todo/ideas.md`, "Demo projects in a worktree"
- **Problem**: The demo project of `snap-dependencies` did not find its package in the worktree in `scoped-override-2`, `-4`, `-5` and `-8`. `-4` gave up, `-5` and `-8` built a copy. The idea names only pipeline runs.
- **Suggestion**: Add to the idea that every session in a worktree is affected.
- **Resolution**: Fixed. The idea names any session in a worktree. Of the four runs, `-2`, `-4` and `-8` are plain sessions and `-5` is a pipeline run.

### 2.6 Doc comments of `snap-core` are missing or wrong

- **Kind**: Side results
- **Location**: `snap-core/docs/todo/ideas.md`
- **Problem**: `core-readme-1`, `-3`, `-7` and `-9` recorded it as an idea, and `main` does not have it. The doc comment of `ScrollViewWith.init` still has the placeholder `<#content description#>`, and `Color.adjusted` and others have no doc comment. The README leaves such details to the doc comments.
- **Suggestion**: Add it as an idea.
- **Resolution**: Fixed. `snap-core` has the idea "Doc comments" now.

### 2.7 Failed calls despite existing rules

- **Kind**: Pipeline
- **Location**: `snap/agents/AGENTS-global.md`, `## Tools`, and `snap/agents/AGENTS-suite.md`, `## Workspace`
- **Problem**: 6 calls in 3 of 26 runs failed by a pattern without a match in zsh, against 49 in 27 of 32 runs before the rule. Finding 2.9 of the [second experiment of 2026-12-24](../2026-12-24-setup-changes-no-plan-one-review/findings.md) left it to later runs to show whether the rule helps. 8 calls in 7 runs used a scheme that does not exist, although `AGENTS-suite.md` explains the names. The start commit of `flow-layout` is older than the note about the scheme in `snap-style`.
- **Suggestion**: Keep both rules. The first one works, and the second one lacked the note only in this start commit.
- **Doubt**: Each failure costs one more call, so nothing has to change.
- **Resolution**: Rejected. Both rules stay as they are. The one about patterns works, and `AGENTS.md` of `snap-style` names its scheme now.
