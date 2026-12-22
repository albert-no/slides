# work-r3 — 2026-12-22-infotheory-w13-w14 (folder 6: 06-vae-diffusion)

This report answers `review-r2.md` (verdict revise, round 2 of 3) under `plan-v2.md`. Branch `2026-12-22-infotheory-w13-w14`, on top of work-r2 `f66e3ab`. No PR and no merge.

## Commits (after `f66e3ab`)

| Step | Commit | State |
|---|---|---|
| Record: review-r2 copied unchanged; child `job.md` and parent `log/2026-12-22-infotheory-14week-refactor/job.md` refreshed | `8d73797` | pushed with this report |
| Revision F10, F12 (L14 main and note, leaf OUTLINE) | `fb44761` | pushed with this report |
| This report; living job files refreshed | the commit in the pointer | pushed, in review |

Content diff: `git diff f66e3ab fb44761 -- courses OUTLINE.md` (3 files, +6 / −6).

## Per-finding disposition

| ID | Taken | Change |
|---|---|---|
| F10 | yes | Leaf `OUTLINE.md` final-section ranges now end at the closing `</div>` of each deck's last slide: L13 `:536-729`, L14 `:700-779`, P13 `:314-399`, P14 `:291-363`. Each end line was checked as the closing `</div>` just before the deck wrapper. All 19 section ranges were then compared with a fresh extraction. The only differences were these four endpoints, which the extraction tool also reports at the wrapper. The cause in round 2 was that my extraction tool ends the last section at the wrapper. work-r2 reported the correct values, but the committed outline kept the wrapper values. That was my error. F12 changes no line count, so no other pointer moves; leaf and root pointers are unchanged. |
| F12 | yes | (1) L14 S04a line 131: "ELBO identity for fixed $x$, $0<p_\theta(x)<\infty$, common positive support, finite log expectations:". The hypothesis is restored in full. The bold label "Recall (ELBO identity)." became plain "ELBO identity", because the slide title already says "Recall". With the label, the line wrapped and pushed the point into the footer; normal type and padding are kept. (2) L14 note S04a: "the scalar VAE of slide 24" → "the scalar VAE of slide 25". The note's "slide N" convention means page number (e.g. "slide 20" for S19), and page 25 is S24 "A Scalar VAE Checks the Whole Loss". |

## Page map and plan issues

Unchanged: 132 pages (38 / 43 / 26 / 25), IDs, splits, minutes 90 / 90 / 40 / 40. No plan issues. No unsourced facts.

## Checks (at `fb44761`)

- `check-gaussian-diffusion.py`: 25 checks, ALL CHECKS PASSED. The other three decks are untouched.
- `lint-deck.py`: ok on the L14 deck and note. `outline-lint.py`: 0 stale/missing pointers, 7 pre-existing warnings in other folders.
- L14 live footers: 43 checked, all ok. L14 note at 415 px: 0 overflows.
- Render `-r 60`, L14 p3–5: S04a's condition line fits on one line, and the point clears the card and the footer.
