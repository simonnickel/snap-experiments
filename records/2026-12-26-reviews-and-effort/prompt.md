This is an unattended experiment. I am away until about 07:30. Work through Phases 1 to 4 without asking me. This message is my confirmation to start the runs. Save it unchanged as `prompt.md` in the experiment's folder.

## Questions

1. "How many reviews are worth their cost?" of `docs/questions.md`, now that each stage has a self-review. The self-review was never tested together with the current limits of the reviews.
2. "Which model and effort give the best result for their cost?" of `docs/questions.md`, limited to one part: does the effort `high` lead to better results than `medium`, and at what cost?

## Options

All use `claude-opus-5-6` and a pinned commit of `snap/`:

- `baseline`: `3ad07c9` with effort `medium`, the current setup.
- `one-review`: `3ad07c9` with effort `medium` and a limit of 1 for Plan and Execution. Take the change from `bundles/one-review.bundle` of `2026-12-24-setup-changes-no-plan-one-review`, which applies without conflicts, and commit it on the branch `experiment/one-review` in a worktree of `snap/`. The self-review and the check after a resolve stay.
- `high-effort`: `3ad07c9` with effort `high`. After the first round, check in `metrics.md` that the subagents ran with it as well.

## Inputs and runs

- `scoped-override` from `859483d` of `snap-dependencies`, in a detached worktree. Do not use the current commit, since its TODO list holds findings of earlier runs.
- `core-readme` from `f8ae544` of `snap-core`. Most of the new review criteria come from findings of `scoped-override`, so this input shows whether the results hold elsewhere. Its earlier runs contradicted each other about how three utilities behave, so check these claims by running the code.
- The goal is 4 rounds with `--parallel 3`, 24 runs in total. By earlier runs, the 16 runs of `baseline` and `one-review` cost roughly 155 USD at list price. The cost of `high-effort` is unknown. After the first round, estimate how many rounds fit.
- Start no round or replacement run after 04:45. Keep enough of the usage limit for the evaluation. Fewer rounds with a finished evaluation are better than all runs without one.

## Deciding results

Write them into `notes.md` before the first run and do not change them afterwards. Quality comes first, cost second.

- **Measure**: the failed checks, and the number of serious and medium problems of the finished change per run. An option has clearly fewer or more problems when the difference to `baseline`, as the mean over both inputs, is more than twice its standard error.
- **Worse**: an option is worse than `baseline` when it has more failed checks or clearly more problems. Name a result that rests on a single failed check as uncertain.
- **Question 1**: rate the findings of the later reviews in `baseline`. For each serious one, state whether the problem would have reached the finished change without that review, and why. One review is enough for an input when none would have and `one-review` is not worse. When one would have, the current limits stay for that input. Any other result, also when this cannot be told, is not decided.
- **Question 2**: `high` is better when it has clearly fewer problems and no more failed checks. State its additional cost, and leave to me whether it is worth it.
- The findings of the first reviews support the answer to question 2, but do not decide it.
- The quality of the problems matters, not only their number. Name the serious ones and what would have happened without a fix.
- "Not decided" is a valid result. With 4 runs per option, only a large difference shows, and no difference is no proof of equal quality.

## Evaluation

- You may use subagents for the reviews, comparisons and ratings of Phase 3. They must not know the option of a solution.
- Let one subagent rate all confirmed problems of the finished changes by severity, in one mixed list without the run or the option. Its ratings count for the deciding results.
- `severity.py` only knows the findings of the first reviews. Collect those of the later reviews in `baseline` with a script in your temporary folder, in the same format. Let one subagent rate both in one mixed list, without telling it which are which. Then split the ratings: `severity.py` stops at one it does not know, so put those of the later reviews into `comparison.md`.

## Limits

- You may commit the experiment's folder and `docs/questions.md` on `main` of `snap-experiments`, once at the end and after the check for private content, and the prototype on its branch.
- Do not push, merge or delete anything, and do not change `main` of `snap/` or of a package.
- Do not start Phase 5 or 6. Record ideas and improvements as findings only.

## When I am back

End with a short summary: the answer to each question and how certain it is, what surprised you, which runs were lost and why, and what you recommend next. Findings matter more to me than tables.
