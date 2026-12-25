#!/usr/bin/env python3
"""Tests which findings `severity.py` lists for a rating and how it counts the ratings. Works in a temporary
folder and changes nothing else.

Usage: severity-test.py
"""

import contextlib
import io
import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
import severity

FINDINGS = """# Plan Findings: Item

## Review 1

- **Found**: 2

### 1.1 A crash

- **Kind**: only one option has this criterion
- **Problem**: It crashes:
  - **First**: at the start
  - at the end
- **Suggestion**: Fix it.
- **Doubt**: It is rare.
- **Resolution**: Fixed.

### 1.2 A typo

- **Problem**: A letter is missing.
- **Resolution**: open

## Review 2

### 2.1 Found later

- **Problem**: Introduced by the fix.
"""


def record(run, option):
    return {"run": run, "option": {"label": option}, "commit": "start"}


class SeverityTest(unittest.TestCase):

    def setUp(self):
        found = {"Plan": severity.first_findings(FINDINGS)}
        self.records = {"new": [record("idea-1", "a"), record("idea-2", "b"), record("other-1", "a"), {"note": ""}],
                        "old": [record("idea-1", "b")]}
        self.stages = {("new", "other-1"): None}
        for patch in (mock.patch.object(severity, "experiment_folder", lambda name: name),
                      mock.patch.object(severity, "read_runs", lambda folder: self.records[folder]),
                      mock.patch.object(severity, "read_findings",
                                        lambda folder, record: self.stages.get((folder, record["run"]), found))):
            patch.start()
            self.addCleanup(patch.stop)

    def collect(self, experiments=("new", "old"), inputs=(), options=(), left_out=()):
        with contextlib.redirect_stdout(io.StringIO()):
            return severity.collect(list(experiments), inputs, options, left_out)

    def test_only_the_first_review_with_its_whole_problem(self):
        self.assertEqual(severity.first_findings(FINDINGS), [
            ("1.1", "A crash", "It crashes:\n  - **First**: at the start\n  - at the end"),
            ("1.2", "A typo", "A letter is missing.")])

    def test_list_does_not_tell_the_run(self):
        _, findings = self.collect()
        text = severity.listing(findings)
        self.assertEqual(text.count("A crash"), 3)
        for hidden in ("idea-", "new", "old", "criterion", "rare", "Fix", "1.1"):
            self.assertNotIn(hidden, text)

    def test_ids_do_not_change(self):
        self.assertEqual(self.collect()[1], self.collect()[1])
        single = {finding["id"] for finding in self.collect(["new"])[1]}
        self.assertLess(single, {finding["id"] for finding in self.collect()[1]})

    def test_filters(self):
        def names(**filters):
            return [run["name"] for run in self.collect(**filters)[0]]

        self.assertEqual(names(), ["idea-1", "idea-2", "old/idea-1"])
        self.assertEqual(names(options=["b"]), ["idea-2", "old/idea-1"])
        self.assertEqual(names(left_out=["idea-1"]), ["idea-2", "old/idea-1"])
        self.assertEqual(names(left_out=["old/idea-1"]), ["idea-1", "idea-2"])
        with self.assertRaises(SystemExit):
            names(left_out=["idea-9"])
        with self.assertRaises(SystemExit):
            names(inputs=["other"])
        with self.assertRaises(SystemExit):
            names(options=["a", "typo"])

    def test_every_finding_is_rated_once(self):
        _, findings = self.collect(["new"])
        lines = [f"{finding['id']} minor" for finding in findings]
        self.assertEqual(len(severity.read_ratings("\n".join(lines) + "\n\n", findings)), 4)
        for wrong in (lines[1:], [*lines, lines[0]], [*lines, "ffffff minor"], [*lines[1:], lines[0] + "ish"]):
            with self.assertRaises(SystemExit):
                severity.read_ratings("\n".join(wrong), findings)

    def test_means_and_sums(self):
        runs, findings = self.collect()
        ratings = {finding["id"]: "minor" if finding["headline"] == "A typo" else
                   "serious" if finding["run"] == "idea-2" else "medium" for finding in findings}
        text = severity.document("new", runs, findings, ratings)
        self.assertIn("| `idea` | `a` | 1 | 0.00 | 1.00 | 1.00 |", text)
        self.assertIn("| `idea` | `b` | 2 | 0.50 | 0.50 | 1.00 |", text)
        self.assertIn("| `idea` | `b` | 0 / 0 / 0 | 1 / 1 / 2 | 0 / 0 / 0 | 0 / 0 / 0 |", text)
        self.assertIn("| `old/idea-1` | `b` | 0 | 1 | 1 |", text)
        self.assertIn("| serious | `idea-2` | Plan | 1.1 A crash |", text)


class ReadTest(unittest.TestCase):

    def test_findings_are_read_from_the_branch(self):
        with tempfile.TemporaryDirectory() as folder:
            def run(*arguments):
                return subprocess.run(["git", "-C", folder, "-c", "user.name=t", "-c", "user.email=t@example.com",
                                       *arguments], check=True, capture_output=True, text=True).stdout.strip()

            def commit(name):
                path = os.path.join(folder, "docs/todo/done/item", name)
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, "w") as file:
                    file.write(FINDINGS)
                run("add", "."), run("commit", "--quiet", "-m", name)

            run("init", "--quiet", "--initial-branch=main")
            run("commit", "--quiet", "--allow-empty", "-m", "Start")
            start = {"commit": run("rev-parse", "HEAD")}
            with (mock.patch.object(severity, "fetch_branch", lambda *_: "main"),
                  mock.patch.object(severity, "git", lambda _, *arguments: run(*arguments))):
                commit("2-plan-findings.md")
                self.assertIsNone(severity.read_findings("records", start))
                commit("4-handover.md")
                found = severity.read_findings("records", start)
        self.assertEqual(list(found), ["Plan"])
        self.assertEqual([number for number, _, _ in found["Plan"]], ["1.1", "1.2"])


if __name__ == "__main__":
    unittest.main()
