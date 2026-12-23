# Round 2 review — W1–W3

- Reviewed commit: `1322fad4dbf8baac1f4f8ba1cce831dde648f85f` (content integration `9f18d4e`).
- Previous review: `d0231c4594f0408a9036da086e7b90b610c0a4ab`; baseline and ID-only SHA unchanged in job.md.
- **Verdict: revise.** Round 2 of 3. Two bounded corrections, F21–F22, remain. Folder 2 stays held.

## What matters

1. The substantive round-1 revisions work: the rate boundary, block mismatch, stopped-string entropy and measured-versus-population distinction are now correct. Keep the revised argument and teaching allocation.
2. Make the atypical-error explanation agree with the newly explicit empty-typical-set case (F21).
3. Clear the live slide-number indicator from three revised figure citations (F22). PDFs hide that indicator, so a PDF-only check misses this collision.

All F01–F20 are closed as specified below. Do not reopen the approved figure sequence, rework the other five decks, or add teaching time to address these two small findings.

## Review coverage

Pass A: reviewed the changes from the previous exact commit, their surrounding arguments and paired notes; checked revised source interpretations, chart data, arithmetic and problem solutions. The unchanged full-content and archive checks from round 1 carry forward.

Pass B: generated all six PDFs from the exact archive and inspected the changed slides and neighbours: L1 p9–11,20–22,28–39; L2 p7–13,17–21,32–36,39–42; L3 p19–22,24–30,34–37; P1 p7–9; P2 p1–5; P3 p8–14 (69 pages). Also checked full-size live renders of the repaired additivity proof, L2 recap, arithmetic figure crops and new chart details. Tested all six notes at 430px; inspected the repaired P1 S05 table. Scratch renders are not tracked deliverables.

| Request | Status for this folder |
|---|---|
| C01 | Structure done; approval waits for F21–F22 |
| C02 | W1–W3 done; remaining weeks belong to the parent sequence |
| C03 | Concepts, examples and main proofs present; F21 is the remaining proof-explanation correction |
| C04 | Done: historical questions and subpart provenance retained |
| C05 | Done: selected core, not an exhaustive archive copy |
| C06 | Done: scope/depth maintained |
| C07 | Done: prediction metrics and LLM-based lossless coding |
| C08 | Done: archive verification from round 1 carries forward; archive unchanged in round 2 |
| C09 | Approved parent plan, not a new review deliverable |
| C10 | Done: no generative-model detour |
| C11 | Done: repeated theory/application connections |
| C12 | Content and figures done; final live-citation clearance remains in F22 |
| C13 | Deferred to the approved later folders |
| C14 | Deferred to W13–W14 |
| C15 | Done: cumulative problem sessions use taught material |
| C16 | Done: actual first-folder decks and notes |
| C17 | Done: later folders remain stubs, unchanged this round |
| C18 | Done: three lecture/problem pairs and six notes |
| C19 | Done: independently rechecked 90/90/90 and 40/40/40 minutes |
| C20 | In progress: exact folder commits reviewed; next-folder release held |
| C21 | In progress: both review passes completed twice; final targeted revision required |
| C22 | Conditional; no limit event detected, no recovery timer active |

## Round-1 finding closure

| Finding | Status and verification |
|---|---|
| F01 | Closed. L2 S31/p33 and S39/p41 distinguish R>H, R<H and the unaddressed equality case. |
| F02 | Closed. L3 S25/p26 controls only termination overhead; no general claim about normalized entropy or KL remains. |
| F03 | Closed. P3 S11a–S12/p11–13 distinguish 20 expected symbols from 21 bits of tuple/string entropy. The note supplies the bijection. |
| F04 | Closed. L1 S32/p34 and notes distinguish finite held-out loss from population CE, H and D, with representation/unit assumptions. |
| F05 | Closed. L1 S29/p29 separates fixed evaluation conditions from convertible reporting units. |
| F06 | Closed for the requested floor count and complete decoder definition. The new empty-set explanation leaves the separate inconsistency F21. |
| F07 | Closed. L2 S38/p40 uses p_n and q_n for whole-block laws, including support conditions. |
| F08 | Closed. The nondegenerate support/positive-length convention is visible in the construction and recap. |
| F09 | Closed. The note distinguishes the paper's printed expression from our contained-cell rule. |
| F10 | Closed. P3 S09/p9 says to read X_1 before the ten unary terminators. |
| F11 | Closed. L1 S10/p10 fits its widened math panel at normal type; the equation was not substantively changed. |
| F12 | Closed. L1 S21/p21 has a three-row block and a separate one-line conclusion. |
| F13 | Closed. L2 S10b1–S10b2/p11–12 split the allocation table into readable steps without adding time. |
| F14 | Closed for figure readability and the step connection. L3 S27a–S27b/p28–29 are legible crops; the body-size key repeats the crucial intervals and output. Citation collision is separately F22. |
| F15 | Closed for chart readability. Overview and two detail windows retain source data; displayed primary labels are 26px, annotations 21px. L3 uses the same overview. |
| F16 | Closed. P1 S05's transposed note table fits the 430px viewport without horizontal scrolling. |
| F17 | Closed. P2 S03/p4 has visibly rendered invalid-outcome markers. |
| F18 | Closed. References now resolve to the committed check programs, not discarded scratch. |
| F19 | Closed. P2 S02a–S02b/p2–3 preserve the question across a setup/example and assumptions/task sequence. |
| F20 | Closed. P1 S08/p8 says runs end almost surely. |

## New findings

### F21 — Do not assert every atypical input is decoded wrongly
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/lecture02-lossless-limits.html`, S33/p35, line656; matching `lecture02-lossless-limits-note.html`, S33/p35, line547.
- **Type:** fact. **Blocking: yes.**
- **Current → fix, main:** “Atypical inputs are decoded wrongly; only their total mass vanishes” → “Only atypical inputs can be decoded wrongly; their total mass vanishes.”
- **Current → fix, note:** replace the sentence ending “which is not that block” with: “An atypical block need not be recovered. If the typical set is empty, the decoder's fixed output can happen to equal the input. Every typical block is nevertheless recovered exactly, so errors are confined to the atypical set.” Keep the displayed inclusion and error bound unchanged.
- **Reason:** the decoder is now correctly defined for an empty typical set, but its arbitrary fixed output can be one of the atypical inputs. For example, p=(3/4,1/4), n=1 and epsilon=0.1 give an empty typical set; a fixed output equal to the first symbol is correct with probability 3/4. The proof needs only error ⊆ atypical, not equality. This is a qualifier repair, not a request for a new example slide.

### F22 — Revised figure citations collide with live pagination
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/lecture01-entropy-loss.html`, S31a/p31, line846; `courses/infotheory/lectures/01-entropy-lossless/lecture03-arithmetic-llm.html`, S27a/p28 line544 and S27b/p29 line553.
- **Type:** design rule (DS §1 overflow / §8 render acceptance). **Blocking: yes.**
- **Fix:** `[judgment]` Shorten/reposition these citations into unoccupied footer space at normal citation type. Preserve author/venue/year/figure and the necessary crop or re-render disclosure; fuller handling detail already belongs in the notes. Keep the slide-number indicator, and do not modify the shared reference engine for this local repair.
- **Reason:** at a 1280×720 live viewport after animations finish, L1's citation extends to approximately x1226 and L3's to x1270, while the visible page counter occupies x1194–1258 on the same text line. The words at the end are overprinted. Keyboard navigation reproduced this with actual counters 31/39, 28/39 and 29/39. Printing hides pagination, explaining the clean PDFs.
- **Acceptance:** inspect these three pages in the normal HTML deck after animation, with the counter visible, and in PDF. Recheck neighbouring figure pages; if a local citation rule affects more pages, check all affected footers. Do not shrink the figures, their keys, or citation type to make room.

## Decisions on work-r2 questions and deviations

1. **Accept L2 S08's wording.** “m ≥ 2 source symbols; one positive integer length each” is the appropriate Kraft formulation; the probabilistic support convention is stated where needed.
2. **Accept the two arithmetic-figure crops.** Their numeric labels function as annotations to a body-size reading key. The necessary retained interval and output are repeated outside the crop, and the actual numbers are now readable. This is not a general exception allowing primary diagram labels below body size. No further split or redrawing is requested.
3. **Accept the OpenAI detail titles as descriptions of the displayed model-group points.** Source-spec values confirm the early reversal (GPT-4.5 0.876 → GPT-4.1/o3 0.902) and the subsequent decreasing sequence (0.893, 0.888, 0.871, 0.848, 0.828, 0.783, 0.761), with internal-model point 0.732. Do not imply a separately measured difference between model versions grouped at one plotted point.
4. **Retain the “?” band annotation.** It comes from the verified source spec and is explicitly identified as the article's annotation, not a measurement or theorem.
5. **No plan version change.** The figure splits preserve their original total minutes; the note-only first-symbol mismatch example is a bounded explanation of the corrected claim, not a new required lecture topic. plan-v1 remains the scope/argument authority.

## Verification and next handoff

- All 12 deck/note lint checks pass.
- All four committed numerical checks pass; revised chart values, AIXI intervals and stopped-string accounting independently inspected.
- Main/note IDs match in order and are unique: 39/42/39 lecture slides and 14/14/14 problem slides, 162 pairs total. All six note pacing totals independently match the required 90/40 targets.
- No KaTeX errors or visible horizontal note overflow at 430px. The previous absolute-path outline issue remains outside this job and was not changed; no new archive or later-folder implementation appeared in this diff.
- The original OpenAI spec is unchanged from the independently verified round-1 source. Cropped figure assets and their provenance were inspected directly as well as in slides.
- Next work order: F21–F22 only, plus any resulting local mapping/outline maintenance. Return work-r3.md and an exact commit. Round 3 will recheck only those changes and their neighbours. If blockers remain at that round's end, escalate rather than start a fourth round.
- No approval, integration release, PR or merge authorization is issued by this review.
