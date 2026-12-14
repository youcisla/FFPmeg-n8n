# Credential security status — 2026-12-14 (redacted)

Source: `docs/audit/findings.json` (16 entries; values are never reproduced here).
This run made no code or config change in this area and performed no revocation.

## What is true today

- `F-A04-04` (high, literal third-party API key in a workflow) and `F-A04-06` (high, export
  dumps may carry the same secrets) are still **open** in the register. Source-level
  scrubbing to `REPLACE_ME` placeholders and the Dockerfile TLS removal were done in the
  2026-12-12 sprint and are unchanged; the leaked keys remain unrotated and the history
  has not been rewritten.
- `F-A04-01` (Dockerfile TLS bypass) was fixed earlier this cycle; the register status has
  not been re-stamped by this run.
- `gitleaks` is not installed on this machine. No secret scan was run this sprint; the last
  coverage figure on record is `docs/audit/coverage.csv` (539 tracked files, 13 sensitive
  excluded, 10/10 spot check) — not re-run today.
- The known shell-write bypass of the Edit/Write hook guard is unchanged; hooks remain
  defense in depth, not a sandbox.

## Rotation checklist (owner action; not executed)

1. Identify provider and account for each key without printing the value (the register
   names the provider per finding).
2. In that provider console, create a replacement key scoped as narrowly as the workflow
   needs; store it in n8n credentials / environment, never in tracked files.
3. Update dependent n8n workflows and any `.env` on the operator machine; run one dry
   workflow against the new key.
4. Revoke the exposed key in the provider console; confirm the old key returns 401.
5. Record date, provider, key name (last 4 chars only) and operator in the register.
   Marking a finding resolved is a separate step from deleting it from source.
6. Only with explicit approval and after all operators have pulled: history rewrite with
   `git filter-repo` (not installed), force-push, and notification to any forks/clones.
   Even after a rewrite, rotation stays mandatory.

Status: blocked on owner account access. Do not revoke active credentials from automation.
