# privacy/lectures/03-membership-inference/ — Membership inference (W7–W8)

**Status: built, approved in folder review and integrated on the course branch** (job `2026-12-23-privacy-w07-w08`, `review-r2`, folder 3 of the 14-week course map). The style follows folders 1–2: rigorous mode, setup → intuition → qualified theorem → proof on slides with one logical step per page → worked example. Every lecture runs 120 min and every problem session 60 min. Section budgets are listed below and match the paired notes.

Archived source (read-only): `../backup/04-mia/` (`mia1-foundations.html`, `mia3-theory.html`, `mia4-modern.html`). Historical problems are adapted from the 2026 midterm (`../../exam/midterm26.pdf`, TeX `../../overleaf/hw_exam/midterm26.tex` lines 155–246) and Homework 4 (`../../exam/hw4.tex`, Problem 1, lines 35–91). The exam and archive files are unchanged.

Shared notation (all four decks):
- Membership: IN `= 1`, OUT `= 0`; laws `P_0, P_1` with densities `p_0, p_1`, likelihood ratio `Λ = p_1/p_0`.
- Error coordinates: `x` = FPR, `y` = TPR; in W7 `β` is the FNR. Signed advantage `J = y − x`.
- Tests `φ` with size `α(φ)` (target `α_0`), power `π(φ)`, threshold `τ ≥ 0` and boundary coin `γ`.
- DP: `ε` (never `\epsilon`), `δ`, event `S`; add/remove neighbours `D_0 = D`, `D_1 = D ∪ {z}`.
- W8: loss `ℓ` with bound `B`, true-label confidence `p`, logit-scaled score `s`, fitted `μ_I, σ_I, μ_O, σ_O`, normal CDF `Φ`, risks `R_train`, `R_pop` and gap `Δ`.
- W7 problems keep the exam's `q = P_0(S)` (FPR) and `p = P_1(S^c)` (FNR). W8 problems rename the homework's power `β` to `π` (stated on S04).

## Files

| Week | Deck | Note | Slides | Time | Topic |
|---|---|---|---|---|---|
| 7 | `w07-membership-testing.html` | `w07-membership-testing-note.html` | 52 | 120 | Membership experiment, Neyman–Pearson test and proof, DP testing bounds and ROC ceiling, priors and low-FPR evaluation |
| 7 | `w07-problems.html` | `w07-problems-note.html` | 29 | 60 | Midterm 2026 Q2(a–e): DP error bounds, vacuous guarantee, a three-output mechanism, δ_min at ε = ln 2 |
| 8 | `w08-loss-lira.html` | `w08-loss-lira-note.html` | 54 | 120 | Loss attacks, bounded-loss gap theorem, per-record reference intuition, Gaussian LiRA derivation, exact toy ROC |
| 8 | `w08-problems.html` | `w08-problems-note.html` | 31 | 60 | HW4 Problem 1(b–c) with a supplied exact-size threshold: optimality and uniqueness of the likelihood-ratio test |

The four decks have 166 main pages: 106 lecture and 60 problem. With the paired notes they total 2 × (120 + 60) = 360 authored minutes.

Slides carry `data-slide-id` (plan row IDs). Each note `<article>` has the same ID, title and order. A split slide divides its ID into suffixed pages (`S17a/S17b`); a later split of an unsuffixed `S05` adds `S05b`; a later split of a suffixed `S24a` adds `S24a2`. Every slide and article is preceded by a `<!-- Sxx — Title -->` comment.

Checks: `checks/check-w07-membership-testing.py`, `check-w07-problems.py`, `check-w08-loss-lira.py`, `check-w08-problems.py`, one per deck in the order above. Run them from the repo root with `python3 -I`; each prints PASS lines and `ALL PASS`. They verify the numbers and identities shown on the slides, the section budgets and elapsed times, and that the deck's and note's comment IDs and `data-slide-id` attributes agree. The W7 lecture script also asserts the generated S08, S17b and S34 polylines against the deck, and the W7 problems script the S08 polygon. The W8 lecture script only generates its plot coordinates (`--plots`); it does not compare them with the HTML. Figures: `figs/lira-per-example-hardness.png` (Carlini et al. Fig. 3, S21) and `figs/lira-logit-scaling.png` (Fig. 4, S29), both uncropped; all other diagrams are inline SVG/HTML by the speaker.

---

## w07-membership-testing.html — Membership inference as testing (120 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| **Membership experiments** | S01–S09: one record changes, observation, two worlds and decisions, thresholds trace a ROC, signed advantage | 1–9 | 20 | `:63-249` |
| **Optimal tests** | S10–S27: testing problem, likelihood ratio, NP test, threshold and coin, three-point example, NP lemma and proof, scope | 10–28 | 40 | `:279-540` |
| **DP limits** | S28–S40: both DP directions, two linear constraints, ROC ceiling, low/high FPR, randomized tests, δ at zero FPR, one ROC cannot certify | 29–41 | 35 | `:559-748` |
| **Reading errors** | S41–S46: prior and precision, 100 of 10,000, low-FPR corner, fit/select/evaluate, failed attack inconclusive | 42–47 | 15 | `:767-857` |
| Synthesis | S47–S51 | 48–52 | 10 | `:874-939` |

Signed advantage: S09 `:249`. NP test: S13 `:323`. Theorem with proof on slides: the Neyman–Pearson lemma, randomized form (S18 `:441`, setup → route → steps 1–5 → recap S19–S26 `:455-530`). DP bounds: the two directions S30–S31 `:588-598`, ROC ceiling S33 `:618`, randomized tests S37 `:690`, refuting a claim S40 `:748`.

## w07-problems.html — Testing and approximate DP: historical problems (60 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| **Deriving the bounds** — M26 Q2(a) | S01–S09: errors as events, attempt (p5), the two lower bounds, error-coordinate plot, algebra check | 1–9 | 20 | `:50-211` |
| **Vacuous guarantee** — M26 Q2(b) | S10–S13: attempt (p11), reduction to nonnegativity, permitted not guaranteed | 10–13 | 10 | `:222-255` |
| **Finite mechanism** — M26 Q2(c–e) | S14–S25: three outputs, errors of S = {1,2} (attempt p17), pure DP fails (attempt p19), δ_min = 1/2 (attempt p21) with all 8 events | 14–25 | 25 | `:285-433` |
| Solution checks | S26–S29 | 26–29 | 5 | `:444-496` |

The two bounds: S06 `:154`, S07 `:165`. δ_min proof: necessity S22 `:400`, both orders over all 8 events S23–S24 `:411-422`, both bounds S25 `:433`. The correction of the original Q2(a) solution is labelled on S06, S07 and S09 and summarised on S28 `:482`.

## w08-loss-lira.html — From loss attacks to LiRA (120 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| **Loss attacks** | S01–S07: classifier probabilities, cross-entropy, loss threshold rule, low loss is not proof | 1–7 | 15 | `:78-254` |
| **A limited gap theorem** | S08–S18: training vs fresh draw, generalization gap, bounded loss, advantage = normalized gap and proof, equal means ≠ equal laws | 8–18 | 25 | `:280-417` |
| **Reference intuition** | S19–S22: repeated training, difficulty vs separation (Fig. 3), same score different evidence | 19–22 | 10 | `:446-489` |
| **LiRA derivation** | S23–S41: reference models, IN/OUT samples, true-label confidence, logit scaling (Fig. 4), fitted laws, Gaussian log-ratio, threshold at target FPR, five-stage chain | 23–41 | 40 | `:524-882` |
| **ROC example** | S42–S49: OUT quantile, IN tail power, theoretical ROC, zero observed FPs, validation | 42–49 | 20 | `:898-1027` |
| Synthesis | S50–S54 | 50–54 | 10 | `:1045-1113` |

LOSS rule: S06 `:235`. Theorem with proof on slides: a bounded-loss attack's signed advantage equals the normalized gap (S13 `:354`, proof S14–S16 `:366-386`; limits S17–S18 `:395-417`). Gaussian log-ratio: S33–S36 `:757-789`, direction under mean order S37 `:804`. Threshold at target FPR: S39 `:845`. Toy ROC: S44–S47 `:928-992`.

## w08-problems.html — Proving the likelihood-ratio test (60 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| **Supplied experiment** — HW4 P1 setup | S01–S07b: β → π, supplied exact-size τ* > 0, scope (part (a) excluded), Gaussian example | 1–8 | 10 | `:61-181` |
| **Optimality** — HW4 P1(b) | S08–S17: task, attempt (p11), outline, steps 1–5, recap | 9–18 | 25 | `:211-335` |
| **Uniqueness** — HW4 P1(c) | S18–S25: task, attempt (p21), exact size, I = 0 a.e., off the threshold, boundary forced to zero, a.e. conclusion | 19–27 | 20 | `:344-434` |
| Solution checks | S26–S29 | 28–31 | 5 | `:448-498` |

Supplied premise: S05 `:136`. Optimality proof: outline S11 `:247`, steps S12–S16 `:263-324`, recap S17 `:335`. Uniqueness: S21–S23 `:376-398`, boundary S24a–S24b `:409-423`, conclusion S25 `:434`. The correction of the `../../exam/hw4.tex` line 83 wording is labelled on S16; the adaptation is summarised on S28 `:484`.
