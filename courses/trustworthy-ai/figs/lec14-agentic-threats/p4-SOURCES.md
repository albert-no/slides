# P4 assets: AI Control (lecture 14)

Fetched 2026-12-27.

Source: Greenblatt, Shlegeris, Sachan & Roger, "AI Control: Improving Safety Despite Intentional Subversion",
ICML 2024, PMLR 235.
- Page: https://proceedings.mlr.press/v235/greenblatt24a.html
- PDF: https://raw.githubusercontent.com/mlresearch/v235/main/assets/greenblatt24a/greenblatt24a.pdf
- PDF sha256: 21ff7e1fba042526de65b36c9973babd26b417c29d6d40f28f74e0970aa069a6 (kept outside the repo)

| File | What | Method | sha256 |
|---|---|---|---|
| p4-control-usage.png | Fig. 1, PDF p. 2, left panel (setting: U, T, H) | cropped, not redrawn | 561736bdc689c95663664adb9ffd5cbce6a7f3f209c63565d5303ea44288f81f |
| p4-control-safety.png | Fig. 1, PDF p. 2, right panel (safety question) | cropped, not redrawn | c3d715b4b3df318e237ae4fe5c83703081b59d4ace04d50ebfb1d645cd509fc6 |
| p4-control-safety-bars.svg | Table 1, PDF p. 4: safety of upfront auditing (15%) and trusted monitoring (62%) | redrawn from the two table cells | e238e410a3c2648e6cd57b2c8b833e03f005d0da7cc833dbf06bd9cf71c449fa |
| p4-control-data.json | the numbers used, with locators | transcribed | — |

Crop commands (poppler pdftoppm, no other image editing):

    pdftoppm -r 250 -f 2 -l 2 -x 433  -y 220 -W 572 -H 655 -png -singlefile greenblatt24a.pdf p4-control-usage
    pdftoppm -r 250 -f 2 -l 2 -x 1053 -y 220 -W 580 -H 655 -png -singlefile greenblatt24a.pdf p4-control-safety

Rebuild everything: `python3 p4-build-figures.py <path/to/greenblatt24a.pdf>` (checks the PDF sha256 first).
