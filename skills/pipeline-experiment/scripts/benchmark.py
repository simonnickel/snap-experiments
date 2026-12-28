#!/usr/bin/env python3
"""Prints where the cost of the pipeline runs of an experiment went, as rows for the tables of `docs/benchmark.md`.

Usage: benchmark.py <experiment> <option> [--leave-out <run> ...]
  <option>     The label of an option whose runs went through the pipeline.
  --leave-out  Runs that do not count, such as an interrupted one.

Run by the skill `pipeline-experiment`. It changes nothing and only prints two tables with a row per input. It needs the transcripts
that Claude Code keeps on the machine of the run for a limited time.

- The values are those of `metrics.py` of `snap-pipeline`, but the main session counts from its first turn, since the
  session of a run holds nothing else.
- The self-review counts as work, a check of a fix as a review. The start context is a part of all steps.
- The cost is in USD at list price. The time is the sum of the steps, without the main session.
"""

import argparse
import collections
import glob
import os
import statistics
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from experiment import SNAP, experiment_folder, read_runs
sys.path.insert(0, os.path.join(SNAP, "agents", "skills", "snap-pipeline", "scripts"))
import metrics

STEPS = {"make": "Work", "review": "Reviews", "resolve": "Resolving"}


def add_transcript(path, run, main=False):
    """Adds the cost and the time of a transcript to the values of a run."""
    stage, step = (metrics.MAIN, "run") if main else ("Unknown", "run")
    usage, transcript = metrics.new_usage(), metrics.Transcript()

    def close():
        run["stages"][stage] += metrics.dollars(usage["cost"])
        run["steps"][step] += metrics.dollars(usage["cost"])
        run["start"] += metrics.dollars(usage["start_cost"])
        if not main:
            run["time"] += sum((end - begin).total_seconds() for begin, end in usage["intervals"])

    for entry in metrics.read_entries(path):
        if entry.get("type") == "assistant":
            metrics.add_turn(usage, entry, transcript)
        elif entry.get("type") == "user":
            match = None if main else metrics.TAG.search(metrics.text_of(entry["message"].get("content", "")))
            if match:
                close()
                (stage, step), usage = metrics.stage_and_step(match), metrics.new_usage()
            metrics.add_time(usage, entry)
    close()


def read_run(session):
    """The cost of a run by stage and step, the part of it for the start context and the time. None without a transcript."""
    path = metrics.find_session(session)
    if path is None:
        return None
    run = {"stages": collections.Counter(), "steps": collections.Counter(), "start": 0, "time": 0}
    add_transcript(path, run, main=True)
    for subagent in glob.glob(os.path.join(path[:-len(".jsonl")], "subagents", "*.jsonl")):
        add_transcript(subagent, run)
    return run


def table(columns, rows):
    return "\n".join(f"| {' | '.join(row)} |" for row in [columns, ["---"] * len(columns), *rows])


def render(groups):
    """The two tables for the runs by the name of their row, such as an input."""
    def mean(runs, value):
        return statistics.mean(value(run) for run in runs)

    def dollars(value):
        return f"{value:.2f}"

    def total(run):
        return sum(run["stages"].values())

    steps, stages = [], []
    names = [*metrics.STAGES, metrics.MAIN]
    if any(run["stages"]["Unknown"] for runs in groups.values() for run in runs):
        names.append("Unknown")
    for name, runs in groups.items():
        cost = mean(runs, total)
        steps.append([name, str(len(runs)), dollars(cost), f"{dollars(min(map(total, runs)))} to {dollars(max(map(total, runs)))}",
                      f"{mean(runs, lambda run: run['time']) / 60:.0f} min",
                      *[dollars(mean(runs, lambda run: run["steps"][step])) for step in STEPS],
                      dollars(mean(runs, lambda run: run["stages"][metrics.MAIN])),
                      f"{mean(runs, lambda run: run['start']) / cost:.0%}"])
        stages.append([name, *[dollars(mean(runs, lambda run: run["stages"][stage])) for stage in names]])
    return "\n\n".join([
        table(["Input", "Runs", "Cost", "Range", "Time", *STEPS.values(), metrics.MAIN, "Start context"], steps),
        table(["Input", *names], stages)])


def main():
    parser = argparse.ArgumentParser(description="Prints where the cost of the pipeline runs of an experiment went.")
    parser.add_argument("experiment")
    parser.add_argument("option", help="the label of an option whose runs went through the pipeline")
    parser.add_argument("--leave-out", nargs="+", default=[], metavar="run")
    arguments = parser.parse_args()

    groups = {}
    for record in read_runs(experiment_folder(arguments.experiment)):
        if "run" not in record or record["option"]["label"] != arguments.option or record["run"] in arguments.leave_out:
            continue
        run = read_run(record["session"])
        if run is None:
            print(f"No transcript of {record['run']}, so it is left out", file=sys.stderr)
        elif not any(run["steps"][step] for step in STEPS):
            print(f"No pipeline step in {record['run']}, so it is left out", file=sys.stderr)
        else:
            groups.setdefault(f"`{record['run'].rsplit('-', 1)[0]}`", []).append(run)
    if not groups:
        sys.exit("benchmark.py: no run to show")
    print(render(groups))
    for warning in metrics.WARNINGS:
        print(f"Warning: {warning}", file=sys.stderr)


if __name__ == "__main__":
    main()
