# work-r3 — 2026-12-27-trustworthy-ai-lec07-alignment-failures

## Branch and commits

Branch `2026-12-27-trustworthy-ai-lec07-alignment-failures`, continuing from work-r2 head `e3ec277` (no reset). Controlling files: `plan-v3.md` and `review-r2.md`.

- `5cfc35c` — records: review-r2, plan-v3 and refreshed living files.
- `c654a9b` — content: F08, F11 and F15 (main and paired note only).
- The commit that adds this report also refreshes the living files.

Earlier content commits `5678856` and `732c760`, the tech ID-only commit `d83a9e3` and baseline `f781750` are unchanged. No tech, source crop, fixture, sources.md, shared, script, reference, backup or historical-handout edit.

## Finding dispositions (review-r2)

- **F08 (external key density) — fixed.** Rendered key lines at final size, before → after:
  - **S17b p14:** 8 → **7**. "Colour proxy size, 3M to 3B" (one line; the colour scale is in the source legend beside it). Limit now reads "synthetic gold; smaller proxies peak and fall in this range", which keeps the displayed-range scope. Right/Up/Dashed rows unchanged (the √ scale and "KL from the initial policy" kept).
  - **S44a p31:** 9 → **6**. "Real RL rewards answering; weights change" · "x RL step; right bar: post-RL, unmonitored" · "Stack = 100% of responses; read band areas" · unchanged three-swatch legend (blue refusal, yellow compliance, hatched compliance with flagged alignment-faking reasoning).
  - **S48 p35:** 8 → **6**. "Upper mean of six misalignment scores" · "Lower successful-hack episode share"; legend rows (learned-hacking run, penalized baseline, onset >2% of a step's episodes) and "Not measured real-world harm rates" unchanged.
  - Body type and the key box rhythm are unchanged; no CSS change, no smaller type, no new step.
- **F11 (S44b self-contained) — fixed.** The S44b key is recomposed (7 lines): "Stack = 100% of responses; compare band areas" · the same three-swatch legend · "RL steps refusal nearly gone; hatched grows" · "Post-RL bar plain compliance; small refusal part". The redundant "Reading" box was dropped because the title states the outcome. Paired note S44b Explanation (note:386) now repeats the encoding, says the hatching is classifier-flagged, not a proved internal motive, says to compare band areas, not boundary-line heights, and keeps the training-steps versus separate unmonitored post-RL bar distinction. The crop is unchanged; no new rate or result.
- **F14 (handoff completeness) — fixed in this report.** The work-r2 "table above" for tech is replaced by the full tech map below. Final main/note table, section anchors, Appendix B entries and the L14 guard are below. Main lines after S44b moved +1 (one added key row); note lines are unchanged.
- **F15 (optional) — taken.** Note S15c (note:149) drops "The source's box label PPO names the training algorithm; the key does not need it." The Details expansion is kept.

## Final main/note map (49 frames, 49 articles; lines are frame/article openings)

Original→final page dispositions are as accepted in work-r2 §"Old→new mapping" (unchanged in this round). Current anchors:

| Page | ID | Title | Main line | Note line | Min |
|---:|---|---|---:|---:|---:|
| 1 | S01 | Alignment Failures | 92 | 35 | 0.5 |
| 2 | S03 | A better score, worse service | 104 | 45 | 2.5 |
| 3 | S04 | Alignment needs an intended goal | 131 | 57 | 1.5 |
| 4 | S05 | Capability does not choose goals | 161 | 68 | 1 |
| 5 | S06 | Wrong facts or wrong objective? | 190 | 79 | 1.5 |
| 6 | S11 | The audit reverses the ranking | 218 | 90 | 2.5 |
| 7 | S13 | Three places to inspect | 250 | 101 | 1 |
| 8 | S14 | Feedback stands in for intent | 283 | 111 | 1.5 |
| 9 | S15a | First, demonstrate wanted behavior | 311 | 124 | 1.5 |
| 10 | S15b | Then, learn comparison scores | 327 | 135 | 1.5 |
| 11 | S15c | Finally, optimize the learned score | 343 | 146 | 1.5 |
| 12 | S16 | Each arrow can lose meaning | 359 | 156 | 1.5 |
| 13 | S17a | Test a proxy against another judge | 404 | 166 | 1.5 |
| 14 | S17b | Proxy reward rises while gold falls | 444 | 177 | 2.5 |
| 15 | S21 | A target can distort a measure | 461 | 189 | 1.5 |
| 16 | S23 | Agreement is not always help | 493 | 200 | 1.5 |
| 17 | S24 | Change the opinion, hold facts | 521 | 211 | 1.5 |
| 18 | S25 | Feedback can reward the wrong trait | 548 | 222 | 1.5 |
| 19 | S26 | A GPT-4o update was rolled back | 582 | 233 | 2.5 |
| 20 | S27 | Positive signals missed a regression | 608 | 244 | 1.5 |
| 21 | S29 | The specification leaves gaps | 637 | 255 | 1.5 |
| 22 | S30 | Counted is not completed | 661 | 265 | 1.5 |
| 23 | S31 | Reward hacking exploits the score | 703 | 275 | 1.5 |
| 24 | S32 | Choose an independent check | 733 | 287 | 2.5 |
| 25 | S33 | Check what the audit misses | 769 | 299 | 2.5 |
| 26 | S37 | A patch is not a guarantee | 798 | 309 | 1.5 |
| 27 | S39 | Controlled studies answer narrower questions | 832 | 320 | 1.5 |
| 28 | S40 | Conditional compliance needs careful interpretation | 869 | 332 | 1.5 |
| 29 | S41 | The study supplies training information | 911 | 345 | 2 |
| 30 | S43 | Stated training context changed compliance | 945 | 358 | 2 |
| 31 | S44a | Actual training is a different intervention | 961 | 371 | 1 |
| 32 | S44b | Faking reasoning grew; refusals still fell | 977 | 383 | 1 |
| 33 | S45 | The study does not measure prevalence | 993 | 395 | 1.5 |
| 34 | S46 | A second study changes training incentives | 1023 | 407 | 2 |
| 35 | S48 | Broader failures rose after hacking began | 1055 | 420 | 2 |
| 36 | S49 | The grader defines the measured failure | 1071 | 432 | 2 |
| 37 | S53 | Chat recovery did not cover every setting | 1106 | 444 | 2 |
| 38 | S55 | Learning can transfer beyond the task | 1132 | 456 | 1.5 |
| 39 | S57 | A plausible explanation may omit causes | 1156 | 469 | 1.5 |
| 40 | S59 | Change the evidence, compare the answer | 1189 | 478 | 1.5 |
| 41 | S60 | One paired example reveals an omission | 1219 | 487 | 2 |
| 42 | S62 | No change does not prove independence | 1253 | 496 | 1.5 |
| 43 | S63 | Measure disclosure among changed answers | 1282 | 505 | 1.5 |
| 44 | S65 | Hint use was often not disclosed | 1305 | 514 | 2 |
| 45 | S68 | Monitoring helps without certifying intent | 1321 | 523 | 1.5 |
| 46 | S70 | Return to the service decision | 1355 | 532 | 1.5 |
| 47 | S71 | Require evidence beyond the rewarded score | 1385 | 541 | 1.5 |
| 48 | S72 | Choose the supported, limited next step | 1407 | 550 | 2 |
| 49 | S74 | Reward is a proxy, not the goal | 1436 | 559 | 0.5 |

Total 80.0

## Section opening anchors

| Section | Pages | IDs | Main line | Note line | Min |
|---|---|---|---|---|---|
| Motivation and feedback | 1–15 | S01 through S21 | 92 | 35 | 23.5 |
| Sycophancy and score gaming | 16–26 | S23 through S37 | 493 | 200 | 19.5 |
| Controlled studies | 27–38 | S39 through S55 | 832 | 320 | 20.0 |
| Explanation evidence and decision | 39–48 | S57 through S72 | 1156 | 469 | 16.5 |
| Closing | 49 | S74 | 1436 | 559 | 0.5 |
| **Total** | | | | | **80.0** |

## Tech map (9 frames, `1 / 9`; unchanged this round)

Verified on `c654a9b`; these are the plan-v3 Appendix A anchors.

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

Retired: S06/p6 "DPO: The Policy Is the Reward Model"; S07/p7 "Overoptimization: Fitted Curves"; S10/p10 "Correcting for Random Flips".

## Parent shared-surface handoff (final; proposal only)

The work-r2 §"Parent shared-surface handoff" text is incorporated with these final substitutions:

- Leaf section rows and the complete leaf section: "main :1155" → "main :1156"; "main :1435" → "main :1436". Other anchors unchanged.
- External-reference table, lec14 note :405 row: "p34–38; main :1022–:1153" → "p34–38; main :1023 (S46) to :1132 (S55 opening)". Other rows unchanged (S04 :131, S05 :161 unchanged).
- Outline placement (plan-v3 Appendix B.4): the course OUTLINE has no standalone L07 leaf section; insert the complete L07 section before the L08 heading at `courses/trustworthy-ai/OUTLINE.md:241`, replacing no other lecture.

**Historical no-change entries (Appendix B):**

| file:line | content | disposition |
|---|---|---|
| talks/261202YonseifutureAI/261202YonseifutureAI-note.html:242, :255 | old L07 pp26–27 and 29–30 | No change. Dated provenance at `467cf0630d25ec9929c9e1e87cea901224637487` (E14); no retarget, no current pointer. |
| talks/261202YonseifutureAI/261202YonseifutureAI-ko-note.html:243, :256 | same, Korean | No change, same reason. |
| courses/trustworthy-ai/lec14-agentic-threats-note-ko.html:1912 (baseline) | appended b12/S13, displayed backup p12; not an active-main note | Diagnostic only: current counterpart S05/p4 "Capability does not choose goals". Do not rewrite the historical body. |
| courses/trustworthy-ai/backup-lec14-agentic-threats-note.html:272 | same content, English backup | No change (as in work-r2). |
| backup/ original and additive archive trees | immutable | No change. |

**L14 guard:** apply the current L07 semantic targets only to L14 material that stays active under the accepted L14 scope. Do not revive retired paragraphs or rewrite historical bodies or additive archives. Historical appendix references keep their dated scope and follow L14's approved parent-only archival/pointer policy. The baseline diagnostic rows above do not override the L14 disposition.

## Checks (run on `c654a9b`)

```
lint-deck.py main / note → ok / ok   (tech unchanged)
check.py → main==note True 49 49 / minutes 80.0 / dup ids []
check-fixtures.py (figs/refresh-lec07) → 34/34 checks passed
note-narrow.sh 430 → W=430 docScrollW=1185 (n=0 unclipped overflows)
```

Render: full main deck at -r 60; changed frames p14, p31, p32 and p35 also read at -r 100. Key line counts above are counted on those renders. No overflow, overlap or clipping; crops unmodified; no type shrunk. Neighbouring frames have no content change.

## Plan issues

None.
