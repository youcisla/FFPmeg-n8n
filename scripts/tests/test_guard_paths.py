import sys
import unittest
from pathlib import Path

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


if __name__ == "__main__":
    unittest.main()
