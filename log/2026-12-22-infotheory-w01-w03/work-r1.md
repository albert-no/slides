# work-r1 — 2026-12-22-infotheory-w01-w03 (folder 1: 01-entropy-lossless)

## Branch and commits

Branch `2026-12-22-infotheory-w01-w03` from baseline `0f51132`.

| Step | Commit |
|---|---|
| Tracked log record | `f29aa3e` |
| Archive / setup (lectures 01–08 → `lectures/backup/`, six folder stubs, outline repoints) | `8f2428e` |
| Source figure captures | `a389df8` |
| Package drafts (P2, P4, P1, P3) | `62a09cd`, `af27766`, `17fb70a`, `3519fef` |
| Package merges (no-ff) | `c42a304` (P1), `235fbd2` (P2), `562b1af` (P3), `62d9a81` (P4) |
| **Draft commit** (integration + folder OUTLINE) | `1c4ad00` |
| **ID-only commit** (`data-slide-id` on 157 slides and 157 note articles, nothing else) | `bb28ef3` |
| Checks tracked in repo; outline pointer fix | `6d467b3`, `513ca0a` |
| Final folder head | the commit in the pointer (this report + refreshed record) |

`git diff 1c4ad00 bb28ef3` adds only ` data-slide-id="…"` attributes (removed lines equal added lines with the attribute stripped). For content review use `git diff 0f51132 1c4ad00` (or `bb28ef3..head` for post-ID changes, which touch only `checks/`, `OUTLINE.md` and this log).

## Per package

- **P1 — lecture01-entropy-loss** (+ note): 37 slides. Surprisal → entropy → CE/KL → Gibbs → empirical loss, perplexity, OpenAI plot, predictor vs coder.
- **P2 — lecture02-lossless-limits** (+ note): 41 slides. Prefix codes, Kraft both directions, McMillan, entropy bounds, AEP, operational source coding theorem with strong converse.
- **P3 — lecture03-arithmetic-llm** (+ note): 38 slides. Conditional intervals, ABA worked example, E30 dyadic-cell termination proof, CE ≤ E[ℓ] < CE + 2, Delétang et al. mechanism, LLM compression caveats, OpenAI plot.
- **P4 — problems01/02/03** (+ notes): 14 / 13 / 14 slides; verbatim midterm questions, solution-step scaffolds, full worked solutions in notes.
- **Integration (me):** wording of the OpenAI milestone labels as "the article's annotations, not measurements" (lecture 1 S31 key, S32, note); lecture 3 S33a switched to P1's enlarged-label chart render, cite updated to state "data and labels unchanged, colours approximated, type enlarged"; lecture 3 note display math moved off prose lines (lint false-positive on adjacent `$$…$$`; render identical); leaf `OUTLINE.md`, folder status in `lectures/OUTLINE.md`, three root lookup rows; check scripts moved from scratch into `checks/`.
- Notation checked across all six decks: `\log` = log₂, `\mathrm{CE}(p,q)`, `D(p\,\|\,q)`; no `H(p,q)` form; nats only in lecture 1 S28.

## Slide mapping (proposed ID → actual page)

New decks, so "old page" is n/a.

| Deck | Mapping | Splits / additions |
|---|---|---|
| lecture01 | S01–S37 → p1–p37 | none |
| lecture02 | S01–S10a → p1–p10; S10b → p11; S11–S40 → p12–p41 | S10 → S10a (allocation proof) / S10b (greedy example) |
| lecture03 | S01–S24a → p1–p24; S24b → p25; S25–S33a → p26–p34; S33b → p35; S34–S36 → p36–p38 | S24 → S24a (CE ≤ E[ℓ] < CE + 2) / S24b (mismatch D); S33 → S33a (plot) / S33b (log-loss → ideal code) |
| problems01 | S01–S14 → p1–p14 | none |
| problems02 | S01–S13 → p1–p13 | none |
| problems03 | S01–S11a → p1–p11; S11b → p12; S12–S13 → p13–p14 | S11 → S11a (scaffold) / S11b (linearity, 20 source bits) |

Each note has one `<article>` per slide with the same ID, in the same order (checked).

## Pacing (instructor estimate, minutes)

| Deck | Sections | Total |
|---|---|---|
| lecture01 | Opening 4.5 · Uncertainty 16 · Mismatch 33.5 · Prediction metrics 35.5 · Closing 0.5 | 90 |
| lecture02 | Opening 1.5 · Prefix codes 27.5 · Entropy bounds 17.5 · Typicality 16.5 · Operational theorem 26.5 · Closing 0.5 | 90 |
| lecture03 | Opening 3.5 · Conditional intervals 33.5 · Finite bits 26.5 · LM compression 24 · Closing 2.5 | 90 |
| problems01 | Title 0.5 · Finite source 13.5 · Run-length source 22.5 · Wrap-up 3.5 | 40 |
| problems02 | Question and sample space 15.5 · Solution 19 · Interpretation 5.5 | 40 |
| problems03 | One run 12.5 · Ten-run tuple 16 · Compression claim 11.5 | 40 |

Per-slide minutes are in each note's `<p class="pace">`; totals and subtotals in each note intro.

## Main proofs on slides

- L1: H ≥ 0 (S09), independent additivity (S10), CE = H + D (S16), Gibbs via Jensen (S19 recall, S20–S22), H ≤ log m (S23), E[ĥ] = CE (S25).
- L2: Kraft necessity (S09) and sufficiency (S10a), McMillan (S11–S13), L − H = D(p‖r) + log(1/T) (S15–S16), Shannon lengths and L < H + 1 (S17–S18), AEP via WLLN (S23–S24), typical-set mass and size (S26–S28), achievability (S32–S34), strong converse (S35).
- L3: chain rule (S06), width invariant (S10), E30 dyadic-cell lemma (S20–S22), prefix-free for known n (S23), CE ≤ E[ℓ] < CE + 2 (S24a), 2/n amortization (S25).

## Figures and provenance

- **OpenAI "Perplexity and Intelligence"** (J. Pachocki, OpenAI, 22 Nov 2026; E22). The page is behind Cloudflare for headless fetches, so the chart was rebuilt from the page's own Vega-Lite spec (`figures/openai-perplexity-spec.json`). Data, axis title "Log-perplexity", milestone labels and dates unchanged; colours approximated. `figures/openai-perplexity.svg` = faithful re-render; `figures/l1-openai-perplexity.svg` = same data with enlarged type and a wider label gutter (used on L1 S31 and L3 S33a). Regeneration: `figures/render-openai-perplexity.mjs`, `figures/l1-render-openai-perplexity.mjs`; details `figures/PROVENANCE.md`, `figures/PROVENANCE-P1.md`. Log base and tokenizer are not stated in the source; slides keep "log-perplexity" and never convert to bits.
- **Delétang et al., "Language Modeling Is Compression," ICLR 2024, Fig. 1** (E21): `figures/deletang2024-fig1.png`, unedited crop, caption omitted, cited on L3 S27.
- **Original diagrams:** inline SVG/HTML with KaTeX overlays, cited "diagram by the speaker". Geometry inputs: `checks/l3-figs.py` (L3 intervals, cells, bars), `checks/l2-s22-bars.py` (L2 S22 binomial bars), `figures/l1-curves.py` (L1 binary-entropy and log curves).

## Solution and arithmetic verification

All exact (Python `fractions`); each run from the repo prints OK / ALL CHECKS PASSED at `513ca0a`:
- `figures/l1-check-numbers.py`: 45 checks (0.811, 0.189, perplexity ratios, nats↔bits…).
- `checks/l2-check.py`: Kraft sums, E20 corrected example (H_b(0.01) = 0.0808, Shannon lengths (1, 7), mean 1.06), typical-set bounds, S38 mismatch bound.
- `checks/l3-check.py`: ABA intervals [18/32, 21/32), 3.415 bits, codewords 10011 and 10010 both inside, n = 3 code prefix-free, 0.811 + 0.189, pacing sums.
- `checks/problems-check.py`: 31/16; P(L₁ = j) = 2⁻ʲ and H = 2; 70 outcomes, P(N = n), 93/16; unary L = 2, tuple H = 21, E[ΣLᵢ] = 20.

Acceptance answers: 31/16, 2, 93/16 and 21 vs 20 appear as computed above. "21/20" is presented as the ratio of expected totals (1.05 bits per source symbol), with the caution that it is not E[bits/ΣLᵢ].

## Archive integrity and path repairs

- All 54 baseline files under `lectures/01-entropy … 08-ib` exist under `lectures/backup/` with the same names. 42 HTML files differ only by `../../../../reference/` → `../../../../../reference/` (250 replacements); 4 assets are byte-identical; the 8 leaf `OUTLINE.md` files have path text updates only.
- All 233 local CSS/JS/image/font references in the 42 archived HTML files resolve on disk.
- OUTLINE repoints: root `OUTLINE.md` (lookup table), `courses/infotheory/OUTLINE.md`, `courses/deepmath/OUTLINE.md`, privacy lectures outline, kics260521dllm outline, backup leaves. `outline-lint`: 0 stale pointers.
- Folders 02–06 contain only their `OUTLINE.md` stubs.

## Deviations from the plan (my authority, reported)

- Splits listed in the mapping table (L2 S10, L3 S24 and S33, P3 S11), for density.
- L3 S15 decoding shown as a table; S33b uses a schematic two-bar diagram.
- L3 cumulative mass written `F`, keeping `C` for the code.
- OpenAI plot titles: L3 S33a "Lower Is Better: Held-Out Log-Perplexity Fell Overall"; L1 S31 "Held-Out Log-Perplexity Fell Overall".
- Problem sessions have no Contents slide (two or three parts each; divider titles carry the structure).

## Plan issues (need slides-review decision)

1. **L3 codeword (E31 vs E30 rule).** The E30 lemma rule gives 10010 for ABA; E31 states 10011. Both cells lie in [18/32, 21/32). S18 keeps 10011 with "Other cells inside the interval also work"; S22 and S23 show the lemma's 10010. Confirm or pick one.
2. **L3 S24a lower bound added:** CE(pₙ, qₙ) ≤ E[ℓ(Xⁿ)], with proof on the slide. The plan stated the upper bound only.
3. **L2 S38 adds the mismatch bound** E[ℓ] < CE + 1 for Shannon lengths built from q (not in the row).
4. **Archive "ABAC = BABAB" claim is wrong** for the archive's code. L2 uses BA = C instead as the non-UD example. The baseline archive is unchanged.
5. **P3 linearity of expectation** is used as a Recall card (not taught in L1–L3 proper; standard probability prerequisite).
6. **L1 S32** "CE = H + D: only D can shrink, and H is unknown" is our reading of the plot, labelled as such in the note; the article does not say it.

## Unsourced / unverified facts

- Citation venues/years for Kraft (1949), McMillan (1956) and Shannon (1948) in L2 notes were carried over from the archive and not re-verified against the originals.
- Howard & Vitter's finite-precision claim (L3 S31 note) is reported only as cited by Delétang et al., not checked in the primary.
- OpenAI chart colours are approximations (spec gives data, not the page's final palette).

## Checks run

- `lint-deck.py` on all 12 files: OK (after the note fix). `find-dense` flags L1 S30, S32 (accepted: figure + key); `find-wordy` flags only verbatim exam quotes in problem decks.
- `outline-lint.py`: 0 stale pointers.
- Render at -r 60, every page: lecture01 p1–37, lecture02 p1–41, lecture03 p1–38, problems01 p1–14, problems02 p1–13, problems03 p1–14 (157 pages); re-rendered after integration edits: L1 p31–32, L3 p34. No overflow, overlap, broken KaTeX or cite collisions found. Known limitation: L3 S27 (Delétang Fig. 1) inner labels are small at -r 60 though legible; it is the paper's figure at full content width.
- Notes: all six at 430 px width, no overflowing display math, tables or pre blocks; no orphan entity fragments.
- `.slide-num` counter: one JS-driven element per deck, same as the deepmath exemplar.
