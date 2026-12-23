# work-r2 — 2026-12-24-privacy-w12-w13 (folder 5, W12–W13)

**Branch** `2026-12-24-privacy-w12-w13`, continued from reviewed head `55ae905`. The baseline is `4de94830001d4374458fc999c4bdd4bfa26a865d`. Plan: `plan-v2.md`. Review: `review-r1.md`. **Report head** is the commit that adds this file; the pointer message gives its SHA.

No commit was rewritten and nothing was force-pushed. No PR was opened and nothing was merged. The parent stays at `4de9483`. Folder 6, folder-1 F09 and parent integration remain held. `work-r1.md` is unchanged.

## Commits since `55ae905`

| SHA | Purpose |
|---|---|
| `628b0b7` | Log only: `plan-v2.md` and `review-r1.md` copied unchanged; `job.md` and `evidence.md` refreshed. |
| `cc49f48` | Content, W12 lecture, W12 problems and W13 problems pairs: F07, F08, F09, F10 (W12 problems S18 split), F11 (W13 problems note). Adds an artifact assertion to those three check scripts. |
| `dc0cfa1` | Content, W13 lecture pair and check: F01–F06, F10 (S27 headings), F11 (stray SVG text), F12, F13; S32 split. Built by a package worker in its own worktree as `9c6e9d1` and cherry-picked here unchanged. I verified it myself (see Checks and Render coverage). |
| `45465b3` | Outlines, F14: leaf `05-data-removal/OUTLINE.md`, `courses/privacy/lectures/OUTLINE.md` and root `OUTLINE.md`. |
| `bd76a6e` | Titles: adopts plan-v2 titles for W12 lecture S25, "State the Retained-Objective Assumptions", and W12 problems S16, "The Full Hessian Gives a Tangent Estimate", in deck and note. Line numbers do not change. |
| (report head) | Log: this file. `job.md`, `requests.md` and `evidence.md` are byte-identical to the working folder. |

## Findings

| Finding | Disposition | Where (deck page) |
|---|---|---|
| **F01** likelihood reduction ≠ passing | Fixed. The S39 schematic labels its cells by test outcome: "test rejects" or "does not reject", each with utility kept or lost. Only the "does not reject, utility kept" cell is marked as the desired measured outcome. New highlight: "Low likelihood on forget answers alone establishes neither benchmark goal". The cite names the fixed p-value threshold. The S05 note is aligned; the S05 slide body is unchanged. | W13 p43; note S05 |
| **F02** update is an attempt | Fixed. S42 routes are "Suppression: output filter" and "Unlearning attempt: model update", ending in "refuses this tested prompt". Highlight: "Neither route nor the refusal proves agreement with retraining". The S52 note is rewritten: law → fixed-score implication kept, converse rejected. | W13 p46, p56 note |
| **F03** TOFU protocol and scope | Fixed. S10 ends in "forget/retain evaluation", and no TOFU question is labelled held-out. S46 opens "Proposed protocol (our recommendation), not TOFU's reported procedure". The S29 slide and note state that only the forget/retain author corpus is synthetic, while utility also tests real authors and world facts. | W13 p11, p31, p50 |
| **F04** convex recall | Fixed. S07 recalls "our classroom convex derivation": a strongly convex retained objective, local gradient and segment-Hessian bounds, and same-scale Gaussian noise on both outputs. The cite reads "Classroom output-noise derivation, related to Guo et al., ICML 2020". No regularizer, and the output noise is not attributed to Guo. | W13 p8 |
| **F05** sufficient ≠ necessary | Fixed. S26 highlight: "The weight bound alone gives no uniform gradient bound". The note says a uniform per-example log-gradient bound is sufficient, not necessary. | W13 p28 |
| **F06** names and nine measurements | Fixed. NPO (Negative Preference Optimization) is expanded on S06, and TOFU (Task of Fictitious Unlearning) on the S28 divider and S29. S32 is split. S32a has the 3 × 3 table (retain authors, real authors, world facts × answer probability, ROUGE-L recall, truth-ratio score) and a one-line ROUGE-L recall definition. S32b goes from nine numbers to the harmonic mean, with the formula. | W13 p7, p30–31, p34–35 |
| **F07** supplied vs consequences | Fixed. W12 S25 highlight: "$R_z$ is strongly convex; the gradient and curvature bounds are local. No global loss-gradient bound, no hidden regularizer". The note separates (A) strong convexity of $R_z$ from the local conditions (B) and (C), and the title follows plan-v2. W12 problems S03 highlight: "Path supplied; global gradient bound weakened; update name corrected". Its note no longer says that the original premises supplied none of these bounds; they imply pointwise bounds. The W12 problems S16 note calls the error a tangent-extrapolation remainder: differentiability alone gives no order or magnitude bound. The W12 problems S16 title follows plan-v2. The W13 problems S03 note says the historical deterministic term has the influence form (full-data Hessian), not the retained Newton step. | W12 p26; W12P p3, p17; W13P p3 note |
| **F08** point-mass obstruction scope | Fixed in the W12 note. S07: "the Gaussian construction of this lecture adds the same-scale noise to both outputs". S09: "a nondegenerate Gaussian update cannot match that deterministic point mass with δ < 1". Neither claims anything about every certificate or every randomized update. | W12 note S07, S09 |
| **F09** σ is chosen | Fixed. The W13 problems S27 recap is staged as **Given** the uniform residual bound, **Choose** a common public σ satisfying the sufficient Gaussian bound, **Then** both event inequalities. Highlight: "Conditional: $\sigma$ is chosen to satisfy the bound; the residual alone forces nothing". The note is updated, and the fixed-constant scaling qualification is kept. | W13P p27 |
| **F10** prerequisites not in `.cite` | Fixed. W12 problems S18 is split (mapping below). S18a puts the Newton update, its three premises and its conclusion in the main body. S18b keeps the comparison table. Its note says "additional Hessian-mismatch term" and claims no rate. In W13 lecture S27, the `.lu-tab th` override is removed, so the headings render at body size (1.55rem). | W12P p20–21; W13 p29 |
| **F11** leaked output, malformed cites | Fixed. The stray "1 FAILED" is removed from the W13 lecture S29 SVG. Both corrupted fragments in the W13 problems note (intro line 40 and S09) now read `w04-approximate-dp.html`, S25, "The Gaussian Mechanism Theorem". The Dwork–Roth citation is kept. All four check scripts now assert that no deck or note contains leaked check output or orphan entity fragments. The W13 lecture check also asserts no doubled words and no control characters. | W13 p31; W13P note |
| **F12** figure takeaways and keys | Fixed. The S37 y key reads "Model Utility as reported; higher = better retained utility". Both S37 and S38 say "shading coverage: not defined in caption". The S38 title is "NPO's Reported P-Value Rises Here", and the slide keeps the p-value reminder. | W13 p41–42 |
| **F13** separate citations | Fixed. Each distinct paper cite sits on its own line, e.g. S06: "Zhang et al., NPO, COLM 2024" / "Maini et al., TOFU, preprint 2024; …". | W13 lecture, two-paper cites |
| **F14** outline pointers | Fixed in `45465b3`. TOFU Fig. 1 points to **S30** (p32), and the section row names the S29 dataset grid separately. The W12 topic now reads "classroom Gaussian output-noise comparison, distinguished from Guo et al.'s (2020) objective perturbation", in the leaf and in root. Slide counts are in all four per-deck headers. All section ranges and key pointers are refreshed, and ancestor totals are updated (below). | OUTLINE files |
| **F15** ID-commit accounting, check scope | Recorded here; no history rewrite. **`bf9f1be` is "IDs + checks"**: the `data-slide-id` attributes plus the four check-script adaptations. It is not strictly ID-only. Future ID-only commits will change only the paired attributes. Timing coverage is stated below. | — |

All of review-r1's plan decisions are kept: the W12 problems S25 omission, Dwork–Roth Appendix A.1, the six r1 splits, the fresh crops and the preprint citation for TOFU. The plan-v2 rows that the findings did not name are also implemented: W13 S05/S06/S10/S29/S32/S37–S39/S42/S45/S46/S52, W12 S07/S09/S25, W12 problems S03/S16/S18, and W13 problems S03/S27. W13 S45 keeps the builder's direction. I disagree with no finding.

## Split mapping (r2)

| Deck | Before | After | Minutes |
|---|---|---|---|
| `w12-problems` | S18, p20, 1 min | **S18a** "Recall the Retained Newton Step and Its Premises", p20, 0.5 min, elapsed 34.5; **S18b** "Do Not Import the Other Hessian's Bound", p21, 0.5 min, elapsed 35 | 1 = 0.5 + 0.5 |
| `w13-llm-unlearning` | S32, p34, 3 min | **S32a** "Each Retained Set Gets All Three Metrics", p34, 1.5 min; **S32b** "Model Utility Combines Retained Skills", p35, 1.5 min | 3 = 1.5 + 1.5 |

The r1 splits are unchanged: W12 S17; W12 problems S04 and S17; W13 S04, S20 and S33. In W12 problems, every page after S18b moves up by one: S19–S29 are now p22–32. In W13 lecture, every page after S32b moves up by one: S33a–S53 are now p36–57. All other rows map one to one, in order. Section budgets are unchanged: W12 lecture 20/30/40/20/10; W12 problems 5/18/12/20/5; W13 lecture 20/40/30/20/10; W13 problems 8/26/20/6.

## Counts and totals

| Deck | Pages | Notes | Min |
|---|---|---|---|
| `w12-convex-unlearning` | 56 | 56 | 120 |
| `w12-problems` | **32** | **32** | 60 |
| `w13-llm-unlearning` | **57** | **57** | 120 |
| `w13-problems` | 28 | 28 | 60 |
| **Total** | **173** (113 lecture + 60 problem) | **173** | **360** |

The built tree (folders 1–5) now has **1060 main pages, 1060 notes and 2340 minutes**. `lectures/OUTLINE.md` gives this separately from the integrated parent totals, which stay at 887/887/1980.

## Timing: automated vs manual (F15)

- **Automated.** Each of the four check scripts asserts:
  - per-row minutes, with split pages summed by parent ID, against the plan rows: W12 lecture `check-w12-convex-unlearning.py:279`; W12 problems `check-w12-problems.py:227`; W13 lecture `check-w13-llm-unlearning.py:321`, against plan-v2, all 53 rows, new in `dc0cfa1`; W13 problems `check-w13-problems.py:218`;
  - section budgets, elapsed times and the 120 or 60 total;
  - deck and note ID, title and order agreement, and `1 / N`.
- **Manual.** No script checks that each split's division is sensible. I checked the S18a/b and S32a/b divisions and their elapsed lines by hand against the note pace lines. The r1 statement "the check scripts assert … the per-row minutes" was not true of the W13 lecture check at `ea065bc`. It is true now. work-r1 is left as frozen.

## Checks (at `bd76a6e`)

- `scripts/lint-deck.py`: `ok` on all 8 HTML files.
- The four check scripts (`python3 -I`), ALL PASS:

  | Script | PASS lines (excluding the "ALL PASS" line) |
  |---|---|
  | W12 lecture | 53 |
  | W12 problems | 58 |
  | W13 lecture | 63 |
  | W13 problems | 49 |

- `scripts/outline-lint.py`: in this environment, 0 stale or missing pointers and 7 inherited ambiguous-basename warnings. The `courses/trustworthy-ai/OUTLINE.md:333` absolute scratch-path pointer resolves here, but not in the reviewer's environment. That file is unrelated and untouched, so I do not claim a global zero.
- Bottom slack (all four decks): 0 SCROLL. Minimum slack per deck:

  | Deck | Min slack | Slide |
  |---|---|---|
  | W12 lecture | 13 px | S48, unchanged |
  | W12 problems | 53 px | — |
  | W13 lecture | 17 px | S38 |
  | W13 problems | 18 px | — |

  Changed pages: W12 S25 97 px, W12 problems S18a/S18b 103/162 px, W13 problems S27 97 px.
- `live-footer.sh`: every cite clears the slide number on all 173 pages.
- `note-narrow.sh` at 415 px: 0 unclipped overflows in all four notes.
- Artifact sweep of the 8 files: no leaked output or orphan entities. The only hits are the KaTeX auto-render config line and one ordinary sentence, which is a false positive.

## Render coverage (`-r 60`, read by me)

- **W12 lecture:** p26 (S25, new title and highlight).
- **W12 problems:** p3 (S03), p17 (S16, new title), p19–22 (S17b, S18a, S18b, S19).
- **W13 problems:** p27 (S27).
- **W13 lecture:** I re-rendered the whole deck myself after the cherry-pick and read p7, 8, 11, 28, 29, 30, 31, 34, 35, 41, 42, 43, 46 and 50. These are S06, S07, S10, S26, S27, S28, S29, S32a, S32b, S37, S38, S39, S42 and S46. The worker also rendered pp. 6–11, 28–36, 39–46, 49–51 and 55–56.
- No page shows overflow, overlap, clipping or a KaTeX error. The S32a page has open space below the definition line. I kept it, since the split was made for density.
- The changed notes (W12 S07/S09/S25, W12 problems S03/S16/S18a/S18b, W13 problems S03/S09/S27 and line 40, W13 lecture S05/S29/S32a/S32b/S52) pass lint and the narrow-width check.

## Plan issue (for slides-review; not decided here)

1. **TOFU answer-probability normalization.** I checked this against `tofu-v1.pdf`, pp. 6–7. §2.2.2 says Real Authors and World Facts use the multiple-choice ratio $P(a_1\mid q)/\sum_i P(a_i\mid q)$. Table 1 lists $P(a\mid q)^{1/|a|}$ in all three utility columns. The slide makes no claim either way. The S32a note follows §2.2.2 and records the conflict. Please confirm, or name the convention you want.

## Unverified facts

None added in this round. New cites use E05/E07/E18/E19 or TOFU pp. 5–8. The normalization conflict above was checked against the pinned PDF.

## Not touched

Folders 1–4, folder 6, folder-1 F09, the archive, exams, `reference/`, `scripts/`, `courses/privacy/OUTLINE.md` (it has no folder-5 counts or pointers that changed), `courses/trustworthy-ai/OUTLINE.md`, parent logs and `main`. No PR, no merge.
