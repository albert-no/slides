# work-r1 — 2026-12-23-infotheory-w05-w08-clarity (plan-v1)

This report covers the plan-v1 clarity revision of the W5–W8 lecture and problem pairs on branch `2026-12-23-infotheory-w05-w08-clarity`, which starts from baseline `494dec7`. There is no PR and no merge. The parent branch is untouched.

## Commits (after `494dec7`)

| Step | Commit | State |
|---|---|---|
| Record: plan-v1, child job/requests/evidence, refreshed parent living files and W4 job.md | `ec58509` | pushed |
| Content: integration of P1–P6, shared surfaces, outlines | `ba207c8` | pushed with this report |
| Record: this report; refreshed living files | the commit in the pointer | pushed, in review |

Content diff: `git diff ec58509 ba207c8`. It touches:
- the 16 W5–W8 HTML files (8 decks, 8 notes);
- 5 local checks in `03-lossy-quantization/checks/` (`check-quantizers.py` is unchanged);
- 5 outlines, all permitted by plan §6: topic leaf, series `lectures/OUTLINE.md`, W4 leaf (status line only), root `OUTLINE.md` (L74–L77). `courses/infotheory/OUTLINE.md` needed no change because it carries no W5–W8 counts or line pointers.

Nothing changed in `reference/`, `scripts/`, `backup/`, `figures/` (the original crops and `problems07-rd-curves.svg` are byte-identical; re-running `check-problems78.py` regenerates the SVG with no diff) or any other deck. The living files are byte-identical to slides-review's copies at this push.

## Package disposition

I ran six package workers, each in its own worktree with a CSS prefix (P1 `k1-` … P6 `k6-`), then merged their branches. Every worker's diff stayed inside its own files. I re-ran every check myself and did not take any worker's claim on trust.

- **P1** (lecture05 pair, `check-continuous.py`): every §5 row done. Title edits, each checked against the slide (meaning unchanged):
  - S11b "…Adds log |a|…" for "log2 abs(a)": the deck sets log = log₂ on S06b;
  - S20 "MI Compares…" for "Mutual Information Compares…";
  - S36 "The Same Bins Can Have…" for "Equal Bins Can Have…".
- **P2** (lecture06 pair, `check-rd.py`): every row done, including the nested S12a1/a2 and S12b1/b2 splits. Notation was unified in the deck and note: Θ for the test-channel set, f for the encoder, p_X̂ for the output marginal. Moved to the note: the S39c algebra (note S39c) and the S05b caption (note S05b).
- **P3** (lecture07 pair, `check-quantizers.py` unchanged): every row done.
- **P4** (lecture08 pair, `check-turboquant.py`): every row done, including S08a1/a2 and S08b1/b2. The Figure 1 crops are reused unchanged. The check gained a d=3 counterexample for S09b's "does not follow" line: the tail of √3·Y₁ beyond 1 is 0.42265, larger than the Gaussian value 0.31731, even though its fourth moment 9/5 is below 3. It is our calculation; note S09b says the check asserts the d=3 tail comparison, and the slide is unchanged.
- **P5** (problems05 and problems06 pairs, `check-problems56.py`): every row done, with the E21 W4 locators updated. Title edits (shortened, meaning unchanged): P05 S10b "Conditional and Unconditional Information Differ" and S17 "Joint Laws and Bottlenecks Defeat Two Intuitions".
- **P6** (problems07 and problems08 pairs, `check-problems78.py`): every row done, including P07 S14b1/S14b2. One scoped `k6-` rule makes `<strong>` white on filled flow boxes (P07 S04a "Objective" and S18 "Same rule"), where the engine's blue text was invisible on the blue fill.
- **Integrator:**
  - **L08 titles:** P4 had reworded 43 L08 titles. I set them back to the plan's wording in the deck, the note comments and the h2s. The only remaining differences are math markup, e.g. `$d$` for "d".
  - **Shared surfaces:** Contents ranges, dividers, `1 / N`, note h2 numbering and elapsed times checked on all 8 pairs.
  - **Overflow fixes (no type change):** L07 S06 card layout, plus six figure widths that were squeezing the divider to 0 px: L05 S14 900→800 px, L05 S16a 560→490, L06 S24 880→780, L06 S37 900→780, L07 S27 780→710, L08 S06 680→640.
  - **Locator:** P07 S17b "(slide 28)" → "(slides 27–28)", because the embedding spans both pages.
  - Outlines.

## Old → new map

Every final ID sequence and every per-page minute equals `target-map.json` (413/413 rows). No slide was deleted or reordered. Deck IDs equal note IDs in order on all 8 pairs.

**L05 `lecture05-continuous-quantization` (40 → 65 pages):** S01 p1→S01 p1; S02 p2→S02 p2; S03 p3→S03a p3, S03b p4; S04 p4→S04 p5; S05 p5→S05 p6; S06 p6→S06a p7, S06b p8; S07 p7→S07a p9, S07b p10; S08 p8→S08 p11; S09 p9→S09a p12, S09b p13; S10 p10→S10 p14; S11 p11→S11a p15, S11b p16; S12 p12→S12a p17, S12b p18; S13 p13→S13a p19, S13b p20; S14 p14→S14 p21; S15 p15→S15 p22; S16 p16→S16a p23, S16b p24; S17 p17→S17a p25, S17b p26; S18 p18→S18a p27, S18b p28; S19 p19→S19a p29, S19b p30; S20 p20→S20 p31; S21 p21→S21a p32, S21b p33; S22 p22→S22a p34, S22b p35; S23 p23→S23a p36, S23b p37, S23c p38; S24 p24→S24 p39; S25 p25→S25a p40, S25b p41, S25c p42; S26 p26→S26 p43; S27 p27→S27 p44; S28 p28→S28 p45; S29 p29→S29a p46, S29b p47; S30 p30→S30 p48; S31 p31→S31a p49, S31b p50; S32 p32→S32a p51, S32b p52; S33 p33→S33a p53, S33b p54; S34 p34→S34a p55, S34b p56; S35 p35→S35a p57, S35b p58; S36 p36→S36 p59; S37 p37→S37a p60, S37b p61; S38 p38→S38a p62, S38b p63; S39 p39→S39 p64; S40 p40→S40 p65.

**L06 `lecture06-rate-distortion` (44 → 74 pages):** S01 p1→S01 p1; S02 p2→S02 p2; S03 p3→S03a p3, S03b p4; S04 p4→S04 p5; S05 p5→S05a p6, S05b p7; S06 p6→S06a p8, S06b p9; S07 p7→S07a p10, S07b p11; S08 p8→S08a p12, S08b p13, S08c p14; S09 p9→S09 p15; S10 p10→S10 p16; S11 p11→S11 p17; S12a p12→S12a1 p18, S12a2 p19; S12b p13→S12b1 p20, S12b2 p21; S13 p14→S13 p22; S14 p15→S14 p23; S15 p16→S15 p24; S16 p17→S16a p25, S16b p26; S17 p18→S17a p27, S17b p28, S17c p29; S18 p19→S18a p30, S18b p31; S19 p20→S19 p32; S20 p21→S20 p33; S21 p22→S21 p34; S22 p23→S22a p35, S22b p36; S23 p24→S23a p37, S23b p38, S23c p39; S24 p25→S24 p40; S25 p26→S25a p41, S25b p42; S26 p27→S26a p43, S26b p44; S27 p28→S27a p45, S27b p46; S28 p29→S28 p47; S29 p30→S29 p48; S30 p31→S30a p49, S30b p50; S31 p32→S31a p51, S31b p52; S32 p33→S32a p53, S32b p54; S33 p34→S33a p55, S33b p56; S34 p35→S34a p57, S34b p58; S35 p36→S35a p59, S35b p60; S36 p37→S36a p61, S36b p62; S37 p38→S37 p63; S38 p39→S38a p64, S38b p65; S39 p40→S39a p66, S39b p67, S39c p68; S40 p41→S40a p69, S40b p70; S41 p42→S41a p71, S41b p72; S42 p43→S42 p73; S43 p44→S43 p74.

**L07 `lecture07-gaussian-scalar` (39 → 66 pages):** S01 p1→S01 p1; S02 p2→S02 p2; S03 p3→S03a p3, S03b p4; S04 p4→S04 p5; S05 p5→S05a p6, S05b p7; S06 p6→S06 p8; S07 p7→S07 p9; S08 p8→S08a p10, S08b p11; S09 p9→S09a p12, S09b p13; S10 p10→S10a p14, S10b p15; S11 p11→S11a p16, S11b p17; S12 p12→S12 p18; S13 p13→S13a p19, S13b p20; S14 p14→S14a p21, S14b p22; S15 p15→S15a p23, S15b p24; S16 p16→S16a p25, S16b p26; S17 p17→S17 p27; S18 p18→S18 p28; S19 p19→S19a p29, S19b p30; S20 p20→S20a p31, S20b p32; S21 p21→S21a p33, S21b p34; S22 p22→S22a p35, S22b p36; S23 p23→S23a p37, S23b p38; S24 p24→S24a p39, S24b p40; S25 p25→S25a p41, S25b p42; S26 p26→S26a p43, S26b p44, S26c p45; S27 p27→S27 p46; S28 p28→S28 p47; S29 p29→S29a p48, S29b p49; S30 p30→S30a p50, S30b p51; S31 p31→S31a p52, S31b p53; S32 p32→S32 p54; S33 p33→S33a p55, S33b p56; S34 p34→S34a p57, S34b p58; S35 p35→S35a p59, S35b p60, S35c p61; S36 p36→S36a p62, S36b p63; S37 p37→S37 p64; S38 p38→S38 p65; S39 p39→S39 p66.

**L08 `lecture08-turboquant` (43 → 81 pages):** S01 p1→S01 p1; S02 p2→S02 p2; S03 p3→S03a p3, S03b p4; S04 p4→S04 p5; S05 p5→S05a p6, S05b p7; S06 p6→S06 p8; S07 p7→S07a p9, S07b p10; S08a p8→S08a1 p11, S08a2 p12; S08b p9→S08b1 p13, S08b2 p14; S09 p10→S09a p15, S09b p16; S10 p11→S10a p17, S10b p18; S11 p12→S11a p19, S11b p20; S12 p13→S12a p21, S12b p22, S12c p23; S13 p14→S13a p24, S13b p25, S13c p26; S14 p15→S14a p27, S14b p28, S14c p29; S15 p16→S15 p30; S16 p17→S16a p31, S16b p32; S17 p18→S17a p33, S17b p34; S18 p19→S18 p35; S19 p20→S19a p36, S19b p37; S20 p21→S20a p38, S20b p39, S20c p40; S21 p22→S21 p41; S22 p23→S22a p42, S22b p43, S22c p44; S23 p24→S23a p45, S23b p46; S24 p25→S24a p47, S24b p48; S25 p26→S25a p49, S25b p50; S26 p27→S26 p51; S27 p28→S27a p52, S27b p53, S27c p54; S28 p29→S28a p55, S28b p56; S29 p30→S29a p57, S29b p58; S30 p31→S30a p59, S30b p60; S31 p32→S31a p61, S31b p62; S32 p33→S32a p63, S32b p64; S33 p34→S33a p65, S33b p66; S34 p35→S34 p67; S35 p36→S35a p68, S35b p69; S36 p37→S36a p70, S36b p71; S37 p38→S37a p72, S37b p73; S38 p39→S38a p74, S38b p75; S39 p40→S39a p76, S39b p77; S40 p41→S40a p78, S40b p79; S41 p42→S41 p80; S42 p43→S42 p81.

**P05 `problems05-mi-bottleneck` (19 → 29 pages):** S01 p1→S01 p1; S02 p2→S02a p2, S02b p3, S02c p4; S03 p3→S03 p5; S04 p4→S04a p6, S04b p7; S05 p5→S05 p8; S06 p6→S06 p9; S07 p7→S07a p10, S07b p11; S08 p8→S08a p12, S08b p13; S09 p9→S09 p14; S10 p10→S10a p15, S10b p16; S11 p11→S11 p17; S12a p12→S12a p18; S12b p13→S12b1 p19, S12b2 p20; S13 p14→S13 p21; S14 p15→S14a p22, S14b p23; S15 p16→S15a p24, S15b p25; S16 p17→S16a p26, S16b p27; S17 p18→S17 p28; S18 p19→S18 p29.

**P06 `problems06-continuous-maxent` (19 → 27 pages):** S01 p1→S01 p1; S02 p2→S02a p2, S02b p3; S03 p3→S03 p4; S04 p4→S04a p5, S04b p6; S05 p5→S05 p7; S06 p6→S06a p8, S06b p9, S06c p10; S07 p7→S07 p11; S08 p8→S08 p12; S09 p9→S09 p13; S10 p10→S10a p14, S10b p15; S11 p11→S11 p16; S12 p12→S12 p17; S13 p13→S13 p18; S14 p14→S14a p19, S14b p20; S15 p15→S15a p21, S15b p22; S16 p16→S16 p23; S17 p17→S17a p24, S17b p25; S18 p18→S18 p26; S19 p19→S19 p27.

**P07 `problems07-rate-distortion` (20 → 32 pages):** S01 p1→S01 p1; S02 p2→S02a p2, S02b p3; S03 p3→S03 p4; S04 p4→S04a p5, S04b p6; S05 p5→S05 p7; S06 p6→S06a p8, S06b p9; S07 p7→S07a p10, S07b p11; S08 p8→S08a p12, S08b p13, S08c p14; S09 p9→S09a p15, S09b p16; S10 p10→S10a p17, S10b p18; S11 p11→S11a p19, S11b p20; S12 p12→S12 p21; S13 p13→S13 p22; S14a p14→S14a p23; S14b p15→S14b1 p24, S14b2 p25; S15 p16→S15 p26; S16 p17→S16a p27, S16b p28; S17 p18→S17a p29, S17b p30; S18 p19→S18 p31; S19 p20→S19 p32.

**P08 `problems08-gaussian-pair` (24 → 39 pages):** S01 p1→S01 p1; S02 p2→S02 p2; S03 p3→S03a p3, S03b p4; S04a p4→S04a p5; S04b p5→S04b p6; S05 p6→S05a p7, S05b p8; S06 p7→S06 p9; S07 p8→S07a p10, S07b p11; S08 p9→S08 p12; S09 p10→S09a p13, S09b p14, S09c p15; S10 p11→S10a p16, S10b p17; S11 p12→S11 p18; S12 p13→S12a p19, S12b p20; S13 p14→S13 p21; S14 p15→S14a p22, S14b p23; S15 p16→S15a p24, S15b p25; S16 p17→S16 p26; S17 p18→S17a p27, S17b p28; S18 p19→S18 p29; S19 p20→S19a p30, S19b p31, S19c p32; S20 p21→S20a p33, S20b p34; S21 p22→S21a p35, S21b p36; S22 p23→S22a p37, S22b p38; S23 p24→S23 p39.
## Counts and times

| Deck | Pages | Min | Sections |
|---|---|---|---|
| L05 | 40 → 65 | 90 | 3 / 26.5 / 28.5 / 30 / 2 |
| L06 | 44 → 74 | 90 | 3 / 21.5 / 29.5 / 32 / 4 |
| L07 | 39 → 66 | 90 | 3 / 31.5 / 38.5 / 14.5 / 2.5 |
| L08 | 43 → 81 | 90 | 3 / 32 / 38.5 / 16 / 0.5 |
| P05 | 19 → 29 | 40 | 2.5 / 18.5 / 16.5 / 2 / 0.5 |
| P06 | 19 → 27 | 40 | 2 / 9.5 / 9 / 17.5 / 1.5 / 0.5 |
| P07 | 20 → 32 | 40 | 2.5 / 24.5 / 12.5 / 0.5 |
| P08 | 24 → 39 | 40 | 7 / 9.5 / 9.5 / 13.5 / 0.5 |

- Total: 248 → 413 pages.
- Section sums equal the plan §3 budgets. Every baseline slide budget is preserved: the children of a split slide sum to the parent's minutes.
- Student-work pauses keep their fixed minutes and come before their solutions.
- Series inventory: 987 → 1152 pages (791 lecture + 361 problem), counted from the 28 decks.

## Outlines

- **Topic leaf:**
  - status "clarity revision in review";
  - file counts;
  - every section table now has Slides | Pages | Min | Line columns, with the child IDs, page ranges and line ranges;
  - proof pointers rewritten to the child IDs.
- **Series:**
  - W5–W8 status "clarity revision in review";
  - W4 status "clarity approved at b4b4e80, closeout/integrated 494dec7";
  - inventory 1152.
- **W4 leaf:** the same W4 status line, and nothing else.
- **Root L74–L77:** the same slides as before, at their new lines (L05 `:299, :337, :924`; L06 `:463, :486-611, :871-1148`; L07 `:205, :635, :1208`; L08 `:349, :999-1127, :1263`).

## Checks (at `ba207c8`)

- Six suites, run from the topic folder: `check-continuous`, `check-rd`, `check-quantizers`, `check-turboquant`, `check-problems56`, `check-problems78` all report ALL CHECKS PASSED.
  - Assertion counts: 61→65, 53→57, 71→71, 59→70, 14→14, 34→36.
  - Every removed line is an ID relabel or a comment/print label; no numerical or hypothesis assertion was removed or loosened. The b-loop of the final-bound algebra was widened from 2–6 to 2–8.
- `lint-deck.py`: ok on all 16 files.
- `outline-lint.py`: 0 stale/missing pointers. The 7 warnings are pre-existing and in other folders.
- **Pointer audit:** I checked all 139 topic-leaf line pointers. Each one starts on the named slide's `div`, and each range ends on the closing `</div>` of the last named slide.
- **Notes:**
  - IDs equal the deck IDs;
  - h2 numbering is sequential;
  - every pace line's elapsed time equals the running sum, with the work pauses included;
  - each note ends at 90/40 min;
  - the deck's `1 / N` equals the page count.
- **Live probe** (1280×720, animations on): all 413 slides checked, no cite/counter overlap.
- **Divider probe** (1280×720): 0 slides with a 0-height divider or scroll overflow on all 8 decks.
- **Notes at 415 px:** 0 unclipped overflows on all 8. The tool reports docScrollW 1185 for every note, including the baseline notes, so this comes from the tool.

## Content and source audit

- **Rows:** all 413 final pages match `target-map.json` in ID, order and minutes. Each worker implemented its §5 rows against the cited E-rows. I compared every final title with the plan title; the only differences are the edits listed under Deviations and math markup.
- **Facts:** the integrator changed no number, condition, citation or proof step. Workers' suspected source issues are left unchanged and listed under Plan issues.
- **E21 (P05 W4 locators):** checked against the W4 deck at `494dec7`: S19b p32, S25a–S25b pp43–44, S27a–S27c pp47–49, S31 p54, S32a–S32c pp55–57, S35a p62. No obsolete S27/p28 or S31–S32/pp32–33 locator remains.
- **Within-deck references:** note and slide page references were renumbered to the final pages. The one stale locator I found (P07 S17b) is fixed.

## Inspected artifacts

- **Full read:** print PDFs at `-r 60` of all 413 pages, read as 6-page contact sheets. L05–L07 were read by an audit subagent and checked by me on the pages it flagged; I read L08 and P05–P08 myself.
- **Re-renders of every page changed after that pass:** L06 p40 and p63, L07 p8, L05 p21–23, L07 p46, L08 p8, P07 p30. All are clean, with the divider visible.

**Minor, left as is.** Nothing overlaps or overflows on these pages.

- **Tight spacing:**
  - L05: p23 caption close to the cite.
  - L06: p42 "radius 6" label touching the circle; captions tight on p09 and p73; a gap above the caption on p12 and p17.
  - L07: p26 and p27 tight; captions near the footer on p49, p59 and p60.
- **Small labels and plots:**
  - L05: p43 plot small.
  - L06: small table labels on p07, 13, 14, 35 and 53.
  - L07: small labels on p41, 46, 58 and 63.
- **Problem sessions:**
  - P05: p19 exam math wraps; p26 axis labels near the caption; faint arrows on p04 and p18.
  - P08: awkward wraps on p07, p28 and p29; p30 draws two branches in one row.
- **Sparse pages** (content is one step by design; the space is not filled):
  - L05: p37, 39, 55, 56, 57, 61, 63;
  - L06: p33, 37, 58, 67, 68;
  - L07: p07, 14, 15, 20, 21, 31, 37, 38, 43, 44, 55, 57, 62, 64.

## Deviations (layout/wording under my authority)

1. Title edits listed under P1 and P5. They are line-fit and precision edits, and no meaning changed.
2. P2 notation unified: Θ, f, p_X̂.
3. Moved to the note, per the migration check:
   - L06 S39c algebra → note S39c;
   - L06 S05b caption → note S05b.
4. L08 titles set back to the plan's wording (listed above).
5. Overflow fixes: L07 S06 layout and six figure widths. No type was shrunk.
6. P07 S17b locator "(slides 27–28)".
7. The added `check-turboquant.py` d=3 assertion and the note S09b detail that mentions it.

## Deferred locators (W9–W12, reported only, not edited)

- `04-…/problems09-distortion-transforms-note.html`:
  - L42 and L77 cite L06 S07–S10, now pp10–16;
  - L321 cites L07 S06–S15, now S06 p8, S11a/b pp16–17, S12–S15b pp18–24 and S16b p26.
- The folder 04/05 OUTLINE prerequisite rows point at W5–W8 slide numbers.
- The parent's E45 W9 repairs are still outstanding.

## Plan issues (for slides-review; not decided here)

1. **2.0471 vs 2.047:** plan rows give h(N(0,1)) as 2.0471; the deck and note keep the baseline's 2.047 (note also 2.047095585). I left them unchanged.
2. **L05 S40:** the closing slide, not a divider. The plan row calls it a divider.
3. **L07 S35c title** "Averaging Weights Error Directions…" is the plan's wording, kept. "Weights" is a verb here but reads like a typo; a rephrase is your call.
4. **D_n** (L06 :188, :223, :237, :489, :573) is defined at more than one point, as the expected block distortion and as the mean of the coordinate budgets. P2 flagged the overload; please confirm one definition or a note.
5. **P4 source locators**, left unchanged; each needs checking against the source:
   - B.3/App D vs B.2/App E;
   - LongBench task naming;
   - the reported Average column is not a plain mean of the shown columns;
   - the 2.5-bit example averages to 2.25;
   - S14c "MSE-optimal" holds only among symmetric sign quantizers;
   - the paper states b ≥ 1, the slides b ≥ 2.
