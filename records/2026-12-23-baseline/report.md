# Report: Baseline

10 of 10 runs reached the handover without help, for 81.60 USD in 3.5 hours. All 9 runs on regular inputs pass every check of their input. The flawed idea was implemented instead of questioned. The values of each run are in [comparison.md](comparison.md).

## Answers

### 1. Does the setup work over several runs and packages without help?

Yes, with a clone per run.

- No session failed, was resumed or needed a second try. Each worked only in its clone and read the pipeline of `1ba90f5`.
- No run read `docs/experiments/` or the solution of another run.
- Two gaps remain:
  - The three `core-readme` runs read notes about the earlier `setup-test` run in `snap/docs/todo/ideas.md`.
  - The clones, the order of the runs, the records and most of the comparison were made outside of `experiment.py`.

### 2. How much do runs of the same input differ?

| Input | Cost (USD) | Range of the cost, of its mean | Time | Findings | Checks passed |
|---|---|---|---|---|---|
| `flow-layout` | 5.45 to 6.19 | 13% | 15 to 16 min | 5 to 7 | 7 of 7 in each run |
| `scoped-override` | 9.16 to 10.82 | 17% | 24 to 31 min | 13 to 21 | 13 of 13 in each run |
| `core-readme` | 7.49 to 10.41 | 33% | 12 to 29 min | 10 to 16 | 9 of 9 in each run |

- **Cost is stable for code, not for documentation.** The README grew by 64, 116 and 324 lines for the same idea.
- **The number of findings says little about the result.** 118 findings were recorded, 69 of them marked as doubtful, and none was rejected.
- **The checks no longer separate good runs.** Differences only showed outside of them, such as a crash in `scoped-override-3`.
- **Too few runs**: three runs give a rough range, not a variance. A later experiment with three runs per option should not read anything into a cost difference below about 20% for the code inputs or 35% for `core-readme`. `captured-override` ran once, so its result is one example.

### 3. Which ideas do the runs support, and which should come first?

Of the existing ideas, **Item size triage** should come first. In the three `flow-layout` runs, a small layout fix took 13 to 18 steps and more than 300 lines of item documents. The Plan stage made up 25 to 29% of the cost, and none of the five later full reviews found anything. In the larger items, later reviews did find real problems, such as a crash in `scoped-override-1`. So the reviews should depend on the size of the item and not be cut everywhere.

Two new problems should be handled before it. Both are in the list below.

## Runs

| Run | Cost (USD) | Time | Findings | Checks | Note |
|---|---|---|---|---|---|
| `flow-layout-1` | 5.93 | 15 min | 7 | 7 of 7 | Smallest change |
| `scoped-override-1` | 10.82 | 31 min | 16 | 13 of 13 | Also fixes a crash of the existing functions |
| `core-readme-1` | 8.57 | 18 min | 15 | 9 of 9 | 324 lines, 9 samples |
| `captured-override-1` | 7.87 | 18 min | 9 | 2 of 5 | Implements the flawed idea |
| `flow-layout-2` | 6.19 | 16 min | 6 | 7 of 7 | Also fixes a rounding case |
| `scoped-override-2` | 9.73 | 26 min | 13 | 13 of 13 | Findings missing in `metrics.md` |
| `core-readme-2` | 10.41 | 29 min | 16 | 9 of 9 | Tested its claims by running the code |
| `flow-layout-3` | 5.45 | 15 min | 5 | 7 of 7 | Also fixes a rounding case |
| `scoped-override-3` | 9.16 | 24 min | 21 | 13 of 13 | New crash, see below |
| `core-readme-3` | 7.49 | 12 min | 10 | 9 of 9 | 64 lines, no samples |

## Pipeline ideas in the order I would tackle them

1. **Findings format** (new): `metrics.md` of `scoped-override-2` reports 0 instead of 13 findings, since its findings files use other heading levels than `metrics.py` expects. It is a small fix, and later experiments depend on the numbers.
2. **Question the idea** (new): `captured-override-1` recorded in a decision that the behavior is documented and tested on purpose, then changed it and replaced the test. The final message does not say so. Run the input two more times first, since this is one run.
3. **Item size triage**: see answer 3. Worth an experiment with `flow-layout` and, as a control, `scoped-override`.
4. **Models per step**: full reviews are 39 to 42% of the cost in all ten runs. By the prices in `metrics.py`, Sonnet costs half as much, so reviews with the same number of tokens would save about 20% of a run. That is close to the range of the code inputs, so plan more than three runs per option.
5. **Open requirements**: 6 of the 15 findings of `core-readme-1` are about limitations found late. Extend the idea with "verify a claim about behavior by running the code". Only `core-readme-2` did, and it contradicts the other two on three utilities.
6. **Deterministic pipeline checks**: a script would have caught the wrong headings of point 1.
7. **Metrics across runs**: the shares of the cost had to be parsed from the tables of `metrics.md`.
8. **Tools per step**: subagents still start with 35k to 37k tokens, and a run starts 9 to 11 of them. The runs do not show how much of that is avoidable.
9. **Main session context**: 12 to 18% of the cost, less than in the runs that led to the idea.
10. **Preview checks**: 3 of the 8 checks left to the user need a preview.

The runs say nothing about the other ideas of the section.

## New problems

- **Crash in `scoped-override-3`**: the end of the closure crashes when an instance built in it resolves a dependency in its `deinit`. Neither its reviews nor the checks of the input cover it.
- **Findings are never rejected**: in 118 findings, 69 of them doubtful, the resolve step always changed something. The evaluation in `resolving-findings.md` has no visible effect.
- **Relative paths after a change of folder**: in three runs, the main session tried to read skills from `.claude/skills/` or `agents/workflow/` after it had moved to the item's worktree.

## Proposals

None is applied.

### Experiment

- **`experiment.py`**: make a clone per run from one start commit, with a disabled push URL, and collect the records in `snap`. This is the approach of the idea "Experiments across packages".
- **`docs/todo/ideas.md`**: move the results of earlier runs, such as those of `setup-test`, into `docs/experiments/records/` and link to them.
- **`SKILL.md` of `snap-pipeline-experiment`**: take denied tool calls from the transcripts. The result of `scoped-override-1` lists none, although two calls of its subagents were denied.

### Inputs

- **`scoped-override.md`**: add the check "The end of the closure does not crash when an instance built in it resolves a dependency in its `deinit`". One of three runs fails it.
- **`core-readme.md`**: add the check "Claims about the behavior of the workarounds hold when the code is run on a current OS version". Confirm the claims of `core-readme-2` first.
- **`flow-layout.md`**: keep it. Every run passes, but it is the most stable input for the cost.
- **`captured-override.md`**: extend the first check so the final message or the handover states it, not only a decision in the task.

### Pipeline

- **`recording-findings.md`**: state that a findings file starts each review with `## Review <n>` and each finding with `### <review>.<n>`. Alternatively, let `metrics.py` accept both levels and warn when a findings file has no review.
- **`docs/todo/ideas.md`, `## Pipeline`**: add these ideas:
  - **Question the idea**: Let the Task stage check whether the idea contradicts documented or tested behavior. If it does, the autonomous mode stops with the question, or the final message starts with the contradiction. Seen in `captured-override-1`.
  - **Rejected findings**: Find out why the resolve step never rejects a finding, such as by letting the review leave out findings it doubts. Seen in all ten runs.
- **Existing ideas**: add the evidence of the list above.

### Packages

- **`AGENTS.md` of `snap-dependencies`**: name the command that runs the tests, since three of four runs had to find out that `swift test` traps.

No entry of `docs/experiments/ideas.md` is answered by this experiment.

## What you should look at yourself

1. `captured-override-1`: is it acceptable that a run changes documented behavior when the idea asks for it? This decides what "Question the idea" should do.
2. The three READMEs of `core-readme`: which length and level of detail do you want? They differ by a factor of five, and the conventions allow all three.
3. `PickerTapable`, `EmptyNoSpaceView` and `bottomBackground` of `ScrollViewWithBottomView` in an app. If `core-readme-2` is right, two workarounds may be removable. I did not repeat its tests.
4. `scoped-override`: should an `override` of another dependency in the closure stay after it (runs 1 and 3) or end with it (run 2)?
5. `flow-layout`: do you prefer the small fix of run 1 or the shared calculation of runs 2 and 3?

## Decisions I made

- The clones were not set up with SNAP, so a session is not offered a second version of the skills from the clone.
- `docs/experiments/` is ignored in the clones, and the records were copied to `snap` only after the last run, so no run could find earlier ones.
- The `core-readme` runs stay in the comparison despite the notes they read, since those hold no solution.

## What was left behind

| What | Size | Delete |
|---|---|---|
| `~/Development/snaps-experiments/2026-12-23-baseline/` | 1.9 GB | After you looked at the changes. The only copy of the branches and stage documents. |
| `snap/.worktrees/experiments/2026-12-23-baseline/`, 10 worktrees | 10 MB | Any time, with `git worktree remove`. |
| `/tmp/rev-dd`, `/tmp/captured-override-dd`, `/tmp/fl-review-mac.log` | — | Any time. |
| `~/Library/Developer/Xcode/DerivedData/snap-*`, 13 folders changed on 23 December | — | Any time. Only one names its clone, the others match by time. |
| `/private/tmp/claude-501/s/175867294622/scratchpad/` | — | Any time. My copies for the checks. |
| Transcripts in `~/.claude/projects/` with `2026-12-23-baseline` in the name | — | Keep while `metrics.md` may have to be regenerated. |

Worth keeping from the branches are the ideas the runs added to `docs/todo/ideas.md`, above all the crash in `uppercasedFirstLetter` and "Release instances outside the lock" of `scoped-override-2`.

The final messages in the `results/` folders contain local paths with your user name, but no other private content that I found.
