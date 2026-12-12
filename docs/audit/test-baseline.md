# Test baseline (A03) — 2026-12-12

All commands run offline; no provider, no network, no live n8n.

| Check | Command | Result |
|---|---|---|
| Python pipeline suite | `cd pipelines/blender_kie && python -I -m unittest discover -s tests` | **305 tests OK**, 36.2 s |
| Agent tooling suite | `python -I -m unittest discover -s scripts/tests` | **27 tests OK** |
| Dashboard (Rust) | `cd dashboard && cargo test --offline` | **16 tests OK**, 4.6 s |
| Title-card crate (Rust) | `cd pipelines/blender_kie/title_card && cargo test --offline` | **BLOCKED** — `ffmpeg-sys` build fails without `FFMPEG_DIR`; not a code failure |
| Benchmark manifest | `python benchmarks/validate_manifest.py benchmarks/business-collapse-short-001/manifest.json` | `OK: business-collapse-short-001 (6 shots, 94.0 s, 5 arms, 9 metrics)` |
| JSON schema check | `pipelines/blender_kie/schema_check.py` | **Not run** — no documented CLI invocation found in the repo |
| n8n graph validation | see below | structural check only |

## n8n structural check (read-only, values never printed)

Nine tracked workflow exports under `workflows/`. For each: JSON parses, node ids unique,
`connections` keys all resolve to node names except one.

| File | Nodes | Active | Disabled | Credential refs | Literal credential fields | Dangling connections |
|---|---|---|---|---|---|---|
| evolution_video.json | 84 | false | 39 | 5 | 0 | 0 |
| FFPmeg_practice.json | 13 | false | 0 | 1 | 0 | 0 |
| imagevideo2026.json | 57 | false | 0 | 5 | 0 | 0 |
| nanobananHailu.json | 36 | false | 0 | 19 | 0 | 0 |
| sora2.json | 35 | false | 0 | 20 | 0 | 0 |
| StorySeries_Generator.json | 44 | false | 0 | 9 | 0 | 0 |
| TelegramBot.json | 17 | false | 0 | 8 | 0 | 0 |
| Veo3longVideos.json | 17 | false | 0 | 6 | 0 | **1** |
| YoutubeRepost.json | 16 | false | 0 | 2 | 0 | 0 |

Duplicate workflow names, duplicate node ids: none. All workflows are inactive in the export.

## Not run, with reason

- **Browser screenshots of the dashboard UI** — would need the app launched and a browser
  session; deferred to a bounded UI check when the dashboard is next changed.
- **Live n8n activation** — prohibited by scope.
- **Schema validation** — the checker has no documented invocation; see A02 for its callers.

## Notes

- Test counts differ from the 2026-12-10 scorecard (129 offline tests at that time). The suite has
  grown; the scorecard's test-coverage band is therefore stale.
- `title_card` result to be filled in when the background build finishes; recorded as BLOCKED
  until then, not as passing.
