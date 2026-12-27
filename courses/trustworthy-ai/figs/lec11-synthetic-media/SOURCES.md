# Lecture 11 figures: sources and provenance

Folder: `courses/trustworthy-ai/figs/lec11-synthetic-media/`. The four `p3-*.svg` data figures are
**generated** by `generate-figures.py` (Python stdlib, arithmetic and SVG text only; no network, no model, no
detector or watermarking code) from `source-data.json`; they are redrawn, not cropped. Further files are
unchanged source copies: `p3-liang-fig1a.png` (a crop of one published figure panel), its two row crops
`p3-liang-fig1a-top.png` and `p3-liang-fig1a-bottom.png`, and `p4-c2pa-manifest.svg` (a byte-identical copy of
a specification figure); see the last sections.

```
python3 generate-figures.py          # rewrite the four SVGs
python3 generate-figures.py --check  # exit 1 if any SVG differs from a fresh build
python3 ../../checks/check-lec11-synthetic-media.py
```

`source-data.json` keeps two provenance classes in separate sections. They are never pooled, and only the
second one is fictional (evidence E11).

## Published measurement: `p3-raid-generator-bars.svg`

- Source: RAID benchmark paper, Dugan et al., ACL 2024 (long paper 674), final proceedings PDF
  https://aclanthology.org/2024.acl-long.674.pdf (landing page https://aclanthology.org/2024.acl-long.674/).
- Locator: **Table 15**, PDF p. 27 (printed p. 12489), row GPTZero, non-adversarial outputs, columns
  Mistral base / chat and MPT base / chat: **28.9 / 95.6 / 24.8 / 85.9** (% of generated texts detected).
- Condition: per-domain threshold set for a target 5% false-positive rate on human-written text
  (Section 5.2; Appendix F.2 "Thresholds", PDF p. 23 / printed p. 12485; Appendix C "Per-Domain Threshold
  Tuning", PDF pp. 15-16; achieved human FPR in Table 13, PDF p. 26). Locators per evidence E05, E10, E11.
- Verification: PDF fetched 2026-12-27 into worker scratch (not committed), sha256
  `830c6b045d5c66f0c82f51f758274d38d00757382942da60c315689b97424189`; `pdftotext -f 27 -l 27 -layout`
  shows the GPTZero row with the four values above and the caption "Table 15: Accuracy at FPR=5% for
  detectors on non-adversarial outputs of different models."
- Treatment: four selected cells redrawn as horizontal bars on a full 0-100 % axis. Historical 2024 snapshot
  of one detector; not a current product claim, not a ranking, no causal claim about chat tuning.

## Illustrative fixtures (fictional, evidence E08): three SVGs

- `p3-threshold-toy.svg`: 12 fictional human scores and 8 fictional generated scores (fixed values in
  `source-data.json`), flag rule `score >= cutoff`. Cutoff 0.5: 4 / 12 false alarms, 6 / 8 detected.
  Cutoff 0.7: 1 / 12 false alarms, 4 / 8 detected. Ties at 0.5 and 0.7 are counted as flagged.
  Scores are arbitrary, not calibrated probabilities and not a watermark test statistic.
- `p3-base-rate-a.svg`: fixture A, 10,000 items, 100 generated / 9,900 human, assumed sensitivity 80% and
  false-positive rate 1%: TP 80, FN 20, FP 99, TN 9,801, 179 flags (precision 80 / 179 = 44.7%).
- `p3-base-rate-b.svg`: fixture B, same total and assumed rates, 2,000 generated / 8,000 human:
  TP 1,600, FN 400, FP 80, TN 7,920, 1,680 flags (precision 1,600 / 1,680 = 95.2%).
- Each SVG carries a `<desc>` provenance line marking it fictional (E08). `p3-threshold-toy.svg` also says
  "fictional" in its visible figure text; the two base-rate SVGs carry it in their descriptions, and the deck
  captions under them (S50c, S78) visibly label them as fictional fixtures A and B. No unlabeled empirical claim.

## Display

All four use a 1080-unit-wide viewBox. Primary labels are 25 units; ticks and secondary labels 24 units,
so they stay at or above 20 px at the deck's display widths (1080 px on S20, S49, S50c, S78 and S81). Fonts fall back to the system sans (DejaVu Sans) inside `<img>`.

## Output hashes (sha256, at generation)

```
c95f01d8e7a1061e273b31a44a2759a5b9eb37463fe76abcd15536b10da24e6c  p3-threshold-toy.svg
ca6a5931b38ea3163d1c301fc2adc55e9d58d855ad7e47e8dee6f5e5d0de14b4  p3-base-rate-a.svg
6ec960b53ba57ad480b16e654113d383c87ca77330f4651a834291f1110e0ff7  p3-base-rate-b.svg
afeddba946e7b953d63f00494814f1c3396d4da9a3ded2084f7348e7a6e060de  p3-raid-generator-bars.svg
```

## Source copy: `p3-liang-fig1a.png` (full panel; retained, superseded on the slides by the two row crops)

- Source: Liang, Yuksekgonul, Mao, Wu and Zou, *Patterns* 4(7):100779, 2023; author manuscript
  arXiv:2304.02819v3 (10 Jul 2023), https://arxiv.org/pdf/2304.02819v3 (evidence E06) — PDF fetched 2026-12-27
  (not committed), 9 pp., sha256 `9019ad9a465a7e5a6d13e372a1eccbb51321aa50a046e4510385865234194efb`.
- Locator: PDF p. 6, Figure 1, panel a only (panel label, seven detector rows, legend, axes, x-axis title);
  panels b-d and the caption are excluded.
- Crop: `pdftoppm -r 200 -f 6 -l 6 -x 100 -y 320 -W 1112 -H 630 -png -singlefile liang-2304.02819v3.pdf
  p3-liang-fig1a` (poppler 22.12.0). Pixels unchanged; data and aspect ratio unchanged.
- Output: 1112 x 630 PNG, sha256 `26453450de69fb436fb8d9a8affd694ebfd6337424810be181630e9e2a2c38f4`.

## Source copies: `p3-liang-fig1a-top.png` and `p3-liang-fig1a-bottom.png` (slides S52b1, S52b2)

- Source and PDF: as above (same pinned arXiv v3 PDF, sha256
  `9019ad9a465a7e5a6d13e372a1eccbb51321aa50a046e4510385865234194efb`, re-fetched 2026-12-27 and
  hash-checked; not committed). Same resolution and x-window as the full-panel crop; the cut is at page-raster
  row y = 646, in the white gap between the OpenAI and Crossplag rows.
- Top (S52b1): panel label and the first four detector rows (Originality.ai, Quil.org, Sapling, OpenAI).
  `pdftoppm -r 200 -f 6 -l 6 -x 100 -y 320 -W 1112 -H 326 -png -singlefile liang-2304.02819v3.pdf
  p3-liang-fig1a-top` (poppler 22.12.0). Output 1112 x 326 PNG, sha256
  `cbf8b5d562d137d271e4b4fc790b420008fee895a2aa2c32ec267729acbdedbc`.
- Bottom (S52b2): the last three rows (Crossplag, GPTZero, ZeroGPT), legend, x-axis ticks and x-axis title.
  `pdftoppm -r 200 -f 6 -l 6 -x 100 -y 646 -W 1112 -H 304 -png -singlefile liang-2304.02819v3.pdf
  p3-liang-fig1a-bottom` (poppler 22.12.0). Output 1112 x 304 PNG, sha256
  `61887672e37c09ca527cd962b0fedb7ca6932f68783dd8886feff06e017425b8`.
- Check: the decoded pixel rows of top followed by bottom equal those of `p3-liang-fig1a.png` exactly
  (630 rows, compared 2026-12-27). Pixels unchanged; no row, bar, value or label dropped or repainted.
- Slide treatment: each crop shown at 900 px wide; a body-size key line restates the x-axis meaning and
  "lower is better", and a body-size table under each crop repeats every detector name and both cohort values
  read from the figure (evidence E06 rounded values). The 2023 scope is in the slide citation.

## Source copy: `p4-c2pa-manifest.svg` (slide S61a)

- Source: C2PA Technical Specification 2.2, §1.3, Figure 1 (C2PA Manifest),
  https://spec.c2pa.org/specifications/specifications/2.2/specs/_images/Manifest.drawio.svg — fetched
  2026-12-27, byte-identical copy (original vector and constituent labels retained).
- Output: 3659 bytes, sha256 `1d0a2e7fe557029044f03ac9f84fe690089052ee7a23b0319c1d38370835fdfe`.
