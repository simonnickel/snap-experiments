#!/usr/bin/env python3
"""Tests what `sources.py` reads from the documents and the tool calls of a run. Works in a temporary folder and changes
nothing else.

Usage: sources-test.py
"""

import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
import sources

FINDINGS = """# Execution Findings: Item

## Review 1

### 1.1 First problem

- **Doubt**: It is rare.
- **Resolution**: Rejected, since it is rare.

### 1.2 Second problem

- **Problem**: It names a **Doubt** in its text.
- **Resolution**: Fixed.

## Review 2

- **Found**: nothing
"""


class DocumentsTest(unittest.TestCase):

    def test_learnings_end_at_the_next_section(self):
        self.assertEqual(sources.learnings("# H\n\n## Learnings\n\n- **A**\n  - File\n\n## Checks\n\n- B\n"),
                         "- **A**\n  - File")
        self.assertIsNone(sources.learnings("# H\n\n## Checks\n\n- B\n"))

    def test_heading_in_a_code_block_ends_no_section(self):
        text = "- A\n\n```md\n## Inner\n```\n\n- B"
        self.assertEqual(sources.learnings(f"## Learnings\n\n{text}\n\n## Checks\n"), text)

    def test_headlines_with_their_marks(self):
        self.assertEqual(sources.headlines(FINDINGS), ["1.1 First problem (doubted, rejected)", "1.2 Second problem"])

    def test_only_added_ideas(self):
        self.assertEqual(sources.added_ideas("+++ b/docs/todo/ideas.md\n- - **Old**\n+- **New**: Text\n - **Kept**\n"),
                         ["- **New**: Text"])

    def test_documents_are_read_from_the_branch(self):
        with tempfile.TemporaryDirectory() as folder:
            def run(*arguments):
                return subprocess.run(["git", "-C", folder, "-c", "user.name=t", "-c", "user.email=t@example.com",
                                       *arguments], check=True, capture_output=True, text=True).stdout.strip()

            def write(path, text):
                os.makedirs(os.path.dirname(os.path.join(folder, path)), exist_ok=True)
                with open(os.path.join(folder, path), "w") as file:
                    file.write(text)

            run("init", "--quiet", "--initial-branch=main")
            write("docs/todo/ideas.md", "- **Old**\n")
            run("add", "."), run("commit", "--quiet", "-m", "Start")
            commit = run("rev-parse", "HEAD")
            write("docs/todo/ideas.md", "- **Old**\n- **New**\n")
            write("docs/todo/done/item/3-execution-findings.md", FINDINGS)
            write("docs/todo/done/item/4-handover.md", "## Learnings\n\n- **A**\n")
            run("add", "."), run("commit", "--quiet", "-m", "Item")
            with (mock.patch.object(sources, "fetch_branch", lambda *_: "main"),
                  mock.patch.object(sources, "git", lambda _, *arguments: run(*arguments))):
                learned, findings, ideas = sources.read_documents("records", {"commit": commit})
        self.assertEqual(learned, "- **A**")
        self.assertEqual(list(findings), ["3-execution-findings.md"])
        self.assertEqual(ideas, ["- **New**"])


class FailedCallsTest(unittest.TestCase):

    def test_calls_are_grouped_by_reason(self):
        outputs = {"aaa": [("Exit code 1\n(eval):1: no matches found: *.swift", True), ("fine", False)],
                   "bbb": [("a.md\n(eval):3: no matches found: --include=*.md", True),
                           ("Exit code 1\ncat: /tmp/a1.md: No such file or directory", True)]}
        with mock.patch.object(sources, "calls",
                               lambda session: [("Bash", "", *output) for output in outputs[session]]):
            groups = sources.failed_calls([{"run": "idea-1", "session": "aaa"}, {"run": "idea-2", "session": "bbb"}])
        self.assertEqual(groups, [("no matches found", ["idea-1", "idea-2"]),
                                  ("cat: <path>: No such file or directory", ["idea-2"])])

    def test_quoted_text_is_not_the_reason(self):
        output = "- **Build**: error: in a document\n+ error: in a diff\nxcodebuild: error: no scheme named \"A\"."
        self.assertEqual(sources.reason(output), 'xcodebuild: error: no scheme named "<name>".')


if __name__ == "__main__":
    unittest.main()
