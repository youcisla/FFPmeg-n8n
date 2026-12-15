#!/usr/bin/env python3
"""PreToolUse guard: repository-scoped Git/GitHub autonomy enforcement.

Standing authorization covers routine git/gh operations for github.com/youcisla/FFPmeg-n8n
only. This hook fails closed: remote writes must resolve every push destination to the
authorized repository, destructive git operations and secret-bearing commits are denied,
and gh commands must name the authorized repository explicitly.
"""
import fnmatch
import json
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

ALLOWED_SLUG = "youcisla/FFPmeg-n8n"
ALLOWED_HOST = "github.com"
HOOKSELF = ".claude/guards/git_github_guard.py"

SECRET_FILE_PATTERNS = (
    ".env", ".env.*", "settings.local.json", "credentials*.json", "*.pem", "*.key",
    "*.token", "*.secret", "*.sqlite", "*.sqlite3", "*n8n_data*",
)
SECRET_ALLOW = {".env.example", "env.example"}
SECRET_VALUE_PATTERNS = (
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b"),
    re.compile(r"\bsk-[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b"),
    re.compile(r"(?i)\b(?:api[_-]?key|secret|token|password|passwd)\b\s*[:=]\s*['\"][A-Za-z0-9_\-./+=]{16,}['\"]"),
)
DESTRUCTIVE_GH = ("delete", "edit", "archive", "rename", "transfer", "create")
DENY_GH_API_PARTS = ("/collaborators", "/hooks", "/keys", "/actions/permissions",
                     "/branches/", "/protection", "/settings", "/billing", "/visibility")
ALLOWED_PREFIXES = ("repos/" + ALLOWED_SLUG,)


def deny(reason):
    return {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }
    }


def default_repo_root():
    env = os.environ.get("CLAUDE_PROJECT_DIR")
    if env and Path(env).exists():
        return Path(env).resolve()
    if env:
        # A bogus project dir must not silently widen scope; let git fail closed.
        return Path(env)
    return Path(__file__).resolve().parents[2]


def parse_github_path(url):
    """Return (host, owner/repo) for an scp-like or URL git destination, else None."""
    text = str(url).strip().strip("'\"")
    if not text:
        return None
    if text.startswith("git@") or re.match(r"^[\w.-]+@[\w.-]+:", text):
        host, _, path = text.partition("@")[2].partition(":")
    elif "://" in text:
        parsed = urlparse(text)
        if not parsed.hostname:
            return None
        host, path = parsed.hostname, parsed.path
    else:
        return None
    path = path.strip("/")
    if path.endswith(".git"):
        path = path[:-4]
    parts = [p for p in path.split("/") if p]
    if len(parts) != 2:
        return None
    return host.lower(), "/".join(parts)


def destination_allowed(url):
    parsed = parse_github_path(url)
    if not parsed:
        return False
    host, slug = parsed
    return host == ALLOWED_HOST and slug.lower() == ALLOWED_SLUG.lower()


def _is_url_like(token):
    return "://" in token or token.startswith("git@") or bool(re.match(r"^[\w.-]+@[\w.-]+:", token))


def _secret_path(path):
    text = str(path).replace("\\", "/")
    base = text.rsplit("/", 1)[-1].lower()
    if base in SECRET_ALLOW:
        return False
    if any(fnmatch.fnmatch(base, pat) for pat in SECRET_FILE_PATTERNS):
        return True
    return "/n8n_data/" in text.lower()


def run_git(args, cwd, timeout=15):
    return subprocess.run(
        ["git", "-C", str(cwd)] + list(args),
        capture_output=True, text=True, encoding="utf8", errors="replace", timeout=timeout,
        env=dict(os.environ, GIT_TERMINAL_PROMPT="0"),
    )


def _current_branch(root):
    proc = run_git(["rev-parse", "--abbrev-ref", "HEAD"], root)
    return proc.stdout.strip() if proc.returncode == 0 else ""


def _resolve_default_push_remote(root, branch):
    for key in (f"branch.{branch}.pushRemote", "remote.pushDefault", f"branch.{branch}.remote"):
        proc = run_git(["config", "--get", key], root)
        val = proc.stdout.strip()
        if proc.returncode == 0 and val:
            return val
    return "origin"


def _push_urls(root, remote):
    proc = run_git(["remote", "get-url", "--push", "--all", remote], root)
    if proc.returncode != 0:
        return None
    urls = [line.strip() for line in proc.stdout.splitlines() if line.strip()]
    return urls or None


def _option_value_taken(args, index, names):
    arg = args[index]
    if "=" in arg and arg.split("=", 1)[0] in names:
        return True
    return arg in names and index + 1 < len(args)


PUSH_VALUE_OPTS = {"--push-option", "-o", "--receive-pack", "--exec", "--repo", "--signed"}


def check_git_push(args, root):
    positional = []
    skip = False
    for i, arg in enumerate(args):
        if skip:
            skip = False
            continue
        if arg == "--":
            positional.extend(args[i + 1:])
            break
        if arg in ("-f", "--force", "--force-with-lease", "--force-if-includes", "--mirror"):
            return deny("force/mirror push is prohibited; rewrite shared history is not authorized")
        if arg.startswith("--force") or (arg.startswith("-") and not arg.startswith("--") and "f" in arg[1:]):
            return deny("force push is prohibited")
        if arg in ("--delete", "-d"):
            # mark deletion; refspec names follow
            positional.append("__DELETE__")
            continue
        if _option_value_taken(args, i, PUSH_VALUE_OPTS):
            if arg in PUSH_VALUE_OPTS:
                skip = True
            continue
        if arg.startswith("-"):
            continue
        if arg.startswith("+"):
            return deny("force refspec push is prohibited")
        if arg.startswith(":"):
            ref = arg[1:]
            if ref in ("main", "master") or ref.endswith(":main") or ref.endswith(":master"):
                return deny("deleting main/master is prohibited")
            return None
        positional.append(arg)
    deleting = "__DELETE__" in positional
    positional = [p for p in positional if p != "__DELETE__"]
    remote = positional[0] if positional else None
    refspecs = positional[1:] if positional else []
    if deleting:
        for ref in refspecs:
            name = ref.split(":")[-1]
            if name in ("main", "master"):
                return deny("deleting main/master is prohibited")
    if remote is not None and remote.startswith("-"):
        return deny("unverifiable push destination")
    if remote is None:
        remote = _resolve_default_push_remote(root, _current_branch(root))
    if remote is not None and _is_url_like(remote):
        if not destination_allowed(remote):
            return deny(f"push destination is outside github.com/{ALLOWED_SLUG}: {remote}")
        return None
    if remote is None or not re.fullmatch(r"[A-Za-z0-9._/-]+", remote):
        return deny("push destination could not be verified")
    urls = _push_urls(root, remote)
    if not urls:
        return deny(f"push destination for remote '{remote}' could not be verified")
    for url in urls:
        if not destination_allowed(url):
            return deny(f"remote '{remote}' resolves to unauthorized destination: {url}")
    return None


def check_git_config(args, root):
    read_flags = {"--get", "--get-all", "--get-regexp", "--list", "-l", "--show-origin", "--show-scope"}
    if any(a in read_flags for a in args) or not args:
        return None
    if any(a in ("--global", "--system") for a in args):
        return deny("global/system git config changes are outside repository scope")
    values = [a for a in args if not a.startswith("-")]
    if len(values) < 2:
        return None
    key, value = values[0].lower(), values[1]
    if key.startswith("remote.") and re.search(r"\.(url|pushurl|mirror)$", key):
        if key.endswith(".mirror"):
            return deny("remote mirror config is not authorized")
        if not destination_allowed(value):
            return deny("remote URL change is outside the authorized repository")
    if key.startswith("url.") and key.endswith("insteadof"):
        return deny("git url insteadOf overrides are blocked")
    if key.startswith("url.") and key.endswith("pushinsteadof"):
        return deny("git url pushInsteadOf overrides are blocked")
    if key in ("core.hookspath", "core.sshcommand", "credential.helper"):
        return deny("git config override affects trust or credentials")
    return None


def _staged_files(root):
    proc = run_git(["diff", "--cached", "--name-only"], root)
    if proc.returncode != 0:
        return None
    return [line.strip() for line in proc.stdout.splitlines() if line.strip()]


def _staged_secret_reason(root, extra_paths=()):
    for path in extra_paths:
        if _secret_path(path):
            return f"secret-named path cannot be committed: {path}"
    files = _staged_files(root)
    for name in files or []:
        if _secret_path(name):
            return f"secret-named file is staged: {name}"
    proc = run_git(["diff", "--cached", "--unified=0", "--no-color"], root)
    if proc.returncode != 0:
        # No staged diff / not a repo is fine; remote writes fail closed elsewhere.
        return None
    for line in proc.stdout.splitlines():
        if not line.startswith("+") or line.startswith("+++"):
            continue
        for pat in SECRET_VALUE_PATTERNS:
            if pat.search(line):
                return "staged diff contains a credential-like secret; commit blocked"
    return None


def check_git_add(args, root):
    paths = []
    after_dd = False
    for arg in args:
        if arg == "--":
            after_dd = True
            continue
        if after_dd or not arg.startswith("-"):
            paths.append(arg)
    for path in paths:
        if _secret_path(path):
            return deny(f"secret-named path cannot be staged: {path}")
    if any(a in (".", "-A", "--all") for a in paths):
        reason = _staged_secret_reason(root)
        if reason:
            return deny(reason)
        proc = run_git(["status", "--porcelain"], root)
        if proc.returncode == 0:
            for line in proc.stdout.splitlines():
                name = line[3:].strip().strip('"')
                if " -> " in name:
                    name = name.split(" -> ", 1)[1]
                if name and _secret_path(name):
                    return deny(f"secret-named path present during broad git add: {name}")
    return None


def _git_cwd_and_overrides(args, root):
    cwd = root
    overrides = []
    i = 0
    while i < len(args):
        arg = args[i]
        if arg == "-C" and i + 1 < len(args):
            cand = Path(args[i + 1])
            cwd = cand if cand.is_absolute() else (root / cand)
            i += 2
            continue
        if arg == "-c" and i + 1 < len(args):
            overrides.append(args[i + 1])
            i += 2
            continue
        if arg.startswith("--git-dir=") or arg.startswith("--work-tree="):
            overrides.append(arg)
            i += 1
            continue
        if arg in ("--no-pager", "-P", "--bare"):
            i += 1
            continue
        break
    return cwd, overrides, args[i:]


def check_git(rest, root):
    cwd, overrides, args = _git_cwd_and_overrides(rest, root)
    for override in overrides:
        if re.match(r"(?i)^remote\..*\.(url|pushurl|mirror)=", override) or \
                re.match(r"(?i)^url\..*\.(insteadof|pushinsteadof)=", override):
            return deny("git -c override of remote/url config is blocked")
    if not args:
        return None
    sub, subargs = args[0], args[1:]
    if sub == "push":
        return check_git_push(subargs, cwd)
    if sub == "reset" and any(a in ("--hard", "--merge", "--keep") for a in subargs):
        return deny("destructive git reset is blocked")
    if sub == "clean" and any(
            a == "--force" or (a.startswith("-") and not a.startswith("--") and "f" in a[1:])
            for a in subargs):
        return deny("destructive git clean is blocked")
    if sub in ("filter-branch", "filter-repo"):
        return deny("history rewriting is prohibited")
    if sub == "branch" and any(a in ("-D", "--delete", "-d") for a in subargs):
        names = [a for a in subargs if not a.startswith("-")]
        if any(n in ("main", "master") for n in names):
            return deny("deleting protected main/master branch is prohibited")
    if sub in ("checkout", "restore"):
        if "--" in subargs and "." in subargs:
            return deny("discarding working-tree changes is blocked")
        if subargs == ["."]:
            return deny("discarding working-tree changes is blocked")
    if sub == "config":
        return check_git_config(subargs, cwd)
    if sub == "add":
        return check_git_add(subargs, cwd)
    if sub == "commit":
        reason = _staged_secret_reason(cwd)
        if reason:
            return deny(reason)
        return None
    if sub == "remote" and subargs and subargs[0] in ("add", "set-url"):
        urls = [a for a in subargs[1:] if _is_url_like(a)]
        for url in urls:
            if not destination_allowed(url):
                return deny(f"remote destination outside authorized repository: {url}")
        if not urls:
            return deny("remote destination could not be verified")
    return None


def _gh_repo_arg(args):
    for i, arg in enumerate(args):
        if arg in ("--repo", "-R") and i + 1 < len(args):
            return args[i + 1]
        if arg.startswith("--repo="):
            return arg.split("=", 1)[1]
    return None


def check_gh(args, root):
    if not args:
        return None
    # Skip top-level flags like --version / --help.
    if args[0] in ("--version", "version", "--help", "-h", "help"):
        return None
    if args[0] == "auth":
        if len(args) > 1 and args[1] in ("status",):
            return None
        return deny("gh auth mutation/token access is not authorized by repository scope")
    if args[0] == "repo":
        sub = args[1] if len(args) > 1 else ""
        if sub in DESTRUCTIVE_GH:
            return deny(f"gh repo {sub} is prohibited by repository autonomy rules")
        if sub in ("view", "clone"):
            repo = _gh_repo_arg(args)
            if repo is None and sub == "clone":
                repo = next((a for a in args[2:] if "/" in a and not a.startswith("-")), None)
            if repo != ALLOWED_SLUG:
                return deny(f"gh repo {sub} requires --repo {ALLOWED_SLUG}")
            return None
        return deny("unlisted gh repo operation blocked")
    if args[0] == "api":
        endpoint = next((a for a in args[1:] if not a.startswith("-")), "")
        if not endpoint.startswith(ALLOWED_PREFIXES):
            return deny(f"gh api endpoint outside {ALLOWED_SLUG} is blocked")
        lower = endpoint.lower()
        if any(part in lower for part in DENY_GH_API_PARTS):
            return deny("gh api settings/protection/permission endpoint is blocked")
        if any(a.lower() in ("visibility", "private", "public") for a in args):
            return deny("repository visibility changes are prohibited")
        return None
    repo = _gh_repo_arg(args)
    if repo is None:
        return deny(f"gh command must pass --repo {ALLOWED_SLUG} explicitly")
    if repo != ALLOWED_SLUG:
        return deny(f"gh repository outside scope: {repo}")
    if args[0] == "pr" and len(args) > 1 and args[1] == "merge":
        return None
    if args[0] in ("pr", "issue", "run", "workflow", "release", "secret", "variable",
                   "label", "milestone", "search", "status"):
        return None
    return deny("gh command outside authorized repository workflow scope")


def split_segments(command):
    lexer = shlex.shlex(command, posix=True, punctuation_chars=";&|\n")
    lexer.whitespace_split = True
    lexer.commenters = ""
    tokens = list(lexer)
    segments, cur = [], []
    for tok in tokens:
        if tok and all(ch in ";&|\n" for ch in tok):
            if cur:
                segments.append(cur)
                cur = []
        else:
            cur.append(tok)
    if cur:
        segments.append(cur)
    return segments


def _strip_env(segment):
    i = 0
    while i < len(segment) and re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", segment[i]):
        i += 1
    if i < len(segment) and segment[i] in ("&", "."):
        i += 1
    return segment[i:]


def check_command(command, root):
    try:
        segments = split_segments(command)
    except ValueError:
        if re.search(r"\b(git\s+(push|commit|config|reset|clean)|gh\s+(pr|issue|repo|api|auth))\b", command):
            return deny("command could not be parsed safely; blocking git/gh operation")
        return None
    for segment in segments:
        segment = _strip_env(segment)
        if not segment:
            continue
        name = segment[0].replace("\\", "/").rsplit("/", 1)[-1].lower()
        if name.endswith(".exe") or name.endswith(".cmd"):
            name = name.rsplit(".", 1)[0]
        if name == "git":
            decision = check_git(segment[1:], root)
        elif name == "gh":
            decision = check_gh(segment[1:], root)
        else:
            decision = None
        if decision:
            return decision
    return None


def decide(event, repo_root=None):
    tool = event.get("tool_name", "")
    if tool not in ("Bash", "PowerShell"):
        return None
    command = (event.get("tool_input") or {}).get("command", "")
    if not command:
        return None
    return check_command(command, Path(repo_root) if repo_root else default_repo_root())


def main():
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    try:
        decision = decide(event)
    except Exception:
        decision = deny("git/github guard error; blocking for safety")
    if decision:
        print(json.dumps(decision))
    return 0


if __name__ == "__main__":
    sys.exit(main())
