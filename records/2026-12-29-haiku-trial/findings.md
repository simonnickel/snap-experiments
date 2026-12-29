# Findings: Haiku Trial

The findings of the experiment, from its single run. The kinds are those of Phase 4 of `pipeline-experiment`.

## Review 1

**Source**: `metrics.md`, the transcripts and the checks of the run
**Found**: 3 findings, 2 of them of doubtful value

### 1.1 The main session is most of the cost once the steps run on Haiku

- **Kind**: Pipeline
- **Location**: `snap/agents/workflow/pipeline/step-values.md`
- **Problem**: The main session cost 2.59 of 3.31 USD, on Opus. All steps on Haiku together cost 0.72 USD. A cheaper model in the steps can save no more than their share, and the model of the main session cannot be set per step.
- **Suggestion**: If a cheaper model proves good enough in the steps, test a cheaper model for the main session next.
- **Doubt**: The main session found the missing support for previews, which no step on Haiku did.
- **Resolution**: Fixed, by adding the number to the idea "Main session context" in `snap/docs/todo/ideas.md`. A cheaper model for the main session needs no entry of its own, since [questions.md](../../docs/questions.md#which-model-and-effort-give-the-best-result-for-their-cost) covers it.

### 1.2 Haiku commits the document of the Plan stage

- **Kind**: Rules
- **Location**: `snap/agents/skills/snap-pipeline-stage/SKILL.md`, the rules for the subagent
- **Problem**: The prompt says to commit only what the stage's definition puts in commits and to leave every other change uncommitted. The definition of the Plan stage names no commit, but Haiku committed `2-plan.md`, as in an earlier trial. The three other stages did it right. The only effect was a commit of its own for the plan.
- **Suggestion**: State in the prompt of a stage without commits that it commits nothing, as the prompt of a review does.
- **Doubt**: It is harmless, and only seen with Haiku, which is not used.
- **Resolution**: Rejected. The rule already covers the case, and the only effect is one more commit on the item's branch. If Sonnet does the same in [cheaper-model](../2026-12-29-cheaper-model/notes.md), that is a reason to change the prompt.

### 1.3 The cost of Haiku in `metrics.md` is too low

- **Kind**: Pipeline
- **Location**: `snap/agents/skills/snap-pipeline/scripts/metrics.py`, `PRICES`
- **Problem**: The steps on Haiku cost 0.40 USD by `metrics.md` and 0.72 by Claude Code. The script leaves out the higher price of Haiku for a prompt over 100k tokens, as its comment states.
- **Suggestion**: Add that price if Haiku is used for more than this trial.
- **Doubt**: The limit is known, and the total of an experiment comes from Claude Code.
- **Resolution**: Rejected. The comment of `PRICES` states the limit, the costs of an experiment come from Claude Code, and no configuration uses Haiku. It is worth fixing once one does.
