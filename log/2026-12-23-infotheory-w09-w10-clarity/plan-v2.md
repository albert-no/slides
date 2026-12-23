# Plan v2 — W9–W10 clarity corrections

## Changes since v1
Review of exact **437d9b8ef1953b4506762570d3ecf760e5575527** accepts the expanded narrative, application background and main proof coverage. This version incorporates frozen **review-r1.md**, with five blocking corrections F01–F04,F06 and optional preferences F05,F07. It supersedes only these details of plan-v1. All other slide specifications, evidence, times and scope protections remain in force. The review supplies exact source locators and current→new text; this plan states teaching requirements, not markup.

- Job/branch: `2026-12-23-infotheory-w09-w10-clarity`, medium; continue after reviewed437d9b8. Original baseline remains **15358ea127eab33187975fc9f0b47d0cfd628313**.
- State on release: **in-work**, correction round2; as-needed reviews authorized by C27.
- Expected map stays **L09/L10/P09/P10=65/74/34/32**,205 paired pages. No additional split is required. Counts are targets, not caps; if a better split is necessary, report its ID/page mapping and redistribute only the existing baseline-group time.
- Preserve all123 baseline group sums, all section totals,90/90/40/40minutes, and uninterrupted P09work4+4+5/P10work5+5. No new theory/literature/architecture/benchmark unit.
- Preserve all main proofs, historical question wording, labels/units, source figures, numerical examples and necessary finite/population qualifications. No type reduction, compressed prose rhythm or hidden/clipped overflow.

## Coverage and slide-level amendments
All rows are **must** except F05/F07 (**slides decides**). Keep current titles unless a reported improvement is necessary. Component/layout choices remain with slides under DESIGN_SYSTEM.md.

| Finding / requests | Slide, current page, existing time | Point / required communication | Exhibit and placement | Evidence / acceptance |
|---|---|---|---|---|
| F01 / C03,C24 | L09S06b,p9,1.5min; S13c,p21,1.5min | Distinct fixed indices give a product pair; the checked law has dimensions3×4. | Main exhibits unchanged. Restore literal TeX in the two note source passages; do not replace symbols by accidental control characters. | E03,E05,E24. Inspect actual rendered symbols, not only KaTeX error count. |
| F02 / C24,C26 | L09S25c,p46,1min | Normalize the tilt, expand its KL, apply Gibbs, then attain equality. | Short normalization recall before the unified three-row expand/rearrange/attain chain. Keep J definition and shift/rescale distinction. Note tracks the presentation. | E04,E23. All four logical moves visible, at most three aligned rows and clean native-type render. This supersedes any reading of v1 that demands four aligned recap rows. |
| F03 / C03,C25 | L10S27b,p50,1.5min; S29b2,p56,0.5min | Shared candidates need not give independent losses; linearity does not require independence. | Keep average/expectation equations. Correct S27b main and both named note explanations/messages. No new counterexample slide. | E10,E16,E17,E24. No universal dependence implication; retain fixed finite feature/iid-pair assumptions. |
| F04 / C03 | L10S11a,p18,1.25min | Equal candidate values yield equal index posteriors regardless of whether the shared value agrees with x. | Main example unchanged. Note message uses “even when” for the3/4 illustrative conditional. | E09,E24. Main/message/explanation agree for both common candidate values. |
| F05 / preference,C24 | P09S19b,p30,0.75min | Convert the interior budget, then substitute into the Gaussian rate. | Optionally put the interior regime on its own line, retaining both rate expressions, zero-rate branch and threshold/constant checks. | E12,E15. If taken, at most three aligned rows, no omitted steps or smaller type. |
| F06 / C24,C26 | P09S03b,p4,0.75min | RD minimizes MI over the feasible set; the empty set gives+∞. | Main unchanged. Separate the note's infimum and empty-set convention into short readable units. | E12,E20,DS§9. No visible inner horizontal scroller at actual narrow content width, without clipping or shrinking. |
| F07 / preference | L10S30b,p58,1.75min | The same positive2 and alternatives1,0 give the same denominator in every row and column. | Optional clearer main/note wording; toy scores, probability and symmetric loss unchanged. | E09. State disposition; this alone never triggers another round. |

## Decisions and scope
- Accept work-r1's reported title adjustments, Poole-based historical attribution with its original-paper limitation, and the extra L04 conditional-MI locator. Preserve the verified current prerequisite pointers and all other accepted explanation splits.
- **P1:** target `lecture09-variational-mi.html` and paired note, F01/F02.
- **P2:** target `lecture10-infonce-clip.html` and paired note, F03/F04 and optionalF07.
- **P3:** target `problems09-distortion-transforms.html` and paired note, F06 and optionalF05.
- **P4:** `problems10-mi-information-density` pair is already accepted in this review; no substantive edits requested.
- All stems above are under `courses/infotheory/lectures/04-variational-contrastive/`. Preserve original package boundaries; these are ownership scopes, not a requirement to launch parallel workers for small repairs.
- Integrator recomputes every affected leaf/root/series pointer and any internal note references after edits. Keep status “clarity revision in review,” not approved. Expected course child inventory stays1234=851+383. No further W5status changes needed.
- Local checks may be adjusted only if a justified map/content repair requires it; no weakening of substantive tests. No figure asset, exam/overleaf, backup, other-folder teaching, reference or shared-script edits. Do not clean up unrelated prose or comments.

## Acceptance and handoff
1. Check changed source and note layers against the evidence, then visually inspect changed main slides and neighbours. For note-only changes, inspect the affected rendered article too. F01 needs the intended visible glyphs, not just valid TeX; F02 needs an actual three-row recap, not a wrapper workaround.
2. Recheck all four notes near430px viewport with the scrollbar-adjusted content width. Count actual visible inner scrollers; hidden accessibility MathML spans are not overflows. F06 must have none. No clipping/hiding/type reduction.
3. Rerun four local numerical suites and8HTML lints. Preserve generated SVG bytes. Verify ordered paired IDs, article page headings/counters, individual/group/section times and work pauses. Recompute affected outline ranges and named proof targets semantically, including closing endpoints.
4. Copy frozen review-r1 and plan-v2 unchanged into the child tracked record; refresh current child job/requests/evidence and parent job/evidence with the same normal child record push. Parent requests is unchanged. Do not copy reviewer scratch, images, archives or audit JSON. Do not rewrite frozen plan-v1/work-r1.
5. Commit/push on the existing child branch and report each new SHA with local/pushed status. Deliver exact pushed **work-r2.md**: F01–F07 dispositions, tests and actual rendered inspection, unchanged map/times or explicit deviations, and any plan issue. Correct the prior zero-note-scroller claim in the new report; do not rewrite work-r1.
6. Parent branch/PR86 remains **15358ea127eab33187975fc9f0b47d0cfd628313**. No parent fast-forward, next-folder teaching, new PR, main push, force push, branch deletion or merge is authorized. Approval will be followed by verified child-log-only closeout and a separate exact integration order. C27 allows more rounds if needed; C22 applies only on an actual usage limit, none encountered here.
