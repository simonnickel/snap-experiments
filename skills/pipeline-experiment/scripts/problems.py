#!/usr/bin/env python3
"""Prepares the problems of the finished changes for a rating by severity and counts the ratings, so the options can be
compared by what their changes got wrong.

Usage: problems.py list <file> <experiment> [filters]
       problems.py table <ratings> <experiment> [filters]
  list         Writes the problems into a new file, for someone who rates them without knowing their runs.
  table        Reads the ratings, a line per problem such as `3fa9c1 medium`, and writes `problem-severity.md` into the
               folder of the experiment.
  --leave-out, --keep
               Which runs count, as in `evaluate.py`. Use the same ones.

Run by the skill `pipeline-experiment`. It reads the runs that count as `evaluate.py` does, and the problems from
`problems.md` of the experiment's folder, which the session writes. That file has a table with these columns:

  Input    The input, such as `flow-layout`.
  Id       The id of the problem within the input, such as `P1`.
  Runs     The numbers of the runs that have the problem, such as `1, 3`.
  Problem  What goes wrong, without anything that reveals a run or an option, since the rater reads it.

A problem that differs between runs, such as when the documentation of some tells a part of it, has a row for each form.
The order of the list and its ids come from a hash of the row, so nothing else has to be kept, but a row that changes
after the rating has to be rated again.
"""

import argparse
import collections
import hashlib
import math
import os
import re
import statistics
import sys
import tempfile

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from evaluate import BASELINE, read_run, rows
from experiment import experiment_folder, read_runs
from severity import LEVELS, read_ratings

COLUMNS = ["Input", "Id", "Runs", "Problem"]
# The levels that are counted together, by the name of the count.
COUNTS = {"Serious and medium": ["serious", "medium"], "Serious": ["serious"]}


# MARK: - Read

def read_problems(text, runs):
    """The problems of the table, in an order that does not tell their runs."""
    problems, errors, seen = [], [], set()
    names = {run["name"] for run in runs}
    lines = [[cell.strip().strip("`") if index < 3 else cell.strip()
              for index, cell in enumerate(re.split(r"(?<!\\)\|", line.strip())[1:-1])]
             for line in text.splitlines() if line.startswith("|")]
    if lines[:1] != [COLUMNS]:
        sys.exit(f"problems.py: the table needs the columns {', '.join(COLUMNS)}")
    for line in lines[2:]:
        if len(line) != len(COLUMNS):
            errors.append(f"a row does not have {len(COLUMNS)} columns: {' | '.join(line)[:80]}")
            continue
        input, number, found, problem = line
        found = [f"{input}-{run}" for run in sorted(re.findall(r"[^\s,]+", found), key=lambda run: (len(run), run))]
        errors += [f"{number}: no run {run} that counts" for run in found if run not in names]
        errors += [f"{number}: {run} is named twice" for run in found if (number, run) in seen or found.count(run) > 1]
        errors += [f"{number}: no run is named"] if not found else []
        seen |= {(number, run) for run in found}
        id = hashlib.sha256("/".join([input, number, *found, problem]).encode()).hexdigest()[:6]
        problems.append({"id": id, "input": input, "number": number, "runs": found, "problem": problem})
    if errors or not problems:
        sys.exit("problems.py: " + ("\n".join(errors) or "no problems"))
    return sorted(problems, key=lambda problem: problem["id"])


# MARK: - Count

def count(problems, ratings, run, levels):
    return sum(run["name"] in problem["runs"] and ratings[problem["id"]] in levels for problem in problems)


def difference(baseline, option):
    """How many more problems an option has per run, and the standard error, which needs two runs of each."""
    value = statistics.mean(option) - statistics.mean(baseline)
    if min(len(baseline), len(option)) < 2:
        return value, None
    return value, math.sqrt(sum(statistics.variance(counts) / len(counts) for counts in (baseline, option)))


# MARK: - Write

def listing(problems):
    # Only the table needs an escaped `|`.
    parts = [f"## {problem['id']}\n\n{problem['problem']}".replace("\\|", "|") for problem in problems]
    return "\n\n".join(["# Problems", *parts]) + "\n"


def document(experiment, runs, problems, ratings):
    options, differences = [], []
    groups = collections.defaultdict(dict)
    for run in runs:
        groups[run["input"]].setdefault(run["option"], []).append(run)
    for input, group in groups.items():
        counts = {(option, name): [count(problems, ratings, run, levels) for run in found]
                  for option, found in group.items() for name, levels in COUNTS.items()}
        for option, found in group.items():
            options.append([f"`{input}`", f"`{option}`", len(found),
                            *(f"{statistics.mean(counts[option, name]):.1f}" for name in COUNTS)])
            if option == BASELINE or BASELINE not in group:
                continue
            for name in COUNTS:
                value, error = difference(counts[BASELINE, name], counts[option, name])
                # Rounding must not decide when the difference is exactly twice the error.
                clear = "–" if error is None else "yes" if abs(value) > 2 * error + 1e-9 else "no"
                differences.append([f"`{input}`", f"`{option}`", name, f"{value:+.1f}".replace("-", "−"),
                                    "–" if error is None else f"{error:.2f}", clear])
    ordered = sorted(problems, key=lambda problem: (problem["input"], LEVELS.index(ratings[problem["id"]]),
                                                    int(re.sub(r"\D", "", problem["number"]) or 0)))
    return "\n\n".join([
        f"# Problem Severity: {experiment}",
        "Generated by `problems.py` of `pipeline-experiment`. Do not edit.",
        "The problems of the finished changes, rated without knowing their runs. The levels are described in "
        "[Severity](../../docs/experiment-design.md#severity).",
        "## Options",
        "The mean number of problems per run.",
        rows(["Input", "Option", "Runs", *COUNTS], options),
        "## Differences",
        f"How many more problems per run an option has than `{BASELINE}`. A difference is clear when it is more than "
        "twice its standard error.",
        rows(["Input", "Option", "Problems", "Difference", "Standard error", "Clear"], differences),
        "## Runs",
        rows(["Run", "Option", *(level.capitalize() for level in LEVELS)],
             [[f"`{run['name']}`", f"`{run['option']}`", *(count(problems, ratings, run, [level]) for level in LEVELS)]
              for run in runs]),
        "## Problems",
        rows(["Input", "Id", "Severity", "Runs", "Problem"],
             [[f"`{problem['input']}`", problem["number"], ratings[problem["id"]],
               ", ".join(run.rsplit("-", 1)[1] for run in problem["runs"]), problem["problem"]]
              for problem in ordered]),
    ]) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Compares the finished changes of an experiment by their problems.")
    parser.add_argument("command", choices=["list", "table"])
    parser.add_argument("file")
    parser.add_argument("experiment")
    parser.add_argument("--leave-out", nargs="+", default=[], metavar="run")
    parser.add_argument("--keep", nargs="+", default=[], metavar="run")
    arguments = parser.parse_args()
    if arguments.command == "list" and os.path.exists(arguments.file):
        sys.exit(f"problems.py: {arguments.file} exists")
    folder = experiment_folder(arguments.experiment)
    records = [record for record in read_runs(folder) if "run" in record]
    unknown = {*arguments.leave_out, *arguments.keep} - {record["run"] for record in records}
    if unknown:
        sys.exit(f"problems.py: no run named {', '.join(sorted(unknown))}")
    with tempfile.TemporaryDirectory() as temporary:
        runs = [read_run(folder, record, os.path.join(temporary, record["run"]), arguments.leave_out, arguments.keep)
                for record in records]
    for run in runs:
        if run["left_out"]:
            print(f"Left out {run['name']}: {run['left_out']}")
    runs = [run for run in runs if not run["left_out"]]
    with open(os.path.join(folder, "problems.md")) as file:
        problems = read_problems(file.read(), runs)
    if arguments.command == "list":
        path, text = arguments.file, listing(problems)
    else:
        with open(arguments.file) as file:
            ratings = read_ratings(file.read(), problems)
        path = os.path.join(folder, "problem-severity.md")
        text = document(arguments.experiment, runs, problems, ratings)
    with open(path, "w") as file:
        file.write(text)
    print(f"Wrote {path}: {len(problems)} problems of {len(runs)} runs")


if __name__ == "__main__":
    main()
