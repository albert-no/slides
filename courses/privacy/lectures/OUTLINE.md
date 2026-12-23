# privacy/lectures/ — Privacy lecture series (14 weeks)

Master-level course on data privacy in machine learning and generative models, rigorous mode for the selected theory. Six topic folders cover 14 weeks. Each week has a 120-minute lecture deck and a 60-minute problem-session deck, and every deck has a paired `<deck>-note.html` instructor note. Folders are built one at a time; a folder's decks exist only once its work order has been released and built.

The pre-refactor six-folder series (`01-dp/` … `06-watermark/`) is archived in **`backup/`** (see `backup/OUTLINE.md`). It is reference material, not the active syllabus. Homework and exams are in `../exam/`, and the frozen legacy source is in `../overleaf/`.

## Topic folders

| Weeks | Folder | Topic | Status |
|---|---|---|---|
| 1–3 | `01-privacy-foundations/` | Pure differential privacy and its first mechanisms | built, approved (job `2026-12-23-privacy-w01-w03`, review-r2) and integrated on the course branch |
| 4–6 | `02-private-learning/` | Approximate DP, Rényi accounting and DP-SGD | built, approved (job `2026-12-23-privacy-w04-w06`, review-r3) and integrated on the course branch |
| 7–8 | `03-membership-inference/` | Membership inference as hypothesis testing | built, in review (job `2026-12-23-privacy-w07-w08`) |
| 9–11 | `04-llm-privacy/` | LLM memorization, watermarking and LLM membership inference | planned (stub only) |
| 12–13 | `05-data-removal/` | Machine unlearning | planned (stub only) |
| 14 | `06-agent-privacy/` | Recent privacy risks in agentic AI | planned (stub only) |

## Weekly map

| Week | Folder | Lecture | Problem session |
|---|---|---|---|
| 1 | `01-privacy-foundations/` | Privacy by randomized release — `w01-dp-randomized-response.html` (55 slides) | Randomized response beyond bits — `w01-problems.html` (20 slides) |
| 2 | `01-privacy-foundations/` | Private numerical and discrete releases — `w02-private-mechanisms.html` (50 slides) | Support, sensitivity and clipping — `w02-problems.html` (21 slides) |
| 3 | `01-privacy-foundations/` | Privacy across a pipeline — `w03-privacy-properties.html` (47 slides) | The statistical price of local privacy — `w03-problems.html` (27 slides) |
| 4 | `02-private-learning/` | Approximate DP and Gaussian noise — `w04-approximate-dp.html` (52 slides) | Private regression from stable statistics — `w04-problems.html` (27 slides) |
| 5 | `02-private-learning/` | Rényi DP and privacy accounting — `w05-renyi-accounting.html` (61 slides) | Random records and additive slack — `w05-problems.html` (29 slides) |
| 6 | `02-private-learning/` | How DP-SGD works — `w06-dp-sgd.html` (57 slides) | Gaussian KL from first principles — `w06-problems.html` (27 slides) |
| 7 | `03-membership-inference/` | Membership inference as testing — `w07-membership-testing.html` (52 slides) | Testing and approximate DP: historical problems — `w07-problems.html` (29 slides) |
| 8 | `03-membership-inference/` | From loss attacks to LiRA — `w08-loss-lira.html` (54 slides) | Proving the likelihood-ratio test — `w08-problems.html` (31 slides) |
| 9 | `04-llm-privacy/` | LLM foundations and memorization | planned |
| 10 | `04-llm-privacy/` | Text watermarking: mechanism and detection | planned |
| 11 | `04-llm-privacy/` | LLM membership inference and evaluation | planned |
| 12 | `05-data-removal/` | Unlearning as comparison with retraining | planned |
| 13 | `05-data-removal/` | LLM unlearning: forgetting and retention | planned |
| 14 | `06-agent-privacy/` | Recent privacy risks in agentic AI | planned |

Built so far: weeks 1–8, 8 lecture decks and 8 problem decks with 16 paired notes. They have 639 main pages (428 lecture + 211 problem): weeks 1–3 have 220 (152 + 68), weeks 4–6 have 253 (170 + 83) and weeks 7–8 have 166 (106 + 60). Authored time is 8 × (120 + 60) = 1440 minutes. Weeks 9–14 are not built. Planned weeks list titles only; their files do not exist yet.

Each folder's `OUTLINE.md` is the leaf index: decks, sections and line numbers, proofs, sources and problem provenance. Planned folders hold a stub with the approved weekly scope.

## Archive

- **`backup/`** — the original six topic folders (`01-dp/`, `02-generative/`, `03-memorization/`, `04-mia/`, `05-unlearning/`, `06-watermark/`) with their decks, notes, LaTeX and assets. `backup/OUTLINE.md` holds the old series index: reading order, theme connections, the cross-deck quick-lookup table and the pairing convention.
