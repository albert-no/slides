# work-r1 — 2026-12-27-trustworthy-ai-lec12-fairness

## Branch and commits

- Branch `2026-12-27-trustworthy-ai-lec12-fairness`, from `f781750171f2b76f57b30e35db03f61e558236ec`.
- No ID-only commit. plan-v1 (Stable-ID gate): "No ID-only commit is needed or authorized for L12." All main/note IDs and all tech IDs, including suffixes, already existed and are preserved; new main IDs are S85–S95.
- `591a09a` record copy (job.md, requests.md, evidence.md, plan-v1.md).
- `c37399f` content refresh: main 58, note 58, tech 18 (packages X and Y, integrated).
- `caa9d23` design pass (F08, F09, F10, F12).
- `af5636e` checker: S56 expected heading set to "Choose the goal." per plan-v2. The heading-parity check is kept.
- `4590e6b` record copy: plan-v2.md unchanged and refreshed job.md (requests.md and evidence.md were byte-identical).
- This report is the head commit named in the pointer.
- Content diff: `git diff f781750 <head> -- courses/`.
- Paths changed against the baseline: the three teaching files, the 13 allowlisted `figs/lec12-refresh/` files, `checks/check-lec12-refresh.py` and the record files under `log/2026-12-27-trustworthy-ai-lec12-fairness/` (job, requests, evidence, plan-v1, plan-v2, work-r1). Nothing changed under `reference/`, `scripts/`, the root or course `OUTLINE.md`, `backup/`, the six historical fairness companions, `figs/lec12-visual-motivation/` or `figs/lec12-plot-interpretation/`.

## Packages

- **X (P8 assets + P1–P3, `.m12x-`)**: all 13 `figs/lec12-refresh/` files and `checks/check-lec12-refresh.py`. Main and note for S01–S47b (P1), S12a–S81 (P2) and S23a–S34 (P3). Split S47 into S47a/S47b.
- **Y (P7 + P4–P6, `.m12y-`)**: `lec12tech.html` (18 retained IDs; S59, S62, S63, S65 and S69 retired). Main and note for S36–S45 (P4), S85–S90 (P5) and S54a–S56 (P6). Split S38 into S38a/S38b. Y's copies of the four shared assets were byte-identical to X's; X's copies were taken.
- The plan's eight packages were run as two workers with disjoint ID sets. There was no overlap in ID ownership.
- **Integration (P8 role)**:
  - spliced the files by `data-slide-id` in plan order and removed every retired frame and note article;
  - removed the orphan baseline style blocks (S51a, S11 ×2, S20b, S22, S35, S39b, S48, `.p56`, `p4`/`c12p4`);
  - hoisted the `m12x` and `m12y` style blocks into the main head and `m12y` into the tech head. There are no selector collisions and no duplicate HTML ids;
  - counters are `1 / 58` (main) and `1 / 18` (tech), with one `.active` frame each. No Contents slide remains;
  - note pace lines are unified as `Block · X min · elapsed Y min`. The note header (pacing table P1–P6 and audience line) was rewritten for the new structure;
  - note→tech pointers are page-numbered. Plan-routed pointers were added where an article had none: S12a, S12b, S13a–d → S60 p.3; S14, S15 → S61a p.4; S19a, S19b → S64 p.6; S24 → S66a p.7; S26a → S61b p.5; S29 → S68a p.11;
  - P7's proposed main-note math was placed as follows. The S66a identity check for group A, (0.5/0.5)(0.2/0.8)(0.8) = 0.2, went into note S30 Details, where group B, 1/45, already was. The S67b common-class-means derivation went into note S82 Details, the plan's named destination. The S60 positivity / empty-denominator condition went into note S12a Details, once.

## Slide mapping

### Main/note (58 frames, 58 articles)

| ID | old p | new p | min | main line | note line | heading |
|---|---|---|---|---|---|---|
| S01 | 1 | 1 | 0.5 | 70 | 34 | Fairness needs a decision |
| S74 | 4 | 2 | 1 | 82 | 45 | The same score can serve different goals |
| S08 | 12 | 3 | 1 | 94 | 57 | Choose what the label should mean |
| S04a | 7 | 4 | 2 | 106 | 69 | The same score hid greater need |
| S04b | 8 | 5 | 1.5 | 123 | 82 | Less spending can understate need |
| S10 | 14 | 6 | 1 | 135 | 94 | Race was absent; disparity remained |
| S06 | 10 | 7 | 1 | 146 | 106 | Check the people and the label |
| S20a | 16 | 8 | 1 | 158 | 117 | Choose whom the comparison includes |
| S47a | new | 9 | 1 | 169 | 129 | One overall error hides the spread |
| S47b | new | 10 | 1.5 | 181 | 141 | The intersectional errors were unequal |
| S12a | 17 | 11 | 1 | 193 | 153 | Approval is a decision, not repayment |
| S12b | 18 | 12 | 1.5 | 207 | 167 | Denial hides the repayment outcome |
| S13a | 19 | 13 | 1.5 | 222 | 180 | Selection counts all applicants |
| S13b | 20 | 14 | 1.5 | 237 | 193 | Opportunity counts would-repay applicants |
| S13c | 21 | 15 | 1.5 | 252 | 206 | False positives count would-not-repay applicants |
| S13d | 22 | 16 | 1.5 | 267 | 219 | Precision counts the approved |
| S14 | 24 | 17 | 1.5 | 282 | 232 | Demographic parity matches selection |
| S15 | 25 | 18 | 1.5 | 295 | 244 | Equal opportunity matches positive access |
| S16 | 26 | 19 | 1.5 | 307 | 256 | Equalized odds matches both outcome groups |
| S18 | 30 | 20 | 1 | 320 | 267 | A calibrated score describes a group |
| S19a | 31 | 21 | 1.5 | 336 | 278 | Calibrated groups can have different mixtures |
| S19b | 32 | 22 | 1.5 | 350 | 290 | One cutoff selects different score mixtures |
| S81 | 33 | 23 | 1.5 | 362 | 302 | Calibration does not guarantee equal precision |
| S23a | 38 | 24 | 1.5 | 375 | 313 | COMPAS linked a score to later records |
| S24 | 40 | 25 | 2 | 387 | 325 | False-positive rates differed at the cutoff |
| S26a | 42 | 26 | 1.5 | 403 | 337 | Same-decile outcomes were broadly similar |
| S28 | 45 | 27 | 1 | 420 | 349 | Rearrest is not offending |
| S29 | 46 | 28 | 1 | 431 | 360 | Base rate counts the whole group |
| S32a | 49 | 29 | 2 | 444 | 372 | The new score buckets are calibrated |
| S32b | 50 | 30 | 2 | 459 | 383 | Equal precision leaves unequal errors |
| S30 | 47 | 31 | 2 | 470 | 394 | These three rate matches have conditions |
| S82 | 51 | 32 | 1 | 487 | 407 | Equal base rates can permit the match |
| S34 | 53 | 33 | 1 | 499 | 419 | Choose the harm before the rate |
| S36 | 55 | 34 | 1 | 512 | 430 | Change the object you can control |
| S37 | 56 | 35 | 1.5 | 549 | 446 | Weight changes influence, not the label |
| S38a | new | 36 | 1 | 612 | 460 | The unweighted table has different label rates |
| S38b | new | 37 | 1.5 | 639 | 474 | Weighted mass balances this training table |
| S40a | 60 | 38 | 1.5 | 670 | 488 | A constraint changes the training costs |
| S40b | 61 | 39 | 1.5 | 702 | 502 | Violations guide the next fit |
| S75 | 62 | 40 | 1.5 | 735 | 515 | Opposite gaps can cancel in expectation |
| S83 | 63 | 41 | 1 | 768 | 528 | Same-direction gaps cannot cancel |
| S42 | 67 | 42 | 2 | 807 | 541 | Thresholds change decisions, not scores |
| S43b | 69 | 43 | 1.5 | 825 | 555 | One modeled objective has different costs |
| S45 | 73 | 44 | 1 | 834 | 568 | Parity does not validate the label |
| S85 | new | 45 | 1.5 | 870 | 581 | A 2026 audit tests decision stability |
| S86 | new | 46 | 1.5 | 904 | 595 | Hold the task facts fixed |
| S87 | new | 47 | 1.5 | 943 | 608 | Count only the eligible paired cases |
| S88 | new | 48 | 2 | 976 | 622 | Measured flip gaps grew with explicit cues |
| S89 | new | 49 | 1 | 986 | 637 | This equality test does not settle equity |
| S90 | new | 50 | 1 | 1013 | 649 | An empty denominator is not fairness |
| S54a | 84 | 51 | 1 | 1046 | 663 | Fix the target before celebrating parity |
| S54b | 85 | 52 | 1.5 | 1074 | 675 | A simulation changed who was selected |
| S91 | new | 53 | 1.5 | 1084 | 689 | Forty seats require an explicit goal |
| S92 | new | 54 | 1.5 | 1115 | 703 | The missed-opportunity gap is measurable here |
| S93 | new | 55 | 2.5 | 1138 | 716 | The chosen constraint changes the winner |
| S94 | new | 56 | 2 | 1178 | 732 | Pilot parity did not equal completion |
| S95 | new | 57 | 1 | 1204 | 745 | Hold rollout until the evidence fits the goal |
| S56 | 87 | 58 | 0.5 | 1234 | 757 | Choose the goal. |

Minutes sum: 80.0. Block sums are P1 11.5, P2 18.5, P3 15, P4 15, P5 8.5 and P6 11.5, as in the plan.

Main retired (44): S02 (old p2), S03 (p3), S51a (p5), S78 (p6), S05 (p9), S07 (p11), S09 (p13), S11 (p15), S79 (p23), S80 (p27), S17a (p28), S17b (p29), S20b (p34), S21a (p35), S21b (p36), S22 (p37), S23b (p39), S25 (p41), S26b (p43), S27 (p44), S31 (p48), S33 (p52), S35 (p54), S38 (p57), S39a (p58), S39b (p59), S84 (p64), S41a (p65), S41b (p66), S43a (p68), S76 (p70), S44a (p71), S44b (p72), S46 (p74), S47 (p75), S48 (p76), S49a (p77), S49b (p78), S50a (p79), S50b (p80), S51b (p81), S52 (p82), S53 (p83), S55 (p86). Each note article was retired with its frame. Content moved where the plan's migration map sends it.

Splits: S47 → S47a/S47b and S38 → S38a/S38b (the baseline S47 and S38 frames are retired). New: S85–S95. Moved out of baseline order, per the plan sequence: S08 (old p12 → p3), S10 (p14 → p6) and S30 (p47 → p31).

### Tech (18 frames)

| ID | old p | new p | line | title |
|---|---|---|---|---|
| S57 | 1 | 1 | 60 | Fairness: optional formal tools |
| S58 | 2 | 2 | 88 | One numerator answers different questions |
| S60 | 4 | 3 | 112 | Four rates have four conditioning sets |
| S61a | 5 | 4 | 128 | Decision criteria match different rates |
| S61b | 6 | 5 | 143 | Calibration conditions on the score |
| S64 | 9 | 6 | 164 | Precision averages selected calibrated scores |
| S66a | 11 | 7 | 182 | Base rate links precision and errors |
| S66b | 12 | 8 | 195 | Three equal rates constrain base rates |
| S67a | 13 | 9 | 211 | Score balance is a different theorem |
| S67b | 14 | 10 | 226 | Common class means expose the exception |
| S68a | 15 | 11 | 239 | The new population has equal precision |
| S68b | 16 | 12 | 255 | Equal precision does not match errors |
| S70a | 18 | 13 | 268 | Reweighing needs observed support |
| S70b | 19 | 14 | 294 | The weights preserve total mass |
| S71a | 20 | 15 | 310 | Constraint violations become costs |
| S71b | 21 | 16 | 322 | Average play combines candidate decisions |
| S72 | 22 | 17 | 351 | Postprocessing chooses an attainable point |
| S73 | 23 | 18 | 389 | Conditions travel with the comparison (closer, `big-word`) |

Tech retired (5): S59 (old p3), S62 (p7), S63 (p8), S65 (p10), S69 (p17). No reordering.

## Deviations from the plan

- **S56 heading**: the h2 is "Choose the goal." and the sub-line is "Check the denominator and the tradeoff.". This follows the S56 Must. The Stage-3 table heading "Name the goal and denominator" was a mismatch, resolved by plan-v2: the heading stays and only the checker's stale S56 expected title changed (`af5636e`).
- **Note math placement**: the S66a group-A check is in note S30, not S24. S24 is the COMPAS slide, and the S30 specification routes the formal identity to tech S66a/S66b. S24 carries the tech pointer only. The S60 positivity condition appears once, in note S12a, where Y, D and the group are defined; it is not repeated in S12b–S16.
- **Design-pass layout changes (DESIGN_SYSTEM authority)**: the tables on tech S68a and S70b were transposed. The cells and numbers are identical. Details are under Design pass.
- **Note layers**: checked with lint, `check.py` and the 430 px narrow-overflow script. No separate desktop visual read of every note layer is recorded. The plan's acceptance section asks for one.

## Design pass (`caa9d23`)

No facts, numbers, claims, sources or wording were changed. There were no splits. Counts, IDs, counters and the note are unchanged.

- **F08 (label/key size)**:
  - main `.m12x-marklab` 1.35 → 1.55rem;
  - main `.m12x-key` and `.m12x-key p` lose their 1.4rem override and inherit the canonical 1.55rem;
  - tech `.m12y-key span` 1.3 → 1.55rem.
- **F09 (rhythm)**:
  - main `.m12x-key` loses its line-height 1.38 override;
  - main `.m12y-math p` margin 4px → 0.55em;
  - tech `.ta-algo ol li` loses its line-height 1.45 override;
  - tech `.m12y-tbl th`/`td` vertical padding 10/9 → 14px, the canonical value.
- **F10 (essential SVG text ≥ 25px rendered)**:
  - Main SVG text below 25 raised to 25 (viewBox 1080 rendered at 1080) on S74, S08, S04b, S06, S10, S12a, S12b, S13a–d, S18, S19a, S19b, S20a, S23a, S28, S30, S32a, S32b, S34, S36, S37, S38a, S38b, S75, S82, S83, S45, S54a, S85–S87 and S89–S95.
  - Tech S58, S71b and S70a: 21/23/24 → 25.
  - Tech S72: γa(D), γa(1−D), "shared point", FPR, TPR and the corner labels "(0,0)"/"(1,1)" → fs 32 (×0.782 = 25px). The corner labels were repositioned.
- **F10 follow-ups (clipping/spacing)**:
  - Main S20a: caption "benchmark categories, not all identities" moved down to clear the tile grid.
  - Main S90: viewBox height 290 → 300, so the lower box stroke is no longer clipped.
  - Tech S70a: "group A/B" row labels moved right, so the bold label no longer runs off the left edge.
- **F09 follow-up (tables)**: with the 14px padding, tech S68a and S70b collided with the cite. Both tables were transposed:
  - S68a: header plus People / Positive / Negative × 4 group-bucket columns. Content bottom 680 → 600px.
  - S70b: header plus Observed / Weight / Weighted mass × 4 cells + Total. Content bottom 699 → 584px.
  - Supporting CSS in the `m12y` block: `th.m12y-n` right-aligned; `th .katex` without text-transform, so group *a* is not uppercased; `td.m12y-tot` bold with a left rule.
- **F12 (title slides)**: main S01 and tech S57 lose `spacer-lg` and the inline 1.8rem; `margin-top:36px` is used instead.
- **Left below 24.8px on purpose**:
  - Axis tick numerals: main S14, S15, S16, S29, S81 (fs 21) and S83 (24.1px). They are secondary, because every bar carries its own value or key.
  - Subscripts: h₁/h₂ on main S75 and S83 (20–20.7px); the "a" in γa on tech S72 (13px). The base glyphs are ≥ 25px.
  - The "?" marks in the unknown-outcome icons on main S12b (fs 21). They repeat the 25px key "outcome never observed".
  - Tech S68a and S70b `.m12y-tbl th` at 1.3rem (20.8px). This is the uppercase table-header treatment, above the canonical deck.css 1.2rem.
  - Canonical chrome: S01 `.pill` 16px, `.cite` 13.6px, brand footer 11.5px. Canonical heading leading.

## Plan issues (questions for slides-review)

1. **S56 heading** — resolved by plan-v2. The Stage-3 table said "Name the goal and denominator"; the S56 Must prescribed "Choose the goal. Check the denominator and the tradeoff." plan-v2 keeps the Must. The checker's stale expected title was fixed in `af5636e`; no deck change.
2. **E03 star colour.** E03 (evidence.md line 22) describes a "black optimum star" in Hardt Fig. 2 (middle). The source PDF and the committed crop `hardt-eo-region.png` show a red star, and the S42 key reads "Red star". Please correct E03 or confirm.
3. **Note-layer visual check.** See Deviations. Please say whether the narrow-430 script plus lint satisfy the note-layer inspection, or whether a desktop render of every note layer is required for review.

## Unsourced facts found (flagged, not corrected)

- Note S36 (`lec12-fairness-note.html:434`), Explanation: "A hospital that buys a vendor score may only control the threshold". This is an instructor hypothetical with no source and no explicit "illustrative" label. Please confirm it may stay as an illustration, or ask for a label or its removal.
- The invented numbers on S37, S38a/b, S75, S83, S87, S90 and S91–S95 come from `fixtures.json` (E10/E11) and are labelled fictional/illustrative.
- Packages X and Y added no other unsourced claims.

## Assets (`courses/trustworthy-ai/figs/lec12-refresh/`, sha256)

| file | sha256 | origin |
|---|---|---|
| SOURCES.md | e17327f8e1a581ee538a43c24a9694e026f5246d770fdd6b2b1a87a8e9d472ce | X; crop manifest |
| care-simulation.svg | 094abb11ccf75c3c791dfd0c300aa8a26877ee243b6b56c2e1be71e818518455 | generated |
| compas-decile.png | f21c0f46120db0a7adf7b48cbc4e2b5d0d8b216c52fab7795a1cb613b5ee09ac | X crop |
| compas-fpr.png | 9e14dfcece251e1165105e48de5fc2ae28b62e1cabf41cfe206203ff7d774804 | X crop |
| fairstress-gap.svg | f19faef6f6dc0ae7544325747f9be27fac6c5745ff02898c96219410489adffa | generated |
| fico-profit.svg | 43c072da633f0c3877392b3e758b2b58c92b0dbf61e604ccf6a9899374357462 | generated |
| fixtures.json | 96fc5efd7f8f0059b54b1bc0bfb1344ecbebef99f2e09ea71dcd21f47c6c6920 | X (E10/E11) |
| gender-overall.svg | 1069cf010f48ae01a70c71111bf61a10865a711cac4479cb6580d065827fb288 | generated |
| gender-subgroups.svg | 85f9fbf086e5255f95ae8d2a39c99581f3dc01346369289cbf23e2852cff4418 | generated |
| generate.py | df493dd76557551779285495327ee59feb6a29156fab2baf400646dd884a270b | X |
| hardt-eo-region.png | ec85d524ee1e57c9d9b240cdb6051147d54251d429e4c10164f9fccf60463088 | X crop |
| obermeyer-fig1a.png | 360eb28f78d9ac8afb58749b2ba7e4c484b2d885096940f28acc44d37daff847 | X crop |
| published-data.json | 29c57cf2b7a26f666dd32351cf8b185b1455672f211d506a3ff0136a87d0d7f8 | X |
| `../../checks/check-lec12-refresh.py` | f09ad496ba435380a1be1d182a93118846f25916edbe1c48a55597186f86cb2d | X |

Provenance (full rows in SOURCES.md):
- **Obermeyer et al.**, Science 2019, Fig. 1A, p. 3 (PDF 740adde8…f33c). Unaltered crop.
- **Chouldechova**, Big Data 2017, Fig. 1(c) and 1(a), p. 6 (PDF 3a49afdc…b2b2). Unaltered crops. The cutoff highlight on S24 is an HTML overlay.
- **Hardt, Price and Srebro**, NeurIPS 2016 v1, Fig. 2 middle panel, p. 9 (PDF e92b4f57…01b8). Unaltered crop.
- **Gender Shades**: Table 4, Microsoft row (PDF e9e6d944…7fa). Redrawn as gender-overall and gender-subgroups.
- **FairStress**: Table 17 (PDF 548da1ef…fe38). Redrawn as fairstress-gap.
- **FICO profit and care simulation**: generated from `published-data.json`.
- **Tech sources**: Hardt 2016 §2, Defs. 2.1–2.2, Def. 4.1, Prop. 4.4; Chouldechova 2017 §§2.1–2.3, Eq. (2.6); Kleinberg et al. ITCS 2017 Thm 1.1, §2; Kamiran and Calders KAIS 2012 §5.2, Alg. 3; Agarwal et al. ICML 2018 §§2–3, Alg. 1, Thm 1. Instructor-built counts are labelled illustrative.

Reproduce: run `generate.py` from a scratch directory. It reproduces all five SVGs byte-identically. It has no `--check` option, and the plan does not require one.

## Checks

- `lint-deck.py`: `ok` for main, note and tech.
- `tai-batch/check.py` (main, note): `main==note True`, 58/58, minutes 80.0, dup ids `[]`.
- `checks/check-lec12-refresh.py`: 92/92 checks passed at `af5636e` (91/92 at `caa9d23`; the S56 FAIL is resolved by plan-v2). Block minutes P1–P6 pass.
- Main/note h2 parity: 58/58 identical.
- note-narrow at 430 px: 0 unclipped overflows.
- find-wordy and find-dense flag the following. These are review prompts only, and all of these pages render cleanly:
  - main figure `aria-label`s of 83–97 words (S19a, S19b, S32a type);
  - tech `<p>` of 16–24 words;
  - tech frames of 83–104 words.
- Renders: all 58 main + 18 tech pages rendered at -r 60 and inspected after the design pass; no overflow/overlap found.

## Parent shared-surface handoff (proposal only)

This child did not edit any shared surface:
- root `OUTLINE.md`;
- `courses/trustworthy-ai/OUTLINE.md`;
- other lectures' files;
- the historical companions;
- the old figure directories.

The lines below are current (baseline = worktree; those files are unchanged).

**Final counts:** 58 main / 58 note / 18 tech, 80.0 min. These match the plan targets, so the plan's proposed texts apply with no count change.

**1. Root `OUTLINE.md:37` (Trustworthy AI course summary).** Merge only this L12 clause, per the plan. The sentence "Lectures 03–14 … remain the unrevised baseline until revised" is the parent's to adjust for L12. No sibling status is asserted.
> Lecture 12, `lec12-fairness.html`: Fairness objectives, comparison populations, four denominators, calibrated-score/decision distinctions, qualified tradeoffs and what mitigation can change; a bounded 2026 paired-decision audit and a completed fictional workplace allocation. Mixed-background graduate working students; concept-first; 80 minutes; 58 main / 58 paired notes / 18 optional tech. Motivation-first and one brief ending. Historical fairness companions stay optional archival.

The root has no other lec12 pointer. The `lecNNtech.html` row at root `:197` ("15 supplements") is unchanged.

**2. Course `OUTLINE.md:51` (lecture table row).** Replace with:
> `| 12 | `lec12-fairness.html` | Fairness: goals, denominators, tradeoffs and evidence for allocation | refreshed 2026-12-27; 58 main / 58 paired notes, 80 minutes, 18 optional tech; mixed-background graduate working students; concept-first; motivation-first and one brief ending. |`

**3. Course `OUTLINE.md:61` (ID convention, lec12 clause).** Replace "lec12 uses `S01–S84` (S04, S12, S77 retired) with lettered splits such as `S39a/S39b`" with:
> lec12 (refresh 2026-12-27) keeps baseline IDs and adds S85–S95; splits S04a/b, S12a/b, S13a–d, S19a/b, S32a/b, S38a/b, S47a/b, S54a/b; 44 baseline main IDs retired (list in job record); ID order is not page order (S74 at p.2, S08 at p.3, S30 after S32b, S56 closes). lec12tech keeps S57–S73 with suffixes; S59, S62, S63, S65, S69 retired.

**4. Course `OUTLINE.md:86` (tech index row).** Replace with:
> `| `lec12tech.html` | Fairness | Supported conditional rates, calibration versus selected precision, conditional-rate identity, distinct score-balance theorem, reweighing support, constrained mixtures and postprocessing | refreshed 2026-12-27; 18 optional frames; no new ID-only commit; zero core minutes. |`

**5. Course `OUTLINE.md:121` (figure note, lec12 clause).** Replace "`lec12` (2026-10, revised 2026-11): 26 cited crops, new ones in `figs/lec12-visual-motivation/` and `figs/lec12-plot-interpretation/` …" with:
> `lec12` (refresh 2026-12-27): `figs/lec12-refresh/` — four unaltered source-panel crops (Obermeyer Fig. 1A; Chouldechova Fig. 1(c), 1(a); Hardt Fig. 2 middle) and five deterministic bar figures from `published-data.json` via `generate.py`; sources, commands and hashes in `SOURCES.md`. `figs/lec12-visual-motivation/` and `figs/lec12-plot-interpretation/` are no longer used by lec12 and stay for the archives.

The remainder of line 121, covering the former fairness decks, Bianchi and the lec14 Gender Shades table, is unchanged.

**6. Course `OUTLINE.md:553–628` (leaf section `## lec12-fairness.html`, up to the `## lec13-prompt-injection.html` heading at 630).** Replace the whole section, including the 2026-11 revision histories, the "Figures (26 cited figure crops)" list and the "Going further" description, with the plan's leaf text. The anchors are filled in below.

> ## lec12-fairness.html
>
> **Topic/audience:** Fairness as an engineering choice about goals, populations, denominators and tradeoffs. Mixed-background graduate working students, concept-first English, 80 minutes; no compulsory activities. Title leads directly to motivation. Formal derivations remain optional in `lec12tech.html`.
>
> **Argument:** A good prediction does not validate its label or allocation goal. Choose the comparison and denominator, state precise incompatibility conditions, identify what a mitigation changes, and distinguish an audit result from a broad fairness verdict.
>
> **Sections/counts:** 58 main frames / 58 paired notes / 80 minutes, 18 optional tech.
>
> | Block | Pages | Min | IDs | Main start | Note start |
> |---|---|---|---|---|---|
> | Goal, proxy and comparison population | 1–10 | 11.5 | S01–S47b | `:70` (S01) | `:34` |
> | Four denominators and calibrated scores | 11–23 | 18.5 | S12a–S81 | `:193` (S12a) | `:153` |
> | Historical audit and exact tradeoff | 24–33 | 15 | S23a–S34 | `:375` (S23a) | `:313` |
> | What mitigation can change | 34–44 | 15 | S36–S45 | `:512` (S36) | `:430` |
> | A bounded 2026 paired-decision audit | 45–50 | 8.5 | S85–S90 | `:870` (S85) | `:581` |
> | Target repair and completed workplace decision | 51–58 | 11.5 | S54a–S56 | `:1046` (S54a) | `:663` |
>
> **Key sources and scope:** Obermeyer et al., Science 2019, Figure 1A and counterfactual selection-share simulation; Hardt et al., NeurIPS 2016 v1, criteria/attainable-region schematic and one FICO modeled-utility setting; Chouldechova 2017 v1, historical COMPAS panels and conditional-rate identity; Kleinberg et al., ITCS 2017 v2 exact score-balance theorem optional; Kamiran/Calders 2012 reweighing; Agarwal et al., ICML 2018 reductions; Gender Shades 2018 Microsoft Table 4 intersectional errors, assessed 2017; FairStress 2026 technical report, Table 17 conditional mean flip gap, source hash/version documented. No retained present-tense legal snapshot or current-vendor ranking.
>
> **Figures:** four exact source-panel crops and five deterministic table/text-derived bar figures under `figs/lec12-refresh/`; sources/commands/hashes in `SOURCES.md`. Synthetic finite populations and complete workplace case are explicitly illustrative; numerical inputs/checks are lecture-local (`checks/check-lec12-refresh.py`). Old figure directories remain unchanged for archives.
>
> **Notes:** one article per actual main ID, actual title parity, frame/cumulative times (`Block · X min · elapsed Y min`), Message→Explanation→Details/source links; header pacing table P1–P6. Missing outcomes, denominator conditions, model/date/population scope and no-causal/no-universal-verdict limits are carried through every layer. Note→tech pointers are page-numbered. Unselected historical note-only branches are retired from active notes.
>
> **Tech:** 18 optional frames, stable IDs S57 `:60`, S58 `:88`, S60 `:112`, S61a `:128`, S61b `:143`, S64 `:164`, S66a `:182`, S66b `:195`, S67a `:211`, S67b `:226`, S68a `:239`, S68b `:255`, S70a `:268`, S70b `:294`, S71a `:310`, S71b `:322`, S72 `:351`, S73 `:389` (closer). Retire dividers S59/S65/S69 and individual/counterfactual branches S62/S63; existing suffix IDs preserved. No ID-only commit. Formal rates/calibration, identity, score-balance theorem, worked counts and three mitigation objects remain optional.
>
> **Migration:** main S47→S47a/b and S38→S38a/b; new S85–S95; all other old IDs retained or explicitly retired in the job map (`log/2026-12-27-trustworthy-ai-lec12-fairness/`). Every excluded original remains in the immutable course archive and exact baseline. The six historical fairness backup main/note/tech files remain optional archival with old lecture numbering explicitly historical.

**7. External semantic destinations.**

| Topic | ID | Page |
|---|---|---|
| fairness-specific calibration | S18, S81 | p.20, p.23 |
| four denominators | S13a–S13d | pp.13–16 |
| objective/proxy mismatch | S08, S04a, S04b | p.3, pp.4–5 |
| qualified rate tradeoff | S30 | p.31 |
| label limits | S28, S45 | p.27, p.44 |
| conditional robustness-audit scope | S85–S90 | pp.45–50 |
| complete allocation decision | S91–S95 | pp.53–57 |

The deck contains no references to L06/L07/L08/L14 by lecture number or page.

**8. External references (not edited).**

| file:line | current | proposed |
|---|---|---|
| courses/trustworthy-ai/lec14-agentic-threats-note.html:1195 | "fairness (Lecture 12)" | no change (topic name only) |
| courses/trustworthy-ai/figs/lec12-visual-motivation/criteria_examples.py:2–9, calibrated_errors.py:2, reductions_mix.py:2, 24, reweighing.py:2, p56_plot_values_audits.py:2, 6; figs/lec12-plot-interpretation/crops.sh:2 | docstrings naming lec12 slides as paste targets | no change (plan: old figure directories untouched). These scripts no longer describe the deck: their targets are retired (S21a/b, S33, S38, S47, S48) or rebuilt with new content (S29, S32a, S32b, S37, S75, S82, S83). The leaf text in item 6 marks the folders as archive-only. |
| six historical fairness companions (`backup-fairness-*`) | archival, old lecture numbering | no change (plan) |

No other lecture, talk, or root/course OUTLINE row points to lec12 pages or IDs.
