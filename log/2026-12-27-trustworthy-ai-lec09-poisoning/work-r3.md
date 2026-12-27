# work-r3 — 2026-12-27-trustworthy-ai-lec09-poisoning

## Commits

- Record copy `1d2bb0d`: review-r2.md and plan-v3.md added unchanged; job.md, requests.md and evidence.md refreshed.
- Content `4352fd9`: review-r2 F20 only, a one-line change in `courses/trustworthy-ai/lec09tech.html`.
- This report is the head named in the pointer. No other file changed since the reviewed head `de315d6` (`git diff de315d6 <head> --stat` shows only lec09tech.html and this job's log).

## F20 disposition

- **Fixed.** Tech S102 p5, line 326: the `features R(x)` overlay span now also carries the existing scoped class `l09r2-b` (`.l09r2-m.l09r2-b { font-weight: 700; }`, line 31). The prose "features" renders bold at its existing body size. KaTeX `R(x)` keeps its own normal weight, because `.katex` sets its own font. Position, geometry, text and all other spans are unchanged.
- I first tried a plain `<b>` around "features" and dropped it: from the 300 body weight, `bolder` resolves to 400, which is not the bold treatment.

## Anchors and counts

Unchanged: 52 main / 52 notes / 14 tech, 80.0 minutes. The edit changes no line count (lec09tech.html still has 551 lines), so every work-r2 map, section start and Appendix A substitution stands as written. The handoff wording for F09 follows review-r2 adjudication 1: filename links plus visible ID/page/title/topic locators, not direct frame jumps.

## Checks

- `lint-deck.py`: ok for main, note and tech.
- `check-lec09-refresh.py`: PASS for fixtures, lockstep, svg, assets, deck and allowlist.
- Renders at -r 60 of tech p4, p5 and p6, plus p5 at -r 150 cropped to the box: "features" is bold, `R(x)` renders natively, and there is no overlap or clipping. p4 and p6 are unchanged.
