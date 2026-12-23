# Comparison: Access Trial

One run of the option `baseline`: `claude-opus-5-6` with effort `medium` in every step, pipeline `d4fe485`, Claude Code 2.1.357.

## flow-layout-1

- **Input**: `flow-layout`, well-defined version, on `4f9c819` of `snap-style`
- **Branch**: `pipeline/flow-layout-first-item`, in `bundles/flow-layout-1.bundle`
- **Cost**: 6.60 USD, compared to 5.45 to 6.19 in the baseline
- **Time**: 17m 10s, compared to 15 to 16 minutes in the baseline
- **Shares of the cost**: make 34%, review with check 41%, resolve 6%, main session 19%

| Stage | Iterations | Findings |
|---|---|---|
| Task | 1 (limit) | 2 |
| Plan | 2 (limit) | 2 |
| Execution | 2 | 2 |
| Handover | 1 | 0 |

### Checks

7 of 7 pass. `FlowCheckTests.swift` passes next to the 82 tests of the branch. The public API is unchanged, and the test of the run fails on the sources of the start commit.

### Checks left to the user

None.

### Learnings of the run

- The steps of a plan should be in an order in which its verification can run. Applied in `2-plan.md` of `snap/`, which asked for an order without saying which.
- An example of a test for a `Layout` in `snap/code-reference/`. Not taken over, since the suite has only one `Layout`, and the example would show later runs a part of the solution of `flow-layout`.

### Hard to compare

- It is one run, on other commits and another version of Claude Code than the baseline, and with additional instructions for builds. The higher cost and time are within what a single run can differ by.
- It did not see earlier runs or content of this repository. One script of `snap/` names the repository in a comment.

## Access

- The run reached the handover without help. It ran the tests on macOS and in the simulator.
- The bundle holds the five commits with every stage document, and `metrics.py` found the transcript.
- No tool call was denied by a permission. All four failed calls came from `run-xcodebuild.sh`:
  - The run could not read the script, which three subagents tried and which made one call fail.
  - It rejected `-list`.
  - It rejected a copy of the package in the temporary folder, twice. The run therefore did not compare the warnings of the simulator build with the start commit.
- All three causes were fixed after the run and checked in short sessions.
- The final message reports that the import of SNAP is not approved. This is expected in a clone and has no effect on the run, so it was left as it is.
