# privacy/ — Privacy, copyright & provenance in generative models

Master-level course. Top-level folders separate the artifact types: slide lectures,
exams, and the frozen Overleaf archive.

## Folder map

- **`lectures/`** — the active 14-week slide series in 6 topic folders (`01-privacy-foundations/`
  … `06-agent-privacy/`); each week a 120-minute lecture and a 60-minute problem session, every
  deck with a paired `-note.html`. Weeks 1–13 are built, approved and integrated; week 14 is built, in review (not yet approved). The
  pre-refactor series is archived in `lectures/backup/`. Weekly map and status live in
  **`lectures/OUTLINE.md`**.
- **`exam/`** — homework / midterm / final set: HW1–4 (`.tex`/`.pdf`, HW4 also `.html`),
  midterms 2025–26 and finals 2024–25 (PDF), 2026/27 final drafts (`.tex`), `hw4old.tex` (prior
  10-problem draft), `backup-problems/` (the 5 problems cut from HW4), and shared style
  (`math_hw.sty`, `versions.sty`, `math_commands.tex`). Full table in **`exam/OUTLINE.md`**.
- **`overleaf/`** — **frozen legacy archive** (do not edit). Full Overleaf export: lecture-note
  source (`1_dp.tex`, `2_difffusion.tex`, `3_watermark.tex`, `4_MIA.tex`), `hw_exam/` (all
  homework + exam `.tex`, including per-year `2024-1/`, `2025-1/`), `images/`, `old/` drafts,
  `references.bib`, and style files. The slide decks under `lectures/` are the working copy.
- **`privacy.md`**, **`slide.pdf`** — loose course material (syllabus notes; the unlearning
  source talk).

## Lecture topics (see `lectures/OUTLINE.md` for the weekly map)

| Weeks | Folder | Topic | Status |
|---|---|---|---|
| 1–3 | `lectures/01-privacy-foundations/` | Pure DP, randomized response, Laplace and exponential mechanisms, post-processing/composition/group privacy, subsampling | built, approved, integrated |
| 4–6 | `lectures/02-private-learning/` | Approximate DP and Gaussian noise, Rényi DP accounting, DP-SGD | built, approved, integrated |
| 7–8 | `lectures/03-membership-inference/` | Membership inference as testing, loss attacks to LiRA | built, approved, integrated |
| 9–11 | `lectures/04-llm-privacy/` | LLM memorization, text watermarking, LLM membership inference | built, approved, integrated |
| 12–13 | `lectures/05-data-removal/` | Unlearning as comparison with retraining, LLM unlearning | built, approved, integrated |
| 14 | `lectures/06-agent-privacy/` | Recent privacy risks in agentic AI | built, in review |
| — | `lectures/backup/` | Archive of the old six-folder series (DP, generative review, memorization, MIA, unlearning, watermark); not the active syllabus | archived |

## Conventions

- **Deck/note pairing**: deck = "what is true"; note = "why and how to apply". In the active
  series every lecture and problem deck has a `<deck>-note.html`. In the archive, `backup/01-dp/`
  (8 decks) and `backup/02-generative/llm.html` have no note, and `backup/05-unlearning/` uses the
  plural `<deck>-notes.html` for legacy reasons.
- **OUTLINE tiers**: this root file = folder map; `lectures/OUTLINE.md` = 14-week map and folder
  status; each `lectures/NN-*/OUTLINE.md` = that folder's detailed line-numbered outline;
  `lectures/backup/OUTLINE.md` = the archived series index with its cross-deck quick-lookup table.
- **Editing**: edit slides under `lectures/`; reference path from a deck is `../../../../reference/`
  (four levels: deck → `NN-topic` → `lectures` → `privacy` → `courses` → repo root).
  Archived decks under `lectures/backup/NN-*/` sit one level deeper and use `../../../../../reference/`.
