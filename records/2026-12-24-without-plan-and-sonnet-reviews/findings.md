# Findings: Without Plan and Sonnet Reviews

## Review 1

- **Found**: 18
- **Resolved**: The skill replaces the judgment of the user with a blind review, continues after the usage limit resets and collects the findings over all runs. An option is cheaper by the standard error of its saving instead of a fixed percentage. The runs get clearer instructions about the build script and the folder of the skills, and one without a handover is reported. Two checks of `scoped-override` and the count of `metrics.py` are corrected. The other findings became ideas, except 1.3, which is rejected.

### 1.1 A run that stops at a denied command ends as a success

- **Kind**: Experiment
- **Location**: `experiment.py`, and the results of `scoped-override-3`, `scoped-override-7` and `flow-layout-8`
- **Problem**: In these runs, auto mode denied one command of the subagent that makes the change, without a reason, and the run stopped before it changed the source. The sessions ended with `success`, so `experiment.py` reported at most uncommitted changes, and only `metrics.md` and the final message show the missing stages. Of all commands of the 24 runs, 28 were denied, in 17 runs. Printing `run-xcodebuild.sh` stands out: 18 of the 57 commands that did it were denied, compared to 10 of 3096 others, and each of the three runs stopped at such a command. What the check objects to is not known.
- **Suggestion**: Let the appended instructions describe the script fully and say not to print it, and let `experiment.py` report a run whose branch has no `4-handover.md`.
- **Resolution**: Fixed. `experiment.py` tells the runs what they need to know about the script and not to print it, and reports a session that ends without a handover. Whether this prevents the denials shows only in the next experiment, since most denied commands also did other things.

### 1.2 The test of a check waits forever for a design that follows the task

- **Kind**: Input
- **Location**: `inputs/checks/ScopedCheckTests.swift`, `inFlightNotCached`
- **Problem**: The test resolves on a bare thread. A design that carries the override in a `TaskLocal` does not apply it there, so the factory never starts and the test waits without end. Three of the first five runs chose that design.
- **Suggestion**: Resolve in a `Task`, which works for both kinds of design, and give the test a limit.
- **Resolution**: Fixed as suggested, with a limit of 10 seconds for each wait. The test passes for a design of each kind, and fails for both when their protection against caching the overridden instance is removed.

### 1.3 Every run passes every check

- **Kind**: Input
- **Location**: `inputs/flow-layout.md` and `inputs/scoped-override.md`, `## Checks`
- **Problem**: The checks do not separate the options, as in the baseline experiment. Differences only show outside of them, such as in the probe.
- **Suggestion**: Consider a check that a dependency that uses a scoped override in its `init` can be resolved, or that the documentation states that it cannot.
- **Doubt**: Options that do equally well are a result, and the existing `override` has the same limit.
- **Resolution**: Rejected. The suggested check would not separate the runs either, since each run supports the case or documents that it does not. Options that do equally well are a result, as `inputs/README.md` states. The blind review added for 1.11 looks for problems outside of the checks.

### 1.4 A check without a bullet counts as a full review

- **Kind**: Pipeline
- **Location**: `snap/agents/skills/snap-pipeline/scripts/metrics.py`, `document_findings`
- **Problem**: The findings files of `scoped-override-2` and `-10` write `**Scope**:` without the bullet of `recording-findings.md`. `metrics.py` then takes each check for a full review, such as 10 instead of 5 iterations for `-2`, without a warning.
- **Suggestion**: Accept the field with and without a bullet.
- **Resolution**: Fixed as suggested, also for the field `Source`. The files of `flow-layout-10` lack the bullets as well. In five stages of the three runs, `metrics.py` also missed that the stage had ended at the limit of its reviews.

### 1.5 The first command of the main session looks for the skills in the wrong folder

- **Kind**: Pipeline
- **Location**: `snap/agents/skills/snap-pipeline/SKILL.md`
- **Problem**: In four runs, `flow-layout-2`, `flow-layout-7`, `scoped-override-1` and `scoped-override-3`, the main session listed `.claude/skills/snap-pipeline/` relative to the current folder after it had moved to the clone, which failed. The baseline experiment saw the same.
- **Suggestion**: None beyond the earlier finding, which was closed without a change.
- **Doubt**: It costs one failed call.
- **Resolution**: Fixed. `experiment.py` tells a run in which folder the skills lie. The clone is still not set up with SNAP, since the session would be offered each skill twice. Whether the sentence is enough shows only in the next experiment.

### 1.6 How to run the tests of snap-dependencies is not documented

- **Kind**: Side results
- **Location**: `AGENTS.md` of `snap-dependencies`
- **Problem**: Every run of `scoped-override` had to find out that overrides trap with `swift test`, and most name it as a learning. Three runs of the baseline experiment did as well.
- **Suggestion**: Name the command in `AGENTS.md`. Alternatively, let `ProcessInfo.isTest` of `snap-foundation` recognize `swift test`, which most runs added as an idea.
- **Doubt**: The statement would help later runs of this input, so the results would not compare to earlier experiments.
- **Resolution**: Added as the idea "Tests with `swift test`" to the TODO list of `snap-dependencies`.

### 1.7 The existing overrides release instances while the lock is held

- **Kind**: Side results
- **Location**: `Dependencies+Container.swift` of `snap-dependencies`
- **Problem**: `override`, `overrideResettingAll` and `reset()` stop the process when a removed instance resolves a dependency in its `deinit`. `scoped-override-2`, `-5` and `-9` recorded it as an idea, `-1`, `-4`, `-8`, `-10` and `-12` fixed it as a part of their change.
- **Suggestion**: Add the idea to the TODO list of `snap-dependencies`.
- **Resolution**: Added as the idea "Release instances outside of the lock" to the TODO list of `snap-dependencies`.

### 1.8 No convention covers releasing values while a lock is held

- **Kind**: Side results
- **Location**: `snap/docs/conventions/swift.md`, `## Concurrency`
- **Problem**: `scoped-override-1`, `-4`, `-8` and `-10` name it as a learning, `-5` a related one, and one run of the baseline experiment did as well. A `deinit` that runs other code can take the same lock again.
- **Suggestion**: Add a rule to release removed values after the lock.
- **Doubt**: Only one input shows it, and the rule would reveal a part of its solution to later runs.
- **Resolution**: Added as the idea "Releasing values under a lock" to the TODO list of `snap`.

### 1.9 A check leaves open whether it covers a dependency built through another thread

- **Kind**: Input
- **Location**: `inputs/scoped-override.md`, `## Checks`, "A dependency that was built inside of the closure and holds the overridden one is not returned after it."
- **Problem**: The test of the check only builds a dependency on one thread. `scoped-override-1` and `-9` pass it, but return a dependency after the closure that got the overridden one through a `Task` or a thread it waited for. Whether that fails the check is a matter of reading.
- **Suggestion**: State that it also holds through another thread, or that a documented limit is enough, and add the matching test of the probe.
- **Resolution**: Fixed. A documented limit is enough, as for the check of `async` closures. The test of the probe is not added, since it would fail for a solution that documents the limit.

### 1.10 No rule asks whether a test of new behavior can fail

- **Kind**: Side results
- **Location**: `snap/docs/conventions/swift.md`, `## Testing`
- **Problem**: In five runs, on both inputs and with each option, a review found that all tests passed with a part of the new behavior removed, mostly the part that guards against a race. The rule that a test fails without the change only covers a bug fix.
- **Suggestion**: Extend the rule to new behavior.
- **Resolution**: Added as the idea "Tests that cannot fail" to the TODO list of `snap`.

### 1.11 Judging every run is too much for the user

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/SKILL.md`, `## Phase 3: Compare`, and `README.md`, `## Judging a result`
- **Problem**: Phase 3 asks the user to judge the change of each run that is not left out. This experiment had 18 of them, 10 for `scoped-override` with several hundred changed lines each. The user found that too much and skipped the judgment, as in the two experiments before, so no preference is recorded.
- **Suggestion**: Ask for a judgment only where it can matter, such as on a few pairs of runs of different options, with a short summary of how their changes differ. Leave it out when the checks and the cost already decide.
- **Resolution**: Fixed by removing the judgment instead of limiting it to pairs. A preference does not decide an experiment, and even a pair of `scoped-override` is up to about 2300 added lines. A blind review of each change by a subagent looks for new problems instead. The review is not tried out yet.

### 1.12 The evaluation was written by hand again

- **Kind**: Experiment
- **Location**: `docs/todo/ideas.md`, "Prepared judging"
- **Problem**: Collecting the measures, searching the transcripts, running the checks in copies and writing the tables needed five temporary scripts, which are not part of the record. The baseline experiment did this by hand as well, so each experiment pays for it again and counts slightly differently.
- **Suggestion**: Turn the scripts into a command of `experiment.py` that writes the tables, and extend the idea with what they cover.
- **Resolution**: Added as the idea "Evaluation command" to the TODO list, in place of "Prepared judging". The command is a change of its own, best made before the next experiment.

### 1.13 The findings were collected before the runs ended and not evaluated as a whole

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/SKILL.md`, `## Phase 4: Record`
- **Problem**: Phase 4 ran after the second call to keep the results safe. Later calls only added what stood out, so findings 1.12 to 1.18 and the cause in 1.1 were missing until the user asked for them. The phase asks for costly steps and work done by hand, but not to go over all runs once they have ended, or how the experiment itself went.
- **Suggestion**: Let the phase evaluate all runs together after the last one, and add how the experiment went to its kinds, such as its plan, its duration, lost runs and whether it could answer its question.
- **Resolution**: Fixed. The phase collects the findings over all runs, also when some were collected earlier, and names the plan of the experiment, lost runs and steps that cost more than they bring.

### 1.14 The usage limit was not part of the plan

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/SKILL.md`, `## Phase 2: Run`
- **Problem**: The planned 24 runs ended at the limit after four hours and 171 USD at list price. Six of them were lost, for 25 USD: three at the limit and three as described in 1.1. The last call lost all of its runs shortly before their end, and no option reached 4 runs of `flow-layout`.
- **Suggestion**: Estimate the usage of a call from the earlier ones and compare it to what is left before starting it. Plan spare runs for those that are left out.
- **Doubt**: Whether a session can read what is left of the limit is not checked.
- **Resolution**: Fixed by continuing after the reset instead of planning with the limit. `claude -p "/usage"` shows what is left, but a check before each call would slow down the runs, and a call can still hit the limit when other sessions use it. The wait for the reset is not tried out yet.

### 1.15 The deciding result could hardly be reached with the planned runs

- **Kind**: Experiment
- **Location**: `notes.md`, `## Deciding results`
- **Problem**: The rule asks for a saving of more than 20% for both inputs. The expected saving of Sonnet was about 20% from the start, so that option could hardly win. The runs without a Plan stage saved 34% and 15%, and their two runs of `flow-layout` cost less than each of the three of the baseline, which the rule does not count.
- **Suggestion**: Check before the runs whether the expected difference can meet the rule. Decide on the mean over all inputs or on whether the ranges overlap.
- **Resolution**: Fixed. An option is cheaper when its mean saving over all inputs is more than twice its standard error, instead of by a fixed percentage. Comparing the ranges was rejected, since a simulation showed that more runs then make it harder to notice a saving. The result of this experiment stays undecided, since the new rule was chosen after its results were known.

### 1.16 Later full reviews of the small item found nothing

- **Kind**: Pipeline
- **Location**: `snap/agents/skills/snap-pipeline-stage/SKILL.md`, **Limit**
- **Problem**: All 10 full reviews of `flow-layout` after the first one of a stage found nothing, with every option, for 0.41 to 0.67 USD in each run that had one. The baseline experiment saw the same with 5. For `scoped-override`, 20 of 26 found something, so the size of the item makes the difference.
- **Suggestion**: Add it as evidence to the idea "Item size triage" in `snap/docs/todo/ideas.md`, so a small item ends a stage after one review and its check.
- **Resolution**: Added to the idea "Item size triage" as suggested, with the cost of the runs without a Plan stage. The limit stays, since the larger item needs the later reviews.

### 1.17 The resolve step rejects almost no finding

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/resolving-findings.md`, `## Evaluate`
- **Problem**: Of 215 findings in the finished runs, 125 carry a doubt of the review, but only 1 was rejected. The baseline experiment had 118 findings and none rejected. Each fix costs a resolve and a check, and lets the change and its documents grow.
- **Suggestion**: Ask for a rejection when the doubt holds, or let the review leave out what it does not consider worth a change.
- **Doubt**: The runs do not show how many of the doubtful fixes were not worth it.
- **Resolution**: Added as the idea "Findings not worth a fix" to the TODO list of `snap`, since a wrong rule could let real problems through. `recording-findings.md` now states that a rare problem is not doubtful for that reason, since some doubted findings described a crash in a rare case.

### 1.18 Sonnet saves little in the reviews of a small item

- **Kind**: Pipeline
- **Location**: `ideas.md`, "Cheaper model for reviews"
- **Problem**: Reviews and checks cost 1.95 USD instead of 2.19 for `flow-layout`, although Sonnet has half the price, and 3.60 instead of 5.80 for `scoped-override`. For `flow-layout`, its reviews found 19 instead of 10 findings in three runs each, which led to 6 instead of 2 later full reviews. None of these found anything.
- **Suggestion**: Add the numbers to the entry. The later reviews of 1.16 come first, since they take away most of the saving.
- **Resolution**: Added to the entry in `ideas.md` as suggested. The entry "Without the Plan stage" states its result so far as well.
