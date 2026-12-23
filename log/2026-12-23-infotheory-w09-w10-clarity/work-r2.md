# work-r2 — 2026-12-23-infotheory-w09-w10-clarity (review-r1 F01–F07, plan-v2)

This round continues on branch `2026-12-23-infotheory-w09-w10-clarity` from the reviewed head `437d9b8`. The baseline is still `15358ea`. There is no PR and no merge; the parent branch and PR 86 stay at `15358ea`.

## Commits (after `437d9b8`)

| Step | Commit | State |
|---|---|---|
| Content: F01–F07 | `a970eba` | pushed with this report |
| Record: this report; frozen review-r1 and plan-v2; refreshed child job/requests/evidence and parent job/evidence | the commit in the pointer | pushed, in review |

Content diff: `git diff 437d9b8 a970eba`. It touches 6 files: the L09, L10 and P09 deck/note pairs, 16 lines changed in all. The P10 pair, check scripts, figures, outlines, `reference/`, `scripts/` and all other decks are unchanged. review-r1, plan-v2 and the living files are byte-identical to slides-review's copies. Parent `requests.md` was already identical; parent `job.md` and `evidence.md` are refreshed. The W5–W8 `job.md` is unchanged.

## Finding dispositions

All blocking findings are done as specified. I took both optional findings, F05 and F07.

- **F01 (L09 note S06b, S13c):** `$i⏎e j$` → `$i\ne j$` and `$3⇥imes4$` → `$3\times4$`. In the rendered DOM, S06b now shows KaTeX's not-equal (slash over "=") and S13c shows "×". I scanned all 8 W9–W10 files for the same damage: no tab, CR or other control character remains, and no math span contains a newline followed by the tail of a TeX command. The main slides are unchanged.
- **F02 (L09 S25c, p46):** "Write J(T) = …" stays as its own line. A new line "**Normalize:** G_T = Qe^T/Z_T is a pmf. Then:" comes before the chain. The aligned block now has three labelled rows: expand, rearrange (Gibbs), attain. The shift/rescale line is unchanged. Body: 2 lines + 3-row block + muted line = 4 elements. The note message now says "normalize first, then one three-row chain that expands, rearranges and attains"; its explanation already lists the four moves in that order. Still 1 min; the title is unchanged.
- **F03 (L10 S27b p50, S29b2 p56):**
  - Main S27b: "Rows share the $N$ text candidates; their losses need not be independent". The "Averaging is just a sum" line is unchanged.
  - Note S27b, message and explanation: "…so their losses need not be independent…" and "…need not be independent random variables".
  - Note S29b2: "Rows share candidates, so their losses need not be independent, but linearity…".
  - No "are dependent" claim remains in L10 or its note; the assumptions and corollary are unchanged. Main S29b2 already said "independence is not needed" and is unchanged.
- **F04 (L10 note S11a):** "even though" → "even when". The main slide and the explanation are unchanged.
- **F05 (P09 S19b, p30), optional, taken:** the aligned block now has three rows:
  1. "Interior: 0<δ<σ² ⇔ 3<D<3+5σ²"
  2. the two equivalent rate expressions
  3. "Zero rate: δ≥σ² ⇔ D≥3+5σ²: R(D)=0"

  The constant-reproduction and threshold lines are unchanged. Still 0.75 min, same type size. The longest row is now the rate row, shorter than the old combined row; the render shows the block well inside its panel.
- **F06 (P09 note S03b):** the display now holds only the RD infimum with its channel constraint. It is followed by "with the convention $\inf\emptyset=+\infty$ for an empty feasible set." The three spoken remarks are unchanged.
- **F07 (L10 S30b, p58), optional, taken:**
  - Main: "Every row and column: positive logit 2, alternative logits 1 and 0".
  - Note message: says the same.
  - Note explanation: "Rows cycle (2,1,0) and columns cycle (2,0,1); either way each row and column holds the positive logit 2 and the alternatives 1 and 0". I checked this against the S30a matrix.
  - Probabilities and losses are unchanged.

**Correction to work-r1:** work-r1 says the scroll probe found no scrolling element in any of the 4 notes. That probe fixed `html` at 430 px, which leaves the article 382 px wide, and missed F06. At the reviewer's actual width (root 415 px, article 367 px), I reproduce F06 at `437d9b8`: `katex-display` S03b, scrollWidth 372 > clientWidth 367, overflow-x auto. work-r1 is frozen and unchanged.

## Mapping, counts and times

There are no changes: L09/L10/P09/P10 stay at 65/74/34/32 pages (205), with the same IDs, order and titles. No pace line changed, so all group sums, section totals, 90/90/40/40 min and the P09 4+4+5 and P10 5+5 work pauses are unchanged. The inventory stays at 1234.

## Outlines

No deck changed its line count (L09 and L10: 2 lines replaced each, P09: 1). The notes changed line counts, but no outline points into them. No pointer moved. `outline-lint.py`: 0 stale or missing pointers.

## Checks (at `a970eba`)

- **Check suites:** check-bounds, check-infonce-clip, check-problems09 and check-problems10 all print ALL CHECKS PASSED.
- **`lint-deck.py`:** ok on all 8 files.
- **`outline-lint.py`:** 0 stale or missing pointers. The 7 warnings are pre-existing and in other folders.
- **KaTeX errors in the rendered DOM:** 0 in the L09, L10 and P09 notes.
- **Narrow notes:** I used `html` 415 px (article 367 px) and counted only visible scrollers, that is, elements with overflow-x auto/scroll and scrollWidth > clientWidth, excluding hidden MathML. Result: 0 on all 4 notes; it was 1 (F06) at `437d9b8`. `note-narrow.sh` at 415 px reports 0 unclipped overflows on the L09 and P09 notes.
- **Live probe (1280×720):** no cite/counter overlap on L09, L10 and P09 (65/74/34 slides).
- **Print render at `-r 60`:** I read every changed main page and its neighbours: L09 p45–47, L10 p49–51 and p57–59, P09 p29–31. I found no overflow, overlap, footer collision, raw LaTeX or plain-prose wall. P46 shows the normalize line above a three-row block. P30 shows the three-row regime block with its two check lines below.

## Plan issues

None. Every wording change comes from review-r1 or plan-v2. No argument, scope, source, number or time changed, and no unsourced fact was added.
