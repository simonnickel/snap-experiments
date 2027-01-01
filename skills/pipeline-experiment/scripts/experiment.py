#!/usr/bin/env python3
"""Starts the runs of a pipeline experiment, so a change to the pipeline can be judged by its runs.

Usage: experiment.py run <experiment> <name> <input> [--option <label>] [--runs <n>] [--parallel <n>]
       experiment.py bundle <experiment>

`run` starts the runs of an input, from the checkout of the repository the item belongs to, such as a package. `<name>`
is a short name of the input, such as `flow-layout`, which the runs are numbered by, such as `flow-layout-1`. `bundle`
writes the bundles of an experiment again from its clones, such as after a run was interrupted or resumed by hand.

The script uses the checkout of `snap/` that `snap-experiments/`, the repository of the script, is set up with by
`snap-setup-project`. An experiment is the folder `records/<experiment>/` of `snap-experiments/`:

- `options.json`, the options to test, written before the runs. A list of objects, each with a unique `label`, the
  `model` and the `effort` of the session, and optionally `instructions` appended to the system prompt of the run and a
  `commit` of `snap/` whose pipeline the run reads. The model is a full id, since an alias such as `opus` moves to a
  newer model. A `prompt` starts a plain session instead of the pipeline, with `{input}` in the place of the input. The
  option labeled `baseline` is the one `evaluate.py` compares the others with. The steps of a pipeline run take their
  model and effort from its level and not from the session, so an option with other ones needs a `commit` with a changed
  level. For example:

      [
        {"label": "baseline", "model": "claude-opus-5-6", "effort": "medium"},
        {"label": "sonnet-reviews", "model": "claude-opus-5-6", "effort": "medium",
         "instructions": "Start every review subagent with the model sonnet."},
        {"label": "plain", "model": "claude-opus-5-6", "effort": "medium", "prompt": "Make this change: {input}"},
        {"label": "new-review", "model": "claude-opus-5-6", "effort": "medium", "commit": "experiment/new-review"}
      ]

- `runs.jsonl`, the record of what each run ran with, one JSON object per run, appended by the script.
- `bundles/<run>.bundle`, a Git bundle with the commits of the `pipeline/` branches of a run since its start commit,
  written by the script. It needs the start commit, so it is fetched in a repository that holds it.
- `results/<run>.json`, what Claude Code reports at the end of a run, written by the script. It holds the cost of
  the run in USD at list price (`total_cost_usd`), also per model (`modelUsage`), both including the subagents.
  The file is empty for an interrupted run and does not cover a part resumed by hand. The script keeps only the fields
  in `RESULT_FIELDS`, since the report also holds details of the account, such as when its login expires. A report that
  is not JSON stays as it is. The time of a run is taken from its `metrics.md`, which a plain session does not write,
  since the `duration_ms` of the report appears to leave out the time a session waits for a subagent.
- Other files, such as notes and the comparison, which the script does not touch.

The script starts `--runs` runs of the input, such as an idea, an item id or a task description, for each option, or
only for the one named by `--option`, such as to replace a lost run. It starts one run of each option in turn, so the
options run under a similar load, and up to `--parallel` runs at the same time. `parallel` in the record of a run
states that number, since the times of runs are only comparable under the same load. After `FAILED_SESSIONS` failed
sessions, such as at the usage limit, it starts no further run. Each run is a headless `claude -p` session with
`/snap-pipeline <input>` as its prompt, unless its option has one. It runs without hooks, such as the status hooks of
SNAP, since a commit under test has the hooks of its own time, so the options would start with different context.

A run reads the pipeline of `snap/` at the commit of its option, or without one at the current commit of `snap/`. Its
session starts in a worktree of its own, detached at that commit, under `.worktrees/experiments/<experiment>/` of the
main worktree of `snap/`. The worktree is set up with itself as its checkout, so the session reads the instructions
and the skills of that commit, while the main worktree and the sessions of other projects keep reading theirs. A
change to the pipeline is tested by committing it, such as on a branch, and naming the commit in an option. An
`AGENTS.md` of `snap/` without the import of `.snap/` would leave the session without instructions, so the script
rejects such a commit before any run starts.

Each run works on its item in a clone of its own, `<workspace>-experiments/<experiment>/<run>/<repository>`, next to the
workspace folder that holds `snap/`, so no parent folder of the clone holds the records. The clone holds only `main` at
the start commit and its history, without the objects of other branches, so a run does not find the solution of an
earlier one. It has no remote, so a run cannot fetch or push the branches of the repository. It is not set up with SNAP,
so the session is not offered a second version of the skills. The start commit is the commit under test for an item of
`snap/`, so the item's worktree holds the pipeline under test, and otherwise the current commit of the checkout the
script is started from. The script rejects an input that names an item of the checkout whose folder is missing at the
start commit, such as an uncommitted one, since the clone would hold no task. The session gets access to the clone with
`--add-dir`, and the appended system prompt names it.

The access of a run is limited, since nobody watches it and the records would change its result:

- The sandbox of Claude Code limits its shell commands, and `permissions` its file tools. Both read and write only the
  run's worktree of `snap/`, which includes reading the repository of `snap/`, its clone and its temporary folder. Shell
  commands also use the folders of Xcode and SwiftPM.
- Of the transcripts, it reads only its own, which `metrics.py` needs. The other runs of
  the call are covered, a session started later by something else is not.
- It reaches only `ALLOWED_DOMAINS`, without a login, and has no web tools and no connectors.
- `run-xcodebuild.sh` runs outside of the sandbox, for the reason stated in it.
- The local settings of `snap/` are left out, since they give a session access to every package and to the records.

The clone, `DerivedData/`, the `logs/` of xcodebuild and the copy of `run-xcodebuild.sh` lie in the folder of the run.
The temporary folder is `/private/tmp/snap-run-<start of the session id>`, since Claude Code falls back to a folder
shared by all sessions when the path is long.

The autonomous mode, the clone and the start commit of the item, the rule not to read experiments and the option's
instructions are appended to the system prompt, so they do not become part of the item. A plain session is told to work
without asking instead of the autonomous mode, and is not told to follow the skills. Claude Code records the
appended system prompt with the session and sends it again when the session is resumed, until the conversation is
compacted, so a run resumed after a compaction loses them. The record of a run is written before the session starts,
so a run that is interrupted or still running is part of the experiment. It holds `pipeline`, the commit the run read,
next to `commit`, the commit the item's branch starts from in `repository`. Calls from different commits and
repositories can add to the same experiment. The name of a run does not tell its option, so its change can be judged
without knowing it.

The script deletes no clone and no worktree.
"""

import argparse
import itertools
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import uuid
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

REQUIRED_FIELDS = ["label", "model", "effort"]
OPTION_FIELDS = [*REQUIRED_FIELDS, "instructions", "commit", "prompt"]
# The values of `claude --effort`, which only warns about another value and runs with the default effort.
EFFORTS = ["low", "medium", "high", "xhigh", "max"]
# The fields of the report of Claude Code that are kept: how the run ended, its final message, its cost and its tokens.
RESULT_FIELDS = ["subtype", "is_error", "errors", "api_error_status", "terminal_reason", "result",
                 "permission_denials", "total_cost_usd", "modelUsage"]
# The folder of the worktrees the runs start in, below `.worktrees/` of the main worktree of `snap/`.
RUN_WORKTREES = os.path.join(".worktrees", "experiments")
# The number of failed sessions after which a call starts no further run.
FAILED_SESSIONS = 2
# How long a session waits for a background subagent after its last turn, in milliseconds. The default of 10 minutes
# stops a run while a step still works, which mostly affects the slower options and so biases the comparison. Without a
# limit, a subagent that is stuck would block the call.
SUBAGENT_WAIT = 90 * 60 * 1000
# The branches of a run that its bundle holds, named as described in `snap-pipeline-branch`.
RUN_BRANCHES = "pipeline/*"
# The servers the shell commands of a run reach, for the dependencies of the packages.
ALLOWED_DOMAINS = ["github.com", "*.githubusercontent.com"]
# Runs xcodebuild outside of the sandbox of Claude Code. Copied into the folder of each run.
XCODEBUILD = "run-xcodebuild.sh"
# The repository the script lies in: `skills/pipeline-experiment/scripts/experiment.py`.
REPOSITORY = os.path.abspath(os.path.join(os.path.dirname(os.path.realpath(__file__)), *[".."] * 3))
RECORDS = os.path.join(REPOSITORY, "records")
# The checkout of `snap/` the repository is set up with, found by the link to `agents/AGENTS-global.md` in it.
SNAP = os.path.dirname(os.path.dirname(os.path.realpath(os.path.join(REPOSITORY, ".snap", "AGENTS-global.md"))))
SETUP_PROJECT = os.path.join(SNAP, "agents", "setup", "snap-setup-project", "scripts", "setup-project.sh")


def git(folder, *arguments):
    result = subprocess.run(["git", "-C", folder, *arguments], capture_output=True, text=True)
    return result.stdout if result.returncode == 0 else None


def checkout_root():
    root = git(os.getcwd(), "rev-parse", "--show-toplevel")
    if not root:
        sys.exit("experiment.py: not in a git repository")
    return root.strip()


def clones_folder(experiment):
    """The folder of the clones of an experiment, outside of the workspace, so no parent folder holds the records."""
    return os.path.join(f"{os.path.dirname(main_worktree(SNAP))}-experiments", experiment)


def experiment_folder(experiment):
    folder = os.path.join(RECORDS, experiment)
    if not os.path.isdir(folder):
        sys.exit(f"experiment.py: no experiment folder {folder}")
    return folder


def read_options(folder):
    path = os.path.join(folder, "options.json")
    if not os.path.exists(path):
        sys.exit(f"experiment.py: no {path}")
    with open(path) as file:
        options = json.load(file)
    if not isinstance(options, list) or not options:
        sys.exit(f"experiment.py: {path} holds no list of options")
    labels = []
    for option in options:
        missing = [field for field in REQUIRED_FIELDS if not isinstance(option, dict) or not option.get(field)]
        if missing:
            sys.exit(f"experiment.py: an option in {path} has no {' and no '.join(missing)}")
        if not option["model"].startswith("claude-"):
            sys.exit(f"experiment.py: option `{option['label']}` needs a full model id, not `{option['model']}`")
        if option["effort"] not in EFFORTS:
            sys.exit(f"experiment.py: option `{option['label']}` needs an effort of {', '.join(EFFORTS)}, "
                     f"not `{option['effort']}`")
        unknown = set(option) - set(OPTION_FIELDS)
        if unknown:
            sys.exit(f"experiment.py: option `{option['label']}` has unknown fields: {', '.join(sorted(unknown))}")
        if "{input}" not in option.get("prompt", "{input}"):
            sys.exit(f"experiment.py: the prompt of option `{option['label']}` has no `{{input}}`")
        labels.append(option["label"])
    if len(set(labels)) != len(labels):
        sys.exit(f"experiment.py: the labels in {path} are not unique")
    return options


def read_runs(folder):
    path = os.path.join(folder, "runs.jsonl")
    if not os.path.exists(path):
        return []
    with open(path) as file:
        return [json.loads(line) for line in file if line.strip()]


# MARK: - Clone

def create_clone(source, commit, clone):
    """Creates a repository with only `main` at a commit of the source. It fetches instead of using `git clone`, which
    would copy the objects of every branch from a local source."""
    if os.path.exists(clone):
        return False
    os.makedirs(clone)
    steps = [
        ["init", "--quiet", "--initial-branch=main"],
        ["fetch", "--quiet", "--no-tags", source, commit],
        ["reset", "--quiet", "--hard", commit],
    ]
    for step in steps:
        result = subprocess.run(["git", "-C", clone, *step], capture_output=True, text=True)
        if result.returncode != 0:
            print(result.stderr, flush=True)
            return False
    # Names the path of the source.
    os.remove(os.path.join(clone, ".git", "FETCH_HEAD"))
    return True


def write_bundle(clone, commit, path):
    """Writes the branches of a run into a bundle and verifies it. Returns the problems, such as uncommitted changes."""
    if not os.path.isdir(clone):
        return [f"no clone at {clone}"]
    problems = []
    for line in (git(clone, "worktree", "list", "--porcelain") or "").splitlines():
        if line.startswith("worktree "):
            worktree = line[len("worktree "):]
            if git(worktree, "status", "--porcelain") != "":
                problems.append(f"{worktree} has uncommitted changes, which the bundle leaves out")
    count = git(clone, "rev-list", "--count", f"--branches={RUN_BRANCHES}", f"^{commit}")
    if not count or int(count) == 0:
        return [*problems, f"no commits on a `{RUN_BRANCHES}` branch in {clone}, so there is no bundle"]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if git(clone, "bundle", "create", "--quiet", path, f"--branches={RUN_BRANCHES}", f"^{commit}") is None or \
            git(clone, "bundle", "verify", "--quiet", path) is None:
        problems.append(f"{path} could not be written or verified")
    return problems


def has_handover(clone, commit):
    """Whether a branch of a run adds the document of the last stage. Not a problem of its bundle, since a run can end
    without one on purpose, such as for a flawed idea."""
    branches = (git(clone, "for-each-ref", "--format=%(refname)", f"refs/heads/{RUN_BRANCHES}") or "").split()
    return any("/4-handover.md" in (git(clone, "diff", "--name-only", commit, branch) or "") for branch in branches)


def bundle(arguments):
    folder = experiment_folder(arguments.experiment)
    failed = []
    # A record without a name is one of an experiment from before the script made the clones.
    for record in (record for record in read_runs(folder) if "run" in record):
        name = record["run"]
        clone = os.path.join(clones_folder(arguments.experiment), name, record["repository"])
        problems = write_bundle(clone, record["commit"], os.path.join(folder, "bundles", f"{name}.bundle"))
        print("\n".join(f"✗ {name}: {problem}" for problem in problems) or f"✓ {name}", flush=True)
        if problems:
            failed.append(name)
    if failed:
        sys.exit(f"experiment.py: check {', '.join(failed)} before deleting a clone")


# MARK: - Run

def main_worktree(folder):
    """The path of the main worktree of the repository of a folder."""
    for line in (git(folder, "worktree", "list", "--porcelain") or "").splitlines():
        if line.startswith("worktree "):
            return line[len("worktree "):]
    sys.exit(f"experiment.py: no worktree of the repository of {folder}")


def pipeline_commit(option, default):
    """The full hash of the commit of `snap/` whose pipeline the run of an option reads."""
    if not option.get("commit"):
        return default
    commit = git(SNAP, "rev-parse", "--verify", "--quiet", f"{option['commit']}^{{commit}}")
    if not commit:
        sys.exit(f"experiment.py: option `{option['label']}` names `{option['commit']}`, which is no commit of {SNAP}")
    return commit.strip()


def check_pipeline(option, pipeline, root, commit, item_input):
    """Rejects a pipeline without the import of `.snap/`, and an item whose folder the start commit lacks."""
    label = option["label"]
    if not re.search(r"^@\.snap/", git(SNAP, "show", f"{pipeline}:AGENTS.md") or "", re.MULTILINE):
        sys.exit(f"experiment.py: option `{label}` reads `{pipeline[:7]}`, whose AGENTS.md has no import of .snap/, so "
                 "its run would not read the instructions of SNAP")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", item_input):
        return
    folder = f"docs/todo/{item_input}"
    if os.path.isdir(os.path.join(root, folder)) and not git(root, "ls-tree", "-d", commit, folder):
        sys.exit(f"experiment.py: the runs of option `{label}` start from `{commit[:7]}`, which lacks `{folder}/` of "
                 f"{root}, so their clones would hold no task")


def set_up(worktree):
    """Points a worktree of `snap/` to itself, so its session reads the pipeline of its commit."""
    result = subprocess.run([SETUP_PROJECT, "--checkout", worktree, worktree],
                            capture_output=True, text=True)
    if result.returncode != 0:
        print(result.stdout + result.stderr, flush=True)
    return result.returncode == 0


def temporary_folder(session):
    """The temporary folder of a run, so runs do not overwrite the files of each other."""
    return f"/private/tmp/snap-run-{session[:8]}"


def prepare_run_folder(run_folder, temporary):
    """Adds what a session needs next to the clone, with a link to the temporary folder for `run-xcodebuild.sh`."""
    os.makedirs(temporary, exist_ok=True)
    os.symlink(temporary, os.path.join(run_folder, "tmp"))
    shutil.copy(os.path.join(os.path.dirname(os.path.realpath(__file__)), XCODEBUILD), run_folder)


def access_settings(clone, worktree, snap_main, temporary, worktrees):
    """The settings of a session that limit its access, as described at the top. `worktrees` are those of all runs of
    the call, since the transcripts of a parallel run do not exist yet when the session starts."""
    run_folder = os.path.dirname(clone)
    transcripts = os.path.join(os.environ.get("CLAUDE_CONFIG_DIR", os.path.expanduser("~/.claude")), "projects")
    # Claude Code names the folder of a project after its path.
    own, *names = [re.sub(r"[^A-Za-z0-9]", "-", os.path.realpath(path)) for path in [worktree, *worktrees]]
    names += os.listdir(transcripts) if os.path.isdir(transcripts) else []
    others = [os.path.join(transcripts, name) for name in sorted(set(names) - {own})]
    # `/private/var/folders` holds the temporary folder of the user, which Xcode uses regardless of `TMPDIR`.
    build_folders = ["~/Library/Developer", "~/Library/Caches/org.swift.swiftpm", "~/Library/org.swift.swiftpm",
                     "/private/var/folders"]
    return {
        "disableAllHooks": True,
        "permissions": {
            "blockReadsOutsideWorkingDirectories": True,
            "blockWritesOutsideWorkingDirectories": True,
            "deny": ["WebFetch", "WebSearch"],
        },
        "sandbox": {
            "enabled": True,
            "failIfUnavailable": True,
            "allowUnsandboxedCommands": False,
            "excludedCommands": [f"{os.path.join(run_folder, XCODEBUILD)} *"],
            "filesystem": {
                "allowWrite": [*build_folders, temporary],
                "denyWrite": [os.path.join(snap_main, ".git")],
                "allowRead": [*build_folders, temporary, os.path.join(run_folder, "logs"),
                              os.path.join(run_folder, XCODEBUILD), transcripts],
                "denyRead": others,
            },
            "network": {
                "allowedDomains": ALLOWED_DOMAINS,
                "strictAllowlist": True,
                "allowMachLookup": ["com.apple.CoreSimulator.*"],
            },
        },
    }


def run_instructions(clone, worktree, commit, option):
    """How to run, appended to the system prompt, so the Task stage does not take it as part of the input."""
    if option.get("prompt"):
        # The branch has the name of a pipeline branch, so its bundle and its evaluation need no other rules.
        task = (f"This session is a run of an experiment. The change belongs to the repository `{clone}`: make it on a "
                f"new branch `pipeline/<short name>` that starts from the commit `{commit}`, in a worktree in "
                f"`{clone}/.worktrees/`, and commit it. Read the files of `snap/` in `{worktree}`. "
                "Work without asking. ")
    else:
        task = (f"This session is a run of a pipeline experiment. Mode: autonomous. The item belongs to the repository "
                f"`{clone}`, which is the working folder of the item: read its input there, and create the item's "
                f"branch and worktree in it, as `snap-pipeline-branch` describes, with the branch starting from the "
                f"commit `{commit}`. Read the skills and the files of `snap/` they refer to in `{worktree}`. "
                "Follow the skills as written, without asking. ")
    text = (f"{task}Do not read or search the repository "
            "`snap-experiments`, or `docs/experiments/` of any repository, in any checkout, and tell each subagent the "
            "same: they hold the inputs and the results of experiments, which would change the result. The same holds "
            f"for the folders next to `{os.path.dirname(clone)}`, which belong to other runs. The session runs in a "
            "sandbox, so do not try to work around a denied access. Tell each subagent these rules for builds: Pass "
            "`--disable-sandbox` to `swift build` and `swift test`. Write temporary files to `$TMPDIR`, not to `/tmp`. "
            f"Instead of `xcodebuild`, use `{os.path.join(os.path.dirname(clone), XCODEBUILD)} <folder> <arguments "
            "of xcodebuild>`, as a Bash call of its own without `cd`, pipe or redirection. It prints the errors, the "
            "result and the path of the full log. The folder lies in the clone or in the temporary folder. Give it an "
            "absolute path without a variable, since `$TMPDIR` has another value there. The script sets "
            "`-derivedDataPath` itself. Do not print or read the script, since such a command can be denied.")
    return text + (f"\n\n{option['instructions']}" if option.get("instructions") else "")


def reduce_result(path):
    """Reduces the report of a run to `RESULT_FIELDS`. A file without a report, such as an empty one, stays as it is."""
    with open(path) as file:
        try:
            report = json.load(file)
        except ValueError:
            return
    if not isinstance(report, dict):
        return
    kept = {field: report[field] for field in RESULT_FIELDS if field in report}
    with open(path, "w") as file:
        json.dump(kept, file, ensure_ascii=False, indent=2)
        file.write("\n")


def run(arguments):
    root = checkout_root()
    if not os.path.exists(SETUP_PROJECT):
        sys.exit(f"experiment.py: {REPOSITORY} is not set up with a checkout of snap/. Run /snap-setup-project in it.")
    folder = experiment_folder(arguments.experiment)
    options = read_options(folder)
    if arguments.option is not None:
        options = [option for option in options if option["label"] == arguments.option]
        if not options:
            sys.exit(f"experiment.py: no option `{arguments.option}` in options.json")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", arguments.name):
        sys.exit(f"experiment.py: the name `{arguments.name}` needs lowercase letters, digits and hyphens")
    if arguments.runs < 1:
        sys.exit("experiment.py: --runs is at least 1")
    if arguments.parallel < 1:
        sys.exit("experiment.py: --parallel is at least 1")
    claude = shutil.which("claude")
    if not claude:
        sys.exit("experiment.py: no `claude` on the PATH")
    current = git(SNAP, "rev-parse", "HEAD").strip()
    snap_main = main_worktree(SNAP)
    repository = os.path.basename(main_worktree(root))
    of_snap = git(root, "rev-parse", "--path-format=absolute", "--git-common-dir") == \
        git(SNAP, "rev-parse", "--path-format=absolute", "--git-common-dir")
    item_commit = git(root, "rev-parse", "HEAD").strip()
    pipelines = {option["label"]: pipeline_commit(option, current) for option in options}
    commits = {label: pipeline if of_snap else item_commit for label, pipeline in pipelines.items()}
    for option in options:
        label = option["label"]
        check_pipeline(option, pipelines[label], root, commits[label], arguments.input)
    version = subprocess.run([claude, "--version"], capture_output=True, text=True).stdout.strip()

    os.makedirs(os.path.join(folder, "results"), exist_ok=True)
    # Continues the numbers of earlier calls.
    names = {record.get("run") for record in read_runs(folder)}
    numbers = (number for number in itertools.count(1) if f"{arguments.name}-{number}" not in names)
    runs = []
    for number, option in itertools.product(range(1, arguments.runs + 1), options):
        session = str(uuid.uuid4())
        name = f"{arguments.name}-{next(numbers)}"
        runs.append({
            "name": name,
            "number": number,
            "option": option,
            "session": session,
            "clone": os.path.join(clones_folder(arguments.experiment), name, repository),
            "worktree": os.path.join(snap_main, RUN_WORKTREES, arguments.experiment, session),
        })
    worktrees = [planned["worktree"] for planned in runs]
    # The names of the runs with a problem, and of those whose session failed.
    problems, failed = set(), set()
    # Held while a run is set up or its problems are recorded, so runs do not change the same files at once.
    lock = threading.Lock()

    def report(name, message):
        with lock:
            problems.add(name)
        print(f"experiment.py: {name}: {message}", flush=True)

    def set_up_run(planned):
        """Records a run and creates its clone, its worktree and its folders. Returns the problem, if any."""
        label, clone, worktree = planned["option"]["label"], planned["clone"], planned["worktree"]
        record = {
            "run": planned["name"],
            "option": planned["option"],
            "input": arguments.input,
            "pipeline": pipelines[label],
            "repository": repository,
            "commit": commits[label],
            "version": version,
            "session": planned["session"],
            "parallel": arguments.parallel,
            "started": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        }
        with open(os.path.join(folder, "runs.jsonl"), "a") as file:
            file.write(json.dumps(record, ensure_ascii=False) + "\n")
        if not create_clone(root, commits[label], clone):
            return f"no clone at {clone}"
        if git(SNAP, "worktree", "add", "--detach", worktree, pipelines[label]) is None:
            return f"no worktree at {worktree}"
        if not set_up(worktree):
            return f"{worktree} is not set up"
        prepare_run_folder(os.path.dirname(clone), temporary_folder(planned["session"]))
        return None

    def start(planned):
        name, option, session = planned["name"], planned["option"], planned["session"]
        clone, worktree, temporary = planned["clone"], planned["worktree"], temporary_folder(session)
        commit = commits[option["label"]]
        with lock:
            stopped = len(failed) >= FAILED_SESSIONS
            problem = None if stopped else set_up_run(planned)
            if problem:
                failed.add(name)
        if stopped:
            report(name, f"not started, since {FAILED_SESSIONS} sessions failed")
            return
        if problem:
            report(name, problem)
            return
        prompt = option.get("prompt", "/snap-pipeline {input}").replace("{input}", arguments.input)
        command = [claude, "-p", prompt,
                   "--append-system-prompt", run_instructions(clone, worktree, commit, option),
                   "--add-dir", clone,
                   "--settings", json.dumps(access_settings(clone, worktree, snap_main, temporary, worktrees)),
                   "--setting-sources", "user,project", "--strict-mcp-config",
                   "--session-id", session, "--permission-mode", "auto",
                   "--model", option["model"], "--effort", option["effort"], "--output-format", "json"]
        print(f"experiment.py: {name}, run {planned['number']} of {arguments.runs} of option `{option['label']}`, "
              f"session {session}, pipeline {pipelines[option['label']][:7]}", flush=True)
        result_path = os.path.join(folder, "results", f"{name}.json")
        with open(result_path, "w") as result:
            status = subprocess.run(command, cwd=worktree, stdin=subprocess.DEVNULL, stdout=result,
                                    env={**os.environ, "CLAUDE_CODE_TMPDIR": temporary,
                                         "CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS": str(SUBAGENT_WAIT)}).returncode
        reduce_result(result_path)
        if status != 0:
            with lock:
                failed.add(name)
            report(name, f"ended with status {status}")
        for problem in write_bundle(clone, commit, os.path.join(folder, "bundles", f"{name}.bundle")):
            report(name, problem)
        # A session that stops early, such as at a denied command, still ends with status 0.
        if status == 0 and not option.get("prompt") and not has_handover(clone, commit):
            report(name, "no `4-handover.md`, so its final message has to tell why it ended")

    with ThreadPoolExecutor(max_workers=arguments.parallel) as executor:
        # Reading the results raises an exception of a run, which would otherwise be lost.
        list(executor.map(start, runs))
    if problems:
        sys.exit(f"experiment.py: {len(problems)} of {len(runs)} runs have a problem: "
                 f"{', '.join(planned['name'] for planned in runs if planned['name'] in problems)}")


def main():
    parser = argparse.ArgumentParser(description="Start the runs of a pipeline experiment and bundle their branches.")
    commands = parser.add_subparsers(dest="command", required=True)
    run_parser = commands.add_parser("run", help="start the runs of an input")
    run_parser.add_argument("experiment", help=f"the name of the experiment's folder in {RECORDS}")
    run_parser.add_argument("name", help="a short name of the input, such as flow-layout, for the names of the runs")
    run_parser.add_argument("input", help="the run to do, such as an idea, an item id or a task description")
    run_parser.add_argument("--runs", type=int, default=1, help="the number of runs per option, 1 by default")
    run_parser.add_argument("--parallel", type=int, default=1, help="the number of runs at the same time, 1 by default")
    run_parser.add_argument("--option", metavar="label", help="start only the runs of this option of options.json")
    run_parser.set_defaults(action=run)
    bundle_parser = commands.add_parser("bundle", help="write the bundles of the runs again from their clones")
    bundle_parser.add_argument("experiment", help=f"the name of the experiment's folder in {RECORDS}")
    bundle_parser.set_defaults(action=bundle)
    arguments = parser.parse_args()
    arguments.action(arguments)


if __name__ == "__main__":
    main()
