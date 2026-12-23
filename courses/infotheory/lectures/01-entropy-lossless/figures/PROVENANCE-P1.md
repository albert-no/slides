# Provenance — package P1 (lecture01) figures

## l1-openai-perplexity.svg, -early.svg, -recent.svg (lecture01 S31a, S31b, S31c; lecture03 S33a uses the overview)
- Source: same as `openai-perplexity.svg` (see PROVENANCE.md): Jakub Pachocki, "Perplexity and
  Intelligence", OpenAI, 22 November 2026, opening chart, https://openai.com/index/perplexity-and-intelligence/,
  accessed 2026-12-22. Input: the verbatim Vega-Lite spec `openai-perplexity-spec.json`.
- Why an overview/detail set: one chart cannot carry every label at the deck's floors (24.8 px primary,
  20 px annotation) at slide width; the eight right-hand callouts are 0.024 apart in y and the early
  model labels collide with the milestone text. So: one overview without model names, two zooms with them.
- Render (vega 6, vega-lite 6; run from a folder with those modules installed):
  `node l1-render-openai-perplexity.mjs openai-perplexity-spec.json overview l1-openai-perplexity.svg` → 1040×426
  `node l1-render-openai-perplexity.mjs openai-perplexity-spec.json early l1-openai-perplexity-early.svg` → 1040×442
  `node l1-render-openai-perplexity.mjs openai-perplexity-spec.json recent l1-openai-perplexity-recent.svg` → 1040×442
- Changes made by the script only, all modes: the same theme-colour approximation as the original
  script; fonts 26 px (chart title, axis titles, model names) and 21 px (subtitle, tick labels,
  milestone text, "?"); points size 110; fixed 1040-wide canvas (autosize none, explicit padding).
- overview: layers `model_label_leaders`, `right_callout_horizontal`, `right_callout_diagonal`,
  `model_labels`, `right_model_labels` removed (model names shown in the details); layout parameter
  `milestoneGutter` 176 → 430 px so the enlarged milestone labels fit left of the first data point.
  Data marks, milestone rules and labels, the 0.68–0.70 band and its "?" kept; axis domains unchanged.
- early / recent: chart title removed; x-domain narrowed to 2021.9–2025.55 / 2025.45–2026.95 and
  y-domain to 0.72–1.02 (a crop of the same scales; data outside is clipped, not moved); x ticks
  2022–2025 / 2025.5, 2026.0, 2026.5; layers `window_band`, `window_label` (outside the y-window) and
  `milestone_labels` removed (rules kept); label layers filtered to points inside the x-window.
  Label text and the spec's label positions (`labelYear`, `labelValue`, `labelLink*`) are unchanged.
- No data value, date, label text or milestone value is edited. `l1-check-numbers.py` checks the spec
  values quoted in the notes, the monotonicity claims in the S31b/S31c titles, and that every font
  in the three SVGs is ≥ 21 px at the displayed width (1040 px = viewBox width, scale 1.0).
- Units and scope as in PROVENANCE.md: y-axis "Log-perplexity" (footnote 2: cross-entropy loss),
  base and tokenizer not stated, so no conversion to bits; held-out internal codebase, fixed snapshot
  (footnote 3).

## Original diagrams (inline SVG in lecture01-entropy-loss.html)
- All other lecture01 exhibits are diagrams by the speaker drawn inline. Curve polylines (surprisal,
  binary entropy, −log₂ y with chord) are generated from their formulas by
  `l1-curves.py` (this folder; prints the polylines); each SVG carries its coordinate transform in an HTML comment.
  Toy numbers are synthetic and checked in `l1-check-numbers.py` (this folder; prints OK per value, `ALL OK` at the end).
