# work-r1 — 2026-12-23-infotheory-w04-clarity (plan-v1)

This report covers the plan-v1 clarity revision of the W4 pair on branch `2026-12-23-infotheory-w04-clarity`, which starts from baseline `d7c5d7e`. There is no PR and no merge. The parent branch is untouched.

## Commits (after `d7c5d7e`)

| Step | Commit | State |
|---|---|---|
| Record: plan-v1, child job/requests/evidence, refreshed parent living files and W1–W3 job.md | `724f220` | pushed |
| Content: integration of P1–P4, shared surfaces, outlines | `6c87e4a` | pushed with this report |
| Record: this report | the commit in the pointer | pushed, in review |

Content diff: `git diff 724f220 6c87e4a`. It touches the 4 W4 HTML files (lecture04 deck and note, problems04 deck and note) and 4 outlines (W4 leaf, series `lectures/OUTLINE.md`, W1 leaf status line, root `OUTLINE.md` L56). Nothing changed in `reference/`, `scripts/`, `backup/`, the check scripts, assets, or any other deck. The living files are byte-identical to slides-review's copies at this push (child job/requests/evidence/plan-v1; parent job/requests/evidence).

## Package disposition

I ran four package workers in separate worktrees, one per plan package, then merged by slide ID. Each worker's diff was checked for changes outside its range: there were none in the decks. In the notes, the only differences were 4 stale comment headers, at the first article of each region; I fixed those during integration.

- **P1** (lecture S03, S05–S14; CSS prefix `e4-`): done. S03, S05–S08, S10–S12 split in two; S14 split in three; S13 retitled "One Event Can Raise Entropy" per plan. Layout calls:
  - S03b: cards condensed into a Point line; the card text is in note S03b.
  - S07a: the marginal arithmetic moved to note S07a.
  - S14: the cite stays on S14a only.
- **P2** (lecture S16–S27; no new CSS): done. S17–S19, S22, S24–S26 split in two; S21a and S21b split into S21a1/a2 and S21b1/b2; S27 split in three. Layout calls:
  - S21a1 reuses the existing `a4-flow` style.
  - S22b: the saving equation is written as one sentence.
  - S27b: the table and its line sit side by side.
  - S17a: bars drawn schematically.
  - S21a2: the two math blocks merged into one.
  - E45 locators: S19a, S19b, S21a2, S21b1 and S21b2 now point at the current W1 pages (see Checks).
- **P3** (lecture S29–S41; prefix `g4-`): done. S29, S33–S35, S37–S39 split in two; S32 split in three; S40a into S40a1/a2/a3; S40b into S40b1/b2. S36 retitled per plan; S41 has two cards. Layout calls:
  - S38b: brace label "0: Y determined by X".
  - S37a: the Point line is a highlight.
  - S39a/b: the key line is split across the two slides.
- **P4** (whole problems04 pair; prefix `h4-`): done. S02, S03, S05–S10, S12, S14, S15 split in two. Layout calls:
  - S08b: the AEP caveats moved to note S08b.
  - S05b: the cite "2^-32 value: our calculation" was added.
- **Integrator (shared surfaces):**
  - `1 / 45` → `1 / 78` and `1 / 18` → `1 / 29`.
  - S42 retitled "One Information Chain" → "Keep the Information the Task Needs" (the plan title), in the deck and the note.
  - Note h2 numbering and elapsed times renumbered in both notes.
  - Outlines updated (see below).

## Old → new map

**Lecture (45 → 78 pages):** S01 p1→S01 p1; S02 p2→S02 p2; S03 p3→S03a p3, S03b p4; S04 p4→S04 p5; S05 p5→S05a p6, S05b p7; S06 p6→S06a p8, S06b p9; S07 p7→S07a p10, S07b p11; S08 p8→S08a p12, S08b p13; S09 p9→S09 p14; S10 p10→S10a p15, S10b p16; S11 p11→S11a p17, S11b p18; S12 p12→S12a p19, S12b p20; S13 p13→S13 p21; S14 p14→S14a p22, S14b p23, S14c p24; S15 p15→S15 p25; S16 p16→S16 p26; S17 p17→S17a p27, S17b p28; S18 p18→S18a p29, S18b p30; S19 p19→S19a p31, S19b p32; S20 p20→S20 p33; S21a p21→S21a1 p34, S21a2 p35; S21b p22→S21b1 p36, S21b2 p37; S22 p23→S22a p38, S22b p39; S23 p24→S23 p40; S24 p25→S24a p41, S24b p42; S25 p26→S25a p43, S25b p44; S26 p27→S26a p45, S26b p46; S27 p28→S27a p47, S27b p48, S27c p49; S28 p29→S28 p50; S29 p30→S29a p51, S29b p52; S30 p31→S30 p53; S31 p32→S31 p54; S32 p33→S32a p55, S32b p56, S32c p57; S33 p34→S33a p58, S33b p59; S34 p35→S34a p60, S34b p61; S35 p36→S35a p62, S35b p63; S36 p37→S36 p64; S37 p38→S37a p65, S37b p66; S38 p39→S38a p67, S38b p68; S39 p40→S39a p69, S39b p70; S40a p41→S40a1 p71, S40a2 p72, S40a3 p73; S40b p42→S40b1 p74, S40b2 p75; S41 p43→S41 p76; S42 p44→S42 p77; S43 p45→S43 p78.

**Problems (18 → 29 pages):** S01 p1→S01 p1; S02 p2→S02a p2, S02b p3; S03 p3→S03a p4, S03b p5; S04 p4→S04 p6; S05 p5→S05a p7, S05b p8; S06 p6→S06a p9, S06b p10; S07 p7→S07a p11, S07b p12; S08 p8→S08a p13, S08b p14; S09 p9→S09a p15, S09b p16; S10 p10→S10a p17, S10b p18; S11 p11→S11 p19; S12 p12→S12a p20, S12b p21; S13 p13→S13 p22; S14 p14→S14a p23, S14b p24; S15 p15→S15a p25, S15b p26; S16 p16→S16 p27; S17 p17→S17 p28; S18 p18→S18 p29.

No slide was deleted or reordered. Deck IDs equal note IDs, in order: 78 and 29.

## Counts and times

- Lecture: 78 pages, 90.0 min. Section sums are unchanged from the baseline: 3 / 24 / 30 / 31 / 1.5 / 0.5.
- Problems: 29 pages, 40.0 min. Section sums are unchanged: 0.5 / 18 / 19 / 2 / 0.5.
- All 63 baseline slide budgets (45 lecture + 18 problems) are preserved: the children of each split slide sum to the parent's time.
- Series inventory: 943 → 987 (671 lecture + 316 problem pages), counted from the decks.

## Outlines

- **W4 leaf:**
  - status "clarity revision in review";
  - counts 78/29 and the split description;
  - lecture sections `:116-219`, `:222-564`, `:568-942`, `:947-1522`, `:1527-1552`;
  - proof pointers and note ID references updated to the child IDs;
  - problems sections `:73`, `:85-263`, `:266-405`, `:408-424`.
- **Series:**
  - W4 status;
  - W1–W3 status "clarity approved at 1efcff7, closeout/integrated d7c5d7e";
  - inventory 987.
- **W1 leaf:** the same W1–W3 status line.
- **Root:** L56 → `lecture04-mutual-information.html:366, :578, :1037`.

## Checks (at `6c87e4a`)

- `check-w04.py`: ALL CHECKS PASSED.
- `lint-deck.py`: ok on all 4 W4 files.
- IDs: deck = note, 78/78 and 29/29; every note comment header matches its article ID.
- Notes:
  - h2 numbering is sequential (1–78, 1–29);
  - the elapsed times are consistent;
  - every numeric page reference within the notes lands on its intended page under the new map.
- E45 W1 locators checked against the current W1 deck:
  - entropy p7–8 (S06a–S06b);
  - CE = H + D p23–25 (S16a–S16b2);
  - Gibbs p30 (S20);
  - proof p31–35 (S21a–S22b);
  - equality p34–35 (S22a–S22b).
  - No stale "lines 528/628" locators remain.
- Live probe (1280×720, animations on): 78 + 29 slides checked, no cite/counter overlap.
- Notes at 415 px: 0 unclipped overflows on both. The tool reports docScrollW 1185, but the baseline note reports the same value, so this comes from the tool, not from this change.
- `outline-lint.py`: 0 stale/missing pointers. The 7 warnings are pre-existing and in other folders.
- Print PDF: 78 and 29 pages. I rendered all pages at `-r 60` and read them myself: no overflow, overlap, footer collision or raw LaTeX.
  - Minor, left as is: on p11 (S07b) and p19 (S12a) the "Given B=0 / Given B=1" headers sit close under the line above. The spacing is tight, but nothing overlaps or overflows.

## Deviations and items for review

1. **S42 title** now matches the plan title, "Keep the Information the Task Needs"; the old title was "One Information Chain".
2. **problems S13 highlight "=" → "≤".** P4 made this change. I checked it against the slide's own derivation: the second line is the triangle-inequality step, so "≤" is the correct relation. Please confirm.
3. **P3 short qualifiers** (preference; accept or strike): S35b "discretized"; S40a1 "one straight-line boundary s = 0"; S34a "one fixed encoder". Each one restates what the slide's own math or diagram already shows; none adds a new fact.
4. **Content moved to notes:** P1 S03b and S07a, and P4 S08b. In each case the text is in the paired note article, per the migration check.

## Plan issues

None. No facts, sources, learning objectives or times changed, and no unsourced facts were added. The only added cite is S05b "2^-32 value: our calculation", which marks a computed number.
