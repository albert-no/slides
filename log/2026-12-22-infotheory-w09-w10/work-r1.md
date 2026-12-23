# work-r1 — 2026-12-22-infotheory-w09-w10 (folder 4: 04-variational-contrastive)

Builds `plan-v1.md`. Branch `2026-12-22-infotheory-w09-w10`, starting at baseline `6e8a9ee`. Four decks, each with a paired note: L09 (90 min), L10 (90 min), P09 (40 min) and P10 (40 min). Total teaching time is unchanged at 260 min. No PR and no merge. W11–W14 are still held.

## Commits (after `6e8a9ee`)

| Step | Commit | State |
|---|---|---|
| Record: plan-v1, child job/requests/evidence; parent and W5–W8 living records refreshed | `8494298` | pushed earlier |
| P1 L09 deck, note, `checks/check-bounds.py` | `6b17787` | pushed with this report |
| P2 L10 deck, note, `checks/check-infonce-clip.py`, Figure 1 crops, `figures/PROVENANCE.md` | `616e2ab` | pushed with this report |
| P3 P09 deck, note, `checks/check-problems09.py`, 3 SVGs | `2e19de8` | pushed with this report |
| P4 P10 deck, note, `checks/check-problems10.py` | `3cc2dc8` | pushed with this report |
| Merges of P2, P3 and P4 (P1 fast-forwarded) | `23ca89c`, `a27f73d`, `53a945c` | pushed with this report |
| **Pre-ID draft**: integration (outlines, PROVENANCE completed, two layout fixes, child `job.md` refreshed) | `ebe7fb2` | pushed with this report |
| **ID-only**: `data-slide-id` on 123 slides and 123 note articles | `4da6ef3` | pushed with this report |
| Check-script follow-up (see Deviations 6) | `984f9ef` | pushed with this report |
| This report | the commit in the pointer | pushed, in review |

Content diff: `git diff 6e8a9ee 984f9ef -- courses OUTLINE.md`. ID-only check: with `data-slide-id="…"` stripped, all 8 HTML files at `4da6ef3` are byte-identical to `ebe7fb2`, and no line numbers move.

## Per-package changes

| Pkg | Files | Build summary |
|---|---|---|
| P1 | `lecture09-variational-mi{,-note}.html`, `checks/check-bounds.py` | 36 slides. Joint vs product (S04–S09); Barber–Agakov bound with an elementary two-slide proof and the conditional-KL gap, plus the binary example and plot (S10–S19); Donsker–Varadhan with the normalized-tilt proof (S22–S25), MI specialization, optimal tilt plot, population vs sample, sampled-DV counterexample, and the shuffled-pair mixture (S20–S34). |
| P2 | `lecture10-infonce-clip{,-note}.html`, `checks/check-infonce-clip.py`, `figures/lecture10-radford-fig1-*.png` (4), `figures/PROVENANCE.md` | 43 pages for 40 IDs. Candidate classification and the exact two-KL-gap proof (S13–S20) replace the archive's Jensen proof; the K=2 example (S21) and the ln K ceiling (S22) follow. Then CLIP in both directions with a scoped population corollary (S29a/b), toy batch, gradient, temperature and the restricted critic. Zero-shot uses actual Figure 1 crops (S36a/b), and S38 says similarity is not calibrated MAP. |
| P3 | `problems09-distortion-transforms{,-note}.html`, `checks/check-problems09.py`, `figures/problems09-{shift,scale,gaussian}.svg` | 24 pages for 22 IDs. Final 2024 P2(a–c) is quoted verbatim, with work pauses of 4, 4 and 5 min. The answers are R(D−a), R(D/b) with the b=0 case, and the piecewise Gaussian answer. |
| P4 | `problems10-mi-information-density{,-note}.html`, `checks/check-problems10.py` | 20 pages for 19 IDs. Midterm 2024 P1(1): the chain rule drops the future, giving ½ bit. Midterm 2024 P1(3): block factorization leads to an iid average and then the WLLN; S16 gives the AEP route and S17 shows a negative ι. No Contents slide, as planned. |
| P0 (me) | leaf `04-variational-contrastive/OUTLINE.md` (rewritten from the stub), `courses/infotheory/lectures/OUTLINE.md` row 14, root `OUTLINE.md` (two W9/W10 rows), `figures/PROVENANCE.md` (crop boxes, SVG regeneration, no-file decks) | **L09 S02:** `margin-top:22px` on the units line, to separate it from the Contents list. **P10 S04:** the scope line is now "Working scope (ours, not exam text): n≥2, so that X₂ exists", matching S11's label. `courses/infotheory/OUTLINE.md` row 33 already fits and is unchanged. |

## Planned IDs → actual pages

The plan has 117 IDs; there are 123 pages. Six splits, all for density or figure size; the argument and timing are unchanged.

| Deck | Slides | Map |
|---|---|---|
| L09 | 36 | S01–S36 = p1–36 (no splits) |
| L10 | 43 | S01–S23 = p1–23 · **S24a p24 / S24b p25** (CLIP paired data / diagonal, two Figure 1 crops) · S25–S28 = p26–29 · **S29a p30 / S29b p31** (corollary / direction reduction) · S30–S35 = p32–37 · **S36a p38 / S36b p39** (prompts / scoring, two Figure 1 crops) · S37–S40 = p40–43 |
| P09 | 24 | S01–S04 = p1–4 · **S05a p5 / S05b p6** (problem stem / part (a) quote) · S06–S09 = p7–10 · **S10a p11 / S10b p12** (part (b) quote across two slides) · S11–S22 = p13–24 |
| P10 | 20 | S01–S05 = p1–5 · **S06a p6 / S06b p7** (fresh coins / chain rule drops the future) · S07–S19 = p8–20 |

Section minutes match the plan's timing table exactly: L09 3/14/27/43.5/2.5, L10 3.5/49/28/7/2.5, P09 2.5/11/12/13/1.5, P10 2.5/16.5/19/2. Line ranges, page maps and proof pointers are in the leaf OUTLINE.

**Retitles** (rendered title ≠ plan title; the outline uses the rendered ones):
- L10 S40 "Questions?"
- P09: S03 "Recall: RD Minimizes over a Feasible Set" · S08 "A Shift Moves the Curve Right by a" · S14 "Scaling Stretches the Distortion Axis" · S16 "Part (c): Scaled and Shifted Squared Error" · S18 "Recall: Gaussian RD, Then Substitute" · S20 "With σ²=1, the Rate Vanishes at D=8" · S21 "Transform the Constraint, Then Apply a Known R"
- P10: S02 "Recall: The Chain Rule Splits Joint Observations" · S07 "Two Coins Give Four Equally Likely Pairs" · S13 "The Block Ratio Is a Product of Pair Ratios" · S14 "Logs Turn the Product Into an IID Average"

## Deviations and plan issues

1. **Plan issue — L10 S29a scope.** The CLIP population corollary is proved only for finite (U,V) with p_UV > 0. The note states that the continuous-encoder case is not proved here. If you want a general statement, it needs a source; I did not extend it.
2. **L10 locator.** The formulas and temperature cite Radford et al. §2.2 / Figure 3 (p. 3) and the zero-shot recipe cites §2.5 (p. 4), not the whole E10 range pp. 2–4. The Figure 1 crops are from p. 2.
3. **L10 S38** writes the prompt-dependent shift as b(x).
4. **P3 key-gap repairs, marked as ours:** the b = 0 case with D < 0 (R* = +∞), and the D ≤ 3 endpoint (+∞, no logarithm evaluated there). σ² > 0 is labelled as our working scope.
5. **P4 working scopes** are labelled "ours, not exam text": n ≥ 2 (S04) and finite alphabets (S11).
6. **The check script asserted the pre-ID state.** `check-infonce-clip.py` asserted "no IDs in the draft", so it failed after `4da6ef3`. In `984f9ef` it now checks that every `data-slide-id` matches the ID comments, in order, for the deck and the note. That is the only change in that commit.
7. **Bounded exceptions left by find-wordy:** verbatim exam quotations (P09 S05a, S05b, S10a; the P10 S04 and S11 quotes) and theorem hypotheses (L10 S12, S29a). All render cleanly with no type change.
8. **L09 S34** uses the deck's default table header style.
9. **Out of scope, flagged and not changed:** `courses/infotheory/lectures/OUTLINE.md` row 13 still says W5–W8 is "drafted, in review", although it was approved and closed out (`6e8a9ee`). Say if you want it corrected in this job.

## Unsourced facts (flagged, not corrected)

- **Donsker–Varadhan year 1983** (L09 note): from the archive only, not checked against the original paper.
- **Barber & Agakov (2003)** attribution (L09 note): from the archive only. The verified source for the BA and DV statements is Poole et al., ICML 2019.

The notes present both as the archive's attributions. No fact was changed from memory.

## Checks (at `984f9ef`)

- **Numbers.** Run from the folder; each script prints ALL CHECKS PASSED:
  - `python3 checks/check-bounds.py`
  - `python3 checks/check-infonce-clip.py`
  - `python3 checks/check-problems09.py` (also rewrites the three P09 SVGs; output is byte-identical)
  - `python3 checks/check-problems10.py`
  - Coverage is as the plan specifies for P1–P4. Details are in the leaf OUTLINE under "Checked calculations".
- **Lint.** `lint-deck.py` reports ok on all 8 files. `outline-lint.py` reports 0 stale/missing and the 7 pre-existing warnings. My new leaf qualifies its exam paths, so it adds no warning.
- **Structure.** Slide/article bijection, order, counter, `<h2>` numbers and elapsed times all hold: L09 36/36 = 90.0, L10 43/43 = 90.0, P09 24/24 = 40.0, P10 20/20 = 40.0. No duplicate IDs; `data-slide-id` is present on every slide and article.
- **Budget** script: no violations on the four decks.
- **Render coverage.** All 123 main pages, read at `-r 60`, in both full print output and live presentation:
  - Print: L09 p1–36, L10 p1–43, P09 p1–24, P10 p1–20.
  - Live footer probe: 0 citation/counter overlaps (36/43/24/20).
  - The two layout fixes (L09 p2, P10 p4) were re-rendered and are clean.
  - The ID-only commit changes no rendered output: `reference/deck.css` and `deck.js` do not reference `data-slide-id`, and the files are byte-identical without it.
- **Notes.**
  - `note-narrow.sh` at 430 px: 0 unclipped overflows in all four notes.
  - `display-width.sh`: too wide = 0. Displays per note: L09 14, L10 4, P09 10, P10 26.

## Provenance

`courses/infotheory/lectures/04-variational-contrastive/figures/PROVENANCE.md`:
- **L10 Figure 1 crops.** Radford et al., ICML 2021, PDF p. 2, rendered at 600 dpi. Crop boxes in the 600-dpi pixel frame, width 1200:
  - p1-text → S24a: (457,556,2472,1222)
  - p1-matrix → S24b: (457,1222,2472,2006)
  - p2-prompts → S36a: (2505,556,4530,1300)
  - p3-zeroshot → S36b: (2505,1310,4530,2006)
- **P09 SVGs** (σ² = 1): shift a=1 → S08, scale b=2 → S14, gaussian → S20. Regenerate with `python3 checks/check-problems09.py`.
- **L09 and P10** have no figure files. Their inline plots (L09 S17, S28) and diagrams are coordinate-checked by `check-bounds.py` and `check-problems10.py`.

Exam sources:
- `courses/infotheory/exam/final24.tex` L104–143 (P09)
- `courses/infotheory/overleaf/hwexam/midterm24.tex` L62–67/152–160 and L93–96/185–193 (P10)
