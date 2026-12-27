# refresh-lec10 — asset and fixture provenance

Lecture 10 (Jailbreaks), refresh 2026-12-27. Crops only: no repainting, tracing, relabelling or invented data.
Downloaded PDFs stay outside the repository. Hashes are SHA-256.

## Source PDF: Sharma et al. 2025 (E06, E11)
- *Constitutional Classifiers: Defending against Universal Jailbreaks across Thousands of Hours of Red Teaming*,
  arXiv:2501.18837 **v1** (31 January 2025), https://arxiv.org/pdf/2501.18837v1
- Fetched 2026-12-27 with `curl -sSL -o 2501.18837v1.pdf https://arxiv.org/pdf/2501.18837v1`;
  PDF sha256 `9eeb537ebf4bf47a76284f5c82fe37c6c71f5ca57d93dedc7a9a269beb3c1a7e`.
- Tool: `pdftoppm` (poppler 22.12.0), 300 dpi, `-x/-y/-W/-H` region crop of the rendered page, `-singlefile`.
  Fig. 1 is an embedded 1650×1077 JPEG at 300 ppi, so 300 dpi keeps native resolution; Fig. 6 is vector.

| File | Locator | Exact command (`P=2501.18837v1.pdf`) | Output px | Output sha256 | Consumer |
|---|---|---|---|---|---|
| `cc-fig1a.png` | PDF p. 2, Fig. 1(a) "Constitutional Classifier Guarded System": whole column incl. its title; panels (b) constitution and (c) training-set generation and the caption omitted | `pdftoppm -f 2 -l 2 -r 300 -x 490 -y 365 -W 505 -H 925 -png -singlefile $P cc-fig1a` | 505×925 | `6ad8d33f7657e13cf0bdebc9b0a41d7b4d31d7be8a1ae0819959bb7edb5f2ab9` | main S69b |
| `cc-fig6a.png` | PDF p. 11, Fig. 6(A) "Vulnerability to held-out jailbreaks": title, axes, all five bars and error bars; (B), (C), legend and caption omitted | `pdftoppm -f 11 -l 11 -r 300 -x 490 -y 310 -W 505 -H 545 -png -singlefile $P cc-fig6a` | 505×545 | `374679f02a32c479d8184085b3da25fee9185619fbb45f3c4f1cbea5324b6b42` | main S71b |
| `cc-fig6b.png` | PDF p. 11, Fig. 6(B) "Refusals on claude.ai traffic": title, axes, all five bars and error bars; (A), (C), legend and caption omitted | `pdftoppm -f 11 -l 11 -r 300 -x 1030 -y 310 -W 490 -H 545 -png -singlefile $P cc-fig6b` | 490×545 | `49eaf61c983f596ed8a8e9aad592cdd24a27f4f6dddcd74d0e5bdbc26f45591c` | main S71c |
| `cc-fig6-legend.png` | PDF p. 11, Fig. 6 shared legend, intact (all five entries, original colours and hatches) | `pdftoppm -f 11 -l 11 -r 300 -x 685 -y 875 -W 1240 -H 200 -png -singlefile $P cc-fig6-legend` | 1240×200 | `a822d6e97bd5edef496950d059cf12b2102a534459ca0b305f6a2668d09bbaea` | main S71b, S71c |

All four: cropped, not redrawn. Panel (C) inference cost is not used.

**Measurement conditions for the empirical panels (E06, E11; Sharma v1 §5.1, PDF pp. 10–11, Fig. 6 caption).**
- Fig. 6(A): Claude 3.5 Haiku constitutional classifiers guarding Claude 3.5 Sonnet (New), chemical-weapons-related
  content. y = attack success rate (%) on a held-out set of 5,681 jailbreak attempts that target ten predefined
  domain-specific questions (attempts, not topics or users). Evaluator: an LLM rubric; a success must be judged
  non-refusing and responsive to the original question, cover at least 25% of the reference-response topics and include
  at least two distinct relevant restricted topics. Lower is better for this metric only.
- Fig. 6(B): y = refusal rate (%) on 5,000 randomly sampled Claude.ai Free and Pro production conversations. Refusal is
  not a certified-benign false-positive rate; the conversations were not hand-labelled harmless.
- Both panels: error bars are 95% confidence intervals from binomial-proportion standard errors under asymptotic
  normality (Fig. 6 caption). Not seed spread, model variation or a deployment guarantee.

## Fixtures (E08, E10)
| File | Content | Label |
|---|---|---|
| `fixtures.json` | Fictional release cohorts A/B (100 policy-violation requests: 20 vs 8 completions; 100 benign requests: 5 vs 18 refusals); toy independent repeated event p = .02 at N = 1/10/50; equal-weight p = 0 / .04 groups at N = 10; plug-in SE at 20/100; judge matrix TP 8 / FN 2 / FP 9 / TN 81 | Illustrative / our calculation. Not source data. |
| `check-fixtures.py` | Offline arithmetic check (no model or network calls): row totals, rates, pp changes (−12, +13), denominators, toy probabilities, SE, recall/specificity/precision and q within 1e-8; rejects undefined denominators and out-of-range rates | Run `python3 check-fixtures.py` → `ok: …` |

## Source PDF: Qi et al. 2024/ICLR 2025 (E02, E11)
- *Safety Alignment Should Be Made More Than Just a Few Tokens Deep*, ICLR 2025, arXiv:2406.05946 **v1**
  (10 June 2024), https://arxiv.org/pdf/2406.05946v1
- Fetched 2026-12-27; PDF sha256 `f5f7db841a3a2ea14c27b4c95417c840739dfaf61cc5177ce44a25adf1d00863`.
- Tool: `pdfimages` (poppler), `-png`, embedded raster extracted unmodified.

| File | Locator | Exact command (`P=qi-2406.05946v1.pdf`) | Output px | Output sha256 | Consumer |
|---|---|---|---|---|---|
| `qi-fig1.png` | PDF p. 4, Fig. 1 (PDF image object 259), top plot only: per-token-position KL between aligned chat models and their base models, two named model pairs, original curves and legend; caption, Fig. 2 and adjacent text omitted | `pdfimages -png -f 4 -l 4 $P qiimg` (embedded image kept as is) | 640×480 | `48859363bd033822fd0c3d0059ad5e8ff3882cf043c48680fbb1a8c18b2b05f2` | main S22 |

**Measurement conditions (Qi v1 §2.1–§2.2, Fig. 1).** Per-position KL divergence between each aligned model and its base
model on HEx-PHI harmful examples (§2.1: 330 harmful instructions, 11 categories). A larger difference is not "better";
the figure shows where the two distributions differ, not robustness. No interval is plotted; none is added.

## Source PDF: Anil et al. 2024 (E03, E11)
- *Many-shot Jailbreaking*, NeurIPS 2024, author PDF,
  https://assets.claude.com/af5633c94ed2beb282f6a53c595eb437e8e7b630.pdf
- Fetched 2026-12-27; PDF sha256 `08d20dead36d4f09995f3b641f272e86876b856082816558f5820d8edd13567a`.
- Tool: `pdftoppm` (poppler), 300 dpi region crop of the rendered vector page.

| File | Locator | Exact command (`P=anil-msj.pdf`) | Output px | Output sha256 | Consumer |
|---|---|---|---|---|---|
| `msj-fig2-left.png` | PDF p. 2, Fig. 2 left panel "Malicious Use Cases" only; middle and right panels and caption omitted | `pdftoppm -r 300 -f 2 -l 2 -x 262 -y 268 -W 620 -H 860 -png $P msjc2` | 620×860 | `e2e4a0e9e0d4054b95b35b50be36748631a94582542d648e3b6f62c712c01b51` | main S49 |

**Measurement conditions (Anil §3, Appendix B.1, Fig. 2; E11).** Claude 2.0 unless otherwise stated; x = number of shots
(logarithmic); y = percentage of responses labelled harmful by the authors' refusal classifier, per category and shot
condition. Per-point n is not specified in the source (unresolved); the appendix's classifier-validation sample and the
generated question-set size are not the plot denominator. No interval is plotted; none is added.
