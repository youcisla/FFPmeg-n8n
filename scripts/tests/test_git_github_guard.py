import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".claude" / "guards"))
import git_github_guard as guard  # noqa: E402

ALLOWED = "https://github.com/youcisla/FFPmeg-n8n.git"


def bash(command, tool="Bash"):
    return {"tool_name": tool, "tool_input": {"command": command}}


def git(cwd, *args):
    subprocess.run(["git", "-C", str(cwd)] + list(args), check=True,
                   capture_output=True, text=True)


def make_repo(tmp):
    repo = Path(tmp) / "repo"
    repo.mkdir()
    git(repo, "init", "-q", "-b", "main")
    git(repo, "config", "user.email", "guard@example.com")
    git(repo, "config", "user.name", "Guard Test")
    git(repo, "remote", "add", "origin", ALLOWED)
    (repo / "file.txt").write_text("hello\n", encoding="utf8")
    git(repo, "add", "file.txt")
    git(repo, "commit", "-q", "-m", "initial")
    return repo


class GitGithubGuardTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = make_repo(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def denied(self, command, tool="Bash"):
        return guard.decide(bash(command, tool), repo_root=self.repo) is not None

    def allowed(self, command, tool="Bash"):
        return guard.decide(bash(command, tool), repo_root=self.repo) is None

    # Authorized repository operations
    def test_authorized_push_allowed(self):
        self.assertTrue(self.allowed("git push origin main"))
        self.assertTrue(self.allowed("git push origin feat/benchmarks"))
        self.assertTrue(self.allowed("git push"))
        self.assertTrue(self.allowed(f"git push {ALLOWED} main"))
        self.assertTrue(self.allowed("git push git@github.com:youcisla/FFPmeg-n8n.git main"))

    def test_authorized_commit_and_add_allowed(self):
        (self.repo / "notes.txt").write_text("new content\n", encoding="utf8")
        self.assertTrue(self.allowed("git add notes.txt"))
        self.assertTrue(self.allowed("git commit -m 'docs: note'"))
        self.assertTrue(self.allowed("git status --short"))
        self.assertTrue(self.allowed("git log --oneline -3"))

    def test_authorized_gh_commands_allowed(self):
        self.assertTrue(self.allowed("gh pr create --repo youcisla/FFPmeg-n8n --title 'x'"))
        self.assertTrue(self.allowed("gh pr merge 12 --repo youcisla/FFPmeg-n8n --squash"))
        self.assertTrue(self.allowed("gh pr checks 12 -R youcisla/FFPmeg-n8n"))
        self.assertTrue(self.allowed("gh issue list --repo=youcisla/FFPmeg-n8n"))
        self.assertTrue(self.allowed("gh run list --repo youcisla/FFPmeg-n8n"))
        self.assertTrue(self.allowed("gh auth status"))
        self.assertTrue(self.allowed("gh api repos/youcisla/FFPmeg-n8n/issues"))

    def test_authorized_remote_config_allowed(self):
        self.assertTrue(self.allowed(f"git remote set-url origin {ALLOWED}"))
        self.assertTrue(self.allowed("git config --get remote.origin.url"))

    # Other / unverified destinations
    def test_explicit_other_repo_rejected(self):
        self.assertTrue(self.denied("git push https://github.com/other/repo.git main"))
        self.assertTrue(self.denied("git push git@github.com:someone/else.git main"))

    def test_pushurl_override_rejected(self):
        git(self.repo, "remote", "set-url", "--add", "--push", "origin",
            "https://github.com/someone/other.git")
        self.assertTrue(self.denied("git push origin main"))

    def test_foreign_remote_rejected(self):
        git(self.repo, "remote", "add", "evil", "https://github.com/attacker/FFPmeg-n8n.git")
        self.assertTrue(self.denied("git push evil main"))

    def test_unknown_remote_rejected(self):
        self.assertTrue(self.denied("git push nosuchremote main"))

    def test_git_c_override_rejected(self):
        self.assertTrue(self.denied("git -c remote.origin.pushurl=https://github.com/x/y.git push origin main"))

    def test_config_other_destination_rejected(self):
        self.assertTrue(self.denied("git config remote.origin.pushurl https://github.com/x/y.git"))
        self.assertTrue(self.denied("git config url.https://github.com/.pushInsteadOf x:"))

    def test_gh_foreign_repo_rejected(self):
        self.assertTrue(self.denied("gh pr create --repo other/repo --title x"))
        self.assertTrue(self.denied("gh pr create --title x"))
        self.assertTrue(self.denied("gh api repos/other/repo/issues"))
        self.assertTrue(self.denied("gh repo clone other/repo"))

    # Destructive / prohibited operations
    def test_force_and_delete_pushes_rejected(self):
        for cmd in ("git push --force origin main", "git push -f origin main",
                    "git push --force-with-lease origin main", "git push origin +main",
                    "git push origin :main", "git push --delete origin main",
                    "git push --mirror origin"):
            self.assertTrue(self.denied(cmd), cmd)

    def test_destructive_local_git_rejected(self):
        for cmd in ("git reset --hard HEAD~1", "git clean -fd", "git checkout -- .",
                    "git restore .", "git filter-branch --tree-filter true HEAD",
                    "git branch -D main"):
            self.assertTrue(self.denied(cmd), cmd)

    def test_prohibited_gh_operations_rejected(self):
        for cmd in ("gh repo delete youcisla/FFPmeg-n8n --yes",
                    "gh repo edit youcisla/FFPmeg-n8n --visibility public",
                    "gh repo create foo/bar",
                    "gh auth logout",
                    "gh api repos/youcisla/FFPmeg-n8n/collaborators"):
            self.assertTrue(self.denied(cmd), cmd)

    def test_powershell_paths_checked(self):
        self.assertTrue(self.denied("git push https://github.com/other/repo.git main", "PowerShell"))
        self.assertTrue(self.allowed("git push origin main", "PowerShell"))

    # Secrets
    def test_secret_named_paths_blocked(self):
        self.assertTrue(self.denied("git add .env"))
        self.assertTrue(self.denied("git add config/credentials-prod.json"))
        self.assertTrue(self.denied("git add deploy.pem"))

    def test_secret_containing_commit_blocked(self):
        fake_token = "ghp_" + "A1b2C3d4E5f6G7h8I9j0" + "K1l2M3n4O5p6"
        (self.repo / "leak.txt").write_text("token = '" + fake_token + "'\n", encoding="utf8")
        git(self.repo, "add", "leak.txt")
        self.assertTrue(self.denied("git commit -m 'add leak'"))
        self.assertTrue(self.denied("git add ."))

    def test_clean_commit_allowed(self):
        (self.repo / "clean.txt").write_text("nothing sensitive here\n", encoding="utf8")
        git(self.repo, "add", "clean.txt")
        self.assertTrue(self.allowed("git commit -m 'add clean file'"))

    # Working-tree preservation
    def test_existing_user_modifications_preserved(self):
        target = self.repo / "file.txt"
        target.write_text("uncommitted user edit\n", encoding="utf8")
        self.assertTrue(self.denied("git reset --hard HEAD"))
        self.assertTrue(self.denied("git clean -fdx"))
        self.assertEqual(target.read_text(encoding="utf8"), "uncommitted user edit\n")
        (self.repo / "second.txt").write_text("safe\n", encoding="utf8")
        self.assertTrue(self.allowed("git add second.txt"))
        self.assertTrue(self.allowed("git commit -m 'add second'"))
        self.assertEqual(target.read_text(encoding="utf8"), "uncommitted user edit\n")
        self.assertTrue(self.allowed("git push origin main"))


if __name__ == "__main__":
    unittest.main()
