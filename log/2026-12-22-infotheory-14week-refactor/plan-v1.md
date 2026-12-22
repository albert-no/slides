# Information theory: a 14-week proof-led course

**Stage 1–3 proposal for Albert. Not a build order.**

Baseline: `0f511326363c1080354ebb4b16b13ce89b329de5`.
Target: `courses/infotheory/lectures/`; rigorous master's course AAI5016.
Approval required before stage 4 slide specifications, archival moves, or deck construction.

## 1. Summary and recommendation

Replace the current 21 topic decks in eight folders with 14 weekly units. Preserve the originals in `courses/infotheory/lectures/backup/`. Allocate seven weeks to the information-theoretic foundations and compression, and seven to deriving learning objectives and the diffusion connection.

The course argument is:

> Entropy and KL quantify information; coding gives them operational meaning; variational bounds turn intractable information objectives into trainable losses; contrastive learning and generative models show exactly what these losses do and do not guarantee.

Select theorem chains, not a shortened tour of every topic. Keep the depth of selected results. Cut whole side branches. Deep learning is part of the mathematical argument, not an end-of-course list of applications.

### Stage 1 — audience, objectives and limits

- **Audience:** master's students with probability, conditional expectation, Gaussian distributions, basic linear algebra/calculus, and the weak law of large numbers. No stochastic calculus or measure-theoretic information theory is added.
- **Duration:** 14 teaching weeks, each with 120 minutes of lecture and 60 minutes of historical problem solving: 28 lecture hours plus 14 problem hours. Examination weeks are assumed separate. If Albert means a calendar including exam weeks, revise the schedule rather than silently shorten it.
- **Outcomes:** students can prove the selected entropy/coding results; derive finite-alphabet and Gaussian R(D) examples; distinguish lower bounds from objectives/estimators; derive ELBO, contrastive and denoising losses; explain the assumptions joining diffusion likelihood training to score estimation.
- **Lecture mode:** intuition/example → precise theorem → proof → interpretation. Main proofs remain in the teaching material and lecture time, not relegated to optional notes.
- **Problem mode:** mathematically aligned original past problems and selected subparts. Historical source, problem/part number, any change and solution check are recorded. No coding lab or new research problem is introduced.
- **Survey cutoff:** baseline course material only; original sources checked to validate retained results. No newer methods added.
- **Depth ceiling:** repair incorrect existing claims but do not add stronger theorems or a new advanced proof machinery.

### Stage 2 — evidence map

Read `evidence.md` for source versions, precise locators, limitations and reuse corrections.

| Retained chain | Existing source | Evidence | Role |
|---|---|---|---|
| Entropy → KL → MI → DPI | 01-entropy | E02 | W1–W2 prerequisites |
| Prefix codes → typicality → source coding | 02-lossless, first two decks | E03 | W3–W4 operational meaning |
| Continuous entropy → Gaussian maximum entropy | 03-diffentropy, selected first/second decks | E04 | W5, Gaussian tools |
| R(D) → Gaussian test channel | 04-lossy, selected first/second decks | E05–E06 | W6–W7; bridge to VAE |
| ELBO → Gaussian VAE | 07-diffusion/diff1 | E08, E15 | W8; reused by diffusion |
| BA/DV → InfoNCE → CLIP | 05-mi | E07, E14, E18 | W9–W10 |
| Score → Fisher → DSM | 06-divergence/div2 | E09 | W11 |
| Forward/posterior → ELBO → weighted DSM | 07-diffusion/diff2–3 | E10, E16, E19 | W12–W14 capstone |
| Historical exercises | midterms/finals, selected subparts | E11–E13, E17 | Weekly 60-minute session |

The existing slides are scope evidence, not mathematical authority. The InfoNCE proof, diffusion equivalence weights and one code-length example already need correction before reuse (E18–E20). These are bounded accuracy repairs, not expansion of the course.

### Stage 3 — weekly title sequence, proof spine and time budget

Time allocations below are targets for 120 teaching minutes, not fixed slide counts. Reserve the additional 60 minutes for the problem session in §3. A main proof cannot be sacrificed to add an optional example.

| Week / proposed title | Required concepts and examples | Main proof/derivation to retain | Lecture allocation (minutes) |
|---|---|---|---|
| **1. Entropy and KL measure uncertainty and mismatch** | Discrete entropy, binary example, cross-entropy, support conventions; KL is not a metric | Gibbs inequality; finite-alphabet entropy maximum as a consequence | 25 motivation/examples + 55 statements/proofs + 30 mismatch interpretation + 10 synthesis |
| **2. Mutual information measures what survives processing** | Joint/conditional entropy, chain rules, conditional MI; XOR and a finite bottleneck | MI as joint-versus-product KL; conditioning reduces entropy; DPI via chain rule | 25 definitions/examples + 65 proofs + 20 representation bottleneck + 10 synthesis |
| **3. Prefix codes turn entropy into a length limit** | Code trees, prefix versus uniquely decodable codes; one Huffman construction | Kraft for prefix codes; entropy lower bound and Shannon upper bound; Huffman sibling/merge induction | 20 code setup + 65 proof chain + 25 worked tree + 10 synthesis |
| **4. Typicality makes entropy an achievable rate** | IID finite-alphabet source; likely versus typical sequences; fixed-length block coding | AEP from WLLN; typical-set cardinality/probability; source-coding achievability and converse | 25 intuition/examples + 65 proof chain + 20 coding-model comparison + 10 synthesis |
| **5. Gaussian maximum entropy is the continuous toolkit** | Differential entropy and scaling; Gaussian/exponential examples; continuous KL/MI | Scaling rule; Gaussian maximum entropy from KL; Gaussian information calculation | 25 definitions/examples + 60 derivations + 25 Gaussian interpretation + 10 synthesis |
| **6. Rate–distortion asks how much information to retain** | Distortion budget, code rate and test channels; fair binary/Hamming example | R(D) monotonicity/convexity as used; full converse; random-codebook achievability argument at existing depth | 20 setup + 70 proof chain + 20 binary example + 10 synthesis |
| **7. Gaussian rate–distortion quantifies the price of precision** | Squared error, zero-rate endpoint, backward test channel; bits/distortion tradeoff | Gaussian converse via maximum entropy; matching test channel; distinguish single-letter construction from finite code | 20 geometry/setup + 65 proof + 25 compression interpretation + 10 synthesis |
| **8. The ELBO makes latent-variable learning tractable** | Intractable likelihood; encoder/decoder; reconstruction versus rate; Gaussian VAE | ELBO/KL-gap identity, reconstruction–prior-KL decomposition, prior KL = MI + mismatch, Gaussian reparameterization | 20 model/example + 65 derivations + 25 trainable VAE objective + 10 synthesis |
| **9. Variational bounds replace unknown distributions** | A conditional model versus a density-ratio critic; joint versus shuffled pairs; tightness | Barber–Agakov via KL; Donsker–Varadhan via exponential tilting; exact bound versus estimated objective | 20 setup/example + 65 proofs + 25 tightness/estimation limits + 10 synthesis |
| **10. Contrastive learning turns MI bounds into classification** | One positive and K−1 negatives; optimal critic; image–text similarity matrix | Valid InfoNCE lower-bound proof, log K ceiling, derivation of the symmetric CLIP objective | 20 candidate-classification setup + 65 bound/objective derivation + 25 CLIP interpretation/limits + 10 synthesis |
| **11. Denoising learns the score of noisy data** | Score versus density; Gaussian noise kernel; Fisher divergence; one Gaussian example | Marginal score as posterior mean of kernel scores; DSM equivalence up to parameter-independent constant | 25 definitions/example + 65 proof + 20 training interpretation + 10 synthesis |
| **12. Diffusion has a tractable data-conditional posterior** | Gaussian noising chain, learned reverse chain, hierarchical-VAE viewpoint | Closed-form forward marginal by induction; q(x[t−1] given x[t], x[0]) by completing the square | 20 model/setup + 70 derivations + 20 numerical/checking example + 10 synthesis |
| **13. Diffusion likelihood training becomes weighted regression** | Whole-chain ELBO, terminal/interior/reconstruction terms; fixed reverse variance | Bayes/telescoping decomposition; Gaussian KL-to-mean-MSE; noise-prediction parameterization with weights | 20 prerequisite recall/setup + 70 derivations + 20 objective/training interpretation + 10 synthesis |
| **14. Denoising, score prediction and variational training connect** | Clean-data, noise and score predictors; denoising identity; full course synthesis | Tweedie proof; parameterization conversions; qualified equivalence of weighted interior diffusion losses and DSM | 20 predictor setup + 65 proof chain + 25 synthesis/limits + 10 final recap |

**Application balance:** W7 gives an information-theoretic compression benchmark; W8 derives a generative objective; W9–W10 develops contrastive representation learning; W11–W14 develops score-based generative learning through one sustained proof chain. Do not turn W7 into a QUIP/TURBOQUANT survey or W14 into a sampler survey.

**Scope qualifications:**
- W3 need not prove the separate full McMillan theorem; distinguish it from the retained prefix-tree argument.
- W4 focuses on the IID finite-alphabet setting; no Markov entropy-rate extension.
- W5 uses Gaussian MI as a calculation, not a full channel-coding/capacity unit.
- W6 retains the current-level finite-alphabet coding argument; necessary assumptions stay explicit. W7 uses the existing Gaussian specialization, not a new general continuous-source coding theorem.
- W9 does not add NWJ, MINE implementation, general Fenchel duality, or a high-MI impossibility theorem.
- W10 distinguishes population bounds, finite-batch training, optimal critics and arbitrary critics. Do not interpret log K as an upper bound on every possible loss.
- W11 establishes a denoising objective; it does not claim convergence of a sampler.
- W12 distinguishes the exact data-conditional Gaussian from the potentially non-Gaussian marginal reverse conditional.
- W13–W14 keep schedule/variance weights and boundary terms; simplified unweighted loss is not the exact complete ELBO.

## 2. Topics moved out of the required course

These remain in the preserved backup, rather than becoming compressed survey slides:

- Fano's inequality and extended error-bound applications.
- Arithmetic coding, Markov entropy rates, universal coding and Lempel–Ziv.
- General maximum-entropy families, EPI, channel-capacity proof, water-filling, I-MMSE and de Bruijn.
- Long Lloyd–Max iterations, Laplacian R(D), pruning, extreme-value/CROM, lattice coding, QUIP/QUIP# and TURBOQUANT method details.
- NWJ/MINE and the general f-divergence/GAN theory branch.
- Information Bottleneck/VIB, its self-consistent equations, generalization bounds and the information-plane debate.
- Continuous-time diffusion/SDEs and advanced samplers from other courses; these are not added.

The main curricular tradeoff is deliberate: **contrastive learning plus VAE/diffusion instead of GAN + IB + compression-method surveys as well.** If IB is a required outcome, replace a whole block and rebalance; do not add a one-week survey on top.

## 3. Weekly problem-session source map

Every session is 60 minutes. Default structure: 10 minutes to parse the problem and choose the tool, 30 minutes of student solving, 15 minutes of proof comparison/correction, 5 minutes of synthesis. For multiple short questions, split the solving time. Longer past problems are selected by subpart; original exam point values are not timing guarantees.

This is a **source-selection map**, not a claim that every final worksheet is ready. Exact problem text, solution checking and timing belong to stage 4. Status distinguishes direct historical questions from proposed adaptations and real gaps.

Paths abbreviated below:
- `M24/M25/M26`: `courses/infotheory/overleaf/hwexam/midterm24/25/26.tex`.
- `F24/F25/F26`: `courses/infotheory/exam/final24/25/26.tex`.

| Week | Historical anchor and weekly fit | Status / restrictions |
|---|---|---|
| 1 | M24 P1(2)(a): six-symbol entropy; M25 P1(a): run-length entropy; M26 P1(4): World Series entropy. Select two at worksheet design. | Direct questions, E11–E12. No code-design subparts before W3. |
| 2 | M26 P1(1) pairwise versus joint information and P1(2) finite bottleneck; optional M25 P3(a) deterministic DPI. | Direct; choose two rather than overfill. |
| 3 | M26 P2(c)–(d), adaptive Bad wine as prefix coding, plus M24 P1(5) selected Huffman counterexample subparts. | Direct; original setup supplied, not dependent on solving all earlier Bad wine subparts. |
| 4 | M24 P1(2)(b)–(c), most probable versus typical; M26 P1(5), strong-to-weak typicality. M24 P1(3) information-density limit as alternative. | Direct selected parts; not all three in one hour. |
| 5 | F26 P1(a)–(c): exponential entropy, scaling and constrained maximum entropy. | Direct complete problem; Gaussian KL proof transfers to another known family. |
| 6 | F24 P1 forbidden reproduction, with P3 added reproduction symbol as a short companion. | Direct; infinite penalty is treated as a forbidden test-channel entry, not an unrestricted application of the bounded-distortion coding proof. |
| 7 | F26 P2(a)–(c): independent Gaussian pair, decoupling and matching bounds. F24 P2(c) is a shorter alternative. | Direct; no need to solve the allocation minimization by reverse water-filling. |
| 8 | Prefer original VAE/ELBO homework. Possible fallback: specialize F24 P4 to one latent layer, then inspect the variational gap. | **Unresolved:** specialization/additional prompts are an adaptation, not a located VAE homework question; approval required. Do not use CUBO just because F26 contains it. |
| 9 | Prefer original BA/DV homework. M26 P3, JS as MI of a binary label, is only related preparation. | **Gap:** no direct matching past exercise located. Do not present the JS problem as complete variational-bound coverage. |
| 10 | Prefer original InfoNCE/CLIP homework covering sampling, classifier loss and the MI bound. | **Gap:** no direct matching past exercise located. If unavailable, request approval for clearly labelled adaptations/new follow-up parts; never invent an exam citation. |
| 11 | Prefer original score/DSM homework. dp_final25.tex P3(a) is only a Gaussian-score warmup from another course. | **Gap:** the warmup does not fill 60 minutes; do not import Langevin convergence to fill the hour. |
| 12 | F25 P1(a): two-time Gaussian data-conditional posterior. | Direct anchor. Translating general alpha/sigma notation and adding numerical checks are labelled adaptations if used. |
| 13 | F25 P1(b): whole-chain variational decomposition; F24 P4 star-chain decomposition as an alternative transfer problem after the required proof. | Direct anchors; choose one substantial problem. Star-chain setup is supplied within the problem, not a new lecture topic. |
| 14 | F25 P1(c): SNR-weighted denoising loss, using prior parts as given; connect its weights to the selected parameterization. | Original derivation is direct; predictor-conversion follow-up questions are explicitly new/adapted and require approval. |

**Open request for Albert:** provide the existing homework source for W8–W11, or authorize marked adaptations/short follow-up subparts. The curriculum should not be distorted merely to consume unrelated old exam questions. Until that decision, C04 is partially mapped, not fully satisfied.

Historical problem sources can contain solutions; stage 4 must separate student prompts from instructor solutions. Do not edit or expose new assessments elsewhere in the repo.

## 4. Request coverage and future packages

No final slide IDs or page numbers exist for the new weekly decks yet. Stage 4 adds the baseline-page/title → old slide ID → new slide/page mapping under the pipeline contract; it must not fabricate IDs now.

| Comment | Baseline location / meaning | New coverage | Future package |
|---|---|---|---|
| C01 | Entire 01–08 series | Replacement weekly structure, originals preserved | P0–P5 |
| C02 | Topic-deck organization, no 14-week map | Exactly W1–W14, 120+60 minutes each | P1–P5 |
| C03 | Existing theorem/proof/example sequences | Explicit main proof in every weekly unit | P1–P4 |
| C04 | Historical assessment files E11–E13/E17 | §3 source map; W8–W11 gap visible | P5; gated |
| C05 | Large side branches in current series | Whole-topic exclusions in §2 | P0–P4 |
| C06 | Existing depth is the ceiling | Main proof chains retained; no new advanced machinery | P1–P4 |
| C07 | Existing compression, CLIP, VAE/diffusion applications | W7–W14 integrated applications, not a survey | P2–P4 |
| C08 | lectures/01-entropy … lectures/08-ib | lectures/backup/ retains all eight topic folders | P0 |
| C09 | Current course organization | This stage 1–3 proposal and 14-week sequence | planning deliverable |

Provisional implementation packages, **not yet released**:
- **P0:** archival relocation of all eight existing folders and their notes/assets; backup index and link repairs. Preserve original teaching content; bounded accuracy fixes land in the new active material, not an unannounced rewrite of history.
- **P1:** W1–W4 lecture/note pairs.
- **P2:** W5–W7 lecture/note pairs; depends on P1 definitions.
- **P3:** W8–W10 lecture/note pairs; depends on P1/P2.
- **P4:** W11–W14 lecture/note pairs; depends on W5 and W8, with W11 before the final synthesis.
- **P5:** weekly student problem sets and separate instructor solutions, source/part ledger; depends on the relevant unit and resolution of §3 gaps.
- **Shared surfaces:** slides alone reconciles course/lecture/leaf OUTLINEs, contents, prerequisites, naming, asset paths and counts. No duplicate shared reference assets, and no changes to other courses or the frozen overleaf archive.

## 5. Stage 4 and acceptance gates

After Albert approves stages 1–3:
1. Freeze any revised sequence/cuts as a new plan version if necessary; settle the exercise-source gaps.
2. Prepare full slide-level specifications and disjoint packages, including point, title, exhibit, proof scope, source, note placement, timing and acceptance checks. New weekly filenames are chosen then; this proposal does not prescribe markup or a fixed slide count.
3. slides adds/reports IDs as required, archives existing units, implements lecture/note pairs and exercise material, and reports the exact commit and mapping.
4. Review only the named commit. Verify all original requests, evidence, design-system rules and then plan. Large-job limit is three review rounds.
5. Open a PR only after approval and log closeout. Albert remains the final check; no merge without his direct order.

### Non-negotiable acceptance checks
- Fourteen coherent weeks, each independently teachable in the agreed time; no all-topics appendix silently required for assessed work.
- Each selected theorem retains assumptions and its main proof. Examples illustrate the theorem actually proved.
- No slide-density/font-size compromises; split proof steps, not shrink text. Notes add explanation and sources without hiding required teaching time.
- Each problem cites a real source and exact subparts, and any adaptation is marked. Solutions use only prerequisites already introduced; source-bank gaps cannot be called complete.
- Distinguish bits and nats consistently; preserve the original unit conventions when presenting old problems or explicitly state a conversion.
- Correct E18–E20 in reused active content, and audit adjacent claims. Archive status is clear.
- All 01–08 originals remain accessible under lectures/backup/ with working assets; active indexes point to the weekly series. No source deletion.
- No PDF is sent unless Albert asks.
