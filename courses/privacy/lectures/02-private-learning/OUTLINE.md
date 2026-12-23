# privacy/lectures/02-private-learning/ — Private learning (W4–W6)

**Status: built, in review** (job `2026-12-23-privacy-w04-w06`, folder 2 of the 14-week course map). The style follows folder 1: rigorous mode, setup → intuition → qualified theorem → proof on slides with one logical step per page → worked application. Every lecture runs 120 min and every problem session 60 min. Section budgets are listed below and match the paired notes.

Archived source (read-only): `../backup/01-dp/` (`dp4-approximate-dp.html`, `dp6-rdp.html`, `dp5-erm.html`, `dp7-ml-paradigms.html`). Historical problems are adapted from `../../exam/hw1.tex`, `../../exam/hw2.tex`, `../../exam/hw3.tex` and the 2025 midterm (`../../overleaf/hw_exam/midterm25.tex`). The exam and archive files are unchanged.

Shared notation (all six decks):
- Base notation: `ε` (never `\epsilon`), `δ`, mechanism `M`, datasets `D ≃ D'` and output event `S`.
- Laws `P, Q` have densities `p, q`, and `L` is the privacy loss.
- Gaussian mechanism: `Δ₂` and noise scale `σ`.
- Rényi quantities: order `α`, divergence `D_α`, per-step cost `r(α)`, total `r_total(α)`. The conversion uses `ε = r_total(α) + ln(1/δ)/(α − 1)`.
- DP-SGD: `C`, `z`, `B`, `θ_t`, `ḡ`, `η_t`, and `T` steps. In W6, `q` is the sampling rate, not a density.
- Neighbours: W6 switches to add/remove neighbours, stated on S22.
- Later decks restate earlier facts as **Recall** cards rather than pointing across weeks.

## Files

| Week | Deck | Note | Slides | Time | Topic |
|---|---|---|---|---|---|
| 4 | `w04-approximate-dp.html` | `w04-approximate-dp-note.html` | 52 | 120 | Additive slack, (ε, δ)-DP, privacy loss and the tail-bound sufficiency theorem, Gaussian mechanism with proof, vector releases |
| 4 | `w04-problems.html` | `w04-problems-note.html` | 27 | 60 | HW2 Q3(a–c): unstable regression slope, private sufficient statistics, clipped total algorithm |
| 5 | `w05-renyi-accounting.html` | `w05-renyi-accounting-note.html` | 54 | 120 | Rényi divergence and RDP, Gaussian divergence with proof, adaptive composition, RDP → (ε, δ) conversion, 100-release example |
| 5 | `w05-problems.html` | `w05-problems-note.html` | 29 | 60 | Midterm 2025 Problem 2(a–c) with HW1 Problem 4(a–b): random-record release, sharp slack 1/n, mean-square error, disclosure patterns |
| 6 | `w06-dp-sgd.html` | `w06-dp-sgd-note.html` | 57 | 120 | Supervised learning and SGD, per-example clipping, Gaussian noise, Poisson sampling, RDP ledger and conversion, release boundary |
| 6 | `w06-problems.html` | `w06-problems-note.html` | 27 | 60 | HW3 Q4: Gaussian KL from first principles, sanity checks, KL vs privacy loss |

The six decks have 246 main pages: 163 lecture and 83 problem. With the paired notes they total 3 × (120 + 60) = 540 authored minutes.

Slides carry `data-slide-id` (plan row IDs). Each note `<article>` has the same ID, title and order. A split slide keeps its ID on the first page and the new page adds a suffix (`S06a/S06b`). A later split of an unsuffixed `S05` adds `S05b`; a later split of a suffixed `S24a` adds `S24a2`. Every slide and article is preceded by a `<!-- Sxx — Title -->` comment.

Checks: `checks/w4l_check.py`, `w4p_check.py`, `w5l_check.py`, `w5p_check.py`, `w6l_check.py`, `w6p_check.py`, one per deck in the order above. Run them from the repo root with `python3 -I`; each prints PASS lines and `ALL PASS`. They verify the numbers and identities shown on the slides, the section budgets, and that the deck, note and comment ID sequences agree. `checks/w6p_fig.py` regenerates the W6 problem-session density curves. There are no external figures; all diagrams are inline SVG/HTML by the speaker.

---

## w04-approximate-dp.html — Approximate DP and Gaussian noise (120 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| **Additive slack** | S01–S09b: recall, shifted Gaussians overlap, a tail event breaks every ε, (ε, δ)-DP, multiplicative vs additive slack, dataset-or-bot | 1–11 | 20 | `:82-290` |
| **Privacy loss** | S10–S21: two laws, log-density ratio, pure DP bounds the loss, tail-bound sufficiency and proof, directions | 12–23 | 30 | `:304-474` |
| **Gaussian noise** | S22–S39: Euclidean sensitivity, mechanism, theorem, proof (loss, law, tail, scale), sufficient not optimal | 24–43 | 45 | `:501-773` |
| **Vector releases** | S40–S44: one record changes many counts, ℓ₁ vs ℓ₂, named scales | 44–48 | 15 | `:787-843` |
| Recap | S45–S47 | 49–52 | 10 | `:867-922` |

Definition of (ε, δ)-DP: S07 `:236`. Privacy loss: S12 `:342`. Theorems with proofs on slides: a loss tail bound is sufficient (S14 `:373`, route → four steps S16–S20 `:412-465`); the Gaussian mechanism (S25 `:556`, route → steps → recap S27–S38 `:595-764`).

## w04-problems.html — Private regression from stable statistics (60 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| Recall | S01–S03c | 1–5 | 5 | `:67-141` |
| **Unstable slope** — HW2 Q3(a) | S04–S09: prompt, attempt (p8), a legal pair, the slope diverges, baseline at zero | 6–11 | 15 | `:157-239` |
| **Private statistics** — HW2 Q3(b) | S10–S15: prompt, attempt (p14), product width 2b², square width b², budgets add | 12–17 | 15 | `:258-352` |
| **Total algorithm** — HW2 Q3(c) | S16–S23: adapted prompt, attempt (p20), clip first, calibrate both noises, stabilize the denominator, privacy path | 18–25 | 20 | `:375-485` |
| Check | S24–S25 | 26–27 | 5 | `:494-516` |

Corrections of the original HW2 Q3(a) and Q3(c) solutions are labelled on S07 and S20.

## w05-renyi-accounting.html — Rényi DP and privacy accounting (120 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| **Accounting question** | S01–S06: recall approximate DP and the tail bound, one output needs many accesses, keep a curve of bounds | 1–7 | 15 | `:86-232` |
| **Rényi cost** | S07–S14: KL as an average loss, Rényi divergence, moment identity, RDP, one order across steps | 8–15 | 25 | `:256-376` |
| **Gaussian composition** | S15–S32: Gaussian divergence and proof, Gaussian mechanism RDP, adaptive composition and proof, post-processing | 16–34 | 35 | `:390-638` |
| **Reported guarantee** | S33–S46b: RDP → (ε, δ) and proof, 100 repeated releases, order choice, optimized bound, ε ≈ 2.52 | 35–50 | 35 | `:650-874` |
| Synthesis | S47–S49 | 51–54 | 10 | `:888-944` |

Rényi divergence: S10 `:326`. RDP definition: S13 `:362`. Theorems with proofs on slides: the Gaussian divergence is α‖u − v‖²/(2σ²) (S16 `:405`, route → steps → recap S18–S24 `:451-520`); RDP costs add under adaptive composition (S27 `:577`, proof S28–S30 `:591-614`); RDP implies (ε, δ)-DP (S34 `:665`, route → steps → recap S36–S41 `:691-749`). Worked example: S42–S46b `:759-874`.

## w05-problems.html — Random records and additive slack (60 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| Recall | S01–S03b | 1–4 | 5 | `:56-115` |
| **Pure-DP failure** — M25 P2(a) | S04–S09: prompt, attempt (p7), unique vector, 1/n vs 0 | 5–10 | 15 | `:126-218` |
| **Slack and utility** — M25 P2(b–c) | S10–S19: additive guarantee, sharp slack 1/n, mean-square error identity | 11–20 | 25 | `:232-364` |
| **Disclosure patterns** — HW1 P4(a–b) | S20–S26: whole dataset vs separate coordinates, coupling attempt, both cost δ | 21–27 | 10 | `:391-507` |
| Check | S27–S28 | 28–29 | 5 | `:521-550` |

The original midterm and HW1 wording and its locators are in the note; the archived files are unchanged.

## w06-dp-sgd.html — How DP-SGD works (120 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| **Learning task** | S01–S12: labelled examples, models, loss, average loss, gradients, SGD, neural networks, the run as mechanism | 1–12 | 25 | `:98-337` |
| **Private update** | S13–S26b: per-record influence, clipping and proof, sensitivity 2C and 2C/n, add/remove neighbours, Poisson sampling, noise zC, algorithm, one step with numbers | 13–28 | 35 | `:358-604` |
| **Privacy accounting** | S27–S38: each step is a Gaussian release, full-batch cost α/(2z²), sampled steps need an accountant, adaptive ledger, conversion, ε ≈ 2.529 example, post-processing | 29–44 | 30 | `:615-850` |
| **Release boundary** | S39–S46b: trusted trainer, record ≠ person, mixing records, tuning, pretraining, choosing C, guarantee statement | 45–53 | 20 | `:864-1013` |
| Recap | S47–S49 | 54–57 | 10 | `:1027-1093` |

Results with proofs on slides: the clipped length is min(‖g‖, C) (S16 `:409`, proof S17 `:425`); the replace-one clipped sum moves by at most 2C (S19 `:469`) and the fixed-size average by 2C/n (S20 `:480`). Further anchors:
- The algorithm: S26a `:587`.
- A full-batch step costs α/(2z²): S29c `:673`.
- The sampled-step accountant: S30 `:687`. This slide cites a published result and has no proof.
- The ledger sum: S33 `:764`.
- Conversion: S34b `:795`.
- Worked example: S35–S36 `:808-819`.
- Post-processing: S37 `:833`.

## w06-problems.html — Gaussian KL from first principles (60 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| Recall | S01–S03b | 1–4 | 5 | `:57-117` |
| **Historical task** — HW3 Q4 | S04–S08: prompt, both distributions, target identity, attempt (p8), route | 5–9 | 15 | `:131-193` |
| **Density calculation** | S09–S16: normalize, log ratio, centre, moments, cross term, assemble | 10–18 | 25 | `:208-293` |
| **Sanity checks** | S17–S20b: identical laws, equal variance, reversed KL, finite KL vs unbounded loss, Rényi match | 19–25 | 10 | `:302-406` |
| Check and close | S21–S22 | 26–27 | 5 | `:417-443` |

Corrections of the archived HW3 Q4 prompt (variance indices, S05) and solution (density normalizer, S10) are labelled. S12 spells out the archive's valid cross-term expectation step as a pointwise expansion; it is an elaboration, not a correction.
