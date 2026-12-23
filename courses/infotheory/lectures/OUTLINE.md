# infotheory/lectures/ — Information-theory lecture series (14 weeks)

Master-level series (AAI5016), rigorous mode. Six topic folders cover 14 weeks. Each week has a lecture deck (90-minute target in a 120-minute slot) and a problem-session deck (40-minute target in a 60-minute slot). Every deck has a paired `<deck>-note.html`. Theory and application alternate inside each week: there is no separate theory half and application half.

The pre-refactor eight-folder series (`01-entropy/` … `08-ib/`) is archived in **`backup/`** (see `backup/OUTLINE.md`). It is reference material, not the active syllabus. The companion LaTeX lecture notes are in `../notes/`, exams in `../exam/`, and the frozen legacy source in `../overleaf/`.

## Topic folders

| Weeks | Folder | Topic | Weekly lectures | Status |
|---|---|---|---|---|
| 1–3 | `01-entropy-lossless/` | Entropy, prediction and lossless compression | W1 entropy, KL and prediction loss; W2 lossless coding limits (Kraft, entropy bounds, AEP, source coding theorem); W3 arithmetic coding and LLM-based compression | clarity approved at 1efcff7, closeout/integrated d7c5d7e (job `2026-12-23-infotheory-w01-w03-clarity`); earlier build approved at 1eaaa9a, closeout eb1f58b: 3 lectures + 3 problem sessions (job `2026-12-22-infotheory-w01-w03`) |
| 4 | `02-mutual-information/` | Mutual information | W4 mutual information, data processing and representations | clarity approved at b4b4e80, closeout/integrated 494dec7 (job `2026-12-23-infotheory-w04-clarity`); earlier build approved, closeout cf4797a: lecture 4 + problem session 4 (job `2026-12-22-infotheory-w04`) |
| 5–8 | `03-lossy-quantization/` | Lossy compression and quantization | W5 continuous information and quantization; W6 rate–distortion; W7 Gaussian RD and scalar quantization; W8 TurboQuant and attention-cache quantization | clarity approved at c4004fc, closeout/integrated 15358ea (job `2026-12-23-infotheory-w05-w08-clarity`); earlier build approved, closeout 6e8a9ee: 4 lectures + 4 problem sessions (job `2026-12-22-infotheory-w05-w08`) |
| 9–10 | `04-variational-contrastive/` | Variational and contrastive MI | W9 variational MI bounds; W10 InfoNCE and CLIP | clarity approved at fd9475e, closeout/integrated 6a7fd44 (job `2026-12-23-infotheory-w09-w10-clarity`); earlier build approved at 339d04a, closeout 5cfbecf: 2 lectures + 2 problem sessions (job `2026-12-22-infotheory-w09-w10`) |
| 11–12 | `05-information-bottleneck/` | Information bottleneck | W11 information bottleneck; W12 supervised variational IB | clarity revision approved at c6cf385; integrated into the parent at ce7bf42 (job `2026-12-23-infotheory-w11-w12-clarity`); earlier build approved at 10a3354, closeout f3c7ef9: 2 lectures + 2 problem sessions (job `2026-12-22-infotheory-w11-w12`) |
| 13–14 | `06-vae-diffusion/` | ELBO, VAE and a brief diffusion connection | W13 ELBO; W14 Gaussian VAE and a brief diffusion connection | clarity approved at 01c9d47, closeout/integrated d0c4ebc (job `2026-12-23-infotheory-w13-w14-clarity`); earlier build approved at fffb4ea, closeout 9cd22e4: 2 lectures + 2 problem sessions (job `2026-12-22-infotheory-w13-w14`) |

Complete: 14 lecture decks + 14 problem decks, 28 paired note files; 1393 main pages (964 lecture + 429 problem). Each week is 90 + 40 authored minutes, 1820 minutes in total, inside the 42-hour scheduled course.

Each folder's `OUTLINE.md` is the leaf index: decks, sections and line numbers, proofs, sources and problem provenance.

## Archive

- **`backup/`** — the original 21 lecture decks with their notes and assets, in their original folder names. See `backup/OUTLINE.md` for its section tables and cross-deck theorem pointers.
