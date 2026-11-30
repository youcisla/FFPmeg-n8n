# Claude Code documentation mirror

Vendored copy of the official Claude Code documentation for offline reference and drift
detection. This is not a rewrite; each page keeps its official Markdown.

- Source index: <https://code.claude.com/docs/llms.txt>
- Pages mirrored: 221
- Fetched: 2026-11-30T16:10:56Z
- Manifest: [MANIFEST.json](MANIFEST.json) (source URL, path, SHA256, bytes, section)
- Generated index: [INDEX.md](INDEX.md)
- Sync history: [SYNC-LOG.md](SYNC-LOG.md)

## Refresh

From the repository root:

```bash
python -I scripts/update-claude-docs.py --check   # report drift, write nothing
python -I scripts/update-claude-docs.py           # fetch, write pages + manifest + index
python -I scripts/update-claude-docs.py --dry-run # list changes without writing
```

The script reads `llms.txt`, fetches every page it lists, and:

- writes changed or new pages under `pages/<official-path>.md`;
- records SHA256 of the canonical (LF-normalized) Markdown per page in `MANIFEST.json`;
- regenerates `INDEX.md` grouped by the official section headings;
- appends a line to `SYNC-LOG.md`;
- exits 1 if any page fails, or if `--check` finds drift;
- reports removed pages but does not delete them automatically.

A page that appears in `llms.txt` is picked up automatically; no list edit is needed.

## Layout

```text
docs/claude-code/
├── MANIFEST.json     # source URL + SHA256 for all 221 pages
├── INDEX.md          # generated, grouped by official sections
├── SYNC-LOG.md       # one line per refresh
├── README.md         # this file
└── pages/            # official Markdown, paths mirror the docs tree
    ├── claude-directory.md
    ├── sub-agents.md
    ├── agent-sdk/...
    └── ...
```

## Rules

- Do not edit files under `pages/`; run the script instead.
- Use `.claude/agents/claude-docs-sync` to refresh and summarize changes.
- The mirror covers `code.claude.com/docs`; links to GitHub, the API reference, and other
  hosts are not mirrored.
- The mirror can lag the installed CLI. When behavior and docs disagree, test the CLI.

Documentation is © Anthropic; kept here as an internal reference with source URLs preserved.
