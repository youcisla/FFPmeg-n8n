# Script review log - business-collapse-short-001

Append-only. Do not rewrite prior entries.

## 2026-12-06 - setup

- Host: Claude Code.
- Author: Claude.
- Reviewer: not yet assigned. Independent review is REQUIRED before any paid run; this file
  records local pre-checks only and is not an approval.
- Plan files: `PLAN-SHORT.md`, `docs/SHORT-PIPELINE-DASHBOARD-BRIEF.md`.
- Script file: `pipelines/blender_kie/series/business-collapse-short-001/script.md`
- Series file: `pipelines/blender_kie/series/business-collapse-short-001/series.json`
- Authorization: local validation only. No render, no TTS call, no KIE/JANCTION call, no spend.
- Scope: 6 x 15 s narration segments for a 1:34 Blockbuster case study, 25-42 words each.

Local pre-checks (executed 2026-12-06):

- Script SHA256:
  `9879a6b6526f72f344f4cb31f2732f587e5c1282457862a419036456053d6a6d`
- `short_pipeline.py plan --dry-run` exit 0: 6 JANCTION jobs, 6 KIE tasks, 6 TTS requests.
- Narration words per segment: 35, 38, 36, 36, 40, 41 (all within 25-42).
- Total narration: 1,325 characters; TTS estimate $0.27 at $0.0002/credit.
- Derived timeline: 2,256 frames, 94.0 s, 480x854, 24 fps.
- Estimated dry-run cost: $3.14 (JANCTION $0.72, KIE $2.16, TTS $0.27), within the $20 budget.
- Fact notes document confidence per claim; no quotes or exact unverified figures are asserted.
- Pipeline validation passes with `segments_range=(1, 32)`; the 8-minute validator still
  rejects a 6-segment series by design.

## Pending

- Independent review (Codex) has not run. Status: DRAFT, not approved.
- A paid run remains blocked until the reviewer records an APPROVED verdict here and the user
  states a budget.

## 2026-12-06 - independent content review

- Host: Codex.
- Author and role: Codex, independent reviewer.
- Objective: independent content and offline consistency review before any paid run.
- Evidence inspected, in order:
  `pipelines/blender_kie/series/business-collapse-short-001/script.md`,
  `pipelines/blender_kie/series/business-collapse-short-001/series.json`,
  this `REVIEW.md`, `PLAN-SHORT.md`, `docs/SHORT-PIPELINE-DASHBOARD-BRIEF.md`,
  and `pipelines/blender_kie/series/business-collapse-001/script.md` (house style).
- Verdict: **REVISE**. Mechanical content checks pass; the factual and metadata findings
  below must be addressed before content approval.
- Boundaries: local file inspection and standard-library Python calculations only. No web
  browsing, provider calls, TTS, KIE/JANCTION calls, render, or spend. Factual assessment uses
  the reviewer's existing knowledge; it is not a new source-verification exercise.

Numbered findings:

1. **Segment 01 - unsupported founding promise.** The 1985/David Cook/Dallas opening is
   high-confidence common knowledge. The additional promise of "no waiting lists" and a
   store built "entirely around what customers wanted to watch" is not established by the
   fact notes. Although not formatted as a quotation, this attributes a specific promise
   and intention to the founder. Remove the unsupported details or replace them with a
   supportable description. Acceptance: both narration copies retain the established
   founding facts without an invented promise or absolute customer-focus claim.
2. **Segment 02 - unsupported late-fee outcome.** Thousands of stores and substantial
   late-fee revenue are reasonable qualitative claims. The assertion that a customer
   repeatedly paid until fees exceeded the tape's value describes a specific fee outcome
   not established here or high-confidence common knowledge; "a quiet fortune" also implies
   profitability beyond the fact note's support. Remove the over-value anecdote and use
   neutral wording about late-fee revenue. Acceptance: the spoken narration makes no
   unverified claim about cumulative charges or their relationship to a tape's value.
3. **Segment 03 - reported offer presented as settled fact, with invented decision detail.**
   The fact notes correctly classify the 2000/$50 million Netflix sale proposal as a
   reported retrospective account, but neither narration copy says "reportedly" or gives
   equivalent attribution. "The board passed" is more specific than the commonly reported
   rejection by Blockbuster leadership, and the explanation that the offer "looked like a
   distraction" asserts an unestablished motive. Hedge the offer in the narration, avoid
   assigning a formal board decision, and remove or clearly identify the motive as
   interpretation. Acceptance: both narration copies carry the reported qualification and
   do not invent a decision-maker or rationale. The setup entry's blanket claim that no
   exact unverified figures are asserted is too strong for the current unhedged wording.
4. **Segments 04-06 - overconfident explanation of the collapse.** The physical-store cost
   comparison is sound, as are the 2010 bankruptcy and roughly $320 million Dish acquisition
   in 2011. However, the progression from broadband/streaming to "what a business ignores"
   and a lack of "willingness to change" implies Blockbuster simply refused to adapt.
   Blockbuster did pursue online/DVD-by-mail services and change its late-fee policy; those
   efforts did not avert failure. "Had ... the cash" also needs a time qualification or
   removal beside the script's own debt account. Preserve the short format by making the
   lesson about an unsuccessful or insufficient transition under legacy costs and debt,
   rather than categorical unwillingness. Acceptance: the narration acknowledges attempted
   adaptation and does not present streaming or management unwillingness as the established
   sole cause. This also follows the Kodak house style's explicit distinction between
   failed adaptation and simply ignoring a new technology.
5. **Format metadata - voice selection disagrees.** `script.md` says "Voice ID chosen at
   render time", while `series.json` already supplies a concrete `voice.voice_id`. The
   provider, model, stability, and similarity settings otherwise agree. Acceptance: clarify
   in the script whether the JSON voice is the selected voice or a pending selection;
   synchronize the documented state without making a voice call.

Offline verification (executed 2026-12-06):

- Raw-byte script SHA256:
  `9879a6b6526f72f344f4cb31f2732f587e5c1282457862a419036456053d6a6d`.
  Matches the setup entry exactly.
- Extracted all six Markdown narration/visual pairs and compared them with the JSON in
  order: narration matches exactly for every shot; visual text matches after ignoring its
  terminal full stop. Shot IDs `b01` through `b06` are unique.
- Narration word counts, using whitespace splitting with `mail-order` counted as one word:
  **35, 38, 36, 36, 40, 41**; total **226**. Both files agree with the setup entry, and each
  segment satisfies the 25-42 word requirement.
- These counts are plausible for 15 s shots. Reaching the 14.5 s narration ceiling requires
  about 145-170 words/minute, with segment 06 the tightest. Actual 10.0-14.5 s voice durations
  are unverified without audio; word counts alone do not prove the selected voice fits.
- Total narration characters, excluding separators between segments: **1,325**, matching
  the setup entry. At the plan's rate, 1,325 x $0.0002 = **$0.265**, displayed as about $0.27.
  This verifies arithmetic against the local rate, not current provider pricing or billing.
- Six 15 s shots supply 90 s of story; two 2 s cards give **94.0 s / 2,256 frames** at 24 fps.
  Segment timestamps run continuously from 0:02 to 1:32 and leave 2 s for the outro. This
  agrees with the script, JSON inputs, PLAN-SHORT formula, and brief's six-shot episode.
  Output dimensions **480x854**, KIE model/resolution/aspect ratio/audio flag, and voice
  settings apart from selection status agree with the plan.
- Camera sequence: **pan, push, static, orbit, pan, push**. All are in the allowed blockout
  vocabulary. Visual directions describe abstract figures/props and request no text,
  numbers, logos, identifiable real people, or archival footage. The script explicitly
  prohibits those elements. Actual generated visuals remain unverified.
- The recorded dry-run exit status, validator behavior, provider-job counts, and full cost
  estimate were not re-executed in this content review. Six tasks of each kind are consistent
  with the plan's one-task-per-shot contract; prior execution claims remain historical.
- The brief's dashboard implementation approval is separate from this episode's content
  approval and does not clear these findings. The JSON's $20 budget is configuration, not
  evidence of explicit user authorization for a paid run.
- Append-only verification: the original review-log bytes were retained unchanged. Script,
  series JSON, plans, and the long episode were not edited.

Next owner: Claude to revise the script, JSON, and fact notes consistently, clarify voice
selection status, recompute the script hash/counts, and return for independent review.
Status remains **not approved for a paid run**. No provider calls are authorized by this entry.

## 2026-12-07 — Claude Code (revision in response to the Codex review)

- Author: Claude. Status: revised draft, returned for independent re-review. Not an approval.
- Findings addressed:
  1. Segment 01: removed the unsupported "no waiting lists" promise and the absolute
     customer-focus claim; the store-format description is stated qualitatively and recorded
     in the fact notes.
  2. Segment 02: removed the unverified claim that late fees exceeded a tape's value; the
     narration keeps the widely reported revenue point and describes the standard per-day
     mechanic only.
  3. Segment 03: replaced "the board passed" with "Blockbuster declined" and hedged the offer
     and the motive with "reportedly"; the fact note records it as reported, not audited.
  4. Segments 05-06: credited the online-service attempt and removed the "unwillingness to
     change" framing; the lesson is now the cost of the store base against the shift.
  5. Voice metadata: script.md now points to the selected voice ID in series.json instead of
     saying it is chosen at render time.
- Revised local checks (executed 2026-12-07):
  - Script SHA256: 62ad4c4459b35e361812a165d894e85f9db0901f562a4a1778b1010631bda36e
  - Narration words per segment: 36, 36, 37, 31, 35, 36 (all within 25-42).
  - Total narration: 1,248 characters; TTS estimate $0.25 at $0.0002/character.
  - Markdown and series.json narrations match exactly.
  - short_pipeline.py plan --dry-run exit 0: 6 JANCTION jobs, 6 KIE tasks, 6 TTS requests,
    2,256 frames, 94.0 s, $3.13, within the $20 budget.
- Status: DRAFT. A paid run remains blocked until the independent reviewer records an
  APPROVED verdict here and the user states a budget.

## 2026-12-07 - independent content review, round 2

- Host: Codex.
- Author and role: Codex, independent reviewer.
- Objective: independently assess Claude's 2026-12-07 revision against the round-1 findings,
  the content requirements, and the current files before any paid run.
- Evidence inspected:
  `pipelines/blender_kie/series/business-collapse-short-001/script.md`,
  `pipelines/blender_kie/series/business-collapse-short-001/series.json`,
  this `REVIEW.md` including both round-1 and Claude's revision entries, `PLAN-SHORT.md`,
  `docs/SHORT-PIPELINE-DASHBOARD-BRIEF.md`, and
  `pipelines/blender_kie/series/business-collapse-001/script.md` (house style).
  Repository instructions and the existing dashboard handoff were also consulted for scope.
- Verdict: **REVISE**. Hashes, counts, file agreement, visual directions, and offline pacing
  checks pass. Two factual-precision findings remain below.
- Boundaries: local file inspection and isolated standard-library Python calculations only.
  No web browsing, provider calls, balance probes, TTS, KIE/JANCTION calls, rendering, or
  spend. Historical assessment uses existing knowledge and local evidence, without fresh
  external source verification. No pipeline command or provider adapter was executed.

Numbered findings:

1. **Segment 02 - the replacement fee mechanic is still too specific for its evidence.**
   The over-tape-value anecdote and "quiet fortune" are gone, addressing the original
   overstatement. However, "paid a daily charge until the tape came back" now asserts a
   uniform daily/until-return charging rule. Rental periods, extended-viewing charges,
   and treatment of unreturned items depended on the applicable policy; the local fact
   note supplies no period-specific policy evidence and itself labels this claim medium
   confidence. The unqualified rule therefore does not meet the requested high-confidence
   or explicitly reported standard. Retain the qualitative late-fee revenue point and
   describe overdue rentals without specifying an unverified accrual rule, or qualify a
   supported historical account as reported.
   Acceptance: both narration copies avoid a blanket daily/until-return rule, and the fact
   note supports the wording actually spoken. Retain 25-42 words and recompute evidence.

2. **Segment 06 - "The stores closed" overstates the sale's aftermath.**
   The approximately $320 million Dish acquisition in 2011 is acceptable. The following
   unqualified sentence can imply the entire store network closed as an immediate result
   of that acquisition. Stores continued operating after the sale; Dish's later closure
   of its remaining company-owned US stores was announced in 2013, and independently
   operated/franchised stores were a separate category. The narration needs scope and
   chronology, without requiring an extra date in this short format. For example, describe
   the store network shrinking over the following years rather than universal closure.
   Acceptance: both narration copies distinguish the 2011 acquisition from subsequent
   closures and avoid implying that every Blockbuster store closed. Update the fact note
   and recompute evidence after editing.

Round-1 dispositions:

- **S1 founding promise: resolved.** The unsupported "no waiting lists" promise and absolute
  customer-focus claim are removed. Dallas, David Cook, 1985, and the qualitative larger,
  brighter, family-friendly format are acceptable at this review's common-knowledge level.
- **S2 late fees: partially resolved.** Qualitative revenue wording replaces the unsupported
  profitability/outcome language; the new policy assertion is finding 1.
- **S3 offer and decision: resolved at the requested reported-account standard.** The 2000/
  $50 million proposal is explicitly "reportedly" offered; "Blockbuster declined" replaces
  a formal board decision. The interpretation that the offer looked unnecessary is also
  explicitly "reportedly" framed. It is not treated here as a verified motive or quotation.
- **S4-S6 adaptation explanation: resolved as to the original finding.** The script credits
  the online-service attempt and the attempted response, removes the unsupported cash claim,
  and connects the outcome to legacy stores and debt. The closing store-cost metaphor is
  editorial interpretation consistent with the Kodak house style, not a claim that the
  company simply refused to change. The separate closure wording is finding 2.
- **Voice selection: resolved.** The script now identifies the JSON as the selected voice
  record; provider, model, stability 0.5, and similarity 0.75 agree. No voice was called.

Independent offline verification (executed 2026-12-07):

- Current raw-byte script SHA256:
  `62ad4c4459b35e361812a165d894e85f9db0901f562a4a1778b1010631bda36e`.
  Matches Claude's 2026-12-07 revision entry exactly. The older setup/round-1 hash identifies
  the superseded draft and is correctly preserved as historical evidence.
- Current raw-byte series JSON SHA256:
  `4550e5d5f3fa831108ad4470a0556ff878815548d5fabf1a770be77defa98e9f`.
  Recorded here to identify both inputs reviewed.
- Extracted all six Markdown narration/visual pairs with Python regular expressions and
  parsed the JSON with the standard library. Every narration matches exactly in order;
  every visual matches its JSON prompt after ignoring the terminal full stop.
  Shot IDs are uniquely and consecutively `b01` through `b06`.
- Whitespace word counts, with `mail-order` counted as one word:
  **36, 36, 37, 31, 35, 36**; total **211**. All satisfy 25-42 and match Claude's entry.
- Narration characters per segment, excluding inter-segment separators:
  **200, 187, 247, 181, 220, 213**; total **1,248**, matching Claude's entry.
  Local-plan arithmetic is 1,248 x $0.0002 = **$0.2496**, displayed as about **$0.25**.
  This confirms arithmetic only, not current provider prices or actual billing.
- Reading each segment in 14.5 s requires approximately **149, 149, 153, 128, 145, 149
  words/minute**. These are plausible documentary rates for 15 s shots, including a 0.5 s
  tail. Spoken expansion of numeric years and pauses still affects timing. Actual
  10.0-14.5 s narration durations cannot be certified without audio and remain unverified.
- Independently checked every timestamp interval: six continuous 15 s segments from
  **0:02 to 1:32**, with a 2 s title and 2 s outro. Total **94.0 s / 2,256 frames** at
  **24 fps**, matching the JSON, script, plan formula, and six-shot brief. The brief's
  "90 s" denotes the story duration; cards account for the additional four seconds.
- Dimensions **480x854**, 15 s shot duration, Seedance Mini model/resolution/aspect ratio,
  generated audio disabled, and documented voice settings agree across the relevant inputs.
- Camera sequence **pan, push, static, orbit, pan, push** uses the allowed vocabulary.
  Shelves, blocks, capsule/abstract figures, and unlabeled props follow the house-style
  blockout directions. Visuals request no text, numbers, logos, identifiable real people,
  or archival footage; the script explicitly prohibits them. Narrated brand names and
  historical people are not requests to depict branded assets or real people.
  Generated visual compliance remains unverified without a render.
- Claim-by-claim assessment: founding/format, qualitative scale and fee revenue, the
  explicitly reported offer/interpretation, the broad shift toward home viewing, the
  store-cost contrast with Netflix, the online-service attempt, 2010 bankruptcy/debt
  pressure, and the qualified 2011 acquisition amount are acceptable at the stated offline
  review standard. The broadband/streaming transition is compressed rather than dated
  precisely; "but late" is an editorial assessment of the response, not an asserted launch
  date. No additional blocking timing contradiction was established. The fee-policy and
  blanket-closure assertions are the exceptions, covered by findings 1 and 2.
- Claude's recorded dry-run exit status, job counts, and full $3.13 estimate were not
  re-executed. Six jobs/tasks/requests are consistent with six shots, and the recorded
  duration/frame totals match independent arithmetic; historical execution remains historical.
- Append-only verification: the original review-log byte prefix was retained unchanged.
  Script, JSON, both plan/brief documents, and the long episode were not edited.

Next owner: Claude to address findings 1 and 2 consistently in the narration and fact notes,
recompute the hash/counts, and return for independent review. Status remains **not approved
for a paid run**. Dashboard/code approval and a configured $20 budget do not constitute
episode-content approval or explicit user authorization to spend.

## 2026-12-07 — Claude Code (revision 2 in response to the round-2 Codex review)

- Author: Claude. Status: revised draft, returned for independent re-review. Not an approval.
- Findings addressed:
  1. Segment 02: removed the unqualified per-day charging rule; the narration keeps only the
     widely reported late-fee revenue point and the definitional fact that late returns cost
     extra. The fact note no longer claims a specific mechanic.
  2. Segment 06: replaced "The stores closed" with "The network kept shrinking", which does
     not imply that the whole network closed at the 2011 sale or that every store shut.
- Revised local checks (executed 2026-12-07):
  - Script SHA256: 7d049766eab090e3897d8a0a51697df8e44a1c94314d2fb85d2bde3495e77fd9
  - Narration words per segment: 36, 31, 37, 31, 35, 37 (all within 25-42).
  - Total narration: 1,244 characters; TTS estimate $0.25 at $0.0002/character.
  - Markdown and series.json narrations match exactly.
  - short_pipeline.py plan --dry-run exit 0: 6 JANCTION jobs, 6 KIE tasks, 6 TTS requests,
    2,256 frames, 94.0 s, $3.13, within the $20 budget.
- Status: DRAFT. A paid run remains blocked until the independent reviewer records an
  APPROVED verdict here and the user states a budget.


## 2026-12-07 - independent content review, round 3

- Host: Codex.
- Author and role: Codex, independent reviewer.
- Objective: independently review Claude's revision 2, close or retain the two round-2
  findings, and check the complete current episode before any paid run.
- Evidence inspected:
  `pipelines/blender_kie/series/business-collapse-short-001/script.md`,
  `pipelines/blender_kie/series/business-collapse-short-001/series.json`,
  all prior entries in this `REVIEW.md`, especially Claude's 2026-12-07 revision-2 entry,
  `PLAN-SHORT.md`, `docs/SHORT-PIPELINE-DASHBOARD-BRIEF.md`, and
  `pipelines/blender_kie/series/business-collapse-001/script.md` (house style).
  Repository instructions, the ticket-collaboration skill, and the existing dashboard
  handoff were also consulted for scope; earlier implementation approval is separate.
- Verdict: **APPROVED** for the current episode's content and offline consistency.
  Both round-2 findings are resolved. No new blocking factual, timing, or consistency
  finding was identified under the requested common-knowledge/reported-account standard.
- Boundaries: local file inspection and standard-library Python calculations only. No web
  browsing, provider calls, balance probes, TTS, KIE/JANCTION calls, rendering, or spend.
  No pipeline command or provider adapter was executed. Historical assessment uses existing
  knowledge and local evidence, without fresh external source verification.

Round-2 dispositions:

1. **Segment 02 - per-day late-fee mechanic: resolved.** Both narration copies now say
   "Customers who returned tapes late paid extra, and that income added up." This retains
   the qualitative late-fee revenue point without a daily/until-return rule, cumulative
   over-value anecdote, or asserted profitability. The fact note now explicitly avoids
   a specific charging rule. This is acceptable at the common-knowledge level.
2. **Segment 06 - universal immediate closure implication: resolved.** Both narration copies
   replace "The stores closed" with "The network kept shrinking." The approximately
   $320 million 2011 acquisition remains distinct from subsequent network contraction;
   the wording neither says every store closed nor assigns universal closure to the sale.
   No new precise closure date or unsupported claim about surviving stores is introduced.

Independent offline verification (executed 2026-12-07):

- Current raw-byte script SHA256:
  `7d049766eab090e3897d8a0a51697df8e44a1c94314d2fb85d2bde3495e77fd9`.
  Matches Claude's revision-2 entry exactly. Earlier hashes/counts identify superseded
  drafts and remain preserved as historical evidence.
- Current raw-byte series JSON SHA256:
  `10129543d55ee414870bfca386dd31412d4e9245f88c4edf909a4ac517ac51be`.
  Recorded here to identify both inputs reviewed.
- Parsed JSON and independently extracted all six Markdown narration/visual pairs.
  Narrations match exactly in order; visuals match JSON prompts after ignoring the terminal
  full stop. Shot IDs are uniquely and consecutively `b01` through `b06`.
- Whitespace word counts, with `mail-order` counted as one word:
  **36, 31, 37, 31, 35, 37**; total **207**. Every segment is within 25-42 words,
  and the counts exactly match the latest revision entry.
- Narration characters per segment, excluding inter-segment separators:
  **200, 174, 247, 181, 220, 222**; total **1,244**, matching revision 2.
  Local-plan arithmetic is 1,244 x $0.0002 = **$0.2488**, displayed as about **$0.25**.
  This verifies arithmetic against the local rate, not current prices or actual billing.
- Reaching the 14.5 s narration ceiling requires approximately **149, 128, 153, 128, 145,
  153 words/minute**, respectively. These are plausible documentary rates for 15 s shots
  with a 0.5 s tail. Numeric years expand when spoken, and delivery/pauses affect duration;
  word counts therefore establish plausible fit, not measured 10.0-14.5 s audio durations.
  Actual selected-voice timing remains unverified without audio.
- The six timestamp intervals are continuous 15 s shots from **0:02 to 1:32**. Adding the
  2 s title and 2 s outro gives **94.0 s / 2,256 frames** at **24 fps**, matching the script,
  JSON inputs, plan formula, and brief. The brief's 90 s refers to the story interval.
- Output **480x854**, 15 s shots, Seedance Mini 480p/9:16 with generated audio disabled,
  and the documented voice model/settings and JSON selection status agree.
- Camera sequence **pan, push, static, orbit, pan, push** uses the permitted vocabulary.
  Shelves, storefront/living-room blocks, capsule/abstract figures, and unlabeled props
  follow the house-style blockout approach. Directions request no text, numbers, logos,
  identifiable real people, or archival footage. Spoken names do not request visual
  depictions of the named people or brands. Actual generated visuals remain unverified.
- Claim-by-claim assessment: S1's 1985/David Cook/Dallas opening and qualitative store format,
  S2's scale and fee revenue, S4's broad shift toward home viewing and physical-store cost
  contrast, S5's online-service attempt and 2010 bankruptcy/debt pressure, and S6's qualified
  acquisition amount and subsequent contraction are acceptable at the common-knowledge
  level. S3 explicitly qualifies both the 2000/$50 million offer and the interpretation of
  its rejection with "reportedly"; neither is treated as an audited motive or quotation.
  The fact notes label reported accounts, and no invented quote is attributed to a person.
- The broadband/streaming transition is compressed, without a new precise adoption date.
  "But late" and the closing store-cost metaphor are editorial assessments, consistent with
  the Kodak house style. S5-S6 credit attempted adaptation and retain debt/store costs;
  they do not claim Blockbuster simply refused to change or establish streaming as the
  sole cause. No new chronological contradiction or unsupported specific mechanic was found.
- Claude's historical `plan --dry-run` exit status, job counts, and full $3.13 estimate were
  not re-executed. Six jobs/tasks/requests are consistent with six shots, and independent
  arithmetic confirms the recorded duration/frame totals. This review does not certify
  provider behavior, billing, media quality, or the earlier code-review evidence.
- Append-only verification: all original review-log bytes were retained unchanged as the
  new file's prefix. Script, JSON, both plan/brief documents, and the long episode were
  hash-checked before/after this append and were not edited.

Next owner: Claude may report this content approval; any later script/JSON change needs
review against its new hash. A paid run still requires explicit user approval for that run
and a stated budget. The configured $20 is not spend authorization. No provider calls are
authorized by this review entry or by this APPROVED content verdict.

## 2026-12-10 - independent re-review (voice id moved out of tracked JSON)

- Host: Codex (codex-cli 0.174.0, service tier auto).
- Author and role: Codex, independent reviewer; entry appended by Claude Code, quoting the verdict.
- Objective: review the only change to the approved episode since the round-3 approval:
  `voice.voice_id` replaced with `REPLACE_ME` in `series.json`, with the real id now resolved
  from `ELEVENLABS_VOICE_ID` at call time.
- Evidence inspected: `script.md`, `series.json`, all prior entries here,
  `pipelines/blender_kie/long_pipeline.py` (`series_voice_id`, `_voice_env_id`,
  `validate_series`, `resolved_voice_id`, `elevenlabs_tts`), and
  `git show a36f351:series/business-collapse-short-001/series.json` versus the current file.
- Verdict: **APPROVED**. No findings on the final round.

Delta under review

- Relative to `a36f351`, the episode changes exactly one line: `series.json:16`,
  `voice.voice_id` from the concrete ElevenLabs id to `REPLACE_ME`. Narration, palette,
  prompts, camera moves and detail, timing, KIE settings and script.md are byte-identical.
- The sibling 32-shot episode carries the same single-value replacement.

Review history for this change (four REVISE rounds, all findings fixed)

1. TTS retry path could spend without a reservation after a provider rejection - fixed
   earlier in the same audit cycle; not part of this delta.
2. Whitespace-only `ELEVENLABS_VOICE_ID` passed validation, so paid previz could start before
   TTS refused - fixed: `_voice_env_id()` trims and treats the placeholder as unset.
3. `ELEVENLABS_VOICE_ID=REPLACE_ME` was returned as a voice id - fixed by the same helper.
4. A padded `"  REPLACE_ME  "` in `series.json` skipped the untrimmed comparison - fixed:
   the configured value is trimmed before every check.
5. JSON `null` became `"None"` through `str()` and passed - fixed: only a `str` is accepted.
6. `resolved_voice_id()` trimmed explicit ids and fell back to the environment for blank
   values - fixed: one helper, `series_voice_id()`, feeds validation and resolution, and the
   environment replaces the placeholder only.

Offline verification (executed 2026-12-10)

- Current raw-byte (LF-canonical) script SHA256:
  `7d049766eab090e3897d8a0a51697df8e44a1c94314d2fb85d2bde3495e77fd9`.
- Current raw-byte (LF-canonical) series JSON SHA256:
  `c9e29c9bcdc831b2606b9278c07e039b004e444c0651f308828a25d3ea66f43f`.
- Worktree files are LF and byte-identical to their committed blobs; 8-minute dry run remains
  byte-identical (`0666430b...a741`).
- Offline suite: 128 Python tests pass, including the voice-id regression cases.

Boundaries: local file inspection and offline commands only. No provider calls, no TTS,
KIE or JANCTION submission, no render, no spend. The 402 evidence from 2026-12-07 stands.

Next owner: Claude may report this approval. The render gate now accepts these bytes. A paid
run still requires explicit user approval for that run and a stated budget.
