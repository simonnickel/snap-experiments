#!/usr/bin/env python3
"""Lists what the runs of an experiment noted themselves and where they failed, as the sources of its findings.

Usage: sources.py <experiment> [--run <run> ...]
  --run  Lists only these runs. The failed tool calls of all runs together are long, so this helps to read in parts.

Run by the skill `pipeline-experiment`. It changes nothing and only prints, since the output of a tool call can hold
private content and the records are public. It reads the bundles of the runs, as `evaluate.py` does. The failed tool
calls need the transcripts that Claude Code keeps on the machine that ran the experiment.

- Learnings: `## Learnings` of `4-handover.md`.
- Stage findings: the headline of each finding, marked when it was doubted or rejected.
- Ideas: each line the run added to or changed in `docs/todo/ideas.md`.
- Failed tool calls: grouped by the line of the output that names the reason, with the number of calls and the runs. A
  call can fail on purpose, such as a test before the fix.
"""

import argparse
import glob
import os
import re
import sys
import tempfile

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from evaluate import fetch_branch
from experiment import experiment_folder, git, read_runs
from transcripts import PROJECTS, WIDTH, calls

# What names the reason of a failed call, the clearest first, since an output can also quote code and documents.
REASONS = [r"^\(eval\):|^Permission for this|^xcodebuild: error:|Operation not permitted",
           r"error:|No such file|command not found|timed out", r"failed"]
# The start of a line that is part of a document, a diff or a table.
QUOTED = re.compile(r"[-+|#>] ?")


# MARK: - Documents

def sections(text, level):
    """The heading and the text below it for each heading of a level, up to the next one of the same or a higher level.
    A line in a code block is no heading."""
    result, inside, code = [], False, False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            code = not code
        heading = None if code else re.match(r"(#+) (.*)", line)
        if heading and len(heading.group(1)) <= level:
            inside = len(heading.group(1)) == level
            if inside:
                result.append((heading.group(2).strip(), []))
        elif inside:
            result[-1][1].append(line)
    return [(heading, "\n".join(lines).strip()) for heading, lines in result]


def learnings(handover):
    """The text of the learnings of a handover, or `None` without any."""
    return next((text for heading, text in sections(handover, 2) if heading.startswith("Learnings")), None) or None


def headlines(findings):
    """The headline of each finding of a findings file, with its doubt and its rejection."""
    result = []
    for heading, finding in sections(findings, 3):
        marks = ["doubted"] if re.search(r"^\s*- \*\*Doubt\*\*", finding, re.M) else []
        if re.search(r"^\s*- \*\*Resolution\*\*: *rejected", finding, re.M | re.I):
            marks.append("rejected")
        result.append(heading + (f" ({', '.join(marks)})" if marks else ""))
    return result


def added_ideas(diff):
    return [line[1:].strip() for line in diff.splitlines() if re.match(r"\+\s*- ", line)]


def read_documents(folder, record):
    """The learnings, the headlines by findings file and the ideas of a run, or `None` without its branch."""
    with tempfile.TemporaryDirectory() as temporary:
        repository = os.path.join(temporary, "run.git")
        branch = fetch_branch(folder, record, repository)
        if not branch:
            return None
        handover, findings = "", {}
        for path in git(repository, "diff", "--name-only", record["commit"], branch).splitlines():
            name = os.path.basename(path)
            if name == "4-handover.md" or re.fullmatch(r"\d-\w+-findings\.md", name):
                # A file the run deleted has no content on its branch.
                text = git(repository, "show", f"{branch}:{path}") or ""
                if name == "4-handover.md":
                    handover = text or handover
                elif text:
                    findings[name] = headlines(text)
        ideas = git(repository, "diff", record["commit"], branch, "--", "docs/todo/ideas.md") or ""
        return learnings(handover), findings, added_ideas(ideas)


# MARK: - Tool calls

def reason(output):
    """The line of a failed call that names why it failed, without what differs between calls of the same kind."""
    lines = [line.strip() for line in output.splitlines() if line.strip() and not re.match(r"Exit code \d+$", line)]
    own = [line for line in lines if not QUOTED.match(line)]
    line = next((line for pattern in REASONS for line in own if re.search(pattern, line, re.I)),
                lines[-1] if lines else "no output")
    if "no matches found" in line:
        return "no matches found"
    line = re.sub(r'"[^"]+"', '"<name>"', line)
    line = re.sub(r"(?<![\w.])~?/[^\s:'\"]+", "<path>", line)
    return re.sub(r"\d+", "<n>", line)[:WIDTH]


def failed_calls(records):
    """The runs of the failed calls by reason, with a run for each call, the most frequent reason first."""
    groups = {}
    for record in records:
        for _, _, output, failed in calls(record["session"]):
            if failed:
                groups.setdefault(reason(output), []).append(record["run"])
    return sorted(groups.items(), key=lambda group: -len(group[1]))


# MARK: - Print

def main():
    parser = argparse.ArgumentParser(description="Lists the sources of the findings of an experiment.")
    parser.add_argument("experiment")
    parser.add_argument("--run", nargs="+", default=[])
    arguments = parser.parse_args()
    folder = experiment_folder(arguments.experiment)
    records = [record for record in read_runs(folder) if "run" in record]
    if not records:
        sys.exit(f"sources.py: no recorded runs in {folder}")
    if unknown := set(arguments.run) - {record["run"] for record in records}:
        sys.exit(f"sources.py: no run {', '.join(sorted(unknown))}")
    records = [record for record in records if not arguments.run or record["run"] in arguments.run]

    for record in records:
        print(f"\n# {record['run']} ({record['option']['label']})")
        documents = read_documents(folder, record)
        if documents is None:
            print("\nNo bundle, so its documents are missing here.")
            continue
        learned, findings, ideas = documents
        print(f"\n## Learnings\n\n{learned or 'None'}")
        print(f"\n## Stage findings: {sum(map(len, findings.values()))}\n")
        for name, titles in sorted(findings.items()):
            print(f"- {name}: {len(titles)}")
            for title in titles:
                print(f"  - {title}")
        print(f"\n## Ideas: {len(ideas)}\n")
        for idea in ideas:
            print(idea)

    groups = failed_calls(records)
    print(f"\n# Failed tool calls: {sum(len(runs) for _, runs in groups)}\n")
    for record in records:
        if not glob.glob(f"{PROJECTS}/*/{record['session']}.jsonl"):
            print(f"No transcript of {record['run']}")
    for line, runs in groups:
        print(f"- {len(runs)}x {line}\n  {', '.join(dict.fromkeys(runs))}")


if __name__ == "__main__":
    main()
