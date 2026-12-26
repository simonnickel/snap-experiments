---
name: pipeline-experiment-plan
description: Plan an experiment that compares pipeline runs of the same input under different options. Agrees with the user on the question, the options, the inputs and the result that decides it, and records them for `pipeline-experiment`. Starts no run. Use for requests to choose, plan or prepare a pipeline experiment, also one that runs unattended, or to test a change to the pipeline by its runs.
argument-hint: [question] [inputs] [--runs n]
---

## Phase 1: Gather context

- Take the question, the inputs and the number of runs per option from the arguments. Without a question, recommend one of `docs/questions.md`.
- Ask whether the experiment runs unattended and, if so, when the user is back, since that limits the number of rounds.
- For a recurring question, start from its experiment and its evidence. Recommend other questions that can share the baseline.
- Read what earlier experiments with the same inputs cost, how long they took and which share of the usage limit they used, from their `measures.md` and `notes.md`.

## Phase 2: Design

- **Options**: a baseline, unless the user says otherwise, and options that differ from it in one thing.
- **Inputs**: prepared ones of `inputs/`, unless the user names others. Choose them and check them against the current code as described in `## Choosing inputs` of `docs/inputs.md`. For an input that is not a prepared one, write its checks, as described in `## Judging a result` of `docs/experiment-design.md`.
- **Start commit**: one per input, with the reason for it.
- **Deciding result**: what decides each question, such as "no additional serious or medium problems in the final change, at a lower cost". Check that the difference you expect could reach it with the planned runs, and that a measure that has to improve had room for it in earlier experiments.
- **Evaluation**: what the deciding result needs beyond Phase 3 of `pipeline-experiment`, such as a rating of the later reviews.
- **Runs**: at least two inputs with two runs per option when the result decides about a change to the pipeline, since a single run shows only a large difference.
- **Schedule**: the estimated cost, time and share of the usage limit, or that they are unknown. For an unattended experiment, also how many rounds fit before the user is back, with enough time and limit left for the evaluation.

## Phase 3: Present

- Present the design and let the user decide on it, starting with the question.
- For an unattended experiment, also agree on what it may do without asking, such as committing its record.

## Phase 4: Record

- Create the folder `records/<date>-<name>`, such as `2026-12-22-setup-test`, so repeating the experiment later does not add to the old runs.
- Unless it is already committed, make a change to `snap/` that the experiment tests on a branch `experiment/<label of its option>` in a worktree of `snap/`.
- Write `options.json`, as described in the docstring of `experiment.py` of `pipeline-experiment`. Name the commit of a tested change in its option.
- Write `notes.md` with each part of the design, what the user agreed to and the reasons, so a session without this conversation can run the experiment.
- Tell the user how to start it: `/pipeline-experiment <folder>` in a new session.

## Constraints

- Starts no run.
