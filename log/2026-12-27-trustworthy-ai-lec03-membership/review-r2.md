# Lecture 03 — round 2 review

- **Job:** `2026-12-27-trustworthy-ai-lec03-membership`
- **Exact reviewed head:** `7fa5b2b2d1c284615be129234857a205993412f1`
- **Prior reviewed head:** `aa9537401736860ea358c23f4038d91a5444f6b3`
- **Content revision:** `854b40c5c2d5e6856f661982ddc590d08d8c741c`; governing correction order `plan-v3.md` and `review-r1.md`.
- **Verdict: approved.** No blocking finding remains. Owner finalized the independent reviewer audit after exact source/render/record/boundary checks. This child approval is not authorization to integrate, open a child PR or merge.
- **Round:** 2 of 3. Unchanged material retains round 1 acceptance.

## What matters
1. F01–F06 are resolved. Essential paper-chart keys now use canonical body type; the corrected primary diagram labels are readable at actual presentation scale. Retrieval, selected-study scope, the FPR-conditioned DP ceiling, minimization and pairwise disagreement are consistent across the changed slide/note layers.
2. The reported S50 source question is already answered by **E13**. Its label explicitly says “published definition / our direct application”; no new paper or plan version is needed to justify the scoped inequality.
3. F07's optional regression extension was implemented and passes. F08's parent-only supplement wording correctly retains the Gaussian likelihood ratio. The 57 main / 57 notes / 15 tech structure and 80.0-minute budget remain intact.

## Scope and verification
Review order: Albert's requests, primary-source passages, DESIGN_SYSTEM, then plan-v3 and the work-r2 claims. Only the exact head was extracted into `audit-r2/snapshot/`; no teaching source, tracked record, shared file or git metadata was edited.

- Read the complete correction plan, prior review and exact-head work-r2. The tracked plan-v3 copy has the same SHA256 as the reviewer original (`0f72f440393b6ab737433ff47098ec70244448f930563f3b11e5a9db9c9f5458`).
- Inspected the complete teaching diff. Changes are confined to the three lecture files and the existing lecture checker. No figure assets changed; round 1's inspected crop provenance remains applicable.
- Rendered all 57 main and 15 technical frames at 1280×720 with animations disabled before capture. Individually inspected all **22 changed main frames and 2 changed tech frames** at full presentation size; inspected **15 additional main neighbours and 4 tech neighbours** in rendered contact sheets. Changed-and-neighbour scope totals 37 main / 6 tech. Source-reading keys S36, S59b and tech S08 were all included.
- Measured actual SVG scale and rendered text, not source sizes alone. Changed custom SVGs render at 1:1. Every F01-listed primary label is now at least 25px (body floor 24.8px); all three paper-chart keys use 24.8px / 37.2px line height. The “Reading key (added)” label is now a subordinate tag, not essential explanatory prose. The remaining 6px paragraph gap adds spacing beyond the canonical reset; it is not a reduced canonical paragraph margin.
- Read all six changed note articles, every layer: S56, S59b, S72b, S72d, S64 and S50. Visually inspected each at desktop 1280px and narrow 430px. Actual rendered main/note heading and ID order parity passes for all 57 articles. No KaTeX error or visible horizontal overflow was found; hidden accessibility MathML was excluded from geometry flags.
- Re-ran the committed checker and all three file lints: all pass. The checker compares the actual G01–G15 markup and newly added tech S12 paths/markers. Reviewed `tech_curves()` directly: both 201-point Gaussian paths are checked against the specified map, with 0.051 rounding tolerance, and the intersection/observation/ratio labels are checked. The worker's separate negative test was not independently repeated.
- Confirmed 80.0 minutes and unchanged block totals 15 + 17 + 18 + 18.5 + 11.5; no split, merge or reorder. No new overlap, clipping, bad math or footer collision in the inspected scope.
- Browser geometry regression covers all 57 main / 15 tech and all 57 notes at desktop/narrow widths. Known unchanged YonseiBody font-decoding warnings and its font-promise rejection remain; the unrelated favicon miss remains. No new teaching-asset miss was observed. Shared `reference/` remains out of scope.
- Local exact-commit diff supports the stated child teaching/log isolation. Root independently confirmed the remote branch at this exact SHA (GitHub REST HTTP200), frozen baseline ancestry, and the three-commit correction sequence: own frozen-log copy 11dcd551, four-file teaching/checker revision 854b40c5, own-log report 7fa5b2b2. Plansv1–v3, review-r1, requests and evidenceE01–E27 match owner originals byte-for-byte. No sibling, backup, source-asset, shared OUTLINE/reference/script or parent-log changes. Root read the changed note/source qualification and tech S18, and independently inspected final-size main S59b/S50 and tech S12 renders.

## Findings resolved
Paths below are repo-relative and lines refer to the exact reviewed head.

| Finding | Disposition and checked location |
|---|---|
| **F01 — essential labels** | **Resolved.** `courses/trustworthy-ai/lec03-mia.html:25–27`, S36 p21 `:694–712`, S59b p42 `:1560–1575`; `lec03tech.html:26–28`, tech S08 p5 `:119–138`. Canonical key prose/line height restored. All original F01 primary custom-label locations and additional changed diagrams were inspected; empirical labels, axes, legends and explanations remain readable with unchanged values. Tech S12 p8 `:164–190` has clear 25–26px labels without the earlier curve/ratio-label collision. See nonblocking F09 below. |
| **F02 — retrieval** | **Resolved.** Main S56 p36 `lec03-mia.html:1390–1414`, especially `:1410`; note S56 `lec03-mia-note.html:344`. Neither layer treats lookup and training document sets as necessarily disjoint. |
| **F03 — selected Marek comparison** | **Resolved.** Main S72d p48 `lec03-mia.html:1708–1728`, including alt text; note S72b `lec03-mia-note.html:433–434` and S72d `:452–454`. Selected-comparison scope replaces whole-paper scope. Primary paper §4.5 and Appendix C.1 support the correction; no extra experiments were added. The three selected AUCs remain .90/.89/.62. |
| **F04 — DP ceiling condition** | **Resolved.** Main S50 p53 `lec03-mia.html:1823–1844`, including introductory sentence, diagram key/alt and qualitative label; note S50 `lec03-mia-note.html:496–499`. The stated FPR and declared neighbouring change are visible. Dashed-line wording matches the schematic. S72d's related sentence is also FPR-conditioned. |
| **F05 — minimization** | **Resolved.** Note S64 p50 `lec03-mia-note.html:470`. It now distinguishes absence of a direct training trace from inference using related data and false flags. Main retains its controls-not-guarantees qualification. |
| **F06 — flip statistic** | **Resolved.** Main S59b p42 key `lec03-mia.html:1572`; note `lec03-mia-note.html:397–400`. Main says target pairs disagree; note defines pairwise disagreement, per-target nonmember calibration and the finite-replica estimator. The ≈.5 description no longer implies sequential flips or a general error rate. Source §5.1 Eq. (1) and Appendix E.2.2/E.2.5 were checked. The sample-count discrepancy remains explicitly omitted. |
| **F07 — tech path regression** | **Taken and resolved, nonblocking item.** `courses/trustworthy-ai/checks/check-lec03-membership.py:412–448` and invocation near `:630` regenerate/check the actual paths and markers. Tech S12's retained model and ratio match E20; no new empirical curves are introduced. |
| **F08 — supplement handoff** | **Resolved.** Exact-head work-r2's proposed leaf supplement row and full section both say the Gaussian likelihood ratio is retained, while the specified Homer/logit-recipe/AUC-proof material is retired. Shared OUTLINEs were not edited. |

## Source question resolved: S50
The selected [Dwork–Roth author PDF](https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf), Definition 2.4 (printed p17; PDF p21) and Proposition 2.1 (printed p19; PDF p23), supplies the neighbouring-output probability comparison and post-processing rule. Apply the same membership decision to both fixed neighbouring worlds and select its “IN” event: E13's TPR/FPR form is a direct application, not a quotation of notation from that book. The main's fixed-FPR qualification and tech S18's fixed side information, declared contribution and release scope make that use appropriate. E13 already records precisely this derivation status; a new evidence entry or a search for a second authority is unnecessary.

The Hayes correction was checked against the [NeurIPS proceedings PDF](https://papers.neurips.cc/paper_files/paper/2025/file/7f0f3a1d358f8a902b1c4b15a6848d71-Paper-Conference.pdf), §5.1 Eq. (1), Appendix E.2.2 and E.2.5. The source assigns the two decision counts; the note's symmetric formula and “two decisions” definition are sufficient for its optional detail. The work report's comment about E27 not individually assigning them does not undermine the source-supported explanation or require rewriting a frozen report.

Marek's broader scope was checked in the already pinned [ICLR proceedings PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/73b75e4eafbdb617822bba262cc81c76-Paper-Conference.pdf), §4.5 and Appendix C.1. This review uses that previously retrieved exact source; the web text tool could not reopen its URL. No new empirical interpretation or literature survey is claimed.

## Nonblocking preference
### F09 — Keep the median key together [judgment]
- **Where:** `courses/trustworthy-ai/lec03-mia.html:1571`, S59b p42.
- **Type:** preference; **blocking: no**.
- **Observation:** at 1280×720, the now-readable key wraps “dashed = median” between “dashed” and “= median”. Meaning remains clear and nothing clips.
- **Suggested polish:** shorten/reflow the two encodings so “dashed = median” remains one semantic unit, without reducing type or source-panel size; for example two concise key lines, “Purple band: middle half of losses” and “Dashed purple line: median”. Slides owns the arrangement. No additional review round is warranted solely for this preference. This is a future polish observation, not authorization for a post-approval teaching edit.

## Request coverage

C01,C02,C03,C06,C17: concept-first readable incremental treatment done; F01–F06 resolved. C04:80.0minutes done. C05,C08,C11: bounded sourced examples and corrected study scopes done. C07: all paired note layers/source links checked; changed qualifiers now agree. C12,C13,C14: motivation first and one brief close done. C16: originals unchanged. C09: separate lecture revision commit/review done; final PR remains parent-owned. C10,C15,C18,C19,C20: L01/L02-specific, no new L03 obligation. C21,C22: isolated work and continuation honored; no actual limit encountered. C23: approved argument retained. C24: autonomy honored without relaxing review or named-PR merge gates.

## Plan issue and change authority

The S50 source-form query is resolved by the existing E13 direct-application label and the conditions already present in tech S18; no new source or plan version is required. The optional Gaussian path regression was taken and verified. No argument, scope or80-minute change is needed. The final parent-only handoff is the complete work-r2 proposal; the child has not edited shared surfaces.

## Authorized closeout only

Copy this frozen review unchanged and refresh only this child's living `job.md`, `requests.md`, `evidence.md` in `log/2026-12-27-trustworthy-ai-lec03-membership/`, then push and report the exact closeout head. No further teaching edits, including optional F09 polish. Every post-reviewed commit must touch only that child log directory; owner verifies before later integration. Parent remains `f781750171f2b76f57b30e35db03f61e558236ec`. No parent/sibling record checkpoint, integration, separate child PR or merge is authorized.

Audit artifacts remain reviewer-only in `audit-r2/`: exact snapshot, checks, changed-map, all main/tech renders, changed notes desktop/narrow, neighbour sheets, primary-label measurements and owner-boundary-check.json. They are not copied to tracked logs. Reviewer HTTP/browser instances were stopped.
