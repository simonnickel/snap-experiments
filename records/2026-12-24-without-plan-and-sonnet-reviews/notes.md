# Notes: Without Plan and Sonnet Reviews

## Questions

From [ideas.md](../../ideas.md):

1. **Without the Plan stage**: Does a run without the Plan stage reach the same quality at a lower cost?
2. **Cheaper model for reviews**: Does Sonnet in the reviews of all stages reach the same quality at a lower cost?

## Deciding results

Written before the prototype and the first run. Each option is compared with the baseline on its own. Quality comes first.

1. **Quality**: the changes of the option pass as many checks of their input as those of the baseline, for `flow-layout` and for `scoped-override`, and introduce no more new problems, such as a crash. If they pass fewer, the option loses, whatever it costs.
2. **Cost**: with equal quality, the option wins if the mean cost of its whole runs is lower for both inputs, by more than identical runs differ. That is about 20%, from the ranges of 13% and 17% in the [baseline](../2026-12-23-baseline/report.md), or the range of the baseline runs of this experiment if it is larger.
3. **Open**: with equal quality and a smaller difference in cost, or with a difference for one input only, the experiment does not decide the question.

The number of findings does not decide, since a cheaper model can miss problems. The time is only reported. The preference of the user is recorded, but does not decide alone.

## Options

All use `claude-opus-5-6` with effort `medium` and are based on `13f7523` of `snap`. The commits are pinned in `options.json`, so a later commit of `snap` does not change them.

- **`baseline`**: the pipeline as it is.
- **`no-plan`**: the prototype `d6b85ac` on the branch `experiment/no-plan`. The Plan stage and its skill are removed, and Execution works from the task and decides itself how to verify the change.
- **`sonnet-reviews`**: appended instructions to start each review subagent with the model `sonnet`. The check after a resolve continues that subagent, so it uses Sonnet as well.

## Inputs

Both in their well-defined version, checked against the code before the first run:

| Input | Package commit | Result |
|---|---|---|
| `flow-layout` | `snap-style` `4f9c819` | Fits. By reading, both methods of the layout can still start a new line before the first item. 81 tests pass. |
| `scoped-override` | `snap-dependencies` `859483d` | Fits. No override is limited to a closure. 9 tests pass. |

An idea in `snap-dependencies` names `TaskLocal` as a replacement for overrides. It only names an approach, so the input stays usable.

## Decisions during the experiment

The user was away and asked for decisions without questions.

- **How are the review criteria of the Plan stage handled in `no-plan`?** They are removed with the stage. Only the check that the goal and each requirement have a verification moved into "Failed verification" of Execution, since Execution now decides how to verify. The limits of the iterations stay as they are, 3 for Execution.
- **Does `no-plan` renumber the documents?** No. `3-execution.md` and `4-handover.md` keep their names, since `metrics.py` and the comparison read them.
- **Did the options work in the first runs?** Yes, so no run is left out and the step is not repeated. The run without the Plan stage wrote no `2-plan.md` and a complete `metrics.md` without warnings. All reviews and checks of the run of `sonnet-reviews` ran on `claude-sonnet-5-6`, and all other steps on `claude-opus-5-6`.
- **What happens with `scoped-override-3`, `scoped-override-7` and `flow-layout-8`?** They are left out. The auto mode of Claude Code denied a command of the subagent that makes the change and gave no reason, so each run stopped before it changed the source. The options did not cause it: each run has another one, and that subagent uses the same model in all of them. They are not replaced, since the usage limit ended the experiment first.
- **Are the instructions of the runs changed to avoid it?** No, since the runs before and after would differ.
- **How is a run checked whose override is carried by a `TaskLocal`?** With an adjusted test, as described in `comparison.md`.
- **Are problems outside of the checks searched for?** Yes, with the same probe for every run, `probe/ScopedProbeTests.swift`, since new problems count. It was written after the first runs, so it does not decide alone.
- **What happens at the usage limit?** The seventh call hit it, so `flow-layout-10`, `-11` and `-12` are left out and no further run is started, also not after the limit resets. The planned 4 runs per option are not reached for every option and input.
- **What do the results decide?** Nothing by the rules above, see `## Result` of `comparison.md`. The rules stay as written before the runs, although the runs suggest a difference for one of the options.

## Judgment

Skipped at the request of the user, so no preference is recorded.
