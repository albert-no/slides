# Review r1 — W11–W12 clarity

- **Reviewed commit:** `aa43e23e999631297b1f0c71b0ffb88432f8aae7` (pushed work-r1); content `bc7c3e06c2f2cb48482e4b25ebbfc6221462b3da`.
- **Baseline:** `6a7fd4404d05c74f5cb66094ce7851b63e198395`.
- **Verdict: revise.** Five blocking explanation corrections, F01–F05. F06–F07 are optional preferences and do not independently require another round.
- **Continuation:** complete `plan-v2.md` releases this bounded correction round under C27. No new scope or literature. Parent/PR86 remains at the baseline; W13–W14 clarity stays held.

## What matters

1. **Keep the expanded structure.** The task/encoder/classifier background, separated derivative steps and two loss paths now meet Albert's clarity request. All 199 main pages and all 199 paired note articles were read; all 199 main pages were visually checked. No new density or hard-layout blocker was found.
2. **Correct the explanatory sentences, not the established formulas.** Sufficiency must not exclude other possible tasks; a row factor must not be confused with its reciprocal; label information and sums of marginal entropies must be described accurately. These short sentences currently undermine otherwise correct derivations.
3. **Keep the Monte Carlo qualifier.** E24 explicitly required “generally biased,” not an unconditional statement. The current note dropped that qualification.

## Coverage of Albert's requests

| Comment | Result at this commit |
|---|---|
| C01, C02 | Done in inherited course structure; this folder preserves W11/W12 within the 14-week series. |
| C03 | Main proofs and worked examples preserved and separated into more steps; explanation corrections F01–F05 remain. |
| C04 | Historical P11/P12 questions retained; C15 permits their earlier-week prerequisites. |
| C05, C06 | Narrow/deep scope preserved; no added theorem, Gaussian-KL derivation, gradient proof or benchmark unit. |
| C07 | Expanded supervised representation-learning context and mechanism present. |
| C08 | Inherited backup arrangement unchanged. |
| C09 | Approved parent course plan unchanged. |
| C10, C11 | Task-aware IB followed by supervised VIB, not a new generative-model block. |
| C12, C13 | Earlier integrated folder applications protected; not rebuilt here. |
| C14 | Existing W13/W14 brief diffusion content protected; its clarity work remains a later folder. |
| C15 | P11 uses earlier entropy/KL/MI; P12 earlier DPI. No invented IB homework. |
| C16, C17, C18 | Implementation remains in the authorized fifth topic folder with four deck/note pairs. |
| C19 | Verified 90/90/40/40 minutes, all 123 baseline group budgets and all five work pauses. |
| C20 | Sequential child branch; parent integration not authorized yet. |
| C21 | Full first clarity review complete; correction round released. |
| C22 | No actual quota/limit event; no five-hour pause triggered. |
| C23 | Received commits verified and reported to Albert; work-r1 is not an approval. |
| C24 | Done structurally: 123 → 199 pages, 69/65/33/32, without shortening the work pauses. |
| C25 | Done: input/label/task, stochastic encoder, classifier, shared reference, sampling, losses and prediction introduced explicitly. |
| C26 | Done visually: short units, meaningful emphasis and diagrams replace the old crowded frames. No new text-wall blocker found. |
| C27 | As-needed review continuation honored; next folder awaits this folder's approval/closeout/integration. |

## Findings — mandatory corrections

Line numbers below refer to the reviewed commit. All replacements are **[judgment]** content/wording corrections for slides to handle directly. Preserve displayed correct equations, assumptions, IDs, titles, page counts and minutes unless the stated acceptance check proves a further split necessary.

### F01 — Sufficiency gives no guarantee for other tasks; it does not rule them out
- **Where:** `courses/infotheory/lectures/05-information-bottleneck/lecture11-information-bottleneck.html`, **S19b, p31, L542**; paired `lecture11-information-bottleneck-note.html`, **S19b, p31, L287–288**.
- **Type:** fact. **Blocking: yes.** [judgment]
- Main current: “Not for rebuilding X, and not certified for any other task” → **“No guarantee of recovering X or preserving other tasks.”**
- Note Message current: “Zero relevance loss makes T sufficient for this label Y, and for nothing else.” → **“Zero relevance loss makes T sufficient for this label Y; it does not by itself guarantee input recovery or sufficiency for another task.”** Keep the support-qualified Markov explanation immediately below.
- **Reason:** choosing T = X preserves Y and also permits input recovery; the theorem certifies the chosen label, not exclusivity. Sources E04/E17; clarification E28.

### F02 — Name the normalizer and the reciprocal row factor separately
- **Where:** `courses/infotheory/lectures/05-information-bottleneck/lecture11-information-bottleneck-note.html`, **S32b, p57, L495–496**; context is main **S32a–S32b, pp56–57**.
- **Type:** fact. **Blocking: yes.** [judgment]
- Current Message: “The per-row constant is fixed by sum_t q(t|x)=1: it is Z(x).” → **“Row normalization fixes the multiplicative factor from slide 56 to 1/Z(x).”**
- In the explanation, explicitly identify **Z(x) = sum_t m(t) exp(−beta d_q(x,t))** and that the factor multiplying m(t) exp(−beta d_q) is **1/Z(x)**. Keep the per-x scope. The current main equations already have the correct reciprocal; do not change them.
- **Reason:** the preceding slide introduces a multiplicative row factor, whereas this note calls the constant Z; the proof explanation must distinguish that factor from its denominator. E06/E28; Tishby et al., Eq.16.

### F03 — Restore the qualification on taking the log of a Monte Carlo mixture
- **Where:** `courses/infotheory/lectures/05-information-bottleneck/lecture12-supervised-vib-note.html`, **S06a, p8, L113**.
- **Type:** fact. **Blocking: yes.** [judgment]
- Replace “Monte Carlo estimates of ln m_phi are biased” with **“taking the log of a Monte Carlo estimate of the mixture is generally biased; unbiasedness is not automatic.”** Keep the surrounding “not available in closed form in general” and the tractable-case caveat.
- **Reason:** the unconditional claim is false, e.g. when the sampled conditional value is constant; E24 expressly retained this qualifier. This is not a request for a new Monte Carlo proof or example on the slides.

### F04 — Extra mixture entropy is information learned about the component
- **Where:** `courses/infotheory/lectures/05-information-bottleneck/problems11-js-information.html`, **S12b, p21, L392**; paired `problems11-js-information-note.html`, **S12b, p21, L356**.
- **Type:** fact. **Blocking: yes.** [judgment]
- Main current: “The extra entropy is uncertainty about the component” → **“The extra mixture entropy equals information X carries about the component label.”**
- Note's final sentence current: “the extra entropy of the mixture is uncertainty about which component produced X” → **“the extra mixture entropy is I(X;Z), the information X carries about the component label—not the remaining uncertainty H(Z|X).”**
- **Reason:** identical components give zero extra mixture entropy but one bit of remaining label uncertainty; disjoint components reverse these endpoints. The title, identity and later posterior example are correct and must stay. E13/E15/E28.

### F05 — The bound is a sum of marginal entropies, not the joint entropy
- **Where:** `courses/infotheory/lectures/05-information-bottleneck/problems12-processing-representations.html`, **S11b, p16, L290**; paired `problems12-processing-representations-note.html`, **S11b, p16, L290**.
- **Type:** fact. **Blocking: yes.** [judgment]
- Main “Read it as” current: “Common output plus pair output: at most the two inputs” → **“Sum of output entropies ≤ sum of input entropies.”** This is explanatory text outside the historical quote; the quote remains untouched.
- Note current: “the common output plus the pair output carry at most the entropy of the two inputs together” → **“the sum H(X_12)+H(X_0) is at most the sum of the two marginal entropies H(X_1)+H(X_2), not necessarily the joint entropy H(X_1,X_2).”**
- **Reason:** the retained equality example has left side 4 bits and joint input entropy 3 bits; the bound's right side is 2+2. E14/E28. No change to the historical inequality or proof.

## Optional preferences — slides decides

### F06 — Make the closing bridge specific to the next method
- **Where:** `courses/infotheory/lectures/05-information-bottleneck/lecture11-information-bottleneck.html`, **S39, p68, L1042** (paired note S39, p68).
- **Type:** preference. **Blocking: no.** [judgment]
- Prefer **“Next: variational substitutes for m and b make the neural objective trainable”** over “With unknown laws, a trainable objective must approximate m and b.” Keep the note consistent if taken.
- **Reason:** the desired bridge is this method's construction, not a universal necessity claim about every trainable objective. E11/E22/E24.

### F07 — Make “not computed” explicitly recipe-relative
- **Where:** `courses/infotheory/lectures/05-information-bottleneck/lecture12-supervised-vib.html`, **S33b p56 L1132, S33c p57 L1151**; paired `lecture12-supervised-vib-note.html`, **S33b–S33c pp56–57, especially L576**.
- **Type:** preference. **Blocking: no.** [judgment]
- Prefer **“This recipe evaluates a sampled surrogate, not the two exact MI values”** and **“Not required by this recipe: I_phi(X;T), I_phi(T;Y), m_phi, b_phi.”** Align the note if taken.
- **Reason:** the local five-step recipe supplies the intended scope already, but stating it directly would better preserve E24 and avoid suggesting universal impossibility.

## Work-r1 decisions and plan changes

1. **Do not track `audit-plan/` or `audit-r1/`.** Plan-v1 §6 already excludes reviewer scratch. Only contract job files are copied; there is no reason to add those directories.
2. **Accept** the reported P1 note moves: the frozen-m nuance, detailed joint table and conditional-MI equivalence remain available, while required main equations/premises remain. Accept the SVG viewBox crop and restored S19b/S36a main content.
3. **Accept** P2's finite-quantity qualifier, original illustrative plots, Gaussian training panels, retained ln4 example and E23/E26 locator corrections. No new depth or empirical claim was introduced. The print fix is accepted and independently verified against the baseline on all four decks.
4. **P11 report clarification:** work-r1's “source order” is too broad. The cards preserve the baseline teaching order, not the exam's full order; the note itself correctly explains the reordered fragments at L107–108. Report that distinction in work-r2; do not rewrite frozen work-r1 or reorder the deck. The selected wording and full-original attribution remain accepted.
5. **Accept** P12's restored two “(10 points)” fragments and the colon after “Prove that,” verified against midterm25.tex L274–287. Added source-order/structure tests are appropriate.
6. Plan-v2 changes only the F01–F05 explanation sentences, optional F06–F07 and consequent pointers/records. Keep the current 199-page map and all timing budgets. No new implementation package or global redesign is needed.

## Independent validation

- Exact source review: all four main files and all four notes; the historical source blocks at midterm26.tex L279–345 and midterm25.tex L264–328; existing evidence and original requests; relevant DESIGN_SYSTEM rules and plan. Reopened the primary [IB paper](https://arxiv.org/pdf/physics/0004057) and [VIB paper](https://arxiv.org/pdf/1612.00410v4) for the stationary encoder and supervised mechanism. No new paper or empirical-result claim.
- Visual: all **199** main pages from the exact-commit Chromium PDFs at 60 dpi; no clipped diagram, raw math, overlap or unreadable table detected. Live 1280×720 probes found no visible main element outside its slide or cite/counter collision; counters read 69/65/33/32.
- Print scale: independently regenerated all four baseline PDFs. Page size 960×540 and title-page text extents match the candidate exactly; maximum y is 439.691583 for L11/L12 and 411.077326 for P11/P12. The 5efc9ff fix is effective, not merely a screen-layout fix.
- Narrow notes: at a 430 px viewport, actual root width/scroll width **415/415** in all four; no visible inner scrollers and no KaTeX errors. Main KaTeX and image/font-load checks also pass.
- Numerical/structure: all **four numerical suites**, including retained mutation tests, and all **eight HTML lints** pass. Script changes adapt IDs/locators and add checks; they do not remove the substantive mathematical tests.
- Pairing/timing: 199 main IDs match 199 note IDs in order, note page numbers and cumulative times agree; all **123 baseline group budgets** preserved. Section totals remain L11 2/22/24/34/8; L12 2/14/24/25/25; P11 1/8.5/14.5/16; P12 1/14/15/10. Work pauses remain 2/5/4 and 5/5.
- Outlines: target leaf, series and root lint clean, **0 stale/missing and 0 warnings** in this scoped check. All **18 section ranges** and **42 leaf proof/example pointers** checked at the named slide boundaries, including the two forms work-r1 checked manually. Changed root pointers and current prerequisite locators agree with the decks.
- Inventory: exact child contains **28 pairs, 1310 main/note pages = 905 lecture + 405 problem**. Parent still contains 1234 integrated pages; these candidate counts do not imply integration or approval.
- Protected diff: outside this topic, only authorized root/series pointer and inventory changes, the W9 leaf status line, and authorized log records changed. Earlier/later teaching, canonical exam files, backup, reference assets and shared scripts are unchanged. All eight original reviewer record copies matched before living-file updates.

## Next handoff

Follow plan-v2; push work-r2 with F01–F07 dispositions and the exact reviewed candidate SHA. Recheck only changed main pages and neighbours, plus the changed notes and common integrity tests. Do not fast-forward the parent, edit W13–W14, open another PR or merge. Albert remains the final check on PR86.
