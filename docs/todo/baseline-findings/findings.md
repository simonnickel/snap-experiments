# Findings: Baseline

The working list of what to change after the experiment, from [report.md](../../../records/2026-12-23-baseline/report.md) and the discussion of it. The evidence and the proposed fixes of the first entries are in the report.

## Experiment

- **E1 Clones and records**: Applied. `experiment.py` creates a clone per run and writes its record into this repository. The clone holds only the start commit with its history and has no remote. One experiment can hold inputs of several packages. Tested with a full run, see E8.
- **E2 Leaked results**: Applied. The results are in `records/` of this repository, and `docs/experiments.md` in `snap` states why. The `core-readme` runs read the notes about `setup-test` in `docs/todo/ideas.md`.
- **E3 Checks**: The checks of the inputs no longer separate good runs, and miss the crash in `scoped-override-3`. Applied in part, see I4.
- **E4 Cost threshold**: Applied. `### Definition of an idea` of `inputs/README.md` states the measured ranges. With three runs per option, a cost difference below about 20% for the code inputs or 35% for `core-readme` says nothing.
- **E5 Denied tool calls**: The result of a run can lack denied calls of its subagents. Needs no change, since `metrics.md` counts them as failed calls. What the sandbox denies within a successful command is part of the idea "Prepared judging" in the [TODO list](../ideas.md).

## Pipeline

- **P1 Findings format**: Applied. `metrics.py` missed findings when a findings file used other heading levels. `recording-findings.md` now shows the headings of a findings file, and the script accepts both levels and warns when it finds no review.
- **P2 Question the idea**: `captured-override-1` changed behavior that is documented on purpose, without saying so in its final message. Seen in one run. Applied. The summary of the handover names intended behavior that the change reverses, and the final message shows the summary. A run does not stop for it.
- **P3 Item size triage**: A small item takes as many steps as a large one, and its later full reviews found nothing. Covered by the idea "Item size triage" in the TODO list of `snap`, which the experiment "Without the Plan stage" in [ideas.md](../../../ideas.md) decides.
- **P4 Models per step**: Full reviews are 39 to 42% of the cost and could run on a cheaper model. Covered by the idea "Models per step" in the TODO list of `snap`, which the experiment "Cheaper model for reviews" in [ideas.md](../../../ideas.md) decides.
- **P5 Verify claims**: Only `core-readme-2` tested its claims by running the code, and it contradicts the other two runs. Applied. `documentation.md` asks to confirm how something behaves before documenting it.
- **P6 Rejected findings**: None of the 118 findings was rejected, although 69 were marked as doubtful. Needs no change. The resolutions weigh the doubts, and four of the doubtful findings are about crashes or hangs, which a review that leaves out doubtful findings would have hidden.
- **P7 Relative paths**: In three runs, the main session looked for skills in the wrong folder after moving to the worktree. Needs no change. It cost one failed call per run and comes from the clone of a run, which is not set up with SNAP.

## From the discussion

- **E6 Parallel runs**: The runs took 3.5 hours one after the other, while the longest took 31 minutes. Applied. `experiment.py` starts several `claude -p` sessions at once with `--parallel`, and the skill uses three.
  - Each run needs a clone of its own (E1) and a temporary folder of its own. Five paths directly in `/tmp`, such as `/tmp/r.py`, were used by two or three runs each, so parallel runs could overwrite each other's scripts. Both exist since E1 and E8.
  - The time of a run is then only comparable between runs with the same load, so options are mixed within a batch.
  - Three runs of the tests of `snap-dependencies` at once work on one simulator and took no longer than one.
  - After two failed sessions, the script starts no further run.
  - Open: whether the usage limit and the memory allow three full runs at once, which the next experiment shows.
- **E7 Repository for experiments**: Move the experiments out of `snap` into a public repository of their own, `snap-experiments`. Applied.
  - It holds the inputs, the ideas for experiments, the records and the skill with `experiment.py`. What a record keeps is decided in E9.
  - `snap` keeps the pipeline, `metrics.py` and the ideas for improving the pipeline. Results of runs, such as those of `setup-test`, move out of its `docs/todo/ideas.md` (E2).
  - It is public, since its content was already public or holds nothing private, and a private repository needs extra handling. A run can reach it on GitHub, so its transcript is checked for that as well.
  - The clones of the runs stay outside of it, so a run does not find the records in a parent folder.
  - `experiment.py` finds `snap/` through the links of `snap-setup-project`.
  - The baseline is its first full record.
  - Experiments start only in a session of `snap-experiments`. `snap` offers no skill for it, since its skills are offered to the runs as well. A short `docs/experiments.md` in `snap` names the repository, not `AGENTS.md`, which every run loads.
  - The skill can prepare the change to test. It writes the question and the deciding result first, makes the change on a branch `experiment/<label of its option>` in a worktree of `snap` and names the commit in the option. The branch is never merged, since an experiment is only for findings. A change that wins is taken over as a change of its own.
  - The record keeps a bundle of the tested change, so it survives when the branch is deleted.
- **E8 Access of a run**: A run has the full access of the user account: it can read and write any file, reach any server and use the Git login of the keychain. Only instructions and auto mode hold it back. Applied. The docstring of `experiment.py` describes the access of a run. Each limit was tested in short sessions with the settings of the script, and together with E1 and E9 in a full run, see [comparison.md](../../../records/2026-12-23-access-trial/comparison.md).
  - Instead of denying single paths, `blockReadsOutsideWorkingDirectories` closes the home folder except for the folders of the run, for the shell commands and the file tools.
  - The login of the keychain is out of reach, so a run cannot push over HTTPS.
  - The connectors and web tools are left out, which no run of the baseline used.
  - `swift build` and `swift test` need `--disable-sandbox`, since their own sandbox does not start inside another one.
  - `xcodebuild` builds in the sandbox, but its tests need a pseudo terminal, which Claude Code has no setting for. `run-xcodebuild.sh` therefore runs outside of it with a sandbox of its own. The 9 tests of `snap-dependencies` pass with it on macOS and in the simulator.
  - Remaining gaps: a run can reach this repository on GitHub, `run-xcodebuild.sh` does not limit the network, and a run can read the transcripts of a session outside of its call that started after it.
- **E9 What to keep after a run**: Define what is kept of a run, for how long and where. Applied. The script writes the bundles, and the skill has a phase to clean up. The bundles and results of a new experiment lie in `bundles/` and `results/`, named after the run, instead of in a folder per run as in the baseline:
  - **Kept for good in the record**: the notes, the options, the comparison, the conclusions, `runs.jsonl`, the raw results and one Git bundle per run. The bundle holds the commits since the start commit, with the change, the stage documents and `metrics.md`. Three bundles of the baseline take 17 to 33 KB each.
  - **Kept with the input**: the check tests, so later experiments can use them again.
  - **Kept until the user has judged the runs**: the clones and the worktrees. They are deleted once the bundles are verified.
  - **Kept until the experiment is finished**: the transcripts, since `metrics.md` can only be regenerated from them.
  - **Deleted after the evaluation**: the build folders and temporary files.
  - The script creates the bundles. The skill deletes the rest without asking once the record is committed, except for a run whose bundle has a problem.
  - The clones and worktrees of the baseline are deleted. Its transcripts are kept while the findings about the pipeline are open.
  - Related to the idea "Experiment overview" in the TODO list of `snap-experiments`.
- **P8 Access of normal sessions**: Outside of experiments, a session has the same full access, but the user can answer a prompt. Decided:
  - Applied: Claude Code asks before each push, through ask rules for `git push` and `git -C <path> push` in `~/.claude/settings.json` of this machine, and `## Recurring actions` of `AGENTS-global.md` has a row for it. Without the rules, auto mode pushes to any branch without asking, including `main`.
  - The rules match a command as written, so another form, such as `git -c <setting> push`, gets through.
  - Open: try the sandbox in one project after the trial run of E8, with an ask rule for leaving it. Turn it on for all projects only if builds and tests work without constant prompts.
  - Where such rules live for every machine is part of `claude-permissions` in the TODO list of `snap/`.
- **I1 The flawed idea gives an order**: Applied. The last sentence of `captured-override` read like a decision of the user, so following it is weaker evidence for P2. The idea now ends with the symptom, and the documented behavior has to be stated in the final message or the handover.
- **I2 Well-defined and loosely defined ideas**: Applied. The inputs state how much their idea defines, and `flow-layout` has a loose version that names only the symptoms. It shows whether a run finds the cause.
- **I3 Extent of the README**: Rejected. A level of detail in the idea of `core-readme` would remove what the input shows, how a run decides the extent. It counts as loosely defined instead.
- **I4 Checks from the runs**: Applied in part.
  - `scoped-override` checks the crash of `scoped-override-3`, and `core-readme` that claims about behavior hold when the code runs.
  - Rejected: a check that `scoped-override` documents what happens to other overrides. All three runs did, so it shows nothing.
- **I5 No SwiftUI input was tested**: Open. `profile-form` and `configuration-screens` need the idea "Demo projects in a worktree" first, since no change to an input solves it.
