# W5–W8 review — round 2

- Reviewed commit: **1af95b4d395a9b69409d4d8e8adcbef12e80fafe**, including revision **cfa06193fad77f228166f5b60df17027cdeaf5b2**.
- Previous review: **727c93540b2f964679e8a832df4bdc1faba980eb**. Baseline: **cf4797afc765a9642abb597353da32d24d188d1a**.
- Verdict: **revise**. Round **2 of 3**. **F01–F07 are closed; F08 is the sole remaining blocker.**

## What matters
The mathematical corrections and the two question splits are good. Keep them. Only five stale note metadata/cross-reference strings remain after renumbering; one sends the instructor to a work-pause slide instead of the proof. This is a note-only cleanup, not another content or layout revision.

## Closed findings
| ID | Verified resolution |
|---|---|
| F01 | L08 S36 / p37 states fixed deterministic simplex weights and unconditional unbiased output. The note identifies the unbiased product variant, the extra conditional-mean requirement for random weights, and the same-weight limitation of Jensen. Adjacent fixed-query and softmax caveats remain intact. |
| F02 | L07 S19–S21 and S23–S24, main and notes, state finite second moment; centroid updates also require positive cell mass. S19 correctly distinguishes the general partition definition from the subsequent optimization assumptions. |
| F03 | L07 S17 and S27 now label the normalized curve `D/σ² = 4^(−R)`; geometry, plotted values and axes agree. |
| F04 | L08 note S09 / p10 explicitly says the fourth moment does not imply smaller tails at every threshold. Bounded support, finite-dimensional dependence and the limit statement are retained. |
| F05 | L06 note S26 / p27 now identifies approximately 0.239 as expected covered fraction averaged over the random codebook ensemble, not a fixed-codebook guarantee. |
| F06 | P05 S12 → S12a / p12 and S12b / p13 separates setup and target without dropping exam wording. Full original wording is retained in the first note. One minute each; six-minute student work pause and 40-minute total preserved. |
| F07 | P07 S14 → S14a / p14 and S14b / p15 separates the original problem from the added reproduction symbol, with the old/new-column exhibit. Full wording remains in the first note. One minute each; four-minute work pause and 40-minute total preserved. |

The repeated old/new-column table on P07 S15 / p16 is **accepted**: it keeps the work-pause prompt self-contained. Do not remove it for this review.

## F08 — Finish split propagation in the two problem-note files
- **Type:** fact / companion consistency (DS §9). **Blocking: yes.**
- **Where:** the following repo-relative files and exact lines at the reviewed commit. Header metadata has no slide ID; the affected split IDs and article IDs are given below.
- **What is wrong / why it matters:** both companion headers still give the old slide totals; two P05 references and one P07 proof reference retain old page numbers. The P07 reference now points to the work pause rather than the inequality used to conclude equality.
- **Fix, all five replacements:**
  1. `courses/infotheory/lectures/03-lossy-quantization/problems05-mi-bottleneck-note.html`, header, **line 37** (after S12a/S12b split): **`(18 slides)` → `(19 slides)`**. Reason: the companion now has 19 articles matching 19 main slides.
  2. Same file, Conventions header, **line 40**, **S12b / p13**: **`including $\log k$ on slide 12` → `including $\log k$ on slide 13`**. Reason: the target inequality moved to p13, while p12 contains the setup.
  3. Same file, Assumed and recalled header, **line 41**, **S12a–S15 / pp12–16**: **`slides 12&ndash;15` → `slides 12&ndash;16`**. Reason: the guided-retrieval question, pause and two proof steps now occupy pp12–16.
  4. `courses/infotheory/lectures/03-lossy-quantization/problems07-rate-distortion-note.html`, header, **line 37** (after S14a/S14b split): **`(19 slides)` → `(20 slides)`**. Reason: the companion now has 20 articles matching 20 main slides.
  5. Same file, **S17 / p18**, **line 264**: **`and with slide 16, equality` → `and with slide 17, equality`**. Reason: S16 “The Old Channel Is Still Feasible” is now p17 and supplies the opposite inequality; p16 is the student work pause.

No main-deck, timing, stable-ID, source, numerical-check or plan change is requested. Keep these as in-line replacements so outline line pointers need not move. P05 S16 / p17's reference to the three equality conditions on **slide 16** is already correct; do not increment it again.

## Review performed
Rechecked every changed content block and its neighbors against the original requests, historical questions, the already-verified evidence, design rules and plan-v2. This was a revision review, not a second full-source survey. The preserved exam wording was checked directly against `midterm26.tex` lines63–67 and `final24.tex` line157 at the exact snapshot.

- **Live:** navigated all 121 pages of the four changed main decks at 1280×720; all expected IDs encountered, no measured slide-bound overflow or KaTeX errors. Captured and visually inspected 33 pages: L07 pp16–28, L08 pp36–38, P05 pp11–19, P07 pp13–20. Full-size checks included the new finite-moment qualifier and fixed-weight equations. No visible clipping, bad wrapping or citation/footer collision on these pages; no type shrink in the revision.
- **Print:** generated four complete PDFs, with **39/43/19/20** pages. Visually checked L07 p27, L08 p37, P05 p13 and P07 p15; corrected labels and both split questions remain readable.
- **Notes:** checked all **165 articles** in the five changed note files at 430px, including all **23 actual KaTeX display blocks** and paragraph/table widths. No horizontal overflow or KaTeX error. Visually inspected nine changed article views, including both question splits, both explanatory corrections and the attention qualifier.
- **Mechanics:** all 16 HTML lint checks pass; all **248 main IDs / 248 note IDs** match in order without duplicates. Independently recomputed every per-article and elapsed time: **90/90/90/90** lecture minutes and **40/40/40/40** problem minutes. All six numerical scripts pass from an isolated copy, leaving the exact snapshot unchanged.
- **Outlines:** changed root and leaf entries read, new totals/splits reflected, shifted named-proof locations checked against their actual slide-start IDs. Outline lint has only the same pre-existing out-of-scope absolute-path failure (`courses/trustworthy-ai/OUTLINE.md` → `/workspace/agent/lec09/r4/build_deck.py`) and seven warnings; no new target-folder failure. F08 concerns note metadata, not the updated outline totals.
- **Scope/records:** revision changes only the authorized main/note files, root/leaf outlines and records. Protected earlier teaching decks, archive, canonical exam/overleaf sources, reference and shared scripts are unchanged. Frozen plan-v2/review-r1 and current requests/evidence in the tracked record match the working files. Local branch and origin tracking ref both identify the reviewed SHA.

Scratch: `jobs/2026-12-22-infotheory-w05-w08/render-r2/` (exact archive, live/print/notes captures and QA reports). **Do not copy scratch into tracked logs.**

## Request coverage
Round-1 coverage remains valid except for the resolved findings and updated counts below. Each status concerns this child topic, not completion of later weeks.

| ID | Result |
|---|---|
| C01 | Implemented; final approval pending F08 |
| C02 | Done: four scheduled 120/60 weekly pairs |
| C03 | Done: concepts, examples and main proofs |
| C04 | Done: historical problems, actual work pauses and solutions |
| C05 | Done: selected core, peripheral topics excluded |
| C06 | Done: narrow/deep scope and proof depth preserved |
| C07 | Done: deep-learning applications; corrected guarantee verified |
| C08 | Done previously; archive unchanged |
| C09 | Done for this topic under the approved course plan |
| C10 | Done: not generative-model heavy |
| C11 | Done: recurring theory/application pairs |
| C12 | Done in approved W1–W3; unchanged here |
| C13 | Done: lossy compression, quantization, TurboQuant and LLM applications |
| C14 | Deferred as approved to W13–W14 |
| C15 | Done: cumulative P05 consolidation and current/prior-week sessions |
| C16 | Done: actual slides supplied |
| C17 | Done: third topic folder; later folders held |
| C18 | Done: four lecture/problem pairs with companions |
| C19 | Done: all four 90/40 targets unchanged |
| C20 | Done to date: sequential branch and commits; no early next-folder release |
| C21 | Two independent review rounds complete; final bounded recheck required for F08 |
| C22 | Conditional: no actual limit observed/reported; no recovery timer |
| C23 | Done to date: record, local revision and pushed review commits reported to Albert; continue SHA/status pointers for every new commit or actual limit |

## Plan and next handoff
No new plan issue or plan revision. **plan-v2.md remains current.** State transitions `in-review → revise → in-work`; next work pointer is **work-r3.md** at the exact pushed SHA, addressing F08 only. Round 3 is the final permitted round; keep the already-accepted content unchanged. Do not integrate the parent or start W9–W10 until approval and the subsequent pushed child-log-only closeout have been verified. No child PR and no merge authorization.
