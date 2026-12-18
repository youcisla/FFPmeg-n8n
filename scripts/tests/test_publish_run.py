import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]
SCRIPT = SCRIPTS / "publish_run.py"
ALLOWED_REMOTE = "https://github.com/youcisla/FFPmeg-n8n.git"
REVIEWER = "independent-reviewer"

DEFAULT_INCLUDE = [
    "episode.json",
    "CINEMATOGRAPHY-NOTES.md",
    "final.mp4",
    "final_captioned.mp4",
    "renders/*.mp4",
    "benchmark/compare_*.mp4",
    "benchmark/compare_*_sheet.png",
    "benchmark/motion_*.png",
    "benchmark/measurements.json",
    "benchmark/independent_review_round*.md",
    "benchmark/review_receipt.json",
    "render_logs/*.log",
    "asset_render_state.json",
    "memory_profile.json",
    "approved_script.md",
    "timing.json",
    "word_timestamps.json",
    "asr_words.json",
    "subtitles.srt",
    "subtitles.ass",
    "narration.wav",
    "narration_norm.wav",
]
DEFAULT_EXCLUDE = [
    "scenes/**",
    "renders_draft/**",
    "video.mp4",
    "animatic*",
]


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def make_policy(
    series_id="series-a",
    run_root=None,
    include=None,
    exclude=None,
    caps=None,
    extra_series=None,
):
    policy = {
        "schema": "ffpmeg.deliverable-policy/v1",
        "series": {
            series_id: {
                "run_root": run_root or f"runs/{series_id}",
                "include": list(include if include is not None else DEFAULT_INCLUDE),
                "exclude": list(exclude if exclude is not None else DEFAULT_EXCLUDE),
            }
        },
    }
    if caps is not None:
        policy["caps"] = caps
    if extra_series:
        policy["series"].update(extra_series)
    return policy


class Repo:
    def __init__(self, policy=None, prefix="ffpmeg-test-"):
        self.tmp = tempfile.mkdtemp(prefix=prefix)
        self.root = Path(self.tmp)
        self._git("init", "-b", "main")
        self._git("remote", "add", "origin", ALLOWED_REMOTE)
        (self.root / ".gitignore").write_bytes(("runs/\nruns dir/\n").encode("utf-8"))
        self.write_policy(policy if policy is not None else make_policy())
        self._git("add", ".gitignore", "deliverables/policy.json")
        self._git("commit", "-m", "chore: init test repo")

    def cleanup(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def _git(self, *args, check=True, input_data=None):
        env = os.environ.copy()
        env["GIT_TERMINAL_PROMPT"] = "0"
        proc = subprocess.run(
            [
                "git",
                "-c", "user.name=Test User",
                "-c", "user.email=test@example.com",
                "-c", "commit.gpgsign=false",
                "-c", "core.autocrlf=false",
                *args,
            ],
            cwd=self.root,
            input=input_data,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            env=env,
        )
        if check and proc.returncode != 0:
            raise AssertionError(
                f"git {' '.join(args)} failed: {proc.stderr.decode('utf-8', 'replace')}"
            )
        return proc

    def git_out(self, *args, input_data=None, check=True):
        return self._git(*args, input_data=input_data, check=check).stdout

    def git_text(self, *args, input_data=None):
        return self.git_out(*args, input_data=input_data).decode("utf-8", "replace").strip()

    def cli(self, *args, expect=None):
        env = os.environ.copy()
        env["GIT_TERMINAL_PROMPT"] = "0"
        proc = subprocess.run(
            [sys.executable, "-I", "-B", str(SCRIPT), *args],
            cwd=self.root,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            env=env,
        )
        if expect is not None and proc.returncode != expect:
            raise AssertionError(
                f"cli {args} rc={proc.returncode} expected {expect}\n"
                f"stdout: {proc.stdout}\nstderr: {proc.stderr}"
            )
        return proc

    def write_policy(self, policy):
        path = self.root / "deliverables" / "policy.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(policy, str):
            path.write_bytes((policy).encode("utf-8"))
        else:
            path.write_bytes((json.dumps(policy, indent=2, sort_keys=True) + "\n").encode("utf-8"))
        return path

    def commit_all(self, message="chore: test fixture"):
        self._git("add", "-A")
        self._git("commit", "-m", message)

    def add_run(
        self,
        series="series-a",
        run_id="run-a",
        *,
        run_root=None,
        files=None,
        receipt=True,
        receipt_rels=None,
        scope="benchmark",
        verdict="accepted",
        reviewer=REVIEWER,
        critical_defects=None,
        notes="independent review",
        receipt_overrides=None,
    ):
        root_rel = run_root or f"runs/{series}"
        run_rel = f"{root_rel}/{run_id}"
        if files is None:
            files = {
                "final.mp4": f"FINAL-{run_id}".encode(),
                "renders/k01.mp4": f"SHOT-{run_id}".encode(),
                "episode.json": (
                    json.dumps({"series": series, "run_id": run_id}, sort_keys=True) + "\n"
                ).encode(),
                "render_logs/k01.log": b"render completed\n",
                "benchmark/measurements.json": b'{"fps": 24}\n',
                "benchmark/independent_review_round1.md": b"# Independent review\nPASS\n",
            }
        for rel, data in files.items():
            p = self.root / run_rel / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            if isinstance(data, str):
                data = data.encode()
            p.write_bytes(data)
        if receipt:
            rels = receipt_rels
            if rels is None:
                rels = sorted(r for r in files if r != "benchmark/review_receipt.json")
            receipt_obj = {
                "schema": "ffpmeg.review-receipt/v1",
                "series_id": series,
                "run_id": run_id,
                "acceptance_scope": scope,
                "verdict": verdict,
                "reviewer": reviewer,
                "reviewed_at": "2026-12-15T12:00:00Z",
                "artifacts": [
                    {
                        "path": f"{run_rel}/{rel}",
                        "sha256": sha_file(self.root / run_rel / rel),
                    }
                    for rel in sorted(rels)
                ],
                "critical_defects": list(critical_defects or []),
                "notes": notes,
            }
            if receipt_overrides:
                receipt_obj.update(receipt_overrides)
            rp = self.root / run_rel / "benchmark" / "review_receipt.json"
            rp.parent.mkdir(parents=True, exist_ok=True)
            rp.write_bytes((json.dumps(receipt_obj, indent=2, sort_keys=True) + "\n").encode("utf-8"))
        return run_rel

    def publish(
        self,
        run_rel,
        *,
        series="series-a",
        reviewer=REVIEWER,
        status="accepted",
        commit=True,
        push=False,
        dry_run=False,
        scope=None,
        expect=None,
    ):
        args = [
            "publish",
            "--series",
            series,
            "--run",
            run_rel,
            "--status",
            status,
            "--reviewed-by",
            reviewer,
        ]
        if scope:
            args.extend(["--acceptance-scope", scope])
        if commit:
            args.append("--commit")
        if push:
            args.append("--push")
        if dry_run:
            args.append("--dry-run")
        return self.cli(*args, expect=expect)

    def manifest_path(self, series="series-a"):
        return self.root / "deliverables" / series / "manifest.json"

    def manifest(self, series="series-a"):
        return json.loads(self.manifest_path(series).read_text(encoding="utf-8"))

    def head(self):
        return self.git_text("rev-parse", "HEAD")

    def tracked_run_paths(self):
        out = self.git_out("ls-files", "-z")
        return sorted(
            p.decode("utf-8")
            for p in out.split(b"\0")
            if p and b"runs/" in p
        )

    def index_total_bytes(self):
        raw = self.git_out("ls-files", "--stage", "-z")
        entries = []
        for token in raw.split(b"\0"):
            if not token:
                continue
            meta, path = token.split(b"\t", 1)
            mode, sha, stage = meta.decode().split()
            entries.append((mode, sha, stage))
        shas = sorted({sha for mode, sha, stage in entries if stage == "0" and mode != "160000"})
        sizes = {}
        if shas:
            out = self.git_out(
                "cat-file", "--batch-check=%(objectname) %(objectsize)",
                input_data=("\n".join(shas) + "\n").encode(),
            )
            for line in out.decode().splitlines():
                sha, size = line.split()
                sizes[sha] = int(size)
        total = 0
        for mode, sha, stage in entries:
            if stage == "0" and mode != "160000":
                total += sizes[sha]
        return total


class BaseRepoTest(unittest.TestCase):
    def setUp(self):
        self.repos = []

    def tearDown(self):
        for repo in self.repos:
            repo.cleanup()

    def new_repo(self, policy=None, prefix="ffpmeg-test-"):
        repo = Repo(policy=policy, prefix=prefix)
        self.repos.append(repo)
        return repo


class PublishFlowTests(BaseRepoTest):
    def test_a_publish_b_supersedes_and_clean_checkout_has_only_latest(self):
        repo = self.new_repo()
        init_head = repo.head()
        run_a = repo.add_run(run_id="run-a")
        a_files = {
            rel: (repo.root / run_a / rel).read_bytes()
            for rel in ("final.mp4", "renders/k01.mp4", "episode.json")
        }
        proc = repo.publish(run_a, expect=0)
        report = json.loads(proc.stdout)
        self.assertEqual(report["status"], "committed")
        self.assertEqual(report["action"], "publish")
        head_a = repo.head()
        self.assertEqual(report["commit"], head_a)
        self.assertEqual(
            repo.git_text("log", "-1", "--pretty=%s"),
            "chore(deliverables): publish series-a run-a",
        )
        manifest = repo.manifest()
        self.assertEqual(manifest["schema"], "ffpmeg.deliverables/v1")
        self.assertEqual(manifest["series_id"], "series-a")
        self.assertEqual(manifest["run_id"], "run-a")
        self.assertEqual(manifest["run_path"], "runs/series-a/run-a")
        self.assertEqual(manifest["status"], "accepted")
        self.assertEqual(manifest["acceptance_scope"], "benchmark")
        self.assertEqual(manifest["source_commit"], init_head)
        self.assertIsNone(manifest["supersedes"])
        self.assertEqual(manifest["reviewed_by"], REVIEWER)
        self.assertEqual(manifest["review"]["path"], f"{run_a}/benchmark/review_receipt.json")
        self.assertEqual(
            [a["path"] for a in manifest["artifacts"]],
            sorted(a["path"] for a in manifest["artifacts"]),
        )
        self.assertTrue(all(a["role"] for a in manifest["artifacts"]))
        self.assertRegex(manifest["promoted_at"], r"Z$")

        repo.cli("check", expect=0)
        a_tracked = set(repo.tracked_run_paths())
        self.assertIn(f"{run_a}/final.mp4", a_tracked)
        self.assertIn(f"{run_a}/benchmark/review_receipt.json", a_tracked)

        # Publish B: supersedes A, removes A from index, keeps A on disk untouched.
        run_b = repo.add_run(run_id="run-b")
        b_tracked = set()
        for rel in ("final.mp4", "renders/k01.mp4", "episode.json"):
            b_tracked.add(f"{run_b}/{rel}")
        proc_b = repo.publish(run_b, expect=0)
        report_b = json.loads(proc_b.stdout)
        head_b = repo.head()
        self.assertEqual(report_b["commit"], head_b)
        self.assertNotEqual(head_a, head_b)
        manifest_b = repo.manifest()
        self.assertEqual(manifest_b["run_id"], "run-b")
        self.assertEqual(manifest_b["supersedes"], "run-a")
        self.assertEqual(repo.git_text("rev-parse", f"{head_b}^"), head_a)
        for rel, data in a_files.items():
            on_disk = repo.root / run_a / rel
            self.assertTrue(on_disk.is_file())
            self.assertEqual(on_disk.read_bytes(), data)
        tracked_b = set(repo.tracked_run_paths())
        self.assertFalse(any("/run-a/" in p for p in tracked_b))
        self.assertTrue(
            {f"{run_b}/final.mp4", f"{run_b}/benchmark/review_receipt.json"} <= tracked_b
        )
        repo.cli("check", expect=0)

        # Clean checkout at head_b contains only latest; prior commit still has A.
        tree_a = repo.git_text("ls-tree", "-r", "--name-only", head_a)
        self.assertIn(f"{run_a}/final.mp4", tree_a)
        tree_b = repo.git_text("ls-tree", "-r", "--name-only", head_b)
        self.assertNotIn(f"{run_a}/final.mp4", tree_b)
        self.assertIn(f"{run_b}/final.mp4", tree_b)

        wt_parent = Path(tempfile.mkdtemp(prefix="ffpmeg-wt-"))
        self.addCleanup(lambda: shutil.rmtree(wt_parent, ignore_errors=True))
        wt = wt_parent / "wt"
        repo._git("worktree", "add", "--detach", str(wt), head_b)
        try:
            wt_env = os.environ.copy()
            wt_env["GIT_TERMINAL_PROMPT"] = "0"
            wt_check = subprocess.run(
                [sys.executable, "-I", "-B", str(SCRIPT), "check"],
                cwd=wt,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                env=wt_env,
            )
            self.assertEqual(wt_check.returncode, 0, wt_check.stderr)
            wt_files = subprocess.run(
                ["git", "ls-files"],
                cwd=wt,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
            ).stdout.splitlines()
            wt_run_files = [p for p in wt_files if p.startswith("runs/")]
            self.assertTrue(wt_run_files)
            self.assertFalse(any("/run-a/" in p for p in wt_run_files))
            self.assertTrue(any("/run-b/" in p for p in wt_run_files))
        finally:
            repo._git("worktree", "remove", "--force", str(wt), check=False)

        # show is read-only and returns current manifest.
        status_before = repo.git_out("status", "--porcelain")
        show = repo.cli("show", "--series", "series-a", expect=0)
        self.assertEqual(json.loads(show.stdout), manifest_b)
        self.assertEqual(repo.git_out("status", "--porcelain"), status_before)
        self.assertEqual(repo.head(), head_b)

    def test_idempotent_same_run_same_hashes_is_noop(self):
        repo = self.new_repo()
        run_a = repo.add_run(run_id="run-a")
        repo.publish(run_a, expect=0)
        head = repo.head()
        manifest_bytes = repo.manifest_path().read_bytes()
        proc = repo.publish(run_a, expect=0)
        report = json.loads(proc.stdout)
        self.assertEqual(report["action"], "no-op")
        self.assertEqual(report["status"], "no-op")
        self.assertEqual(repo.head(), head)
        self.assertEqual(repo.manifest_path().read_bytes(), manifest_bytes)

    def test_changed_content_requires_fresh_review(self):
        repo = self.new_repo()
        run_a = repo.add_run(run_id="run-a")
        head = repo.head()
        # Artifact changes after receipt was written: receipt is stale.
        (repo.root / run_a / "final.mp4").write_bytes(b"CHANGED-CONTENT")
        proc = repo.publish(run_a, commit=True, expect=1)
        self.assertIn("stale or forged receipt", proc.stderr)
        self.assertEqual(repo.head(), head)
        self.assertFalse(repo.manifest_path().exists())
        # After publish, changing tracked content is rejected as dirty first.
        repo2 = self.new_repo()
        run2 = repo2.add_run(run_id="run-a")
        repo2.publish(run2, expect=0)
        head2 = repo2.head()
        manifest_bytes = repo2.manifest_path().read_bytes()
        (repo2.root / run2 / "final.mp4").write_bytes(b"CHANGED-CONTENT")
        proc = repo2.publish(run2, commit=True, expect=1)
        self.assertIn("worktree must be clean", proc.stderr)
        self.assertEqual(repo2.head(), head2)
        self.assertEqual(repo2.manifest_path().read_bytes(), manifest_bytes)

    def test_dry_run_does_not_write_stage_commit_or_lock(self):
        repo = self.new_repo()
        run_a = repo.add_run(run_id="run-a")
        head = repo.head()
        status_before = repo.git_out("status", "--porcelain", "-z")
        proc = repo.publish(run_a, dry_run=True, expect=0)
        report = json.loads(proc.stdout)
        self.assertTrue(report["ok"])
        self.assertEqual(report["action"], "publish")
        self.assertEqual(repo.git_text("status", "--porcelain"), "")
        self.assertEqual(repo.git_out("status", "--porcelain", "-z"), status_before)
        self.assertEqual(repo.head(), head)
        self.assertFalse(repo.manifest_path().exists())
        self.assertFalse((repo.root / ".git" / "deliverables-publish.lock").exists())
        self.assertFalse(repo.git_out("diff", "--cached", "--name-only"))

    def test_dirty_worktree_rejected_ignored_run_files_allowed(self):
        repo = self.new_repo()
        run_a = repo.add_run(run_id="run-a")
        # runs/ is ignored: clean status and dry-run must pass.
        repo.publish(run_a, dry_run=True, expect=0)
        scratch = repo.root / "scratch.txt"
        scratch.write_bytes(("untracked").encode("utf-8"))
        proc = repo.publish(run_a, commit=True, expect=1)
        self.assertIn("worktree must be clean", proc.stderr)
        scratch.unlink()
        policy_path = repo.root / "deliverables" / "policy.json"
        original = policy_path.read_bytes()
        policy_path.write_bytes(original + b"\n")
        proc = repo.publish(run_a, commit=True, expect=1)
        self.assertIn("worktree must be clean", proc.stderr)
        policy_path.write_bytes(original)
        staged = repo.root / "other.txt"
        staged.write_bytes(("staged").encode("utf-8"))
        repo._git("add", "other.txt")
        proc = repo.publish(run_a, commit=True, expect=1)
        self.assertIn("worktree must be clean", proc.stderr)
        self.assertFalse(repo.manifest_path().exists())

    def test_lock_contention_rejected(self):
        repo = self.new_repo()
        run_a = repo.add_run(run_id="run-a")
        head = repo.head()
        lock = repo.root / ".git" / "deliverables-publish.lock"
        lock.write_bytes(('{"pid": 1, "host": "test"}').encode("utf-8"))
        proc = repo.publish(run_a, commit=True, expect=1)
        self.assertIn("publish lock is held", proc.stderr)
        self.assertEqual(repo.head(), head)
        self.assertFalse(repo.manifest_path().exists())
        lock.unlink()
        repo.publish(run_a, commit=True, expect=0)

    def test_push_without_commit_rejected(self):
        repo = self.new_repo()
        run_a = repo.add_run(run_id="run-a")
        head = repo.head()
        proc = repo.publish(run_a, commit=False, push=True, expect=1)
        self.assertIn("--push requires --commit", proc.stderr)
        self.assertEqual(repo.head(), head)
        self.assertFalse(repo.manifest_path().exists())

    def test_wrong_remote_rejected(self):
        repo = self.new_repo()
        run_a = repo.add_run(run_id="run-a")
        head = repo.head()
        repo._git("remote", "set-url", "origin", "https://github.com/evil/other.git")
        proc = repo.publish(run_a, commit=True, expect=1)
        self.assertIn("outside allowed repository", proc.stderr)
        self.assertEqual(repo.head(), head)
        self.assertFalse(repo.manifest_path().exists())
        # Restore allowed URL, then override pushurl with a local path.
        repo._git("remote", "set-url", "origin", ALLOWED_REMOTE)
        repo._git("remote", "set-url", "--push", "origin", str(repo.root / "elsewhere"))
        proc = repo.publish(run_a, commit=True, expect=1)
        self.assertIn("outside allowed repository", proc.stderr)
        self.assertEqual(repo.head(), head)

    def test_detached_head_with_push_rejected(self):
        repo = self.new_repo()
        head = repo.head()
        repo._git("checkout", "--detach", head)
        run_a = repo.add_run(run_id="run-a")
        proc = repo.publish(run_a, commit=True, push=True, expect=1)
        self.assertIn("detached HEAD", proc.stderr)
        self.assertEqual(repo.head(), head)
        self.assertFalse(repo.manifest_path().exists())

    def test_injected_failure_after_removal_and_staging_rolls_back(self):
        repo = self.new_repo()
        run_a = repo.add_run(run_id="run-a")
        repo.publish(run_a, expect=0)
        head_a = repo.head()
        manifest_a = repo.manifest_path().read_bytes()
        tracked_a = repo.tracked_run_paths()
        run_b = repo.add_run(run_id="run-b")
        b_final = (repo.root / run_b / "final.mp4").read_bytes()
        hook = repo.root / ".git" / "hooks" / "pre-commit"
        hook.parent.mkdir(parents=True, exist_ok=True)
        hook.write_bytes(("#!/bin/sh\nexit 1\n").encode("utf-8"))
        try:
            os.chmod(hook, 0o755)
        except OSError:
            pass
        proc = repo.publish(run_b, commit=True, expect=1)
        self.assertIn("git commit failed", proc.stderr)
        self.assertEqual(repo.head(), head_a)
        self.assertEqual(repo.manifest_path().read_bytes(), manifest_a)
        self.assertEqual(repo.tracked_run_paths(), tracked_a)
        self.assertEqual(repo.git_text("status", "--porcelain"), "")
        self.assertEqual((repo.root / run_b / "final.mp4").read_bytes(), b_final)
        self.assertFalse((repo.root / ".git" / "deliverables-publish.lock").exists())
        hook.unlink()
        # Retry now publishes B cleanly.
        repo.publish(run_b, expect=0)
        self.assertEqual(repo.manifest()["run_id"], "run-b")
        self.assertEqual(repo.manifest()["supersedes"], "run-a")
        repo.cli("check", expect=0)

    def test_publish_without_commit_stages_and_check_passes_on_staged_tree(self):
        repo = self.new_repo()
        run_a = repo.add_run(run_id="run-a")
        head = repo.head()
        proc = repo.publish(run_a, commit=False, expect=0)
        report = json.loads(proc.stdout)
        self.assertEqual(report["status"], "staged")
        self.assertEqual(repo.head(), head)
        self.assertTrue(repo.manifest_path().exists())
        self.assertTrue(repo.git_out("diff", "--cached", "--name-only"))
        repo.cli("check", expect=0)


class ReceiptAndSafetyTests(BaseRepoTest):
    def test_missing_receipt_rejected(self):
        repo = self.new_repo()
        run_a = repo.add_run(run_id="run-a", receipt=False)
        proc = repo.publish(run_a, expect=1)
        self.assertIn("missing independent review receipt", proc.stderr)
        self.assertFalse(repo.manifest_path().exists())

    def test_draft_rejected_verdict_rejected_and_critical_defects(self):
        repo = self.new_repo()
        run_a = repo.add_run(run_id="run-a")
        proc = repo.publish(run_a, status="draft", expect=1)
        self.assertIn("--status must be 'accepted'", proc.stderr)
        for verdict in ("revise", "rejected"):
            repo.add_run(
                run_id="run-a", receipt=True, verdict=verdict
            )
            proc = repo.publish(run_a, expect=1)
            self.assertIn("verdict is not accepted", proc.stderr)
        repo.add_run(
            run_id="run-a", receipt=True, verdict="accepted", critical_defects=["major k01"]
        )
        proc = repo.publish(run_a, expect=1)
        self.assertIn("unresolved critical_defects", proc.stderr)
        self.assertFalse(repo.manifest_path().exists())

    def test_missing_or_mismatched_reviewer_rejected(self):
        repo = self.new_repo()
        repo.add_run(run_id="run-a", reviewer="")
        proc = repo.publish("runs/series-a/run-a", expect=1)
        self.assertIn("missing reviewer", proc.stderr)
        repo.add_run(run_id="run-a", reviewer="someone-else")
        proc = repo.publish("runs/series-a/run-a", expect=1)
        self.assertIn("does not match --reviewed-by", proc.stderr)
        proc = repo.publish("runs/series-a/run-a", reviewer="   ", expect=1)
        self.assertIn("--reviewed-by", proc.stderr)
        self.assertFalse(repo.manifest_path().exists())

    def test_stale_or_forged_receipt_artifacts_rejected(self):
        repo = self.new_repo()
        run_a = repo.add_run(run_id="run-a")
        receipt_path = repo.root / run_a / "benchmark" / "review_receipt.json"
        original = json.loads(receipt_path.read_text(encoding="utf-8"))
        # Forged wrong hash
        forged = json.loads(json.dumps(original))
        forged["artifacts"][0]["sha256"] = "0" * 64
        receipt_path.write_bytes((json.dumps(forged)).encode("utf-8"))
        proc = repo.publish(run_a, expect=1)
        self.assertIn("stale or forged receipt", proc.stderr)
        # Missing artifact from receipt
        partial = json.loads(json.dumps(original))
        partial["artifacts"] = partial["artifacts"][1:]
        receipt_path.write_bytes((json.dumps(partial)).encode("utf-8"))
        proc = repo.publish(run_a, expect=1)
        self.assertIn("stale or forged receipt", proc.stderr)
        # Unsorted artifacts
        unsorted = json.loads(json.dumps(original))
        unsorted["artifacts"] = list(reversed(unsorted["artifacts"]))
        receipt_path.write_bytes((json.dumps(unsorted)).encode("utf-8"))
        proc = repo.publish(run_a, expect=1)
        self.assertIn("sorted by path", proc.stderr)
        # Extra non-allowlisted artifact in receipt
        receipt_path.write_bytes((json.dumps(original)).encode("utf-8"))
        extra = json.loads(json.dumps(original))
        extra["artifacts"].append(
            {"path": f"{run_a}/extra.bin", "sha256": "a" * 64}
        )
        extra["artifacts"].sort(key=lambda a: a["path"])
        receipt_path.write_bytes((json.dumps(extra)).encode("utf-8"))
        proc = repo.publish(run_a, expect=1)
        self.assertIn("stale or forged receipt", proc.stderr)
        self.assertFalse(repo.manifest_path().exists())

    def test_wrong_series_run_scope_review_time_rejected(self):
        repo = self.new_repo()
        run_a = repo.add_run(run_id="run-a")
        receipt_path = repo.root / run_a / "benchmark" / "review_receipt.json"
        original = json.loads(receipt_path.read_text(encoding="utf-8"))
        overrides = [
            ({"series_id": "other"}, "series_id does not match"),
            ({"run_id": "other"}, "run_id does not match"),
            ({"acceptance_scope": "bogus"}, "invalid acceptance_scope"),
            ({"reviewed_at": "2026-12-15T12:00:00"}, "UTC ISO timestamp"),
            ({"schema": "ffpmeg.review-receipt/v0"}, "schema must be"),
        ]
        for override, message in overrides:
            modified = dict(original)
            modified.update(override)
            receipt_path.write_bytes((json.dumps(modified)).encode("utf-8"))
            proc = repo.publish(run_a, expect=1)
            self.assertIn(message, proc.stderr)
        receipt_path.write_bytes((json.dumps(original)).encode("utf-8"))
        proc = repo.publish(run_a, scope="full_master", expect=1)
        self.assertIn("acceptance_scope does not match request", proc.stderr)
        # Matching explicit scope succeeds and is recorded.
        proc = repo.publish(run_a, scope="benchmark", expect=0)
        self.assertEqual(repo.manifest()["acceptance_scope"], "benchmark")

    def test_full_master_scope_derived_from_receipt(self):
        repo = self.new_repo()
        run_a = repo.add_run(run_id="run-a", scope="full_master")
        repo.publish(run_a, expect=0)
        self.assertEqual(repo.manifest()["acceptance_scope"], "full_master")

    def test_exclude_wins_and_default_deny(self):
        policy = make_policy(
            include=[
                "artifacts/*.txt",
                "benchmark/review_receipt.json",
                "renders/*.mp4",
            ],
            exclude=["artifacts/private*", "renders/skip_*.mp4"],
        )
        repo = self.new_repo(policy=policy)
        files = {
            "artifacts/ok.txt": b"public ok\n",
            "artifacts/private.txt": b"must not promote\n",
            "renders/k01.mp4": b"keep\n",
            "renders/skip_extra.mp4": b"excluded wins\n",
            "unlisted.bin": b"default deny\n",
        }
        run_rel = repo.add_run(
            run_id="run-a",
            files=files,
            receipt_rels=["artifacts/ok.txt", "renders/k01.mp4"],
        )
        repo.publish(run_rel, expect=0)
        manifest = repo.manifest()
        self.assertEqual(
            [a["path"] for a in manifest["artifacts"]],
            [
                f"{run_rel}/artifacts/ok.txt",
                f"{run_rel}/renders/k01.mp4",
            ],
        )
        tracked = set(repo.tracked_run_paths())
        self.assertNotIn(f"{run_rel}/artifacts/private.txt", tracked)
        self.assertNotIn(f"{run_rel}/renders/skip_extra.mp4", tracked)
        self.assertNotIn(f"{run_rel}/unlisted.bin", tracked)
        repo.cli("check", expect=0)

    def test_secret_scan_rejects_and_redacts(self):
        repo = self.new_repo()
        secret = "AKIA" + "1234567890ABCDEF"
        files = {
            "final.mp4": b"FINAL-run-a",
            "render_logs/k01.log": f"aws key {secret}\n".encode(),
        }
        run_a = repo.add_run(run_id="run-a", files=files)
        proc = repo.publish(run_a, expect=1)
        self.assertIn("secret scan", proc.stderr)
        self.assertIn("REDACTED", proc.stderr)
        self.assertNotIn(secret, proc.stderr)
        self.assertFalse(repo.manifest_path().exists())

    def test_private_key_and_github_token_scan(self):
        repo = self.new_repo()
        files = {
            "final.mp4": b"FINAL-run-a",
            "episode.json": b'{"note": "-----BEGIN RSA PRIVATE KEY-----"}\n',
        }
        run_a = repo.add_run(run_id="run-a", files=files)
        proc = repo.publish(run_a, expect=1)
        self.assertIn("private_key", proc.stderr)
        files = {
            "final.mp4": b"FINAL-run-b",
            "render_logs/k01.log": b"ghp_" + b"a" * 30 + b"\n",
        }
        run_b = repo.add_run(run_id="run-b", files=files)
        proc = repo.publish(run_b, expect=1)
        self.assertIn("github_token", proc.stderr)

    def test_path_traversal_absolute_and_non_direct_run_rejected(self):
        repo = self.new_repo()
        repo.add_run(run_id="run-a")
        for bad in ("../outside", "/tmp/abs", "deliverables/policy.json", "runs/series-a"):
            proc = repo.publish(bad, expect=1)
            self.assertTrue(proc.stderr.strip())
        # Receipt artifact traversal path rejected.
        receipt_path = repo.root / "runs" / "series-a" / "run-a" / "benchmark" / "review_receipt.json"
        original = json.loads(receipt_path.read_text(encoding="utf-8"))
        bad = json.loads(json.dumps(original))
        bad["artifacts"][0]["path"] = "../evil"
        receipt_path.write_bytes((json.dumps(bad)).encode("utf-8"))
        proc = repo.publish("runs/series-a/run-a", expect=1)
        self.assertIn("traversal", proc.stderr)
        # Policy path traversal rejected.
        repo.write_policy(make_policy(run_root="../outside"))
        proc = repo.cli("check", expect=1)
        self.assertIn("traversal", proc.stderr)

    def test_malformed_and_overlapping_policy_rejected(self):
        repo = self.new_repo()
        repo.write_policy("{ not json")
        proc = repo.cli("check", expect=1)
        self.assertIn("malformed JSON", proc.stderr)
        repo.write_policy(make_policy(include=["../*"]))
        proc = repo.cli("check", expect=1)
        self.assertIn("traversal", proc.stderr)
        overlap = make_policy(
            series_id="series-a",
            run_root="runs/a",
            extra_series={
                "series-b": {
                    "run_root": "runs/a/b",
                    "include": list(DEFAULT_INCLUDE),
                    "exclude": list(DEFAULT_EXCLUDE),
                }
            },
        )
        repo.write_policy(overlap)
        proc = repo.cli("check", expect=1)
        self.assertIn("overlapping series run_root", proc.stderr)
        bad_schema = make_policy()
        bad_schema["schema"] = "wrong/v1"
        repo.write_policy(bad_schema)
        proc = repo.cli("check", expect=1)
        self.assertIn("schema must be", proc.stderr)


class CheckValidationTests(BaseRepoTest):
    def _published_repo(self):
        repo = self.new_repo()
        run_a = repo.add_run(run_id="run-a")
        repo.publish(run_a, expect=0)
        return repo, run_a

    def test_check_rejects_stale_and_unconfigured_series_paths(self):
        repo, run_a = self._published_repo()
        stale = repo.root / run_a / "stale.txt"
        stale.parent.mkdir(parents=True, exist_ok=True)
        stale.write_bytes(("stale").encode("utf-8"))
        repo._git("add", "-f", f"{run_a}/stale.txt")
        proc = repo.cli("check", expect=1)
        self.assertIn("stale or unallowlisted tracked run path", proc.stderr)
        self.assertIn(f"{run_a}/stale.txt", proc.stderr)
        repo._git("reset", "-q", "HEAD", "--", f"{run_a}/stale.txt")
        stale.unlink()
        repo.cli("check", expect=0)

        unconf = repo.root / "runs" / "series-b" / "run-x" / "final.mp4"
        unconf.parent.mkdir(parents=True, exist_ok=True)
        unconf.write_bytes(b"rogue")
        repo._git("add", "-f", "runs/series-b/run-x/final.mp4")
        proc = repo.cli("check", expect=1)
        self.assertIn("runs/series-b/run-x/final.mp4", proc.stderr)
        self.assertIn("unallowlisted", proc.stderr)

    def test_check_rejects_missing_artifact_and_receipt(self):
        repo, run_a = self._published_repo()
        final = repo.root / run_a / "final.mp4"
        final.unlink()
        proc = repo.cli("check", expect=1)
        self.assertIn("missing artifact on disk", proc.stderr)
        final.write_bytes(b"FINAL-run-a")
        repo.cli("check", expect=0)
        (repo.root / run_a / "benchmark" / "review_receipt.json").unlink()
        proc = repo.cli("check", expect=1)
        self.assertIn("missing review receipt on disk", proc.stderr)

    def test_check_rejects_disk_and_index_hash_mismatches(self):
        repo, run_a = self._published_repo()
        final = repo.root / run_a / "final.mp4"
        original = final.read_bytes()
        final.write_bytes(b"TAMPERED")
        proc = repo.cli("check", expect=1)
        self.assertIn("artifact disk size/hash mismatch", proc.stderr)
        final.write_bytes(original)
        repo.cli("check", expect=0)
        # Modify only the index blob; disk still matches manifest.
        alt_sha = repo.git_text(
            "hash-object", "-w", "--stdin", input_data=b"different-blob"
        )
        repo._git(
            "update-index", "--cacheinfo", "100644", alt_sha, f"{run_a}/final.mp4"
        )
        proc = repo.cli("check", expect=1)
        self.assertIn("artifact index hash/size mismatch", proc.stderr)

    def test_check_rejects_malformed_duplicate_unsorted_manifest_entries(self):
        repo, run_a = self._published_repo()
        manifest_path = repo.manifest_path()
        original = manifest_path.read_bytes()
        base = json.loads(original)

        def expect_fail(text, message):
            modified = json.loads(json.dumps(base))
            text(modify=modified)
            manifest_path.write_bytes((json.dumps(modified, indent=2, sort_keys=True) + "\n").encode("utf-8"))
            proc = repo.cli("check", expect=1)
            self.assertIn(message, proc.stderr)

        expect_fail(lambda modify: modify["artifacts"].append(dict(modify["artifacts"][0])), "duplicate artifact entries")
        expect_fail(lambda modify: modify["artifacts"].reverse(), "sorted by path")
        expect_fail(lambda modify: modify.__setitem__("status", "draft"), "status must be 'accepted'")
        expect_fail(lambda modify: modify.__setitem__("schema", "bad/v1"), "schema must be")
        expect_fail(
            lambda modify: modify["artifacts"][0].__setitem__("path", f"{run_a}/../escape.mp4"),
            "traversal",
        )
        expect_fail(
            lambda modify: modify["artifacts"][0].__setitem__("path", "/abs/outside.mp4"),
            "repo-relative",
        )
        expect_fail(
            lambda modify: modify["artifacts"][0].__setitem__("path", "runs/series-a/other/f.mp4"),
            "outside run_path",
        )
        def add_case_collision(modify):
            first = dict(modify["artifacts"][0])
            directory, name = first["path"].rsplit("/", 1)
            first["path"] = directory + "/" + name.upper()
            modify["artifacts"].append(first)
            modify["artifacts"].sort(key=lambda a: a["path"])

        expect_fail(add_case_collision, "case-insensitive collision")
        manifest_path.write_bytes(b"{ broken json")
        proc = repo.cli("check", expect=1)
        self.assertIn("malformed JSON", proc.stderr)
        manifest_path.write_bytes(original)
        repo.cli("check", expect=0)

    def test_check_rejects_receipt_verdict_and_hash_inconsistency(self):
        repo, run_a = self._published_repo()
        receipt_path = repo.root / run_a / "benchmark" / "review_receipt.json"
        original = receipt_path.read_bytes()
        data = json.loads(original)
        data["verdict"] = "revise"
        receipt_path.write_bytes((json.dumps(data)).encode("utf-8"))
        proc = repo.cli("check", expect=1)
        self.assertIn("review receipt invalid", proc.stderr)
        self.assertIn("verdict is not accepted", proc.stderr)
        receipt_path.write_bytes(original)
        repo.cli("check", expect=0)

    def test_check_rejects_symlink_index_mode(self):
        repo, run_a = self._published_repo()
        link_path = f"{run_a}/link.txt"
        blob = repo.git_text("hash-object", "-w", "--stdin", input_data=b"target")
        repo._git("update-index", "--add", "--cacheinfo", "120000", blob, link_path)
        proc = repo.cli("check", expect=1)
        self.assertIn("symlink", proc.stderr)

    def test_symlink_in_run_rejected_or_skipped_on_windows(self):
        repo = self.new_repo()
        run_a = repo.add_run(run_id="run-a")
        target = repo.root / "target.txt"
        target.write_bytes(("target").encode("utf-8"))
        link = repo.root / run_a / "link.txt"
        try:
            os.symlink(target, link)
        except (OSError, NotImplementedError) as exc:
            self.skipTest(f"cannot create symlink on this Windows environment: {exc}")
        proc = repo.publish(run_a, expect=1)
        self.assertIn("symlink/junction/reparse", proc.stderr)
        self.assertFalse(repo.manifest_path().exists())

    def test_check_runs_on_clean_checkout_and_staged_tree(self):
        repo, run_a = self._published_repo()
        repo.cli("check", expect=0)
        # Edit manifest on disk: check must not auto-fix and must fail.
        manifest_path = repo.manifest_path()
        original = manifest_path.read_bytes()
        manifest_path.write_bytes(original + b" ")
        proc = repo.cli("check", expect=1)
        self.assertTrue(proc.returncode != 0)
        self.assertEqual(manifest_path.read_bytes(), original + b" ")


class CapsTests(BaseRepoTest):
    def test_per_file_cap(self):
        policy = make_policy(
            caps={
                "per_file_bytes": 10,
                "per_series_bytes": 100000,
                "total_index_bytes": 1000000,
            }
        )
        repo = self.new_repo(policy=policy)
        run_a = repo.add_run(
            run_id="run-a",
            files={"final.mp4": b"0123456789ABCDEF"},
        )
        proc = repo.publish(run_a, expect=1)
        self.assertIn("per-file cap exceeded", proc.stderr)
        self.assertFalse(repo.manifest_path().exists())

    def test_per_series_cap(self):
        policy = make_policy(
            caps={
                "per_file_bytes": 1000,
                "per_series_bytes": 50,
                "total_index_bytes": 1000000,
            }
        )
        repo = self.new_repo(policy=policy)
        run_a = repo.add_run(
            run_id="run-a",
            files={
                "final.mp4": b"a" * 30,
                "episode.json": b"b" * 30,
            },
        )
        proc = repo.publish(run_a, expect=1)
        self.assertIn("per-series cap exceeded", proc.stderr)
        self.assertFalse(repo.manifest_path().exists())

    def test_total_tracked_index_cap(self):
        huge_caps = {
            "per_file_bytes": 1_000_000,
            "per_series_bytes": 1_000_000,
            "total_index_bytes": 10_000_000,
        }
        repo = self.new_repo(policy=make_policy(caps=huge_caps))
        current = repo.index_total_bytes()
        cap = current + 1000
        tighter = dict(huge_caps)
        tighter["total_index_bytes"] = cap
        repo.write_policy(make_policy(caps=tighter))
        repo.commit_all("chore: tighten total cap")
        run_a = repo.add_run(run_id="run-a", files={"final.mp4": b"x" * 5000})
        proc = repo.publish(run_a, expect=1)
        self.assertIn("total tracked index cap exceeded", proc.stderr)
        self.assertFalse(repo.manifest_path().exists())

    def test_total_index_cap_enforced_by_check(self):
        repo = self.new_repo()
        run_a = repo.add_run(run_id="run-a")
        repo.publish(run_a, expect=0)
        repo.cli("check", expect=0)
        tight = {
            "per_file_bytes": 1_000_000,
            "per_series_bytes": 1_000_000,
            "total_index_bytes": 1,
        }
        repo.write_policy(make_policy(caps=tight))
        proc = repo.cli("check", expect=1)
        self.assertIn("total tracked index cap exceeded", proc.stderr)


class PathAndInventoryTests(BaseRepoTest):
    def test_windows_spaces_in_repo_run_root_and_artifact_names(self):
        policy = make_policy(
            include=[
                "final.mp4",
                "renders/*.mp4",
                "benchmark/review_receipt.json",
                "episode.json",
            ],
            exclude=["scenes/**"],
        )
        policy["series"]["series-a"]["run_root"] = "runs dir/series-a"
        repo = self.new_repo(policy=policy, prefix="ffpmeg pub test ")
        run_rel = repo.add_run(
            run_id="run-a",
            run_root="runs dir/series-a",
            files={
                "final.mp4": b"FINAL",
                "renders/shot 1.mp4": b"SHOT WITH SPACE",
                "episode.json": b'{"ok": true}\n',
            },
        )
        repo.publish(run_rel, expect=0)
        repo.cli("check", expect=0)
        manifest = repo.manifest()
        self.assertIn(f"{run_rel}/renders/shot 1.mp4", [a["path"] for a in manifest["artifacts"]])
        show = repo.cli("show", "--series", "series-a", expect=0)
        self.assertEqual(json.loads(show.stdout)["run_id"], "run-a")

    def test_inventory_reports_tracked_head_runs_and_blocks_migration(self):
        repo = self.new_repo()
        run_a = repo.add_run(run_id="legacy-run", receipt=False)
        final = repo.root / run_a / "final.mp4"
        repo._git("add", "-f", f"{run_a}/final.mp4", f"{run_a}/episode.json")
        repo._git("commit", "-m", "chore: legacy tracked run")
        proc = repo.cli("inventory", expect=0)
        report = json.loads(proc.stdout)
        self.assertEqual(report["schema"], "ffpmeg.deliverable-inventory/v1")
        entries = [r for r in report["runs"] if r["run_id"] == "legacy-run"]
        self.assertEqual(len(entries), 1)
        entry = entries[0]
        self.assertEqual(entry["series_id"], "series-a")
        self.assertTrue(entry["configured"])
        self.assertGreaterEqual(entry["tracked_file_count"], 1)
        self.assertEqual(entry["receipt_state"], "missing")
        self.assertIsNone(entry["manifest"])
        self.assertFalse(entry["publishable"])
        self.assertTrue(any("review receipt" in b for b in entry["blockers"]))
        self.assertEqual(report["blocked_count"], 1)
        # check rejects absent manifest/unmanaged tracked files
        repo.cli("check", expect=1)
        # dry-run publish is blocked, no manifest created
        proc = repo.publish(run_a, dry_run=True, expect=1)
        self.assertIn("missing independent review receipt", proc.stderr)
        self.assertFalse(repo.manifest_path().exists())
        self.assertEqual(repo.git_text("status", "--porcelain"), "")

    def test_inventory_reports_unconfigured_series(self):
        repo = self.new_repo()
        rogue = repo.root / "runs" / "series-z" / "run-z" / "final.mp4"
        rogue.parent.mkdir(parents=True, exist_ok=True)
        rogue.write_bytes(b"rogue")
        repo._git("add", "-f", "runs/series-z/run-z/final.mp4")
        repo._git("commit", "-m", "chore: rogue tracked run")
        proc = repo.cli("inventory", expect=0)
        report = json.loads(proc.stdout)
        entries = [r for r in report["runs"] if r["series_id"] == "series-z"]
        self.assertEqual(len(entries), 1)
        self.assertFalse(entries[0]["configured"])
        self.assertFalse(entries[0]["publishable"])
        self.assertTrue(any("not configured" in b for b in entries[0]["blockers"]))

    def test_show_and_check_do_not_create_files(self):
        repo = self.new_repo()
        head = repo.head()
        status = repo.git_text("status", "--porcelain")
        repo.cli("show", "--series", "series-a", expect=1)
        repo.cli("check", expect=1)
        self.assertEqual(repo.head(), head)
        self.assertEqual(repo.git_text("status", "--porcelain"), status)
        self.assertFalse(repo.manifest_path().exists())


class PortableReceiptTests(BaseRepoTest):
    """CU02: exact-byte portability; CRLF reconstruction is diagnostic only."""

    def test_crlf_signed_then_lf_tracked_is_rejected(self):
        repo = self.new_repo()
        run_a = repo.add_run(
            run_id="run-a",
            files={
                "episode.json": b'{"series": "series-a"}\r\n',
                "final.mp4": b"FINAL-chain",
                "benchmark/independent_review_round1.md": b"# Review\r\nPASS\r\n",
            },
        )
        receipt = repo.root / run_a / "benchmark" / "review_receipt.json"
        receipt_before = receipt.read_bytes()
        episode = repo.root / run_a / "episode.json"
        episode.write_bytes(episode.read_bytes().replace(b"\r\n", b"\n"))
        proc = repo.publish(run_a, expect=1)
        self.assertIn("stale or forged receipt", proc.stderr)
        self.assertFalse(repo.manifest_path().exists())
        self.assertEqual(receipt.read_bytes(), receipt_before)

    def test_lf_signed_then_crlf_disk_is_rejected(self):
        repo = self.new_repo()
        run_a = repo.add_run(
            run_id="run-a",
            files={
                "episode.json": b'{"series": "series-a"}\n',
                "final.mp4": b"FINAL-chain",
                "benchmark/independent_review_round1.md": b"# Review\nPASS\n",
            },
        )
        episode = repo.root / run_a / "episode.json"
        episode.write_bytes(episode.read_bytes().replace(b"\n", b"\r\n"))
        proc = repo.publish(run_a, expect=1)
        self.assertIn("stale or forged receipt", proc.stderr)
        self.assertFalse(repo.manifest_path().exists())

    def test_one_byte_video_change_is_rejected(self):
        repo = self.new_repo()
        run_a = repo.add_run(run_id="run-a")
        repo.publish(run_a, expect=0)
        final = repo.root / run_a / "final.mp4"
        original = final.read_bytes()
        changed = bytearray(original)
        changed[0] ^= 0x01
        final.write_bytes(bytes(changed))
        proc = repo.cli("check", expect=1)
        self.assertIn("artifact disk size/hash mismatch", proc.stderr)
        final.write_bytes(original)
        repo.cli("check", expect=0)

    def test_extra_run_and_fake_reviewer_rejected(self):
        repo = self.new_repo()
        run_a = repo.add_run(run_id="run-a", reviewer="fake-reviewer")
        proc = repo.publish(run_a, expect=1)
        self.assertIn("does not match --reviewed-by", proc.stderr)
        repo.add_run(run_id="run-b")
        repo.publish("runs/series-a/run-b", expect=0)
        rogue = repo.root / "runs" / "series-a" / "rogue" / "final.mp4"
        rogue.parent.mkdir(parents=True, exist_ok=True)
        rogue.write_bytes(b"rogue")
        repo._git("add", "-f", "runs/series-a/rogue/final.mp4")
        proc = repo.cli("check", expect=1)
        self.assertIn("stale or unallowlisted tracked run path", proc.stderr)

    def test_benchmark_receipt_cannot_be_published_as_full_master(self):
        repo = self.new_repo()
        run_a = repo.add_run(run_id="run-a", scope="benchmark")
        proc = repo.publish(run_a, scope="full_master", expect=1)
        self.assertIn("acceptance_scope does not match request", proc.stderr)
        self.assertFalse(repo.manifest_path().exists())

    def test_valid_clean_round_trip_has_exact_raw_bytes(self):
        repo = self.new_repo()
        run_a = repo.add_run(
            run_id="run-a",
            files={
                "episode.json": b'{"series": "series-a"}\n',
                "final.mp4": b"FINAL-\x00-exact\r\n-bytes",
                "benchmark/independent_review_round1.md": b"# Review\nPASS\n",
            },
        )
        repo.publish(run_a, expect=0)
        manifest = repo.manifest()
        for art in manifest["artifacts"]:
            path = art["path"]
            self.assertEqual(sha_file(repo.root / path), art["sha256"])
            index_bytes = repo.git_out("show", f":{path}")
            self.assertEqual(sha_bytes(index_bytes), art["sha256"])
        wt_parent = Path(tempfile.mkdtemp(prefix="ffpmeg-cu02-wt-"))
        self.addCleanup(lambda: shutil.rmtree(wt_parent, ignore_errors=True))
        wt = wt_parent / "wt"
        repo._git("worktree", "add", "--detach", str(wt), repo.head())
        try:
            for art in manifest["artifacts"]:
                self.assertEqual(sha_file(wt / art["path"]), art["sha256"])
            env = os.environ.copy()
            env["GIT_TERMINAL_PROMPT"] = "0"
            check = subprocess.run(
                [sys.executable, "-I", "-B", str(SCRIPT), "check"],
                cwd=wt, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=env,
            )
            self.assertEqual(check.returncode, 0, check.stderr)
        finally:
            repo._git("worktree", "remove", "--force", str(wt), check=False)


if __name__ == "__main__":
    unittest.main()
