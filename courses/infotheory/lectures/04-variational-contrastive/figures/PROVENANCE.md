# Figure provenance: 04-variational-contrastive

## lecture10 (InfoNCE and CLIP)

Source: Radford, Kim, Hallacy et al., *Learning Transferable Visual Models From Natural Language Supervision*, ICML 2021 (PMLR 139), https://proceedings.mlr.press/v139/radford21a/radford21a.pdf (evidence E10, E14). Figure 1 ("Summary of our approach"), PDF page 2.

Render: `pdftoppm -r 600 -f 2 -l 2 -png radford2021.pdf rad600` -> `rad600-02.png`, 5100 x 6600 px.
Crop: PIL `Image.crop(box)` with box = (left, top, right, bottom) in that render, then resized to width 1200 (LANCZOS, aspect kept). Caption excluded. Labels and content unchanged; no recolouring or redrawing.

| File | Panel | Crop box (600 dpi px) | Output px | Slide |
|---|---|---|---|---|
| `lecture10-radford-fig1-p1-text.png` | (1) top: text encoder, T_1..T_N | (457, 556, 2472, 1222) | 1200 x 397 | S24a |
| `lecture10-radford-fig1-p1-matrix.png` | (1) bottom: image encoder, I_i . T_j grid | (457, 1222, 2472, 2006) | 1200 x 467 | S24b |
| `lecture10-radford-fig1-p2-prompts.png` | (2) label text -> prompt -> text encoder | (2505, 556, 4530, 1300) | 1200 x 441 | S36a |
| `lecture10-radford-fig1-p3-zeroshot.png` | (3) image encoder, I_1 . T_j scores | (2505, 1310, 4530, 2006) | 1200 x 412 | S36b |

Slide citation: "Radford et al., ICML 2021 — Figure 1, panel (n) (crop)". The note articles for S24a/b and S36a/b repeat the page, boxes and command.

Generated (not cropped) exhibits in lecture10 are inline SVG; their coordinates (S21, S22, S31) are asserted by `checks/check-infonce-clip.py`.
