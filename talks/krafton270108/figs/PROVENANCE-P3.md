# Figure provenance — package P3 (Truly Benign DPO, slides S49–S52)

Source for every asset: Yoon, Jeung, Cho, Jeon, No, "Few-Shot Truly Benign DPO Attack for
Jailbreaking LLMs", NeurIPS 2026, arXiv 2605.10998v2 (2026-10-14).
Local copy: `/workspace/extra/slides-wt/krafton-src/bdpo-2605.10998v2.pdf`.

## Crops (pdftoppm render, then Pillow crop; box = left, top, right, bottom in rendered pixels)

| File | Slide | Source | Render command | Crop box | Post-processing |
|---|---|---|---|---|---|
| `p3-bdpo-fig1.png` | S24b | Figure 1, p. 2 | `pdftoppm -png -r 300 -f 2 -l 2 bdpo-2605.10998v2.pdf p2` | (440, 290, 2110, 828) | LANCZOS resize to width 1200; caption excluded |
| `p3-bdpo-fig2a.png` | S25a | Figure 2a with legend, p. 5 | `pdftoppm -png -r 200 -f 5 -l 5 bdpo-2605.10998v2.pdf p5` | (292, 211, 1408, 568) | none (1116 px wide); subcaption excluded |
| `p3-bdpo-fig2b.png` | S50 | Figure 2b, p. 5 (composite) | same p. 5 render at 200 dpi | legend (292, 211, 1408, 262) + panel (292, 619, 1408, 928) | legend strip from panel (a) stacked above panel (b) with a 10 px white gap; disclosed in the slide cite |
| `p3-bdpo-fig3a.png` | S25b | Figure 3a (Llama3.2 1B), p. 6 | `pdftoppm -png -r 300 -f 6 -l 6 bdpo-2605.10998v2.pdf p6` | (454, 1606, 972, 1956) | subcaption excluded; title in HTML |
| `p3-bdpo-fig3b.png` | S25b | Figure 3b (Llama3.2 3B), p. 6 | same p. 6 render at 300 dpi | (1010, 1602, 1539, 1956) | subcaption excluded; title in HTML |
| `p3-bdpo-fig3c.png` | S25b | Figure 3c (Llama3.1 8B), p. 6 | same p. 6 render at 300 dpi | (1571, 1602, 2100, 1956) | subcaption excluded; title in HTML |
| `p3-bdpo-fig5.png` | S26a | Figure 5a+b, p. 8 | `pdftoppm -png -r 200 -f 8 -l 8 bdpo-2605.10998v2.pdf p8` | (292, 199, 1408, 520) | none (1116 px wide); subcaptions excluded |

Pillow: `/workspace/extra/slides-wt/krafton-scratch/venv/bin/python`, `Image.crop(box)`, then
`resize((1200, round(h*1200/w)), Image.LANCZOS)` only where the crop was wider than 1200 px.
Slide keys (marker colours sampled from the crops: Figure 3 `#1b9e77/#7570b3/#e7298a`, Figure 5
`#c44e52/#8172b3`, Figure 2 `#e15759/#4e79a7`) are HTML, not edits to the images.

## Generated charts (dependency-free python3; input numbers at the top of each script)

| File | Slide | Script | Data source |
|---|---|---|---|
| `p3-ablation.svg` | S51 | `src/p3-ablation.py` | Tables 1–2, GPT-4o values (mean ± printed spread) |
| `p3-xstest.svg` | S26b | `src/p3-xstest.py` | §5.7 Table 4 (Llama-3.1 8B, ORR and ASR before/after) |
| `p3-audit.svg` | S52 | `src/p3-audit.py` | §7.2 Table 5, columns Ours, Indirect, TenBenign |

Regenerate: `cd talks/krafton270108/figs/src && for s in p3-ablation p3-xstest p3-audit; do python3 $s.py; done`.

The S13 preference-margin schematic is inline SVG in the deck (no data; concept from §6.1 and
Rafailov et al., NeurIPS 2023).
