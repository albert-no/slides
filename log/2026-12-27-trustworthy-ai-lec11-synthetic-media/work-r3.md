# work-r3 — 2026-12-27-trustworthy-ai-lec11-synthetic-media

## Branch and commits

Branch `2026-12-27-trustworthy-ai-lec11-synthetic-media`, continuing from reviewed work-r2 head `85569ce` (no reset). Controlling files: `plan-v3.md` and `review-r2.md`. Baseline `f781750` unchanged. No ID-only commit.

- `19364d9`: records. `review-r2.md` and `plan-v3.md` copied unchanged; living files refreshed.
- `9619358`: content. F13, F14 and F15 (main deck only).
- The commit adding this report also refreshes the living records. `job.md`, `requests.md`, `evidence.md`, plan-v1 to v3 and review-r1/r2 are byte-identical to slides-review's working folder at push time.

Changed paths since `85569ce`: `courses/trustworthy-ai/lec11-synthetic-media.html` and this record folder. Note, tech, figures, checker, shared files, OUTLINE and siblings are untouched.

## Per-finding disposition

| ID | Disposition |
|---|---|
| F13 | **Fixed by recomposition, not tightening.** The `.l11r2-key td` padding override is removed (main line 53 is now `text-align: center` only), so the keys use canonical `14px 18px` from `reference/deck.css:208`. Margins and line-height are unchanged (lead `0 0 6px`, key `6px auto 0`), and key text stays at native size. To pay for the taller tables, the crop/key allocation is recomposed: `.l11r2-crop img` display width 900→760 px (line 51). Crop heights: top 264→223 px, bottom 246→208 px. The source pixels are unchanged and uncropped further. Clearance from table bottom to citation, measured on the -r 60 render: S52b1/p26 about 32 px (with canonical padding and the 900 px crop it overlapped the cite); S52b2/p27 about 46 px. No split was needed. All seven detector names, all 14 cohort values, the "(%)", "lower is better" and the 2023 qualifier in both cites are kept. The crops' own source labels are smaller at 760 px, but the external keys carry every name and value at body size, as in r2. |
| F14 | **Fixed with the review's wording.** S15/p11 top-middle label (line 360) is now two lines: "Adds this scheme’s / signal". S15 counts lead 1 + top row 2 + lower row 3 + qualifier 1 = 7 lines. The generation-time scope, generator-runs-marking restriction, other-source examples, origin-open outcome and bottom qualifier are kept. The aria label and note are unchanged because the meaning did not change. |
| F15 | **Fixed with the review's wording.** S80/p28 lead (line 828): "**RAID**: generated-text detector benchmark; here, one GPTZero snapshot from 2024." It renders on one line. The standalone SVG detector line is removed and the SVG viewBox height goes 316→260, with no other geometry change. S80 counts lead 1 + method row 5 + metric key 1 = 7 lines. Per-domain human calibration, the 5% target, non-adversarial generated texts, Mistral/MPT families, base/chat roles, the 2024 snapshot and detection-of-generated-texts vs overall accuracy are all kept. |
| F16 | **Incorporated (handoff wording).** In the parent-outline handoff (work-r1:251, as incorporated by work-r2:173), replace "frame budgets, an elapsed 80-minute clock" with **"per-frame minute budgets and a five-block pacing table totaling 80 minutes"**. No elapsed column was added. Frozen work-r1 and work-r2 are not edited. |

## Counts, IDs and maps

No slide was added, removed, renamed or reordered. Counts: 49 main / 49 note / 8 tech; 80.0 core minutes; counter `1 / 49`; S01 active.

Line counts: main 1464→1463 (the F15 SVG line at old 851 is removed; F14 and the F13 CSS edits are in-place). Note 49 articles and tech 8 frames are unchanged.

**Main/note map.** work-r2's 49-row map stands for IDs, order, minutes, titles and note lines. Main lines for p1–p28 are unchanged. For p29–p49, each main line is the work-r2 value minus 1. Actual main lines at `9619358`:

S81 p29 :859 · S58 p30 :868 · S82 p31 :896 · S60 p32 :926 · S61a p33 :971 · S61b p34 :986 · S62 p35 :1022 · S63a p36 :1059 · S63b p37 :1090 · S64 p38 :1125 · S47 p39 :1160 · S83 p40 :1186 · S66 p41 :1218 · S84 p42 :1246 · S71 p43 :1276 · S85 p44 :1306 · S86 p45 :1339 · S87 p46 :1370 · S88 p47 :1394 · S89 p48 :1422 · S73 p49 :1452.

**Tech map** unchanged (8 frames, work-r2 lines).

## Handoff (Appendix A incorporation)

work-r2's incorporation stands, with these two corrections:

1. The F16 wording above.
2. Every main-deck anchor at or after S81 moves by −1. In work-r2's substitutions, :860→:859 (raid bars S81), :927→:926, :972→:971, :987→:986, :1060→:1059, :1091→:1090, :1247→:1246, :1307→:1306, :1371→:1370 and :1453→:1452. Note and tech anchors are unchanged.

The historical talk pin `95df062f8f980c686f0ef45974ebd3f626ff79d2`, the governance/L14 dispositions and the complete leaf replacement of OUTLINE lines 471–552 stand as proposals for parent-only integration. The child does not edit OUTLINE.

## Checks (run at `9619358`)

- `lint-deck.py`: ok for main, note and tech.
- `checks/check-lec11-synthetic-media.py`: 9/9 groups pass.
- Main/note pairing: 49 = 49 IDs and headings in order; minutes 80.0; no duplicate IDs.
- Note at 430 px width: 0 unclipped overflows.
- `outline-lint.py`: 0 stale or missing pointers.
- Renders (Chrome → pdftoppm -r 60, whole deck): p11 (S15), p26–p27 (S52b1/S52b2), p28 (S80) and neighbours p10, p12, p25 and p29. S15 has seven lines and the two-line label sits inside its box. The S52b1/S52b2 keys have canonical row height and clear the citation. The S80 lead is one line, and the method row and key sit above the cite with no overlap. Neighbours are unchanged.

## Plan issues

None.
