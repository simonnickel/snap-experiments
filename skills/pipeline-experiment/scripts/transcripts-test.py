#!/usr/bin/env python3
"""Tests what `transcripts.py` finds in the transcripts of a run. Works in a temporary folder and changes nothing else.

Usage: transcripts-test.py
"""

import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
import transcripts

CLONES = "/work/snaps-experiments"
RECORDS = [{"run": "idea-1", "session": "aaa"}, {"run": "idea-10", "session": "bbb"}]


class SearchTest(unittest.TestCase):

    def search(self, command, output="", failed=False, tool="Bash", file="aaa.jsonl"):
        """The mentions and the denied commands of `idea-1` with a single tool call."""
        call = {"type": "tool_use", "id": "1", "name": tool, "input": {"command": command}}
        result = {"type": "tool_result", "tool_use_id": "1", "is_error": failed,
                  "content": [{"type": "text", "text": output}]}
        with tempfile.TemporaryDirectory() as projects:
            path = os.path.join(projects, "project", file)
            os.makedirs(os.path.dirname(path))
            with open(path, "w") as transcript:
                for part in (call, result):
                    transcript.write(json.dumps({"message": {"content": [part]}}) + "\n")
            with (mock.patch.object(transcripts, "PROJECTS", projects),
                  mock.patch.object(transcripts, "clones_folder", lambda experiment: f"{CLONES}/{experiment}")):
                return transcripts.search(RECORDS, "test")

    def test_places_a_run_should_not_read(self):
        for line in ("cat ../snap-experiments/records/x.md", "git show 1a2b3c:docs/experiments/notes.md",
                     "cat snap/.worktrees/experiments/test/bbb/AGENTS.md", f"cat {CLONES}/test/idea-10/a.swift",
                     f"cat {CLONES}/earlier/idea-1/a.swift"):
            with self.subTest(line):
                self.assertEqual(self.search(line)[0], {line: ["idea-1"]})
                self.assertEqual(self.search("ls", output=line)[0], {line: ["idea-1"]})

    def test_own_clone_and_session_are_left_out(self):
        command, output = f"cat {CLONES}/test/idea-1/a.swift", "snap/.worktrees/experiments/test/aaa"
        self.assertEqual(self.search(command, output), ({}, []))

    def test_messages_between_agents_are_left_out(self):
        self.assertEqual(self.search("Do not read snap-experiments.", tool="Agent"), ({}, []))

    def test_subagents_are_searched(self):
        self.assertEqual(self.search("ls snap-experiments", file="aaa/subagents/agent-1.jsonl")[0],
                         {"ls snap-experiments": ["idea-1"]})

    def test_denied_commands(self):
        reason = "Permission for this action was denied by the classifier."
        self.assertEqual(self.search("cat run.sh", reason, failed=True)[1], [("idea-1", reason, "cat run.sh")])
        partly = "ls: /tmp: Operation not permitted"
        self.assertEqual(self.search("ls; ls /tmp", f"a.swift\n{partly}")[1], [("idea-1", partly, "ls; ls /tmp")])
        self.assertEqual(self.search("swift build", "error: no such module", failed=True)[1], [])


if __name__ == "__main__":
    unittest.main()
