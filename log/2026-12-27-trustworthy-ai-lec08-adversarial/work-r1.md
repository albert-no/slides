# work-r1 — 2026-12-27-trustworthy-ai-lec08-adversarial

## Branch and commits

- Branch `2026-12-27-trustworthy-ai-lec08-adversarial`, from `f781750171f2b76f57b30e35db03f61e558236ec`.
- ID-only commit: `5ea0bcc` (lec08tech S01–S24 on baseline p1–24; the diff changes `data-slide-id` attributes only; main/note IDs already existed). This is the SHA that `job.md` lists as pending.
- Record copy `ca9dd17` (job, requests, evidence, plan-v1). Content `68d54ad` (refresh to plan-v1). Design pass `0830797` (F08–F10, F12). This report is the head commit named in the pointer.
- Content diff without ID noise: `git diff 5ea0bcc <head> -- courses/`.

## Packages

The plan's six packages were built by two workers plus integration. The package boundaries changed; the content follows the plan.

- **X (P1+P2, plus P6 assets and checker; `.m8x-`)**: main/note S01, S04, S05, S06, S10, S13, S14, S18, S07, S08, S102, S103 (P1) and S20, S24, S29, S36, S41, S42, S43, S44, S45, S46, S52 (P2). Built `figs/lec08-adversarial/` `source-data.json`, `generate-figures.py`, `SOURCES.md`, `p1-suppression-relative.svg`, `p4-certified-radius.svg` (P6-owned in the plan), `p1-geirhos-fig4.png` (P1) and `checks/check-lec08-adversarial.py` (P6-owned in the plan).
- **Y (P3+P4+P5, plus tech; `.m8y-`)**: main/note S54, S55, S56, S61, S63, S64, S65, S70, S71, S73, S74, S75, S72, S77, S79 (P3); S80, S81, S82, S83, S84, S90, S97 (P4); S104, S105, S106, S107, S100 (P5). Rebuilt the 13 retained tech frames (P6-owned in the plan). Built `figs/lec08-adversarial/p3-robustbench-fig2-middle.png` (P3).
- **Integration (remaining P6 work)**: main and note spliced by `data-slide-id` in plan order; package `<style data-pkg>` blocks hoisted to the head (no unscoped selectors, no cross-prefix collisions, no duplicate ids); orphan baseline CSS removed (main: `.def-card*`, `.tm*`, `.pgd-algo*`, `td.num/th.num`, `th{}`, `.ovl*`; tech: `.def-card*`, `.demo-card*`, `.ta-algo*`); 11 tech frames and the "SECTION 02" comment retired; counters `1 / 50` and `1 / 13`; `active` on S01 only in both decks; note header (h1, intro, pacing table) rewritten; "(tech p. N)" added to the note→tech pointers; `SOURCES.md` entry for the RobustBench crop added.
- **Design pass**: see Deviations → Design pass.

## Slide mapping

### Main/note (50 frames, 50 articles)

Lines are slide-start lines (`<div class="slide" data-slide-id>` / `<article data-slide-id>`).

| ID | old p | new p | min | main line | note line | heading |
|---|---|---|---|---|---|---|
| S01 | 1 | 1 | 0.5 | 65 | 36 | Adversarial Robustness |
| S04 | 4 | 2 | 1.5 | 90 | 46 | Small Changes, Real Decisions |
| S05 | 5 | 3 | 2 | 126 | 57 | Accuracy Describes Tested Inputs |
| S06 | 6 | 4 | 1.5 | 163 | 68 | Changed Inputs, Changed Question |
| S10 | 10 | 5 | 1.5 | 203 | 80 | Robustness Needs a Scope |
| S13 | 13 | 6 | 2 | 237 | 92 | A Label Can Change |
| S14 | 14 | 7 | 1.5 | 269 | 103 | Input, Rule, Outcome |
| S18 | 18 | 8 | 1.5 | 296 | 114 | Selection Changes the Test |
| S07 | 7 | 9 | 2 | 324 | 126 | Different Cues, Same Picture |
| S08 | 8 | 10 | 2 | 358 | 136 | These CNNs Favored Texture Choices |
| S102 | new | 11 | 2 | 380 | 147 | A Different Test Suppresses Cues |
| S103 | new | 12 | 2 | 412 | 158 | Local-Shape Suppression Hurt More Here |
| S20 | 20 | 13 | 1.5 | 422 | 169 | Training Leaves Gaps |
| S24 | 24 | 14 | 1.5 | 449 | 179 | Small Contributions Can Add |
| S29 | 29 | 15 | 1.5 | 466 | 191 | Useful Features Need Not Be Stable |
| S36 | 36 | 16 | 1.5 | 496 | 201 | One Failure, Several Explanations |
| S41 | 41 | 17 | 2 | 522 | 211 | Name the Test Conditions |
| S42 | 42 | 18 | 1.5 | 557 | 222 | A Budget Limits Change |
| S43 | 43 | 19 | 1.5 | 582 | 232 | Bound Every Coordinate |
| S44 | 44 | 20 | 1.5 | 610 | 243 | Bound Total Distance |
| S45 | 45 | 21 | 1 | 641 | 254 | Different Rulers, Different Claims |
| S46 | 46 | 22 | 1.5 | 666 | 264 | Access Shapes Evaluation |
| S52 | 52 | 23 | 1 | 693 | 275 | Define Failure Before Testing |
| S54 | 54 | 24 | 1.5 | 718 | 285 | Start With One Case |
| S55 | 55 | 25 | 1.5 | 739 | 294 | One Counterexample Refutes This Claim |
| S56 | 56 | 26 | 1.5 | 763 | 303 | A Search Can Miss Failures |
| S61 | 61 | 27 | 1.5 | 792 | 312 | Weak Tests Can Look Reassuring |
| S63 | 63 | 28 | 1.5 | 816 | 322 | The Desired Property Covers the Set |
| S64 | 64 | 29 | 2 | 843 | 331 | Train for Difficult Variants |
| S65 | 65 | 30 | 1.5 | 870 | 340 | Report Utility Beside Robustness |
| S70 | 70 | 31 | 1.5 | 894 | 349 | Validate the Evaluation |
| S71 | 71 | 32 | 1.5 | 922 | 358 | Standardization Helps Comparison |
| S73 | 73 | 33 | 1.5 | 948 | 367 | A Benchmark Is a Contract |
| S74 | 74 | 34 | 1.5 | 977 | 376 | Count Correct Tested Survivors |
| S75 | 75 | 35 | 2 | 1098 | 385 | Seventy-Two Is a Test Result |
| S72 | 72 | 36 | 2 | 1219 | 394 | Re-Evaluation Lowered Many Scores |
| S77 | 77 | 37 | 1.5 | 1235 | 404 | Not Found Does Not Mean Absent |
| S79 | 79 | 38 | 1.5 | 1259 | 413 | One Ruler Is Not Every Ruler |
| S80 | 80 | 39 | 1.5 | 1287 | 422 | Tests and Certificates Differ |
| S81 | 81 | 40 | 2 | 1315 | 431 | A Certificate Has a Boundary |
| S82 | 82 | 41 | 1.5 | 1339 | 440 | Vote Over Noisy Inputs |
| S83 | 83 | 42 | 1.5 | 1373 | 449 | Estimation Adds Uncertainty |
| S84 | 84 | 43 | 2 | 1402 | 458 | Larger Certified Radii Cover Fewer Cases Here |
| S90 | 90 | 44 | 1.5 | 1418 | 468 | Ordinary Shifts Need Their Own Tests |
| S97 | 97 | 45 | 1 | 1437 | 477 | Language Changes Need Validity Checks |
| S104 | new | 46 | 2 | 1464 | 486 | The Router Failed a Declared Test |
| S105 | new | 47 | 2 | 1489 | 495 | Route Uncertain Cases for Review |
| S106 | new | 48 | 2 | 1520 | 504 | A Changed Pipeline Needs Rechecking |
| S107 | new | 49 | 2 | 1546 | 513 | Evidence Supports a Bounded Pilot |
| S100 | 100 | 50 | 1 | 1570 | 522 | Trust the Stated Test, Not the Adjective |

Minutes sum: 80.0. IDs, order, titles and minutes equal the plan Stage 3 table; package minutes P1 20, P2 16, P3 24, P4 11, P5 9.

Main/note retired (57): S02 (old p2), S03 (p3), S09 (p9), S11 (p11), S12 (p12), S15 (p15), S16 (p16), S17 (p17), S19 (p19), S21 (p21), S22 (p22), S23 (p23), S25 (p25), S26 (p26), S27 (p27), S28 (p28), S30 (p30), S31 (p31), S32 (p32), S33 (p33), S34 (p34), S35 (p35), S37 (p37), S38 (p38), S39 (p39), S40 (p40), S47 (p47), S48 (p48), S49 (p49), S50 (p50), S51 (p51), S53 (p53), S57 (p57), S58 (p58), S59 (p59), S60 (p60), S62 (p62), S66 (p66), S67 (p67), S68 (p68), S69 (p69), S76 (p76), S78 (p78), S85 (p85), S86 (p86), S87 (p87), S88 (p88), S89 (p89), S91 (p91), S92 (p92), S93 (p93), S94 (p94), S95 (p95), S96 (p96), S98 (p98), S99 (p99), S101 (p101).

Kept 44, new 6 (S102, S103, S104–S107), no splits, no merges. Reordered: S07/S08 now follow S18; S72 now follows S75. Most kept IDs carry rebuilt content under the plan titles.

### Tech (13 frames)

Old pages refer to the ID-only commit `5ea0bcc` (baseline p1–24 = S01–S24).

| ID | old p | new p | line | title |
|---|---|---|---|---|
| S01 | 1 | 1 | 33 | Allowed Sets, Tests and Certificates |
| S02 | 2 | 2 | 45 | Seventy-Two Survivors Are Not a Certificate |
| S03 | 3 | 3 | 72 | Correctness Is the Event |
| S04 | 4 | 4 | 97 | An Allowed Set Needs Units |
| S05 | 5 | 5 | 124 | Empirical Survivors Bound Robust Accuracy |
| S08 | 8 | 6 | 150 | Scores Aggregate Contributions |
| S14 | 14 | 7 | 179 | A Defensive Robust Objective |
| S17 | 17 | 8 | 203 | Three Kinds of Claim |
| S18 | 18 | 9 | 229 | Smoothing Defines a New Classifier |
| S19 | 19 | 10 | 258 | The Radius Is Conditional |
| S21 | 21 | 11 | 286 | Sampling Requires Confidence |
| S22 | 22 | 12 | 312 | Read a Radius Carefully |
| S24 | 24 | 13 | 339 | (closer, big-word "Scoped"; sub-line "A scoped guarantee, not universal safety: one classifier, one input, one norm.") |

Tech retired (11): S06 (old p6), S07 (p7), S09 (p9), S10 (p10), S11 (p11), S12 (p12), S13 (p13), S15 (p15), S16 (p16), S20 (p20), S23 (p23). Retained IDs and target pages equal the plan's tech table; no retired ID reused.

## Deviations from the plan

- **Package boundaries.** Six plan packages were run as two workers (X, Y) plus integration. P6's generator, data, generated SVGs and checker were built by X; P6's tech frames by Y. Each file had one writer; content and file paths are as planned.
- **Tech S24** is a big-word closer ("Scoped") with the plan title carried in the sub-line, not an h2 title.
- **Tech S01** keeps "Lecture 08 · Technical Supplement" as the pill; the h1 is "Allowed Sets, Tests and Certificates" (the plan's exhibit wording).
- **Note→tech pointers cover tech S03, S04, S05, S08 and S14 only** (14 pointers, each with "(tech p. N)"). The plan's tech table names note destinations for S01 (main S01), S02 (S75, S80), S17 (S80), S18 (S82), S19 (S81), S21 (S83), S22 (S84) and S24 (S100); those articles have no tech pointer. See Plan issues 6.
- **Note header** (h1, intro, pacing table, audience line) rewritten for 50 entries and 80 minutes; the stale core-route paragraph removed. Scaffold, not content; please confirm.
- **S44** shows "Length squared: 0.03² + 0.04² = 0.05²" on the slide because the `\sqrt` radical lost its hook in the headless-Chrome PDF; the note keeps the `\sqrt` form. Same numbers.
- **S08** keeps the Geirhos Fig. 4 crop unrepainted and adds an external body-size key beside it (see Plan issues 1).
- **Checker** (`checks/check-lec08-adversarial.py`): the S24 digit test strips the cite div before testing for numbers in the symbolic ledger.

### Design pass (`0830797`; F08, F09, F10, F12)

No facts, numbers, qualifiers or sources changed. Visible-text differences against `68d54ad` are letter case (listed below) and one line break (S72). No splits; counters stay 1/50 and 1/13; the note is unchanged.

- **F08 (body type) / F09 (rhythm).** Main `.m8x-led-lab` 1.25 → 1.55rem; `.m8x-led-mid` 1.4 → 1.55rem, line-height 1.5 (S14 ledger); `.m8x-keylist li` gap 8px → 0.55em; `.m8x-geo p` margin 12px → 0.55em (S43, S44, S45). Main and tech `.m8y-key` 1.3rem → 1.55rem, line-height 1.5, `.m8y-key p` gap → 0.55em.
- **F10 (SVG text).**
  - Main inline SVGs: every essential label raised to ≥ 25 at scale 1.000 (S01, S04, S05, S06, S10, S07, S41, S13, S14, S18, S102, S20, S29, S36, S42, S43, S44, S45, S46, S52, S54–S56, S61, S63–S65, S70, S71, S73–S75, S77, S79–S84, S90, S97, S104–S107). Small-caps letter-spacing 1.5 → 0.5. Labels changed from small caps to sentence case to fit: S06 "True category"; S10 "System / Allowed / Must hold / Failure / Outside this claim"; S07 "1 · Cue-conflict image / 2 · Who answers / 3 · What is counted"; S41 "Whole allowed family". S43/S44 "coord. 1" moved off the square/circle edge.
  - `p1-suppression-relative.svg` (S103): axis title and category labels 24 → 27 (25.3 px at 900 px display). `p4-certified-radius.svg` (S84): axis title, radius labels and the "same smoothed model" note → 30 (25.0 px at 800 px display). Generator updated; `--check` passes. Numeric y-axis ticks stay at 24 (22.5 / 20 px) as tick indices.
  - Tech S02, S03, S04, S08: labels 22–24 → 25. Tech S05: labels → 29 (25.5 px at 0.879 scale); "allowed set S(x)" moved off the ellipse edge. Tech S22: disc labels → 27 (25.6 px at 0.947 scale). Tech S04: "δ" moved back inside the viewBox.
  - Left as is: raster text in the S08 and S72 source crops (meaning carried by the body-size keys); `.cite` lines, footer, title pill.
- **F12 (title frames).** Main S01 and tech S01: `spacer-lg` and inline `font-size:1.8rem` removed; speaker line uses `margin-top:36px`; speaker, affiliation and course/date lines kept. Main S01 title-path label "ALLOWED CHANGES" 20 → 25.

## Plan issues

1. **S08 Geirhos crop.** The paper's axis text renders at about 12 px at the 468 px crop height, below the floor. An external key at body size carries the meaning; its swatch colours approximate the paper's markers. Accept the crop plus key, or require another treatment?
2. **S90 blur.** E10 puts blur outside the router's allowed family, so the blurred scan appears only as an ordinary-shift example (slide: a norm certificate does not cover blur; note: illustrative, not ImageNet-C). Please confirm this reading.
3. **S105 title.** "Route Uncertain Cases for Review" is the plan title, but the E08 routing criterion is low contrast, not model uncertainty. Please confirm or give a replacement title.
4. **L2 / Euclidean wording.** P2 (S43–S45) says "maximum-coordinate rule" and "Euclidean rule"; P4 (S81, S84) says "L2 radius"; tech S04 links them ("circle: L2"). No main slide or note sentence equates L2 with the Euclidean rule. Adding "(L2)" after "Euclidean rule" on S44/S45, or "Euclidean (L2)" on S81, is a terminology change and was not applied. Please decide.
5. **Added locators within plan sources (X).** RobustBench arXiv 2010.09670v3 §2 "Threat models", p. 3 (white-box statement; threat model as the set Δ of allowed perturbations; empirical evaluation as an upper bound on robust accuracy). Goodfellow et al. arXiv 1412.6572v3 abstract and §1 (contrast with nonlinearity/overfitting), §3 ("many infinitesimal changes … add up"). Please confirm these against evidence.md.
6. **Note→tech pointers** for tech S01, S02, S17, S18, S19, S21, S22, S24 (see Deviations). Are back-pointers in the named note articles required, or is the tech supplement's own discoverability enough?

## Unsourced facts found (removed, not replaced)

- Panda/gibbon "99.3%" figure (X). Removed.
- Croce & Hein claim in the old S46 note (X; not verifiable against E05). Removed.
- Old transfer recipe (X; also outside scope under E02/E09). Removed.
- Y found none. No new facts were added at integration or in the design pass.

Derived or illustrative values, labelled as such on the slides: tech S22 R ≈ 0.3204 (Cohen Thm 1 with illustrative σ = 0.25, p_A = 0.90; Φ⁻¹(0.90) ≈ 1.2816); fictional fixtures (100-case ledger, 72 survivors, router-v2, cameras A/B, two-coordinate geometry, symbolic score ledger), all in `source-data.json` → `fictional` and checked by the lecture checker.

## Assets (`courses/trustworthy-ai/figs/lec08-adversarial/`, sha256 at head)

| file | used on | sha256 | origin |
|---|---|---|---|
| p1-geirhos-fig4.png | S08 (p10) | 41409ee59d942a946da11a4eee3c5283e31b2bf01bc6caeb105b5ea749d8146e | X crop |
| p1-suppression-relative.svg | S103 (p12) | a9da3dff91f319925f6dd4a1a21f2b173f8d17609349c20ba46a6f516824db80 | generated; regenerated in design pass |
| p3-robustbench-fig2-middle.png | S72 (p36) | 34eb2d18e96bafb3df0dfe8b6a6cd58351cc5435683bfddb676970768bfd5e19 | Y crop |
| p4-certified-radius.svg | S84 (p43) | 60cf5426ff7570c6a1ea337ed31be4274eaa6f94967cbfc7e930dc675b152c72 | generated; regenerated in design pass |
| source-data.json | generator input | 8b279b4c219358a58ee618d432adef3c72c7e6057c13d6f16d61d198d463bb68 | X |
| generate-figures.py | generator | 5e97cafb92b7f6cc298a86bfd5e138c49a374ab68a68f2368048d3cab23c29cd | X; label sizes changed in design pass |
| SOURCES.md | provenance | 2e9fe26bc21738c042a2b6a5621468426ce6aaaa316012bfd442fab75226f37d | X; RobustBench entry added at integration |
| ../../checks/check-lec08-adversarial.py | lecture checker | 4cd16cdbd1be05e8bc43e60db9f785d4268f5a8a2ad26453f925c640511cd25f | X |

No shared asset was edited or deleted.

Provenance (full rows in SOURCES.md):
- **Geirhos et al.**, ICLR 2019, arXiv 1811.12231v3, §3.2 Fig. 4, PDF p. 6. PDF sha256 758c0fa1…ff2b56b8. Crop `pdftoppm -f 6 -l 6 -r 200 -x 725 -y 207 -W 617 -H 826 -png -singlefile` (poppler 22.12.0), 617×826; main plot, axes, icons and mean lines kept; caption and side bars omitted.
- **Burgert et al.**, NeurIPS 2025, Table 3, PDF p. 7. PDF sha256 a8548958…b258b4. Selected relative-accuracy cells: Humans local shape 0.763, texture 0.979; ResNet50-standard local shape 0.276, texture 0.795. Redrawn by `generate-figures.py`.
- **Croce et al.**, NeurIPS 2021 D&B, arXiv 2010.09670v3 (downloaded 2026-12-27), Fig. 2 middle panel, PDF p. 5, §3.1. PDF sha256 f1108a17…be1a4df. Crop `pdftoppm -f 5 -l 5 -r 600 -x 1990 -y 585 -W 1095 -H 725 -png -singlefile` (poppler 22.12.0), 1095×725, unmodified, legend kept.
- **Cohen, Rosenfeld, Kolter**, ICML 2019 (PMLR 97), Table 1, PDF p. 2: σ = 0.50, 37% at L2 radius 1.0, 19% at 2.0; setup §4, p. 7. PDF sha256 409715d2…de4551. Redrawn by `generate-figures.py`. Thm 1 and CERTIFY (§3.2.2) on S81–S83 and tech S18–S22.
- **Hendrycks & Dietterich**, ICLR 2019, arXiv 1903.12261v1, §§1, 3: cited on S06 and S90.
- **Madry et al.**, ICLR 2018, arXiv 1706.06083v4, §2 Eq. (2.1), pp. 3–4: tech S14; note S64.

Reproduce: from `figs/lec08-adversarial/`, `python3 -I generate-figures.py --check`; from the repo root, `python3 courses/trustworthy-ai/checks/check-lec08-adversarial.py [--selftest]`.

## Checks (run on head content `0830797`)

- `lint-deck.py`: `ok` for main, note and tech.
- `tai-batch check.py main note`: `main==note True`, 50/50 headings, minutes 80.0, no duplicate IDs.
- `check-lec08-adversarial.py`: "main frames 50 / target 50; note articles 50 / target 50; note minutes 80 / 80. OK: lec08 structure, fixtures, published cells, sources and paths". `--selftest` rejects all six mutations (scratch note-heading mismatch, changed fixture denominator, E04 cells mislabelled fictional, E06 cells mislabelled fictional, numbers in symbolic ledger, camera-B hold dropped).
- `generate-figures.py --check`: "generated SVGs match source-data.json".
- `note-narrow.sh` at 430 px: `n=0 unclipped overflows` (docScrollW 1185, same as baseline).
- find-wordy: main L1397 (S83, 16 words); tech L131 (S05, 18 words). find-dense: main L163 (S06), L203 (S10), L324 (S07), L358 (S08), L522 (S41), counts driven by SVG label text; tech none. Review prompts only.
- Render check: all 50 main + 13 tech pages rendered at -r 60 and inspected after the design pass; no overflow/overlap found. No type was shrunk.
- Camera-A-only pilot and camera-B hold are visible on S107 (p49) and stated in the S105–S107 notes; the checker asserts both.

## Parent shared-surface handoff (proposal only; the child did not edit any OUTLINE or cross-file reference)

Shared OUTLINEs, sibling notes and other cross-file references are parent-only. None of them changed on this branch. Line numbers below are from this branch, where those files are still at baseline.

**Final counts:** 50 main / 50 note / 13 tech; 80.0 min; 2 source crops + 2 charts redrawn from tables; checker `checks/check-lec08-adversarial.py`.

### Leaf section table (opening-line anchors, main / note)

| Section | Pages / first ID / opening title | Main line | Note line | Min |
|---|---|---|---|---|
| Motivation and cues | 1–12 / S01 / Adversarial Robustness | 65 | 36 | 20 |
| Definitions and threat model | 13–23 / S20 / Training Leaves Gaps | 422 | 169 | 16 |
| Evaluation | 24–38 / S54 / Start With One Case | 718 | 285 | 24 |
| Scope and certificates | 39–45 / S80 / Tests and Certificates Differ | 1287 | 422 | 11 |
| Worked decision and ending | 46–50 / S104 / The Router Failed a Declared Test | 1464 | 486 | 9 |

Pages, first IDs and minutes match the plan's section table. Block names follow the note pacing table; no divider slides.

### `courses/trustworthy-ai/OUTLINE.md` (leaf)

**L47, lecture index row → replace with:**
`| 8 | `lec08-adversarial.html` | Test-time robustness: allowed changes, honest evaluation, scoped certificates and a bounded deployment decision | **rebuilt 2026-12-27** (50 main / 50 note, 80 min, concept-first; 13 optional tech; original archived) |`

**L82, technical-supplement row → replace with:**
`| `lec08tech.html` | Wk 8 (adversarial robustness) | Allowed-set definitions; fixed-set clean/tested/robust accuracy distinction; symbolic additive score; defensive robust objective; smoothed classifier, conditional radius and confidence bounds | **refreshed 2026-12-27** (13 optional frames, outside the 80-minute core; no attack construction or solver recipes) |`

**L8–11, pacing clause:** remove Lecture 08 from "Lectures 03–14 … still the unrevised baseline" and add "Lecture 08 is refreshed (2026-12-27): 50 main frames, 50 paired notes, 80 minutes, 13 optional technical frames." Sibling statuses stay as the parent has them.

**L61, stable-ID paragraph → append:**
`lec08 (refresh 2026-12-27) keeps baseline main/note IDs for 44 slides, adds S102–S107 and retires 57; ID order is not page order (S07/S08 follow S18, S72 follows S75). lec08tech IDs S01–S24 were assigned on the baseline pages (ID-only commit); 13 are kept and 11 retired.`

**L118, figure-gallery bullet → replace with:**
`- L08: Geirhos2019 Fig. 4 cue-conflict chart; Burgert2025 Table 3 selected relative-accuracy bars; RobustBench2021 Fig. 2 middle historical evaluation; Cohen2019 Table 1 selected fixed-sigma bars. Exact handling and source locators: figs/lec08-adversarial/SOURCES.md. Fictional geometry/count illustrations are labelled separately.`

**L241–303, `## lec08-adversarial.html` through the line before `## lec09-poisoning.html` (L304) → replace the whole body with:**

```
## lec08-adversarial.html

**Topic:** Adversarial robustness for mixed-background working graduate students (80 minutes,
concept-first, no compulsory activities). Ordinary accuracy → specified test-time changes → cue
evidence and its 2025 re-examination → threat-model rules → empirical evaluation → scoped
certificates → fictional invoice-routing decision. No operational attack construction, current
leaderboard, poisoning/jailbreak/prompt-injection tutorial, opening contents or repeated ending.
Instructor notes follow Message → Explanation → Details/source URLs; optional `lec08tech.html`
contains definitions, a defensive objective and smoothing conditions. Rebuilt 2026-12-27
(50 main / 50 note / 13 tech); the 101/101/24 originals are archived in
`backup/2026-12-27-trustworthy-ai/`.

| Section | Slides | Location | Min | Opens with |
|---|---|---|---|---|
| Motivation and cues | 1–12 | `:65` | 20 | S01 Adversarial Robustness · cues S07 `:324`, S08 `:358`, S102 `:380`, S103 `:412` |
| Definitions and threat model | 13–23 | `:422` | 16 | S20 Training Leaves Gaps · threat model S41 `:522` · rulers S42–S45 `:557`–`:641` |
| Evaluation | 24–38 | `:718` | 24 | S54 Start With One Case · accuracy under test S74 `:977`, S75 `:1098` · re-evaluation S72 `:1219` · evidence bound S77 `:1235` |
| Scope and certificates | 39–45 | `:1287` | 11 | S80 Tests and Certificates Differ · certificate S81 `:1315` · radii S84 `:1402` · ordinary shifts S90 `:1418` |
| Worked decision and ending | 46–50 | `:1464` | 9 | S104 The Router Failed a Declared Test · pilot S107 `:1546` · ending S100 `:1570` |

**Key evidence:** Geirhos et al. ICLR 2019 Fig. 4, conditional cue choices (S08 `:358`, crop `:362`);
Burgert et al. NeurIPS 2025 Table 3, selected relative-accuracy cells (S103 `:412`, chart `:415`);
Croce et al. NeurIPS 2021 D&B Fig. 2 middle, historical evaluation (S72 `:1219`, crop `:1223`);
Cohen et al. ICML 2019 Table 1, σ = 0.50 rows (S84 `:1402`, chart `:1406`) and Theorem 1 (S81 `:1315`;
tech S19 `:258`); Hendrycks & Dietterich ICLR 2019, common-corruption distinction (S06 `:163`, S90 `:1418`).
Locators and crop commands: `figs/lec08-adversarial/SOURCES.md`. Lecture checker:
`checks/check-lec08-adversarial.py`.

**Figures:** `figs/lec08-adversarial/p1-geirhos-fig4.png` (crop), `p1-suppression-relative.svg`
and `p4-certified-radius.svg` (redrawn by `generate-figures.py` from `source-data.json`),
`p3-robustbench-fig2-middle.png` (crop). All other diagrams are inline SVG; fictional fixtures are
labelled on the slide.

**Note:** `lec08-adversarial-note.html` — one article per main ID, same order and title (50),
80 min total, Message → Explanation → Details with precise source links. Pacing table: 1–12 = 20,
13–23 = 16, 24–38 = 24, 39–45 = 11, 46–50 = 9.

**Tech:** `lec08tech.html` — 13 frames, optional, outside the 80 minutes: S01 title `:33`;
S02 72 survivors vs certificate `:45`; S03 correctness `:72`; S04 allowed set `:97`; S05 empirical
upper bound `:124`; S08 score illustration `:150`; S14 defensive objective `:179`; S17 three kinds
of claim `:203`; S18 smoothed classifier `:229`; S19 conditional radius `:258`; S21 confidence
bounds `:286`; S22 radius reading `:312`; S24 closer `:339`. Retired: S06, S07, S09–S13, S15, S16,
S20, S23. Algorithm recipes and stale scoreboard content intentionally retired; originals remain
archived.
```

Do not keep the old 101/101/24 or 90-minute descriptions, figure inventories, attack-method/physical/LLM bridges, scoreboards or audit paragraphs alongside this text.

**Unchanged in the leaf:** L62 (historical correction note), L318 (lec09 section, generic "adversarial examples (lec08)"), L352 (historical "after the lec08 pattern").

### Root `OUTLINE.md`

**L37, course clause:** change "Lectures 03–14 target 80 minutes each and remain the unrevised baseline until revised" so it no longer includes Lecture 08, and add: `Lecture 08 is refreshed for mixed-background graduate working students: 50 main frames, 50 paired notes, 80 minutes, 13 optional technical frames. It connects allowed input changes to scoped empirical evaluation, conditional certificates and a completed fictional deployment decision. Originals remain archived.` Sibling statuses stay as the parent has them.

**Quick lookup:** the root table (trustworthy-ai rows at L193–L198) has no existing Lecture 08 row. The plan's text is:
`| Adversarial robustness: allowed test-time changes, empirical upper bounds, scoped smoothing certificates; optional formal definitions | `courses/trustworthy-ai/lec08-adversarial.html` · formal in `courses/trustworthy-ai/lec08tech.html`; source/ID/line map in the leaf OUTLINE |`
The plan says to update existing rows rather than create a parallel taxonomy; adding this as one row in the existing table is the parent's decision.

### External references (not edited)

Old page → new page for referenced slides: p29–36 (S29–S36) → p15–16 (S29, S36; S30–S35 retired); p61 (S61) → p27 (S61). Both referenced slides were retitled; check the meaning, not just the page.

| file:line | old | proposed |
|---|---|---|
| courses/trustworthy-ai/lec14-agentic-threats-note.html:652 | `lec08-adversarial.html` p29–36 (S29–S36, lines 364–451): non-robust features | p15–16 (S29 "Useful Features Need Not Be Stable", S36 "One Failure, Several Explanations", lines 466–521) |
| lec14-agentic-threats-note.html:1093 | lec08 p61 "stronger attacks change robustness conclusions" | p27 (S61 "Weak Tests Can Look Reassuring"); re-evaluation example on p36 (S72) |
| lec14-agentic-threats-note.html:1117 | lec08 p61 "stronger, adaptive attacks change robustness conclusions" | p27 (S61) |
| lec14-agentic-threats-note-ko.html:955 | 29–36쪽(S29–S36) | 15–16쪽(S29, S36) |
| lec14-agentic-threats-note-ko.html:1542, 1567 | 61쪽 | 27쪽 (S61) |
| lec09-poisoning-note.html:37, 39, 142, 208; lec10-jailbreak-note.html:40, 1215; backup-governance-note.html:101 | generic "Lecture 8" references, no page numbers | no change; wording ("changed inputs at test time", "within ε, the label flips", "nobody searched for a perturbation") still matches S13, S42 and S56. Re-check against the L09/L10 sibling closeouts. |
| talks/261202YonseifutureAI/261202YonseifutureAI-note.html:378, -ko-note.html:379 | Eykholt stop-sign "image reused from the course figure" | no change; the course file stays in `figs/` and is no longer used by L08 |

Main slides contain no cross-deck page numbers.

**Figures L08 no longer uses** (shared files, not deleted): `figs/cohen-fig2-smoothing.png`, `cohen-fig3-fstar.png`, `eykholt-fig1-stopsign.png`, `gcg-schematic.png`, `geirhos-fig1-texture.png`, `goodfellow-fig1-panda.png`, `goodfellow-fig2-fgsm.png`, `hendrycks-fig1-corruptions.png`, `ilyas-fig1a-robust.png`, `ilyas-fig1b-relabel.png`, `madry-fig3-boundary.png`, `nguyen-fig1-fooling.png`, `papernot-fig3-transfer.png`, `szegedy-fig5-alexnet.png`, `tsipras-fig1b-cifar.png`.

**Semantic ledger** (for redirecting external pointers): threat model → S41; allowed-change rulers → S42–S45; access → S46; non-robust features → S29, S36; weak tests → S61; accuracy under test → S74, S75; historical re-evaluation → S72; evidence bound → S77; certificate → S80, S81; smoothing and estimation → S82, S83; certified radii → S84; ordinary shifts → S90; worked decision → S104–S107. FGSM/PGD/C&W, 2026 scoreboard and the LLM-attack bridge are retired (originals in `backup/2026-12-27-trustworthy-ai/lec08-adversarial.html`).
