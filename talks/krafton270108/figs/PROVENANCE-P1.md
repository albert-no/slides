# Figure provenance — package P1

All downloads were stored in fresh directories under `/workspace/extra/slides-wt/krafton-src/` and read
with pdftotext / pdfimages / pdftoppm / mutool; Python touching them ran with `-I`.

| File | Slide | Source | Treatment | Script |
|---|---|---|---|---|
| `p1-openai-midtrain-fig1.png` | S14a2 | Korbak et al., "How Far Does Alignment Midtraining Generalize?", OpenAI Alignment Research Blog, 27 Mar 2026 — Figure 1. <https://openai.com/safety-alignment/how-far-does-alignment-midtraining-generalize/>. Image fetched via `https://openai.com/_next/image?url=https%3A%2F%2Fcdn.openai.com%2Fmdx-assets%2F59c1d554-5401-41c6-8f2a-e8b328962db4%2F18c3291ed18b.48179db8.png&w=3840&q=90` (direct CDN URL returned 403). | Crop rows y 106–632 (panel titles and legend removed, all three panels kept), resize to 1200 px wide. Titles and legend re-set in HTML. | `src/p1-crops.py` |
| `p1-zhao-fig1b.png` | S14b | Zhao, Jiang, Choi, Xiao, arXiv 2610.26809v1 (19 Oct 2026, preprint) — Figure 1(b). | `pdftoppm -png -r 300 -f 2 -l 2 -x 1230 -y 330 -W 1080 -H 680 zhao-2610.26809v1.pdf zhao-b`, then crop box (0, 0, 1080, 572) to drop the legend rows. Key re-set in HTML. | `src/p1-crops.py` |
| `p1-qi-fig1.png` | S15 | Qi et al., "Safety Alignment Should Be Made More Than Just a Few Tokens Deep", ICLR 2025 — Figure 1 (PDF p. 4). | Native embedded raster: `pdfimages -png -f 4 -l 4 qi-iclr25.pdf raw` → `raw-000.png` (640×480). Pixels unmodified; converted to RGB. No caption in the raster. | `src/p1-crops.py` |
| `p1-arditi-fig3.svg` | S18 | Arditi et al., "Refusal in Language Models Is Mediated by a Single Direction", NeurIPS 2024, arXiv 2406.11717v3 — Figure 3 (PDF p. 5). | Redraw. Bar heights read from the vector geometry (`mutool draw -F trace` on page 5), measured against the gridline span y=74.20369 (0) to y=272.16 (1.0); all values fall on multiples of 0.01 (n=100). Standard-error bars restored as in the source: SE = sqrt(p(1−p)/n), n = 100 (App. D.4), computed from the digitized fractions; labels enlarged. | `src/p1-arditi-fig3.py` |

S04, S08, S11, S14a1 and S17 use HTML/inline-SVG diagrams built in the deck; S08 is a simplified redraw of
METR (Greenblatt, Cotra, Wijk, 26 Aug 2026) Figure 1, S14a1 of the OpenAI report's Figure 2 setup, and S17
is an illustrative schematic of Arditi et al. §2.3 with no measured points.

Regenerate:

```
venv/bin/python -I figs/src/p1-crops.py <dir with openai-mid-fig1.png, zhao-b-02.png, qi-raw-000.png> figs
python3 -I figs/src/p1-arditi-fig3.py > figs/p1-arditi-fig3.svg
```
