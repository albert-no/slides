# work-r1 — 2026-12-22-infotheory-w05-w08 (folder 3: 03-lossy-quantization)

Executes `plan-v1.md`. Branch `2026-12-22-infotheory-w05-w08`, baseline `cf4797a`. No PR, no merge. The pushed SHA is in the pointer; it is the commit that adds this file.

## Commits (after `cf4797a`)

| Step | Commit |
|---|---|
| Tracked record (job, plan-v1, evidence, requests) | `3a07405` (pushed earlier) |
| Package commits: P5 `d3e5840`, P6 `8cbc1c3`, P1 `62870ce`, P2 `31c2e7b`, P3 `c6289b8`, P4 `54b83f6` | merged in `adca77b`, `24846f3`, `b2316e0`, `7582c64`, `9701c85` (P1 fast-forward) |
| **Initial draft** (integration: problems05 S02 fix, leaf/series/root OUTLINEs, folder-2 status line) | `3ff01b7` |
| **ID-only commit** (`data-slide-id` on 246 slides and 246 note articles; no other change) | `74e998c` |
| This report + refreshed `job.md` | the commit in the pointer |

Content diff: `git diff cf4797a 3ff01b7`. ID commit check: removing ` data-slide-id="…"` from every added line of `git diff 3ff01b7 74e998c` reproduces the removed lines exactly (16 files, 492 lines each way).

## Package completion

All six packages are complete; each was built by one worker in its own worktree from `3a07405` with a unique CSS prefix, then merged and integrated by me.

| Pkg | Files | Prefix | Slides | Time | Checks script |
|---|---|---|---|---|---|
| P1 | lecture05-continuous-quantization (+note) | `c5` | 40 | 90 | `checks/check-continuous.py` |
| P2 | lecture06-rate-distortion (+note) | `r6` | 44 | 90 | `checks/check-rd.py` |
| P3 | lecture07-gaussian-scalar (+note) | `g7` | 39 | 90 | `checks/check-quantizers.py` |
| P4 | lecture08-turboquant (+note, 2 figure crops) | `t8` | 43 | 90 | `checks/check-turboquant.py` |
| P5 | problems05-mi-bottleneck, problems06-continuous-maxent (+notes) | `q5`, `q6` | 18, 19 | 40, 40 | `checks/check-problems56.py` |
| P6 | problems07-rate-distortion, problems08-gaussian-pair (+notes, 1 plot) | `q7`, `q8` | 19, 24 | 40, 40 | `checks/check-problems78.py` |

No package was left incomplete. No placeholders, TODO figures or empty notes. No limit checkpoint was needed.

## Slide ID → page map

Every page number equals its ID number except at the three splits (one plan row → two slides, the row's minutes shared, no added row):

| Deck | Split | Pages |
|---|---|---|
| lecture05 | none | S01–S40 = p1–p40 |
| lecture06 | S12 → S12a/S12b (convexity proof) | S01–S11 = p1–p11; S12a p12, S12b p13; S13–S43 = p14–p44 |
| lecture07 | none | S01–S39 = p1–p39 |
| lecture08 | S08 → S08a/S08b (uniform Πx; coordinate density f_d) | S01–S07 = p1–p7; S08a p8, S08b p9; S09–S42 = p10–p43 |
| problems05–07 | none | S01–S18 / S01–S19 / S01–S19 = p1–pN |
| problems08 | S04 → S04a/S04b (vector-channel minimum; allocation minimum) | S01–S03 = p1–p3; S04a p4, S04b p5; S05–S23 = p6–p24 |

Section minutes (from the note pace lines; totals match the plan exactly):
- L05: 3 + 26.5 + 28.5 + 30 + 2 = 90.
- L06: 3 + 21.5 + 29.5 + 32 + 4 = 90.
- L07: 3 + 31.5 + 38.5 + 14.5 + 2.5 = 90.
- L08: 3 + 32 + 38.5 + 16 + 0.5 = 90.
- P05: 2.5 + 18.5 + 16.5 + 2 + 0.5 = 40.
- P06: 2 + 9.5 + 9 + 17.5 + 1.5 + 0.5 = 40.
- P07: 2.5 + 24.5 + 12.5 + 0.5 = 40.
- P08: 7 + 9.5 + 9.5 + 13.5 + 0.5 = 40.

Titles, section line ranges and every proof pointer (checked against its slide comment) are in the leaf `OUTLINE.md`.

## Shared surfaces

- **Leaf** `courses/infotheory/lectures/03-lossy-quantization/OUTLINE.md` replaces the stub. It contains:
  - status, notation, archived predecessors and the archive errors not reused;
  - the files table with counts and times;
  - split and figure provenance, and the checks;
  - per-deck section tables with minutes and line ranges, proofs on slides with line pointers, note summaries, and session provenance.
- **Series** `lectures/OUTLINE.md` row 5–8 changes from "planned" to "drafted, in review". The W4 row and the folder-2 leaf status line now say "approved; closeout cf4797a". This is the allowed folder-2 status edit.
- **Root** `OUTLINE.md` gains four "(active W5–W8)" lookup rows pointing to the new decks. The `backup/04-lossy/` rows are kept unchanged, so backup material can still be found.
- **Course** `courses/infotheory/OUTLINE.md` row 5–8 already names the folder and topics and is unchanged.
- **Root folder list.** The root `OUTLINE.md` folder list (line 16 area) still describes the archived eight-folder layout. That is pre-existing and outside this job's allowed edits, and I left it.
- **Contents and cross-references.** Contents slides were read in the renders against each deck's section dividers. There are no cross-deck "last week / next week" references; earlier facts appear as Recall cards.

## Provenance

- **Facts.** Every number on a slide comes from `evidence.md` (E-IDs cited in each note's Sources), from the archived sources/notes/exams with file:line, or from the deck's checks script.
- **Figures.**
  - `figures/lecture08-fig1-b2-prod.png` and `figures/lecture08-fig1-b2-mse.png` are unmodified crops of TurboQuant Fig. 1, "Bitwidth = 2" panels (Zandieh, Daliri, Hadian, Mirrokni, ICLR 2026, PDF p. 7). They were rendered with `pdftoppm -r 600` from `research/turboquant-iclr2026.pdf`. Crop boxes in 600-dpi pixels: prod (1713, 2586, 2550, 3342), mse (1725, 3546, 2562, 4302). These are recorded in the S33 note.
  - `figures/problems07-rd-curves.svg` is generated by `checks/check-problems78.py`.
  - The L08 Table 1 exhibit is our re-render of the table values, not a crop.
  - Everything else is inline HTML/SVG.
- **Sessions** (E14, quoted with locators in the notes):
  - P05: Midterm 2026 P1(1–2), `overleaf/hwexam/midterm26.tex`. Labelled as guided retrieval of W4.
  - P06: Final 2026 P1(a–c), in nats, `exam/final26.tex`.
  - P07: Final 2024 P1 and P3, `exam/final24.tex`.
  - P08: Final 2026 P2(a–c), `exam/final26.tex`.

## Deviations (slides' authority; no argument change)

1. **Three splits** for the body/math budgets, listed above. No rows were added or renumbered.
2. **L06 illustrative numbers.** These are instructor illustrations, verified in `check-rd.py` and labelled as such in the notes:
   - S26: P(some hit among 24 candidates) = 1 − (1 − 0.0113279)²⁴ = 0.2392 ≈ 0.24.
   - S27: a biased bit with P(X = 1) = 1/4 at D = 1/4, where only X̂ ≡ 0 is optimal.
   - S41: n = 1000, R = 0.19 → 2¹⁹⁰ candidates.
   - The notation adds selector Θ and encoder f. Both are defined on first use and are consistent with plan line 66.
3. **L08 evidence locators corrected against `research/turboquant.txt`.** No fact changed; only the pointers.
   - Lemma 4 is in App. B.2 (txt L1401/L1429), not B.3.
   - The implementation section is App. E (L1701), not App. D.
   - The slide cites say "App. B.2" and "App. E".
4. **L05 S25 card** refers forward within the deck ("derived in Section 03"). It is a same-deck forward reference, answered at S30–S33.
5. **problems05 S02 (integration fix).** The muted "Recalled, not re-proved…" line was removed to meet the ≤ 5 body-element budget. Its content moved into the point line: "Three recalled facts solve both problems; finite alphabets, log = log₂". The note keeps the full statement.
6. `.g7-tight` is defined in L07's style block but unused. It is harmless and was left.

## Plan issues (reported, not decided)

1. **L08 S31, "total b ≥ 2".** The slide states the plan's condition. Theorem 2 in the paper states b ≥ 1 for the inner-product variant. The S31 note records both. Please confirm which the slide should carry.
2. **L08 Table 1 labels.**
   - The caption says LongBench-V1, while §2.3 says the LongBench-E subset. The slide says "LongBench" and the note records both.
   - The reported Average column is not the plain mean of the six category columns (those means would be 48.53 / 48.19 / 48.51). The slide cites the reported values (the three Table 1 values the plan names), and the note says so.
   - The paper's "32 channels at 3 bits, 96 at 2 bits for 2.5-bit precision" averages 2.25 bits, so it is not used.
3. **P07 exam solution.** The Final 2024 P1 solution sets t = D without proof. The slides derive it (I′(t) < 0 on (0, ½)), per E14, and the note marks the correction.
4. **P08 hypotheses.** The exam's parts (b)/(c) do not state D_i ≥ 0. S04b states it, and σᵢ² > 0 is stated per E14. The session stops at the allocation minimum (no reverse water-filling).
5. **P06 date.** The exam header gives no exact date for Final 2026, so the note says "June 2026".
6. **Unverified facts:** none known. Every shown number is asserted in a checks script or traced to an E-ID/file:line in the notes.

## Checks

Run at the merged draft. The ID commit changes attributes only, as verified by the stripped diff.

- **Numerical.** All six `checks/*.py`: ALL CHECKS PASSED (re-run at `74e998c`). They cover:
  - exact uniform-bin values;
  - Gaussian entropy and noise MI;
  - binary RD and the finite Hamming-ball probability;
  - Gaussian RD endpoints;
  - Lloyd costs 0.195754 → 0.117482;
  - the linear-layer counterexample;
  - finite-d vs Gaussian-limit sign costs;
  - QJL expectation/variance;
  - the total-expectation residual formula;
  - the three Table 1 values;
  - all four historical-session answers, including P07 values 1, 0.609986547, 0.311278124, 0;
  - the P06 Gamma(2, ½) aside, 1 + γ − ln 2 ≈ 0.8841.
- **Lint.** `lint-deck.py` reports ok on all 16 files (re-run at `74e998c`).
- **Density prompts** (`74e998c`). `find-wordy` flags 15 lines; `find-dense` flags 2 slides (L06 S08, P07 S14).
  - 9 of the wordy lines are verbatim exam questions or hints that the plan requires (P05 S04/S12, P06 S11, P07 S14, P08 S03/S08/S13/S18).
  - 6 are theorem statements carrying their hypotheses (L05 S08, L07 S14/S16, L08 S10/S16) or one stated outcome (L08 S37).
  - The 2 dense slides are a quoted question and a test-channel definition with its table.
  - These fall under the §1 bounded exceptions. All render cleanly within the budgets.
- **Structure** (`74e998c`):
  - slide counts 40/44/39/43/18/19/19/24;
  - the `1 / N` counter matches;
  - notes have one article per slide in the same order, with matching IDs;
  - every `<h2>` equals its page number;
  - pace sums are 90×4 and 40×4, with every elapsed value consistent;
  - no duplicate IDs.
- **Outline.** `outline-lint.py`: 0 stale/missing pointers and 7 warnings, all pre-existing. The trustworthy-ai absolute-path error the plan mentions does not appear in this environment.
- **Render, print** (`-r 60`). I read all 246 pages: L05 40, L06 44, L07 39, L08 43, P05 18, P06 19, P07 19, P08 24. All are clean: no overflow, overlap, broken KaTeX, bad wraps or unreadable labels, and no type was shrunk. After the S02 edit, problems05 p2 was re-rendered and read.
- **Live, after animations.** `live-footer` probe: 0 cite/counter overlaps in all 8 decks. Each deck carries its local `XX-citeIn` animation fix; `reference/` is untouched.
- **Notes at 430 px.**
  - `note-narrow`: 0 unclipped overflows in all 8 notes.
  - `display-width`: 0 too-wide `.katex-display` in all 8 notes, including displays inside `.detail`.
- **Budgets.** ≤ 5 body elements per slide (table rows counted), and math blocks ≤ 3 rows + one line. There is no slide with table + math block + highlight, and theorem hypotheses are on the theorem slides. Checked by script across all 8 decks; the only flag (problems05 S02) is fixed.
- **Protected paths.** Outside folder 3, the diff `cf4797a..HEAD` touches only the three OUTLINE files listed above and `log/`. Folders 1–2 teaching HTML, archives, `notes/`, `exam/`, `overleaf/`, `reference/` and `scripts/` are unchanged.
