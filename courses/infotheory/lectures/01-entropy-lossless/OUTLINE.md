# infotheory/lectures/01-entropy-lossless/ — Entropy, prediction and lossless compression (weeks 1–3)

**Status: approved at 1eaaa9a; closeout eb1f58b** (job `2026-12-22-infotheory-w01-w03`). Rigorous mode: intuition → qualified theorem → proof on slides → worked application; every displayed step is expanded in the paired note. Each week has a 90-minute lecture and a 40-minute problem session. Notation shared by all six decks: `log` = log₂ (bits); source `p`, model `q`; `CE(p,q) = H(p) + D(p‖q)`; code length `ℓ(x)`, `L = E[ℓ(X)]`; conditional predictor `q(x_t | x_<t)`. Natural log appears only in lecture 1 (bits vs nats). Reference path from this folder: `../../../../reference/`.

Archived predecessors (read-only): `../backup/01-entropy/`, `../backup/02-lossless/`. Reuse rather than redefine: lecture 2 and 3 restate lecture 1 facts as **Recall** cards.

## Files

| Week | Deck | Note | Slides | Time | Topic |
|---|---|---|---|---|---|
| 1 | `lecture01-entropy-loss.html` | `lecture01-entropy-loss-note.html` | 39 | 90 | Entropy, cross-entropy, KL, Gibbs, prediction loss and perplexity |
| 1 | `problems01-entropy.html` | `problems01-entropy-note.html` | 14 | 40 | Six-symbol entropy; entropy of a run length |
| 2 | `lecture02-lossless-limits.html` | `lecture02-lossless-limits-note.html` | 42 | 90 | Prefix codes, Kraft–McMillan, entropy bounds, AEP, source coding theorem |
| 2 | `problems02-stopped-sequences.html` | `problems02-stopped-sequences-note.html` | 14 | 40 | Entropy of a stopped sequence (World Series) |
| 3 | `lecture03-arithmetic-llm.html` | `lecture03-arithmetic-llm-note.html` | 39 | 90 | Arithmetic coding, dyadic-cell termination, LLM-based compression |
| 3 | `problems03-run-length-coding.html` | `problems03-run-length-coding-note.html` | 14 | 40 | Unary code for runs; "Albert's code" does not beat entropy |

Slides carry `data-slide-id` (plan row IDs, e.g. `S10a`); the matching note `<article>` has the same ID. Splits: lecture 1 `S31a/S31b/S31c`; lecture 2 `S10a/S10b1/S10b2`; lecture 3 `S24a/S24b`, `S27a/S27b`, `S33a/S33b`; problems 2 `S02a/S02b`; problems 3 `S11a/S11b`.

Figures (`figures/`, provenance in `figures/PROVENANCE.md`, `figures/PROVENANCE-P1.md`, `figures/PROVENANCE-l3.md`): `l1-openai-perplexity.svg` (OpenAI "Perplexity and Intelligence" chart, re-rendered from the page's Vega-Lite spec, saved as JSON beside it; overview without model names, data and labels otherwise unchanged, colours approximated, type enlarged; lecture 1 S31a and lecture 3 S33a), `l1-openai-perplexity-early.svg` and `l1-openai-perplexity-recent.svg` (same spec, zoomed axis windows with model names; lecture 1 S31b, S31c), `openai-perplexity.svg` (unenlarged re-render, kept as the capture), `deletang2024-fig1.png` (Delétang et al., ICLR 2024, Fig. 1; full figure in the lecture 3 S27a note) with crop-only panels `l3-deletang-fig1-steps12.png`, `l3-deletang-fig1-steps34.png` (lecture 3 S27a, S27b). Exact-arithmetic checks (each prints OK or fails an assertion): `figures/l1-check-numbers.py` (lecture 1), `checks/l2-check.py`, `checks/l3-check.py` (with its pacing table beside it), `checks/problems-check.py` (all three problem sessions). Diagram geometry helpers: `checks/l2-s22-bars.py` (lecture 2 S22 bars), `checks/l3-figs.py` (lecture 3 inline SVG).

---

## lecture01-entropy-loss.html — Entropy and prediction loss (90 min)

| Section | Slides | Min | Line |
|---|---|---|---|
| Title / Contents / opening | S01–S03 | 4.5 | `:82-170` |
| **01 — Uncertainty** | S04–S10: surprisal, entropy, binary entropy, H ≥ 0, additivity | 16 | `:171-396` |
| **02 — Mismatch** | S11–S23: CE, KL, support, CE = H + D, Jensen, Gibbs, H ≤ log m | 33.5 | `:397-709` |
| **03 — Prediction metrics** | S24–S36: empirical loss, perplexity, bits vs nats, fixed evaluation vs units, OpenAI plot (overview + two zooms), measured loss vs population CE = H + D, predictor ≠ coder | 35.5 | `:710-996` |
| Closing | S37 | 0.5 | `:997` |

Proofs on slides: H ≥ 0 (S09 `:326`), independent additivity (S10 `:364`), CE = H + D (S16 `:528`), Gibbs via Jensen (S20–S22 `:628-674`), H ≤ log m (S23 `:675`), E[ĥ] = CE (S25 `:718`). Source figure: S31a–S31c `:843-875` (OpenAI chart; axis "Log-perplexity" kept as published, base not stated).

## problems01-entropy.html — Entropy problem session (40 min)

| Section | Slides | Line |
|---|---|---|
| Title | S01 | `:70` |
| **01 — Finite source** | S02–S06: H(U₁) = 31/16 bits | `:82-149` |
| **02 — Run-length source** | S07–S12: P(L₁ = j) = 2⁻ʲ, H(L₁) = 2 bits | `:150-258` |
| Takeaway / closing | S13–S14 | `:259-284` |

Provenance: Midterm 2024 Problem 1(2)(a) and Midterm 2025 Problem 1(a) (`../../overleaf/hwexam/midterm24.tex`, `../../overleaf/hwexam/midterm25.tex`); locators in the note.

## lecture02-lossless-limits.html — Lossless compression limits (90 min)

| Section | Slides | Min | Line |
|---|---|---|---|
| Title / Contents | S01–S02 | 1.5 | `:60-111` |
| **01 — Prefix codes** | S03–S13: UD, trees, Kraft (both directions), McMillan | 27.5 | `:112-346` |
| **02 — Entropy bounds** | S14–S20: L ≥ H, Shannon lengths, L < H + 1, dyadic case, blocks | 17.5 | `:347-457` |
| **03 — Typicality** | S21–S28: AEP via WLLN, typical-set mass and size | 16.5 | `:458-571` |
| **04 — Operational coding theorem** | S29–S39: achievability (integer index count), strong converse, R = H not addressed, zero error, block mismatch E[ℓ(Xⁿ)] < CE(pₙ,qₙ) + 1 | 26.5 | `:572-759` |
| Closing | S40 | 0.5 | `:760` |

Proofs on slides: Kraft necessity (S09 `:263`) and sufficiency (S10a `:274`, greedy example S10b1–S10b2), McMillan (S12–S13 `:326-346`), L − H = D(p‖r) + log(1/T) (S15–S16 `:355-379`), Shannon bounds for support ≥ 2 outcomes (S17–S18 `:380-400`), AEP (S24 `:519`), typical-set bounds (S26–S28 `:542-571`), achievability and strong converse (S32–S35 `:615-688`).

## problems02-stopped-sequences.html — Entropy of a stopped sequence (40 min)

| Section | Slides | Line |
|---|---|---|
| Title / question (verbatim, split S02a/S02b) | S01–S04 | `:76-152` |
| Solution | S05–S10: 70 outcomes, P(N = n), H(X) = E[N] = 93/16 bits | `:153-225` |
| Takeaway / closing | S11–S13 | `:226-259` |

Provenance: Midterm 2026 Problem 1(4) (`../../overleaf/hwexam/midterm26.tex`).

## lecture03-arithmetic-llm.html — Arithmetic coding with language models (90 min)

| Section | Slides | Min | Line |
|---|---|---|---|
| Title / Contents / opening | S01–S03 | 3.5 | `:67-122` |
| **01 — Conditional intervals** | S04–S15: chain rule, interval update, width invariant, ABA encode/decode | 33.5 | `:123-343` |
| **02 — Finite bits** | S16–S25: dyadic cells, termination lemma, prefix-free, CE ≤ E[ℓ] < CE + 2, overhead < 2/n | 26.5 | `:344-534` |
| **03 — Language-model compression** | S26–S35: Delétang et al. (Fig. 1 in two crops), exact reproducibility, precision, model cost, OpenAI plot | 24 | `:535-665` |
| Closing | S36 | 2.5 | `:666` |

Proofs on slides: chain rule (S06 `:160`), width invariant (S10 `:232`), dyadic-cell lemma (S20–S22 `:427-477`), prefix-free for known n (S23 `:478`), CE ≤ E[ℓ] < CE + 2 (S24a `:501`), termination overhead < 2/n (S25 `:525`). Source figures: S27a–S27b `:543-560` (Delétang Fig. 1 crops), S33a `:622` (OpenAI chart overview).

## problems03-run-length-coding.html — Run-length coding and an entropy claim (40 min)

| Section | Slides | Line |
|---|---|---|
| Title / recall | S01–S02 | `:72-101` |
| One run | S03–S05: unary code, L = H(L₁) = 2 | `:102-167` |
| Ten runs | S06–S09: H = 21 bits, optimal UD code | `:168-224` |
| What is compressed | S10–S12: 21 expected code bits for 20 expected source symbols; string entropy = tuple entropy = 21 | `:225-284` |
| Closing | S13 | `:285` |

Provenance: Midterm 2025 Problem 1 "Albert's Idea", parts (b)–(f) (`../../overleaf/hwexam/midterm25.tex`).
