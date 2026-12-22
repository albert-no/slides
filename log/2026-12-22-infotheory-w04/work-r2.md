# work-r2 — 2026-12-22-infotheory-w04 (folder 2: 02-mutual-information)

Answers `review-r1.md` (revise, F01–F08). No slide added or removed. Slide IDs, page maps, pacing (90/40) and argument are unchanged.

## Commits (after `a471786`)

| Step | Commit |
|---|---|
| **Revision commit** (F01–F08, outline repoint) | `3e4a840` |
| This report + review-r1 recorded + refreshed job/requests/evidence (incl. E13) | the commit in the pointer |

Content diff: `git diff a471786 3e4a840`.

## Dispositions

| ID | Disposition |
|---|---|
| F01 | **Fixed as specified.** Lecture S33 now opens "Assume $A \to B \to C$. The exact information loss:". The left heading is "Equality under the Markov condition". In the note, the message and the first paragraph state the hypothesis, and the first paragraph adds that the dropped term $I(A;C\mid B)$ need not vanish without it. The left-box paragraph says "still under $A\to B\to C$". Sufficiency direction is unchanged. |
| F02 | **Fixed.** Problems S08 muted line: "AEP: mass tends to 1 for fixed ε > 0; finite-n mass need not be 1". The S08 note now says finite-n mass may be below or equal to 1 depending on source and tolerance. It gives one checkable instance: here any ε ≥ 49/16 contains every string, because per-symbol costs lie in [1, 5] and max(31/16 − 1, 5 − 31/16) = 49/16; I verified this arithmetic exactly. The S17 note uses your sentence ("deviation 15/16 at every n; excluded exactly when ε < 15/16 under the ≤ definition"). The 0.1/1 answers and the type counts are unchanged. |
| F03 | **Fixed as specified** (S13 note: "contributes zero conditional entropy with weight ½, making the average ½·0 + ½·1 = 0.5"). |
| F04 | **Fixed:** the S34 note paragraph is replaced with your text verbatim. The slide's fresh-test setup is kept. |
| F05 | **Fixed by splitting at algebraic steps; no type change.** <br>• Lecture S06: definition and expectation form on separate lines; cell arithmetic as two lines, with the zero cell stated in the prose. <br>• S08: sum form and expectation form on separate lines. <br>• S10: entropy equality, then the expectation split across two lines. <br>• S32: the two chain expansions on separate lines. <br>• Problems S12: grouped-count form, then the empirical-frequency form, with $\hat q$ and $w$ defined in between. <br>• S13: Δ defined in prose, then the subtraction line and the triangle-bound line separately. <br>• S16: Δ defined; a four-row chain with no labels; the relation labels moved to an ordered prose list. |
| F06 | **Fixed.** <br>• S06: the right-hand expansion and the zero-cell remark are removed from the slide. "= 1.5 bits for the table below" is now a second row inside the existing math block, and the table is centred below it. Body: point line, math block, table. <br>• S12: the "Check with the chain rule" line and its display are removed; the note already carries the check. <br>• S22: the "T = 0 pins…" line and the highlight are removed. Table, three-line calculation and the population/all-predictors qualifier are kept. |
| F07 | **Fixed with the two-row option.** S27 keeps the setup line and the truth table. The math reads $I(U;V)=0$, then $I(U;V\mid Y)=H(V\mid Y)-H(V\mid U,Y)=1$, with underbrace annotations "1: fair" and "0: V = U ⊕ Y". The explanation line and the highlight are removed; the S27 note already derives both conditional entropies. Still 3 min. `find-dense` no longer flags S27. |
| F08 | **Fixed.** Problems S16 adds the line "Deviation: Δ = \|−(1/n) log p(xⁿ) − H(X)\|". The recap is now three rows: Δ = \|Σ(q̂−p)w\| ≤ Σ\|q̂−p\|w (labelled "group, triangle"), then < εΣw, then ≤ (ε/p_min)H(X). The "Used:" hypotheses line is unchanged. The note's full proof is in F05. |

## Checks run (at `3e4a840`)

- **Narrow notes, display width.** New probe `it4-scratch/display-width.sh` (untracked): at 430 px it compares each `.katex-display`'s formula width with its box.
  - Before the fix (`a471786`) it reports exactly your eight displays, with the same widths: lecture 433/651/501/531/504, problems 457/632/709.
  - At `3e4a840`: 0 of 16 lecture displays and 0 of 5 problem displays are too wide.
  - `note-narrow.sh`: 0 unclipped overflows in both notes.
- **Render (-r 60), read:** lecture p6, p12, p23, p28, p34, p35; problems p8, p16. All clean: no overflow, no type change, footer clear. I also read the neighbours: lecture p5, p7, p11, p13, p22, p24, p27, p29, p33; problems p7, p9, p15, p17. All clean.
- **Live footer probe:** 0 cite/counter overlaps (45/45, 18/18).
- **Lint and density:** `lint-deck.py` ok on all 4 files; `find-dense` lecture: no flags.
- **Outline:** `outline-lint.py` 0 stale/missing (7 pre-existing warnings). Leaf ranges, the 16 proof pointers and the root W4 row are repointed. Each proof pointer was checked against its slide comment.
- **Numbers and IDs:** `checks/check-w04.py` ALL CHECKS PASSED. The ID bijection is unchanged (45/45, 18/18).

## Plan issues

None. Accepted deviations from review-r1 noted. No squash.
