# Lecture04 — review round2

- **Reviewed exact head:** `174334b13a13c3fb927ece477c14c7c132bb93ad`.
- **Content commit:** `f36302fd1e03a3aab8221eb416c6a65839c1ec6e`.
- **Compared with:** round1 `3c1750fd9abb1de8204e1b2740341e1b23ea28f7`; baseline remains `f781750171f2b76f57b30e35db03f61e558236ec`.
- **Verdict: revise**, round2of3. The main lecture and all previous factual corrections pass. One narrow design-rule finding remains on the two newly split optional-tech tables; no new main-deck rewrite or literature pass.
- **Contract:** plan-v3 (inherits v2), original C01–C23 and course amendment C24. Scratch `audit-r2/` is reviewer-only and must not be copied into tracked records.

## What matters

The corrections work: chart keys now read at ordinary body scale; the threshold-counting rule is explicit; the fictional release record contains an actual observation and bounded decision; canary and context explanations no longer overclaim. Keep these changes. The three-step technical lower-bound sequence is also clearer, but its two table pages retain redundant framing outside the design system's explicit element budget (F08). Their text need not be reduced, and another split is not inherently needed.

## Findings and closure

| ID | Slide ID / page | Type | Blocking | Result / concrete action |
|---|---|---|---|---|
| F01 | Main keys S31b21/S32b23/S58c31/S59d35/S57b42/S50 48; S69 55; affected tech | design rule | no, closed | Body-scale key prose and normal rhythm restored; dedup labels render25.6px at640/1000 scale; primary diagram labels enlarged. Tech definitions/formulas/tables restored and former S12 split into three readable steps. The new table-page budget issue is isolated as F08 rather than reopening all F01 work. |
| F02 | S58c p31 and note | fact | no, closed | Visible denominator, probability threshold0.001, fixed decoder and lower-bound/not-per-query qualifier now agree with the source and note. Same red-solid1.42→2.57% comparison retained. |
| F03 | S69 p55 and note | unmet request | no, closed | Complete explicitly fictional observation, limits and restricted-pilot/monitor/retest decision. No authoring placeholder or fabricated real measurement. |
| F04 | S13/S14 pp14–15 and notes | fact | no, closed | Auditor randomization separated from model priors; one top-ranked toy marker is diagnostic, not causal proof. |
| F05 | Tech S03/S05/S17/S11b/S13a | design rule | no, closed | Plain-language diagram labels replace formula imitations; actual formal statements remain rendered mathematics. No manual SVG subscript tspans remain. |
| F06 | S34a p25 note | fact | no, closed | Universal expected-context inference removed; aggregate empirical trend remains bounded to the study. |
| F07 | S57b p42 and note | preference | no, resolved | Initial-probe meaning explicit in main key. Book title independently confirmed against Ahmed et al. v1 Figure1/caption; evidence E23 appended. Naming the title needs no further content correction. No protected passage is reproduced. |
| F08 | `courses/trustworthy-ai/lec04tech.html`, S12b p11 lines267–279; S12c p12 lines283–294 | design rule | **yes** | New table frames exceed DS §1 Priority2's five-body-element budget: S12b has five table rows plus two prose elements; S12c four rows plus two prose elements. Fix as specified below without shrinking or removing mathematical conditions. |

### F08 — finish the technical table split without redundant framing

1. **S12b, `courses/trustworthy-ai/lec04tech.html:267–279`, p11. [judgment]** Keep the four-outcome probability/distance/found table and its exact data. Identify `A B C D` as the target **within that exhibit**. Remove the separate introductory and trailing prose elements; the title already states the finding, and the existing attribution identifies the fixture as illustrative. If desired, retain “masses sum to1” in the source/illustration attribution or the preceding formal explanation, not another body element. A different clear arrangement within the five-element budget is slides' choice. Preserve the target identity and the distinction between found and missing outcomes.
2. **S12c, `courses/trustworthy-ai/lec04tech.html:283–294`, p12. [judgment]** Remove the introductory “Add each tolerance's outputs: all of them, then only those found.” The table headings already identify tolerance/true/found; retain all four table rows and the important zero-found-mass-is-not-an-upper-bound qualifier. This leaves five body elements. Do not reduce type or compress row spacing.

**Why:** DS §1 Priority2 counts each table row toward the element budget; clean geometric fit does not waive that rule. These pages have no clipping or overlap in the inspected render. This is a small structural cleanup, not a claim that the table values, typography or lower-bound argument are wrong. Keep the current three-step explanation and main80-minute clock; no new empirical assertion or changed source is needed.

## Independent verification

- Credentialed GitHub REST returned HTTP200 and the exact named head. Read only exact `git show`/diff/archive snapshots, never a moving tree.
- Four commits since round1: unchanged review/plan copy `d6ae270`; content `f36302f`; living-record/work-report `1a79244`; report-only anchor correction `174334b`. The work report was corrected before its announcement. Frozen plansv1/v2/v3 and review-r1 match reviewer originals byte-for-byte. Requests/evidence match their then-current living copies before E23 was appended.
- All changed paths stay within this child. Original backup, reference, shared scripts/OUTLINEs, parent records and sibling teaching are unchanged. Source-crop files and chart-data.json unchanged. No child integration is performed or implied.
- Read every changed teaching/checker/generator line and all changed note layers, plus relevant retained context. Independent checker and main/note/tech lint pass. Main/note IDs and actual headings agree,56 paired frames,80.0minutes; tech16. Source values and toy arithmetic unchanged.
- Reproduced the changed deduplication SVG in separate reviewer scratch: byte-identical to delivered output. Generator changes are presentation-only; linear zero-origin data geometry retained.
- Captured all56main/16tech frames at1280×720 from the exact archive. Visually rechecked main changed pp14,15,21,23,31,35,42,48,55 and note-change p25; neighbours pp13,16,20,22,24,26,30,32,34,36,41,43,47,49,54,56. Inspected all affected tech pp2–15 and closing neighbourp16. No clipping, missing asset, math error or overlap found. Main keys and essential labels are readable at final size; source figures retain their qualified external keys.
- Notes tested at1280/430wide: no horizontal overflow or KaTeX errors. Changed source/qualifier explanations agree across Message, Explanation and Details. Baseline font/fallback warnings remain pre-existing and do not authorize edits to shared reference files.
- The table count F08 is a direct structural-rule check, not a mechanical word-count verdict. S50's longer axis key remains a legitimate plot-key qualifier; S69 is one completed record exhibit, not an extra closing summary.
- Work-r2's only factual query, identifying the cited book, is resolved by E23. No operational procedure, extracted passage, private string or music was added.

## Request coverage

| Comments | Outcome |
|---|---|
| C01,C02,C03,C06 | Concept-first mixed-background/workplace fit preserved; main readability corrections pass. Optional-tech budget cleanup F08 remains. |
| C04 | Done:56main/80.0minutes; tech optional. |
| C05,C08,C11 | Done: bounded current-source examples and safe fictional cases; prior factual findings closed. |
| C07 | Done: layered notes with primary links; changed explanations/source claims verified. |
| C09 | Separate lecture content commit verified; parent owns final integration/PR. Sequential-only restriction superseded by C24. |
| C10,C15 | L01-specific, no new L04 obligation. |
| C12,C13 | Done: one brief ending; S69 is a completed worked record, not a duplicate recap. |
| C14 | Done: motivation-first main/tech; no opening contents wall. |
| C16 | Done: existing immutable originals retained, no backup modification. |
| C17 | Incremental main and three-step tech split meet intent; F08 finishes table framing without shrink-to-fit. |
| C18,C19,C20 | L02-specific binary/demo approval, not an L04 feature request. |
| C21,C22 | Independent work and automatic genuine-limit continuation preserved; no actual usage limit observed. |
| C23 | Approved argument/time preserved. |
| C24 | Further outline approval not required; review ceiling, isolated scope and named-PR merge gate remain. |

## Next gate

Execute only the bounded plan-v4 correction. Return work-r3 at its exact pushed head. Round3of3 checks changed tech pages and neighbours, checker/count/handoff updates and record integrity; it does not restart the accepted main lecture. Any unresolved blocker after round3 escalates rather than silently beginning round4. No parent checkpoint, integration, PR or merge authorized.
