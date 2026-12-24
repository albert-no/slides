# Round 1 review — revise

- Job: `2026-12-23-privacy-w04-w06`
- Reviewed commit: `edaabc5825eaf4c8ed56e25b6b80fb56daa5b914`
- Baseline: `5fa47e3e8c402327f2b0d04dc401c18a4d73242d`
- ID-only commit: `7dfcf89eb2c4f0976aa4221dc53b813362757cbe`
- Verdict: **revise**, round1 of3. F01–F10 block; F11 is nonblocking.
- Scope: six W4–W6 main decks and six paired notes, local checks and scoped outlines. Later folders remain held. No child PR or parent integration yet.

## What matters
1. Correct the RDP teaching checks and certified numeric budgets (F01–F02). Both expose imprecision in my plan, now corrected in **plan-v2.md**, not a failure to follow that plan.
2. Fix KL direction and the false characterization of the archived HW3 cross-term step (F03–F04). Keep the helpful expanded algebra; it is an elaboration of a valid source step.
3. Restore necessary mathematical premises and canonical spacing, and repair one clipped figure (F05–F10).

Keep the selected proof depth and the supervised-learning→gradient→clipping→accounting ladder. The explicit adjacency switch, public normalizer, sampler assumptions, and release-boundary examples are particularly good. **246 pages is accepted** against the220-page target: the splits are useful, notes match, and all120/60-minute budgets remain intact. More necessary splits may divide existing time, not increase it.

## Request coverage
“Done” means done for this child scope, not completion of the14-week parent.

| Request | Status at reviewed commit |
|---|---|
| C01 | Partial parent; W4–W6 structure built, corrections below pending. |
| C02 | Done for W4–W6:120+60 each,540min total; other weeks remain parent work. |
| C03 | Selected concepts/examples/main proofs present; factual acceptance pending F01–F09. |
| C04 | Historical HW2Q3, M25Q2/HW1Q4, HW3Q4 sessions present,60min each; F04 corrects provenance. |
| C05 | Done: W4 problems reuse earlier pure-DP tools with recall. |
| C06 | Done: omitted branches remain archival rather than being taught shallowly. |
| C07 | Done in scope/depth: selected Gaussian/RDP proofs retained; no new survey branch. |
| C08 | Done for this folder's private-training application; recent-topic portion remains held. |
| C09 | Already accepted in folder1; archive unchanged here. |
| C10 | Done: no active diffusion content. |
| C11 | Approved14-week map preserved and refreshed. |
| C12 | Stepwise splits done; spacing compliance still pending F10. |
| C13 | Done: records, prediction, loss, gradient, SGD and neural-vector context precede DP-SGD. |
| C14 | Emphasis/cards/diagrams generally good; do not gain space by the compression in F10. |
| C15 | Later LiRA/calibration scope unchanged; not built in this child. |
| C16 | Earlier watermarking position unchanged; later folder held. |
| C17 | W14 recent-agent scope unchanged; later folder held. |
| C18 | Approved curriculum respected; v2 below corrects facts, not curriculum. |
| C19 | Done so far: only folder2 active after verified folder1 integration. |
| C20 | Folder2 commits pushed; review/integration acceptance still pending. |
| C21 | No actual session limit detected; no five-hour timer required. |
| C22 | Commit checkpoints reported to Albert, including68f23d9/7862fec/e1af30b/edaabc5 at this handoff. |

## Blocking findings
All pages are one-based at the reviewed SHA; HTML line numbers refer to that same immutable tree. Apply each correction to its paired note, any affected outline description, and relevant check expectations. Do not edit historical source files or frozen work-r1; describe corrected interpretations in work-r2.

### F01 — Specify the target order in the mixed-order check
- **Type:** fact; **blocking:** yes; **planner correction**, E18 / plan-v2.
- **Where:** `courses/privacy/lectures/02-private-learning/w05-renyi-accounting.html`, S48a/p52, lines907–919; S14/p15, lines376–388. Paired `w05-renyi-accounting-note.html`, S14/p15 line243 and S48a/p52 line743. Also `courses/privacy/lectures/02-private-learning/w06-dp-sgd-note.html`, S33/p38, common-order explanation around line529.
- **Current:** “is r1(2)+r2(10) an RDP bound?” → “No”; notes say the sum “has no meaning” or mixed-order addition is invalid.
- **Fix:** ask **“Does r1(2)+r2(10) certify order-10 RDP?”** Answer **“Not from these bounds; order10 needs r1(10)+r2(10).”** Replace the blanket prohibitions with target-order language throughout. Notes may briefly explain that monotonicity permits using the order10 bound at order2 before common-order composition. No monotonicity proof/unit is requested.
- **Why:** the displayed sum does certify order2 under the composition hypotheses; the unqualified negative answer is false. Mironov v3 Appendix Prop9 and Prop1 support the distinction. My original P3 S14/S48 wording caused this and is superseded.

### F02 — Do not round a certified epsilon downward
- **Type:** fact; **blocking:** yes; **planner correction**, E19 / plan-v2.
- **Where:** `courses/privacy/lectures/02-private-learning/w05-renyi-accounting.html`, S46b/p50 lines874–886, and paired note S46b/p50 around line712. `courses/privacy/lectures/02-private-learning/w06-dp-sgd-note.html`, S36/p42 around line582. Check related rounded tables/plot labels in W5 S44/p46, S46a/p49 and W6 S36/p42 for consistent approximation labels.
- **Current:** reported certified pairs `(2.529, 10^-5)` and `(2.524, 10^-5)`; W6 note asserts the first pair.
- **Fix:** exact bounds are2.5292139405522477 and2.5242629560940406. Use the exact expressions with approximate display values, or report upward-rounded certified pairs **(2.530,10^-5)** and **(2.525,10^-5)**. Approximate plot/table values may remain if explicitly distinguished from the certified pair. Extend the local numerical check to verify reported decimal epsilon is not below the computed bound.
- **Why:** “sufficient” does not license downward rounding. This does not claim the mechanism actually fails at the smaller values; this proof does not certify them. My P3 S46 was imprecise and is corrected.

### F03 — Reversing KL changes both the law and the log ratio
- **Type:** fact; **blocking:** yes; E20.
- **Where:** `courses/privacy/lectures/02-private-learning/w06-problems.html`, S21/p26 line425; `courses/privacy/lectures/02-private-learning/w06-problems-note.html`, S07/p8 (likely-mistakes paragraph) and S21/p26 line340.
- **Current:** averaging the displayed log(p/q) under Q “computes KL(Q||P).”
- **Fix:** main wording **“Reverse KL swaps both the law and the ratio.”** In notes explicitly give `E_Q[ln(p/q)] = -KL(Q||P)` and `KL(Q||P)=E_Q[ln(q/p)]`. Keep the correctly computed reverse-Gaussian example.
- **Why:** changing only the averaging distribution leaves the wrong sign.

### F04 — The archived cross-term expectation step is valid
- **Type:** fact; **blocking:** yes; E17 corrects planner ambiguity in E13.
- **Where:** `courses/privacy/lectures/02-private-learning/w06-problems.html`, S12/p13 lines240–249, and recap S21/p26 citation. `courses/privacy/lectures/02-private-learning/w06-problems-note.html`, S08/p9 line148, S12/p13 lines189–205, S14/p15 explanation and S21/p26 source paragraph. `courses/privacy/lectures/02-private-learning/OUTLINE.md` line112.
- **Current:** “Correction: the archived solution omits it before averaging; keep it”; outline lists S12 as a source correction.
- **Fix:** call S12 an **explicit intermediate expansion/elaboration**, not an archive correction. Example main line: **“Expand pointwise first; the cross term vanishes only after expectation.”** Credit the archive's valid zero-expectation argument in the note. Retain actual correction labels only for the prompt's variance indices (S05) and density normalizer (S10). Update the recap/source/outline descriptions accordingly.
- **Why:** `courses/privacy/exam/hw3.tex` line251 explicitly states E[X−mu0]=0; lines254–255 remove the cross term inside an expectation, correctly. The source never asserts pointwise equality without the term. The added teaching detail is useful, but its provenance must be accurate.

### F05 — Put the change-of-measure premise on the slide
- **Type:** fact / unmet request for rigorous statements; **blocking:** yes; E20.
- **Where:** `courses/privacy/lectures/02-private-learning/w05-renyi-accounting.html`, S11/p12 lines340–350; paired `w05-renyi-accounting-note.html`, S11/p12 lines194–205.
- **Current:** integrates the pointwise identity into a Q-expectation without requiring P≪Q; the preceding definition explicitly allows q=0<p. Note's “in that case … +infinity” conflates the two cases.
- **Fix:** state **P≪Q** (briefly explain: Q-zero events are also P-zero) for the Q-expectation identity on main, or explicitly restrict this calculation to common positive support. In the note distinguish: with P≪Q the identity holds, possibly with infinite moment; if P has mass on a Q-null set, divergence and the P-moment are infinite and the Q-expectation does not recover that mass. Finite RDP hypotheses ensure the required premise in the later composition proof.
- **Why:** equality on the shared positive-density set alone does not justify equality of integrals over all outputs.

### F06 — Qualify the reveal-coin generalization and leak interpretation
- **Type:** fact; **blocking:** yes; E20.
- **Where:** `courses/privacy/lectures/02-private-learning/w05-problems-note.html`, S22/p23 line312, S23/p24 line326, S26/p27 line364; the corresponding main S22/p23 and S23/p24 identify the coin setup.
- **Current:** privacy proof holds for “any joint law”; “delta is the chance of a leak” fits neither example.
- **Fix:** dependent coins are allowed only with **one common data-independent joint law for all datasets, with each marginal reveal probability delta**. State data-independent coins in the main setup and the full qualification in notes. Replace “fits neither” with: **“There is no universal leak-probability interpretation: in (a), any/all reveal has probability delta; in independent (b), any reveal has probability 1−(1−delta)^n.”** Keep the valid independence-labelled0.634 calculation.
- **Why:** shared coins must give correct marginals for both neighboring mechanisms; data-dependent correlations can invalidate that coupling. In the whole-dataset example a leak really does occur with probability delta.

### F07 — Complete the Laplace recall's parameter range
- **Type:** fact; **blocking:** yes; E20.
- **Where:** `courses/privacy/lectures/02-private-learning/w04-problems.html`, S03a/p3 lines112–124; paired `w04-problems-note.html`, S03a/article3 lines58–70.
- **Current:** only Delta<infinity is assumed before Lap(Delta/epsilon) and its density are displayed.
- **Fix:** state **epsilon>0 and0<Delta<infinity** for this nondegenerate density formula. Briefly handle Delta=0 as a noiseless release in the note (or a short main qualifier if space permits).
- **Why:** division by zero and a zero-scale density are not defined by the displayed expression. This is a recall qualification, not additional course depth.

### F08 — Keep both Gaussian contours inside the figure
- **Type:** design rule; **blocking:** yes; placement **[judgment]**.
- **Where:** `courses/privacy/lectures/02-private-learning/w04-approximate-dp.html`, S26/p28 lines570–594, “Only the Shift Matters.”
- **Current:** the upper cloud's outer circle extends above the SVG viewBox; the lower cloud's outer stroke touches/clips the bottom. This is visible in the rendered page, not merely a bounding-box warning.
- **Fix:** reposition/reframe the equal-radius clouds so both full outer contours and their strokes are visible, keeping readable labels and the displacement arrow. Preserve the same spherical-shape argument; do not shrink text.
- **Why:** cropped contours visually undermine the claim that the distributions have the same spherical shape.

### F09 — Correct the norm-comparison note
- **Type:** fact; **blocking:** yes.
- **Where:** `courses/privacy/lectures/02-private-learning/w04-approximate-dp-note.html`, S23/article25 line369.
- **Current:** after Delta2≤Delta1≤sqrt(d)Delta2, “both ends are attained by the same change.”
- **Fix:** say **“The count-vector example attains Delta1=d and Delta2=sqrt(d), hence the upper comparison Delta1=sqrt(d)Delta2 is tight.”** Do not claim both comparison equalities hold for that change when d>1.
- **Why:** for a nonzero change in dimension d>1, the two displayed inequalities cannot both be equalities.

### F10 — Restore canonical prose rhythm; scope math rescue narrowly
- **Type:** design rule; **blocking:** yes; compliant layout/splits **[judgment]**.
- **Authority:** DESIGN_SYSTEM §1 Priority2 forbids compressing prose margins/padding/line-height; §5 permits math-block margin rescue only on affected slides, not as a deck-wide default. Native paragraph margins start at zero: the added positive p margins are **not** being flagged.
- **Where / current overrides and affected IDs:**
  1. `courses/privacy/lectures/02-private-learning/w04-approximate-dp.html`, lines39–40,69: reduced card/recall padding and heading gap. S04/p4, S07/p8, S12/p14, S13/p15, S14/p16, S25/p27, S34a/p36, S46a/p50, S46b/p51.
  2. `courses/privacy/lectures/02-private-learning/w04-problems.html`, lines24,27,43–52: reduced question/recall/grid-card padding and heading gaps. S03a/p3, S05/p7, S06/p8, S09/p11, S11/p13, S12/p14, S17/p19, S18/p20, S22/p24, S24/p26.
  3. `courses/privacy/lectures/02-private-learning/w05-renyi-accounting.html`, lines38–42 and75–76: reduced card/recall rhythm, plus `.w5l-deck .math-block .katex-display` shrinks display margins across the whole deck. Card pages S04a/p4, S04b/p5, S10/p11, S13/p14, S16/p17, S25a/p26, S27/p29, S31/p33, S34/p36, S35/p37; the math rule affects every display-math page.
  4. `courses/privacy/lectures/02-private-learning/w05-problems.html`, lines24,27,43–44: reduced question/recall/recap-card rhythm. S03a/p3, S05/p6, S11/p12, S15/p16, S21/p22, S22/p23, S27/p28.
  5. `courses/privacy/lectures/02-private-learning/w06-dp-sgd.html`, lines44–45,76,83: reduced card/recall rhythm and algorithm prose line-height. Cards on S06/p6, S16/p16, S24a/p24, S29a/p31, S29b/p32, S30/p34, S31/p35, S32a/p36, S34a/p39, S45/p51, S48a/p55, S48b/p56; algorithm S26a/p27.
  6. `courses/privacy/lectures/02-private-learning/w06-problems.html`, lines26–27,46–47: reduced card/recap-card rhythm. S03a/p3, S03b/p4, S05/p6, S10/p11, S21/p26.
- **Fix:** remove the reduced vertical card/heading/prose-line-height overrides and restore canonical spacing for those prose-bearing components. Remove the deck-wide KaTeX margin reduction; where math chrome alone genuinely causes a problem, use a narrowly scoped rescue allowed by §5 and report the affected IDs. If restoring spacing makes a page crowded, restructure/split it at the same type size and teaching-time allocation. Do not edit reference/ or shared scripts. Re-render every page affected by the style changes and its neighbors, report new IDs and updated counts.
- **Why:** clean overflow checks are not sufficient if space was obtained by a prohibited compression. Albert explicitly requested more friendly steps instead of compression.

## Nonblocking finding

### F11 — Repair a few source and speaker-navigation locators
- **Type:** fact; **blocking:** no. Small navigation errors; the cited papers/results remain identifiable. Fixing while touching these files is preferred.
- `courses/privacy/lectures/02-private-learning/w05-renyi-accounting.html`, S13/p14 line372, and paired note S13/p14 line234: Mironov “§IV (Definition)” → **“§III, Definition4”**.
- `courses/privacy/lectures/02-private-learning/w06-dp-sgd.html`, S29b/p32 line669, and paired note S29b/p32 around line451: Mironov “§IV (Gaussian mechanism)” → **“§VI, Proposition7 and Corollary3”**.
- `courses/privacy/lectures/02-private-learning/w05-renyi-accounting-note.html`: S01/p1 line46 “slide32” → S31/p33 (post-processing); S04b/p5 line98 “slide40” → S37/p39 (event/tail step); S05/p6 line113 “slide28” → S27/p29 (composition theorem); S14/p15 line243 “slides29–31” → S28–S30/pp30–32 (composition proof). Prefer stable ID plus current page when useful.
- Reason: the note should take the instructor to the actual source/proof step. E21 records the verified primary locators.

## Independent verification and limits
- Read all six main decks and all246 note articles from the exact archived commit, with historical statements/solutions and source caveats checked against the source files/primary papers. Midterm PDF page2 was actually reopened. No reliance on a moving main or uncommitted worktree.
- Independently ran all six local numerical check scripts: pass. Linted all12 HTML files: clean. Main/note IDs are unique, ordered and paired; the ID commit is attribute-only.
- Counts52/27/54/29/57/27 =246 main and246 paired notes. All section budgets and120/60 totals preserved.
- Independently rendered all246 main pages at1280×720 and inspected every contact-sheet page, with focused full-page checks. PDFs have the expected six page counts. Browser checks found no outer content/footer bbox overflow or KaTeX errors; F08 is internal SVG clipping and illustrates why those checks are not sufficient.
- All246 note articles tested at430px viewport: document width415, no article overflow or horizontal math scrolling, no KaTeX errors. Narrow-note screenshots sampled in every deck; not claiming every note was individually screenshot-inspected.
- Scoped root/privacy/lecture/leaf outline checks and counts are consistent. The full-repo outline run sees one stale absolute pointer in unrelated trustworthy-ai OUTLINE line333 plus seven existing ambiguous-basename warnings; that external script path is absent in this reviewer container. Not a regression in this child, not permission for cleanup.
- Baseline→review diff stays within the new folder, scoped outlines and child log. No archive, exam, first-folder teaching/F09, reference or shared-script changes.
- Builder-listed citation orphans, flush card boundaries, W5 flow wraps and minor label placement are not additional blockers here. Reassess readability after F10 without sacrificing facts/type.

## Plan decisions and next work order
- **plan-v2.md is the new complete plan.** It owns corrections F01–F02, clarifies F04–F07, and keeps all approved scope/section budgets. Requests C01–C22 unchanged; evidence E17–E21 appended. Frozen v1/work-r1 remain unchanged.
- Accept the246-page expansion, notation lambda=ln(1/delta), extra Gaussian recall, W4 main counterexample, check-script naming, coupling proof route and explicit independent-coin reading subject to F06. Accept W6's release-decision variants; they test the same covered principles. No new curriculum approval is needed for these factual corrections.
- Preserve stable existing IDs; any splits add suffix IDs with matching note articles. Keep historical exam wording/provenance separate from newly selected examples and expanded solutions. Refresh only affected authorized outlines/checks.
- Return **work-r2.md at an exact pushed SHA**, with F01–F11 dispositions, changed-page/neighbor render coverage (including style-wide effects), ID/page/count mapping, timing checks and every new commit/purpose. If disagreeing on a blocker, explain with evidence rather than silently complying.
- Child returns to in-work, round1/3; parent remains1/6 folders accepted. Folders3–6, parent integration, PR/merge and first-folder F09 remain held. No actual limit detected and no recovery timer set.
