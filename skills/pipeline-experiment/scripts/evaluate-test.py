#!/usr/bin/env python3
"""Tests how `evaluate.py` reads the runs of an experiment and compares its options. Works in a temporary folder and
changes nothing else.

Usage: evaluate-test.py
"""

import itertools
import json
import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
import evaluate

# Two full reviews and a check of the Execution stage, with a rejected finding.
METRICS = """# Metrics: item

- **Change**: 3 files, +126 −4. Item documents without `metrics.md`: 5 files, +291 −0.

## Summary

| Stage | Steps | Iterations | Findings | Time | Cost |
|---|---|---|---|---|---|
| Task | 1 | 1 (limit) | 0 | 1m 00s | 100k (10%) |
| Execution | 5 | 2 | 2 | 9m 05s | 700k (70%) |
| Main session | – | – | – | – | 200k (20%) |
| **Total** | 6 | 3 | 2 | 10m 05s | 1.0M (100%) |

## Findings

| Stage | Iterations | Findings | Repeats | Kinds | Resolutions |
|---|---|---|---|---|---|
| Execution | 2 | 2 | 0 | tests 2 | fixed 1, rejected 1 |

## Steps

| Stage | Step | # | Cost | Found |
|---|---|---|---|---|
| Task | review | 1 | 100k (10%) | nothing |
| Execution | make |  | 0.3M (30%) |  |
| Execution | review | 1 | 200k (20%) | 2 (tests) |
| Execution | resolve | 1 | 50k (5%) |  |
| Execution | check | 2 | 50k (5%) | nothing |
| Execution | review | 3 | 100k (10%) | nothing |
| Main session | run |  | 200k (20%) |  |
"""


def git(folder, *arguments):
    identity = ["-c", "user.name=Test", "-c", "user.email=test@example.com"]
    command = ["git", "-C", folder, *identity, *arguments]
    return subprocess.run(command, check=True, capture_output=True, text=True).stdout


class ReadTest(unittest.TestCase):

    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.package, self.folder = os.path.join(temporary.name, "package"), os.path.join(temporary.name, "record")
        for folder in (self.package, os.path.join(self.folder, "bundles"), os.path.join(self.folder, "results")):
            os.makedirs(folder)
        git(self.package, "init", "-q", "-b", "main")
        git(self.package, "commit", "-q", "--allow-empty", "-m", "Start")
        self.commit = git(self.package, "rev-parse", "HEAD").strip()
        self.repositories = (os.path.join(temporary.name, f"repository-{number}") for number in itertools.count())
        patch = mock.patch.object(evaluate, "main_worktree", lambda _: os.path.join(temporary.name, "snap"))
        patch.start()
        self.addCleanup(patch.stop)

    def record(self, name, documents, source=""):
        """Adds a run whose bundle holds the given documents of its item and a source file."""
        git(self.package, "checkout", "-q", "-b", "pipeline/item", self.commit)
        os.makedirs(os.path.join(self.package, "docs/todo/item"))
        for document, content in documents.items():
            with open(os.path.join(self.package, "docs/todo/item", document), "w") as file:
                file.write(content)
        if source is not None:
            with open(os.path.join(self.package, "Source.swift"), "w") as file:
                file.write(source)
        git(self.package, "add", ".")
        git(self.package, "commit", "-q", "-m", "Change")
        git(self.package, "bundle", "create", "-q", os.path.join(self.folder, "bundles", f"{name}.bundle"),
            "pipeline/item", f"^{self.commit}")
        git(self.package, "checkout", "-q", "main")
        git(self.package, "branch", "-q", "-D", "pipeline/item")
        with open(os.path.join(self.folder, "results", f"{name}.json"), "w") as file:
            json.dump({"total_cost_usd": 6.0, "modelUsage": {"claude-opus-5-6": {"costUSD": 6.0}}}, file)
        return {"run": name, "option": {"label": "baseline"}, "repository": "package", "commit": self.commit,
                "input": "Fix it", "session": name}

    def read(self, record, **arguments):
        return evaluate.read_run(self.folder, record, next(self.repositories), **arguments)

    def test_measures_of_a_finished_run(self):
        run = self.read(self.record("idea-1", {"metrics.md": METRICS, "4-handover.md": ""}))
        self.assertIsNone(run["left_out"])
        self.assertEqual((run["input"], run["cost"], run["time"]), ("idea", 6.0, 605))
        self.assertEqual((run["change"], run["documents"]), ("+126 −4", "291"))
        self.assertEqual(run["findings"], {"Task": "0", "Execution": "2"})
        self.assertEqual(run["iterations"], {"Task": "1", "Execution": "2"})
        self.assertEqual(run["rejected"], 1)
        self.assertEqual((run["later_reviews"], run["empty_reviews"]), (1, 1))
        self.assertEqual({step: round(share, 2) for step, share in run["shares"].items()},
                         {"make": 0.3, "review": 0.4, "check": 0.05, "resolve": 0.05, "run": 0.2})

    def test_size_of_the_change(self):
        line = next(line for line in METRICS.splitlines() if line.startswith("- **Change**"))
        bullets = "- **Change**:\n  - **Solution**: {}\n  - **Item documents**: {}, without `metrics.md`"
        cases = {
            bullets.format("3 files, +126 −4", "5 files, +291 −0"): ("+126 −4", "291"),
            bullets.format("no changes", "5 files, +291 −0"): (None, "291"),
            bullets.format("3 files, +126 −4", "no changes"): ("+126 −4", None),
            "- **Change**: no changes. Item documents without `metrics.md`: 5 files, +291 −0.": (None, "291"),
        }
        for number, (content, expected) in enumerate(cases.items(), 1):
            with self.subTest(content=content):
                run = self.read(self.record(f"idea-{number}", {"metrics.md": METRICS.replace(line, content), "4-handover.md": ""}))
                self.assertEqual((run["change"], run["documents"]), expected)

    def test_shares_of_a_cost_in_usd(self):
        content = METRICS
        for old, new in {"100k (": "0.40 USD (", "0.3M (": "1.20 USD (", "200k (": "0.80 USD (", "50k (": "0.20 USD ("}.items():
            content = content.replace(old, new)
        run = self.read(self.record("idea-1", {"metrics.md": content, "4-handover.md": ""}))
        self.assertEqual({step: round(share, 2) for step, share in run["shares"].items()},
                         {"make": 0.3, "review": 0.4, "check": 0.05, "resolve": 0.05, "run": 0.2})

    def test_run_without_a_handover_is_left_out_unless_kept(self):
        record = self.record("idea-1", {"metrics.md": METRICS})
        self.assertEqual(self.read(record)["left_out"], "no handover")
        self.assertIsNone(self.read(record, kept=["idea-1"])["left_out"])

    def test_plain_session_counts_with_its_commits(self):
        record = self.record("idea-1", {})
        record["option"] = {"label": "plain", "prompt": "Make this change: {input}"}
        self.assertIsNone(self.read(record)["left_out"])
        self.assertEqual(self.read(record, left_out=["idea-1"])["left_out"], "named")
        os.remove(os.path.join(self.folder, "bundles", "idea-1.bundle"))
        self.assertEqual(self.read(record)["left_out"], "no commits")
        os.truncate(os.path.join(self.folder, "results", "idea-1.json"), 0)
        self.assertEqual(self.read(record, kept=["idea-1"])["left_out"], "no cost")

    def test_named_run_is_left_out(self):
        record = self.record("idea-1", {"metrics.md": METRICS, "4-handover.md": ""})
        self.assertEqual(self.read(record, left_out=["idea-1"])["left_out"], "named")

    def test_run_without_a_result_is_left_out(self):
        record = self.record("idea-1", {"metrics.md": METRICS, "4-handover.md": ""})
        os.truncate(os.path.join(self.folder, "results", "idea-1.json"), 0)
        self.assertEqual(self.read(record)["left_out"], "no cost")

    def test_run_without_a_bundle_is_left_out(self):
        record = self.record("idea-1", {"4-handover.md": ""})
        os.remove(os.path.join(self.folder, "bundles", "idea-1.bundle"))
        self.assertEqual(self.read(record)["left_out"], "no handover")

    def test_solutions_do_not_tell_their_run(self):
        records = [self.record(f"idea-{number}", {"2-plan.md": "Plan", "4-handover.md": ""}, f"let value = {number}\n")
                   for number in (1, 2)]
        target = os.path.join(self.folder, "solutions")
        solutions = evaluate.write_solutions([self.read(record) for record in records], target)
        self.assertEqual(sorted(solutions), ["idea/solution-A", "idea/solution-B"])
        self.assertEqual(sorted(solutions.values()), ["idea-1", "idea-2"])
        for solution, name in solutions.items():
            folder = os.path.join(target, solution)
            self.assertEqual(sorted(os.listdir(folder)), ["change.diff", "package"])
            self.assertEqual(os.listdir(os.path.join(folder, "package")), ["Source.swift"])
            with open(os.path.join(folder, "change.diff")) as file:
                diff = file.read()
            self.assertIn(f"+let value = {name[-1]}", diff)
            self.assertNotIn("docs/todo", diff)
        with open(os.path.join(target, "idea", "idea.md")) as file:
            self.assertEqual(file.read(), "Fix it\n")

    def test_added_runs_leave_the_existing_solutions(self):
        records = [self.record(f"idea-{number}", {"4-handover.md": ""}, f"let value = {value}\n")
                   for number, value in ((1, 1), (2, 1), (3, 2))]
        # The added run comes first in the order of the sessions, so it would take the first letter.
        for record, session in zip(records, ["b", "c", "a"]):
            record["session"] = session
        target = os.path.join(self.folder, "solutions")
        first = evaluate.write_solutions([self.read(record) for record in records[:2]], target)
        note = os.path.join(target, "idea", "solution-A", "review.md")
        open(note, "w").close()
        runs = [self.read(record) for record in records]
        for run in runs:
            git(run["repository"], "config", "core.abbrev", "12")
        second = evaluate.write_solutions(runs, target)
        self.assertEqual(second, {**first, "idea/solution-C": "idea-3"})
        self.assertTrue(os.path.exists(note))

    def test_run_without_a_change_has_no_solution(self):
        record = self.record("idea-1", {"1-task.md": "The idea is flawed."}, source=None)
        self.assertEqual(evaluate.write_solutions([self.read(record)], os.path.join(self.folder, "solutions")), {})


class CompareTest(unittest.TestCase):

    def test_saving_is_the_mean_over_the_inputs(self):
        costs = {"small": {"baseline": [5, 5], "new": [4, 4]}, "large": {"baseline": [10, 10], "new": [6, 6]}}
        value, error = evaluate.total_saving(costs, "new")
        self.assertAlmostEqual(value, 0.3)
        self.assertAlmostEqual(error, 0)

    def test_standard_error(self):
        # The means are 10 and 8, each with a variance of 2 over two runs.
        value, error = evaluate.total_saving({"input": {"baseline": [9, 11], "new": [7, 9]}}, "new")
        self.assertAlmostEqual(value, 0.2)
        self.assertAlmostEqual(error, ((1 + 0.8 ** 2 * 1) / 100) ** 0.5)

    def test_single_run_has_no_standard_error(self):
        value, error = evaluate.total_saving({"input": {"baseline": [10], "new": [8, 8]}}, "new")
        self.assertAlmostEqual(value, 0.2)
        self.assertIsNone(error)

    def test_input_without_the_baseline_does_not_count(self):
        costs = {"input": {"baseline": [10, 10], "new": [8, 8]}, "other": {"baseline": [], "new": [1, 1]}}
        self.assertAlmostEqual(evaluate.total_saving(costs, "new")[0], 0.2)

    def test_table_of_the_options(self):
        def run(number, option, cost, left_out=None):
            return {"name": f"idea-{number}", "input": "idea", "option": option, "cost": cost, "left_out": left_out,
                    "models": {}, "time": 60, "change": None, "documents": None, "findings": {}, "iterations": {},
                    "rejected": 0, "later_reviews": 0, "empty_reviews": 0, "shares": {}}

        runs = [run(1, "baseline", 9), run(2, "new", 4), run(3, "baseline", 11), run(4, "new", 6),
                run(5, "new", 1, "no handover"), run(6, "same", 9), run(7, "same", 10)]
        text = evaluate.document("test", runs)
        self.assertIn("| `idea` | `baseline` | 2 | 10.00 | 9.00 to 11.00 | – | 1m 00s |", text)
        self.assertIn("| `idea` | `new` | 2 | 5.00 | 4.00 to 6.00 | 50% | 1m 00s |", text)
        self.assertIn("| `new` | 50% | 11% | yes |", text)
        self.assertIn("| `same` | 5% | 11% | no |", text)
        self.assertIn("Left out: 1 of 7 runs, 1.00 of 50.00 USD.", text)

    def test_patterns_are_means_and_sums(self):
        def run(cost, make, rejected, empty_reviews):
            return {"cost": cost, "shares": {**dict.fromkeys(evaluate.STEPS, 0), "make": make}, "rejected": rejected,
                    "findings": {"Task": "1", "Execution": "2"}, "later_reviews": 2, "empty_reviews": empty_reviews}

        self.assertEqual(evaluate.patterns([run(10, 0.5, 1, 0), run(20, 0.1, 0, 2)]),
                         ["3.50", "0.00", "0.00", "0.00", "0.00", "1 of 6", "2 of 4"])


if __name__ == "__main__":
    unittest.main()
