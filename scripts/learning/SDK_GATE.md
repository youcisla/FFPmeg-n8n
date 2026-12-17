# Agent SDK local-session qualification (2026-12-17)

Gate: **FAILED** — official Agent SDK local session utilities
(`listSessions`, `getSessionMessages`, `getSessionInfo` / Python equivalents) were
not qualified credential-free and network-disabled.

Evidence collected without obtaining credentials or installing packages:

- Node `v26.12.1` and npm `11.20.0` are on PATH.
- Global npm root contains no `@anthropic-ai/claude-agent-sdk` package
  (`@anthropic-ai/` directory is empty).
- Repository/local trees have no `node_modules/@anthropic-ai/claude-agent-sdk`.
- Python interpreter has no `claude_agent_sdk` module; the local security venv
  contains only pip.
- No package was installed (unpinned/network installs are prohibited).

Decision: do not implement or depend on the SDK. Use the versioned tolerant JSONL
fallback adapter (`scripts/learning/evolve.py`, `method: jsonl-fallback`), which
never calls the network or a model and never persists raw transcript content.
