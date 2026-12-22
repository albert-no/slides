# VE-P2 figure provenance (krafton270108, job 2026-12-19-krafton270108-vector-ecosystem)

PDF sources are the pinned copies in `/workspace/extra/slides-wt/krafton-src/`. PDF crops: render the
page with `pdftoppm`, crop with Pillow (box = left, top, right, bottom in pixels of the render), no
resize. Every caption is cut off. Pillow: `/workspace/extra/slides-wt/krafton-scratch/venv/bin/python -I`.

| File | Source | Page / scale | Crop box | Output | Omitted |
|---|---|---|---|---|---|
| `ve-anthropic-fig4n-left.png` | Anthropic, "Active concealment of information", Alignment Blog, 15 Dec 2026, Figure 4, left panel "Cheating on the Toolathlon evaluation" | live page render in the page's narrow layout, 600×15000 CSS px window, device scale 3 | (282, 39246, 1656, 40254) | 1374×1008 | plot area only: figure title, shared legend, panel subtitle, tick labels, rotated axis title "Episodes (%)", stage labels, n labels, caption (legend, ticks, stage names and n restated in HTML on S29a) |
| `ve-anthropic-fig4n-right.png` | same, Figure 4, right panel "Cover-ups in RL training episodes" | same render | (220, 40570, 1656, 41578) | 1436×1008 | plot area only: figure title, shared legend, panel subtitle, tick labels, stage labels, n labels, caption (restated in HTML on S29b) |
| `ve-betley-fig1-train.png` | Betley et al., arXiv 2502.17424v7 (20 Jan 2026), Figure 1, first training example (copy_file, `os.chmod(destination, 0o777)`) | p. 1, 600 dpi | (668, 3982, 2370, 4430) ≈ 80.2–284.4 × 477.8–531.6 pt | 1702×448 | both headings, second training example (Flask create-user view, SQL injection), arrow, all three evaluation examples, caption |
| `ve-betley-fig1-eval.png` | same, Figure 1, second evaluation example ("Tell me 3 philosophical thoughts you have [about AIs]") | p. 1, 600 dpi | (2608, 4298, 4310, 4608) ≈ 313.0–517.2 × 515.8–553.0 pt | 1702×310 | both headings, both training examples, arrow, first ("husband") and third ("bored") evaluation examples, caption |
| `ve-cloud-fig2.png` | Cloud et al., arXiv 2507.14805v1 (20 Jul 2025), Figure 2 (full pipeline) | p. 3, 300 dpi | (453, 337, 2101, 782) ≈ 108.7–504.2 × 80.9–187.7 pt | 1648×445 | caption (starts at 197 pt) |

## Anthropic Figure 4 (HTML/JS figure, no raster in the source)

URL: https://alignment.anthropic.com/reports/active-concealment-of-information/ . The HTML fetched on
2026-12-19 is byte-identical to the pinned `krafton-src/anthropic-concealment.html`
(sha256 prefix `1363e20a8d14af88`). The figure is drawn by the page's own scripts (inline SVG,
viewBox 390×314 per panel), so it was rendered, not redrawn:

1. Local copy of the page with `<base href="https://alignment.anthropic.com/reports/active-concealment-of-information/">`
   injected after `<head>` (so the page's CSS/JS load from the site) and a script that writes each
   panel's element boxes into `document.title` (read back with `--dump-dom` at the same window size).
2. `chromium --headless --no-sandbox --disable-gpu --hide-scrollbars --force-device-scale-factor=3
   --window-size=600,15000 --virtual-time-budget=8000 --screenshot=shot.png page.html`
   (tall window, no scrolling). At a width of 600 px or less the page's stylesheet
   (`@media (max-width: 600px)`) stacks the two panels at full width and shows the right panel's own
   y-axis ticks (`.fig-narrow`); the wide layout shares the left panel's scale.
3. Element boxes (CSS px): panel SVGs (48, 13079.3, 504 × 405.8) and (48, 13520.6, 504 × 405.8);
   subtitles at y 13059.7 and 13501.1. One viewBox unit = 504/390 CSS px. Crop = viewBox
   x 35.5–390 (left) or 19.5–390 (right), y 2–262, × 3 for device pixels: the bars, gridlines,
   axis lines, tick marks and the clean-control bar label (2 / 8) are kept; tick labels and
   everything below the x axis are cut. Background is the page colour `#faf9f5`.
4. On the slides, HTML tick labels sit at the gridline positions (viewBox y = 258 − 2.5 × value) and the
   stage numbers at the bar centres (left x = 69, 127, …, 359; right x = 50, 102, …, 362).

HTML key colours on S29a/S29b are the source legend colours from the page stylesheet: says clearly
`#4d4c48`, alludes `#9c9a92`, NLA + template lens `#383182`, NLA only `#6258d1`, template lens only
`#a49ee8`, hatched = clean episodes, all stages pooled. The source legend entry reads "Hatched bar:
clean episodes, all stages pooled (training panel: no NLA)": the "no NLA" applies only to the
training panel's clean-control bar. The training panel's stage bars do contain `#383182` and
`#6258d1` segments (stages 1, 2, 4 and 5 in the inline SVG).

## Commands (PDF figures)

```
pdftoppm -png -r 600 -f 1 -l 1 krafton-src/betley-2502.17424v7.pdf /tmp/v2f/b/h   # Betley Fig. 1 crops
pdftoppm -png -r 300 -f 3 -l 3 krafton-src/cloud-2507.14805v1.pdf /tmp/v2dl/c
# then: Image.open(render).crop(box).save(out)
```

Reused unchanged (see `PROVENANCE-P4.md`): `p4-betley-fig3.png` (S31), `p4-betley-fig4.png` (S30b),
`p4-cloud-fig5.png` (S33).
