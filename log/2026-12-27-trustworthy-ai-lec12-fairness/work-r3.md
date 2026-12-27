# work-r3 — 2026-12-27-trustworthy-ai-lec12-fairness

## Branch and commits

Branch `2026-12-27-trustworthy-ai-lec12-fairness`, continuing from reviewed work-r2 head `7735575` (no reset). Controlling files: `plan-v4.md` and `review-r2.md`. Baseline `f781750` unchanged. No ID-only commit.

- `e1a5e54`: records. `review-r2.md` and `plan-v4.md` copied unchanged; living files refreshed.
- `8c38e0e`: content. F01, F16, F18 and F19 (note and tech only).
- The commit adding this report also refreshes the living records. `job.md`, `requests.md`, `evidence.md`, plan-v1 to v4 and review-r1/r2 are byte-identical to slides-review's working folder at push time.

Changed paths since `7735575`: `courses/trustworthy-ai/lec12-fairness-note.html`, `courses/trustworthy-ai/lec12tech.html` and this record folder. The main deck, figures, checker, shared files, OUTLINE and siblings are untouched.

## Per-finding disposition

| ID | Disposition |
|---|---|
| F01 | **Fixed.** Note S10/p6 Details, line 101, now uses review-r2's exact text: "Scope: this one studied algorithm. Race was already excluded, but the cost label still did not measure health need. This is not evidence from a before-and-after race-removal experiment, nor a claim that excluding protected attributes never helps." |
| F16 | **Fixed.** Note header line 32: "The optional technical supplement (23 frames) is not part of the 80 minutes." The 80 core minutes and the frame budgets are unchanged. |
| F17 | **Erratum to work-r2:27 (F06 row).** The quotation should read "… approved applicant who would **not** repay." The note teaching at S13c/p15:210 was already correct and is unchanged. Frozen work-r2 is not edited. |
| F18 | **Taken (optional).** Tech S71b/p21 aria: "the averaged classifier-and-price pair reaches the stated saddle-point tolerance". Note S40b/p39 Explanation: "The source's saddle-point guarantee concerns the averaged classifier-and-price pair:". The assumptions clause and the not-a-constraint-bound clause are retained. |
| F19 | **Fixed. Same words, math and size.** The existing scoped class `.l12z-b` (font-weight 700, tech line 60) is added to the three S71b overlay spans (tech lines 396–398). KaTeX keeps its native glyph treatment. Once bold, "λ from measured violations" touched box 2's borders. Per F19 ("use available box space … never shrink type"), the boxes were rebalanced inside the unchanged 1080×160 viewBox: box 1 x10 w300→296; arrow 1 is 312–354 (was 316–368); box 2 x374 w340 → x360 w370 (center 544–545 kept, so the feedback path still drops at x544); box 3 x778 w292 → x774 w296; gray arrow 736–768 (was 720–772). Box 1 and box 3 titles and spans are re-centered (title x158/x922; span left 14.63%/85.37%). The feedback path's return point moved 160→158 with its arrowhead. Heights, rows, colours, stroke widths and all text are unchanged. |

## Counts, IDs and maps

No slide was added, removed, renamed or reordered, and no line count changed: main 1256, note 769, tech 461 lines, as at work-r2. **Maps unchanged**: work-r2's 58-row main/note map and its 23-frame tech map stand as accepted in review-r2. Counts: 58 main / 58 note / 23 tech; 80.0 core minutes; block budgets 11.5 / 18.5 / 15 / 15 / 8.5 / 11.5.

**Note→tech count clarification.** There are **36 destination-bearing note entries with 64 ID/page mentions**, plus one generic header mention of the supplement filename. Work-r2's "37" counted that header. These are plain-text file/ID/page/topic locators, not clickable links or automatic frame jumps. Primary paper citations stay clickable. No pointer was added or removed.

## Checks

- `lint-deck.py`: ok for all three files.
- `checks/check-lec12-refresh.py`: 92/92 passed.
- Main/note pairing: 58 = 58 IDs and headings in order; minutes 80.0; no duplicate IDs.
- Note at 430 px width: no unclipped overflow.
- Renders (Chrome → pdftoppm; -r 60 full page, -r 150 crop of the diagram): tech p21 and neighbours p20 and p22. All three S71b labels render bold with native KaTeX `h_t` and `λ`, sit inside their boxes with side padding, and do not touch the borders, arrows or feedback path. The muted lines and cite below are unchanged; p20 and p22 are unchanged. Main pages are unaffected (no main edit).

## Plan issues

None.
