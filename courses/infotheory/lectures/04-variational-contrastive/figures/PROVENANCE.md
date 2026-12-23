# Figure provenance: 04-variational-contrastive

## lecture10 (InfoNCE and CLIP)

Source: Radford, Kim, Hallacy et al., *Learning Transferable Visual Models From Natural Language Supervision*, ICML 2021 (PMLR 139), https://proceedings.mlr.press/v139/radford21a/radford21a.pdf (evidence E10, E14). Figure 1 ("Summary of our approach"), PDF page 2.

Render: `pdftoppm -r 600 -f 2 -l 2 -png radford2021.pdf rad600` -> `rad600-02.png`, 5100 x 6600 px.
Crop: PIL `Image.crop(box)` with box = (left, top, right, bottom) in that render, then resized to width 1200 (LANCZOS, aspect kept). Caption excluded. Labels and content unchanged; no recolouring or redrawing.

| File | Panel | Crop box (600 dpi px) | Output px | Slide |
|---|---|---|---|---|
| `lecture10-radford-fig1-p1-text.png` | (1) top: text encoder, T_1..T_N | (457, 556, 2472, 1222) | 1200 x 397 | S24a2 |
| `lecture10-radford-fig1-p1-matrix.png` | (1) bottom: image encoder, I_i . T_j grid | (457, 1222, 2472, 2006) | 1200 x 467 | S24b |
| `lecture10-radford-fig1-p2-prompts.png` | (2) label text -> prompt -> text encoder | (2505, 556, 4530, 1300) | 1200 x 441 | S36a |
| `lecture10-radford-fig1-p3-zeroshot.png` | (3) image encoder, I_1 . T_j scores | (2505, 1310, 4530, 2006) | 1200 x 412 | S36b |

Slide citation: "Radford et al., ICML 2021 — Figure 1, panel (n) (crop)". The note articles for S24a2, S24b, S36a and S36b repeat the page, boxes and command.

Generated (not cropped) exhibits in lecture10 are inline SVG; their coordinates (S21b, S22b, S31b) are asserted by `checks/check-infonce-clip.py`.

## problems09 (Distortion Transformations)

Instructor illustrations, not exam material and not measurements. Written deterministically by `python3 checks/check-problems09.py` (run from this folder; overwrites the three files with identical bytes). Inputs: Gaussian squared-error curve R0(D) = max(0, ½ log₂(σ²/D)), σ² = 1.

| File | Content | Parameters | Slide |
|---|---|---|---|
| `problems09-shift.svg` | R0(D) and the shifted R0(D − a) | a = 1 | S08 |
| `problems09-scale.svg` | R0(D) and the rescaled R0(D/b) | b = 2 | S14 |
| `problems09-gaussian.svg` | R(D) for d = 5(x − x̂)² + 3: +∞ for D ≤ 3, ½ log₂(5σ²/(D − 3)) for 3 < D < 3 + 5σ², 0 beyond | σ² = 1 | S20 |

## lecture09, problems10

No files. Every exhibit is inline HTML/SVG in the deck. The computed plots in lecture09 (S17b, S28a) are regenerated and compared by `checks/check-bounds.py`; the problems10 numbers by `checks/check-problems10.py`.
