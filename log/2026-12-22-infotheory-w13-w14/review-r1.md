# Round 1 review — W13–W14

- **Reviewed commit:** `35c623ef4e2c26e6ec752674a4eb2650027f6fa4` (pushed; local/origin agree).
- **Baseline:** `f3c7ef9258f1ba000c378b86a00e039256c9b7d4`.
- **Pre-ID:** `758c50927137dda238dfd1a90d64e6d84d2b1d44`; **ID-only:** `70492495397a71e139b40d0ffb5715c152d76e49`.
- **Verdict: revise. Round 1 of 3.** F01–F10 block approval; F11 is nonblocking presentation feedback. Revision work order: **plan-v2.md**, with E16–E18 appended to evidence.

## What matters
1. **Keep the structure and proofs.** The finite ELBO example, separate prior/posterior KLs, Gaussian derivations, explicit diffusion weights/boundaries, ternary plateau and star-conditional proof are strong. The diffusion connection stays brief, and both historical sessions are genuine cumulative practice.
2. **Correct local mathematical overstatements.** The selected sample reverses one gradient component, not the joint descent direction. Exact reconstruction costs need their sign, constant and expectation; equality and tractability qualifications must survive in summaries and notes.
3. **Finish classroom readability and attribution.** Long verbatim problem paragraphs belong in notes; main statements can be faithful adaptations. Remove compressed prose rhythm, expand the two new acronyms, and repair citation/evidence references. No new theory or extra teaching time is needed.

## Request coverage
“Done” means present in this child's scope; the findings remain its acceptance gate.

| Request | Result |
|---|---|
| C01 | Done in draft: final active topic; previous teaching files protected |
| C02 | Done: two lecture/problem pairs, scheduled120/60, authored90/40 |
| C03 | Present: concepts, examples and selected full main proofs; F01–F05 require local corrections |
| C04 | Done: Final25 P3(a–b), Final24 P4 with statements, solutions and provenance |
| C05 | Done: selected ELBO/Gaussian core, not a broad model catalogue |
| C06 | Done in scope/depth: existing derivations; no new score/SDE/posterior-proof unit |
| C07 | Done: neural variational learning, reconstruction, stochastic gradients and denoising |
| C08 | Previously complete; backup unchanged |
| C09 | Approved parent plan-v4 preserved |
| C10 | Done at course level: generative core confined to the final two weeks |
| C11 | Done: model/ELBO, Gaussian/loss, pathwise/gradient and Gaussian/denoising pairs |
| C12 | Completed W1–W3 material protected; not duplicated |
| C13 | Completed W5–W8 material protected; not duplicated |
| C14 | Done: exactly20 authored minutes of diffusion within L14's90 |
| C15 | Done: P13 uses earlier RD; P14 uses the variational bound, not a new DDPM problem |
| C16 | Done in draft: four main decks and four paired notes |
| C17 | Done: correct sixth topic folder |
| C18 | Done: L13/P13 and L14/P14, all with notes |
| C19 | Done: 38/43/26/25 =132 pairs;90/90/40/40 minutes;8/8 student-work minutes |
| C20 | In progress: W11–W12 gate verified before build; final child still needs approval |
| C21 | In progress: full source/content and rendered-usability passes complete; round2 required |
| C22 | No actual limit event reported or observed; no five-hour timer |
| C23 | Done through handoff: draft/check/ID/report commits reported with local/pushed status; continue |

## Blocking findings
All paths and line numbers refer to the reviewed commit. Each named note is in the same repo-relative topic directory as its main file. Preserve IDs and section minutes; synchronize affected notes, checks and outlines. `[judgment]` identifies wording/content/presentation choices for slides to handle with context.

### F01 — The nonzero derivative needs its hypothesis
- **Type:** fact. **Blocking:** yes.
- **Where:** `courses/infotheory/lectures/06-vae-diffusion/lecture14-gaussian-vae-diffusion.html`, S14/p15, L285–288; paired `lecture14-gaussian-vae-diffusion-note.html`, S14/article15.
- **Wrong:** `2(mu-c) != 0` is asserted without excluding mu=c.
- **Fix:** add **mu != c** to the stated illustration, or present the two derivative formulas separately and say they are **not identically equal**. Keep the parameter-free f/fixed-z distinction; acknowledge the equality at mu=c in the note.
- **Reason:** a motivating counterexample must not assert a false strict inequality (E07/E17).

### F02 — A wrong-sign component is not an uphill joint direction
- **Type:** fact. **Blocking:** yes.
- **Where:** `courses/infotheory/lectures/06-vae-diffusion/lecture14-gaussian-vae-diffusion.html`, S19/p20 L367–375 and S41/p43 L778; paired `lecture14-gaussian-vae-diffusion-note.html`, S19 L243–245, S41 L504; target OUTLINE's L14 argument.
- **Wrong:** the epsilon=1 draw has true gradient(-2,.5) and sampled gradient(-1,-.5). Its negative joint direction has directional derivative **-1.75**, so the displayed component reversal does not establish an uphill joint step. The closing “Uphill sample” answer repeats that inference.
- **Fix:** `[judgment]` retain the table/example; title **“One Draw Can Reverse a Component.”** Point: **“Opposite rho sign: a rho-only update moves uphill, with mu fixed.”** Explain in the note that this coordinate direction has derivative+.25, whereas the joint direction here is locally descending. The general lack of a samplewise descent guarantee may remain, but must not be inferred from joint ascent in this particular draw. Change the closer to ask why the sampled rho component can have the wrong sign.
- **Reason:** unbiasedness, coordinate disagreement and ascent of the full objective are distinct (E17).

### F03 — Preserve the exact Gaussian reconstruction cost
- **Type:** fact. **Blocking:** yes.
- **Where/fix 1:** `courses/infotheory/lectures/06-vae-diffusion/lecture13-variational-inference.html`, S25/p25 L478; paired `lecture13-variational-inference-note.html`, S25. **“Squared error is a log-likelihood only under a Gaussian decoder”** → **“Fixed-variance Gaussian decoder: negative log-likelihood is scaled squared error plus a constant.”** Keep the sign and fixed-variance scope; avoid the unnecessary “only” claim.
- **Where/fix 2:** `courses/infotheory/lectures/06-vae-diffusion/lecture14-gaussian-vae-diffusion.html`, S40/p42 L760; paired `lecture14-gaussian-vae-diffusion-note.html`, S40 L494. **“C is scaled MSE”** → **C is a constant plus scaled expected squared error**. `[judgment]` Rephrase the diagram labels to fit at normal size; do not suppress the constant or expectation from an exact equality.
- **Where/fix 3:** same L14 main, S02/p2 L82: **“Prior KL and reconstruction in closed form”** → **“Analytic prior KL; Gaussian reconstruction loss.”** The nonlinear reconstruction expectation generally still needs estimation.
- **Reason:** the course distinguishes exact objectives, expectations and sampled estimators; its overview and recap must agree with the correct formula on S10 (E06/E17).

### F04 — Qualify intractability, including in note summaries
- **Type:** fact. **Blocking:** yes.
- **Where:** `courses/infotheory/lectures/06-vae-diffusion/lecture13-variational-inference-note.html`, S22/p22 L266; `courses/infotheory/lectures/06-vae-diffusion/lecture14-gaussian-vae-diffusion-note.html`, S04a/p4 L82, S11/p12 L165, S41/p43 L503.
- **Wrong:** posterior gap “is not computable,” factorization “cannot be evaluated,” and any nonlinear decoder “has no such closed form” are universal statements contradicted by tractable cases, including this course's own examples.
- **Fix:** use **generally intractable for neural latent models**, **not needed to evaluate the trainable surrogate**, and **generally no tractable closed-form expectation**. Explicitly retain that the finite and scalar illustrations compute the gap exactly. No computability/complexity theorem is being taught.
- **Reason:** practical intractability is not mathematical impossibility (E03/E06/E08/E17).

### F05 — Distinct objects and tightness conditions
- **Type:** fact. **Blocking:** yes.
- **Where/fix 1:** `courses/infotheory/lectures/06-vae-diffusion/problems13-ternary-rate-distortion-note.html`, S04/p4 L88: **“The random variables U and V are of course not equal”** → **“The random variables need not be equal; U=V is allowed.”** Main S04 already says this correctly.
- **Where/fix 2:** same note, S23/p26 L382: independence alone is not sufficient for tightness. Replace the middle part of the Message with **“the chain is tight when Z is independent of V and H(Z)=phi(D)”**. Preserve both conditions already correctly derived on S10.
- **Where/fix 3:** `courses/infotheory/lectures/06-vae-diffusion/problems14-star-variational-bound.html`, S08b/p9 L190; paired `problems14-star-variational-bound-note.html`, S08b L198: replace literal **K_prior != K_N** with **“Distinct definitions; their values may coincide.”** Keep which variable/model factor/outer law belongs to each term.
- **Reason:** equal alphabets neither force nor prohibit equal variables; two nonnegative gaps must both close; different formulas do not guarantee different values (E12/E13/E17).

### F06 — Adapt the paragraph-heavy question cards
- **Type:** design rule. **Blocking:** yes.
- **Where:** `courses/infotheory/lectures/06-vae-diffusion/problems13-ternary-rate-distortion.html`, S04/p4 L121–128, S05b/p6 L149–156, S17/p20 L330–336; matching notes and source labels.
- **Wrong:** long verbatim setup/hint paragraphs exceed classroom prose density. Clean rendering does not waive DS §1; the plan requires full original wording in notes, not every word on main.
- **Fix:** `[judgment]` use concise **“Adapted from Final 2025, P3(a/b)”** main statements. S04 retains memoryless source, both ternary alphabets, arbitrary source law, Hamming loss; S05b retains the exact lower-bound task and its name; S17 retains uniform source, equality task for **0<=D<=1**, and a concise construction hint. Keep all verbatim wording/key in notes, clearly separate from our corrected/expanded solution. Do not add or omit an exam subpart. If a semantic split is necessary, retain the original row's minutes.
- **Reason:** faithful provenance and readable main slides are compatible. P14 S21a is not rejected just for its word count: its displayed laws and independence/model qualifiers are necessary and legible.

### F07 — Restore normal prose rhythm
- **Type:** design rule. **Blocking:** yes.
- **Where:** the four main files under `courses/infotheory/lectures/06-vae-diffusion/`: `lecture13-variational-inference.html` L35–50 (`vi13-recall`, `vi13-pair`, `vi13-src` prose); `lecture14-gaussian-vae-diffusion.html` L35–51 (`gv14-recall`, `gv14-pair`); `problems13-ternary-rate-distortion.html` L24–31 (`tr13-q`, `tr13-recall`); `problems14-star-variational-bound.html` L24–30/L50 (`sv14-q`, `sv14-recall`, `sv14-law`). Affected slides include the recall, source-key, question and comparison cards, not a single page.
- **Wrong:** scoped rules reduce paragraph margins to zero/small gaps and tighten prose-card padding. DS §1 Priority2 expressly forbids compressing prose vertical rhythm.
- **Fix:** remove the prose-compression overrides and use the standard readable rhythm. `[judgment]` Rephrase or split genuinely packed prose where needed; do not shrink type or replace the same compression with an inline override. Mathematical-display spacing and diagram geometry are not blanket targets of this request. Re-render all affected slides and neighbours; report any mapping changes.
- **Reason:** the design system wins over keeping an initial slide count. F06 provides the main density reduction rather than asking spacing to hide it.

### F08 — Use publication citations and identify crop treatment
- **Type:** design rule. **Blocking:** yes.
- **Where:** `courses/infotheory/lectures/06-vae-diffusion/lecture13-variational-inference.html`, S05/S06/S16/S23/S36 (p5/6/16/23/36), L162/173/322/445/712; `lecture14-gaussian-vae-diffusion.html`, S05/S22/S23/S28/S36b (p6/23/24/29/38), L169/441/488/568/699.
- **Wrong:** main citations use arXiv IDs or unexplained “v11” instead of venue metadata; figure lines say only “unedited,” omitting the crop treatment.
- **Fix:** use **Kingma & Welling, “Auto-Encoding Variational Bayes”, ICLR 2014** and **Ho, Jain & Abbeel, “Denoising Diffusion Probabilistic Models”, NeurIPS 2020**, with the DS §6 short/full tiers as appropriate. Figure citations identify **Figure1/Figure2 (cropped; external key)**. Keep full pinned-version URLs, exact section/equation locators and capture commands in notes/provenance. Preserve the original-diagram label on S23.
- **Reason:** publication metadata and source-image treatment must be traceable and understandable (E18; DS §6). Recheck citation/footer clearance after the longer labels.

### F09 — Expand ELBO and VAE at introduction
- **Type:** design rule. **Blocking:** yes.
- **Where:** `courses/infotheory/lectures/06-vae-diffusion/lecture13-variational-inference.html`, S14/p14 L293, first body use of ELBO; `lecture14-gaussian-vae-diffusion.html`, introductory S01–S04b/p1–5, VAE is used without a body expansion.
- **Fix:** **“evidence lower bound (ELBO)”** in L13's defining body context; **“variational autoencoder (VAE)”** in L14's introductory body context. `[judgment]` Choose the shortest natural phrasing around the existing definition/model choices; do not add a glossary or new slide merely for an acronym.
- **Reason:** notes-only expansion does not satisfy first-use on-slide context (DS §1 rule8; neither acronym is on its exemption list).

### F10 — Correct evidence and final-section pointers
- **Type:** fact. **Blocking:** yes.
- **Where/fix 1:** `courses/infotheory/lectures/06-vae-diffusion/problems13-ternary-rate-distortion-note.html`, source references at L42/140/152/166/192/218/230/243/256/269/282/322/335/348/361/374 (S06–S22 as applicable, plus introduction). **E15** is the archive-pitfall/scope entry, not the source for this session's calculation, table or plot. Use **E12** for the historical task/checked solution and **E14** for exhibit provenance, keeping the existing exact exam/check-script locators. Do not change the frozen meaning of E15.
- **Where/fix 2:** `courses/infotheory/lectures/06-vae-diffusion/OUTLINE.md`, L47/66/83/98, final-section ranges currently end at the deck wrapper rather than the closing slide. At this SHA the correct ends are **733,781,404,369** respectively, not738,786,409,374. Recompute from the revised source, not by blindly applying these old numbers. Refresh changed proof/page/source pointers in target/root/series outlines and the P13 “verbatim on main” claim after F06.
- **Reason:** numerical checks are useful only with correct traceability; an index should point to the teaching section it names. Earlier-topic teaching and unrelated outline warnings stay out of scope.

## Nonblocking feedback
### F11 — Give two P14 equations more horizontal room
- **Type:** preference. **Blocking:** no; slides decides.
- **Where:** `courses/infotheory/lectures/06-vae-diffusion/problems14-star-variational-bound.html`, S12/p13 L231 and S21b/p23 L349–352.
- **Observation:** at1280x720 the first formula's measured width is1128 within a1080-wide display area and extends about20 beyond its grey card; the second is1101 in1080 and nearly consumes the right inset. Nothing is clipped by the viewport.
- **Suggested fix:** `[judgment]` break S12's expansion at the addition of the prior term, and shorten S21b's explanatory label to “direct average.” Preserve all factors/numbers and normal type. This feedback alone will not start another review round.

## Decisions on all ten work-r1 plan issues
| Issue | Decision |
|---|---|
| 1. Three Kinds of Terms | Accept: more accurate than “three terms” for an interior sum |
| 2. Generic reverse variance | Accept s_t^2 before the explicitly stated beta-tilde specialization; keep t>=2 and the separate boundary decoder |
| 3. Appendix C.2 | Verified and accepted; E16 records PDFp11/Eq12 and the fixed-tau distinction |
| 4. Fixed-seed Monte Carlo | Accept as supporting estimate only, not proof; existing E07 permits it |
| 5. Fixed tau | Accept as our stated specialization, already within E06 |
| 6. Exact two-gap identity | Accept: it exposes both existing equality conditions, not a new theorem unit |
| 7. Attaining noise law | Accept: required to prove the full D interval; E12 already supplies it |
| 8. Instructor illustrations | Accept: labelled and checked E12/E13 examples, not invented exam questions |
| 9. Quote density | Partly reject: adapt P13 paragraphs per F06; keep necessary mathematical/independence qualifiers in P14, with normal prose rhythm |
| 10. Original solution typos | Accept inside explicitly identified verbatim quotation with explanation; working proof must remain corrected |

## Independent verification and limits of the checks
- Reviewed the exact git archive of35c623e, not a working tree. Read all four main decks and132 paired note articles, the original exam tasks/keys, source evidence and pinned VAE/DDPM derivations. Review order: Albert's requests, sources, design rules, then plan.
- **All132 main pages visually read**, including both original paper crops; representative narrow notes from every deck inspected. All132 note articles probed at430 viewport/415 actual content width: no horizontal scrollers or KaTeX error elements. All eight HTMLs have no unexpected C0 control characters. No type reduction found; prose-rhythm overrides remain F07.
- All four numerical check scripts and all eight HTML lint checks pass. Independent calculation of the gradient-direction distinction is E17. Passing numeric checks did not detect the interpretive errors in F01–F05.
- Live main display-width probe: the two internal overruns in F11; no citation/footer collision detected. The rendered layouts otherwise preserve the main proof chains and substantial readable exhibits. Rendering artifacts during capture were rechecked rather than attributed to deck content.
- ID-only independently verified: stripping264 added attributes from all eight HTML files is byte-identical to758c509. All132 main/note IDs unique and paired in order; actual split map accepted. All section/overall budgets agree with plan; student work totals8/8.
- Target/root/series outline pointers inspected;19 target section ranges checked, with four last-section endpoints addressed in F10. Whole-repo outline-lint in this reviewer environment reports **one pre-existing missing absolute path** at `courses/trustworthy-ai/OUTLINE.md:333` plus7 existing warnings. This is outside the child diff, not a new target defect; work-r1's global “0 stale” result is environment-dependent. Do not repair unrelated files.
- Diff scope is target folder, authorized root/series outlines, prior folder05 status line3 only, and authorized records. No prior teaching, backup, exam, shared reference or shared script changes. No actual usage limit encountered.

## Next handoff
Copy plan-v2/review-r1 unchanged, refresh living child records and parent job header, implement F01–F10, run affected checks and renders, update outlines and mapping, and send exact pushed **work-r2.md**. Reviewer round2 checks changed slides and neighbours; list affected shared-style pages explicitly. Parent remainsf3c7ef9. No child closeout, parent integration, PR or merge authorization.
