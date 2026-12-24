# Round 2 review — revise

- Job: `2026-12-23-privacy-w04-w06`
- Reviewed commit: `6ca8692734a10386e68a2a9824b3bbd01d25c707`
- Reviewed content: `75bd624d809da23ac708470213e53ef9c2c72f98`
- Previous review: `edaabc5825eaf4c8ed56e25b6b80fb56daa5b914`
- Baseline: `5fa47e3e8c402327f2b0d04dc401c18a4d73242d`
- Verdict: **revise**, round 2 of 3. **Only residual F01 blocks.** F02–F11 are closed. F12–F13 below are nonblocking.

## What matters
1. The main-slide corrections and spacing restoration work. **253 main pages plus 253 matching note articles are accepted structurally**, with unchanged 120/60-minute and section budgets. Keep the seven W5 splits and the selected proof depth.
2. One W6 note still prohibits using bounds from other orders. This contradicts both order monotonicity and the now-correct W5 note (F01). A small note correction, not another deck redesign, is needed.
3. Narrow the leaf outline's check-script claim as the builder proposed (F12). One optional qualifier in the singular-support discussion would also improve precision (F13).

## Findings and dispositions
Pages and line numbers below refer to the exact reviewed commit. Existing finding IDs are retained.

### F01 — Still open in the W6 common-order note
- **Type:** fact; **blocking:** yes; E18 / plan-v2.
- **Where:** `courses/privacy/lectures/02-private-learning/w06-dp-sgd-note.html`, S33 / article 38, line 527.
- **Current:** “A total certifies only the order of the column it sums: bounds taken at other orders do not certify order alpha …”
- **Replace that sentence and its parenthesis with:** “Compose bounds after expressing every step at the target order alpha. An available bound at beta ≥ alpha may be reused at alpha; a lower-order bound does not generally certify a higher target order.” Keep the preceding public, fixed-in-advance q_t/z_t qualification. Use the existing mathematical notation and E18 citation.
- **Why:** an order-10 upper bound also holds at order 2 (Mironov v3, Appendix Proposition 9). Common-order composition concerns the order at which a bound is valid, not necessarily the order where it was originally obtained. The current sentence retains the blanket prohibition under different wording.
- **Already resolved:** W5 main S14/p18 and S48a/p59 now use the target order correctly; W5 note S48a/p59 explicitly explains the valid order-2 sum. Keep those corrections. No new main slide, proof, topic or teaching time is requested.

### F02–F11 — Closed

| ID | Verified result |
|---|---|
| F02 | W5 S46b/p57 and its note certify upward-rounded 2.530 and 2.525; W6 note S36/p42 certifies 2.530. Approximate tables/plots are labelled. Independent numerical checks include the upward-rounding assertions. |
| F03 | W6 problems S21/p26 and note S07/S21 correctly distinguish E_Q[ln(p/q)] from reverse KL and give the negative sign. |
| F04 | W6 problems S12/p13 and notes/source/outline descriptions credit the valid archived expectation step. The useful pointwise expansion remains an elaboration. Actual index/normalizer corrections remain labelled. |
| F05 | W5 S11b/p15 explicitly requires P ≪ Q for the integrated Q-expectation identity. The note separates the support cases and explains why finite RDP supplies the premise later. Nonblocking precision point F13 below does not reopen the main premise failure. |
| F06 | W5 problems S22/p23 and S23/p24 require data-independent coins; notes require a common joint law. S26/p27 note correctly distinguishes any/all reveal in (a) from any reveal under independent (b). |
| F07 | W4 problems S03a/p3 has epsilon > 0 and 0 < Delta < infinity; note handles zero sensitivity as a noiseless release. |
| F08 | W4 S26/p28 now shows both complete equal-radius contours, their strokes, labels and displacement arrow. Render verified. |
| F09 | W4 note S23/article25 correctly identifies the upper norm comparison as tight. |
| F10 | Reduced prose-card/heading/algorithm rhythm and W5 deck-wide KaTeX-margin override removed. Seven W5 splits retain the content and divide existing time; changed/style-affected pages and neighbours render readably. Slide-scoped math-block treatment is accepted. |
| F11 | Mironov definition and Gaussian locators corrected; the specifically reported W5 speaker-navigation targets remapped by stable IDs after the splits. |

### F12 — Narrow the check-script claim (nonblocking)
- **Type:** fact; **blocking:** no. This answers the builder's explicit plan question.
- **Where:** `courses/privacy/lectures/02-private-learning/OUTLINE.md`, line 31; slide ID/page: not applicable (folder metadata).
- **Current:** the six scripts collectively described as each verifying deck/note/comment ID agreement.
- **Precise instruction:** retain the numerical/section-budget description, then say: “`w5p_check.py` and `w6p_check.py` also assert deck/note/comment ID agreement. All six sequences were checked separately during the recorded build/review.”
- **Why:** four scripts do not implement the advertised ID assertion. Narrow the documentation; do not expand four scripts merely to fit the sentence.

### F13 — Avoid implying the singular-case Q-moment must be finite (nonblocking)
- **Type:** fact (wording precision); **blocking:** no; wording **[judgment]**.
- **Where:** `courses/privacy/lectures/02-private-learning/w05-renyi-accounting-note.html`, S11b / article 15, line 234.
- **Current:** the Q-expectation “is finite-looking and does not recover the divergence: the identity fails.”
- **Suggested replacement:** “The Q-expectation misses the singular mass. It may remain finite even though the divergence and P-moment are infinite, so the Q-expectation identity is not valid in general without P ≪ Q.”
- **Why:** the Q-moment can itself be infinite because of the nonsingular part. The essential warning is failure of the general identity, not that every singular case gives a finite Q-moment. The main slide already has the right premise; no extra example or proof is needed.

## Request coverage
“Done” is limited to this child; it does not mean the 14-week parent is complete.

| Request | Round-2 status |
|---|---|
| C01 | Parent partial; W4–W6 built, residual F01 prevents child acceptance. |
| C02 | Done: each week 120 + 60 minutes; 540 total, all section sums verified. |
| C03 | Concepts/examples/main proofs present; one note-level fact remains under F01. |
| C04 | Done: historical HW2 Q3, midterm25 Q2/HW1 Q4, HW3 Q4 sessions retained; F04 provenance corrected. |
| C05 | Done: earlier-week problem reuse and self-contained recalls retained. |
| C06 | Done: selected core, omitted branches remain archived. |
| C07 | Done in scope/depth; Gaussian, composition and conversion proof steps preserved. |
| C08 | Done for private-training applications; later recent-topic units still held. |
| C09 | Previously accepted archive unchanged. |
| C10 | Done: no active diffusion material. |
| C11 | Approved 14-week map preserved; current counts refreshed. |
| C12 | Done: canonical spacing and seven useful W5 splits, not compression. |
| C13 | Done: learning context precedes DP-SGD; unchanged and preserved. |
| C14 | Done in this pass: readable emphasis, cards, diagrams and proof steps at restored rhythm. |
| C15 | Later LiRA/calibration scope unchanged; outside this child. |
| C16 | Earlier watermarking position unchanged; later folder held. |
| C17 | W14 recent-agent scope unchanged; later folder held. |
| C18 | Approved curriculum respected; plan-v2 remains controlling. |
| C19 | Done so far: only folder 2 active after verified folder-1 integration. |
| C20 | Folder-2 commits pushed through reviewed SHA; acceptance/integration pending. |
| C21 | No actual session limit; no recovery timer needed. |
| C22 | Local commit updates previously sent; push through 6ca8692 verified and reported at this handoff. |

## Independent verification and limits
- Reviewed r1→r2 source/semantic changes and affected neighbours from the exact archived commit, including all seven new note articles. Existing historical sources and primary evidence E17–E21 are unchanged; their r1 verification remains applicable. No fresh midterm-PDF reopen was needed or claimed this round.
- Independently reran all six numerical checks and linted all twelve HTML files: pass. Main/note IDs unique and paired in order; every prior ID retained, seven W5 suffix IDs added: S04a2, S08b, S11b, S24b, S28b, S30b, S43b.
- Counts in chronological lecture/problem order: 52/27/61/29/57/27 = 253 main and 253 notes. Verified all thirty section sums, per-article elapsed times and 120/60 totals; 170 lecture + 83 problem pages, 540 minutes. Ancestor total is 473 active main pages across the first two folders; it does not imply folder-2 acceptance.
- Rendered all 253 main pages at 1280×720. Visually rechecked **183 changed/style-affected pages and neighbours**, rather than repeating the full r1 audit. Coverage below. No new visual blocker or outer-content/KaTeX error found. Existing table-header type was not changed/shrunk in this revision.
- Tested all 253 note articles at 430px viewport: no document/article overflow or KaTeX error. Also visually inspected 19 focused note screenshots across all six companions, including new W5 articles and the revised mathematical explanations. This is not a claim that every note received an individual screenshot inspection.
- Scoped outline lint: zero stale/missing pointers; two existing ambiguous-basename warnings in the unchanged privacy course outline. Root, lecture map and new leaf pass. No unrelated outline cleanup is assigned.
- r1→r2 diff is confined to this folder, authorized root/lecture outlines and child logs. Historical sources, archive, first-folder F09, reference and shared scripts unchanged. Frozen work-r1 unchanged. Remote branch head matches the reviewed SHA; its direct parent is 75bd624 and the handoff commit is child-log-only.

### Main-page visual recheck coverage
- W4 lecture: 3–5, 7–10, 12–17, 26–29, 35–37, 49–52 (24).
- W4 problems: 2–4, 6–15, 18–21, 23–27 (22).
- W5 lecture: 3–7, 9–61 (58).
- W5 problems: 2–7, 11–13, 15–17, 21–25, 27–29 (20).
- W6 lecture: 3–7, 13–19, 23–28, 30–43, 46–52, 54–57 (43).
- W6 problems: 2–14, 25–27 (16).

## Plan decisions and next work order
- **plan-v2 remains valid.** No new plan version or Albert curriculum decision is needed for this residual implementation correction. Accept 253 pages and unchanged time. Accept the diagram-box treatment: it is not a prose-card compression finding. Keep the reviewed main-slide layouts.
- Correct F01 in the note. F12 is the requested answer to the builder's outline question; F13 is nonblocking precision work. Do not add a new monotonicity lecture, rework the six decks or change the historical files.
- In **work-r3**, also correct the disposition record: work-r2 says no optional monotonicity remark was added, but W5 note S48a does contain it. The actual remark is correct and should stay. Do not edit frozen work-r2.
- Return **work-r3.md at an exact pushed SHA**, with dispositions, changed files/IDs, note render checks and each new commit/purpose. Preserve IDs, counts and all timing. Refresh only affected authorized outlines/checks; no script expansion is required by F12.
- Child returns to **in-work, round 2 of 3**. The next content review is round 3, the final allowed round; any remaining blocker then goes to Albert. Parent remains in-work at 1/6 accepted folders. Parent integration, folders 3–6, PR/merge and first-folder F09 remain held. No session limit or recovery timer.
