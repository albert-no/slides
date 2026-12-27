# L12 — review-r2

- **Reviewed commit:** `7735575a01fc143811f3b0af9d0417a9aea173d9`; content `57e4ed2de7b8ff1c38f142f3a07ffb860ff3f109`.
- **Comparison:** exact R1 `65bc51d2b7ec8100b5411f680c4d2550eae69659`; baseline `f781750171f2b76f57b30e35db03f61e558236ec` unchanged. No new ID-only commit.
- **Verdict: revise. Round 2 of 3.** The main scientific and layout corrections pass. Remaining: **F01** one detailed-note sentence; **F16** stale supplement count; **F19** three newly introduced primary box-label weights; **F17** report-only erratum. **F18 is optional.** Plan-v4 authorizes a bounded final pass; next exact review is **round 3 of 3**.
- This is the changed-content-and-neighbours review, in order of Albert's requests, primary evidence, design rules, then plan. No renewed full audit of untouched R1 teaching.

## What matters

The lecture now distinguishes equal allocations from selection-rate parity and saddle-point tolerance from feasibility. The five technical splits preserve conditions and are easier to read. Keep those repairs, all numbers and the 80-minute argument. Finish only the residual sentence/count, new label emphasis and record typo; no restructuring or extra literature is needed.

## Request coverage

| Requests | Result at this head |
|---|---|
| C01–C03, C06: review, accessible graduate engineering | Substantive scope/metric/novice bridges pass; F01's last Details sentence still needs consistency. |
| C04: duration | Pass:58 main/58 notes/23 optional tech;80.0 core minutes, blocks11.5/18.5/15/15/8.5/11.5. All58 cumulative elapsed clocks independently match. |
| C05, C08: interesting sourced cases and current bounded claims | Source choices and limitations retained. No numerical data or paper panels changed. |
| C07: fast message, deeper explanations and links | All layered notes/primary links retained;36 article-level optional routes contain64 correct ID/page destinations. F16 fixes only a stale header count. |
| C09: separate lecture commits, PR and updates | Exact child boundary/history verified. Parent integration/final course PR still pending. |
| C11, C17: incremental rather than compact slides | Pass: five local tech splits increase18→23, without moving more required material to the main lecture or adding core minutes. |
| C12–C14: simple ending, no contents wall | Motivation-first argument and accepted S56 two-line close retained. |
| C16: previous slides preserved | Original archive, historical fairness/governance companions and siblings untouched. |
| C15, C20–C25: approvals/concurrency/continuation | Existing authorization continues; review ceiling and parent gate remain. L01/L02-specific C10/C18–C20 items do not require an L12 demo. |
| Clean, native-type design | Capacity/math-layer/axis repairs pass; F19 narrowly completes three new primary labels. |

## Correction closure

Paths below are under `courses/trustworthy-ai/`; pages and lines refer to this exact R2 head.

| Finding | Disposition |
|---|---|
| F01 | Main S10 p6 and note Message/Explanation correctly say race was already excluded. **One remaining Details sentence at note:101 still implies a removal experiment; fix below.** |
| F02 | Closed: main/note S40b and loop/alt say measured violations update costs, not that every violated coordinate's normalized cost must increase. |
| F03 | Required distinction closed: tech S71b p21:405–406 and note S40b:506 separate saddle tolerance from constraint-violation bounds, with assumptions and no per-round improvement. Optional averaged-pair wording is F18. |
| F04 | Closed: S94 p56 is “Equal allocations, unequal completion”;20 selected each,17/20 versus11/20 complete. Applicant denominators explicitly unknown; no imported development50/50, invented pilotTPR or causal diagnosis. |
| F05 | Closed: Pilot Parliaments Benchmark named on the main; threshold trade-off explanation accompanies the ROC/FPR/TPR axes. Source's red star remains unchanged. |
| F06 | Teaching closed: note S13c p15:210 correctly says approved applicant who **would not repay**, with program-dependent costs. F17 repairs only the report quotation. |
| F07 | Closed:2/3 belongs to the A-negative weight; group-positive share0.6 lives separately on S70c. All arithmetic/masses unchanged. |
| F08 | Math migration closed: requested main/tech symbolic labels render through KaTeX at native sizes and correct positions. Three new primary prose labels have the separate F19 weight defect. |
| F09 | Closed: S61a/S61c, S67a/S67c, S68a/S68c and S70b/S70c distribute semantic rows/qualifications within capacity without type reduction or lost conditions. |
| F10 | Closed: S60 has three aligned rate rows; S60b separately states precision over selected and undefined-not-zero conditions. |
| F11 | Closed: both gender chart metric captions now render at25.2px; values/geometry/source scope unchanged. |
| F12 | Complete parent handoff closed by incorporation plus final substitutions. F16 completes its required count consistency in the teaching header. |
| F13 | Optional refinements taken: scoped insured-population proxy statement, explicitly separate score theorem, nonmandatory/nonexclusive mitigation handles. |
| F14 | Accepted consolidation accurately recorded: no redundant main four-rate/ROC-height recap or unnecessary S58 pointer. No retired branch restored. |
| F15 | Accepted environment caveat: committed COMPAS hashes do not promise byte reproduction across font environments. Source pixels unchanged. |

## Required final corrections

### F01 — Complete the already-excluded-race correction in Details

- **Type:** fact / source scope; **blocking**, residual of existing F01.
- **Where:** `courses/trustworthy-ai/lec12-fairness-note.html`, **S10 / p6, line101**.
- **Current:** “Scope: this one studied algorithm. The slide does not claim that removing a protected attribute never helps, only that it did not repair a mis-chosen label here.”
- **Replace [judgment]:** **“Scope: this one studied algorithm. Race was already excluded, but the cost label still did not measure health need. This is not evidence from a before-and-after race-removal experiment, nor a claim that excluding protected attributes never helps.”**
- **Why:** the remaining sentence reintroduces the intervention implication removed from the main and Explanation. The [Obermeyer author PDF](https://sendhil.org/wp-content/uploads/2020/01/Publication-67.pdf), PDFp3, “Mechanism of bias,” describes an algorithm that already excludes race and predicts medical expenditure, not a race-removal experiment.
- **Owner clarification:** plan-v3's statement that the existing note already gave the narrower claim was incomplete; its Details also needs this repair. No new evidence or broader S10 rewrite is needed.

### F16 — Update the note's supplement count

- **Type:** unmet request / mapping consistency; **blocking**.
- **Where:** `courses/trustworthy-ai/lec12-fairness-note.html`, **header before S01/p1, line32**.
- **Exact current → new:** `The optional technical supplement (18 frames) is not part of the 80 minutes.` → **`The optional technical supplement (23 frames) is not part of the 80 minutes.`**
- **Why:** five accepted splits produced23 frames; the tech counter, routes and parent proposal already use23. Do not alter80 core minutes or any frame budget.

### F17 — Correct the report's missing “not”; leave the correct teaching alone

- **Type:** fact / record accuracy; **blocking: report only**, to complete this already-required pass; not a new teaching defect.
- **Where:** frozen `log/2026-12-27-trustworthy-ai-lec12-fairness/work-r2.md`, **F06 row, line27**; the correct teaching is `courses/trustworthy-ai/lec12-fairness-note.html`, **S13c/p15:210**.
- **New work-r3 erratum:** report `approved applicant who would repay` → **`approved applicant who would not repay`**.
- **Why:** the quotation omits the word that defines the false-positive class. Do not change the correct note or rewrite frozen work-r2. One explicit next-report correction suffices.

### F19 — Restore required bold prose in three new primary overlays

- **Type:** design rule; **blocking**, narrow new-overlay completion.
- **Where:** `courses/trustworthy-ai/lec12tech.html`, **S71b / tech p21, lines396–398**, new overlay prose “fit h_t to current costs,” “lambda from measured violations,” “of all h_t, not the last.”
- **Current:** each computes to25.6px body-sized Noto Sans at weight300. They are text inside the process boxes and supply the fit/feedback/all-models-not-last meaning, not secondary ticks, legend notes or source tags.
- **Precise fix [judgment]:** apply the design system's bold primary-prose treatment to these three overlays at their current size. Preserve native KaTeX glyph treatment, all words/mathematics, layout and diagram geometry. If emphasis exposes a fit issue, use available box space or a justified clearer layout, never shrink type.
- **Why:** `DESIGN_SYSTEM.md` §8:359 requires body-sized **bold** primary HTML-overlay labels and explicitly classifies box text as primary. The headings' boldness does not replace the new labels' prescribed treatment.
- **Acceptance:** render tech p21 and immediate neighbours p20/p22; confirm bold prose, intact native math, readable fit and no clipping/overlap. No broad cleanup of untouched labels is requested.

## Optional refinement — not a condition of another round

### F18 — Name the averaged pair consistently

- **Type:** technical wording preference; **nonblocking** because the required saddle-versus-feasibility distinction is fixed.
- **Where:** `courses/trustworthy-ai/lec12tech.html`, **S71b / p21:385**, aria; `courses/trustworthy-ai/lec12-fairness-note.html`, **S40b / p39:506**.
- **Optional [judgment]:** aria “this randomized classifier reaches the stated saddle-point tolerance” → **“the averaged classifier-and-price pair reaches the stated saddle-point tolerance.”** Note “The source's guarantee concerns this average...” → **“The source's saddle-point guarantee concerns the averaged classifier-and-price pair...”** Retain assumptions and not-a-constraint-bound clauses.
- **Reason/source:** align these compressed descriptions with the already-correct visible “averaged pair” at tech:405 and [Agarwal et al.](https://proceedings.mlr.press/v80/agarwal18a/agarwal18a.pdf), Algorithm1/Theorem1, PDFpp4–5. No new theorem or guarantee requested.

## Accepted mapping and handoff decisions

1. The five technical splits are accepted, preserving their existing parent IDs and adding unused suffixes S60b/S61c/S67c/S68c/S70c. All23 final IDs/pages/headings/lines and old→new destinations are correct. No ID-only restart, main split or extra core minute.
2. Every main opening line is R1+10; every note article line is unchanged. S94 alone changes its main/paired title. All58 map rows, budget values and cumulative clocks pass. If final local corrections preserve line counts, state maps unchanged rather than redundantly reprinting them.
3. There are **36 destination-bearing note entries with64 correct ID/page mentions**, plus a generic header filename mention. Work-r2's37 count includes that header; clarify in work-r3 without inventing a missing route. These are plain-text file/ID/page/topic locators, not clickable or automatic frame jumps. Primary paper citations remain clickable. No shared engine work or new pointer is required.
4. Work-r2 Appendix A explicitly incorporates review-r1 Appendix A and the complete earlier root/course/whole-leaf replacements, with final58/58/23 counts, six block starts, technical map and semantic destinations. This form is complete; do not duplicate unchanged prose. F16 concerns the actual note header, not absent handoff content.
5. Preserve archival fairness/governance numbering, all six backup-fairness companions, historical generator/navigation records, Yonsei direct-primary selections and fixed provenance snapshot `467cf0630d25ec9929c9e1e87cea901224637487`. Former fairness Lecture14 is historical, not current agentic-threatsL14. Removed baseline sibling pointers are not reinserted. Parent rechecks final accepted English/Korean siblings once before shared integration.

## Independent verification

- RemoteHTTP200 equals the named head; R1/baseline ancestry and authorized boundary pass. Only the three L12 HTML files, existing generator/two gender SVGs/manifest, checker S94 expected heading and own log change. All checker invariants remain. Post-content report touches only this child log. Frozen plans1–3, review-r1, requests and evidence match.
- Three lints pass; independent lecture checker **92/92 passes**. All58 paired IDs/headings/order,80-minute total, all cumulative clocks and23tech map independently checked, not merely accepted from the report.
- All five SVGs independently regenerated byte-exactly. Each changed gender SVG differs from R1 only in one caption font-size26→28. Both data JSONs and all four PNG crops are unchanged. Prior source/crop verification carries forward, with the documented COMPAS font-environment caveat, not a false universal hash claim.
- Primary rechecks confirm already-excluded race, joint normalized cost updates, the saddle/feasibility distinction and benchmark/denominator scope. Complete changed note layers and neighbours were read, not only visible opening text; redistributed technical conditions and arithmetic survive all five splits.
- Focused visual campaign covers24 main frames,20 technical frames after change/neighbour mapping,38 changed-note opening viewports plus relevant mathematical Details; full58-article width geometry is415px within430 with no text overflow or KaTeX errors. Root additionally inspected main9/37/56 and tech3/4/5/6/14/15/21/22. Native type/capacity and overlay placement pass apart from F19. Suspected leading-P clipping on S61c did **not** reproduce: settled render and glyph/ancestor geometry show the complete formula inside its cell; no change requested.

## Final return gate

Complete F01, F16 and F19, and the F17 new-report erratum under plan-v4; F18 remains optional. Retain all accepted data, source assets, timings, main/technical content and inherited decisions. Check changed material and neighbours only, copy owner records unchanged, push and provide exact work-r3 SHA.

Next review is **final round3of3**; no reset or automatic fourth pass. No child PR, shared-surface edit, parent integration or merge is authorized.
