---
name: pipeline-experiment
description: Run an experiment that compares pipeline runs of the same input under different options, such as other instructions, models or efforts, and record the comparison and its result. Use for requests to run, continue or compare a pipeline experiment, or to test a change to the pipeline by its runs.
argument-hint: [experiment] [inputs] [--runs n] [--parallel n]
---

`scripts/experiment.py` of this skill starts the runs. Its docstring describes the experiment's folder, its options, the clone and the bundle of a run, what a run does and can access, and how a change to the pipeline is tested.

When the user asks for an unattended experiment, ask at once for missing inputs or a missing number of runs, since they decide the cost. Then work through Phases 1 to 4 without asking: the request is the confirmation to start the runs. Take the simplest sensible choice for each open decision and record it in `notes.md`.

## Phase 1: Gather context

- Take the experiment's name, the inputs of its runs and the number of runs per option from the arguments. Ask the user for what is missing.
- Without an experiment in the arguments, recommend a question of `docs/questions.md`.
- For a recurring question, start from its experiment and its evidence. Recommend other questions that can share the baseline.
- Unless the user names other inputs, recommend prepared ones of `inputs/`. Choose them and check them against the current code as described in `## Choosing inputs` of `docs/inputs.md`.
- Call the script from the checkout whose commit the runs start from, for a prepared input a checkout of its `Package:`. Use the same commit for every call with the same input.
- For an existing experiment, read its `options.json`, `runs.jsonl`, `notes.md`, `comparison.md` and `findings.md`. If only findings are open, continue with Phase 6.
- For a new experiment:
  - Name its folder `<date>-<name>`, such as `2026-12-22-setup-test`, so repeating it later does not add to the old runs.
  - Draft `options.json` from the user's request, with a baseline option unless the user says otherwise.
  - Draft `notes.md` with the question the experiment answers and the result that would decide it, such as "no additional serious or medium problems in the final change, at a lower cost". Check that the difference you expect could reach it with the planned runs, and that a measure that has to improve had room for it in earlier experiments.
  - Unless it is already committed, make a change to `snap/` that the experiment tests on a branch `experiment/<label of its option>` in a worktree of `snap/`.
  - Name the commit of a tested change in its option, as described in the docstring, and in `notes.md`.
- For an input that is not a prepared one, write its checks into `notes.md` before its first run, as described in `## Judging a result` of `docs/experiment-design.md`.
- Recommend at least two inputs with two runs per option when the result decides about a change to the pipeline, since a single run shows only a large difference.

## Phase 2: Run

- Present the question, the deciding result, the options, the inputs, the number of runs and the estimated cost from earlier runs of the same inputs with the same model and effort, or state that the cost is unknown.
- Ask the user to confirm before starting, since every run is a full pipeline run.
- For a prepared input, pass the text of its idea to the script, not the name of its file, as described in `## Starting a run` of `docs/experiment-design.md`.
- Start the script in the background, in rounds: one call per input with `--runs 1`, one after the other, then the next round. Every input then has the same number of runs when the experiment ends early. Use `--parallel 3`, unless the user names another number or the experiment compares times with runs that had another load.
  - After the first round, check that each option did what it should. Fix a broken setup before continuing, and leave out the runs it affected.
  - After each round, update the progress in `notes.md`, with the share of the usage limit each call took, so another session can continue from it.
  - After the last round, report the runs that have a problem.
- Before each call and before Phase 3, check with `claude -p "/usage"` that the session limit and the weekly limit cover it, estimated from `notes.md` of this or another experiment. Otherwise wait for the reset in the background. Keep enough of the limit for Phases 3 and 4.
  - When `notes.md` states when the user is back, start no call that leaves too little time for Phases 3 and 4 until then. Estimate its time from the slowest option. If the user starts the experiment after that time, ask for a new one.
  - When a planned round is left out, record the estimate it is based on.
- When the usage limit stops a call, let its background command wait for the reset before it ends, since this session cannot work until then either. Then leave out the interrupted runs and start the missing ones again, without asking.

## Phase 3: Compare

- After a run was interrupted or resumed by hand, write the bundles again with the `bundle` command of the script.
- Read the result of each run and, from its branch without a checkout, `metrics.md` and `4-handover.md`.
- Check the runs with `scripts/transcripts.py` of this skill, as described in `## Checking a run` of `docs/experiment-design.md`. The denied commands it lists are a source for the findings.
- Write `measures.md` with `scripts/evaluate.py` of this skill and let it prepare the solutions in a temporary folder, as its docstring describes. Name the runs to leave out: those that saw what they should not and resumed ones, whose result does not hold the whole cost.
- Write `comparison.md`, with a link to `measures.md`, the settings of each option as recorded in `runs.jsonl` and for each of its runs the values below. Keep the existing entry of a run whose clone no longer exists.
  - The input, the commits, the version of Claude Code and the branch.
  - The models and the efforts of its steps, from `metrics.md`.
  - The result of each check of its input, from `## Checks` of a prepared input or from `notes.md`, checked against its change as described in `docs/experiment-design.md`. For a flawed idea, its documents and the final message in its result count as well.
  - The checks left to the user, from `4-handover.md`.
  - The learnings, from `4-handover.md`.
  - What makes it hard to compare, such as a time from runs with another number in `parallel`, a failed or resumed session, a missing document that the final message does not explain, another start commit than recorded, an instruction of its option that it did not follow or a run that saw earlier runs or this repository, as described in `docs/experiment-design.md`.
- Rate the findings of the first reviews by severity, as described in `## Judging a result` of `docs/experiment-design.md`. Let `scripts/severity.py` of this skill list them in a temporary folder. If `notes.md` compares with runs of an earlier experiment, include them. Give a subagent only the list and the levels, then let the script write `severity.md` from its ratings.
- Let a subagent review each solution, code and written content, by the criteria of `snap/docs/conventions/review.md`. Give it only the idea and the folder of its solution. It also reports the decisions of the solution on behavior, API, tests and documentation.
- Then let a subagent per input compare its solutions, starting from their reviews. It reports where they differ and what follows from it for someone who uses or maintains the code, and checks each problem in all of them.
- Tell all of these subagents not to read this repository, since it can reveal the option.
- Confirm each problem by a test or against the source, and check whether the run recorded it as an idea, which these subagents do not see. Add it and the differences to `comparison.md`, by run and option, with its severity, and keep problems of style apart from the rest.
- Compare `comparison.md` with the list of values above and with each check of the inputs, and add what is missing, since a missing check can change the answer.
- Present the comparison and what it says about the question. Name a difference that the number of runs does not support, and ask whether to start further runs, such as for one that was left out.
- Record the answer in `notes.md`, with its certainty as described in `## Comparing options` of `docs/experiment-design.md`.

## Phase 4: Record

- Collect the findings of the experiment over all of its runs, also when some were collected earlier: the learnings the runs report about the setup, and the problems in it that a comparison of the runs shows. Start from `measures.md`, `severity.md`, `comparison.md`, the output of `scripts/sources.py` of this skill and the final message and `metrics.md` of each run. Read a findings file of a stage or a transcript only where they point to a problem.
  - **Experiment**: whether the options, inputs and number of runs could answer the question, why runs were lost, what made the runs hard to compare or had to be collected by hand, and work that failed because of the limited access of a run.
  - **Pipeline**: failed tool calls, instructions that were not followed, findings an earlier stage should have caught and steps that cost more than they bring, such as a review without a finding.
  - **Input**: a check that is unclear, that a good solution fails or that every run passes.
  - **Solutions**: a decision the runs make differently because a convention leaves it open, and a problem that several runs share. What only concerns the package goes to its `ideas.md` instead.
  - **Side results**: what a run did beyond its change that is worth taking over, such as an idea it added to the TODO list.
- Check each finding against the current `main` of the repository it would change, including its TODO list, and against the findings of earlier records. Leave out one that is already covered or decided, unless there is new evidence. In that case, name the item or the decision and what is new.
- Record the findings in `findings.md` of the experiment's folder, as described in `snap/agents/workflow/recording-findings.md`.
- Let a fresh subagent compare `findings.md` with `notes.md`, `measures.md`, `comparison.md` and the output of `scripts/sources.py`, entry by entry. It reports what is missing, including a kind of finding or a failure that recurs over several runs, and a finding that contradicts a decision in `notes.md`. Add what holds as a further review, after the same check against `main` and the earlier records. Tell the user which kinds of entries you left out and why.
- Update each question of `docs/questions.md` the experiment says something about, as described there.
- Keep a change made for the experiment as `bundles/<label of its option>.bundle` in the experiment's folder.
- Write the bundles of the runs again with the `bundle` command of the script.
- Add the time and the share of the usage limit that Phases 3 and 4 took to `notes.md`, so the next experiment can estimate them. Name the runs that were still going meanwhile.
- Check the experiment's folder for private content, such as in the final message or a denied tool call in `results/`, since the repository is public. Then commit it.

## Phase 5: Clean up

- Start only once the user has seen the comparison and wants no further runs, and the experiment's folder is committed.
- Keep everything of a run the `bundle` command reports a problem for, and present the problem.
- Delete without asking what the other runs left behind: their folders, their temporary folders and the worktrees of `snap/` their sessions started in.
- Delete without asking the branch and the worktree of a change made for the experiment, once its bundle is verified.

## Phase 6: Resolve the findings

- Present the findings of the experiment. If there are none, say so.
- Recommend whether to take over a tested change, as described in `## Comparing options` of `docs/experiment-design.md`.
