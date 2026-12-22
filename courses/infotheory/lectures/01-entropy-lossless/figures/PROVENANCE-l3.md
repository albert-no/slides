# Provenance: lecture03 figure crops (`l3-` prefix)

## l3-deletang-fig1-steps12.png, l3-deletang-fig1-steps34.png (lecture03 S27a, S27b)
- Source: G. Delétang et al., "Language Modeling Is Compression", ICLR 2024, Figure 1 (page 2).
  https://proceedings.iclr.cc/paper_files/paper/2024/file/3cbf627fa24fb6cb576e04e689b9428b-Paper-Conference.pdf
- Cropped from the committed capture `deletang2024-fig1.png` (1780 x 780 px; capture command in `PROVENANCE.md`).
- Crop boxes, pixels in `deletang2024-fig1.png`, PIL `(left, top, right, bottom)`, right/bottom exclusive:
  - `l3-deletang-fig1-steps12.png`: `(44, 134, 808, 652)` -> 764 x 518 px. Columns 1-2 (steps A, I) with the red arrows.
  - `l3-deletang-fig1-steps34.png`: `(806, 134, 1706, 652)` -> 900 x 518 px. Columns 3-4 (steps X, I) with the incoming blue and the green arrows.
- Omitted by both crops: the "Input (4 bytes)" title and input-letter row (y < 134), the output-bit row and "Output (7 bit)" title (y >= 652), the other two columns, and the caption (already excluded from the capture).
- Processing: crop only (`PIL.Image.crop`, saved as PNG with `optimize=True`). No resampling, recolouring, retouching or added marks.
