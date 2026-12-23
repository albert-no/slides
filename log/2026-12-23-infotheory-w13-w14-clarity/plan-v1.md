# W13–W14 clarity — plan v1

## 1. Scope, argument and authorization

**Job:** `2026-12-23-infotheory-w13-w14-clarity` — medium clarity pass, under Albert C24–C27 and parent plans v6/v7. **Baseline:** `ce7bf424fe89c3b5d9e6db78419f43b7d994fc8e`, verified integrated parent/PR86 checkpoint. W1–W12 clarity is complete. Create the child branch with the job name from this exact baseline. No new child PR; PR86 stays open/unmerged.

**Audience/mode:** AAI5016 master's students; rigorous theory with approachable application context. **Duration:** L13/L14 each90 authored minutes, P13/P14 each40, within scheduled120/60-minute slots. Diffusion remains a **20-minute connection**, not an expanded course.

**Argument retained:** L13 starts from a probabilistic latent model, makes its quantities concrete with the binary example, proves the ELBO and posterior gap, distinguishes reconstruction/prior KL/information, then reads shared-encoder training and generation honestly. L14 derives Gaussian losses, checks them numerically, proves the pathwise gradient, assembles the trainable VAE, and reuses the same bound/Gaussian KL for weighted denoising. P13 is cumulative ternary rate–distortion practice; P14 applies the variational identity to the historical star-factorized law. Theory, checked examples and application mechanisms remain interleaved.

**Changes:** unfold setup → mathematical operation → interpretation into separate pages. Explain observed data, hidden code, probability-law parameters, encoder/decoder roles and training/generation before formulas. The Gaussian implementation gets parameters → noise → code → reconstruction and KL paths → update. The short diffusion opening explains fixed corruption, available training targets and learned reverse inputs before reading the source diagram. More frames stage the same explanation; no new proof, model family or benchmark.

**Protected:** existing source set, all selected theorem assumptions/main proofs/numerical examples/historical questions, corrections E01–E18 and current scope E22. No IWAE, bits-back coding, Gumbel estimator, collapse mitigation, new architecture/optimizer/benchmark survey, full diffusion-posterior proof, score/Tweedie/SDE/sampler unit, new historical subpart or invented homework. Generative core remains only the last two weeks.

All target file paths below start with `courses/infotheory/lectures/06-vae-diffusion/`. Each stem means main HTML plus paired `-note.html`. Proposed counts **L13/L14/P13/P14=63/77/38/37**, **215 paired pages** instead of132, with **all132 baseline ID-group budgets fixed**. Counts and layouts are targets; design rules win. Exact old titles and pages are in §8; §5 maps every descendant.

## 2. Request coverage and source decisions

| Request | Baseline anchor | Required response | Package |
|---|---|---|---|
| C24 more friendly, stepwise slides | All132 pages, exact trail §8 | Separate law/setup, algebra and interpretation; retain main proof substance | P1–P4 |
| C25 fuller application context | L13p4–10/S04–S10, p30–36/S30–S36 | Observed/latent, normalized prior/decoder/encoder, network parameters, shared inference and generation explained before loss recipes | P1 |
| C25 | L14p4–5/S04a/b, p15–27/S14–S26 | Gaussian parameters/noise/code, exact versus sampled losses, two gradient paths, reconstruction versus generation | P2 |
| C25,C14 | L14p29–38/S28–S36b | Corruption/reverse-learning context and training inputs/targets, before the existing weighted-loss argument;20min unchanged | P2 |
| C26 four-plus plain-black lines | All content, long proof displays/quoted questions/tables | Semantic grouping/emphasis or splits at native type, not cosmetic recoloring or font reduction | All + integrator |
| C01–C03,C05,C06 | Existing syllabus and proof selection | Preserve theory-oriented narrow/deep scope, existing depth,14-week organization and90/40 | All |
| C04,C15 | P13 Final2025 P3(a–b), P14 Final2024 P4 | Genuine cumulative questions, original selected wording/provenance and work-before-solution | P3,P4 |
| C07,C10,C11 | Whole course and final-folder argument | Preserve recurring theory/application pairs; no growth beyond the selected final-two-week generative core | P1,P2 |
| C08,C09,C12,C13 | Archive and earlier folders | No teaching changes outside folder6; retain arithmetic/LLM/perplexity/quantization/TurboQuant material and backup | Integrator |
| C16–C19 | Four target decks/notes | Final folder built only after verified folder5 integration;90/90/40/40 and each section/group/work pause retained | All |
| C20,C21,C27 | Parent v6/v7 | As-needed reviews, pushed child closeout, separately verified parent integration; no automatic merge | Owner / slides |
| C22,C23 | Each new commit / actual agent limit | Exact SHA/local-versus-pushed reporting; actual limit pauses five hours, no speculative limit timer | Owner / slides |

**Source register:** E01–E18 are inherited unchanged with corrections taking precedence; E19–E24 establish this baseline, mechanism, current locators, qualifications and accounting. Primary sources: [Kingma and Welling, ICLR2014, arXiv1312.6114v11](https://arxiv.org/pdf/1312.6114v11), §2.1–2.4, §3, AppendixB/C.2 and Fig1; [Ho, Jain and Abbeel, NeurIPS2020, arXiv2006.11239v2](https://arxiv.org/pdf/2006.11239v2), §2–3.4, Eqs1–14 and Fig2. Existing calculations/figures and exact canonical exams are pinned by E04–E14/E23. No new empirical claim. The plan is not evidence.

**Prerequisites:** recall Jensen/Gibbs, MI/entropy identities, finite entropy maximum and information-RD characterization, not repeat their proofs. L13 recalls L12's qualified rate identity under the encoding joint. L14/P14 recall the qualified L13 ELBO. E21 gives current earlier-deck IDs/pages; integrator recomputes every local reference from the final map. File/deck names live in notes/OUTLINE, not main Recall cards. Diffusion conditional Gaussian is supplied, not newly proved; induction/telescoping/alternative mean coefficients remain note detail. Existing scalar Gaussian, ELBO and historical-solution proofs stay on main.

## 3. Common per-page contract and fixed time budgets

Every §5 row inherits this contract, including unchanged structural pages.

1. **Must [judgment]:** one clear point per page and the listed main exhibit/content. Proposed titles are **prefer [judgment]**; choose a takeaway title or add an explicit short point. Layout/component choice is **slides decides**. Facts, scope, required content and teaching-time changes return as plan issues.
2. **Must:** selected statements, necessary hypotheses and main proof steps remain on main. Notes expand them, not substitute for missing logic. Every off-main trim lands in the paired note in the same edit. Retain original expanded calculations/source details; no technical supplement needed.
3. **Must [judgment]:** native type, one idea/exhibit, meaningful emphasis and clear logical grouping. Follow DESIGN_SYSTEM§1 body/equation capacity; table rows count individually. Do not attach a full table, several formulas and a highlight and call it one element. Split semantic steps, not arbitrary line halves. Four-plus-line plain black prose needs a real readability decision; bolding/recoloring a wall is not a solution.
4. **Prefer:** definition/theorem card, equation-led proof, original object/gradient-flow diagram, checked bar/curve comparison, source-figure reading, historical question/work page. Every content page has an exhibit (equation, table, graph or diagram), not just decorative bullets. Method/law comes before numerical result. Magnitude comparisons favor bars over tables.
5. **Must:** qualified statement → selected proof → interpretation. Continuation titles orient the reader and include a brief recap of the established step. Four-plus-operation proofs get target/route and a local recap (explicitly mapped for Gaussian KL and both historical chains). A local proof recap is not an extra global closing summary.
6. **Must:** existing laws/figures and numerical precision stay. Preserve actual plotted geometry, axes, units, encodings and reproducibility; checks must verify displayed geometry, not only formulas. Source crops remain unedited and correctly attributed with venue/year/FigureN; our diagrams are not paper figures. Figure-reading pages prioritize the figure and body-size key.
7. **Must:** one ordered note article per final main ID, matching title/minutes and cumulative elapsed time. Distinct message → explanation → details/sources for each new page, not duplicated notes. All layers agree on qualifiers. No horizontally scrolling note formulas; preserve literal TeX and inspect rendered math.
8. **Must:** all132 baseline group budgets in §5 sum exactly to their existing values, section totals unchanged. Extra pages stage existing narration, not consume scheduled buffers or student work. If a sequence is genuinely unteachable at its budget, report the issue rather than silently rushing or changing time.
9. **Must:** stable inherited IDs; S07 split→S07a/b, already-lettered S07a split→S07a1/a2. Never reuse an existing ID or renumber others. Main and note split together in content commits; no new ID-only pass. Report actual baseline-ID→descendant-ID→page trail and any extra splits.
10. **Must:** historical quotation fragments remain verbatim across ordered splits; dates/parts/points/bit units and adaptation labels persist. Full originals/key remain in notes, with existing notation/hint/typo explanations. Our assumptions/examples visibly ours. Do not reveal a solution or proof route before its work pause.
11. **Acceptance for every row:** the point/exhibit/evidence agree; main reasoning and scope are intact; typography/render clean; no unreadable prose/math or horizontal notes; source/navigation/IDs/times correct. Lint cannot establish visual quality.

**Uninterrupted student work:** P13S06=4min andS18=4min; P14S10=3min andS17=5min. Their IDs and full durations remain unchanged.

**Fixed section minutes and target page ranges:**
- L13 opening2(pp1–2); Latent Models18(pp3–16); A Bound and Its Gap25(pp17–32); Reconstruction and Rate20(pp33–45); From Bound to Learning including closer25(pp46–63) =90.
- L14 opening2(pp1–2); Gaussian Loss Terms24(pp3–21); Pathwise Gradients20(pp22–37); A Trainable VAE14(pp38–50); A Brief Diffusion Connection20(pp51–70); Reading the Objective including closer10(pp71–77) =90.
- P13 opening1(pp1–2); Error and Lower Bound16(pp3–18); Optimize Error Entropy8(pp19–25); Attain the Bound including closer15(pp26–38) =40.
- P14 opening1(pp1–2); Read the Factorizations10(pp3–13); Expand and Condition22(pp14–28); Check the Identity including closer7(pp29–37) =40.

## 4. Mathematical and application guardrails — must

- Lectures use ln/nats; historical sessions use log2/bits. Keep normalized laws, variable roles and expectation laws explicit. A probability density value is not an outcome probability; continuous C/J/NLL can be negative. KL remains nonnegative.
- ELBO: fixed x with finite positive evidence, common positive support and finite log expectations; E=E_q log(joint/q), ln p=E+G with posterior KL, E=-C-K, J=C+K=NLL+G. Main theorem/Recall cards retain sufficient conditions. Equality q=posterior as laws; K=0 means q=prior, a different target.
- Binary toy and two-model counterexample stay exactly E04. Changing phi at fixed theta changes gap, not likelihood; a larger ELBO across changing models need not mean larger likelihood. Single-draw estimate is not a bound. Restricted family need not attain posterior, nor must its infimum gap be positive merely because every member's gap is positive.
- Rate: Q=p_data q, not model joint; R=I_Q+KL(m||p), under domination/finite R, tight iff aggregate m=p. Tight rate bound does not force every conditional to prior. R0 iff conditionals equal prior a.e., implying I0; converse fails as in E05. No operational bitstream/file-size claim or collapse prediction.
- Neural mechanisms output distribution parameters, not guaranteed posterior/likelihood values. Shared encoder versus per-input fit, sampling versus mean, training versus generation and exact/population/empirical/sampled losses remain separate. No new accuracy/quality/architecture claim.
- Gaussian prior KL needs both standard-normal prior and diagonal Gaussian encoder; rho=ln sigma, not log variance. Decoder tau>0 fixed and distinct from encoder sigma. C includes normalization, scale and expected error; decoding mean generally differs. Preserve the scalar expected loss and oracle NLL/gap E08.
- Pathwise proof uses parameter-free noise and local integrable domination to interchange derivatives. Hold theta fixed when h has no direct phi; direct terms would be needed otherwise. Quadratic derivative can vanish at mu=c. One draw reverses the rho component, not the full joint descent direction (E17). No universal availability/variance-superiority claim.
- Diffusion fixed schedule beta∈(0,1), alpha/alpha_bar, fixed prior; t>=2 chosen reverse variance=tilde_beta>0. t1 decoder separately normalized, never a zero-variance Gaussian. True marginal reverse law need not Gaussian. Supplied conditional target depends on x0; network inputs only noisy x_t,time, not clean x0/true epsilon.
- Preserve B=LT+sum interiors+L0, every outer law, and exact mean-to-noise weight beta^2/[2tilde_beta alpha(1-alpha_bar)]. Uniform interior sampling needs factorT-1. Ho's simplified t1..T convention is distinct. Neither unweighted interior loss nor simplified noise loss is complete B. LT theta-constant is not zero; L0 can train. Small terminal mismatch needs stated schedule/input scope, not an unconditional finite-T guarantee.
- P13: all source laws in(a), uniform in(b); fixed-source information-RD minimum recalled. Conditional mod3 bijection, conditioning inequality and feasible error justify each step. Equality needs independent error and entropy maximization; phi plateaus at2/3 and the budget need not be exhausted. Construction verifies source, distortion and MI. It is a joint/test channel, not finite-length encoder.
- P14: star law gives independence only conditional on clean X0. Whole-tail model may ignore arguments but proof cannot delete them. Pair by inside variable; keep correct negative KL order and joint outer law q(x0,tail), not product marginals. Kprior and K_N are different definitions, not necessarily different values. Exam prior may depend on theta; no “only interiors train” claim. Binary checks in bits, not unconverted nats. Star formula is not silently imported into Markov case.

## 5. Complete slide-level specifications

Each row inherits §3's **must** content/note/acceptance rules. Point is the proposed title; title wording/layout are **prefer [judgment]**, required main content and qualifiers **must**. Exhibit defaults to an equation-led derivation/definition where mathematics is specified, otherwise the diagram/plot/table named in the row. Notes retain expanded explanations/calculations/source details and receive any secondary material moved from main. No tech supplement.

### P1 — `lecture13-variational-inference`: 38 → 63 target pages

| Baseline ID / page / group min | Target ID / page | Proposed title / point | Min | Required main content and exhibit | Evidence |
|---|---|---|---:|---|---|
| S01 / p1 / 0.5 | S01 / p1 | Variational Inference and Latent Learning | 0.5 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |
| S02 / p2 / 1.5 | S02 / p2 | Contents | 1.5 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |
| S03 / p3 / 0.5 | S03 / p3 | Latent Models | 0.5 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |
| S04 / p4 / 2 | S04a / p4 | A Latent Model Draws a Hidden Code, Then Data | 1 | Object-flow: hidden Z from normalized fixed prior p; observed X from normalized learned decoder p_theta(. given z). Define observed/latent and law versus sample before the joint formula. | E02,E20 |
| S04 / p4 / 2 | S04b / p5 | Scoring Data Requires Summing Over Latents | 1 | Contrast sampling with p_theta(x)=integral p(z)p_theta(x given z) dz (sum if discrete). Maximum likelihood scores fixed observed x, not merely a generated sample. | E02,E20 |
| S05 / p5 / 2.5 | S05a / p6 | Read the Generative Direction First | 1.25 | Existing unedited Kingma–Welling Fig1 crop; external key for solid arrows, shaded observed x, latent z and N-copy plate. Our prior is fixed although paper allows parameterized prior. | E02,E14,E18,E20 |
| S05 / p5 / 2.5 | S05b / p7 | Recognition Runs from Data to a Latent Law | 1.25 | Original direction diagram clarifies recognition q_phi(z given x) versus decoder p_theta(x given z). Encoder returns a distribution, not exact posterior, point code or likelihood. | E02,E20 |
| S06 / p6 / 2.5 | S06a / p8 | The Decoder Network Specifies a Probability Law | 1.25 | Mechanism z → nonlinear network → parameters of normalized decoder law. Distinguish parameter/mean output from random data draw; no architecture/quality claim. | E02,E16,E20 |
| S06 / p6 / 2.5 | S06b / p9 | The Marginal Integral Is Generally Not Closed Form | 1.25 | Show marginal integral and shared Bayes normalizer. Neural nonlinear decoders can make integration difficult, not universally impossible; finite and linear-Gaussian cases can be tractable. | E02,E15,E20 |
| S07 / p7 / 3 | S07a / p10 | Start with Two Latent States | 1.5 | Toy fair binary Z, binary X, decoder P(X=1 given Z=0)=.2 and given Z=1=.8. Explain prior and conditional probabilities before multiplying. | E04 |
| S07 / p7 / 3 | S07b / p11 | Multiply for the Joint, Add for the Marginal | 1.5 | All four joint entries .1,.4,.4,.1, total1; at x1 sum .1+.4=.5 and log likelihood ln .5. Capacity-compliant table, not table plus many highlights/formulas. | E04 |
| S08 / p8 / 2.5 | S08a / p12 | Bayes Normalizes One Joint Column | 1.25 | At x1 divide (.1,.4) by positive evidence .5 to get posterior(.2,.8). Explicit order Z0,1 and law normalization. | E04 |
| S08 / p8 / 2.5 | S08b / p13 | The Posterior Is Not the Prior | 1.25 | Prior(.5,.5) versus posterior(.2,.8), before/after observation. Retain x0 posterior(.8,.2) needed for later aggregate calculation. | E04 |
| S09 / p9 / 3 | S09a / p14 | An Encoder Chooses a Distribution over Codes | 1.5 | Define q_u(Z=1 given x1)=u, 0<u<1. Chosen family versus model-determined posterior; u=.8 attains it in this toy, not a general guarantee. | E03,E04,E20 |
| S09 / p9 / 3 | S09b / p15 | A Chosen Encoder Can Miss the Posterior | 1.5 | Preserve checked probability bars for posterior(.2,.8) and uniform q(.5,.5), axes/keys and generator geometry. Illustrative laws, not training result. | E04,E14 |
| S10 / p10 / 2 | S10 / p16 | Only Generative Parameters Change the Likelihood | 2 | Two-role exhibit theta determines joint/marginal/posterior, phi encoder. Explicit fixed-theta scope: changing phi alone cannot change p_theta(x). | E02,E03 |
| S11 / p11 / 0.5 | S11 / p17 | A Bound and Its Gap | 0.5 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |
| S12 / p12 / 2 | S12a / p18 | Fix the Observation and a Common Support | 1 | Fixed x, 0<p_theta(x)<infinity, common positive support of q(. given x) and p_theta(x,.). Explain ratio legality; sufficient, not sharpest scope. | E03 |
| S12 / p12 / 2 | S12b / p19 | Finite Log Expectations Make the Algebra Legal | 1 | Keep both finite log expectations visible. Missing q-support can invalidate full marginal importance identity; warning is not a general impossibility of ELBOs. | E03,E15 |
| S13 / p13 / 3 | S13a / p20 | Proof: Reweight the Same Marginal | 1.5 | Sum joint=sum q times joint/q=E_q W on common support. Define W; change averaging measure, not model. Densities replace sum by integral. | E03 |
| S13 / p13 / 3 | S13b / p21 | Toy Reweighting Still Gives One Half | 1.5 | At x1/uniform q compute .5(.1/.5)+.5(.4/.5)=.5, distinguish weights from ratios. Same marginal for any0<u<1. | E04 |
| S14 / p14 / 3 | S14a / p22 | Recall: Concavity Moves the Log Inside | 1.5 | Jensen for positive W with finite relevant expectations: E ln W<=ln E W, equality iff W constant a.s. for strictly concave ln. Name averaging law. | E03,E21 |
| S14 / p14 / 3 | S14b / p23 | Jensen Defines the Evidence Lower Bound | 1.5 | Apply to W: ln p>=E_q[ln joint-ln q]=ELBO. Expand acronym, fixed-x/support/finite-log assumptions and maximization direction. | E03 |
| S15 / p15 / 2.5 | S15a / p24 | Constant Ratios Force the Posterior | 1.25 | Main proof W=c → joint=cq → integrating gives c=p_theta(x) → q=posterior. All normalization steps on main. | E03 |
| S15 / p15 / 2.5 | S15b / p25 | The Posterior Makes Every Ratio Constant | 1.25 | Converse q=posterior → W=p_theta(x) a.s. → Jensen equality. Equality as laws, ignoring null-set density differences. | E03 |
| S16 / p16 / 3 | S16 / p26 | The Exact Gap Is Posterior KL | 3 | Qualified theorem ln p=ELBO+G, G=KL(q&#124;&#124;posterior)>=0, zero iff laws agree. Fixed x/common support/finite logs restated; prior K is different. | E03 |
| S17 / p17 / 2.5 | S17a / p27 | Proof: Replace the Posterior by Bayes' Rule | 1.25 | Expand G and insert posterior=joint/marginal. Keep q&#124;&#124;posterior order and averaging law. | E03 |
| S17 / p17 / 2.5 | S17b / p28 | Proof: The Remaining Expectation Is Minus ELBO | 1.25 | Pull constant ln p outside finite expectation; recognize -ELBO, rearrange identity. Gibbs supplies nonnegativity/equality; all algebra visible. | E03,E21 |
| S18 / p18 / 3 | S18 / p29 | Matching the Posterior Raises This Bound | 3 | Preserve checked ELBO/gap bars, dashed ln .5 and nats: uniform(-.916291,.223144), posterior(-.693147,0). Fixed model, not training run. | E04,E14 |
| S19 / p19 / 2.5 | S19 / p30 | A Better Encoder Need Not Improve the Model | 2.5 | ELBO(u)+G(u)=ln .5 at fixed theta. A family excluding posterior has positive gap at each member, not necessarily an attained positive minimum. | E03,E04 |
| S20 / p20 / 3 | S20a / p31 | One Sample Can Exceed Log Likelihood | 1.5 | Uniform q, z1 gives ln .8=-.223144 above ln .5=-.693147. Label estimate versus likelihood, no samplewise bound. | E04,E15 |
| S20 / p20 / 3 | S20b / p32 | Averaging Samples Recovers the Bound | 1.5 | z0 gives ln .2=-1.609438; equal-probability mean -.916291. Unbiased estimator is not exact expectation or one-draw certificate. | E04,E15 |
| S21 / p21 / 0.5 | S21 / p33 | Reconstruction and Rate | 0.5 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |
| S22 / p22 / 2 | S22 / p34 | One Joint Has Two Useful Factorizations | 2 | Original two-branch exhibit posterior×marginal explains gap; prior×decoder gives C,K. Same joint, not two models/bounds. | E03 |
| S23 / p23 / 3 | S23a / p35 | Proof: Split the Joint into Prior and Decoder | 1.5 | Substitute joint=p(z)p_theta(x given z), split finite expectations, define C=E_q negative decoder log and K=KL(q&#124;&#124;p); derive ELBO=-C-K. | E03 |
| S23 / p23 / 3 | S23b / p36 | The Minimized Loss Is NLL Plus Gap | 1.5 | Negate to J=C+K=-ln p+G. Label computable terms/posterior gap; preserve expectations and possible negative continuous C/J/NLL. | E03,E15 |
| S24 / p24 / 3 | S24a / p37 | Matching the Prior Does Not Close the Gap | 1.5 | Uniform q: prior K0 but posterior G.223144. Explicit targets and zero conditions. | E04 |
| S24 / p24 / 3 | S24b / p38 | Matching the Posterior Can Still Cost Prior KL | 1.5 | Posterior q(.2,.8): G0, K.192745. Contrast second arguments, without crowded multi-quantity table. | E04 |
| S25 / p25 / 2.5 | S25a / p39 | Reconstruction Scores Data under a Law | 1.25 | C is encoder average of decoder negative log likelihood, x target/Z integration variable. Not arbitrary distance; continuous density C may be negative. | E03,E06,E20 |
| S25 / p25 / 2.5 | S25b / p40 | Toy Reconstruction Averages Two Log Losses | 1.25 | .2(-ln .2)+.8(-ln .8)=.500402. Weights from encoder, losses from decoder. Gaussian fixed-variance squared-error connection only stated here. | E04,E06 |
| S26 / p26 / 3 | S26a / p41 | Data and Encoder Define a Different Joint | 1.5 | Define Q=p_data q, aggregate m_phi, R=E_data K. Data-to-code diagram distinguishes Q from generative joint p(z)p_theta(x given z). | E05,E21 |
| S26 / p26 / 3 | S26b / p42 | Recall: Average Prior KL Contains an Aggregate Gap | 1.5 | R=I_Q+KL(m_phi&#124;&#124;p)>=I_Q; q<<p a.e. and finite R. Equality iff m_phi=p, not all conditionals p. Recall, no duplicate proof. | E05,E21 |
| S27 / p27 / 3 | S27a / p43 | Opposite Posteriors Average to the Prior | 1.5 | Uniform data with q(. given0)=(.8,.2), q(. given1)=(.2,.8); average(.5,.5)=p. Exact toy, not empirical aggregate. | E05 |
| S27 / p27 / 3 | S27b / p44 | Aggregate Matching Still Leaves Information | 1.5 | I_Q=R=ln2-h(.2)=.192745>0. Contrast q=p for both x giving I_Q=R0; aggregate matching does not force independence. | E05 |
| S28 / p28 / 3 | S28 / p45 | A Rate Term Is Not a Bitstream | 3 | Separate number R/nats, representation law Q and actual encoder/bitstream. No operational code constructed; continuous code not automatically finite-bit. No bits-back unit. | E05,E15 |
| S29 / p29 / 0.5 | S29 / p46 | From Bound to Learning | 0.5 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |
| S30 / p30 / 3 | S30a / p47 | Each Observation Needs a Variational Law | 1.5 | Explain per-observation posterior approximation versus separate fitted variational parameters. Output is law over codes, not likelihood or reconstruction. | E02,E20 |
| S30 / p30 / 3 | S30b / p48 | A Shared Encoder Amortizes Inference | 1.5 | Original x_i → shared network phi → law parameters diagram. New input needs one forward pass; shared/restricted family need not match all posteriors. | E02,E20 |
| S31 / p31 / 3 | S31a / p49 | Choose the Expected Negative Bound | 1 | Per-x J=C+K>=NLL versus population E_data J. Minimize; continuous density NLL/J can be negative. | E03 |
| S31 / p31 / 3 | S31b / p50 | Dataset and Population Averages Differ | 1 | Empirical n^-1 sum J(x_i) versus E_data J. Neither is one sampled training loss. | E02,E03 |
| S31 / p31 / 3 | S31c / p51 | A Latent Draw Estimates Reconstruction | 1 | Draw z~q and score x; integrable one-draw expectation is C, not samplewise bound. Analytic K not yet assumed. | E03,E15 |
| S32 / p32 / 3 | S32a / p52 | Compare Fixed Models with the Same Encoder | 1.5 | A decoder(.2,.8), B(.45,.45), same fair prior/uniform q,x1. Normalized toy laws, not gradient trajectory. | E04 |
| S32 / p32 / 3 | S32b / p53 | A Higher Bound Can Hide Worse Likelihood | 1.5 | A:p.5, ELBO-.916291,G.223144; B:p.45,ELBO-.798508,G0. Opposite rankings explicit with units; no overloaded table. | E04 |
| S33 / p33 / 3 | S33a / p54 | Reconstruction Starts from Observed Input | 1.5 | x → q → latent sample → decoder scoring same x. Name target and stochastic code in original mechanism diagram. | E02,E20 |
| S33 / p33 / 3 | S33b / p55 | Generation Starts from the Prior | 1.5 | z~p → decoder law → sampled x. No observed input/encoder required; mean is not a random output sample; no quality claim. | E02,E20 |
| S34 / p34 / 3 | S34a / p56 | Reconstruction Connects Encoder and Decoder | 1.5 | First loss path q changes Z, decoder scores x, expectation gives C. Theta direct/phi through sampling law; why derivative needs care. | E02,E03,E20 |
| S34 / p34 / 3 | S34b / p57 | Prior KL Adds a Second Encoder Loss Path | 1.5 | Add q versus fixed prior giving K and C+K. Theta enters C only, phi both; Gaussian/pathwise motivation without derivation. | E02,E03,E20 |
| S35 / p35 / 3.5 | S35a / p58 | Zero Average Prior KL Removes Input Information | 1.75 | Main proof R=E K=0 iff K(x)=0 a.e. iff q(. given x)=p a.e.; 0<=I_Q<=R0. Keep Gibbs/a.e. steps. | E05,E15 |
| S35 / p35 / 3.5 | S35b / p59 | Zero Input Information Need Not Mean Zero Prior KL | 1.75 | q=(.2,.8) for every x, p(.5,.5): I_Q0,R=KL(m&#124;&#124;p)=.192745. Exact configuration, not training prediction/diagnostic threshold. | E05,E15 |
| S36 / p36 / 2.5 | S36a / p60 | Gaussian Encoders Output Mean and Positive Scale | 1.25 | Standard-normal prior, diagonal q with mu_phi and sigma=e^rho>0 coordinatewise, latent dimension d. Rho log standard deviation, not log variance. | E06,E20 |
| S36 / p36 / 2.5 | S36b / p61 | Gaussian Decoders Make the Loss Concrete | 1.25 | N(f_theta(z),tau^2 I_m), input dimension m, tau>0 fixed/distinct from sigma. Coming loss formulas stated only, no duplicated proof. | E06,E16,E20 |
| S37 / p37 / 2.5 | S37 / p62 | One Bound, Two KL Roles | 2.5 | Single global recap ELBO=ln p-G=-C-K; averaged K gives R=I_Q+KL(m&#124;&#124;p). Label targets/encoding joint; sampled J estimates. One clean exhibit, not stacked prose. | E03,E05,E15 |
| S38 / p38 / 1 | S38 / p63 | Questions? | 1 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |

### P2 — `lecture14-gaussian-vae-diffusion`: 43 → 77 target pages

| Baseline ID / page / group min | Target ID / page | Proposed title / point | Min | Required main content and exhibit | Evidence |
|---|---|---|---:|---|---|
| S01 / p1 / 0.5 | S01 / p1 | Gaussian VAEs and Denoising | 0.5 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |
| S02 / p2 / 1.5 | S02 / p2 | Contents | 1.5 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |
| S03 / p3 / 0.5 | S03 / p3 | Gaussian Loss Terms | 0.5 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |
| S04a / p4 / 1 | S04a / p4 | Recall: The Negative Bound and Its Gap | 1 | Keep J=C+K=NLL+G with defined terms, fixed x, finite positive evidence, common positive support/finite log expectations; G0 iff encoder=posterior. Compact recall, no new proof. | E03,E21 |
| S04b / p5 / 1 | S04b / p5 | Fix Three Gaussian Choices | 1 | Prior, diagonal encoder, fixed-tau decoder; dimensions d,m, sigma=e^rho. Clearly label fixed/learned objects and network outputs. | E06,E20 |
| S05 / p6 / 2 | S05a / p6 | Gaussian Prior KL Has an Exact Formula | 1.25 | Theorem K=.5 sum(mu^2+sigma^2-1-ln sigma^2), q diagonal Gaussian,p standard normal, positive scales. q&#124;&#124;p direction, positive minimized sign. | E06 |
| S05 / p6 / 2 | S05b / p7 | Proof Route: Densities, Moments, Coordinates, Equality | 0.75 | Four-step route for selected Gaussian-KL proof; no full-covariance theorem. Same hypotheses, then local recap after proof. | E06 |
| S06 / p7 / 2.5 | S06a / p8 | Proof: Write Both Normalized Log Densities | 1.25 | One-coordinate q_j and standard-normal p_j logs with normalization/quadratics before cancellation. | E06 |
| S06 / p7 / 2.5 | S06b / p9 | Proof: The Log Ratio Keeps a Scale Term | 1.25 | Subtract to -ln sigma -(z-mu)^2/(2sigma^2)+z^2/2. Explicit -ln sigma=-.5ln sigma^2. | E06 |
| S07 / p8 / 3 | S07a / p10 | Proof: Two Gaussian Moments Are Enough | 1.5 | Under q_j, E(Z-mu)^2=sigma^2 and E Z^2=mu^2+sigma^2. Match moments to quadratics. | E06 |
| S07 / p8 / 3 | S07b / p11 | Proof: Substitute the Moments | 1.5 | Compute -ln sigma-.5+.5(mu^2+sigma^2)=scalar KL. Name normalization/-1 contributions. | E06 |
| S08 / p9 / 2.5 | S08a / p12 | Proof: Diagonal Laws Add Coordinate Costs | 0.75 | Product laws → sum log ratios → sum scalar KLs. Diagonal hypothesis explicit. | E06 |
| S08 / p9 / 2.5 | S08b / p13 | Proof: Each Coordinate Is Nonnegative | 1 | mu^2>=0 and u-1-ln u>=0,u=sigma^2>0; equality exactly mu0,sigma1 in every coordinate. | E06 |
| S08 / p9 / 2.5 | S08c / p14 | Proof Recap: Four Steps Give Gaussian KL | 0.75 | Local recap densities→moments→coordinate sum→equality; no new example or second global lecture recap. | E06 |
| S09 / p10 / 2 | S09 / p15 | A Scalar Encoder Pays for Mean and Scale | 2 | Checked bars .5,.318147,total.818147nats at mu1,sigma.5, labels/geometry. Scale cost stays positive despite sigma<1. | E06,E08,E14 |
| S10 / p11 / 3 | S10a / p16 | Gaussian Log Loss Is Scaled Error Plus a Constant | 1.5 | Negative log normalized N(f_theta(z),tau^2 I_m), retain m/2ln(2pi tau^2),1/(2tau^2),fixed tau>0. | E06,E16 |
| S10 / p11 / 3 | S10b / p17 | Reconstruction Averages That Log Loss | 1.5 | C=constant+E_q squared error/(2tau^2). Drop constant for theta/phi only if tau fixed; learned tau keeps normalization. Continuous C/J may be negative. | E06,E16 |
| S11 / p12 / 3 | S11a / p18 | Expected Squared Error Includes Encoder Variance | 1.5 | Main scalar identity-decoder proof expand(x-Z)^2; centered cross term vanishes, leaving(x-mu)^2+sigma^2. | E08 |
| S11 / p12 / 3 | S11b / p19 | Decoding the Mean Is a Different Quantity | 1.5 | x2,mu1,sigma.5: expected error1.25 versus mean error1. Nonlinear decoder expectation generally not closed form, not universally impossible. | E08,E17 |
| S12 / p13 / 3.5 | S12a / p20 | Shared Covariance Leaves Only Mean Error | 1.5 | Qualified lemma KL(N(a,s^2I)&#124;&#124;N(b,s^2I))=&#124;&#124;a-b&#124;&#124;^2/(2s^2),s>0. Start proof with normalization cancellation and squared-norm difference. | E06 |
| S12 / p13 / 3.5 | S12b / p21 | Proof: The Centered Cross Term Vanishes | 2 | Expand y-b=(y-a)+(a-b); E(Y-a)=0 under first Gaussian leaves mean-distance square. Keep complete proof on main. | E06 |
| S13 / p14 / 0.5 | S13 / p22 | Pathwise Gradients | 0.5 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |
| S14 / p15 / 2 | S14a / p23 | Differentiating a Fixed Draw Misses a Moving Law | 1 | f=(z-c)^2,q=N(mu,sigma^2): fixed-z partial_mu f0, but F=(mu-c)^2+sigma^2. Identify sampling-law dependence. | E07 |
| S14 / p15 / 2 | S14b / p24 | The Expected Loss Has a Different Derivative | 1 | partial_mu F=2(mu-c), nonzero when mu!=c, both0 at mu=c. No blanket ban on differentiating expectations. | E07,E17 |
| S15 / p16 / 2.5 | S15a / p25 | The Encoder Produces Distribution Parameters | 1.25 | x → encoder phi → mu,rho,sigma=e^rho. Separate standard noise epsilon, not trained parameters. | E07,E20 |
| S15 / p16 / 2.5 | S15b / p26 | A Deterministic Map Turns Noise into Code | 1.25 | z=mu+sigma*epsilon has exactly q_phi by affine Gaussian law. Diagram sampled code→decoder; parameters versus sample. | E07,E20 |
| S16 / p17 / 3 | S16a / p27 | Proof: Change Variables to Fixed Noise | 1.5 | Jacobian product sigma and q(z)dz=normal(epsilon)d epsilon yield E_q h=E_epsilon h(g_phi) for integrable h. | E07 |
| S16 / p17 / 3 | S16b / p28 | State When Differentiation May Pass Inside | 1.5 | Local differentiability and neighborhood integrable bound on parameter gradients. Sufficient condition visible before interchange; no measure-theory proof unit. | E07 |
| S17 / p18 / 3 | S17a / p29 | Proof: Differentiate through the Sampling Map | 1.5 | Under domination gradient_phi E h(g)=E[(J_phi g)^T grad_z h]. Theta fixed/no direct phi in h; otherwise direct term needed. | E07 |
| S17 / p18 / 3 | S17b / p30 | Mean and Log Scale Have Different Derivatives | 1.5 | partial z_j/partial mu_j=1; partial z_j/partial rho_j=sigma_j epsilon_j. Chain through network outputs; rho log s.d. | E07 |
| S18 / p19 / 3 | S18a / p31 | A Quadratic Gives an Exact Gradient | 1 | F=(mu-c)^2+sigma^2, gradient(2(mu-c),2sigma^2). mu1,sigma.5,c2: F1.25,gradient(-2,.5), exact expectation. | E07 |
| S18 / p19 / 3 | S18b / p32 | Average the Pathwise Mean Derivative | 1 | partial_mu f(g)=2(z-c); E epsilon0 gives2(mu-c). Law/chain rule explicit. | E07 |
| S18 / p19 / 3 | S18c / p33 | Average the Log-Scale Derivative Too | 1 | Expand2(z-c)sigma epsilon; E epsilon0,E epsilon^2=1 yield2sigma^2. Keep factor2, no log-variance substitution. | E07 |
| S19 / p20 / 3 | S19a / p34 | One Draw Has Its Own Loss and Gradient | 1.5 | epsilon1,z1.5: loss.25,gradient(-1,-.5), compare exact1.25/(-2,.5). Capacity-compliant labeled comparison. | E07 |
| S19 / p20 / 3 | S19b / p35 | One Gradient Component Can Point the Wrong Way | 1.5 | Sample rho-.5 versus exact+.5. Rho-only negative-sample step is uphill with mu fixed; not joint step uphill (joint directional derivative-1.75 stays note). | E07,E17 |
| S20 / p21 / 3 | S20a / p36 | Decoder Parameters Take a Direct Route | 1.5 | Original computational graph theta directly changes decoder loss, phi through g_phi(epsilon). Noise is input, no stochastic-node derivative. | E07,E20 |
| S20 / p21 / 3 | S20b / p37 | Both Routes Need Interchange Conditions | 1.5 | Joint theta/phi gradient paths under domination for both, parameter-free noise law. No universal estimator-variance claim. | E07 |
| S21 / p22 / 0.5 | S21 / p38 | A Trainable VAE | 0.5 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |
| S22 / p23 / 3 | S22a / p39 | The Empirical Objective Averages Per-Input Losses | 1 | N data, mean of exact C_i+K_i. Separate data average, population and latent expectation at fixed parameters. | E02,E03,E07 |
| S22 / p23 / 3 | S22b / p40 | Sample Reconstruction, Keep Gaussian KL Exact | 1 | Uniform minibatch M, one epsilon each: mean[-ln decoder(x_i given g_phi(epsilon_i))+K_i]. Label random choices versus analytic KL. | E02,E06,E07 |
| S22 / p23 / 3 | S22c / p41 | Unbiased Estimates Are Not Samplewise Bounds | 1 | Batch/noise expectation equals empirical loss; gradient unbiasedness needs domination. One realization need not bound NLL; existing scalar counterexample retained in notes. | E03,E07,E15 |
| S23 / p24 / 3 | S23a / p42 | Follow One Input through Reconstruction | 1.5 | x → encoder mu/rho → epsilon-based z → decoder law scoring x. Input also target; original mechanism diagram, no hidden labels. | E02,E06,E07,E20 |
| S23 / p24 / 3 | S23b / p43 | Add Prior KL and Train Both Networks | 1.5 | Analytic K plus sampled reconstruction. Phi receives both routes, theta decoder only; training-update context without architecture/optimizer catalogue. | E02,E06,E07,E20 |
| S24 / p25 / 3 | S24a / p44 | Start the Scalar VAE with Reconstruction | 1 | x2,p=N01,decoderN(z,1),q=N(1,.25); expected error1.25 gives C1.543939nats. Linear toy, not trained network. | E08 |
| S24 / p25 / 3 | S24b / p45 | Add the Exact Prior Penalty | 1 | K.818147 gives J2.362086. Exact expected toy loss, not stochastic estimate; round only after summing. | E08 |
| S24 / p25 / 3 | S24c / p46 | Oracle Likelihood Confirms the Gap | 1 | X~N(0,2),posteriorN(1,.5): NLL2.265512+G.096574=J2.362086. Encoder variance mismatch; completion-of-square detail stays notes. | E08 |
| S25 / p26 / 2.5 | S25a / p47 | Reconstruction Uses the Encoder's Code | 1.25 | Observed x → q → decoder, input-conditioned reconstruction. Mean output differs from random decoder sample. | E02,E20 |
| S25 / p26 / 2.5 | S25b / p48 | Generation Uses a Fresh Prior Code | 1.25 | z~N01 → decoder law → x sample; no encoder required. Good reconstruction alone does not guarantee prior-sample quality. | E02,E20 |
| S26 / p27 / 2 | S26a / p49 | Variance Sets the Relative Loss Scale | 1 | 2tau^2 J=E squared error+2tau^2 K+constant for fixed tau>0. Weight follows likelihood, expectation retained. | E06,E08 |
| S26 / p27 / 2 | S26b / p50 | Changing a Weight Can Change the Objective | 1 | Changing tau changes model; arbitrary K coefficient with fixed likelihood is not this model's negative ELBO. No variant survey. | E06,E15 |
| S27 / p28 / 0.5 | S27 / p51 | A Brief Diffusion Connection | 0.5 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |
| S28 / p29 / 1.5 | S28a / p52 | Diffusion Reverses a Known Corruption Process | 0.75 | Context first: clean x0, noisy latent chain, fixed Gaussian noising and learned reverse transitions. Training creates noisy inputs/known noise targets; no quality guarantee. | E09,E20 |
| S28 / p29 / 1.5 | S28b / p53 | Read Both Directions in the Paper's Diagram | 0.75 | Existing Ho Fig2 crop: xT left,x0 right; solid learned generation left→right,dashed noising opposite. External key; chain latents same dimension as data. | E09,E14,E18,E20 |
| S29 / p30 / 2 | S29a / p54 | A Fixed Schedule Defines Each Noising Step | 1 | beta in(0,1),alpha=1-beta,alpha_bar product; forward Gaussian kernel. Fixed schedule is a model choice. | E10 |
| S29 / p30 / 2 | S29b / p55 | One Draw Gives a Training Input at Any Time | 1 | Known Gaussian marginal and x_t=sqrt(alpha_bar)x0+sqrt(1-alpha_bar)epsilon. Training knows clean input/noise; endpoint closeness requires small alpha_bar at fixed x0. Induction notes only. | E10,E20 |
| S30 / p31 / 1.5 | S30a / p56 | The Generative Model Runs in Reverse Order | 0.75 | Joint p(xT) product reverse kernels,p(xT)=N01. Learned means/generation direction, not exact reverse for every data law. | E10 |
| S30 / p31 / 1.5 | S30b / p57 | Interior Kernels Need a Separate Last Decoder | 0.75 | t>=2 Gaussian model, positive fixed variance; normalized p_theta(x0 given x1) separate. True marginal reverse need not Gaussian; no degenerate t1 substitution. | E10,E15 |
| S31 / p32 / 1.5 | S31 / p58 | Recall: The Same Bound Applies to a Chain | 1.5 | Latent z=x1:T,fixed q; B(x0)=NLL+posterior KL>=NLL under positive/common support/finite-log assumptions. Data averaging separate, no reproof. | E03,E10 |
| S32 / p33 / 2.5 | S32a / p59 | The Bound Includes Two Boundary Terms | 1 | B=LT+sum_t2..T L_t-1+L0; define terminal KL/decoder negative-log expectation with correct q marginals. LT theta-constant not zero; L0 trains. | E10 |
| S32 / p33 / 2.5 | S32b / p60 | Interior Terms Compare Conditional Laws | 1.5 | Define L_t-1=E_q(x_t given x0) KL(q(x_t-1 given x_t,x0)&#124;&#124;p_theta(x_t-1 given x_t)),t>=2. Label inner variable/outer law; telescoping notes only. | E10 |
| S33 / p34 / 2.5 | S33a / p61 | A Supplied Conditional Gaussian Gives the Target | 1.25 | State conditional N(tilde_mu,tilde_beta I), t>=2, positive tilde_beta formula. Choose equal reverse variance; no posterior completion-of-square proof. | E10 |
| S33 / p34 / 2.5 | S33b / p62 | Known Training Noise Determines the Target Mean | 1.25 | tilde_mu=[x_t-beta epsilon/sqrt(1-alpha_bar)]/sqrt(alpha). x0/epsilon known for target, only(x_t,t) input to network. Alternate coefficients notes. | E10,E20 |
| S34 / p35 / 2 | S34a / p63 | Recall: Shared Covariance Leaves Mean Error | 1 | Recall proved lemma, identify a=tilde_mu,b=mu_theta,s^2=tilde_beta>0,t>=2; q&#124;&#124;p order. | E06,E10 |
| S34 / p35 / 2 | S34b / p64 | Interior KL Is Expected Mean Regression | 1 | Substitute/average L_t-1=E&#124;&#124;tilde_mu-mu_theta&#124;&#124;^2/(2tilde_beta). Keep variance weight and expectation; equal covariance required. | E10 |
| S35 / p36 / 3 | S35a / p65 | Parameterize the Mean with Predicted Noise | 1 | mu_theta=[x_t-beta epsilon_theta(x_t,t)/sqrt(1-alpha_bar)]/sqrt(alpha). Predicted noise vector reads noisy data/time, not actual epsilon. | E10,E20 |
| S35 / p36 / 3 | S35b / p66 | Proof: Subtract the Mean Formulas | 1 | Cancel common x_t to obtain tilde_mu-mu_theta=beta(epsilon_theta-epsilon)/[sqrt(alpha)sqrt(1-alpha_bar)]. Coefficients/signs visible. | E10 |
| S35 / p36 / 3 | S35c / p67 | Proof: Squaring Produces a Time Weight | 1 | L_t-1=w_t E&#124;&#124;epsilon-epsilon_theta&#124;&#124;^2, w=beta^2/[2tilde_beta alpha(1-alpha_bar)],t>=2. Expectation transformed through noising draw; exact. | E10 |
| S36a / p37 / 1.5 | S36a / p68 | Equal Noise Errors Have Unequal Bound Costs | 1.5 | Preserve own T3 schedule beta(.1,.2,.3),alpha_bar(.9,.72,.504),checked bars1.25/.765306, units/geometry. Calculation details notes. | E11,E14 |
| S36b / p38 / 1.5 | S36b1 / p69 | Uniform Time Sampling Needs Weight and Count | 0.75 | Interior sum=(T-1)E_uniform{2..T}[w_t error^2]. Explain count and excluding t1 whose tilde variance vanishes. | E10 |
| S36b / p38 / 1.5 | S36b2 / p70 | Unweighted Noise Loss Is Not the Complete Bound | 0.75 | Dropping weights changes objective; boundaries still missing. Ho Eq14 uses t1..T and its decoder approximation, not this exact interior estimator/B. No superiority claim. | E10,E15 |
| S37 / p39 / 0.5 | S37 / p71 | Reading the Objective | 0.5 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |
| S38 / p40 / 3 | S38a / p72 | The Terminal Penalty Is Gaussian Prior KL | 1.5 | Apply earlier formula with mu^2=alpha_bar_T x0^2,variance1-alpha_bar_T, fixed schedule/prior. Formula explicit. | E06,E11 |
| S38 / p40 / 3 | S38b / p73 | Constant During Training Does Not Mean Zero | 1.5 | alpha_bar_T=.504,x0=2 gives LT1.106590nats; no theta gradient but part of bound. Endpoint smallness needs schedule/x0 or data-moment scope. | E11 |
| S39 / p41 / 2.5 | S39a / p74 | VAE Training Also Changes the Encoder | 1.25 | Learned q_phi can shrink posterior gap while theta changes model. K trainable prior penalty, not gap. | E03,E09 |
| S39 / p41 / 2.5 | S39b / p75 | Fixed Noising Is Not a Quality Guarantee | 1.25 | Fixed q; reverse model must fit, noisy latents may lose information. No collapse immunity, universal superiority or exact-fit guarantee. | E09,E15 |
| S40 / p42 / 3 | S40 / p76 | One Bound: Exact, Estimated and Reweighted Losses | 3 | Single global comparison: NLL+gap; VAE exact K/expected scaled-error-plus-constant C, noise-estimated; diffusion weighted interior/separate LT,L0, reweighted when weights dropped. Concise exhibit not two text walls; repeated details notes. | E03,E06,E07,E10 |
| S41 / p43 / 1 | S41 / p77 | Questions? | 1 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |

### P3 — `problems13-ternary-rate-distortion`: 26 → 38 target pages

| Baseline ID / page / group min | Target ID / page | Proposed title / point | Min | Required main content and exhibit | Evidence |
|---|---|---|---:|---|---|
| S01 / p1 / 0.5 | S01 / p1 | Ternary Rate–Distortion | 0.5 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |
| S02 / p2 / 0.5 | S02 / p2 | Contents | 0.5 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |
| S03 / p3 / 0.5 | S03 / p3 | Error and Lower Bound | 0.5 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |
| S04 / p4 / 2 | S04a / p4 | Part (a): Source and Reconstruction Share an Alphabet | 1 | Adapted setup: memoryless ternary source, arbitrary P_U, source/reconstruction alphabets both{0,1,2}; random variables may or may not equal. Uniformity only part(b); full wording/points in note. | E12,E17 |
| S04 / p4 / 2 | S04b / p5 | Hamming Distortion Counts Wrong Symbols | 1 | Hamming loss card and E d(U,V)=P(U!=V). Define budget D; same assigned setup, no added exam part. | E12 |
| S05a / p5 / 1 | S05a / p6 | Error Entropy Is a Constrained Maximum | 1 | Preserve quoted phi definition and mod3 explanation; Z=U minus V gives same error event. Max over all ternary error laws; phi/varphi notation-only change labeled. | E12 |
| S05b / p6 / 1 | S05b / p7 | Part (a) Asks for a Shannon Lower Bound | 1 | Adapted target R(D)>=H(U)-phi(D); phi still a maximum, not a supplied formula. Four-step chain next; no answer leaked before work. | E12 |
| S06 / p7 / 4 | S06 / p8 | Work: Justify the Four Steps | 4 | Preserve complete quoted (i)–(iv) chain/feasibility and task to pass to R(D). Four uninterrupted minutes, no solution/route revealed until pause ends. | E12 |
| S07a / p8 / 1 | S07a1 / p9 | Proof Route: Define, Relabel, Remove, Bound | 0.5 | After work: target I>=H(U)-phi(D), four operation labels (MI definition, relabel given V, remove conditioning, feasible error). Route only, then proof pages. | E12 |
| S07a / p8 / 1 | S07a2 / p10 | For Fixed v, Subtraction Only Relabels | 0.5 | Preserve exact mod3 permutation table, rows each list0,1,2 once; read v1 row. Table plus brief point within body capacity. | E12,E14 |
| S07b / p9 / 1 | S07b1 / p11 | Proof Step (i): Expand Mutual Information | 0.5 | Finite alphabets recall I(U;V)=H(U)-H(U given V). Label identity and fixed source; start four-step proof chain. | E12,E21 |
| S07b / p9 / 1 | S07b2 / p12 | Proof Step (ii): Relabel Inside Each Conditional Law | 0.5 | Average H(U given V=v); bijection u→u minus v preserves masses, giving H(U given V)=H(Z given V). Full short proof on main; not unconditional H(Z)=H(U), V=U counterexample retained. | E12 |
| S08 / p10 / 2 | S08a / p13 | Recall: Conditioning Removes Mutual Information | 1 | H(Z)-H(Z given V)=I(Z;V)=KL(joint&#124;&#124;product)>=0, zero iff independence. Self-contained recall, no duplicate Gibbs proof. | E12,E21 |
| S08 / p10 / 2 | S08b / p14 | Proof Step (iii): The Minus Sign Reverses the Bound | 1 | Substitute H(Z given V)<=H(Z) into H(U)-H(Z given V), obtaining lower bound. Show minus sign reasoning explicitly. | E12 |
| S09a / p11 / 1 | S09a / p15 | Proof Step (iv): The Error Meets the Budget | 1 | P(Z!=0)=P(U!=V)=E d<=D makes Z feasible for phi, so H(Z)<=phi(D), hence chain bound for every feasible joint. | E12 |
| S09b / p12 / 1 | S09b / p16 | Every Feasible Channel Obeys the Bound | 1 | Recall fixed-source R(D)=min feasible P_VgivenU I(U;V); bound transfers to minimum. Finite alphabet/continuity attainment detail notes, no operational coding proof. | E12,E21 |
| S10 / p13 / 1.5 | S10a / p17 | Proof Recap: Four Steps Give the Lower Bound | 0.75 | One compact labeled chain MI definition→conditional relabel→remove conditioning→error-entropy maximum, then all-channel minimum. Same result, no new theorem. | E12 |
| S10 / p13 / 1.5 | S10b / p18 | Equality Needs Two Gaps to Vanish | 0.75 | Exact gap identity I=H(U)-phi+I(Z;V)+phi-H(Z). Both nonnegative; equality iff Z independent V and H(Z)=phi. Correct exam hint's omission without changing quotation. | E12 |
| S11 / p14 / 0.5 | S11 / p19 | Optimize Error Entropy | 0.5 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |
| S12 / p15 / 2 | S12a / p20 | Separate Error Occurrence from Error Value | 1 | Let e=P(Z!=0), indicator B; chain rule H(Z)=H(B)+H(Z given B)=h2(e)+e H(Z given nonzero). Why B deterministic and zero branch entropy0. | E12 |
| S12 / p15 / 2 | S12b / p21 | Equal Nonzero Mass Maximizes Entropy at Fixed Error Rate | 1 | Two nonzero symbols give conditional entropy<=1, equality at P1=P2=e/2; H<=h2(e)+e. e0 conditional term absent, equality valid. | E12 |
| S13 / p16 / 2 | S13a / p22 | The Error-Entropy Curve Peaks at Two Thirds | 1 | g(e)=h2(e)+e, derivative log2[2(1-e)/e], 0<e<1. Positive below2/3/negative above; main derivative reasoning retained. | E12 |
| S13 / p16 / 2 | S13b / p23 | An Inequality Budget Need Not Be Spent | 1 | Constrained maximizer e*=min(D,2/3), g(2/3)=log2 3. D in[0,1]; lower budgets saturate, larger ones do not. | E12 |
| S14 / p17 / 2.5 | S14 / p24 | The Entropy Bound Has a Plateau | 2.5 | Preserve exact piecewise phi and checked plot: solid rising/plateau, dashed g(D) continuation not phi, axes bits/D, breakpoint2/3. Geometry/data provenance retained. | E12,E14 |
| S15 / p18 / 1 | S15 / p25 | At Unit Budget, Less Error Gives More Entropy | 1 | Own D1 check e1 gives1bit versus e2/3 giveslog2 3. Contrast <= versus forced equality, no new exam subpart. | E12,E14 |
| S16 / p19 / 0.5 | S16 / p26 | Attain the Bound | 0.5 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |
| S17 / p20 / 2 | S17a / p27 | Part (b): Now the Source Is Uniform | 1 | Preserve adapted uniform-U statement and R(D)=log2 3-phi(D), D[0,1], original hint and points in note. Clearly identify source assumption change. | E12 |
| S17 / p20 / 2 | S17b / p28 | One Feasible Law Can Meet the Lower Bound | 1 | Part(a) gives>=; a law with correct source/distortion and I=log3-phi gives<=. State task before work, without revealing optimal V/noise choice. | E12 |
| S18 / p21 / 4 | S18 / p29 | Work: Build an Independent Error | 4 | Keep four uninterrupted minutes and requirements Uuniform,Z independent V,P(Z!=0)<=D,H(Z)=phi,U=V+Z mod3. Solution remains after pause. | E12 |
| S19 / p22 / 2 | S19a / p30 | Choose Reconstruction and Error Independently | 1 | After work: Vuniform, independent Z with P_Z=(1-e*,e*/2,e*/2),e*=min(D,2/3). Each choice connected to equality conditions. | E12 |
| S19 / p22 / 2 | S19b / p31 | Add the Error to Construct the Source | 1 | Original V,Z→mod3 sum U diagram. This defines a joint/test channel, not a finite-block codec; forward conditional detail notes. | E12,E14 |
| S20 / p23 / 2 | S20a / p32 | Proof: Summing Over Reconstruction Preserves Uniformity | 1 | P(U=u)=sum_v(1/3)P_Z(u minus v)=1/3 by independence and bijection. Full source-law check on main. | E12 |
| S20 / p23 / 2 | S20b / p33 | Proof: Conditional Entropy Equals Error Entropy | 1 | Given V=v, U=v+Z with unchanged Z law; bijection gives H(U given V)=H(Z)=phi(D). Independence and maximum-entropy conditions explicit. | E12 |
| S21 / p24 / 2 | S21a / p34 | The Constructed Law Meets the Lower Bound | 1 | E d=e*<=D and I=log3-phi imply R<=log3-phi; combine part(a)>= for equality. Every main solution step retained. | E12 |
| S21 / p24 / 2 | S21b / p35 | The Ternary Rate–Distortion Formula Has a Zero-Rate Plateau | 1 | Piecewise R=log3-h2(D)-D until2/3,0after through1. Endpoints R0log3,R2/3=R1=0; law at plateau independent, no codec construction claim. | E12 |
| S22 / p25 / 1.5 | S22a / p36 | Inspect the Joint Law at Quarter Error | 0.75 | Preserve3x3 joint diagonal1/4/offdiag1/24, each marginal1/3. Own illustration, not exam data; table not piled with equations/highlights. | E12,E14 |
| S22 / p25 / 1.5 | S22b / p37 | Quarter Error Costs About Half a Bit | 0.75 | Six offdiagonal cells giveD1/4, error(.75,.125,.125), phi1.061278,R.523684bits. Distortion calculation and information value follow preceding table. | E12,E14 |
| S23 / p26 / 1 | S23 / p38 | Questions? | 1 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |

### P4 — `problems14-star-variational-bound`: 25 → 37 target pages

| Baseline ID / page / group min | Target ID / page | Proposed title / point | Min | Required main content and exhibit | Evidence |
|---|---|---|---:|---|---|
| S01 / p1 / 0.5 | S01 / p1 | A Star-Factorized Variational Bound | 0.5 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |
| S02 / p2 / 0.5 | S02 / p2 | Contents | 0.5 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |
| S03 / p3 / 0.5 | S03 / p3 | Read the Factorizations | 0.5 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |
| S04 / p4 / 2 | S04a / p4 | The Exam Draws Each Noisy Variable from the Clean One | 1 | Preserve first quoted star product q(X1:N given X0)=product q(Xn given X0), no temporal chain. Observed X0 versus noisy latent copies before details. | E13 |
| S04 / p4 / 2 | S04b / p5 | Each Forward Factor Is a Gaussian Law | 1 | Preserve quoted Gaussian conditional, original notation handled in notes. Our assumptions N>=2,0<alpha_bar_n<1,positive densities/finite log expectations labeled; proof uses product, not Gaussian form. | E13 |
| S05 / p5 / 2 | S05 / p6 | Conditional Independence Is Not Marginal Independence | 2 | Existing star diagram, arrows from X0 only. Independent given X0, possibly dependent without it; shared clean input explanation. Existing .74 illustration stays notes. | E13,E14 |
| S06 / p6 / 2 | S06a / p7 | The Reverse Chain Rule May Use the Whole Tail | 1 | First original quoted reverse q factorization, tail alias defined. Chain rule valid for any joint, not a consequence unique to non-Markov laws. | E13 |
| S06 / p6 / 2 | S06b / p8 | The Model Has the Same Whole-Tail Factor Shapes | 1 | Second quoted p_theta factorization. Factors may use every later variable, may ignore arguments, but no shortening is given by problem. | E13 |
| S07 / p7 / 1.5 | S07a / p9 | The Exam Averages the Variational Log Ratio | 0.75 | Preserve original definition L(theta)=E_jointq log[p_joint/q_forward]. Clarify joint includes data law, not a fixed-input or single-sample average. | E03,E13 |
| S07 / p7 / 1.5 | S07b / p10 | Recall: Average the Fixed-Input ELBO Bound | 0.75 | Fixed x0 positive evidence/common positive support/finite logs: log p-ELBO=posterior KL>=0; average data to L<=E log p. Bits throughout, one sample not bound. | E03,E13,E21 |
| S08a / p8 / 1 | S08a / p11 | The Target Has Three Groups | 1 | Keep complete original quoted target identity, three visibly labeled groups: reconstruction, sum n2..N,prior. No falsely equal truncated partial equation; each KL depends on conditioning values and outer E remains. | E13 |
| S08b / p9 / 1 | S08b1 / p12 | Name the Reconstruction and Interior Terms | 0.5 | R labels reconstruction; define K_n with inside variable x^(n-1) and joint outer law q(x0,xn:N), n2..N. Grouped equation/variable key, not unstructured prose. | E13 |
| S08b / p9 / 1 | S08b2 / p13 | The Prior KL Has a Different Outer Law | 0.5 | Define Kprior with inside xN, outer q(x0), then short target L=R-sum K_n-Kprior. Kprior and K_N are distinct definitions though values can coincide. | E13,E17 |
| S09 / p10 / 0.5 | S09 / p14 | Expand and Condition | 0.5 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |
| S10 / p11 / 3 | S10 / p15 | Work: Pair the Factors | 3 | Keep complete starting log ratio with both factorizations, expand/pair tasks and three uninterrupted minutes. No solution or proof route before pause ends. | E13 |
| S11 / p12 / 1.5 | S11 / p16 | Proof Route: Expand, Pair, Condition, Collect | 1.5 | Existing target and four labeled operations; N>=2,positive densities/finite expected log ratios. Star structure used in conditioning; no Gaussian-density derivation. | E13 |
| S12 / p13 / 2 | S12a / p17 | Proof Step 1: Expand the Model Log | 1 | Log joint=prior log+sum model-factor logs. Identify N+1 factors before extracting n1; all indices/tails visible. | E13 |
| S12 / p13 / 2 | S12b / p18 | Reconstruction Has No Forward Partner | 1 | Separate n1 reconstruction, interiors n2..N,prior. Denominator has no X0 variable, so reconstruction remains unpaired. | E13 |
| S13 / p14 / 2 | S13a / p19 | Proof Step 2: Reindex the Forward Factors | 1 | Sum_n1..N log q(Xn given X0)=sum_n2..N log q(Xn-1 given X0)+log q(XN given X0). Each used exactly once. | E13 |
| S13 / p14 / 2 | S13b / p20 | Pair by Variable, Then Average | 1 | Subtract from model log; retain R+sum E log(p_interior/q_forward)+E log(p_prior/q_N). Finite expectations justify split, correct signs/tails. | E13 |
| S14 / p15 / 2 | S14a / p21 | Proof Step 3: Marginalize the Star Product | 1 | Show joint of x^(n-1),tail given x0 and tail marginal as corresponding products; removed factors integrate to1, n2 has no earlier factors. | E13 |
| S14 / p15 / 2 | S14b / p22 | Divide to Find the Inner Conditional Law | 1 | Ratio of products gives q(xn-1 given x0,tail)=q(xn-1 given x0). Positivity permits division; cannot drop x0 or assert marginal independence. | E13 |
| S15 / p16 / 2 | S15a / p23 | Proof Step 4a: Average the Interior Variable First | 1 | Tower rule: joint outer q(x0,tail), inner u=xn-1 with star conditional q(u given x0). Write full iterated log-ratio expectation before identifying KL. | E13 |
| S15 / p16 / 2 | S15b / p24 | The Interior Log Ratio Is Minus KL | 1 | Inner integral q log(p/q)=-KL(q&#124;&#124;p), then outer average=-K_n. Correct KL order and joint outer law; finite case sums. | E13 |
| S16 / p17 / 2 | S16a / p25 | Proof Step 4b: Average the Last Latent Given the Clean Input | 1 | Prior log ratio depends only on x0,v=xN; use q(v given x0) then outer q(x0). No star-independence step needed. | E13 |
| S16 / p17 / 2 | S16b / p26 | The Prior Average Is Minus Its Own KL | 1 | Integral q log(p_theta(v)/q)=-KL and outer average=-Kprior. Exam prior may depend on theta; not generally a constant training term. | E13,E15 |
| S17 / p18 / 5 | S17 / p27 | Work: Assemble and Check Signs | 5 | Keep five uninterrupted minutes: insert steps and check N2 full starting ratio, inner variables/conditioning/outer laws. Recap/answers after pause. | E13 |
| S18 / p19 / 2 | S18 / p28 | Proof Recap: Conditioning Makes the KLs | 2 | Single proof recap chain definition→expanded paired expectations→R-sum K_n-Kprior, all expectations retained. Full quoted key/typo explanation remains note. | E13 |
| S19 / p20 / 0.5 | S19 / p29 | Check the Identity | 0.5 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |
| S20 / p21 / 2 | S20a / p30 | Two Latents Already Show the Whole-Tail Model | 1 | Existing N2 original graph: star forward versus model reverse/whole-tail arrows. Read keys and conditional access before equations. | E13,E14 |
| S20 / p21 / 2 | S20b / p31 | The Two KLs Average Different Variables | 1 | N2: R over full joint,K2 inside x1/outer q(x0,x2),Kprior inside x2/outer q(x0). L=R-K2-Kprior; compact law/variable exhibit. | E13 |
| S21a / p22 / 1 | S21a1 / p32 | The Binary Forward Star Uses Independent Noise | 0.5 | Own illustration X0fair,X1=X0 xorBern(.1),X2=X0 xorBern(.2), noise bits independent of each other/X0. Not Gaussian exam data. | E13 |
| S21a / p22 / 1 | S21a2 / p33 | The Binary Model May Ignore Part of the Tail | 0.5 | Model X2fair,X1 flipsX2 with.3,X0 flipsX1 with.15 ignoringX2, allowed. Model X0fair gives1bit NLL. Eight-outcome table remains notes. | E13 |
| S21b / p23 / 1 | S21b / p34 | Enumeration Matches All Three Terms | 1 | Preserve bits: -L1.126187=.484715+.363400+.278072, gap to1bit=.126187 is averaged posterior KL. Rounded values/own enumeration, not experiment. | E13,E14 |
| S22 / p24 / 1.5 | S22a / p35 | The Star Product Determines Its KL Target | 0.75 | Recall star inner conditional equals q(xn-1 given x0), not unconditional independence. Same ELBO bound, product structure licenses this target. | E03,E13 |
| S22 / p24 / 1.5 | S22b / p36 | A Markov Chain Has a Different Conditional Target | 0.75 | Markov inner law q(xn-1 given x0,xn), generally not star target. Bound still holds; no new Markov decomposition proof/unit. | E03,E13 |
| S23 / p25 / 1 | S23 / p37 | Questions? | 1 | Retain title/Contents/divider/closer role and budget; synchronize section names, units, counters and paired-note navigation. No new teaching claim. | E01,E19 |

## 6. Packages, branch boundaries and record copies

Four disjoint packages may run in parallel **inside this released folder only**. They implement teaching; slides-review does not edit it.

| Package | Owned files / all IDs | Dependencies and bounds |
|---|---|---|
| P1 | `lecture13-variational-inference.html`, paired note, `checks/check-elbo.py`, its existing figure/provenance files only if a mapped split requires updates | ELBO/rate notation contract above; supplies final local locator map for P2/P4. Owns all inherited L13S01–S38 descendants |
| P2 | `lecture14-gaussian-vae-diffusion.html`, paired note, `checks/check-gaussian-diffusion.py`, its existing figure/provenance files only if necessary | Reuses P1's qualified ELBO via self-contained Recall, not live-file assumption. Owns all inherited L14S01–S41 descendants including S04a/b,S36a/b; diffusion20min |
| P3 | `problems13-ternary-rate-distortion.html`, paired note, `checks/check-problems13.py`, its existing figure provenance if needed | Canonical Final2025P3(a–b), earlier RD/MI recall; no new L13 dependency. Owns all inherited P13S01–S23 descendants |
| P4 | `problems14-star-variational-bound.html`, paired note, `checks/check-problems14.py`, its existing figure provenance if needed | Canonical Final2024P4 and qualified L13 ELBO; not DDPM posterior. Owns all inherited P14S01–S23 descendants |

The **integrator alone** updates target `OUTLINE.md`, `courses/infotheory/lectures/OUTLINE.md`, `courses/infotheory/OUTLINE.md` and root `OUTLINE.md` as needed for status/inventory/paths/pointers; resolves all cross-package navigation and consistent notation; prepares work-r1. No package edits another package's source or shared outline. Existing source crops should remain byte-identical unless a real plan issue requires a reviewed change.

**First child record:** copy this complete frozen plan-v1 plus current child `job.md`, `requests.md`, `evidence.md` unchanged into `log/<child>/`. Also refresh current parent `job.md`, `requests.md`, `evidence.md` and completed W11–W12 clarity `job.md` unchanged from their reviewer working folders. Parent plansv6/v7 are already tracked; no new parent plan needed. No edits to frozen earlier plans/reviews. Refresh these authorized living copies at subsequent normal pushes; the child-log-only closeout rule is a separate later order.

**Deferred status-only permission:** W11–W12 clarity is approved/integrated at ce7bf42. Update only its completed status label in `05-information-bottleneck/OUTLINE.md`, plus corresponding series status; do not edit that folder's teaching, counts, math or unrelated pointers. Target folder6 may say clarity in work/in review, not approved before verdict. No other child record copy or cross-folder teaching cleanup authorized.

**Protected:** every teaching/note/check/figure outside folder6; all canonical exams, `backup/`, `reference/`, repository-level scripts/design rules and unrelated files. Within folder6 check changes may update ID/page/pace/figure locators and add substantive validation, never weaken numerical identities, mutations or geometry tests to make counts pass. No new ID-only assertion that rejects valid inherited splits.

**Do not track reviewer scratch:** `audit-plan/`, snapshot, extracted text, maps/TSV/JSON, temporary renders and API payloads are inspection aids only, not job-contract deliverables. Copy only the explicitly named reviewer contract files unchanged. No raw sessions, chat transcript or hidden reasoning in the tracked log.

## 7. Shared surfaces, checks and handoff

1. **Navigation and inventory:** synchronize all four Contents/dividers, titles, footer totals, note article headings/order/pace and elapsed times. Counts occur in leaf file table/deck header/section rows/footer; update all. Main/note IDs agree exactly. Every baseline ID has one ordered descendant group; no gaps/duplicates. Current course1310 pages; proposed1393=964lecture+429problem,28pairs. Report actual counts, not targets as achieved.
2. **OUTLINE:** recompute leaf section starts/ends from final HTML. Start at actual first slide opening, end at final slide closing, not note/counter/script or next section. Recompute all named theorem/proof/example/figure pointers, current prerequisite locators E21, and authorized series/course/root references. Include inherited lettered splits. Do not claim “0 stale” as a substitute for checking correct slide boundaries.
3. **Notes and cross-references:** audit opening prerequisites, proof routes/recaps, “see slide/page” teaching cues, examples, student-work hints/answers, questions, figure/check descriptions and source locators after integration. Important known stale baseline reference: L13S26 and leaf cite old L12S12/S13–14; use current theoremS12b/proofS13a–S14b and final precise pages/lines E21. Remap every L13↔L14/P14 reference to actual descendants. Archive references stay archival.
4. **Mathematical/source checks:** run all four exact target suites with substantive mutations retained. Check expected-loss/gradient cases, scalar oracle, diffusion weights/boundaries, P13phi plateau/attaining joint and P14conditional outer laws/bit conversion. Compare source quotation fragments and originals against canonical exam lines; preserve proper adaptation labels. Validate actual generated bars/curves against their existing inputs/generators.
5. **Mechanical checks:** lint all8targetHTML, scoped outline lint for target/authorized shared outlines, ordered main/note ID/title pairing, unique descendants, all132group budgets and section totals, unchanged four student pauses, no C0/control/math escaping/KaTeX errors, valid images/fonts/links and citation/figure keys. Counts cannot replace correctness.
6. **Visual checks:** slides reads every main page and paired notes before r1. Native-scale desktop and printed output: no overflow, overlap, poor wraps, clipped equations, unreadable keys, overloaded tables or four-plus undifferentiated prose. Narrow notes at430viewport must use actual content width (a scrollbar may leave415), with no body or inner horizontal scroller. Compare main print page dimensions and title-text extents to frozen ce7bf42 baseline for **all four decks**, guarding against the earlier Chrome global-shrink regression. Report actual observations; lint alone is insufficient.
7. **Preservation audit:** exact baseline-to-pushed-head diff confined to packages/shared surfaces/authorized logs. Other teaching, canonical sources, archive, reference and repository scripts byte-identical. Record changed paths and any genuine exception as a plan issue.
8. **Commit/report:** slides reports each commit with exact SHA and local/pushed status to slides-review; no direct duplicate Albert report. Push the complete revision and work-r1, refresh authorized living records, and send one-line `job <id>: work-r1.md ready — in-review — <exact SHA>`. Report actual page map, source/note moves, deviations/plan issues, checks and visual scope. No silent scope/time changes.
9. **Review gates:** owner reviews exact pushed SHA, first full pass then changed pages/neighbours. C27 permits as-needed rounds; only blockers require revision. After approval wait for exact child-log-only closeout instruction, verification, separate parent fast-forward order and verification. Then owner issues final cumulative clarity-audit spec. Do not move parent during child review, open another PR, merge PR86, push main, force-push or delete branches. Only Albert may order merge.
10. **Actual usage limits:** checkpoint job/branch/head/unfinished work, report limit, pause five hours and resume from checkpoint as C22 requests. No limit detected during planning; do not invent a recovery timer.

## 8. Frozen baseline page/title trail

Exact ce7bf424fe89c3b5d9e6db78419f43b7d994fc8e. §5 maps each row to its proposed descendants; actual implementation supplies its corresponding final map.

### L13 — `lecture13-variational-inference`

| Baseline page | ID | Title | Main line | Minutes |
|---:|---|---|---:|---:|
| 1 | S01 | Variational Inference and Latent Learning | 56 | 0.5 |
| 2 | S02 | Contents | 68 | 1.5 |
| 3 | S03 | Latent Models | 109 | 0.5 |
| 4 | S04 | Generate Easily, Score with Difficulty | 117 | 2 |
| 5 | S05 | A Model and a Recognition Rule | 144 | 2.5 |
| 6 | S06 | Neural Decoders Complicate the Integral | 162 | 2.5 |
| 7 | S07 | A Binary Latent Model Exposes Every Quantity | 173 | 3 |
| 8 | S08 | Observation Changes the Latent Law | 186 | 2.5 |
| 9 | S09 | Choose a Tractable Encoder | 200 | 3 |
| 10 | S10 | Two Parameter Sets, Two Jobs | 233 | 2 |
| 11 | S11 | A Bound and Its Gap | 246 | 0.5 |
| 12 | S12 | Fix the Support First | 254 | 2 |
| 13 | S13 | Proof: Reweight the Latent Sum | 268 | 3 |
| 14 | S14 | Proof (continued) — Apply Concavity Once | 281 | 3 |
| 15 | S15 | Constant Ratios Close Jensen | 294 | 2.5 |
| 16 | S16 | The Gap Is Posterior KL | 308 | 3 |
| 17 | S17 | Proof: Insert Bayes | 322 | 2.5 |
| 18 | S18 | Matching the Posterior Raises the Bound | 336 | 3 |
| 19 | S19 | The Model Can Stay Fixed | 369 | 2.5 |
| 20 | S20 | An Estimate Is Not a Bound | 383 | 3 |
| 21 | S21 | Reconstruction and Rate | 397 | 0.5 |
| 22 | S22 | Two Factorizations, Two Questions | 405 | 2 |
| 23 | S23 | Proof: Split the Joint | 430 | 3 |
| 24 | S24 | Prior KL Is Not Posterior KL | 445 | 3 |
| 25 | S25 | Reconstruction Depends on the Likelihood | 465 | 2.5 |
| 26 | S26 | Recall: Average Prior KL Bounds Information | 478 | 3 |
| 27 | S27 | Aggregate Matching Still Allows Information | 492 | 3 |
| 28 | S28 | A Rate Term Is Not a Bitstream | 506 | 3 |
| 29 | S29 | From Bound to Learning | 536 | 0.5 |
| 30 | S30 | Amortize Inference Across Data | 544 | 3 |
| 31 | S31 | Optimize the Negative Bound | 581 | 3 |
| 32 | S32 | A Higher Bound Can Hide Worse Likelihood | 595 | 3 |
| 33 | S33 | Training and Generation See Different Inputs | 608 | 3 |
| 34 | S34 | Two Networks, One Objective | 644 | 3 |
| 35 | S35 | Zero Prior KL Drops Input Information | 683 | 3.5 |
| 36 | S36 | Gaussian Choices Make Training Concrete | 697 | 2.5 |
| 37 | S37 | One Bound, Two KL Roles | 712 | 2.5 |
| 38 | S38 | Questions? | 726 | 1 |

### L14 — `lecture14-gaussian-vae-diffusion`

| Baseline page | ID | Title | Main line | Minutes |
|---:|---|---|---:|---:|
| 1 | S01 | Gaussian VAEs and Denoising | 58 | 0.5 |
| 2 | S02 | Contents | 70 | 1.5 |
| 3 | S03 | Gaussian Loss Terms | 119 | 0.5 |
| 4 | S04a | Recall: The Negative Bound and Its Gap | 127 | 1 |
| 5 | S04b | Fix Three Gaussian Choices | 142 | 1 |
| 6 | S05 | Gaussian Prior KL Is Analytic | 156 | 2 |
| 7 | S06 | Proof: Subtract Log Densities | 170 | 2.5 |
| 8 | S07 | Proof (continued) — Take Gaussian Moments | 183 | 3 |
| 9 | S08 | Proof (continued) — Sum Coordinates, Check Equality | 196 | 2.5 |
| 10 | S09 | A Scalar Encoder Pays Two Costs | 207 | 2 |
| 11 | S10 | Gaussian Reconstruction Is Scaled MSE | 229 | 3 |
| 12 | S11 | Expected Error Includes Encoder Variance | 243 | 3 |
| 13 | S12 | Shared Covariance Leaves Only Mean Error | 256 | 3.5 |
| 14 | S13 | Pathwise Gradients | 271 | 0.5 |
| 15 | S14 | A Changing Law Has a Derivative | 279 | 2 |
| 16 | S15 | Separate Noise from Parameters | 292 | 2.5 |
| 17 | S16 | Proof: Rewrite the Expectation | 323 | 3 |
| 18 | S17 | Proof (continued) — Differentiate the Map | 336 | 3 |
| 19 | S18 | A Quadratic Checks the Gradient | 350 | 3 |
| 20 | S19 | One Draw Can Reverse a Component | 363 | 3 |
| 21 | S20 | Decoder Parameters Have a Direct Route | 376 | 3 |
| 22 | S21 | A Trainable VAE | 419 | 0.5 |
| 23 | S22 | Estimate Reconstruction, Keep KL Exact | 427 | 3 |
| 24 | S23 | Two Loss Paths Train the Encoder | 442 | 3 |
| 25 | S24 | A Scalar VAE Checks the Whole Loss | 489 | 3 |
| 26 | S25 | Reconstruction and Generation Differ | 503 | 2.5 |
| 27 | S26 | Variance Sets the Relative Scale | 539 | 2 |
| 28 | S27 | A Brief Diffusion Connection | 550 | 0.5 |
| 29 | S28 | A Fixed Encoder, Learned Reverse Kernels | 558 | 1.5 |
| 30 | S29 | Noise Has a Known Marginal | 569 | 2 |
| 31 | S30 | The Reverse Chain Is a Model | 583 | 1.5 |
| 32 | S31 | Apply the Same Latent Bound | 597 | 1.5 |
| 33 | S32 | The Bound Has Three Kinds of Terms | 610 | 2.5 |
| 34 | S33 | A Conditional Gaussian Supplies the Target | 625 | 2.5 |
| 35 | S34 | Gaussian KL Becomes Mean Regression | 639 | 2 |
| 36 | S35 | Predict Noise Through the Mean | 651 | 3 |
| 37 | S36a | Equal Noise Errors, Unequal Bound Costs | 664 | 1.5 |
| 38 | S36b | Dropping Weights Changes the Objective | 686 | 1.5 |
| 39 | S37 | Reading the Objective | 700 | 0.5 |
| 40 | S38 | Terminal KL Need Not Vanish | 708 | 3 |
| 41 | S39 | A Fixed Encoder Is a Choice | 719 | 2.5 |
| 42 | S40 | One Bound, Two Models | 741 | 3 |
| 43 | S41 | Questions? | 771 | 1 |

### P13 — `problems13-ternary-rate-distortion`

| Baseline page | ID | Title | Main line | Minutes |
|---:|---|---|---:|---:|
| 1 | S01 | Ternary Rate–Distortion | 61 | 0.5 |
| 2 | S02 | Contents | 73 | 0.5 |
| 3 | S03 | Error and Lower Bound | 106 | 0.5 |
| 4 | S04 | Part (a): Ternary Hamming Loss | 114 | 2 |
| 5 | S05a | $\varphi(D)$ Is a Constrained Maximum | 128 | 1 |
| 6 | S05b | Target: The Shannon Lower Bound | 142 | 1 |
| 7 | S06 | Work: Justify the Four Steps | 156 | 4 |
| 8 | S07a | For Fixed $v$, Subtraction Only Relabels | 166 | 1 |
| 9 | S07b | Proof: Steps (i) and (ii) Hold Given $V$ | 180 | 1 |
| 10 | S08 | Proof: Removing the Conditioning, Step (iii) | 190 | 2 |
| 11 | S09a | Proof: The Budget Makes $Z$ Feasible, Step (iv) | 202 | 1 |
| 12 | S09b | Every Feasible Channel Obeys the Bound | 211 | 1 |
| 13 | S10 | Equality Needs Two Conditions | 223 | 1.5 |
| 14 | S11 | Optimize Error Entropy | 233 | 0.5 |
| 15 | S12 | Split Error Occurrence from Error Value | 241 | 2 |
| 16 | S13 | The Maximum Stops at Two Thirds | 251 | 2 |
| 17 | S14 | The Entropy Bound Has a Plateau | 261 | 2.5 |
| 18 | S15 | At Unit Budget, Use Less Error | 293 | 1 |
| 19 | S16 | Attain the Bound | 314 | 0.5 |
| 20 | S17 | Part (b): Uniform Source | 322 | 2 |
| 21 | S18 | Work: Build an Independent Error | 335 | 4 |
| 22 | S19 | Choose the Noise, Then Add It | 345 | 2 |
| 23 | S20 | The Construction Preserves Uniformity | 363 | 2 |
| 24 | S21 | The Ternary RD Formula Follows | 372 | 2 |
| 25 | S22 | A Quarter Error Costs About Half a Bit | 382 | 1.5 |
| 26 | S23 | Questions? | 396 | 1 |

### P14 — `problems14-star-variational-bound`

| Baseline page | ID | Title | Main line | Minutes |
|---:|---|---|---:|---:|
| 1 | S01 | A Star-Factorized Variational Bound | 53 | 0.5 |
| 2 | S02 | Contents | 65 | 0.5 |
| 3 | S03 | Read the Factorizations | 98 | 0.5 |
| 4 | S04 | The Exam Gives a Star Forward Law | 106 | 2 |
| 5 | S05 | Conditional Independence Is Not Marginal Independence | 119 | 2 |
| 6 | S06 | The Model May Use the Whole Tail | 138 | 2 |
| 7 | S07 | Recall: The Averaged ELBO Is a Lower Bound | 151 | 1.5 |
| 8 | S08a | The Task: Three Groups Form the Target | 166 | 1 |
| 9 | S08b | Two Different KL Penalties, Each With Its Own Outer Law | 179 | 1 |
| 10 | S09 | Expand and Condition | 188 | 0.5 |
| 11 | S10 | Work: Pair the Factors | 196 | 3 |
| 12 | S11 | Proof Route: Four Operations | 207 | 1.5 |
| 13 | S12 | Proof Step 1: Expand the Model Log | 221 | 2 |
| 14 | S13 | Proof Step 2: Match Each Forward Factor Once | 231 | 2 |
| 15 | S14 | Proof Step 3: Condition on the Clean Variable and Tail | 241 | 2 |
| 16 | S15 | Proof Step 4a: Each Interior Average Is a Negative KL | 251 | 2 |
| 17 | S16 | Proof Step 4b: The Prior Average Is $-K_{\text{prior}}$ | 261 | 2 |
| 18 | S17 | Work: Assemble and Check Signs | 271 | 5 |
| 19 | S18 | Proof Recap: One Factorization Chain | 282 | 2 |
| 20 | S19 | Check the Identity | 291 | 0.5 |
| 21 | S20 | Two Latents Already Need Both KL Penalties | 299 | 2 |
| 22 | S21a | A Binary Star With a Whole-Tail Model | 314 | 1 |
| 23 | S21b | Enumeration Matches the Decomposition | 339 | 1 |
| 24 | S22 | The Forward Factorization Fixes Each KL Target | 350 | 1.5 |
| 25 | S23 | Questions? | 360 | 1 |
