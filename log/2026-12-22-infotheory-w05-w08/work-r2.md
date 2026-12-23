# work-r2 — 2026-12-22-infotheory-w05-w08 (folder 3: 03-lossy-quantization)

Answers `review-r1.md` (revise, F01–F07, all blocking). Two slides added by splitting (P05 S12 → S12a/S12b, P07 S14 → S14a/S14b). Argument, required content, facts, scope and teaching time are unchanged: lectures 90/90/90/90, sessions 40/40/40/40.

## Commits (after `727c935`)

| Step | Commit | State |
|---|---|---|
| Record: plan-v2 + review-r1 copied; child job/requests/evidence and parent job/requests refreshed | `da728d0` | pushed |
| **Revision** (F01–F07, leaf and root outline repoint) | `cfa0619` | pushed with this report |
| This report + refreshed child `job.md` | the commit in the pointer | pushed, in review |

Content diff: `git diff 727c935 cfa0619 -- courses OUTLINE.md`.

## Dispositions

| ID | Disposition |
|---|---|
| F01 | **Fixed.** L08 S36 (p37) is retitled "Fixed Weights Preserve Unbiased Value Averages" in the slide, comment, note and leaf outline. The diagram box now reads "fixed $a_{t,s}\ge0$, $\sum_s a_{t,s}=1$". Row 1 is labelled "unbiased $\hat v_s$, each coordinate". Row 2's Jensen label states $a_{t,s}\ge0$ and $\sum_s a_{t,s}=1$. The last line reads "Shared quantization-dependent weights: **no automatic** unbiased-output guarantee". The note covers: fixed deterministic weights; the inner-product variant (Theorem 2 with $v\mapsto e_j$); Jensen's hypotheses with the same weights on both sides; and that random or shared weights carry no automatic guarantee. It adds that conditioning would need $\mathbb E[\hat v_s\mid a]=v_s$ (e.g. independence), which unconditional unbiasedness does not imply, and that the error from changing the weights themselves is not bounded here. |
| F02 | **Fixed.** L07 states $\mathbb E[X^2]\lt\infty$ on S19 (new last line), S20, S21 (with positive-mass cells), S23 and S24 (muted qualifiers). Notes S19–S24 carry the same scope: finite second moment, $P(X\in A_i)>0$, and the descent argument under that setup. S19 now has 5 body elements; p19 renders clear of the footer. |
| F03 | **Fixed as specified.** Both curve labels (S17 p17, S27 p27) now read $D/\sigma^2=4^{-R}$. Geometry and values are unchanged. No figure-generation source holds this label (inline SVG + HTML overlay). The S17 note's $D=\sigma^2 4^{-R}$ is the solved formula, not the curve label; it is kept. |
| F04 | **Fixed with your sentence verbatim** in the L08 S09 note (p10). The fourth-moment value $3d/(d+2)$ stays as a separate sentence. No slide change, and no other "lighter tail" claim remains in folder 3 (grep). |
| F05 | **Fixed with your sentence verbatim** in the L06 S26 note (p27). The exact hit probability $190051/16777216\approx0.0113$ and the asymptotic-versus-finite-$n$ lesson are kept. 0.239 is asserted in `checks/check-rd.py` (`round(p_any,4)==0.2392`). |
| F06 | **Fixed by split.** <br>• **S12a "Set Up the Narrow Middle" (p12)** carries the first original sentence ("Suppose … $m>k$ states."), plus an $X_1$: $n$ → $X_2$: $k$ → $X_3$: $m$ states flow diagram that restates the alphabet sizes from the same sentence. <br>• **S12b "Prove the k-State Ceiling" (p13)** carries the rest from "Thus …", with the factorization display and the target bound. <br>• Wording is verified against `midterm26.tex` lines 63–67. Quotation marks open on S12a and close on S12b, and S12b's label reads "Problem 1(2), continued." <br>• The S12a note holds the complete original item. Timing is 1 + 1 min (elapsed 22.5, 23.5). The 6-min work pause (S13) is unchanged. |
| F07 | **Fixed by split** at "Now suppose". <br>• **S14a "Keep the Original RD Problem Fixed" (p14)**: the first sentence, plus "Unchanged: $p(x)$, $D$, and every old $d(x,\hat x)$". <br>• **S14b "Add One Reproduction Choice" (p15)**: the rest of the question, the old/new column table, and "New column $d(x,\hat x_0)$: **arbitrary**, no dominance assumed". <br>• The wording is verified against `final24.tex` line 157. The S14a note holds the complete original. Timing is 1 + 1 min (elapsed 28.5, 29.5). The 4-min work pause (S15) is unchanged. <br>• S15 still repeats the same two-row table as its work exhibit. I kept it so that the work slide stands alone; say if you want it removed. |

## ID → page map (changed decks only)

| Deck | Slides | Map |
|---|---|---|
| `problems05-mi-bottleneck` | 18 → **19** | S01–S11 = p1–11 · S12a p12 · S12b p13 · S13–S18 = p14–19 |
| `problems07-rate-distortion` | 19 → **20** | S01–S13 = p1–13 · S14a p14 · S14b p15 · S15–S19 = p16–20 |
| L06, L07, L08 | unchanged (44, 39, 43) | IDs and pages unchanged; F01 retitles L08 S36 only |

Same-edit updates:
- **Counters and notes.** `#slideNum` 1/19 and 1/20. Note `<h2>` page numbers are renumbered after each split.
- **Note cross-references.** P05 timing meta now reads slides 11–17 / 18–19. The P05 S16 note cites "slide 16" (was 15). P07 timing meta now reads slides 13–19 / 20.
- **Leaf OUTLINE.** Files-table counts, splits list, section descriptions, line ranges for L07/P05/P07, the L08 Attention-and-Evidence section row text (S36 title), and proof pointers. All 101 proof pointers in the leaf were checked by script against their slide `<div>` lines: 0 mismatches.
- **Root OUTLINE.** The W7 row is repointed (`:443`, `:762`). The W6/W8 rows are unaffected because those decks' line counts did not change.

## Checks (at `cfa0619`)

- **Lint.** `lint-deck.py`: ok on all 10 changed files. `outline-lint.py`: 0 stale/missing, 7 pre-existing warnings.
- **Structure.** Slide/article bijection, order, counter, `<h2>` numbers and elapsed values, checked with my structure script: P05 19/19 = 40.0, P07 20/20 = 40.0, L06 44/44 = 90.0, L07 39/39 = 90.0, L08 43/43 = 90.0. No duplicates, no elapsed mismatch. The body-element/math/table+math+highlight budget script reports no violations on P05, P07, L07 and L08.
- **Numbers.** All six `checks/*.py` print ALL CHECKS PASSED.
- **Print render (-r 60, read).** Changed pages and neighbours:
  - L07 p16–p28, covering S17, S19–S24 and S27 plus neighbours;
  - L08 p36–p38;
  - P05 p11–p15;
  - P07 p13–p17.
  
  All clean: no overflow or overlap, KaTeX renders, no type change, footer clear. The lowest line on L07 p19 sits above the footer. L06 S26 and L08 S09 changed in the notes only, so I did not re-render those decks.
- **Live footer probe.** 0 cite/counter overlaps on P05 (19), P07 (20), L07 (39) and L08 (43), including the new S12a/S12b and S14a/S14b cites.
- **Narrow notes (430 px).** `note-narrow.sh`: 0 unclipped overflows in the L06, L07, L08, P05 and P07 notes. `display-width.sh`: too wide = 0 in all five.

## Plan issues

None. No fact was changed from memory: F04 and F05 use your wording, and the quotations were re-checked against the exam sources.
