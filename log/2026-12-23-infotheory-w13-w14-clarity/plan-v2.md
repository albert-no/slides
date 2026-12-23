# Plan v2 — W13–W14 clarity corrections

## Changes from plan-v1

- Respond to exact work-r1 `9f4839e311203f3513e239e0e33772c80f154d1e` and review-r1 F01–F07; F08 optional. The original argument, source set, depths, historical problems and time budgets remain.
- Remove only redundant main narration from three table pages, recover the Gaussian proof as a chain, substantiate the tractable exception with our existing scalar oracle, supply a dedicated diffusion citation and finish the fixed-noising caveat's visual hierarchy.
- Resolve both work-r1 plan issues: existing E08/E17 supplies the linear-Gaussian example (E27); “cropped” and “unedited” are compatible. No new literature or figure asset.
- This version overrides only the rows below and related note/outline wording. All other plan-v1 requirements and its 215-page target map remain. Albert C27 authorizes this additional bounded review round.

## Scope and coverage

Baseline stays `ce7bf424fe89c3b5d9e6db78419f43b7d994fc8e`; revision starts from pushed9f4839e on `2026-12-23-infotheory-w13-w14-clarity`. Parent/PR86 stays ce7bf42 throughout review. No new branch/PR is needed.

| Comment | Reviewed location | Required correction | Package |
|---|---|---|---|
| C03, C24 | L14 S08c p14 | F04: show the completed proof chain, not a second outline | P2 |
| C24, C26 | L13 S07a p10; P13 S07a2 p10, S19a p30 | F01–F03: <=5 body elements, counting every table row | P1/P3 |
| C06, C07, C25 | L13 S06b p9 note | F05: qualified tractability plus existing oracle evidence | P1 |
| C03, C14 | L14 S33a p61 | F06: dedicated citation; retain supplied-result scope | P2 |
| C26 | L14 S39b p75 | F07: meaningful Training/Information/Model-fit/Scope hierarchy | P2 |
| C28 | Parent housekeeping; L14 provenance | No teaching expansion; active refs retained until approved integration. F08 record preference optional | Integrator |

C01–C28 full disposition is review-r1's coverage table. Counts L13/L14/P13/P14=63/77/38/37; all132 baseline group budgets, 90/90/40/40 totals and four work pauses stay. Diffusion stays20minutes. No new source, depth, assessment or deadline.

## Slide-level corrections

All items marked **must** are [judgment] for slides to handle directly. Review-r1 supplies exact repo-relative paths/lines and current→new text. No new layout/CSS prescription is imposed.

### P1 — L13

1. **S06b, p9 — must; 1.25min unchanged.** Point/title remain: marginal likelihood and posterior share a generally intractable normalizer. Main caveat stays. Replace the note's no-closed-form⇒impossible-evaluation implication with general intractability; replace plan-as-evidence with E08's scalar linear-Gaussian case (L14S24a–c pp44–46). Source §2.1's exact heading “Problem scenario,” numbered “Intractability” item, PDFp2. Evidence E02/E08/E17/E20/E27. Acceptance: no universal impossibility/cheap-finite-sum claim, no new derivation on main, current locator and correct variances in note.
2. **S07a, p10 — must; 1.5min unchanged.** Title “Start with Two Latent States”; preserve binary variables, fair prior, decoder table and each decoder law's normalization. Keep “tractable by design” in the note only. Evidence E04. Acceptance: five body elements counting the table header; main mathematical setup intact.

### P2 — L14

3. **S08c, p14 — must; 0.75min unchanged.** Existing title may stay. Point: the four proof ingredients recover the Gaussian formula and its equality case. Show one unified chain from the sum of coordinate log-density expectations to `(1/2)sum(mu²+sigma²−1−ln sigma²)` to nonnegativity, with short labels for factorization/moments/log inequality. State exact zero conditions. Evidence E06/E27; DESIGN_SYSTEM§5. Notes walk this actual chain and identify coordinate laws. Acceptance: no repeated four-bullet outline; formula visible; at most three visual equation lines and native type; all assumptions inherited from the declared Gaussian choices.
4. **S33a, p61 — must; 1.25min unchanged.** Title/conditional formula stay. Body keeps t>=2; move author attribution from its body parenthesis to one dedicated citation line with Ho/Jain/Abbeel, title, NeurIPS2020, Eqs6–7. Evidence E09/E10/E18/E20. Note retains arXivv2/full locator. Acceptance: citation readable and separate, no body/footer collision, positive variance/equal-model-variance choice retained, no new conditional-Gaussian proof.
5. **S39b, p75 — must; 1.25min unchanged.** Title “Fixed Noising Is Not a Quality Guarantee.” Distinguish Training / Information / Model fit / Scope using meaningful emphasis or grouping. Use the four short propositions in F07; information wording follows the existing note's “heavy noising can leave little information” scope, not an exact-zero threshold claim. Evidence E09/E10/E22/E27. Acceptance: no block of four undifferentiated plain black lines; no performance guarantee or extra theoretical unit. Keep main/note aligned.
6. **S28b, p53 — prefer, F08 only.** Main figure/cite need not change. Update PROVENANCE-P2.md's quoted Use citation to the current venue/crop/external-key wording. Preserve unchanged-image Treatment and capture command. Evidence E09/E18/E20. Acceptance: record describes the existing file; PNG unchanged. Slides may decline with reason.

### P3 — P13

7. **S07a2, p10 — must; 0.5min unchanged.** Title and complete modulo3 table stay; retain one Point reading cue and keep the redundant v=1 worked reading in the note only. Evidence E12. Acceptance: table header+three data rows+Point =5; fixed-v permutation visible, no values/qualifiers dropped.
8. **S19a, p30 — must; 1min unchanged.** Existing title and all four choice/purpose rows stay. Backward-construction narration goes to the note only; S19b still defines U. Evidence E12. Acceptance: header+fourrows =5; independence, maximal entropy and distortion feasibility all visible.

### P4 — P14

No teaching correction. Preserve the exact reviewed main/note content and all historical quotes, source order, 3+5-minute work pauses, negative KL signs, whole-tail model and joint outer averages. Shared pointer changes only if an actual affected reference requires them.

## Files and shared surfaces

- P1 may edit only L13 main/note; P2 only L14 main/note and optional `figures/PROVENANCE-P2.md`; P3 only P13 main/note. All are under `courses/infotheory/lectures/06-vae-diffusion/`. No new figure, source or numerical suite.
- Integrator recomputes changed line pointers in target leaf and any affected series/root outline entries. Keep semantic slide-div starts/closing-div ends, current page map and existing “in review” status. Earlier teaching, W11leaf, exams, backup, reference/shared scripts and PNGs remain untouched. Preserve all checks; a strictly necessary changed-locator check adjustment must be reported and must not weaken assertions.
- Copy frozen review-r1/plan-v2 plus current child job/requests/evidence and parent job/evidence unchanged with the normal revision/work-r2 push. No parent commit/advance, no other child record refresh. Requests are unchanged. Never copy reviewer audit directories.
- Parent plan-v8 cleanup remains unchanged: completed named refs already absent; retain bundle and five active refs until independently verified approved integration. This revision does not authorize deleting active work or merging PR86.

## Acceptance and work-r2

1. Report each F01–F08 disposition, exact content/report SHAs, any plan issue and any unexpected split. Target215/counts/minutes remain; do not hide an unworkable fit by changing teaching time.
2. Rerun four numerical suites, eight HTML lints, scoped outline-lint, all main/note pairing/timing/group/work-pause checks and protected diff. Verify affected outline ranges/pointers against final files.
3. Visually inspect changed main slides and neighbours; read changed note passages and their references. Check all four main decks' live/footer/citation geometry, actual415px note content widths, and baseline print scale on all four. Do not report another all215-page read unless actually performed.
4. No font shrink, prose-spacing rescue, stale locator or weakened check. Proof recap, table-budget and C26 fixes need visual/semantic inspection beyond lint.
5. Send exact pushed work-r2. Approval then child-log-only closeout, its verification, separately ordered parent fast-forward, active-ref cleanup under C28 and final cumulative clarity audit remain future gates. No merge order or actual quota event exists.
