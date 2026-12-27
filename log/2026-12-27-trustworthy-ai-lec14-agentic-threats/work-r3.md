# work-r3 — 2026-12-27-trustworthy-ai-lec14-agentic-threats

## Branch and commits

Branch `2026-12-27-trustworthy-ai-lec14-agentic-threats`, continuing from reviewed work-r2 head `f68b184` (no reset). Controlling files: `plan-v3.md` and `review-r2.md`. Baseline `f781750` unchanged. No ID-only commit.

- `c9929ec`: records. `review-r2.md` and `plan-v3.md` copied unchanged; living files refreshed.
- `24a515b`: content. F12–F14 and optional F15.
- The commit adding this report also refreshes the living records. `job.md`, `requests.md`, `evidence.md`, plan-v1 to v3 and review-r1/r2 are byte-identical to slides-review's working folder at push time.

Changed paths since `f68b184`: the five authorized HTML files (`lec14-agentic-threats.html`, `lec14tech.html`, `lec14-agentic-threats-note.html`, `lec14-agentic-threats-note-ko.html`, `lec14-agentic-threats-guide-ko.html`) and this record folder. Figures, generators, source data, the checker, archive, backup, OUTLINE, `reference/` and siblings are untouched.

## Per-finding disposition

| ID | Disposition |
|---|---|
| F12 | **Fixed.** Removed the scoped `.l14r2-lab .katex { font-size:1em; }` rule from the main deck (old line 168) and from tech (old line 46). The overlay container (1.55rem, weight 700) and the HTML/KaTeX conversion are unchanged, so bundled KaTeX applies its native 1.21em, which is 30.008px in that container. All ten calculations render at native size: main S58b/p12 (3), tech S15/p6 (6) and tech S17/p10 (1). No repositioning was needed. On the renders each expression sits inside its card or cell, clear of the row labels, rules and neighbouring expressions. Expressions, fixture quantities and source figures are unchanged. |
| F13 | **Fixed, scoped to S16c.** In tech S16c/p8, `font-weight="700"` is added to four text lines: the "Fine-tuned bar:" line (explanation included), the seeds definition, the "Black bar:" line, and the warning-box sentence "the range of individual runs, or a per-answer chance". Size (25 in the viewBox, body scale), semantic colours (blue keys, gray seeds line, amber box), the six reading lines and the separate before-fine-tuning reference sentence are unchanged. No other diagram was restyled. The bold text fits: the longest line ends well inside the 1080 viewBox, and the warning sentence stays inside its box. |
| F14 | **Fixed with the review's wording.** S71/p25: the run-time heading is now "RUN TIME IN THIS EXAMPLE" and the endpoint reads "Action now / no weight update". The "in this example" line is removed, and the two remaining lines are re-centred in the box (y 277/313, the same offsets as "Changed model / persists"). The count is training heading 1 + upper row 2 + runtime heading 1 + lower row 2 + bottom qualifier 1 = 7. The aria label keeps "no weight update in this example", so its meaning is unchanged. The parameter-update distinction, the screening qualifier and the notes' lasting-effects explanation are unchanged. No universal runtime claim is made. |
| F15.1 | **Taken.** S66a/p20 title is now "Keep Number-Only Completions" in main (h2 and source comment), EN heading (EN:224), KO English subtitle (K:456) and guide map row (G:499). For Korean title consistency, the KO title in K:456, the K:101 contents entry and G:499 now reads "숫자만 있는 이어 쓰기만 남긴다". It uses the note's existing term 이어 쓰기 for completions (e.g. K:458, K:1854) instead of 예시 (examples). |
| F15.2 | **Taken.** EN:254 now reads "three random seeds per fine-tuned condition"; K:497 now reads "미세조정한 조건마다 무작위 시드(seed) 3개", as suggested. |

## Counts, IDs and maps

Counts are unchanged: 48 main / 48 EN / 48 current KO (+52 historical, byte-identical) / 11 tech; 80.0 core minutes; blocks 8/17/17/20/18. No split, retirement, ID or minute change.

**Main.** 1389→1387 lines (F12 CSS line and F14 SVG line removed). Deterministic shift from work-r2's 48-row table: p1–p25 main line −1; p26–p48 main line −2. Actual openings at `24a515b`:

188 · 198 · 234 · 261 · 288 · 323 · 353 · 377 · 393 · 418 · 445 · 474 · 504 · 538 · 554 · 585 · 612 · 638 · 663 · 691 · 707 · 723 · 763 · 790 · 807 (p1–p25) · 839 · 869 · 896 · 910 · 924 · 949 · 972 · 989 · 1017 · 1048 · 1055 · 1089 · 1115 · 1142 · 1169 · 1180 · 1191 · 1221 · 1256 · 1279 · 1311 · 1337 · 1375 (p26–p48).

Title change in the array: p20 S66a "Keep Number-Only Completions".

**EN, KO and guide.** Line counts unchanged (476 / 1893 / 600) and every edit is a 1:1 line replacement, so the EN and KO article lines in work-r2's table stand, as does the guide array at G 480–527. The guide array changes only the p20 title cell (G:499, as F15.1).

**Tech.** 289→288 lines (F12 CSS line). Every tech line in work-r2's 11-row table −1: S01 58 · S07 68 · S08 93 · S11 121 · S11b 130 · S15 144 · S16a 176 · S16c 202 · S16b 226 · S17 252 · S18 278. Pages, IDs, titles, counter `1 / 11` and all note/guide tech destinations are unchanged.

## Handoff (Appendix A incorporation)

work-r2's incorporation of all review-r1 Appendix A stands, with these deterministic substitutions:

1. In item 4 (full leaf replacement 700–765) and item 5 (arrays), use the main and tech lines above, plus the p20 title "Keep Number-Only Completions" (KO "숫자만 있는 이어 쓰기만 남긴다").
2. Items 2 and 6: K, EN and G line counts are unchanged, so all historical locators and semantic destinations (EN:78 / K:267 / G:143, EN:273 / K:520 / G:236, K:428 / G:202) stand.
3. The historical talk pin `467cf0630d25ec9929c9e1e87cea901224637487`, preservation of the 23 retired originals in the additive archive, L05 target S14c p7 `lec05-unlearning.html:206` at `079fee75b57c3e41a2a4fed5d9918caa19cf2e90`, L02 target S61b p55 `lec02-privacy-dp.html:1835` at baseline, the parent-owned leaf items (:33, :53, :57–61, :88, :103/769–774, :181, L13 :641) and the EN-counterpart vs KO-only privacy-link choice all remain as in work-r2 and review-r2. L13 remains escalated and deferred.

## Checks (run at `24a515b`)

- `lint-deck.py`: ok for all five HTML files.
- `checks/check-lec14-agentic-threats.py`: all 11 groups OK, run inside the git worktree, so the scope group executed. Groups: IDs, titles, duplicate IDs, minutes 80.0, tech order and counters, asset resolution, allowlist, p4/p5 generators byte-identical, fixture arithmetic, glyphs, and scope (paths changed since `f781750` allowlisted).
- Main/EN pairing: 48 = 48 IDs and titles in order; 80.0; no duplicate IDs. The 47 KO English subtitles for p2–p48 equal the main h2 titles in order.
- Narrow 430 px: EN, KO and guide each have 0 unclipped overflows.
- Renders (Chrome → pdftoppm -r 60, full main and tech decks): main p12, p20 and p25; tech p6, p8 and p10. Native math, bold S16c explanations and the seven-line S71 are all readable, with no collision against boxes, rules, cite or footer. The neighbours are not touched by any edit (every change is inside those frames; the only cross-frame effect is the line shifts above).

## Plan issues

None.
