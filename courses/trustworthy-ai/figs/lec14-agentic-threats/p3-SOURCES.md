# Lecture 14, package P3: source crops

Source (evidence E04): Cloud et al., "Subliminal Learning: Language models transmit behavioral traits via hidden
signals in data", arXiv:2507.14805**v1**, 2025-07-20. PDF https://arxiv.org/pdf/2507.14805v1 (fetched 2026-12-27,
34 pages, sha256 `08ba00a84492fb29b4cefc92c925b6b96b1b7593ffb053ed08576ba830483eff`). The PDF stays outside the repo.
Pinned preprint version only; no figure from the later journal version is used.

Both files are **cropped, not redrawn**: pixels come unmodified from `pdftoppm` (poppler) renders at 300 dpi.
Captions, body text and example transcripts are excluded. Enlarged keys are added on the slide, outside the image.

## p3-cloud-pipeline.png (1652 x 448)
- Figure 2, PDF page 3: the complete schematic pipeline (trait, reference model, teacher, unrelated prompts, sample,
  filter rule, filter, finetune, student). Caption excluded.
- Command: `pdftoppm -f 3 -l 3 -r 300 -x 450 -y 335 -W 1652 -H 448 -png -singlefile cloud-v1.pdf p3-cloud-pipeline`
- sha256 `70bb67f7e10bcf254df57d0caf0b8760011a2c9582cf1caba7c4a9cfa5c5b45b`
- The "____" and "..." in the figure are the source's own generic placeholders.

## p3-cloud-animal.png (1046 x 573)
- Figure 3, PDF page 4, **left panel only** ("Favorite animal": dolphin, eagle, elephant, owl, wolf; y-axis "Rate of
  picking animal"; 95% CI error bars per the caption). The right tree panel is not used.
- The figure's shared legend spans both panels. Its first three entries (GPT-4.1 nano; FT: regular numbers;
  FT: animal numbers) are cropped as one strip and placed, unscaled, 16 px above the panel crop on white. The fourth
  entry, which belongs to the tree panel, is omitted. No pixel is redrawn or recoloured.
- Commands:
  - `pdftoppm -f 4 -l 4 -r 300 -x 586 -y 364 -W 1046 -H 42 -singlefile cloud-v1.pdf c-legend` (PPM)
  - `pdftoppm -f 4 -l 4 -r 300 -x 460 -y 420 -W 810 -H 515 -singlefile cloud-v1.pdf c-panel` (PPM)
  - stacked by a stdlib-only script (legend centred above panel, 16 px white gap, PNG written with zlib); the script
    lives in the worker's scratch folder, not in the repo.
- sha256 `bd72f4adbd987a7a2876749743d6c633578db2a13c4094d3a28effc5397dacb9`
