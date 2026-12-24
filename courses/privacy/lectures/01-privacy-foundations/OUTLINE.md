# privacy/lectures/01-privacy-foundations/ — Privacy foundations (W1–W3)

**Status: built, approved in folder review and integrated on the course branch** (job `2026-12-23-privacy-w01-w03`, `review-r2`, folder 1 of the 14-week course map). Rigorous mode: setup → intuition → qualified theorem → proof on slides, one logical step per page → worked application. Every lecture runs 120 min and every problem session 60 min; section budgets are listed below and match the paired notes.

Archived source (read-only): `../backup/01-dp/` (`dp1-reconstruction.html`, `dp2-pure-dp.html`, `dp3-properties.html`). Historical problems are adapted from `../../exam/hw1.tex`, `../../exam/hw2.tex` and the 2026 midterm; the exam files are unchanged.

Shared notation (all six decks): `ε` (never `\epsilon`), mechanism `M`, datasets `D ≃ D'` under **replace-one** adjacency with public fixed `n`, output event `T`. Randomized response uses `ρ = 1/2 + γ = e^ε/(1+e^ε)`. Laplace uses `Lap(b)` and `Δ₁`. The exponential mechanism uses `𝓡`, `k = |𝓡|`, `u(D,r)`, `Δ`, `Z_D` and gap `G`. Subsampling uses `q = m/n` and `ε' = ln(1 + q(e^ε − 1))`. Later decks restate earlier facts as **Recall** cards rather than pointing across weeks.

## Files

| Week | Deck | Note | Slides | Time | Topic |
|---|---|---|---|---|---|
| 1 | `w01-dp-randomized-response.html` | `w01-dp-randomized-response-note.html` | 55 | 120 | Privacy target, pure ε-DP, randomized response (bit and report vector), unbiased estimation and sample size |
| 1 | `w01-problems.html` | `w01-problems-note.html` | 20 | 60 | HW2 Q1(a–b): categorical and one-hot randomized response |
| 2 | `w02-private-mechanisms.html` | `w02-private-mechanisms-note.html` | 50 | 120 | Sensitivity and clipping, Laplace mechanism, exponential mechanism (privacy and utility), worked decisions |
| 2 | `w02-problems.html` | `w02-problems-note.html` | 21 | 60 | HW1 Q5 (uniform noise) and Q7 (unbounded and clipped means) |
| 3 | `w03-privacy-properties.html` | `w03-privacy-properties-note.html` | 47 | 120 | Post-processing, adaptive composition, group privacy, amplification by fixed-size subsampling, release ledger |
| 3 | `w03-problems.html` | `w03-problems-note.html` | 27 | 60 | Midterm 2026 Q1(a–c): central vs local variance and the sample-size price |

Slides carry `data-slide-id` (plan row IDs). Each note `<article>` has the same ID, title and order. A split slide keeps its ID on the first page; the new page adds a suffix (`S24a/S24b`); a later split of an unsuffixed `S05` adds `S05b`, of a suffixed `S24a` adds `S24a2`. Every slide and article is preceded by a `<!-- Sxx — Title -->` comment.

Checks: `checks/p1_check.py` … `checks/p6_check.py` (one per deck, in deck order above; run from the repo root with `python3 -I`; each prints PASS lines). They verify every number and identity shown on the slides. `p1_check.py` also regenerates the W1 S08/S10 schematic curves; `p3_check.py --plots` regenerates the W2 S12 and S39a plot coordinates. No external figures; all diagrams are inline SVG/HTML by the speaker.

---

## w01-dp-randomized-response.html — Privacy by randomized release (120 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| Motivation and trust | S01–S08: aggregates use every record, differencing attack, unit of protection, trust models, overlapping outputs | 1–10 | 20 | `:86-226` |
| **01 Privacy target** — pure DP | S09–S17: replace-one neighbours, events, definition, lower bound, ratio cap, zero stays zero, product form, exact counts fail, not anonymity | 11–20 | 30 | `:260-408` |
| **02 Randomized response** | S18–S30: mechanism, endpoints, ρ = e^ε/(1+e^ε), RR theorem and proof, report vector theorem and proof | 21–41 | 40 | `:422-718` |
| **03 Statistical utility** | S31–S37b: debiased mean, unbiasedness, variance, Chebyshev, sample size, worked example | 42–52 | 20 | `:747-890` |
| Synthesis | S38–S40: recap table, check question, closer | 53–55 | 10 | `:901-928` |

Definition of ε-DP: S11 `:306`. Theorems with proofs on slides: RR is ε-DP (S23 `:526`, proof S24a–S25 `:539-576`); the report vector is ε-DP (S27 `:627`, outline → four steps → recap S28a–S29c `:640-709`); the estimate is unbiased (S33b `:791`); its variance (S34a–S34b `:805-815`); Chebyshev and the sufficient sample size (S35a–S36 `:826-865`).

## w01-problems.html — Randomized response beyond bits (60 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| Historical task and recall | S01–S02c | 1–4 | 5 | `:71-111` |
| **Categorical response** — HW2 Q1(a) | S03–S09: prompt, attempt (p7), exponential truth weight, one-user ratio, cancellation, k = 3 check | 5–11 | 25 | `:127-214` |
| **One-hot response** — HW2 Q1(b) | S10–S16: prompt, attempt (p14), two bits change, ε/2 per bit, product of two factors, numerical check | 12–18 | 25 | `:228-318` |
| Check and close | S17–S18 | 19–20 | 5 | `:332-355` |

Corrections of the original HW2 solution are labelled on S14–S15; k = 5 and k = 3 numbers are illustrative.

## w02-private-mechanisms.html — Private numerical and discrete releases (120 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| Release objectives | S01–S04 | 1–4 | 10 | `:91-159` |
| **Numerical releases** | S05–S21b: sensitivity (counts, means, histograms), unbounded means, clipping, Laplace density, Laplace mechanism and proof, scalar accuracy, noisy mean | 5–22 | 40 | `:186-466` |
| **Private selection** | S22–S39b: scores, score sensitivity, exponential mechanism and privacy proof, utility bound and proof, expected gap | 23–41 | 40 | `:477-781` |
| **Worked decisions** | S40–S45: three-vote example, sampling vs winner, exact toy loss 4/7, bounds vs observations, choosing a mechanism | 42–47 | 20 | `:791-878` |
| Synthesis | S46–S48 | 48–50 | 10 | `:907-962` |

Theorems with proofs on slides: Laplace mechanism (S13 `:359`, route → four steps → recap S14–S19 `:373-432`); scalar accuracy (S20 `:441`); exponential mechanism privacy (S26 `:576`, route → four steps → recap S27–S32 `:590-650`); high-probability utility (S34 `:693`, proof S35–S37 `:707-729`); expected gap ≤ (2Δ/ε)(ln k + 1) (S38–S39b `:740-781`).

## w02-problems.html — Support, sensitivity and clipping (60 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| Historical tasks and recall | S01–S02 | 1–2 | 5 | `:60-72` |
| **Uniform noise** — HW1 Q5 | S03–S07: prompt, attempt (p5), uncovered interval, no finite ε | 3–7 | 15 | `:105-181` |
| **Unbounded mean** — HW1 Q7(a) | S08–S13: prompt, attempt (p10), strictly disjoint intervals, DP transfer, masses exceed one | 8–13 | 20 | `:193-290` |
| **Clipped mean** — HW1 Q7(b) | S14–S18: prompt, attempt (p16), clip before averaging, sensitivity 2R/n, conditional accuracy | 14–19 | 15 | `:316-397` |
| Check and close | S19–S20 | 20–21 | 5 | `:410-439` |

Corrections of the original HW1 Q5/Q7 solutions are labelled on their solution slides.

## w03-privacy-properties.html — Privacy across a pipeline (120 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| Opening | S01–S04 | 1–4 | 10 | `:83-173` |
| **Privacy properties** | S05–S21: post-processing, adaptive composition, budget sharing, caching, group privacy | 5–22 | 50 | `:193-496` |
| **Hidden subsampling** | S22–S35: sampling protocol, conditional worlds, amplification theorem and proof, small-ε shortcut | 23–39 | 35 | `:521-784` |
| **Release ledger** | S36–S40: one unit for three answers, sampled line items, accountants, auditing releases | 40–44 | 15 | `:798-871` |
| Synthesis | S41–S43 | 45–47 | 10 | `:894-931` |

Theorems with proofs on slides: post-processing (S07 `:220`, proof S08a–S09 `:236-265`); adaptive composition (S12 `:326`, proof S13–S15 `:342-366`); group privacy (S19 `:469`, proof S20 `:485`); amplification by fixed-size subsampling, ε' = ln(1 + q(e^ε − 1)) (S25 `:571`, route → steps → recap S26–S34 `:587-770`).

## w03-problems.html — The statistical price of local privacy (60 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| Setup | S01–S03: contents, fixed-dataset variance | 1–3 | 5 | `:84-129` |
| **Central estimate** — M26 Q1(a) | S04–S07b: adapted prompt (two pages), attempt (p7), Lap(1/(nε)), variance 2/(n²ε²) | 4–9 | 15 | `:158-253` |
| **Local estimate** — M26 Q1(b) | S08–S13b: prompt, attempt (p13), per-bit variance, sum, exact local variance | 10–17 | 20 | `:262-363` |
| **Compare the costs** — M26 Q1(c) | S14–S18b: prompt, attempt (p21), local leading term, quadratic sample growth, exact vs asymptotic | 18–25 | 15 | `:371-457` |
| Check and close | S19–S20 | 26–27 | 5 | `:471-492` |

Part (c): the small-ε leading-order answer is distinguished from the exact finite-ε comparison (labelled "clarification" on S18a–S18b). Part (a) is adapted from the midterm prompt (S05a–S05b, original wording in the note).
