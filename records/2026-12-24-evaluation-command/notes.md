# Notes: Evaluation Command

The idea "Evaluation command" of this repository was built twice from the same commit, by an autonomous pipeline run and in a conversation with the user. The version of the conversation was taken over. The run used `claude-opus-5-6` with effort `medium` and read the pipeline of `snap/` at `933696c`.

This is not a fair comparison, so it does not decide the question "Value of the pipeline" of the [README](../../README.md). The run only got the text of the idea, while the user shaped the other version with questions. The run was also told not to read the transcripts of other sessions, so it could not try its search on real ones.

| | Pipeline | Conversation |
|---|---|---|
| Numbers of the last experiment | Right | Right |
| New lines of code, without tests | About 1,700 | 410 |
| Cost | 22.04 USD at list price | Not measured |
| Time of the steps | 64 minutes | Not measured |
| Questions to the user | None | Many |

## Verdict

- **Taken over from the run**: how the saving is measured in `README.md`. The review of its task found that the unit can change which option counts as cheaper.
- **Only in the conversation**: the comparison of the solutions with each other and the section "Patterns". Both came from questions of the user about what the result is for.
- **Why the version of the run was not taken over**: it handles more special cases, which the last experiment did not need. Its search of the transcripts has about 600 lines and leaves no case to read by hand, while the search with 97 lines leaves four lines.
- **For a fair comparison**: decide what the result is for before both start, so the questions of the user do not help only one of them.

The run led to the ideas "Repeated findings in one part" and "Simpler alternative" in `snap/`.

## Branch

`bundles/pipeline.bundle` holds the branch `pipeline/evaluation-command` of the run, with its code and the documents of its stages. It needs the commit `5bbb7ca` of this repository.
