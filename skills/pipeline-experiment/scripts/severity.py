#!/usr/bin/env python3
"""Prepares the findings of the runs for a rating by severity and writes the ratings into `severity.md` of the
experiment's folder, so the options can be compared by what the reviews found and not only by how much.

Usage: severity.py list <file> <experiment> ... [filters]
       severity.py table <ratings> <experiment> ... [filters]
  list       Writes the findings into a new file, for someone who rates them without knowing their run.
  table      Reads the ratings, a line per finding such as `3fa9c1 medium`, and writes `severity.md` into the folder of
             the first experiment. Needs the same experiments and filters as the list.
  --input, --option, --leave-out
             Only the runs of these inputs or options, and without these runs. A run of another experiment than the
             first one is left out as `<experiment>/<run>`.

Run by the skill `pipeline-experiment`. It reads the bundles of the runs, as `evaluate.py` does. A run without a
handover is left out, since it lacks the findings of a stage.

Only the first review of each stage counts, since it shows how good the first version was. The number of later ones
depends on the option. The list leaves out what can reveal the option: the run, the kind, which can name a criterion only
one option has, the doubt and the resolution. Its order and its ids come from a hash, so nothing else has to be kept.
"""

import argparse
import collections
import hashlib
import os
import re
import sys
import tempfile

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from evaluate import STAGES, fetch_branch, rows
from experiment import experiment_folder, git, read_runs
from sources import sections

LEVELS = ["serious", "medium", "minor"]


# MARK: - Read

def first_findings(text):
    """The id, the headline and the problem of each finding of the first review in a findings file."""
    review = next((content for heading, content in sections(text, 2) if heading == "Review 1"), "")
    result = []
    for heading, finding in sections(review, 3):
        number, _, headline = heading.partition(" ")
        problem = re.search(r"^- \*\*Problem\*\*: *(.*?)(?=^- \*\*\w+\*\*:|\Z)", finding, re.M | re.S)
        result.append((number, headline, problem.group(1).strip() if problem else ""))
    return result


def read_findings(folder, record):
    """The findings of the first reviews of a run by stage, or `None` without its handover."""
    with tempfile.TemporaryDirectory() as temporary:
        repository = os.path.join(temporary, "run.git")
        branch = fetch_branch(folder, record, repository)
        paths = git(repository, "diff", "--name-only", record["commit"], branch).splitlines() if branch else []
        if not any(path.endswith("/4-handover.md") for path in paths):
            return None
        result = {}
        for path in paths:
            if match := re.search(r"/(\d)-\w+-findings\.md$", path):
                # A file the run moved to `done/` has no content at its earlier path.
                if text := git(repository, "show", f"{branch}:{path}"):
                    result[STAGES[int(match.group(1)) - 1]] = first_findings(text)
        return result


def collect(experiments, inputs, options, left_out):
    """The runs that count, and their findings in an order that does not tell their run."""
    runs, findings, unknown = [], [], {*inputs, *options, *left_out}
    for experiment in experiments:
        folder = experiment_folder(experiment)
        for record in read_runs(folder):
            if "run" not in record:
                continue
            input, option = record["run"].rsplit("-", 1)[0], record["option"]["label"]
            names = {f"{experiment}/{record['run']}"} | ({record["run"]} if experiment == experiments[0] else set())
            unknown -= {*names, input, option}
            if names & set(left_out) or (inputs and input not in inputs) or (options and option not in options):
                continue
            stages = read_findings(folder, record)
            name = record["run"] if experiment == experiments[0] else f"{experiment}/{record['run']}"
            if stages is None:
                print(f"Left out {name}: no handover")
                continue
            runs.append({"name": name, "input": input, "option": option})
            for stage, found in stages.items():
                for number, headline, problem in found:
                    id = hashlib.sha256(f"{experiment}/{record['run']}/{stage}/{number}".encode()).hexdigest()[:6]
                    findings.append({"id": id, "run": name, "input": input, "option": option, "stage": stage,
                                     "number": number, "headline": headline, "problem": problem})
    if unknown:
        sys.exit(f"severity.py: no run, input or option named {', '.join(sorted(unknown))}")
    if not findings:
        sys.exit("severity.py: no findings")
    if len({finding["id"] for finding in findings}) < len(findings):
        sys.exit("severity.py: two findings have the same id")
    return runs, sorted(findings, key=lambda finding: finding["id"])


def read_ratings(text, findings):
    """The level by the id of a finding. Every finding has to be rated once."""
    ratings, problems = {}, []
    for line in filter(None, map(str.strip, text.splitlines())):
        id, _, level = line.partition(" ")
        if level not in LEVELS or id in ratings:
            problems.append(f"`{line}` is no rating or repeats one")
        ratings[id] = level
    ids = {finding["id"] for finding in findings}
    problems += [f"{id} is not rated" for id in sorted(ids - set(ratings))]
    problems += [f"{id} is no finding" for id in sorted(set(ratings) - ids)]
    if problems:
        sys.exit("severity.py: " + "\n".join(problems))
    return ratings


# MARK: - Write

def listing(findings):
    parts = ["# Findings"]
    for finding in findings:
        parts += [f"## {finding['id']} {finding['headline']}", f"Stage: {finding['stage']}", finding["problem"]]
    return "\n\n".join(filter(None, parts)) + "\n"


def document(experiment, runs, findings, ratings):
    def counts(**values):
        chosen = [ratings[finding["id"]] for finding in findings
                  if all(finding[key] == value for key, value in values.items())]
        return [collections.Counter(chosen)[level] for level in LEVELS]

    groups = list(dict.fromkeys((run["input"], run["option"]) for run in runs))
    overview, stages = [], []
    for input, option in groups:
        number = sum((run["input"], run["option"]) == (input, option) for run in runs)
        name = [f"`{input}`", f"`{option}`"]
        overview.append([*name, number, *(f"{count / number:.2f}" for count in counts(input=input, option=option))])
        stages.append([*name, *(" / ".join(map(str, counts(input=input, option=option, stage=stage)))
                                for stage in STAGES)])
    levels = [level.capitalize() for level in LEVELS]
    ordered = sorted(findings, key=lambda finding: (LEVELS.index(ratings[finding["id"]]), finding["input"],
                                                    finding["run"], STAGES.index(finding["stage"]), finding["number"]))
    return "\n\n".join([
        f"# Severity: {experiment}",
        "Generated by `severity.py` of `pipeline-experiment`. Do not edit.",
        "The findings of the first review of each stage, rated without knowing their run. The levels are described in "
        "[Severity](../../docs/experiment-design.md#severity).",
        "## Options",
        "The mean number of findings per run.",
        rows(["Input", "Option", "Runs", *levels], overview),
        "## Stages",
        f"The sum over the runs, in the order {', '.join(LEVELS)}.",
        rows(["Input", "Option", *STAGES], stages),
        "## Runs",
        rows(["Run", "Option", *levels],
             [[f"`{run['name']}`", f"`{run['option']}`", *counts(run=run["name"])] for run in runs]),
        "## Findings",
        rows(["Severity", "Run", "Stage", "Finding"],
             [[ratings[finding["id"]], f"`{finding['run']}`", finding["stage"],
               f"{finding['number']} {finding['headline']}".replace("|", "\\|")] for finding in ordered]),
    ]) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Compares the findings of an experiment by severity.")
    parser.add_argument("command", choices=["list", "table"])
    parser.add_argument("file")
    parser.add_argument("experiments", nargs="+", metavar="experiment")
    parser.add_argument("--input", nargs="+", default=[])
    parser.add_argument("--option", nargs="+", default=[])
    parser.add_argument("--leave-out", nargs="+", default=[], metavar="run")
    arguments = parser.parse_args()
    if arguments.command == "list" and os.path.exists(arguments.file):
        sys.exit(f"severity.py: {arguments.file} exists")
    runs, findings = collect(arguments.experiments, arguments.input, arguments.option, arguments.leave_out)
    if arguments.command == "list":
        path, text = arguments.file, listing(findings)
    else:
        with open(arguments.file) as file:
            ratings = read_ratings(file.read(), findings)
        path = os.path.join(experiment_folder(arguments.experiments[0]), "severity.md")
        text = document(arguments.experiments[0], runs, findings, ratings)
    with open(path, "w") as file:
        file.write(text)
    print(f"Wrote {path}: {len(findings)} findings of {len(runs)} runs")


if __name__ == "__main__":
    main()
