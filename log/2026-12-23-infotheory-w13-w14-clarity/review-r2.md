# Review r2 — W13–W14 clarity

- **Reviewed commit:** `f2ec56fda5912fef6b2d5b56fcfd42427ea6defa` (pushed work-r2), content `28bfdc6`.
- **Previous reviewed commit:** `9f4839e311203f3513e239e0e33772c80f154d1e`; original baseline remains `ce7bf424fe89c3b5d9e6db78419f43b7d994fc8e`.
- **Verdict: revise.** Only two residual corrections: F04's recap notation/presentation and F05's accidentally retained sentence prefix. F01–F03 and F06–F08 are closed. No new mathematical issue or new scope.
- **Continuation:** plan-v3 releases these two local fixes under C27. Parent/PR86 stays ce7bf42, open/unmerged. Do not integrate or delete the active branches yet.

## What matters

1. The three table pages now meet the five-element budget, the fixed-noising caveat has meaningful hierarchy, and the supplied conditional has a proper citation. Keep these changes.
2. The Gaussian recap's chain is now mathematically correct, but its reasons still sit in a separate right-hand column instead of on the relations as DESIGN_SYSTEM §5 requires. Its new setup line also introduces the §1 math-comma-math pattern.
3. The tractability evidence is resolved, but the note's Message retained the old opening clause before the replacement sentence. The report's claimed replacement is not the actual complete sentence.

## Findings and dispositions

| ID | Slide / page | Type | Blocking | Disposition |
|---|---|---|---|---|
| F01 | L13 S07a p10 | design rule | no | Closed: intro + 3 table rows + normalization =5; removed narration remains in note. |
| F02 | P13 S07a2 p10 | design rule | no | Closed: Point + 4 rows =5; explicit v=1 reading retained in note. |
| F03 | P13 S19a p30 | design rule | no | Closed: 5 table rows; all independent-error, feasibility and maximum-entropy conditions remain. |
| F04 | L14 S08c p14 | design rule | **yes** | Mathematical chain/equality case fixed; finish relation labels and setup-line syntax below. |
| F05 | L13 S06b p9 note | unmet request (residual F05 edit) | **yes** | Evidence, scope and locator fixed; replacement left a duplicate opening clause below. |
| F06 | L14 S33a p61 | design rule | no | Closed: dedicated source line renders on one line, clear of footer; t>=2/equal-variance scope retained. |
| F07 | L14 S39b p75 | unmet request | no | Closed: Training card, Information/Model-fit emphasis and Scope highlight; cautious information wording matches the note. |
| F08 | L14 S28b p53 / provenance | preference | no | Taken/closed: Use entry now matches the existing slide citation; Treatment and PNG unchanged. |

### 1. F04 — Finish the recap's relation labels and coordinate-law lead-in
- **Where:** `courses/infotheory/lectures/06-vae-diffusion/lecture14-gaussian-vae-diffusion.html`, **S08c, p14, L247–252**; paired note **S08c p14, L179**, only if wording must follow an actual change.
- **Type:** design rule. **Blocking: yes.** [judgment]
- **Current:** correct three-line chain, but three reasons occupy a separate right-hand text column. The lead-in places the two distribution formulas directly across a comma.
- **Precise correction:** retain the same three lines and equality condition. Attach short reasons **above the corresponding relation symbols**: for example “split” above the first equality, “densities + moments” above the second, and the log inequality above the final inequality. Remove the separate reason column. This is the §5 recap convention, not a request for more content or smaller type.
- Replace the entire introductory line with **“Coordinate laws: encoder q_j = N(mu_j, sigma_j²) and prior p_j = N(0,1).”** Keep these as two clearly named laws, not formula-comma-formula (DS §1).
- **Reason:** the recap should connect each reason directly to the step it licenses; retain the correct proof rather than redesigning it. Same 0.75 minutes and p14; no extra proof/example or added assumption. Native type and visual check remain mandatory.

### 2. F05 — Replace the whole Message, not only its tail
- **Where:** `courses/infotheory/lectures/06-vae-diffusion/lecture13-variational-inference-note.html`, **S06b, p9, L128**. Main S06b unchanged.
- **Type:** unmet request. **Blocking: yes.** [judgment]
- **Actual current text:** “When the decoder's parameters are a nonlinear network of z, A nonlinear decoder generally makes the marginal likelihood and posterior intractable; this motivates a tractable lower bound.”
- Replace **all text after the Message label in this paragraph**, not just a substring, with **“A nonlinear decoder generally makes the marginal likelihood and posterior intractable; this motivates a tractable lower bound.”**
- **Reason:** the old prefix produces a duplicated, broken sentence and disagrees with work-r2's claimed replacement. The new Scope/Sources paragraphs are correct: keep the finite-sum cost caveat, E08 oracle, current L14 pp44–46 and exact source heading. No new source work is needed.

## Coverage of Albert's comments

| Comments | Result |
|---|---|
| C01, C02, C05, C06, C08, C09, C16, C17, C18 | Inherited course/folder scope preserved; no expansion or archive change. |
| C03 | Existing proofs/examples preserved; F04 is the remaining local proof-recap presentation correction. |
| C04, C15 | Historical problems, quotes and cumulative prerequisites unchanged. |
| C07, C10, C11, C25 | Expanded application context and repeated theory/application pairing retained; F05's evidence issue resolved, one malformed note sentence remains. |
| C12, C13 | Earlier compression/quantization applications untouched. |
| C14, C19 | Diffusion20minutes, totals90/90/40/40, all132 group budgets and four work pauses verified unchanged. |
| C20, C21, C27 | Sequential review respected; bounded round3 permitted by C27. Parent integration still held. |
| C22 | No actual limit event; no recovery pause triggered. |
| C23 | Content28bfdc6/reportf2ec56f pushed/verified and reported to Albert. |
| C24 | 215-page map retained; table fixes complete; local recap correction F04 remains. |
| C26 | Table budgets and four-black-line caveat fixed; no new density/overflow problem. |
| C28 | Completed11remote/41local reference absence remains as verified at r1. Active5 retained; parent/main unchanged. This review does not certify physical bundle integrity or authorize merge. |

## Verification

- Exact child origin/ref f2ec56f verified; ten reviewer record copies byte-identical before living updates. Exact two-commit diff: content28bfdc6 plus report/recordf2ec56f. No extra teaching/style/check changes beyond the authorized eight fixes and associated outline pointers.
- Read the complete r2 main/note/provenance diff. Visually inspected **18 changed/neighbour main pages**: L13pp9–11; L14pp13–15,60–62,74–76; P13pp9–11,29–31. Also inspected L13S06b note at actual415px content width. No full215-page reread claimed; r1 covers unchanged material.
- Four numerical suites and eight HTML lints pass. All215 paired IDs,132 baseline group budgets, section totals90/90/40/40, diffusion20 and work pauses unchanged. Target63/77/38/37; candidatecourse1393=964lecture+429problem,28pairs. Integratedparentstill1310 atce7bf42.
- All four main live1280 geometry/image/KaTeX checks clean. All four notes actual415/scroll415, no visible internal horizontal scroller/errors. Style blocks unchanged; no type reduction. Three corrected table pages independently count5bodyelements.
- Four print page1 sizes/text extents exactly match frozen ce7baseline,960x540; L13/L14yMax439.691583 andP13/P14yMax411.077326. No print shrink.
- Leaf/series outline-lint0stale/0warnings; all66leafpointers,19sectionranges and22root target pointers land on exact slide starts/closing ends. Earlier teaching, P14 main/note, P13 note, numerical suites, exam/backup/PNG/reference/sharedscripts unchanged.
- GitHub REST confirms PR86 still open/unmerged atce7bf424fe89c3b5d9e6db78419f43b7d994fc8e; main0f511326363c1080354ebb4b16b13ce89b329de5 unchanged. PR status can reflect this targeted revision without advancing its head.

## Handoff

Only F04/F05 remain; no other slides need redesign. Copy frozen review-r2 and plan-v3 plus child living files and parent job/evidence with the normal correction/report push. Recompute affected outline pointers only if line positions change. Send exact pushed work-r3. No parent advance, active cleanup or closeout until approval; no merge order exists.
