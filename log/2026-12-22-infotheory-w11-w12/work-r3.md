# work-r3 — 2026-12-22-infotheory-w11-w12 (folder 5: 05-information-bottleneck)

This report answers `review-r2.md` (verdict revise, round 2 of 3; F01–F08 closed, F09 the sole blocker) under `plan-v2.md`. Branch `2026-12-22-infotheory-w11-w12`, on top of work-r2 `107b311`. No PR and no merge. W13–W14 are still held.

## Commits (after `107b311`)

| Step | Commit | State |
|---|---|---|
| Record: review-r2 copied unchanged; child `job.md`, `evidence.md` refreshed; parent `log/2026-12-22-infotheory-14week-refactor/job.md` refreshed | `72003e3` | pushed with this report |
| F09 (L12 note only) | `b922de3` | pushed with this report |
| This report | the commit in the pointer | pushed, in review |

Content diff: `git diff 107b311 b922de3 -- courses` (1 file, +2 / −2).

## F09 — taken as written

Verified first against the source: `courses/infotheory/lectures/backup/08-ib/ib2-deep-learning.html` p22, L300–302 derives `E KL = I(X;T) + KL(p(t)||r(t)) ≥ I(X;T)`.

- `lecture12-supervised-vib-note.html` S12, L158: "The archive proved the inequality only; the exact gap is what makes the later two-gap identity possible." → "The archived proof already exposes the exact gap; we carry it forward into the two-gap identity."
- S12 Sources, L159: the archive citation keeps "p21 lines 286–295 (rate lemma)" and adds "and p22 lines 297–303 (proof with the exact gap)".
- No other file states the old claim (grep over the folder's HTML and leaf OUTLINE). No outline change: no line moved.

No main-slide, ID, timing, numerical-check or outline changes. No plan issues. No unsourced facts.

## Checks (at `b922de3`)

- `lint-deck.py` on the L12 note: ok. `check-vib.py`: ALL CHECKS PASSED.
- Structure (L12): 38 slides / 38 articles, counter 38, ID sequences equal, 0 duplicates, sum 90 min, no elapsed mismatches.
- L12 note at 415 px (all articles, including S11–S13): `note-narrow.sh` 0 unclipped overflows; `display-width.sh` too wide = 0.
- Main decks unchanged, so no page re-render.
