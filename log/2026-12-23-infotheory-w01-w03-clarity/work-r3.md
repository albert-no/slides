# work-r3 — 2026-12-23-infotheory-w01-w03-clarity (review-r2 F02/F05/F08, plan-v3)

This report covers the plan-v3 completion pass on branch `2026-12-23-infotheory-w01-w03-clarity`, continued from `4084fab` under Albert's C27. No PR, no merge. The parent branch is untouched (PR #86 head `ff38112`).

## Commits (after `4084fab`)

| Step | Commit | State |
|---|---|---|
| Revision: F02, F05, F08 and the outline pointers | `275780f` | local; pushed with this report |
| Record: this report, frozen child plan-v3 and parent plan-v7, refreshed child and parent job/requests/evidence | the commit in the pointer | pushed, in review |

Content diff: `git diff 4084fab 275780f`. It touches four files: the L01 main deck, the L01 note, the leaf `OUTLINE.md` and the root `OUTLINE.md`. No check script, asset, other deck or shared file changed. review-r2 and the earlier frozen files are byte-identical to slides-review's copies.

## Finding dispositions

- **F02 (L01 S13b1, p19):** done. I removed the two lines under the table ("Weight…", "Price…"), old L596–597. The slide now has the title, the four-row table (header, source p, model q, price −log q) with all values, and the synthetic-example cite. The frequency-versus-price explanation is still in note S13b1: the message line and the paragraph "Frequency answers 'how often…'; price answers 'how much does the model pay…'". ID, page and 0.75 min are unchanged. S13b2 is unchanged.
- **F05 (L01 S40a, p41):** done. I removed the two lines under the table ("Every prefix…", "Score is small…"), old L1048–1049. The slide now has the title, the five-row table (header plus t = 1, 2, 3, ⋯6) with symbolic scores, and the Delétang et al. cite. Note S40a keeps both points: "small when the model gave the observed token high probability" and "Every prefix and every target are read off the text; no continuation is sampled here." ID, page and 1 min are unchanged. S40b is unchanged.
- **F08 (L01 note):** done, all numbers as listed in plan-v3.
  - S02 L62: Mismatch 16–37, Prediction Metrics 38–65. Uncertainty 5–15 is unchanged.
  - S36 L883: CE = H + D 23–25, Gibbs with equality 30–35, H ≤ log m 36–37, E[ĥ] = CE 44. The H ≥ 0 (11–12) and additivity (13–15) pointers are unchanged.
  - S37 L894: Slides 23–25 and Slides 51–52.
  - **Completeness sweep:** I checked every other numeric slide reference in the note (about 45, at L40–L42, L88–L90, L103, L155, L166–L181, L246–L298, L387, L426, L480, L517, L532–L623, L701–L857, L881) against the current page map. Each one lands on its intended page, so nothing else needed to change.

The closed findings F01, F03, F04, F06 and F07 are untouched: none of their slides or note articles is in the diff.

## Body count on the repaired pages (independent of geometry)

| Page | Direct body elements after the divider | Table rows |
|---|---|---|
| p19 S13b1 | table, `.cite` | 4 (header + 3) |
| p41 S40a | table, `.cite` | 5 (header + 4) |

There is no wrapper, type change or spacing change. Both pages have free space below the table, which is acceptable under DESIGN_SYSTEM §1 Priority 3, because the table is now the slide's only reading task.

## Outlines

The main deck lost 2 lines after old L596 and 4 lines after old L1048. The note's line count did not change.

- **Leaf:** Mismatch `:525-969`; Prediction metrics `:972-1504`; Closing `:1507`; CE = H + D `:679-707`; Gibbs `:831-925`; H ≤ log m `:928-969`; E[ĥ] = CE `:1080`; LLM bridge `:980-1063`; OpenAI figure `:1302-1332`. The Contents, Uncertainty, H ≥ 0 and additivity ranges are unchanged.
- **Root:** `:269, :679, :831` (still S06a, S16a and S20).
- **Series** (`courses/infotheory/OUTLINE.md`): it has no L01 line pointers, so it did not change.
- Counts are unchanged: 66/60/61 lecture pages and 20/24/23 problem pages, 254 in total; the course total is 943.

## Checks (at `275780f`)

- `figures/l1-check-numbers.py`: ALL OK.
- `checks/l2-check.py`: exit 0. `checks/l2-s22-bars.py`: exit 0.
- `checks/l3-check.py`: "61 slides".
- `checks/problems-check.py`: ALL CHECKS PASSED.
- `lint-deck.py`: ok on all 12 files.
- L01 deck IDs equal note IDs, in order (66). The per-slide times sum to 90 min. Times for the other decks are untouched (90/90/40/40/40), and the 5 min S38–S40b bridge after S24 is unchanged.
- Live probe (1280×720, animations on): 66 slides checked, no cite/counter overlap. The `1 / N` counter stays below the cite on p18–20 and p40–42.
- L01 note at 415 px: 0 unclipped overflows.
- `outline-lint.py`: 0 stale/missing pointers. The 7 warnings are pre-existing and in other folders.
- Print PDF: 66 pages. I rendered p18–20 and p40–42 at `-r 60` and read them myself: no overflow, overlap, footer collision or raw LaTeX.

## Plan issues

None. No facts, sources, IDs, times or learning objectives changed, and no unsourced facts were added. The deferred cross-folder references are unchanged: lecture04 note "lecture01 S16" and problems10 note "Lecture 2 S24", plus the parent E45 locators.
