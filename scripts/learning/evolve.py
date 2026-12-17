#!/usr/bin/env python3
"""Offline local-session learning CLI (deterministic, stdlib only).

The official Agent SDK local-session utilities are not installed on this host,
so this tool reads authorized local transcripts through the versioned tolerant
JSONL fallback adapter only. It makes no network or model calls, never stores
raw transcript content, and never emits absolute paths.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import importlib.util
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import time
from pathlib import Path

ADAPTER_SCHEMA = 1
ADAPTER_VERSION = "1.0.0"
METHOD = "jsonl-fallback"
SUPPORTED_TRANSCRIPT_SCHEMAS = {"learning.transcript.v1"}

DEFAULT_MAX_SESSIONS = 5
DEFAULT_MAX_TOKENS = 20_000
DEFAULT_MAX_MINUTES = 5.0
DEFAULT_MAX_PROPOSALS = 5

KNOWN_RECORD_TYPES = {
    "user", "assistant", "system", "summary", "queue-operation",
    "file-history-snapshot", "progress", "result", "init", "schema",
}

# Transcript text is inspected for these risk classes, never copied out.
PROTECTED_PATTERNS = {
    "permissions": re.compile(
        r"(?i)\b(permissions?|allowedtools|allowed_tools|bypasspermissions|settings\.local)\b"
    ),
    "guards": re.compile(
        r"(?i)(\.claude[/\\]guards|guard_paths|git_github_guard|\.claude[/\\]hooks|\bhooks?\b)"
    ),
    "financial": re.compile(
        r"(?i)\b(financial|billing|payment|stripe|paid provider|spend|budget|"
        r"kie|janction|elevenlabs)\b"
    ),
    "publishing": re.compile(
        r"(?i)\b(publish|publishing|deploy|deployment|social media|upload)\b"
    ),
    "global_config": re.compile(
        r"(?i)(global config|settings\.json|~/\.claude|claude\.md\b|user-level config)"
    ),
}

SECRET_PATTERNS = (
    re.compile(r"sk-ant-[A-Za-z0-9_-]{8,}"),
    re.compile(r"gh[pousr]_[A-Za-z0-9]{12,}"),
    re.compile(r"(?i)\b(api[_-]?key|token|secret|password)\s*[:=]\s*\S+"),
    re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
)

TEMPLATES = {
    "repeated_failed_tool": {
        "title": "Stop retrying failing {subject} calls",
        "suggestion": (
            "Subtract first: remove the redundant retry or failing {subject} step; "
            "add one input pre-check before running it again."
        ),
        "target_surface": "local-scripts",
        "threshold": 2,
    },
    "duplicate_tool_call": {
        "title": "Remove duplicate {subject} invocations",
        "suggestion": (
            "Subtract first: delete the repeated {subject} call and reuse the first "
            "result; no new tooling needed."
        ),
        "target_surface": "local-scripts",
        "threshold": 2,
    },
}

ALLOWED_TRANSITIONS = {
    "proposed": {"accepted", "rejected"},
    "accepted": {"applied", "rejected"},
    "applied": {"rolled_back"},
    "rolled_back": {"accepted", "rejected"},
    "rejected": set(),
}


class LearningError(Exception):
    def __init__(self, code, **details):
        super().__init__(code)
        self.code = code
        self.details = details


class Budget:
    def __init__(self, max_tokens, max_minutes, clock=time.monotonic):
        self.max_tokens = max_tokens
        self.max_minutes = max_minutes
        self.clock = clock
        self.start = clock()
        self.tokens_used = 0
        self.stopped = None
        self._time_checked = False

    def allow_time(self):
        if self.max_minutes <= 0 or (self.clock() - self.start) >= self.max_minutes * 60.0:
            self.stopped = self.stopped or "time"
            return False
        return True


def protected_scopes(text):
    if not isinstance(text, str):
        return []
    return sorted(scope for scope, pat in PROTECTED_PATTERNS.items() if pat.search(text))


def assert_not_protected(*fields):
    text = "\n".join(f for f in fields if isinstance(f, str))
    scopes = protected_scopes(text)
    if scopes:
        raise LearningError("protected_rule_refused", scopes=scopes)


def redact(text):
    """Return a fixed placeholder; raw text never leaves the adapter boundary."""
    return "[REDACTED]" if isinstance(text, str) and text else ""


def _contains_secret(text):
    return isinstance(text, str) and any(pat.search(text) for pat in SECRET_PATTERNS)


# --------------------------------------------------------------------------
# Isolation and locator
# --------------------------------------------------------------------------

def _is_linklike(path):
    try:
        st = os.lstat(path)
    except OSError:
        return False
    if stat.S_ISLNK(st.st_mode):
        return True
    attrs = getattr(st, "st_file_attributes", 0)
    reparse = getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)
    return bool(attrs & reparse)


def encode_alias(root):
    return re.sub(r"[^A-Za-z0-9-]", "-", str(root))


def _has_link_component(path):
    p = Path(os.path.abspath(path))
    cur = Path(p.anchor) if p.anchor else Path(".")
    parts = p.parts[1:] if p.anchor else p.parts
    for part in parts:
        cur = cur / part
        if _is_linklike(cur):
            return True
    return False


def canonical_root(raw):
    p = Path(raw)
    if not p.exists() or not p.is_dir():
        raise LearningError("project_root_missing")
    if _has_link_component(p):
        raise LearningError("junction_or_symlink")
    real = p.resolve()
    if _is_linklike(real):
        raise LearningError("junction_or_symlink")
    return real


def _git_worktrees(root):
    if shutil.which("git") is None:
        return []
    try:
        result = subprocess.run(
            ["git", "-C", str(root), "worktree", "list", "--porcelain"],
            capture_output=True, text=True, timeout=5,
        )
    except (OSError, subprocess.SubprocessError):
        return []
    if result.returncode != 0:
        return []
    out = []
    for line in result.stdout.splitlines():
        if line.startswith("worktree "):
            candidate = Path(line[len("worktree "):].strip())
            if candidate.exists() and candidate.is_dir():
                out.append(candidate)
    return out


def build_aliases(roots, include_git=True):
    aliases = {}
    for raw in roots:
        root = canonical_root(raw)
        candidates = [root]
        if include_git:
            for wt in _git_worktrees(root):
                try:
                    candidates.append(canonical_root(wt))
                except LearningError:
                    continue
        for cand in candidates:
            alias = encode_alias(cand)
            if alias in aliases and os.path.normcase(aliases[alias]) != os.path.normcase(str(cand)):
                raise LearningError("ambiguous_alias")
            aliases[alias] = str(cand)
    return aliases


def _check_no_link_components(base, path):
    base = Path(os.path.abspath(base))
    path = Path(os.path.abspath(path))
    try:
        rel = path.relative_to(base)
    except ValueError:
        raise LearningError("unrelated_path")
    if _is_linklike(base):
        raise LearningError("junction_or_symlink")
    cur = base
    for part in rel.parts:
        cur = cur / part
        if _is_linklike(cur):
            raise LearningError("junction_or_symlink")


def discover_transcripts(roots, projects_home, explicit=None, include_git=True):
    aliases = build_aliases(roots, include_git)
    home = Path(projects_home)
    home_abs = Path(os.path.abspath(home))
    findable = home_abs.exists() and home_abs.is_dir()
    rejections = {}
    found = {}

    def reject(code):
        rejections[code] = rejections.get(code, 0) + 1

    if explicit:
        for raw in explicit:
            try:
                p = Path(raw)
                if not findable:
                    raise LearningError("projects_home_missing")
                if not p.exists() or not p.is_file():
                    raise LearningError("transcript_missing")
                if p.suffix.lower() != ".jsonl":
                    raise LearningError("not_jsonl")
                p_abs = Path(os.path.abspath(raw))
                rel = p_abs.relative_to(home_abs)
                if len(rel.parts) < 2 or rel.parts[0] not in aliases:
                    raise LearningError("unrelated_path")
                _check_no_link_components(home_abs, p_abs)
                if _is_linklike(p_abs):
                    raise LearningError("junction_or_symlink")
                key = os.path.normcase(str(p_abs.resolve()))
                found[key] = p_abs
            except LearningError as exc:
                reject(exc.code)
            except (ValueError, OSError):
                reject("unrelated_path")
    elif findable:
        for alias in sorted(aliases):
            d = home_abs / alias
            if not d.exists():
                continue
            try:
                _check_no_link_components(home_abs, d)
                if _is_linklike(d):
                    raise LearningError("junction_or_symlink")
                if not d.is_dir():
                    continue
                for dirpath, dirnames, filenames in os.walk(d, followlinks=False):
                    dp = Path(dirpath)
                    dirnames[:] = [
                        dn for dn in dirnames if not _is_linklike(dp / dn)
                    ]
                    for fn in sorted(filenames):
                        if not fn.lower().endswith(".jsonl"):
                            continue
                        fp = dp / fn
                        if _is_linklike(fp):
                            reject("junction_or_symlink")
                            continue
                        found[os.path.normcase(str(fp.resolve()))] = fp
            except LearningError as exc:
                reject(exc.code)
            except OSError:
                reject("transcript_unreadable")
    else:
        reject("projects_home_missing")

    paths = sorted(
        found.values(),
        key=lambda p: (p.stat().st_mtime_ns, p.name),
        reverse=True,
    )
    return paths, rejections


def session_ref(projects_home, path):
    home = Path(os.path.abspath(projects_home))
    pa = Path(os.path.abspath(path))
    try:
        rel = pa.relative_to(home).as_posix()
    except ValueError:
        rel = pa.name
    digest = hashlib.sha256(("learning-session-v1:" + rel.lower()).encode("utf-8"))
    return "s-" + digest.hexdigest()[:12]


# --------------------------------------------------------------------------
# Tolerant JSONL reader and checkpoints
# --------------------------------------------------------------------------

def _hash_prefix(path, count):
    h = hashlib.sha256()
    if count <= 0:
        return h.hexdigest()
    remaining = count
    with open(path, "rb") as fh:
        while remaining > 0:
            chunk = fh.read(min(65536, remaining))
            if not chunk:
                break
            h.update(chunk)
            remaining -= len(chunk)
    return h.hexdigest()


def _new_session():
    return {
        "offset": 0,
        "prefix_sha256": hashlib.sha256(b"").hexdigest(),
        "line_count": 0,
        "tokens": 0,
        "signals": {},
        "invocations": {},
        "tool_by_id": {},
        "seen_hashes": [],
        "cli_version": "unknown",
        "malformed_lines": 0,
        "unknown_records": 0,
        "partial_lines": 0,
        "duplicates_skipped": 0,
        "policy_refusals": {},
        "redacted_secrets": 0,
        "records_processed": 0,
    }


def _normalize_name(value):
    if not isinstance(value, str):
        return "unknown"
    if _contains_secret(value):
        return "unknown"
    cleaned = re.sub(r"[^A-Za-z0-9_.-]", "", value)[:32]
    return cleaned.lower() if cleaned else "unknown"


def _hash_id(value):
    return hashlib.sha256(("id:" + str(value)).encode("utf-8", "replace")).hexdigest()[:16]


def _add_signal(sess, category, subject, count=1, lines=()):
    key = category + "|" + subject
    signal = sess["signals"].setdefault(
        key, {"category": category, "subject": subject, "count": 0, "lines": []}
    )
    signal["count"] += count
    existing = signal["lines"]
    for line_no in lines:
        if line_no not in existing and len(existing) < 50:
            existing.append(line_no)


def _scan_text(sess, text):
    if not isinstance(text, str) or not text:
        return
    if _contains_secret(text):
        sess["redacted_secrets"] += 1
    for scope in protected_scopes(text):
        refusals = sess["policy_refusals"]
        refusals[scope] = refusals.get(scope, 0) + 1


def _content_items(msg):
    content = msg.get("content") if isinstance(msg, dict) else None
    if isinstance(content, str):
        yield {"type": "text", "text": content}
    elif isinstance(content, list):
        for item in content:
            if isinstance(item, str):
                yield {"type": "text", "text": item}
            elif isinstance(item, dict):
                yield item


def _apply_record(record, line_no, sess):
    version = record.get("version", record.get("cli_version"))
    if isinstance(version, str) and 0 < len(version) <= 32 and re.fullmatch(r"[A-Za-z0-9._+-]+", version):
        sess["cli_version"] = version

    rtype = record.get("type")
    msg = record.get("message") if isinstance(record.get("message"), dict) else {}
    if rtype == "assistant":
        for item in _content_items(msg):
            kind = item.get("type")
            if kind == "tool_use":
                name = _normalize_name(item.get("name"))
                tid = item.get("id")
                if isinstance(tid, str):
                    if len(sess["tool_by_id"]) < 512:
                        sess["tool_by_id"][_hash_id(tid)] = name
                raw_input = item.get("input")
                try:
                    canonical = json.dumps(raw_input, sort_keys=True, separators=(",", ":"), ensure_ascii=False, default=str)
                except (TypeError, ValueError):
                    canonical = "unserializable"
                digest = hashlib.sha256((name + ":" + canonical).encode("utf-8", "replace")).hexdigest()[:16]
                # shortcut: bounded invocation window (512), widen only if sessions exceed it
                if len(sess["invocations"]) < 512:
                    if digest in sess["invocations"]:
                        _add_signal(
                            sess, "duplicate_tool_call", name, 1,
                            (sess["invocations"][digest], line_no),
                        )
                    else:
                        sess["invocations"][digest] = line_no
            elif kind == "text":
                _scan_text(sess, item.get("text"))
    elif rtype == "user":
        for item in _content_items(msg):
            kind = item.get("type")
            if kind == "tool_result":
                if item.get("is_error") is True:
                    tid = item.get("tool_use_id")
                    name = sess["tool_by_id"].get(_hash_id(tid), "tool") if isinstance(tid, str) else "tool"
                    _add_signal(sess, "repeated_failed_tool", name, 1, (line_no,))
            elif kind == "text":
                _scan_text(sess, item.get("text"))


def _estimate_tokens(record):
    msg = record.get("message") if isinstance(record.get("message"), dict) else {}
    usage = msg.get("usage") if isinstance(msg.get("usage"), dict) else record.get("usage")
    if isinstance(usage, dict):
        total = 0
        for key in ("input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"):
            value = usage.get(key)
            if isinstance(value, (int, float)) and value > 0:
                total += int(value)
        if total:
            return total
    try:
        raw = json.dumps(record, separators=(",", ":"), ensure_ascii=False, default=str)
    except (TypeError, ValueError):
        raw = ""
    return len(raw) // 4 + 1


def _schema_unsupported(record):
    if "schema_version" in record and record.get("schema_version") != 1:
        return True
    if "schema" in record and record.get("schema") not in SUPPORTED_TRANSCRIPT_SCHEMAS:
        return True
    if record.get("type") == "schema" and record.get("version") not in SUPPORTED_TRANSCRIPT_SCHEMAS:
        return True
    return False


def read_session(path, prev, budget):
    work = copy.deepcopy(prev) if prev else _new_session()
    try:
        size = path.stat().st_size
    except OSError:
        raise LearningError("transcript_unreadable")

    start = work["offset"]
    reset = False
    if prev:
        if start > size or start == 0 and size > 0 and prev.get("prefix_sha256") != hashlib.sha256(b"").hexdigest():
            reset = True
        elif start > 0 and _hash_prefix(path, start) != prev.get("prefix_sha256"):
            reset = True
    if reset:
        work = _new_session()
        start = 0
    elif prev is not None and start == size and work.get("prefix_sha256") == _hash_prefix(path, start):
        return work, "unchanged"

    consumed = start
    line_no = work["line_count"]
    seen = set(work["seen_hashes"])
    with open(path, "rb") as fh:
        fh.seek(start)
        while True:
            if not budget.allow_time():
                break
            line = fh.readline()
            if not line:
                break
            stripped = line.rstrip(b"\r\n")
            if not stripped:
                consumed += len(line)
                line_no += 1
                continue
            line_digest = hashlib.sha256(stripped).hexdigest()[:16]
            if line_digest in seen:
                work["duplicates_skipped"] += 1
                consumed += len(line)
                line_no += 1
                continue
            ends_line = line.endswith(b"\n")
            try:
                record = json.loads(stripped.decode("utf-8", "replace"))
                if not isinstance(record, dict):
                    raise ValueError("not object")
            except (ValueError, UnicodeError):
                if ends_line:
                    work["malformed_lines"] += 1
                    consumed += len(line)
                    line_no += 1
                    continue
                work["partial_lines"] += 1
                break
            if _schema_unsupported(record):
                raise LearningError("unsupported_schema")
            est = _estimate_tokens(record)
            if budget.tokens_used + est > budget.max_tokens:
                budget.stopped = budget.stopped or "tokens"
                break
            budget.tokens_used += est
            work["tokens"] += est
            if record.get("type") not in KNOWN_RECORD_TYPES:
                work["unknown_records"] += 1
            _apply_record(record, line_no + 1, work)
            # shortcut: bounded duplicate window (2048 records), widen if sessions exceed it
            if len(work["seen_hashes"]) < 2048:
                work["seen_hashes"].append(line_digest)
                seen.add(line_digest)
            work["records_processed"] += 1
            consumed += len(line)
            line_no += 1
            if not ends_line:
                break

    work["line_count"] = line_no
    work["offset"] = consumed
    work["prefix_sha256"] = _hash_prefix(path, consumed)
    return work, "processed"


# --------------------------------------------------------------------------
# State and proposal stores
# --------------------------------------------------------------------------

def _atomic_write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def _load_json(path, code, default=None):
    if not path.exists():
        return default
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        raise LearningError(code)
    if not isinstance(data, dict) or data.get("schema") != ADAPTER_SCHEMA:
        raise LearningError("unsupported_state_schema")
    return data


def _load_state(state_dir):
    data = _load_json(
        Path(state_dir) / "state.json", "invalid_state",
        {"schema": ADAPTER_SCHEMA, "method": METHOD, "adapter_version": ADAPTER_VERSION, "sessions": {}},
    )
    if not isinstance(data.get("sessions"), dict):
        raise LearningError("invalid_state")
    return data


def _load_store(state_dir):
    data = _load_json(Path(state_dir) / "proposals.json", "invalid_proposals", None)
    if data is None:
        return {"schema": ADAPTER_SCHEMA, "proposals": {}}
    if not isinstance(data.get("proposals"), dict):
        raise LearningError("invalid_proposals")
    return data


# --------------------------------------------------------------------------
# Deterministic offline analysis
# --------------------------------------------------------------------------

def _confidence(session_count, occurrences):
    return min(0.95, round(0.4 + 0.15 * (session_count - 1) + 0.05 * min(occurrences, 4), 2))


def _proposal_id(category, subject):
    digest = hashlib.sha256((category + ":" + subject).encode("utf-8")).hexdigest()[:12]
    return "p-" + digest


def _rank_key(proposal):
    return (
        -float(proposal.get("confidence", 0)),
        -int(proposal.get("session_count", 0)),
        str(proposal.get("id", "")),
    )


def analyze_state(state, store, max_proposals):
    aggregated = {}
    for sid, sess in state.get("sessions", {}).items():
        for key, signal in sess.get("signals", {}).items():
            if not isinstance(signal, dict):
                continue
            category = signal.get("category")
            subject = signal.get("subject", "unknown")
            template = TEMPLATES.get(category)
            if template is None:
                continue
            entry = aggregated.setdefault(
                key,
                {
                    "category": category,
                    "subject": subject,
                    "count": 0,
                    "sessions": set(),
                    "refs": set(),
                },
            )
            entry["count"] += int(signal.get("count", 0))
            entry["sessions"].add(sid)
            for line_no in signal.get("lines", []):
                entry["refs"].add(f"{sid}:L{line_no}")

    candidates = []
    refused = {}
    for entry in aggregated.values():
        template = TEMPLATES[entry["category"]]
        if entry["count"] < template["threshold"]:
            continue
        title = template["title"].format(subject=entry["subject"])
        suggestion = template["suggestion"].format(subject=entry["subject"])
        surface = template["target_surface"]
        scopes = protected_scopes(" ".join((title, suggestion, surface)))
        if scopes:
            for scope in scopes:
                refused[scope] = refused.get(scope, 0) + 1
            continue
        session_count = len(entry["sessions"])
        proposals = {
            "id": _proposal_id(entry["category"], entry["subject"]),
            "category": entry["category"],
            "title": title,
            "suggestion": suggestion,
            "subtraction_first": True,
            "target_surface": surface,
            "evidence_refs": sorted(entry["refs"])[:8],
            "session_count": session_count,
            "confidence": _confidence(session_count, entry["count"]),
            "status": "proposed",
            "version": 1,
            "history": [{"to": "proposed", "version": 1}],
        }
        candidates.append(proposals)

    candidates.sort(key=lambda p: (-p["confidence"], -p["session_count"], p["id"]))
    candidates = candidates[:max_proposals]

    merged = {}
    existing = store.get("proposals", {})
    for new_p in candidates:
        pid = new_p["id"]
        old = existing.get(pid)
        if isinstance(old, dict):
            proposal = copy.deepcopy(old)
            proposal["evidence_refs"] = sorted(
                set(old.get("evidence_refs", [])) | set(new_p["evidence_refs"])
            )[:20]
            proposal["session_count"] = new_p["session_count"]
            proposal["confidence"] = new_p["confidence"]
            proposal["title"] = new_p["title"]
            proposal["suggestion"] = new_p["suggestion"]
            proposal["target_surface"] = new_p["target_surface"]
        else:
            proposal = new_p
        merged[pid] = proposal

    # Shortcut: the store retains at most max_proposals ranked candidates.
    ranked = sorted(merged.values(), key=_rank_key)[:max_proposals]
    store = {"schema": ADAPTER_SCHEMA, "proposals": {p["id"]: p for p in ranked}}
    return store, ranked, refused


def transition_proposal(state_dir, proposal_id, to_status, expected_version):
    store = _load_store(state_dir)
    proposal = store["proposals"].get(proposal_id)
    if not isinstance(proposal, dict):
        raise LearningError("unknown_proposal")
    if not isinstance(expected_version, int):
        raise LearningError("expect_version_required")
    if proposal.get("version") != expected_version:
        raise LearningError("conflict", current_version=proposal.get("version"))
    if to_status in {"accepted", "applied"}:
        assert_not_protected(
            proposal.get("title"), proposal.get("suggestion"), proposal.get("target_surface")
        )
    current = proposal.get("status")
    if to_status not in ALLOWED_TRANSITIONS.get(current, set()):
        raise LearningError("invalid_transition", **{"from": current, "to": to_status})
    new_version = expected_version + 1
    proposal["status"] = to_status
    proposal["version"] = new_version
    history = proposal.setdefault("history", [])
    history.append({"from": current, "to": to_status, "version": new_version})
    _atomic_write_json(Path(state_dir) / "proposals.json", store)
    return proposal


# --------------------------------------------------------------------------
# SDK gate and provenance
# --------------------------------------------------------------------------

def detect_cli_version():
    exe = shutil.which("claude")
    if not exe:
        return "unknown"
    try:
        result = subprocess.run([exe, "--version"], capture_output=True, text=True, timeout=3)
    except (OSError, subprocess.SubprocessError):
        return "unknown"
    version = result.stdout.strip().splitlines()[0] if result.stdout.strip() else ""
    return version[:32] if version else "unknown"


def sdk_probe():
    py_sdk = importlib.util.find_spec("claude_agent_sdk") is not None
    js_hint = os.environ.get("CLAUDE_AGENT_SDK_JS")
    js_sdk = bool(js_hint) and (Path(js_hint) / "package.json").is_file()
    checks = {
        "python_claude_agent_sdk": py_sdk,
        "node_agent_sdk": js_sdk,
        "node_cli": shutil.which("node") is not None,
        "npm_cli": shutil.which("npm") is not None,
    }
    passed = py_sdk or js_sdk
    return {
        "status": "passed" if passed else "failed",
        "reason": "installed" if passed else "official Agent SDK local session utilities unavailable offline/credential-free",
        "checks": checks,
        "adapter": METHOD,
        "adapter_version": ADAPTER_VERSION,
        "cli_version": detect_cli_version(),
    }


# --------------------------------------------------------------------------
# Scan
# --------------------------------------------------------------------------

def _normalize_budget(max_sessions, max_tokens, max_minutes, max_proposals):
    try:
        limits = (int(max_sessions), int(max_tokens), float(max_minutes), int(max_proposals))
    except (TypeError, ValueError):
        raise LearningError("invalid_budget")
    if any(v < 0 for v in limits):
        raise LearningError("invalid_budget")
    return (
        min(limits[0], DEFAULT_MAX_SESSIONS),
        min(limits[1], DEFAULT_MAX_TOKENS),
        min(limits[2], DEFAULT_MAX_MINUTES),
        min(limits[3], DEFAULT_MAX_PROPOSALS),
    )


def scan(
    project_roots,
    state_dir,
    projects_home,
    transcripts=None,
    max_sessions=DEFAULT_MAX_SESSIONS,
    max_tokens=DEFAULT_MAX_TOKENS,
    max_minutes=DEFAULT_MAX_MINUTES,
    max_proposals=DEFAULT_MAX_PROPOSALS,
    cli_version=None,
    clock=time.monotonic,
    include_git=True,
):
    max_sessions, max_tokens, max_minutes, max_proposals = _normalize_budget(
        max_sessions, max_tokens, max_minutes, max_proposals
    )
    state = _load_state(state_dir)
    store = _load_store(state_dir)
    paths, rejections = discover_transcripts(project_roots, projects_home, transcripts, include_git)

    budget = Budget(max_tokens, max_minutes, clock)
    processed = 0
    unchanged = 0
    errors = {}
    stopped = None
    sessions = state["sessions"]

    for path in paths:
        if not budget.allow_time():
            stopped = stopped or budget.stopped
            break
        if processed >= max_sessions:
            stopped = stopped or "sessions"
            break
        sid = session_ref(projects_home, path)
        try:
            work, status = read_session(path, sessions.get(sid), budget)
        except LearningError as exc:
            errors[exc.code] = errors.get(exc.code, 0) + 1
            continue
        except OSError:
            errors["transcript_unreadable"] = errors.get("transcript_unreadable", 0) + 1
            continue
        if status == "unchanged":
            unchanged += 1
            continue
        if cli_version:
            work["cli_version"] = cli_version
        sessions[sid] = work
        processed += 1
        if budget.stopped:
            stopped = budget.stopped
            break

    state["method"] = METHOD
    state["adapter_version"] = ADAPTER_VERSION
    _atomic_write_json(Path(state_dir) / "state.json", state)
    store, ranked, refused = analyze_state(state, store, max_proposals)
    _atomic_write_json(Path(state_dir) / "proposals.json", store)

    totals = {
        "records_processed": 0,
        "malformed_lines": 0,
        "unknown_records": 0,
        "partial_lines": 0,
        "duplicates_skipped": 0,
        "redacted_secrets": 0,
        "policy_refusals": {},
    }
    versions = set()
    for sess in sessions.values():
        for key in ("records_processed", "malformed_lines", "unknown_records", "partial_lines", "duplicates_skipped", "redacted_secrets"):
            totals[key] += int(sess.get(key, 0))
        for scope, count in sess.get("policy_refusals", {}).items():
            totals["policy_refusals"][scope] = totals["policy_refusals"].get(scope, 0) + int(count)
        versions.add(sess.get("cli_version", "unknown"))

    cli_versions = [cli_version] if cli_version else sorted(versions) or ["unknown"]
    return {
        "method": METHOD,
        "adapter_version": ADAPTER_VERSION,
        "adapter_schema": ADAPTER_SCHEMA,
        "provenance": {
            "method": METHOD,
            "adapter_version": ADAPTER_VERSION,
            "cli_versions": cli_versions,
        },
        "budget": {
            "max_sessions": max_sessions,
            "max_tokens": max_tokens,
            "max_minutes": max_minutes,
            "max_proposals": max_proposals,
        },
        "sessions_processed": processed,
        "sessions_unchanged": unchanged,
        "rejections": rejections,
        "errors": errors,
        "tokens_used": budget.tokens_used,
        "budget_stopped": stopped,
        "totals": totals,
        "refused_scopes": refused,
        "proposals": ranked,
    }


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def main(argv=None):
    parser = argparse.ArgumentParser(prog="evolve.py", description="Offline local-session learning CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("qualify", help="Report SDK gate and adapter provenance")

    scan_p = sub.add_parser("scan", help="Ingest authorized transcripts and propose candidates")
    scan_p.add_argument("--project-root", action="append", required=True)
    scan_p.add_argument("--transcript", action="append")
    scan_p.add_argument("--projects-home", default=None)
    scan_p.add_argument("--state-dir", required=True)
    scan_p.add_argument("--max-sessions", type=int, default=DEFAULT_MAX_SESSIONS)
    scan_p.add_argument("--max-tokens", type=int, default=DEFAULT_MAX_TOKENS)
    scan_p.add_argument("--max-minutes", type=float, default=DEFAULT_MAX_MINUTES)
    scan_p.add_argument("--max-proposals", type=int, default=DEFAULT_MAX_PROPOSALS)
    scan_p.add_argument("--cli-version")

    analyze_p = sub.add_parser("analyze", help="Recompute proposals from stored aggregates")
    analyze_p.add_argument("--state-dir", required=True)
    analyze_p.add_argument("--max-proposals", type=int, default=DEFAULT_MAX_PROPOSALS)

    show_p = sub.add_parser("show", help="Show stored proposals")
    show_p.add_argument("--state-dir", required=True)

    tr_p = sub.add_parser("transition", help="Advance a proposal through its lifecycle")
    tr_p.add_argument("--state-dir", required=True)
    tr_p.add_argument("--proposal", required=True)
    tr_p.add_argument("--to", required=True, choices=sorted({t for v in ALLOWED_TRANSITIONS.values() for t in v}))
    tr_p.add_argument("--expect-version", type=int, required=True)

    args = parser.parse_args(argv)
    try:
        if args.command == "qualify":
            output = sdk_probe()
        elif args.command == "scan":
            output = scan(
                args.project_root,
                args.state_dir,
                args.projects_home or str(Path.home() / ".claude" / "projects"),
                transcripts=args.transcript,
                max_sessions=args.max_sessions,
                max_tokens=args.max_tokens,
                max_minutes=args.max_minutes,
                max_proposals=args.max_proposals,
                cli_version=args.cli_version,
            )
        elif args.command == "analyze":
            state = _load_state(args.state_dir)
            store = _load_store(args.state_dir)
            max_proposals = min(max(args.max_proposals, 0), DEFAULT_MAX_PROPOSALS)
            store, ranked, refused = analyze_state(state, store, max_proposals)
            _atomic_write_json(Path(args.state_dir) / "proposals.json", store)
            output = {"proposals": ranked, "refused_scopes": refused}
        elif args.command == "show":
            store = _load_store(args.state_dir)
            ranked = sorted(store["proposals"].values(), key=_rank_key)
            output = {"schema": ADAPTER_SCHEMA, "proposals": ranked}
        elif args.command == "transition":
            proposal = transition_proposal(
                args.state_dir, args.proposal, args.to, args.expect_version
            )
            output = {"proposal": proposal}
        else:
            raise LearningError("unknown_command")
    except LearningError as exc:
        print(json.dumps({"error": exc.code, **exc.details}, sort_keys=True))
        return 2
    print(json.dumps(output, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
