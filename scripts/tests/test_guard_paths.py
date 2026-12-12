import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HOOKS = Path(__file__).resolve().parents[2] / ".claude" / "hooks"
sys.path.insert(0, str(HOOKS))
import guard_paths  # noqa: E402


def bash(command):
    return {"tool_name": "Bash", "tool_input": {"command": command}}


def write(path):
    return {"tool_name": "Write", "tool_input": {"file_path": path}}


class GuardTests(unittest.TestCase):
    def test_blocks_env_read(self):
        self.assertIsNotNone(guard_paths.decide(bash("sed -n 's/=.*//' .env")))

    def test_blocks_sort_env(self):
        self.assertIsNotNone(guard_paths.decide(bash("sort .env")))

    def test_blocks_redirected_env(self):
        self.assertIsNotNone(guard_paths.decide(bash("cat<.env")))

    def test_blocks_inline_python_read(self):
        self.assertIsNotNone(guard_paths.decide(bash("python -c \"print(open('.env').read())\"")))

    def test_blocks_git_show_revision_path(self):
        self.assertIsNotNone(guard_paths.decide(bash("git show HEAD:.env")))

    def test_blocks_glob_env(self):
        self.assertIsNotNone(guard_paths.decide(bash("cat *.env")))

    def test_blocks_bracket_glob(self):
        self.assertIsNotNone(guard_paths.decide(bash("cat .[e]nv")))

    def test_blocks_powershell_read(self):
        event = {"tool_name": "PowerShell", "tool_input": {"command": "Get-Content .env"}}
        self.assertIsNotNone(guard_paths.decide(event))

    def test_blocks_mention_in_grep(self):
        self.assertIsNotNone(guard_paths.decide(bash("grep -n .env AGENTS.md")))

    def test_allows_env_example(self):
        self.assertIsNone(guard_paths.decide(bash("cat .env.example")))

    def test_allows_git_status(self):
        self.assertIsNone(guard_paths.decide(bash("git status --porcelain")))

    def test_blocks_n8n_data_write(self):
        self.assertIsNotNone(guard_paths.decide(write("C:/repo/n8n_data/db.json")))

    def test_blocks_settings_local_write(self):
        self.assertIsNotNone(guard_paths.decide(write("C:/repo/.claude/settings.local.json")))

    def test_blocks_multiedit_secret(self):
        event = {"tool_name": "MultiEdit", "tool_input": {"file_path": "C:/repo/.env"}}
        self.assertIsNotNone(guard_paths.decide(event))

    def test_blocks_hook_self_edit(self):
        self.assertIsNotNone(guard_paths.decide(write("C:/repo/.claude/hooks/guard_paths.py")))

    def test_blocks_relative_hook_edit(self):
        self.assertIsNotNone(guard_paths.decide(write(".claude/hooks/guard_paths.py")))

    def test_allows_docs_write(self):
        self.assertIsNone(guard_paths.decide(write("C:/repo/docs/agent-system/STATUS.md")))

    def test_blocks_key_file_write(self):
        self.assertIsNotNone(guard_paths.decide(write("C:/repo/deploy/oci.key")))


class NormalisationTests(unittest.TestCase):
    def test_blocks_dotdot_traversal(self):
        self.assertIsNotNone(guard_paths.decide(write("C:/repo/docs/../.env")))
        self.assertIsNotNone(guard_paths.decide(write("C:/repo/docs/../../.env")))

    def test_blocks_absolute_path_outside_repo(self):
        self.assertIsNotNone(guard_paths.decide(write("D:/other/private.key")))
        self.assertIsNotNone(guard_paths.decide(write("/srv/n8n_data/db.json")))

    def test_blocks_symlink_escape(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "repo"
            outside = Path(tmp) / "outside"
            root.mkdir()
            outside.mkdir()
            (outside / ".env").write_text("x", encoding="utf-8")
            link = root / "notes.txt"
            try:
                os.symlink(outside / ".env", link)
            except (OSError, NotImplementedError):
                self.skipTest("symlinks unavailable")
            self.assertIsNotNone(guard_paths.decide(write(str(link))))

    def test_blocks_mixed_separators(self):
        self.assertIsNotNone(guard_paths.decide(write(r"C:\repo\docs\..\.env")))
        self.assertIsNotNone(guard_paths.decide(write(r"C:/repo\.claude\hooks\guard_paths.py")))

    def test_blocks_case_variants(self):
        self.assertIsNotNone(guard_paths.decide(write("C:/repo/.CLAUDE/HOOKS/GUARD_PATHS.PY")))
        self.assertIsNotNone(guard_paths.decide(write("C:/repo/.ENV")))

    def test_allows_normal_edit(self):
        self.assertIsNone(guard_paths.decide(write("C:/repo/docs/agent-system/STATUS.md")))
        self.assertIsNone(guard_paths.decide(write("C:/repo/docs/../docs/README.md")))
        self.assertIsNone(guard_paths.decide(write(r"C:\repo\scripts\agent_tasks.py")))

    def test_fails_closed_when_resolution_fails(self):
        with mock.patch.object(guard_paths, "resolve_path", return_value=None):
            self.assertIsNotNone(guard_paths.decide(write("C:/repo/docs/ok.md")))


if __name__ == "__main__":
    unittest.main()

class TrailingAndFailClosedTests(unittest.TestCase):
    def test_blocks_env_with_trailing_dot_space_or_stream(self):
        for path in ("C:/repo/.env.", "C:/repo/.env ", "C:/repo/.env::$DATA", "C:/repo/.ENV."):
            decision = guard_paths.decide(write(path))
            self.assertIsNotNone(decision, path)
            self.assertEqual(decision["hookSpecificOutput"]["permissionDecision"], "deny")

    def test_allows_env_example(self):
        self.assertIsNone(guard_paths.decide(write("C:/repo/.env.example")))

    def test_unexpected_error_fails_closed(self):
        import io
        from contextlib import redirect_stdout
        event = '{"tool_name":"Write","tool_input":{"file_path":"C:/repo/docs/ok.md"}}'
        with mock.patch.object(guard_paths, "decide", side_effect=RuntimeError("boom")):
            with mock.patch("sys.stdin", io.StringIO(event)):
                out = io.StringIO()
                with redirect_stdout(out):
                    code = guard_paths.main()
        self.assertEqual(code, 0)
        self.assertIn('"deny"', out.getvalue())
