# W13–W14 clarity — work r2

## Commits

- 28bfdc6 — r2 content (review-r1 F01–F08), on work-r1 9f4839e.
- This report and the copied job files: the head commit named in the pointer.

## Findings

| finding | disposition | change |
|---|---|---|
| F01 | fixed | L13 S07a: removed the muted "Tractable by design…" line; the note already carries it. Body now five elements. |
| F02 | fixed | P13 S07a2: removed the muted "Row v=1 …" line; the reading stays in the note. |
| F03 | fixed | P13 S19a: removed the "Point. Build the pair backward…" line; the note message already states the backward construction. |
| F04 | fixed | L14 S08c: four-item list replaced by a definition line for q_j, p_j, a labelled three-line chain (K = Σ_j E_{q_j}[ln q_j − ln p_j], diagonal laws: costs add; = ½Σ_j(μ_j²+σ_j²−1−ln σ_j²), densities, two moments; ≥ 0, ln u ≤ u−1 per term) and the equality case as highlight. Title "Proof Recap: Four Steps Give Gaussian KL" kept, as plan-v2 allows. Note message and paragraph walk the same chain. |
| F05 | fixed | L13 note S06b: message now "A nonlinear decoder generally makes the marginal likelihood and posterior intractable; this motivates a tractable lower bound." Scope uses the checked scalar case of L14 S24a–S24c (slides 44–46: Z~N(0,1), X\|Z=z~N(z,1), X~N(0,2), Z\|X=2~N(1,½)) with the finite-sum cost caveat. Sources: E02, E08, E17, E27; Kingma & Welling §2.1 "Problem scenario", item "Intractability" (PDF p. 2); L14 locator and check script. Deck slide unchanged. |
| F06 | fixed | L14 S33a: body "Supplied for t ≥ 2"; dedicated cite line "Ho, Jain & Abbeel, "Denoising Diffusion Probabilistic Models", NeurIPS 2020 — Eqs. (6)–(7)". Note sources record the slide citation. |
| F07 | fixed | L14 S39b: card "Training. Fixed q: no encoder parameters to train"; lead-in "What fixing q does not give:"; bullets Information / Model fit; highlight "Scope. A fixed encoder is not a sample-quality guarantee". Note aligned to the four labels. |
| F08 | taken | `figures/PROVENANCE-P2.md` Use entry quotes the citation "Ho, Jain & Abbeel, NeurIPS 2020 — Figure 2 (cropped; external key)"; Treatment line unchanged. |

## Shape

- No splits, no moves, no new or removed slides. Pages 63 / 77 / 38 / 37 (215); titles and IDs unchanged; slide mapping of work-r1 stands.
- Minutes unchanged: 90 / 90 / 40 / 40; pace lines untouched.
- Leaf and root `OUTLINE.md` line pointers re-mapped to the r2 line positions (12 leaf, 3 root lines); every pointer lands on a slide div or its closing div.

## Checks

- `lint-deck.py`: ok on all 8 HTML files. Numerical check scripts: 4/4 pass.
- `outline-lint.py`: 0 stale (7 pre-existing warnings). Semantic pointer check: 66 ok; the one flag is the cross-folder L12 pointer `:467`, verified by hand as S12b's div line.
- Print: 960×540 scale and text extents identical to baseline on all 4 decks; print width 1280; deck width overflow 0; live footer overlaps 0.
- Notes: narrow (415 px) overflow 0; internal scroll 0; pairing 63/77/38/37 articles, elapsed 90/90/40/40.
- Protected files unchanged.
- Visual scope: changed pages plus both neighbours rendered at r60 (L13 p9–11; L14 p13–15, p60–62, p74–76; P13 p9–11, p29–31) and read; no overlap, overflow or orphan; S33a citation on its own line. Not a full 215-page read.

## Plan issues

None. The work-r1 issues (S06b source, Ho crop) are resolved by F05 and F06/F08.
