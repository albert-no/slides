# Lecture 07 — plan v3: final bounded correction pass

## Changes since plan-v2

This version resolves only the remaining review-r2 items: **F08** external-key line density, **F11** self-contained reading of the new result frame, and **F14** final handoff completeness. F01–F07, F09–F10 and F12–F13 are closed. Preserve their successful repairs. Optional F15 is a small note cleanup, not an approval condition.

Continue the same child branch from exact `e3ec277fd7d6617158b877e334852b23f9b3994c`, with content commits `5678856c5fe5fafb6fda778fad80aaca0494cf71` and `732c76030514437ac098b380a96ede1702593b81`. Original baseline `f781750171f2b76f57b30e35db03f61e558236ec` and tech ID-only `d83a9e3fd9c1c4f454f2d2e94ec3630aa36b04ed` remain unchanged. **Two of three rounds have been reviewed; next exact work-r3 is the final allowed review round.** An unresolved blocking finding then escalates, not a fourth autonomous correction cycle. C24/C25 waive no review ceiling.

All unmodified scope/evidence/package requirements in frozen plan-v1/v2 persist. Keep concept-first mixed-background audience, motivation-first sequence, one brief ending and **80.0 core minutes**. Current49 main/49 paired notes/9 tech are not a count cap. Existing S44a/b split and S44 compatibility alias are accepted. Preserve source crops, values, calculation fixtures, historical handouts/notices and all archives. No new study, empirical claim, operational example, activity or technical derivation.

## Required communication repairs

All references below are at e3ec277. `[judgment]` means slides owns concise wording/composition. No pixel, CSS or font-size prescription is added.

### 1. F08 — Finish shortening the external reading keys

**File:** `courses/trustworthy-ai/lec07-alignment-failures.html`.

| ID / current page / lines | Required retained meaning | Acceptance |
|---|---|---|
| S17b / p14 /449–454 | More optimization to the right; square-root KL from initial policy; reward-model score up; dashed proxy/solid gold/thin fit; color distinguishes proxy size; synthetic gold and some smaller curves peaking/falling in this displayed range. | Existing key has8 rendered prose lines. Shorten/reflow to at most7 at normal body treatment and rhythm, without cutting the scoped limitation. |
| S44a / p31 /967–970 | Actual RL rewards answering requests and changes weights; training-step axis and separate post-RL unmonitored bar; whole stack=100% of responses; read band areas; blue refusal, yellow compliance, hatching compliance with flagged alignment-faking reasoning. | Existing key has9 lines. Make the orientation step fit at most7 lines while retaining these meanings; original panel remains untouched. |
| S48 / p35 /1059–1063 | Upper mean of six evaluation scores; lower successful-hack episode share; learned-hacking versus penalized baseline; onset above2% of a step's episodes; not a real-world harm rate. | Existing key has8 lines. Shorten to at most7 with all metric/legend/limit meanings preserved. |

[Judgment] First remove repeated labels and verbose syntax, not information. Possible shorter semantic units include “Right: more optimization (square-root KL from initial policy)”, “Upper: mean of six scores” and “Lower: successful-hack episode share”. These are communication suggestions, not mandatory literal copy or a claim that they have been rendered. Keep the study-specific meaning in notes. Do not restore small type, compressed spacing or tiny legend substitutes. If necessary, add a real incremental reading step with paired notes and reallocated existing time; do not pad or split arbitrarily.

### 2. F11 — Make S44b's isolated result panel interpretable

**File:** same main, S44b p32 lines983–985; paired `courses/trustworthy-ai/lec07-alignment-failures-note.html`, S44b lines385–392.

Keep the accepted separation: S44a teaches the intervention/chart orientation; S44b teaches the result. **Do not duplicate the whole study setup.** The second frame nevertheless needs a compact explicit scale/encoding key: whole stack=100% of responses, blue=refusal, yellow=compliance, hatching=compliance with flagged alignment-faking reasoning. Keep the distinction between training steps and the post-RL unmonitored bar and the surviving small refusal part. Compare band areas, not boundary-line heights. [judgment]

Recompose the present result prose together with this minimal key within normal type/rhythm and the7-line ceiling; do not merely append it to an already full key. The title already states the outcome, so redundant “Reading” prose can be shortened. Preserve the original source crop and the qualifier that the reasoning is classifier-flagged, not a proved internal motive. Align the paired Explanation with the final standalone reading instruction. No new rate or result.

### 3. F14 — Complete the next work report, not frozen work-r2

**Record path:** `log/2026-12-27-trustworthy-ai-lec07-alignment-failures/work-r3.md`.

- Correct work-r2:149–151's nonexistent tech “table above”. Include all nine final opening anchors and original/final ID/page/title dispositions, either directly or by explicit incorporation of Appendix A below plus every final substitution. Do not leave stale R1 lines.
- Add Appendix B's historical no-change entries and L14 applicability guard to the final external ledger. These complete the owner's original handoff specification; no shared/sibling/historical edit is authorized.
- Regenerate the final main/note page/title/ID/opening-line/time table and affected source-consumer/section anchors after corrections. Explicit incorporation of unchanged frozen proposal text with complete final substitutions is acceptable; redundant wholesale copying is not required.
- Existing main/note mappings,80-minute clock and historical-handout notices passed R2. Preserve them except justified split/page/line consequences.

## Optional F15 — note-only cleanup

`courses/trustworthy-ai/lec07-alignment-failures-note.html`, S15c p11 line149: delete the final production-comment sentence “The source's box label PPO names the training algorithm; the key does not need it.” Keep the correct expanded attribution already in Details line153. [judgment] The substantive acronym repair is closed; this preference cannot trigger another round.

## Appendix A — exact R2 tech map for final incorporation

These anchors are verified at e3ec277, not guessed future lines. Refresh if a subsequent edit shifts them. Unchanged origin/title/page dispositions may be incorporated from frozen work-r1:78–92; this table supplies the full current anchors.

| Tech ID | Original page | Current page | Opening line | Current heading |
|---|---:|---:|---:|---|
| S01 | 1 | 1 | 44 | Alignment Failures: Optional Measurements |
| S02 | 2 | 2 | 55 | A High Score Can Miss the Goal |
| S03 | 3 | 3 | 86 | From Comparisons to Reward |
| S04 | 4 | 4 | 123 | Reward Model: Learn From Comparisons |
| S05 | 5 | 5 | 138 | RL Objective: Reward Minus Drift |
| S08 | 8 | 6 | 153 | Paired Hint Protocol |
| S09 | 9 | 7 | 167 | Hint Test: Disclosure Rate |
| S11 | 11 | 8 | 181 | Monitors: Recall and Precision |
| S12 | 12 | 9 | 195 | A measured score is conditional on its protocol. |

Retired original entries: S06/p6 “DPO: The Policy Is the Reward Model”; S07/p7 “Overoptimization: Fitted Curves”; S10/p10 “Correcting for Random Flips”. No technical content expansion or new ID is requested.

## Appendix B — parent-only historical and placement completion

1. **Fixed historical talk provenance, no change:** `talks/261202YonseifutureAI/261202YonseifutureAI-note.html:242,255` and `talks/261202YonseifutureAI/261202YonseifutureAI-ko-note.html:243,256` cite old L07 pp26–27 and29–30. Preserve these as dated provenance at `467cf0630d25ec9929c9e1e87cea901224637487`, established in that talk's evidence register. Do not retarget them to current L07 pages or add a current pointer. E14.
2. **L14 guard:** apply current semantic targets only to material remaining active under accepted L14 scope. Do not revive retired paragraphs or rewrite historical bodies/additive archives. Historical appendix references retain dated scope and follow L14's approved parent-only archival/pointer policy. Baseline diagnostic rows are not authority to override L14 disposition.
3. **Historical Korean row:** baseline `courses/trustworthy-ai/lec14-agentic-threats-note-ko.html:1912` is appended b12/S13, displayed backup p12, not an active-main note. Its current semantic counterpart S05/p4 “Capability does not choose goals” can be recorded diagnostically; do not turn that into an instruction to rewrite its historical body. The same-content English backup at `courses/trustworthy-ai/backup-lec14-agentic-threats-note.html:272` already has the correct no-change disposition. Both original/additive archive trees remain immutable.
4. **Outline placement:** baseline/current course OUTLINE has no standalone L07 leaf section. Insert the approved complete L07 section before the L08 heading currently at `courses/trustworthy-ai/OUTLINE.md:241`; do not replace another lecture. Parent may normalize the heading/table delimiters to the established format. Reconcile aggregate metadata with accepted siblings, preserving historical statements rather than promoting them into current-count promises. This is a parent formatting/placement clarification, not another child teaching edit.

## Ownership and return gate

Slides alone edits the authorized L07 main/paired-note files and, only if needed by a justified split, existing authorized L07 metadata. No tech content change, source crop/fixture change or shared/script/reference edit is requested. Historical handout bodies/notices and all backups remain untouched; retain the working S44 alias.

Return exact pushed **work-r3** with each F08/F11/F14 disposition, optional F15 decision, final mappings/handoff and separate content/record SHAs. Render changed frames and neighbors at final presentation size; count actual key lines, verify body treatment/rhythm and image fidelity, and check affected complete note articles at430px. Existing lint, fixture and80-minute/ID/title checks must still pass. Refresh only this child's living records and copy frozen owner files unchanged. **Parent remainsf781750; no parent record commit, integration, child PR or merge.** Other unfinished lectures continue under C25; no routine outline approval hold.
