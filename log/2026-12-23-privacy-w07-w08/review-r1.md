# Review r1 — W7–W8 membership inference

- **Reviewed commit:** `77b1c0cc6e373813287c3986d0aaebb576dcda07`
- **Content commit:** `e0777029747dafe86f21dee2d56633c2f37c6934`
- **Baseline:** `5417ca56742d8a942b6279d742cfb02a2c472c72`
- **ID-only commit:** `18f7991da135a53dec279358572414af765090bf`
- **Verdict: revise.** Round1 of3. F01–F09 block; F10–F12 do not.

## What matters
1. Keep the experiment → NP proof → DP limits → loss/reference/LiRA progression. The main proofs, supervised-learning background, source figures and historical solutions are well staged. The three extra pages preserve the time budgets.
2. Repair a few consequential distinctions: empirical versus population FPR, attainable threshold size, exact versus statistical DP rejection, and the boundary conclusion under the supplied HW premise. The last is **my plan's error**; the builder correctly identified it.
3. Correct the remaining note explanations and the three table-budget failures. Restore only actual rhythm reductions; positive paragraph margins are not a violation. No new course unit or deeper theory is needed.

## Request coverage
| Comment | Status at this checkpoint |
|---|---|
| C01 | Done for the folder3 structure; full course still incomplete. |
| C02 | Done:120/60/120/60 minutes, all section and elapsed totals verified. |
| C03 | Not fully done: selected main proofs are present; F02–F06 repair qualifications/explanations. |
| C04 | Done: historical M26Q2(a–e) and adapted HW4Q1(b–c), with solutions. |
| C05 | Done: problem sessions use covered testing/DP content; attempts included. |
| C06 | Done: selected core, no broad attack catalogue. |
| C07 | Not fully done until factual repairs; narrow scope and original depth otherwise retained. |
| C08 | Done for this folder: practical score/reference setting; later overviews held. |
| C09 | Preserved: prior archive untouched. |
| C10 | Done: no diffusion content. |
| C11 | Approved plan implemented for W7–W8; F10 notes stale ancestor status. |
| C12 | Not fully done: F07–F09 address table capacity, rhythm and redundant closing summary. |
| C13 | Done: classifier, label, confidence, loss, access and reference assumptions precede LiRA. |
| C14 | Not fully done until F07–F08; emphasis/diagram treatment otherwise effective. |
| C15 | Done: LiRA retained,10min reference intuition, no standalone calibration unit. |
| C16 | Preserved: watermarking stays W10, later folder held. |
| C17 | Preserved: W14 recent agent/privacy overview remains planned, not built. |
| C18 | Done: implementation stays within approved stages1–3. |
| C19 | Done: only folder3 build; folders4–6/integration held. |
| C20 | Done for current commits; acceptance and parent integration pending. |
| C21 | Conditional instruction active; no actual limit detected, no timer needed. |
| C22 | Done: new pushed commit IDs/purposes reported briefly to Albert. |

## Blocking findings

### F01 — Zero measured FPR is not zero population FPR
- **Type:** fact; **blocking:** yes.
- **Where:** `courses/privacy/lectures/03-membership-inference/w08-loss-lira.html`, S47/p47, lines991–1002; paired note S47/article47, line584.
- **Current → new:** “An observed0 out of1000 is not a measured FPR of0” → **“Observed FPR is0; population FPR need not be0.”** Preserve the correct independent-binomial calculation. Ensure the note explicitly uses the same empirical/population distinction.
- **Reason:** the empirical rate really is0/1000=0. What the sample cannot establish is that the underlying rate vanishes. E14/E20.

### F02 — Qualify strict-threshold attainment and remove the positive-k generalization
- **Type:** fact; **blocking:** yes.
- **Where:** `courses/privacy/lectures/03-membership-inference/w08-loss-lira.html`, S39/p39, lines845–860; paired note S39/article39, lines492–503. Relevant preceding case: S37/p37.
- **Fix:** state **0<a<1 and distinct, nondegenerate Gaussian score laws** for the displayed strict-threshold equality `P_OUT(logΛ>k)=a`. In the note, handle the already-introduced identical-law case: logΛ≡0, so an independent IN coin of probability a attains interior size; a deterministic strict threshold cannot. This is a qualification, not a new lesson.
- **Current → new:** “a low target FPR usually needs k well above0” → **“Choose k from the OUT law; k is not automatically0.”** Make the same change in the note.
- **Reason:** S37 explicitly permits identical laws, contradicting unqualified exact attainment. Even low FPR can require negative k: OUT N(0,1), IN N(10,1), a=.001 gives k≈−19.10. The counterexample need not be added to main. E19.

### F03 — Separate logical DP violations from statistical audit evidence
- **Type:** fact; **blocking:** yes; presentation **[judgment]**.
- **Where:** `courses/privacy/lectures/03-membership-inference/w07-membership-testing.html`, S40/p41 lines748–759; paired note S40/article41 lines504–515. Also S49/p50 lines898–918 and paired note S49/article50 line607 (recast under F09).
- **Fix S40:** replace “refuted only if all three hold” with a two-case distinction: **an exact population-rate violation for a valid adjacent pair refutes the claim; an empirical audit needs valid uncertainty bounds and a stated confidence level.** The latter gives a statistical rejection at that confidence, not an unconditional proof. Keep the warning against naive plug-in rates; do not add a confidence-interval derivation.
- **Fix S49 wherever retained:** “Staying below the ceiling is necessary, never sufficient” → **“One tested ROC below the ceiling cannot certify DP.”** Apply this quantifier in the replacement application slide and note.
- **Reason:** exact analytic rates do not require confidence intervals. Conversely, the testing inequalities for every neighboring pair and every event characterize DP (Kairouz–Oh–Viswanath, Thm2.1); “never sufficient” without the single-tested-ROC qualifier is false. E20.

### F04 — Complete the boundary consequence on main
- **Type:** fact; **blocking:** yes; **planner correction**.
- **Where:** `courses/privacy/lectures/03-membership-inference/w08-problems.html`, S24b/p26 lines427–434 and S25/p27 lines438–448; paired note articles S24b/S25 lines315–333. Check section framing S18/p19 and its note for consistency.
- **Fix S24b:** title/point **“The Supplied Size Forces Zero on the Boundary.”** Finish the displayed equation with `∫Bφp0=0`, then explicitly conclude **φ=0 almost everywhere on B**, using φ≥0,p0>0. Replace the misleading “freedom…limited” wording. Keep S24a's valid distinction that the *sign argument alone* says nothing there.
- **Fix S25:** preserve the original question's off-boundary conclusion, but state its immediate refinement under our supplied premise: **φ=φ* P0-almost everywhere on the whole space, not at every point.** Title suggestion: **“Here Uniqueness Holds Almost Everywhere.”** Label this as a consequence of the supplied premise, not an additional historical question.
- **Reason:** the strict threshold already uses all α0. There is no residual positive-mass boundary freedom. The current note S24b explanation is correct; bring the main slide and note Message/title into agreement with it. E17 and plan-v2 replace my v1 boundary guidance. Keep the20min block and the original task unchanged.

### F05 — Repair the NP note's calculation, edge case and provenance
- **Type:** fact; **blocking:** yes.
- **Where:** `courses/privacy/lectures/03-membership-inference/w07-membership-testing-note.html`:
  1. **S24/article25, lines320–331:** replace the false `∫I≤.3` example with **`π−α=.3(φ(2)−φ(0))≤.3`, hence `π≤α+.3≤.65`**. Alternatively use the already-proved `∫I≥0` with the correct identity. The existing upper bound on I is false: competitor φ=(.7,0,0) gives α=.35,π=.14,∫I=.51. Add a local regression check if retaining the numerical example.
  2. **S14/article14, line197:** restrict the left-limit argument to τ>0. For τ=0 explicitly use `P0(Λ≥0)=1≥α0`. Message: the tail first falls **at or below** α0, not necessarily to equality.
  3. **S27/article28, line358:** “not for a score or for fitted laws” → **“For the true laws of a chosen observation, including a score; score-only optimality need not be full-release optimality, and fitted laws have no automatic guarantee.”** The explanation below is already substantially correct.
  4. **S13/article13, lines186–188:** remove “the baseline states the deterministic form.” Baseline `backup/04-mia/mia1-foundations.html` p62 already includes γ at equality. Credit it as the randomized statement being expanded here. Keep the genuine discrete-only correction to baseline p67 on S15.
- **Reason:** instructor notes must support, not contradict, the valid main proof. These are local repairs, not added depth. E18.

### F06 — Explain AUC using its actual weighting
- **Type:** fact; **blocking:** yes.
- **Where:** `courses/privacy/lectures/03-membership-inference/w07-membership-testing.html`, S44/p45 line830; paired note S44/article45 lines552–561.
- **Current:** “AUC averages over all thresholds”; note adds that it is therefore dominated by the region where most nonmembers are accused.
- **Fix main:** **“Report TPR at a stated low FPR; full AUC can hide that corner.”** In the note, explain that standard ROC AUC integrates TPR over FPR; a narrow low-FPR interval contributes little to the full area. Remove the blanket domination claim. No added formula/proof/unit is needed.
- **Reason:** averaging uniformly over thresholds is not standard AUC, and the stated domination does not follow. E20.

### F07 — Count table-like grid rows toward the body budget
- **Type:** design rule; **blocking:** yes; compliant layout **[judgment]**.
- **Where:** `courses/privacy/lectures/03-membership-inference/w08-problems.html`:
  1. **S04/p4, lines118–135:** five mapping rows including header plus two paragraphs =7 body elements. Separate the test definition from the notation remap, or reduce the table to the essential mapping while preserving the β/power/FNR distinction on main.
  2. **S10/p11, lines235–246:** task paragraph + equation + four-row sign table =6. A concise task and the sign table can form the attempt page; place the full I-definition on a preceding setup step, or another compliant arrangement. Preserve all7 attempt minutes and make the task usable without revealing the solution.
  3. **S24a/p25, lines412–423:** Point paragraph + four-row case table + final paragraph =6. For example, move the secondary “sets, not necessarily intervals” clarification to the note; keep the sign-versus-size distinction required by F04.
- **Reason:** these are tables regardless of their div-grid markup. DESIGN_SYSTEM §1 Priority2 and the plan count every row, including the header. Do not shrink text or hide required assumptions. Add paired suffix articles for any new steps and refresh counts/timing.

### F08 — Restore reduced component rhythm, not positive paragraph margins
- **Type:** design rule; **blocking:** yes; any resulting layout/splits **[judgment]**.
- **Where:**
  1. `courses/privacy/lectures/03-membership-inference/w07-membership-testing.html`, line46, `.w7l-tab th/td` reduced vertical padding. Affects S07/p7, S12/p12, S16/p16, S35/p36, S36/p37, S43/p44.
  2. `courses/privacy/lectures/03-membership-inference/w08-loss-lira.html`, line46, `.w8l-tab th/td` reduced vertical padding. Affects S37/p37, S38/p38, S45/p45, S52/p52.
  3. Same W8 file, line59, `.w8l-algo ol li` reduces prose line-height to1.45 from canonical1.5. Affects S09/p9 and S41/p41.
- **Fix:** restore canonical vertical table-cell spacing and prose line-height. Reflow/split where needed rather than compressing. Do not edit reference/ or shared scripts; preserve minutes and existing IDs, adding suffixes if required. Re-render all affected pages and neighbors.
- **Reason:** DESIGN_SYSTEM §1 Priority2 prohibits compressing vertical prose rhythm. The added positive `p` margins elsewhere are **not** flagged: native paragraphs have zero margin. No blanket four-deck spacing reset is requested; diagram geometry is not implicated.

### F09 — Keep one global closing summary
- **Type:** design rule; **blocking:** yes; **planner correction / [judgment]**.
- **Where:** `courses/privacy/lectures/03-membership-inference/w07-membership-testing.html`, S48/p49 lines883–895 and S49/p50 lines898–918; paired note articles S48/S49 lines596–616.
- **Fix:** retain S48 as the single global recap. Recast S49 as one labelled hypothetical overclaim: **“This fitted attack's ROC lies below the DP ceiling; therefore the model is DP.”** Give the explicit answer **“No: one tested score/pair does not establish every-event, every-pair privacy.”** Use one claim/correction exhibit, not another three-topic summary. Preserve its3min and keep signed/absolute advantage at S09.
- **Reason:** DESIGN_SYSTEM §2 permits one global recap, not an outline recap followed by another multi-topic summary. My v1 requested both; plan-v2 now specifies a concrete application of the existing distinction, not new material or an additional timed activity.

## Nonblocking findings

### F10 — Refresh stale cumulative ancestor status
- **Type:** fact; **blocking:** no.
- **Where:** `courses/privacy/OUTLINE.md` line10 and folder-status table; `courses/privacy/lectures/OUTLINE.md` folder2 status row; root `OUTLINE.md` if it repeats the status. No slide/page applies.
- **Fix:** cumulative summary **“Weeks1–6 built, approved and integrated; weeks7–8 built, in review; weeks9–14 planned.”** Preserve existing counts and later-folder holds. P5 explicitly permits this stale-line repair despite its predating the child. Do not modify accepted folder1/2 leaf outlines or teaching files.
- **Reason:** “Weeks1–3 built; weeks4–14 planned” contradicts the map immediately below. Folder2 was approved at3a1bb40 and integrated at5417ca5; this does not approve folder3.

### F11 — Distinguish generated coordinates from assertions against HTML
- **Type:** fact; **blocking:** no.
- **Where:** `courses/privacy/lectures/03-membership-inference/OUTLINE.md`, check description around line31; `w08-loss-lira-note.html`, header/check descriptions; `checks/check-w08-loss-lira.py`, description and geometry/structure sections (lines1–17,231–337). No single slide/page; relevant curves S05/S07/S22/S28/S30/S31/S46.
- **Fix:** describe P3 accurately: it checks arithmetic/structure and **generates** plot coordinates with `--plots`; unlike P1, it does not assert that every generated point string equals the HTML. Either narrow the documentation accordingly or add the missing HTML-geometry assertions. Do not expand other scripts unnecessarily.
- **Reason:** regeneration is useful and meets the provenance contract, but it is not itself a comparison with what was rendered. Do not claim stronger automated coverage than the code provides.

### F12 — Three small overstatements
- **Type:** preference / wording; **blocking:** no; **[judgment]**.
1. `courses/privacy/lectures/03-membership-inference/w07-membership-testing.html`, S26/p27 line535, and paired note S26/article27 line347: “Every hypothesis … exactly once” → **“Each step names the hypothesis it uses.”** Reason: a useful proof map is not a literal count of hypothesis uses.
2. Same main file, S31/p32 line603: “Saying IN often cannot catch every member either” → **“The complement bounds the missed-member rate.”** Reason: the unqualified slogan fails near FPR1; the displayed inequality is correct.
3. `courses/privacy/lectures/03-membership-inference/w07-problems.html`, S23/p23 around line417: “Singletons alone prove nothing” → **“Singleton checks alone do not establish sufficiency.”** Reason: a singleton witness does establish necessity.

## Independent checks and limits
- Reviewed the exact archived commit, not the working tree: all166 main pages and all166 note articles, sources, problems, proof qualifications and figure keys. The NP/DP/Yeom/Gaussian main derivations and the corrected M26 all-event solution are otherwise sound.
- Allfour local numerical/structural scripts pass; all8 HTML files lint clean. Unique ordered main/note IDs match52/29/54/31. Allsection/elapsed budgets end at120/60/120/60,360min total. The attribute-only ID commit was independently verified.
- Rendered all166 main pages at1280×720 and inspected every page through contact sheets, with focused figure/text checks. No outer-content overflow or KaTeX error; print PDFs have52/29/54/31pages. This does not excuse F07/F08's structural/rhythm violations.
- Allnote articles checked at430 and1280 viewport widths: no horizontal article/display-math overflow or KaTeX errors. Narrow-note screenshots sampled in allfour companions; not claiming individual screenshots of every note.
- Figure3/4 files are byte-identical to the archive and match the primary paper. Reopened M26PDFpp3–4; verified homework/legacy source texts and selected primary-paper claims. P3's generated geometry and its scope are distinguished in F11.
- Authorized leaf/ancestor outline lint finds0 stale/missing pointers and2 pre-existing ambiguous-basename warnings in privacy/OUTLINE. Page/timing counts match; stale prose status is F10.
- Baseline→target changes only the new folder,3authorized ancestor outlines and this child log. Accepted folders1–2, archive, exams/Overleaf, reference/, shared scripts and deferred first-folder F09 are untouched.

## Plan decisions and next work order
- **plan-v2.md** is the complete superseding plan. E17–E21 are appended; original requests and frozen v1/work-r1 remain unchanged. All approved curriculum/section budgets remain.
- **Accept W7 S37's proof**: it is a short conditional-on-independent-coin extension of event bounds, within3min. It does not pre-empt the W11 bounded-loss layer-cake/HW4Q3 unit. No new lesson or assessment is authorized.
- Accept initial splits and166-page count, P3 S13 proof-route in notes, and S34's natural-log convention in notes (the displayed formula uses ln). Subsequent necessary splits preserve old IDs and total teaching time.
- Copy plan-v2/review-r1 and current child living records unchanged; implement F01–F09, report choices on F10–F12. Do not copy parent living records during this child push.
- Return **work-r2.md with an exact pushed SHA**, finding-by-finding dispositions, changed/neighbor render coverage including style-wide effects, ID/page/count/time mappings and every new commit/purpose. Explain any disagreement with evidence.
- Child returns to **in-work, round1of3**. Parent remains at5417ca5 with2/6folders integrated; folder3 is not approved. Parent integration, folders4–6, PR/merge and first-folder F09 remain held. No actual session limit or recovery timer.
