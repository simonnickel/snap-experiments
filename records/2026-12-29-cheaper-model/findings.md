# Findings: Cheaper Model

The findings of the experiment, from the learnings of its runs, their comparison and the evaluation. The kinds are those of Phase 4 of `pipeline-experiment`.

## Review 1

**Source**: the records of the runs and the comparison
**Found**: 15 findings, 7 of them of doubtful value
**Resolved**: 9 of 15 were fixed, among them a review criterion for statements the plan makes wrong, one definition of a problem and the cause of the failed demo builds. The others were rejected.

### 1.1 Sonnet for all stages leaves more problems

- **Kind**: Pipeline
- **Location**: `snap/docs/todo/ideas.md`, idea "Pipeline levels", and `snap/agents/workflow/pipeline/step-values.json`
- **Problem**: The idea leaves open which model each step of a level uses. With Sonnet in every step, the two larger inputs had 3.67 ± 1.35 more serious or medium problems per run for 33% less cost, and two of six runs failed a check. For the small fix, both runs had one medium problem, a gap in the tests, for 30% less.
- **Suggestion**: Keep `step-values.json` as it is on `main`, and add the numbers to the idea: Sonnet in all steps is no choice for the level Thorough. For a light level, it is open.
- **Resolution**: Fixed by adding the numbers to the idea. `step-values.json` stays as it is.

### 1.2 Sonnet for Task and Handover saves 12% and is not decided

- **Kind**: Pipeline
- **Location**: `snap/docs/todo/ideas.md`, ideas "Cheaper Handover" and "Pipeline levels"
- **Problem**: "Cheaper Handover" asks whether a cheaper model still finds useful learnings. With Sonnet in the Handover, 5 of 6 runs of `sonnet-task-handover` named learnings, but only 3 of 8 of `sonnet-all`, against 6 of 8 of `baseline`. The Handover cost 0.74 instead of 1.43 USD for the larger inputs. The finished changes had 1.33 ± 1.26 more serious or medium problems, with opposite directions for the two inputs. A Handover cannot cause a problem of the code, so a difference would come from the Task stage.
- **Suggestion**: Add the numbers to "Cheaper Handover", and that a Handover with Sonnet alone is not tested. `docs/questions.md` names it as an experiment.
- **Doubt**: The number of learnings says little about their use.
- **Resolution**: Fixed as suggested.

### 1.3 A release outside the lock works only in a debug build

- **Kind**: Rules
- **Location**: `snap/docs/conventions/swift.md`, `## Concurrency`
- **Repeats**: 1.21 of the [second experiment of 2026-12-24](../2026-12-24-setup-changes-no-plan-one-review/findings.md)
- **Problem**: `scoped-override-2` and `-8` knew that a value has to be released after the lock, planned it and tested it. They return it from `withLock` and discard it with `_ =`, and a release build crashes. For `-2`, keeping the value alive with `withExtendedLifetime` fixed it. For `-8`, the cause follows from the source. `-4`, `-6` and `-7` use the same pattern and pass, so whether it crashes depends on the optimizer. Earlier runs crashed the same way. A rule was rejected in 1.19 of [2026-12-26](../2026-12-26-reviews-and-effort/findings.md), since the lock only concerns `snap-dependencies`, whose item `release-outside-lock` covers it. New are only the two further runs, both with Sonnet.
- **Suggestion**: Keep the decision, since still only one file of the suite uses a lock. A rule would also reveal a part of how `scoped-override` is solved.
- **Resolution**: Rejected, as before. Only one file of the suite uses a lock, and the item `release-outside-lock` of `snap-dependencies` covers it.

### 1.4 Few runs test a release build

- **Kind**: Rules
- **Location**: `snap/docs/conventions/swift.md`, `## Testing`
- **Problem**: The commands of the runs show a release build only for `scoped-override-3` and `-9`. The two runs with the crash of 1.3 tested debug builds only, and so did the blind reviews of the evaluation. The check of the input found it, since `docs/inputs.md` asks for a release build.
- **Suggestion**: Add that a test of when a value is released also runs in a release build.
- **Doubt**: It matters for few changes, and the known case is covered.
- **Resolution**: Rejected. The item `release-outside-lock` of `snap-dependencies` requires both builds, and `docs/inputs.md` asks for a release build of the check. A rule would load in every project for a rare case.

### 1.5 A plan states that something cannot be tested without trying it

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/pipeline/stages/2-plan.md`, `## Review criteria`, "Unverified part"
- **Problem**: The plans of `flow-layout-3` and `-4`, both by Sonnet, say that tests cannot reach `sizeThatFits` and `placeSubviews`, and replace the test by reading the change. `flow-layout-1` and `-2` test them by rendering the layout. The criterion accepts it, since a part only counts as unverified when "neither by a check of `## Verification` nor when reading the change" anyone would notice. The later criterion "Untested part" did not lead to a finding either.
- **Suggestion**: Reading the change counts only for a part that a test cannot cover, and the plan states what was tried.
- **Doubt**: Seen only with Sonnet, in both runs of one input.
- **Resolution**: Rejected. Both plans considered rendering the layout and recorded why they decided against it, so they did not state it without trying. The criterion accepts reading the change on purpose, and `swift.md` asks for tests that fail when a part is removed.

### 1.6 A wrong statement of the task or the plan reaches the documentation

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/pipeline/stages/2-plan.md`, `## Review criteria`
- **Problem**: Three of nine runs of `setting-migration` stated that an old key can be dropped once no user updates from a version that used it, in the task of `-7` and the plans of `-6` and `-9`, all written by Opus. The plans decided not to copy values, which makes the statement wrong. No review of a plan noticed it. The Execution reviews found it in `-6` and `-7`, the latter only in the third one. In `-9` it is in the README, and following it resets the setting of users.
- **Suggestion**: Extend "Failing situation" or add a criterion: a statement the change is to document does not hold with the approach. `setting-migration-7` recommends the same.
- **Resolution**: Fixed with a criterion of its own, "Wrong statement", since "Failing situation" is about requirements.

### 1.7 Known problems are found only when someone looks for them

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/SKILL.md`, Phase 3
- **Problem**: Six of nine solutions of `setting-migration` recurse without end when a subscriber writes the old key. No review and no comparison named it. It was found because the session looked at the list of an earlier experiment with the same input.
- **Suggestion**: Let the comparison of an input also check the problems an earlier experiment with the same input counted, so the numbers of two experiments cover the same things.
- **Resolution**: Fixed. The session checks them when it confirms the problems, since the subagents do not read this repository.

### 1.8 Two documents define a problem differently

- **Kind**: Experiment
- **Location**: `docs/experiment-design.md`, `## Judging a result`
- **Problem**: "A problem that makes a check fail counts too, since the check does not show how many there are." The definition in `notes.md` of `pipeline-or-plain`, which the last plans link to, says that it does not count. The sentence is the fix of 1.8 of [2026-12-26](../2026-12-26-reviews-and-effort/findings.md), and the later plans deviated from it. Both ways gave the same answer here, but +3.67 or +4.00 for `sonnet-all`.
- **Suggestion**: Keep the decision and the sentence. Move the rest of the definition into `docs/experiment-design.md`, so the next plan links to it there instead of to a record.
- **Resolution**: Fixed as suggested. The section "Problems" also covers new documentation of older behavior and limits that only the TODO list names.

### 1.9 The result of one option depends on two rare problems

- **Kind**: Experiment
- **Location**: `docs/experiment-design.md`, `### Severity`
- **Problem**: Without the crash of concurrent `set` calls and the recursion of 1.7, `sonnet-task-handover` would be "enough" with +0.83 ± 1.42. Both need unusual code in the app, but are rated serious, like a loss of data in normal use. The levels do not consider how likely a situation is.
- **Suggestion**: Let the rater mark a problem that needs unusual code of the user, and state the result without those as well.
- **Doubt**: The levels leave out the likelihood on purpose, since raters judge it differently. The table "Other ways to count" already shows the effect.
- **Resolution**: Fixed differently. The answer says when a result depends on such problems, and the rater marks nothing, since raters would draw that line differently as well. The doubt has no source: neither the document nor its commit says that the levels leave out the likelihood on purpose.

### 1.10 Three rounds could not decide the option the user would like to use

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment-plan/SKILL.md`
- **Problem**: The simulation gave a chance of 25 to 51% for "not decided" with a real difference of 0 or 1, which is what happened. A saving of about 1.40 USD per run takes about 80 runs to pay for the 110 USD of two more rounds.
- **Suggestion**: Let a plan compare the cost of an experiment with what its best result saves, before the first run.
- **Resolution**: Rejected. The usage limits are usually not used up, so the cost of a run over night does not compare with a saving. The user keeps the 3 rounds.

### 1.11 The checks of `setting-migration` separate nothing again

- **Kind**: Input
- **Location**: `inputs/setting-migration.md`, `## Checks`
- **Repeats**: 1.3 of [2026-12-27](../2026-12-27-one-review/findings.md)
- **Problem**: All nine solutions pass every check, although they have 5 to 15 serious and medium problems. The problems that differ are limits the documentation does not tell. In `scoped-override`, only the release build of the check on `deinit` separates the options.
- **Suggestion**: No change. The checks show that a change works, and the problems how complete it is.
- **Doubt**: Options that do equally well are no reason to change an input.
- **Resolution**: Rejected for the reason of the doubt. The checks show that a change works, and the problems how complete it is.

### 1.12 The build of a demo project fails now and then in the sandbox of the runs

- **Kind**: Experiment
- **Location**: `skills/pipeline-experiment/scripts/experiment.py`, the script that runs `xcodebuild` for a run
- **Repeats**: 1.1 of [2026-12-27](../2026-12-27-one-review/findings.md)
- **Problem**: `actool` could not read the asset catalog in seven of nine runs of `setting-migration`. The same build passed at other times in `-5`, `-6`, `-7` and `-9`, and runs of the same round failed in the same minutes. `-2` and `-4` never failed. Some runs built without the catalog instead, and some first left the build to the user. Parallel runs may share a process that holds the sandbox of another run, which was not confirmed.
- **Suggestion**: Reproduce it with two builds at the same time, then keep the builds of parallel runs apart or let one wait for the other.
- **Resolution**: Fixed. The process is `ibtoold`, which Xcode keeps after a build and reuses for the next one, also when the builds do not run at the same time. The sandbox of a run no longer lets a build find it, so each build starts its own.

### 1.13 Ideas for the packages that `main` lacks

- **Kind**: Side results
- **Location**: `docs/todo/ideas.md` of `snap-settings-service` and `snap-style`
- **Problem**: The runs recorded ideas that are not on `main`:
  - `snap-settings-service`: `name` and `scope` of `StorageKey` are not public, so a custom store outside the package cannot derive a key to store a value under (`setting-migration-5` and `-7`). A setting cannot change its type without losing the value (`-3` and `-5`). `Value` keeps showing a value that was set without a store (`-3`).
  - `snap-style`: an item wider than the flow layout does not wrap, and proposing the reported width arranges the items differently (`flow-layout-3` and `-4`).
- **Suggestion**: Add them to the ideas of each package.
- **Resolution**: Fixed by adding the five ideas, each confirmed by a test.

### 1.14 The runs show the same designs and their costs again

- **Kind**: Solutions
- **Location**: `inputs/setting-migration.md` and `inputs/scoped-override.md`
- **Problem**: All nine runs of `setting-migration` read a list of old keys and copy nothing. In `scoped-override`, three keep the instances of other dependencies in the closure, and only they avoid the crash of a main actor dependency in it.
- **Suggestion**: Use both when the features are built: the approach of `scoped-override-9`, which has the fewest problems of the three, and the documentation of `setting-migration-7`, which tells the most limits.
- **Doubt**: Neither feature is planned right now.
- **Resolution**: Fixed differently. Each feature is an idea in its package that links to the comparison, since the input files describe the task and its checks. Later runs start from older commits, so they do not see the ideas.

### 1.15 Smaller gaps in the instructions named by single runs

- **Kind**: Rules
- **Location**: `snap/agents/workflow/pipeline/stages/` and `snap/docs/conventions/swift.md`
- **Problem**: Each was named by one or few runs:
  - A check that limits the diff of a file leaves no room for the documentation the Execution stage has to add (`flow-layout-1`).
  - The conditions of a limit were found one by one in three reviews instead of derived from the code at once (`flow-layout-1`).
  - The author of a plan does not name the check for each part of the approach, so two reviews found unverified parts (`scoped-override-1`).
  - A check that fails for a reason outside the change was left to the user before a narrower one was tried (`setting-migration-6`, and the reviews of `-5` and `-8`).
  - Whether a test fails without its behavior was checked by reading, and one did not (`setting-migration-5`).
  - A test of the isolation of a closure passes without the annotation when the closure is written in an isolated context (`scoped-override-2`).
- **Suggestion**: Change nothing for so few runs, and look for them in the next experiment.
- **Doubt**: Existing criteria cover the third and the fifth, and the others were seen once, apart from the fourth, which 1.12 causes.
- **Resolution**: Rejected. Existing rules cover the third and the fifth, 1.12 fixes the cause of the fourth, and the others were seen in one run each.

## Review 2

**Source**: a comparison of the findings with the records by a fresh subagent
**Found**: 6 findings, 3 of them of doubtful value. It also corrected facts of Review 1 and named the earlier decisions on 1.3, 1.8 and 1.13.
**Resolved**: 3 of 6 added numbers to a question and two ideas. The others were rejected or need no change.

### 2.1 Later reviews found nothing more often than before

- **Kind**: Pipeline
- **Location**: `docs/questions.md`, "How many reviews are worth their cost?"
- **Problem**: For the two larger inputs, 7 of 16 later full reviews of `baseline` found nothing, 5 of 17 of `sonnet-all` and 6 of 16 of `sonnet-task-handover`. In the experiment of 2026-12-27, none of 18 did for the same inputs. On the other side, the third Execution review of `setting-migration-7` found the loss of data of 1.6.
- **Suggestion**: Add it as evidence. The answer stays.
- **Resolution**: Fixed as suggested.

### 2.2 The review of the Handover again finds nothing serious

- **Kind**: Pipeline
- **Location**: `snap/docs/todo/ideas.md`, idea "Cheaper Handover"
- **Repeats**: 1.11 of [2026-12-26](../2026-12-26-reviews-and-effort/findings.md)
- **Problem**: The first Handover reviews of all 22 runs found nothing serious, 3 medium and 9 minor findings. The idea has 0, 2 and 10 for 12 runs. Two of the medium ones are checks for the user that do not work as described.
- **Suggestion**: Add the numbers to the idea, together with those of 1.2.
- **Resolution**: Fixed as suggested.

### 2.3 Trailing commas are found by a review in 8 of 22 runs

- **Kind**: Pipeline
- **Location**: `snap/docs/todo/ideas.md`, idea "Formatting check"
- **Problem**: Seven of nine runs of `scoped-override` and `flow-layout-3` left them out, although `formatting.md` was loaded. A tool finds them for almost no cost.
- **Suggestion**: Add the numbers to the idea, which already proposes to start with the trailing commas.
- **Resolution**: Fixed as suggested.

### 2.4 Unquoted patterns still fail in zsh

- **Kind**: Rules
- **Location**: `snap/agents/AGENTS-global.md`, `## Tools`
- **Repeats**: 2.7 of the [second experiment of 2026-12-26](../2026-12-26-pipeline-or-plain/findings.md)
- **Problem**: 20 calls failed with "no matches found" in 11 of 22 runs, against 6 calls in 3 of 26 runs before. Many are paths such as `docs/*.md`, while the example of the rule is an option.
- **Suggestion**: Add that a path with a pattern that may match nothing fails the same way.
- **Doubt**: Each costs one call.
- **Resolution**: Rejected. Only 4 of the 20 calls are a case of the rule, a pattern meant for the command. The others tried a path that matched no file, which costs one call and which quoting does not solve.

### 2.5 Tests again pass when a condition lets everything through

- **Kind**: Pipeline
- **Location**: `snap/docs/conventions/swift.md`, `## Testing`
- **Repeats**: 1.10 of [2026-12-27](../2026-12-27-one-review/findings.md)
- **Problem**: In five of nine runs of `setting-migration`, no test failed when a change triggered the publishers of unrelated settings. In four, the plan let simulated iCloud changes reach tests that run in parallel, although the rule on tests with shared state was loaded.
- **Suggestion**: Change nothing, since the reviews found all of them.
- **Doubt**: The earlier finding was rejected for this reason.
- **Resolution**: Rejected, as before. The reviews found all of them.

### 2.6 Sonnet does not commit the plan

- **Kind**: Rules
- **Location**: `snap/agents/skills/snap-pipeline-stage/SKILL.md`
- **Problem**: 1.2 of the [trial of Haiku](../2026-12-29-haiku-trial/findings.md) would change the prompt if Sonnet commits the document of the Plan stage as Haiku did. In the transcripts, the commits of subagents with Sonnet belong to the Execution stage only.
- **Suggestion**: Keep the prompt.
- **Doubt**: It confirms a decision and names no problem.
- **Resolution**: No change. Sonnet keeps to the rule, so the prompt stays as it is.
