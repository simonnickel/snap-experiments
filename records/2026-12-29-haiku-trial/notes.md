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
