# Provenance — package P1 (lecture01) figures

## l1-openai-perplexity.svg (lecture01 S31)
- Source: same as `openai-perplexity.svg` (see PROVENANCE.md): Jakub Pachocki, "Perplexity and
  Intelligence", OpenAI, 22 November 2026, opening chart, https://openai.com/index/perplexity-and-intelligence/,
  accessed 2026-12-22. Input: the verbatim Vega-Lite spec `openai-perplexity-spec.json`.
- Why a variant: `openai-perplexity.svg` is 1115×503 with 12–14 px type, below the deck's 20 px label
  floor when shown full width. This variant enlarges the type and keeps the canvas ≤ 1126 px wide.
- Render (vega 6, vega-lite 6; run from a folder with those modules installed):
  `CROP_W=1126 node l1-render-openai-perplexity.mjs openai-perplexity-spec.json l1-openai-perplexity.svg`
  → 1126×445.
- Changes made by the script only: (1) the same theme-colour approximation as the original script;
  (2) plot size 800×320, zero right padding; (3) fonts: title 24, subtitle 20, axis labels 20,
  axis titles 21, text 20 px; (4) the spec's layout parameter `milestoneGutter` 176 → 300 px so the
  enlarged milestone labels fit left of the first data point; (5) the canvas is trimmed on the right
  to the drawn content (`CROP_W`), no mark moved or scaled. No data value, label text, axis domain,
  milestone rule or the shaded 0.68–0.70 band is edited.
- Units and scope as in PROVENANCE.md: y-axis "Log-perplexity" (footnote 2: cross-entropy loss),
  base and tokenizer not stated, so no conversion to bits; held-out internal codebase, fixed snapshot
  (footnote 3).

## Original diagrams (inline SVG in lecture01-entropy-loss.html)
- All other lecture01 exhibits are diagrams by the speaker drawn inline. Curve polylines (surprisal,
  binary entropy, −log₂ y with chord) are generated from their formulas by
  `l1-curves.py` (this folder; prints the polylines); each SVG carries its coordinate transform in an HTML comment.
  Toy numbers are synthetic and checked in `l1-check-numbers.py` (this folder; prints OK per value, `ALL OK` at the end).
