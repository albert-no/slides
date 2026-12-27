# Lecture 6 refresh figures: sources

Job `2026-12-27-trustworthy-ai-lec06-hallucination`. Evidence IDs (E..) refer to the job's `evidence.md`.
Source PDFs are not stored in the repo. Tools: pdftoppm 22.12.0 (poppler), Python 3 standard library.

## Cropped from primary sources

| File | Source (version, locator) | Source sha256 | Extraction command | Output sha256 | Handling |
|---|---|---|---|---|---|
| `guo-fig1-bottom.png` (V02, E05) | Guo, Pleiss, Sun, Weinberger, *On Calibration of Modern Neural Networks*, ICML 2017, PMLR 70, pp. 1321–1330, https://proceedings.mlr.press/v70/guo17a/guo17a.pdf (downloaded 2026-12-27). Figure 1, PDF p. 1, bottom row (reliability diagrams; LeNet 5-layer vs ResNet 110-layer, CIFAR-100). | `df7c93f97204f8a3c2b10f6d5bf5265baac25f00c1ae3b473a3e1dbc102dacb2` | `pdftoppm -f 1 -l 1 -r 300 -x 1270 -y 1241 -W 1014 -H 495 -png -singlefile guo17a.pdf guo-fig1-bottom` | `34dcdb65aed41ee4d074b02c0c003c918375b5018a168c99078aa1d4b8ab9dce` | Unmodified crop, 1014×495 px. Bottom row only; top histograms and their model headings omitted, so the slide names the models in an external key. Licence not verified (PMLR proceedings; authors' copyright); used as a cited teaching excerpt. |
| `semantic-fig1a.png` (V03, E07) | Farquhar, Kossen, Kuhn, Gal, *Detecting hallucinations in large language models using semantic entropy*, Nature 630, 625–630 (2024); author-hosted version of record https://sebastianfarquhar.com/assets/papers/farquharDetecting2024.pdf (downloaded 2026-12-27). Figure 1, panel a, PDF p. 2. | `52e7ad2740b25cc7697b69e12d69ca0dde844eca9f79dfa304a79be5b0e99c1a` | `pdftoppm -r 250 -f 2 -l 2 -x 445 -y 172 -W 1195 -H 366 -png` | `0c268a932ef2002fd9e6e817e0ee6466749ed1414f19a1274eecf2b0720dcf58` | Unmodified crop, 1195×366 px. Panel a only; panel b and caption omitted; meaning key beside on slide. Not redrawn. Licence: CC BY 4.0 per publisher page (E07). |
| `rag-fig1-core.png` (V04, E08) | Lewis et al., *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*, NeurIPS 2020, arXiv 2005.11401v4 (2021-04-12), https://arxiv.org/pdf/2005.11401v4 (downloaded 2026-12-27). Figure 1, PDF p. 2. | `23e3249e9a1e75418d82efecab0ea8c4d033b89c93742f63208d47ce01f21233` | `pdftoppm -r 250 -f 2 -l 2 -x 365 -y 238 -W 1405 -H 412 -png` | `80810c385f453915fb76464a1d6de871e2223d87facce937c88292fa8b5bdcb7` | Unmodified crop, 1405×412 px. Whole Figure 1 including task examples; caption cut; plain-language role key on slide. Not redrawn. Licence not verified (arXiv); cited teaching excerpt. |
| `factscore-fig1-top.png` (V05, E09) | Min, Krishna, Lyu, Lewis, Yih, Koh, Iyyer, Zettlemoyer, Hajishirzi, *FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation*, EMNLP 2023, pp. 12076–12100, https://aclanthology.org/2023.emnlp-main.741.pdf (downloaded 2026-12-27). Figure 1, PDF p. 1, top (ChatGPT) example only. | `8486fe22a15aaf3fe2e1d7043d169000600205dde9c601c9fd31c0dd6f7380e9` | `pdftoppm -r 430 -f 1 -l 1 -x 1822 -y 1345 -W 1312 -H 552 -png` | `7090d91789d3445ee600be06118b59428f72777d9863e31303896eb15d8aa6df` | Unmodified crop, 1312×552 px. Top ChatGPT example (6/9 = 66.7%) only; bottom StableLM example omitted; a small arrow fragment remains bottom-left. Not redrawn. Licence not verified (ACL Anthology); cited teaching excerpt. |

## Redrawn from published numbers (generated)

`python3 generate.py` (or `python3 generate.py --out DIR`) reads the two JSON files below and writes exactly
`simpleqa.svg`, `scifact-ofs.svg`, `scifact-veriscore.svg`. Deterministic: no timestamps or randomness, LF endings.
The checker `courses/trustworthy-ai/checks/check-lec06-refresh.py` regenerates into a temporary folder and compares bytes.

| Output | Input | Source (version, locator) | Output sha256 | Handling |
|---|---|---|---|---|
| `simpleqa.svg` (V01, E04) | `simpleqa.json` | OpenAI, *GPT-5 System Card*, 2025-08-07, §3.7 Table 8, printed p. 13 / PDF p. 14, https://cdn.openai.com/gpt-5-system-card.pdf ; OpenAI, *Why language models hallucinate*, 2025-09-05, "Teaching to the test", https://openai.com/index/why-language-models-hallucinate/ | `691683e26dfa90820601496b20fa41bd0f42c52feb77071e14f38d6b8bf9fa54` | Redrawn. Only the six SimpleQA no-web values (correct/wrong/abstain, % of all questions; rounded provider values). 100% stacked bars on one 0–100 scale. Not Figure 3 of the card. Two distinct models, not an ablation or current ranking. |
| `scifact-ofs.svg` (V06a, E10/E16/E17) | `scifact-pair.json` | Abu Ahmad, Rauscher, Borisova, Barth, Rehm, Möller, arXiv 2606.21359v2, 2026-08-28, Table 2 PDF p. 6; metric definitions §3.1, §5. https://arxiv.org/pdf/2606.21359v2 | `4bd48d61f847d383b10e8735ccd107156e52655f05a3f8c7ba95ea90597cf8f1` | Redrawn. Central values only (.650 vs .628), zero origin, 0–1 scale. Table 2's ± values (.22/.23) are recorded in the JSON but not drawn and not labelled SD/SE/CI (E16). |
| `scifact-veriscore.svg` (V06b, E10/E16/E17) | `scifact-pair.json` | same as above | `5d2d2fbdea24007829accd0c1b1b1d4398e7d481e679ceda77a415cebf31121d` | Redrawn. Central values only (.604 vs .629), F1@K with K = 19, zero origin, separate chart from OFS (unlike metrics never share an axis). ± (.23/.23) not drawn. |

Input hashes: see the checker output; the JSON files are the declared inputs.

## Declared teaching fixtures (not figures)

`fixtures.json` holds the illustrative numbers of E11 (calibration bins, entropy), E12 (conformal), E13 (fictional
policy, claim ledger, release test) and E14 (utility). Our calculation; no real people, policies, datasets or model
outputs. The checker recomputes every derived value from the raw inputs.
