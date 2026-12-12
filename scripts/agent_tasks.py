#!/usr/bin/env python3
"""Validate and advance docs/agent-system/tasks.json. Offline, stdlib only."""
import argparse
import errno
import hashlib
import json
import os
import sys
import time
from pathlib import Path

if os.name == "nt":
    import msvcrt
else:
    import fcntl

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / "docs" / "agent-system" / "tasks.json"
STATES = {"pending", "ready", "running", "review", "verified", "blocked", "failed"}
REQUIRED = ("allowed_paths", "acceptance", "tests")
TRANSITIONS = {
    "pending": {"ready", "blocked"},
    "ready": {"running", "blocked"},
    "running": {"review", "failed", "blocked", "ready"},
    "review": {"verified", "failed"},
    "failed": {"ready", "blocked"},
    "blocked": {"ready"},
    "verified": set(),
}
DEFAULT_LEASE = 300
LOCK_MAX_AGE = 60.0
LOCK_RETRY = 0.05


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def validate(data):
    errors = []
    tasks = data.get("tasks", [])
    ids = [t.get("id") for t in tasks]
    if len(ids) != len(set(ids)):
        errors.append("duplicate task id")
    by_id = {}
    for task in tasks:
        tid = task.get("id")
        if not tid:
            errors.append("task missing id")
            continue
        if task.get("status") not in STATES:
            errors.append(f"{tid}: invalid status {task.get('status')!r}")
        for field in REQUIRED:
            if field not in task:
                errors.append(f"{tid}: missing {field}")
            elif field != "tests" and not task[field]:
                errors.append(f"{tid}: empty {field}")
        by_id[tid] = task
    for task in tasks:
        for dep in task.get("deps", []):
            if dep not in by_id:
                errors.append(f"{task.get('id')}: missing dep {dep}")
    colour = {}

    def visit(node, stack):
        colour[node] = 1
        for dep in by_id.get(node, {}).get("deps", []):
            if dep not in by_id:
                continue
            if colour.get(dep) == 1:
                errors.append("cycle: " + " -> ".join(stack + [node, dep]))
            elif colour.get(dep) is None:
                visit(dep, stack + [node])
        colour[node] = 2

    for node in by_id:
        if colour.get(node) is None:
            visit(node, [])
    return errors


def ready(data):
    verified = {t["id"] for t in data["tasks"] if t.get("status") == "verified"}
    return [
        t["id"]
        for t in data["tasks"]
        if t.get("status") in ("pending", "ready")
        and all(dep in verified for dep in t.get("deps", []))
    ]


def _try_lock(fd):
    os.lseek(fd, 0, os.SEEK_SET)
    try:
        if os.name == "nt":
            msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
        else:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return True
    except OSError as exc:
        if exc.errno in (errno.EACCES, errno.EAGAIN, errno.EDEADLK):
            return False
        raise


def _unlock(fd):
    try:
        if os.name == "nt":
            os.lseek(fd, 0, os.SEEK_SET)
            msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
        else:
            fcntl.flock(fd, fcntl.LOCK_UN)
    except OSError:
        pass


def _heartbeat_age(lock):
    try:
        parts = lock.read_text(encoding="utf-8", errors="replace").split()
        return max(0.0, time.time() - int(parts[1]))
    except (OSError, IndexError, ValueError):
        return None


def _lock(path, timeout=5.0):
    """Take an OS advisory lock on <path>.lock; the lock file is never deleted.

    The kernel drops the lock when its holder exits, so a leftover file whose
    recorded PID was reused never blocks acquisition. A heartbeat older than
    LOCK_MAX_AGE is reported as a stale contender at timeout, but a lock the
    OS still reports as held is not force-broken: breaking it is not race-free
    on either platform.
    """
    lock = Path(str(path) + ".lock")
    fd = os.open(lock, os.O_CREAT | os.O_RDWR, 0o600)
    os.lseek(fd, 0, os.SEEK_END)
    if os.lseek(fd, 0, os.SEEK_CUR) == 0:
        os.write(fd, b"\n")
    deadline = time.time() + timeout
    while True:
        if _try_lock(fd):
            os.lseek(fd, 0, os.SEEK_SET)
            os.write(fd, f"{os.getpid()} {int(time.time())}\n".encode())
            return fd
        if time.time() > deadline:
            age = _heartbeat_age(lock)
            detail = ""
            if age is not None and age > LOCK_MAX_AGE:
                detail = f" (heartbeat {int(age)}s old)"
            os.close(fd)
            raise SystemExit(f"lock busy: {lock}{detail}")
        time.sleep(LOCK_RETRY)


def _write_atomic(path, data):
    tmp = Path(str(path) + ".tmp")
    try:
        with open(tmp, "w", encoding="utf-8") as handle_out:
            handle_out.write(json.dumps(data, indent=2) + "\n")
            handle_out.flush()
            os.fsync(handle_out.fileno())
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


def _find(data, task_id):
    for task in data.get("tasks", []):
        if task.get("id") == task_id:
            return task
    raise SystemExit(f"unknown task: {task_id}")


def _require_verified_deps(data, task):
    by_id = {t.get("id"): t for t in data.get("tasks", [])}
    for dep in task.get("deps", []):
        if by_id.get(dep, {}).get("status") != "verified":
            raise SystemExit(f"dependency {dep} is not verified")


def _mutate(path, apply):
    path = Path(path)
    handle = _lock(path)
    try:
        data = load(path)
        apply(data)
        data["updated_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        _write_atomic(path, data)
    finally:
        _unlock(handle)
        os.close(handle)


def _hash_evidence(paths):
    hashes = {}
    for raw_path in paths:
        item = Path(raw_path)
        if not item.is_file():
            raise SystemExit(f"evidence file missing: {raw_path}")
        hashes[str(item)] = hashlib.sha256(item.read_bytes()).hexdigest()
    return hashes


def set_status(path, task_id, status, note=None, evidence=None):
    if status not in STATES:
        raise SystemExit(f"invalid status: {status}")

    def apply(data):
        task = _find(data, task_id)
        current = task.get("status")
        if status not in TRANSITIONS.get(current, set()):
            raise SystemExit(f"illegal transition for {task_id}: {current} -> {status}")
        if status == "running":
            _require_verified_deps(data, task)
        if status == "verified":
            if not evidence:
                raise SystemExit("transition to verified requires --evidence <path> [<path>...]")
            hashes = _hash_evidence(evidence)
            recorded = task.get("evidence_sha256") or {}
            for item, digest in hashes.items():
                if item in recorded and recorded[item] != digest:
                    raise SystemExit(f"evidence hash mismatch: {item}")
            task["evidence_sha256"] = {**recorded, **hashes}
        elif evidence:
            task["evidence_sha256"] = {
                **(task.get("evidence_sha256") or {}),
                **_hash_evidence(evidence),
            }
        task["status"] = status
        if note:
            clean = "".join(ch for ch in note if ch >= " " or ch == "\t")[:500]
            task.setdefault("notes", []).append(clean)
        if status != "running":
            task.pop("lease_until", None)

    _mutate(path, apply)


def claim(path, task_id, owner, lease_seconds=DEFAULT_LEASE):
    if lease_seconds <= 0:
        raise SystemExit("lease seconds must be positive")
    now = time.time()

    def apply(data):
        task = _find(data, task_id)
        status = task.get("status")
        lease = task.get("lease_until")
        live = isinstance(lease, (int, float)) and lease > now
        if live:
            raise SystemExit(f"task {task_id} has a live lease held by {task.get('owner')!r}")
        if status not in ("pending", "ready") and not (status == "running" and not live):
            raise SystemExit(f"cannot claim task {task_id} from status {status}")
        _require_verified_deps(data, task)
        task["status"] = "running"
        task["owner"] = owner
        task["lease_seconds"] = lease_seconds
        task["lease_until"] = int(now + lease_seconds)

    _mutate(path, apply)


def heartbeat(path, task_id, owner, lease_seconds=None):
    now = time.time()

    def apply(data):
        task = _find(data, task_id)
        if task.get("status") != "running":
            raise SystemExit(f"task {task_id} is not running")
        if task.get("owner") != owner:
            raise SystemExit(f"owner mismatch for {task_id}")
        lease = task.get("lease_until")
        if not isinstance(lease, (int, float)) or lease <= now:
            raise SystemExit(f"lease for {task_id} expired; claim it again")
        duration = lease_seconds or task.get("lease_seconds") or DEFAULT_LEASE
        task["lease_until"] = int(now + duration)

    _mutate(path, apply)


def release(path, task_id, owner, failed=False):
    def apply(data):
        task = _find(data, task_id)
        if task.get("status") != "running":
            raise SystemExit(f"task {task_id} is not running")
        if task.get("owner") != owner:
            raise SystemExit(f"owner mismatch for {task_id}")
        task["status"] = "failed" if failed else "ready"
        task.pop("lease_until", None)

    _mutate(path, apply)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", default=str(DEFAULT))
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate")
    sub.add_parser("next")
    setter = sub.add_parser("set")
    setter.add_argument("task_id")
    setter.add_argument("status")
    setter.add_argument("--note")
    setter.add_argument("--evidence", nargs="+")
    claimer = sub.add_parser("claim")
    claimer.add_argument("task_id")
    claimer.add_argument("--owner", required=True)
    claimer.add_argument("--lease-seconds", type=int, default=DEFAULT_LEASE)
    beater = sub.add_parser("heartbeat")
    beater.add_argument("task_id")
    beater.add_argument("--owner", required=True)
    releaser = sub.add_parser("release")
    releaser.add_argument("task_id")
    releaser.add_argument("--owner", required=True)
    releaser.add_argument("--failed", action="store_true")
    args = parser.parse_args(argv)
    if args.command == "validate":
        data = load(args.file)
        errors = validate(data)
        for error in errors:
            print(error)
        return 1 if errors else 0
    if args.command == "next":
        for task_id in ready(load(args.file)):
            print(task_id)
        return 0
    if args.command == "set":
        set_status(Path(args.file), args.task_id, args.status, args.note, args.evidence)
    elif args.command == "claim":
        claim(Path(args.file), args.task_id, args.owner, args.lease_seconds)
    elif args.command == "heartbeat":
        heartbeat(Path(args.file), args.task_id, args.owner)
    elif args.command == "release":
        release(Path(args.file), args.task_id, args.owner, args.failed)
    return 0


if __name__ == "__main__":
    sys.exit(main())
