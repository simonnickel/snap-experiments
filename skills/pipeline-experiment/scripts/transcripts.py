#!/usr/bin/env python3
"""Searches the transcripts of an experiment for what a run should not have seen and for commands that were denied.

Usage: transcripts.py <experiment>

Run by the skill `pipeline-experiment`. It changes nothing and only prints, since a transcript can hold private content
and the records are public. It needs the transcripts that Claude Code keeps on the machine that ran the experiment.

- Mentions: each line of a command or its output that names `snap-experiments`, `docs/experiments` or the session or the
  clone of another run, with the runs it appears in. The name alone does not count, so read whether the run saw content.
  What the agents of a run tell each other is left out, since it repeats the rule not to read these places.
- Denied: each command that Claude Code denied, and each that the sandbox denied, also in part.
"""

import argparse
import glob
import json
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from experiment import clones_folder, experiment_folder, read_runs

PROJECTS = os.path.join(os.environ.get("CLAUDE_CONFIG_DIR", os.path.expanduser("~/.claude")), "projects")
# The tools that pass text between the agents of a run or load its instructions.
MESSAGES = ["Agent", "SendMessage", "SubagentHandback", "Skill"]
SANDBOX = "Operation not permitted"
# The number of characters of a line that is printed.
WIDTH = 200


def calls(session):
    """The tool, the input and the output of each tool call of a session and its subagents, and whether it failed."""
    main = os.path.join(PROJECTS, "*", session)
    for path in sorted(glob.glob(f"{main}.jsonl") + glob.glob(f"{main}/subagents/*.jsonl")):
        inputs = {}
        with open(path) as file:
            for line in file:
                content = (json.loads(line).get("message") or {}).get("content")
                for part in content if isinstance(content, list) else []:
                    if part.get("type") == "tool_use":
                        inputs[part["id"]] = part["name"], "\n".join(map(str, part["input"].values()))
                    elif part.get("type") == "tool_result" and part.get("tool_use_id") in inputs:
                        output = part.get("content") or ""
                        if isinstance(output, list):
                            output = "\n".join(item.get("text", "") for item in output)
                        yield *inputs[part["tool_use_id"]], output, bool(part.get("is_error"))


def search(records, experiment):
    """The lines that mention a place a run should not read, each with its runs, and the denied commands."""
    clones = os.path.dirname(clones_folder(experiment))
    mentions, denied = {}, []
    for record in records:
        run = record["run"]
        others = [re.escape(other["session"]) for other in records if other["run"] != run]
        own = re.escape(f"{experiment}/{run}")
        places = re.compile("|".join(["snap-experiments", "docs/experiments", *others,
                                      rf"{re.escape(clones)}/(?!{own}(?![\w-]))[\w.-]+/\w"]))
        for tool, command, output, failed in calls(record["session"]):
            if tool in MESSAGES:
                continue
            for line in f"{command}\n{output}".splitlines():
                if match := places.search(line):
                    start = max(0, match.start() - WIDTH // 2)
                    runs = mentions.setdefault(line[start:start + WIDTH].strip(), [])
                    if run not in runs:
                        runs.append(run)
            reason = next((line for line in output.splitlines() if SANDBOX in line), None)
            if failed and output.startswith("Permission for this"):
                reason = output.splitlines()[0]
            if reason:
                denied.append((run, reason[:WIDTH], " ".join(command.split())[:WIDTH]))
    return mentions, denied


def main():
    parser = argparse.ArgumentParser(description="Searches the transcripts of the runs of an experiment.")
    parser.add_argument("experiment")
    experiment = parser.parse_args().experiment
    records = [record for record in read_runs(experiment_folder(experiment)) if "run" in record]
    for record in records:
        if not glob.glob(f"{PROJECTS}/*/{record['session']}.jsonl"):
            print(f"No transcript of {record['run']}")
    mentions, denied = search(records, experiment)
    print(f"\nMentions of this repository or another run: {len(mentions)}")
    for line, runs in mentions.items():
        print(f"- {line}\n  {', '.join(runs)}")
    print(f"\nDenied commands: {len(denied)}")
    for run, reason, command in denied:
        print(f"- {run}: {command}\n  {reason}")


if __name__ == "__main__":
    main()
