# Plan v2 — W5–W8 clarity correction round

## Changes since v1
Full review of **8f33cfaf22c1cb6c170d2cbe2ccb81389a9067a3** accepts the expanded narrative/application context and retained main proof coverage. This version incorporates **review-r1 F01–F17**: sixteen bounded blocking corrections and one optional title preference. It supersedes only those details of plan-v1; every other slide specification, source, time and scope protection remains in force. The frozen review supplies exact files/locators/current→new wording; the table below states the teaching requirements.

- Job/branch: `2026-12-23-infotheory-w05-w08-clarity`, medium. Continue the existing branch after reviewed8f33cfa; original baseline stays **494dec7ca9b08d104fd11100c8145c92f6570ecd**.
- State on release: **in-work**, correction round2; as-needed reviews under C27.
- Expected map unchanged: L05/06/07/08=65/74/66/81; P05/06/07/08=29/27/32/39, **413 paired pages**. No split is required by the findings. Counts remain targets, not caps; report any necessary better split and redistribute only within its existing baseline group.
- Keep all248 baseline group budgets, all section totals, four90-minute lectures/four40-minute problem sessions, and uninterrupted student work P05=6+6,P06=4+3+6,P07=6+4,P08=3+3+3 minutes. No new theory/literature/benchmark unit.
- Keep main proofs, exam quotations/hints/labels/units, numerical examples, essential assumptions and evidence scopes. Neither type reduction nor compressed prose rhythm nor wrapper-based capacity evasion is allowed.

## Coverage and slide-level amendments
All rows are **must** except F15 (**slides decides**). Wording/design choices retain the [judgment] status assigned in review-r1. Main/note placements below distinguish which surface actually needs repair; do not change correct main mathematics to fit an incorrect note. Component choice remains slides' decision within DESIGN_SYSTEM.md.

| Finding / request | Slide, page and time | Point / required communication | Exhibit and placement | Evidence / acceptance |
|---|---|---|---|---|
| F01 / C03,C06 | L05S21b,p33,1min; S23a,p36,1min; P08S08,p12,3min work | Finite hypotheses justify this entropy calculation; not every infinite-value calculation is undefined. | Keep L05 difference/conditioning equations and P08 MI-route work task. Correct L05S23a main caution and all named note explanations, not historical hint text. Titles unchanged. | E03/E14/E23. No categorical finite-only necessity claim or claim that adding same-sign infinities is itself invalid. |
| F02 / C03 | L05S39,p64,1.5min | MI is invariant under the affine transformation only when a≠0. | Add invertibility qualification to main recap and note; retain finite-terms identity qualifier. | E03/E23. Self-contained recap does not include a=0. |
| F03 / C03,C24 | L06S25b,p42,1.5min | Fixed-index candidates are sampled independently; the encoder creates selected-pair dependence. | Keep ball/candidate exhibit, correct main/noted explanation. Do not assert independence conditional on nonselection. | E06/E15/E23. Distinguishes generation from selection; no unnecessary correlation claim. |
| F04 / C03,C24 | L06S34b,p58,1.5min | Good-pair independent-law mass is at least the displayed factor times conditional-law mass. | Existing inequality is the exhibit; replace ambiguous loss-factor prose on main and in note. | E06/E23. Inequality direction and retained-mass meaning agree. |
| F05 / C03 | L06S36b,p62,1.5min | Doubly-exponential miss bound is conditional on x^n∈G_n and slack δ<R−I. | Note message only; correct main bound stays. | E06/E23. No unconditional doubly-exponential claim. |
| F06 / C03 | L06S38b,p65,1.5min | Bad-source probability contributes to an upper bound on total no-hit probability. | Keep match/fallback distortion equations and F=no hit; correct main/note explanatory line. | E06/E23. No false event-containment assertion. |
| F07 / C25 | L08S05b,p7,1min; S10a,p17,1min | Online writes motivate TurboQuant's data-oblivious choice, not a universal requirement. | Main mechanism/codebook exhibits unchanged; repair two note statements. | E13/E20/E23. “Motivates/suits,” not logical necessity for all online methods. |
| F08 / C03 | L08S14c,p29,0.5min | Multiplication by α_d shrinks a signed inner product toward zero in expectation. | Note interpretation only; keep main formula/sign-optimality scope. | E11/E23. Correct for positive, negative and zero inner products. |
| F09 / C03,C06 | L08S16a,p31,1min; S31b,p62,1min | The upper bounds, not necessarily actual errors, decay as4^{-b}. | Correct notes; keep main reported inequalities and constants. | E11/E12/E23. No exact error-ratio or asymptotic-equality assertion. |
| F10 / C03 | L08S36b,p71,1min | Same-weight Jensen is pathwise; random-weight unbiasedness separately needs a conditional-mean premise. | Correct note message/explanation; keep main fixed-weight sufficient setup and same-weights qualifier. | E17/E23. Do not conflate two guarantees or claim changed-weight error is bounded. |
| F11 / C24,C26 | P06S06c,p10,1min | Negative differential entropy is compatible with either log unit and is not a stored bit count. | Retain full numeric table; combine redundant closing statements into one concise, meaningfully emphasized takeaway. Full explanation stays in note. | E02/E14/E22. At most5 body elements with table rows counted; no shrinking or numerical loss. |
| F12 / C24,C26 | P07S06b,p9,1min | Zero forbidden mass and the row sum force p(0,0)=1/2. | Keep table and row-sum calculation; use a brief framing conclusion instead of a third highlighted exhibit. | E14/E22. No prohibited table+equation+highlight; body cost≤5. |
| F13 / C24,C26 | L08S12a,p21,1.5min | Orthogonality turns vector error into the sum of scalar errors. | Keep exact two equalities/diagram/qualifier; shorten redundant squared-norm annotation; full explanation stays in note. | E11/E22. Display fits its panel in live and print output at native type. |
| F14 / C24,C26 | L05S32b,p52,2min | Matching the variance fixes the reference cross-term. | Main unchanged; note display separated into equality steps without dropping terms. | E04/E22. No horizontal math scroll at actual narrow content width. |
| F15 / preference | L07S35c,p61,1.5min | The input second moment weights error directions. | Optional clearer title per review; note heading follows if changed. eᵀΣe exhibit unchanged. | E10. Slides may accept or decline; record disposition, no round triggered by this alone. |
| F16 / C24,continuity | P05S07b,p11,1min | The input-first table is S07a,p10. | Note locator only; support/complement exhibit unchanged. | E21. Locator names actual table. |
| F17 / continuity | Root outline active-W5 row; no time | Definition → quantization bridge → MaxEnt. | Root references the actual final S06b,S08,S30 divs in that order. | E21/E23. Recompute lines after edits, not merely within-file bounds. |

## Work-r1 decisions that amend the plan
- Accept the reported title shortenings and consistent Θ/f/p_Xhat notation. Required meaning, not literal plan-title wording, governs. Accept scoped contrast and body-size figure-layout adjustments.
- L05S40 is a **closer**, not a divider; keep the existing closer. Accept rounding2.047 and D_n as expected block distortion (equal to the mean coordinate distortion).
- Accept L06S39c's detailed ε/ceiling closure algebra in the note, with the already-present main fixed-code/slack conclusion and preceding proof bounds. Accept the other reported explanatory note moves; no required proof/context was lost.
- Retain all inherited source corrections recorded in E16/E17 and reviewed in review-r1 §Decisions. The d=3 tail check is an existing illustrative calculation, not scope expansion. No new literature pass is needed.
- Correct work-r1's “five outlines changed” typo in work-r2 (four actually changed); frozen work-r1 is not rewritten.

## Packages and permitted paths
Prefix `courses/infotheory/lectures/03-lossy-quantization/`; each stem includes the main HTML and paired `-note.html` only as needed. Original package boundaries remain:
- **P1:** `lecture05-continuous-quantization` — F01,F02,F14.
- **P2:** `lecture06-rate-distortion` — F03–F06.
- **P3:** `lecture07-gaussian-scalar` — optionalF15 only.
- **P4:** `lecture08-turboquant` — F07–F10,F13.
- **P5:** `problems05-mi-bottleneck`, `problems06-continuous-maxent` — F16,F11.
- **P6:** `problems07-rate-distortion`, `problems08-gaussian-pair` — F12,F01.
- **Integrator:** F17 in root `OUTLINE.md`; recompute affected topic-leaf/root pointers and any internal note locators after final edits. Series counts remain1152=791+361 if map unchanged. Keep topic status “in review”; no premature approval labels. No further W4 edits needed.

Local checks may be adjusted only if a justified content/map change requires it; no weakening of substantive tests. No other teaching, archive, canonical notes, exams/overleaf, figures, reference or shared-script edits. Do not update future-folder teaching now. Carry L06S09,p15 and L07S06,p8 / S11a–b,pp16–17 / S12–S15b,pp18–24 / S16a–b,pp25–26 into the later deferred-reference work specified in review-r1/E21; parent E45 remains due.

## Acceptance and handoff
1. Recheck changed source/notes against evidence, then visually inspect changed slides and neighbours. Main renders at1280×720; inspect F13 in both live and print. Check changed note math at430 viewport **and actual content width after scrollbar**. Fix issues without type/rhythm reduction.
2. Verify exact ordered unique paired IDs, page headings/counters, per-page and all baseline-group times, section totals and uninterrupted work pauses. Rerun all six local numerical suites and16HTML lints; ensure figure regeneration remains byte-identical. Recompute all affected outline proof/section boundaries and semantic target identities.
3. Copy frozen review-r1/plan-v2 and current child job/requests/evidence unchanged into the tracked child record. Refresh current parent job/evidence with this same normal child revision record; parent requests is unchanged. Do not copy scratch archives, screenshots or audit JSON.
4. Commit/push on the existing child branch; report each new SHA/local-or-pushed status. Deliver exact pushed **work-r2.md** with F01–F17 disposition, checks/renders, map/time changes or explicit unchanged statement, and any plan issues.
5. Parent/PR86 stays494dec7. No next-folder teaching, parent fast-forward, new PR, main push, force push, branch deletion or merge is authorized. Approval will be followed by a child-log-only closeout, exact verification and a separate integration order. C27 permits more correction rounds if needed. No usage-limit event has occurred; the five-hour rule triggers only on an actual limit.
