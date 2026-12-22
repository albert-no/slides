# Repeated theory–application pairs: 14-week information theory course

**Stage 1–3 revision for approval. No implementation authorized.**
Baseline remains `0f511326363c1080354ebb4b16b13ce89b329de5`.

## What changed from v1

Albert's C10–C13 supersede the “seven foundation weeks, seven application weeks” design. Each unit now starts with an application question, develops the necessary theory and proof, and returns to that application. Arithmetic coding, LLM-based lossless compression and TurboQuant are restored as core applications. IB/VIB returns as a non-generative representation-learning pair. The standalone score/DSM and diffusion sequence is removed from required teaching; only a two-week ELBO/VAE pair remains on generative models.

The previous v1 week assignments, cuts, exercise map and package ranges are superseded. Original requests, baseline, 14 × (120+60)-minute duration, rigorous mode, backup destination and approval gates remain.

## Stage 1 — scope and argument

**Audience:** master's students with probability, conditional expectation, Gaussian distributions, basic calculus/linear algebra and WLLN. No new advanced proof machinery.

**Argument:** Information theory explains three distinct operations: compressing data using a predictor, compressing the model/its stored vectors, and compressing a representation while retaining task-relevant information. These must not be conflated. A final variational-model example joins the common mathematical tools.

**Recurring teaching pattern:** practical question → precise quantity/theorem → main proof → applied mechanism/worked example → what the theorem does not guarantee. Applications are not all deferred to an end-of-term block, and an application week is not a benchmark slideshow without derivation.

**Time:** 14 teaching weeks excluding examination weeks; 120 minutes lecture + 60 minutes historical problems weekly. Default lecture budget: 15 minutes application question, 60 minutes concepts/main proofs, 35 minutes worked mechanism/example, 10 minutes synthesis. Proof-heavy W2/W6 can use 15+70+25+10; W3/W8 can use 15+55+40+10. Each sums to 120.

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
| Variational inference → Gaussian VAE | 07-diffusion/diff1 only | E08/E15/E25 |

Reuse accuracy issues remain: E18 InfoNCE, E20 coding example, E23 TurboQuant qualifications. E19 diffusion-capstone correction is historical and no longer blocks the selected core, because that deck is now backup-only. No active claim may inherit an old source error.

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
| **14. A Gaussian VAE as a rate–distortion model** | Closed-form Gaussian KL; Gaussian reconstruction likelihood and pathwise reparameterization; assemble the full loss | A worked VAE encoder/decoder and its reconstruction–rate tradeoff; compare data, model and representation compression | E25. An information-theoretic modeling interpretation, not a claim of a deployable codec. No bits-back extension or rushed diffusion survey. |

### Why this is not still a theory block followed by applications

W1 already interprets an LLM metric; W2 builds a coder; W3 performs LLM-based compression; W4 analyzes a representation; W5–W8 repeatedly apply the current theorem to quantization design and attention storage. W9–W14 then alternate bound/representation/model derivations and their concrete implementations. Each module owns its application rather than saving examples for the final weeks.

### Selected cuts

- Entire standalone score matching, diffusion and GAN sequences go to backup; no one-week replacement survey.
- Fano, universal/LZ/Markov-source theory, EPI, capacity/water-filling, I-MMSE, general divergence machinery, detailed lattice/QUIP derivations, CROM/pruning and IB information-plane debate remain optional archive material.
- Preserve all originals in `courses/infotheory/lectures/backup/`, including notes/assets. Reuse and selected-topic adaptation do not authorize rewriting the archive's teaching content.
- No new benchmark collection, modern-codec survey or broader generative-model survey.

## Historical problem hour: updated source map

Every week still has 60 minutes, normally 10-minute setup + 30-minute solving + 15-minute solution discussion + 5-minute synthesis. A lecture application need not have an old method-specific exam: an aligned foundational question is acceptable, but its provenance must be described honestly.

M24/M25/M26 = `courses/infotheory/overleaf/hwexam/midterm24/25/26.tex`; F24/F25/F26 = `courses/infotheory/exam/final24/25/26.tex`.

| Week | Source anchor | Coverage status |
|---|---|---|
| 1 | M24 P1(2)(a) entropy; M25 P1(a) run-length entropy; select two with M26 P1(4) alternative | Direct, already inspected |
| 2 | M24 P1(2)(b–c) typicality; M26 P1(5) strong-to-weak typicality; M25 P1 selected entropy-achieving code subparts as alternative | Direct selected parts; retain only taught code prerequisites |
| 3 | Arithmetic/predictive-coding homework requested; M25 run-length coding is only a related fallback | Method-specific source missing; added LLM-probability questions would be adaptations |
| 4 | M26 P1(1–2) pairwise/joint MI and finite bottleneck; M25 P3(a) DPI alternative | Direct |
| 5 | F26 P1(a–c) exponential entropy/scaling/MaxEnt | Direct |
| 6 | F24 P1 forbidden reproduction plus P3 added reproduction symbol | Direct |
| 7 | F26 P2 independent Gaussian pair; F24 P2(c) shorter alternative | Direct RD alignment; quantizer-design homework not yet located |
| 8 | Quantization/QJL/TurboQuant homework requested; Gaussian RD question only supports the benchmark, not the whole method | Direct method source missing |
| 9 | BA/DV homework requested; M26 P3 JS-as-MI only related preparation | Missing direct bound exercise |
| 10 | InfoNCE/CLIP homework requested | Missing direct exercise |
| 11 | M26 P1(2) is a related bottleneck problem already used in W4; do not count it as a fresh full-hour IB set | IB homework needed or approved adaptation |
| 12 | VIB homework requested | Missing direct exercise |
| 13 | F24 P4 one-layer specialization as an explicitly adapted ELBO exercise, or original variational-inference homework | Adaptation requires approval |
| 14 | Gaussian-VAE/reparameterization homework requested | Missing direct exercise |

E26 updates the inventory status. Albert's requested paired structure does not resolve the exercise-bank gap by itself. Full source selection, timing and checked instructor solutions remain gated; do not misrepresent a lecture example or new question as past homework.

## Request coverage / approval

| Request | v2 response | Future package |
|---|---|---|
| C01–C03 | 14 rigorous weekly lecture/problem units; every row names a proof and application | P1–P6 |
| C04 | Updated historical-source map with honest unresolved entries | P7 |
| C05–C06 | Whole branches cut; selected proofs retain depth; no expanded mathematical ceiling | P1–P6 |
| C07 | LLM data compression, LLM quantization, CLIP and supervised VIB; limited VAE | P1–P6 |
| C08 | All old 01–08 folders preserved under lectures/backup/ after approval | P0 |
| C09 | Revised stage 1–3 plan | Planning |
| C10 | Generative core reduced to W13–W14; diffusion/DSM/GAN removed | P6 |
| C11 | Application question → proof → application in every week | P1–P6 |
| C12 | W1/W3 loss/perplexity, W2 coding, W3 arithmetic/LLM compression; identified OpenAI plot candidate | P1 |
| C13 | W5–W8 quantization chain culminating in TurboQuant and KV-cache application | P3 |

Provisional packages (not work orders): P0 archive; P1 W1–W3; P2 W4; P3 W5–W8; P4 W9–W10; P5 W11–W12; P6 W13–W14; P7 historical problems/solutions. Dependencies follow the sequence; VIB does not depend on VAE being taught first. Shared OUTLINEs/contents/path repairs stay with slides after content assembly.

After scope/evidence/sequence approval, prepare a new version with full slide-level specifications, stable slide IDs, baseline page/title mapping, evidence and disjoint file permissions. No markup, fixed slide count or font-size changes are specified here. All approval/commit-review/three-round/PR/merge rules from the contract and v1 remain.

### Additional acceptance checks
- Three meanings of compression are visibly separated: lossless data coding, lossy model/KV storage, and task-aware representation compression.
- OpenAI figure is the genuine sourced plot; preserve evaluation scope and units. Do not convert its numbers until log base/symbol normalization are verified.
- LLM lossless-compression examples specify the shared decoder model and do not silently exclude its cost when claiming total archive size.
- TurboQuant's general theorem is not derived solely by substituting a Gaussian RD formula; distinguish ideal source benchmark from algorithm guarantee.
- Application-specific historical exercise gaps are resolved or explicitly approved before P7 is released.
- Retained paired notes carry complete explanations; selected main proofs remain in lecture teaching time.
