# work-r1 — 2026-12-22-infotheory-w11-w12 (folder 5: 05-information-bottleneck)

This report covers the build of `plan-v1.md` on branch `2026-12-22-infotheory-w11-w12`, starting at baseline `5cfbecf`. There are four decks, each with a paired note: L11 (90 min), L12 (90 min), P11 (40 min) and P12 (40 min). Total teaching time is 260 min. No PR and no merge. W13–W14 are still held.

## Commits (after `5cfbecf`)

| Step | Commit | State |
|---|---|---|
| Record: plan-v1, child job/requests/evidence, parent record | `df026f5` | pushed earlier |
| P1 L11 deck, note, `checks/check-ib.py` | `cf68a72` | pushed with this report |
| P2 L12 deck, note, `checks/check-vib.py` | `8d2898c` | pushed with this report |
| P3 P11 deck, note, `checks/check-problems11.py` | `3b1ecba` | pushed with this report |
| P4 P12 deck, note, `checks/check-problems12.py` | `137809f` | pushed with this report |
| Merges of P2, P3 and P4 (P1 fast-forwarded) | `5c5bd2b`, `d4c2a09`, `df1bc69` | pushed with this report |
| **Pre-ID draft**: leaf, series and root outlines; W9–W10 series status corrected; L11/L12 density fixes (integrator rows below) | `219f5bd` | pushed with this report |
| **ID-only**: `data-slide-id` on 123 slides and 123 note articles | `52ce197` | pushed with this report |
| Check-script follow-up (Deviations 8) | `df8ded2` | pushed with this report |
| This report; child `job.md` refreshed | the commit in the pointer | pushed, in review |

To see the content diff, run `git diff 5cfbecf df8ded2 -- courses OUTLINE.md`. For the ID-only commit, strip `data-slide-id="…"`: all 8 HTML files at `52ce197` are then byte-identical to `219f5bd`, and no line numbers move.

## Per-package changes

| Pkg | Files | Build summary |
|---|---|---|
| P1 | `lecture11-information-bottleneck{,-note}.html`, `checks/check-ib.py` | 42 pages for 40 IDs. Material in order: the E05 toy law and constant-vs-A crossing (S03–S11); the relevance decomposition with a three-slide proof and the RD form with endogenous distortion (S12–S22); interior stationarity with a route slide (S27), a split proof (S28a–S32) and a labelled recap (S34); the q = m fixed point as non-certificate (S36); closing (S37–S40). The scope is finite positive laws at interior points. Boundary KKT is explicitly omitted. There is no global-optimality, algorithm or convergence claim. |
| P2 | `lecture12-supervised-vib{,-note}.html`, `checks/check-vib.py` | 38 pages, no splits. Material in order: λ = 1/β rescaling (S07); the rate bound with its exact gap, proved over S13–S14; the BA bound recalled with its gap (S18); the sign-correct combination (S21); the two-gap identity (S22); the exact E12 toy decomposition (S24); the trainable loss (S27); the Gaussian encoder mechanism, stated only (S31). The E07 archive sign error is not copied. Supervised only: no information plane, phases, generalization bound or VAE. |
| P3 | `problems11-js-information{,-note}.html`, `checks/check-problems11.py` | 22 pages for 21 IDs. JS = I(X;Z) through the average of KLs and the entropy form. Range, symmetry and edge cases; S19 example 0.1887 bits. |
| P4 | `problems12-processing-representations{,-note}.html`, `checks/check-problems12.py` | 21 pages, no splits. Part (a): two-step DPI on dependent laws (S04–S09). Part (b): the shared-function bound, proved over S14–S16. |
| P0 (me) | leaf `05-information-bottleneck/OUTLINE.md` (rewritten from the stub), `courses/infotheory/lectures/OUTLINE.md` (W11–W12 rows; W9–W10 status → approved at `339d04a`, closeout `5cfbecf`), root `OUTLINE.md` (W11/W12 rows), L11/L12 fixes | **L12 S06:** two muted lines merged into one (budget flag). **L12 S36:** a muted line moved to the S36 note, where it now appears (budget flag). **L11 S20–S21 flow:** removed the scoped `.ib11-flow .diagram-arrow` font-size, which restores the deck default arrow size. |

## Planned IDs → actual pages

The plan has 120 IDs and the decks have 123 pages. There are three splits, all because a required proof or verbatim quotation was too dense for one slide. The argument and timing are unchanged, and split rows share their row's minutes.

| Deck | Slides | Map |
|---|---|---|
| L11 | 42 | S01–S27 = p1–27 · **S28a p28 / S28b p29** (Proof 1: rate through m / the +1 terms cancel) · **S29a p30 / S29b p31** (Proof 2: relevance through a and m / differentiate) · S30–S40 = p32–42 |
| L12 | 38 | S01–S38 = p1–38 (no splits) |
| P11 | 22 | S01–S04 = p1–4 · **S05a p5 / S05b p6** (exam setup / task, quotation split into lines) · S06–S21 = p7–22 |
| P12 | 21 | S01–S21 = p1–21 (no splits) |

Section minutes match the plan's budget exactly:
- L11: 2 / 22 / 24 / 34 / 8.
- L12: 2 / 14 / 24 / 25 / 25.
- P11: 1 / 8.5 / 14.5 / 16.
- P12: 1 / 14 / 15 / 10.

Totals are 90 / 90 / 40 / 40. Line ranges, page maps, proof pointers and checked calculations are in the leaf OUTLINE.

**Retitles.** Where the rendered title differs from the plan title, the outline uses the rendered one. Affected slides:
- L11: S05, S28a/b and S29a/b (split titles).
- L12: S09, S14 ("Proof (continued) — Collapse the Marginal"), S16, S19, S24.
- P11: S05a/b (split titles).

## Deviations and plan issues

1. **Plan issue: L12 notation.** The plan writes P_φ(Y|T) for the induced label conditional, but the shared notation (plan lines 35–42) and the deck use b_φ(y|t). I followed the shared notation. P_φ appears only as the joint law.
2. **Plan issue: E07 locator.** In `backup/08-ib/ib2-deep-learning.html`, the archive's VIB sign error is at lines 319–325. Lines 309–317, which the plan gives, hold the objective. The L12 S21 note cites both ranges separately: "309–317 (objective) and 319–325 (sign error, not copied)".
3. **Plan issue: L12 encoder family.** The archive uses an isotropic σ²I encoder. Alemi et al. use a diagonal Gaussian encoder with r = N(0, I) (`research/vib.txt` L311, L330). S31 states the diagonal form, sourced to vib.txt, with the muted line "Diagonal: one variance per coordinate, not one scalar σ²I_K".
4. **L11 S20.** The RD recall is now an inline Recall line on S20 rather than a separate card, because S20 has a budget of one slide.
5. **L11 E03/E04.** E03 does not state the E04 identity explicitly. The slide therefore cites "Derivation as in … §3" and does not attribute the identity to E03.
6. **L12 rounding.**
   - The S08 illustration uses λ = 0.5 and 1.5.
   - S34's toy number is shown as 0.56. The check script computes 0.560522.
   - S24 total gap: the rounded parts 0.043190 + 0.071921 add to 0.115111. The unrounded sum is 0.11511015…, which rounds to 0.115110 = 0.784539 − 0.669429. The note explains this, and `check-vib.py:148-149` asserts the 0.115110 rounding of both the total and the unrounded sum.
7. **P3/P4 labels.**
   - K ≥ 2 is marked "ours, not exam text".
   - The P11 S19 example is marked as an instructor illustration.
   - The P11 S17 KL check and the Bayes accuracy ¾ are in the note only.
   - The P12 S12 note example of correlated bits is marked "our own illustration".
   - A colon that had been added to an exam quotation in P12 was removed.
   - Neither E13 exam-solution error is copied. The P11 note flags both: the stray minus on the Q term (line 326) and the bare conditional KL (line 334).
8. **The check script asserted the pre-ID state.** `check-vib.py` asserted "no IDs in the draft" and so failed after `52ce197`. In `df8ded2` it now asserts that the `data-slide-id` sequence equals the ID comments, in order, for the deck and the note. That is the only change in that commit.
9. **find-wordy / find-dense flags left in place:**
   - L11 S26: the theorem's hypotheses, a §1 bounded exception.
   - L12 S32 and S35 (find-dense): kept, because they are within the reviewer budget script and the render is clean.
   - All three render cleanly with no type change.
10. **Note generation.** The P2 package generated the L12 note with a scratch script that is not committed. The note is the committed source of truth.
11. **Out of scope, flagged and not changed.** The status line in the folder-4 leaf `04-variational-contrastive/OUTLINE.md:3` still reads "drafted, in review" for W9–W10. Plan line 231 authorizes only the series and root outline edits, and leaves earlier leaf outlines unchanged. If you want it corrected, it needs a plan change.
12. **Observation, not changed.** The L12 S14 proof ends with □, while L11 proofs end with ∎.

## Unsourced facts

None reported by the packages or found at integration. Every number is asserted by the folder's check scripts. Every claim cites evidence.md E-IDs, `research/ib.txt`/`vib.txt`, the archive or the exams, with file:line in the notes.

## Checks (at `df8ded2`)

- **Numbers.** Run from the folder; each script prints ALL CHECKS PASSED:
  - `python3 checks/check-ib.py`
  - `python3 checks/check-vib.py`
  - `python3 checks/check-problems11.py`
  - `python3 checks/check-problems12.py`
  - Each script includes mutation tests that must fail and do fail. They are listed in the leaf OUTLINE under "Checked calculations".
- **Lint.** `lint-deck.py` reports ok on all 8 files. `outline-lint.py` reports 0 stale/missing and the 7 pre-existing warnings.
- **Structure.** The slide/article bijection, order, counter, `<h2>` numbers and elapsed times all hold:
  - L11 42/42 = 90.
  - L12 38/38 = 90.
  - P11 22/22 = 40.
  - P12 21/21 = 40.
  - There are no duplicate IDs, and `data-slide-id` is on every slide and article.
- **Budget** script: no violations on the four decks after the L12 S06/S36 fixes.
- **Render coverage.** I read all 123 pages at `-r 60`: L11 p1–42, L12 p1–38, P11 p1–22, P12 p1–21. There is no overflow, overlap or broken KaTeX. The live footer probe found 0 citation/counter overlaps (42/38/22/21). The ID-only commit changes no rendered output.
- **Notes at 415 px.** `note-narrow.sh` finds 0 unclipped overflows in all four notes. `display-width.sh` finds too wide = 0 in all four. Displays per note: L11 4, L12 0, P11 17, P12 26.

## Provenance

No figure files. All diagrams and plots are inline SVG. Their coordinates and every number they carry are asserted by the folder's check scripts (L11 S07/S08/S10 coordinates; L12 bar widths).

Exam and archive sources are cited by file:line in each note's Sources block and in the leaf OUTLINE's reuse map.
