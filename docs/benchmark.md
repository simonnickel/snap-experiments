# Benchmark

What a run of the pipeline costs, where the cost goes and how many problems it leaves, for each level of the pipeline and over time.

## Reading it

- It covers only experiments, whose inputs stay the same. What a real item cost is in its `metrics.md`.
- Compare rows of the same level and input. Another input is another amount of work.
- A row is the mean of the runs of one experiment, so a change to the pipeline shows as a difference between rows and is not hidden in an average. The latest row of an input is its current value.
- Identical runs often differ by 8 to 26% in cost, as described in [questions.md](questions.md#how-much-do-identical-runs-differ). A smaller difference between two rows can be chance.
- The cost is in USD at list price. Work, reviews, resolving and the main session add up to it. The start context, what the main session and the subagents have loaded before their first turn, is a part of all of them.
- Problems are the serious and medium ones left in the finished change per run. Each experiment rates them anew, so a small difference between two rows can come from the rating.

## Adding a row

- Use the runs of an experiment that ran a level without a change to it, such as its baseline. Leave out interrupted runs.
- Print the values with `benchmark.py` of `pipeline-experiment` while the transcripts of the runs exist, and take the problems from the record.
- Add the row above the older ones of the same input, and the experiment to [Versions](#versions). An existing row stays unchanged.
- Start runs only for the benchmark after a larger change to the pipeline or with a new model. Use `scoped-override` and `setting-migration` with three runs each, which cost about 77 USD on the level `standard`.

## Standard

All four stages, with at most one full review of Task and Handover, two of Plan and three of Execution. The rows up to 2026-12-29 are from before the pipeline had levels, when the Handover ran on the model of the session.

| Input | Experiment | Runs | Cost | Range | Time | Work | Reviews | Resolving | Main session | Start context | Problems |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `scoped-override` | 2026-12-29 | 3 | 12.13 | 11.74 to 12.72 | 37 min | 3.98 | 5.04 | 0.93 | 2.18 | 29% | 7.3 |
| `scoped-override` | 2026-12-27 | 3 | 14.09 | 13.19 to 15.08 | 41 min | 4.13 | 5.72 | 1.82 | 2.42 | 26% | 6.3 |
| `scoped-override` | 2026-12-26, second | 5 | 13.92 | 11.52 to 18.39 | 40 min | 4.47 | 5.76 | 1.48 | 2.21 | 27% | 7.8 |
| `scoped-override` | 2026-12-26 | 2 | 12.45 | 11.46 to 13.43 | 32 min | 4.18 | 4.91 | 1.01 | 2.34 | 29% | 7.0 |
| `setting-migration` | 2026-12-29 | 3 | 9.45 | 8.59 to 10.37 | 21 min | 3.03 | 3.78 | 0.65 | 1.99 | 33% | 6.7 |
| `setting-migration` | 2026-12-27 | 3 | 11.45 | 10.39 to 13.36 | 37 min | 3.17 | 4.90 | 1.19 | 2.19 | 30% | 6.3 |
| `core-readme` | 2026-12-26, second | 5 | 11.23 | 8.77 to 12.69 | 26 min | 3.05 | 4.94 | 0.99 | 2.25 | 30% | 13.8 |
| `core-readme` | 2026-12-26 | 2 | 12.08 | 11.80 to 12.37 | 37 min | 3.41 | 4.90 | 1.78 | 1.99 | 29% | 11.0 |
| `flow-layout` | 2026-12-29 | 2 | 7.74 | 7.61 to 7.86 | 20 min | 2.51 | 2.94 | 0.50 | 1.78 | 39% | 0.0 |
| `flow-layout` | 2026-12-26, second | 2 | 8.33 | 7.80 to 8.85 | 24 min | 2.65 | 3.36 | 0.39 | 1.92 | 37% | 0.0 |

The same cost by stage:

| Input | Experiment | Task | Plan | Execution | Handover | Main session |
| --- | --- | --- | --- | --- | --- | --- |
| `scoped-override` | 2026-12-29 | 1.29 | 2.82 | 4.34 | 1.51 | 2.18 |
| `scoped-override` | 2026-12-27 | 1.32 | 3.00 | 5.70 | 1.65 | 2.42 |
| `scoped-override` | 2026-12-26, second | 1.47 | 3.37 | 5.35 | 1.52 | 2.21 |
| `scoped-override` | 2026-12-26 | 1.42 | 3.04 | 4.08 | 1.56 | 2.34 |
| `setting-migration` | 2026-12-29 | 1.11 | 1.96 | 3.03 | 1.35 | 1.99 |
| `setting-migration` | 2026-12-27 | 1.20 | 2.27 | 4.31 | 1.48 | 2.19 |
| `core-readme` | 2026-12-26, second | 1.32 | 2.85 | 3.53 | 1.29 | 2.25 |
| `core-readme` | 2026-12-26 | 1.33 | 4.57 | 2.89 | 1.30 | 1.99 |
| `flow-layout` | 2026-12-29 | 1.02 | 1.79 | 2.02 | 1.13 | 1.78 |
| `flow-layout` | 2026-12-26, second | 0.99 | 1.95 | 2.42 | 1.05 | 1.92 |

## Versions

What the runs of each experiment used. The pipeline is the latest commit of `snap/` that changed its instructions, as in `metrics.md`. When the steps of a level use different models or efforts, the table names them for work, reviews and the main session.

To see what changed between two rows, run `git log <older>..<newer> -- agents docs/conventions docs/documentation.md` in `snap/`.

| Experiment | Pipeline | Model | Effort | Claude Code |
| --- | --- | --- | --- | --- |
| [2026-12-29](../records/2026-12-29-cheaper-model/comparison.md) | `dbfb860` | `claude-opus-5-6` | medium | 2.1.358 |
| [2026-12-27](../records/2026-12-27-one-review/comparison.md) | `93ce711` | `claude-opus-5-6` | medium | 2.1.358 |
| [2026-12-26, second](../records/2026-12-26-pipeline-or-plain/comparison.md) | `00d7554` | `claude-opus-5-6` | medium | 2.1.358 |
| [2026-12-26](../records/2026-12-26-reviews-and-effort/comparison.md) | `3ad07c9` | `claude-opus-5-6` | medium | 2.1.358 |
