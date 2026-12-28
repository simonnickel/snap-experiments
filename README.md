> This repository is part of the [SNAP](https://github.com/simonnickel/snap) suite.

# Experiments

The experiments of the skill [pipeline-experiment](skills/pipeline-experiment/SKILL.md) compare changes to the agent setup of the suite, such as to the pipeline, the conventions or the models it uses. They show whether a change leads to better results and at what cost.

The skill describes how to run an experiment, and [experiment-design.md](docs/experiment-design.md) how its runs are checked, compared and judged. The questions to answer and the latest answers are in [questions.md](docs/questions.md). The changes its runs are asked to make are described in [inputs.md](docs/inputs.md). How the cost of the pipeline develops over time is shown in [benchmark.md](docs/benchmark.md). The record of each experiment goes into `records/<date>-<name>/`.

Each run works in a clone of its own, outside of the workspace, which is deleted after the experiment. The branch of a run is kept in its record as a Git bundle, which holds the commits since the start commit. To look at it, fetch it in the repository of its input, such as `git fetch <path>/flow-layout-1.bundle pipeline/flow-layout-first-item:review/flow-layout-1`. `git bundle list-heads <bundle>` names the branch.

An experiment is started in a session of this repository, which `/snap-setup-project` has to set up first. The script finds `snap/` through that setup. The runs work in clones of the repository of their input.
