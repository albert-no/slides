# privacy/lectures/ — Privacy lecture series (14 weeks)

Master-level course on data privacy in machine learning and generative models, rigorous mode for the selected theory. Six topic folders cover 14 weeks. Each week has a 120-minute lecture deck and a 60-minute problem-session deck, and every deck has a paired `<deck>-note.html` instructor note. Folders are built one at a time; a folder's decks exist only once its work order has been released and built.

The pre-refactor six-folder series (`01-dp/` … `06-watermark/`) is archived in **`backup/`** (see `backup/OUTLINE.md`). It is reference material, not the active syllabus. Homework and exams are in `../exam/`, and the frozen legacy source is in `../overleaf/`.

## Topic folders

| Weeks | Folder | Topic | Status |
|---|---|---|---|
| 1–3 | `01-privacy-foundations/` | Pure differential privacy and its first mechanisms | built, in review (job `2026-12-23-privacy-w01-w03`) |
| 4–6 | `02-private-learning/` | Approximate DP, Rényi accounting and DP-SGD | planned (stub only) |
| 7–8 | `03-membership-inference/` | Membership inference as hypothesis testing | planned (stub only) |
| 9–11 | `04-llm-privacy/` | LLM memorization, watermarking and LLM membership inference | planned (stub only) |
| 12–13 | `05-data-removal/` | Machine unlearning | planned (stub only) |
| 14 | `06-agent-privacy/` | Recent privacy risks in agentic AI | planned (stub only) |

## Weekly map

| Week | Folder | Lecture | Problem session |
|---|---|---|---|
| 1 | `01-privacy-foundations/` | Privacy by randomized release — `w01-dp-randomized-response.html` (55 slides) | Randomized response beyond bits — `w01-problems.html` (20 slides) |
| 2 | `01-privacy-foundations/` | Private numerical and discrete releases — `w02-private-mechanisms.html` (50 slides) | Support, sensitivity and clipping — `w02-problems.html` (21 slides) |
| 3 | `01-privacy-foundations/` | Privacy across a pipeline — `w03-privacy-properties.html` (47 slides) | The statistical price of local privacy — `w03-problems.html` (27 slides) |
| 4 | `02-private-learning/` | Approximate DP and Gaussian noise | planned |
| 5 | `02-private-learning/` | Rényi DP and privacy accounting | planned |
| 6 | `02-private-learning/` | How DP-SGD works | planned |
| 7 | `03-membership-inference/` | Membership inference as testing | planned |
| 8 | `03-membership-inference/` | From loss attacks to LiRA | planned |
| 9 | `04-llm-privacy/` | LLM foundations and memorization | planned |
| 10 | `04-llm-privacy/` | Text watermarking: mechanism and detection | planned |
| 11 | `04-llm-privacy/` | LLM membership inference and evaluation | planned |
| 12 | `05-data-removal/` | Unlearning as comparison with retraining | planned |
| 13 | `05-data-removal/` | LLM unlearning: forgetting and retention | planned |
| 14 | `06-agent-privacy/` | Recent privacy risks in agentic AI | planned |

Built so far: weeks 1–3, 3 lecture decks + 3 problem decks with 6 paired notes; 212 main pages (144 lecture + 68 problem); 3 × (120 + 60) = 540 authored minutes. Planned weeks list titles only; their files do not exist yet.

Each folder's `OUTLINE.md` is the leaf index: decks, sections and line numbers, proofs, sources and problem provenance. Planned folders hold a stub with the approved weekly scope.

## Archive

- **`backup/`** — the original six topic folders (`01-dp/`, `02-generative/`, `03-memorization/`, `04-mia/`, `05-unlearning/`, `06-watermark/`) with their decks, notes, LaTeX and assets. `backup/OUTLINE.md` holds the old series index: reading order, theme connections, the cross-deck quick-lookup table and the pairing convention.
