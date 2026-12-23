# privacy/lectures/04-llm-privacy/ — LLM privacy (W9–W11)

**Status: built, approved in folder review and integrated on the course branch** (job `2026-12-24-privacy-w09-w11`, `review-r3`, folder 4 of the 14-week course map). The style follows folders 1–3. The lectures use rigorous mode: setup → intuition → qualified statement → proof on slides with one logical step per page → worked example. Each problem session goes task → attempt page → stepwise solution → checks. Every lecture runs 120 min and every problem session 60 min. Section budgets are listed below and match the paired notes.

Archived source (read-only): `../backup/02-generative/llm.html` (W9 background and W10 recall), `../backup/03-memorization/memorization-llm.html` (W9 canaries and exposure), `../backup/06-watermark/watermark.html` (W10) and `../backup/04-mia/mia5-llm.html` (W11). The historical problems come from the 2026 final (`../../exam/final26.tex` Problem 2, lines 132–187) and Homework 4 (`../../exam/hw4.tex` Problem 2, lines 96–146, and Problem 3, lines 156–214). The exam and archive files are unchanged.

Shared notation:
- **Language model.** Tokens `x_1, …, x_T`, prefix `x_{<t}`, model `p_θ`. Sequence likelihood is a chain-rule product. Losses are `L_sum` and `L_mean` (natural log), and perplexity is `exp(L_mean)`.
- **Canaries.** Candidate space of size `N`, rank `r`, and exposure `E = log₂ N − log₂ r` bits.
- **Watermarking (W10).** Green-list fraction `γ`, base green mass `g`, logit boost `η > 0`, multiplier `b = e^η`, normalizer `Z = 1 + (b−1)g` and promoted mass `q_G = bg/Z`. Detection uses the green count `C` over `n` scored tokens and `z = (C − nγ)/√(nγ(1−γ))`. Tokens are shown as A/B/C/D.
- **Membership.** Error coordinates are `x` = FPR and `y` = TPR, with signed advantage `J = y − x`. DP uses `ε` (never `\epsilon`), `δ` and `a = e^ε`. In W11 the ROC `x` and the token `x_t` are kept apart by context.
- **W9 problems.** Likelihood ratio `Λ = f_in/f_out`, threshold `τ > 0`, Gaussian `μ_in, μ_out, σ`, normal CDF `Φ` and target FPR `α`.
- **W11 Min-K.** Fraction `κ`, with `⌈κT⌉` selected positions.
- **W11 problems.** Bounded loss on `[0, B]`, CDFs `F_1` (member) and `F_0` (nonmember), risks `R_train`, `R_pop` and gap `Δ`. The homework's `Adv(A_τ)` is written `J_τ`, with `h(τ) = F_1(τ) − F_0(τ)`.

## Files

| Week | Deck | Note | Slides | Time | Topic |
|---|---|---|---|---|---|
| 9 | `w09-llm-memorization.html` | `w09-llm-memorization-note.html` | 54 | 120 | Tokens, next-token prediction, softmax, sampling, pretraining/SFT; chain-rule likelihood, loss, perplexity; canaries, rank, exposure and threshold; repeated-draw probability (Hayes et al. 2025) |
| 9 | `w09-problems.html` | `w09-problems-note.html` | 29 | 60 | Final 2026 P2(a), equal-variance (b), (c): Gaussian log-likelihood ratio, cutoff, ROC at a chosen FPR |
| 10 | `w10-text-watermarking.html` | `w10-text-watermarking-note.html` | 54 | 120 | Green-list promotion with proof, toy-null green count, z-score and exact tail, length trend, SynthID context (Dathathri et al. 2024) |
| 10 | `w10-problems.html` | `w10-problems-note.html` | 27 | 60 | HW4 P2(a–b): DP event ceilings, repaired complement ceiling, combined advantage bound, ε = 0 case |
| 11 | `w11-llm-membership.html` | `w11-llm-membership-note.html` | 50 | 120 | Membership setting, sequence-loss score, Min-K token score, matched evaluation (Duan et al. 2024), low-FPR reporting |
| 11 | `w11-problems.html` | `w11-problems-note.html` | 34 | 60 | HW4 P3(a–c): threshold advantage as a CDF gap, layer-cake identity with proof, leakage lower bound |

The six decks have 248 main pages (158 lecture, 90 problem) and 248 note articles. Together they total 3 × (120 + 60) = 540 authored minutes.

Slides carry `data-slide-id` (plan row IDs). Each note `<article>` has the same ID, title and order. A split slide divides its ID into suffixed pages (`S13a/S13b`), and its minutes divide the parent row. Every slide and article is preceded by a `<!-- Sxx — Title -->` comment.

Checks: `checks/check-w09-llm-memorization.py`, `check-w09-problems.py`, `check-w10-text-watermarking.py`, `check-w10-problems.py`, `check-w11-llm-membership.py`, `check-w11-problems.py`, one per deck in the order above. Run them from the repo root with `python3 -I`; each prints PASS lines and `ALL PASS`. Each one verifies:
- the numbers and identities shown on the slides;
- the section budgets and elapsed times;
- that the deck's and note's comment IDs, `data-slide-id` attributes, titles and order agree, and the `1 / N` total.

Where sympy is unavailable, the identities are checked with exact `Fraction` polynomial arithmetic plus numeric grids. These SVG coordinates are re-parsed from the deck and compared with their formulas:
- W9 problems: S17 and S23b curves, ticks and markers;
- W10 lecture: the S09/S16/S18/S23/S39 bars;
- W10 problems: the S22 lines, polygon and dots, and the S24 bars;
- W11 lecture: the S13/S15/S23/S27/S37 bars, S19 and S38 curves, S20/S28 marks and S35 windows (generated fragments must occur verbatim in the deck);
- W11 problems: every CDF, `h` and staircase path.

The W9 lecture script is the exception: with `--plots` it only generates the coordinates of its S07/S11, S20, S22, S31 and S42 figures, which were pasted into the deck; it does not compare them with the deck's SVG. Those figures were checked on the renders only.

No script inspects the raster figures, label placement or the rendered layout; those were checked on the renders.

Figures (all cropped from the cited paper):
- `figs/hayes2025-fig2.png` — Hayes et al., NAACL 2025, Fig. 2, on W9 S44.
- `figs/synthid2024-fig1-gen.png` — Dathathri et al., Nature 2024, Fig. 1 generation panel, on W10 S45.
- `figs/synthid2024-fig1-det.png` — Fig. 1 detection row, on W10 S46.
- `figs/duan2024-fig4.png` — Duan et al. 2024, Fig. 4, on W11 S40.

All other diagrams are inline SVG/HTML by the speaker.

---

## w09-llm-memorization.html — LLM foundations and memorization (120 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| **Language-model background** | S01–S15: training vs generation, tokens, records, next-token prediction, logits, embeddings, causal context, softmax, sampling, pretraining (S13a/b), SFT, context ≠ update | 1–16 | 40 | `:95-445` |
| **Likelihood and loss** | S16–S24: chain rule and proof, negative log, mean loss, perplexity, toy 1/16 → 2.52 (S23a/b), low loss is ambiguous | 17–26 | 20 | `:471-635` |
| **Controlled canaries** | S25–S36: canary, template, comparable scores, rank, tie rule, exposure, rank 2 of 16 = 3 bits, list budget ↔ threshold and proof, no universal verdict | 27–38 | 30 | `:657-903` |
| **Probabilistic measurement** | S37–S45: fixed prefix/suffix, greedy vs stochastic, no-match products, 1% accumulates, Hayes et al. (S43a/b, Fig. 2 on S44), conditional scope | 39–48 | 20 | `:925-1094` |
| Synthesis | S46–S51 | 49–54 | 10 | `:1114-1204` |

Chain rule: S18 `:504`, proof S19 `:515`. Exposure: S31 `:774`. Threshold relation: S34 `:854`, proof S35 `:893`. Repeated draws: S41 `:1000`. Hayes figure: S44 `:1084`. Recap: S47 `:1129`. The code-order tie rule (S30 `:758`) is labelled an adaptation; the note gives the paper's ≤-count alternative.

## w09-problems.html — Gaussian score tests: historical problems (60 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| **Gaussian likelihood ratio** — F26 P2(a) | S01–S09: LiRA recall (S04a/b), task, attempt (p7), quadratic terms, log scale ratio, model-specific evidence | 1–10 | 20 | `:50-179` |
| **Equal-variance boundary** — F26 P2(b) | S10–S17: task, attempt (p13), cancellation, monotone ratio, cutoff, strict conventions, midpoint figure | 11–18 | 20 | `:200-281` |
| **ROC and interpretation** — F26 P2(c) | S18–S26: ROC recall (S19a/b), attempt (p22), OUT quantile, IN law, toy at FPR 0.001 (S23a/b), not a certificate | 19–29 | 20 | `:308-457` |

Log-ratio: S07–S08 `:160-169`. Cutoff: S15 `:260`; strict vs non-strict: S16 `:270`. ROC: S21–S22 `:355-366`; toy (`c ≈ 1.910`, TPR ≈ 0.138, new classroom arithmetic): S23a–S23b `:377-388`. The unequal-variance part of (b) is omitted; this is noted on S11 `:208`, and the note quotes the original wording.

## w10-text-watermarking.html — Text watermarking: mechanism and detection (120 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| **Origin and motivation** | S01–S06b: inserted at generation, origin vs membership, logits recall and sampling change (S06a/b) | 1–7 | 15 | `:77-233` |
| **Probability promotion** | S07–S19: green list, green mass, boost, normalizer, promoted mass, gain and strictness (S14a/b), endpoints, toy `Z = 1.4`, single step only | 8–21 | 30 | `:254-487` |
| **Toy-null detection** | S20–S33: green count, iid null, binomial, mean and variance, z-score, threshold, 65 hits → z = 3, normal approximation, exact tail ≈ .00176, null violations | 22–35 | 30 | `:506-714` |
| **Worked questions** | S34–S43: ln 3 boost → 3/4, length → √n trend, positive detection ≠ truth, no detection ≠ human, error targets | 36–45 | 25 | `:729-881` |
| **SynthID context** | S44–S47: generation interface (Fig. 1 crop), detection without the LLM (crop), deployment goals | 46–49 | 10 | `:895-931` |
| Synthesis | S48–S52 | 50–54 | 10 | `:945-998` |

Proposition and proof on slides: S10–S15 `:329-395` (promoted mass S13 `:366`, gain S14a `:376`, strictness and the 2/11 counterexample S14b `:385`, endpoints and the η → 0 limit S15 `:395`). Toy-null moments: S24–S26 `:594-615`. Exact tail: S30 `:669`. Length trend: S38–S39 `:782-792`. The baseline theorem "z is standard normal" is not taught; only mean 0 and variance 1 are proved, and normality is called approximate (S29 `:652`).

## w10-problems.html — DP limits on membership tests: historical problems (60 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| **DP event bounds** — HW4 P2(a) | S01–S10: fixed neighbours, DP recall, post-processing, task, attempt (p8), two ceilings | 1–10 | 22 | `:55-209` |
| **Combining the bounds** — HW4 P2(b) | S11–S20: signed gap, loose bound, repaired complement ceiling, task, attempt (p16), two retained bounds, sum, ε = 0 | 11–20 | 26 | `:220-322` |
| **Geometry and checks** | S21–S27: ROC ceilings, toy gap 0.4, clipped loose bound, no attack constructed, recap | 21–27 | 12 | `:334-455` |

Ceilings: S09–S10 `:198-209`. Repair of `../../exam/hw4.tex` line 138 (direction and δ sign): S14 `:251`. Combined bound without dividing by `a − 1`: S17–S19 `:290-312`. ε = 0: S20 `:322`. Toy (ε = ln 2, δ = 0.1, new): S22–S24 `:342-387`. Part (c) is omitted.

## w11-llm-membership.html — LLM membership inference and evaluation (120 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| **Membership setting** | S01–S09: training stage, unit, score interface, membership vs reproduction, shared language, test rates | 1–9 | 20 | `:87-299` |
| **Sequence-loss score** | S10–S21: supplied text, sum and mean loss, length conventions, easy language, LiRA recall, threshold, matched evaluation | 10–21 | 30 | `:329-599` |
| **Token-level score** | S22–S31: hidden unlikely tokens, Min-K selection and rounding, toy with shared mean loss 1, κ = 0.25, rare language, controls | 22–31 | 25 | `:617-810` |
| **Matched evaluation** | S32–S45: source mismatch, matched context, near duplicates, Duan et al. selected cells, AUC vs low FPR, temporal shift (Fig. 4 on S40), choose vs evaluate, uncertainty, failed attack ≠ DP | 32–45 | 35 | `:828-1121` |
| Synthesis | S46–S50 | 46–50 | 10 | `:1138-1213` |

Sequence loss: S13–S16 `:391-478`. Min-K: S24–S26 `:661-689`, toy S27–S28 `:700-736`. Duan results: S36–S41 `:918-1047`. Low-FPR reporting: S43 `:1084`. Sole global recap: S49 `:1195`. Reference-model contrast and LiRA cells are not taught; LiRA is recalled conceptually on S19 `:550`.

## w11-problems.html — Generalization gap and threshold leakage (60 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| **Bounded-loss experiment** — HW4 P3(a) | S01–S08b: averaged experiment (labelled clarification), marginal laws and staircase (S05a/b), task, attempt (p8), CDF gap = signed advantage, crossing CDFs (S08a/b) | 1–10 | 15 | `:57-209` |
| **Layer-cake identity** — HW4 P3(b) | S09–S20: task, layers, attempt (p14), outline, steps 1–4, recap, both worlds, signed area = gap | 11–22 | 25 | `:240-377` |
| **Leakage lower bound** — HW4 P3(c) | S21–S30: task, attempt (p25), attained maximum, rectangle bound, toy example, small gap is no upper bound (S28a/b), chain and DP contrast (S29a/b) | 23–34 | 20 | `:388-554` |

Gap identity: S08a `:198`. Layer-cake proof: outline S13 `:303`, steps S14–S17 `:317-348`, recap S18 `:358`. Lower bound: S24–S25 `:423-434` (direct proof; the note keeps the original contradiction argument). Toy `F_1 = 2t − t²`, `F_0 = t²`: S26–S27 `:445-473`. Part (d) (Gaussian) is omitted.
