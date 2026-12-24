# work-r3 — 2026-12-24-privacy-w09-w11 (folder 4, W9–W11)

**Branch** `2026-12-24-privacy-w09-w11`. Reviewed SHA: `20290e2`. **Report head** is the commit that adds this file; the pointer message gives its SHA. No PR has been opened, nothing has been merged and nothing was force-pushed. Parent integration, folders 5–6 and folder-1 F09 remain held. `work-r1.md` and `work-r2.md` are frozen and unchanged.

## Commits since `20290e2`

| SHA | Purpose |
|---|---|
| `97d69c5` | Content: F15 (W9 S48 table header row removed), F16.1 (W9 note S15), F16.2 (W11 S44 and its note). Also the one leaf pointer shifted by the removed line (W9 Synthesis `:1114-1205` → `:1114-1204`). |
| (report head) | This file. `review-r2.md` is copied unchanged, and the child's `job.md` and `evidence.md` are refreshed. `requests.md` is unchanged. No parent record was copied. |

All six copied files (`job.md`, `requests.md`, `evidence.md`, `plan-v2.md`, `review-r1.md`, `review-r2.md`) are byte-identical to `log/jobs/2026-12-24-privacy-w09-w11/` at this push.

## Dispositions

| ID | Status | Change |
|---|---|---|
| F15 | fixed | W9 S48 (p51): the redundant "Field \| Fixed before scoring" header row is removed. The slide now has four data rows (setup, scored record, candidate convention, sampling budget) and the highlight, which is 5 body elements. Field content, takeaway, cite, ID and the 3-minute budget are unchanged, and type and spacing are unchanged. The note still accurately describes "a four-row audit table", so it is unchanged. |
| F16.1 | taken | W9 note S15: "An output that repeats context is therefore no evidence either way" → "Repetition of supplied context alone does not establish training membership or nonmembership." |
| F16.2 | taken | W11 S44 (p44) DP card: "For each fixed neighbouring dataset pair, every test of its releases obeys" / "$y\le e^\varepsilon x+\delta$, with $(x,y)$ its rates on that pair". The review's wording first rendered with the inequality broken across two lines, so the card's two paragraphs are rebalanced to keep the inequality whole on one line. The card still has two paragraphs and the same element count. W11 note S44: "for the two distributions of released models induced by that pair". |

## IDs, pages, counts, time

No slide was added, removed, split or reordered, and no title changed. Counts are 54/29/54/27/50/34 = 248 main pages and 248 note articles, with 540 minutes.

## Checks (at `97d69c5`)

- `check-w09-llm-memorization.py` and `check-w11-llm-membership.py` (the two changed pairs), run with `python3 -I`: ALL PASS. The other four pairs are untouched since `20290e2`.
- `scripts/lint-deck.py`: `ok` on the four changed HTML files.
- `scripts/outline-lint.py` reports 0 stale or missing pointers (7 pre-existing ambiguous-basename warnings). Only the W9 deck lost a line, after line 1160. The only pointer past that line, the W9 Synthesis range end, now lands on S51's `<div>` at `:1204`. Root rows for W9 point before line 1160. W11 line counts are unchanged.
- `bottom.sh`: 0 SCROLL in both changed decks. Slack: W9 S47 184, S48 149, S49 149; W11 S44 143.
- `note-narrow.sh` at 415 px: 0 unclipped overflows in both changed notes.

## Render coverage (`-r 60`, changed pages and neighbours, each read)

- **W9 lecture:** p50 (S47), p51 (S48, F15) and p52 (S49).
- **W11 lecture:** p43 (S42 neighbour), p44 (S44, F16.2; rendered again after the line rebalance) and p45 (S45 neighbour).

None shows overflow, overlap, clipping or a KaTeX error.

## Plan issues

None. plan-v2 controls.

## Unverified facts

None. F16 is a wording-precision change and adds no new claim.

## Not touched

All other folder-4 files, folders 1–3 (including folder-1 F09), folders 5–6, parent logs, `reference/`, `scripts/`, check scripts, root `OUTLINE.md`, the archive, exams and `main`. No PR.
