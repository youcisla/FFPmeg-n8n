#!/usr/bin/env python3
"""PreToolUse guard: deny secret-file access through shell and file writes."""
import json
import re
import sys
from pathlib import Path

DENY_BASENAMES = {".env", "settings.local.json"}
DENY_SUFFIXES = (".pem", ".key", ".token", ".secret", ".sqlite", ".sqlite3")
DELIM = r"[\s;|&<>()'\"=,\\/:*?\[\]]"
SECRET_TOKEN = re.compile(
    r"(?:^|" + DELIM + r")"
    r"(\.env(?!\.example)(?:\.[\w.-]+)?"
    r"|settings\.local\.json"
    r"|credentials[\w.-]*\.json"
    r"|[^\s;|&<>()'\"\[\]]*\.(?:pem|key|token|secret|sqlite3?))"
    r"(?=$|" + DELIM + r")",
    re.IGNORECASE,
)
N8N_TOKEN = re.compile(r"(?:^|" + DELIM + r")n8n_data(?:$|" + DELIM + r")", re.IGNORECASE)
BRACKETS = re.compile(r"\[([^\]]*)\]")


def normalise(path):
    # Win32 strips trailing dots/spaces and ":<stream>" on create; strip them first.
    text = str(path).replace("\\", "/").lower().split("::", 1)[0]
    return text.rstrip(". ")


def resolve_path(path):
    """Return the real target path, or None when resolution fails."""
    try:
        return str(Path(path).expanduser().resolve(strict=False))
    except (OSError, RuntimeError, ValueError):
        return None


def path_candidates(path):
    """Raw and resolved forms, so traversal and symlinks cannot hide a match."""
    raw = str(path)
    resolved = resolve_path(raw)
    if resolved is None:
        return None
    return (raw, resolved)


def expand_brackets(text):
    return BRACKETS.sub(lambda m: m.group(1), text)


def is_secret_path(path):
    path = normalise(path)
    base = path.rsplit("/", 1)[-1]
    if base in ("env.example", ".env.example"):
        return False
    if base in DENY_BASENAMES:
        return True
    if base.startswith("credentials") and base.endswith(".json"):
        return True
    return path.endswith(DENY_SUFFIXES) or "/n8n_data/" in path or path.endswith("/n8n_data")


def is_self_protected(path):
    return ".claude/hooks/" in normalise(path)


def deny(reason):
    return {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }
    }


def decide(event):
    tool = event.get("tool_name", "")
    data = event.get("tool_input") or {}
    if tool in ("Edit", "Write", "MultiEdit", "NotebookEdit"):
        path = data.get("file_path") or data.get("notebook_path") or ""
        if not path:
            return None
        candidates = path_candidates(path)
        if candidates is None:
            return deny("path could not be resolved safely")
        for candidate in candidates:
            if is_self_protected(candidate):
                return deny("the hook's own files cannot be edited by an agent")
            if is_secret_path(candidate):
                return deny("writes to secret paths are blocked")
        return None
    if tool in ("Bash", "PowerShell"):
        command = data.get("command", "")
        if not command:
            return None
        expanded = expand_brackets(command)
        if SECRET_TOKEN.search(expanded) or N8N_TOKEN.search(expanded):
            return deny("reads of secret files are blocked; ask the owner")
    return None


def main():
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    try:
        decision = decide(event)
    except Exception:
        decision = deny("guard error; blocking for safety")
    if decision:
        print(json.dumps(decision))
    return 0


if __name__ == "__main__":
    sys.exit(main())
