#!/usr/bin/env python3
"""Writes the measures of an experiment into `measures.md` of its folder and prepares its solutions for a review, so the
options can be compared.

Usage: evaluate.py <experiment> [--leave-out <run> ...] [--keep <run> ...] [--solutions <folder>]
  --leave-out  Runs that do not count, such as one that saw the results of another run. A run without a handover, or a
               plain session without commits, is left out without naming it. Its row stays in the tables of the runs.
  --keep       Runs that count without a handover, such as one that ended early for a flawed idea.
  --solutions  Also writes the solution of each run that counts into this folder. A solution it already
               holds stays as it is, so runs can be added later.

Run by the skill `pipeline-experiment`. It reads `runs.jsonl`, `results/` and `bundles/` of `records/<experiment>/`, so
it also works after the clones are deleted. A bundle needs the start commit of its run, which the script reads from the
checkout of the repository next to `snap/`. In the record, it changes nothing but `measures.md`, which it always writes
anew, so notes belong in `comparison.md`.

The folder of the solutions has a folder per input, with `idea.md` and a folder per run, such as `solution-A`. It holds
`change.diff` and a copy of the repository with the change, without what can reveal the option: the name of the run, the
history and `docs/todo/`, whose documents show the stages. The script prints which run a solution is from. A run that
changes nothing else has no solution.

The cost is the one Claude Code reports. The time, the findings and the shares of the cost are read from `metrics.md`,
which rounds them, so a plain session has only its cost. The options are compared with the one labeled `baseline`.
"""

import argparse
import glob
import itertools
import json
import math
import os
import re
import statistics
import subprocess
import string
import sys
import tempfile

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from experiment import RUN_BRANCHES, SNAP, experiment_folder, git, main_worktree, read_runs

BASELINE = "baseline"
STAGES = ["Task", "Plan", "Execution", "Handover"]
# The steps of `metrics.md` by their column in the table of patterns.
STEPS = {"make": "Make", "review": "Review", "check": "Check", "resolve": "Resolve", "run": "Main session"}


# MARK: - Read

def table(text, heading):
    """The rows of the table in a section of `metrics.md`, each with its values by column."""
    section = re.search(rf"^## {heading}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    lines = [line for line in section.group(1).splitlines() if line.startswith("|")] if section else []
    rows = [[cell.strip().strip("*") for cell in line.strip().strip("|").split("|")] for line in lines]
    return [dict(zip(rows[0], row)) for row in rows[2:]]


def amount(text):
    """The number of a cost, in USD or, as earlier runs wrote it, in tokens."""
    match = re.match(r"([\d.]+)([kM]?)", text)
    return float(match.group(1)) * {"": 1, "k": 1e3, "M": 1e6}[match.group(2)] if match else 0


def seconds(text):
    match = re.match(r"(\d+)m (\d+)s", text)
    return int(match.group(1)) * 60 + int(match.group(2)) if match else None


def fetch_branch(folder, record, repository):
    """Fetches the bundle of a run into a new repository. Returns its branch, or `None` for a missing bundle."""
    source = os.path.join(os.path.dirname(main_worktree(SNAP)), record["repository"])
    objects = git(source, "rev-parse", "--path-format=absolute", "--git-path", "objects")
    if objects is None:
        sys.exit(f"evaluate.py: no checkout of `{record['repository']}` at {source}, which the bundles need")
    # The bundle lacks the start commit, which is read from the checkout without copying it.
    subprocess.run(["git", "init", "--quiet", "--bare", repository], check=True)
    with open(os.path.join(repository, "objects", "info", "alternates"), "w") as file:
        file.write(objects)
    bundle = os.path.join(folder, "bundles", f"{record['run']}.bundle")
    git(repository, "fetch", "--quiet", bundle, f"refs/heads/{RUN_BRANCHES}:refs/heads/{RUN_BRANCHES}")
    # A run works on one item, so it has one branch.
    return next(iter(git(repository, "for-each-ref", "--format=%(refname:short)", "refs/heads").split()), None)


def read_run(folder, record, repository, left_out=(), kept=()):
    """The measures of a run, whose branch is fetched into a new repository. A measure without a source, such as the
    time of a run without `metrics.md`, is missing."""
    name = record["run"]
    try:
        with open(os.path.join(folder, "results", f"{name}.json")) as file:
            result = json.load(file)
    except (OSError, ValueError):
        result = {}
    branch = fetch_branch(folder, record, repository)
    paths = git(repository, "diff", "--name-only", record["commit"], branch).splitlines() if branch else []
    metrics = "".join(git(repository, "show", f"{branch}:{path}") for path in paths if path.endswith("/metrics.md"))
    if name in left_out:
        reason = "named"
    elif record["option"].get("prompt"):
        # A plain session writes no handover, so its commits have to show that it finished.
        reason = None if branch or name in kept else "no commits"
    elif name not in kept and not any(path.endswith("/4-handover.md") for path in paths):
        reason = "no handover"
    else:
        reason = None
    if not reason and result.get("total_cost_usd") is None:
        reason = "no cost"
    summary = {row["Stage"]: row for row in table(metrics, "Summary")}
    steps = table(metrics, "Steps")
    total = sum(amount(step["Cost"]) for step in steps)
    # Earlier runs wrote both sizes in the line of the change.
    solution = re.search(r"\*\*(?:Change|Solution)\*\*: \d+ files?, (\+\d+ −\d+)", metrics)
    documents = re.search(r"Item documents.*?: \d+ files?, \+(\d+)", metrics)
    later_reviews = [step for step in steps if step["Step"] == "review" and step["#"] != "1"]
    return {
        "record": record,
        "repository": repository,
        "branch": branch,
        "name": name,
        "input": name.rsplit("-", 1)[0],
        "option": record["option"]["label"],
        "left_out": reason,
        "cost": result.get("total_cost_usd"),
        "models": {model: usage.get("costUSD") or 0 for model, usage in (result.get("modelUsage") or {}).items()},
        "time": seconds(summary.get("Total", {}).get("Time", "")),
        "change": solution.group(1) if solution else None,
        "documents": documents.group(1) if documents else None,
        "findings": {stage: summary[stage]["Findings"] for stage in STAGES if stage in summary},
        "iterations": {stage: summary[stage]["Iterations"].split()[0] for stage in STAGES if stage in summary},
        "rejected": sum(int(count) for row in table(metrics, "Findings")
                        for count in re.findall(r"rejected (\d+)", row["Resolutions"])),
        "later_reviews": len(later_reviews),
        "empty_reviews": sum(step["Found"] == "nothing" for step in later_reviews),
        "shares": {step: sum(amount(row["Cost"]) for row in steps if row["Step"] == step) / total for step in STEPS}
        if total else {},
    }


# MARK: - Solutions

def write_solutions(runs, target):
    """Writes the solutions of the runs into a folder. Returns the name of the run by the path of its solution."""
    solutions = {}
    without_items = ["--", ".", ":(exclude)docs/todo"]
    for input in {run["input"] for run in runs}:
        # Known by its change, since a solution does not tell its run.
        existing = {}
        for path in sorted(glob.glob(os.path.join(target, input, "solution-*", "change.diff"))):
            with open(path) as file:
                solution = f"{input}/{os.path.basename(os.path.dirname(path))}"
                existing.setdefault(file.read(), []).append(solution)
        letters = (letter for letter in string.ascii_uppercase
                   if not os.path.exists(os.path.join(target, input, f"solution-{letter}")))
        # The id of a session is random, so the order tells neither the option nor the number of a run.
        for run in sorted(runs, key=lambda run: run["record"]["session"]):
            if run["input"] != input or not run["branch"]:
                continue
            # Full hashes, since the length of the short ones depends on the repository.
            diff = git(run["repository"], "diff", "--full-index", run["record"]["commit"], run["branch"],
                       *without_items)
            if not diff:
                continue
            if existing.get(diff):
                solutions[existing[diff].pop(0)] = run["name"]
                continue
            solution = f"{input}/solution-{next(letters)}"
            copy = os.path.join(target, solution, run["record"]["repository"])
            os.makedirs(copy)
            git(run["repository"], f"--work-tree={os.path.abspath(copy)}", "checkout", run["branch"], *without_items)
            with open(os.path.join(target, solution, "change.diff"), "w") as file:
                file.write(diff)
            with open(os.path.join(target, input, "idea.md"), "w") as file:
                file.write(run["record"]["input"] + "\n")
            solutions[solution] = run["name"]
    return solutions


# MARK: - Compare

def saving(baseline, option):
    """The saving of an option for one input, as a part of the mean cost of the baseline, and the variance of it."""
    base, cost = statistics.mean(baseline), statistics.mean(option)
    if len(baseline) < 2 or len(option) < 2:
        return 1 - cost / base, None
    variance = (statistics.variance(option) / len(option)
                + (cost / base) ** 2 * statistics.variance(baseline) / len(baseline)) / base ** 2
    return 1 - cost / base, variance


def total_saving(costs, option):
    """The mean saving of an option over the inputs it shares with the baseline, and its standard error."""
    savings = [saving(options[BASELINE], options[option]) for options in costs.values()
               if options.get(BASELINE) and options.get(option)]
    if not savings:
        return None, None
    variances = [variance for _, variance in savings]
    error = None if None in variances else math.sqrt(sum(variances)) / len(variances)
    return statistics.mean(value for value, _ in savings), error


# MARK: - Write

def percent(value):
    return "–" if value is None else f"{value * 100:.0f}%".replace("-", "−")


def dollars(value):
    return "–" if value is None else f"{value:.2f}"


def duration(value):
    return "–" if value is None else f"{int(value) // 60}m {int(value) % 60:02d}s"


def rows(columns, values):
    lines = [columns, ["---"] * len(columns), *values]
    return "\n".join(f"| {' | '.join(str(cell) for cell in line)} |" for line in lines)


def patterns(runs):
    """The values that point to findings: the mean cost of each kind of step, and how much the reviews brought."""
    measured = [run for run in runs if run["shares"]]
    costs = [dollars(statistics.mean(run["shares"][step] * run["cost"] for run in measured) if measured else None)
             for step in STEPS]
    findings = sum(int(count) for run in runs for count in run["findings"].values())
    return [*costs, f"{sum(run['rejected'] for run in runs)} of {findings}",
            f"{sum(run['empty_reviews'] for run in runs)} of {sum(run['later_reviews'] for run in runs)}"]


def document(experiment, runs):
    inputs = list(dict.fromkeys(run["input"] for run in runs))
    options = list(dict.fromkeys(run["option"] for run in runs))
    runs = sorted(runs, key=lambda run: (inputs.index(run["input"]), options.index(run["option"])))
    counted = {input: {option: [run for run in runs if not run["left_out"]
                                and (run["input"], run["option"]) == (input, option)] for option in options}
               for input in inputs}
    costs = {input: {option: [run["cost"] for run in group] for option, group in groups.items()}
             for input, groups in counted.items()}

    overview = []
    for input, option in itertools.product(inputs, options):
        cost = costs[input][option]
        times = [run["time"] for run in counted[input][option] if run["time"] is not None]
        value, _ = total_saving({input: costs[input]}, option)
        overview.append([f"`{input}`", f"`{option}`", len(cost), dollars(statistics.mean(cost) if cost else None),
                         f"{min(cost):.2f} to {max(cost):.2f}" if cost else "–",
                         percent(None if option == BASELINE else value),
                         duration(statistics.mean(times) if times else None)])
    savings = []
    for option in options:
        value, error = total_saving(costs, option)
        if option != BASELINE and value is not None:
            cheaper = "too few runs" if error is None else "yes" if value > 2 * error else "no"
            savings.append([f"`{option}`", percent(value), percent(error), cheaper])

    def stages(values):
        return " / ".join(values.values()) or "–"

    names = [[f"`{run['name']}`", f"`{run['option']}`"] for run in runs]
    sections = [
        f"# Measures: {experiment}",
        "Generated by `evaluate.py` of `pipeline-experiment`. Do not edit.",
        "## Options",
        "The runs that are left out do not count. The cost is in USD at list price.",
        rows(["Input", "Option", "Runs", "Mean cost", "Range", "Saving", "Mean time"], overview),
    ]
    if savings:
        sections += [
            "The saving over all inputs. With equal results, an option is cheaper when its saving is more than twice "
            "the standard error, as described in [Comparing options](../../docs/experiment-design.md#comparing-options).",
            rows(["Option", "Saving", "Standard error", "Cheaper"], savings),
        ]
    known = [run["cost"] for run in runs if run["cost"] is not None]
    lost = [run for run in runs if run["left_out"]]
    sections += [
        "## Patterns",
        "Where to look for findings. The costs are means per run, the counts are sums over the runs. A later review is "
        "a full review after the first one of its stage.",
        rows(["Input", "Option", *STEPS.values(), "Rejected findings", "Later reviews without a finding"],
             [[f"`{input}`", f"`{option}`", *patterns(counted[input][option])]
              for input, option in itertools.product(inputs, options) if counted[input][option]]),
        f"Left out: {len(lost)} of {len(runs)} runs, {sum(run['cost'] or 0 for run in lost):.2f} of "
        f"{sum(known):.2f} USD.",
        "## Runs",
        rows(["Run", "Option", "Left out", "Cost", "Cost per model", "Time", "Change", "Lines of item documents"],
             [[*name, run["left_out"] or "–", dollars(run["cost"]),
               ", ".join(f"`{model}` {cost:.2f}" for model, cost in run["models"].items()) or "–",
               duration(run["time"]), run["change"] or "–", run["documents"] or "–"]
              for name, run in zip(names, runs)]),
        "## Findings and reviews",
        f"By stage, in the order {', '.join(STAGES)}, without a stage the run does not have. An iteration is a full "
        "review.",
        rows(["Run", "Option", "Findings", "Rejected", "Iterations", "Later reviews", "of them without a finding"],
             [[*name, stages(run["findings"]), run["rejected"], stages(run["iterations"]), run["later_reviews"],
               run["empty_reviews"]] for name, run in zip(names, runs)]),
    ]
    return "\n\n".join(sections) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Writes the measures of an experiment into its folder.")
    parser.add_argument("experiment")
    parser.add_argument("--leave-out", nargs="+", default=[], metavar="run")
    parser.add_argument("--keep", nargs="+", default=[], metavar="run")
    parser.add_argument("--solutions", metavar="folder")
    arguments = parser.parse_args()
    folder = experiment_folder(arguments.experiment)
    records = [record for record in read_runs(folder) if "run" in record]
    if not records:
        sys.exit(f"evaluate.py: no runs in {folder}")
    unknown = {*arguments.leave_out, *arguments.keep} - {record["run"] for record in records}
    if unknown:
        sys.exit(f"evaluate.py: no run named {', '.join(sorted(unknown))}")
    with tempfile.TemporaryDirectory() as temporary:
        runs = [read_run(folder, record, os.path.join(temporary, record["run"]), arguments.leave_out, arguments.keep)
                for record in records]
        solutions = {}
        if arguments.solutions:
            solutions = write_solutions([run for run in runs if not run["left_out"]], arguments.solutions)
    path = os.path.join(folder, "measures.md")
    with open(path, "w") as file:
        file.write(document(arguments.experiment, runs))
    print(f"Wrote {path}")
    for run in runs:
        if run["left_out"]:
            print(f"Left out {run['name']}: {run['left_out']}")
    for solution, name in sorted(solutions.items()):
        print(f"{solution}: {name}")


if __name__ == "__main__":
    main()
