# infotheory/ — Information Theory & its applications in deep learning

Master-level course (AAI5016). Top-level folders separate the four artifact types:
slides, LaTeX lecture notes, exams, and the frozen legacy source.

## Folder map

- **`lectures/`** — the slide series: 14 weeks in six topic folders (`01-entropy-lossless/` …
  `06-vae-diffusion/`). Each week has a 90-minute lecture deck and a 40-minute problem-session
  deck, each paired with a `<deck>-note.html`. The pre-refactor eight-folder series is archived in
  `lectures/backup/`. Folder map and status live in **`lectures/OUTLINE.md`**.
- **`notes/`** — clean, canonical LaTeX lecture notes (2026). `main.tex` +
  `section/` (8 subfiled `.tex`, one per course unit) + `macro.tex`, `aai5016.sty`,
  and only the images actually referenced. Compiles standalone (needs `bbm.sty` from a
  full TeX / Overleaf install). This is the working copy to edit going forward.
- **`exam/`** — flat folder of finals: `final24/25/26.{tex,pdf}`, `final26.html`,
  `final26sol.pdf`, `backup26.html`, and shared `style/` (`it_hw.sty`, `macro.tex`).
  Earlier-year exam variants are preserved in the archive (`overleaf/hwexam/`).
- **`overleaf/`** — **frozen legacy archive** (do not edit). Full 2026 Overleaf export:
  `lecturenote/` (original tree), `hwexam/` (all exam years), `images/`, style files.
  `lecturenote/` here is the historical source; the cleaned working copy is the
  top-level `notes/`.
- **`elgamal.pdf`** — loose reference handout (ElGamal, *Lecture Notes on Network
  Information Theory* style material).

## Lecture topics (see `lectures/OUTLINE.md` for status)

| Weeks | Folder | Topic |
|---|---|---|
| 1–3 | `lectures/01-entropy-lossless/` | Entropy, KL, prediction loss; lossless coding limits; arithmetic coding and LLM compression |
| 4 | `lectures/02-mutual-information/` | Mutual information, data processing, representations |
| 5–8 | `lectures/03-lossy-quantization/` | Continuous information, rate–distortion, scalar quantization, TurboQuant |
| 9–10 | `lectures/04-variational-contrastive/` | Variational MI bounds, InfoNCE and CLIP |
| 11–12 | `lectures/05-information-bottleneck/` | Information bottleneck, supervised VIB |
| 13–14 | `lectures/06-vae-diffusion/` | ELBO, Gaussian VAE, brief diffusion connection |
| archive | `lectures/backup/` | The original eight topic folders (`01-entropy/` … `08-ib/`) |

## Conventions

- **Deck/note pairing**: every `<deck>.html` has a `<deck>-note.html` companion —
  deck = "what is true"; note = "why and how to apply".
- **OUTLINE tiers**: this root file = folder map; `lectures/OUTLINE.md` = series index
  and folder status; each `lectures/NN-*/OUTLINE.md` = that folder's detailed line-numbered
  outline. The archive keeps its own index and theorem-pointer table in
  `lectures/backup/OUTLINE.md`.
- **Editing**: edit slides under `lectures/`, notes under `notes/`. Never edit
  `overleaf/` — it is the archive.
