# work-r2 — 2026-12-22-infotheory-w11-w12 (folder 5: 05-information-bottleneck)

This report answers `review-r1.md` (verdict revise, round 1 of 3) under `plan-v2.md`. Branch `2026-12-22-infotheory-w11-w12`, on top of work-r1 `58e5e4d`. No PR and no merge. W13–W14 are still held.

## Commits (after `58e5e4d`)

| Step | Commit | State |
|---|---|---|
| Record: plan-v2 and review-r1 copied unchanged; child `job.md`, `evidence.md` refreshed; parent `log/2026-12-22-infotheory-14week-refactor/job.md` refreshed | `51a3945` | pushed with this report |
| Revision F01–F08 (decks, notes, checks, outlines) | `9ba1fa1` | pushed with this report |
| This report | the commit in the pointer | pushed, in review |

Content diff: `git diff 58e5e4d 9ba1fa1 -- courses OUTLINE.md` (11 files, +97 / −43).

## Per-finding disposition

| ID | Taken | Change |
|---|---|---|
| F01 | yes | P12 S12 point: "Either variable alone gives $X_0$; the pair is sufficient to compute $X_{12}$". Note S12 message: "$X_{12}$ is a function of the pair, but may also be computable from one side"; "one that needs both" → "one that is a function of the pair". |
| F02 | yes | L11 note S26: interior stationarity is necessary, not sufficient, and gives no global-minimum certificate. S39 message and explanation now say "stationarity, not global optimality" and that $m$, $b$ are typically intractable for neural encoders. |
| F03 | yes | L12 S14 boxed result is now the bound: "$R_r \ge I_\phi(X;T)$, with equality iff $r = m_\phi$ (Gibbs) □". Note S14 separates the always-true decomposition from the bound. Note S38 question (2) now asks which gap contribution drops out of the loss at $\lambda=0$, with an answer paragraph ($\lambda D(m_\phi\|r)=0$ whatever the mismatch; $G_\psi$ still sets tightness). |
| F04 | yes | L11 S36 states both values: $q=m$ gives $\mathcal B_4=0$; $q(T{=}A\mid X)=0.99$ gives $\mathcal B_4\approx-0.7662$. Note S36 matches. `check-ib.py` asserts `%.4f` of that value is `-0.7662` and that the deck string is present. |
| F05 | yes | Both U+0008 (`\b` from `\beta`) defects in the L11 note fixed (S30, S36); S36 checked set reads {0, 0.5, 1, 2, 4, 10}. A scan of all 8 HTML files and the outlines found no other C0 control characters; `check-ib.py` now fails on any in the L11 deck or note. Proof end marks unified: L11 `∎` → `$\square$` (lines 395, 605), matching L12 (work-r1 item 12). |
| F06 | yes | L12 note Sources: job-local `research/vib.txt` line locators replaced by portable ones for arXiv 1612.00410v4 — Eq. 3 and fn 3: §1, PDF p.1; Eqs. 5–12: §3, PDF p.3; Eqs. 13–17: PDF p.4; diagonal Gaussian: §4.1, PDF p.5 (pages checked against the PDF text). Archive locators follow E19: p20 L276–284, p21 L286–295, p22 L297–303, p23 L305–314, p24 L316–325 (objective at L321), p25 L327–333 (isotropic wording L329, sign error L330), p26 L335–363. S04 is described as an original diagram faithful to §3 Eqs. (5) and (17); their Figure 1 is MNIST results. |
| F07 | yes | L12 S11 carries the cite "Our illustrative law; not a figure from Alemi et al." Note S11 states the law, the transform and the reproduction command. `check-vib.py` regenerates all 4 × 81 path vertices (t = −4..4 step 0.1, X = 500 + 100t, Y = 240 − 300·density, `%.1f`) and asserts an exact match; a mutation (swapped conditional) must fail and does. Reproduce: `python3 checks/check-vib.py --print-s11`. |
| F08 | yes | `04-variational-contrastive/OUTLINE.md:3` → "Status: approved (reviewed 339d04a; closeout 5cfbecf)", authorized by plan-v2. Leaf outline: rounding sentences restated, S11 path check and command added, Sources line rewritten with E19 locators. L12 pointers after line 281 shifted by 1 in the leaf and root outlines and re-verified. |

## Extra fixes (not findings)

1. **P12 note rounding.** The gap sentence now reads "≈1.904456 bits, with slack terms ≈1.719361 and ≈0.185096 bits (each rounded separately…)", matching the L12 S24 convention.
2. The two check additions under F04/F05 and F07.

## Page map and plan issues

Unchanged: 123 pages (L11 42, L12 38, P11 22, P12 21), the same three splits, minutes 90 / 90 / 40 / 40. No new splits, no retitles. No plan issues this round. No unsourced facts.

## Checks (at `9ba1fa1`)

- `check-ib.py`, `check-vib.py`, `check-problems11.py`, `check-problems12.py`: ALL CHECKS PASSED each; check-vib prints the S11 exact-regeneration line.
- `lint-deck.py`: ok on all 8 files. `outline-lint.py`: 0 stale/missing, 7 pre-existing warnings.
- Structure: slide/article bijection, order, counters and elapsed times hold (42/38/22/21; 90/90/40/40); `data-slide-id` on every slide and article. Budget script: no flags.
- Renders at `-r 60`, changed pages plus neighbours: L11 p17–19, p33–35, p37–39; L12 p10–15; P12 p11–13. No overflow, overlap or broken KaTeX; □ renders in L11 and L12.
- Live footer: 0 citation/counter overlaps on L11 (42) and L12 (38); the new S11 cite sits at x513–767, clear of the counter.
- Notes at 415 px (L11, L12, P12): `note-narrow.sh` 0 unclipped overflows; `display-width.sh` too wide = 0 (displays 4 / 0 / 26).
