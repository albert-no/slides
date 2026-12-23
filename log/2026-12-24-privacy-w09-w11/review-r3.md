# Review r3 — W9–W11 LLM privacy

- **Reviewed commit:** `fcc2788f03c53f62e81c8c11458d166a94ae1384` (exact pushed head independently verified).
- **Previous reviewed commit:** `20290e22fcd1a9a264e37fc6eb9fc9f30927411c`.
- **Content and leaf-pointer commit:** `97d69c55d2806a708a302e1e5f053e6811a0a332`.
- **Verdict: approved. Round 3 of 3.** No open blocking findings.
- **Scope:** folder 4 only. Plan-v2 remains active; no curriculum, depth or time change. This is not parent integration or approval of the complete course.

## Outcome and finding closure

The final capacity defect is fixed without losing content or compressing type. Both optional wording precisions are taken. The stepwise explanations and statistical qualifications remain intact: **54/29/54/27/50/34 = 248 main pages, 248 paired note articles, 540 minutes**.

Paths below are under `courses/privacy/lectures/04-llm-privacy/`. These are closures, not new change requests.

| ID | Where | Result |
|---|---|---|
| F15 | `w09-llm-memorization.html`, S48/p51, lines1157–1169; paired note article51 | Closed. Removing the redundant header leaves four labelled data rows plus one highlight: five body elements. All four experiment fields, takeaway, cite, ID and three-minute budget remain. The unchanged note correctly describes a four-row audit table. No style/type/spacing change. |
| F16.1 | `w09-llm-memorization-note.html`, S15/article16, line237 | Taken, closed. Repetition of supplied context alone does not establish training membership or nonmembership; the universal “no evidence either way” wording is gone. Main and note agree. |
| F16.2 | `w11-llm-membership.html`, S44/p44, lines1113–1114; paired note article44, line567 | Taken, closed. Neighbours are datasets; tests concern their releases. The note explicitly identifies the two distributions of released models. Rebalancing the two card paragraphs preserves meaning and keeps the inequality whole. No new theorem or claim. |
| F01–F14 | Locations in frozen reviews r1/r2 | Remain closed. F12's exhibit requirement is now fully resolved with F15 closed. No unrelated teaching change in this round. |

**Report-locator clarification:** work-r3 calls W11 page43 “S42”; the exact file has **S43/p43** (S42 is p42). The independently checked neighbourhood is S43/S44/S45, pages43–45. This is only a report locator typo; do not amend the frozen work report or any teaching file.

## Request coverage

| Comments | Status |
|---|---|
| C01, C02 | Done for folder4: three weekly lecture/problem pairs, each120+60min. Full14-week course remains incomplete. |
| C03, C07 | Done: selected concepts, examples and main proofs retain depth and the necessary assumptions. |
| C04, C05 | Done: historical Final2026/HW4 selections and permitted earlier-week correspondence preserved. |
| C06, C10 | Done: narrow selection, no diffusion detail. |
| C08, C13 | Done for this folder: practical LLM context and stepwise background precede measurements. |
| C09 | Previously accepted archive unchanged. |
| C11, C18 | Approved argument, weekly map and stage1–3 decisions preserved. |
| C12, C14 | Done: accepted stepwise splits retained; final table meets capacity limits; inspected pages remain readable at canonical type/spacing. |
| C15, C16 | Done within this scope: conceptual LiRA recall without a calibration unit; W10 watermarking and basic questions retained with correct detection premises. |
| C17 | W14 remains planned and held; not built or released by this approval. |
| C19, C20 | Sequential folder build/commits preserved. Child log-only closeout and separately gated parent integration remain pending. |
| C21 | Conditional instruction active; no actual session limit or recovery timer. |
| C22 | Two newly pushed commits verified:97d69c5 content/leaf pointer, fcc2788 work report/child records. Brief grouped Slack commit update accompanies this verdict. |

## Independent verification

- Both new commits and their ancestry inspected. Only four folder4 HTMLs, one leaf pointer and this child's logs changed. No other deck, note, check, figure asset, ancestor outline, parent log, accepted folder, archive, exam, shared script or reference changed.
- All seven reviewer records were byte-identical before the living-header update. Earlier frozen plans, reviews, requests and work reports are unchanged. The report commit after97d69c5 is child-log-only.
- Six local checks ALL PASS; twelve HTML lints ok. All248 paired IDs/order/counts and every note pace line are unchanged. Existing row/section/120-or-60-minute checks pass. No slide added, removed, split, reordered or retitled.
- Exact-commit archive used for all checks and renders. Rendered the two changed main decks (104 pages); PDFs have54 and50 pages. Visually inspected **nine relevant pages**: W9 pages15–17 and50–52; W11 pages43–45. The two changed main pages were also read at full resolution. No clipping, overlap, footer collision, missing glyph or broken inequality on inspected pages. Browser element-bound checks and KaTeX checks are clean on both changed decks.
- Read corresponding **nine note articles**, including the unchanged S48 note and changed-note neighbours. Inspected focused415px screenshots of W9S15/S48 and W11S44. All six notes have no article/display-math horizontal overflow at415/1280px; the two changed notes also pass at430px with no KaTeX errors.
- Element-budget audit across all248 main pages finds no over-budget slide. F15 is independently confirmed at four table rows plus one highlight.
- Four scoped outlines:0 stale/missing pointers,2 pre-existing ambiguous-basename warnings. W9's corrected range end1204 lands on S51's opening slide element. All other pointers/counts remain unchanged. Current “in review” outline status is intentionally frozen until a separately authorized integration/update.
- No new literature or numerical claim. Source decisions and round1/2 verification remain in force; this final pass rechecks only the changed material and its context.

## Plan decision and closeout gate

1. **Approve only the exact reviewed head above.** Plan-v2 unchanged; no plan-v3 or further content round is needed.
2. **Next work order is child-log-only closeout:** copy this review-r3.md unchanged and refresh this child's job.md, requests.md and evidence.md copies. Preserve all frozen records. Commit and push only under `log/2026-12-24-privacy-w09-w11/`, directly after `fcc2788f03c53f62e81c8c11458d166a94ae1384`; return the exact pushed closeout SHA and changed paths.
3. **Do not edit teaching files, notes, checks, figures, outlines (including their status), parent logs or folder1 F09 during closeout.** No parent integration yet. The reviewer first verifies that every post-review commit is child-log-only; parent integration then requires a separate pointer.
4. Parent REST head remains `a7b70fc195c20f6cabcc264315b3e68dbe169271`: **3/6 folders integrated,639 main+639 notes,1440min**. This approved child is not yet integrated;887 main+887 notes/1980min describes the cumulative built child tree, not the parent checkpoint.
5. Folders5–6 and F09 remain held. No child PR, parent PR, merge, main update, rebase, squash, force push or deletion. No actual session limit or timer.
