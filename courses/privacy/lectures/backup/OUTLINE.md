# privacy/lectures/backup/ — Legacy privacy lectures (archive)

**Archive — not the active syllabus.** These six folders are the pre-2026-12 privacy lecture series, moved here intact (decks, notes, LaTeX, assets, `old/`). They are superseded by the 14-week course in `lectures/`; the active course map is `../OUTLINE.md`. Archived content is kept for reference and reuse only: it is not a prerequisite of any active week, and its scientific claims were not re-checked at the move. Only move-induced path repairs were made (one extra `../` in each relative link to `reference/`, and `privacy/lectures/` → `privacy/lectures/backup/` in the leaf outlines), so line pointers in the leaf outlines are unchanged.

Paths below are relative to this folder. Each leaf `OUTLINE.md` keeps its own section tables and line pointers.

| Folder | Topic | Decks | Companions and sources |
|---|---|---|---|
| `01-dp/` | Differential privacy: reconstruction → pure DP → properties → approximate DP → DP-SGD → RDP → DP in ML / PATE; `dp8-fl.html` capstone (NeurIPS 2023) | 8 (`dp1`–`dp8`) | No HTML notes; LaTeX `tex/dp.tex`; `dp-fl.pdf` / `dp-fl.txt` |
| `02-generative/` | Generative-model review: diffusion (Bayes route, DDPM, SDE/score, DDIM, guidance + discrete) and one brief LLM deck | 6 (`diffusion1`–`diffusion5`, `llm`) | 5 notes (`diffusion*-note.html`); LaTeX `note/2_difffusion.tex` |
| `03-memorization/` | Memorization in diffusion models and LLMs: lawsuits, formal definitions, detection, SAIL, CLIP-pad, exposure, extraction, Min-K%, ACR, defenses | 2 (`memorization-diffusion`, `memorization-llm`) | 2 notes; `figs/` |
| `04-mia/` | Membership inference: foundations, shadow models, theory, LiRA/RMIA (modern), LLM MIA | 5 (`mia1`–`mia5`) | 5 notes; 2 one-page overviews (`mia4-overview.html`, `mia5-overview.html`); legacy `old/MIA.html` |
| `05-unlearning/` | Machine unlearning: certified/Newton deletion, classification methods and metrics (Part I); LLM unlearning objectives, benchmarks, failures (Part II) | 2 (`unlearning1-foundations`, `unlearning2-llm`) | 2 notes (`*-notes.html`, plural); `hw4sol.pdf` |
| `06-watermark/` | LLM watermarking: detection as a hypothesis test, green-list, distortion-free, undetectability, limits, robustness, radioactivity/SynthID/dgMARK | 1 (`watermark`) | 1 note |

Total: 24 lecture decks, 15 paired notes, 2 overviews, 1 legacy deck. Leaf outlines: `01-dp/OUTLINE.md`, `02-generative/OUTLINE.md`, `03-memorization/OUTLINE.md`, `04-mia/OUTLINE.md`, `05-unlearning/OUTLINE.md`, `06-watermark/OUTLINE.md`.

Known pre-existing gap (unchanged by the move): `02-generative/note/2_difffusion.tex` includes `images/ddpm.png`, `images/ddim.png` and `images/inpainting.png`, which are not in the repository.
