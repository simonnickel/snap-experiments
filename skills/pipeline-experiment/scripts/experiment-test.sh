#!/usr/bin/env bash
set -uo pipefail

# Tests how experiment.py sets up a run, in a temporary workspace as described in snap/agents/setup/test-fixture.sh.
# The script is copied into a repository set up with the `snap/` of that workspace. A stand-in replaces `claude`, so no run costs anything.
# Usage: experiment-test.sh

SCRIPTS="$(cd -P "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# The checkout of `snap/` this repository is set up with.
source "$(dirname "$(readlink "$SCRIPTS/../../../.snap/AGENTS-global.md")")/setup/test-fixture.sh"
REPOSITORY="$WORKSPACE/snap-experiments"
EXPERIMENT="$REPOSITORY/skills/pipeline-experiment/scripts/experiment.py"

test_experiment() {
    local folder="$REPOSITORY/records/test" clones="$WORKSPACE-experiments/test" solution
    mkdir -p "$HOME/.claude/projects/other" "$ROOT/bin" "$folder" "$(dirname "$EXPERIMENT")"
    cp "$SCRIPTS/experiment.py" "$SCRIPTS/run-xcodebuild.sh" "$(dirname "$EXPERIMENT")"
    run_in "$SNAP" python3 -B "$EXPERIMENT" run test idea some-idea
    check "A repository that is not set up is rejected" has "Run /snap-setup-project"
    mkdir "$REPOSITORY/.snap"
    ln -s "$SNAP/agents/AGENTS-global.md" "$REPOSITORY/.snap/AGENTS-global.md"
    # Prints `REPORT` if it is set, and otherwise where the session of a run reads the instructions and the skills from.
    cat > "$ROOT/bin/claude" <<'CLAUDE'
#!/bin/sh
[ "$1" = --version ] && { echo stand-in; exit; }
[ -n "$REPORT" ] && { echo "$REPORT"; exit; }
readlink .snap/AGENTS-global.md .claude/skills/snap-pipeline
printf '%s\n' "$@" > "$(dirname "$0")/arguments"
echo "$CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS" > "$(dirname "$0")/subagent-wait"
# Makes the change of a run in the clone, the folder after `--add-dir`.
while [ "$1" != --add-dir ]; do shift; done
[ -n "$NO_CHANGE" ] && exit
[ -n "$FAIL" ] && exit 1
# Waits for a second session, which only starts at the same time if the runs are parallel.
if [ -n "$MEET" ]; then
    touch "$MEET/$$"
    for _ in 1 2 3 4 5 6 7 8 9 10; do [ "$(ls "$MEET" | wc -l)" -ge 2 ] && break; sleep 0.5; done
    [ "$(ls "$MEET" | wc -l)" -ge 2 ] || exit 1
fi
git -C "$2" worktree add -q -b pipeline/item "$2/.worktrees/item"
if [ -z "$NO_HANDOVER" ]; then
    mkdir -p "$2/.worktrees/item/docs/todo/done/item"
    touch "$2/.worktrees/item/docs/todo/done/item/4-handover.md"
    git -C "$2/.worktrees/item" add docs
fi
git -C "$2/.worktrees/item" commit -q --allow-empty -m "Change of the run"
CLAUDE
    chmod +x "$ROOT/bin/claude"

    echo '[{"label": "baseline"}]' > "$folder/options.json"
    run_in "$CORE" env PATH="$ROOT/bin:$PATH" python3 -B "$EXPERIMENT" run test idea some-idea
    check "An option without a model and an effort is rejected" has "has no model and no effort"

    echo '[{"label": "baseline", "model": "opus", "effort": "medium"}]' > "$folder/options.json"
    run_in "$CORE" env PATH="$ROOT/bin:$PATH" python3 -B "$EXPERIMENT" run test idea some-idea
    check "An alias of a model is rejected" has "needs a full model id"

    echo '[{"label": "baseline", "model": "claude-opus-5-6", "effort": "hgih"}]' > "$folder/options.json"
    run_in "$CORE" env PATH="$ROOT/bin:$PATH" python3 -B "$EXPERIMENT" run test idea some-idea
    check "An unknown effort is rejected" has "needs an effort of"
    check "A rejected option starts no run" test ! -e "$folder/runs.jsonl"

    echo ".worktrees/" > "$CORE/.gitignore"
    commit_all "$CORE" "Ignore the worktrees"
    # The solution of an earlier run, which no run may find.
    git -C "$CORE" checkout -q -b pipeline/earlier
    commit_all "$CORE" "Earlier solution"
    solution="$(git -C "$CORE" rev-parse HEAD)"
    git -C "$CORE" checkout -q main
    git -C "$CORE" tag earlier "$solution"

    mkdir -p "$CORE/docs/todo/uncommitted"
    touch "$CORE/docs/todo/uncommitted/1-task.md"
    echo '[{"label": "baseline", "model": "claude-opus-5-6", "effort": "medium"}]' > "$folder/options.json"
    run_in "$CORE" env PATH="$ROOT/bin:$PATH" python3 -B "$EXPERIMENT" run test item uncommitted
    check "An item that the start commit lacks is rejected" has "would hold no task"
    rm -r "$CORE/docs"

    run_in "$CORE" env PATH="$ROOT/bin:$PATH" python3 -B "$EXPERIMENT" run test idea some-idea
    check "A run succeeds" succeeds
    check "A run reads the instructions and the skills of its own worktree" \
        test "$(cat "$folder"/results/*.json | grep -c '/\.worktrees/experiments/test/.*/agents/')" = 2
    check "A run uses the model and the effort of its option" \
        grep -qF -- "--model claude-opus-5-6 --effort medium" <<< "$(tr '\n' ' ' < "$ROOT/bin/arguments")"
    check "A run reports its result as JSON" \
        grep -qF -- "--output-format json" <<< "$(tr '\n' ' ' < "$ROOT/bin/arguments")"
    check "A run is told not to read the inputs and results of experiments in any repository" \
        grep -qF "Do not read or search the repository \`snap-experiments\`" "$ROOT/bin/arguments"
    check "A run is told where its skills lie" \
        grep -qF "they refer to in \`$SNAP/.worktrees/experiments/test/" "$ROOT/bin/arguments"
    check "A run waits longer than 10 minutes for its subagents" test "$(cat "$ROOT/bin/subagent-wait")" -gt 600000
    grep '^{' "$ROOT/bin/arguments" > "$ROOT/settings.json"
    check "A run starts without hooks" json "$ROOT/settings.json" '.disableAllHooks'
    check "A run does not start without its sandbox and does not leave it" \
        json "$ROOT/settings.json" '.sandbox | .enabled and .failIfUnavailable and .allowUnsandboxedCommands == false'
    check "The file tools of a run are limited as well" json "$ROOT/settings.json" \
        '.permissions | .blockReadsOutsideWorkingDirectories and .blockWritesOutsideWorkingDirectories'
    check "A run does not read the transcripts of another session" \
        json "$ROOT/settings.json" '.sandbox.filesystem.denyRead | length == 1 and (.[0] | endswith("/projects/other"))'
    check "A run does not write to the repository of snap/" \
        json "$ROOT/settings.json" '.sandbox.filesystem.denyWrite[0] | endswith("/snap/.git")'
    check "A run leaves out connectors and local settings" \
        grep -qF -- "--setting-sources user,project --strict-mcp-config" <<< "$(tr '\n' ' ' < "$ROOT/bin/arguments")"
    run "$clones/idea-1/run-xcodebuild.sh" "$CORE" -list
    check "xcodebuild finds the temporary folder of its run" \
        test "$(readlink "$clones/idea-1/tmp")" = "/private/tmp/snap-run-$(jq -r '.session[:8]' "$folder/runs.jsonl")"
    check "xcodebuild is limited to the folder of its run" has "is no folder of this run"

    check "A run gets the clone as its working folder" \
        grep -qxF "$clones/idea-1/snap-core" "$ROOT/bin/arguments"
    check "A clone holds the start commit as main" \
        test "$(git -C "$clones/idea-1/snap-core" rev-parse main)" = "$(git -C "$CORE" rev-parse HEAD)"
    check "A clone holds no branch or tag of an earlier run" \
        test "$(git -C "$clones/idea-1/snap-core" for-each-ref --format='%(refname)' | tr '\n' ' ')" = \
        "refs/heads/main refs/heads/pipeline/item "
    check "A clone does not hold the commit of an earlier run" \
        not git -C "$clones/idea-1/snap-core" cat-file -e "$solution"
    check "A clone has no remote" test -z "$(git -C "$clones/idea-1/snap-core" remote)"
    check "A run leaves the repository of its item unchanged" \
        test "$(git -C "$CORE" branch --format='%(refname:short)' | tr '\n' ' ')" = "main pipeline/earlier "
    check "The bundle of a run can be fetched in the repository of its item" \
        git -C "$CORE" fetch -q "$folder/bundles/idea-1.bundle" pipeline/item:review/idea-1
    check "The bundle holds the change of the run" \
        test "$(git -C "$CORE" log -1 --format=%s review/idea-1)" = "Change of the run"

    git -C "$clones/idea-1/snap-core/.worktrees/item" commit -q --allow-empty -m "Resumed"
    run_in "$REPOSITORY" python3 -B "$EXPERIMENT" bundle test
    check "The bundles can be written again" succeeds
    git -C "$CORE" fetch -q "$folder/bundles/idea-1.bundle" pipeline/item:review/resumed
    check "A bundle written again holds the later commits" \
        test "$(git -C "$CORE" log -1 --format=%s review/resumed)" = "Resumed"
    touch "$clones/idea-1/snap-core/.worktrees/item/new-file"
    run_in "$REPOSITORY" python3 -B "$EXPERIMENT" bundle test
    check "Uncommitted changes of a run are reported" has "has uncommitted changes"
    check "Uncommitted changes of a run are a failure" fails

    run_in "$CORE" env PATH="$ROOT/bin:$PATH" NO_CHANGE=1 python3 -B "$EXPERIMENT" run test idea some-idea
    check "A run of a later call gets the next number" test -d "$clones/idea-2/snap-core"
    check "A run without a change is reported" has "idea-2: no commits"

    run_in "$CORE" env PATH="$ROOT/bin:$PATH" NO_HANDOVER=1 python3 -B "$EXPERIMENT" run test stopped some-idea
    check "A run that ends without a handover is reported" has "stopped-1: no \`4-handover.md\`"
    run_in "$REPOSITORY" python3 -B "$EXPERIMENT" bundle test
    check "A missing handover is no problem of the bundle" has "✓ stopped-1"

    rm "$folder"/results/*.json
    run_in "$CORE" env PATH="$ROOT/bin:$PATH" \
        REPORT='{"result": "Done", "total_cost_usd": 1.5, "credential_expires_at": "2027-01-01"}' \
        python3 -B "$EXPERIMENT" run test idea some-idea
    check "The result is named after the run" test -e "$folder/results/idea-3.json"
    check "The result keeps the final message and the cost" \
        test "$(python3 -c 'import json, sys; print(json.load(sys.stdin))' < "$(ls "$folder"/results/*.json)")" = \
        "{'result': 'Done', 'total_cost_usd': 1.5}"

    mkdir "$ROOT/meet"
    echo '[{"label": "a", "model": "claude-opus-5-6", "effort": "medium"},
        {"label": "b", "model": "claude-opus-5-6", "effort": "medium"}]' > "$folder/options.json"
    run_in "$CORE" env PATH="$ROOT/bin:$PATH" MEET="$ROOT/meet" python3 -B "$EXPERIMENT" run test pair some-idea --runs 2 --parallel 2
    check "Runs start at the same time" succeeds
    check "Each parallel run is recorded once, with the options in turn" \
        test "$(jq -r 'select(.run | startswith("pair")) | "\(.run)\(.option.label)\(.parallel)"' "$folder/runs.jsonl" | sort | tr '\n' ' ')" = \
        "pair-1a2 pair-2b2 pair-3a2 pair-4b2 "
    check "Each parallel run has a bundle" test "$(ls "$folder"/bundles/pair-*.bundle | wc -l)" -eq 4
    grep '^{' "$ROOT/bin/arguments" > "$ROOT/settings.json"
    check "A run does not read the transcripts of the other runs of its call" \
        json "$ROOT/settings.json" '[.sandbox.filesystem.denyRead[] | select(contains("worktrees-experiments"))] | length == 3'

    run_in "$CORE" env PATH="$ROOT/bin:$PATH" python3 -B "$EXPERIMENT" run test single some-idea --option b
    check "Only the named option is started" \
        test "$(jq -r 'select(.run | startswith("single")) | .run + .option.label' "$folder/runs.jsonl")" = "single-1b"
    run_in "$CORE" env PATH="$ROOT/bin:$PATH" python3 -B "$EXPERIMENT" run test single some-idea --option c
    check "An unknown option is rejected" has "no option \`c\`"

    echo '[{"label": "plain", "model": "claude-opus-5-6", "effort": "medium",
        "prompt": "Make this change"}]' > "$folder/options.json"
    run_in "$CORE" env PATH="$ROOT/bin:$PATH" python3 -B "$EXPERIMENT" run test plain some-idea
    check "A prompt without the input is rejected" has "has no \`{input}\`"
    echo '[{"label": "plain", "model": "claude-opus-5-6", "effort": "medium",
        "prompt": "Make this change: {input}"}]' > "$folder/options.json"
    run_in "$CORE" env PATH="$ROOT/bin:$PATH" NO_HANDOVER=1 python3 -B "$EXPERIMENT" run test plain some-idea
    check "A run with a prompt needs no handover" succeeds
    check "A run with a prompt starts a plain session" grep -qxF "Make this change: some-idea" "$ROOT/bin/arguments"
    check "A plain session is not told to use the pipeline" not grep -qF "snap-pipeline" "$ROOT/bin/arguments"
    check "A plain session is told not to read experiments as well" \
        grep -qF "Do not read or search the repository \`snap-experiments\`" "$ROOT/bin/arguments"
    check "A plain session has a bundle" test -e "$folder/bundles/plain-1.bundle"

    echo '[{"label": "a", "model": "claude-opus-5-6", "effort": "medium"},
        {"label": "b", "model": "claude-opus-5-6", "effort": "medium"}]' > "$folder/options.json"
    run_in "$CORE" env PATH="$ROOT/bin:$PATH" FAIL=1 python3 -B "$EXPERIMENT" run test failing some-idea --runs 2
    check "No run starts after two failed sessions" has "failing-3: not started" "failing-4: not started"
    check "A run that did not start is not recorded" \
        test "$(jq -r '.run' "$folder/runs.jsonl" | grep -c '^failing')" -eq 2

    git -C "$SNAP" worktree add -q -b without-import "$SNAP/.worktrees/without-import"
    echo "# No import" > "$SNAP/.worktrees/without-import/AGENTS.md"
    commit_all "$SNAP/.worktrees/without-import" "Remove the import"
    echo '[{"label": "old", "model": "claude-opus-5-6", "effort": "medium", "commit": "without-import"}]' > "$folder/options.json"
    run_in "$CORE" env PATH="$ROOT/bin:$PATH" python3 -B "$EXPERIMENT" run test idea some-idea
    check "A commit without the import is rejected" has "has no import of .snap/"
}

# The temporary folders of the runs lie outside of the fixture, since their path has to be short.
remove_temporary_folders() {
    local session
    for session in $(jq -r '.session[:8]' "$REPOSITORY/records/test/runs.jsonl"); do rm -rf "/private/tmp/snap-run-$session"; done
}

create_fixture
test_experiment
remove_temporary_folders
finish
