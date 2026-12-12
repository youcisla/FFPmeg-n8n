import hashlib
import json
import os
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
import agent_tasks  # noqa: E402


def task(tid, deps=None, status="pending"):
    return {
        "id": tid,
        "deps": deps or [],
        "status": status,
        "allowed_paths": ["docs/"],
        "acceptance": ["done"],
        "tests": [],
    }


class ValidateTests(unittest.TestCase):
    def check(self, tasks):
        return agent_tasks.validate({"tasks": tasks})

    def test_valid(self):
        self.assertEqual(self.check([task("A"), task("B", ["A"])]), [])

    def test_missing_dep(self):
        self.assertIn("missing dep A", " ".join(self.check([task("B", ["A"])])))

    def test_cycle(self):
        errors = self.check([task("A", ["B"]), task("B", ["A"])])
        self.assertIn("cycle", " ".join(errors))

    def test_duplicate_id(self):
        self.assertIn("duplicate", " ".join(self.check([task("A"), task("A")])))

    def test_invalid_status(self):
        self.assertIn("invalid status", " ".join(self.check([task("A", status="done")])))


class ReadyTests(unittest.TestCase):
    def test_ready_follows_deps(self):
        data = {"tasks": [task("A", status="verified"), task("B", ["A"])]}
        self.assertEqual(agent_tasks.ready(data), ["B"])


class SetStatusTests(unittest.TestCase):
    def test_set_status_is_atomic_and_typed(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "tasks.json"
            path.write_text(json.dumps({"tasks": [task("A", status="ready")]}), encoding="utf-8")
            agent_tasks.set_status(path, "A", "running")
            self.assertEqual(json.loads(path.read_text())["tasks"][0]["status"], "running")
            with self.assertRaises(SystemExit):
                agent_tasks.set_status(path, "A", "nonsense")

    def test_note_is_capped(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "tasks.json"
            path.write_text(json.dumps({"tasks": [task("A", status="ready")]}), encoding="utf-8")
            agent_tasks.set_status(path, "A", "running", note="x" * 900)
            note = json.loads(path.read_text())["tasks"][0]["notes"][0]
            self.assertEqual(len(note), 500)

    def test_stale_lock_is_recovered(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "tasks.json"
            path.write_text(json.dumps({"tasks": [task("A", status="ready")]}), encoding="utf-8")
            lock = Path(str(path) + ".lock")
            lock.write_text("0 0\n", encoding="utf-8")
            old = time.time() - 120
            os.utime(lock, (old, old))
            agent_tasks.set_status(path, "A", "running")
            self.assertEqual(json.loads(path.read_text())["tasks"][0]["status"], "running")
            self.assertTrue(lock.exists())


class FixtureCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.path = Path(self._tmp.name) / "tasks.json"

    def store(self, tasks):
        self.path.write_text(json.dumps({"tasks": tasks}), encoding="utf-8")

    def get(self, task_id):
        data = json.loads(self.path.read_text(encoding="utf-8"))
        return next(t for t in data["tasks"] if t["id"] == task_id)


class TransitionTests(FixtureCase):
    def test_illegal_transition_rejected(self):
        self.store([task("A")])
        with self.assertRaises(SystemExit):
            agent_tasks.set_status(self.path, "A", "review")
        self.assertEqual(self.get("A")["status"], "pending")

    def test_set_running_requires_verified_dep(self):
        self.store([task("A"), task("B", ["A"], status="ready")])
        with self.assertRaises(SystemExit):
            agent_tasks.set_status(self.path, "B", "running")
        self.assertEqual(self.get("B")["status"], "ready")
        data = json.loads(self.path.read_text(encoding="utf-8"))
        data["tasks"][0]["status"] = "verified"
        self.path.write_text(json.dumps(data), encoding="utf-8")
        agent_tasks.set_status(self.path, "B", "running")
        self.assertEqual(self.get("B")["status"], "running")

    def test_same_status_rejected(self):
        self.store([task("A", status="ready")])
        with self.assertRaises(SystemExit):
            agent_tasks.set_status(self.path, "A", "ready")

    def test_legal_chain(self):
        self.store([task("A", status="ready")])
        agent_tasks.set_status(self.path, "A", "running")
        agent_tasks.set_status(self.path, "A", "review")
        agent_tasks.set_status(self.path, "A", "failed")
        agent_tasks.set_status(self.path, "A", "ready")
        self.assertEqual(self.get("A")["status"], "ready")

    def test_verified_has_no_outgoing_transition(self):
        self.store([task("A", status="verified")])
        with self.assertRaises(SystemExit):
            agent_tasks.set_status(self.path, "A", "ready")


class ClaimTests(FixtureCase):
    def test_claim_requires_verified_dep(self):
        self.store([task("A"), task("B", ["A"], status="ready")])
        with self.assertRaises(SystemExit):
            agent_tasks.claim(self.path, "B", "alice")
        self.assertEqual(self.get("B")["status"], "ready")

    def test_claim_after_dep_verified(self):
        self.store([task("A", status="verified"), task("B", ["A"], status="ready")])
        agent_tasks.claim(self.path, "B", "alice", 60)
        claimed = self.get("B")
        self.assertEqual(claimed["status"], "running")
        self.assertEqual(claimed["owner"], "alice")
        self.assertGreater(claimed["lease_until"], time.time())

    def test_live_lease_not_stolen(self):
        self.store([task("A", status="ready")])
        agent_tasks.claim(self.path, "A", "alice", 60)
        with self.assertRaises(SystemExit):
            agent_tasks.claim(self.path, "A", "bob", 60)
        claimed = self.get("A")
        self.assertEqual(claimed["owner"], "alice")
        self.assertEqual(claimed["status"], "running")

    def test_expired_lease_reclaimed(self):
        self.store([task("A", status="ready")])
        agent_tasks.claim(self.path, "A", "alice", 60)
        data = json.loads(self.path.read_text(encoding="utf-8"))
        data["tasks"][0]["lease_until"] = int(time.time()) - 10
        self.path.write_text(json.dumps(data), encoding="utf-8")
        agent_tasks.claim(self.path, "A", "bob", 60)
        self.assertEqual(self.get("A")["owner"], "bob")

    def test_heartbeat_wrong_owner_rejected(self):
        self.store([task("A", status="ready")])
        agent_tasks.claim(self.path, "A", "alice", 60)
        before = self.get("A")["lease_until"]
        with self.assertRaises(SystemExit):
            agent_tasks.heartbeat(self.path, "A", "bob")
        self.assertEqual(self.get("A")["lease_until"], before)

    def test_heartbeat_extends_lease(self):
        self.store([task("A", status="ready")])
        agent_tasks.claim(self.path, "A", "alice", 60)
        before = self.get("A")["lease_until"]
        agent_tasks.heartbeat(self.path, "A", "alice", 120)
        self.assertGreaterEqual(self.get("A")["lease_until"], before)

    def test_release_returns_to_ready(self):
        self.store([task("A", status="ready")])
        agent_tasks.claim(self.path, "A", "alice", 60)
        agent_tasks.release(self.path, "A", "alice")
        released = self.get("A")
        self.assertEqual(released["status"], "ready")
        self.assertNotIn("lease_until", released)

    def test_release_failed(self):
        self.store([task("A", status="ready")])
        agent_tasks.claim(self.path, "A", "alice", 60)
        agent_tasks.release(self.path, "A", "alice", failed=True)
        self.assertEqual(self.get("A")["status"], "failed")

    def test_concurrent_claims_exactly_one_wins(self):
        self.store([task("A", status="ready")])
        results = []
        guard = threading.Lock()

        def attempt(owner):
            try:
                agent_tasks.claim(self.path, "A", owner, 60)
                won = True
            except SystemExit:
                won = False
            with guard:
                results.append(won)

        threads = [threading.Thread(target=attempt, args=(name,)) for name in ("alice", "bob")]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        self.assertEqual(results.count(True), 1)
        self.assertEqual(results.count(False), 1)

    def test_concurrent_claims_repeated(self):
        for _ in range(20):
            self.store([task("A", status="ready")])
            results = []
            guard = threading.Lock()
            start = threading.Barrier(2)

            def attempt(owner):
                start.wait()
                try:
                    agent_tasks.claim(self.path, "A", owner, 60)
                    won = True
                except SystemExit:
                    won = False
                with guard:
                    results.append(won)

            threads = [
                threading.Thread(target=attempt, args=(name,))
                for name in ("alice", "bob")
            ]
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join()
            self.assertEqual(results.count(True), 1)
            self.assertEqual(results.count(False), 1)
            self.assertEqual(self.get("A")["status"], "running")


class EvidenceTests(FixtureCase):
    def test_verified_requires_evidence(self):
        self.store([task("A", status="review")])
        with self.assertRaises(SystemExit):
            agent_tasks.set_status(self.path, "A", "verified")
        self.assertEqual(self.get("A")["status"], "review")

    def test_missing_evidence_file_rejected(self):
        self.store([task("A", status="review")])
        missing = str(Path(self._tmp.name) / "nope.md")
        with self.assertRaises(SystemExit):
            agent_tasks.set_status(self.path, "A", "verified", evidence=[missing])
        self.assertEqual(self.get("A")["status"], "review")

    def test_evidence_hash_stored(self):
        proof = Path(self._tmp.name) / "proof.md"
        proof.write_text("hello", encoding="utf-8")
        self.store([task("A", status="review")])
        agent_tasks.set_status(self.path, "A", "verified", evidence=[str(proof)])
        stored = self.get("A")["evidence_sha256"][str(proof)]
        self.assertEqual(stored, hashlib.sha256(b"hello").hexdigest())

    def test_evidence_hash_mismatch_rejected(self):
        proof = Path(self._tmp.name) / "proof.md"
        proof.write_text("hello", encoding="utf-8")
        record = task("A", status="review")
        record["evidence_sha256"] = {str(proof): "0" * 64}
        self.store([record])
        with self.assertRaises(SystemExit):
            agent_tasks.set_status(self.path, "A", "verified", evidence=[str(proof)])
        self.assertEqual(self.get("A")["status"], "review")


class AtomicWriteTests(unittest.TestCase):
    def test_failed_write_leaves_original_intact(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "tasks.json"
            path.write_text(json.dumps({"tasks": [task("A", status="ready")]}), encoding="utf-8")
            original = path.read_text(encoding="utf-8")
            with mock.patch.object(agent_tasks.os, "fsync", side_effect=OSError("boom")):
                with self.assertRaises(OSError):
                    agent_tasks.set_status(path, "A", "running")
            self.assertEqual(path.read_text(encoding="utf-8"), original)
            json.loads(path.read_text(encoding="utf-8"))
            self.assertFalse(Path(str(path) + ".tmp").exists())
            self.assertTrue(Path(str(path) + ".lock").exists())
            handle = agent_tasks._lock(path, timeout=0.5)
            agent_tasks._unlock(handle)
            os.close(handle)


class LockTests(unittest.TestCase):
    def make_path(self, tmp):
        path = Path(tmp) / "tasks.json"
        path.write_text(json.dumps({"tasks": []}), encoding="utf-8")
        return path

    def test_held_lock_is_not_stolen(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self.make_path(tmp)
            handle = agent_tasks._lock(path, timeout=0.5)
            try:
                with self.assertRaises(SystemExit):
                    agent_tasks._lock(path, timeout=0.3)
            finally:
                agent_tasks._unlock(handle)
                os.close(handle)
            self.assertTrue(Path(str(path) + ".lock").exists())

    def test_leftover_file_with_live_pid_does_not_block(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self.make_path(tmp)
            lock = Path(str(path) + ".lock")
            lock.write_text(f"{os.getpid()} {int(time.time()) - 120}\n", encoding="utf-8")
            handle = agent_tasks._lock(path, timeout=0.5)
            agent_tasks._unlock(handle)
            os.close(handle)
            self.assertTrue(lock.exists())


if __name__ == "__main__":
    unittest.main()
