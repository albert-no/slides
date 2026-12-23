# work-r1 — 2026-12-22-infotheory-w13-w14 (folder 6: 06-vae-diffusion)

Executes `plan-v1.md`. Branch `2026-12-22-infotheory-w13-w14` from baseline `f3c7ef9`. No PR and no merge.

## Commits (after baseline `f3c7ef9`)

| Step | Commit | State |
|---|---|---|
| Record: job, requests, evidence, plan-v1 copied; parent job/evidence and W11–W12 job refreshed; leaf OUTLINE stub | `56d4896` | pushed earlier |
| Draft: 4 decks + 4 notes, 4 checks, 2 figures + provenance; leaf, series and root OUTLINE; 05 leaf line 3 | `e9511ee` | pushed with this report |
| Check fix: `check-problems13.py` accepts `data-slide-id` when it equals the comment IDs (it rejected any ID) | `1424c71` | pushed with this report |
| Check fix: `check-problems14.py` counts `<article …>` with attributes | `758c509` | pushed with this report |
| **Pre-ID SHA** | `758c509` | |
| ID-only: `data-slide-id` on 132 slides and 132 note articles; no other change | `7049249` | pushed with this report |
| This report; `job.md` refreshed | the commit in the pointer | pushed, in review |

Packages P1 (L13), P2 (L14), P3 (P13) and P4 (P14) were built in separate worktrees. I merged them as files into the draft commit `e9511ee`, so there are no separate package commits on the branch. The two check fixes came after the pointer for `e9511ee`. Both scripts had been written for an ID-free draft and failed once the IDs were added, so I fixed them before the ID commit to keep that commit ID-only.

ID-only verification at `7049249`:
- For all 8 files, stripping ` data-slide-id="…"` gives bytes identical to `758c509`.
- The diff has 8 files and 264 changed lines (one per slide or article), with no other change.
- IDs are unique in each file, and the slide order equals the note-article order in each deck (38/43/26/25).
- All four checks pass, and the P13 check fails on a swapped ID (mutation test run).

## ID → page map and splits

| Deck | Pages | Map |
|---|---|---|
| L13 `lecture13-variational-inference` | 38 | S01–S38 = p1–38 |
| L14 `lecture14-gaussian-vae-diffusion` | 43 | S01–S03 = p1–3 · S04a p4 · S04b p5 · S05–S35 = p6–36 · S36a p37 · S36b p38 · S37–S41 = p39–43 |
| P13 `problems13-ternary-rate-distortion` | 26 | S01–S04 = p1–4 · S05a/b p5–6 · S06 p7 · S07a/b p8–9 · S08 p10 · S09a/b p11–12 · S10–S23 = p13–26 |
| P14 `problems14-star-variational-bound` | 25 | S01–S07 = p1–7 · S08a/b p8–9 · S09–S20 = p10–21 · S21a/b p22–23 · S22–S23 = p24–25 |

132 main pages, 132 note articles. Splits are semantic, not overflow rescue. L14 S04 is split into recall and choices, and S36 into weights and objective. P13 S05 is split into the φ definition and the target bound, S07 into the bijection and the proof steps, and S09 into step (iv) and the feasible-channel bound. P14 S08 is split into the target and the two KL penalties, and S21 into the setup and the enumeration. No titles changed against the plan except those listed under plan issues.

## Timing

| Deck | Sections (min) | Total |
|---|---|---|
| L13 | 2 / 18 / 25 / 20 / 25 | 90 |
| L14 | 2 / 24 / 20 / 14 / 20 (diffusion) / 10 | 90 |
| P13 | 1 / 16 / 8 / 15; student work S06 4, S18 4 | 40 |
| P14 | 1 / 10 / 22 / 7; student work S10 3, S17 5 | 40 |

Each note carries a pace line on every article with cumulative elapsed time. `check-gaussian-diffusion.py` and `check-problems13.py` assert the section budgets and totals; all four checks assert the counters and slide/article structure.

## Proofs on slides (line locators at `7049249`; full list in the leaf OUTLINE)

- **L13:**
  - ELBO by reweighting + Jensen `:272-295`
  - equality condition `:298`
  - gap = posterior KL `:312`, proof `:326`
  - reconstruction / prior-KL split `:409`, proof `:434`
  - rate identity recalled from L12 `:482`
- **L14:**
  - Gaussian prior KL `:159`, proof `:173-207`
  - reconstruction `:232`, `:246`
  - shared covariance `:259`
  - pathwise gradient `:295`, proof `:326-350`
  - diffusion bound and terms `:600-625`
  - conditional-Gaussian target `:628`
  - mean-KL → regression `:642`
  - noise form `:654`
  - weights `:667-700`
- **P13:**
  - chain (i)–(iv) `:184-213`
  - feasible-channel bound `:216`
  - φ(D) `:246-295`
  - construction `:350-384`
- **P14:**
  - proof steps `:227-274`
  - recap `:288`

## Checks

1. **Numerical (scope `checks/`, all pass at `7049249`).**
   - `check-elbo.py` covers:
     - E04 joint, posterior, importance identity, Jensen, gap and decomposition for both encoders;
     - the one-draw counterexample and the higher-bound/lower-likelihood comparison;
     - the E05 rate identity and the zero-rate converse;
     - random positive finite laws;
     - S09/S18 bar geometry.
     - Mutations: flipped sign, swapped KL target, missing support.
   - `check-gaussian-diffusion.py` (25 checks) covers:
     - Gaussian KL against quadrature and the general formula;
     - reconstruction expectations;
     - μ/ρ derivatives against finite differences and Gauss–Hermite;
     - fixed-seed MC (seed 20261222, 200 000 draws, tolerance 0.02; labelled an estimate);
     - the E08 assembled loss and gap;
     - E10 coefficients against the conditional-Gaussian calculation;
     - mean-KL = weighted noise-MSE on random schedules;
     - E11 values;
     - displayed numbers, and S09/S36a SVG coordinates regenerated exactly;
     - C0 and structure.
     - Mutations: missing ½, log-variance confusion, removed weights, t = 1 as interior.
   - `check-problems13.py` covers:
     - mod-3 bijections and the S07a table;
     - the chain and the exact gap identity on 2 000 random feasible laws (zeros included);
     - error-entropy split;
     - brute-force φ on a 1/240 grid for D = k/24 (includes 0, 1/4, 2/3, 1);
     - the construction;
     - S15 and the exact D = ¼ table;
     - S14 figure regenerated byte-for-byte;
     - structure and pacing.
     - Mutations: wrong branch past 2/3, forcing e = D, mutated table entry, wrong-branch path, reversed step (iii).
   - `check-problems14.py` covers:
     - the E13 binary star enumerated (8 outcomes; L = R − K₂ − K_prior; fair model marginal; gap = averaged posterior KL; nats/ln 2 = bits);
     - random star laws N = 2..4;
     - star conditional independence and its failure without x⁰;
     - Markov forward chains (star targets fail, bound holds);
     - displayed numbers.
     - Mutations: flipped KL sign, swapped KL order, Markov substitution, product outer law, tail-dropped model conditional.
   - Regenerators: `--print-s09`/`--print-s18` (L13), `--print-s09`/`--print-s36a` (L14), `--print-s14` (P13), `--print-s21` (P14).
2. **Structural.**
   - `lint-deck.py`: ok on all 8 files.
   - `outline-lint.py`: 0 stale/missing, 7 pre-existing warnings outside the target.
   - Slide/article bijection, counters (`1 / 38`, `1 / 43`, `1 / 26`, `1 / 25`) and note h2 numbering hold.
   - No C0 control characters.
   - Budget script: no flags after the integration merges below.
   - Live footer: no citation/counter overlap on any of the four decks.
   - Notes at 415 px: `note-narrow.sh` and `display-width.sh` report 0 overflow for all four notes.
3. **Visual (`-r 60`).**
   - Read every main page: 132/132.
   - Re-rendered after the integration edits: L13 p6–8 and p31–33; L14 p19–21.
   - Representative notes: L14 note pp1–2; P13 note pp3–4.
   - No overflow, overlap, clipped content or broken KaTeX, and no type reduction.
   - The two paper crops render at their native aspect ratio, with citations clear of the counter.
4. **Scope.** `git diff f3c7ef9 7049249 --name-only` outside `log/` is the target folder, root `OUTLINE.md`, `courses/infotheory/lectures/OUTLINE.md` (folder 05 → approved, folder 06 → in review) and `05-information-bottleneck/OUTLINE.md` line 3 only. No other protected file changed.

## Provenance and capture

- **P13:**
  - Final 2025 (June 12, 2025), Problem 3(a–b): `courses/infotheory/exam/final25.tex` L243–271, key L278–293, units L20–21 (E12).
  - The question wording is verbatim on S04, S05a, S05b and S17, each labelled "Verbatim".
  - Each original question is counted once.
  - φ is typeset `\varphi` (the exam has `\phi`), labelled on the slide.
- **P14:**
  - Final 2024 (June 14, 2024), Problem 4: `final24.tex` L177–200, solution L202–214, units L21–22 (E13).
  - The question wording is verbatim on S04, S06, S07 and S08a.
  - The alias X^{(n:N)} and the working assumptions are labelled "ours, not exam text".
- **Figures** (300 dpi crops of PDF page 2; caption excluded; unedited; `figures/PROVENANCE-P1.md`, `PROVENANCE-P2.md`):
  - `figures/lecture13-kingma2014-fig1.png` (L13 S05), from Kingma & Welling arXiv 1312.6114v11 Fig. 1:
    `pdftoppm -png -r 300 -f 2 -l 2 -x 1080 -y 328 -W 390 -H 392 -singlefile "$PDF" figures/lecture13-kingma2014-fig1`
  - `figures/lecture14-ho2020-fig2.png` (L14 S28), from Ho, Jain & Abbeel arXiv 2006.11239v2 Fig. 2:
    `pdftoppm -png -r 300 -f 2 -l 2 -x 645 -y 288 -W 1260 -H 204 -singlefile "$PDF" figures/lecture14-ho2020-fig2`
  - All other exhibits are original inline SVG/HTML. Their generators are listed under Checks.

## Integrator edits (after merging packages)

1. Budget merges joining two short lines into one, with wording unchanged: L13 S07 and S32, and L14 S19.
2. Scoped CSS `.vi13-tab tr + tr th{font-size:inherit;}` and `.gv14-tab tr + tr th{font-size:inherit;}`. Body-row header cells had inherited the smaller header size, and now render at body size.
3. P14 note line 66: one wording fix.
4. Shared surfaces: leaf, series and root OUTLINE. The folder 05 status line was set to approved, as plan-v1 authorizes.

## Layout choices (my authority; content unchanged)

- L13 S07: a table instead of a math-block, because the toy's laws read better as rows.
- L13 S09: an SVG bar figure (generated by `--print-s09`) instead of `grid-2`.
- L13 S30: an SVG amortization diagram instead of a math-block.

## Plan issues and items for review (not decided by me)

1. **L14 S32 title.** It reads "The Bound Has Three Kinds of Terms" (plan: "Three Terms"), because the interior sum holds T − 1 terms.
2. **L14 notation.** The L14 note uses a generic model variance s_t² on S30–S33 before S34 sets s_t² = β̃_t. The plan only names β̃_t. Please confirm.
3. **L14 note source.** It cites Kingma & Welling Appendix C.2 (Gaussian MLP decoder, v11 PDF p11). This is verified against the pinned PDF text but is not listed in E02. Please add it to the evidence or tell me to drop it.
4. **L14 fixed-seed MC.** The run (seed 20261222) is a supporting estimate only and is never claimed as exact.
5. **L13 S36 fixed τ.** "τ > 0 fixed" is our simplification, stated on the slide and in the note as our choice, not the paper's.
6. **P13 S10.** The slide adds the exact identity I(U;V) = H(U) − φ(D) + I(Z;V) + [φ(D) − H(Z)] to justify both equality conditions. The exam hint names only (iv). The slide labels this as our addition.
7. **P13 law of Z.** The attaining law Z ~ (1 − e*, e*/2, e*/2) with e* = min(D, 2/3) is supplied by us, since the key gives the formula only. It is labelled.
8. **Instructor illustrations, labelled.** P13 S15 (D = 1) and S22 (D = ¼, ≈ 0.5237 bits); P14 S21a/b (E13 binary star) and S22 (Markov contrast).
9. **P13/P14 quote density.** The verbatim question cards are long (P13 S04 has 83 words), and find-dense flags P14 S21a (63 words). Both render cleanly. I kept the exam text whole rather than paraphrasing it.
10. **P14 exam typos.** Solution lines 208–209 each close the denominator with one extra parenthesis. The note quotes them as is and points them out. It does not correct them silently.

No unsourced facts. No actual limit occurred.
