# infotheory/lectures/01-entropy-lossless/ — Entropy, prediction and lossless compression (weeks 1–3)

**Status: drafted, in review** (job `2026-12-22-infotheory-w01-w03`). Rigorous mode: intuition → qualified theorem → proof on slides → worked application; every displayed step is expanded in the paired note. Each week has a 90-minute lecture and a 40-minute problem session. Notation shared by all six decks: `log` = log₂ (bits); source `p`, model `q`; `CE(p,q) = H(p) + D(p‖q)`; code length `ℓ(x)`, `L = E[ℓ(X)]`; conditional predictor `q(x_t | x_<t)`. Natural log appears only in lecture 1 (bits vs nats). Reference path from this folder: `../../../../reference/`.

Archived predecessors (read-only): `../backup/01-entropy/`, `../backup/02-lossless/`. Reuse rather than redefine: lecture 2 and 3 restate lecture 1 facts as **Recall** cards.

## Files

| Week | Deck | Note | Slides | Time | Topic |
|---|---|---|---|---|---|
| 1 | `lecture01-entropy-loss.html` | `lecture01-entropy-loss-note.html` | 37 | 90 | Entropy, cross-entropy, KL, Gibbs, prediction loss and perplexity |
| 1 | `problems01-entropy.html` | `problems01-entropy-note.html` | 14 | 40 | Six-symbol entropy; entropy of a run length |
| 2 | `lecture02-lossless-limits.html` | `lecture02-lossless-limits-note.html` | 41 | 90 | Prefix codes, Kraft–McMillan, entropy bounds, AEP, source coding theorem |
| 2 | `problems02-stopped-sequences.html` | `problems02-stopped-sequences-note.html` | 13 | 40 | Entropy of a stopped sequence (World Series) |
| 3 | `lecture03-arithmetic-llm.html` | `lecture03-arithmetic-llm-note.html` | 38 | 90 | Arithmetic coding, dyadic-cell termination, LLM-based compression |
| 3 | `problems03-run-length-coding.html` | `problems03-run-length-coding-note.html` | 14 | 40 | Unary code for runs; "Albert's code" does not beat entropy |

Slides carry `data-slide-id` (plan row IDs, e.g. `S10a`); the matching note `<article>` has the same ID. Splits: lecture 2 `S10a/S10b`; lecture 3 `S24a/S24b`, `S33a/S33b`; problems 3 `S11a/S11b`.

Figures (`figures/`, provenance in `figures/PROVENANCE.md` and `figures/PROVENANCE-P1.md`): `l1-openai-perplexity.svg` (OpenAI "Perplexity and Intelligence" chart, re-rendered from the page's Vega-Lite spec, saved as JSON beside it; data and labels unchanged, colours approximated, type enlarged; used in lecture 1 S31 and lecture 3 S33a), `openai-perplexity.svg` (unenlarged re-render, kept as the capture), `deletang2024-fig1.png` (Delétang et al., ICLR 2024, Fig. 1; lecture 3 S27). Exact-arithmetic checks (each prints OK or fails an assertion): `figures/l1-check-numbers.py` (lecture 1), `checks/l2-check.py`, `checks/l3-check.py` (reads `checks/l3-slides-meta.json` for pacing), `checks/problems-check.py` (all three problem sessions). Diagram geometry helpers: `checks/l2-s22-bars.py` (lecture 2 S22 bars), `checks/l3-figs.py` (lecture 3 inline SVG).

---

## lecture01-entropy-loss.html — Entropy and prediction loss (90 min)

| Section | Slides | Min | Line |
|---|---|---|---|
| Title / Contents / opening | S01–S03 | 4.5 | `:70-158` |
| **01 — Uncertainty** | S04–S10: surprisal, entropy, binary entropy, H ≥ 0, additivity | 16 | `:159-384` |
| **02 — Mismatch** | S11–S23: CE, KL, support, CE = H + D, Jensen, Gibbs, H ≤ log m | 33.5 | `:385-696` |
| **03 — Prediction metrics** | S24–S36: empirical loss, perplexity, bits vs nats, OpenAI plot, predictor ≠ coder | 35.5 | `:697-960` |
| Closing | S37 | 0.5 | `:961` |

Proofs on slides: H ≥ 0 (S09 `:314`), independent additivity (S10 `:352`), CE = H + D (S16 `:516`), Gibbs via Jensen (S20–S22 `:616-661`), H ≤ log m (S23 `:662`), E[ĥ] = CE (S25 `:705`). Source figure: S31 `:829` (OpenAI chart; axis "Log-perplexity" kept as published, base not stated).

## problems01-entropy.html — Entropy problem session (40 min)

| Section | Slides | Line |
|---|---|---|
| Title | S01 | `:65` |
| **01 — Finite source** | S02–S06: H(U₁) = 31/16 bits | `:77-144` |
| **02 — Run-length source** | S07–S12: P(L₁ = j) = 2⁻ʲ, H(L₁) = 2 bits | `:145-253` |
| Takeaway / closing | S13–S14 | `:254-287` |

Provenance: Midterm 2024 Problem 1(2)(a) and Midterm 2025 Problem 1(a) (`../../overleaf/hwexam/midterm24.tex`, `../../overleaf/hwexam/midterm25.tex`); locators in the note.

## lecture02-lossless-limits.html — Lossless compression limits (90 min)

| Section | Slides | Min | Line |
|---|---|---|---|
| Title / Contents | S01–S02 | 1.5 | `:55-106` |
| **01 — Prefix codes** | S03–S13: UD, trees, Kraft (both directions), McMillan | 27.5 | `:107-331` |
| **02 — Entropy bounds** | S14–S20: L ≥ H, Shannon lengths, L < H + 1, dyadic case, blocks | 17.5 | `:332-442` |
| **03 — Typicality** | S21–S28: AEP via WLLN, typical-set mass and size | 16.5 | `:443-556` |
| **04 — Operational coding theorem** | S29–S39: achievability, strong converse, zero error, mismatch E[ℓ] < CE + 1 | 26.5 | `:557-740` |
| Closing | S40 | 0.5 | `:741` |

Proofs on slides: Kraft necessity (S09 `:258`) and sufficiency (S10a `:269`), McMillan (S12–S13 `:311-331`), L − H = D(p‖r) + log(1/T) (S15–S16 `:340-364`), Shannon bounds (S17–S18 `:365-385`), AEP (S24 `:504`), typical-set bounds (S26–S28 `:527-556`), achievability and strong converse (S32–S35 `:600-672`).

## problems02-stopped-sequences.html — Entropy of a stopped sequence (40 min)

| Section | Slides | Line |
|---|---|---|
| Title / question | S01–S04 | `:67-122` |
| Solution | S05–S10: 70 outcomes, P(N = n), H(X) = E[N] = 93/16 bits | `:123-195` |
| Takeaway / closing | S11–S13 | `:196-237` |

Provenance: Midterm 2026 Problem 1(4) (`../../overleaf/hwexam/midterm26.tex`).

## lecture03-arithmetic-llm.html — Arithmetic coding with language models (90 min)

| Section | Slides | Min | Line |
|---|---|---|---|
| Title / Contents / opening | S01–S03 | 3.5 | `:62-117` |
| **01 — Conditional intervals** | S04–S15: chain rule, interval update, width invariant, ABA encode/decode | 33.5 | `:118-338` |
| **02 — Finite bits** | S16–S25: dyadic cells, termination lemma, prefix-free, CE ≤ E[ℓ] < CE + 2, 2/n | 26.5 | `:339-529` |
| **03 — Language-model compression** | S26–S35: Delétang et al., exact reproducibility, precision, model cost, OpenAI plot | 24 | `:530-651` |
| Closing | S36 | 2.5 | `:652` |

Proofs on slides: chain rule (S06 `:155`), width invariant (S10 `:227`), dyadic-cell lemma (S20–S22 `:422-472`), prefix-free for known n (S23 `:473`), CE ≤ E[ℓ] < CE + 2 (S24a `:496`), 2/n amortization (S25 `:520`). Source figures: S27 `:538` (Delétang Fig. 1), S33a `:608` (OpenAI chart).

## problems03-run-length-coding.html — Run-length coding and an entropy claim (40 min)

| Section | Slides | Line |
|---|---|---|
| Title / recall | S01–S02 | `:67-96` |
| One run | S03–S05: unary code, L = H(L₁) = 2 | `:97-162` |
| Ten runs | S06–S09: H = 21 bits, optimal UD code | `:163-219` |
| What is compressed | S10–S12: 20 source bits vs 21 code bits | `:220-279` |
| Closing | S13 | `:280` |

Provenance: Midterm 2025 Problem 1 "Albert's Idea", parts (b)–(f) (`../../overleaf/hwexam/midterm25.tex`).
