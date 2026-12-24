# privacy/lectures/05-data-removal/ — Data removal (W12–W13)

**Status: built, approved in folder review and integrated on the course branch** (job `2026-12-24-privacy-w12-w13`, `review-r3`, folder 5 of the 14-week course map). The style follows folders 1–4. The lectures use rigorous mode: setup → intuition → qualified statement → proof on slides with one logical step per page → worked example. Each problem session goes task → attempt page → stepwise solution → checks. Every lecture runs 120 min and every problem session 60 min. Section budgets are listed below and match the paired notes.

Archived source (read-only): `../backup/05-unlearning/` (W12 and W13 background). The historical problems come from Homework 4 (`../../exam/hw4.tex` Problem 4, lines 232–290, and Problem 5(b)–(c), lines 296–343). The exam and archive files are unchanged.

Shared notation:
- **Deletion.** Dataset `D`, size `n ≥ 2`, deleted record `z`, alternative choice `z'`, loss `ℓ(θ; z)`. Full objective `F = (1/n)Σ ℓ(·; z_i)`; retained objective `R_z = F − ℓ_z/n` (same denominator `n`, no regularizer). Minimizers `θ_o` (original) and `θ_r` (retrained); `g_z = ∇ℓ(θ_o; z)`.
- **Updates.** Hessians `H_F`, `H_R` at `θ_o`, always subscripted. Influence update `θ_I = θ_o + H_F⁻¹g_z/n`; Newton update `θ_N = θ_o + H_R⁻¹g_z/n`; path `F_t = F − tℓ_z/n`, `θ(t)`.
- **Residual theorem.** `λ` (strong convexity of `R_z`), `M` (Hessian Lipschitz), `G` (gradient bound), `ρ_N = MG²/(2λ³n²)`.
- **Gaussian comparison.** Noise `σ`, `N, N′ ~ 𝒩(0, σ²I)`, laws `P` (post-deletion release) and `Q` (specified retraining release), event `S`. DP uses `ε` (never `\epsilon`) and `δ`.
- **W12 problems.** `λ_F` bounds `H_F`. **W13 problems.** `u(D, z)`, `A_0`, `ρ ≤ K/n²`, `K_DP`, `c_δ = √(2 ln(1.25/δ))`.
- **LLM (W13).** `π_θ(y | x)`, fixed full-data reference `p_ref`, `r = log(p_θ/p_ref)`, weight `w = 2 sigmoid(βr)`; forget set `𝓕`, retain set `𝓡`. TOFU's retain-only model is the "retain-only reference"; the deck never writes a bare "reference model" and never uses `σ` for the logistic function.

## Files

| Week | Deck | Note | Slides | Time | Topic |
|---|---|---|---|---|---|
| 12 | `w12-convex-unlearning.html` | `w12-convex-unlearning-note.html` | 56 | 120 | Exact and approximate deletion as release-law comparison; influence vs Newton; Newton residual theorem with proof; classroom Gaussian output-noise comparison, distinguished from Guo et al.'s (2020) objective perturbation |
| 12 | `w12-problems.html` | `w12-problems-note.html` | 32 | 60 | HW4 P4(a–c): path derivative, first-order influence estimate and its error, deletion-choice sensitivity bound |
| 13 | `w13-llm-unlearning.html` | `w13-llm-unlearning-note.html` | 57 | 120 | Forget/retain goals, GA and NPO with gradient weight derivation, TOFU benchmark and NPO results (Maini et al., preprint 2024; Zhang et al., COLM 2024), limits of evaluation |
| 13 | `w13-problems.html` | `w13-problems-note.html` | 28 | 60 | HW4 P5(b–c), repaired: sufficient Gaussian noise scale for a noisy reference, `n⁻²` vs `n⁻¹` scaling |

The four decks have 173 main pages (113 lecture, 60 problem) and 173 note articles. Together they total 2 × (120 + 60) = 360 authored minutes.

Slides carry `data-slide-id` (plan row IDs). Each note `<article>` has the same ID, title and order. A split slide divides its ID into suffixed pages (`S17a/S17b`), and its minutes divide the parent row. Every slide and article is preceded by a `<!-- Sxx — Title -->` comment.

Checks: `checks/check-w12-convex-unlearning.py`, `check-w12-problems.py`, `check-w13-llm-unlearning.py`, `check-w13-problems.py`, one per deck in the order above. Run them with `python3 -I`; each prints PASS lines and `ALL PASS`. Each one verifies:
- the numbers and identities shown on the slides;
- the section budgets, the per-row minutes (split pages summed by parent ID) and elapsed times;
- that the deck's and note's comment IDs, `data-slide-id` attributes, titles and order agree, and the `1 / N` total;
- that neither file contains leaked check output or orphan entity fragments.

Generated SVG fragments are compared verbatim with the deck: W12 lecture S19 path, S22 curves and S48 curves; W12 problems path figures; W13 lecture S22 bars and S23 curve; W13 problems S13 density and S23 curves. No script inspects the raster figures, label placement or the rendered layout; those were checked on the renders.

Figures (all cropped from the cited paper):
- `figs/tofu2024-fig1.png` — Maini et al., preprint 2024 (arXiv 2401.06121v1), Fig. 1, on W13 S30 (p32).
- `figs/npo2024-fig2-utility.png` — Zhang et al., COLM 2024 (arXiv 2404.05868v2, p. 5), Fig. 2 Model Utility panel, on W13 S37 (p41).
- `figs/npo2024-fig2-forget.png` — the same figure's Forget Quality panel, on W13 S38 (p42).

All other diagrams are inline SVG/HTML by the speaker.

---

## w12-convex-unlearning.html — Unlearning as comparison with retraining (56 slides, 120 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| **Deletion target** | S01–S10: exact deletion as equal laws, two-sided approximate deletion, close weights ≠ close laws, utility, named retraining, one-release boundary | 1–10 | 20 | `:66-334` |
| **Influence and Newton** | S11–S23: original denominator, two Hessians, down-weighting path, stationarity and its derivative (S17a/b), tangent extrapolation, retained Newton step, quadratic example | 11–24 | 30 | `:337-586` |
| **Residual proof** | S24–S40: assumptions, residual theorem, route, Steps 1–8, recap, fixed-constant rate, zero curvature variation, residual vs sensitivity | 25–41 | 40 | `:589-868` |
| **Gaussian comparison** | S41–S50: noise both outputs, noisy vs noiseless fails, Gaussian recall, substitution, both inequalities, illustrative pair, Guo's objective perturbation, scope | 42–51 | 20 | `:871-1082` |
| Synthesis | S51–S55 | 52–56 | 10 | `:1085-1155` |

Residual theorem: S26 `:623`; proof route S27 `:636`, Steps S28–S36 `:652-789`, recap S37 `:790`. Gaussian recall: S44 `:934`; release inequalities S46 `:964`. Recap: S52 `:1100`.

## w12-problems.html — Influence deletion: historical problems (32 slides, 60 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| **Setup** | S01–S04b: premises, recall of the fixed dataset and Hessian (S04a/b) | 1–5 | 5 | `:59-177` |
| **Differentiate the path** — HW4 P4(a) | S05–S12: task, attempt (p8), stationarity, product/chain rule, evaluate at `t = 0`, sign, path premise | 6–13 | 18 | `:180-310` |
| **Interpret the approximation** — HW4 P4(b) | S13–S18b: task, attempt (p16), full-Hessian estimate, scalar check (S17a/b), retained Newton premises recalled (S18a), other Hessian's bound not imported (S18b) | 14–21 | 12 | `:313-439` |
| **Bound deletion-choice sensitivity** — HW4 P4(c) | S19–S25: task, attempt (p24), cancellation, operator-norm bound, gradient bound, what it does not compare | 22–28 | 20 | `:442-538` |
| Synthesis | S26–S29 | 29–32 | 5 | `:541-579` |

Path derivative: S10–S11 `:252-298`. Scalar check: S17a–S17b `:373-413`. Newton premises vs Hessian mismatch: S18a–S18b `:414-441`. Sensitivity bound: S23–S24 `:488-510`. The path premise (S12 `:299`) is supplied by the session; the original's strong-convexity argument is quoted in the note.

## w13-llm-unlearning.html — LLM unlearning: forgetting and retention (57 slides, 120 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| **Forgetting and retention** | S01–S10: forget request names records (S04a/b), retention goal, two references, certificate does not transfer, sequence log likelihood, score ≠ output law | 1–11 | 20 | `:104-368` |
| **GA and NPO** | S11–S27: GA, retain term, fixed reference, NPO loss, softplus derivative, ratio derivative (S20a/b), weighted gradient, three weights, β, bounded multiplier | 12–29 | 40 | `:371-719` |
| **One TOFU benchmark** | S28–S40: TOFU setup, custom dataset grid (S29), TOFU Fig. 1 (S30), retain-only reference, three metrics per retained set (S32a) and model utility (S32b), truth ratio (S33a/b), forget quality, p-value caution, NPO Fig. 2 (S37–S38), narrow scope | 30–44 | 30 | `:722-1231` |
| **Limits and evaluation** | S41–S48: suppression vs deletion, finite questions, retention evidence, output scores, selection vs reporting, report boundary, other disclosure routes | 45–52 | 20 | `:1234-1394` |
| Synthesis | S49–S53 | 53–57 | 10 | `:1397-1474` |

NPO weighted gradient: S21 `:568`; weights S22–S23 `:583-649`. TOFU Fig. 1: S30 `:959`. Metrics and model utility: S32a–S32b `:1000-1030`. Forget quality: S34 `:1066`. NPO figures: S37 `:1146`, S38 `:1162`. Post-processing (Dwork & Roth 2014) on S45 `:1320`. Recap: S50 `:1412`.

## w13-problems.html — Gaussian unlearning comparisons: historical problems (28 slides, 60 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| **Setup** | S01–S05: repaired reference, both procedures, supplied residual bound | 1–5 | 8 | `:61-159` |
| **Compare two noisy releases** — HW4 P5(b) | S06–S16: task, attempt (p8), Gaussian recall, residual gap, substitution, both inequalities, why the noiseless reference was repaired, uniform premises, zero residual, what is compared | 6–16 | 26 | `:162-321` |
| **Read the scaling** — HW4 P5(c) | S17–S24: task, attempt (p19), `n⁻²` vs `n⁻¹`, ratio, fixed-constant example, doubling `n`, different questions | 17–24 | 20 | `:324-431` |
| Synthesis | S25–S28 | 25–28 | 6 | `:434-468` |

Noise scale: S11 `:233`; inequalities S12 `:243`. Noiseless counterexample: S13 `:255`. Ratio: S21 `:370`; example S22 `:381`. The original noiseless reference is inconsistent as stated; the repair and the original wording are in the note.
