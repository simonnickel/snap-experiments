# Experiment Ideas

Experiments worth running, one bullet each, starting with a bold name. An entry states the question and, if known, the options to compare and the inputs to use. It is removed once its question is answered, which can take several experiments, such as one per package of its inputs.

Work on `pipeline-experiment` or its script that an experiment needs first goes into the [TODO list](docs/todo/ideas.md).

- **Without the Plan stage**: Does a run without the Plan stage reach the same quality at a lower cost? The stage made up 22 to 30% of the cost in the runs of the baseline. Part of that can move to Execution, which then has to make the design decisions itself, so the cost of the whole run counts. The result decides whether the idea "Item size triage" in `snap/docs/todo/ideas.md` is worth it.
  - **Options**: the pipeline as it is, and a commit of `snap/` whose pipeline has no Plan stage, so Execution works from the task and decides itself how to verify the change.
  - **Inputs**: `flow-layout` as a small change, where a plan is least likely to pay off, and `scoped-override` as one with design decisions and an effect on consumers.
  - **So far**: open after the [first experiment](records/2026-12-24-without-plan-and-sonnet-reviews/comparison.md). Each run passed every check, and those without the stage cost 15% and 34% less, with two and four runs. Its record holds the prototype as `bundles/no-plan.bundle`.
- **Cheaper models per stage**: In which stages does a cheaper model reach the same quality? A cheaper model can need more turns or cause more findings, so the cost of the whole run counts.
  - **Options**: the pipeline as it is, and one option per stage whose subagents all use a cheaper model, such as Sonnet, while the main session and the other stages keep theirs. An option with the cheaper model in all stages can run first. If it reaches the same quality, the options per stage are not needed.
  - **Inputs**: `flow-layout` and `scoped-override`.
- **Cheaper model for reviews**: Does a cheaper model in the reviews of all stages reach the same quality? Full reviews are 39 to 42% of the cost in the runs of the baseline, see the idea "Models per step" in `snap/docs/todo/ideas.md`. A cheaper model can miss problems, which also ends the loop of a stage earlier, so fewer findings are no sign of a better result.
  - **Options**: the pipeline as it is, and one in which every review subagent uses a cheaper model, such as Sonnet, while the subagents that make the result and resolve the findings keep theirs.
  - **Inputs**: `flow-layout` and `scoped-override`.
  - **So far**: open after the [first experiment](records/2026-12-24-without-plan-and-sonnet-reviews/comparison.md). With Sonnet, each run passed every check, but `flow-layout` cost 3% more and `scoped-override` 19% less, with three runs each. For the small item, Sonnet caused more later reviews, which found nothing. A saving this small needs about ten runs per option.
  - **Wait for**: a few recorded pipeline runs on real items, which show what types of items the pipeline handles and so which inputs matter.
