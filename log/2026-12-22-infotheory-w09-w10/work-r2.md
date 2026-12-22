# work-r2 — 2026-12-22-infotheory-w09-w10 (folder 4: 04-variational-contrastive)

Answers `review-r1.md` (revise, F01–F10, all blocking) under `plan-v2.md`. No slide added, removed or split. Slide IDs, page maps, section minutes and total teaching time (260 min) are unchanged. No PR and no merge. W11–W14 are still held.

## Commits (after `921aaec`)

| Step | Commit | State |
|---|---|---|
| Record: plan-v2 and review-r1 copied unchanged; child job/evidence refreshed | `1dc27dc` | pushed with this report |
| Record: parent `2026-12-22-infotheory-14week-refactor/job.md` refreshed | `5a3a223` | pushed with this report |
| **Revision** F01–F10 (decks, notes, leaf/lectures/root outlines) | `fdb61a2` | pushed with this report |
| This report + child `job.md` refreshed | the commit in the pointer | pushed, in review |

Content diff: `git diff 921aaec fdb61a2 -- courses OUTLINE.md`.

## Dispositions

| ID | Disposition |
|---|---|
| F01 | **Fixed.** L10 S38 display now conditions the second line on "$\text{if } p_C \text{ is uniform}$"; the highlight reads "A sufficient route to MAP: correct label ratio · matching label variable · uniform priors". Note S38: sufficient, not necessary; nonuniform priors may still give the same decision but nothing guarantees it; decision agreement is separated from posterior equality (posterior equality needs uniform priors, given $p_{C\mid X}(\cdot\mid x)>0$). Sources E10, E16. |
| F02 | **Fixed.** L10 S12 theorem hypotheses: finite alphabets, $p_{XY}>0$, $K\ge 2$; $X\sim p_X$; $J$ uniform on $\{1,\dots,K\}$, independent of $X$; given $(X,J)$ the candidates are independent, $Y_J\sim p_{Y\mid X}(\cdot\mid X)$, each other $\sim p_Y$. The note's hypotheses sentence lists the same. Renders in the box with no type change (bounded exception, theorem hypotheses). |
| F03 | **Fixed.** L09 S19 point: "reducing population log-loss raises this MI lower bound". Note S19 adds that lowering the empirical loss gives no such guarantee. Sources E03, E16. |
| F04 | **Fixed.** L09 S32: iid pairs, a uniform permutation $\sigma$ of $1..n$ independent of the data, fixed points allowed; the mixture is "generally not $p_Xp_Y$"; fix: draw $j\ne i$ independently of the values, or $Y$ from an independent batch; muted line "Reusing examples does not guarantee independent pairs". L09 S06 muted line: each grey cell is product-distributed; reusing examples does not guarantee independent pairs. Both notes match (equality to $p_Xp_Y$ only when $p_{XY}=p_Xp_Y$; the toy example remains dependent). Sources E05, E16. |
| F05 | **Fixed.** L10 note S14 message: "$Q_0$ is an independent reference law on $Z$; $P$ is the actual joint law of $(J,Z)$, with one positive slot." |
| F06 | **Fixed.** L10 S31: "Free-score descent: raises $S_{ii}$; lowers $S_{ij}$ for $j\ne i$", muted "Shared encoder parameters couple the score changes". Note S31: each partial derivative holds the other entries fixed; this does not claim they stay fixed during a step. Sources E10, E16. |
| F07 | **Fixed.** `font-size:1.25rem` removed from `.v10-key` and `.v10-tag`; both now inherit body size. Rechecked S24a, S24b, S34, S36a, S36b, S39 at `-r 60` (print) and with the live footer probe: no overflow, no wrap into the citation, 0 citation/counter overlaps (43 slides). No split needed. |
| F08 | **Fixed.** L09 note S08: the posterior display is split into two displays joined by "Dividing numerator and denominator by $p_Xp_Y(z)>0$,". P10 note S02: defines $D_b=D(p_{AC\mid b}\,\|\,p_{A\mid b}p_{C\mid b})$ for $p(b)>0$, then $I(A;C\mid B)=\sum_b p(b)D_b$. **My r1 probe was wrong:** I ran `display-width` at 430 px, which ignores the scrollbar; at 415 px (430 viewport − scrollbar) the old files reproduce both scrollers (L09 S08 377/367, P10 S02 345/332). At 415 px, all four notes now report too wide = 0 (displays: L09 15, L10 4, P09 10, P10 27), and `note-narrow` reports 0 unclipped overflows. |
| F09 | **Fixed.** Leaf OUTLINE: every section range now starts at the first slide's `<div class="slide"` line and ends at the last slide's closing `</div>` (progress bar excluded), recomputed by div-depth parse of the revised source. Starts move +1 from the comment line; closing ranges change L09 `:752-773`, L10 `:821-838`, P09 `:333-351`, P10 `:260-284`. Proof/answer pointers now point at the slide `<div>` line (+1 each), including the root `OUTLINE.md` W9/W10 rows (L09 `:215, :293, :507-559, :590, :663`; L10 `:256, :269-386, :425, :651, :808`). Deck line numbers are otherwise unchanged by the revision. `courses/infotheory/lectures/OUTLINE.md` row 13 (W5–W8): "approved; closeout 6e8a9ee: 4 lectures + 4 problem sessions (job `2026-12-22-infotheory-w05-w08`)". |
| F10 | **Fixed.** `.v10-tab td.num, .v10-tab th.num` right-aligned; `th class="num"` on L10 S08 (loss), S11 ($\pi_1$), S32 ($\tau$, $p_1$). Rendered: headers align with their columns. |

Optional E17 upgrade (BA2003/DV1983 note wording via Poole's exposition) not taken; the notes still present both as the archive's attributions, and the leaf summary is unchanged.

## Changed IDs and neighbours

- **Decks:** L09 S06, S19, S32; L10 S08, S11, S12, S24a, S24b, S31, S32, S34, S36a, S36b, S38, S39 (S24a/b, S34, S36a/b, S39 through the shared `.v10-key`/`.v10-tag` classes).
- **Notes:** L09 S06, S08, S19, S32; L10 S12, S14, S31, S38; P10 S02.
- **Rendered (`-r 60`, print):** L09 p6, p19, p32; L10 p8, p11, p12, p24, p25, p33, p34, p36, p38, p39, p41, p42. All clean.
- **Neighbours:** every edit stays inside its slide, and no deck slide moved a line (section starts match r1 + 1 under the new convention), so adjacent slides are byte-identical. The live footer probe covers all slides of both lecture decks (L09 36, L10 43): 0 overlaps.

## Checks (at `fdb61a2`)

- **Numbers.** From the folder, each script prints ALL CHECKS PASSED: `check-bounds.py`, `check-infonce-clip.py`, `check-problems09.py` (SVGs unchanged in git), `check-problems10.py`.
- **Lint.** `lint-deck.py`: ok on all 8 files. `outline-lint.py`: 0 stale/missing, 7 pre-existing warnings.
- **Structure.** L09 36/36 = 90.0, L10 43/43 = 90.0, P09 24/24 = 40.0, P10 20/20 = 40.0; order, counters, `<h2>` numbers, elapsed times and `data-slide-id` all hold, no duplicates.
- **Budget** script: no violations.
- **Notes (415 px).** `display-width` too wide = 0 and `note-narrow` 0 unclipped overflows in all four notes.
