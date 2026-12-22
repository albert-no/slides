# Repeated theory–application pairs: 14-week information theory course

**Revised course outline incorporating C14–C15. Overall direction accepted; no implementation authorized.**
Baseline remains `0f511326363c1080354ebb4b16b13ce89b329de5`.

## What changed from v2

Albert liked the overall structure (C14) and requested two amendments: a brief diffusion connection within W13–W14, and permission for problem sessions to cover previous weeks as well as the current week (C15). The 14-week recurring theory–application sequence remains; generative content does not gain another week. Detailed slide planning is next; no implementation work order is released.

W13 keeps the full ELBO foundations. W14 retains Gaussian VAE proofs and adds a bounded 25-minute diffusion connection. The problem schedule below replaces v2's restrictive same-week mapping; method-specific homework gaps no longer automatically block a session when a suitable earlier-topic past problem exists.

The frozen baseline, 14 × (120+60)-minute duration, rigorous mode, backup destination, selected proof depth and implementation/review gates remain.

## Stage 1 — scope and argument

**Audience:** master's students with probability, conditional expectation, Gaussian distributions, basic calculus/linear algebra and WLLN. No new advanced proof machinery.

**Argument:** Information theory explains three distinct operations: compressing data using a predictor, compressing the model/its stored vectors, and compressing a representation while retaining task-relevant information. These must not be conflated. A final variational-model example joins the common mathematical tools.

**Recurring teaching pattern:** practical question → precise quantity/theorem → main proof → applied mechanism/worked example → what the theorem does not guarantee. Applications are not all deferred to an end-of-term block, and an application week is not a benchmark slideshow without derivation.

**Time:** 14 teaching weeks excluding examination weeks; 120 minutes lecture + 60 minutes historical problems weekly. Default lecture budget: 15 minutes application question, 60 minutes concepts/main proofs, 35 minutes worked mechanism/example, 10 minutes synthesis. Proof-heavy W2/W6 can use 15+70+25+10; W3/W8 can use 15+55+40+10. Each sums to 120. W14 instead uses 85 minutes for Gaussian VAE derivations/application, 25 minutes for the diffusion connection, and 10 minutes for synthesis.

**Depth:** preserve the selected core proofs at the existing level. Remove entire unused branches rather than retain all names with shorter explanations. The OpenAI plot and LLM compression source are bounded application updates expressly requested by Albert, not an invitation to a new literature survey.

## Stage 2 — evidence map

| Pair / application | Core sources already present | Added/verified source |
|---|---|---|
| Entropy/KL → prediction loss | 01-entropy; E02 | OpenAI plot candidate E22 |
| Coding limits → lossless encoding | 02-lossless; E03 | Arithmetic/LLM source E21 |
| MI/DPI → representation bottleneck | 01-entropy; E02 | Existing finite bottleneck exam E11 |
| Continuous entropy/RD → lossy quantization | 03-diffentropy and 04-lossy; E04–E06 | Existing Gaussian/RD exams E13 |
| Rotation/quantization → KV-cache compression | 04-lossy/lossy4; E23 | Published TurboQuant version E23 |
| Variational MI → contrastive learning | 05-mi; E07/E14 | CLIP/MI primary checks already in E14 |
| Relevance/RD → supervised bottleneck | 08-ib | E24 |
| Variational inference → Gaussian VAE, brief diffusion extension | 07-diffusion/diff1 plus selected diff2 explanation | E08/E15/E25/E27 |

Reuse accuracy issues remain: E18 InfoNCE, E20 coding example, E23 TurboQuant qualifications. E19 remains a warning not to copy the flawed old diffusion capstone: the brief extension uses the checked Gaussian-KL/ELBO route in E27, not the incorrect DSM-equivalence slides. No active claim may inherit an old source error.

## Stage 3 — 14-week sequence

| Week | Theory/proof focus | Application taught in the same week | Source and deliberate limits |
|---|---|---|---|
| **1. Entropy, KL and prediction loss** | Entropy; Gibbs inequality; cross-entropy = entropy + KL; finite-alphabet maximum | Why next-token log-loss measures ideal coding cost; perplexity as an exponentiated average loss; motivate with OpenAI's plot | E02/E22. Keep evaluation units explicit; interpreting a pretraining plot is not an intelligence theorem. |
| **2. Why lossless compression has an entropy limit** | Prefix-code entropy bounds/Kraft argument; IID AEP and source-coding proof chain at current depth | Compare symbol-by-symbol and block coding on one small source; explain why a good probability model still needs a coder | E03. Full Huffman optimality and universal coding are not separate units; do not assign problems that require an unintroduced algorithm. Avoid importing continuous/Markov AEP. |
| **3. Arithmetic coding turns an LLM into a compressor** | Conditional chain rule, interval-product invariant and bounded termination overhead; expected mismatch cost | Encode/decode a short conditional-probability example, then replace its probability table with an LLM; return to the perplexity plot | E21/E22. Shared tokenizer/model/probabilities, finite-precision and model-storage caveats. Reversible data compression, not weight compression. |
| **4. Mutual information and useful representations** | Joint/conditional entropy, MI and conditional MI; chain rules and DPI | A finite bottleneck and a label-prediction example: processing may help a task without increasing available information | E02/E11. No Fano detour; no assertion that DPI explains generalization. |
| **5. Continuous information and quantization error** | Differential entropy/scaling; continuous KL/MI; Gaussian maximum-entropy proof | Why variance and distribution shape matter for quantizer design; a Gaussian reconstruction/noise example motivates the RD bound | E04. Do not equate differential entropy with discrete file length. EPI/channel coding/water-filling omitted. |
| **6. Rate–distortion sets a lossy-compression budget** | Test-channel optimization, monotonicity/convexity, full converse and existing-level random-coding argument | Binary quantization example; choosing the distortion measure and bit budget before compressing a model | E05. Qualify the finite-alphabet/memoryless coding proof. Weight error is not automatically task error. |
| **7. Gaussian RD and scalar quantizer design** | Gaussian converse and backward test channel; selected centroid/nearest-cell Lloyd–Max conditions | Bit-width versus distortion for model weights; one worked low-bit scalar quantizer and why outliers matter | E06; lossy1-foundations.html scalar-quantization section. This is the weight-quantization mechanism, not a full QUIP/LDLQ/lattice survey. |
| **8. TurboQuant: quantization for attention** | Rotation preserves geometry; MSE mechanism/one-bit calculation; residual QJL unbiasedness and variance derivation already in baseline | TurboQuant for KV-cache vectors; distinguish reconstruction error from attention inner-product error | E23. General MSE theorem retains the current statement/proof-idea level and note proof; no new asymptotic machinery. Distinguish expected and pointwise guarantees. |
| **9. Variational MI bounds and neural critics** | Barber–Agakov and Donsker–Varadhan proofs; equality conditions | Conditional prediction versus joint/product classification, showing what a neural critic is estimating | E07/E14. Drop NWJ, MINE implementation and general f-divergence duality. |
| **10. InfoNCE and CLIP** | Correct InfoNCE proof, optimal density-ratio critic and log-candidate ceiling | Derive the paired image–text contrastive loss and interpret its similarity matrix | E14/E18. Sampling assumptions and task-performance limitations remain explicit. |
| **11. Information Bottleneck as task-aware compression** | Markov constraint, IB Lagrangian, relevance decomposition and RD relation; selected optimal-encoder derivation | Compress a representation while retaining labels, contrasted with reconstructing the input | E24. Use one finite worked classification example. Omit phase transitions and information-plane debate. |
| **12. Variational IB for supervised networks** | Variational rate upper bound and relevance lower bound; consistent multiplier convention | Derive the stochastic-encoder classifier objective and interpret the compression/prediction tradeoff | E24. Recall BA, do not re-prove it. No universal generalization or “all networks compress” claim. |
| **13. Variational inference and latent-variable learning** | ELBO via Jensen/KL identity, approximation gap, reconstruction/prior-KL decomposition | A latent-variable model whose likelihood is intractable; what optimizing the bound actually optimizes | E08/E15/E25. The rate upper bound is recalled from W12 rather than duplicated. |
| **14. Gaussian VAEs and a brief diffusion connection** | Closed-form Gaussian KL; Gaussian reconstruction likelihood and pathwise reparameterization; assemble the VAE loss, then reuse Gaussian KL for a denoising term | VAE reconstruction–rate tradeoff; diffusion as a hierarchical VAE with fixed forward noising and learned reverse denoising | E25/E27. 85-minute VAE block, 25-minute diffusion connection, 10-minute synthesis. No full diffusion posterior/score/SDE proof sequence or deployable-codec claim. |

### Why this is not still a theory block followed by applications

W1 already interprets an LLM metric; W2 builds a coder; W3 performs LLM-based compression; W4 analyzes a representation; W5–W8 repeatedly apply the current theorem to quantization design and attention storage. W9–W14 then alternate bound/representation/model derivations and their concrete implementations. Each module owns its application rather than saving examples for the final weeks.

### Selected cuts

- Standalone score matching, full diffusion and GAN sequences go to backup. Retain only the explicitly budgeted ELBO-to-diffusion connection inside W14, not another survey unit.
- Fano, universal/LZ/Markov-source theory, EPI, capacity/water-filling, I-MMSE, general divergence machinery, detailed lattice/QUIP derivations, CROM/pruning and IB information-plane debate remain optional archive material.
- Preserve all originals in `courses/infotheory/lectures/backup/`, including notes/assets. Reuse and selected-topic adaptation do not authorize rewriting the archive's teaching content.
- No new benchmark collection, modern-codec survey or broader generative-model survey.

## W13–W14: precise diffusion boundary

- **W13 (120 minutes):** ELBO via Jensen/KL identity, approximation gap and reconstruction/prior-KL decomposition, with a concrete VAE example. Main proofs unchanged.
- **W14 VAE block (85 minutes):** 10-minute setup/recall, 25-minute Gaussian KL/reconstruction calculation, 25-minute pathwise reparameterization derivation, 25-minute assembled VAE example and tradeoff.
- **W14 diffusion connection (25 minutes):** 5 minutes for the fixed forward-noising / learned reverse-chain diagram; 10 minutes applying the existing latent-variable ELBO structure, with the multi-step decomposition stated; 10 minutes substituting Gaussian KL to explain weighted denoising regression. The posterior formula can be supplied, not proved from scratch.
- **W14 synthesis (10 minutes):** what is shared with VAE, what differs, and the boundary between exact objective and simplified training loss.
- **Must:** keep schedule/variance weights and distinguish interior terms from boundary terms. The unweighted simple loss is an alternative weighting, not identical to the exact complete ELBO.
- **Out:** full square-completion posterior proof, Tweedie, Fisher/DSM theorem, SDEs, sampler/guidance surveys. Those need the archived full treatment; they are not silently assumed in the new core or exercises.

## Historical problem hour: cumulative, not locked to the current week

C15 authorizes earlier-week material. Prefer a one-week lag where it helps consolidation, but use other previously taught material or the current week when pedagogically appropriate. No mandatory fixed lag. The 60-minute structure remains 10-minute setup + 30-minute solving + 15-minute solution discussion + 5-minute synthesis.

M24/M25/M26 = `courses/infotheory/overleaf/hwexam/midterm24/25/26.tex`; F24/F25/F26 = `courses/infotheory/exam/final24/25/26.tex`.

This is a candidate historical-source map, not a finished/timed worksheet. It shows how C15 can remove the need to invent a method-specific historical homework source. Final subpart counts and verified solutions belong to stage 4.

| Session week | Taught material revisited | Candidate past question(s), distinct selected subparts |
|---|---|---|
| 1 | Current W1 entropy | M24 P1(2)(a) six-symbol entropy; M25 P1(a) run-length entropy |
| 2 | W1 entropy | M26 P1(4) World Series entropy; use detailed counting/alternative solution discussion rather than unintroduced coding tools |
| 3 | W2 lossless bounds/codes | M25 P1(b)–(f), run-length coding and the apparent “beat entropy” claim; use entropy-matching reasoning, not an unintroduced Huffman optimality proof |
| 4 | W2 typicality | M24 P1(2)(b–c), most likely versus typical; M26 P1(5), strong-to-weak typicality |
| 5 | W4 MI/DPI | M26 P1(1–2), pairwise versus joint MI and finite bottleneck |
| 6 | W5 differential entropy/MaxEnt | F26 P1(a–c), exponential entropy, scaling and maximum entropy |
| 7 | W6 RD | F24 P1 forbidden reproduction and P3 added reproduction symbol |
| 8 | W7 Gaussian RD | F26 P2(a–c), independent Gaussian pair |
| 9 | W6–W7 distortion/RD | F24 P2(a–c), shifted/scaled distortion and Gaussian specialization |
| 10 | W2/W4 information density and MI | M24 P1(1) cumulative-coin MI and P1(3) information-density limit |
| 11 | W4/W9 information and classification | M26 P3, JS divergence as MI of a binary label; definition supplied in the original problem, no GAN unit needed |
| 12 | W4/W11 processing and representations | M25 P3(a–b), deterministic DPI and entropy submodularity; omit the later Ruzsa extension |
| 13 | W1/W4/W6 discrete entropy and RD | F25 P3(a–b), ternary source/Hamming distortion lower bound and matching construction |
| 14 | W13 ELBO | F24 P4, star-diffusion variational decomposition with the original factorization supplied; derive from ELBO, not from unintroduced DDPM posterior or score theory |

E28 supersedes the earlier requirement to find same-week method-specific homework for every session. If a candidate above is too short/long or prerequisite-heavy, select another distinct already-taught subpart; do not silently expand the lecture syllabus to make an exam problem usable. Mark any adaptation and do not reuse a question as new work. No new homework bank is required merely because a method week has no matching original question.

## Request coverage / approval

| Request | v2 response | Future package |
|---|---|---|
| C01–C03 | 14 rigorous weekly lecture/problem units; every row names a proof and application | P1–P6 |
| C04 | Cumulative historical-source map, with solution/timing validation still required | P7 |
| C05–C06 | Whole branches cut; selected proofs retain depth; no expanded mathematical ceiling | P1–P6 |
| C07 | LLM data compression, LLM quantization, CLIP and supervised VIB; limited VAE | P1–P6 |
| C08 | All old 01–08 folders preserved under lectures/backup/ after approval | P0 |
| C09 | Revised stage 1–3 plan | Planning |
| C10 | Generative core stays within W13–W14; only a short diffusion extension, no extra week | P6 |
| C11 | Application question → proof → application in every week | P1–P6 |
| C12 | W1/W3 loss/perplexity, W2 coding, W3 arithmetic/LLM compression; identified OpenAI plot candidate | P1 |
| C13 | W5–W8 quantization chain culminating in TurboQuant and KV-cache application | P3 |
| C14 | W14 bounded 25-minute diffusion connection using W13 tools | P6 |
| C15 | Problem sessions may revisit any already-taught week, with no fixed same-week requirement | P7 |

Provisional packages (not work orders): P0 archive; P1 W1–W3; P2 W4; P3 W5–W8; P4 W9–W10; P5 W11–W12; P6 W13–W14; P7 historical problems/solutions. Dependencies follow the sequence; VIB does not depend on VAE being taught first. Shared OUTLINEs/contents/path repairs stay with slides after content assembly.

Albert accepted the overall direction with the amendments incorporated above. Next prepare a new version with full slide-level specifications, stable slide IDs, baseline page/title mapping, evidence and disjoint file permissions. No markup, fixed slide count or font-size changes are specified here. All approval/commit-review/three-round/PR/merge rules from the contract and v1 remain.

### Additional acceptance checks
- Three meanings of compression are visibly separated: lossless data coding, lossy model/KV storage, and task-aware representation compression.
- OpenAI figure is the genuine sourced plot; preserve evaluation scope and units. Do not convert its numbers until log base/symbol normalization are verified.
- LLM lossless-compression examples specify the shared decoder model and do not silently exclude its cost when claiming total archive size.
- TurboQuant's general theorem is not derived solely by substituting a Gaussian RD formula; distinguish ideal source benchmark from algorithm guarantee.
- Each session uses a real historical question with taught prerequisites, or an explicitly approved adaptation. Method-specific historical coverage is not required when prior-week material is selected. Verify solution and 60-minute scope before P7 release.
- Retained paired notes carry complete explanations; selected main proofs remain in lecture teaching time.
