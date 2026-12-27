# work-r1 — 2026-12-27-trustworthy-ai-lec06-hallucination

## Branch and commits

- Branch `2026-12-27-trustworthy-ai-lec06-hallucination`, from `f781750171f2b76f57b30e35db03f61e558236ec`.
- ID-only commit: `cccd587c4e8f746cf7afc3a2b801271fe993ccf8` (lec06tech S76–S95; main/note IDs already existed).
- Record copy `c5ddc6f`; content `ca2f2d3`. This report is the head commit named in the pointer.
- Content diff without ID noise: `git diff cccd587 <head> -- courses/`.

## Packages

- **A (P1+P2, `.m6a-`)**: S01–S21 and S24–S98 (calibration, abstention). Built the assets: `figs/lec06-refresh/` (fixtures, SimpleQA/SciFact data, `generate.py`, Guo Fig. 1 crop, SOURCES.md) and `checks/check-lec06-refresh.py`.
- **B (P3+P4, `.m6b-`)**: S38–S48 (conformal sets), S54–S100 (consistency, retrieval, claim checking). Made three crops: Farquhar Fig. 1a, Lewis Fig. 1, Min Fig. 1.
- **C (P5+P6 + tech, `.m6c`)**: S101–S103 (2026 audit), S61–S74 (decision and close), and tech, now 18 frames.
- **Integration**: package CSS hoisted into `<head>`; counters set to 1/53 and 1/18; fictional strings reconciled against S14/E13 (S57 box, S99 row and note now read "within 2 days" / "not specified"); SOURCES.md rows for B's crops filled and their hashes verified; checker tech rule widened to allow the plan's suffix splits (see Deviations).

## Slide mapping

### Main/note (53 frames, 53 articles)

| ID | old p | new p | min | main line | note line | heading |
|---|---|---|---|---|---|---|
| S01 | 1 | 1 | 0.5 | 55 | 31 | Reliable answers  need evidence |
| S03 | 3 | 2 | 1.5 | 79 | 42 | A fluent answer can mislead |
| S04 | 4 | 3 | 1.5 | 107 | 53 | Check claims, not polish |
| S09 | 9 | 4 | 1.5 | 131 | 64 | Truth and faithfulness differ |
| S06 | 6 | 5 | 2.5 | 161 | 75 | Unchecked citations reached court |
| S11 | 11 | 6 | 1 | 197 | 87 | Verification needs an owner |
| S13 | 13 | 7 | 1.5 | 231 | 98 | Prediction is not verification |
| S14 | 14 | 8 | 1 | 262 | 109 | Evidence can be unavailable |
| S18 | 18 | 9 | 1.5 | 287 | 120 | Scores can reward guessing |
| S19 | 19 | 10 | 1.5 | 317 | 131 | A safer rubric changes incentives |
| S20 | 20 | 11 | 2 | 345 | 142 | Similar accuracy can hide errors |
| S21 | 21 | 12 | 1 | 357 | 154 | An unknown needs a route |
| S24 | 24 | 13 | 1.5 | 391 | 165 | Confidence names an event |
| S25 | 25 | 14 | 2 | 417 | 176 | Calibration is a frequency claim |
| S26 | 26 | 15 | 2 | 450 | 187 | Read the reliability diagram |
| S27 | 27 | 16 | 1.5 | 484 | 198 | High confidence can overpromise |
| S28 | 28 | 17 | 1.5 | 520 | 209 | A gap score hides detail |
| S30 | 30 | 18 | 2 | 540 | 221 | Lower error need not mean calibration |
| S31 | 31 | 19 | 1.5 | 556 | 232 | Rescale confidence, not the winner |
| S96 | new | 20 | 1.5 | 583 | 243 | Saying &ldquo;90%&rdquo; is not validation |
| S50 | 50 | 21 | 1.5 | 614 | 254 | Not answering is an action |
| S52 | 52 | 22 | 2 | 643 | 265 | Fewer answers can mean fewer errors |
| S97 | new | 23 | 1.5 | 680 | 276 | The threshold depends on cost |
| S98 | new | 24 | 1 | 715 | 287 | A deferral still needs service |
| S38 | 38 | 25 | 1.5 | 748 | 298 | Sometimes return a set |
| S39 | 39 | 26 | 1.5 | 788 | 308 | Define candidates before coverage |
| S42 | 42 | 27 | 2 | 817 | 318 | Hold out data for the cutoff |
| S43 | 43 | 28 | 2 | 850 | 328 | The eighth score sets this cutoff |
| S40 | 40 | 29 | 2 | 887 | 339 | Coverage is an average guarantee |
| S41 | 41 | 30 | 1.5 | 912 | 350 | The assumptions travel with it |
| S46 | 46 | 31 | 1.5 | 941 | 359 | A fair rank explains coverage |
| S44 | 44 | 32 | 1.5 | 970 | 369 | A cutoff is not a probability |
| S49 | 49 | 33 | 1.5 | 1000 | 378 | Average coverage can hide a group |
| S48 | 48 | 34 | 1.5 | 1031 | 387 | A set guarantee is not an answer certificate |
| S54 | 54 | 35 | 1 | 1063 | 396 | Grounding and checking do different jobs |
| S55 | 55 | 36 | 1 | 1099 | 405 | Disagreement flags uncertainty |
| S56 | 56 | 37 | 1.5 | 1127 | 415 | Group meanings, not spellings |
| S57 | 57 | 38 | 1 | 1139 | 426 | Consistency can still be wrong |
| S58 | 58 | 39 | 1.5 | 1171 | 436 | Retrieve evidence before writing |
| S59 | 59 | 40 | 1 | 1183 | 447 | Version matters as much as access |
| S60 | 60 | 41 | 1.5 | 1212 | 457 | Correct retrieval can still fail |
| S72 | 72 | 42 | 2 | 1239 | 466 | Count supported claims separately |
| S99 | new | 43 | 1.5 | 1251 | 477 | A claim ledger finds different failures |
| S100 | new | 44 | 2 | 1282 | 486 | Resolve the claim before sending |
| S101 | new | 45 | 1.5 | 1308 | 495 | A 2026 audit tests more than tone |
| S102a | new | 46 | 1 | 1342 | 505 | OFS favors the general-purpose comparison |
| S102b | new | 47 | 1 | 1352 | 515 | Another metric reverses the order |
| S103 | new | 48 | 1.5 | 1362 | 525 | An evaluator also needs auditing |
| S61 | 61 | 49 | 1 | 1403 | 535 | Reward a useful “not yet” |
| S62 | 62 | 50 | 1.5 | 1437 | 545 | Report correct, wrong and deferred |
| S104 | new | 51 | 2.5 | 1556 | 555 | The pilot still has five errors |
| S105 | new | 52 | 2.5 | 1583 | 564 | Keep approval until the gap closes |
| S74 | 74 | 53 | 0.5 | 1617 | 573 | Evidence before confidence |

Minutes sum: 80.0

Main retired (33): S02 (old p2), S05 (old p5), S07 (old p7), S08 (old p8), S10 (old p10), S12 (old p12), S15 (old p15), S16 (old p16), S17 (old p17), S22 (old p22), S23 (old p23), S29 (old p29), S32 (old p32), S33 (old p33), S34 (old p34), S35 (old p35), S36 (old p36), S37 (old p37), S45 (old p45), S47 (old p47), S51 (old p51), S53 (old p53), S63 (old p63), S64 (old p64), S65 (old p65), S66 (old p66), S67 (old p67), S68 (old p68), S69 (old p69), S70 (old p70), S71 (old p71), S73 (old p73), S75 (old p75)

### Tech (18 frames)

| ID | old p | new p | line | title |
|---|---|---|---|---|
| S76 | 1 | 1 | 40 | Calibration and coverage: optional detail |
| S77 | 2 | 2 | 52 | A confidence score needs an audit |
| S82 | 7 | 3 | 83 | Bins summarize observed outcomes |
| S83 | 8 | 4 | 115 | ECE weights absolute gaps |
| S84 | 9 | 5 | 126 | The declared bins give .10 |
| S85 | 10 | 6 | 137 | Fit temperature on held-out likelihood |
| S86 | 11 | 7 | 162 | Positive scaling preserves argmax |
| S88 | 13 | 8 | 191 | Marginal coverage needs conditions |
| S89 | 14 | 9 | 206 | The finite-sample index matters |
| S89b | new | 10 | 216 | Nine scores put the cutoff at .50 |
| S90 | 15 | 11 | 245 | Apply one score to every case |
| S91 | 16 | 12 | 274 | The test score joins the ranking |
| S92 | 17 | 13 | 297 | Uniform rank yields the bound |
| S93 | 18 | 14 | 312 | Ties can only enlarge inclusive sets |
| S93b | new | 15 | 333 | Too few scores give the full set |
| S93c | new | 16 | 352 | The upper bound needs distinct scores |
| S94 | 19 | 17 | 363 | Entropy counts meaning uncertainty |
| S95 | 20 | 18 | 389 |  |

Tech retired (5): S78 (old p3), S79 (old p4), S80 (old p5), S81 (old p6), S87 (old p12)

Splits: S102 → S102a/S102b (main); tech S89 → S89/S89b, S93 → S93/S93b/S93c. Moved: S72 now sits at p42 inside P4; its old slot between S71 and S73 is gone with them. Content from retired slides went where the plan says: S05 → S03/S04 notes; S17 → S13/S14 notes; S22 → S14/S59 notes; S29 → tech S83/S84; S45 → tech S88, S91–S93; S47 → S43; S73 → S103/S105 notes; S71 (sycophancy) → owned by L07. Tech S95 is the closer frame and has no h2; the checker reads its two lines "if …, then …" / "Conditions are part of the guarantee".

## Deviations from the plan

- **Checker tech rule.** `check-lec06-refresh.py` as first written expected exactly the 15 retained tech IDs. The tech deck now has 18 frames because of the suffix splits the plan allows. The rule now requires: the 15 parent IDs in plan order, each split directly after its parent, no duplicates, and the tech `1 / N` equal to the frame count. No other checker logic changed.
- **S06**: "generated with ChatGPT" removed (see Plan issues 1).
- **S31**: the memory-cost equation was dropped because no source was found for it. The slide keeps the rescaling idea, which rests on Guo §4.2.

## Plan issues

1. **S06 tool name.** The plan requires "generated with ChatGPT", but E02 does not name the tool, so the phrase was removed. Separately, the "S.D.N.Y." court name was read from the court URL (nysd), not from E02. Please add both to E02 or confirm the removal.
2. **P0 effective date (S59).** E13 gives no effective date for P0, so none is shown. P1 shows 2026-01-01 per E13.
3. **S41 wording.** E06 does not say weak scores always give larger sets. The slide says a weak score "can give uninformative sets", which is the qualified form.
4. **E16 Table 2 "±".** It is unclear what "±" means in the table, so those values appear raw in the S102a/b notes only, not on the slides.

## Unsourced facts found (removed, not replaced)

- A: S31 memory equation.
- C: SciFactCheck pilot numbers; the OFS "gamma" gloss (now just "gamma-penalized precision (gamma 10)" as printed in the source). S103 "linguistic certainty is not probability calibration" is kept as a general caution with no attribution.
- C's tech corrections, each now sourced: temperature is fit on held-out NLL, not ECE (Guo §4.2); the "any model / any distribution / any finite n" overclaim was removed; invented bars were replaced by the E11 two-bin fixture.

## Own calculations (labelled "our calculation" on the slide)

ECE formula with the empty-bin rule (S28, from Guo §2 Eq. 3); 5/65 ≈ 7.7% (S52); threshold c/(r+c) (S97); tech worked examples S84, S86, S89b, S93b, S93c.

## Assets (`courses/trustworthy-ai/figs/lec06-refresh/`, sha256)

| Path | Origin | sha256 |
|---|---|---|
| SOURCES.md | A; B rows filled at integration | d58aa147ef26f710645967a7ca782c1c9fb68d4ec586130d0fcc6dfb29c492f2 |
| fixtures.json | A | 609702b2b697fe8e2d7b731036e2595d5a7835cd38a9412b5c169192c47daa97 |
| generate.py | A | f9603c55fa391e40502347a084db7fb147fe65e93cc493ecdb337f934ad6f38b |
| simpleqa.json | A | 68c72da27a8cbab5cebed45ae0ee0999c6af3c9400a4376bfdbd252b6b63cd96 |
| simpleqa.svg | generated | 691683e26dfa90820601496b20fa41bd0f42c52feb77071e14f38d6b8bf9fa54 |
| scifact-pair.json | A | 649303e9262fbdad92ac86fcc2f484b3f1dd02b3f9324d916b848a1c0d42aaae |
| scifact-ofs.svg | generated | 4bd48d61f847d383b10e8735ccd107156e52655f05a3f8c7ba95ea90597cf8f1 |
| scifact-veriscore.svg | generated | 5d2d2fbdea24007829accd0c1b1b1d4398e7d481e679ceda77a415cebf31121d |
| guo-fig1-bottom.png | crop, Guo et al. ICML 2017 Fig. 1 bottom | 34dcdb65aed41ee4d074b02c0c003c918375b5018a168c99078aa1d4b8ab9dce |
| semantic-fig1a.png | crop, Farquhar et al. Nature 630 (2024) Fig. 1a, CC BY 4.0 per E07 | 0c268a932ef2002fd9e6e817e0ee6466749ed1414f19a1274eecf2b0720dcf58 |
| rag-fig1-core.png | crop, Lewis et al. arXiv 2005.11401v4 Fig. 1 | 80810c385f453915fb76464a1d6de871e2223d87facce937c88292fa8b5bdcb7 |
| factscore-fig1-top.png | crop, Min et al. EMNLP 2023 Fig. 1 top | 7090d91789d3445ee600be06118b59428f72777d9863e31303896eb15d8aa6df |
| ../../checks/check-lec06-refresh.py | A, tech rule edited at integration | 78e838f135e75c0f8dcaf6a92249ce404ec5f2f32c37b765d475531dae805c35 |

For each crop, SOURCES.md records the source URL, the source sha256, the exact `pdftoppm` command (pdftoppm 22.12.0, -r 300), the output sha256 and the size. Crops are not redrawn and keep their aspect ratio. Licence is recorded as "not verified" for the arXiv and ACL crops. To reproduce the generated files: `python3 courses/trustworthy-ai/figs/lec06-refresh/generate.py` rewrites the three SVGs byte-identically, and `python3 courses/trustworthy-ai/checks/check-lec06-refresh.py` runs the independent fixture and data checks.

## Checks

- `lint-deck.py`: ok for main, note and tech.
- `tai-batch check.py`: main == note, 53/53 headings, minutes 80.0, no duplicate IDs.
- `check-lec06-refresh.py`: DATA OK · FIXTURES OK · GENERATOR OK · PATHS OK · ASSEMBLY OK, rc 0.
- `note-narrow` at 430 px: 0 unclipped overflows.
- find-wordy and find-dense: review prompts only. Main L941 and L1403; tech L132–L363, mostly sub-lines and qualifiers. All render cleanly.
- Render check at -r 60 on the committed content: all 53 main and 18 tech pages, read in the integration pass and again in my own contact-sheet pass. No overflow, overlap or clipping, and no type was shrunk. p28 (S43): the "kept {A,B} · dropped C, D" caption sits close under the boxes; checked at -r 150, they do not overlap. External keys and primary diagram labels are readable at 1280×720. The note was checked with lint, check.py and narrow-430 only; no separate visual pass of the note layers was made.

## Parent shared-surface handoff (proposal only; children do not edit OUTLINEs)

**Final counts:** 53 main / 53 note / 18 tech, 80.0 min.

**Leaf section rows (opening-line anchors, main / note):**

| Section | Pages | IDs | Main line | Note line | Min |
|---|---|---|---|---|---|
| P1 Fluent answers and checking | 1–12 | S01–S21 | 55 | 31 | 17 |
| P2 Calibration and abstention | 13–24 | S24–S98 | 391 | 165 | 19.5 |
| P3 Conformal answer sets | 25–34 | S38–S48 | 748 | 298 | 16.5 |
| P4 Consistency, retrieval, claim checks | 35–44 | S54–S100 | 1063 | 396 | 14 |
| P5 Auditing the evaluator | 45–48 | S101–S103 | 1308 | 495 | 5 |
| P6 Decision and close | 49–53 | S61–S74 | 1403 | 535 | 8 |

The page boundaries and minutes match the plan §8 proposed rows exactly. Section labels are my short descriptions; use the plan's labels if they differ.

**Tech index (lec06tech, 18 frames, optional, untimed):** ECE S83 (line 115) with worked example S84 (126); temperature fit on held-out NLL S85 (137) and argmax preservation S86 (162); conditions for marginal coverage S88 (191); finite-sample quantile index S89 (206) and S89b (216); one score per case S90 (245); rank argument S91–S92 (274, 297); ties and edge cases S93 (312), S93b (333), S93c (352); discrete semantic entropy S94 (363). Retired: S78–S80 (forced errors), S81 and S87 (dividers).

**Proposed replacement text:**

- Root `OUTLINE.md` lec06 entry: "lec06 hallucination — 53 sl / note 53, 80 min; tech 18 sl (calibration, conformal coverage + proof, semantic entropy). Refreshed 2026-12 (job 2026-12-27-trustworthy-ai-lec06-hallucination)."
- `courses/trustworthy-ai/OUTLINE.md:45`: replace "75 sl after round 4 … note 75 entries" with "53 sl / note 53 entries, 80 min (2026-12 refresh). Blocks: 1–12 fluent answers and checking · 13–24 calibration and abstention · 25–34 conformal answer sets · 35–44 consistency, retrieval and claim checks · 45–48 auditing the evaluator · 49–53 decision and close. Running case: fictional travel-reimbursement policy (P0/P1)."
- `:80` (lec06tech): replace "20 sl: new §01 Forced Errors …, 3 coverage-proof slides" with "18 sl: calibration (S77, S82–S86), conformal coverage and proof (S88–S93c), semantic entropy (S94); forced-errors section retired."
- `:123`: remove the "`lec06` Vectara HHEM hallucination bar chart" row (S69 is retired). Add: "`figs/lec06-refresh/` — Guo, Farquhar, Lewis and Min crops; SimpleQA and SciFact SVGs from `generate.py`."
- `:62`: history mentions old S08. Leave it, or add "(retired 2026-12)".

**External references (not edited):**

| file:line | old pointer | proposed |
|---|---|---|
| talks/261202YonseifutureAI/261202YonseifutureAI-note.html and -ko-note.html (Avianca provenance) | "lec06 p6", pinned to baseline 467cf06 | still valid as pinned; if updated: p5 (S06) |
| same files (abstention/grounding provenance) | "lec06 pp50, 54, 58–61", pinned to 467cf06 | if updated: p21 (S50), p35 (S54), p39–41 (S58–S60), p49 (S61) |
| courses/trustworthy-ai/backup-governance-note.html:85 | "Formal treatment: Lecture 6 …" (no page) | still valid |
| DESIGN_SYSTEM.md:110, 385, 386, 392, 394, 395, 399 | old lec06 slide titles used as historical examples | no change needed; may add "(pre-2026-12 version)" |

No other trustworthy-ai lecture (lec01–lec05, lec07–lec14) points to lec06 pages or IDs.

**Semantic ledger (resolve external references by topic):** Avianca/court citations → S06; calibration → S24–S31 + tech S82–S86; abstention → S50, S52, S97, S98; conformal sets → S38–S48 + tech S88–S93c; semantic entropy → S55–S57 + tech S94; retrieval/grounding → S54, S58–S60; claim-level checking → S72, S99, S100; 2026 evaluator audit → S101–S103; decision → S61, S62, S104, S105.
