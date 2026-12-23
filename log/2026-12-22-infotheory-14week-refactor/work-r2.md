# 14-week refactor — work r2 (final clarity audit, completion labels, C28 cleanup)

Plan: parent plan-v9. Historical work-r1/review-r1 (original-course audit) are unchanged.

## Branch and commits

- Branch `2026-12-22-infotheory-14week-refactor`, worked directly on it from the frozen baseline d0c4ebc22d986a986174805816bc42820b4f72cd (ff-only ce7bf42→d0c4ebc done on order; no new commit then).
- e30bd168a8ee9598bd391046e27eba50bb88183a — P1: three outline lines only (pushed; C23 pointer sent).
- This report and the copied records: the head commit named in the pointer.
- Remote main/base 0f511326363c1080354ebb4b16b13ce89b329de5 untouched; local main untouched. No force push.

## P1 — completion labels and prerequisite ID

| item | file:line | change |
|---|---|---|
| 1 | `lectures/06-vae-diffusion/OUTLINE.md:3` | `**Status: clarity revision in review**` → `**Status: clarity approved at 01c9d47, closeout/integrated d0c4ebc**`; `plan-v1` → `plan-v3`; job ID, `from ce7bf42` and the rest unchanged. |
| 2 | `lectures/OUTLINE.md:16` | `clarity revision in review (job` → `clarity approved at 01c9d47, closeout/integrated d0c4ebc (job`; job ID and earlier-build clause unchanged. |
| 3 | `lectures/05-information-bottleneck/OUTLINE.md:7` | `S07a–S08 pp10–14` → `S07a–S08c pp10–14`. Checked against L06: p10 S07a (div line 232) … p14 S08c (div line 327); p15 S09 unchanged. |

Each replacement was asserted to match exactly once on its line. Root `OUTLINE.md` and `courses/infotheory/OUTLINE.md` not edited.

## Inventory and timing

- 28 main/note pairs; for every pair the ordered main slide IDs equal the ordered note article IDs.
- 964 lecture + 429 problem = 1393 pages.
- Final note elapsed: 90 min on all 14 lectures, 40 min on all 14 problem sessions (1820 authored minutes).
- Stable slide IDs and page map unchanged since the six approvals; no remapping, so no mapping table is reproduced.

## Approval preservation

`git diff --name-only <approved SHA> HEAD -- <folder> ':!<folder>/OUTLINE.md'`: 0 paths for each folder.

| folder | approved SHA | non-OUTLINE diffs |
|---|---|---:|
| 01-entropy-lossless | 1efcff79c60ffd3e040e2fe41976a3599173d83e | 0 |
| 02-mutual-information | b4b4e8052ab8b072ebddc52fd37719d4b005822c | 0 |
| 03-lossy-quantization | c4004fcc1a64b4431434865180e7ea503385d08d | 0 |
| 04-variational-contrastive | fd9475e1d0282b21ce6ec82f4b4180f968cf1fb0 | 0 |
| 05-information-bottleneck | c6cf3854015cc2775f5901d6d759d59ac4cdedfc | 0 |
| 06-vae-diffusion | 01c9d47b18ad13ef28e69ece77069adfabfb4714 | 0 |

Final vs d0c4ebc: only the three P1 outlines plus the records below. `reference/`, `scripts/`, `lectures/backup/`, `courses/infotheory/notes/`, `exam/`, `overleaf/`: identical to both ff38112 and d0c4ebc.

## Checks (at e30bd16)

- `lint-deck.py`: ok on all 56 HTML files.
- Python programs: the folders contain **26** `.py` files, not 24 as plan-v9 counts. All 26 were run in a scratch copy (`git archive` of HEAD: lectures, reference, overleaf) from each folder's root. All exit 0. Afterwards the copy had 0 changed or untracked files, so the generated outputs match the committed ones.
  - Three are figure/SVG generators or helpers, not proof suites: `01/checks/l2-s22-bars.py`, `01/checks/l3-figs.py`, `01/figures/l1-curves.py`.
  - The other 23 are numerical/structural check suites: `l2-check`, `l3-check`, `problems-check`, `l1-check-numbers` and the 19 `check-*.py` in folders 02–06.
  - `check-problems12.py` reads `overleaf/hwexam/midterm25.tex`. Its first run failed only because my scratch copy lacked `overleaf/`; once that was added it passed.
- `outline-lint.py`: 0 stale/missing. 7 warnings, all pre-existing ambiguous-basename warnings: 3 in `courses/infotheory/OUTLINE.md`, 4 in other courses. The six infotheory leaves and the series outline have none.
- Leaf section tables: 131 entries (125 ranges, 6 single lines). Every start is a slide `<div>` line and every range end is the closing `</div>` of the last slide; 0 failures.
- Leaf inline pointers: 261 land on slide boundaries. One is a cross-folder pointer (`06/OUTLINE.md:7` → L12 `:467`), checked by hand as S12b's div line.
- Root pointers: 71 entries to active decks.
  - 63 land on a slide div line or a div-to-closing-div range.
  - The 8 others, all unchanged since d0c4ebc and outside plan-v9 P1:
    - Root lines 54–55 (5 entries): the known first-folder pointers to the `<h2>`/section-num line one below the slide div. Plan-v9 says no cleanup.
    - Root line 75 `:486-611`, `:871-1148` and line 77 `:999-1127`: ranges whose end is the opening div of the last slide (S19, S40a, S26), not its closing `</div>`. Start and end name the intended slides. This is the same convention as at d0c4ebc and nothing was changed. Flagged only so the owner can decide whether a later pass should normalise them.
- Relative links: 327 `href`/`src` in the 56 active HTML files, 0 missing targets.
- No new render. Teaching files are byte-identical to the approved SHAs, so the child visual, print and narrow-note results carry over. No claim of a new 1393-page read.

## P2 — C28 cleanup of the five remaining refs

All five tips were rechecked before acting: local tips as expected, remote child tip as expected, all ancestors of d0c4ebc. Each worktree had `git status --porcelain --ignored` = 0 lines.

**Bundle** (outside the repo): `/workspace/extra/slides-wt/cleanup2/infotheory-w13-w14-active5-2026-12-23.bundle`, 229,468,127 bytes, SHA256 `7dfe162ea27907873e72c4b88315161effbe8edb3499355d5f85861078686c01`.
- `git bundle verify` passes.
- Heads:
  - d0c4ebc22d986a986174805816bc42820b4f72cd `2026-12-23-infotheory-w13-w14-clarity`
  - 25f42a7266200836a8e855bd1d54a909b22fe5be `c13-p1`
  - dae5d5a2bf154310eea935b60ebef593c533fe13 `c13-p2`
  - 1813e81f3b338edc7e1456a3eb7014bd13cab671 `c13-p3`
  - 0e15f22238a4c92a544f8ffa2c8c8f287b5b1df3 `c13-p4`
- Earlier bundle `cleanup/infotheory-refactor-completed-2026-12-23.bundle` retained unchanged. SHA256 rechecked: `8807208f8a0621f19f0e8958a3aa859c474ff58fc4ab432d3883587d203a717b`.

**Worktrees:** `git worktree remove` without `--force` removed `slides-wt/c13`, `c13-p1`, `c13-p2`, `c13-p3`, `c13-p4`. `itfinal` (parent) and all unrelated worktrees were kept. Untracked scratch (`slides-wt/c13-scratch`) lies outside the repo and was kept. `git worktree prune --dry-run` reports nothing.

**Refs:**
- Remote child deleted with a lease on the expected tip d0c4ebc (no plain force).
- Local refs deleted with compare-and-delete (`git update-ref -d <ref> <expected tip>`), all 5 succeeded.
- Stale `refs/remotes/origin/2026-12-23-infotheory-w13-w14-clarity` removed by fetch --prune.
- A before/after ref diff shows exactly these 6 refs removed and nothing else.

**Final state:**
- The 41 local / 11 remote refs from plan-v8 are still absent, rechecked against the v8 target list.
- Cumulative: 46 local scoped refs and 12 remote topic refs removed; none retained.
- Remote heads: the parent and `main` only.
- No tracked file changed by cleanup; parent and main not moved.
- The bundle and worktree facts above are from my container. The owner cannot see that mount.

## Coverage C01–C28

- **C01–C15:** preserved by byte identity to the six approved trees (course scope, proofs, historical problems, backup, arithmetic/LLM compression, quantization/TurboQuant, 20-minute diffusion).
- **C16–C21:** six folders, 90/40 targets verified; completion labels now final (P1).
- **C22–C23:** no actual limit event; pointers sent for e30bd16 and this report.
- **C24–C26:** six approved clarity results byte-identical.
- **C27:** this report goes to review-r2.
- **C28:** P2 complete as above. PR86 metadata is slides-review's.

## Deviations, plan issues, unsourced facts

- Deviation: 26 Python programs instead of the 24 the plan counts; all were run.
- No plan issue. No teaching edit. No unsourced fact introduced.
- Observation only: the 8 root-pointer entries above, unchanged and outside P1.
