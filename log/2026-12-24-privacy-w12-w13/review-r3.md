# Review r3 — W12–W13

**Reviewed commit:** `94cdbd26d2b50e746e6c2d10f43e88d84119d32e`.
**Content head:** `7aa282d89294fc6bf570ee013b66de9e86aec808`.
**Comparison:** `866d789728d7e5690f47ae1bdbc094a1662fb026`; original baseline `4de94830001d4374458fc999c4bdd4bfa26a865d`.
**Verdict: approved.** Round 3 of 3. No open blocking findings or new findings. Approval is for this exact child commit, not for the incomplete course or a merge.

The final corrections preserve the useful step-by-step proof and the distinction between a release-law guarantee and finite benchmark evidence. All five remaining items are closed; no further content edits are requested.

## Finding disposition

All paths below are repo-relative under `courses/privacy/lectures/05-data-removal/` unless stated otherwise.

| ID | Slide / page and file | Type | Blocking now | Verified resolution |
|---|---|---|---|---|
| F04 | W13 S07/p8, `w13-llm-unlearning.html:285`, matching note S07 | fact | No | Main says common Gaussian noise calibrated to the residual bound. Note explicitly requires the sufficient public scale on the previously taught parameter range. Equal variances alone are no longer presented as sufficient. |
| F10 | W12 problems S18a/p20, `w12-problems.html:414–425` | design rule | No | Redundant highlight removed; five readable rows retain the update, three premises and conclusion. S18a/b still total one minute. |
| F14 | `OUTLINE.md:55,67,79`; root `OUTLINE.md:177–178` | design rule | No | Inline starting anchors now reach actual slide tags, not preceding comments. All 55 checked leaf/root anchors pass. Shifted W12 problem section ranges are correct; the established range-end convention is preserved. |
| F16 | W13 S32b/p35, `w13-llm-unlearning.html`, matching note S32b | fact | No | Reciprocal formula is restricted to positive components; a zero component gives utility zero by continuous extension. Note keeps the positive near-zero intuition. Time remains 1.5 minutes. |
| F17 | W12 problems S16/p17, `w12-problems-note.html:236–240` | fact | No | Historical full-data-Hessian formula is correctly identified as the influence estimate θI, not retained-Hessian θN. “It need not equal it” correctly avoids claiming equality is impossible. Original exam source is unchanged. |

F01–F03, F05–F09 and F11–F13 remain closed from r2. F15 remains closed as an accurately recorded, nonblocking historical process exception: `bf9f1be` included check adaptations as well as attribute-only HTML ID additions. Do not rewrite that history. No preferences require a response.

## Request coverage

| Request | Status at this child approval |
|---|---|
| C01 | Done for W12–W13; the full refactor is not yet complete. |
| C02 | Done for this folder: 120/60/120/60 minutes. The 14-week completion remains a parent gate. |
| C03 | Done: concepts, examples and selected main proof steps are on the lecture slides. |
| C04 | Done: historical HW4 Q4(a–c) and corrected Q5(b–c), with source labels, attempts and solutions. |
| C05 | Done: sessions appropriately reuse earlier Gaussian material. |
| C06 | Done: selected convex theory and one LLM-unlearning benchmark, not a method catalogue. |
| C07 | Done: selected existing depth preserved; no deeper theorem unit added. |
| C08 | Done for this folder: theory-to-application connection, GA/NPO and TOFU context with explicit limitations; W14 overview remains pending. |
| C09 | Previously completed archive preserved unchanged. |
| C10 | Done: no diffusion content added. |
| C11 | Approved 14-week sequence preserved. |
| C12 | Done: useful splits and progressive explanations retained, without adding teaching minutes. |
| C13 | Done: application background, method names, reference-model roles and benchmark metrics explained. |
| C14 | Done: readable main text and capacity; final sixth-element issue removed. |
| C15 | Earlier approved LiRA treatment preserved; no new calibration unit. |
| C16 | Earlier watermarking placement preserved. |
| C17 | Not part of this folder: W14/folder 6 remains held pending the sequential gate. |
| C18 | Approved parent scope implemented without a curriculum/depth/time change. |
| C19 | Sequential gate respected: parent integration and folder 6 are not released by this review. |
| C20 | Child changes committed and pushed; log-only closeout still required. |
| C21 | No actual session limit reported or detected; no recovery timer needed. |
| C22 | Brief commit updates cover the three newly pushed commits; no limit event to report. |

## Independent verification

- Exact git diff/archive, not a working tree. New commits are `1c1ced5` (review logs), `7aa282d` (four HTML files and two authorized outlines), `94cdbd2` (work-r3 only). GitHub REST confirms child `94cdbd2` and unchanged parent `4de9483`.
- Four check scripts pass; eight HTML files lint. Counts remain **56/32/57/28 = 173 main slides and 173 paired notes**, **360 minutes**. All four note ID sequences and pace lines are unchanged from r2; its independent original-row/section timing verification remains valid and the checks pass again.
- Rendered and visually read 12 changed/paired/neighbour main pages: W12 problems pp16–21 and W13 lecture pp7–9,34–36. Read all changed note text and inspected the three changed articles at narrow width. No blocking visual defect, small required text, overlap or KaTeX error found. Printed changed decks have 32 and 57 pages.
- All four main decks have zero scroll overflow; all four notes have zero article/display-math horizontal overflow at 415px. Capacity audit passes, including the five-row S18a.
- Independently checked 55 semantic slide-start anchors in the leaf/root outlines: zero mismatches. Authorized range pointers pass. Global outline-lint still reports the unchanged environment-only missing absolute scratch path in `courses/trustworthy-ai/OUTLINE.md:333` and seven inherited warnings; these are outside this child and are not new defects.
- Raw figures, check scripts, accepted folders 1–4, archive/exams, shared files, folder 6 and parent logs are unchanged in this round. Frozen prior work/plans/review records are preserved; newly copied review-r2 matches the working record.
- This is source, mathematical, presentation and functional verification, not empirical replication of the papers.

## Plan/source decisions

No new plan version. Active plan-v2 and its original row/section/time budgets remain in force. Preserve E21's accepted TOFU §2.2.2 normalization choice with the explicit Table1 conflict disclosure. E22's correction of the reviewer's S18 timing typo remains authoritative; no time was added. E23 records the final verification.

## Closeout — next action only

1. Create one log-only commit directly after `94cdbd26d2b50e746e6c2d10f43e88d84119d32e`, limited to `log/2026-12-24-privacy-w12-w13/`.
2. Copy this `review-r3.md` unchanged; refresh this child's living `job.md` and `evidence.md`. Copy `requests.md` only if needed; it is unchanged. Preserve plan-v1/v2, review-r1/r2 and work-r1/r2/r3 exactly.
3. Do not change teaching files, notes, checks, assets, outlines/status lines, parent logs or folder-1 F09. Push normally and report the exact closeout SHA and changed paths.
4. No child PR, parent integration or merge. Wait for the separate parent-integration pointer after closeout verification. Parent remains at `4de9483`, 4/6 folders integrated, 887 main slides/887 notes/1980 minutes; approved-but-unintegrated folder 5 brings the built totals to 1060/1060/2340. Folder 6 stays held.
