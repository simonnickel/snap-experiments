# Notes: Haiku Trial

Planned with the user on 2026-12-29. A single run before [cheaper-model](../2026-12-29-cheaper-model/notes.md).

## Questions

1. Does a run use the models that `step-values.json` of its commit sets? It is the first experiment that sets them this way.
2. Can Haiku work through the pipeline at all?

## Deciding result

- **Setup**: `metrics.md` shows Haiku with effort `medium` for every step of a stage and Opus for the main session. If not, fix the setup before the first run of `cheaper-model`.
- **Haiku**: the run reaches the handover and follows its instructions. An earlier trial on Haiku committed the document of a stage itself, although its prompt left that to the caller.

One run decides nothing about quality. If it works, Haiku is a candidate for a later experiment, since it would save about 82% with as many tokens as Opus.

## Setup

- **Option**: `haiku-all`, commit `e2bf785` on the branch `experiment/haiku-all` of `snap`. It is `dbfb860` with Haiku for the work and the reviews of each stage.
- **Input**: `scoped-override` with the text of `## Idea`, from `859483d` of `snap-dependencies`, as in `cheaper-model`.
- **Run**: one call with `--runs 1`, about 3 USD.

## Evaluation

Only the checks of the input and what `metrics.md` and the transcripts show about the two questions. Skip the reviews of the solution, the comparison and the ratings of severity.

## Answers

1. **Yes.** Every step ran on Haiku 5.5 with effort `medium` and the main session on Opus 5.6. The setup of `cheaper-model` works as planned.
2. **Haiku works through the pipeline, but does not follow every instruction.** It reached the handover in 27 minutes for 3.31 USD. It committed the document of the Plan stage itself, as in the earlier trial. The other deviations had a reason or no effect, see [comparison.md](comparison.md#instructions).

It is uncertain how good the results of Haiku are, since there is one run. It failed 3 of 15 checks, one of them with a crash, and its reviews found none of the three, see [comparison.md](comparison.md#checks). The three runs of the pipeline on Opus in [one-review](../2026-12-27-one-review/comparison.md) failed none, with an older pipeline.

The run cost 76% less than the mean of those three, 14.09 USD, not 82%.

## Course

- **Usage**: the session limit rose from 6% to 9%, including the evaluation up to the checks. The weekly limit stayed at 43%.
- **Evaluation**: only the checks and the two questions, as planned. No subagent compared `findings.md` with the other files.
- **Corrected**: `ScopedCheckTests.swift` and `DeinitCheckTests.swift` call a synchronous `withOverride`. They were changed to `await` it, with a detached `Task` for the overlapping closure.
