import json
import sys
import tempfile
import unittest
from pathlib import Path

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
            path.write_text(json.dumps({"tasks": [task("A")]}), encoding="utf-8")
            agent_tasks.set_status(path, "A", "running")
            self.assertEqual(json.loads(path.read_text())["tasks"][0]["status"], "running")
            with self.assertRaises(SystemExit):
                agent_tasks.set_status(path, "A", "nonsense")

    def test_note_is_capped(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "tasks.json"
            path.write_text(json.dumps({"tasks": [task("A")]}), encoding="utf-8")
            agent_tasks.set_status(path, "A", "running", note="x" * 900)
            note = json.loads(path.read_text())["tasks"][0]["notes"][0]
            self.assertEqual(len(note), 500)

    def test_stale_lock_is_recovered(self):
        import os
        import time

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "tasks.json"
            path.write_text(json.dumps({"tasks": [task("A")]}), encoding="utf-8")
            lock = Path(str(path) + ".lock")
            lock.write_text("0 0\n", encoding="utf-8")
            old = time.time() - 120
            os.utime(lock, (old, old))
            agent_tasks.set_status(path, "A", "running")
            self.assertEqual(json.loads(path.read_text())["tasks"][0]["status"], "running")
            self.assertFalse(lock.exists())


if __name__ == "__main__":
    unittest.main()
