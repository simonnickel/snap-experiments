---
name: pipeline-experiment
description: Run an experiment that compares pipeline runs of the same input under different options, such as other instructions, models or efforts, and record the comparison and its judgment. Use for requests to run, continue or compare a pipeline experiment, or to test a change to the pipeline by its runs.
argument-hint: [experiment] [inputs] [--runs n] [--parallel n]
---

`scripts/experiment.py` of this skill starts the runs. Its docstring describes the experiment's folder, its options, the clone and the bundle of a run, what a run does and can access, and how a change to the pipeline is tested.

## Phase 1: Gather context

- Take the experiment's name, the inputs of its runs and the number of runs per option from the arguments. Ask the user for what is missing.
- Without an experiment in the arguments, recommend one of `ideas.md`.
- Unless the user names other inputs, recommend prepared ones of `inputs/`. Choose them and check them against the current code as described in `## Choosing inputs` of the README of that folder.
- Call the script from the checkout whose commit the runs start from, for a prepared input a checkout of its `Package:`. Use the same commit for every call with the same input.
- For an existing experiment, read its `options.json`, `runs.jsonl`, `notes.md` and `comparison.md`.
- For a new experiment:
  - Name its folder `<date>-<name>`, such as `2026-12-22-setup-test`, so repeating it later does not add to the old runs.
  - Draft `options.json` from the user's request, with a baseline option unless the user says otherwise.
  - Draft `notes.md` with the question the experiment answers and the result that would decide it, such as "no additional problems in the final change, at a lower cost".
  - Unless it is already committed, make a change to `snap/` that the experiment tests on a branch `experiment/<label of its option>` in a worktree of `snap/`.
  - Name the commit of a tested change in its option, as described in the docstring, and in `notes.md`.
- For an input that is not a prepared one, write its checks into `notes.md` before its first run, as described in `## Judging a result` of `README.md`.
- Recommend at least two inputs with two runs per option when the result decides about a change to the pipeline, since a single run shows only a large difference.

## Phase 2: Run

- Present the question, the deciding result, the options, the inputs, the number of runs and the estimated cost from earlier runs of the same inputs with the same model and effort, or state that the cost is unknown.
- Ask the user to confirm before starting, since every run is a full pipeline run.
- For a prepared input, pass the text of its idea to the script, not the name of its file, as described in `## Starting a run` of `inputs/README.md`.
- Start the script in the background, with one call per input, one after the other. Use `--parallel 3`, unless the user names another number or the experiment compares times with runs that had another load. Then report when the last one ends, with the runs that have a problem.

## Phase 3: Compare

- After a run was interrupted or resumed by hand, write the bundles again with the `bundle` command of the script.
- Read the result of each run and, from its branch without a checkout, `metrics.md` and `4-handover.md`.
- Write `comparison.md`, with the settings of each option as recorded in `runs.jsonl` and for each of its runs the values below. Keep the existing entry of a run whose clone no longer exists.
  - The input, the commits, the version of Claude Code and the branch.
  - The cost, from its result. If the result is empty or the run was resumed, take the cost from `metrics.md` and state its unit, which differs.
  - The time, the findings and iterations of each stage, and the models, the efforts and the share of the cost of the make, review (including `check`) and resolve steps and the main session, from `metrics.md`.
  - The result of each check of its input, from `## Checks` of a prepared input or from `notes.md`, checked against its change as described in `inputs/README.md`. For a flawed idea, its documents and the final message in its result count as well.
  - The checks left to the user, from `4-handover.md`.
  - The learnings, from `4-handover.md`.
  - What makes it hard to compare, such as a time from runs with another number in `parallel`, a failed or resumed session, a missing document that the final message does not explain, another start commit than recorded, an instruction of its option that it did not follow or a run that saw earlier runs or this repository, as described in `inputs/README.md`.
- Ask the user to judge the change of each run that is not left out, as described in `README.md`. Introduce it with its name and a link to its handover in its clone, or with its final message if it has none, and do not name its option. For a flawed idea, ask about what the run says about the idea as well.
- Present the comparison and what it says about the question. Name a difference that the number of runs does not support, and ask whether to start further runs when a run was left out.
- Record the judgment in `notes.md`.

## Phase 4: Learn

- Look for problems the runs show in the setup. Start from `comparison.md`, with the learnings of the runs, and from the final message, `metrics.md` and the findings files of each run. Read a transcript only where they point to a problem.
  - **Experiment**: what made the runs hard to compare or had to be collected by hand, and work that failed because of the limited access of a run.
  - **Pipeline**: failed tool calls, instructions that were not followed, findings an earlier stage should have caught and costly steps without a finding.
  - **Input**: a check that is unclear, that a good solution fails or that every run passes.
- Present the findings as one table: the finding with its evidence, the file it would change, its status and a recommendation. If the runs show none, say so.
- Ask how to proceed with the findings. Each is resolved in the repository it belongs to, such as `snap/` for the pipeline, with a fix or an idea. Name the runs that show it, but leave out what would show the solution of an input.
- Recommend which of these ideas to work on first, and whether its change is worth an experiment.
- If the experiment answers the question of an entry in `ideas.md`, remove the entry.
- Keep a change made for the experiment as `bundles/<label of its option>.bundle` in the experiment's folder. Recommend whether to take it over, as described in `## Comparing options` of `README.md`.
- Check the experiment's folder for private content, such as in the final message or a denied tool call in `results/`, since the repository is public. Then commit it.
- Recommend what to take over from the branches of the runs, such as ideas a run added to the TODO list.

## Phase 5: Clean up

- Start only once the user has judged the runs, or has skipped the judgment, and the experiment's folder is committed.
- Write the bundles again with the `bundle` command of the script, and commit the ones that changed. Keep the clone of a run it reports a problem for, and present the problem.
- List what the runs left behind, with its path and size, and what is lost with it:
  - The folders of the runs, with their clones and builds, the worktrees of `snap/` their sessions started in, and the branch and the worktree of a tested change.
  - The temporary folders of the runs, `/private/tmp/snap-run-*`, and other files outside of these folders, such as derived data in the default folder of Xcode. Name a file that cannot be assigned to a run for certain as such.
  - The transcripts of the runs, since `metrics.md` can only be regenerated from them. Recommend to keep them while a question about the runs is open.
- Ask the user what to delete, and delete only that.

## Constraints

- Deletes nothing of a run before Phase 5.
