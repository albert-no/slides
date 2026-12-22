# work-r2 — 2026-12-22-krafton270108-visual-simplification

## Branch and commits

- Branch `2026-12-16-krafton270108-alignment` (PR85), on top of the reviewed head `5c15086`.
- `b497167` — F01–F03 repairs (deck and note only).
- The head commit adds this file, a copy of `review-r1.md`, and refreshed `job.md`, `evidence.md` and `requests.md`.
- Line counts are unchanged in both files, so the OUTLINE line references still hold (`outline-lint` OK for the leaf).

## Findings

| ID | Disposition | Change |
|---|---|---|
| F01 | fixed | Note `:27`: the Structure paragraph's tail was replaced with one closed sentence: "…live in the articles below under “Detail: … (formerly slide N)” headings, where N is the page in the earlier 59-slide version (commit 1df2cd9).</p>". The duplicated "under under" and the three stray `ldquo;` / `hellip;` / `rdquo;` fragments are gone. Note `:453` (S13 Script): the opening `<p>` is restored; the text is unchanged. |
| F02 | fixed | S13 cite is now on two lines: `Rafailov et al., NeurIPS 2023 (DPO).` / `Yoon et al., NeurIPS 2026 — §6.1. Schematic, not data.` No change to type size, counter or reference/. |
| F03 | adopted | S21b1 key: `Harmful prompts: primer-only loss · schematic, not data`. The S21b1 note "Reading the slide" matches it and adds that R-8B's benign Reasoning Retain traces are fully supervised (S21b2). The figure, S21b2 and the S21a collator caveat are unchanged. |

## Why r1 missed F02

My r1 live probe measured the S13 cite at right edge x 1133. The review environment measured 1200.7: the same text renders about 14 % wider there, probably a font-resolution difference between our Chromium setups. I could not reproduce the review geometry.

The r2 probe therefore checks clearance with that margin in mind:
- It measures text lines, using Range client rects for each line within ±4 px of the counter's vertical span, not the enclosing box.
- Results for all 48 slides with animations on and a 3 s settle: S13's lines no longer come near the counter (gap ≥ 147 px).
- The tightest line is S28's first line (gap 44 px). It sits above the counter, which matches the review's accepted false positive.
- Next tightest: S25b (83 px), S36 (88), S21a (89). Scaled by 1.14, these still clear the counter (by about 12–25 px). Not changed.

## Checks

- **Lint**: `lint-deck.py` OK on the deck and the note.
- **Outline lint (this environment)**: 0 stale or missing pointers, 7 pre-existing warnings in other folders. The review environment reports an extra missing absolute `/workspace/agent/lec09/r4/build_deck.py` pointer. That path exists here, so it is an environment difference. It is unrelated and was not touched.
- **Notes, DOM**: at a real 430 px window (Chromium clamps it to 500), there are no non-empty direct text nodes under `body`, any `article` or any `.detail`. 48 articles; docW 485 < vw 500, no horizontal overflow.
- **Live view**: the text-level counter probe above covers all 48 slides, including p15 (S45, still clear) and p27–29.
- **Print**: 48-page PDF. Pages 16–29 rendered at r60. p17, p27, p28 and p29 were viewed: S13's two-line cite sits centred above the footer, and the S21b1 key fits on one line. No overflow.
- No PDF sent, nothing merged, no force push.
