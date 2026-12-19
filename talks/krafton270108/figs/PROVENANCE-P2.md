# Figure provenance — package P2 (SafePath, slides S21b, S22a, S22b, S46, S47, S48)

Source PDF: Jeung, Yoon, Kahng, No, "SAFEPATH: Preventing Harmful Reasoning in Chain-of-Thought
via Early Alignment", NeurIPS 2025 proceedings,
https://proceedings.neurips.cc/paper_files/paper/2025/file/8fe848139b3b79ddd4d80a858492b8df-Paper-Conference.pdf
(30 pages, PDF CreationDate 2025-10-23; local copy `krafton-src/safepath-neurips25.pdf`).

## Crops (pdftoppm, then Pillow LANCZOS resize; captions "Figure N: ..." excluded)

Resize: `Image.open(f).convert('RGB').resize((1200, round(h*1200/w)), Image.LANCZOS).save(out, optimize=True)`
with `/workspace/extra/slides-wt/krafton-scratch/venv/bin/python`.

| File | Slide | Source | Command | Resize |
|---|---|---|---|---|
| `p2-safepath-fig2.png` (1200×290) | S21b | Figure 2, PDF p4, with legend and (a)–(c) labels | `pdftoppm -png -r 300 -f 4 -l 4 -x 432 -y 285 -W 1689 -H 408 -singlefile safepath-neurips25.pdf fig2` | 1689 → 1200 wide |
| `p2-safepath-fig7.png` (1200×355) | S46 | Figure 7, PDF p8, three panels | `pdftoppm -png -r 300 -f 8 -l 8 -x 432 -y 285 -W 1689 -H 500 -singlefile safepath-neurips25.pdf fig7` | 1689 → 1200 wide |
| `p2-safepath-fig4.png` (624×526) | S47 | Figure 4, PDF p6, bar chart with axes | `pdftoppm -png -r 400 -f 6 -l 6 -x 2196 -y 3128 -W 624 -H 526 -singlefile safepath-neurips25.pdf fig4` | none |

## Generated charts (dependency-free python3; inputs at the top of each script)

| File | Slide | Script | Source values |
|---|---|---|---|
| `p2-harm-bars.svg` | S22a | `src/p2-harm-bars.py` | Table 1 (PDF p5), R-8B: Harmfulness Average and Robustness Average rows |
| `p2-reasoning-delta.svg` | S22b | `src/p2-reasoning-delta.py` | Table 1 (PDF p5), R-8B: Reasoning rows MATH500, GPQA, AIME24, MBPP, Average; plotted as method − base |
| `p2-train-time.svg` | S48 | `src/p2-train-time.py` | Table 2 (PDF p7): training minutes, R-7B and R-8B |

Regenerate: `cd figs/src && python3 p2-<name>.py` (writes `../p2-<name>.svg`).
Table 1 is used rather than the Figure 1 summary panel: Figure 1's reasoning bars are the
three-benchmark mean (no MBPP) and differ from the Table 1 average.
