# work-r1 — 2026-12-24-privacy-w09-w11 (folder 4, W9–W11)

**Branch** `2026-12-24-privacy-w09-w11`, from baseline `a7b70fc`. **Report head** is the commit that adds this file; the pointer message gives its SHA. All commits listed below are pushed with it in one normal push. No PR has been opened, nothing has been merged, nothing was rebased, squashed or force-pushed, and `main` and the parent logs are untouched. Folders 1–3, folders 5–6, `reference/`, `scripts/`, the archive and the exams are unchanged.

## Commits since `a7b70fc`

| SHA | Purpose | Pushed |
|---|---|---|
| `157c257` | Record checkpoint: `job.md`, `plan-v1.md`, `requests.md` and `evidence.md` copied unchanged | yes (before this round) |
| `cd40bd7` | Leaf `OUTLINE.md` stub registering the six pairs (in build) | yes (before this round) |
| `0859a47` | P1 draft: W9 lecture deck, note, check, `figs/hayes2025-fig2.png` (package branch `pw4-p1`) | with this push |
| `d5e2b2d` | P2 draft: W9 problems deck, note, check (`pw4-p2`) | with this push |
| `a2c2b14` | P3 draft: W10 lecture deck, note, check, two SynthID crops (`pw4-p3`) | with this push |
| `1da72d6` | P4 draft: W10 problems deck, note, check (`pw4-p4`) | with this push |
| `cbe1d4d`, `060f67a` | P5 draft: W11 lecture deck, note, check, `figs/duan2024-fig4.png`; then the S20/S28 figure width fix (`pw4-p5`) | with this push |
| `9f91c37` | P6 draft: W11 problems deck, note, check (`pw4-p6`) | with this push |
| `73cae64`, `13372ac`, `cbc8c27`, `89f4827`, `681e07e`, `5d61e09` | `--no-ff` merges of P1–P6 in that order (no conflicts; disjoint files) | with this push |
| `e9891bf` | **ID-only commit.** Adds `data-slide-id` to all 248 slides and 248 note articles. Nothing else changes: with the attribute stripped, every removed line equals its added line (496 +/496 −). | with this push |
| `a49eee3` | Check scripts: the draft guard "no `data-slide-id`" becomes "attribute equals the comment ID, deck = note"; the W10 problems article regex now accepts attributes | with this push |
| `1d078ee` | W9 problems note S24: the sentence on guarantees is softened (it had claimed DP bounds "every attack" without qualification; now it names the DP ROC ceiling) | with this push |
| `e86efb0` | W9 lecture S49: unequal two-box wrapper replaced by a `diagram-flow` chain (render fix); `job.md` refreshed | with this push |
| `604d2d6` | P7 outlines: leaf `OUTLINE.md`; ancestors `courses/privacy/lectures/OUTLINE.md`, `courses/privacy/OUTLINE.md`, root `OUTLINE.md` | with this push |
| (report head) | This file, plus refreshed `job.md`. `plan-v1.md`, `requests.md` and `evidence.md` are byte-identical to the working folder | with this push |

## Counts and time

| Deck | Planned rows | Main pages | Note articles | Min | Splits |
|---|---|---|---|---|---|
| `w09-llm-memorization` | 51 | 54 | 54 | 120 | S13, S23, S43 |
| `w09-problems` | 26 | 29 | 29 | 60 | S04, S19, S23 |
| `w10-text-watermarking` | 52 | 54 | 54 | 120 | S06, S14 |
| `w10-problems` | 27 | 27 | 27 | 60 | — |
| `w11-llm-membership` | 50 | 50 | 50 | 120 | — |
| `w11-problems` | 30 | 34 | 34 | 60 | S05, S08, S28, S29 |
| **Total** | **236** | **248** | **248** | **540** | 12 |

Every one of the 12 extra pages is a density or overflow split (DESIGN_SYSTEM §1). Each split divides its parent row's minutes, so every section budget and the 540-minute total are as planned. No planned row was dropped, merged or reordered.

## ID → page maps

The order is the plan order. A suffixed ID is one page of a split row.
- **W9 lecture:** S01–S12 → p1–12; S13a/b → p13/14; S14–S22 → p15–23; S23a/b → p24/25; S24–S42 → p26–44; S43a/b → p45/46; S44–S51 → p47–54.
- **W9 problems:** S01–S03 → p1–3; S04a/b → p4/5; S05–S18 → p6–19; S19a/b → p20/21; S20–S22 → p22–24; S23a/b → p25/26; S24–S26 → p27–29.
- **W10 lecture:** S01–S05 → p1–5; S06a/b → p6/7; S07–S13 → p8–14; S14a/b → p15/16; S15–S52 → p17–54.
- **W10 problems:** S01–S27 → p1–27.
- **W11 lecture:** S01–S50 → p1–50.
- **W11 problems:** S01–S04 → p1–4; S05a/b → p5/6; S06–S07 → p7–8; S08a/b → p9/10; S09–S27 → p11–29; S28a/b → p30/31; S29a/b → p32/33; S30 → p34.

Section ranges, minutes and line pointers are in the leaf `OUTLINE.md`.

## Source → ID maps

- **W9 lecture.**
  - `backup/02-generative/llm.html` pp5–14, 17, 23, 31–32, 35, 40, 49–51 and 69–77 → S04–S24 (tokens, next-token prediction, logits/softmax, chain rule, sum/mean loss, perplexity).
  - `backup/03-memorization/memorization-llm.html` pp10–20 and 26 → S25–S45 (canaries, rank, exposure, threshold, repeated draws).
  - Hayes et al. NAACL 2025 Fig. 2 (cropped) → S44.
  - Omitted: memorization-llm pp21–25 (search/extraction branches), the p14 invariance claim and every extraction procedure (out of scope). The omissions are recorded in note S36.
- **W9 problems** (`exam/final26.tex` P2).
  - 132–137 → S04b.
  - 139–143 → S05–S06; 161–165 → S07–S08.
  - 145–146 (equal-variance sentence only) → S11; 173–181 → S13–S16.
  - 148–153 → S19a–S20; 183–187 → S21–S22.
  - **Omitted:** the unequal-variance part of (b) (145 first sentence, 146 hint, solution 167–171). The omission is visible on S10/S11, and the note quotes the original.
  - The toy numbers on S17, S23a and S23b are new (E07) and labelled "not exam data".
- **W10 lecture** (`backup/06-watermark/watermark.html`).
  - p13 → S04, S07; p14 → S08–S09; p15 → S10–S11 (δ renamed η).
  - pp16–18 → S12–S15; p19 → S21, S26; p20 → S22.
  - pp21–22 → S24–S26, S29: moments only. The baseline theorem "z is standard normal" is **not taught**; normality is called approximate.
  - p23 → S31–S32; p117 → S46–S47 (qualitative).
  - p116 (tournament sampling) is **omitted** (E18).
  - `llm.html` pp31–32 and 69–77 → S06a/b (recall).
  - Dathathri et al. Nature 2024 Fig. 1 → two disclosed crops on S45 and S46.
- **W10 problems** (`exam/hw4.tex` P2).
  - 96–107 → S04, S05, S07, S08; 109–116 → S12, S15.
  - 123 → S06; 123–130 → S09–S10; 132–135 → S13.
  - 136–139 **repaired** → S14, S16, S18, S26.
  - 140–146 → S19, S20, S23.
  - Part (c) (line 117) is **omitted**. The toy ε = ln 2, δ = 0.1 is new (E12).
- **W11 lecture** (`backup/04-mia/mia5-llm.html`).
  - p7 → S04/S06; p8 → S11–S14; p9 → S15–S18.
  - pp49–53 → S23–S29 (Proposition 5 not adopted).
  - p65 → S36–S41.
  - pp23–25 and pp35–36 are **omitted**: no reference-contrast R and no Ref cells; LiRA is recalled conceptually on S19 only.
  - Duan et al. 2024 Table 1, Table 3, pp7–8 and Fig. 4 → S36–S41; Shi et al. Min-K Eq. 1 → S24–S26.
- **W11 problems** (`exam/hw4.tex` P3).
  - 156–161 → S04–S05a, with a labelled clarification on S04, S05a, S05b and S06; the original wording is in note S04.
  - 163–166 and 199 → S06–S08a.
  - 168–175 → S10, S12; 201–207 → S13–S18; 209–211 → S19–S20.
  - 177–182 → S22–S23; 214 → S24–S25.
  - Part (d) (184–192, 216–224) is **omitted** and described only in note S22.

## Deviations (layout and notation; no change to argument, facts, scope or time)

- **W9 S44 title.** Shortened to "Sampling Matches the Calculation in This Setup" so it fits on one line with the figure. The claim is unchanged.
- **W9 S30 tie rule.** A code-order tie rule is used, labelled as an adaptation. The note gives the paper's ≤-count, under which both tied codes get rank 6.
- **W9 S49.** The answer card is rebuilt as a flow chain (`e86efb0`).
- **W10 S29.** The normal-curve exhibit is replaced by a flow chain (exact model → standardize → approximation), which keeps the "approximation only" framing.
- **W10 S41.** This answer page has a declared-limits list and no figure. Flag it if you want an exhibit.
- **W10 SynthID figure.** E11 allowed either one crop or separate disclosed crops; two separate crops are used.
- **Our own derivations,** each checked by script:
  - W10: the η → 0 limit (S15) and the 2/11 counterexample (S14b);
  - W10 problems: the |J| flip remark (S12);
  - W11 problems: the crossing CDF pair (S08b, S28a) and the n = 4 staircase (S05b).
  
  Each is labelled as the speaker's.
- **W11 problems notation.**
  - `Adv(A_τ)` is written `J_τ`.
  - The layer-cake proof renames the solution's outer `t`/inner `s` to `x`/`t`, so `t` stays the threshold.
  - Part (c) is given as a direct proof via the attained maximum; the note keeps the original contradiction argument.
- **Cites.** Baseline paths, E-IDs and check-script mentions stay in the notes, with one exception: the W11 problems S29b slide cite keeps "job evidence E16", as folder 2 does.
- **Sympy is not installed.** Every symbolic identity is checked with exact `Fraction` polynomial arithmetic plus numeric grids.

## Source repairs and plan issues (for your decision)

1. **`exam/hw4.tex` line 138 needs a larger repair than E12 describes.** Besides the inequality direction, the δ term has the wrong sign: the source prints −δe^{−ε}, and the correct term is +δe^{−ε}. W10 problems S14 shows both corrections. Line 142 and the final bound already agree with the corrected form. The note also discusses two gaps in the printed solution: "attained where both inequalities are tight" is asserted without proof, and the solution divides by e^ε − e^{−ε}, which is 0 at ε = 0. Please confirm the repair against the source.
2. **`exam/hw4.tex` line 98 is defective as written.** "…that tries to distinguish" has no object. The note quotes it verbatim with a bracketed remark and supplies nothing.
3. **W11 x-notation.** `x` is both the ROC FPR axis and the token `x_t`. The two uses are kept apart by context only. Reconciling them across W9–W11 would change notation in three decks, so I have left it to you.
4. **W11 Min-K count.** `max(1, ⌈κT⌉)` is redundant for κ ∈ (0, 1] and T ≥ 1. The plan's form is kept, and the note says it is redundant.

## Unverified or unsourced statements (flagged, not filled from memory)

- **W9 S43–S45 (Hayes Fig. 2).** The sources read do not state:
  - the decoding scheme;
  - the definition and confidence level of the band (the slide says "confidence level not stated");
  - whether the curve is a mean or a median.
- **W9 problems S09.** The Neyman–Pearson lemma is stated as interpretation (most powerful at its size for the exact laws). It has no evidence row; the W8 problem session covers NP.
- **W10 S47.** "Quality-preserving vs detectability-trading configurations" and "low latency overhead" are qualitative paraphrases of Dathathri et al. p2. Please confirm them against E11. An attributed quote on S41 was removed because it could not be verified.
- **W10 problems S15 and note.** The Kairouz–Oh–Viswanath attribution appears only as the homework's own wording. It is not verified, and nothing relies on it.
- **W10 problems S06/S09.** The statement that the coin is drawn "after the release, the same way in both worlds" is our modelling of hw4's "independent coin".
- **W11 problems.** The note S28b clipping remark (clipping puts an atom at B, so the loss law is no longer continuous) is labelled ours. The S16 justification for swapping the integration order is standard calculus stated by the speaker. Neither comes from evidence.
- **W11 lecture.** None. Every Duan number was checked against the PDF (pp7–8, Tables 1 and 3). S37 says "selected cells", because GitHub zlib .690 is the highest 12B cell. The S40 overlap percentages are in the note only, and the S39 bar is undated.

## Checks (at `604d2d6`, from the repo root)

- **Folder checks.** All six `checks/check-*.py` scripts, run with `python3 -I`, print ALL PASS.
- **IDs.** Comment IDs, `data-slide-id`, titles and order agree between each deck and its note.
- **Script coverage.** The scripts verify:
  - all numbers and identities shown on the slides;
  - the section budgets and the 120/60 elapsed time;
  - the boundary cases: rank ties and endpoints; η → 0 and g ∈ {0, 1}; the finite binomial tail; ε = 0 and δ = 0; the CDF endpoints, moments and maximum;
  - the inline SVG coordinates against their formulas.
  
  No script inspects the raster figures or label placement. The leaf `OUTLINE.md` lists the coverage per deck.
- **Lint.** `scripts/lint-deck.py` reports `ok` on all 12 HTML files.
- **Outlines.** `scripts/outline-lint.py` reports 0 stale or missing pointers, plus the 7 ambiguous-basename warnings that predate this job.
- **Prose review prompts.** `find-wordy`/`find-dense` raised these, all reviewed and kept as §1 bounded exceptions that render cleanly:
  - W9 S44 and W9 problems S23b: plot keys;
  - W9 S29, S30, S33 and S34: chip labels;
  - W10 S14b: math tokens;
  - W10 problems S06, S07, S08 and S25.
- **Vertical fit.** `bottom.sh` shows 0 SCROLL in all six decks. The tightest page is W9 problems p24, with 10 px of slack.
- **Footers and print.** `live-footer.sh` shows 0 overlaps. `print-scale.py` gives 960 × 540 pt pages.
- **Notes.** `note-narrow.sh` at 415 px shows 0 unclipped overflows in all six notes. None has a `katex-error` or an orphan entity.

## Render coverage

- **Workers.** Each worker read every page of its deck at `-r 60` and re-read the pages it fixed.
- **Integrator.** I read all 248 main pages at `-r 60` after the merge. The only layout defect was W9 S49 (unequal boxes); I fixed it and re-read p52.
- **Hayes figure.** W9 p47 was also read at `-r 150`, and its axis labels are legible.
- **Spot checks.** Against the check outputs and sources I confirmed:
  - the W10 tails (normal ≈ .00135, exact ≈ .00176);
  - the W10 problems ceilings and corner (.3, .7, gap .4);
  - W11 AUC 0.760 and TPR 0.092;
  - (0.999)^1000;
  - the W11 problems values h(0.2) = −0.0704, h(0.75) = 0.103 and Δ = 1/60.

Type sizes and spacing are canonical; no fix shrinks type.

## Shared surfaces (P7)

- **Leaf `OUTLINE.md`.** Status is built, in review. It contains the notation, the files table, 248 pages / 540 min, the per-deck section tables with line pointers, sources, omissions and repairs, figure provenance and check coverage.
- **`lectures/OUTLINE.md`.** Folder 3 is now built, approved (review-r2) and integrated; folder 4 is built, in review. The W9–W11 deck rows are filled in. The totals now read: weeks 1–11, 887 main pages (586 lecture + 301 problem), 1980 min.
- **`courses/privacy/OUTLINE.md`.** Weeks 1–8 approved and integrated, 9–11 in review, 12–14 planned.
- **Root `OUTLINE.md`.** The folder-3 status is updated, and there is a new folder-4 line plus three lookup rows.
- **Not edited:** the folder-3 leaf, and folders 5–6 (they stay planned).
