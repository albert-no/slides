# Review r1 — W5–W8 clarity

- Reviewed commit: **8f33cfaf22c1cb6c170d2cbe2ccb81389a9067a3**, pushed child head; content **ba207c8a79269e9f451197a98fb2ea2ab9ea2e8c**, preceding record **ec58509e9a6860cb1ae914d2dc81094ae069f3a6**.
- Baseline: **494dec7ca9b08d104fd11100c8145c92f6570ecd**.
- Verdict: **revise**. First full review complete; rounds as needed under C27.
- Next order: **plan-v2.md**. Sixteen blocking findings, one optional preference. These are bounded corrections, not a request to rebuild the folder.

## What matters
1. **Keep the new stepwise exposition.** The 248→413-page expansion makes weight storage, scalar reconstruction, layer-output error and query/key/value/cache roles understandable before using them. Main proofs and historical solutions remain; the fixed 90/40 budgets and student-work pauses are preserved.
2. **Correct several scope statements, especially in the notes.** The random-codebook proof must distinguish fixed-index sampling, good-source conditioning and total failure. The notes must not turn upper bounds into exact decay laws, or confuse random-weight unbiasedness with the pointwise Jensen inequality.
3. **Four readability repairs remain.** Two pages violate explicit body-capacity rules; one lecture equation spills beyond its panel and one narrow-note equation scrolls. Fix wording/layout without shrinking type. Two small locators also need repair.

## Request coverage
“Preserved” refers to the bounded folder-3 diff, not a fresh full review of the other five folders.

| Comment IDs | Result |
|---|---|
| C01,C02 | Preserved: W5–W8 remain four weeks of the 14-week series with lecture/problem companions. |
| C03 | Main concepts, examples and proofs retained; precision corrections F01–F10 remain. |
| C04,C15 | Historical Midterm26/Final26/Final24 questions and guided prior-week work retained; F01/F16 repair companion explanations/locator. |
| C05,C06 | Done: existing narrow scope/depth, no added theorem or literature unit. |
| C07,C10,C11,C13 | Done in scope: recurring theory/application pairs, including scalar weight and TurboQuant/cache applications, not a separate generative-model block. |
| C08,C09 | Preserved: archive and course structure untouched. |
| C12,C14 | Other-folder topics untouched; no new review claim for their current teaching. |
| C16–C18 | Done for this handoff: eight lecture/problem pairs in the specified topic folder. |
| C19 | Done: all 248 baseline group budgets and section totals preserved; four90-minute lectures and four40-minute problem sessions. |
| C20,C21 | In progress: pushed child commits, full first review complete; parent integration/next folder held pending correction and approval. |
| C22 | Not triggered: no actual usage-limit event encountered or reported. |
| C23 | Pushed content/handoff commits reported to Albert; continue per-commit/limit updates. |
| C24 | Substantially done: 413 coherent stepwise pages; F11–F14 still block readability acceptance. |
| C25 | Done: application background precedes technical uses; F07 corrects a note's overstatement about online processing. |
| C26 | Substantially done: meaningful hierarchy replaces plain-text walls; remaining capacity/width failures are F11–F14. |
| C27 | Applied: correction rounds as needed, then verified sequential closeout/integration. |

## Findings — self-contained change requests
All paths are repo-relative and all locators refer to **8f33cfa**. Line numbers identify the slide/article opening unless a precise body line is given. **[judgment]** marks wording/design choices for slides to handle with context; the required mathematical meaning is not optional. Preserve main proofs and necessary qualifiers.

### F01 — Finite-entropy assumptions are sufficient, not necessary in every case
- **Files / locations:** `courses/infotheory/lectures/03-lossy-quantization/lecture05-continuous-quantization.html`, S23a,p36,L717; its `lecture05-continuous-quantization-note.html`, S23a,L488 and S21b,p33,L451. Also `courses/infotheory/lectures/03-lossy-quantization/problems08-gaussian-pair-note.html`, S08,p12,L169.
- **Type:** fact. **Blocking:** yes. **[judgment]** for concise wording.
- **Current:** L05 says “Without finiteness the subtraction is not defined”; S21b note says subtraction needs both terms finite. P08 note says a conditional entropy of −∞ makes the route fail formally, because the chain rule “adds infinite terms.”
- **Fix:** L05 main → **“Both terms are finite here; never subtract ∞−∞.”** Mirror in S23a note. S21b note → **“Both terms are finite here, so the subtraction is valid.”** P08 note should instead say: **“The displayed entropy route is justified under the stated finite-entropy conditions. Arbitrary reconstructions can have singular conditional laws, so the density-based formulas require additional care. The MI-chain route avoids that issue by using only sums of nonnegative information terms.”** Keep the original exam hint, finite-entropy clarification, exact-copy caution and MI proof unchanged.
- **Reason:** finite minus −∞ and sums of same-sign infinities are not automatically indeterminate; distinguish the sufficient classroom hypotheses from a universal impossibility claim. No new extended-entropy theorem is requested. E03/E14.

### F02 — Put the invertibility condition in the recap
- **Files / locations:** `courses/infotheory/lectures/03-lossy-quantization/lecture05-continuous-quantization.html`, S39,p64,L1142; paired `lecture05-continuous-quantization-note.html`, S39,L832.
- **Type:** fact. **Blocking:** yes.
- **Fix:** “unchanged by aX+c” → **“unchanged by aX+c when a≠0”**. Synchronize the note recap. Retain the finite-entropy qualification of the displayed difference identity.
- **Reason:** a=0 destroys information; the correct condition already taught on S22 must remain on the self-contained recap. E03.

### F03 — Sampling independence is before selection, not conditional on being unselected
- **Files / locations:** `courses/infotheory/lectures/03-lossy-quantization/lecture06-rate-distortion.html`, S25b,p42,L779; paired `lecture06-rate-distortion-note.html`, S25b,L372.
- **Type:** fact. **Blocking:** yes. **[judgment]**
- **Current:** “An unselected candidate is still independent of x^n; the selected one is not.” Note repeats this and calls the selected pair “correlated.”
- **Fix:** **“Each fixed-index candidate was drawn independently of X^n; selection makes the chosen reconstruction depend on X^n.”** Use the same distinction in the note and “dependent,” not “correlated.” Retain the construction/ball exhibit.
- **Reason:** conditioning on a candidate not being selected can itself induce dependence. The proof uses independent sampling at fixed indices, not independence after conditioning on the encoder's decision. E06/E15.

### F04 — State the reweighting inequality without a reversed loss-factor reading
- **Files / locations:** `courses/infotheory/lectures/03-lossy-quantization/lecture06-rate-distortion.html`, S34b,p58,L1011; paired `lecture06-rate-distortion-note.html`, S34b,L500.
- **Type:** fact. **Blocking:** yes. **[judgment]**
- **Current:** “Independent sampling loses at most 2^{-n(I+δ)} per good pair”; note adds “a factor.”
- **Fix:** **“On each good pair, independent-law mass is at least 2^{-n(I+δ)} times conditional-law mass.”** Keep the displayed inequality and its upper-information-density/lower-exponential explanation.
- **Reason:** the multiplier is a lower bound on retained mass, not an upper bound on loss. This direction is the critical bridge to a candidate hit. E06.

### F05 — The doubly-exponential miss bound is conditional on a good source block
- **File / location:** `courses/infotheory/lectures/03-lossy-quantization/lecture06-rate-distortion-note.html`, S36b,p62,L532.
- **Type:** fact. **Blocking:** yes.
- **Fix:** message → **“Conditional on a good source block x^n∈G_n, rate R>I with 0<δ<R−I makes all candidates miss with doubly-exponentially small probability.”** Keep the correct main slide and explanation.
- **Reason:** the total failure probability also contains the bad-source contribution, for which this rate has not been proved. E06.

### F06 — Total failure is bounded using bad-source probability; it need not contain that event
- **Files / locations:** `courses/infotheory/lectures/03-lossy-quantization/lecture06-rate-distortion.html`, S38b,p65,L1105; paired `lecture06-rate-distortion-note.html`, S38b,L556.
- **Type:** fact. **Blocking:** yes. **[judgment]**
- **Current:** “P(F) includes the bad-source event from page63.”
- **Fix:** **“Page63 bounds P(F) by bad-source probability plus the good-source miss bound.”** Mirror in the note. Keep F defined as no candidate hit, and keep both distortion inequalities unchanged.
- **Reason:** a bad-source block can still have a matching codeword. The proof uses a probability upper bound, not event containment. E06.

### F07 — Online processing motivates, but does not logically require, a data-oblivious quantizer
- **File / locations:** `courses/infotheory/lectures/03-lossy-quantization/lecture08-turboquant-note.html`, S05b,p7,L106 and S10a,p17,L216.
- **Type:** fact. **Blocking:** yes. **[judgment]**
- **Fix:** S05b message → **“Online cache writes motivate TurboQuant's choice of a data-oblivious quantizer fixed before data arrive.”** Explain that this is the method's choice, not a necessary property of every online algorithm. S10a “which is what the online setting ... requires” → **“which suits this online setting.”** Main already says “motivate” and should stay.
- **Reason:** online adaptive methods are possible; the paper claims suitability for online use, not this necessity implication. E13/E20.

### F08 — Multiplicative shrinkage is not always underestimation
- **File / location:** `courses/infotheory/lectures/03-lossy-quantization/lecture08-turboquant-note.html`, S14c,p29,L348.
- **Type:** fact. **Blocking:** yes.
- **Fix:** “underestimates inner products on average” → **“shrinks each fixed inner product toward zero in expectation.”** Retain α_d and the restricted sign-quantizer optimality qualification.
- **Reason:** a negative inner product becomes less negative, hence is numerically overestimated. The displayed expectation is correct. E11.

### F09 — An upper bound's decay is not an exact distortion law
- **File / locations:** `courses/infotheory/lectures/03-lossy-quantization/lecture08-turboquant-note.html`, S16a,p31,L370 and S31b,p62,L708.
- **Type:** fact. **Blocking:** yes.
- **Fix:** S16a “each extra bit divides the error by four” → **“each extra bit divides this upper bound by four.”** S31b “D_mse(b−1) falls as4^{-b}, so the product error does too” → **“The cited upper bound on D_mse(b−1) scales as4^{-b}; hence so does the derived upper bound on D_prod.”** Keep the main inequalities, constants and cited-not-proved status.
- **Reason:** an upper bound alone does not establish exact error ratios or asymptotic equality. E11/E12.

### F10 — Separate Jensen's pathwise guarantee from random-weight unbiasedness
- **File / location:** `courses/infotheory/lectures/03-lossy-quantization/lecture08-turboquant-note.html`, S36b,p71,L804.
- **Type:** fact. **Blocking:** yes. **[judgment]**
- **Current:** message gives Jensen's error bound then says “random weights get no such guarantee.”
- **Fix:** message → **“Jensen bounds the error for the same simplex weights, pointwise even if random; random weights do not automatically preserve unbiasedness.”** Keep the explanation that both compared outputs use the same weights, and the separate conditional-mean requirement E[vhat_s|a]=v_s for unbiasedness. Main fixed-weight sufficient setup remains valid.
- **Reason:** randomness does not invalidate a pointwise convexity inequality. Unbiasedness and changed-attention-weight errors are different claims. E17.

### F11 — Reduce the six-element table page
- **Files / location:** `courses/infotheory/lectures/03-lossy-quantization/problems06-continuous-maxent.html`, S06c,p10,L171; paired note S06c.
- **Type:** design rule. **Blocking:** yes. **[judgment]**
- **Current:** four table rows plus two prose elements =6 body elements.
- **Fix:** combine the two closing statements into one concise takeaway, for example **“Unit conversion preserves the sign; differential entropy is not a stored bit count.”** Preserve all numerical rows/units and the full explanation in the note. Use meaningful emphasis, not a new plain-text paragraph wall.
- **Reason:** DS§1 Priority2 allows at most5; table rows count individually.

### F12 — Remove the prohibited table/equation/highlight combination
- **Files / location:** `courses/infotheory/lectures/03-lossy-quantization/problems07-rate-distortion.html`, S06b,p9,L156; paired note S06b.
- **Type:** design rule. **Blocking:** yes. **[judgment]**
- **Fix:** retain the labelled joint table and row-sum equation; express the conclusion as a short ordinary framing line rather than a third highlighted exhibit. Choose the presentation within the design system and keep total body cost≤5. No mathematical step is removed.
- **Reason:** DS§1 Priority2 explicitly disallows equation block+table+highlight, even when a wrapper/count might appear to fit.

### F13 — Shorten the overflowing equation annotation
- **Files / location:** `courses/infotheory/lectures/03-lossy-quantization/lecture08-turboquant.html`, S12a,p21,L626; paired note S12a,L260.
- **Type:** design rule. **Blocking:** yes. **[judgment]**
- **Current:** the two-line display's “squared norm = sum of squared coordinates” annotation extends outside its math panel. Settled main probe measures1080 available versus1118 scroll width; the print render also shows the spill.
- **Fix:** second annotation → **“(squared norm)”**, or an equally short unambiguous label. Retain both equalities, the exact/fixed-unit-x qualification and full sum explanation in the note. The title already states the vector-to-scalar-sum point.
- **Reason:** fit by removing redundant annotation, not by shrinking type/rhythm.

### F14 — Break the narrow-note cross-term equation into readable steps
- **File / location:** `courses/infotheory/lectures/03-lossy-quantization/lecture05-continuous-quantization-note.html`, S32b,p52,L685.
- **Type:** design rule. **Blocking:** yes. **[judgment]**
- **Fix:** break the long cross-term equality into aligned steps at its equality signs, keeping every term and the matched-variance argument. Preserve native note type size.
- **Reason:** at a430-wide viewport with415 actual content width, this display has367 available versus405 scroll width. A viewport-only check misses it; inspect the actual math container. Main S32b is already split correctly and need not change.

### F15 — Optional clearer title for the input-statistics result
- **Files / location:** `courses/infotheory/lectures/03-lossy-quantization/lecture07-gaussian-scalar.html`, S35c,p61,L1195; paired note S35c,L647.
- **Type:** preference. **Blocking:** no. **[judgment]**
- **Suggestion:** “Averaging Weights Error Directions by the Input Second Moment” → **“The Input Second Moment Weights Error Directions.”** Synchronize the note heading if taken.
- **Reason:** avoids reading “weights” as model parameters in an already weight-heavy context. Slides may accept or decline; the eᵀΣe derivation and non-Hessian qualification are correct.

### F16 — Point to the actual parity table
- **File / location:** `courses/infotheory/lectures/03-lossy-quantization/problems05-mi-bottleneck-note.html`, S07b,p11,L158.
- **Type:** unmet request (companion locator). **Blocking:** yes.
- **Fix:** “the table on page11 lists inputs first” → **“the table on page10 (S07a) lists inputs first.”**
- **Reason:** page11 is the support/complement rule, not the input-first table. E21 requires all split-era internal references to be accurate.

### F17 — Match the root index locators to its advertised concepts
- **File / location:** `OUTLINE.md`, L74, active-W5 row; targets `courses/infotheory/lectures/03-lossy-quantization/lecture05-continuous-quantization.html`, S06b,p8; S08,p11; S30,p48.
- **Type:** unmet request (outline locator). **Blocking:** yes.
- **Fix:** the row “Differential entropy, quantization bridge, Gaussian MaxEnt” currently cites **:299, :337, :924** (bridge, scaling, MaxEnt). Replace with **:237, :299, :924**, then recompute against the final source after edits.
- **Reason:** these point respectively to the definition, bridge theorem and MaxEnt theorem, in the row's stated order. Merely pointing within the file passes lint but not semantic locator review.

## Decisions on work-r1 deviations and plan issues
1. Accept the P1/P5 title shortenings, consistent Θ/f/p_Xhat notation, fixed body-size figure adjustments and scoped contrast fix. Exact plan-title wording is not mandatory when the meaning and ghost-deck arc improve; do not mechanically revert good titles.
2. Accept L06S39c's detailed ε/n/ceiling algebra in the note: main retains the fixed-code existence step, slack choices and operational conclusion, with the preceding bounds explicit. Also accept the reported S05b/P05 explanatory text moves; no required context/proof was lost.
3. Accept 2.047 versus2.0471 rounding. Correct the plan's L05S40 role to **closer**, not divider. Accept D_n as the expected block distortion and its equality to the mean coordinate distortion; no new notation unit is needed.
4. L07S35c's proposed title is a preference (F15), not a plan-compliance block.
5. Accept the inherited primary-source corrections: Appendix B.2/E locators; neutral LongBench naming with the V1/E discrepancy in notes; reported “Average” not asserted to be a plain mean; the2.5-bit illustration's actual2.25 arithmetic; sign-quantizer optimality scope; course b≥2 versus the paper's broader stated range. These remain E16/E17, not new research.
6. The d=3 tail calculation is already in E17, so the added check is in scope. It does not prove Gaussian tail domination. The local check additions retain the substantive numerical tests.
7. Report-only correction for work-r2: work-r1 says **five outlines changed**, but the diff has **four**; the course-level OUTLINE was unchanged. Do not rewrite frozen work-r1.
8. Future-folder references remain deferred, not authorization to edit their teaching now: L06 information definition is S09,p15 (broader operational/test-channel bridge S07a–S10,pp10–16). L07 statement is S06,p8; endpoints S11a–S11b,pp16–17; achieving-law sequence S12–S15b,pp18–24; information-versus-operational distinction S16a–S16b,pp25–26. Carry these precise locators to the later W9–W10/W11–W12 clarity jobs together with parent E45.

## Independent checks and review coverage
- Exact commit read through git, archive extracted into reviewer scratch. Child local/origin/GitHub REST head verified8f33cfa; reviewer record copies matched at handoff. Parent/PR86 remains494dec7, open/unmerged; no integration/merge authorized.
- Read all413 main pages and all413 paired note articles (messages, explanations and details), including main proof chains, retained source qualifications and original historical question files. Source register E01–E22 governs; no new literature claim introduced.
- Visually inspected all413 main pages through full-deck live-browser captures/contact sheets. Three P07 capture-animation artifacts on pp3–5 were resolved by inspecting settled print pages; L08p21 was additionally inspected in print. This is **not** a claim to have individually inspected all413 print pages.
- All eight PDFs generated with the expected counts65/74/66/81 and29/27/32/39. Main DOM checks covered1280×720, rendered math, slide/footer geometry and counters; note checks covered every article at430 viewport/415 actual content width. F13 is internal equation spill even though leaf bounds stayed inside the overall slide; F14 is a genuine horizontal math scroller. No KaTeX errors were found. Capacity audit finds F11/F12 independently of overflow.
- All six scoped numerical suites rerun and pass. P07's generated SVG was captured in memory and matches committed bytes. All16 HTML lints pass. Scoped outline-lint:0 stale/missing;3 pre-existing ambiguous-basename warnings in the **unchanged** course OUTLINE (main.tex/macro.tex), not new blockers.
- All139 leaf section/proof pointer starts/ends land on the appropriate slide div/closing div; shared semantic pointer review found F17. Counts across28 course main decks are1152=791lecture+361problem. Main/note/plan ID sequences and all413 per-page times match; all248 baseline group budgets and total90/40 targets are unchanged. Student work remains P05:6+6; P06:4+3+6; P07:6+4; P08:3+3+3 minutes.
- Protected diff verified: no change to other teaching, archive, canonical notes, exams/overleaf, figures, reference or shared scripts. W4 leaf status-only update is authorized. Only16 scoped HTML,5 local checks,4 authorized outlines and authorized records changed.

## Next handoff
Implement blocking F01–F14/F16–F17 under plan-v2; record F15's disposition. Re-render changed main pages and their neighbours; inspect changed note articles at actual narrow content width. Preserve IDs/timing unless a justified split is reported. Recompute all affected OUTLINE pointers and note page references, rerun checks, then send exact pushed **work-r2.md**. Copy this frozen review, plan-v2 and current child living files, plus current parent job/evidence, unchanged into the next normal child revision record. Do not copy reviewer scratch. Parent branch/PR86, later-folder teaching and main stay untouched.
