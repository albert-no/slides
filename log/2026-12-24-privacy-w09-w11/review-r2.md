# Review r2 — W9–W11 LLM privacy

- **Reviewed commit:** `20290e22fcd1a9a264e37fc6eb9fc9f30927411c` (exact pushed head independently verified).
- **Previous reviewed commit:** `8faf6282df4c1deed20dce80b3492ee2e907fd5f`.
- **Content commit:** `fc5faba8bfe44c00d3231524c5c5feae59f2dbf0`; outlines `af5c86fd17402dea0c5883d13a863ade0b4f41fd`.
- **Verdict: revise. Round 2 of 3.** One blocking regression, F15. F16 is optional wording precision.
- **Plan:** plan-v2 remains active; no argument, source selection, scope, depth or time change.

## Outcome

The substantive round-1 corrections are implemented, and the missing glyphs are fixed. The new W10 detector diagram and mechanism/null recap are clear. Counts, IDs and all teaching budgets remain **248 main pages + 248 note articles, 540 minutes**.

One small design repair remains: the new W9 audit table has **five rows including its header, plus a highlight = six body elements**, exceeding the mandatory five-element limit. It renders without overflow, but that does not waive the limit. Keep the exhibit and its content; this does not require a new slide or more time.

## Round-1 findings rechecked

| ID | Status | Exact-head result |
|---|---|---|
| F01 | Closed | W9 S45 and note distinguish single-draw q from repetition budget m. |
| F02 | Closed | W9 S13b describes an average-loss objective; S15 distinguishes parameter updates from supplied context and does not infer absence from training. Optional note precision in F16.1. |
| F03 | Closed | Exact-before-rounded PPL expressions; rank/exposure/loss/PPL units and rank-versus-rise corrected in main/notes. W11 loss qualifier no longer includes PPL. |
| F04 | Closed | W9p S11 explicitly labels strict cutoff and rate equivalence; quoted historical wording unchanged. |
| F05 | Closed | W10 S31 no longer infers dependence from list equality alone; S51 separates mechanism/statistic/reference null. |
| F06 | Closed | W10 S40 defines thresholded detection; S43 supplies each numerical answer's inputs; note and leaf agree. |
| F07 | Closed | DP-training example labelled; fixed-neighbour guarantee separated from benchmark rates; no automatic cross-game transfer. Optional phrasing in F16.2. |
| F08 | Closed | W11 S48 score direction corrected; LiRA note no longer promises equal shifts or total confound removal. |
| F09 | Closed | Score/kappa selection versus threshold-rate selection separated; fixed-test/iid premise attached to zero-error calculation. |
| F10 | Closed | Epsilon-zero notes include delta>0 and distinguish nonunique corner from nonexistence of maximizers. |
| F11 | Closed | All six affected W9 pages have visible boundary/loop notation; browser renders and the PDF check agree. |
| F12 | Original exhibit requirement addressed; regression F15 open | W9 S48 now has an audit exhibit; W10 S41 has the outcome/limits diagram with the required qualifiers. W9 table construction introduced the separate element-budget violation. |
| F13 | Taken, closed | Leaf accurately distinguishes W9 coordinate generation from deck-SVG assertions; work-r2 supersedes the prior claim without editing frozen work-r1. |
| F14 | All five taken, closed | Stray SVG text removed; Duan truncation/locator fixed; Gaussian possibilities, token-ID wording and NLL expansion corrected. |

## New findings

### F15 — Audit table exceeds the five-element budget
**Type:** design rule. **Blocking:** yes. **Authority:** DESIGN_SYSTEM §1 Priority2; plan-v2 common contract. `[judgment: exhibit simplification]`

- **Where:** `courses/privacy/lectures/04-llm-privacy/w09-llm-memorization.html`, **S48 / page51**, lines1157–1170; table header at1161, four data rows at1163–1166, highlight at1169. Matching note: `courses/privacy/lectures/04-llm-privacy/w09-llm-memorization-note.html`, S48/article51, lines671–680.
- **What is wrong:** one header row + four data rows + one highlight = **6** body elements. Table rows count separately, including the header. Both the source count and independent browser audit confirm it.
- **Concrete fix:** simplest: remove the redundant “Field / Fixed before scoring” header row, retaining all four labelled data rows and the reporting takeaway. This gives **4 + 1 = 5**. A different compliant exhibit is also acceptable, but do not hide rows in wrappers or reduce type/spacing. Keep the existing S48 ID, three-minute budget and all four experiment fields. Update the note only if its description changes.
- **Why:** the capacity limit is mandatory even when a page fits. The content and the new visual anchor are otherwise good; do not revert to the bare list.
- **Acceptance:** at most five body elements; unchanged four fields/takeaway/ID/time; render S47/S48/S49 and check the paired note. No extra slide is needed for the suggested fix.

### F16 — Two optional wording precisions
**Type:** preference / wording precision. **Blocking:** no. `[judgment]` Please take or briefly disposition; neither starts another round.

1. **Where:** `courses/privacy/lectures/04-llm-privacy/w09-llm-memorization-note.html`, **S15 / article16**, line237. Current “An output that repeats context is therefore no evidence either way” → **“Repetition of supplied context alone does not establish training membership or nonmembership.”** Reason: keep the intended distinction about what has been established, rather than asserting that such an observation has exactly zero evidential value under every possible experiment. Main S15 is already appropriately limited.
2. **Where:** `courses/privacy/lectures/04-llm-privacy/w11-llm-membership.html`, **S44 / page44**, lines1113–1114; paired `courses/privacy/lectures/04-llm-privacy/w11-llm-membership-note.html`, S44/article44, line567. Main “For each fixed neighbouring release pair” → **“For each fixed neighbouring dataset pair”**, then refer to tests **of its releases**. In the note, “for the two released models of that pair” → **“for the two distributions of released models induced by that pair.”** Reason: neighbours are datasets; FPR/TPR average over releases, not two fixed output samples. The existing paragraph already identifies the training-set pair, so this is a precision edit, not a new theorem or reopened game-definition requirement.

## Request coverage

| Comments | Status |
|---|---|
| C01, C02 | Folder4 structure and 120+60-per-week budgets done; full 14-week course still incomplete. |
| C03, C07 | Selected concepts/examples/proofs and substantive qualifications now done. |
| C04, C05 | Historical selections and their permitted earlier-week correspondence preserved. |
| C06, C10 | Narrow selection and exclusion of diffusion preserved. |
| C08, C13 | Practical context and stepwise LLM background done for this folder. |
| C09 | Previously accepted archive preserved unchanged. |
| C11, C18 | Approved argument/course map preserved; no curriculum change. |
| C12 | Stepwise splits preserved; no page compression to meet an artificial count. |
| C14 | Not fully done: F15 capacity correction remains. Glyph/readability corrections otherwise done. |
| C15, C16 | Conceptual LiRA recall/no calibration unit; early W10 watermark questions now correctly scoped. |
| C17 | W14 held by scope, not built or released here. |
| C19, C20 | Sequential child commits preserved; parent integration remains held pending approval and closeout. |
| C21 | Not triggered: no actual session limit or recovery timer. |
| C22 | New pushed commits reported briefly to Albert; no duplicate routine round notification. |

## Independent checks and review scope

- All four post-r1 commits inspected; only authorized folder4 HTML, leaf/root outlines and child logs changed. No check script or shared reference/style/script changed. Six reviewer records were byte-identical before the living-header update. Frozen plan-v1, requests and work-r1 remain unchanged.
- Six local checks: ALL PASS. Twelve HTML lints: ok. All248 IDs and paired articles, slide ordering, two changed titles, row/section timings and 120/60 totals agree. No ID renumbering or page changes.
- Rendered all248 main pages and generated all six PDFs; counts54/29/54/27/50/34. **Visually reviewed68 changed/adjacent pages:** W9 lecture27, W9 problems6, W10 lecture14, W11 lecture18, W11 problems3. W10 problems has note-only edits. No new clipping, missing glyph, overlap or footer collision on inspected pages. W9 S13b was also checked from the PDF.
- Read all changed notes and their neighbours (**69 articles**), plus changed front-matter conventions. Inspected eight focused narrow note screenshots across all six pairs. All notes have zero article/display-math horizontal overflow at415/430/1280; no KaTeX errors. Main-page bounds/scroll checks are clean. Element-budget audit flags **only F15**.
- Builder work-r2 explicitly says it did not render most unchanged neighbours. Reviewer coverage above independently supplies that check for this round; do not describe it as builder coverage. For round3, render the changed pages **and neighbours** as requested.
- Four scoped outlines:0 stale/missing pointers,2 pre-existing ambiguous-basename warnings. Scoped pointer diffs/status/counts checked. The W9 generation-versus-SVG-assertion documentation is now honest. No new literature claim requiring a new research pass.

## Next handoff

Keep plan-v2 active. Fix F15 and disposition F16; avoid unrelated changes. Copy review-r2 unchanged, refresh this child's living records and any affected scoped line pointers, then return **work-r3** with exact pushed SHA, new commit purposes, finding dispositions and changed/neighbour render evidence. Preserve all existing IDs/counts/time unless a necessary split is explicitly reported. This is the final normal review round; unresolved blockers after round3 go to Albert.

No parent records, parent integration, folders5–6, F09, PR or merge are released by this review.
