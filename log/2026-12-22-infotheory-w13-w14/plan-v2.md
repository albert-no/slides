# Folder 6 work order — version 2

## Changes since version 1
Revision after exact reviewed **35c623ef4e2c26e6ec752674a4eb2650027f6fa4**. This version incorporates decisions on all ten work-r1 plan questions and the concrete changes in **review-r1.md F01–F10**. Audience, argument, selected proofs, historical problems, exclusions and **90/90/40/40 minutes** remain unchanged. The diffusion connection remains **20 minutes within L14**, not an expanded diffusion unit. New evidence: E16–E18.

1. **Preserve the structure and depth.** Accept actual 38/43/26/25 =132 main/note pairs and existing semantic splits. Assigned IDs remain stable; any further necessary split uses suffixes and shares its original row's minutes. No new ID-only commit is needed. The original initial-build instructions below are historical, not an instruction to recreate the branch or reassign IDs.
2. **Qualify the pathwise example.** L14 S14's nonzero derivative comparison requires mu not equal to c. L14 S19 keeps the existing epsilon=1 example and table; its point is a wrong-sign rho component. Explicitly hold mu fixed when calling the resulting update uphill. The selected joint direction is actually a local descent direction. Align S41's prompt/answer and the outline. This repairs interpretation, not the numbers or proof (E07/E17).
3. **Keep exact objective statements exact.** L13 S25 and L14 S02/S40 must distinguish negative log likelihood from squared error and retain scaling, additive constant and expectation. Generic nonlinear expectations/posteriors are generally intractable, not universally uncomputable; the existing tractable illustrations remain valid (E03/E06/E08/E17).
4. **Keep equality conditions literal.** P13 notes S04/S23 must allow U=V and retain both equality conditions. P14 S08b distinguishes definitions of K_prior and K_N without asserting their values can never coincide (E12/E13/E17).
5. **Source wording and readability.** The full original historical questions/keys stay in notes. Adapt the paragraph-heavy P13 S04/S05b/S17 main statements faithfully into short classroom statements, labelled adapted, preserving all hypotheses, tasks, range and qualifiers. This is not permission to invent a new subpart. P14's mathematical target statements and S21a's law/independence qualifiers may stay; raw word counts alone are not rejection criteria. Default prose rhythm and the design system remain mandatory. No shrinking type or squeezing prose to preserve an arbitrary page count.
6. **Accept bounded plan refinements.** L14 S32 “Three Kinds of Terms”; generic model variance s_t^2 before the explicitly stated s_t^2=beta-tilde_t specialization; Appendix C.2 (E16); supporting fixed-seed Monte Carlo, not proof; fixed tau as our specialization; P13 S10's exact two-gap identity; the explicit attaining noise law; and the already-labelled instructor examples are all accepted. The two extra parentheses in the original P14 solution may remain inside the explicitly identified verbatim quotation, not working algebra.
7. **Improve traceability without new research.** Use verified venue citations on main slides (E18), full version locators in notes; identify crops as crops. Expand ELBO and VAE in their introductory body context. P13's source register must use E12/E14 for its calculations/figures, not E15's archive-pitfall entry. Update affected note/page/source/outline pointers and final-section boundaries after revision.
8. **Scope and record handling.** Continue on the existing child branch from reviewed35c623e. Only target content/checks/assets and authorized root/series/leaf outlines may change; previous-folder05 OUTLINE status-line exception remains the only earlier-topic teaching-index exception. All other earlier teaching/assets/backup/exams/shared reference/scripts remain protected. Copy this frozen plan and review unchanged, refresh living child job/requests/evidence and the parent job header with the next revision record. No child closeout, parent integration, PR or merge yet. Report every new commit or actual limit per C23.

## Revised slide-level acceptance (overrides retained rows below)
All required content/qualifiers are **must**. Wording and final presentation are **slides decides** within design rules. The review gives exact current locations and proposed replacements; do not treat this table as markup instructions.

| Package / IDs | Required point and exhibit | Notes / evidence | Time and acceptance |
|---|---|---|---|
| P2 / L14 S14 | Changing the sampling law contributes a derivative; retain the quadratic, qualify the nonzero comparison | State the mu=c exception; E07/E17 | Original2 minutes; no false strict inequality |
| P2 / L14 S19, S41 | Proposed S19 title: “One Draw Can Reverse a Component”; keep numeric table, specify rho-only update with mu fixed | Explain component versus joint direction; align closing answer; E07/E17 | Original3/1 minutes; no uphill-joint claim from this draw |
| P1 / L13 S25; P2 / L14 S02, S40 | Likelihood choice defines reconstruction; fixed Gaussian NLL is scaled error plus constant, C is its expectation | Preserve exact objective versus estimator; E03/E06/E17 | Original minutes; no sign/constant/expectation loss |
| P1 / L13 S22 note; P2 / L14 S04a, S11, S41 notes | Generic neural intractability, not mathematical impossibility | Tractable existing examples still compute G/C; E03/E06/E08/E17 | Main proof content and time unchanged |
| P3 / P13 S04, S23 notes; P4 / P14 S08b | Equal alphabets do not forbid equal variables; tightness needs both gaps zero; distinct KL definitions can yield equal values | E12/E13/E17 | Original times and examples |
| P3 / P13 S04, S05b, S17 | Concise faithful problem statements and target formulas, not long verbatim paragraphs | Full original statements/key remain verbatim in notes; E12 | Original2/1/2 minutes; all original tasks and D range retained |
| P1–P4 / all affected source cards, introductory definitions and source references | Legible normal-rhythm prose; correct short citation and acronym context | E12/E14/E16/E18; DS is authority | No new teaching unit/time; source/counter/outline consistency checked |

P1–P4 retain their disjoint whole-deck ownership from v1, including paired notes and the corresponding local check script. P0 integrates shared outlines, counts, source locators, budgets and any suffix mapping after package edits. **F11 is nonblocking presentation feedback and remains slides' choice.**

## Retained detailed plan
The full v1 plan follows for context and unchanged slide specifications. The v2 amendments above supersede any conflicting shorthand; the branch and initial ID assignment below describe completed work, not new work orders.

# W13–W14 — ELBO, Gaussian VAE and a brief diffusion connection

## Stage-4 work order and scope

**Large / rigorous / approved parent stages1–3.** This plan realizes the final approved topic; it does not reopen the syllabus. Exact baseline **f3c7ef9258f1ba000c378b86a00e039256c9b7d4**, verified W11–W12 closeout and parent integration. Branch **2026-12-22-infotheory-w13-w14**. Target **courses/infotheory/lectures/06-vae-diffusion/**. Audience: AAI5016 master's students with the active prerequisites in E01. Research cutoff2026-12-22; existing course plus its already-selected original VAE/DDPM papers only.

**Argument.** A tractable variational law makes latent-model learning possible, but the bound, its approximation gap and a sampled estimator are different objects. Gaussian choices make the loss and gradient computable. The same algebra explains a short diffusion denoising connection, with its exact weights and boundaries preserved. The theory/application pair repeats within each lecture: finite model→ELBO proof→inference/learning distinction; Gaussian formula→network objective; pathwise proof→stochastic gradients; Gaussian KL→weighted denoising.

**Objectives.** Derive the two ELBO routes and reconstruction/prior-KL form; distinguish prior KL from posterior gap and aggregate mismatch; compute Gaussian KL/reconstruction and a qualified pathwise gradient; assemble VAE training/generation; explain why exact diffusion terms are weighted and not only a simple regression loss. Solve the two genuine historical tasks without adding untaught theory.

**Exclusions.** E15 controls: no bits-back/codec, IWAE/β-VAE survey, collapse mitigation, general covariance theorem, full DDPM posterior derivation, score/Tweedie/DSM/SDE, samplers/guidance or benchmark gallery. Do not import the archive's erroneous collapse-immunity, endpoint or boundary-training claims. Main ELBO/Gaussian/pathwise proofs retain existing depth; diffusion marginal/posterior/decomposition are stated with existing algebra in notes, not another full proof unit.

### Deliverables and budgets

| Package | File stem (main .html plus paired -note.html) | Target IDs | Authored / scheduled minutes |
|---|---|---|---|
| P1 / L13 | `lecture13-variational-inference` | S01–S38 | 90 /120 |
| P2 / L14 | `lecture14-gaussian-vae-diffusion` | S01–S41 | 90 /120; diffusion exactly20 inside90 |
| P3 / P13 | `problems13-ternary-rate-distortion` | S01–S23 | 40 /60;8 student-work minutes |
| P4 / P14 | `problems14-star-variational-bound` | S01–S23 | 40 /60;8 student-work minutes |

Target125 main slides and125 note articles, **260 authored minutes**. Counts/layouts are targets, not caps. Split semantically without reducing type; keep each row's time across its splits, report immutable-ID/page mapping. No content may be added simply to fill the unused scheduled headroom.

| Deck | Section time budget, including divider/closer where allocated |
|---|---|
| L13 | Opening2; Latent Models18; A Bound and Its Gap25; Reconstruction and Rate20; From Bound to Learning25 =90 |
| L14 | Opening2; Gaussian Loss Terms24; Pathwise Gradients20; A Trainable VAE14; A Brief Diffusion Connection20; Reading the Objective10 =90 |
| P13 | Opening1; Error and Lower Bound16; Optimize Error Entropy8; Attain the Bound15 =40 |
| P14 | Opening1; Read the Factorizations10; Expand and Condition22; Check the Identity7 =40 |

The first60 minutes of L14 cover Gaussian VAE/gradients; next20 diffusion; last10 interpretation/synthesis. A required proof that cannot fit is a plan issue to return, not authorization to hide its missing step in notes or expand90 minutes.

## Frozen baseline map and reuse decisions

All paths prefixed by `courses/infotheory/lectures/` unless stated. Target has no old pages/IDs; its leaf OUTLINE is a planned stub. IDs are local to each new deck and pair with notes.

| Baseline source pages / titles | New IDs / use |
|---|---|
| `backup/07-diffusion/diff1-vae-elbo.html` p4–6, Latent-Variable Model / Maximum Likelihood Is Blocked / Plan: A Variational Posterior; L65–87 | L13 S04–S10, general mechanism plus exact finite illustration |
| Same p8–10, Jensen / KL Identity / Same Bound, Different Stories; L98–126 | L13 S12–S20, full main proofs with support/equality and estimator qualifications |
| Same p12–17, Two Seams / ELBO Decomposes / Reconstruction / Gaussian Decoder / Rate vs. Distortion / Why Prior KL=Rate; L137–192 | L13 S22–S28/S31/S37; L14 S10. Repair the equality/units/code-length shorthand |
| Same p19–25, From ELBO to Algorithm through VAE Loss; L203–282; note L50–76 | L13 S30/S33–S36; L14 S04–S26. Main Gaussian/pathwise derivations expanded at existing depth |
| Same p26/L284–290 and note L80–86/L168–174 | Only exact unused-latent condition at L13 S35; omit unsupported immunity/health threshold/mitigation claims |
| `backup/07-diffusion/diff2-diffusion.html` p4–9/L65–138 | L14 S28–S30; stated marginal, known schedule and model choice |
| Same p11–16/L149–197 | L14 S31–S32; brief hierarchy/decomposition with correct boundary expectations |
| Same p19–20/L219–238; primary Ho Eqs7–12 | L14 S33–S36; supplied conditional posterior, proved Gaussian-KL substitution, weights kept |
| Active `05-information-bottleneck/lecture12-supervised-vib.html` S12–S15 | L13 S26–S27 Recall of the proven rate identity; no duplicated proof |
| `courses/infotheory/exam/final25.tex` P3(a–b), L243–271/key278–293 | P13 all content; original statements, no repeated earlier-session question |
| `courses/infotheory/exam/final24.tex` P4, L177–200/key202–214 | P14 all content; full supplied star law and conditional-expectation proof |

Read-side design: PLANNER_BRIEF and DS §§1/2/4/5/6/8/9/10; target/parent and preceding leaf outlines read. Math-heavy exemplar `courses/privacy/lectures/02-generative/diffusion2-ddpm.html` proof-step/recap rhythm inspected; deliberately **do not import its61-slide/full-DDPM scope**. Cross-track mathematics is a corroborating reference, not permission to expand the approved unit.

### Prerequisite and notation contract
- Lectures use **ln/nats**; both problem decks retain exam **log2/bits**. Declare each, including every numerical example. Do not import the L13/L14 nats into P14's historical log2 ELBO.
- L13: generative p(z)pθ(x|z), encoding joint Q=p_data(x)qφ(z|x), aggregate mφ, ELBO Eθ,φ(x) maximized, negative bound J=C+K minimized, posterior gap G. Keep these laws and per-x versus average quantities distinct. L14 uses the same symbols, latent dimension d/input dimension m, encoder σ=e^ρ versus fixed decoder τ.
- L14 diffusion: x0 observed, x1:T latent, β/α/αbar fixed; βtilde for interior posterior/reverse variance; μtilde target/μθ model; ε target/εθ(xt,t) network. Use t≥2 for interior Gaussian KL; treat t=1 decoder separately. Define B negative hierarchical bound and L0/Lt−1/LT with their expectation measures.
- P13: U,V ternary variables, Z=U⊖V, e=P(Z≠0), φ(D) constrained maximum; reserve uniform source for part(b). P14 keeps source superscript indices if useful; an alias x^{n:N} must be explicitly defined. Kprior is not Kn at n=N.
- Recall cards carry prerequisites themselves: KL nonnegativity/Jensen; finite entropy/MI and conditional entropy; RD feasible-set definition; active rate identity. No main-slide “previous week/see lecture” pointers. Notes/OUTLINE carry exact cross-deck locators.

## Request coverage

| Comment | Baseline / interpretation | New coverage | Package |
|---|---|---|---|
| C01 | Refactor course; selected archived core | Entire final topic, protected previous content | P0–P4 |
| C02 | Weekly120+60 schedule | Separate L13/P13 and L14/P14 | P1–P4 |
| C03 | Concepts, examples, main proofs | L13 S12–S24; L14 S04–S20; E04/E08 examples | P1/P2 |
| C04 | Historical problems | F25 P3(a–b), F24 P4 with full solutions | P3/P4 |
| C05 | Keep important topics | E15 exclusions, selected ELBO/Gaussian core | P1/P2 |
| C06 | Narrow/deep, no greater depth | Existing proof chains; diffusion statement/substitution boundary | P1/P2 |
| C07 | Deep-learning application | L13 S30–S36; L14 S21–S36 | P1/P2 |
| C08 | Archive01–08 | Already complete; backup unchanged | P0 protection |
| C09 | Fourteen-week plan | Approved parent plan-v4 preserved | P0 |
| C10 | Not generative-heavy overall | Generative application confined to final two weeks; no survey | P1/P2 |
| C11 | Recurring theory/application | Finite-model/ELBO, Gaussian/loss, pathwise/gradient, Gaussian/denoising pairs | P1/P2 |
| C12 | Entropy/compression/LLM | Completed W1–W3; no duplicate unit | P0 protection |
| C13 | Lossy/TurboQuant | Completed W5–W8; no duplicate unit | P0 protection |
| C14 | Brief diffusion | L14 S27–S36,20 minutes inside90 | P2 |
| C15 | Cumulative problem sessions | P13 revisits W1/W4/W6; P14 applies W13 ELBO, not DDPM theory | P3/P4 |
| C16 | Actual slide creation | Four main decks/four paired notes | P1–P4 |
| C17 | Six requested topic folders | Existing final folder06 | P0 |
| C18 | Weekly lecture/problem files | Delivery table | P1–P4 |
| C19 |90/40 authored duration | Per-row budgets and section totals | P0–P4 |
| C20 | Sequential folders/commits | W11–W12 approved/integrated f3c7ef9 before this work order | P0 |
| C21 | Multiple reviews | Separate complete content/source and rendered-usability passes, max3 rounds | Review gate |
| C22 | Actual limit→5h pause/resume | Parent checkpoint/recovery procedure; no speculative timer | All |
| C23 | Update every commit/limit | One-line commit/status pointers to slides-review, who reports Albert | All |

## Full slide-level specifications

**Priority:** every row's point, required content, scope and evidence are **must**. Titles, exact exhibit presentation and suggested components are **prefer**; slides may improve them without changing meaning. `slides decides` final layouts, splits, diagram placement and visual rhythm within the design system. Each row's note requirement supplements the universal one-article-per-slide contract, not a replacement for full explanation/proof/source locators. No separate tech deck: these are rigorous decks with the selected main proofs on main slides. Original-source quotes in problem notes retain wording; classroom explanations/examples are labelled, not invented old subparts.

Suggested component vocabulary: proof/calculation→math-block; theorem/Recall→card; comparisons→grid-2; method illustration→diagram-flow or figure; one takeaway→highlight when useful. These are suggestions, not markup/CSS/pixel prescriptions. Every content slide has one legible exhibit and a takeaway title or explicit point; no main prose shrunk. Dense source target statements may split with suffix IDs, preserving scope/time.

### L13 — Variational inference

Files: `lecture13-variational-inference.html`, `lecture13-variational-inference-note.html`.

| ID | Min | Proposed title | Must: point and main exhibit/content | Paired note emphasis | Evidence | Acceptance check | Suggested component |
|---|---:|---|---|---|---|---|---|
| S01 | 0.5 | Variational Inference and Latent Learning | Title: why a tractable bound can train a latent model. | Audience and90-minute target. | E01 | No week-based forward reference. | title-slide |
| S02 | 1.5 | Contents | Four sections: Latent Models; A Bound and Its Gap; Reconstruction and Rate; From Bound to Learning. Declare ln/nats. | Prerequisite map and timing. | E01 | Matches dividers; distinguish distributions and densities. | toc-list |
| S03 | 0.5 | 01 Latent Models | Divider: sampling can be easy while likelihood evaluation is hard. | Section18 minutes including divider. | E02 | No claim of universal intractability. | section-slide |
| S04 | 2 | Generate Easily, Score with Difficulty | Original two-path schematic: sample z then x; likelihood integrates over every z. Point: learning needs the marginal, not just samples. | Define p(z), pθ(x&#124;z), pθ(x). | E02 | Generative law normalized; inference and sampling not conflated. | diagram-flow |
| S05 | 2.5 | A Model and a Recognition Rule | Kingma–Welling Figure1, original crop, external key for solid generative and dashed recognition arrows. Fixed prior is our specialization. | Figure provenance; paper permits parameterized prior. | E02,E14 | Real figure; θ/φ roles and fixed-prior qualifier legible. | slides decides (source figure) |
| S06 | 2.5 | Neural Decoders Complicate the Integral | Exhibit pθ(x)=∫p(z)pθ(x&#124;z)dz with nonlinear decoder as the mechanism. Point: generally no tractable closed form, not never computable. | Tractable special cases; no complexity theorem. | E02 | Model-specific qualification stays on main. | math-block |
| S07 | 3 | A Binary Latent Model | E04 joint table for binary Z/X; prior fair, decoder probabilities .2/.8. Point: this tractable illustration exposes all quantities. | Complete normalized table and x=1 specialization. | E04 | Displayed marginal .5 follows from the table. | math-block |
| S08 | 2.5 | Observation Changes the Latent Law | Bayes calculation from joint(.1,.4) to posterior(.2,.8). Point: posterior and prior answer different questions. | Both x values by symmetry; observed x fixed. | E04 | Correct normalization; prior not called posterior. | math-block |
| S09 | 3 | Choose a Tractable Encoder | One-parameter q(Z=1&#124;x=1)=u, 0<u<1; compare its role with true posterior .8. Exhibit probability bars, not a training result. | Restricted family/amortization need not attain exact posterior. | E03,E04 | q is a law; source support and observed x explicit. | grid-2 |
| S10 | 2 | Two Parameter Sets, Two Jobs | Diagram: θ changes the generative model; φ chooses its approximate posterior. Point: varying φ alone cannot change pθ(x). | Fixed θ versus joint optimization. | E03 | No claim that encoder training necessarily improves likelihood. | math-block |
| S11 | 0.5 | 02 A Bound and Its Gap | Divider: derive the lower bound and identify its exact slack. | Section25 minutes. | E03 | Bound sign and log base clear. | section-slide |
| S12 | 2 | Fix the Support First | Statement card: fixed x, 0<pθ(x)<∞, common positive support and finite log expectations. Point: every ratio and rearrangement has a scope. | Finite positive toy; sufficient density assumptions, no advanced support theorem. | E03 | Importance identity is not asserted for missing variational support. | card |
| S13 | 3 | Proof: Reweight the Latent Sum | Worked integral/sum identity pθ(x)=E_q[pθ(x,z)/q(z&#124;x)]. Point: multiplying and dividing changes measure, not the model. | Expand cancellation under the stated common support. | E03 | Identity shown before applying Jensen. | math-block |
| S14 | 3 | Proof: Apply Concavity Once | Recall concavity of ln; derive E_q ln[pθ(x,z)/q]≤ln pθ(x), defining Eθ,φ(x). Point: expectation of log is tractable surrogate. | Both proof steps and maximize direction. | E03 | Definition, measure and inequality direction correct. | math-block |
| S15 | 2.5 | Constant Ratios Close Jensen | Equality card: ratio constant q-a.s. iff q equals true posterior under stated scope. Point: a matched encoder closes Jensen. | Constant equals pθ(x); strict concavity, not linear log. | E03 | Normalization argument appears in note and short main equation. | math-block |
| S16 | 3 | The Gap Is Posterior KL | Theorem card ln pθ(x)=E+G with G=D(q&#124;&#124;pθ(z&#124;x))≥0. Point: the gap targets the posterior, not prior. | Restate support/integrability and equality as laws. | E03 | Exact identity distinguished from inequality. | card |
| S17 | 2.5 | Proof: Insert Bayes | Expand G=E_q ln[q pθ(x)/pθ(x,z)] and pull out ln pθ(x). Point: one factorization identifies the slack. | Each expectation step; no four-step outline needed. | E03 | All terms finite; KL order correct. | math-block |
| S18 | 3 | Matching the Posterior Raises the Bound | E04 values at u=.5 and .8; exhibit lower-bound/gap bars against fixed ln.5. Point: higher bound can mean only smaller inference gap. | Exact ELBOs and gaps; original illustrative bars. | E04 | Displayed coordinates regenerated; θ held fixed. | math-block |
| S19 | 2.5 | The Model Can Stay Fixed | Use E04 equality ln p=E+G with opposite bound/gap changes. Point: likelihood is unchanged while inference improves. | Separate unrestricted equality from restricted family optimization. | E03,E04 | Not presented as likelihood learning or guaranteed convergence. | math-block |
| S20 | 3 | An Estimate Is Not a Bound | At q=.5, one z=1 draw gives ln.8>ln.5 while exact E is below. Point: Monte Carlo is unbiased, not a samplewise certificate. | Both draws and their average. | E04 | Distinguish sampled estimator from E; no fabricated experiment. | math-block |
| S21 | 0.5 | 03 Reconstruction and Rate | Divider: split the joint along prior and likelihood. | Section20 minutes. | E03 | No new generative-model catalogue. | section-slide |
| S22 | 2 | Two Factorizations, Two Questions | One joint-factorization diagram: posterior×marginal names gap; prior×likelihood gives trainable terms. | Use the same normalized joint throughout. | E03 | No second unrelated bound introduced. | diagram-flow |
| S23 | 3 | Proof: Split the Joint | Derive E=E_q ln pθ(x&#124;z)−D(q&#124;&#124;p)=−C−K. Point: prior KL emerges from the other factorization. | All terms/expectation measures expanded. | E03 | Negative ELBO J=C+K, not C−K. | math-block |
| S24 | 3 | Prior KL Is Not Posterior KL | E04 comparison: uniform q has K=0,G>.0; exact posterior has G=0,K>.0. Point: two KLs have different targets. | Actual values and exact equality cases. | E04 | Two distinct comparisons; neither KL silently renamed rate or gap. | grid-2 |
| S25 | 2.5 | Reconstruction Depends on the Likelihood | Binary decoder log-loss from E04; point: reconstruction means scoring the observed x under a normalized conditional law. | Mass versus density; squared error needs a Gaussian likelihood. | E03,E04 | No arbitrary reconstruction error called log-likelihood. | math-block |
| S26 | 3 | Recall: Average Prior KL | Recall R=I_Q(X;Z)+D(mφ&#124;&#124;p), Q=p_data qφ. Point: prior KL upper-bounds representation information after averaging over data. | Map active L12 S12–15; no re-proof. | E05 | Q distinguished from pθ joint; per-x K versus average R. | card |
| S27 | 3 | Aggregate Matching Still Allows Information | E04 posterior encoder across uniform X: m=p, R=I=.192745>0. Point: matching the aggregate does not force each conditional to match. | Contrast independent q=p, R=I=0. | E05 | Finite joint check; equality attaches to the rate bound. | math-block |
| S28 | 3 | A Rate Term Is Not a Bitstream | Original diagram separates variational objective, representation law and an absent coding implementation. Point: the formula does not itself encode a continuous latent. | No bits-back/codec unit; units nats, operational limits explicit. | E05 | Does not claim file savings or violate the earlier coding results. | diagram-flow |
| S29 | 0.5 | 04 From Bound to Learning | Divider: turn the bound into a shared inference-and-generation objective. | Section25 minutes including closing. | E02,E03 | Application returns to the proved quantities. | section-slide |
| S30 | 3 | Amortize Inference Across Data | One shared network qφ(.&#124;x) serves multiple inputs; original function map. Point: sharing φ replaces separate inference parameters per observation. | No claim of exact posterior fitting or approximation-gap theorem. | E02 | Encoder outputs distribution parameters, not likelihood pθ(x). | math-block |
| S31 | 3 | Optimize the Negative Bound | J(x)=C+K=−ln pθ(x)+G; empirical average over data. Point: minimizing expected negative ELBO minimizes a likelihood surrogate. | Population, empirical average and sample estimator are distinct. | E03 | Correct optimizer direction; continuous NLL need not be nonnegative. | math-block |
| S32 | 3 | A Higher Bound Can Hide Worse Likelihood | E04 two normalized models at the same x and same uniform q: .2/.8 versus .45/.45. Point: bound improves while model likelihood drops. | Numbers and changed model, not claimed SGD trajectory. | E04 | Both exact bound and likelihood comparisons verified. | math-block |
| S33 | 3 | Training and Generation See Different Inputs | Original two-path diagram: training uses x→q→z→pθ(.&#124;z); generation uses prior z→pθ(.&#124;z). Point: generation does not require an observed input. | Decoder distribution versus its mean/sample. | E02 | No training encoder used as generation prior. | diagram-flow |
| S34 | 3 | Two Networks, One Objective | Original computation graph for reconstruction and prior-KL paths. Point: joint learning updates θ and φ through different dependencies. | Mechanism from original Algorithm1; analytic/sampling details deferred to Gaussian instantiation, not assumed. | E02,E03 | Both loss signs and dependencies visible. | diagram-flow |
| S35 | 3.5 | Zero Prior KL Drops Input Information | Average R=0 iff qφ(.&#124;x)=p a.e.; then I_Q=0. Point: unused latent is an exact limiting configuration, not a universal training prediction. | I=0 alone need not give R=0; cut health thresholds/mitigation catalogue. | E05,E15 | Averaging/a.e. qualifier and implication direction explicit. | math-block |
| S36 | 2.5 | Gaussian Choices Make Training Concrete | State standard-normal prior, diagonal-Gaussian q with positive scales, fixed-variance Gaussian likelihood. Point: distribution choices turn terms into computable formulas. | No Gaussian-KL/pathwise proof here; define σ versus decoder τ. | E06 | Statement only, no unsupported closed-form claim for arbitrary q. | math-block |
| S37 | 2.5 | One Bound, Two KL Roles | Single closing equation map: E=ln p−G=−C−K; average K=I+aggregate mismatch. Point: one objective, distinct gaps. | No second closing-summary table. | E03,E05 | Each law and sign still distinguishable. | math-block |
| S38 | 1 | Questions | Closer: bound versus estimate, prior versus posterior target. | Instructor prompts with answers in note. | E01 | Total90; no next-week placeholder. | end-slide |

### L14 — Gaussian VAE and brief diffusion

Files: `lecture14-gaussian-vae-diffusion.html`, `lecture14-gaussian-vae-diffusion-note.html`.

| ID | Min | Proposed title | Must: point and main exhibit/content | Paired note emphasis | Evidence | Acceptance check | Suggested component |
|---|---:|---|---|---|---|---|---|
| S01 | 0.5 | Gaussian VAEs and Denoising | Title: Gaussian calculations make variational training concrete. | 90 minutes; brief diffusion20 within total. | E01 | No new survey scope. | title-slide |
| S02 | 1.5 | Contents | Gaussian Loss Terms; Pathwise Gradients; A Trainable VAE; A Brief Diffusion Connection; Reading the Objective. Declare ln/nats. | Timing and prerequisites. | E01 | Five dividers match exactly. | toc-list |
| S03 | 0.5 | 01 Gaussian Loss Terms | Divider: compute the two terms of negative ELBO. | Section24 minutes. | E06 | Recall rather than re-prove ELBO. | section-slide |
| S04 | 2 | Fix Three Gaussian Choices | Recall J=C+K; choose p=N(0,I), q=N(μ,diag σ²), pθ(x&#124;z)=N(fθ(z),τ²I), σj,τ>0 and τ fixed. | Separate latent/input dimensions; log-scale ρ=lnσ defined. | E03,E06 | All distributions and optimized parameters explicit. | math-block |
| S05 | 2 | Gaussian Prior KL Is Analytic | Theorem K=1/2Σ(μj²+σj²−1−lnσj²). Point: this specific pair avoids sampling the KL. | Source AppendixB; q-to-prior direction. | E06 | No negative-KL sign copied from maximization formula. | card |
| S06 | 2.5 | Proof: Subtract Log Densities | One-coordinate log q−log p, normalization and quadratic terms. Point: common constants cancel, scale normalization remains. | All density constants shown before cancellation. | E06 | Variance versus standard deviation unambiguous. | math-block |
| S07 | 3 | Proof: Take Gaussian Moments | Use E(Z−μ)²=σ² and EZ²=μ²+σ² to integrate the ratio. Point: moments supply the closed form. | Explicit expected quadratic calculation. | E06 | −1 and −lnσ² retained. | math-block |
| S08 | 2.5 | Sum Coordinates, Check Equality | Factorized q/p gives sum; u−1−lnu≥0 and μ²≥0 identify equality μ=0,σ=1. | No assertion that arbitrary covariances factor. | E06 | Formula/equality match the theorem. | math-block |
| S09 | 2 | A Scalar Encoder Pays Two Costs | μ=1,σ=.5 yields K=.818147; separate mean and scale contributions visually. Point: small variance can itself cost prior KL. | Original example; reproduce actual numbers. | E08 | No simulated empirical claim; K nonnegative. | math-block |
| S10 | 3 | Gaussian Reconstruction Is Scaled MSE | Expand normalized Gaussian negative log likelihood, including m/2 ln(2πτ²). Point: MSE equivalence needs fixed τ. | If τ were learned its logarithmic normalization could not be dropped. | E06 | Density/mass distinction and fixed-variance qualifier stay. | math-block |
| S11 | 3 | Expected Error Includes Encoder Variance | Scalar fθ(z)=z: E(x−Z)²=(x−μ)²+σ². Point: reconstructing the posterior mean is not averaging sampled reconstruction error. | x=2,μ=1,σ=.5 gives1.25, not1. | E08 | Expectation versus one deterministic reconstruction clear. | math-block |
| S12 | 3.5 | Shared Covariance Leaves Mean Error | Derive D(N(a,s²I)&#124;&#124;N(b,s²I))=&#124;&#124;a−b&#124;&#124;²/(2s²) by log-ratio and centered moments. Point: this is the same Gaussian calculation reused later. | s>0; cross term has zero expectation. | E06 | Short proof present, not merely a named formula. | math-block |
| S13 | 0.5 | 02 Pathwise Gradients | Divider: parameters move a distribution, not a fixed sample. | Section20 minutes. | E07 | No estimator catalogue. | section-slide |
| S14 | 2 | A Changing Law Has a Derivative | Illustrate ∇φ E_q f versus E_q ∇φ f at fixed z. Point: ignoring q’s dependence loses a derivative. | No blanket claim that differentiation under all expectations is impossible. | E07 | State f fixed with respect to φ for this illustration. | math-block |
| S15 | 2.5 | Separate Noise from Parameters | Gaussian law z=μ+σ⊙ε, ε∼N(0,I); original sampling diagram. Point: trainable deterministic map, parameter-free noise. | Verify induced mean/covariance; φ not applied to noise law. | E07 | σ positive and independent base noise explicit. | diagram-flow |
| S16 | 3 | Proof: Rewrite the Expectation | E_q f=E_ε f(gφ); show change-of-variables or distributional substitution. Point: same expectation, fixed integration law. | Regularity condition for the following derivative stated in main and expanded in note. | E07 | Does not assert interchange without an assumption. | math-block |
| S17 | 3 | Proof: Differentiate the Map | Under the stated domination condition, move derivative inside E_ε and apply chain rule. For ρ=lnσ, ∂ρz=σ⊙ε. | Jacobian orientation; fixed θ and direct dependence caveat. | E07 | Pathwise derivative chain complete on main. | math-block |
| S18 | 3 | A Quadratic Checks the Gradient | E07 F=(μ−c)²+σ² and gradients2(μ−c),2σ²; example values1.25,(−2,.5). Point: the sampling route agrees with exact differentiation. | Derive using Eε=0,Eε²=1; finite differences. | E07 | Differentiate log standard deviation, not log variance. | math-block |
| S19 | 3 | One Sample Can Point the Other Way | Specified ε=1 gives loss.25 and gradients(−1,−.5). Point: unbiased gradients need not agree in every realization. | Population expectation versus specified draw; no guaranteed descent. | E07 | Opposite log-scale sign correctly interpreted. | math-block |
| S20 | 3 | Decoder Parameters Have a Direct Route | Original dependency diagram for ∇θ fθ(gφ) versus ∇φ via gφ. Point: joint training uses both direct and pathwise gradients. | No stochastic-node differentiation or universal variance claim. | E07 | θ/φ dependencies not dropped or interchanged. | diagram-flow |
| S21 | 0.5 | 03 A Trainable VAE | Divider: assemble expected loss and its estimator. | Section14 minutes. | E02,E08 | No new model variant. | section-slide |
| S22 | 3 | Estimate Reconstruction, Keep KL Exact | Minibatch/one-noise-sample estimator of J; point: its expectation matches the empirical negative ELBO at fixed parameters. | Uniform sampling and gradient regularity; not a realized likelihood bound. | E02,E03,E07 | Analytic K not accidentally sampled or omitted. | math-block |
| S23 | 3 | Two Loss Paths Train the Encoder | Original concrete computation graph: x→μ,σ; ε→z; decoder→NLL; μ,σ→K; sum→gradients. | Source Algorithm1, original equation-faithful diagram, no benchmarking. | E02,E06,E07 | Every module sees the right inputs; signs and paths legible. | diagram-flow |
| S24 | 3 | A Scalar VAE Checks the Whole Loss | E08 expected C1.543939+K.818147=J2.362086 nats. Point: the assembled objective matches independently computed expectations. | Optional exact posterior/NLL/gap oracle; display components with approximation signs. | E08 | Rounded values not asserted as an exact decimal sum. | math-block |
| S25 | 2.5 | Reconstruction and Generation Differ | Original mechanism comparison for x-conditioned q samples versus prior samples through the same decoder. Point: the trained generative law starts from the prior. | Means are not samples; no image-quality theorem. | E02 | Do not compare a deterministic mean to a claimed stochastic law. | grid-2 |
| S26 | 2 | Variance Sets the Relative Scale | For fixed τ, 2τ²J = expected squared error+2τ²K+constant. Point: weighting follows a specified likelihood, not an arbitrary equality to ELBO. | Changing τ changes the model; no β-VAE survey. | E06,E08 | Only parameter-independent constants discarded. | math-block |
| S27 | 0.5 | 04 A Brief Diffusion Connection | Divider: reuse the bound and Gaussian KL, not a new proof course. | This entire section is20 minutes. | E09 | No extra mandatory diffusion material in notes. | section-slide |
| S28 | 1.5 | A Fixed Encoder, Learned Reverse Kernels | Original Ho Figure2 crop with key for q/noising versus pθ/generation. Point: the latent is now a hierarchy. | Canonical figure provenance and reversed visual arrow order. | E09,E14 | Real source figure; arrows and prose use consistent order. | slides decides (source figure) |
| S29 | 2 | Noise Has a Known Marginal | State βt,αt,αbar_t and q(xt&#124;x0)=N(√αbar_t x0,(1−αbar_t)I); show direct ε sampling. Point: training need not simulate every earlier step. | Forward one-step law and short induction in notes; no full main proof. | E10 | No automatic exact standard-normal endpoint claim. | math-block |
| S30 | 1.5 | The Reverse Chain Is a Model | Show p(xT)Πt pθ(x_{t−1}&#124;xt); fixed prior, positive fixed interior variances and separate boundary decoder. Point: learned Gaussian kernels are a modelling choice. | Define t≥2 interior; specialize to βtilde_t when the supplied posterior is introduced at S33. True marginal reverse need not be Gaussian. | E10 | No degenerate βtilde1 decoder or unsupported exact-reversal claim. | math-block |
| S31 | 1.5 | Apply the Same Latent Bound | Set z=x1:T and state B(x0)=E_q ln[q/pθ]≥−ln pθ(x0). Point: this is the ELBO already proved, with more latents. | Full joint laws and fixed-x0 versus data average. | E03,E10 | Correct negative sign; no unintroduced score theorem. | math-block |
| S32 | 2.5 | The Bound Has Three Terms | State B=LT+Σt≥2 L_{t−1}+L0 using named terms and explicit expectation measures. Point: prior, interior and decoder boundary are distinct. | Existing Bayes/telescoping derivation in note; split semantically if needed within time. | E10 | L0 expectation retained and θ-dependence explicit; LT not set to0. | math-block |
| S33 | 2.5 | A Conditional Gaussian Supplies the Target | Supply q(x_{t−1}&#124;xt,x0)=N(μtilde_t,βtilde_tI), βtilde formula and noise-form mean. Point: conditioning on clean x0 makes the training target tractable. | Choose the interior model variance equal to βtilde_t here. Equivalent Eq7 x0/xt coefficients in note; no square-completion proof. | E09,E10 | t≥2; clean x0/ε are target information, not reverse-network inputs. | math-block |
| S34 | 2 | Gaussian KL Becomes Mean Regression | Recall S12 same-covariance result and substitute posterior/model Gaussians. Point: the chosen equal covariance yields weighted mean-square error exactly. | Alternate fixed variance would add a parameter-constant covariance term, not used here. | E06,E10 | 1/(2βtilde_t) retained and expectation named. | math-block |
| S35 | 3 | Predict Noise Through the Mean | Recipe: same known affine mean coefficients, replace sampled ε by εθ(xt,t). Subtract means to derive wt E&#124;&#124;ε−εθ&#124;&#124;². | Define wt and all schedule factors; substitution steps expanded. | E10 | No score/Tweedie derivation; algebra and model input correct. | math-block |
| S36 | 3 | Dropping Weights Changes the Objective | E11 equal-error example: w2=1.25,w3≈.765306; point: unweighted regression is not the full exact ELBO. | Uniform-interior sampling factor T−1; Ho Eq14 includes t=1 separately and its boundary convention. | E10,E11 | Both schedule weights and LT/L0 limitations visible on main. | math-block |
| S37 | 0.5 | 05 Reading the Objective | Divider: interpret what the bound and model choices do, without adding methods. | Section10 minutes including closer. | E10,E11 | No second diffusion unit. | section-slide |
| S38 | 3 | Terminal KL Need Not Vanish | E11 finite schedule and x0=2 yields LT≈1.106590. Point: a fixed endpoint penalty can be nonzero and still constant in θ. | αbarT=.504, q endpoint parameters; small αbar is a deliberate schedule condition. | E11 | Constant versus zero distinguished. | math-block |
| S39 | 2.5 | A Fixed Encoder Is a Choice | Compare learned qφ with fixed q schedule; point: fixed noising removes encoder optimization, not data loss or every possible modelling failure. | Avoid archived collapse-immunity guarantee; no mitigation catalogue. | E09,E15 | No “all latents retain x” or universal superiority claim. | grid-2 |
| S40 | 3 | One Bound, Two Models | Single closing diagram: latent ELBO→Gaussian VAE objective / hierarchy→weighted denoising terms plus boundaries. Point: common algebra, different choices. | Only global summary; no second tool table. | E03,E06,E07,E10 | Main exact-versus-estimated-versus-reweighted distinctions preserved. | diagram-flow |
| S41 | 1 | Questions | Closer with prompts on prior/posterior, sample gradients and diffusion weights. | Answers and teaching boundaries in note. | E01 | Total90, diffusion20 exactly. | end-slide |

### P13 — Historical ternary RD

Files: `problems13-ternary-rate-distortion.html`, `problems13-ternary-rate-distortion-note.html`.

| ID | Min | Proposed title | Must: point and main exhibit/content | Paired note emphasis | Evidence | Acceptance check | Suggested component |
|---|---:|---|---|---|---|---|---|
| S01 | 0.5 | Ternary Rate–Distortion | Title: Final2025 P3(a–b), cumulative entropy/MI/RD practice. | Original source/date;40-minute target. | E12 | No claim of new VAE homework. | title-slide |
| S02 | 0.5 | Contents | Three sections: Error and Lower Bound; Optimize Error Entropy; Attain the Bound. Declare log2/bits. | Prerequisites W1/W4/W6 in notes only. | E01,E12 | Section names/time consistent. | toc-list |
| S03 | 0.5 | 01 Error and Lower Bound | Divider: explain each inequality in the historical chain. | Section16 minutes. | E12 | Original task retained. | section-slide |
| S04 | 2 | Part (a): Ternary Hamming Loss | Source setup: alphabets{0,1,2}, arbitrary U, jointly distributed reproduction V, E d≤D. Point: alphabets agree; random variables need not. | Full source wording and line locator. | E12 | Do not assume uniform U until part(b). | math-block |
| S05 | 2 | An Error Variable Encodes the Goal | Define Z=U⊖V and φ(D)=max_{P(Z≠0)≤D}H(Z); target R≥H(U)−φ(D). Point: convert distortion to an error-law constraint. | Original target and modulo operation. | E12 | φ is a constrained maximum, not presumed formula. | math-block |
| S06 | 4 | Work: Justify the Four Steps | Show original(i)–(iv) chain, split across displays if needed. Students identify definition, bijection, conditioning and constrained maximum. | Four-minute pause; staged hints and complete answer only in note. | E12 | Task visible before worked solution; no invented historical subpart. | math-block |
| S07 | 2 | Proof: Subtracting a Known Symbol Is Bijective | For fixed v, u↦u⊖v permutes{0,1,2}; show permutation exhibit and I=H(U)−H(U&#124;V). Point: conditional entropy is unchanged. | Expand average over v; not unconditional translation with random V. | E12 | Steps(i)/(ii) justified under conditioning. | math-block |
| S08 | 2 | Proof: Remove the Conditioning | H(Z&#124;V)≤H(Z), equality iff Z independent of V. Point: a negative conditional entropy reverses its contribution to the bound. | Entropy/KL equality recall. | E12 | I≥H(U)−H(Z), correct direction. | math-block |
| S09 | 2 | Proof: Use the Distortion Budget | P(Z≠0)=E d≤D gives H(Z)≤φ(D); take infimum over feasible reproductions. Point: every feasible test channel obeys the lower bound. | Feasible-set reasoning, not one selected channel. | E12 | Step(iv) and passage to R(D) both explicit. | math-block |
| S10 | 1.5 | Equality Needs Two Conditions | Exhibit Z independent of V and H(Z)=φ(D). Point: the construction must close(iii) and(iv). | Source hint names(iv), but independence is also necessary for this chain. | E12 | No source alteration; clarify proof requirements. | math-block |
| S11 | 0.5 | 02 Optimize Error Entropy | Divider: solve the maximization already present in the problem. | Section8 minutes; solution elaboration, not new exam part. | E12 | Historical/adjoined labels accurate. | section-slide |
| S12 | 2 | Split Error Occurrence from Error Value | Let e=P(Z≠0); H(Z)=h2(e)+eH(Z&#124;Z≠0)≤h2(e)+e. Point: split nonzero mass equally. | e=0 convention and equality condition. | E12 | Conditional nonzero support has two symbols. | math-block |
| S13 | 2 | The Maximum Stops at Two Thirds | Derivative log2[2(1−e)/e] changes sign at2/3; e*=min(D,2/3). Point: a budget need not be spent. | Endpoints and maximum-entropy interpretation. | E12 | Do not extend h2(D)+D beyond its increasing interval. | math-block |
| S14 | 2.5 | The Entropy Bound Has a Plateau | Piecewise φ(D) and exact generated curve for0≤D≤1. Point: φ saturates at log2 3. | Generator law/domain and derivative; labels readable. | E12,E14 | Actual curve flat after2/3, correct endpoints. | math-block |
| S15 | 1 | At Unit Budget, Use Less Error | Compare e=1 entropy1 with uniform Z entropylog2 3 at e=2/3≤1. Point: forcing equality in the distortion budget is wrong. | This is an instructor check, not source part(c). | E12 | Correct feasible optimum at D=1. | grid-2 |
| S16 | 0.5 | 03 Attain the Bound | Divider: construct a joint law meeting the lower bound. | Section15 minutes including closing. | E12 | Uniform source restriction starts here. | section-slide |
| S17 | 2 | Part (b): Uniform Source | Original task: show R(D)=log2 3−φ(D),0≤D≤1. Point: a matching construction proves optimality. | Full source wording; no omitted high-distortion interval. | E12 | Original range preserved. | math-block |
| S18 | 4 | Work: Build an Independent Error | Students choose V, Z and U=V⊕Z so U uniform and both equalities hold. | Four-minute pause; staged hints in note. | E12 | No answer exposed before pause. | math-block |
| S19 | 2 | Choose the Noise, Then Add It | V uniform; independent Z=(1−e*,e*/2,e*/2); U=V⊕Z. Point: backward construction controls the error and source law. | Joint-law construction, not an actual finite encoder. | E12 | Feasible test channel distinguished from coding implementation. | math-block |
| S20 | 2 | The Construction Preserves Uniformity | Compute P(U=u)=Σv P(V=v)P(Z=u⊖v)=1/3 and H(U&#124;V)=H(Z). | Show independence and the conditional permutation explicitly. | E12 | Both required equalities established. | math-block |
| S21 | 2 | The Ternary RD Formula Follows | Distortion=e*≤D; I=log2 3−φ(D), matching converse. Show piecewise R with zero branch. | D=0,2/3,1 checks; no Fano theorem inserted. | E12 | Lower and upper constructions use same source/distortion. | math-block |
| S22 | 1.5 | A Quarter Error Costs About Half a Bit | E12 D=.25 joint matrix and R≈.523684 bits. Point: the achieved joint law reaches the bound. | Instructor illustration, normalized diagonal/off-diagonal entries. | E12 | Approximation signs and actual matrix checked. | math-block |
| S23 | 1 | Questions | Closer: why conditional bijection, independent error and unused budget matter. | Answers in note; no new homework. | E01,E12 | 40 minutes,8 student-work minutes. | end-slide |

### P14 — Historical star ELBO

Files: `problems14-star-variational-bound.html`, `problems14-star-variational-bound-note.html`.

| ID | Min | Proposed title | Must: point and main exhibit/content | Paired note emphasis | Evidence | Acceptance check | Suggested component |
|---|---:|---|---|---|---|---|---|
| S01 | 0.5 | A Star-Factorized Variational Bound | Title: Final2024 P4, a cumulative ELBO factorization exercise. | 40-minute target; original source/date. | E13 | Not a new diffusion-method lecture. | title-slide |
| S02 | 0.5 | Contents | Read the Factorizations; Expand and Condition; Check the Identity. Declare log2/bits, preserving the exam. | Prerequisite ELBO from L13; no DDPM posterior needed. | E01,E13 | No silent natural-log numerical values. | toc-list |
| S03 | 0.5 | 01 Read the Factorizations | Divider: determine which variables become independent after conditioning. | Section10 minutes. | E13 | No temporal Markov assumption. | section-slide |
| S04 | 2 | The Exam Gives a Star Forward Law | Original product q(x1:N&#124;x0)=Πq(xn&#124;x0) and Gaussian q(xn&#124;x0). Point: all noisy variables condition on clean x0. | Full source wording; nondegenerate variance and finite-expectation working assumptions. | E13 | Do not replace xn&#124;x0 by xn&#124;x(n−1). | math-block |
| S05 | 2 | Conditional Independence Is Not Marginal Independence | Original star diagram from the source factorization. Point: separate draws given x0 may share dependence through x0. | Illustrative graph, not paper performance data; no generic claim of independence without conditioning. | E13,E14 | All conditioning arrows visible. | diagram-flow |
| S06 | 2 | The Model May Use the Whole Tail | Original reverse factorization pθ(xN)Πpθ(x(n−1)&#124;xn:N). Point: retain the supplied conditioning set. | Chain rule versus model choices; arguments need not be indispensable. | E13 | No unsupported shortening to pθ(x(n−1)&#124;xn). | math-block |
| S07 | 1.5 | Recall the Averaged ELBO | Original L=E_q log2[pθ(x0:N)/q(x1:N&#124;x0)]; recall it bounds E_q log2 pθ(x0). Point: use the supplied joint q in every outer expectation. | Fixed-x0 version then data average; samplewise bound not claimed. | E03,E13 | Direction/base/expectation law correct. | card |
| S08 | 2 | Three Groups Form the Target | State reconstruction R, interior negative KL sum and prior negative KL as the original target, with Kprior distinct from Kn. | Full unchanged target in note; split main if needed. | E13 | Both boundary and all n=2…N terms present. | math-block |
| S09 | 0.5 | 02 Expand and Condition | Divider: turn paired log ratios into conditional KLs. | Section22 minutes. | E13 | Proof route stays algebraic. | section-slide |
| S10 | 3 | Work: Pair the Factors | Students expand log numerator/denominator and identify the one unpaired reconstruction factor. | Three-minute pause; hints separate from solution. | E13 | Source task, not new assessment. | math-block |
| S11 | 1.5 | Proof Route: Four Operations | Exhibit target plus four short labels: expand model; pair forward factors; condition on clean variable and tail; collect. | Multi-step proof needs outline before steps. | E13 | One unambiguous route, not a duplicate closing summary. | math-block |
| S12 | 2 | Proof: Expand the Model Log | Separate log pθ(x0&#124;x1:N), interior n≥2 sum and log pθ(xN). Point: reconstruction has no forward counterpart. | Complete factor expansion. | E13 | n=1 separated correctly. | math-block |
| S13 | 2 | Proof: Match Each Forward Factor | Reindex Πq(xn&#124;x0) into xN prior counterpart plus x(n−1),n≥2. Point: every denominator factor is used once. | Signs and finite product indices explicit. | E13 | No missing q(x1&#124;x0) or double-counted q(xN&#124;x0). | math-block |
| S14 | 2 | Proof: Condition on the Clean Variable and Tail | Show q(x(n−1)&#124;x0,xn:N)=q(x(n−1)&#124;x0). Point: the star conditional independence licenses the inner expectation. | This is the critical justification absent from mere log expansion. | E13 | Conditioning includes x0; no marginal independence inference. | math-block |
| S15 | 2 | Proof: Recognize Each Interior KL | Inner expectation of log[pθ/q] gives −D(q(.&#124;x0)&#124;&#124;pθ(.&#124;xn:N)); outer average over q(x0,xn:N). | Write integration variable x(n−1) distinctly from conditioning variables. | E13 | KL order and outer law exact. | math-block |
| S16 | 2 | Proof: Recognize the Prior KL | Average log[pθ(xN)/q(xN&#124;x0)] over xN given x0, then x0; obtain −Kprior. | Do not assume pθ prior fixed unless source states it; here it may be parameterized. | E13 | No “prior term has no θ” copied from the lecture DDPM specialization. | math-block |
| S17 | 5 | Work: Assemble and Check Signs | Students collect R−ΣKn−Kprior and check N=2 index structure. | Five-minute pause with complete answer/hints in note. | E13 | No solution slide prematurely visible. | math-block |
| S18 | 2 | Proof Recap: One Factorization Chain | Single aligned chain from original log ratio to grouped expectations to R−ΣKn−Kprior. Point: conditioning turns the ratios into KLs. | Source identity exactly recovered; no second global recap. | E13 | ≤3 main equation lines or semantic split; expectations never omitted. | math-block |
| S19 | 0.5 | 03 Check the Identity | Divider: validate the algebra on the smallest hierarchy. | Section7 minutes including closing. | E13 | Illustrations explicitly instructor-added. | section-slide |
| S20 | 2 | Two Latents Expose Every Term | Set N=2: R, one interior K2 and Kprior; original-law diagram. Point: even this case needs both KL penalties. | Fixed-x0 versus outer average spelled out. | E13 | Tail in reconstruction is(x1,x2), in interior just x2. | diagram-flow |
| S21 | 2 | A Binary Star Checks the Numbers | E13 original binary illustration: negative L≈1.126187 bits with C≈.484715,K2≈.363400,Kprior≈.278072. Point: direct enumeration matches the decomposition. | Full eight-outcome laws and model likelihood1bit in note; not Gaussian exam data or a training result. | E13 | All nats converted by ln2; rounded parts labelled approximate. | math-block |
| S22 | 1.5 | The Factorization Determines the Proof | Contrast star conditional independence with Markov forward dependence; point: generic ELBO transfers, but the local KL targets depend on q. | No sampler/score theorem; no need for DDPM posterior or telescoping. | E03,E13 | Original task answered, no syllabus expansion. | math-block |
| S23 | 1 | Questions | Closer: which independence licensed the KL, and which variables may the reverse model see? | Answers in note, authentic source retained. | E01,E13 | 40 minutes,8 student-work minutes. | end-slide |

## Packages, authorized files and dependencies

Use four disjoint content packages; parallel workers are optional implementation organization, not permission to draft another topic. slides owns all implementation and integration.

- **P1:** all L13 IDs, its main/note, `checks/check-elbo.py`, L13-specific illustrative assets, and the Kingma Figure1 capture. Depends only on frozen prerequisites and E02–E05. Keep Gaussian statements bounded; do not preempt P2's proofs.
- **P2:** all L14 IDs, its main/note, `checks/check-gaussian-diffusion.py`, L14-specific assets and Ho Figure2 capture. Depends on P1's notation/ELBO contract, not its live source. P1/P2 agree on p,q,C,K,G,J and σ/τ before integration. No full posterior/score derivation.
- **P3:** all P13 IDs, its main/note, `checks/check-problems13.py`, its original numerical figures. Independent of L13; historical proof uses already-taught entropy/MI/RD.
- **P4:** all P14 IDs, its main/note, `checks/check-problems14.py`, its own star/example diagrams. Depends on E03/E13 and L13 ELBO, not on L14 DDPM proof. Keep log2/bits.
- **P0, slides integration only:** target leaf OUTLINE, section counts/TOCs/notes/ID mapping and cross-package terms; `courses/infotheory/lectures/OUTLINE.md` folder06 entry and folder05 approval status; root `OUTLINE.md` new ELBO/Gaussian/pathwise/brief-diffusion proof/example pointers. **Explicit prior-folder exception:** `courses/infotheory/lectures/05-information-bottleneck/OUTLINE.md` **status line3 only** may become approved (reviewed10a3354; closeoutf3c7ef9), retaining links and the remaining line content. No previous teaching/pointer/assets changes.

Create stub target deck entries before authoring, then exact final div-start section boundaries and line locators. A table location must point to the slide element, not its preceding comment. Every actual figure generation/capture path and command is documented in the leaf/notes. No outline should claim an unimplemented check.

**Protected surfaces:** folders01–05 except the status-only exception; all backup originals/notes/assets; other course tracks; canonical `notes/`, `exam/`, `overleaf/`, `reference/`, root shared scripts and design rules. Do not edit source questions or source errors. No extra methods, tests outside target or separate integration-only commit.

### Records and IDs
- Create the child branch from exact baseline. First authorized topic record copies this child job/requests/evidence/plan-v1 unchanged, refreshes current parent job/evidence and completed W11–W12 job.md from working copies. Earlier frozen records unchanged. Do not track research/scratch or copy session output.
- Draft content before IDs; record the exact pre-ID SHA. Then add immutable `data-slide-id` attributes to every main slide and matching note article in **one ID-only commit**, no other change. Check stripped-byte identity, unique/matched order, and report that SHA. Future splits use suffixes, never renumber IDs.
- On every subsequent push refresh living child records and the authorized parent header, copying frozen reviews/plans unchanged when announced. After approval, closeout is strictly child-log-only; parent living refresh waits for the later authorized course-audit record if necessary. No automatic PR/main merge.

## Checks required before work-r1

1. **Source/content pass.** Every original problem and answer independently matched to pinned files. Correct support, log units, inequality directions, parameter dependencies and all E15 pitfalls. The two ELBO KL targets never conflated. Gaussian likelihood normalization and gradient regularity stay visible. P13 covers D through1 with plateau; P14 preserves the star law/whole-tail model and uses conditional independence to justify each inner KL.
2. **Four numerical scripts, scoped under target checks/.** They must be reproducible, assert actual displayed numbers/figure coordinates and include useful failure mutations, not only print expected answers:
   - ELBO: E04 joint/posterior/importance/Jensen/KL/decomposition; both q choices; sampled-estimator counterexample; lower-likelihood/higher-bound comparison; E05 aggregate identity. Random positive finite laws verify the same identities. Flipped sign/swapped KL target/missing support mutation must fail appropriately.
   - Gaussian/diffusion: Gaussian KL versus direct/general formula; scalar reconstruction expectations; μ/log-scale derivative against analytic/finite difference or quadrature; optional fixed-seed MC with tolerance stated, never exact-sample unbiasedness. E08 assembled loss/gap. E10 posterior coefficients versus conditional-Gaussian calculation, mean-KL/noise-MSE equality for random schedules/vectors; E11 weights/terminal KL. Missing1/2, log-variance confusion, removed time weights or t=1 interior division must fail. Compare the actual emitted numerical displays/plot vertices.
   - P13: mod3 bijections and chain on feasible laws; φ piecewise maximum and e* construction for a grid including0,2/3,1; U uniform, distortion≤D and I=bound; exact D=.25 table. Wrong branch beyond2/3 or forcing e=D must be detected.
   - P14: enumerate E13 binary star and normalized model; direct log-ratio expectation equals reconstruction minus conditional KLs/prior. Convert all displayed values to bits; posterior-gap check against known model marginal. Random positive finite star laws validate the identity. A flipped KL sign and an unjustified Markov/independence substitution must fail on a suitable counterexample. Do not claim that merely reversing an index string is a numerical test.
3. **Structural pass.** Counts/paired IDs/counters/section names/notes/elapsed times and student-work pauses consistent. All target HTML lint, unexpected C0 control scan, file links and outline lint. Read notes at narrow viewport with actual content width accounting for scrollbar; check both article and display overflow. Do not fix unrelated pre-existing full-repo warnings.
4. **Independent visual pass.** Executor reads every main page and representative notes at final size, verifies actual paper crops and keys, display math, footer/counter clearance, aspect ratio, no clipped/overlapping content and no prohibited type reduction. Reviewer repeats source/proof and rendered-usability passes at the submitted exact commit; lint alone is not approval.
5. **Scope/record pass.** Diff against exact baseline, not moving main. Confirm protected files unchanged apart from the explicit status line, original questions not counted twice, published figures faithfully cited, every content/source issue reported. No timing or argument change silently resolved by implementation.

## Handoff and completion gate

Send one-line pointers after each new commit/actual limit, distinguishing local/pushed status. On completion supply pushed exact work-r1 SHA, all package/pre-ID/ID commits, actual ID/page/split mapping, timing totals, numerical/render coverage, original-question provenance, figure reproduction/capture commands, and any unresolved plan issue. Announce only complete files.

slides-review reviews up to3 rounds, changed slides/neighbours after the full first pass; preferences alone do not restart a round. An actual limit triggers the parent plan-v4 checkpoint and one five-hour recovery, not repeated retries. No actual limit has occurred.

After exact approval, push the child-log-only closeout; await verification and an exact parent fast-forward work order. After its verified integration, the parent still needs the final course audit before the **single cumulative PR against main**. Audit will cover archive preservation, all14 weekly90/40 pairs, shared outlines, all approved topic ancestry and final records. **Do not create a child PR, merge, push main, force-push or delete branches. Albert alone can order the eventual PR merge.**
