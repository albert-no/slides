# Sources for figs/lec03-membership (Lecture 3)

All files fetched 2026-12-27 over HTTPS with `curl -sSL`. Crops change only the frame; no pixels are repainted.
No ImageMagick or PIL is installed, so each crop is a direct `pdftoppm` region render of the vector page.

## carlini2022-fig3-hard-outlier.png (730×610)
- Source: N. Carlini, S. Chien, M. Nasr, S. Song, A. Terzis, F. Tramèr, "Membership Inference Attacks From First Principles",
  IEEE S&P 2022. Author version arXiv:2112.03570v2, PDF https://arxiv.org/pdf/2112.03570v2
  (sha256 f2e97289…bb68e1). Proceedings record: https://ieeexplore.ieee.org/document/9833649/
- Locator: Figure 3, bottom-right panel ("hard to fit / outlier", truck), printed/PDF page 5.
- Treatment: page 5 rendered at 600 dpi and cropped to the one panel.
  - Kept: the panel frame, panel title, the truck thumbnail, both histograms, the panel's own unlabeled y tick marks, the x tick labels.
  - Removed: the other three panels, the shared y tick labels, the legend and the caption.
  - The slide adds an external key (x = loss, log scale, left = better fit; y = count of reference models; pink = IN, blue = OUT).
- Command: `pdftoppm -f 5 -l 5 -r 600 -x 1540 -y 1110 -W 730 -H 610 -png carlini.pdf c2`

## hayes2025-fig5b.png (1110×720)
- Source: J. Hayes et al., "Exploring the limits of strong membership inference attacks on large language models",
  NeurIPS 2025. PDF https://papers.neurips.cc/paper_files/paper/2025/file/7f0f3a1d358f8a902b1c4b15a6848d71-Paper-Conference.pdf
  (sha256 d9fbd02d…f4dbd094). Abstract page:
  https://papers.neurips.cc/paper_files/paper/2025/hash/7f0f3a1d358f8a902b1c4b15a6848d71-Abstract-Conference.html
- Locator: Figure 5(b) ("Unstable member sample"), printed/PDF page 8.
- Treatment: page 8 rendered at 600 dpi and cropped to panel (b).
  - Kept: the panel title, legend, axes, tick labels, axis titles and the in-plot "FPR=1e-02 / flip = 0.503" annotation.
  - Removed: panel (a), the sub-caption "(b) Unstable member sample" and the figure caption.
  - The slide adds an external key.
- Command: `pdftoppm -f 8 -l 8 -r 600 -x 3120 -y 785 -W 1110 -H 720 -png hayes.pdf h2`

## Generated exhibits (G01–G15)
- Drawn inline in `lec03-mia.html` as SVG. The markup between each `<!-- Gnn:begin -->` / `<!-- Gnn:end -->` pair is
  written by `python3 courses/trustworthy-ai/checks/check-lec03-membership.py --write` (stdlib only) and verified
  line by line (leading indentation ignored) by the same script run with no arguments.
- Inputs are listed in the script: the illustrative toy table (E19), the reported AUCs of Hayes et al. 2025
  Figure 2(a) (E23) and Marek et al. 2026 Tables 2–3 (E18). The script also re-checks the E07, E20, E21 and E22
  arithmetic used on the slides and in the technical supplement.
