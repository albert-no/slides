# Evidence register

Append-only. Survey cutoff: 2026-12-23. All repository pointers below are at baseline `deb8210e5fbee14a0f21f731b3609949d9bde0e1` (B). A repo-relative pointer resolves as `https://github.com/albert-no/slides/blob/B/<path>`, replacing B by that SHA. Course sources establish existing scope, not independent correctness. Numerical empirical claims/figures will require full-text setup verification at stage 4; none are needed to approve the syllabus.

## E01 — Existing course and depth boundary
- Claim: the six folders cover DP, a diffusion-heavy generative review, memorization, MIA, unlearning and watermarking. They already contain substantially more proof material than fits a narrow fourteen-week selection.
- Source/version: B, `courses/privacy/OUTLINE.md`; `lectures/OUTLINE.md`; six topic leaf `OUTLINE.md` files.
- Setup: whole-series inventory; no enrollment or learning-outcome measurement.
- Does not establish: that every existing theorem, paper summary or cross-reference is correct. Several parent lookup line numbers are older than the leaf revision.
- Label: unresolved (inventory verified; mathematical reuse requires scoped verification).

## E02 — Pure DP and mechanisms
- Claim: existing randomized-response, Laplace and exponential-mechanism material supports W1–W2 without a new theorem branch.
- Sources: B, `courses/privacy/lectures/01-dp/dp2-pure-dp.html`, pp3–49, sections 01–04; Dwork–Roth, 2014, §§2.3, 3.2–3.4, https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf (verified primary PDF).
- Setup: declare adjacency and public dataset size before sensitivities; finite output range for the selected exponential-mechanism example.
- Does not establish: zero leakage, or equal utility for local and central trust models.
- Label: published result.

## E03 — Repeated releases
- Claim: post-processing, adaptive composition, group privacy and one subsampling setting form the W3 proof core.
- Sources: B, `01-dp/dp3-properties.html`, pp3–34 (lines77–571); Dwork–Roth §§2.3, 3.5; archived HW1 Q2, lines78–97.
- Setup: separate replace-one from add/remove adjacency and fixed-size sampling from Poisson sampling.
- Does not establish: interchangeable amplification formulae across samplers; no exact sampled-Gaussian accountant follows just by quoting a pure-DP amplification rule.
- Label: published result.

## E04 — Approximate DP and Gaussian noise
- Claim: privacy-loss analysis and Gaussian noise can be retained with their main proofs, while truncated Laplace is cut from the lecture core.
- Sources: B, `01-dp/dp4-approximate-dp.html`, pp3–20,28–51; Dwork–Roth Theorem3.22 and Appendix A.
- Setup: the familiar 1.25 constant bound has the stated epsilon range (0,1); sensitivity is L2. Delta is an event-inequality slack, not a universal probability that a person's data is revealed.
- Does not establish: exact optimal Gaussian calibration or arbitrary-epsilon validity of that sufficient bound.
- Label: published result.

## E05 — Rényi accounting
- Claim: Gaussian Rényi divergence, additive adaptive composition and conversion to approximate DP supply the one main accounting route.
- Sources: B, `01-dp/dp6-rdp.html`, pp22–54; Mironov, CSF2017, arXiv v3, Propositions1,3,7, https://arxiv.org/pdf/1702.07476.
- Setup: common order alpha>1; add RDP costs then convert. Exact divergence of a Gaussian pair is distinct from a sufficient approximate-DP bound.
- Does not establish: exact minimal epsilon after conversion or exact privacy for subsampled DP-SGD from an informal q-squared approximation.
- Label: published result.

## E06 — Private learning application
- Claim: ERM/SGD background, per-example clipping, Gaussian perturbation, accounting and release form one coherent W6 application.
- Sources: B, `01-dp/dp5-erm.html`, sections01,04,05 (pp3–9,33–58), selected framing from `dp7-ml-paradigms.html`; Abadi et al., CCS2016, Algorithm1 and privacy-accounting section, https://arxiv.org/abs/1607.00133 (v2). Sampled-accountant boundary: https://arxiv.org/abs/1908.10530.
- Setup: identify record/user unit, sampler, sum versus average, clipping norm and number of releases. Use a small supervised model for the worked mechanism; LLM fine-tuning is a contextual extension, not a promised utility result.
- Does not establish: useful LLM accuracy at a chosen privacy budget, or privacy of raw data merely because training is federated.
- Label: published result.

## E07 — MIA as testing
- Claim: the membership game, likelihood-ratio testing, ROC and DP-implied testing bounds are already present and support W7.
- Sources: B, `04-mia/mia1-foundations.html`, sections04–06 (lines844–1674); `exam/hw4.tex`, Q1–2; `overleaf/hw_exam/midterm26.tex`, Q2.
- Setup: explicit observation/access, member/nonmember sampling experiment, conditional error rates and priors; DP comparison requires neighboring datasets.
- Does not establish: posterior membership probability from AUC or FPR alone; a failed empirical attack does not certify DP.
- Label: published result (standard testing/DP facts); historical problem wording subject to E22.

## E08 — Loss, calibration and LiRA
- Claim: a bounded-loss generalization-gap result and one calibrated attack, LiRA, are enough for W8; the method catalogue can be dropped.
- Sources: B, `04-mia/mia3-theory.html`, Yeom section; `mia4-modern.html`, section02; Carlini et al., IEEE S&P2022, https://arxiv.org/abs/2112.03570 (v2), method/evaluation; `exam/final26.tex` Q2.
- Setup: Gaussian score model is an assumption for the classroom calculation. Evaluate low-FPR operating points and calibration, not just average accuracy.
- Does not establish: Gaussian scores in every model, universal attack optimality of a fitted LiRA, or that small generalization gap guarantees little leakage.
- Label: published result, with illustrative Gaussian model.

## E09 — LLM prerequisites
- Claim: tokens, conditional next-token probabilities, training NLL, sampling, and pretraining versus fine-tuning suffice for privacy applications.
- Source: B, `02-generative/llm.html`, sections01,03,05; retain only contextual decoder/attention explanation from section02.
- Setup: one toy sequence makes the chain rule and the probability-to-loss conversion visible.
- Does not establish: a need for full transformer algebra, RLHF/DPO derivations or any diffusion machinery.
- Label: illustrative example (planned) grounded in existing scope.

## E10 — Memorization measurement
- Claim: canary/rank/exposure and controlled extraction distinguish memorization measurement from membership decisions.
- Sources: B, `03-memorization/memorization-llm.html`, pp10–26 and section02; Carlini et al., USENIX Security2019, exposure definition, https://arxiv.org/abs/1802.08232 (v3); Carlini et al., USENIX Security2021, threat model/evaluation, https://arxiv.org/abs/2012.07805 (v2).
- Setup: synthetic canaries, known candidate space and explicit rank/tie rule; extraction results depend on query access and budget.
- Does not establish: real-world private-record membership from a fluent completion, universal efficient enumeration, or a cryptographic security claim.
- Label: published result; classroom rank algebra is illustrative, not a new theorem.

## E11 — LLM MIA validity
- Claim: score calibration must be paired with matched controls and a stated pretraining/fine-tuning setting.
- Sources: B, `04-mia/mia5-llm.html`, sections02–04; Duan et al., COLM2024, dataset construction and distribution-shift analysis, https://proceedings.colm.cc/paper_files/paper/2024/hash/874411a224a1934b80d499068384808b-Abstract-Conference.html and https://openreview.net/pdf?id=av0D19pSkU.
- Setup: train/nontrain source, domain/time/length confounds, baseline access, score threshold and FPR.
- Does not establish: that MIA never works on LLMs or that every date-based dataset invalidates every possible evaluation. Do not promote existing toy-model scaling or fixed-model oracle propositions to empirical impossibility theorems.
- Label: published result.

## E12 — Certified unlearning
- Claim: retraining is the reference distribution; existing influence/Newton and residual-to-noise arguments can form W11 at their existing depth.
- Sources: B, `05-unlearning/unlearning1-foundations.html`, sections01,03, especially pp24–46; Guo et al., ICML2020, https://proceedings.mlr.press/v119/guo20c.html; `exam/hw4.tex`, Q4–5.
- Setup: distinguish the full-data influence Hessian from the retained-objective Newton Hessian. The classroom output-noise comparison must noise both outputs; it is not Guo's objective-perturbation construction. Keep valid convex/local smoothness assumptions explicit.
- Does not establish: certified deletion for nonconvex LLMs, a certificate against a noiseless deterministic retraining point mass, or a guarantee about an interactive deletion history.
- Label: published result plus explicitly labelled classroom adaptation; historical prompt corrections in E22.

## E13 — LLM unlearning, one objective pair
- Claim: GA versus NPO and a single retain/forget benchmark are a narrow W12 application; certification and behavioral suppression remain distinct.
- Sources: B, `05-unlearning/unlearning2-llm.html`, sections01–03; Zhang et al., COLM2024, §§2–3, https://arxiv.org/abs/2404.05868 and https://openreview.net/pdf?id=MXLBXjQkmb; `exam/final26.tex`, Q3(a–c).
- Setup: fixed positive reference probabilities, stated beta, forget/retain data, evaluation access and budget.
- Does not establish: a universal bound on parameter-gradient norm merely because the NPO scalar multiplier is bounded; no universal deletion certificate or universal advantage over GA.
- Label: published result; gradient identities are a classroom calculation.

## E14 — Statistical text watermarking
- Claim: one green-list mechanism and one SynthID-Text case suffice for W14, reusing hypothesis-testing literacy.
- Sources: B, `06-watermark/watermark.html`, sections01–02 and SynthID portion of07; `courses/trustworthy-ai/lec11-synthetic-media.html`, pp14–27,37–43 and origin/truth framing. Kirchenbauer et al., ICML2023, §3, https://proceedings.mlr.press/v202/kirchenbauer23a.html; Dathathri et al., Nature2024, Figs1–3 and evaluation, https://www.nature.com/articles/s41586-024-08025-4.
- Setup: supported generator/detector, token dependence, nominal versus measured FPR, text length and stated sampling conditions.
- Does not establish: privacy, truthfulness, training-record ownership, or human authorship from absence of a mark. No cryptographic attacks, constructions or removal procedures are part of this proposal.
- Label: published result.

## E15 — Bounded hallucination connection
- Claim: a brief reliability comparison can distinguish factual support from memorization and private-data leakage without turning the course into general Trustworthy AI.
- Sources: B, `courses/trustworthy-ai/lec06-hallucination.html`, pp3–17,53–60,72; paired notes. FActScore, Min et al., EMNLP2023, task/evaluation definition, https://aclanthology.org/2023.emnlp-main.741/; SelfCheckGPT, Manakul et al., EMNLP2023, method/limitations, https://aclanthology.org/2023.emnlp-main.557/.
- Setup: compare externally supported facts with consistency among generated answers; source quality and benchmark domain matter.
- Does not establish: consistency implies truth; factuality implies privacy; RAG or abstention removes all errors. No new conformal-prediction proof or full calibration unit.
- Label: published result.

## E16 — Recent-topic candidates, bounded survey
- Claim: existing curriculum can be refreshed with a few verified examples rather than a survey of every new attack.
- Sources: InfoRMIA v2 (2025), §§3–4, https://arxiv.org/html/2510.05582v2; Hayes et al., NAACL2025, probabilistic extraction definition, https://arxiv.org/abs/2410.19482 (v3); Ahmed et al., 2026 preprint, experiment setup, https://arxiv.org/abs/2601.02671 (v1). These appear in the privacy/Trustworthy AI sources already.
- Setup: InfoRMIA is a candidate token-level illustration in W10; probabilistic extraction and a production-model study are candidates for W13. Production study experiments ran Aug–Sep2025, not the date of this proposal.
- Does not establish: present-day behavior of those services, known membership of undisclosed training corpora, or general superiority. No numerical result approved without figure-level verification; no reproduction of extracted private/copyrighted content.
- Label: unresolved (primary identities and scope verified; final example/figure selection held for stage 4).

## E17 — Historical homework 1
- Claim: existing HW1 supplies non-diffusion privacy exercises.
- Source: B, `courses/privacy/exam/hw1.tex`, due March31,2026: Q2 subsampling lines78–97; Q4 additive-DP counterexamples lines175–198; Q5 bounded uniform noise lines247–254; Q6 mechanisms lines267–286; Q7 unbounded/bounded means lines314–334.
- Setup: select only listed problems/subparts after prerequisites; identify adaptations.
- Does not establish: the stored solution is error-free, or that every old exercise fits sixty minutes unchanged.
- Label: unresolved (provenance verified, stage-4 solution/timing check pending).

## E18 — Historical homework 2
- Claim: HW2 supports early RR and private-regression sessions.
- Source: B, `courses/privacy/exam/hw2.tex`, due April13,2026: Q1(a–b), lines31–46; Q3(a–c), lines148–167. Other selected-era exercises overlap 2025 midterm.
- Setup: Q1 one-hot response changes two coordinates under replacement; Q3 classroom adaptation replaces implementation with a fully specified algorithm and a worked example, with a defined zero-denominator convention.
- Does not establish: utility of a noisy ratio near zero; no proof of privacy from an undefined algorithm.
- Label: unresolved (historical source verified).

## E19 — One diffusion-free exercise from HW3
- Claim: HW3 Q4 is Gaussian KL and does not require diffusion, unlike most of that sheet.
- Source: B, `courses/privacy/exam/hw3.tex`, actual enumerated Q4, lines235–241.
- Setup: spherical multivariate Gaussians, positive variances. Correct the final-line sigma-subscript typo in the adapted statement.
- Does not establish: a need to retain DDPM, DDIM, score matching or Langevin exercises.
- Label: published result (standard Gaussian identity); problem provenance verified.

## E20 — Historical homework 4
- Claim: HW4 provides testing, leakage and unlearning problems, including cumulative sessions during overview weeks.
- Source: B, `courses/privacy/exam/hw4.tex`: Q1 NP lines35–58; Q2 DP/MIA lines96–116; Q3 generalization gap lines156–193; Q4 influence lines232–255; Q5 certification lines296–323; matching HTML/PDF archive.
- Setup: select subparts, not the complete five-problem sheet in one hour. E22 identifies required corrections.
- Does not establish: that backup-problems, hw4old or drafts were assigned.
- Label: unresolved (provenance verified; solution recheck required).

## E21 — Historical exams
- Claim: midterm/final archives offer concrete prior questions for the new sessions.
- Sources: B, `courses/privacy/exam/midterm26.pdf` Q1 central/local variance and Q2 testing/DP; matching `overleaf/hw_exam/midterm26.tex`, lines57–84,155–182. `midterm25.pdf` Q2 random-record release; matching source lines128–137. `final26.pdf` Q2 LiRA and Q3 NPO, matching `exam/final26.tex`, lines132–155,198–226. PDF question text inspected against the source for these selections.
- Setup: these are 2025/2026 archives. 2027 drafts and unused candidates are NOT historical exam questions. Final25 is diffusion-focused and is not selected.
- Does not establish: correctness of every archived solution. Final26 Q1 is explicitly excluded.
- Label: unresolved (historical provenance confirmed; exact adapted solutions/timings held).

## E22 — Corrections required before problem reuse
- Claim: the following defects should not migrate into new teaching material.
- Sources: B, HW4 Q1(a): continuity of G does not force G(0)=1 under the written assumptions. Use Q1(b–c) with a supplied positive threshold of exact size; if later assigning (a), repair its support assumptions. HW4 Q2(c) mixes the loose numerical example with a stronger bound; select (a–b), not (c). HW4 Q3(d) is a separate unbounded Gaussian model, not an additional assumption on the bounded-loss model; select (a–c). HW4 Q4 requires a differentiable minimizer path, not just strong convexity at t=0. Q5 must explicitly compare two Gaussian-perturbed outputs and avoid incompatible global strong-convexity/global-Lipschitz assumptions on all of R^d; take a valid local residual bound as supplied. Final26 Q3(d): a bound from above on ||gradient pi|| cannot prove GA divergence; select (a–c), do not repeat the title's universal bounded-versus-divergent claim.
- Setup: mathematical consistency audit of the planned subparts, not a request to edit the historical originals.
- Does not establish: a completed full solution audit. Adaptations must be labelled, rechecked and recorded at stage 4.
- Label: our calculation (logical checks; no generated figure).

## E23 — Core proof guardrails
- Claim: source-faithful reuse still needs explicit scope where the old presentation overstates it.
- Sources: B, memorization-llm pp11–17 (exposure and top-N equivalence need a tie convention); dp6 pp45–54 (exact Gaussian divergence is not exact approximate-DP calibration); unlearning1 pp25–46 (full-data versus retained-data Hessian; objective perturbation versus pedagogical output noise); mia5 pp65–86 (empirical studies versus toy models).
- Setup: retain useful existing derivations with corrected qualifications; do not deepen the syllabus to repair an avoidable claim.
- Does not establish: all four decks passed review. Selected statements must receive a proof/source check during slide planning and exact-commit review.
- Label: our calculation (reuse audit).

## E24 — Design and continuity sources
- Claim: rigorous core proofs can be retained while using more slides; the last two weeks can borrow concept-first exposition without borrowing all Trustworthy AI scope.
- Sources: B, `PLANNER_BRIEF.md`; `DESIGN_SYSTEM.md` §§1,2,4,5,6,8,9,10; privacy leaf outlines; `courses/trustworthy-ai/OUTLINE.md` course/mode and cross-folder reuse; matching graduate exemplar opening sequence in `02-generative/diffusion2-ddpm.html` (presentation rhythm only).
- Setup: C12–C14 add a stricter plain-black-prose readability trigger. No type shrinking, fixed page ceiling or automatic migration of a selected main proof to notes.
- Does not establish: a completed render review. IDs/page mapping and visual acceptance are stage-4/build-review work.
- Label: unresolved (normative source inspected; implementation not started).

## E25 — LiRA needs reference distributions, not a calibration unit
- Claim: teach why a fixed record's score is compared under IN and OUT reference distributions as part of LiRA itself. A separate probability-calibration curriculum is not a prerequisite.
- Sources: Carlini et al., IEEE S&P2022, https://arxiv.org/abs/2112.03570v2, LiRA method; B, `courses/privacy/lectures/04-mia/mia4-modern.html`, section02; E08.
- Setup: the classroom Gaussian model explicitly assumes score distributions; show their likelihood ratio and a threshold selected for a desired FPR. Distinguish reference-relative evidence from classifier confidence calibration.
- Does not establish: that fitted references are perfect, or that false-positive validation may be skipped. No ECE, reliability-diagram or temperature-scaling unit is required here.
- Label: published result; curriculum selection is a planning judgment.

## E26 — Watermark basics suitable for simple questions
- Claim: green-list sampling and an idealized detection model support basic quantitative questions without the advanced watermark branches.
- Sources: E14; B, `courses/privacy/lectures/06-watermark/watermark.html`, lines245–405, green mass and null-statistic sections; `courses/trustworthy-ai/lec11tech.html`, green-list/null/z-statistic sections.
- Setup: if green indicators are assumed independent Bernoulli(gamma) under a toy null, ask for count mean/variance, a standardized score, and how the expected signal changes with length. A short probability-table example can ask how a logit boost changes green mass. State independence as a model, not a fact about every generated text; finite-length normal approximation is not exact.
- Does not establish: that watermarking is cryptographic privacy, factual verification, or that these are existing historical exam questions. They are proposed new lecture illustrations/possible future assessment questions, pending detailed specification.
- Label: illustrative example.

## E27 — Two distinct deanonymization source candidates
- Claim: recent agent-assisted re-identification and swarm-based attribution can anchor W14, but are different studies with different targets/evidence.
- Source A: Lermen et al., USENIX Security2026, https://www.usenix.org/conference/usenixsecurity26/presentation/lermen (abstract/dataset summary), also arXiv2602.16800. Distinguish Internet-enabled evaluation from closed-world matching. The venue and older preprint summaries differ numerically; no numeric claim is approved here.
- Source B: Lande and Roskot, CCDCOE December2026 report, official summary https://www.ccdcoe.org/news/2026/who-is-behind-the-name-attributing-cyber-threat-actors-in-open-sources/; linked report, §§5,7. This source specifically describes a swarm of virtual experts for source-backed cyber-threat attribution. Official summary and indexed results/conclusion checked; direct full-PDF web open failed, so detailed figure/metric verification remains pending.
- Setup: teach the privacy threat and evidence quality at overview level, with synthetic diagrams and aggregate results only. Ask what ground truth, candidate universe and independent evidence support an identity claim.
- Does not establish: that swarm agreement verifies a person's identity, that all anonymous users can be identified, or that these are the exact paper Albert had in mind. Do not merge the two studies' claims. No live deanonymization, identifying individuals, prompts, operational pipeline instructions or public disclosure of personal information.
- Label: published result for source A; unresolved detailed evidence for source B (technical report, not presumed peer-reviewed).

## E28 — Other recent issues: agent disclosures and indirect inference
- Claim: agent privacy evaluation can distinguish inappropriate direct disclosure from indirect clues that reveal an attribute.
- Sources: InferPriv, Huang et al., October25,2026 preprint v1, §§3–6, https://arxiv.org/html/2610.34640v1; AgentCIScope, Guo et al., October13,2026 preprint v1, §§3–4 and limitations, https://arxiv.org/html/2610.19158v1. Primary pages and section structure verified.
- Setup: InferPriv is the selected W14 companion case: a recipient learns beyond the information needed for a task. AgentCIScope is optional supporting context about permitted source-to-destination information flow, not an extra mandatory study. Use synthetic task examples; distinguish benchmark inference/judging from observed real-world harm.
- Does not establish: calibrated individual attribution, a universal service leakage rate, or that good task completion guarantees appropriate disclosure. No performance figures approved until setup/figure audit. These are preprints, not described as established consensus.
- Label: unresolved (bounded overview selection verified; detailed empirical claims held).

## E29 — Historical-session preservation after moving watermarking
- Claim: moving watermarking to W10 does not require mislabelling new watermark questions as past exam material.
- Sources: B, committed `.tex` files in `courses/privacy/exam/` and `courses/privacy/overleaf/hw_exam/`, searched for watermark/green-list/green-token terms; no identified watermark question. E17–E22 cover the actual historical selections.
- Setup: W10's hour uses earlier-topic HW4 Q2(a–b); new E26 watermark illustrations sit inside the lecture and can later become future assessment material. W11–W14 historical sessions shift so prerequisites remain satisfied.
- Does not establish: that no watermark question exists in any uninspected external archive or PDF-only collection. No new homework/exam assignment is authorized by this proposal.
- Label: unresolved (bounded archive search; curriculum mapping verified).

## E30 — First-folder checked refinements
- Claim: W1–W3 can retain the approved proofs and past problems without new theorem branches; mathematical qualifications must be repaired in the active adaptation, not the archived original.
- Sources/version: B, dp2-pure-dp.html pp3–49; dp3-properties.html pp3–34; exam/hw1.tex Q5,Q7; exam/hw2.tex Q1; exam/midterm26.pdf Q1, printed pp1–2. Exact source text and PDF checked again on 2026-12-23.
- Setup/corrections: RR finite-epsilon proof uses 0<gamma<1/2, with endpoints discussed separately. Fixed-size subsampling is on multisets (or a permutation-invariant base mechanism), with a uniform replacement coupling; sorted positional vectors do not automatically differ in one coordinate. HW1 Q7(a) needs strictly disjoint accuracy intervals, including t=0: select means 0 and 2t+1, not 0 and 2t. HW1 Q5 uses a positive-measure support event, not a singleton density argument. M26 Q1 variance is conditional on a fixed dataset; exact matched sample size is epsilon² exp(epsilon) n_c²/[2(exp(epsilon)-1)²], approaching n_c²/2 for small epsilon.
- Does not establish: a new privacy guarantee, population-sampling variance, privacy amplification for a revealed sample or an interchangeable DP-SGD accountant.
- Label: our calculation / corrected classroom adaptation. Full solution contracts are in the first-folder evidence and plan.

## E31 — Second-folder checked refinements and integration
- Claim: the W1–W3 approved checkpoint is preserved in the pushed parent5fa47e3e8c402327f2b0d04dc401c18a4d73242d, whose only changes from406cd1e are parent job/work-r0 logs. All six reviewer-owned parent records matched before the next header update; GitHub REST head matched.
- Sources: exact git parents/diff and REST branch ref, checked2026-12-23. Second-folder local/primary checks are recorded in ../2026-12-23-privacy-w04-w06/evidence.md E01–E16 and its complete plan-v1.md.
- Setup/corrections: archived Gaussian proof drops a threshold correction; active theorem/proof explicitly covers0<epsilon<1,0<delta≤1/2 with the same classical sufficient scale and a complete elementary tail argument. DP-SGD uses clearly declared add/remove adjacency and independent Poisson sampling with a fixed public normalizer; its sampler-specific accountant is stated, not newly derived. HW2 Q3 solution omits epsilon in one Laplace scale and needs a total denominator convention. HW3 Q4 has variance-index/density-normalizer corrections; its header does not support an inferred2026 offering date. Historical midterm25 Q2 is verified on printedpage2/5. The parent course-map total212 is stale relative to accepted220 and is assigned to the next outline refresh.
- Does not establish: optimal Gaussian noise, an exact q-squared accountant, all-epsilon validity, or authorization to change archived sources/first-folder teaching. F09 remains deferred. Later folders remain held.
- Label: verified integration and corrected classroom adaptations.

## E32 — Third-folder source checks and second-folder integration
- Claim: approved folders1–2 are preserved at pushed parent5417ca56742d8a942b6279d742cfb02a2c472c72, direct child of second-folder closeoutcb0b50567ffa6f01f03f3ecc365953e894feeaa7. Only parentjob/evidence/newwork-r0-folder2 logs changed; frozenwork-r0 unchanged; REST head matched. Course is incomplete2/6,473main+473notes,1080minutes.
- Sources: exactgitparents/diff, parentwork-r0-folder2 andRESTrefchecked2026-12-23. Third-folder sources at5417ca5: archivedmia1/mia3/mia4, M26Q2PDFpp2–4/matchingTeX, HW4Q1(b–c); primaryCarlini2112.03570v2, Yeom1709.01604v5, KairouzICML2015§2. Complete locators/solutioncontracts and figureprovenance in ../2026-12-23-privacy-w07-w08/evidence.md E01–E16.
- Setup/corrections: M26Q2(a)'s oldsolution starts from inequalities that do not rearrange to the claimed bounds; activeproof instead usesP0(Sᶜ)≤e^εP1(Sᶜ)+δ andP1(S)≤e^εP0(S)+δ. Itsδmin=.5claim is for the stipulatedtwo-inputexperiment, with bothdirections/all8eventschecked. HW4Q1(a) remainsomitted; supplyτ*>0with exactsize for(b–c). Distinguish signedadvantage fromabsolute, βpower fromFNR, fixed-neighbor versuspopulation/reference experiments andboundedloss versusrawcrossentropy. LiRAalgorithm/figures3–4verifiedagainstv2; fittedGaussian scores are not universallyNPoptimal or automaticallynormal. GeneralGaussian/equalvariancealgebra andtoyROC valueschecked.
- Does not establish: newtheorembranches, universalprivacycertificationfromattackfailure, populationFPRfromzeroobservederrors, a standalonecalibrationunit, newhistoricalwatermarkquestions or any permission to change acceptedfolder1/2/F09/archive. Folder3plan target163main/pairednotes is flexible; exact360min andapprovedscope remain. Laterfoldersheld.
- Label: verified integration, publishedresult selection and corrected classroom adaptations.


## E33 — Third-folder approved closeout and pending integration
- Claim: child closeout478926a2189686662bf3c65a2b8de7244a10a794 is the direct child of approved385f0ccfe9fe0f598256c404cc8ded80bd7deb43. Its only changes are childlog review-r2.md/job.md/evidence.md. All seven reviewer-owned child records match the working copies; frozen predecessor reports/plans/review/requests are unchanged. REST childhead matches478926a.
- Sources/version: exactgitparents/diff and GitHub REST branch refs, independently checked2026-12-24 after the00:43KST closeout pointer. Detailed review/verification in ../2026-12-23-privacy-w07-w08/review-r2.md and evidence.md E22.
- Setup: approved folder3 adds166main+166pairedarticles and360minutes. REST parent still5417ca56742d8a942b6279d742cfb02a2c472c72, an ancestor19commits behind. Fast-forward integration is now authorized to exact478926a, followed only by a new parentlog checkpoint. If completed and verified, cumulative totals will be639main+639notes,1440minutes,3/6folders. Currently only2/6 are integrated.
- Does not establish: completed integration, a completed14-week course, release of folders4–6, a new review round, PR/merge permission or permission to edit reviewed content/first-folderF09. Approval stays pinned to385f0cc.
- Label: verified closeout and administrative integration authorization.


## E34 — Third-folder integration and fourth-folder source checks
- Claim: pushed parenta7b70fc195c20f6cabcc264315b3e68dbe169271 is the direct child of approvedfolder3closeout478926a2189686662bf3c65a2b8de7244a10a794. Exactlythreeparentlogpaths changed; frozenwork-r0/work-r0-folder2 unchanged, sixreviewerparentrecords matchedbeforelivingupdates, RESTheadmatches. This completes E33's pendingintegration: courseincomplete3/6,639main+639notes,1440min.
- Sources/version: exactgitparents/diff and RESTrefs checked2026-12-24; work-r0-folder3.md. Folder4 baselinearchivesLLM/memorization/watermark/MIA and F26Q2PDFp5/TeX,HW4Q2–3; published SecretSharerUSENIX2019, KGWICML2023, SynthIDNature2024, Min-KICLR2024, DuanCOLM2024, HayesNAACL2025. Full locators and checked numerical/solution contracts in ../2026-12-24-privacy-w09-w11/evidence.md E01–E18.
- Setup/corrections: canary rank needs fixedtieconvention and candidate/scoring scope; exposure is notautomaticallyp-value/querycomplexity. Greedy and stochastic measurement differ. Green-list size fractionγ neednot equalbaseprobabilitymassg; independentBernoullinull is a classroomassumption, not a realtext theorem. Gaussianexammodel is unbounded/idealized. HW4Q2solution complementceiling sign/direction corrected, ε0handledwithoutdivision; HW4Q3continuousdensity premise applied totraining-averagedmarginal laws rather than a fixedfiniteempiricalCDF. Source originals untouched.
- Does not establish: completedfolder4, a newdepth/time/scopeapproval, realworldwatermarkFPRfromtheoryalone, membershipcertaintyfromscores, allLLMsafe/unsafeclaims, permissiontoeditalreadyapprovedfolders/F09 orreleasefolders5–6. NoPR/merge/limit/timer. Basicwatermarknumbersarenewlectureexamples,nothistoricalproblems.
- Label: verifiedintegration, publishedresultselection and correctedclassroomadaptations.

## E35 — Folder4 final selection follows the one-extension limit
- Decision/source: parentplan-v2 says one reference comparison or token-level extension forW11. Child evidenceE19 and fullplan-v1 select sequence-loss plusMin-K only, with2min conceptualLiRArecall; no newreference-contrast estimator. Thirty-minute score block and25-minute tokenexample retain the approved budgets.
- Setup: final child targets51/26/52/27/50/30=236main+236articles,540min; six ID sequences and every section/total checked. Duan Table1 active comparison is LOSS/Min-K forWikipedia(.516/.517) andGitHub(.678/.683), Pythia-DEDUP12B; earlier registeredRef cells notused. No newstudy/depth/scope added. Integrationstatus fromE34 unchanged.
- Limits/label: planningchoice and checked source selection, not completedslides, empiricalreplication orapproval. Folder4workorderonly; laterfoldersheld.


## E36 — Fourth-folder approved closeout and pending integration
- Claim: child closeout6f121a8f6eb79fef70d552a922dd767caf7be271 is the direct child of approvedfcc2788f03c53f62e81c8c11458d166a94ae1384. Exactly three childlog paths changed:review-r3.md,job.md,evidence.md. All eight reviewer-owned child records match the working copies before living updates; earlier frozen request/plan/review/work records unchanged. REST child head matches6f121a8.
- Sources/version: exactgit parents/diff and GitHub REST branch refs, independently checked after the2026-12-24 02:19KST closeout pointer. Final content verification in ../2026-12-24-privacy-w09-w11/review-r3.md and evidence.md E25; no open blockers.
- Setup: approved folder4 adds248main+248pairedarticles and540minutes. Parent REST remainsa7b70fc195c20f6cabcc264315b3e68dbe169271, an ancestor28commits behind. Fast-forward integration is now authorized to exact6f121a8, followed only by a fresh parentlog work-r0-folder4 checkpoint. If completed and verified, cumulative totals will be887main+887notes,1980minutes,4/6folders. Currently only3/6 are integrated.
- Does not establish: completed integration/course, folder5–6release, a new parentreviewround, permissiontoeditreviewedcontent/outlines/F09, PR/mergepermission or a sessionlimit. Approval remains pinned tofcc2788.
- Label: verified closeout and administrative integration authorization.


## E37 — Fourth-folder integration and fifth-folder release
- Verified integration: parent4de94830001d4374458fc999c4bdd4bfa26a865d is the direct child of6f121a8f6eb79fef70d552a922dd767caf7be271. Only parentjob/evidence/work-r0-folder4 logs changed; all six parent reviewer copies matched before living updates, earlier frozen checkpoints/child tree unchanged, REST head matches. E36's pending integration is complete:4/6folders,887main+887notes,1980min. No new parent content-review round.
- Folder5 sources checked at that baseline: archived unlearning PartI/II and notes, HW4Q4–5 TeX/PDF; Guo ICML2020; Zhang et al. COLM2024 (arXiv2404.05868v2 calculations/Figure2); Maini et al. pinnedTOFU arXiv2401.06121v1; acceptedW4 Gaussian theorem and official Dwork–Roth AppendixA. Full sources/solutions/adaptations in child2026-12-24-privacy-w12-w13/evidence.md E01–E16.
- Decisions: fixed original denominator, full-Hessian influence distinct from retained-Hessian Newton; valid differentiable path/local gradient premise; error-to-retraining rather than deletion-choice sensitivity for the one-release noisy comparison. Keep acceptedδ≤1/2 range. Corrected historicalQ5(b–c) uses two noisy outputs and supplied valid residual. GA/NPO per-example gradient weight, not universal parameter-gradient boundedness. OneTOFU benchmark, two reference-model roles, p-value not deletion probability. ArchivedNPOcrop differs from pinnedv2 curves, so new captures required; archive unchanged.
- Complete stage4 plan targets55/29/53/28=165 main and165notes,360min with unchanged approved weekly/section budgets. Parentplan-v2 curriculum and plan-v3 sequence unchanged. This releases ONLY folder5; no completed-slide claim, new depth/time unit, release of folder6/F09, PR or merge. No actual limit/timer.


## E38 — Fifth-folder approved closeout and pending integration
- Claim: child closeout93696c5617d9632dd99e8c0ade58d081fb0c4796 is the sole/direct child of approved94cdbd26d2b50e746e6c2d10f43e88d84119d32e. Exactly three child-log paths changed: review-r3.md, job.md and evidence.md. All eight reviewer-owned child records match the working copies before living updates; earlier frozen request/plan/review/work records unchanged. REST child head matches93696c5.
- Sources/version: exact git parents/diff and GitHub REST branch refs, independently checked after the2026-12-24 03:49KST closeout pointer. Final content verification in ../2026-12-24-privacy-w12-w13/review-r3.md and evidence.md E23; no open findings.
- Setup: approved folder5 adds173 main+173 paired notes and360min. Parent REST remains4de94830001d4374458fc999c4bdd4bfa26a865d, an ancestor15 commits behind. Fast-forward integration is now authorized to exact93696c5, followed only by a fresh parent-log work-r0-folder5 checkpoint. If completed and verified, cumulative totals will be1060 main+1060 notes,2340min,5/6folders. Currently only4/6 are integrated,887/887/1980.
- Does not establish: completed integration/course, folder6 release, a new parent content-review round, permission to edit reviewed content/outlines/F09, PR/merge permission or a session limit. Approval remains pinned to94cdbd2; bf9f1be's honestly recorded IDs+checks process exception remains accepted without history rewrite.
- Label: verified closeout and administrative integration authorization.


## E39 — Fifth-folder integration and final-folder stage4 release
- Verified integration: parent260bfc05ac08de7e5dde9de08ffc5b4107cf2f15 is the sole/direct child of93696c5617d9632dd99e8c0ade58d081fb0c4796. Only parentjob/evidence/work-r0-folder5 changed; six reviewer parent records matched before living updates; previous checkpoints and accepted content unchanged. REST head matches. E38 integration is complete:5/6folders,1060main+1060notes,2340min; no parent content-review round consumed.
- Sources and decisions: child2026-12-24-privacy-w14/evidence.md E01–E16 records the full proceedings Lermen2026paper (Figure3left, controlled matching, not online-agent curve), fully retrieved Lande–Roskot CCDCOEreport, InferPrivv1 metric/denominator/interface audit, and Final26Q3(a–c)TeX plus printedPDFp7. CCDCOE's historical records do not support strong reconstruction claims, so its numeric comparisons are omitted. InferPrivAppendixA.2reply-only interface is chosen over conflicting Def5.3notation, disclosed in the note. These decisions resolve parentE27/E28 pending checks without adding a study/depth/time unit. OptionalAgentCIScope omitted.
- Stage4 preserves45/35/20/20lectureminutes,120+60total;54/36targets (90main+90notes), all rows/sections/source IDs checked. Historical title/pointwise-envelope repairs and half-gradient convention are explicit; defective(d)notassigned. Synthetic examples and numeric checks verified; no model experiment or live identification.
- Released scope:06-agent-privacy only plus four authorized outline surfaces; accepted01–05leaves/teaching, archive/exams/sharedfiles/F09/parentlogs untouched. Built target1150/1150/2520 is not completion. Parent final cumulative audit and log closeout remain necessary after approved/verified folder6integration, before any PR. No merge or limit/timer.


## E40 — Sixth-folder approved closeout and pending integration
- Claim: child closeout498fd9ddfa93f34cf8fab47c1f52ae4e0776fbec is the sole/direct child of approved7b90e60e38e4239c464c1e93a9ea7db8df6dd4f5. Exactly three child-log paths changed: review-r2.md, job.md and evidence.md. All six reviewer-owned child records match the working copies before living updates; frozen requests/plan/review/work predecessor records unchanged. REST child head matches498fd9d.
- Sources/version: exact git parents/diff and GitHub REST branch refs, independently checked after the2026-12-24 05:02KST closeout pointer. Final content verification in ../2026-12-24-privacy-w14/review-r2.md and evidence.md E22; allF01–F13closed. Strict ID-only84e351cb890ade8a625b5c1f50bdfe5216c314f6 verified in r1.
- Setup: approved folder6 adds90main+90pairednotes and180min. Parent REST remains260bfc05ac08de7e5dde9de08ffc5b4107cf2f15, an ancestor12commitsbehind. Fast-forward integration is now authorized to exact498fd9d, followed only by a fresh parent-log work-r0-folder6 checkpoint. If completed and verified, cumulative totals will be1150main+1150notes,2520min,6/6folders. Currently5/6integrated1060/1060/2340.
- Does not establish: completed integration, final course approval, completion of the cumulative audit, or permission to edit reviewed content/outlines/status/F09. Those follow separate verification/work-order gates. No parent content-review round consumed; no PR/merge permission or session limit. Child approval stays pinned to7b90e60; parent approval is pending.
- Label: verified closeout and administrative integration authorization.


## E41 — All six approved folder closeouts integrated (verified checkpoint)
- Parentecfc03783cf531f34a9685bdaa322f7fb5b02e0d is the sole/direct child of approved folder6 closeout498fd9ddfa93f34cf8fab47c1f52ae4e0776fbec. Exactly parentjob/evidence/work-r0-folder6 changed; all six reviewerparentcopies matched before livingupdates; frozen earlierwork-r0checkpoints unchanged. RESTparenthead matches. E40's pending integration is complete:6/6folders,1150mainpages+1150notearticles,2520min. Parent stillrequires finalreview; no new contentreviewround consumed.
- Source: exactgitparents/diff/recordcomparison andGitHubRESTref, checked after2026-12-24 05:04KST pointer. Childreview-r2approvalremains7b90e60; integration preserves all12childcommits unchanged. No merge/PR/limit/timer.

## E42 — Cumulative preservation and inventory preflight (independent verification)
- At exactecfc037, all six active folder trees are byte-identical to their respective approved childcommits c27f24f/3a1bb40/385f0cc/fcc2788/94cdbd2/7b90e60, including currentleafoutlines. Thus finalcleanupneednotreopenteachingorredo1150visualreviews. ExpectedauthorizedexceptionsareF09onenotephraseandstatus-onlyoutlinesunderplan-v4.
- IndependentHTMLinventory: exactly14lecture+14problemdecks and28pairednotefiles;1150mainpages=1150articleIDs, eachdeckuniquelypairedinorder. Lecturepages753/problem397; allpacearrayssum120/60perweek,1680+840=2520min. Foldercounts220/253/166/248/173/90. IDs/pagecountsandweeklycoursemap agree.
- OriginalB=deb8210 archivecomparison: all124legacyfiles presentunderbackup;76byte-identical,48differonlybytheapprovedreference-depth/outline-path substitutions. Entirebackupincludingindexand14externalmove-repairfiles unchangedsincefolder1approval. Exams/overleaf/reference/sharedscripts unchangedfromB. ActualrelativeHTMLhref/srcscan of activeandarchivedprivacylectures finds0missingtargets; thisdoesnotclaimallTeXresourcesorexternalURLsareavailable.
- All28existingper-deckcheckscripts returned0 withtheirPASSsummaries (p1uses“ALL29CHECKSPASS”;p5onecombinedPASS);56HTMLlintclean. Fulltreeoutline-lintinscratchreportsoneinheritedexternalabsolutepathmiss trustworthy-ai/OUTLINE.md:333 and7warnings, not a newprivacyregression. Checks haveboundedassertioncoverage, notindependentproofsof allfacts. No newmainrenderclaimor empiricalreplication.
- Sources: exactgitobjects, parsedactiveHTML/notes, original-to-movedbytes andapprovedpathrepairs, localcheck/lintoutputs. Scratchreview/privacy-parent/folder6-ecfc037 containsmanifest/preflight/checkreports. Label: our verification, not newscientificresult or finalapproval.

## E43 — Deferred locator and current status facts (verified local source)
- F09fromfolder1frozenreview-r2 is a note-navigationerratum, not a mathematical/exam-pagecorrection: at A, w02-private-mechanisms-note.htmlS21b/article22line332says thetailidentityis“on the previous slide.” It is onS20/p20,“Scalar Accuracy Follows the Tail”; S21/p21calibratesthenoisescale. Plan-v4P1replacesthepointeronly; formulas/pace/IDs/mainunchanged. Source: currentnoteS20–S21b andpairedmain, frozenchildreview-r2F09. DS§6permitsnotecrossreferences.
- AllsixactiveleafOUTLINEline3statusesstillread“built,inreview”; folder6alsoincorrectlysaysnotapproved/notintegrated. Weeklymap/course/rootretainW14inreviewandW1–W13onlyintegratedtotals. These were intentionallynotchangedatlog-onlyintegrations. E41andtheexactapprovedreviewsjustifyonlystatus/countdiscoveryupdates, notprematurefinalparentapproval/mergeclaims. Plan-v4P2enumeratesnineoutlines; archived/historicalrecordsstayunchanged. Label: verifiedmetadata/locatorcorrection.


## E44 — Final exact-commit parent approval (independent verification)
- Reviewed919b76ee697f190dea6643ce9b02b324ae871e3a, contentff8d67a2ee8f46593d8e92ea48034b194d75b7a2, againstexecutionbaselineecfc037/originaldeb8210. Two-commitlineageandRESTverified; sevenreviewercopiesmatchedbeforelivingupdate. ExactlyoneF09notephrase+ninestatusoutlines, plusparentlogs. Root179–180status-onlyremovalaccepted; no topic/locatorchange orplan-v5needed. F09closed; no newparentfinding. Verdictapprovedround1/3.
- All28maindecks/othernotes/checks/assetsbyte-identicaltoapprovedchildren exceptauthorizednote/leafstatusdiffs; allsixapprovedandcloseoutSHAsancestors; everychildlogtreeunchangedfromitscloseout. Parentfrozenplans/checkpointsunchanged. Independent28pairID/count/counter/pace/finalelapsed checks:1150main=1150articles,753lecture+397problem,1680+840=2520min. Original124-filearchivepreserved(76identical/48approvedpathonly);archiveindexand14externalmove-repairfiles unchangedsincefolder1approval. Exam/overleaf/reference/sharedscriptsunchangedfromB; actualrelativeHTMLtargetsresolve.
- All28per-deckchecksreturn0/PASS;56HTMLlintclean. Sameinheritedscratchoutlineabsolute-pathmiss trustworthy-ai/OUTLINE.md:333 plus7warnings, notnewprivacyregression. Changedoutlinecounts/rowsread,linenumberspreserved. Eightnarrow/desktopviews ofW2noteS20/S21/S21b/S22read;whole-note415/430/1280nohorizontaloverflow/KaTeXerror. Transientheadingcaptureartifactclearedonfreshsettledcapture. Childfullvisual/source/proofreviewscarriedforwardbybytepreservation; no new1150-pagevisualreread or empiricalreplicationclaimed.
- Source: exactgitobjects/diffs, approvedchildreviewsandcloseouts, parentplan-v4, parsedHTML/notes, originalarchivebytes, check/lint/browserreports inreview/privacy-parent/r1-919b76e. Nextonlydirectparent-logcloseout; onePRafterverifiedcloseout. No mergeauthorization, actualsessionlimit or timer.
