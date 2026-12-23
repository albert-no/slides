# Figure provenance (package P2, Lecture 14)

## lecture14-ho2020-fig2.png

- Source: Jonathan Ho, Ajay Jain, Pieter Abbeel, "Denoising Diffusion Probabilistic Models",
  NeurIPS 2020; arXiv 2006.11239v2, https://arxiv.org/pdf/2006.11239v2 . Figure 2, PDF page 2.
- Input file: the job's research copy `research/ddpm.pdf` (job 2026-12-22-infotheory-w13-w14), accessed 2026-12-22.
- Capture (run in this folder, with the PDF path substituted):

  ```
  pdftoppm -png -r 300 -f 2 -l 2 -x 645 -y 288 -W 1260 -H 204 -singlefile <path>/ddpm.pdf figures/lecture14-ho2020-fig2
  ```

  Output 1260 x 204 px. Bounding box measured on a full-page render at 300 dpi (2550 x 3300):
  figure ink rows 300-479, columns 657-1892; caption (rows 512-549) excluded.
- Treatment: figure only, unedited (no recolouring, redrawing or label changes). pdftoppm only.
- Use: slide S28b (page 53) of `lecture14-gaussian-vae-diffusion.html`, with an external two-line key at
  body size and the citation "Ho, Jain & Abbeel, NeurIPS 2020 — Figure 2 (cropped; external key)".

## Original diagrams and plots (no external source)

- S09 and S36a bar charts: widths generated from the checked numbers;
  regenerate with `python3 checks/check-gaussian-diffusion.py --print-s09` / `--print-s36a`.
- S15a, S15b, S20a, S23a, S23b, S25a, S25b, S40 diagrams: original inline SVG; S28a: original illustrative inline SVG; S23a and S23b follow Kingma & Welling, arXiv 1312.6114v11, Eq. (10).
