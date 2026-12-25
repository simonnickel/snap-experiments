# Findings: Self-Review

## Review 1

- **Found**: 10

### 1.1 The option changes two things at once

- **Kind**: Experiment
- **Location**: `options.json`, `self-review`
- **Problem**: The option adds a self-review and new review criteria. The runs cost 2.36 USD more than `one-review`, of which the self-reviews themselves are less than half. Whether the criteria cause the rest, or bring a benefit without the self-review, stays open.
- **Suggestion**: Test the criteria alone and with the self-review as two options.
- **Resolution**: Rejected, since both parts were taken over and a separate test is not worth its cost now. Reconsider before one of them is removed.

### 1.2 Overlapping ranges are easy to reach

- **Kind**: Experiment
- **Location**: `notes.md`, `## Deciding results`
- **Problem**: The quality counts as kept when the ranges do not separate. With 4 runs each, that also holds for an option with a higher mean, as here. The rule can find a clear loss, but does not show that two options are equally good.
- **Suggestion**: Name the largest loss to accept before the runs, and state in the answer whether the runs could have shown it.
- **Resolution**: Fixed by a rule that the answer states what the number of runs could not show. Naming the largest loss to accept was left out, since such a limit would be arbitrary.

### 1.3 The self-review misses the same kinds of problems as the first version

- **Kind**: Pipeline
- **Location**: `snap/agents/skills/snap-pipeline-stage/SKILL.md` on `experiment/self-review`, `## Phase 1: Make`
- **Problem**: The fresh review still found 13 to 16 problems per run, although both use the same criteria. 19 of the 58 fall under one the option added. In `scoped-override-1`, four of the seven findings of the plan were of kinds the author had just reviewed for. In `-1` and `-4`, trailing commas were still missing.
- **Suggestion**: Keep the fresh review of each stage. Leave formatting to the idea "Formatting check" in `snap/docs/todo/ideas.md`.
- **Resolution**: Fixed. The self-review was added to the pipeline, and the fresh reviews keep their limits. Formatting is left to the idea.

### 1.4 Requirements contradict each other when situations are combined

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/pipeline/stages/1-task.md`, `## Approach`
- **Problem**: In all four runs, the review of the task found requirements that contradict each other, or a gap between them, for nested or overlapping closures, an override or a reset in the closure. The added criterion for an uncovered situation did not prevent it. `scoped-override-2` names it as a learning. It is the same problem as 1.13 of the last experiment.
- **Suggestion**: Ask in `## Approach` to check requirements on the same state against each other in combined situations, and to prefer one rule over one requirement per situation.
- **Resolution**: Fixed with the second part of the suggestion. The Task stage asks to prefer one rule that covers several situations over a requirement for each of them. A check of the requirements against each other was left out, since the authors already reviewed them for contradictions without finding these.

### 1.5 Trying out faulty variants finds gaps in the tests

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/pipeline/stages/3-execution.md`, `## Approach`
- **Problem**: `scoped-override-4` ran its tests against 17 faulty variants of the container. Two were not noticed, which led to two more tests. The review of the plan had not found these gaps. `swift.md` asks for tests that fail when a part is removed, but not to try it out.
- **Suggestion**: Ask for it in the Execution stage.
- **Doubt**: It can cost much for a change with many parts.
- **Resolution**: Fixed by the criterion "Untested part" of the Execution stage. The authors tried it out without being asked to, so it needs no instruction of its own.

### 1.6 Serialized suites still run in parallel with each other

- **Kind**: Solutions
- **Location**: `snap/docs/conventions/swift.md`, `## Testing`
- **Problem**: `.serialized` only covers its own suite. The first version of the README of `scoped-override-3` and `-4` left it out until a review noticed it, and the comparison tests of this experiment gave wrong results for the same reason at first.
- **Suggestion**: Add that suites that share global state are nested in one serialized suite.
- **Resolution**: Fixed in the README of `snap-dependencies`, which now says that `.serialized` only covers its own suite. No rule was added to `swift.md`, since only this package has shared state of this kind.

### 1.7 The end of a closure is only safe in an optimized build by chance

- **Kind**: Solutions
- **Location**: `scoped-override-1`, `-2` and `-4`, `Dependencies+Container.swift`
- **Problem**: They return the removed instances from the lock and discard them with `_ =`. In the existing functions, the same approach crashed in a release build. Here it did not in five situations, but nothing guarantees it.
- **Suggestion**: Mention it in the item on releasing instances outside of the lock in `snap-dependencies`, or keep it as a result.
- **Resolution**: Fixed. The item `release-outside-lock` of `snap-dependencies` describes the problem and how to keep the instances alive.

### 1.8 One run fixed dependencies of an optional type

- **Kind**: Side results
- **Location**: `scoped-override-4`, `State.instance(for:)`
- **Problem**: It checks that an instance is cached before casting it and has a test. The item `optional-dependencies` of `snap-dependencies` describes the same fix.
- **Suggestion**: Nothing to take over, since the item already holds the fix.
- **Resolution**: Rejected, since the item `optional-dependencies` of `snap-dependencies` already holds the fix.

### 1.9 The deciding results count problems without weighing them

- **Kind**: Experiment
- **Location**: `notes.md`, `## Deciding results`
- **Problem**: The number of findings hardly changes, since a review finds something in every version. A wrong comment counts as much as a crash, so the count said little about whether the self-review helps. Rating the findings and reading what the authors corrected showed more, but only afterwards. It is the same problem as 1.3 of the last experiment.
- **Suggestion**: Define serious, medium and minor problems before the runs, rate the findings without their origin and let the serious and medium ones decide.
- **Resolution**: Fixed. `docs/experiment-design.md` defines the three levels, and `severity.py` lets a subagent rate the findings without knowing their run. The example of a deciding result in the skill names the levels that count. Three ratings of the same findings differed, so a small difference is no result.

### 1.10 The fresh review of the handover finds no serious problem

- **Kind**: Pipeline
- **Location**: `snap/agents/skills/snap-pipeline-stage/SKILL.md`
- **Problem**: Over 12 runs of three options, the first review of the handover found no serious problem in any of three ratings and 1 to 5 medium ones of 17, mostly about inaccurate learnings. It takes about 6% of a run, without resolving and checking its findings.
- **Suggestion**: Try a self-review instead of the fresh review for this stage. Keep the fresh review of the plan, which found the most serious problems.
- **Doubt**: The ratings come from one input. One to three of the medium problems were found after a self-review, so it does not replace the review completely. A wrong summary misleads the user at the point where they decide about the change.
- **Resolution**: Rejected. The fresh review stays, since a wrong summary misleads the user when they decide about the change. Reconsider when the findings files of real items show only minor problems for this stage.
