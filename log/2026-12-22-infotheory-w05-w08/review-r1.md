# W5–W8 review — round 1

- Reviewed commit: **727c93540b2f964679e8a832df4bdc1faba980eb**.
- Baseline: **cf4797afc765a9642abb597353da32d24d188d1a**.
- Draft: **3ff01b766d0e4c48bb5e45bfc66c69b0c0a58d28**; verified ID-only commit: **74e998c86f4fb83aad828e880b9b5249ae9559c9**.
- Verdict: **revise**. Round **1 of 3**. F01–F07 block approval; no optional preferences require a response.
- **plan-v2.md is ready with this review.** It clarifies two hypotheses the planner should have made explicit in v1; it does not change the approved argument, depth, packages or time totals.

## What matters
1. **Correct the attention guarantee:** conditioning on weights computed with shared quantization randomness does not preserve unbiasedness (F01).
2. **Make the scalar optimization mathematically well scoped, and normalize the plotted law correctly** (F02–F03).
3. Repair two smaller explanatory overclaims and make the two longest quoted problem statements usable without treating quotation as a density exemption (F04–F07).

Keep the substantial work already correct: the conditioned random-coding argument, explicit backward Gaussian law, Lloyd calculations, separation of finite-dimensional identities from the paper's approximation-based proof outline, source-faithful benchmark caveats, and complete historical solutions. The live decks and narrow notes are generally clean. This is a bounded revision, not a rewrite.

## Review performed
**Content/source pass:** read all 246 main slides and all 246 note articles at the exact commit; checked against Albert's requests, pinned course/exam sources and the published TurboQuant PDF, then the design rules and plan. Historical units/subparts/hypotheses are correct, including P06 nats and P08 bits per vector. The selected proof depth and repeated theory/application structure are retained.

**Presentation pass:** navigated all 246 live pages at 1280×720 after animations, captured each unique slide ID, and visually inspected every page through contact sheets with full-size follow-up for dense/ambiguous pages. No detected live overflow, KaTeX error or citation/counter overlap. Generated all eight complete PDFs (40/44/39/43/18/19/19/24 pages); inspected representative print pages in every deck, including L05 p31, L06 p36, L07 p27, L08 p37, P05 p12, P06 p17, P07 p14 and P08 p21. All 246 note articles were checked at 430px, including all 51 actual KaTeX displays' own widths and paragraph/table overflow; no horizontal overflow detected. Visually inspected a representative note article in each of the eight files.

Mechanical checks:
- All 16 deck/note lint checks pass. Every slide has exactly one matching note ID, same order, no duplicates.
- Every per-slide pace and cumulative elapsed value independently checked: lectures **90/90/90/90**, sessions **40/40/40/40**.
- Stripping only the added `data-slide-id` attributes from all 16 files at the ID commit exactly reproduces the draft. No content hidden in that commit.
- All six scoped numerical checks rerun successfully from an isolated copy (the P07/P08 script writes its generated figure, so it was not run against the exact snapshot). Derivations were read independently; passing arithmetic tests is not a proof of the claims in F01/F04.
- Outline lint: one pre-existing out-of-scope trustworthy-ai absolute-path failure and seven warnings in this mount; no new target-folder pointer failure. This environment difference is not a child-job blocker.
- Baseline-to-target changes stay within the new topic, authorized outlines and job records. Earlier teaching decks, archive, canonical notes/exams/overleaf, reference and shared scripts are unchanged.
- Tracked plan-v1/evidence matched working copies before E16–E18 were appended. Tracked requests are unchanged C01–C22; working requests append Albert's new C23 only.

Reviewer scratch is under `jobs/2026-12-22-infotheory-w05-w08/render-r1/`: exact snapshot, live/print images, PDFs, contacts and QA reports. **Do not copy scratch into tracked logs.**

## Request coverage
| ID | Result at reviewed commit |
|---|---|
| C01 | W5–W8 refactor implemented; approval pending findings |
| C02 | Four scheduled 120/60 weekly pairs represented |
| C03 | Key concepts, examples and main proofs present |
| C04 | M26 P1(1–2), F26 P1(a–c), F24 P1/P3, F26 P2(a–c), with authentic work pauses and solutions |
| C05 | Important selected core; peripheral units excluded |
| C06 | Narrow/deep proof treatment retained; no added advanced unit |
| C07 | Weight quantization and attention-cache applications present; F01 must correct the guarantee |
| C08 | Previously completed archive preserved |
| C09 | Approved course plan followed for this topic |
| C10 | Not generative-model heavy |
| C11 | Theory/application pairings recur within lectures |
| C12 | Completed in approved W1–W3; unchanged, not repeated here |
| C13 | Lossy compression, quantization, TurboQuant and LLM cache/weight applications present; approval pending findings |
| C14 | Brief diffusion reserved for W13–W14; not claimed complete here |
| C15 | P05 explicitly consolidates W4; other sessions use current/prior taught material |
| C16 | Actual slide implementation supplied |
| C17 | Correct third topic folder; later folders held |
| C18 | Four lecture/problem pairs, all with companion notes |
| C19 | Authored 90/40 targets independently verified; preserve them |
| C20 | Sequential branch from approved W4 checkpoint; commits made; no early W9–W14 build |
| C21 | Full independent content and presentation passes completed; another review required |
| C22 | No limit reported/observed; no five-hour recovery timer active |
| C23 | New after this commit: recorded verbatim in parent/child requests; latest SHA reported to Albert as in-review. From now on send a SHA/status pointer after **each new commit**, and immediately upon any actual limit hit |

## Findings and self-contained changes
Line numbers below refer to the reviewed SHA. Preserve stable IDs; use suffix IDs for a split and update notes, elapsed timings, page map and affected outline pointers. `[judgment]` marks an explanation/layout choice for slides to handle directly.

### F01 — Fixed weights are not conditioning on shared randomness
- **Where:** `courses/infotheory/lectures/03-lossy-quantization/lecture08-turboquant.html`, **S36 / p37**, lines797–813; `courses/infotheory/lectures/03-lossy-quantization/lecture08-turboquant-note.html`, **S36 / p37**, lines429–436.
- **Type:** fact. **Blocking: yes.**
- **Wrong:** main `E[ohat_t|a]=o_t` is inferred from unbiased values. The note then explicitly says that when weights depend on the same randomness, “the conditional statement is all the theorem gives.” That conclusion is not supplied by the theorem.
- **Fix:** state **fixed deterministic weights a_s≥0, Σa_s=1**, and that values use the unbiased product variant. Main equation → **E[ohat_t]=Σa_s v_s=o_t**. Keep the pointwise Jensen bound and explicitly include nonnegative weights. Replace the caveat with **“Shared quantization-dependent weights: no automatic unbiased-output guarantee.”** Note message/explanation must agree: random-weight conditioning additionally requires `E[vhat_s|a]=v_s`, e.g. independence from value-quantizer randomness; unconditional unbiasedness does not imply it. Both outputs in the Jensen comparison use the same weights. Do not claim this bounds the error from changing the attention weights themselves. Suggested title [judgment]: **“Fixed Weights Preserve Unbiased Value Averages.”**
- **Reason:** this is the central theory-to-attention boundary. E17 and plan-v2 correct the planner's ambiguous v1 wording; preserve the adjacent fixed-query and softmax caveats.

### F02 — State the finite-second-moment hypothesis
- **Where:** `courses/infotheory/lectures/03-lossy-quantization/lecture07-gaussian-scalar.html`, **S19–S21 / p19–21**, lines367–425; matching `courses/infotheory/lectures/03-lossy-quantization/lecture07-gaussian-scalar-note.html`, **S19–S21**, lines224–255; carry the same scope through S23–S24.
- **Type:** fact. **Blocking: yes.**
- **Wrong:** S19 says “any source distribution”; S20/S21 then optimize at a mean and use variance decomposition without moment hypotheses. For some sources the mean is undefined and every finite-level squared-error cost is infinite.
- **Fix:** S19's scope → **“Squared-error optimization: assume E[X²]<∞.”** Retain the general partition definition. Repeat the hypothesis in the S20 zero-bit statement and S21 centroid statement, alongside positive cell mass. Synchronize note messages/explanations and state that the Lloyd descent argument is under this same finite-moment setup. No new proof or extra distributional example is required.
- **Reason:** the moment condition makes the displayed optimization and conditional centroids well-defined. The Gaussian examples already satisfy it. This also repairs the under-specified v1 row (E17, plan-v2).

### F03 — Label the normalized Gaussian curve with its normalized ordinate
- **Where:** `courses/infotheory/lectures/03-lossy-quantization/lecture07-gaussian-scalar.html`, **S27 / p27**, line541; harmonize **S17 / p17**, line353.
- **Type:** fact / figure consistency. **Blocking: yes.**
- **Wrong:** S27's vertical axis is `D/σ²`, but the curve is labelled `σ²4^(−R)`. Its plotted one-bit value is0.25, independent ofσ².
- **Fix:** the curve label on both slides → **`D/σ²=4^(−R)`** (or `4^(−R)` where the ordinate is already explicit). Leave geometry and values unchanged; keep any corresponding source/figure-generation label consistent.
- **Reason:** normalized and unnormalized distortions must not be interchanged (E08/E18).

### F04 — A fourth moment does not imply Gaussian tail domination
- **Where:** `courses/infotheory/lectures/03-lossy-quantization/lecture08-turboquant-note.html`, **S09 / p10**, line143. Main slide's fourth-moment formula may stay.
- **Type:** fact. **Blocking: yes.**
- **Wrong:** “... strictly below the Gaussian value 3, so the tails are lighter than Gaussian at every d” uses a fourth-moment comparison as a tail comparison.
- **Fix:** replace that inference with **“The standardized fourth moment is smaller than the Gaussian value 3; this does not imply smaller tail probabilities at every threshold. Finite-dimensional coordinates have bounded support and are not exactly Gaussian.”** No added main-slide proof is needed.
- **Reason:** E17 gives the d=3 counterexample at threshold 1; retain the correct bounded-support and limiting-Gaussian statements without a stronger inference.

### F05 — The quarter-coverage number is an ensemble average
- **Where:** `courses/infotheory/lectures/03-lossy-quantization/lecture06-rate-distortion-note.html`, **S26 / p27**, line256.
- **Type:** fact. **Blocking: yes.**
- **Wrong:** “a codebook at the limiting rate covers only about a quarter of source blocks at this n” reads as a property of an arbitrary fixed codebook, whereas the calculation averages iid random candidates.
- **Fix:** that sentence → **“For 24 iid uniform codewords, the expected covered fraction of source blocks, averaged over random codebooks, is about 0.239; individual codebooks need not have that coverage.”** Keep the exact fixed-block hit probability and the asymptotic-versus-finite-n lesson.
- **Reason:** distinguish the random ensemble calculation from a guarantee for one codebook (E15/E18), consistent with the careful later existence proof.

### F06 — Split the bottleneck question into setup and target [judgment]
- **Where:** `courses/infotheory/lectures/03-lossy-quantization/problems05-mi-bottleneck.html`, **S12 / p12**, lines189–200; paired `courses/infotheory/lectures/03-lossy-quantization/problems05-mi-bottleneck-note.html`, S12.
- **Type:** design rule. **Blocking: yes.**
- **Wrong:** the original setup, three alphabets, factorization and requested bound are packed into a long quotation card. A verbatim quotation is not one of DS §1's four bounded density exceptions; keeping all hypotheses does not require one paragraph/page.
- **Fix:** split **S12a “Set Up the Narrow Middle”** and **S12b “Prove the k-State Ceiling”**, preserving all original question wording across the two slides. First show the n→k→m setup; second show the alphabet/factorization statement and target bound. Break at original sentence/semantic boundaries, not arbitrary text halves. Keep the full source/date and complete original in the notes. Share the original **2 minutes**; do not shorten the six-minute work pause or shrink type.
- **Reason:** students should identify the source of the bound before reading its proof target; the exact assessment remains intact.

### F07 — Separate the old RD problem from the added-column question [judgment]
- **Where:** `courses/infotheory/lectures/03-lossy-quantization/problems07-rate-distortion.html`, **S14 / p14**, lines192–202; paired `courses/infotheory/lectures/03-lossy-quantization/problems07-rate-distortion-note.html`, S14.
- **Type:** design rule. **Blocking: yes.**
- **Wrong:** one multi-sentence quotation mixes the original problem, its modification and the question, followed by two more qualifier lines. The work report's blanket “quoted question” density exception is not in DS §1.
- **Fix:** split **S14a “Keep the Original RD Problem Fixed”** and **S14b “Add One Reproduction Choice”**. Preserve the original words across the setup and changed-problem slides, at the “Now suppose...” boundary; use the old/new column exhibit to anchor the second. Keep arbitrary new distortions explicit, and keep all original question text in the paired notes. Share the original **2 minutes**, retaining the four-minute work pause. Do not shrink or compress prose spacing.
- **Reason:** separate what stays fixed from what changes without removing a hypothesis or inventing a new exam subpart.

## Decisions on work-r1 plan issues
1. **Accept total b≥2 on L08 S31.** The paper's broader b≥1 remains noted; the taught derivation invokes the first stage at b−1≥1. No extra zero-bit case.
2. **Accept the Table1 treatment.** Neutral LongBench label, reported Average values, caption/prose mismatch in notes, and exclusion of the incorrect 2.5-bit arithmetic example are all appropriate.
3. **Accept the P07 solution repair.** The derivative establishes t=D rather than assuming budget saturation.
4. **Accept P08's explicit hypotheses and stopping point.** Nonnegative allocations, positive source variances, all endpoint cases and no reverse-water-filling are correct.
5. **Accept “June 2026.”** The source provides no day.
6. **The source traceability is good, but “no unverified facts” is not a review verdict.** Correct F01–F05; no broader literature pass is needed.

Other deviations accepted: the three existing semantic splits and their unchanged timing totals; same-deck forward attribution for Gaussian entropy in L05 S25; instructor-only illustrations and corrected source locators, recorded in E16–E18. The table on P06 S17 has one math block plus four table rows (five body elements); it is not an additional budget failure. No change requested there.

## Revision handoff and next gate
- Continue the existing child branch. Copy **plan-v2.md** and **review-r1.md** unchanged; refresh child job/requests/evidence and parent living job/requests records, including C23.
- Fix F01–F07 with paired-note changes and mapping/timing/outline updates. No permission to alter prior teaching folders or shared assets/scripts. No new course unit, benchmark survey or added time.
- Send slides-review a concise **SHA/status pointer after each new commit**, including record-only commits; distinguish local committed from pushed/in-review. Report any actual limit immediately. The five-hour pause/resume rule remains conditional on a real limit event.
- Send complete work-r2 with exact pushed review SHA, per-finding disposition, changed-ID/page map, all checks and changed/neighbor live/print/narrow-note evidence. The next review is restricted to changes and neighbors plus mechanical regression checks.
- **W9–W14 remain held.** No parent integration, child PR or merge. Approval, pushed child-log-only closeout and exact parent integration must precede the next folder.
