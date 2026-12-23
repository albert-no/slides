# work-r1 — 2026-12-24-privacy-w12-w13 (folder 5, W12–W13)

**Branch** `2026-12-24-privacy-w12-w13`, from baseline `4de94830001d4374458fc999c4bdd4bfa26a865d`. Plan: `plan-v1.md`. **Report head** is the commit that adds this file; the pointer message gives its SHA. No PR has been opened, nothing has been merged and nothing was force-pushed. The parent branch is unchanged at `4de9483`. Folder 6, folder-1 F09 and parent integration remain held.

## Commits

| SHA | Purpose |
|---|---|
| `1d73c89` | Log only: initial checkpoint (job, requests, evidence, plan-v1 copies). Already pushed. |
| `05cb3fe` | Content: the four deck/note pairs, four check scripts and three figure crops in `courses/privacy/lectures/05-data-removal/`, with the integrator fixes listed below. No `data-slide-id` yet. |
| `bf9f1be` | **ID only:** `data-slide-id` added to the 171 slides and 171 note articles, taken from each element's `<!-- Sxx — Title -->` comment. The diff changes only those opening tags (verified: with the attribute removed, the HTML diff is empty). The four check scripts are adapted in the same commit: the draft-time test "no `data-slide-id`" becomes "ID sequence == comment IDs in deck and note", and `<article>` counts accept attributes. No other change. |
| `ea065bc` | P5 outlines: leaf `05-data-removal/OUTLINE.md` replaced by the full index; ancestors `courses/privacy/lectures/OUTLINE.md`, `courses/privacy/OUTLINE.md` and root `OUTLINE.md` updated (see below). |
| (report head) | Log: this file; `job.md` refreshed. `requests.md`, `evidence.md` and `plan-v1.md` are byte-identical to the working folder. |

## Packages

Four package workers (P1–P4), each in its own worktree with its own CSS prefix (`cu-`, `cp-`, `lu-`, `gp-`), built from the shared notation brief. I merged them and did P5 and the shared surfaces myself. The package branches are local only.

## Counts, time and row → page mapping

| Deck | Plan rows | Pages | Notes | Min | Splits (row → pages) |
|---|---|---|---|---|---|
| `w12-convex-unlearning` | 55 | 56 | 56 | 120 | S17 → S17a/S17b (p17–18; 1.5 + 1.5 min) |
| `w12-problems` | 29 | 31 | 31 | 60 | S04 → S04a/S04b (p4–5), S17 → S17a/S17b (p18–19); 1.5 + 1.5 min each |
| `w13-llm-unlearning` | 53 | 56 | 56 | 120 | S04 → S04a/S04b (p4–5), S20 → S20a/S20b (p21–22), S33 → S33a/S33b (p35–36); the parent's minutes are split |
| `w13-problems` | 28 | 28 | 28 | 60 | none |
| **Total** | 165 | **171** | **171** | **360** | |

All other rows map one to one, in order. Page *k* is the *k*-th ID in the leaf outline's section tables. Every section budget matches plan §2 exactly: W12 lecture 20/30/40/20/10; W12 problems 5/18/12/20/5; W13 lecture 20/40/30/20/10; W13 problems 8/26/20/6. The check scripts assert these sums and the per-row minutes.

The built tree (folders 1–5) now has 1058 main pages, 1058 notes and 2340 minutes. The ancestors report this separately from the integrated parent totals of 887/887/1980. It is not presented as parent integration.

## Deviations (my authority: layout, splits, titles, slide → note moves)

- **Splits:** the six listed above. Each one exists because one page would exceed the §1 body budget.
- **Title changes:**
  - **W12 lecture.** The proof pages are titled "Proof, Step k: …" (S28, S29, S31–S36) and "Proof, Recap: …" (S37). S35 is shortened to "Proof, Step 7: Smoothness Bounds Each Integrand" so the title does not wrap.
  - **W12 problems.** S03 is "HW4 Q4 with Explicit Premises". S16 is "The First-Order Estimate Uses the Full Hessian", so the title has no math. S04b and S17a carry new split titles.
  - **W13 lecture.** New split titles: S04b, S20a and S33b.
  - **W13 problems.** Plan titles are unchanged.
- **Slide → note moves:**
  - W12 problems S25: the original solution's "L2-sensitivity used … in certified unlearning" wording is not on the slide. The note quotes it and explains the omission (E08). See plan issue 1.
  - W13 lecture: two-line cites on S09, S12, S16, S21, S23, S24, S29, S30, S32 and S45 are shortened. The full provenance is in each note.
- **Integrator fixes in `05cb3fe`:**
  - W12 lecture S07: the red label is moved off the y-axis.
  - W12 lecture S05 and S19: figure max-width reduced from 720 to 700 px and from 640 to 580 px. Type is unchanged.
  - W12 lecture S12: the separate "$R_z$ is $\tfrac{n-1}{n}$ times…" line is folded into the highlight. The rescaling, the absence of a regularizer and the same-minimizer statement all stay on the slide.
  - W12 lecture S37: the recap chain goes from three aligned rows to two. Its content is unchanged.

  These four slides had scrolled by 4–27 px in the live DOM. They now have 26–86 px of slack.
  - W13 lecture S52: 14 px gap between the Question card and the three-chip row.
  - W12 problems note: the S11 influence-function aside is reworded; the S18 unsourced "$O(n^{-1})$" clause is removed.
  - W13 problems note S05: the "strongly convex cannot be globally Lipschitz" repair now cites job evidence E02 ("do not assume global bounded loss gradients and global strong convexity on all of R^d simultaneously"). The one-line quadratic-growth reason stays in the note.
- **Evidence locator:** the HW4 Problem 5 solution is at `hw4.tex` lines 326–343, not 329–353 as E08 says. The W13 problem cites use the actual lines.

## Plan issues (for slides-review; not decided here)

1. **W12 problems S25 / 4(c).** The original solution calls the bound "the L2-sensitivity used to calibrate Gaussian noise in certified unlearning" (`hw4.tex` line 289). The deck does not repeat this. The bound compares two deletion choices, not a residual (E08), and the note says why. Please confirm the omission, or give the wording you want.
2. **Dwork & Roth citation form.** W13 problems S09 cites "Dwork & Roth 2014, Thm. A.1". Accepted W4 S25 cites "Thm. 3.22 and App. A". Both come from evidence E07/E15. Say if you want one form.

## Unverified facts

- **TOFU venue.** The deck says "Maini et al., TOFU, preprint 2024" (arXiv 2401.06121v1, as the evidence pins). The archive's "COLM 2024" was not verified and is not used.
- **W13 S36 swatches.** The swatch colours only approximate the NPO Fig. 2 grey and red. The NPO Fig. 2 caption states neither β nor what the shading shows. The deck says so and makes no claim about either.
- **Verified against the PDFs in this round:**
  - Guo et al. 2020: Theorem 1 bound (p3), Theorems 2–3 (p3) and §3.1 Eq. (5), as cited in the W12 note.
  - Dwork & Roth Proposition 2.1 (post-processing), cited on W13 S45.
  - NPO and TOFU figure crops: fresh from arXiv 2404.05868v2 p5 and 2401.06121v1 p1. The archive asset is not reused (E16). The NPO forget panel has no legend and no x label in the source.

## Checks (at `ea065bc`)

- `scripts/lint-deck.py`: `ok` on all 8 HTML files.
- Four check scripts (`python3 -I`): ALL PASS. 53, 58, 55 and 49 PASS lines cover numbers, identities, budgets, IDs, titles, `1 / N`, and the generated SVG fragments, which occur verbatim in the decks.
- `scripts/outline-lint.py`: 0 stale or missing pointers. There are 7 pre-existing ambiguous-basename warnings.
- `bottom.sh`: 0 SCROLL in all four decks. Minimum slack is 13 / 53 / 29 / 18 px.
- `live-footer.sh`: every cite clears the slide number in all four decks.
- `note-narrow.sh` at 415 px: 0 unclipped overflows in all four notes. `note-scroll.sh` reports only KaTeX hidden MathML spans.

## Render coverage (`-r 60`, every page read)

- All 171 main pages were rendered and read in full: W12 lecture p1–56, W12 problems p1–31, W13 lecture p1–56, W13 problems p1–28.
- After the fixes, these pages were re-rendered and read again: W12 lecture p5, p8, p12, p20 and p38, and W13 lecture p55.
- No page shows overflow, overlap, clipping or a KaTeX error.
- W12 S48 (p49) has 13 px of bottom slack and renders clean.
- The arithmetic on these pages was checked against the check scripts: W12 problems p12 and p27; W13 lecture p17, p23, p24 and p26.

## Outlines (P5)

- **Leaf.** Files and counts, notation, checks, figures with provenance, and per-deck section tables (IDs, pages, minutes, line ranges) with key pointers.
- **`lectures/OUTLINE.md`.**
  - W9–W11 are marked approved (review-r3) and integrated.
  - W12–W13 are marked built, in review, with deck names and slide counts.
  - W14 stays planned.
  - The integrated totals (887/887/1980) stay as they are. The built-but-unintegrated W12–W13 totals (171/171/360) and the built-tree total (1058/1058/2340) are stated separately.
- **`courses/privacy/OUTLINE.md` and root.** The same statuses. Root gets two topic-lookup rows: the W12 residual theorem and Gaussian comparison, and W13 NPO/TOFU.

## Not touched

Folders 1–4 teaching files, notes, checks and leaf outlines; folder-1 F09; the `06-agent-privacy/` stub; the archive; exams; `reference/`; `scripts/`; parent logs; `main`. No PR.
