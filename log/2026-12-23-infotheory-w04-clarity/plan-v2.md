# Plan v2 — W4 clarity correction round

## Changes since v1
The full review of **47da1a83e0419b797d51cfef49ea7b0eafa66d4b** finds the expanded explanations/proofs sound, with five residual table-capacity violations and four small companion/qualification repairs. This version incorporates **review-r1.md F01–F09** and rules on all work-r1 deviations. It replaces only the affected details of plan-v1; every other specification, source, timing and scope protection remains in force.

- Job: `2026-12-23-infotheory-w04-clarity`, medium; continue on the existing same-named child branch from reviewed47da1a8. Original baseline remains **d7c5d7e4f140d6ff0b1c3eb6ec4f9d94aca39641**.
- State on release: **in-work**. One full review completed; rounds as needed under C27.
- Expected map unchanged: **78 lecture +29 problem pages**,90/40minutes, same IDs/order and all63 original group budgets. Counts remain targets, not caps. No split is required by these fixes; report any better necessary split and redistribute only within its existing group.
- Preserve all main proofs, historical question text/provenance, numerical examples, needed assumptions, and protected work pauses2+2+1.5minutes. No extra research, theorem, architecture or generalization unit.
- No font reduction, prose-rhythm compression, or wrapper-based capacity workaround. This is a content/wording correction order, not a markup prescription.

## Coverage and per-slide amendment
Exact paths and original line locators are in the frozen review-r1. This table supplies the communication requirement for each affected slide/article. All fixes are **must**; suggested titles/wording marked [judgment] may be improved while keeping the required meaning. Layout remains slides' decision within DESIGN_SYSTEM.md.

| Finding / comments | Slide and reviewed page | Required communication and change | Main / note / evidence | Time and acceptance |
|---|---|---|---|---|
| F01 / C24,C26 | Lecture S22a,38 | [judgment] Read the labelled Y,T law and compare optimum losses before/after T. Remove redundant introductory table framing; keep both losses and population/units qualification. | Main table+comparison+caption; relabelling explanation in note. E04/E09/E10. | Keep1min. Body cost≤5, table rows included; no assumption or numerical loss. |
| F02 / C24,C26 | Lecture S27a,47 | [judgment] Introduce independent fair bits and parity. Prefer title “Independent Fair Bits and Parity”; remove separate setup sentence. Final line defines parity/XOR as Y=1 iff exactly one bit is1. | Main retains all four table rows and1/4 probabilities; note heading agrees. E06/E09/E10. | Keep1min. Independence/fairness/XOR meaning remain explicit; body cost≤5. |
| F03 / C24,C26 | Lecture S27b,48 | [judgment] Joint law factors, hence I(U;V)=0. Remove the lead sentence and highlight; table+factorization tell the point. | Main full marginal table+equation; interpretation stays in note without stale visual-reference wording. E06/E09/E10. | Keep1min. Body cost≤5; no table+equation+highlight combination. |
| F04 / C24,C26 | Lecture S37b,66 | [judgment] Input-only map computes the label on this toy task. Remove the discard-detail highlight; prefer title “Input-Only Feature Matches the Label”. | Main map+three-row table+no-test-label sentence; compression interpretation in note and unchanged next proof. E06/E09/E10. | Keep1.5min. Body cost≤5; T=f(X), T=Y and no extra test-label access remain clear. |
| F05 / C24,C26 | Problem S03b,5 | [judgment] Recall known entropy31/16, not a new assignment. Remove redundant trailing benchmark sentence. | Main Given qualification+three-row source/surprisal table+full arithmetic; note may explain future use. E07/E09/E10. | Keep1.25min. Body cost≤5; no change to original question or work pause. |
| F06 / C24 | Lecture note header | Companion count describes the actual deck:45→78. | Note metadata only. E01/E10. | No time/ID change. Header count matches actual main/note totals. |
| F07 / C25 | Lecture S21a2 note,35 | Identify the inner average by “over Y given t”, not “first underbrace”; outer label is “over T”. | Note only; correct main stays unchanged. E04/E10. | Keep1min. Prose agrees with visible label and conditional averaging order. |
| F08 / C03,C06 | Problem S07a note,11 | Mode outside the weak window for ε<15/16; inside for ε≥15/16, for all n≥1. Replace unqualified “too probable to be typical”. | Note only; main calculation and S07b answers stay unchanged. E07/E10. | Keep1min. Boundary case and ε=1 answer agree, with no new unit. |
| F09 / C25,C06 | Lecture S40a1 main/note,71 | [judgment] Straight-line zero set applies to a nonconstant affine score. Main concise qualification; note states nonzero weight pair, otherwise constant predictor. | Main+note; keep unrestricted choice of affine weights and subsequent proof. E06/E10. | Keep0.5min. No false line claim for zero weights; no new body element or narrowed head family. |

C01–C23/C27 protections and full C24–C26 coverage otherwise inherit v1 and review-r1's coverage table. Do not reopen already accepted steps for cosmetic uniformity.

## Accepted deviations — retain
1. S42's plan-aligned recap title.
2. Problem S13's **≤** highlight, consistent with the triangle inequality.
3. S34a's one-fixed-encoder qualification and S34b's finite/discretized scope (work-r1 mislocated the latter as S35b).
4. Note moves in lecture S03b/S07a and problem S08b. Essential roles, marginalization and one-type-only caveat remain main; full explanations remain in companions.
5. S40a1's geometric context, **subject to F09**, without excluding constant predictors from the proof.

## Packages and shared surfaces
Use the smallest practical implementation units; no need to rebuild the original four packages.
- **P1 — lecture content:** lecture04 main/note S22a, S27a, S27b, S37b and S40a1 only (F01–F04/F09). Handles titles, matching note headings and any references to removed visual elements. Depends on existing E04/E06 and the preceding accepted steps; no new external dependency.
- **P2 — companions and problem recall:** lecture04 note header/S21a2 (F06/F07); problems04 main/note S03b and note S07a (F05/F08). May run independently if main/note edit ownership is coordinated; parallel work is optional, not required.
- **Integrator:** ensure edits do not conflict; refresh affected W4 leaf, lecture-series and root OUTLINE line pointers where source lines moved. Recompute actual counts/titles if a justified change affects them. Do not gratuitously edit unchanged W1 status or any other folder. No other teaching, archive, canonical notes/exams/overleaf, reference or global scripts.

## Verification / handoff
- Render each changed main slide and neighbours in live and print modes at normal type. Check every affected note article for consistency, plus narrow-note layout at actual415px content width. Notes-only corrections do not require changing main pages to match them.
- Rerun four HTML lints, check-w04.py, scoped outline checks, actual table/body capacity checks on F01–F05, all107 ordered/unique paired IDs, all63 group budgets90/40, and student-work pauses. Recalculate affected section/proof/root line pointers against real slide boundaries; lint alone is insufficient.
- Work-r2 must list F01–F09 dispositions, exact pushed SHA, mapping/count/timing changes if any, and pages actually render-read. Keep frozen prior reports unchanged; correct the S34b qualifier locator in this new report rather than editing work-r1.
- Copy **review-r1.md and this plan-v2.md unchanged**, plus current child job/requests/evidence and current parent job/evidence. Parent requests are unchanged; refresh only if needed to keep an exact copy. No new parent plan is needed. Do not copy scratch audit outputs into the tracked record.
- Per-commit C23 pointers continue; no usage-limit event has occurred. If an actual agent quota is hit, follow the existing five-hour pause/recovery order and report it accurately.
- Parent/PR86 stays at **d7c5d7e4f140d6ff0b1c3eb6ec4f9d94aca39641**. No integration or W5–W8 build until W4 approval, child-log-only closeout verification, separate exact fast-forward order and its verification. No new PR, main push, force push, branch deletion or merge authorization.
