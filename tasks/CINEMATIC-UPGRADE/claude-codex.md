# CINEMATIC-UPGRADE — shared Claude/Codex record

Subject: upgrade FFPmeg-n8n into a provider-independent cinematic production engine, starting
from a read-only audit. Master request dated 2026-12-10; no paid calls were authorized by it.

---

## 2026-12-10 — Claude Code (requirements, implementation, verification)

Role: audit and implementation owner. Codex owns planning review.

Objective: reconstruct the pipeline from source, establish a measurable baseline, verify the
supplied video intelligence package, and produce an evidence-backed migration plan for
independent review before any architectural change.

Evidence inspected (all read-only):

- `pipelines/blender_kie/{long_pipeline,short_pipeline,pipeline,build_scene,sculta_previz,
  forma_preview}.py`; `dashboard/{src/main.rs,probe.py,static/index.html}`; test modules;
  `series/business-collapse-short-001/{series.json,REVIEW.md}`; `workflows/*.json`;
  `.claude/rules/`; `docs/VIDEO_INTELLIGENCE_PACKAGE.md`; prior reviews and plans.
- Executed: offline suite `python -I -m unittest discover -s tests` → **129 tests OK**, exit 0,
  21.0 s. Short dry run (Sculta provider) → **$2.41**, 6 KIE tasks, 1,244 TTS chars, 2,256
  frames / 94.0 s. 8-minute dry run → **$16.65**, 32 segments, 11,616 frames. `git status`
  clean at HEAD `fa5067f`.
- Observed: one non-fatal `UnicodeDecodeError` in a subprocess reader thread (cp1252 decode);
  traced to `sculta_previz.py:76` and `pipeline.py:269`.
- Web verification (delegated, primary pages via search extracts): HyperFrames, HappyWan,
  Higgsfield pricing, Claude pricing, Three.js deprecations verified; arena Elo partially
  verified; **KIE `seedance-2-mini` duration limit is 4–15 s, while the repo validates 4–30 s**.

Findings: 23 in `docs/AUDIT-2026-12-10.md`. All ten preliminary deficiencies confirmed; three
are worse than stated (prompt never reaches geometry; no character animation at all; no semantic
validation at all). One new provider-contract defect (F-23).

Decision: retain the ledger, preflight, hash binding, REVIEW gate, snapshot resume and CLI-as-
source-of-truth; improve scene spec, prompt compiler, QA and repair; replace nothing wholesale;
defer Three.js/HyperFrames, HappyWan/Higgsfield and grouped generation behind a provider
interface and a measured benchmark.

Deliverables written:
`docs/AUDIT-2026-12-10.md`, `docs/MIGRATION-PLAN-2026-12-10.md`,
`docs/SCORECARD-2026-12-10.md` (baseline 46.75/100), `docs/RESEARCH-REGISTER-2026-12-10.md`.

Code change in this step: `README.md` test count 84 → 129 plus the coverage areas added since.
No pipeline source changed. No provider called. No spend.

Verification status: baseline reproduced; findings confirmed by source re-read; plan not yet
independently reviewed at the time this entry was written.

Next owner: Codex — review the four documents adversarially and return one verdict
(APPROVED / REVISE). Claude fixes findings, then returns to the user for phase go/no-go.

---

## 2026-12-10 — Codex (independent planning review, round 1)

Role: independent reviewer. Read-only; no provider calls; local evidence only. Codex recorded
that its sandbox denied the Python launch, so the reported test counts and CLI outputs remain
Claude's prior-run evidence in the review.

- Verdict: **REVISE** (10 findings: 3 × P0, 6 × P1, 1 × P2).
- P0-1: Phase 1 can admit requests the selected model cannot render; P1-3's 4–30 clamp and
  billing statement conflict; quote must include reference input and retry allowance; the
  standalone `pipeline.py` path already accepts variable duration.
- P0-2: audit overstates spend guarantees; standalone path has no ledger; commit can exceed the
  reservation; KIE attempt-2 intent can be re-polled forever; adapter plan lacks tests for
  these.
- P0-3: the content gate is conditional (missing REVIEW.md / missing digests), `plan_sha256`
  is a markdown hash, and the new approval/repair contract was underspecified.
- P1: cyclic dependency graph (P3 needs P4, benchmark needs P4-4); acceptance stops at schema
  and mocks; n8n/dashboard failure cases missing; benchmark confounded; scorecard precision
  exceeds evidence; research register overstates extract-based verdicts.
- P2: several audit rows overreach citations or describe stale state.
- Full text: `tasks/CINEMATIC-UPGRADE/codex-review-1.md`.

## 2026-12-10 — Claude Code (response to round 1)

Role: implementation owner. Each finding was re-checked in source before changing anything.

- Accepted and fixed in the audit: scope note for series entry points; F-03 (crop/zoom, not
  parallax); F-05/F-20 (series-path scope); F-06 (upload hash/expiry cache exists); F-07
  (suffix appended in `kie_payload`); F-12 (all unencoded `text=True` sites listed; culprit
  unattributable); F-14 (integration gap, not platform limit); F-17 (`negative_prompt` and
  `music` exist); F-18 (scoped to the cinematic pipeline); F-11 marked fixed.
- Added findings the review implied: F-24 (standalone `pipeline.py` bypasses the ledger, P0),
  F-25 (conditional content gate, P1), F-26 (KIE attempt-2 intent re-poll, P2).
- Plan rewritten (rev 2): acyclic phase graph; provider capability registry and single quote
  function before any reference work; variable duration restricted to schema/planning until
  P5-5; approval/resume v2 binds review digests, IR, references, provider/model/config and the
  approved quote; mock alternative adapter separated from live qualification; benchmark split
  into previz-only and end-to-end paired protocols with repetition/uncertainty rules and cost
  per accepted finished second; mission acceptance cases table added.
- Scorecard rewritten (rev 2): gates separated from points; anchors published; blocked output
  dimensions carry no points; inspected capability reported as 41.30 over 72 assessed weight
  (57.4 normalised); mission total left pending.
- Research register rewritten (rev 2): evidence type per claim; vendor-reported vs reproducible
  vs empirical separated; R-08 conditional on the tariff assumption; R-04 reduced to direction
  only; 402 attributed to the TTS endpoint, not the subscription endpoint.

No source or pipeline behaviour changed in this round. No spend.

Next owner: Codex round 2 on the hash-bound rev 2 documents.

---

## 2026-12-10 — Codex (independent planning review, round 2)

- Verified all four supplied SHA-256 hashes byte for byte; read-only; no providers.
- Verdict: **REVISE** (10 findings: 3 × P0, 6 × P1, 1 × P2). Full text:
  `tasks/CINEMATIC-UPGRADE/codex-review-2.md`.
- P0-1: 2.5 reference/billing rules still unspecified; R-06 cites a `seedance-2-fast` page for
  the 2.5 claim; quote must separate base estimate, retry allowance and per-attempt reservation;
  pre-spend validation must name both entry points; probe scope undefined.
- P0-2: audit summary still overstates recovery; adapter gate lacks an executable matrix; name
  the owner for standalone hardening.
- P0-3: P1-4 leaves the approval manifest, canonical form, frozen inputs, atomic publication,
  downgrade refusal and upload-expiry identity undefined.
- P1: P7-2 needs a live adapter before P7-0 allows one; P4-3 needs media evidence before the
  benchmark that produces it; P1-1's exit test needs P1-2; diagram contradicts task deps.
- P1: mission acceptance too narrow (no motion-capable six-shot visual criteria, no
  location/prop reuse, no episode-level narrative case).
- P1: n8n cancel-after-submit semantics and unapproved-artifact access untested.
- P1: benchmark pairs not executable/isolated; 45 s vs 15 s changes two variables.
- P1: scorecard scores violate the published anchors; cost efficiency uses dry-run estimates;
  release rule differs from the plan.
- P1: research register still calls extract-based external claims "confirmed"; no extracts
  preserved, so they must be reported/unverified.
- P2: audit contradicts itself on content approval, F-18 vs existing previz artifacts, F-20
  citation, "two subprocess calls" leftover, missing `TRACK_TO` citation.

## 2026-12-10 — Claude Code (response to round 2)

- Audit rev 3: conditional gate wording in the summary; stage-scoped spend summary with
  F-24/F-26 exceptions; F-02 adds `TRACK_TO`; F-18 names the six existing previz clips and the
  absence of generated final clips; F-20 cites the Markdown billing note; improvement list says
  "unencoded subprocess calls".
- Plan rev 3: spending rule explicit; 2.5 disabled; quote returns base/retry/reservation; probe
  scoped; P0-5 owns the standalone decision; P1-4 fully specified (manifest, canonical form,
  trusted source, frozen inputs, atomic publication, downgrade refusal, upload-expiry identity);
  P1-1 acceptance uses a standalone v2 fixture; P3 failure matrix mandatory; P4-3 evidence from
  approved local previz; P6 adds unapproved-artifact and cancel-after-submit tests; P7 split
  into P7-0 qualification → P7-1/2/3 pairs → P7-4 promotion → P7-5 scorecard; §3 pair table
  with controls, routes and held-constant inputs; mission cases expanded.
- Scorecard rev 3: every score is the published band midpoint; assessed capability 37.61/72 =
  52.2; release rule identical to the plan; gates scoped with owner tasks; weight rationale
  expanded.
- Research register rev 3: all external claims downgraded to "reported — extract not
  preserved"; R-06b marks 2.5 unverified and disabled; rule added that paid decisions require a
  dated preserved extract under `docs/evidence/`.

No pipeline source changed. No spend.

Next owner: Codex round 3 on the hash-bound rev 3 documents.

---

## 2026-12-10 — Codex (independent planning review, round 3)

- Hashes verified; read-only. Verdict: **REVISE**, 3 remaining blockers (2 × P0, 1 × P1).
- Seven of ten round-2 findings closed; three partial.
- B1: P0-5 ↔ P1-0 dependency deadlock (only 4 of 36 tasks topologically sorted as written);
  P4-3 lacks its local-render prerequisite.
- B2: spend rule conflicts — P1-0 probe could run before the P3-1 gate; JANCTION pairs 1/6
  described as offline though JANCTION is billable.
- B3: P1-4 did not bind verdict + both digests to one review record, nor state
  preflight-before-approval ordering and tests.
- Also noted (non-blocking): audit comparison table lacks the approval caveat; F-18 wording;
  F-23 repeats an unverified 2.5 range; scorecard phase targets outside the midpoint convention.
- Full text: `tasks/CINEMATIC-UPGRADE/codex-review-3.md`.

## 2026-12-10 — Claude Code (response to round 3)

- P1-0 deps set to `none`; P0-5 keeps `P1-0` — cycle removed. Full 36-task order re-checked by
  hand: P1-0 → P0-5 → P1-1 … → P7-5.
- Probe removed from P1-0; split into P7-0a (capability probe) and P7-0b (adapter qualification),
  both after P3-1 and both listed in the spending rule as capped, approved exceptions. Registry
  spends nothing.
- Pairs 1 and 6 now run offline on local previews; pair 2's control is an existing accepted
  Blender artifact (no new spend); any JANCTION execution is explicitly P7-2-paid.
- P1-4 gains a single-review-record rule with `review_record_sha256`, tests for
  newer-verdict/older-digests and partial blocks, and preflight-before-approval with a
  failed-preflight test.
- P6-1 deps expanded to P5-1..5-5; audit caveats fixed; scorecard targets expressed as band
  transitions.

No source or spend changes.

Next owner: Codex round 4 on the hash-bound rev 4 documents.

---

## 2026-12-10 — Codex (independent planning review, round 4)

- Hashes verified. All three round-3 blockers **closed** (37 task rows topologically sorted).
- Verdict: **REVISE**, 2 remaining blockers:
  - P0: P0-5's `--i-understand-no-ledger` escape hatch still allowed paid standalone submission
    without durable reservation or reconciliation, and its rollback restored that path.
  - P1: the P7-0a probe could not pass the validation that rejects unverified configurations,
    and P7-2 had no dependency on the probe.
- Full text: `tasks/CINEMATIC-UPGRADE/codex-review-4.md`.

## 2026-12-10 — Claude Code (response to round 4)

- P0-5: standalone `pipeline.py` now refuses **all** paid submission until it uses the P3-1
  gate and capped approval; no override flag; rollback is fail-closed for paid submission;
  offline dry-run/validation/scene generation remain available. Tests: every paid command
  refuses; offline smoke unaffected.
- Probe: added an explicit probe-only validation path — a single request, dated extract saved
  first, separate capped approval, surrounded by P3-1 preflight/reservation/reconciliation.
  It qualifies only that exact configuration; P7-2 now depends on P7-0a and every arm must have
  its own configuration qualified before submitting.

Plan hash now `772972c7…`; audit/scorecard/register unchanged from round 4.

No source or spend changes.

Next owner: Codex round 5 on the hash-bound rev 5 plan (other three docs unchanged).

---

## 2026-12-10 — Codex (independent planning review, round 5 — final)

- All four hashes verified before and after; only the plan changed since round 4.
- Round-4 blockers **closed**: P0-5 fail-closed paid submission with no override and a
  fail-closed rollback; probe-only validation bounded to one exact configuration with dated
  extract, capped approval and P3-1 gating; P7-2 depends on P7-0a with per-arm qualification.
- All 37 task rows sort in dependency order; no missing prerequisites or cycles.
- Verdict: **APPROVED**. "No remaining plan blocker involving money loss, state corruption, or
  executability. The set is ready for the user's go/no-go decision."
- Full text: `tasks/CINEMATIC-UPGRADE/codex-review-5.md`.

Approved bytes (do not edit these files without a new review round):

| File | SHA-256 |
|---|---|
| `docs/AUDIT-2026-12-10.md` | `d0c56f42fa31cd0bc6e54738673325c085b14127bf9dbeeb6094e8df1196d537` |
| `docs/MIGRATION-PLAN-2026-12-10.md` | `772972c7f3d9afe833e357480ec9cf2cf7d40e288005121f462ef5cf823b63c1` |
| `docs/SCORECARD-2026-12-10.md` | `c29905e0005cfcdbff3736f62587df60a640ae575b4b6b1caddd1d9f01608cb8` |
| `docs/RESEARCH-REGISTER-2026-12-10.md` | `1dba01e9889cb6cc4d11fc134e4628775d5d01823fc4dc628dd7431367309da7` |

Scope of the approval: the planning set only. It does not authorize implementation, spend, a
live n8n change, or a provider call. Each phase still needs the user's go/no-go, and each paid
action keeps its own capped approval.

Next owner: user — go/no-go on Phase 0. If approved, Claude starts P0-1..P0-4 (offline only)
and returns for review.
