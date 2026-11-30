# Working conventions

These rules govern how workflows are created, changed, and stored in this repository.
They were set on 2026-11-27 and apply to every future change.

## 1. Every workflow lives in this repository

New workflows are authored here, exported to `workflows/<Name>.json`, and committed.
Nothing stays only inside a running n8n instance.

Export command, run inside the container:

```
n8n export:workflow --separate --output=/home/node/n8n-files/workflows
```

## 2. Never edit a workflow in place

When a workflow needs a change, **duplicate it first and edit the copy**:

```
cp workflows/Sora2.json workflows/Sora2_v2.json
```

The original stays untouched. The reason is recoverability: the previous version is always
importable and runnable, so a bad edit is a rollback rather than a reconstruction. Existing
files are also referenced by cron schedules and Telegram triggers, so replacing them silently
would change behaviour under the same name.

Name the copy with a suffix that says why it differs — `_v2`, `_fixed`, `_2026-11` — not a
generic `_new`. If a copy supersedes the original, say so in the commit message; do not delete
the original in the same commit.

## 3. Commit and push after every creation or change

```
git add workflows/ docs/
git commit -m "<what changed and why>"
git push origin main
```

A workflow that exists only locally is not saved. The push is part of the task, not a follow-up.

## 4. Secrets never enter the repository

Credentials belong in n8n's credential store. Exported JSON that contains a literal key, token,
or password must be scrubbed before it is committed. `.gitignore` already excludes
`n8n_data/`, `n8n_backup/`, databases, and binary data.

## 5. Reference library

`https://github.com/Zie619/n8n-workflows` holds 4,343 MIT-licensed community workflows and is
the place to study patterns before building one from scratch. Two rules apply when using it:
node schemas drift between n8n versions, so imported nodes must be validated against this
instance's version; and its workflows are examples, not an audit — several in the wild enable
shell execution or disable TLS checks, which this repository does not.

## 6. Before calling anything done

Run the workflow once with real input, and confirm the output file exists and plays. A workflow
that imports cleanly has proven nothing.

## 7. Syncing with the live instance

The live instance pulls from this repository. It never pushes back.

On the server (`141.253.112.0`, user `opc`):

- `/opt/n8n-workflows` is a clone of this repository, read-only in practice.
- `/usr/local/bin/n8n-sync.sh` runs `git pull --ff-only` and then
  `n8n import:workflow --separate --input=/opt/n8n-workflows/workflows`, appending to
  `/var/log/n8n-sync.log`. It is wrapped in `flock -n`, so runs never overlap, and it is a
  no-op when nothing changed.
- `n8n-sync.timer` runs that service every 5 minutes, and 2 minutes after boot.
  `systemctl list-timers n8n-sync.timer` shows the next run.

  **Measured 2026-11-27:** the timer is `inactive` on `opc@141.253.112.0`. The auto-pull does not
  run today; treat the instance as authoritative and use `scripts/sync-n8n.ps1` (pull/push) for
  the round-trip. Re-check `systemctl is-active n8n-sync.timer` before assuming either direction.

The direction is one-way on purpose: pulling would need a GitHub token on a public-facing
instance. Importing also replaces a workflow that has the same ID, so an edit made on the
instance is overwritten by the next tick. Change workflows here.

Exporting from the instance back into the repository is manual, from the laptop:

```
ssh -i ~/.ssh/oci-n8n.key opc@141.253.112.0 'n8n export:workflow --separate --output=/tmp/n8n-export'
scp -i ~/.ssh/oci-n8n.key -r opc@141.253.112.0:/tmp/n8n-export/* workflows/
```

Then review the diff and commit it like any other change.

## Syncing the live instance back into this repository

The n8n instance at https://n8n.youcisla.dev is the source of truth for workflows.
After creating or editing a workflow there, mirror it here and push:

```bash
# 1. export from the instance
ssh -i ~/.ssh/oci-n8n.key opc@141.253.112.0 \
  'export PATH=/opt/node/bin:$PATH && /opt/npm-global/bin/n8n export:workflow --all --separate --output=/opt/exports'

# 2. pull the JSON down
scp -i ~/.ssh/oci-n8n.key 'opc@141.253.112.0:/opt/exports/*.json' "$(cygpath -w /tmp/exports)/"

# 3. write each file into workflows/<name>.json, commit, push
git add workflows/ && git commit -m "sync: <what changed>" && git push origin main
```

Direction and credentials:
- Sync is one-way, instance to repo. The repo is private and the server holds no
  GitHub credential, so the server never pulls.
- Exports carry `id`, `name` and `active`, so importing them back updates workflows
  in place. Files in the older clipboard format (`nodes`/`connections`/`pinData`
  only, no `name`) create a duplicate on every import — avoid that format.
- Keep `.claude-flow/` ignored; it is Ruflo runtime state, not project content.
- `.claude/proven-config.json` and `.claude/.proven-config-version` are Ruflo state, not
  Claude Code configuration. They are kept in place so Ruflo keeps working; don't treat them
  as settings or edit them as part of agent-tooling changes.
