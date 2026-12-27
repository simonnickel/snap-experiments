#!/usr/bin/env python3
"""Tests how `problems.py` reads the problems, what its list tells the rater and how it counts the ratings. Changes
nothing.

Usage: problems-test.py
"""

import os
import sys
import unittest

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
import problems

TABLE = """# Problems

| Input | Id | Runs | Problem |
|---|---|---|---|
| `idea` | P1 | 10, 2 | It crashes with `a \\| b`. |
| `idea` | P1 | 4 | It crashes, which is told. |
| `idea` | P2 | 1, 2, 3, 4 | A letter is missing. |
"""


def run(name, option):
    return {"name": name, "input": name.rsplit("-", 1)[0], "option": option}


RUNS = [run("idea-1", "baseline"), run("idea-3", "baseline"),
        run("idea-2", "plain"), run("idea-4", "plain"), run("idea-10", "plain"), run("other-1", "baseline")]


class ProblemsTest(unittest.TestCase):

    def read(self, text=TABLE):
        return problems.read_problems(text, RUNS)

    def test_rows_are_read_with_their_runs(self):
        found = {problem["problem"]: problem["runs"] for problem in self.read()}
        self.assertEqual(found, {"It crashes with `a \\| b`.": ["idea-2", "idea-10"],
                                 "It crashes, which is told.": ["idea-4"],
                                 "A letter is missing.": ["idea-1", "idea-2", "idea-3", "idea-4"]})

    def test_wrong_rows_are_rejected(self):
        for old, new in (("| 4 |", "| 9 |"), ("| 4 |", "| 2 |"), ("| 4 |", "| 4, 4 |"), ("| 4 |", "| 1-4 |"),
                         ("| 4 |", "|  |"), ("| 4 |", "|"), ("| Runs |", "| Run |"),
                         (TABLE[TABLE.index("| `idea`"):], "")):
            with self.subTest(new), self.assertRaises(SystemExit):
                self.read(TABLE.replace(old, new))

    def test_list_does_not_tell_the_run(self):
        text = problems.listing(self.read())
        self.assertEqual(text.count("## "), 3)
        self.assertIn("It crashes with `a | b`.", text)
        for hidden in ("idea", "P1", "P2", "baseline", "plain"):
            self.assertNotIn(hidden, text)

    def test_a_changed_row_needs_a_new_rating(self):
        changed = self.read(TABLE.replace("missing", "wrong"))
        self.assertEqual(len({problem["id"] for problem in [*self.read(), *changed]}), 4)

    def test_difference_and_standard_error(self):
        value, error = problems.difference([1, 3], [4, 6, 8])
        self.assertEqual(value, 4)
        self.assertAlmostEqual(error, (2 / 2 + 4 / 3) ** 0.5)
        self.assertEqual(problems.difference([1], [4, 6]), (4, None))

    def test_ratings_are_counted_per_run_and_option(self):
        found = self.read()
        ratings = {problem["id"]: "serious" if "a \\|" in problem["problem"] else
                   "medium" if "told" in problem["problem"] else "minor" for problem in found}
        text = problems.document("new", RUNS, found, ratings)
        # A run without a problem counts as zero.
        self.assertIn("| `other` | `baseline` | 1 | 0.0 | 0.0 |", text)
        self.assertIn("| `idea` | `plain` | 3 | 1.0 | 0.7 |", text)
        self.assertIn("| `idea` | `plain` | Serious and medium | +1.0 | 0.00 | yes |", text)
        # Exactly twice the standard error is not clear.
        self.assertIn("| `idea` | `plain` | Serious | +0.7 | 0.33 | no |", text)
        self.assertIn("| `idea-4` | `plain` | 0 | 1 | 1 |", text)
        self.assertIn("| `idea` | P1 | serious | 2, 10 |", text)

    def test_every_option_is_compared_with_the_baseline(self):
        runs = [*RUNS, run("idea-5", "short"), run("other-2", "plain"), run("new-1", "plain")]
        found = problems.read_problems(TABLE, runs)
        text = problems.document("new", runs, found, {problem["id"]: "medium" for problem in found})
        self.assertIn("| `idea` | `plain` | Serious and medium | +0.7 | 0.33 | no |", text)
        # A single run has no standard error.
        self.assertIn("| `idea` | `short` | Serious and medium | −1.0 | – | – |", text)
        self.assertIn("| `other` | `plain` | Serious | +0.0 | – | – |", text)
        # Without a baseline, there is nothing to compare with.
        self.assertNotIn("| `new` | `plain` | Serious", text)


if __name__ == "__main__":
    unittest.main()
