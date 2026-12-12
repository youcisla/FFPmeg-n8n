#!/usr/bin/env python3
"""Validate and advance docs/agent-system/tasks.json. Offline, stdlib only."""
import argparse
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / "docs" / "agent-system" / "tasks.json"
STATES = {"pending", "ready", "running", "review", "verified", "blocked", "failed"}
REQUIRED = ("allowed_paths", "acceptance", "tests")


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


def _lock(path, timeout=5.0, stale_after=30.0):
    lock = Path(str(path) + ".lock")
    deadline = time.time() + timeout
    while True:
        try:
            handle = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.write(handle, f"{os.getpid()} {int(time.time())}\n".encode())
            return handle
        except FileExistsError:
            try:
                age = time.time() - lock.stat().st_mtime
            except FileNotFoundError:
                continue
            if age > stale_after:
                lock.unlink(missing_ok=True)
                continue
            if time.time() > deadline:
                raise SystemExit(f"lock busy: {lock}")
            time.sleep(0.1)


def set_status(path, task_id, status, note=None):
    if status not in STATES:
        raise SystemExit(f"invalid status: {status}")
    path = Path(path)
    handle = _lock(path)
    try:
        data = load(path)
        matches = [t for t in data["tasks"] if t.get("id") == task_id]
        if not matches:
            raise SystemExit(f"unknown task: {task_id}")
        matches[0]["status"] = status
        if note:
            clean = "".join(ch for ch in note if ch >= " " or ch == "\t")[:500]
            matches[0].setdefault("notes", []).append(clean)
        data["updated_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        tmp = Path(str(path) + ".tmp")
        with open(tmp, "w", encoding="utf-8") as handle_out:
            handle_out.write(json.dumps(data, indent=2) + "\n")
            handle_out.flush()
            os.fsync(handle_out.fileno())
        os.replace(tmp, path)
    finally:
        os.close(handle)
        Path(str(path) + ".lock").unlink(missing_ok=True)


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
    args = parser.parse_args(argv)
    data = load(args.file)
    if args.command == "validate":
        errors = validate(data)
        for error in errors:
            print(error)
        return 1 if errors else 0
    if args.command == "next":
        for task_id in ready(data):
            print(task_id)
        return 0
    set_status(Path(args.file), args.task_id, args.status, args.note)
    return 0


if __name__ == "__main__":
    sys.exit(main())
