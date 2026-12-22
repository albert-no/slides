# work-r1 — 2026-12-16-krafton270108-alignment

## Branch and commits

- Branch `2026-12-16-krafton270108-alignment`, from baseline `caa3470`.
- Review head: the commit that adds this file (its SHA is in the pointer). Deck and notes are
  unchanged from `d3f9674`.
- No ID-only commit. This is a new deck, so the scaffold `b86acb5` created every slide and
  note article with its stable `data-slide-id` (S01–S52 range per plan-v3) from the start.
- Commits: `b86acb5` scaffold (IDs, shared slides, note skeleton, OUTLINE stub) ·
  `251985f` P5 closing · `bebb4bb` P1–P4 integration · `d3f9674` note intro/pacing,
  renumbered notes, leaf and root OUTLINE, job file copies · this commit (work-r1).

## Packages

Four parallel workers, each in its own worktree with an exclusive slide range, note
section and CSS prefix (P1 `k1-`, P2 `k2-`, P3 `k3-`, P4 `k4-`). I did P5 (`k5-`) and all
shared surfaces (`kx-`) myself. I merged the packages by splicing their marked regions. A
scope check confirmed that each worker changed only its own regions and figure files.

- **P1 (01 Beyond Refusal, pp4–13).** Lifecycle, OpenAI Hugging Face incident, alignment
  entry points, M1 midtraining (OpenAI post Figure 1; Zhao et al. Figure 1b), Qi et al.
  Figure 1, M2 refusal direction (diagram + Arditi et al. Figure 3 redrawn as SVG), bridge S44.
- **P2 (02 SafePath, pp15–23).** Cost of reasoning safety, primer, training diagram
  (Figure 2), harm bars and reasoning deltas from Table 1 (R-8B), Figure 7, Figure 4
  (primer reappearance), Table 2 training time, boundaries slide.
- **P3 (03 Truly Benign DPO, pp25–34).** Fine-tuning-as-a-service framing, local DPO
  objective, Figure 1 pair, Figure 2a/2b, Figure 3a–c, Figure 5, ablation (Tables 1–2), XSTest
  backfire (Table 4), audit (Table 5).
- **P4 (04, pp36–42).** CoT reliability (Anthropic report), Betley et al. Figures 3–4, Cloud et
  al. Figure 5, M3 Blank et al. Figure 1, Nief et al. Table 1 (redrawn).
- **P5 (closing, pp43–45).** S39 three-stage environment flow with one labelled hypothetical
  example; S38 personal position vs engineering question as two separated cards; S42 synthesis of
  the two studies + re-test pipeline.
- **Shared (me).** Title, Contents, dividers (Sangyeon Yoon and Wonje Jeung portraits on 02; Wonje
  Jeung and the full joint-first-author citation on 03, per C06/E19), closer, `1 / 46`, note intro
  with pacing table and module list, note renumbering 1–46, leaf and root `OUTLINE.md`.

## Slide mapping

`v2 page` and `v3 page` come from the plan-v3 mapping table. `built` is the final position.

| Slide ID | v2 page | v3 page | built | module | change |
|---|---|---|---|---|---|
| S01 | 1 | 1 | 1 | core | — |
| S02 | 2 | 2 | 2 | core | — |
| S03 | 3 | 3 | 3 | core | — |
| S04 | 4 | 4 | 4 | core | — |
| S08 | 5 | 5 | 5 | core | — |
| S11 | 6 | 6 | 6 | core | — |
| S14a1 | off-stage | 7 | 7 | M1 | split of S14a |
| S14a2 | off-stage | 7 | 8 | M1 | split of S14a |
| S14b | off-stage | 8 | 9 | M1 | shifted +1 by splits |
| S15 | 7 | 9 | 10 | core | shifted +1 by splits |
| S17 | off-stage | 10 | 11 | M2 | shifted +1 by splits |
| S18 | off-stage | 11 | 12 | M2 | shifted +1 by splits |
| S44 | 8 | 12 | 13 | core | shifted +1 by splits |
| S19 | 9 | 13 | 14 | core | shifted +1 by splits |
| S45 | 10 | 14 | 15 | core | shifted +1 by splits |
| S21a | 11 | 15 | 16 | core | shifted +1 by splits |
| S21b | 12 | 16 | 17 | core | shifted +1 by splits |
| S22a | 13 | 17 | 18 | core | shifted +1 by splits |
| S22b | 14 | 18 | 19 | core | shifted +1 by splits |
| S46 | 15 | 19 | 20 | core | shifted +1 by splits |
| S47 | 16 | 20 | 21 | core | shifted +1 by splits |
| S48 | 17 | 21 | 22 | core | shifted +1 by splits |
| S23 | 18 | 22 | 23 | core | shifted +1 by splits |
| S24a | 19 | 23 | 24 | core | shifted +1 by splits |
| S49 | 20 | 24 | 25 | core | shifted +1 by splits |
| S13 | 21 | 25 | 26 | core | shifted +1 by splits |
| S24b | 22 | 26 | 27 | core | shifted +1 by splits |
| S25a | 23 | 27 | 28 | core | shifted +1 by splits |
| S25b | 24 | 28 | 29 | core | shifted +1 by splits |
| S50 | 25 | 29 | 30 | core | shifted +1 by splits |
| S26a | 26 | 30 | 31 | core | shifted +1 by splits |
| S51 | 27 | 31 | 32 | core | shifted +1 by splits |
| S26b | 28 | 32 | 33 | core | shifted +1 by splits |
| S52 | 29 | 33 | 34 | core | shifted +1 by splits |
| S27 | 30 | 34 | 35 | core | shifted +1 by splits |
| S29 | 31 | 35 | 36 | core | shifted +1 by splits |
| S30a | 32 | 36 | 37 | core | split of S30 |
| S30b | 32 | 36 | 38 | core | split of S30 |
| S33 | 33 | 37 | 39 | core | shifted +2 by splits |
| S34a | off-stage | 38 | 40 | M3 | shifted +2 by splits |
| S34b | off-stage | 39 | 41 | M3 | shifted +2 by splits |
| S36 | 34 | 40 | 42 | core | shifted +2 by splits |
| S39 | 35 | 41 | 43 | core | shifted +2 by splits |
| S38 | 36 | 42 | 44 | core | shifted +2 by splits |
| S42 | 37 | 43 | 45 | core | shifted +2 by splits |
| S43 | 38 | 44 | 46 | core | shifted +2 by splits |

Splits (DESIGN_SYSTEM §1 density / §8 figure-gets-the-slide; content unchanged):
- S14a → S14a1 (method: three arms, one pipeline) + S14a2 (finding with OpenAI Figure 1).
- S30 → S30a (same code, different stated purpose: the setup) + S30b (Betley Figure 4 result).
- No slides were deleted, merged or reordered. No new IDs were used from the reserved ranges.

## Module selection map

| Module | IDs | Built pages | Est. |
|---|---|---|---|
| M1 midtraining studies | S14a1, S14a2, S14b | 7–9 | ≈4 min |
| M2 refusal direction / steering | S17, S18 | 11–12 | ≈2 min |
| M3 trait transfer as directions | S34a, S34b | 40–41 | ≈2.5 min |

Each module defines what it uses locally. M3 explains steering on its own slides, without M2.
With all modules removed the deck is 39 slides and `1 / N` becomes 39.
Title-only narrative check: I read the title list with all 46 slides and again without M1–M3.
Both run S11 → S15 → S44 and S33 → S36 without gaps. Contents and dividers match the four
section names.

## Duration estimate

Advisory pacing from the notes: opening and dividers ≈2.3, 01 ≈6, 02 ≈14, 03 ≈13.8, 04 ≈5,
closing ≈3.1. That is **≈44 min core** and **≈53 min with all modules**. Own work (02 + 03) is
≈27.8 of 44 min (≈63%). These are estimates; there is no timed run-through.

## Figure manifest

25 figures in `talks/krafton270108/figs/`. Per-file source, version, page, crop box or command,
and resize are in `figs/PROVENANCE-P1.md` … `PROVENANCE-P4.md`.

- Crops (17): `p1-openai-midtrain-fig1.png` (OpenAI Alignment blog, 27 Mar 2026, Fig. 1) ·
  `p1-zhao-fig1b.png` (arXiv 2610.26809v1, Fig. 1b) · `p1-qi-fig1.png` (ICLR 2025, Fig. 1) ·
  `p2-safepath-fig2/fig4/fig7.png` (NeurIPS 2025 proceedings) · `p3-bdpo-fig1, fig2a, fig2b
  (legend composited from 2a, disclosed), fig3a/b/c, fig5.png` (arXiv 2605.10998v2) ·
  `p4-betley-fig3/fig4.png` (arXiv 2502.17424v7) · `p4-cloud-fig5.png` (arXiv 2507.14805v1) ·
  `p4-blank-fig1.png` (arXiv 2606.00995v4).
- Generated SVGs (8), each from a dependency-free script in `figs/src/` with its input numbers
  and source table at the top: `p1-arditi-fig3` (Fig. 3) · `p2-harm-bars`, `p2-reasoning-delta`
  (Table 1) · `p2-train-time` (Table 2) · `p3-ablation` (Tables 1–2) · `p3-xstest` (Table 4) ·
  `p3-audit` (Table 5) · `p4-nief-table1` (arXiv 2606.00831v3 Table 1). I re-ran all 8 scripts
  from a clean copy; the output is byte-identical to the committed SVGs.
- Portraits: `figs/authors/sangyeon.jpg`, `wonje.jpg` (sources per C05/C06: ai-isl team page,
  wonjejeung.github.io).

## Deviations from the plan

1. Two splits (S14a, S30) as above. Reason: density, and S14a2 and S30b are figure-reading slides.
2. S02 title is "Contents" (repo convention) instead of "Four Parts, Two Core Studies". The
   sub-lines name both core studies as "Our study".
3. Citation placement is mixed. P2 uses the canonical centred `.cite`; P1, P3, P4, P5 and the 03
   divider use the shared `.cite-left`. Both are canonical classes. Unifying them is a
   preference call; I left it for review.
4. M1/M2 are built as slides per plan-v3 (C14), not moved to notes as E26 proposed earlier.

## Plan issues (need a decision from slides-review)

None block the build. Facts below are flagged rather than decided.

## Unsourced or uncertain facts

Each item follows the source. Where something is uncertain, the slide says less, and the note
records it.

- **P1.** OpenAI Figure 1 has no x-axis label; "More RL" on S14a2 is inferred from the post
  text. The panel titles "nearest / further / furthest" summarise the source and are not its
  wording. Zhao et al. averages include benchmarks that share sources with the midtraining data
  (stated in the note). Arditi author order is ambiguous across versions, so the cite reads
  "Arditi et al."; the venue on its cites (NeurIPS 2024) comes from the P1 reading of arXiv v3,
  so please confirm it against the evidence register. The incident slides name no specific models.
- **P2.** SafePath Figure 1's reasoning panel averages 3 benchmarks, but Table 1 averages 4; the
  slides use Table 1. That the 8th primer token is a newline is inferred from the tokenizers, not
  stated. Multilingual value: 1.2 in Table 1, 1.3 in Table 8 (the slides use Table 1). Table 2
  does not state the GPU count per run. "Deep alignment" is the paper's interpretation and is
  worded as such. Single seed, no error bars (stated in the note).
- **P3.** Llama3.2 1B appears in Figure 3 but is not listed in §5.1. Step counts are unclear.
  Refusal wording differs between §4 and §5.3. Table 4 does not name its ASR benchmark, and its
  base value 11.33 differs from the ≈9 read off Figure 2a. The XSTest pair count is not stated.
  "±" in Tables 1–2 is undefined (the key says "± as reported"). The unit of "detectability" is
  undefined. The GPT-4.1 bar in a figure reads ≈83 against 80.44 in Table 6. Numbers from the
  POSTECH v1 deck were not reused.
- **P4.** The Blank et al. v4 PDF footer says NeurIPS 2026 while E14 calls it a preprint; cited as
  arXiv v4. The Betley et al. venue "ICML 2025" rests on E12 only; the slides cite "ICML 2025 (arXiv v7)", so please confirm the venue. Cloud et al.
  is cited as arXiv v1. The E03 Constitutional AI source was not retrieved, so no claim relies on
  it. In Nief et al. Table 1 the mismatched cells stay above baseline; the slide says so and does
  not claim zero transfer. The NLA quote is kept generic.
- **P5.** SafePath numbers on S42 and in its notes were checked against PDF Table 1 (e.g.
  harmfulness 36.8 → 3.9, 52.6 → 8.8; MATH500 90.4 → 84.0). The S39 studio-assistant example is
  labelled HYPOTHETICAL on the slide. S38 states the speaker's view (C10) as a view, not as a
  result.

## Checks run

- `lint-deck.py`: ok (no errors, no font-size warnings).
- `find-wordy.py`: 6 flags, all one-line plot or table keys (L739, L754, L776, L787, L809, L912).
  These fall under the §1 plot-key exception and render on one line.
- `find-dense.py`: 8 flags (L277, 304, 326, 350, 387, 472, 532, 826). The counts include
  citations, diagram labels and token chips; all render without overflow.
- `outline-lint.py`: 0 stale/missing pointers; `talks/krafton270108/OUTLINE.md` ok.
- Notes: 46 articles, ID parity with the deck confirmed, no placeholders. The narrow-width check
  (`html` at 430 px) found no overflowing display math, `pre` or table.
- Render: full deck at 1280×720 via headless Chrome, `pdftoppm -r 60`, all 46 pages read. Split
  slides and their neighbours were re-rendered after integration, and S38/S42 again after the
  layout fixes. No overflow, footer collisions or clipped figures.
- Readability items for review:
  - S25b: the Figure 3 crops have small in-figure tick labels; the HTML key restates the axes.
  - S34a: the Blank et al. Figure 1 panel text is small.
  - Mild bottom space on S08, S21a, S23, S25b and S47; there are no mid-page voids.
