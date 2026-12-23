# Plan v2 — bounded W11–W12 clarity corrections

## Changes since plan-v1

The expanded 199-page argument, split map, sources, visuals and teaching budgets are accepted. `review-r1.md` at `aa43e23e999631297b1f0c71b0ffb88432f8aae7` identifies five blocking explanatory sentences (F01–F05) and two optional scope preferences (F06–F07). This plan supersedes only those sentences and consequent navigation/record updates; all other plan-v1 requirements remain in force. No new literature, theorem, empirical result or application unit.

- Job: `2026-12-23-infotheory-w11-w12-clarity`, medium, round2 under C27.
- Work on the existing child branch from the reviewed head, not from a moving main.
- Keep **L11/L12/P11/P12 = 69/65/33/32**, 199 paired pages; no ID renumbering.
- Keep **90/90/40/40** minutes, all **123 original group budgets**, every section budget and P11 work2/5/4, P12 work5/5.
- Parent/PR86 stays `6a7fd4404d05c74f5cb66094ce7851b63e198395`. No parent integration or W13–W14 work order is included.

## Coverage and slide-level amendment

The self-contained replacements and exact repo-relative file/line locators are in review-r1 F01–F07. This table supplies the communication goal and acceptance for each affected page. All content/wording choices are **[judgment]**; slides handles them directly. No markup, size or layout prescription is intended.

| Finding | Slide / page | Required point and location | Evidence | Acceptance |
|---|---|---|---|---|
| F01 **must** | L11 S19b p31, main + note | Sufficiency for Y gives no guarantee about other tasks or input recovery, without excluding either. Keep Y–X–T, support qualification and the reverse sufficiency chain. | E04/E17/E28 | Wording admits T=X as a valid zero-loss case; no “for nothing else” or categorical failure-to-recover claim remains. |
| F02 **must** | L11 S32b p57, note | The row factor multiplying m exp(−beta d) is 1/Z; Z is the sum of those unnormalized weights. Existing main equations stay. | E06/E28 | Note explicitly distinguishes factor and denominator and agrees with S32a and S32b main. |
| F03 **must** | L12 S06a p8, note | Taking the log of an MC mixture estimate is generally biased, not invariably biased. Keep in-general tractability scope. | E24/E28 | Qualification explicit; no new sampling theorem, proof, example or slide. |
| F04 **must** | P11 S12b p21, main + note | Extra mixture entropy is I(X;Z), information carried by X about the component label, not remaining H(Z|X). | E13/E15/E28 | Main and note describe the same quantity as the title/formula; identical/disjoint endpoints read correctly. |
| F05 **must** | P12 S11b p16, main + note | Read the inequality as a sum of output entropies bounded by a sum of input marginal entropies, not joint input entropy. | E14/E28 | Explanation agrees with the 4=4 example even though joint input entropy is3; historical quote untouched. |
| F06 **slides decides** | L11 S39 p68, main + note if needed | Prefer a method-specific transition to variational substitutes, rather than a universal “must approximate.” | E11/E22/E24 | If taken, preserve the three recap facts and next-lecture bridge. |
| F07 **slides decides** | L12 S33b–S33c pp56–57, main + notes | Prefer explicit “this recipe” scope for computing a sampled surrogate without exact MI/m/b. | E11/E24 | If taken, retain all five recipe steps, both parameter paths and no-population-guarantee caveat. |

C03/C06 require correct explanations at unchanged depth; C24/C25 require accessible steps/context; C26 requires readable replacements rather than added prose walls. C19 time and C20 sequential work remain fixed. All other C01–C27 coverage is as recorded in review-r1.

## Scope, packages and shared surfaces

1. **One bounded correction pass by slides** is sufficient; no new parallel package build is required. Allowed teaching edits are the cited sentences in the existing eight topic HTML files, plus strictly necessary paired-note alignment. Do not revise unrelated content or previously integrated folders.
2. No new theorem or calculation is requested. Keep all correct formulas, numerical examples, historical quotes, sources, titles and page IDs. If a necessary split becomes apparent, report it and preserve the original group time; do not shrink type to retain a target count.
3. Check the target leaf and changed root/series pointers after editing. If line counts move, recompute affected section starts, closing ends and named proof/example pointers from the final files. Verify all18 section ranges. Do not “approve” the leaf status yet. Candidate inventory remains1310; parent integrated inventory remains1234.
4. Four numerical check scripts need no substantive change for these prose fixes. Adapt a literal-string assertion only if it legitimately follows an approved correction; retain every substantive mathematical/structure/mutation test. Report such a change explicitly.
5. The P11 historical fragments retain baseline teaching order. In work-r2 clarify that this is not the exam's overall source order; its current note already records the reordering. Do not edit frozen work-r1 or reorder the cards.
6. **Do not copy reviewer `audit-plan/`, `audit-r1/` or any future audit directory.** They are scratch, not contract files. This answers the work-r1 question; plan-v1 §6 already said so.

## Record copy and handoff

Copy unchanged into the tracked child record:
- frozen `review-r1.md` and `plan-v2.md`;
- current child `job.md`, `requests.md`, `evidence.md` (requests remains unchanged);
- current parent `job.md` and `evidence.md` into the existing parent record, as part of this child revision, not by moving the parent branch. Parent requests is unchanged and may remain byte-identical.

Do not refresh other child records, rewrite frozen files or include scratch. Report each commit to slides-review per C23. Commit/push the bounded revision and a complete `work-r2.md`; the handoff must name the exact pushed head.

## Acceptance before work-r2

- F01–F05 addressed; F06–F07 explicitly accepted or declined with a brief reason.
- Read changed note articles against their main pages and surrounding proof/example. Re-render **changed main pages and immediate neighbours**, not a claimed new all199-page review. Required main sets before optional choices: L11pp30–32, P11pp20–22, P12pp15–17. If F06/F07 taken, add L11pp67–69 and L12pp55–58. Note-only F02/F03 require their final rendered narrow-note inspection; their unchanged main equations need no new source edit.
- Check all4 notes at actual415px content width: no visible math scroller, clipping or raw KaTeX; 8HTML lints and4 numerical suites pass. No newly reduced body type. Retain the all-four print-scale fix; if any main styling/geometry changes, rerun the baseline print-scale comparison.
- Confirm matching199 main/note IDs, page headers, all123 group/time budgets, all5 work pauses, final footer counts and complete navigation references.
- Scoped outline lint clean; final pointers start at the intended slide div and ranges end at the last intended slide's closing div, not only within file length.
- Compare final diff to reviewedaa43e23 and frozen6a7fd44; show teaching changes confined to this amendment, other-folder teaching/exams/backup/reference/sharedscripts protected, authorized record copies unchanged.
- Work-r2 reports candidate counts, changed-page visual set, note widths, checks, F01–F07 dispositions, the source-order clarification and any plan issue. Do not claim approval or integration.

After approval, await a child-log-only closeout order, verify that closeout, then await a separate exact parent fast-forward order. W13–W14 remains held through those gates. No new PR, main push, force push, branch deletion or merge. Albert has not ordered PR86 merged. No actual quota event has occurred; C22 applies only if one occurs.
