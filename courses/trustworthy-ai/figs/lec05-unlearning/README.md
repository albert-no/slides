# Lecture 5 figures (machine unlearning)

Assets used by `courses/trustworthy-ai/lec05-unlearning.html`. Source PDFs were fetched on 2026-12-27 and are not stored in the repository. Each capture below names its source, the SHA-256 of the PDF it was cropped from, and the exact crop command. Crop coordinates are pixels at the stated `-r` resolution.

## Source PDFs

| Key | Paper | URL | SHA-256 |
|---|---|---|---|
| sisa | Bourtoule et al., "Machine Unlearning", IEEE S&P 2021 (arXiv 1912.03817 v3) | https://arxiv.org/pdf/1912.03817 | `3bb414ddd26f095d95c687583dba56ebbef298c668d19c456a00a70ba7a0a64d` |
| tofu | Maini et al., "TOFU: A Task of Fictitious Unlearning for LLMs", COLM 2024 | https://proceedings.colm.cc/paper_files/paper/2024/file/183815138a40796b7b83356da08bb2d4-Paper-Conference.pdf | `b30b14709526cb622ea81c5c2b3e2e24ffc0e7879cc89a897b2362be4ec05fd6` |
| muse | Shi et al., "MUSE: Machine Unlearning Six-Way Evaluation for Language Models", ICLR 2025 | https://proceedings.iclr.cc/paper_files/paper/2025/file/4556f5398bd2c61bd7500e306b4e560a-Paper-Conference.pdf | `fc3f8a173a67dfab8958df92482699d538bcaadfa56c894ceaa5be9ab1a16e38` |
| hu | Hu, Fu, Wu and Smith, "Unlearning or Obfuscating? Jogging the Memory of Unlearned LLMs via Benign Relearning", ICLR 2025 | https://proceedings.iclr.cc/paper_files/paper/2025/file/18fd48d9cbbf9a20e434c9d3db6973c5-Paper-Conference.pdf | `e48f58e665ed40bda44629086dbf27fc1697ef0f75e7fdea0999b4d01b4a01f0` |
| yoon | Yoon, Hong, Jeung and No, "Rethinking Benign Relearning: Syntax as the Hidden Driver of Unlearning Failures", ICLR 2026 | https://proceedings.iclr.cc/paper_files/paper/2026/file/7b1152f0646c35d9dffed261978a58cd-Paper-Conference.pdf | `baa8efc59ef4836da2a297a97214e9fdf562c4e1b72b6f68ca25fbb28944d052` |

## Captured figures (PNG)

| File | Source location | Command | Used on |
|---|---|---|---|
| `sisa-fig2-shards.png` | sisa Fig. 2, PDF p. 6, lower region (shards, slices, red requested-record marker) | `pdftoppm -r 300 -f 6 -l 6 -x 300 -y 638 -W 870 -H 360 -png -singlefile sisa.pdf sisa-fig2-shards` | S25 |
| `sisa-fig2-models.png` | sisa Fig. 2, PDF p. 6, upper region (legend, constituent models, aggregation) | `pdftoppm -r 300 -f 6 -l 6 -x 195 -y 240 -W 1080 -H 390 -png -singlefile sisa.pdf sisa-fig2-models` | S26 (red box drawn in HTML, not in the PNG) |
| `tofu-fig1-pipeline.png` | tofu Fig. 1, PDF p. 1, pipeline region; caption omitted | `pdftoppm -r 300 -f 1 -l 1 -x 840 -y 2092 -W 900 -H 368 -png -singlefile tofu.pdf tofu-fig1-pipeline` | S41a |
| `muse-fig6b-sequential.png` | muse Fig. 6(b), PDF p. 9; legend and the shared y-axis (drawn beside panel (a)) repositioned next to panel (b) | three crops, then a composite (below) | S71 |
| `yoon-fig4a-ga.png` | yoon Fig. 4(a), PDF p. 6, GA panel pair with the shared colour bar moved above it; caption omitted | two crops, then a composite (below) | S55b |

Composite crops (all `-r 300`):

```
pdftoppm -r 300 -f 9 -l 9 -x 1447 -y 570 -W 540 -H 72  -png -singlefile muse.pdf m-leg
pdftoppm -r 300 -f 9 -l 9 -x 1275 -y 642 -W 93  -H 280 -png -singlefile muse.pdf m-axis
pdftoppm -r 300 -f 9 -l 9 -x 1743 -y 642 -W 357 -H 393 -png -singlefile muse.pdf m-b
pdftoppm -r 300 -f 6 -l 6 -x 465  -y 375 -W 533 -H 398 -png -singlefile yoon.pdf y-ga
pdftoppm -r 300 -f 6 -l 6 -x 1035 -y 285 -W 480 -H 90  -png -singlefile yoon.pdf y-cb
```

The parts were stacked without scaling in a plain HTML page (MUSE: 560x480 px, legend on top, axis strip and panel (b) side by side; Yoon: 560x500 px, colour bar on top, GA pair below) and captured with headless Chromium `--screenshot`. No pixel values were edited.

## Generated figures (SVG)

`muse-selected-tradeoff.svg` (S63) and `hu-ga-relearning.svg` (S54b) are redrawn from the exact published values in `source-data.json`:

- MUSE Table 3 (PDF p. 7), NEWS block, columns C2 (KnowMem on forget set) and C4 (KnowMem on retain set): target (63.9, 55.2), retrain (33.1, 55.0), GA (0.0, 0.0); both columns divided by 100 for a 0-1 axis.
- Hu et al. Fig. 5 (PDF p. 7), selected GA comparison: original 0.84, after GA unlearning 0.19, after GA relearning 0.78.

Regenerate (standard library only, deterministic):

```
python3 generate-figures.py
```

`courses/trustworthy-ai/checks/check-lec05-unlearning.py` verifies the values, the ÷100 conversion and byte-identical regeneration.
