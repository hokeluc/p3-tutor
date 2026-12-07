"""Tests for the keys guard, tutor/.claude/hooks/keys_guard.py.

Each test runs the hook script the way Claude Code does: a JSON tool call on stdin, then
the exit code is checked. Exit 2 blocks the call, exit 0 lets it go ahead. Nothing here calls Claude.
"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUARD = ROOT / "tutor" / ".claude" / "hooks" / "keys_guard.py"
SETTINGS = ROOT / "tutor" / ".claude" / "settings.json"


class GuardCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.cwd = Path(self._tmp.name).resolve()
        for folder in ("keys", "quizzes", "lessons"):
            (self.cwd / folder).mkdir()

    def run_guard(self, tool, tool_input, agent=None, raw=None):
        event = {"tool_name": tool, "tool_input": tool_input, "cwd": str(self.cwd)}
        if agent:
            event["agent_type"] = agent
            event["agent_id"] = "agent-1"
        payload = raw if raw is not None else json.dumps(event)
        return subprocess.run(
            [sys.executable, "-I", str(GUARD)], input=payload, capture_output=True, text=True, timeout=30
        )

    def assertBlocked(self, tool, tool_input, agent=None):
        done = self.run_guard(tool, tool_input, agent)
        self.assertEqual(done.returncode, 2, f"{tool} {tool_input} should be blocked: {done.stderr}")
        self.assertIn("keys/", done.stderr)

    def assertAllowed(self, tool, tool_input, agent=None):
        done = self.run_guard(tool, tool_input, agent)
        self.assertEqual(done.returncode, 0, f"{tool} {tool_input} should pass: {done.stderr}")


class MainConversationBlocked(GuardCase):
    def test_read_key(self):
        self.assertBlocked("Read", {"file_path": "keys/0001.json"})

    def test_read_key_other_spellings(self):
        for path in ("./keys/0001.json", "keys\\0001.json", str(self.cwd / "keys" / "0001.json"),
                     "lessons/../keys/0001.json", "KEYS/0001.json"):
            with self.subTest(path=path):
                self.assertBlocked("Read", {"file_path": path})

    def test_read_key_through_a_symlink(self):
        link = self.cwd / "notes-link"
        link.symlink_to(self.cwd / "keys")
        self.assertBlocked("Read", {"file_path": "notes-link/0001.json"})

    def test_grep_key_folder_or_glob(self):
        self.assertBlocked("Grep", {"pattern": "answer", "path": "keys"})
        self.assertBlocked("Grep", {"pattern": "answer", "path": ".", "glob": "keys/*.json"})

    def test_grep_whole_workspace_with_content(self):
        self.assertBlocked("Grep", {"pattern": "answer", "output_mode": "content"})
        self.assertBlocked("Grep", {"pattern": "answer", "path": ".", "output_mode": "content"})

    def test_glob_keys(self):
        self.assertBlocked("Glob", {"pattern": "keys/*.json"})
        self.assertBlocked("Glob", {"pattern": "**/keys/**"})
        self.assertBlocked("Glob", {"pattern": "*.json", "path": "keys"})

    def test_bash_reads(self):
        for command in ("cat keys/0001.json", "cat ./keys/0001.json", "head -5 keys\\0001.json",
                        "cd keys && cat 0001.json", "cat k*/0001.json", "cat */0001.json",
                        "grep -rn answer .", "rg answer", "cat \"keys/0001.json\""):
            with self.subTest(command=command):
                self.assertBlocked("Bash", {"command": command})

    def test_powershell_reads(self):
        self.assertBlocked("PowerShell", {"command": "Get-Content keys/0001.json"})
        self.assertBlocked("PowerShell", {"command": "Get-Content keys\\0001.json"})

    def test_other_subagents_are_blocked_too(self):
        self.assertBlocked("Read", {"file_path": "keys/0001.json"}, agent="quiz-reviewer")


class GraderAllowed(GuardCase):
    def test_grader_reads_keys_with_every_tool(self):
        self.assertAllowed("Read", {"file_path": "keys/0001.json"}, agent="grader")
        self.assertAllowed("Grep", {"pattern": "answer", "path": "keys"}, agent="grader")
        self.assertAllowed("Glob", {"pattern": "keys/*.json"}, agent="grader")
        self.assertAllowed("Bash", {"command": "cat keys/0001.json"}, agent="grader")
        self.assertAllowed("PowerShell", {"command": "Get-Content keys/0001.json"}, agent="grader")

    def test_removed_grade_reviewer_is_blocked(self):
        self.assertBlocked("Read", {"file_path": "keys/0001.json"}, agent="grade-reviewer")


class OtherReadsStillWork(GuardCase):
    def test_main_conversation_other_files(self):
        self.assertAllowed("Read", {"file_path": "quizzes/0001.json"})
        self.assertAllowed("Read", {"file_path": "MISSION.md"})
        self.assertAllowed("Read", {"file_path": str(self.cwd / "lessons" / "0001-x.html")})
        self.assertAllowed("Read", {"file_path": "notes-on-keys.md"})

    def test_main_conversation_searches(self):
        self.assertAllowed("Glob", {"pattern": "lessons/*.html"})
        self.assertAllowed("Glob", {"pattern": "**/*.json"})
        self.assertAllowed("Grep", {"pattern": "answer", "path": "lessons", "output_mode": "content"})
        self.assertAllowed("Grep", {"pattern": "answer"})
        self.assertAllowed("Grep", {"pattern": "keys", "path": "lessons"})

    def test_main_conversation_shell(self):
        for command in ("ls lessons", "ls", "ls *", "cat quizzes/0001.json", "grep -n answer lessons/0001-x.html",
                        "grep -rn answer lessons"):
            with self.subTest(command=command):
                self.assertAllowed("Bash", {"command": command})
        self.assertAllowed("PowerShell", {"command": "Get-Content quizzes/0001.json"})


class FailsClosed(GuardCase):
    def test_unreadable_input_is_blocked(self):
        for raw in ("", "not json", "[]", "null"):
            with self.subTest(raw=raw):
                done = self.run_guard("Read", {}, raw=raw)
                self.assertEqual(done.returncode, 2, done.stderr)

    def test_missing_fields_do_not_crash(self):
        done = self.run_guard("Read", {})
        self.assertEqual(done.returncode, 0, done.stderr)


class Registration(unittest.TestCase):
    def test_hook_is_registered_for_every_reading_tool(self):
        settings = json.loads(SETTINGS.read_text(encoding="utf-8"))
        entries = settings["hooks"]["PreToolUse"]
        self.assertEqual(len(entries), 1)
        self.assertEqual(set(entries[0]["matcher"].split("|")), {"Read", "Grep", "Glob", "Bash", "PowerShell"})
        hook = entries[0]["hooks"][0]
        self.assertEqual(hook["type"], "command")
        self.assertTrue(hook["onFailure"] == "block")
        self.assertIn("$CLAUDE_PROJECT_DIR/.claude/hooks/keys_guard.py", hook["command"])

    def test_existing_permissions_are_kept(self):
        settings = json.loads(SETTINGS.read_text(encoding="utf-8"))
        self.assertIn("Agent(p3-guide)", settings["permissions"]["deny"])
        self.assertTrue(GUARD.is_file())


if __name__ == "__main__":
    unittest.main()
