# Migration Plan — Cinematic Production Engine (2026-12-10, rev 3)

Status: **rev 3 after Codex round 2 (REVISE)**. Companion to `docs/AUDIT-2026-12-10.md`
(rev 3) and `docs/SCORECARD-2026-12-10.md` (rev 3).

**Spending rule.** No phase spends money. The only paid actions in this plan are three
exceptions, each behind the shared financial gate delivered by P3-1 and each under a
**separate, capped, explicit user approval** with a stated budget:

1. **P7-0a** — one capability probe for the exact model being qualified.
2. **P7-0b** — one live qualification call for the experimental adapter.
3. **P7-2 / P7-3 arms** — the benchmark comparisons.

Without that approval, only the offline protocol runs and paid outcomes are reported blocked.
No probe runs before P3-1 exists; the registry itself never spends. The standalone
`pipeline.py` CLI is fail-closed for all paid submission (P0-5) and has no override flag.

Baseline to preserve (verified, series entry points only): 129 offline tests; $2.41 short and
$16.65 long dry runs; reserve-before-spend ledger; preflight; hash-bound artifacts; snapshot
resume; redaction; CLI as source of truth.

## 0. Design principles

1. **Vertical slices, acyclic.** No task depends on a later phase.
2. **Contracts before consumers.** Capability, quote, approval and provider contracts land
   before anything that submits work.
3. **New capability behind an interface, old path default.**
4. **Schema first, renderers second.**
5. **Append-only promotion.** Paid artifacts are never overwritten; a replacement is a new
   approved attempt that invalidates only its dependents.
6. **One financial model.** Every new paid path (image, video, TTS, evaluator, repair) uses the
   same preflight → reserve → provider id → commit/release/unknown cycle. A path that cannot use
   it is excluded from the new paid surface.
7. **Unverified capabilities fail closed.** A model/configuration without a preserved capability
   entry is rejected, not defaulted.
8. **Blocked is a result.**

## 1. Capability, quote, and probe contract (P1-0)

| Provider / model | Duration | Reference limits | Billing | Status |
|---|---|---|---|---|
| KIE `bytedance/seedance-2-mini` | reported 4–15 s | reported ≤3 videos, ≤15 s total | input + output seconds; repo assumes 30 billed s per 15 s task | **provisional** until probe |
| KIE `bytedance/seedance-2-5` | unknown | unknown | unknown | **disabled** (no preserved extract) |
| Alternative video provider | per capability manifest | per manifest | per manifest | mock only until P7-0 |

**Quote contract.** `quote(shot, model, refs, retry_policy)` returns three explicit values:

- `base_usd` — the published/estimated cost of one attempt (what the plan prints).
- `retry_allowance_usd` — reserve for a second attempt (what preflight requires).
- `reservation_usd` — the amount reserved before **each** attempt (per-attempt ceiling).

The two published fixture estimates must not change: short $2.41, long $16.65. `estimate`,
`preflight_report`, `pending_work` and `reserve` all call this one function.

**Validation point.** Capability and duration/reference checks run **before** any upload or
provider submission, in both entry points: the series path (`long_pipeline.py`) and the
standalone path (`pipeline.py`). Tests: mini at 4 s, 15 s, 16 s; scale check at 31 s;
rejection of any unverified model.

**Probe-only exception.** A model marked "provisional" would otherwise be rejected by the same
check the probe exists to satisfy. The P7-0a probe is therefore the only path allowed to submit
a provisional configuration, and only when all of these hold: a dated extract is saved under
`docs/evidence/`, the user approved that exact probe with a cap, and P3-1's preflight,
reservation and reconciliation surround it. The probe does not mark the model verified for any
other configuration; each benchmark arm must have its own configuration qualified by a
successful probe or a preserved extract before it submits.

**Probe.** The capability probe is **P7-0a**, not part of P1-0: it requires P3-1's gate
(preflight, reservation, reconcile) and a separate approval. It records model id, mode, plan,
timestamp, request and receipt under `docs/evidence/`. Its result establishes only that call's
outcome; it does not verify other models. Until it runs, the mini row stays provisional and
2.5 stays disabled.

## 2. Phases, epics and tasks

### Phase 0 — Baseline hygiene

| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
|---|---|---|---|---|---|---|---|
| P0-1 | Encode all subprocess calls (`encoding="utf-8", errors="replace"`) at the 11 identified sites | none | no reader-thread decode error; deterministic failures | suite | revert per file | Claude | Codex |
| P0-2 | Correct README status and test count | P0-1 | README matches 129 tests and current provider status | doc diff | revert | Claude | Codex |
| P0-3 | Rename/document `plan_hash` as plan-document hash | none | approval field stable; name or doc truthful | ledger/resume | keep old name | Claude | Codex |
| P0-4 | Benchmark fixture layout and manifest schema | none | offline validation; no paid run | schema test | delete dir | Claude | Codex |
| P0-5 | Standalone spend decision: `pipeline.py` **refuses all paid submission** (render/createTask/upload) until it uses the P3-1 gate and the same capped-approval rule. Offline `--dry-run`, spec validation and scene generation stay available. No override flag exists. | P1-0 | standalone paid commands exit non-zero with a clear message; no path reaches a provider; offline use unaffected | refusal tests for every paid command; offline smoke test | rollback also fail-closed: a revert must not restore paid submission without the gate | Claude | Codex |

### Phase 1 — IR, approval, and capability registry

| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
|---|---|---|---|---|---|---|---|
| P1-0 | Capability registry, single quote function, pre-spend validation (§1; no probe here) | none | plan/preflight/reserve agree; unverified model rejected in both entry points; fixtures unchanged | 4/15/16 s mini, 31 s, unknown model, both CLIs | keep constants | Claude | Codex |
| P1-1 | `cinematic.schema.json` v2: project, characters[], locations[], props[], shots[] (duration, camera path, actions, lighting, transition, dialogue, audio cues, negatives, reference bindings) | P1-0 | schema validates a **standalone v2 fixture**; invalid fixtures rejected | valid/invalid schema tests | delete schema | Claude | Codex |
| P1-2 | v1→v2 adapter, lossless for existing fields | P1-1 | every existing field round-trips; v1 snapshot hashes unchanged | adapter golden tests | remove adapter | Claude | Codex |
| P1-3 | Variable duration at schema and planning only; paid execution gated | P1-0, P1-1, P1-2 | 6×15 s plans byte-identically; mixed durations quote correctly; render refuses mixed durations until P5-5 | frame/quote/refusal tests | v1 path unchanged | Claude | Codex |
| P1-4 | Approval/resume contract v2 (see §2.1) | P1-1, P1-2 | tampering any bound input blocks resume/render; legacy v1 runs load unchanged | tamper, mixed-round, downgrade, interrupted-write tests | additive fields; v1 loader | Claude | Codex |

#### 2.1 Approval/resume contract v2 (P1-4 specification)

- **Manifest.** `approval_v2.json` with `schema_version`, `run_uuid`, `created_at`,
  `review` {file, verdict, `script_sha256`, `series_sha256`}, `ir_sha256`, `references`
  [{id, version, sha256}], `provider` {id, model, config_hash}, `quote` {base, retry, approved
  budget}, `compiler_version`, `resolved_voice_id_hash`, and `approved` booleans for each
  gated stage.
- **Trusted source.** The manifest is written by the CLI during approval, never accepted from
  the dashboard or a series file. Review digests must be **recorded**, not derived: no
  current-file fallback in v2.
- **One review record.** Verdict and both digests must come from the **same** review block.
  The parser selects one block (not the last verdict and last digests independently), stores
  `review_record_sha256` over that block's canonical text, and refuses a manifest whose
  verdict, digests and record hash do not agree. Missing, mixed-round or mismatched records →
  refuse. Acceptance tests: newer verdict + older digest pair; older verdict + newer digests;
  partial block.
- **Canonical serialization.** Sorted keys, UTF-8, LF, fixed number formatting; `ir_sha256`
  computed over that canonical form.
- **Frozen inputs.** Voice id, compiler version, provider/model/config and reference versions
  are resolved **at approval** and persisted. Resume compares the current resolution; a
  difference blocks with a re-approval instruction instead of silently recompiling.
- **Preflight first.** Preflight must pass for the exact quote before the approval manifest is
  written; a failed preflight leaves no usable v2 approval on disk. Add a test that a failed
  preflight creates no manifest and a later resume cannot proceed on the old one.
- **Atomic publication.** Write manifest to a temp file in the run dir, fsync, rename; a partial
  temp file is ignored on load. A v2 run with a missing manifest is refused, not treated as v1.
- **Upload expiry.** A refreshed KIE URL is a transport detail: asset id and sha256 stay equal,
  the upload slot records generation and expiry. Resume may refresh URLs without changing
  identity or approval.
- **Legacy.** v1 runs keep their original operation keys (`run_uuid-…`) and loader; v2 never
  reuses a v1 run dir. Downgrading a v2 run to v1 is refused.

### Phase 2 — Previz engine

| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
|---|---|---|---|---|---|---|---|
| P2-1 | Parametric scene library: subject rig, props, environment builders, palette | P1-1 | two different shots produce structurally different scenes | generated-source token tests | old builder fallback | Claude | Codex |
| P2-2 | Camera rig: orbit, pan, push, pull, dolly, tracking, crane, static | P1-1 | golden keyframe table per move; invalid paths rejected | keyframe golden tests | 4-preset path | Claude | Codex |
| P2-3 | Subject action primitives with frame ranges | P2-1 | `place` produces non-camera keyframes | generated-source assertions | static subject | Claude | Codex |
| P2-4 | Renderer interface; Sculta marked still-proxy and refuses motion shots | P2-1..3 | backend recorded in approval; wrong backend refuses | backend contract tests | current stage functions | Claude | Codex |
| P2-5 | Motion-capable six-shot fixture on an offline route (Forma/Blender local where available; otherwise the fixture is marked blocked, not passed) | P2-1..4 | the six shots visibly differ in geometry, blocking, lighting and composition, and show timed action; script checks and visual evidence archived separately | fixture test + archived renders | delete fixture | Claude | Codex |
| P2-6 | Three.js + HyperFrames spike (pinned deps, no paid calls) | P2-1..3 | one IR shot renders to MP4; time and token cost recorded | spike test | delete spike | Claude | Codex |

### Phase 3 — Provider layer

| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
|---|---|---|---|---|---|---|---|
| P3-1 | `VideoProvider` protocol + KIE adapter; mandatory financial gate for every new paid path | P1-0, P1-4 | KIE golden payload equals current output; failure matrix below passes | contract + golden payload + failure matrix | interface unused | Claude | Codex |
| P3-2 | Provider-aware prompt compiler | P1-1, P3-1 | per-provider golden outputs | compiler tests | old compiler default | Claude | Codex |
| P3-3 | Capability-aware selector | P1-0, P3-1 | ineligible provider refused; cost delta in plan | selector tests | remove selector | Claude | Codex |
| P3-4 | Mock alternative adapter (no vendor) | P3-1 | full failure matrix against the mock | contract tests | delete adapter | Claude | Codex |

**Mandatory failure matrix** (applies to P3-1, P3-4, P4-2 and P5-4): cancellation after
submission; charged terminal failure; overage above reservation with further spending blocked;
unknown charge; low balance; exhausted retry; concurrent resume; process death **before** and
**after** the provider id is persisted. A paid path may not ship until every cell passes.

### Phase 4 — Reference engine

| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
|---|---|---|---|---|---|---|---|
| P4-1 | Asset store: stable id, content hash, provenance, licence, provider, expiry | P1-1 | reuse across runs; hash mismatch refuses; licence required | store/tamper tests | delete manifest | Claude | Codex |
| P4-2 | Character sheet / location plate / prop generation adapter, approval-gated, ledgered | P3-1, P3-2, P4-1 | unchanged asset is a no-op; cost appears in ledger | fake-transport tests | disable adapter | Claude | Codex |
| P4-3 | Bind references into compiled prompts and payloads | P3-2, P4-2, P2-5 | character, location **and** prop reuse proven in the payload and in media rendered from an **approved local previz** (not a benchmark arm); if the local renderer is unavailable, the media half is marked blocked, never passed | golden payload + identity fixture | remove binding | Claude | Codex |

### Phase 5 — Quality assurance and selective repair

| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
|---|---|---|---|---|---|---|---|
| P5-1 | Deterministic shot metrics | P1-3 | reproducible on fixtures | metric tests | remove | Claude | Codex |
| P5-2 | Model-assisted rubric with provenance, confidence, human-labeled calibration | P5-1 | evaluator measured against labels; low confidence flagged; never auto-approves | calibration report | disable evaluator | Claude | Codex |
| P5-3 | Per-shot human approval bound to exact candidate and inputs | P5-2, P1-4 | unapproved shot blocks completion | state-machine/tamper tests | delete field | Claude | Codex |
| P5-4 | Selective regeneration: append-only attempts, per-shot budget, dependent invalidation, interrupted promotion | P5-3 | neighbours byte-identical; promotion invalidates final approval; receipts append-only | regen/interruption/hash tests | resume from snapshot | Claude | Codex |
| P5-5 | Variable-duration assembly, transitions, resume and checks together | P1-3, P5-4 | mixed-duration sequence frame-exact through assemble → check → resume | assembly golden + resume | fixed-duration path | Claude | Codex |

### Phase 6 — Dashboard and n8n

| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
|---|---|---|---|---|---|---|---|
| P6-1 | Dashboard: timeline, previz preview, assets, review, selective regen, playback; media access limited to approved run artifacts | P5-1, P5-2, P5-3, P5-4, P5-5 | every action has a CLI verb first; stale approval, unapproved-artifact access, cancel-then-resume behave correctly | interaction, a11y, parity, access/cancel tests | hide routes | Claude | Codex |
| P6-2 | n8n worker boundary: authenticated approval binding plan+budget+run id, durable request mapping, idempotency, replay, status/reconcile | P0-4, P1-4 | duplicate delivery cannot double-submit; restart recovers; cancel-after-submit reconciles the original operation without a second spend | fake-provider duplicate/restart/cancel tests | disable workflow | Claude | Codex |

### Phase 7 — Benchmark and qualification

| Task | Objective | Deps | Acceptance | Tests | Rollback | Owner | Review |
|---|---|---|---|---|---|---|---|
| P7-0a | Capability probe for the exact model under test: **one capped, user-approved** low-cost call behind the P3-1 gate, using the probe-only validation path | P3-1 | dated extract + receipt archived; only that exact configuration is qualified; every other configuration stays provisional | probe + receipt | disable model | Claude | Codex |
| P7-0b | Qualify the experimental alternative adapter: offline contract first, then **one capped, user-approved** live call | P3-1, P3-4, P7-0a | qualification receipt archived; failure leaves adapter disabled | contract + one live probe | disable adapter | Claude | Codex |
| P7-1 | Previz-only paired benchmark (pairs 1, 2, 6) | P2-5, P2-6 | each pair holds its controls; combined changes labelled | harness self-tests | stop | Claude | Codex |
| P7-2 | End-to-end benchmark (pairs 3, 4) under per-arm approval | P4-3, P5-5, P7-1, P7-0a | each arm's exact configuration is qualified before it submits; receipts, retries and failures included; cost per accepted finished second | harness + receipts | stop after any arm | Claude | Codex |
| P7-3 | Provider comparison (pair 5) using the P7-0b-qualified adapter, per-arm approval | P7-0b, P7-2 | same prompt/references/duration; provider is the only variable | harness + receipts | stop | Claude | Codex |
| P7-4 | Production promotion of the winner | P7-3 | promotion is an explicit config change, reversible, with rollback runbook | promotion test | revert config | Claude | Codex |
| P7-5 | Scorecard refresh | P7-1..4 | each score cites an artifact or is blocked | n/a | revert doc | Claude | Codex |

## 3. Benchmark pairs (control → treatment)

| Pair | Control | Treatment | Fixture | Execution route | Held constant | Isolates |
|---|---|---|---|---|---|---|
| 1 | primitive template | IR scene library | 1 shot + 6-shot confirmation | **offline local preview** (Forma/Sculta stills + generated-script diff); JANCTION motion variant only under P7-2 approval | camera preset, palette, duration | geometry/scene construction |
| 2 | existing accepted Blender previz artifact (**no new spend**) | Three.js + HyperFrames render | same IR shot | local/offline | IR, camera path, resolution | renderer output; generation cost not measured |
| 3 | no reference assets | character+location+prop refs | 6 shots, end-to-end | approved paid arm | script, provider, model, duration, audio | reference effect |
| 4 | 3 × 15 s clips | 1 × 45 s clip (if a verified provider supports it) | same story segment | approved paid arm | prompt, refs, resolution | provider + segmentation — **combined change, labelled** |
| 5 | KIE mini | alternative provider | 1 shot, then 6-shot confirmation | approved paid arm | prompt, refs, duration, resolution | provider |
| 6 | static camera | camera path | 1 shot | **offline local preview** (keyframe/source diff); JANCTION motion variant only under P7-2 approval | geometry, palette | camera expressiveness |

Rules: offline pairs run first; **any Blender/JANCTION execution is billable and therefore
belongs to P7-2's per-arm approval, never to the offline protocol**; paid pairs only under their
own approval; one repetition minimum, two when affordable; single-run results report "no
repetition"; reviewer disagreement above one rubric point is adjudicated or reported
unresolved; cost is USD per accepted finished second including failed attempts; npm/npx
provisioning is stated per arm.

## 4. Mission acceptance cases

| Mission requirement | Acceptance case | Phase |
|---|---|---|
| Cinematic IR | mixed-duration sequence (6/9/12 s) with timed camera, action, transition and audio cues passes validate → plan → assemble → check → resume | P5-5 |
| Scene fidelity | six-shot fixture visibly differs in geometry, blocking, lighting, composition and timed action; visual evidence archived separately from script assertions | P2-5 |
| Character / location / prop consistency | each reused across ≥2 shots and proven in payload **and** media from approved local previz | P4-3 |
| Provider independence | video swap proven with mock at P3 and with a qualified experimental adapter at P7; image/TTS remain vendor-bound unless a later phase adds adapters — stated in release criteria | P3, P7 |
| Semantic QA | evaluator calibrated on human labels; provenance/confidence recorded; adjacent-shot failure **and** episode-level narrative continuity failure both caught by human review | P5-2 |
| Financial safety | full failure matrix passes for every new paid path, both entry points | P3-1, P4-2 |
| Automation | duplicate delivery and cancel-after-submit cannot double spend; approval binds plan+budget+run | P6-2 |
| Benchmark | pairs in §3, with uncertainty and blocked cells reported | P7 |

## 5. Release gates

Spend safety, content approval, artifact integrity and recovery are gates. A phase cannot ship
if a gate test **for the surface it changes** fails. Open exceptions have owner tasks (P0-5,
P1-4, P3-1/P3-4) and must be closed, or the path excluded from the new paid surface, before the
phase that touches it ships. Scorecard §1 uses the same rule.

## 6. Architecture decision records

ADR-001 IR v2 · ADR-002 previz renderer interface · ADR-003 Three.js/HyperFrames verdict ·
ADR-004 reference asset contract · ADR-005 provider interface and quoting ·
ADR-006 quality scoring and human checkpoint · ADR-007 regeneration and invalidation ·
ADR-008 approval/resume v2 · ADR-009 n8n worker boundary.

## 7. Explicit non-goals

- No service split of `long_pipeline.py` for its own sake.
- No paid subscription before P7 shows a benefit.
- No live n8n workflow edit; duplicates only.
- No local-render default without measurement.
- No AI score as quality proof without human confirmation.
- No variable-duration or 2.5 paid execution before its capability evidence and P5-5 exist.
