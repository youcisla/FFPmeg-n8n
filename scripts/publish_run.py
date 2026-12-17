#!/usr/bin/env python3
"""Latest-only deliverable publisher for pipelines/blender_kie runs.

Offline tool: no network except an explicit ``publish --push`` to the one
allowed repository remote. Uses git argv lists only (never a shell).
"""

import argparse
import datetime as _dt
import hashlib
import json
import os
import posixpath
import re
import socket
import stat
import subprocess
import sys
import tempfile
import time
from pathlib import Path

POLICY_REL = "deliverables/policy.json"
POLICY_SCHEMA = "ffpmeg.deliverable-policy/v1"
MANIFEST_SCHEMA = "ffpmeg.deliverables/v1"
INVENTORY_SCHEMA = "ffpmeg.deliverable-inventory/v1"
RECEIPT_SCHEMA = "ffpmeg.review-receipt/v1"
RECEIPT_REL = "benchmark/review_receipt.json"
DEFAULT_CAPS = {
    "per_file_bytes": 100_000_000,
    "per_series_bytes": 250_000_000,
    "total_index_bytes": 500_000_000,
}
ACCEEPTANCE_SCOPES = ("benchmark", "full_master")
LOCK_NAME = "deliverables-publish.lock"
LOCK_STALE_SECONDS = 1800
GIT_TIMEOUT = 300
TEXT_SCAN_SUFFIXES = (".md", ".json", ".log", ".txt", ".srt", ".ass")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
COMMIT_RE = re.compile(r"^[0-9a-f]{40}(?:[0-9a-f]{24})?$")
SERIES_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
UTS_UTC_RE = re.compile(
    r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|\+00:00)$"
)
ALLOWED_REMOTE_RES = (
    re.compile(r"^https://github\.com/youcisla/FFPmeg-n8n(?:\.git)?/?$"),
    re.compile(r"^git@github\.com:youcisla/FFPmeg-n8n(?:\.git)?$"),
    re.compile(r"^ssh://git@github\.com/youcisla/FFPmeg-n8n(?:\.git)?/?$"),
)
SECRET_PATTERNS = (
    ("private_key", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
    ("aws_access_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("github_token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("sk_token", re.compile(r"\bsk-[A-Za-z0-9_-]{16,}\b")),
    ("slack_token", re.compile(r"\bxox[baprs]-[0-9A-Za-z-]{10,}\b")),
    (
        "secret_assignment",
        re.compile(
            r"(?i)\b(?:api[_-]?key|secret|token|password)\b\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}"
        ),
    ),
)
ROLES = (
    (re.compile(r"^final(_captioned)?\.mp4$"), "final_video"),
    (re.compile(r"^renders/[^/]+\.mp4$"), "shot_render"),
    (re.compile(r"^benchmark/compare_[^/]+\.mp4$"), "benchmark_video"),
    (re.compile(r"^benchmark/compare_.*_sheet\.png$"), "benchmark_sheet"),
    (re.compile(r"^benchmark/motion_[^/]+\.png$"), "benchmark_motion"),
    (re.compile(r"^benchmark/measurements\.json$"), "benchmark_measurements"),
    (re.compile(r"^benchmark/independent_review_round.*\.md$"), "independent_review"),
    (re.compile(r"^render_logs/.*\.log$"), "render_log"),
    (re.compile(r"^(narration|narration_norm)\.wav$"), "narration"),
    (re.compile(r"^episode\.json$"), "episode_manifest"),
    (re.compile(r"^approved_script\.md$"), "approved_script"),
    (re.compile(r"^CINEMATOGRAPHY-NOTES\.md$"), "cinematography_notes"),
    (re.compile(r"^(timing|word_timestamps|asr_words)\.json$"), "timing"),
    (re.compile(r"^asset_render_state\.json$"), "render_state"),
    (re.compile(r"^memory_profile\.json$"), "memory_profile"),
    (re.compile(r"^subtitles\.(srt|ass)$"), "subtitles"),
)


class PublishError(Exception):
    pass


# ---------------------------------------------------------------------------
# Generic helpers


def _now_utc():
    return _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _is_utc_timestamp(value):
    if not isinstance(value, str) or not UTS_UTC_RE.match(value):
        return False
    try:
        parsed = _dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return False
    return parsed.tzinfo is not None and parsed.utcoffset() == _dt.timedelta(0)


def _strict_json_loads(data, label):
    def pairs_hook(pairs):
        obj = {}
        for key, value in pairs:
            if key in obj:
                raise PublishError(f"{label}: duplicate JSON key {key!r}")
            obj[key] = value
        return obj

    def bad_constant(token):
        raise PublishError(f"{label}: invalid JSON constant {token}")

    try:
        text = data.decode("utf-8") if isinstance(data, bytes) else data
        return json.loads(text, object_pairs_hook=pairs_hook, parse_constant=bad_constant)
    except PublishError:
        raise
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise PublishError(f"{label}: malformed JSON ({exc})") from exc


def _safe_rel_path(path, *, allow_glob=False, label="path"):
    if not isinstance(path, str) or not path:
        raise PublishError(f"{label}: empty or non-string path")
    if any(ord(ch) < 32 for ch in path) or "\x7f" in path:
        raise PublishError(f"{label}: control characters not allowed")
    if "\\" in path or path.startswith("/") or ":" in path:
        raise PublishError(f"{label}: must be repo-relative POSIX path: {path!r}")
    if path.startswith("-"):
        raise PublishError(f"{label}: unsafe pathspec (leading '-'): {path!r}")
    if path.endswith("/"):
        raise PublishError(f"{label}: trailing slash not allowed: {path!r}")
    segments = path.split("/")
    for seg in segments:
        if seg in ("", ".", ".."):
            raise PublishError(f"{label}: traversal or empty segment: {path!r}")
        if not allow_glob and any(ch in seg for ch in "*?["):
            raise PublishError(f"{label}: wildcard not allowed: {path!r}")
        if allow_glob and any(ch in seg for ch in "{}"):
            raise PublishError(f"{label}: unsupported glob syntax: {path!r}")
    return path


def _glob_to_regex(pattern):
    _safe_rel_path(pattern, allow_glob=True, label="glob")
    out = ["^"]
    i = 0
    n = len(pattern)
    while i < n:
        ch = pattern[i]
        if ch == "*":
            if i + 1 < n and pattern[i + 1] == "*":
                i += 2
                if i < n and pattern[i] == "/":
                    i += 1
                    out.append("(?:.*/)?")
                else:
                    out.append(".*")
                continue
            out.append("[^/]*")
        elif ch == "?":
            out.append("[^/]")
        elif ch == "[":
            close = pattern.find("]", i + 1)
            if close == -1:
                out.append(r"\[")
            else:
                body = pattern[i + 1 : close]
                if body.startswith("!"):
                    body = "^" + body[1:]
                out.append("[" + body.replace("\\", r"\\") + "]")
                i = close
        else:
            out.append(re.escape(ch))
        i += 1
    out.append("$")
    return re.compile("".join(out))


def _is_allowlisted(rel, cfg):
    if not any(rx.match(rel) for rx in cfg["_include_rx"]):
        return False
    if any(rx.match(rel) for rx in cfg["_exclude_rx"]):
        return False
    return True


def _role_for(rel):
    for rx, role in ROLES:
        if rx.match(rel):
            return role
    return "artifact"


def _is_reparse(path):
    try:
        st = os.lstat(path)
    except OSError:
        return False
    if stat.S_ISLNK(st.st_mode):
        return True
    attrs = getattr(st, "st_file_attributes", 0)
    return bool(attrs & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400))


def _assert_no_reparse_components(repo, rel):
    cur = repo
    for seg in rel.split("/"):
        cur = cur / seg
        if os.path.lexists(cur) and _is_reparse(cur):
            raise PublishError(f"symlink/junction/reparse point rejected: {rel}")


def _check_within_repo(repo, path_abs, label):
    try:
        root = os.path.realpath(str(repo))
        target = os.path.realpath(str(path_abs))
        common = os.path.commonpath([root, target])
    except ValueError as exc:
        raise PublishError(f"{label}: path outside repository") from exc
    if os.path.normcase(common) != os.path.normcase(root):
        raise PublishError(f"{label}: path escapes repository root")


def _hash_bytes(data):
    return hashlib.sha256(data).hexdigest()


def _hash_file(path):
    h = hashlib.sha256()
    total = 0
    with open(path, "rb") as fh:
        while True:
            chunk = fh.read(65536)
            if not chunk:
                break
            h.update(chunk)
            total += len(chunk)
    return total, h.hexdigest()


def _secret_scan_bytes(rel, data):
    if not rel.lower().endswith(TEXT_SCAN_SUFFIXES):
        return
    text = data.decode("utf-8", "replace")
    for name, rx in SECRET_PATTERNS:
        if rx.search(text):
            raise PublishError(f"secret scan rejected {rel}: pattern {name} [REDACTED]")


def _secret_scan_file(rel, path):
    # Only text-like artifacts are scanned; never load large binaries into memory.
    if not rel.lower().endswith(TEXT_SCAN_SUFFIXES):
        return
    try:
        data = Path(path).read_bytes()
    except OSError as exc:
        raise PublishError(f"cannot read artifact {rel}: {exc}") from exc
    _secret_scan_bytes(rel, data)


def _atomic_write(path, data, *, prefix=".tmp"):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=prefix, dir=str(path.parent))
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


# ---------------------------------------------------------------------------
# Git helpers (argv lists, NUL-safe output)


def _run_git(repo, args, *, input_data=None, check=True):
    cmd = ["git", "-C", str(repo), "--literal-pathspecs", *args]
    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"
    try:
        proc = subprocess.run(
            cmd,
            input=input_data,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            env=env,
            timeout=GIT_TIMEOUT,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise PublishError(f"git failed to run: {exc}") from exc
    if check and proc.returncode != 0:
        err = proc.stderr.decode("utf-8", "replace").strip()
        raise PublishError(f"git {args[0]} failed: {err[:400]}")
    return proc


def _git_text(repo, args):
    return _run_git(repo, args).stdout.decode("utf-8", "surrogateescape").strip()


def _repo_root():
    cwd = Path(os.getcwd())
    try:
        out = _run_git(cwd, ["rev-parse", "--show-toplevel"]).stdout
    except PublishError as exc:
        raise PublishError("not inside a git repository") from exc
    text = out.decode("utf-8", "surrogateescape").strip()
    if not text:
        raise PublishError("not inside a git repository")
    root = Path(os.path.realpath(text))
    if not root.is_dir():
        raise PublishError("git repository root not found")
    return root


def _index_path(repo):
    return Path(
        _git_text(repo, ["rev-parse", "--path-format=absolute", "--git-path", "index"])
    )


def _common_dir(repo):
    return Path(
        _git_text(
            repo, ["rev-parse", "--path-format=absolute", "--git-common-dir"]
        )
    )


def _ls_files_stage(repo):
    proc = _run_git(repo, ["ls-files", "--stage", "-z"])
    entries = []
    for token in proc.stdout.split(b"\0"):
        if not token:
            continue
        try:
            meta, raw_path = token.split(b"\t", 1)
        except ValueError as exc:
            raise PublishError("unexpected git ls-files output") from exc
        parts = meta.decode("ascii").split()
        if len(parts) != 3:
            raise PublishError("unexpected git ls-files metadata")
        mode, sha, stage = parts
        path = raw_path.decode("utf-8", "surrogateescape")
        entries.append({"mode": mode, "sha": sha, "stage": stage, "path": path})
    return entries


def _hash_git_blob(repo, sha):
    cmd = ["git", "-C", str(repo), "cat-file", "blob", sha]
    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"
    try:
        proc = subprocess.Popen(
            cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env
        )
    except OSError as exc:
        raise PublishError(f"git cat-file failed to run: {exc}") from exc
    h = hashlib.sha256()
    total = 0
    try:
        while True:
            chunk = proc.stdout.read(65536)
            if not chunk:
                break
            h.update(chunk)
            total += len(chunk)
        stderr = proc.stderr.read()
        rc = proc.wait(timeout=GIT_TIMEOUT)
    finally:
        proc.stdout.close()
        proc.stderr.close()
    if rc != 0:
        err = stderr.decode("utf-8", "replace").strip()
        raise PublishError(f"git cat-file failed: {err[:300]}")
    return total, h.hexdigest()


def _hash_git_blobs(repo, shas):
    unique = sorted(set(shas))
    if not unique:
        return {}
    cmd = ["git", "-C", str(repo), "cat-file", "--batch"]
    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"
    try:
        proc = subprocess.Popen(
            cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, env=env,
        )
    except OSError as exc:
        raise PublishError(f"git cat-file failed to run: {exc}") from exc
    results = {}
    try:
        proc.stdin.write("".join(sha + "\n" for sha in unique).encode("ascii"))
        proc.stdin.close()
        for expected_sha in unique:
            header = proc.stdout.readline().decode("ascii", "replace").strip()
            if not header:
                raise PublishError(f"missing git object: {expected_sha}")
            parts = header.split()
            if len(parts) != 3 or parts[1] != "blob":
                raise PublishError(f"missing or non-blob git object: {expected_sha}")
            sha, _objtype, size_text = parts
            remaining = int(size_text)
            h = hashlib.sha256()
            total = 0
            while remaining > 0:
                chunk = proc.stdout.read(min(65536, remaining))
                if not chunk:
                    raise PublishError(f"truncated git object: {expected_sha}")
                h.update(chunk)
                total += len(chunk)
                remaining -= len(chunk)
            newline = proc.stdout.read(1)
            if newline != b"\n":
                raise PublishError(f"malformed git object stream: {expected_sha}")
            results[sha] = (total, h.hexdigest())
        proc.stdout.close()
        proc.stderr.read()
        rc = proc.wait(timeout=GIT_TIMEOUT)
    finally:
        for stream in (proc.stdout, proc.stderr):
            try:
                stream.close()
            except Exception:
                pass
    if rc != 0:
        raise PublishError("git cat-file --batch failed")
    for sha in unique:
        if sha not in results:
            raise PublishError(f"missing git blob: {sha}")
    return results


def _blob_sizes(repo, entries):
    shas = sorted(
        {
            e["sha"]
            for e in entries
            if e["stage"] == "0" and e["mode"] != "160000"
        }
    )
    if not shas:
        return {}
    data = ("\n".join(shas) + "\n").encode("ascii")
    proc = _run_git(
        repo,
        ["cat-file", "--batch-check=%(objectname) %(objecttype) %(objectsize)"],
        input_data=data,
    )
    sizes = {}
    for line in proc.stdout.decode("ascii", "replace").splitlines():
        parts = line.split()
        if len(parts) != 3:
            continue
        sha, objtype, size = parts
        if objtype != "blob":
            raise PublishError(f"non-blob object in index: {sha}")
        sizes[sha] = int(size)
    for sha in shas:
        if sha not in sizes:
            raise PublishError(f"missing index blob: {sha}")
    return sizes


def _total_index_bytes(repo, entries):
    sizes = _blob_sizes(repo, entries)
    total = 0
    for entry in entries:
        if entry["stage"] != "0":
            continue
        if entry["mode"] == "160000":
            continue
        total += sizes[entry["sha"]]
    return total


def _verify_remotes(repo):
    proc = _run_git(repo, ["remote", "-v"], check=False)
    if proc.returncode != 0:
        raise PublishError("could not inspect git remotes")
    urls_by_remote = {}
    for line in proc.stdout.decode("utf-8", "replace").splitlines():
        if not line.strip():
            continue
        name, _, rest = line.partition("\t")
        url, _, direction = rest.rpartition(" ")
        name = name.strip()
        url = url.strip()
        if not name or not url:
            continue
        urls_by_remote.setdefault(name, []).append(url)
    if not urls_by_remote:
        raise PublishError("no git remote configured; expected origin at allowed repository")
    for name, urls in urls_by_remote.items():
        if not urls:
            raise PublishError(f"remote {name!r}: no URLs configured")
        for url in urls:
            if not any(rx.match(url) for rx in ALLOWED_REMOTE_RES):
                raise PublishError(
                    f"remote {name!r} points outside allowed repository: {url}"
                )
    return urls_by_remote


# ---------------------------------------------------------------------------
# Policy / schema validation


def load_policy(repo):
    policy_path = Path(repo) / POLICY_REL
    if _is_reparse(policy_path) or not policy_path.is_file():
        raise PublishError(f"missing or unreadable policy: {POLICY_REL}")
    _check_within_repo(repo, policy_path, POLICY_REL)
    data = _strict_json_loads(policy_path.read_bytes(), POLICY_REL)
    if not isinstance(data, dict):
        raise PublishError(f"{POLICY_REL}: policy must be a JSON object")
    if data.get("schema") != POLICY_SCHEMA:
        raise PublishError(
            f"{POLICY_REL}: schema must be {POLICY_SCHEMA}"
        )
    allowed_top = {"schema", "series", "caps"}
    unknown = set(data) - allowed_top
    if unknown:
        raise PublishError(f"{POLICY_REL}: unknown policy keys: {sorted(unknown)}")
    caps = dict(DEFAULT_CAPS)
    raw_caps = data.get("caps")
    if raw_caps is not None:
        if not isinstance(raw_caps, dict):
            raise PublishError(f"{POLICY_REL}: caps must be an object")
        extra_caps = set(raw_caps) - set(DEFAULT_CAPS)
        if extra_caps:
            raise PublishError(f"{POLICY_REL}: unknown cap keys: {sorted(extra_caps)}")
        for key, val in raw_caps.items():
            if isinstance(val, bool) or not isinstance(val, int) or val < 0:
                raise PublishError(f"{POLICY_REL}: cap {key} must be a non-negative integer")
            caps[key] = val
    raw_series = data.get("series")
    if not isinstance(raw_series, dict) or not raw_series:
        raise PublishError(f"{POLICY_REL}: series must be a non-empty object")
    series = {}
    for sid, raw in raw_series.items():
        if not isinstance(sid, str) or not SERIES_ID_RE.match(sid):
            raise PublishError(f"{POLICY_REL}: invalid series id {sid!r}")
        if not isinstance(raw, dict):
            raise PublishError(f"{POLICY_REL}: series {sid} must be an object")
        if set(raw) != {"run_root", "include", "exclude"}:
            raise PublishError(
                f"{POLICY_REL}: series {sid} must have run_root, include, exclude"
            )
        run_root = _safe_rel_path(raw["run_root"], label=f"series {sid} run_root")
        parent = posixpath.dirname(run_root)
        if not parent:
            raise PublishError(
                f"{POLICY_REL}: series {sid} run_root must be nested under a runs directory"
            )
        include = raw["include"]
        exclude = raw["exclude"]
        for field, values in (("include", include), ("exclude", exclude)):
            if not isinstance(values, list):
                raise PublishError(f"{POLICY_REL}: series {sid} {field} must be a list")
            if field == "include" and not values:
                raise PublishError(f"{POLICY_REL}: series {sid} include must be non-empty")
            for pat in values:
                if not isinstance(pat, str):
                    raise PublishError(f"{POLICY_REL}: series {sid} {field} globs must be strings")
        cfg = {
            "run_root": run_root,
            "include": list(include),
            "exclude": list(exclude),
            "_include_rx": [_glob_to_regex(p) for p in include],
            "_exclude_rx": [_glob_to_regex(p) for p in exclude],
        }
        series[sid] = cfg
    roots = [(sid, cfg["run_root"]) for sid, cfg in series.items()]
    for i in range(len(roots)):
        for j in range(i + 1, len(roots)):
            sid_a, root_a = roots[i]
            sid_b, root_b = roots[j]
            if (
                root_a == root_b
                or root_a.startswith(root_b + "/")
                or root_b.startswith(root_a + "/")
            ):
                raise PublishError(
                    f"{POLICY_REL}: overlapping series run_root for {sid_a} and {sid_b}"
                )
    return {"schema": POLICY_SCHEMA, "caps": caps, "series": series}


def _validate_artifact_entry(entry, label):
    if not isinstance(entry, dict) or set(entry) != {"path", "role", "bytes", "sha256"}:
        raise PublishError(f"{label}: malformed artifact entry (need path, role, bytes, sha256)")
    _safe_rel_path(entry["path"], label=f"{label} path")
    if not isinstance(entry["role"], str) or not entry["role"].strip():
        raise PublishError(f"{label}: artifact role must be non-empty string")
    if isinstance(entry["bytes"], bool) or not isinstance(entry["bytes"], int) or entry["bytes"] < 0:
        raise PublishError(f"{label}: artifact bytes must be non-negative integer")
    if not isinstance(entry["sha256"], str) or not SHA256_RE.match(entry["sha256"]):
        raise PublishError(f"{label}: artifact sha256 must be 64 lowercase hex")


def validate_manifest_obj(data, sid, cfg, label="manifest"):
    if not isinstance(data, dict):
        raise PublishError(f"{label}: must be a JSON object")
    required = {
        "schema",
        "series_id",
        "run_id",
        "run_path",
        "status",
        "acceptance_scope",
        "promoted_at",
        "source_commit",
        "supersedes",
        "reviewed_by",
        "review",
        "artifacts",
    }
    if set(data) != required:
        missing = sorted(required - set(data))
        extra = sorted(set(data) - required)
        raise PublishError(f"{label}: manifest keys mismatch (missing={missing}, extra={extra})")
    if data["schema"] != MANIFEST_SCHEMA:
        raise PublishError(f"{label}: schema must be {MANIFEST_SCHEMA}")
    if data["series_id"] != sid:
        raise PublishError(f"{label}: series_id mismatch (expected {sid})")
    if not isinstance(data["run_id"], str) or not SERIES_ID_RE.match(data["run_id"]):
        raise PublishError(f"{label}: invalid run_id")
    expected_run_path = posixpath.join(cfg["run_root"], data["run_id"])
    if data["run_path"] != expected_run_path:
        raise PublishError(
            f"{label}: run_path must equal {expected_run_path}"
        )
    _safe_rel_path(data["run_path"], label=f"{label} run_path")
    if data["status"] != "accepted":
        raise PublishError(f"{label}: status must be 'accepted'")
    if data["acceptance_scope"] not in ACCEEPTANCE_SCOPES:
        raise PublishError(f"{label}: acceptance_scope must be benchmark or full_master")
    if not _is_utc_timestamp(data["promoted_at"]):
        raise PublishError(f"{label}: promoted_at must be UTC ISO timestamp")
    if not isinstance(data["source_commit"], str) or not COMMIT_RE.match(data["source_commit"]):
        raise PublishError(f"{label}: source_commit must be full commit SHA")
    if data["supersedes"] is not None:
        if not isinstance(data["supersedes"], str) or not SERIES_ID_RE.match(data["supersedes"]):
            raise PublishError(f"{label}: supersedes must be null or run_id")
    if not isinstance(data["reviewed_by"], str) or not data["reviewed_by"].strip():
        raise PublishError(f"{label}: reviewed_by must be non-empty string")
    review = data["review"]
    if not isinstance(review, dict) or set(review) != {"path", "sha256"}:
        raise PublishError(f"{label}: review must have path and sha256")
    expected_review = posixpath.join(data["run_path"], RECEIPT_REL)
    if review["path"] != expected_review:
        raise PublishError(f"{label}: review.path must equal {expected_review}")
    _safe_rel_path(review["path"], label=f"{label} review.path")
    if not isinstance(review["sha256"], str) or not SHA256_RE.match(review["sha256"]):
        raise PublishError(f"{label}: review.sha256 must be 64 lowercase hex")
    artifacts = data["artifacts"]
    if not isinstance(artifacts, list):
        raise PublishError(f"{label}: artifacts must be a list")
    paths = []
    seen_paths = set()
    seen_case = {}
    for idx, art in enumerate(artifacts):
        _validate_artifact_entry(art, f"{label} artifacts[{idx}]")
        p = art["path"]
        if not p.startswith(data["run_path"] + "/"):
            raise PublishError(f"{label}: artifact outside run_path: {p}")
        if p == review["path"]:
            raise PublishError(f"{label}: review receipt must not be listed as artifact")
        if p in seen_paths:
            raise PublishError(f"{label}: duplicate artifact entries")
        seen_paths.add(p)
        paths.append(p)
        key = p.casefold()
        if key in seen_case:
            raise PublishError(
                f"{label}: case-insensitive collision between {seen_case[key]} and {p}"
            )
        seen_case[key] = p
    if paths != sorted(paths):
        raise PublishError(f"{label}: artifacts must be sorted by path with no duplicates")
    for p in paths:
        rel = p[len(data["run_path"]) + 1 :]
        if not _is_allowlisted(rel, cfg):
            raise PublishError(f"{label}: artifact not allowlisted by policy: {p}")
    rkey = review["path"].casefold()
    if rkey in seen_case:
        raise PublishError(f"{label}: case collision with review receipt path")
    rel_review = review["path"][len(data["run_path"]) + 1 :]
    if not _is_allowlisted(rel_review, cfg):
        raise PublishError(f"{label}: review receipt not allowlisted by policy")
    return data


def _validate_receipt_obj(data, expected, label="review receipt"):
    if not isinstance(data, dict):
        raise PublishError(f"{label}: must be a JSON object")
    allowed = {
        "schema",
        "series_id",
        "run_id",
        "acceptance_scope",
        "verdict",
        "reviewer",
        "reviewed_at",
        "artifacts",
        "critical_defects",
        "notes",
    }
    required = allowed - {"notes"}
    if not required.issubset(data) or set(data) - allowed:
        raise PublishError(f"{label}: malformed keys")
    if data["schema"] != RECEIPT_SCHEMA:
        raise PublishError(f"{label}: schema must be {RECEIPT_SCHEMA}")
    if data["series_id"] != expected["series_id"]:
        raise PublishError(f"{label}: series_id does not match")
    if data["run_id"] != expected["run_id"]:
        raise PublishError(f"{label}: run_id does not match")
    if data["acceptance_scope"] not in ACCEEPTANCE_SCOPES:
        raise PublishError(f"{label}: invalid acceptance_scope")
    if expected.get("acceptance_scope") is not None and data["acceptance_scope"] != expected["acceptance_scope"]:
        raise PublishError(f"{label}: acceptance_scope does not match request")
    if data["verdict"] != "accepted":
        raise PublishError(f"{label}: verdict is not accepted ({data['verdict']!r})")
    if not isinstance(data["reviewer"], str) or not data["reviewer"].strip():
        raise PublishError(f"{label}: missing reviewer")
    if expected.get("reviewer") and data["reviewer"].strip() != expected["reviewer"]:
        raise PublishError(f"{label}: reviewer does not match --reviewed-by")
    if not _is_utc_timestamp(data["reviewed_at"]):
        raise PublishError(f"{label}: reviewed_at must be UTC ISO timestamp")
    defects = data["critical_defects"]
    if not isinstance(defects, list):
        raise PublishError(f"{label}: critical_defects must be a list")
    if defects:
        raise PublishError(f"{label}: unresolved critical_defects ({len(defects)})")
    if "notes" in data and not isinstance(data["notes"], str):
        raise PublishError(f"{label}: notes must be a string")
    receipt_artifacts = data["artifacts"]
    if not isinstance(receipt_artifacts, list):
        raise PublishError(f"{label}: artifacts must be a list")
    pairs = []
    seen = set()
    for idx, item in enumerate(receipt_artifacts):
        if not isinstance(item, dict) or set(item) != {"path", "sha256"}:
            raise PublishError(f"{label}: artifacts[{idx}] must have path and sha256")
        _safe_rel_path(item["path"], label=f"{label} artifacts[{idx}].path")
        if not isinstance(item["sha256"], str) or not SHA256_RE.match(item["sha256"]):
            raise PublishError(f"{label}: artifacts[{idx}].sha256 invalid")
        if item["path"] in seen:
            raise PublishError(f"{label}: duplicate artifact path {item['path']}")
        seen.add(item["path"])
        pairs.append((item["path"], item["sha256"]))
    if pairs != sorted(pairs):
        raise PublishError(f"{label}: artifacts must be sorted by path")
    expected_pairs = [(a["path"], a["sha256"]) for a in expected["artifacts"]]
    if pairs != expected_pairs:
        missing = sorted(set(p for p, _ in expected_pairs) - set(p for p, _ in pairs))
        extra = sorted(set(p for p, _ in pairs) - set(p for p, _ in expected_pairs))
        mismatch = sorted(
            p for (p, h), (p2, h2) in zip(pairs, expected_pairs) if p == p2 and h != h2
        )
        raise PublishError(
            f"{label}: stale or forged receipt; artifacts mismatch "
            f"(missing={missing[:3]}, extra={extra[:3]}, hash_mismatch={mismatch[:3]})"
        )
    return data


# ---------------------------------------------------------------------------
# Publish preflight


def _scan_run_artifacts(repo, run_rel, cfg):
    run_abs = Path(repo) / run_rel
    if not os.path.lexists(run_abs):
        raise PublishError(f"run directory not found: {run_rel}")
    _assert_no_reparse_components(repo, run_rel)
    if _is_reparse(run_abs) or not run_abs.is_dir():
        raise PublishError(f"run path must be a regular directory: {run_rel}")
    artifacts = []
    seen_case = {}
    stack = [run_abs]
    while stack:
        current = stack.pop()
        try:
            entries = list(os.scandir(current))
        except OSError as exc:
            raise PublishError(f"cannot read run directory {run_rel}: {exc}") from exc
        for entry in entries:
            full = Path(entry.path)
            if _is_reparse(full):
                rel_display = full.relative_to(run_abs).as_posix()
                raise PublishError(
                    f"symlink/junction/reparse point rejected: {run_rel}/{rel_display}"
                )
            if entry.is_dir(follow_symlinks=False):
                stack.append(full)
            elif entry.is_file(follow_symlinks=False):
                rel = full.relative_to(run_abs).as_posix()
                if not _is_allowlisted(rel, cfg):
                    continue
                if rel == RECEIPT_REL:
                    continue
                _safe_rel_path(rel, label="artifact path")
                key = rel.casefold()
                if key in seen_case:
                    raise PublishError(
                        f"case-insensitive path collision: {seen_case[key]} and {rel}"
                    )
                seen_case[key] = rel
                size, digest = _hash_file(full)
                repo_rel = posixpath.join(run_rel, rel)
                artifacts.append(
                    {
                        "path": repo_rel,
                        "rel": rel,
                        "role": _role_for(rel),
                        "bytes": size,
                        "sha256": digest,
                        "disk_path": full,
                    }
                )
            else:
                rel_display = full.relative_to(run_abs).as_posix()
                raise PublishError(
                    f"unsupported file type in run: {run_rel}/{rel_display}"
                )
    artifacts.sort(key=lambda a: a["path"])
    return artifacts


def _read_receipt_and_validate(repo, run_rel, expected, artifacts):
    receipt_rel_repo = posixpath.join(run_rel, RECEIPT_REL)
    disk_path = Path(repo) / receipt_rel_repo
    if _is_reparse(disk_path) or not disk_path.is_file():
        raise PublishError(
            f"missing independent review receipt: {receipt_rel_repo}"
        )
    _check_within_repo(repo, disk_path, receipt_rel_repo)
    receipt_bytes = disk_path.read_bytes()
    receipt_sha = _hash_bytes(receipt_bytes)
    try:
        data = _strict_json_loads(receipt_bytes, receipt_rel_repo)
    except PublishError as exc:
        raise PublishError(f"malformed review receipt: {exc}") from exc
    payload = dict(expected)
    payload["artifacts"] = [
        {"path": a["path"], "sha256": a["sha256"]} for a in artifacts
    ]
    # Receipt must not list itself; artifacts already excludes receipt.
    if any(a["path"] == receipt_rel_repo for a in artifacts):
        raise PublishError("review receipt must not be listed as artifact")
    _validate_receipt_obj(data, payload)
    _secret_scan_bytes(RECEIPT_REL, receipt_bytes)
    return data, receipt_bytes, receipt_sha


def _serialize_manifest(manifest):
    return (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode("utf-8")


def _load_existing_manifest(repo, sid, cfg):
    mp = Path(repo) / "deliverables" / sid / "manifest.json"
    if not os.path.lexists(mp):
        return None, None
    _assert_no_reparse_components(repo, f"deliverables/{sid}/manifest.json")
    if _is_reparse(mp) or not mp.is_file():
        raise PublishError(f"malformed manifest path: deliverables/{sid}/manifest.json")
    raw = mp.read_bytes()
    data = _strict_json_loads(raw, f"deliverables/{sid}/manifest.json")
    validate_manifest_obj(data, sid, cfg, label=f"deliverables/{sid}/manifest.json")
    return data, raw


def _check_caps_bytes(caps, artifacts, review_bytes):
    total_series = review_bytes
    for art in artifacts:
        size = art["bytes"]
        if size > caps["per_file_bytes"]:
            raise PublishError(
                f"per-file cap exceeded: {art['path']} is {size} bytes "
                f"(cap {caps['per_file_bytes']})"
            )
        total_series += size
    if total_series > caps["per_series_bytes"]:
        raise PublishError(
            f"per-series cap exceeded: {total_series} bytes (cap {caps['per_series_bytes']})"
        )
    return total_series


def _preflight_publish(repo, args, *, head_sha=None, checked_clean=False):
    policy = load_policy(repo)
    sid = args.series
    if sid not in policy["series"]:
        raise PublishError(f"series not configured in policy: {sid}")
    cfg = policy["series"][sid]
    if args.status != "accepted":
        raise PublishError("--status must be 'accepted'; acceptance requires review receipt")
    reviewer = (args.reviewed_by or "").strip()
    if not reviewer:
        raise PublishError("--reviewed-by is required and must be non-empty")
    if args.push and not args.commit:
        raise PublishError("--push requires --commit")
    remotes = _verify_remotes(repo)
    if args.push:
        if "origin" not in remotes:
            raise PublishError("origin remote is required for --push")
        branch_proc = _run_git(repo, ["symbolic-ref", "--quiet", "--short", "HEAD"], check=False)
        if branch_proc.returncode != 0 or not branch_proc.stdout.strip():
            raise PublishError("detached HEAD is not allowed with --push")

    run_rel = _safe_rel_path(args.run, label="--run")
    if posixpath.dirname(run_rel) != cfg["run_root"]:
        raise PublishError(
            f"--run must be a direct child of series run_root {cfg['run_root']}"
        )
    run_id = posixpath.basename(run_rel)
    if not SERIES_ID_RE.match(run_id):
        raise PublishError(f"invalid run id: {run_id!r}")
    _check_within_repo(repo, Path(repo) / run_rel, "--run")

    if not checked_clean:
        status = _run_git(repo, ["status", "--porcelain=v1", "-z"]).stdout
        if status:
            dirty = status.split(b"\0")[:5]
            preview = ", ".join(p.decode("utf-8", "replace") for p in dirty if p)
            raise PublishError(
                f"worktree must be clean (staged/unstaged/untracked changes rejected): {preview}"
            )
        head_sha = _git_text(repo, ["rev-parse", "--verify", "HEAD"])
    if not head_sha or not COMMIT_RE.match(head_sha):
        raise PublishError("could not resolve full HEAD commit SHA")

    artifacts = _scan_run_artifacts(repo, run_rel, cfg)
    for art in artifacts:
        if art["bytes"] > policy["caps"]["per_file_bytes"]:
            raise PublishError(
                f"per-file cap exceeded: {art['path']} is {art['bytes']} bytes "
                f"(cap {policy['caps']['per_file_bytes']})"
            )
        _secret_scan_file(art["rel"], art["disk_path"])

    expected = {
        "series_id": sid,
        "run_id": run_id,
        "acceptance_scope": args.acceptance_scope,
        "reviewer": reviewer,
        "artifacts": [
            {"path": a["path"], "sha256": a["sha256"]} for a in artifacts
        ],
        "run_path": run_rel,
    }
    receipt_data, receipt_bytes, receipt_sha = _read_receipt_and_validate(
        repo, run_rel, expected, artifacts
    )
    scope = receipt_data["acceptance_scope"]
    _check_caps_bytes(policy["caps"], artifacts, len(receipt_bytes))

    # Existing managed state must be consistent; target series may be absent on first publish.
    index_entries = _ls_files_stage(repo)
    index_sizes = _blob_sizes(repo, index_entries)
    check_errors = run_check(
        repo,
        allow_absent_series={sid},
        _entries=index_entries,
        _sizes=index_sizes,
    )
    if check_errors:
        raise PublishError(
            "existing inventory check failed: " + "; ".join(check_errors[:5])
        )

    old_manifest, old_manifest_bytes = _load_existing_manifest(repo, sid, cfg)
    review_rel_repo = posixpath.join(run_rel, RECEIPT_REL)
    new_artifacts = [
        {
            "path": a["path"],
            "role": a["role"],
            "bytes": a["bytes"],
            "sha256": a["sha256"],
        }
        for a in artifacts
    ]
    review_block = {"path": review_rel_repo, "sha256": receipt_sha}
    manifest_rel = f"deliverables/{sid}/manifest.json"
    new_stage_paths = sorted(
        {a["path"] for a in new_artifacts} | {review_rel_repo, manifest_rel}
    )
    old_stage_paths = set()
    old_run_id = None
    if old_manifest is not None:
        old_run_id = old_manifest["run_id"]
        old_stage_paths = {a["path"] for a in old_manifest["artifacts"]}
        old_stage_paths.add(old_manifest["review"]["path"])
    remove_paths = sorted(old_stage_paths - set(new_stage_paths))

    action = "publish" if old_manifest is None else "update"
    if old_manifest is not None:
        same_run = old_manifest["run_path"] == run_rel
        same_content = (
            same_run
            and old_manifest["artifacts"] == new_artifacts
            and old_manifest["review"] == review_block
            and old_manifest["reviewed_by"] == reviewer
            and old_manifest["acceptance_scope"] == scope
            and old_manifest["status"] == "accepted"
            and old_manifest["series_id"] == sid
        )
        if same_content:
            action = "no-op"
    if action == "no-op":
        manifest = old_manifest
        manifest_bytes = old_manifest_bytes
    else:
        manifest = {
            "schema": MANIFEST_SCHEMA,
            "series_id": sid,
            "run_id": run_id,
            "run_path": run_rel,
            "status": "accepted",
            "acceptance_scope": scope,
            "promoted_at": _now_utc(),
            "source_commit": head_sha,
            "supersedes": old_run_id if old_manifest is not None else None,
            "reviewed_by": reviewer,
            "review": review_block,
            "artifacts": new_artifacts,
        }
        validate_manifest_obj(manifest, sid, cfg, label="new manifest")
        manifest_bytes = _serialize_manifest(manifest)

    # Prospective tracked-index cap (actual bytes rechecked after staging).
    total_now = _total_from_entries(index_entries, index_sizes)
    removed_size = 0
    added_size = 0
    if action != "no-op":
        old_replaced = set(old_stage_paths) | {manifest_rel}
        for e in index_entries:
            if e["stage"] != "0":
                continue
            if e["path"] in old_replaced:
                removed_size += index_sizes.get(e["sha"], 0)
        added_size = (
            sum(a["bytes"] for a in new_artifacts)
            + len(receipt_bytes)
            + len(manifest_bytes)
        )
    prospective_total = total_now - removed_size + added_size
    if action != "no-op" and prospective_total > policy["caps"]["total_index_bytes"]:
        raise PublishError(
            f"total tracked index cap exceeded: prospective {prospective_total} bytes "
            f"(cap {policy['caps']['total_index_bytes']})"
        )

    return {
        "repo": repo,
        "policy": policy,
        "sid": sid,
        "cfg": cfg,
        "run_rel": run_rel,
        "run_id": run_id,
        "scope": scope,
        "reviewer": reviewer,
        "head_sha": head_sha,
        "artifacts": artifacts,
        "new_artifacts": new_artifacts,
        "receipt_bytes": receipt_bytes,
        "receipt_sha": receipt_sha,
        "review_rel_repo": review_rel_repo,
        "manifest_rel": manifest_rel,
        "manifest": manifest,
        "manifest_bytes": manifest_bytes,
        "old_manifest": old_manifest,
        "old_manifest_bytes": old_manifest_bytes,
        "old_stage_paths": old_stage_paths,
        "new_stage_paths": new_stage_paths,
        "remove_paths": remove_paths,
        "action": action,
        "prospective_total": prospective_total,
        "caps": policy["caps"],
    }


# ---------------------------------------------------------------------------
# Check


def _total_from_entries(entries, sizes):
    total = 0
    for entry in entries:
        if entry["stage"] == "0" and entry["mode"] != "160000":
            total += sizes[entry["sha"]]
    return total


def _check_manifest_state(repo, policy, sid, manifest, mp_rel, index_by_path, errors, blob_cache=None):
    cfg = policy["series"][sid]
    run_path = manifest["run_path"]
    # Verify manifest blob in index matches disk manifest.
    entry = index_by_path.get(mp_rel)
    if entry is None:
        errors.append(f"series {sid}: manifest not tracked in index: {mp_rel}")
    else:
        if entry["mode"] == "120000":
            errors.append(f"series {sid}: manifest is a symlink in index: {mp_rel}")
        else:
            try:
                blob_bytes, blob_sha = _hash_git_blob(repo, entry["sha"])
                disk_bytes = (Path(repo) / mp_rel).read_bytes()
                if blob_bytes != len(disk_bytes) or blob_sha != _hash_bytes(disk_bytes):
                    errors.append(
                        f"series {sid}: manifest index blob differs from worktree: {mp_rel}"
                    )
            except (PublishError, OSError) as exc:
                errors.append(f"series {sid}: cannot verify manifest index blob: {exc}")

    series_bytes = 0
    needed_shas = []
    artifact_paths = {a["path"] for a in manifest["artifacts"]}
    for pth, idx in index_by_path.items():
        if pth in artifact_paths or pth == manifest["review"]["path"]:
            if idx["mode"] in ("100644", "100755") and idx["sha"] not in needed_shas:
                needed_shas.append(idx["sha"])
    blob_hashes = blob_cache if blob_cache is not None else {}
    missing_shas = [sha for sha in needed_shas if sha not in blob_hashes]
    try:
        if missing_shas:
            blob_hashes.update(_hash_git_blobs(repo, missing_shas))
    except PublishError as exc:
        errors.append(f"series {sid}: cannot read index blobs: {exc}")
        blob_hashes = dict(blob_hashes)
    for art in manifest["artifacts"]:
        rel_path = art["path"]
        disk_path = Path(repo) / rel_path
        try:
            _assert_no_reparse_components(repo, rel_path)
            if _is_reparse(disk_path):
                errors.append(f"artifact is symlink/reparse point: {rel_path}")
                continue
            if not disk_path.is_file():
                errors.append(f"missing artifact on disk: {rel_path}")
                continue
            size, digest = _hash_file(disk_path)
            if size != art["bytes"] or digest != art["sha256"]:
                errors.append(
                    f"artifact disk size/hash mismatch: {rel_path} "
                    f"(disk {size}/{digest[:12]} vs manifest {art['bytes']}/{art['sha256'][:12]})"
                )
            _secret_scan_file(rel_path[len(run_path) + 1 :], disk_path)
        except (PublishError, OSError) as exc:
            errors.append(f"artifact disk check failed: {rel_path}: {exc}")
        idx = index_by_path.get(rel_path)
        if idx is None:
            errors.append(f"missing artifact in index: {rel_path}")
        elif idx["mode"] not in ("100644", "100755"):
            errors.append(f"artifact has unsafe index mode {idx['mode']}: {rel_path}")
        else:
            if idx["sha"] not in blob_hashes:
                errors.append(f"artifact index blob unreadable: {rel_path}")
            else:
                blob_bytes, blob_sha = blob_hashes[idx["sha"]]
                if blob_bytes != art["bytes"] or blob_sha != art["sha256"]:
                    errors.append(
                        f"artifact index hash/size mismatch: {rel_path} "
                        f"(index {blob_bytes}/{blob_sha[:12]} vs manifest {art['bytes']}/{art['sha256'][:12]})"
                    )
        if art["bytes"] > policy["caps"]["per_file_bytes"]:
            errors.append(
                f"per-file cap exceeded: {rel_path} ({art['bytes']} > {policy['caps']['per_file_bytes']})"
            )
        series_bytes += art["bytes"]

    # Receipt validation + disk/index hash binding.
    review = manifest["review"]
    review_path = review["path"]
    disk_receipt = Path(repo) / review_path
    receipt_bytes = None
    try:
        _assert_no_reparse_components(repo, review_path)
        if _is_reparse(disk_receipt) or not disk_receipt.is_file():
            errors.append(f"missing review receipt on disk: {review_path}")
        else:
            receipt_bytes = disk_receipt.read_bytes()
            if len(receipt_bytes) and _hash_bytes(receipt_bytes) != review["sha256"]:
                errors.append(f"review receipt sha256 mismatch vs manifest: {review_path}")
            series_bytes += len(receipt_bytes)
            _secret_scan_bytes(RECEIPT_REL, receipt_bytes)
            idx = index_by_path.get(review_path)
            if idx is None:
                errors.append(f"missing review receipt in index: {review_path}")
            elif idx["mode"] not in ("100644", "100755"):
                errors.append(f"review receipt has unsafe index mode: {review_path}")
            else:
                if idx["sha"] not in blob_hashes:
                    errors.append(f"review receipt index blob unreadable: {review_path}")
                else:
                    blob_bytes, blob_sha = blob_hashes[idx["sha"]]
                    if blob_bytes != len(receipt_bytes) or blob_sha != review["sha256"]:
                        errors.append(f"review receipt index blob mismatch: {review_path}")
            receipt_obj = _strict_json_loads(receipt_bytes, review_path)
            expected = {
                "series_id": manifest["series_id"],
                "run_id": manifest["run_id"],
                "acceptance_scope": manifest["acceptance_scope"],
                "reviewer": manifest["reviewed_by"],
                "artifacts": manifest["artifacts"],
            }
            _validate_receipt_obj(receipt_obj, expected, label=review_path)
    except (PublishError, OSError) as exc:
        errors.append(f"review receipt invalid: {review_path}: {exc}")
    if series_bytes > policy["caps"]["per_series_bytes"]:
        errors.append(
            f"per-series cap exceeded for {sid}: {series_bytes} > {policy['caps']['per_series_bytes']}"
        )


def run_check(repo, *, allow_absent_series=None, _entries=None, _sizes=None, _hashes=None):
    allow_absent_series = set(allow_absent_series or ())
    errors = []
    try:
        policy = load_policy(repo)
    except PublishError as exc:
        return [str(exc)]
    try:
        entries = _entries if _entries is not None else _ls_files_stage(repo)
    except PublishError as exc:
        return [str(exc)]
    for e in entries:
        if e["stage"] != "0":
            errors.append(f"unmerged conflict in index: {e['path']}")
    stage0 = [e for e in entries if e["stage"] == "0"]
    index_by_path = {}
    dup_paths = set()
    for e in stage0:
        if e["path"] in index_by_path:
            dup_paths.add(e["path"])
        index_by_path[e["path"]] = e
    for p in sorted(dup_paths):
        errors.append(f"duplicate index entry: {p}")

    runs_parents = sorted({posixpath.dirname(c["run_root"]) for c in policy["series"].values()})

    def under_runs(path):
        return any(path == d or path.startswith(d + "/") for d in runs_parents)

    # Any manifest under deliverables/<sid>/manifest.json must belong to policy.
    manifest_paths = [
        p
        for p in index_by_path
        if re.fullmatch(r"deliverables/[^/]+/manifest\.json", p)
    ]
    for mp in manifest_paths:
        msid = mp.split("/")[1]
        if msid not in policy["series"]:
            errors.append(f"manifest for unconfigured series: {mp}")

    loaded = {}
    for sid, cfg in policy["series"].items():
        mp_rel = f"deliverables/{sid}/manifest.json"
        mp = Path(repo) / mp_rel
        if not os.path.lexists(mp):
            if sid not in allow_absent_series:
                errors.append(f"series {sid}: absent manifest at {mp_rel}")
            continue
        try:
            _assert_no_reparse_components(repo, mp_rel)
            if _is_reparse(mp) or not mp.is_file():
                errors.append(f"series {sid}: malformed manifest path: {mp_rel}")
                continue
            raw = mp.read_bytes()
            data = _strict_json_loads(raw, mp_rel)
            validate_manifest_obj(data, sid, cfg, label=mp_rel)
            loaded[sid] = data
            _check_manifest_state(
                repo, policy, sid, data, mp_rel, index_by_path, errors, blob_cache=_hashes
            )
        except (PublishError, OSError) as exc:
            errors.append(f"series {sid}: {mp_rel}: {exc}")

    allowed = set()
    for sid, manifest in loaded.items():
        for art in manifest["artifacts"]:
            allowed.add(art["path"])
        allowed.add(manifest["review"]["path"])

    tracked_run_paths = sorted(p for p in index_by_path if under_runs(p))
    for p in tracked_run_paths:
        e = index_by_path[p]
        try:
            _safe_rel_path(p, label="indexed run path")
        except PublishError as exc:
            errors.append(str(exc))
            continue
        if e["mode"] == "120000":
            errors.append(f"symlink in index under runs directory: {p}")
        if p not in allowed:
            errors.append(f"stale or unallowlisted tracked run path: {p}")
        if not (Path(repo) / p).exists():
            errors.append(f"missing tracked run file on disk: {p}")

    case_map = {}
    for p in sorted(set(tracked_run_paths) | allowed):
        key = p.casefold()
        if key in case_map and case_map[key] != p:
            errors.append(f"case-insensitive path collision: {case_map[key]} and {p}")
        else:
            case_map[key] = p

    try:
        sizes = _sizes if _sizes is not None else _blob_sizes(repo, entries)
        total = _total_from_entries(entries, sizes)
        if total > policy["caps"]["total_index_bytes"]:
            errors.append(
                f"total tracked index cap exceeded: {total} > {policy['caps']['total_index_bytes']}"
            )
    except PublishError as exc:
        errors.append(f"total index size check failed: {exc}")

    return errors


# ---------------------------------------------------------------------------
# Publish transaction


def _acquire_lock(repo):
    common = _common_dir(repo)
    lock_path = common / LOCK_NAME
    for _ in range(2):
        try:
            fd = os.open(lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
        except FileExistsError:
            try:
                age = time.time() - lock_path.stat().st_mtime
            except OSError:
                age = 0
            if age > LOCK_STALE_SECONDS:
                try:
                    lock_path.unlink()
                except OSError:
                    pass
                continue
            raise PublishError(
                f"publish lock is held: {lock_path} (remove only if no publisher is running)"
            )
        payload = {
            "pid": os.getpid(),
            "host": socket.gethostname(),
            "created_at": _now_utc(),
        }
        with os.fdopen(fd, "wb") as fh:
            fh.write(json.dumps(payload).encode("utf-8"))
        return lock_path
    raise PublishError(f"could not acquire publish lock: {lock_path}")


def _release_lock(lock_path):
    try:
        os.unlink(lock_path)
    except OSError:
        pass


def _stage_paths(repo, paths, *, add):
    unique = sorted(set(paths))
    for i in range(0, len(unique), 100):
        chunk = unique[i : i + 100]
        if add:
            _run_git(repo, ["add", "-f", "--", *chunk])
        else:
            _run_git(repo, ["rm", "--cached", "-q", "--", *chunk])


def _report_from_plan(plan, *, status, errors=None):
    return {
        "schema": "ffpmeg.publish-report/v1",
        "ok": not errors,
        "status": status,
        "action": plan.get("action"),
        "series_id": plan.get("sid"),
        "run_id": plan.get("run_id"),
        "run_path": plan.get("run_rel"),
        "acceptance_scope": plan.get("scope"),
        "reviewed_by": plan.get("reviewer"),
        "source_commit": plan.get("head_sha"),
        "promoted_at": plan.get("manifest", {}).get("promoted_at"),
        "supersedes": plan.get("manifest", {}).get("supersedes"),
        "manifest_path": plan.get("manifest_rel"),
        "artifacts": [
            {
                "path": a["path"],
                "role": a["role"],
                "bytes": a["bytes"],
                "sha256": a["sha256"],
            }
            for a in plan.get("new_artifacts", [])
        ],
        "review": plan.get("manifest", {}).get("review"),
        "remove_paths": plan.get("remove_paths", []),
        "prospective_total_index_bytes": plan.get("prospective_total"),
        "caps": plan.get("caps"),
        "errors": errors or [],
    }


def _verify_staged_state(repo, plan):
    head_now = _git_text(repo, ["rev-parse", "--verify", "HEAD"])
    if head_now != plan["head_sha"]:
        raise PublishError("HEAD changed during publish; aborting")
    entries = _ls_files_stage(repo)
    for e in entries:
        if e["stage"] != "0":
            raise PublishError(f"unmerged index entry after staging: {e['path']}")
    index_by_path = {e["path"]: e for e in entries}
    expected_new = set(plan["new_stage_paths"])
    sizes = _blob_sizes(repo, entries)
    runs_parent = posixpath.dirname(plan["cfg"]["run_root"])

    def under_runs(p):
        return p == runs_parent or p.startswith(runs_parent + "/")

    for p in plan["remove_paths"]:
        if p in index_by_path:
            raise PublishError(f"old artifact still in index after removal: {p}")
    for p in sorted(expected_new):
        if p not in index_by_path:
            raise PublishError(f"staged path missing from index: {p}")
    actual_runs = {p for p in index_by_path if under_runs(p)}
    expected_runs = {
        p for p in expected_new if p.startswith(plan["run_rel"] + "/")
    }
    for sid, cfg in plan["policy"]["series"].items():
        if sid == plan["sid"]:
            continue
        other, _ = _load_existing_manifest(repo, sid, cfg)
        if other is not None:
            expected_runs.update(a["path"] for a in other["artifacts"])
            expected_runs.add(other["review"]["path"])
    if actual_runs != expected_runs:
        extra = sorted(actual_runs - expected_runs)[:3]
        missing = sorted(expected_runs - actual_runs)[:3]
        raise PublishError(
            f"staged runs inventory mismatch (extra={extra}, missing={missing})"
        )

    for p in sorted(expected_new):
        if p in index_by_path and index_by_path[p]["mode"] not in ("100644", "100755"):
            raise PublishError(f"unsafe staged mode {index_by_path[p]['mode']}: {p}")
    staged_hashes = _hash_git_blobs(
        repo,
        [
            index_by_path[p]["sha"]
            for p in expected_new
            if p in index_by_path
        ],
    )

    def verify_entry(rel, size, sha):
        entry = index_by_path.get(rel)
        if entry is None:
            raise PublishError(f"missing staged index entry: {rel}")
        if entry["mode"] not in ("100644", "100755"):
            raise PublishError(f"unsafe staged mode {entry['mode']}: {rel}")
        if entry["sha"] not in staged_hashes:
            raise PublishError(f"staged index blob unreadable: {rel}")
        blob_bytes, blob_sha = staged_hashes[entry["sha"]]
        if blob_bytes != size or blob_sha != sha:
            raise PublishError(
                f"staged index blob mismatch for {rel}: {blob_bytes}/{blob_sha[:12]} "
                f"vs {size}/{sha[:12]}"
            )

    for art in plan["new_artifacts"]:
        disk_path = Path(repo) / art["path"]
        if _is_reparse(disk_path) or not disk_path.is_file():
            raise PublishError(f"artifact changed or missing during publish: {art['path']}")
        size, digest = _hash_file(disk_path)
        if size != art["bytes"] or digest != art["sha256"]:
            raise PublishError(f"artifact modified during publish: {art['path']}")
        verify_entry(art["path"], art["bytes"], art["sha256"])
    receipt_size = len(plan["receipt_bytes"])
    verify_entry(plan["review_rel_repo"], receipt_size, plan["receipt_sha"])
    verify_entry(
        plan["manifest_rel"], len(plan["manifest_bytes"]), _hash_bytes(plan["manifest_bytes"])
    )

    # Changed paths must be exactly the publish allowlist.
    diff = _run_git(repo, ["diff", "--cached", "--name-only", "-z", "--no-renames"])
    staged_paths = {
        p.decode("utf-8", "surrogateescape") for p in diff.stdout.split(b"\0") if p
    }
    touched = set(plan["new_stage_paths"]) | set(plan["remove_paths"])
    unexpected = sorted(staged_paths - touched)
    if unexpected:
        raise PublishError(f"unexpected staged paths: {unexpected[:5]}")

    # Exact post-staging caps using index blob sizes.
    total = _total_from_entries(entries, sizes)
    if total > plan["caps"]["total_index_bytes"]:
        raise PublishError(
            f"total tracked index cap exceeded after staging: {total} > {plan['caps']['total_index_bytes']}"
        )
    series_total = 0
    for art in plan["new_artifacts"]:
        e = index_by_path[art["path"]]
        size = sizes[e["sha"]]
        if size > plan["caps"]["per_file_bytes"]:
            raise PublishError(
                f"per-file cap exceeded after staging: {art['path']} ({size})"
            )
        series_total += size
    receipt_entry = index_by_path[plan["review_rel_repo"]]
    series_total += sizes[receipt_entry["sha"]]
    if series_total > plan["caps"]["per_series_bytes"]:
        raise PublishError(
            f"per-series cap exceeded after staging: {series_total} > {plan['caps']['per_series_bytes']}"
        )

    errors = run_check(
        repo, _entries=entries, _sizes=sizes, _hashes=staged_hashes
    )
    if errors:
        raise PublishError("check failed on staged tree: " + "; ".join(errors[:5]))


def _commit_publish(repo, sid, run_id):
    msg = f"chore(deliverables): publish {sid} {run_id}"
    proc = _run_git(repo, ["commit", "-m", msg], check=False)
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", "replace").strip()
        out = proc.stdout.decode("utf-8", "replace").strip()
        detail = err or out or "git commit failed"
        raise PublishError(f"git commit failed: {detail[:400]}")
    return _git_text(repo, ["rev-parse", "--verify", "HEAD"])


def _push_and_verify(repo):
    remotes = _verify_remotes(repo)
    if "origin" not in remotes:
        raise PublishError("origin remote is required for --push")
    branch_proc = _run_git(repo, ["symbolic-ref", "--quiet", "--short", "HEAD"], check=False)
    if branch_proc.returncode != 0:
        raise PublishError("detached HEAD is not allowed with --push")
    branch = branch_proc.stdout.decode("utf-8", "surrogateescape").strip()
    if not branch:
        raise PublishError("detached HEAD is not allowed with --push")
    head_sha = _git_text(repo, ["rev-parse", "--verify", "HEAD"])
    refspec = f"refs/heads/{branch}:refs/heads/{branch}"
    proc = _run_git(repo, ["push", "origin", refspec], check=False)
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", "replace").strip()
        raise PublishError(
            f"push failed; local commit {head_sha} retained: {err[:300]}"
        )
    remote = _run_git(
        repo, ["ls-remote", "origin", f"refs/heads/{branch}"], check=False
    )
    if remote.returncode != 0:
        err = remote.stderr.decode("utf-8", "replace").strip()
        raise PublishError(
            f"push verification failed; local commit {head_sha} retained: {err[:300]}"
        )
    line = remote.stdout.decode("utf-8", "replace").strip()
    remote_sha = line.split()[0] if line else ""
    if remote_sha != head_sha:
        raise PublishError(
            f"remote SHA mismatch after push: remote {remote_sha or '<missing>'} "
            f"vs local {head_sha}; local commit retained"
        )
    return head_sha, remote_sha, branch


def cmd_publish(repo, args):
    if args.dry_run:
        plan = _preflight_publish(repo, args)
        print(json.dumps(_report_from_plan(plan, status="dry-run"), indent=2, sort_keys=True))
        return 0
    lock_path = _acquire_lock(repo)
    try:
        index_path = _index_path(repo)
        original_index_bytes = index_path.read_bytes()
        head_before = _git_text(repo, ["rev-parse", "--verify", "HEAD"])
        if not COMMIT_RE.match(head_before):
            raise PublishError("could not resolve full HEAD commit SHA")
        status = _run_git(repo, ["status", "--porcelain=v1", "-z"]).stdout
        if status:
            dirty = status.split(b"\0")[:5]
            preview = ", ".join(p.decode("utf-8", "replace") for p in dirty if p)
            raise PublishError(
                f"worktree must be clean (staged/unstaged/untracked changes rejected): {preview}"
            )
        plan = _preflight_publish(
            repo, args, head_sha=head_before, checked_clean=True
        )
        report = _report_from_plan(plan, status=plan["action"])
        if plan["action"] == "no-op":
            print(json.dumps(report, indent=2, sort_keys=True))
            return 0
        if plan["head_sha"] != _git_text(repo, ["rev-parse", "--verify", "HEAD"]):
            raise PublishError("HEAD changed since preflight")
        if index_path.read_bytes() != original_index_bytes:
            raise PublishError("index changed since preflight")
        manifest_disk = Path(repo) / plan["manifest_rel"]
        manifest_dir = manifest_disk.parent
        dir_existed = manifest_dir.exists()
        committed = False
        commit_sha = None
        try:
            if plan["remove_paths"]:
                _stage_paths(repo, plan["remove_paths"], add=False)
            _atomic_write(manifest_disk, plan["manifest_bytes"], prefix=".manifest.")
            stage = list(plan["new_stage_paths"])
            _stage_paths(repo, stage, add=True)
            if _git_text(repo, ["rev-parse", "--verify", "HEAD"]) != plan["head_sha"]:
                raise PublishError("HEAD changed during staging")
            _verify_staged_state(repo, plan)
            if args.commit:
                expected_tree = _git_text(repo, ["write-tree"])
                commit_sha = _commit_publish(repo, plan["sid"], plan["run_id"])
                committed = True
                committed_tree = _git_text(
                    repo, ["rev-parse", f"{commit_sha}^{{tree}}"]
                )
                if committed_tree != expected_tree:
                    raise PublishError(
                        f"post-commit tree mismatch (commit {commit_sha} retained)"
                    )
            else:
                report["status"] = "staged"
                report["commit"] = None
                print(json.dumps(report, indent=2, sort_keys=True))
                return 0
        except BaseException:
            if not committed:
                try:
                    if _git_text(repo, ["rev-parse", "--verify", "HEAD"]) == plan["head_sha"]:
                        _atomic_write(index_path, original_index_bytes, prefix=".index.")
                except Exception:
                    pass
                try:
                    if plan["old_manifest_bytes"] is not None:
                        _atomic_write(
                            manifest_disk, plan["old_manifest_bytes"], prefix=".manifest."
                        )
                    elif manifest_disk.exists():
                        manifest_disk.unlink()
                    if not dir_existed:
                        try:
                            manifest_dir.rmdir()
                        except OSError:
                            pass
                except Exception:
                    pass
            raise
        report["status"] = "committed" if args.commit else "staged"
        report["commit"] = commit_sha
        if args.push:
            try:
                head_sha, remote_sha, branch = _push_and_verify(repo)
            except PublishError as exc:
                raise PublishError(
                    f"{exc} (local commit {commit_sha} retained)"
                ) from exc
            report["pushed"] = True
            report["branch"] = branch
            report["remote_sha"] = remote_sha
        print(json.dumps(report, indent=2, sort_keys=True))
        return 0
    finally:
        _release_lock(lock_path)


# ---------------------------------------------------------------------------
# Show / inventory


def cmd_show(repo, args):
    policy = load_policy(repo)
    sid = args.series
    if sid not in policy["series"]:
        raise PublishError(f"series not configured in policy: {sid}")
    manifest, _ = _load_existing_manifest(repo, sid, policy["series"][sid])
    if manifest is None:
        raise PublishError(f"no manifest for series: {sid}")
    print(json.dumps(manifest, indent=2, sort_keys=True))
    return 0


def cmd_inventory(repo, args):
    policy = load_policy(repo)
    runs_parents = sorted({posixpath.dirname(c["run_root"]) for c in policy["series"].values()})
    proc = _run_git(repo, ["ls-tree", "-r", "-z", "--name-only", "HEAD"])
    tracked = [
        p.decode("utf-8", "surrogateescape")
        for p in proc.stdout.split(b"\0")
        if p
    ]
    runs = {}
    for p in tracked:
        for parent in runs_parents:
            if not p.startswith(parent + "/"):
                continue
            rel = p[len(parent) + 1 :]
            parts = rel.split("/")
            if len(parts) >= 3:
                series_id, run_id = parts[0], parts[1]
                key = f"{series_id}/{run_id}"
                info = runs.setdefault(
                    key,
                    {
                        "series_id": series_id,
                        "run_id": run_id,
                        "run_path": f"{parent}/{series_id}/{run_id}",
                        "tracked_file_count": 0,
                        "configured": series_id in policy["series"],
                    },
                )
                info["tracked_file_count"] += 1
            break
    # Configured runs present on disk but untracked are also listed for migration.
    for sid, cfg in policy["series"].items():
        root = Path(repo) / cfg["run_root"]
        if not root.is_dir() or _is_reparse(root):
            continue
        for child in sorted(root.iterdir()):
            if not child.is_dir() or _is_reparse(child):
                continue
            key = f"{sid}/{child.name}"
            info = runs.setdefault(
                key,
                {
                    "series_id": sid,
                    "run_id": child.name,
                    "run_path": f"{cfg['run_root']}/{child.name}",
                    "tracked_file_count": 0,
                    "configured": True,
                },
            )
            info["untracked_run_dir"] = True

    entries = []
    for key in sorted(runs):
        info = runs[key]
        blockers = []
        receipt_rel = posixpath.join(info["run_path"], RECEIPT_REL)
        receipt_path = Path(repo) / receipt_rel
        receipt_state = "missing"
        scope = None
        if not info["configured"]:
            blockers.append("series not configured in policy")
        if receipt_path.is_file() and not _is_reparse(receipt_path):
            try:
                rdata = _strict_json_loads(receipt_path.read_bytes(), receipt_rel)
                receipt_state = "present"
                if not isinstance(rdata, dict):
                    raise PublishError("receipt is not an object")
                verdict = rdata.get("verdict")
                scope = rdata.get("acceptance_scope")
                if rdata.get("schema") != RECEIPT_SCHEMA:
                    blockers.append("receipt schema invalid")
                if verdict != "accepted":
                    blockers.append(f"receipt verdict is {verdict!r}, not accepted")
                if rdata.get("critical_defects"):
                    blockers.append("receipt has unresolved critical defects")
                if not isinstance(rdata.get("reviewer"), str) or not rdata.get("reviewer", "").strip():
                    blockers.append("receipt missing reviewer")
            except (PublishError, OSError) as exc:
                receipt_state = "malformed"
                blockers.append(f"receipt invalid: {exc}")
        else:
            blockers.append(
                f"missing independent review receipt at {receipt_rel}; "
                "migration blocked until an independent accepted receipt exists"
            )
        manifest_path = f"deliverables/{info['series_id']}/manifest.json"
        manifest_exists = (Path(repo) / manifest_path).is_file()
        if not manifest_exists:
            blockers.append("no manifest published")
        entries.append(
            {
                **info,
                "receipt": receipt_rel,
                "receipt_state": receipt_state,
                "receipt_scope": scope,
                "manifest": manifest_path if manifest_exists else None,
                "blockers": blockers,
                "publishable": not blockers,
            }
        )
    report = {
        "schema": INVENTORY_SCHEMA,
        "policy_schema": policy["schema"],
        "head": _git_text(repo, ["rev-parse", "--verify", "HEAD"]),
        "configured_series": sorted(policy["series"]),
        "runs": entries,
        "blocked_count": sum(1 for e in entries if not e["publishable"]),
    }
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


# ---------------------------------------------------------------------------
# CLI


def build_parser():
    parser = argparse.ArgumentParser(
        description="Publish latest-only Git deliverables for pipeline runs."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    pub = sub.add_parser("publish", help="publish a reviewed run")
    pub.add_argument("--series", required=True)
    pub.add_argument("--run", required=True, help="repo-relative path to run directory")
    pub.add_argument("--status", required=True)
    pub.add_argument("--reviewed-by", required=True)
    pub.add_argument(
        "--acceptance-scope", choices=list(ACCEEPTANCE_SCOPES), default=None
    )
    pub.add_argument("--commit", action="store_true")
    pub.add_argument("--push", action="store_true")
    pub.add_argument("--dry-run", action="store_true")

    sub.add_parser("check", help="validate published deliverables and tracked runs")

    show = sub.add_parser("show", help="show current manifest for a series")
    show.add_argument("--series", required=True)

    sub.add_parser("inventory", help="report tracked runs and migration blockers")
    return parser


def main(argv=None):
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code or 0)
    try:
        repo = _repo_root()
        if args.command == "publish":
            return cmd_publish(repo, args)
        if args.command == "check":
            errors = run_check(repo)
            if errors:
                for err in errors:
                    print(f"error: {err}", file=sys.stderr)
                return 1
            print("ok: deliverables check passed")
            return 0
        if args.command == "show":
            return cmd_show(repo, args)
        if args.command == "inventory":
            return cmd_inventory(repo, args)
        raise PublishError(f"unknown command: {args.command}")
    except PublishError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("error: interrupted", file=sys.stderr)
        return 130
    except Exception as exc:  # fail closed, avoid traceback noise
        print(f"error: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
