# Review r1 — W13–W14 clarity

- **Reviewed commit:** `9f4839e311203f3513e239e0e33772c80f154d1e` (pushed work-r1); integration `da57285`, package merge `b03e488`.
- **Baseline:** `ce7bf424fe89c3b5d9e6db78419f43b7d994fc8e`.
- **Verdict: revise.** Seven blocking corrections, F01–F07. F08 is optional and does not independently require another round.
- **Continuation:** complete `plan-v2.md` releases this bounded correction round under Albert C27. Preserve the 215-page map, all 132 baseline group budgets and 90/90/40/40 minutes. Parent/PR86 remains at ce7bf42, open and unmerged.

## What matters

1. **Keep the expanded explanation.** Latent laws versus samples, network outputs, training versus generation, and noisy inputs versus known targets are now introduced before the loss formulas. The main proofs and authentic problems remain. All 215 main pages and paired note articles were read, and all 215 main pages were visually inspected.
2. **Finish the readability pass.** Three table slides still exceed the five-element body budget, and L14 p75 still presents four undifferentiated black-text lines. These need small content/hierarchy fixes, not another broad split pass.
3. **Make the proof recap and evidence usable.** The Gaussian-KL recap repeats the outline instead of recovering the chain. The tractability caveat can use our existing scalar oracle; it need not introduce new literature. The supplied diffusion conditional needs its own citation line.

## Albert request coverage

| Comment | Result at this commit |
|---|---|
| C01, C02 | Inherited 14-week course structure preserved; this folder supplies W13/W14. |
| C03 | Main proofs and examples preserved; Gaussian proof recap correction F04 remains. |
| C04 | Final 2025 P3(a–b) and Final 2024 P4 retained with historical wording, solutions and labelled adaptations. |
| C05, C06 | Narrow/deep scope preserved; no new theorem, literature, posterior proof, score/SDE/sampler or benchmark unit. |
| C07 | Fuller latent-model, Gaussian-network, training/generation and denoising context present. |
| C08 | Backup contents and archive layout unchanged. |
| C09 | Approved parent course argument unchanged. |
| C10, C11 | Generative topics remain confined to this final pair; theoretical identities are repeatedly paired with model/training interpretation. |
| C12, C13 | Earlier compression, LLM and quantization applications protected; not rebuilt here. |
| C14 | Brief diffusion core remains exactly 20 minutes within L14. |
| C15 | P13 practices prior W5–W6 rate–distortion; P14 uses L13's bound. No requirement that problems match only the current week. |
| C16, C17, C18 | Authorized sixth folder contains four paired decks; earlier teaching unchanged. |
| C19 | Independently verified 90/90/40/40 minutes, all 132 inherited group budgets, P13 work pauses 4+4 and P14 3+5. |
| C20 | Sequential child work/review maintained; parent integration not yet authorized. |
| C21 | Full first clarity review complete; bounded second round released. |
| C22 | No actual usage-limit event; no five-hour pause triggered. |
| C23 | Received commits verified and reported to Albert; report distinguishes draft/review from approval. |
| C24 | Structurally done: 132 → 215 paired pages, L13/L14/P13/P14 = 63/77/38/37. F01–F04 finish table density/proof recovery. |
| C25 | Done: richer context and mechanism, not additional generative topics. F05 repairs the tractability explanation/source trail. |
| C26 | Largely done, but F01–F03 and F07 remain. No font shrink or visible overflow found. |
| C27 | As-needed review continuation honored. Final cumulative audit waits for approval and verified integration. |
| C28 | PR86 metadata updated separately. Eleven named completed remote refs and 41 local refs are independently confirmed absent. Five active W13–W14 refs remain until approved integration; see cleanup scope below. |

## Findings — mandatory corrections

All line numbers refer to the reviewed SHA. Each item is a **[judgment]** content/design correction for slides to handle directly. No new package build is required. Keep correct mathematical content, native type and qualifications; do not solve these by tightening prose spacing or shrinking type.

### F01 — The binary-model table slide has six body elements
- **Where:** `courses/infotheory/lectures/06-vae-diffusion/lecture13-variational-inference.html`, **S07a, p10, L277–289**; paired note **S07a, p10, L135–141**.
- **Type:** design rule. **Blocking: yes.** [judgment]
- Count: introductory paragraph + three table rows (including header) + normalization paragraph + muted remark = **6**, against DESIGN_SYSTEM §1 Priority 2's five-element ceiling.
- **Fix:** remove the final main remark “Tractable by design, so every quantity can be checked”; retain it in the paired note, where it already appears. Keep the setup, table and decoder-normalization explanation on main. Result: five body elements.
- **Reason:** retain the mathematical setup while removing repeated narration, not shrinking it.

### F02 — The permutation table needs only one reading cue
- **Where:** `courses/infotheory/lectures/06-vae-diffusion/problems13-ternary-rate-distortion.html`, **S07a2, p10, L193–205**; paired note S07a2, p10.
- **Type:** design rule. **Blocking: yes.** [judgment]
- Count: Point paragraph + four table rows + final muted row example = **6**.
- **Fix:** retain the Point and complete table; move/remove from main the final “Row v=1: inputs u=0,1,2 go to 2,0,1, each value once” sentence. Keep its explicit reading in the note. Result: five body elements; table values and the fixed-v qualifier stay.
- **Reason:** the Point and concrete table already make the permutation visible; the second reading cue is note-level narration.

### F03 — The construction table already carries the choice and its purpose
- **Where:** `courses/infotheory/lectures/06-vae-diffusion/problems13-ternary-rate-distortion.html`, **S19a, p30, L433–444**; paired note S19a, p30.
- **Type:** design rule. **Blocking: yes.** [judgment]
- Count: Point paragraph + five table rows = **6**.
- **Fix:** move/remove from main the prefatory “Build the pair backward: pick V and the noise Z, then U” line; retain that explanation in the note. Keep all four choice/purpose rows, including independence, feasible e*, and maximal entropy. The existing title already identifies the independent choices; S19b defines U next. Result: five body elements.
- **Reason:** do not delete the conditions that close the two gaps merely to satisfy density.

### F04 — The Gaussian proof recap must show the unified chain
- **Where:** `courses/infotheory/lectures/06-vae-diffusion/lecture14-gaussian-vae-diffusion.html`, **S08c, p14, L244–254**; paired note S08c, p14.
- **Type:** design rule. **Blocking: yes.** [judgment]
- Current: four numbered outline labels followed by “The theorem's formula holds,” without the formula. DESIGN_SYSTEM §5 requires the recap to recover the labelled equation chain, not repeat the outline.
- **Fix:** replace the list with one compact, labelled chain connecting the coordinate log-density expectation, its evaluated Gaussian formula, and nonnegativity:
  - `K = sum_j E_{q_j}[ln q_j(Z_j) − ln p_j(Z_j)]` (diagonal factorization / densities);
  - `= (1/2) sum_j (mu_j^2 + sigma_j^2 − 1 − ln sigma_j^2)` (two moments);
  - `>= 0` (ln u <= u−1).
  Keep the exact equality condition `K=0 iff mu_j=0 and sigma_j=1 for every j`. The prior/encoder are the declared standard-normal/diagonal-Gaussian choices; q_j and p_j denote their coordinate laws. Use short relation labels and at most three visual equation lines; do not add another proof unit. Align the paired note with this actual chain, not a repeated list.
- **Reason:** students should be able to reconstruct the proof at its end without jumping back eight pages. Keep the 0.75-minute budget. Plan-v2 corrects plan-v1's underspecified recap instruction.

### F05 — Resolve tractability with the existing oracle, not the plan as evidence
- **Where:** `courses/infotheory/lectures/06-vae-diffusion/lecture13-variational-inference-note.html`, **S06b, p9, L128–131**; main S06b, p9, L263–274 is context and can remain unchanged.
- **Type:** fact. **Blocking: yes.** [judgment]
- Message current: “generally has no closed form, so ln p_theta(x) cannot be evaluated exactly.” Replace with **“A nonlinear decoder generally makes the marginal likelihood and posterior intractable; this motivates a tractable lower bound.”** Do not equate absence of closed form with a universal impossibility of exact evaluation.
- Scope current: “plan row S06 adds linear-Gaussian models … (stated without a source in this lecture).” Replace with the existing **E08 scalar linear-Gaussian illustration, L14 S24a–S24c, pp44–46**: prior Z~N(0,1), decoder X|Z=z~N(z,1), hence X~N(0,2), with posterior Z|X=2~N(1,1/2). This is our checked special case, not a new theorem or attributed paper claim. Keep finite-sum/low-dimensional numerical-integration caveats and do not promise every finite sum is computationally cheap.
- Sources: identify **§2.1 “Problem scenario,” numbered item “Intractability,” PDF p2**, not a section titled “Intractability”; add E08/E17/E27 and the current L14 locator for the tractable exception.
- **Reason:** the classroom claim says tractable cases *can* exist, and the course already demonstrates one. A plan is not evidence; no new literature is needed.

### F06 — Give the supplied conditional its dedicated citation
- **Where:** `courses/infotheory/lectures/06-vae-diffusion/lecture14-gaussian-vae-diffusion.html`, **S33a, p61, L945–952**; paired note S33a, p61.
- **Type:** design rule. **Blocking: yes.** [judgment]
- Current attribution appears only inside “Supplied for t>=2 (Ho et al. Eqs. 6–7).” Retain **“Supplied for t>=2”** in the body and put the source on its own bottom citation line: **Ho, Jain & Abbeel, “Denoising Diffusion Probabilistic Models”, NeurIPS 2020 — Eqs. (6)–(7).** Preserve the pinned v2/full locator in the note.
- **Reason:** DESIGN_SYSTEM §6 requires a dedicated source line. This result is supplied, not proved here. Keep both the positive interior variance and the chosen equal model variance; do not add a posterior derivation.

### F07 — Give the final fixed-noising caveat a readable hierarchy
- **Where:** `courses/infotheory/lectures/06-vae-diffusion/lecture14-gaussian-vae-diffusion.html`, **S39b, p75, L1100–1109**; paired note S39b, p75.
- **Type:** unmet request (C26). **Blocking: yes.** [judgment]
- Current: one lead paragraph, two black bullet lines, and a black Point line. Merely having bullet dots does not give the four lines meaningful hierarchy.
- **Fix:** distinguish the roles **Training**, **Information**, **Model fit**, **Scope** with meaningful emphasis/grouping. Suggested content:
  - **Training:** fixed q has no encoder parameters to train.
  - **Information:** heavy noising can leave little information about x0.
  - **Model fit:** p_theta need not fit the reverse process.
  - **Scope:** a fixed encoder is not a sample-quality guarantee.
  The existing note already uses the cautious “heavily noised x_t may carry little information” interpretation; align main with it rather than implying exact information loss at every finite time. Layout is slides' choice; keep body size, one idea per line, existing 1.25 minutes and no new claim about a universal zero-MI threshold.
- **Reason:** this is precisely Albert's four-plain-black-lines case; the distinction between a design choice and a guarantee should be visible.

## Optional preference — slides decides

### F08 — Match the provenance record's quoted citation to the actual one
- **Where:** `courses/infotheory/lectures/06-vae-diffusion/figures/PROVENANCE-P2.md`, **Use entry L18–19**; main L14 **S28b, p53**.
- **Type:** preference. **Blocking: no.** [judgment]
- The Use entry quotes an arXiv citation ending “Figure 2 (unedited),” whereas the slide uses the venue citation ending “Figure 2 (cropped; external key).” Prefer updating only that quoted Use citation to the actual classroom citation.
- **Reason:** “cropped” and “unedited” are compatible: the figure is extracted from the page, with internal pixels/labels/arrows unchanged. Keep the Treatment statement and crop command. Do not recapture or redraw the PNG.

## Decisions on work-r1

1. **Plan issue 1:** keep the main linear-Gaussian caveat; substantiate it with existing E08/E17 via F05/E27. No new source survey or main proof.
2. **Plan issue 2:** no figure-integrity defect. Accept the actual crop citation and unedited-treatment description; F08 is record consistency only.
3. Accept the reported card-to-display changes, the P13 adapted-hint move, P14 separate row labels and original arrow diagrams, and the compact P14 N=2 identity. Required statements/quotes remain; no type shrink found. L14 S04a's existing scoped math spacing renders clear and keeps its qualifications.
4. Accept the S39b “no encoder parameters” change as the correct fixed-q distinction; F07 addresses its final visual hierarchy/scope. Keep the C label on S40.
5. Source/quote order, current L12 proof locators and L13→L14/P14 references are accepted. The star conditional-independence step and joint outer law remain correct; do not turn this into a Markov exercise.

## Verification scope and results

- Exact candidate and baseline used throughout. Nine requested reviewer record copies were byte-identical before living updates; plan-v1 remains frozen. Pushed child ref is 9f4839e; parent/PR86 remains ce7bf42 and main remains 0f511326363c1080354ebb4b16b13ce89b329de5.
- Full source/note read: 63+77+38+37 =215 paired pages. Full 215-page visual read from exact-snapshot Chromium PDFs at 60 dpi, plus live 1280×720 geometry checks. No visible clipping/overlap, KaTeX error or broken image. Three body-budget failures are listed separately; fit alone is not budget compliance.
- Four numerical suites pass, including preserved numeric/mutation/figure assertions. Three check diffs only adapt split locators/structure and add checks; check-elbo.py remains unchanged. All eight HTML lints pass. Main/note IDs/order and all 132 baseline group timings match; section totals and work pauses match the plan.
- All four notes at actual content width415 have document/scroll width415 and no visible internal horizontal scroller. Hidden KaTeX accessibility math is excluded, not mistaken for visible overflow. Similarly, off-viewport raw SVG paths inside clipped KaTeX glyphs are not actual slide overflow.
- Four candidate print page-1 sizes and text extents exactly match baseline: 960×540; L13/L14 yMax439.691583, P13/P14 yMax411.077326. No deck-wide print shrink.
- Target leaf: 66 inline pointers and 19 section ranges checked; all starts land on slide divs and ranged ends on closing divs. Scoped outline-lint has zero stale pointers/warnings. Final actual child map215 yields candidate course1393=964lecture+429problem across28pairs; integrated parent still1310.
- Protected diff: only target folder, target/root/series outlines, W11 leaf status and authorized log records. Earlier teaching, historical exams, backup, figures' PNGs, reference and shared scripts unchanged. Reviewer scratch is not for tracking.

## C28 cleanup: what is verified versus reported

- Independently confirmed all **41 named completed local refs** and **11 completed remote topic refs** are absent. Parent ce7bf42/main0f51132 preserved; active child9f4839e and c13-p1…p4 retained. Unrelated local branches remain outside cleanup scope.
- slides reports a verified complete 229324438-byte recovery bundle at `/workspace/extra/slides-wt/cleanup/infotheory-refactor-completed-2026-12-23.bundle`, SHA256 `8807208f8a0621f19f0e8958a3aa859c474ff58fc4ab432d3883587d203a717b`, containing all41 original tips, and removal of31 clean inactive worktrees without force. That separate worktree mount is not available to this reviewer; physical bundle integrity/worktree cleanliness are implementation-reported, not independently re-certified here. Retain the bundle.
- Reported remote expected-tip deletion leases are guards on the authorized deletions, not authorization to rewrite parent/main history. No parent advance, main push or merge is authorized by this review.
- After approval, child-log closeout verification and separately ordered parent fast-forward, remove the five remaining current-job refs under the existing C28 plan, preserving their recovery record. Final cleanup and cumulative clarity audit remain pending.

## Next handoff

Implement F01–F07 under plan-v2; take or decline F08 explicitly. Refresh affected notes and semantic outline pointers. Keep counts/timings unless a genuine fit conflict is reported. Copy this frozen review, plan-v2, child living files and parent job/evidence unchanged with the normal revision/report push. Send exact pushed work-r2; next review is changed slides/notes and neighbours, not another full215-page reread. No parent integration yet.
