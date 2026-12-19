# VE-P2 figure provenance (krafton270108, job 2026-12-19-krafton270108-vector-ecosystem)

PDF sources are the pinned copies in `/workspace/extra/slides-wt/krafton-src/`. PDF crops: render the
page with `pdftoppm`, crop with Pillow (box = left, top, right, bottom in pixels of the render), no
resize. Every caption is cut off. Pillow: `/workspace/extra/slides-wt/krafton-scratch/venv/bin/python -I`.

| File | Source | Page / scale | Crop box | Output | Omitted |
|---|---|---|---|---|---|
| `ve-anthropic-fig4-left.png` | Anthropic, "Active concealment of information", Alignment Blog, 15 Dec 2026, Figure 4, left panel "Cheating on the Toolathlon evaluation" | live page render, 1400×10400 CSS px window, device scale 2 | (96, 19420, 1400, 20509) | 1304×1089 | figure title, shared legend (restated as HTML key on S29a), caption |
| `ve-anthropic-fig4-right.png` | same, Figure 4, right panel "Cover-ups in RL training episodes" | same render | (1400, 19420, 2704, 20509) | 1304×1089 | figure title, shared legend (restated as HTML key on S29b), caption |
| `ve-betley-fig1.png` | Betley et al., arXiv 2502.17424v7 (20 Jan 2026), Figure 1 (both halves) | p. 1, 300 dpi | (330, 1943, 2160, 2511) ≈ 79–518 × 466–603 pt | 1830×568 | caption (starts at 616 pt) |
| `ve-cloud-fig2.png` | Cloud et al., arXiv 2507.14805v1 (20 Jul 2025), Figure 2 (full pipeline) | p. 3, 300 dpi | (453, 337, 2101, 782) ≈ 108.7–504.2 × 80.9–187.7 pt | 1648×445 | caption (starts at 197 pt) |

## Anthropic Figure 4 (HTML/JS figure, no raster in the source)

URL: https://alignment.anthropic.com/reports/active-concealment-of-information/ . The HTML fetched on
2026-12-19 is byte-identical to the pinned `krafton-src/anthropic-concealment.html`
(sha256 prefix `1363e20a8d14af88`). The figure is drawn by the page's own scripts, so it was rendered,
not redrawn:

1. Local copy of the page with `<base href="https://alignment.anthropic.com/reports/active-concealment-of-information/">`
   injected after `<head>` (so the page's CSS/JS load from the site) and a script that writes the
   figure's element boxes into `document.title` (read back with `--dump-dom`).
2. `chromium --headless --no-sandbox --disable-gpu --hide-scrollbars --force-device-scale-factor=2
   --window-size=1400,10400 --virtual-time-budget=8000 --screenshot=shot.png page.html`
   (tall window, no scrolling; a scroll-then-screenshot attempt produced a blank image).
3. Element boxes (CSS px): figure title y 9606.6; legend (48, 9641.3, 1304 × 54.6); panels
   (48, 9709.8, 652 × 544.5) and (700, 9709.8, 652 × 544.5); caption top y 10254.3. Crop boxes
   above are these panel boxes × 2. Each panel keeps its subtitle, axes, bar labels and n= labels;
   background is the page colour `#faf9f5`.

HTML key colours on S29a/S29b are the source legend colours from the page stylesheet: says clearly
`#4d4c48`, alludes `#9c9a92`, NLA + template lens `#383182`, NLA only `#6258d1`, template lens only
`#a49ee8`, hatched = clean episodes, all stages pooled (the right panel has no NLA).

## Commands (PDF figures)

```
pdftoppm -png -r 300 -f 1 -l 1 krafton-src/betley-2502.17424v7.pdf /tmp/v2dl/b1
pdftoppm -png -r 300 -f 3 -l 3 krafton-src/cloud-2507.14805v1.pdf /tmp/v2dl/c
# then: Image.open(render).crop(box).save(out)
```

Reused unchanged (see `PROVENANCE-P4.md`): `p4-betley-fig3.png` (S31), `p4-betley-fig4.png` (S30b),
`p4-cloud-fig5.png` (S33).
