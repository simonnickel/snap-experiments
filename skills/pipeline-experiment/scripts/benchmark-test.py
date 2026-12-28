#!/usr/bin/env python3
"""Tests how `benchmark.py` splits the cost of a run. Works in a temporary folder and changes nothing else.

Usage: benchmark-test.py
"""

import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
import benchmark
from benchmark import metrics

MODEL = "claude-opus-5-6"


def message(text, minute):
    return {"type": "user", "timestamp": f"2026-01-01T10:{minute:02}:00Z", "message": {"content": text}}


def turn(name, minute, write=0, read=0, output=0):
    return {"type": "assistant", "timestamp": f"2026-01-01T10:{minute:02}:00Z",
            "message": {"id": name, "model": MODEL, "content": [],
                        "usage": {"cache_creation_input_tokens": write, "cache_read_input_tokens": read, "output_tokens": output}}}


def price(write=0, read=0, output=0):
    input_price, read_price = metrics.PRICES[MODEL]
    return (write * 1.25 * input_price + output * 5 * input_price + read * read_price) / 1_000_000


class BenchmarkTest(unittest.TestCase):

    def read(self, main, subagent):
        with tempfile.TemporaryDirectory() as root:
            folder = os.path.join(root, "project", "aaa", "subagents")
            os.makedirs(folder)
            for path, entries in ((os.path.join(root, "project", "aaa.jsonl"), main), (os.path.join(folder, "agent-1.jsonl"), subagent)):
                with open(path, "w") as file:
                    file.writelines(json.dumps(entry) + "\n" for entry in entries)
            with mock.patch.object(metrics, "transcripts_root", lambda: root):
                return benchmark.read_run("aaa")

    def test_cost_by_stage_and_step(self):
        run = self.read([turn("m", 0, output=100)], [
            message("Pipeline step: idea, Plan, make", 0), turn("a", 2, output=200),
            message("Pipeline step: idea, Plan, resolve", 10), turn("b", 13, output=400)])
        self.assertAlmostEqual(run["stages"][metrics.MAIN], price(output=100))
        self.assertAlmostEqual(run["stages"]["Plan"], price(output=600))
        self.assertAlmostEqual(run["steps"]["make"], price(output=200))
        self.assertAlmostEqual(run["steps"]["resolve"], price(output=400))
        self.assertEqual(run["time"], 5 * 60)

    def test_start_context_of_all_transcripts(self):
        run = self.read([turn("m", 0, write=1000)], [message("Pipeline step: idea, Plan, make", 0), turn("a", 1, write=2000, output=100)])
        self.assertAlmostEqual(run["start"], price(write=3000))

    def test_time_without_the_wait_before_the_same_step_continues(self):
        run = self.read([], [message("Pipeline step: idea, Plan, make", 0), turn("a", 2, output=1),
                             message("Pipeline step: idea, Plan, make", 10), turn("b", 12, output=1)])
        self.assertEqual(run["time"], 4 * 60)

    def test_entries_of_one_response_count_once(self):
        run = self.read([turn("m", 0, output=100), turn("m", 0, output=100)], [])
        self.assertAlmostEqual(run["stages"][metrics.MAIN], price(output=100))

    def test_subagent_without_a_step_line_is_shown(self):
        run = self.read([], [message("Look something up", 0), turn("a", 1, output=100)])
        self.assertAlmostEqual(run["stages"]["Unknown"], price(output=100))
        self.assertIn("Unknown", benchmark.render({"idea": [run]}))

    def test_missing_transcript(self):
        with tempfile.TemporaryDirectory() as root, mock.patch.object(metrics, "transcripts_root", lambda: root):
            self.assertIsNone(benchmark.read_run("aaa"))


if __name__ == "__main__":
    unittest.main()
