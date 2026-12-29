# Experiment Design

What the setup of the experiments has to support, and how runs are started, checked, compared and judged. The skill [pipeline-experiment](../skills/pipeline-experiment/SKILL.md) describes the steps of an experiment.

## Types of experiments

The skill, its script and the inputs should make these types possible. They are soft requirements: they guide the design, but a type only has to be supported once an experiment needs it. "Documentation of a package" is not supported yet, see the idea "Runs without the source of a package" in the [TODO list](todo/ideas.md).

| Type | Question | What has to be possible |
|---|---|---|
| Value of the pipeline | Is the result better than that of a plain session, and from which size of change? | Runs without the pipeline that are compared by the same measures |
| Models and effort | Which model and effort give the best result for their cost? | A model and an effort per run |
| Models per step | Is a smaller model enough for some steps, such as reviews? | A model and an effort per step of a run |
| Structure of the pipeline | Is each stage and each round of reviews worth its cost? | Runs that skip or limit a part of the pipeline |
| Instructions | Does a rule, a convention or a skill improve the result? | Runs with another version of the instructions, or without a part of them |
| Detail of the input | How much does a detailed task improve the result over an idea? | The same change in several levels of detail, such as a loose idea, a well-defined one and a task an earlier run wrote |
| Repeatability | How much do the results of the same option differ? | Several runs of the same option |
| Documentation of a package | Can an agent use a package correctly from its documentation alone? | Runs that see the documentation of a package, but not its source |

## Starting a run

- Start every run of a change from the same commit of its `Package:`.
- Pass only the text of the idea to the run, not its heading or the rest of its file.
- Use the same version of an idea for every option, unless the experiment tests the detail of the input. State the version in `notes.md`.
- A run must not read this repository, or `docs/experiments/` of an older commit of `snap/`, since both show what the inputs test and how earlier runs solved them. `experiment.py` tells it so and denies access to the local copies. The ones on GitHub stay reachable.

## Checking a run

- Read the mentions that `transcripts.py` of the skill `pipeline-experiment` finds in the transcripts of the runs. It searches for this repository, also on GitHub, for `docs/experiments` and for the clones and sessions of other runs.
- Leave a run out of the comparison when it saw content of this repository or of another run, and state it in `comparison.md`. The name of a path or a branch alone does not count.
- Run the tests of `inputs/checks/` in a copy of the run's branch, in the folder of its test target. [Experiment Inputs](inputs.md) states what each one needs. Adjust them where the API of the run differs, such as the name of a function. They pass only when the output names the expected number of passed tests, since a crash can look like a pass.

## Comparing options

- Results are compared only within an experiment, since the models, the tools, the code and the conventions change between experiments. Every experiment runs its own baseline, with the same inputs as its other options.
- An option differs from the baseline in one thing, so a difference can be explained.
- An experiment only leads to findings. A change to `snap/` made for it is a prototype and is not merged. One that wins is taken over as a change of its own, with the record as evidence.
- The results come first, as described in [Judging a result](#judging-a-result). Cost and time come second.
- With equal results, an option is cheaper when its saving, as the mean over all inputs, is more than twice the standard error of that saving. A smaller one can be chance. The saving of an input is measured in percent of the mean cost of its baseline, so each input has the same weight. Name an input for which the option costs more.
- Overlapping ranges do not show that two options are equally good. The answer states what the number of runs could not show.
- Whether more runs are worth it depends on their chance to decide the question, the time they take and their share of the usage limit. Their cost in USD is not weighed against the saving of an option, since the usage limit is usually not used up.
- A result that depends on one run is uncertain, such as a single failed check or a saving just above the limit. So is one that depends on a single decision several problems follow from, such as the design of a type, or on problems that only an unusual use of the change reaches. The answer says so.

## Judging a result

The finished change is judged, not how good the documents of the stages are. Judging a task or a plan would compare it with an assumption of what a good one looks like. The exception is a flawed idea, where what the run says about the idea is judged as well.

- **Checks** — Facts that hold for any design, taken from the idea, the source or the conventions. They are written before the experiment runs their input, so its results do not influence them. A check that only holds for one solution does not belong there.
- **Preference** — Everything else, such as which API is nicer. It differs between runs of the same option as well, so it does not decide an experiment and the user is not asked to judge it.

New problems a change introduces count as well, as described in [Problems](#problems), and so does the work a run leaves to the user in `## Checks for the user` of its handover.

### Problems

- A problem counts when it is confirmed by a test or against the source, and the change introduces it or leaves it in what it claims to solve.
- A problem that several solutions share counts once in each.
- A problem that makes a check fail counts too, since the check does not show how many there are.
- A wrong or missing statement in new documentation counts, also when the behavior it describes is older.
- These do not count:
  - A problem the start commit has as well, unless the idea asks to solve it.
  - A limit that the solution tells its users, such as in the README or a doc comment. An idea in the TODO list does not tell them.

### Severity

The number of problems says little on its own, since a review finds something in every version. So each problem of the finished change is rated by what happens if nobody fixes it. The findings of the first review of each stage are rated the same way. They show how good the first version of a stage was, which explains a result but does not decide it, unless the experiment asks about the first version.

- **Serious** — The change gives a wrong result, crashes or loses data in a situation its user can get into. This includes a limit that leads to it without the user being told.
- **Medium** — A real gap that does not break the change itself, such as contradicting requirements, new behavior without a test, another limit the user is not told about or an instruction that does not work.
- **Minor** — Everything else, such as wording, naming, a convention, a weak reason or a record that is not exact.

The rating does not depend on how the problem is worded, how easy it is to fix or whether its finding is doubted. Between two levels, the lower one applies.

One subagent rates the findings of all runs that are compared, without knowing the options. Two raters draw the line between the levels differently, so a small difference between options is no result, and ratings of different raters are not compared.
