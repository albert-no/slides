# W13–W14 clarity — work r3

## Commits

- 721bc61 — r3 content (review-r2 F04, F05), on work-r2 f2ec56f.
- This report and the copied job files: the head commit named in the pointer.

## Findings

| finding | disposition | change |
|---|---|---|
| F04 | fixed | L14 S08c p14: lead-in now "Coordinate laws: encoder $q_j = \mathcal N(\mu_j, \sigma_j^2)$ and prior $p_j = \mathcal N(0,1)$". Chain set as a three-column array (left side, relation, right side); each reason stacked above its relation: (split) over the first =, (densities + moments) over the second =, (ln u ≤ u − 1) over ≥. Separate reason column removed. Same three lines, equality highlight and title; native type. An `aligned` version with stacked labels was tried and rejected: unequal label widths misaligned the relations; centred relation column keeps them aligned. |
| F05 | fixed | L13 note S06b p9, read back from the saved file: "Message. A nonlinear decoder generally makes the marginal likelihood and posterior intractable; this motivates a tractable lower bound." Old prefix deleted; Scope, Sources, caveat and L14 locator unchanged. |

L14 note S08c not changed: its Line 1–3 walk-through already matches the labels.

## Shape

- No splits or moves; pages 63 / 77 / 38 / 37 (215), minutes 90 / 90 / 40 / 40, pauses unchanged.
- Line counts of both edited files unchanged, so no outline pointer moved; leaf/root OUTLINE untouched.

## Checks

- `lint-deck.py` ok on all 8 HTML files; 4 numerical suites pass.
- `outline-lint.py` 0 stale (7 pre-existing warnings); semantic pointers 66 ok (the one flag is the hand-verified cross-folder L12 `:467`).
- L14 print 960×540, p1_yMax 439.69, median_minX 43.44 (baseline); L14 deck-width overflow 0; live footer overlaps 0.
- L13 note at 415 px: overflow 0, internal scroll 0.
- Visual: L14 pp13–15 rendered at r60, p14 also at r150; labels legible, relations aligned, no overlap, no footer collision.

## Plan issues

None.
