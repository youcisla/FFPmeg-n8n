#!/usr/bin/env python3
"""PreToolUse guard: deny secret-file access through shell and file writes."""
import json
import re
import sys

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
    return path.replace("\\", "/").lower()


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
        if is_self_protected(path):
            return deny("the hook's own files cannot be edited by an agent")
        if is_secret_path(path):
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
    decision = decide(event)
    if decision:
        print(json.dumps(decision))
    return 0


if __name__ == "__main__":
    sys.exit(main())
