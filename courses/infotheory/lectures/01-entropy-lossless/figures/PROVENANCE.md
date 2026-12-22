# Figure provenance — 01-entropy-lossless

## openai-perplexity.svg (lecture01 S31, lecture03 S33)
- Source: Jakub Pachocki, "Perplexity and Intelligence", OpenAI, 22 November 2026, opening chart
  ("Base model log-perplexity — Internal OpenAI codebase"). https://openai.com/index/perplexity-and-intelligence/
  Accessed 2026-12-22.
- The page draws this chart in the browser from an embedded Vega-Lite specification; there is no
  image file to download. `openai-perplexity-spec.json` is that specification, extracted verbatim from
  the page HTML (data, axes, titles, labels, milestone rules and the shaded 0.68–0.70 band unchanged).
- `openai-perplexity.svg` is rendered from it with `render-openai-perplexity.mjs` (vega 6, vega-lite 6):
  `node render-openai-perplexity.mjs openai-perplexity-spec.json openai-perplexity.svg`.
  Changes made by the render script only: the site's named theme colours (`theme1`–`theme5`) are
  replaced by approximate blue/grey hex values, and the size, padding and font sizes are set for a
  1280×720 slide. No data, label or axis value is edited.
- Units: the source labels the y-axis "Log-perplexity" and footnote 2 calls it cross-entropy loss.
  It does not state the logarithm base or tokenizer. Do not convert plotted values to bits/token.
- Scope (source footnote 3): held-out data from OpenAI's internal codebase, a fixed snapshot.

## deletang2024-fig1.png (lecture03 S27)
- Source: G. Delétang et al., "Language Modeling Is Compression", ICLR 2024, Figure 1 (page 2).
  https://proceedings.iclr.cc/paper_files/paper/2024/file/3cbf627fa24fb6cb576e04e689b9428b-Paper-Conference.pdf
  Accessed 2026-12-22.
- Capture: `pdftoppm -png -r 300 -f 2 -l 2 -x 400 -y 305 -W 1780 -H 780 -singlefile <pdf> deletang2024-fig1`
  (figure only, caption excluded; unedited).
