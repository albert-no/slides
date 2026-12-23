# Plan v3 — Complete the three remaining W1–W3 clarity fixes

## Changes from v2
Albert C27 (2026-12-23 07:50 Asia/Seoul) authorizes as many rounds as needed and continuation through the remaining folders. **Resume implementation; the cap-only escalation is resolved.** Next work report is work-r3, followed by exact-commit review. The previous two-round limit and implementation hold in review-r2 are superseded by this direct author authorization, not by approval of the outstanding work.

Original baseline remains **ff3811240862e7e55bfc891e2c5e21ab26ddf673**. Continue the existing child branch from **4084fab88c52d8532f560600de8c691626f3670e** (pushed escalation record); its teaching is byte-identical to reviewed **97e211d2eaa65a17981d98f2d6338969e58c9b88**. Page/line locators below refer to97e211d and remain valid at4084fab. All v1/v2 content, sources, proof/support qualifications, group times and protection requirements remain unless explicitly amended here.

This is a narrow completion pass, not a fresh full-folder rewrite. Preserve the five closed findings F01/F03/F04/F06/F07. No additional slides, facts, sources or learning objectives are required.

## Coverage
| Request / finding | Location | Action |
|---|---|---|
| C24/C26, persistentF02 | L01 S13b1 p19 | Remove redundant narration beneath the weights/prices table |
| C25/C26, persistentF05 | L01 S40a p41 | Keep the prefix–target table as the single reading task; narration remains in the note |
| Existing paired-note consistency, F08 | L01 note S02/S36/S37, pp2/65/66 | Retarget remaining pre-split page references |
| C27 | Current job and all later clarity folders | As-needed rounds; sequential progression after approval/closeout/integration |

## P1 — Required changes
Folder prefix: `courses/infotheory/lectures/01-entropy-lossless/`.

### 1. F02 — Read the Weights and Prices [judgment]
- **File / anchor:** `lecture01-entropy-loss.html`, S13b1 p19, divL587; remove the two narration lines atL596–597 beginning **“Weight…”** and **“Price…”**.
- **Point / exhibit:** source frequencies and model prices are distinct quantities; the existing four-row table already labels source p, model q and price −log q, with all actual values.
- **Must retain:** title, full table, values and synthetic provenance. Keep the explanation of frequency versus price in the paired S13b1 note (already present at articleL279). No need to duplicate it on the main slide.
- **Time / acceptance:** same0.75min, same ID/page. Four table rows, no extra post-table narration; no shrinkage or compressed rhythm. S13b2 remains the separate0.75min averaging step and is unchanged.
- **Evidence:** E02/E07/E10 and exact review-r2 F02. Reason: remove a second reading pass without losing the explanation.

### 2. F05 — One Text Supplies Prefix–Target Pairs [judgment]
- **File / anchor:** same main file, S40a p41, divL1038; remove the two post-table lines atL1048–1049 beginning **“Every prefix…”** and **“Score is small…”**.
- **Point / exhibit:** one fixed toy text supplies the actual prefix and target for each position; keep the existing five-row table, symbolic log-loss scores and toy-source citation.
- **Must retain:** both removed explanations in paired noteS40a (already present at articleL565), including that the actual text supplies targets and no continuation is sampled. The main title/table remain self-contained. Keep S40b's training versus frozen held-out evaluation unchanged.
- **Time / acceptance:** same1min, same ID/page; five table rows only. The S38/S39/S40a/S40b bridge stays5min after S24. No new wrapper, type reduction or spacing compression to evade capacity counting.
- **Evidence:** E03/E07/E10, original Delétang ICLR2024 §2 pp3–4 already in the evidence register, and review-r2 F05. No new empirical claim.

### 3. F08 — Finish the instructor-note reference migration
- **File:** `lecture01-entropy-loss-note.html`.
- **S02 p2, L62:** Mismatch **16–35 →16–37**; Prediction Metrics **36–62 →38–65**. Leave Uncertainty5–15 unchanged.
- **S36 p65, L883:** CE=H+D **22–23 →23–25**; Gibbs with equality **28–33 →30–35**; H≤log m **34–35 →36–37**; E[hat h]=CE **41 →44**. Leave H≥0 and independent-additivity pointers unchanged.
- **S37 p66, L894:** **Slides22–23 →Slides23–25** and **Slides48–49 →Slides51–52**.
- **Acceptance:** every listed number lands on the intended topic/proof and agrees with the updated note overview. No mathematical prose, page count, ID or pace change. Check the rest of this note's numeric slide references against the current page map so the migration is complete.
- **Evidence / reason:** E10 and exact97e211d page map; the instructor must not be sent to unrelated or incomplete material. These are in-scope L01 note references, not the later-folder source locators deferred under parent E45.

## Integration, protection and checks
1. Edit only the L01 main/note pair for these fixes, plus affected leaf/root/series outline pointers and the authorized records. No numerical/check-script or asset changes are expected. If one is genuinely required, explain it in the report. Preserve all other teaching, historical questions, archive, canonical sources, shared reference and root scripts.
2. Recompute affected L01 line pointers from the resulting file, including proof/section boundaries in leaf/root outlines. Counts remain66/60/61 lecture and20/24/23 problem pages =254; current course total943. Counts are targets rather than a prohibition on a justified split, but no split is needed by this specification.
3. Preserve every current ID and all per-slide/group times, including student work. Check ordered main/note IDs, note numbering and elapsed totals;90/90/90/40/40/40 and the5min bridge must remain unchanged.
4. Re-render changed main pages and neighbours (L01 pp18–20 and40–42) in live and print; read the affected note articles and narrow-note layout. Rerun four local numerical suites,12HTML lints and scoped root/series/leaf outline checks. Independently count table rows plus direct body elements on the two repaired pages; passing geometry/lint alone is not capacity compliance.
5. Copy this frozen plan-v3 and current child living files. In the same normal revision record, copy parent plan-v7 and current parent job/requests/evidence. review-r2 is already recorded; do not rewrite frozen files. Announce every commit with local/pushed status.
6. Submit exact pushed **work-r3.md**, disposing of F02/F05/F08 and reporting all changed files, verification and any plan issue. Continue additional bounded rounds only if blocking findings remain; no fixed numeric cap under C27.
7. After approval, use a child-log-only closeout and await the reviewer’s exact parent fast-forward order. Then slides-review releases the W4 plan and continues the remaining folders sequentially without another routine Albert-approval stop. No next-folder teaching before its plan; no new PR or merge authorization.
