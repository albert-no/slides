# Sources for figs/lec08-adversarial (Lecture 8)

All source PDFs fetched 2026-12-27 over HTTPS with `curl -sS -L`. Source PDFs are not committed.
Crops change only the frame; no pixels are repainted. Redrawn charts use only the published cells
listed in `source-data.json`, through `generate-figures.py` (stdlib only, deterministic).

## p1-geirhos-fig4.png (617×826, sha256 41409ee5…8d146e) — cropped, not redrawn
- Source: Geirhos, Rubisch, Michaelis, Bethge, Wichmann, Brendel, "ImageNet-trained CNNs are biased
  towards texture; increasing shape bias improves accuracy and robustness", ICLR 2019, arXiv v3.
  PDF: https://arxiv.org/pdf/1811.12231v3 (sha256 758c0fa11cbba89947e69e3ba4963961e1483a5013916b0b6afbe6f6ff2b56b8).
- Locator: §3.1 "Texture vs shape bias in humans and ImageNet-trained CNNs", PDF page 5; Figure 4 (shape vs texture biases, cue-conflict stimuli), PDF page 6. (Earlier records said §3.2; corrected per owner evidence E11.)
- Kept: the main plot with both axes ("Fraction of 'texture' decisions" / "Fraction of 'shape' decisions"),
  the category icons, the "Shape categories" label, all markers and the vertical mean lines.
- Omitted: the caption text and the right-hand side bar plots. The slide adds an external key.
- Tool: pdftoppm 22.12.0 (poppler). Command:
  `pdftoppm -f 6 -l 6 -r 200 -x 725 -y 207 -W 617 -H 826 -png -singlefile geirhos-1811.12231v3.pdf p1-geirhos-fig4`
- Output sha256: 41409ee59d942a946da11a4eee3c5283e31b2bf01bc6caeb105b5ea749d8146e
- Reproducibility: this hash is for the authoring environment only. PDF p. 6 uses unembedded ZapfDingbats/Helvetica, so marker pixels depend on the local font substitution (authoring check: fontconfig maps them to D050000L and Nimbus Sans); another environment with the same PDF, poppler version and command produced a different hash with the same data and encodings. Byte-identical reproduction across environments is not claimed.

## p1-suppression-relative.svg — redrawn (generated)
- Source: Burgert, Stoll, Rota, Demir, "ImageNet-trained CNNs are not biased towards texture: Revisiting
  feature reliance through controlled suppression", NeurIPS 2025 (camera-ready).
  PDF: https://proceedings.neurips.cc/paper_files/paper/2025/file/57a9b97477b67936298489e3c1417b0a-Paper-Conference.pdf
  (sha256 a85489585842f4278b44b417796df6b05df06995dc4ad7c42c00f2b133a258b4).
  Venue page: https://proceedings.neurips.cc/paper_files/paper/2025/hash/57a9b97477b67936298489e3c1417b0a-Abstract-Conference.html
- Locator: Table 3, PDF page 7. Selected cells only (relative accuracy = accuracy under suppression /
  accuracy on originals): Humans Local Shape 0.763, Texture 0.979; ResNet50-standard Local Shape 0.276,
  Texture 0.795. Plotted as percent of original accuracy (×100). All other rows and columns omitted.
- Record: `source-data.json` → `published.V2_burgert2025_table3`.

## p3-robustbench-fig2-middle.png (1095×725, sha256 34eb2d18…5e19) — cropped, not redrawn
- Source: Croce et al., "RobustBench: a standardized adversarial robustness benchmark", NeurIPS 2021
  Datasets and Benchmarks Track, arXiv v3 (31 Oct 2021).
  PDF: https://arxiv.org/pdf/2010.09670v3 (sha256 f1108a17f3cbbba7a93256ee725d68092c9a6d25204ca4faab92f6f0cbe1a4df).
- Locator: Figure 2, middle panel (reported vs AutoAttack robust accuracy, 54 CIFAR-10 models,
  maximum-coordinate budget 8/255), PDF page 5; setup §3.1, pp. 4–6.
- Kept: all points, both axes, the diagonal and the legend. Unmodified crop; no read-off point values.
- Tool: pdftoppm 22.12.0 (poppler). Command:
  `pdftoppm -f 5 -l 5 -r 600 -x 1990 -y 585 -W 1095 -H 725 -png -singlefile robustbench-2010.09670v3.pdf p3-robustbench-fig2-middle`
- Output sha256: 34eb2d18e96bafb3df0dfe8b6a6cd58351cc5435683bfddb676970768bfd5e19

## p4-certified-radius.svg — redrawn (generated)
- Source: Cohen, Rosenfeld, Kolter, "Certified Adversarial Robustness via Randomized Smoothing",
  ICML 2019, PMLR 97. PDF: https://proceedings.mlr.press/v97/cohen19c/cohen19c.pdf
  (sha256 409715d2ae1cd52d39b0a78ed1227edbdaa575be76dd40ab66b9869e97de4551).
- Locator: Table 1, PDF page 2 (approximate certified accuracy, ImageNet). Selected cells: L2 radius 1.0,
  sigma 0.50, 37%; L2 radius 2.0, sigma 0.50, 19% (standard accuracy 57% for both, not plotted).
  Setup (500 ImageNet test examples, alpha 0.001, 100,000 noise samples, ResNet-50): PDF page 7, §4.
- Record: `source-data.json` → `published.V5_cohen2019_table1`.

## Regenerating and checking
- `python3 -I generate-figures.py` writes both SVGs; `python3 -I generate-figures.py --check` exits 1 if
  either stored SVG differs from what the published cells produce.
- Both SVGs use a 960×400 viewBox with 24–30 unit labels; display them at ≥ 800 px wide so the smallest
  label stays at or above the 1.25rem floor.
- `checks/check-lec08-adversarial.py` re-verifies the cells, labels, fixtures and deck structure.

## Fictional fixtures (not sources)
`source-data.json` → `fictional` holds the lecture's invented teaching fixtures (E08/E10): the
router-v2 100-case counts (90 / 80 / 72; partition 10 + 10 + 8 + 72), the two-coordinate geometry
(change (0.03, 0.04), budget 0.04; max-coordinate size 0.04, Euclidean size 0.05) and the symbolic
score ledger (a, b, c → s; a′, b′, c′ → s′; no numbers). They are labelled fictional and drawn inline in the deck.
