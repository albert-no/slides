# privacy/lectures/ — Privacy lecture series (14 weeks)

Master-level course on data privacy in machine learning and generative models, rigorous mode for the selected theory. Six topic folders cover 14 weeks. Each week has a 120-minute lecture deck and a 60-minute problem-session deck, and every deck has a paired `<deck>-note.html` instructor note. Folders are built one at a time; a folder's decks exist only once its work order has been released and built.

The pre-refactor six-folder series (`01-dp/` … `06-watermark/`) is archived in **`backup/`** (see `backup/OUTLINE.md`). It is reference material, not the active syllabus. Homework and exams are in `../exam/`, and the frozen legacy source is in `../overleaf/`.

## Topic folders

| Weeks | Folder | Topic | Status |
|---|---|---|---|
| 1–3 | `01-privacy-foundations/` | Pure differential privacy and its first mechanisms | built, approved (job `2026-12-23-privacy-w01-w03`, review-r2) and integrated on the course branch |
| 4–6 | `02-private-learning/` | Approximate DP, Rényi accounting and DP-SGD | built, approved (job `2026-12-23-privacy-w04-w06`, review-r3) and integrated on the course branch |
| 7–8 | `03-membership-inference/` | Membership inference as hypothesis testing | built, approved (job `2026-12-23-privacy-w07-w08`, review-r2) and integrated on the course branch |
| 9–11 | `04-llm-privacy/` | LLM memorization, watermarking and LLM membership inference | built, approved (job `2026-12-24-privacy-w09-w11`, review-r3) and integrated on the course branch |
| 12–13 | `05-data-removal/` | Machine unlearning | built, approved (job `2026-12-24-privacy-w12-w13`, review-r3) and integrated on the course branch |
| 14 | `06-agent-privacy/` | Recent privacy risks in agentic AI | built, in review (job `2026-12-24-privacy-w14`); not approved |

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
| 9 | `04-llm-privacy/` | LLM foundations and memorization — `w09-llm-memorization.html` (54 slides) | Gaussian score tests: historical problems — `w09-problems.html` (29 slides) |
| 10 | `04-llm-privacy/` | Text watermarking: mechanism and detection — `w10-text-watermarking.html` (54 slides) | DP limits on membership tests: historical problems — `w10-problems.html` (27 slides) |
| 11 | `04-llm-privacy/` | LLM membership inference and evaluation — `w11-llm-membership.html` (50 slides) | Generalization gap and threshold leakage — `w11-problems.html` (34 slides) |
| 12 | `05-data-removal/` | Unlearning as comparison with retraining — `w12-convex-unlearning.html` (56 slides) | Influence deletion: historical problems — `w12-problems.html` (32 slides) |
| 13 | `05-data-removal/` | LLM unlearning: forgetting and retention — `w13-llm-unlearning.html` (57 slides) | Gaussian unlearning comparisons: historical problems — `w13-problems.html` (28 slides) |
| 14 | `06-agent-privacy/` | Recent privacy risks in agentic AI — `w14-agent-privacy.html` (54 slides) | NPO gradient weights: historical problems — `w14-problems.html` (36 slides) |

Integrated so far: weeks 1–13, 13 lecture decks and 13 problem decks with 26 paired notes. They have 1060 main pages: weeks 1–3 have 220 (152 + 68), weeks 4–6 have 253 (170 + 83), weeks 7–8 have 166 (106 + 60), weeks 9–11 have 248 (158 + 90) and weeks 12–13 have 173 (113 + 60). Authored time is 13 × (120 + 60) = 2340 minutes (weeks 12–13: 2 × 120 + 2 × 60 = 360). Weeks 1–13 are approved and integrated; these are the integrated totals: 1060 main pages, 1060 notes, 2340 minutes. Week 14 is built, in review and not yet approved or integrated: 90 main pages (54 lecture + 36 problem) with 90 paired notes and 120 + 60 = 180 minutes. Counting it, the built tree has 1150 main pages, 1150 notes and 2520 minutes.

Each folder's `OUTLINE.md` is the leaf index: decks, sections and line numbers, proofs, sources and problem provenance. Planned folders hold a stub with the approved weekly scope.

## Archive

- **`backup/`** — the original six topic folders (`01-dp/`, `02-generative/`, `03-memorization/`, `04-mia/`, `05-unlearning/`, `06-watermark/`) with their decks, notes, LaTeX and assets. `backup/OUTLINE.md` holds the old series index: reading order, theme connections, the cross-deck quick-lookup table and the pairing convention.
