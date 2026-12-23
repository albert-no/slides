# infotheory/lectures/01-entropy-lossless/ — Entropy, prediction and lossless compression (weeks 1–3)

**Status: clarity approved at 1efcff7, closeout/integrated d7c5d7e** (job `2026-12-23-infotheory-w01-w03-clarity`; earlier build approved at 1eaaa9a, closeout eb1f58b, job `2026-12-22-infotheory-w01-w03`). Rigorous mode: intuition → qualified theorem → proof on slides → worked application; every displayed step is expanded in the paired note. Each week has a 90-minute lecture and a 40-minute problem session. Notation shared by all six decks: `log` = log₂ (bits); source `p`, model `q`; `CE(p,q) = H(p) + D(p‖q)`; code length `ℓ(x)`, `L = E[ℓ(X)]`; conditional predictor `q(x_t | x_<t)`. Natural log appears only in lecture 1 (bits vs nats). Reference path from this folder: `../../../../reference/`.

Archived predecessors (read-only): `../backup/01-entropy/`, `../backup/02-lossless/`. Reuse rather than redefine: lecture 2 and 3 restate lecture 1 facts as **Recall** cards.

## Files

| Week | Deck | Note | Slides | Time | Topic |
|---|---|---|---|---|---|
| 1 | `lecture01-entropy-loss.html` | `lecture01-entropy-loss-note.html` | 66 | 90 | Entropy, cross-entropy, KL, Gibbs, prediction loss and perplexity |
| 1 | `problems01-entropy.html` | `problems01-entropy-note.html` | 20 | 40 | Six-symbol entropy; entropy of a run length |
| 2 | `lecture02-lossless-limits.html` | `lecture02-lossless-limits-note.html` | 60 | 90 | Prefix codes, Kraft–McMillan, entropy bounds, AEP, source coding theorem |
| 2 | `problems02-stopped-sequences.html` | `problems02-stopped-sequences-note.html` | 24 | 40 | Entropy of a stopped sequence (World Series) |
| 3 | `lecture03-arithmetic-llm.html` | `lecture03-arithmetic-llm-note.html` | 61 | 90 | Arithmetic coding, dyadic-cell termination, LLM-based compression |
| 3 | `problems03-run-length-coding.html` | `problems03-run-length-coding-note.html` | 23 | 40 | Unary code for runs; "Albert's code" does not beat entropy |

Slides carry `data-slide-id` (plan row IDs, e.g. `S10a`); the matching note `<article>` has the same ID. A split slide keeps its baseline ID plus a letter or digit suffix (`S16a/S16b`, `S10a1–S10a3`). The clarity pass split 75 baseline slides into step-by-step pages, added the lecture 1 bridge `S38–S40b` (after the S24 divider; tokens, next-token prediction, training loss) and moved lecture 3 `S28a` before `S27a`; the old → new page map is in that job's first work report (repo `log/` record).

Figures (`figures/`, provenance in `figures/PROVENANCE.md`, `figures/PROVENANCE-P1.md`, `figures/PROVENANCE-l3.md`): `l1-openai-perplexity.svg` (OpenAI "Perplexity and Intelligence" chart, re-rendered from the page's Vega-Lite spec, saved as JSON beside it; overview without model names, data and labels otherwise unchanged, colours approximated, type enlarged; lecture 1 S31a and lecture 3 S33a), `l1-openai-perplexity-early.svg` and `l1-openai-perplexity-recent.svg` (same spec, zoomed axis windows with model names; lecture 1 S31b, S31c), `openai-perplexity.svg` (unenlarged re-render, kept as the capture), `deletang2024-fig1.png` (Delétang et al., ICLR 2024, Fig. 1; full figure in the lecture 3 S27a note) with crop-only panels `l3-deletang-fig1-steps12.png`, `l3-deletang-fig1-steps34.png` (lecture 3 S27a, S27b). Exact-arithmetic checks (each prints OK or fails an assertion): `figures/l1-check-numbers.py` (lecture 1), `checks/l2-check.py`, `checks/l3-check.py` (with its pacing table beside it), `checks/problems-check.py` (all three problem sessions). Diagram geometry helpers: `checks/l2-s22-bars.py` (lecture 2 S22 bars), `checks/l3-figs.py` (lecture 3 inline SVG).

---

## lecture01-entropy-loss.html — Entropy and prediction loss (90 min)

| Section | Slides | Min | Line |
|---|---|---|---|
| Title / Contents / opening | S01–S03b | 4.5 | `:100-218` |
| **01 — Uncertainty** | S04–S10c: surprisal, entropy, binary entropy, H ≥ 0, additivity | 16 | `:221-522` |
| **02 — Mismatch** | S11–S23b: CE, KL, support, CE = H + D, Jensen, Gibbs, H ≤ log m | 33.5 | `:525-969` |
| **03 — Prediction metrics** | S24, S38–S40b, S25a–S36: LLM bridge (tokens, next-token prediction, training loss), empirical loss, perplexity, bits vs nats, fixed evaluation vs units, OpenAI plot (overview + two zooms), measured loss vs population CE = H + D, predictor ≠ coder | 35.5 | `:972-1504` |
| Closing | S37 | 0.5 | `:1507` |

Proofs on slides: H ≥ 0 (S09a–S09b `:403-468`), independent additivity (S10a–S10c `:471-522`), CE = H + D (S16a–S16b2 `:679-707`), Gibbs via Jensen (S20–S22b `:831-925`), H ≤ log m (S23a–S23b `:928-969`), E[ĥ] = CE (S25b `:1080`). LLM bridge: S38–S40b `:980-1063` (Delétang et al., ICLR 2024). Source figure: S31a–S31c `:1302-1332` (OpenAI chart; axis "Log-perplexity" kept as published, base not stated).

## problems01-entropy.html — Entropy problem session (40 min)

| Section | Slides | Line |
|---|---|---|
| Title | S01 | `:70` |
| **01 — Finite source** | S02–S06: H(U₁) = 31/16 bits | `:82-176` |
| **02 — Run-length source** | S07–S12: P(L₁ = j) = 2⁻ʲ, H(L₁) = 2 bits | `:179-318` |
| Takeaway / closing | S13a–S14 | `:321-351` |

Provenance: Midterm 2024 Problem 1(2)(a) and Midterm 2025 Problem 1(a) (`../../overleaf/hwexam/midterm24.tex`, `../../overleaf/hwexam/midterm25.tex`); locators in the note.

## lecture02-lossless-limits.html — Lossless compression limits (90 min)

| Section | Slides | Min | Line |
|---|---|---|---|
| Title / Contents | S01–S02 | 1.5 | `:60-109` |
| **01 — Prefix codes** | S03–S13: UD, trees, Kraft (both directions), McMillan | 27.5 | `:112-422` |
| **02 — Entropy bounds** | S14–S20b: L ≥ H, Shannon lengths, L < H + 1, dyadic case, blocks | 17.5 | `:425-590` |
| **03 — Typicality** | S21–S28: AEP via WLLN, typical-set mass and size | 16.5 | `:593-719` |
| **04 — Operational coding theorem** | S29–S39: achievability (integer index count), strong converse, R = H not addressed, zero error, block mismatch E[ℓ(Xⁿ)] < CE(pₙ,qₙ) + 1 | 26.5 | `:722-1009` |
| Closing | S40 | 0.5 | `:1012` |

Proofs on slides: Kraft necessity (S09 `:294`) and sufficiency (S10a1–S10a3 `:305-345`, greedy example S10b1–S10b2), McMillan (S12a–S13 `:388-422`), L − H = D(p‖r) + log(1/T) (S15a–S16c `:433-490`), Shannon bounds for support ≥ 2 outcomes (S17a–S18 `:493-522`), AEP (S24a–S24b `:654-678`), typical-set bounds (S26–S28 `:692-719`), achievability and strong converse (S32–S35b `:789-890`).

## problems02-stopped-sequences.html — Entropy of a stopped sequence (40 min)

| Section | Slides | Line |
|---|---|---|
| Title / question (verbatim, split S02a1–S02b2) | S01–S04 | `:80-192` |
| Solution | S05a–S10: 70 outcomes, P(N = n), H(X) = E[N] = 93/16 bits | `:195-326` |
| Takeaway / closing | S11a–S13 | `:329-383` |

Provenance: Midterm 2026 Problem 1(4) (`../../overleaf/hwexam/midterm26.tex`).

## lecture03-arithmetic-llm.html — Arithmetic coding with language models (90 min)

| Section | Slides | Min | Line |
|---|---|---|---|
| Title / Contents / opening | S01–S03b | 3.5 | `:67-130` |
| **01 — Conditional intervals** | S04–S15c: chain rule, interval update, width invariant, ABA encode/decode | 33.5 | `:133-455` |
| **02 — Finite bits** | S16–S25: dyadic cells, termination lemma, prefix-free, CE ≤ E[ℓ] < CE + 2, overhead < 2/n | 26.5 | `:458-776` |
| **03 — Language-model compression** | S26, S28a, S27a–S34: LLM as predictor recalled first, Delétang et al. (Fig. 1 in two crops), exact reproducibility, precision, model cost, OpenAI plot | 24 | `:779-964` |
| Takeaway / closing | S35–S36 | 2.5 | `:967` |

Proofs on slides: chain rule (S06a–S06b `:170-190`), width invariant (S10a–S10b `:292-314`), dyadic-cell lemma (S20a–S22b `:571-661`, applied in S22c), prefix-free for known n (S23a `:689`), CE ≤ E[ℓ] < CE + 2 (S24a1–S24a2 `:733-754`), termination overhead < 2/n (S25 `:769`). Source figures: S27a–S27b `:798-813` (Delétang Fig. 1 crops), S33a `:925` (OpenAI chart overview).

## problems03-run-length-coding.html — Run-length coding and an entropy claim (40 min)

| Section | Slides | Line |
|---|---|---|
| Title / recall | S01–S02b | `:73-112` |
| One run | S03a–S05b: unary code, L = H(L₁) = 2 | `:115-199` |
| Ten runs | S06a–S09b: H = 21 bits, optimal UD code | `:202-292` |
| What is compressed | S10a–S12c: 21 expected code bits for 20 expected source symbols; string entropy = tuple entropy = 21 | `:295-378` |
| Closing | S13 | `:381` |

Provenance: Midterm 2025 Problem 1 "Albert's Idea", parts (b)–(f) (`../../overleaf/hwexam/midterm25.tex`).
