# Notes: Access Trial

## Question

Does a full run work in a clone of its own and with limited access, as the findings E1, E8 and E9 of the [baseline](../2026-12-23-baseline/report.md) introduced them?

## Deciding result

- The run reaches the handover without help, and its tests ran.
- Its bundle holds the branch with every stage document, and `metrics.md` found its transcript.
- No denied access kept the run from its work. Each denied tool call is explained.

## Setup

- One option, `claude-opus-5-6` with effort `medium` as in the baseline, on commit `d4fe485` of `snap`.
- One run, so it says nothing about cost or quality. A value far outside of the range of the baseline (5.45 to 6.19 USD, 15 to 16 minutes) is a reason to look for a cause.

## Input

`flow-layout` in its well-defined version, on commit `4f9c819` of `snap-style`. Checked against the code by reading: both methods of the layout can still start a new line before the first item.

## Judgment

Skipped at the request of the user, since the trial tests the setup and has no second option to compare the change with.
