# work-r1 — 2026-12-22-infotheory-w04 (folder 2: 02-mutual-information)

Implements `plan-v1.md`. Branch `2026-12-22-infotheory-w04` from `eb1f58b`. No PR, no merge.

## Commits

| Step | Commit |
|---|---|
| Tracked log record (job, plan-v1, evidence, requests) | `43105f3` |
| Content draft: skeleton + checks (P0) `9775efe`; packages P1 `de5507c`, P4 `0f2a06c`, P2 `13ee6a2`, P3 `b897640` (merges `a8a1411`, `9f12b3a`, `a3a65bf`, `22c1c73`; S22 table fix `feb0606`); integration + outlines | **draft head `d2d60f3`** |
| **ID-only commit** (`data-slide-id` on 45+18 slides and 45+18 note articles) | **`119f4f1`** |
| This report + leaf OUTLINE wording fix (archive-correction slide refs) + refreshed job/requests/evidence | the commit in the pointer |

The draft is a sequence of package commits ending at `d2d60f3`, not one squashed commit. None of them carries a `data-slide-id`. `git diff d2d60f3 119f4f1` adds attributes only: stripping ` data-slide-id="…"` from the + lines reproduces the − lines exactly (126 lines, 4 files). Line numbers therefore did not change, so OUTLINE pointers written at the draft still hold.

## ID → page map

**Lecture** `lecture04-mutual-information.html`: 45 pages, 90 min.

| IDs | Pages |
|---|---|
| S01–S20 | p1–p20 |
| S21a, S21b | p21, p22 |
| S22–S39 | p23–p40 |
| S40a, S40b | p41, p42 |
| S41, S42, S43 | p43, p44, p45 |

Sections:
- Opening S01–S03: 3 min.
- 01 Remaining Uncertainty S04–S14: 24 min, elapsed 27.
- 02 Shared Information S15–S27: 30 min, elapsed 57.
- 03 Data Processing S28–S41: 31 min, elapsed 88.
- Recap/closing S42–S43: 2 min.
- Total 90.

**Problem session** `problems04-typicality.html`: S01–S18 = p1–p18, 40 min.
- S01: 0.5 min.
- S02–S08: 18 min.
- S09–S16: 19 min.
- S17–S18: 2.5 min.

Note pace lines carry the same section minutes and elapsed values. Note `<h2>` numbers equal page numbers.

Bijection: the slide ID sequence equals the note article ID sequence in both pairs (45/45, 18/18). No duplicates. Each `.slide` div has exactly one ID; the only other `class="slide…"` element is `#slideNum`.

## Per-package completion

| Pkg | Scope | Status | Deviations (slides' authority unless marked) |
|---|---|---|---|
| P0 (me) | S01–S04, S15, S28, S42–S43, Contents, dividers, `1 / 45`, totals, outlines, checks harness | done | S42 card heading "Remaining uncertainty" → "Uncertainty left", card line shortened: it ran into the footer on the render |
| P1 | S05–S14 | done | Shared joint-table component `a4-jt`, reused by P2's S22 |
| P2 | S16–S27 | done | S21 split into S21a (classifier pays conditional CE) / S21b (best population log-loss = H(Y\|T)); S18 title is "Proof: MI Compares Joint and Product Laws"; S22 restyled onto `a4-jt` |
| P3 | S29–S41 | done | S40 split into S40a (affine head on raw inputs ≤ 3/4, 2 min) / S40b (nonlinear feature simplifies the head, 1.5 min); S33 posterior criterion stated on the slide; S36's 8→4→12 example is our own illustration, labelled as such and checked in `check-w04.py` |
| P4 | problems S01–S18 | done | S08 n = 32 type-class numbers are labelled an instructor illustration, not exam content |

Terminology reconciled across packages:
- Variables are `A, B, C` in the theory and `Y, X, T` in applications.
- Every log-loss statement uses "best population log-loss".
- Sufficiency is always stated in the E06 direction.

## Mandatory corrections

- **E07.** The archive p15 example is not used. S06/S07/S12/S13 use the E07 table (1/2, 1/4; 0, 1/4). The S13 and S20 notes say why the archive example fails.
- **E06.** S33 (line 719) and its note say: deterministic C = g(B) is sufficient for A relative to B; it keeps all of B's information about A. The equality condition I(A;B|C) = 0 and the posterior criterion are proved in the note.
- **E11.** Problem S10 states the finite nondegenerate alphabet qualifier. The label is "Midterm 2026 P1(5), adapted". The note records the original wording and its defect.
- **E08.** The S21a–b slides and notes carry the support-compatibility / L = ∞ convention. The slides say the optimum is over all pmfs, not something a trained model attains.
- **E09.** S37–S40b: the parity feature keeps the label, not the input. The affine head gets ≤ 3/4 versus 4/4.

## Source checks

- `checks/check-w04.py` prints ALL CHECKS PASSED. It covers:
  - E07 table entropies and the 0.311-bit saving;
  - MI/CMI identities on 300 random laws;
  - XOR conditioning;
  - the 8→4→12 bottleneck;
  - parity and the affine 3/4 bound;
  - the problem-session numbers (H = 31/16, deviation 15/16, n = 32 type class).
- The exam texts were checked against `overleaf/hwexam/midterm24.tex` (P1(2)(b)–(c), quoted verbatim) and `midterm26.tex` (P1(5)).
- No fact was corrected from memory. No captured figures; all exhibits are inline HTML/SVG.

## Render and mechanical checks

- **Render.** Both decks were fully rendered at -r 60 (all 63 pages) and read. After the fixes, S33/p34 and S42/p44 were re-rendered: clean.
- **Live footer probe** (`it1-tools/live-footer.sh`, 1280×720, after the animation): lecture 45/45 and problems 18/18 slides, 0 cite/counter overlaps.
- **Narrow notes at 430 px:** 0 unclipped overflows in both notes.
- **`lint-deck.py`:** ok on all 4 files.
- **`find-wordy`:** flags only the verbatim exam quotes.
- **`find-dense`:** flags lecture S27 (85 words). It renders cleanly with no overflow, so I accepted it.
- **`outline-lint.py`:** 0 stale/missing pointers. The 7 warnings are the pre-existing ambiguous basenames.
- KaTeX renders on every page. No relative link from these decks is broken: reference CSS/JS and logo all load in the renders.

## Diff audit (`eb1f58b..HEAD`)

- **Changed:**
  - the four W4 HTML files;
  - `checks/check-w04.py`;
  - the leaf `02-mutual-information/OUTLINE.md`;
  - `lectures/OUTLINE.md` (row 1 status and row 4 "drafted, in review");
  - root `OUTLINE.md` (one new "active W4" lookup row);
  - `01-entropy-lossless/OUTLINE.md`, status line only ("approved at 1eaaa9a; closeout eb1f58b");
  - log records (this job, plus refreshed parent and W1–W3 `job.md`/`evidence.md`).
- **Byte-for-byte unchanged:** folder-1 decks and notes, `backup/`, `reference/`.
- `courses/infotheory/OUTLINE.md` is unchanged. Its row 4 already describes the topic, and it has no quick-lookup table to update.

## Plan issues / remarks

1. Plan line 82 says "split S07 into mapped sub-IDs". That reads as carried over from folder 1. Lecture S07 was not split here. The splits are S21a/b and S40a/b, which add no teaching time.
2. The draft is several package commits rather than one squashed commit (see Commits). The draft/ID separation the plan asks for still holds.
