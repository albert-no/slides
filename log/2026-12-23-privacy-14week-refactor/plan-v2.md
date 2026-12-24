# Privacy: LiRA directly, watermarking earlier, an agent-privacy finale

## What changed from v1

C15–C17 (Albert, 2026-12-23 20:08 KST) request three changes:
1. Keep LiRA, but do not make calibration a separate topic. Teach its essential IN/OUT reference comparison inside the method; retain false-positive validation, not a general probability-calibration unit.
2. Move watermarking from W14 to **W10**, after W7 hypothesis testing and W9 language-model basics. Teach a small examinable core, with worked green-count/probability examples.
3. Make **W14 recent agent-related privacy issues**, anchored by agent-assisted/swarm-based deanonymization and indirect disclosures by assistants. Preserve hallucination as a short false-attribution/evidence-quality connection rather than the former broad factuality segment.

W1–W7 remain substantively unchanged. W8 is retitled and refocused. W9 keeps LLM foundations and core memorization. Former W10–W12 move to W11–W13. The former standalone W13 memorization/factuality overview is removed to make room; its selected recent memorization example fits within W9/W11, and its privacy-relevant hallucination point belongs in W14. This is a real scope reduction, not fifteen weeks squeezed into fourteen.

**Status:** complete revised stages1–3 proposal, awaiting Albert. Not a build order.
**Job:** `2026-12-23-privacy-14week-refactor`.
**Baseline:** `deb8210e5fbee14a0f21f731b3609949d9bde0e1` (unchanged).
**Sources:** append-only evidence.md E01–E29. This version supersedes the syllabus in plan-v1.md; no source decks have changed.

## Stage 1 — audience, objectives, boundaries

Master's-level students with probability, calculus, Gaussian distributions and basic linear algebra. Explain optimization prerequisites when needed; do not assume LLM architecture knowledge. Fourteen teaching weeks excluding exams, each **120-minute lecture + 60-minute historical problem session**. The separate information-theory job's90/40-minute authored targets do not apply automatically.

**Argument:** assess privacy by identifying the comparison and the evidence: neighboring datasets for DP, competing hypotheses for audits, retraining for deletion, and appropriate information flow for personal agents. A watermark identifies a different property from privacy or truth. An identity assertion requires more than fluent reasoning or agreement among agents.

**Outcomes:** specify a privacy experiment; prove the selected mechanism/accounting/testing results; explain a private training pipeline; evaluate an audit; distinguish deletion from suppression; distinguish membership, memorization, provenance, truth and appropriate disclosure.

**Mode:** W1–W8 rigorous backbone; W9–W13 retain the selected derivations with expanded application background; W14 is a high-level recent-results overview, not a new mathematical theory unit. W13 is an application-focused transition into the frontier, not a second broad survey. Main proofs that remain in scope stay on slides, one step at a time.

**Cutoff:** 2026-12-23, with a bounded update for C17. Prefer primary papers and source-specific claims. Numerical results and figures require stage4 verification; the syllabus does not approve a particular reported percentage.

**No diffusion is planned**, including problem sessions. Archive all old01–06 folders intact under `courses/privacy/lectures/backup/`; preserve sources/assets except necessary path and index repairs. Leave `exam/`, frozen `overleaf/`, shared reference and scripts unchanged.

Other v1 cuts remain: full reconstruction/LP sequence; Noisy Max as a separate mechanism; truncated-Laplace, DP k-means, duplicate advanced-composition proof path, local-DP minimax/PrivUnit/RRSC, DP-FL research capstone, PATE survey; genomic/white-box/label-only/LOGAN MIA catalogue; Feldman/ACR theory; unlearning capacity and method catalogues; advanced/cryptographic watermarking and removal procedures; broad calibration/conformal/RAG, legal/policy and general Trustworthy AI units. No live deanonymization or identifying/disclosing private individuals.

## Stage 2 — evidence map

| Selection | Baseline and primary support | Reuse decision |
|---|---|---|
| W1–W6 DP/private training | E02–E06; 01-dp/dp2–dp6, selected dp1/dp7 framing | Keep selected proofs; one main RDP accounting route |
| W7 testing | E07; mia1 and HW4 | Keep likelihood-ratio/NP and DP testing bounds |
| W8 LiRA | E08/E25; mia3 selected gap result, mia4 section02; Carlini et al.2022 | Method-first, not calibration-first; reference scores are explained locally |
| W9 LLM/memorization | E09–E10/E16; llm.html and memorization-llm; selected Trustworthy AI lec04 | Give prerequisite background real time; one controlled canary and at most one recent study |
| W10 watermarking | E14/E26; watermark.html section02, Trustworthy AI lec11/tech | Green-list probability/count model and worked questions; advanced branches excluded |
| W11 LLM membership evidence | E11/E16; mia5 and Duan et al.2024 | One score example plus matched controls; no calibration zoo or broad attack survey |
| W12 convex deletion | E12/E22–E23; unlearning1/HW4 | Keep influence versus Newton distinction and correct noisy comparison |
| W13 LLM deletion | E13/E22; unlearning2/NPO | One objective pair and one forget/retain benchmark |
| W14 deanonymization | E27; Lermen et al. USENIX2026; Lande–Roskot CCDCOE2026 | Different studies, not one pooled result. Swarm paper's detailed empirical audit remains pending |
| W14 assistant disclosure | E28; InferPriv2026; optional AgentCIScope2026 | One companion case; distinguish direct versus indirect disclosure. Both preprints |
| Problems | E17–E22/E29 | Historical selections retained; new watermark examples not given fake provenance |
| Design | E24 and C12–C14 | More stepwise pages, richer background, no shrinking |

The two deanonymization sources may not be the exact study Albert had in mind. The proposal supports the requested subject without claiming that identification. Stage4 should pin the selected source/version and verification status before drafting results.

## Stage 3 — fourteen-week sequence

| Week / proposed title | Core teaching and practical context | Proof/derivation boundary |
|---|---|---|
| **1. What should privacy protect?** | Aggregate/difference example, neighbors, pure DP, central/local trust, randomized response | Prove RR; no full reconstruction lower-bound unit |
| **2. Noise and private selection** | Sensitivity, count/mean release, Laplace, finite-range exponential mechanism | Main privacy/utility proofs; no separate Noisy Max |
| **3. Privacy under repeated use** | Post-processing, adaptive composition, group privacy, one sampling setting; release ledger | Keep selected amplification proof, declare adjacency/sampler |
| **4. Approximate DP and Gaussian noise** | Privacy loss, approximate DP, scalar/vector releases | Gaussian tail proof, qualified epsilon range; delta not a universal leak probability |
| **5. Rényi DP and privacy accounting** | Gaussian divergence, composition and conversion; repeated-release example | One coherent accounting route; converted epsilon is a sufficient bound |
| **6. How DP-SGD works** | Supervised task → gradients/minibatches → per-example clipping/noise → accounting → released model | Sensitivity and composition; use a verified sampler-specific accountant statement, not a new derivation |
| **7. Membership inference as testing** | Member/nonmember experiment, access, NP, ROC, priors, low-FPR evaluation | Optimal-test proof and DP ROC inequalities; failure of an attack is not a privacy certificate |
| **8. From loss attacks to LiRA** | Loss-based attack, limited generalization-gap result, reference models, IN/OUT score distributions, likelihood ratio, threshold | Keep Gaussian example/proof. Spend only5–10minutes explaining why the same loss means different things for different records. No separate calibration unit |
| **9. LLM foundations and memorization** | Tokens, next-token prediction, NLL, sampling, pretraining/fine-tuning; canary/rank/exposure; one bounded recent measurement example | Chain-rule/NLL and rank relation with tie convention. No transformer/RLHF/diffusion derivations or extraction playbook |
| **10. Text watermarking: mechanism and detection** | Token-level green-list example, probability boost, green count, false positives, length/strength trade-off; brief SynthID connection | Derive the green-mass change and count mean/variance; standardized score under an explicit toy independent null. No cryptographic, robustness/impossibility or removal theory |
| **11. LLM membership inference and evaluation** | Sequence-loss signal, one reference comparison or token-level extension, matched member/nonmember controls; distinguish pretraining/fine-tuning | Recall LiRA locally rather than a general calibration lesson. Interpret studies and limitations; no method catalogue |
| **12. Unlearning as comparison with retraining** | Exact/certified deletion; influence and Newton; residual/noise; one convex example | Preserve existing selected proof depth with correct assumptions; two noisy reference outputs, no LLM certificate |
| **13. LLM unlearning: forgetting and retention** | GA versus NPO, one benchmark, retention/forgetting measures and what suppression does not prove | Retain objective/gradient-weight derivation, not universal gradient-divergence claims. Application-focused transition to frontier |
| **14. Recent privacy risks in agentic AI** | Agent-assisted/swarm deanonymization; indirect disclosure by assistants; false attribution/hallucinated evidence; privacy boundaries | High-level evidence and defenses only. No new main theorem, operational deanonymization instructions, personal examples or sprawling agents survey |

### LiRA without a separate calibration syllabus

The guiding question is: **“For this same record, is this score more plausible when the record was included or excluded?”** Introduce reference models because they supply those two distributions. Then teach the likelihood ratio and threshold. This preserves LiRA's substance while removing an abstract calibration detour. Validation of the false-positive rate remains essential; omitting that would weaken the audit lesson, not merely simplify terminology. Classifier probability calibration, ECE, reliability diagrams and temperature scaling are excluded.

### Basic watermark questions enabled by W10

These are proposed lecture examples/possible later exam questions, **not historical questions**:
1. Given a token probability table and a green-token logit boost, calculate the new green probability.
2. Under an explicitly independent Bernoulli null, calculate the expected green count, its variance and a standardized score for an observed count.
3. Explain how longer text changes signal-to-noise when the alternative green probability is fixed; distinguish stronger evidence from certainty.
4. Explain why a detected mark says neither “factually true” nor “private,” and why no detected mark does not imply human authorship.

Derivations, simple numbers and solved examples will be specified in stage4. The normal approximation and independence assumptions must be visible. No new assessment artifact is being commissioned by this syllabus update.

### W14: two main cases, one common lesson

- **Agent-assisted/swarm deanonymization (45minutes):** what protected property is lost; how the reported experimental setting differs from arbitrary real-world identification; source independence, false matches and population/candidate-set limits. Compare the online re-identification paper with the swarm-based source-attribution report without treating them as identical evidence. No personal identities, live investigations or operational prompts.
- **Indirect assistant disclosure (35minutes):** an agent can avoid saying a sensitive attribute verbatim while disclosing clues unnecessary for the user's task. Teach purpose/recipient boundaries using a synthetic scenario; InferPriv is the main recent case, with AgentCIScope optional context rather than a third full study.
- **False attribution and hallucinations (20minutes):** an identity claim supported by multiple agent outputs may still lack independent evidence. Distinguish true disclosure from fabricated personal claims; connect to factual-support checking, not a general hallucination survey.
- **Synthesis (20minutes):** what DP, membership tests, unlearning, watermarks and data-access restrictions do and do not cover. Do not claim training-time DP controls every disclosure from an agent's directly accessible files.

These are overview topics at the current course's conceptual level, not deeper theorem additions. Retain only verified empirical setups/results; report version/publication status and uncertainty honestly.

### Lecture time budgets (minutes, each row totals120)

| Week | Blocks |
|---|---|
| 1 | 20 motivation/trust + 30 definition + 40 RR/proof + 20 estimation + 10 recap |
| 2 | 10 question + 40 sensitivity/Laplace + 40 exponential + 20 example + 10 recap |
| 3 | 10 pipeline + 50 properties + 35 subsampling + 15 ledger + 10 recap |
| 4 | 20 motivation + 30 privacy loss + 45 Gaussian + 15 vector example + 10 recap |
| 5 | 15 question + 25 RDP setup + 35 Gaussian/composition + 35 conversion/example + 10 recap |
| 6 | 25 supervised/SGD background + 35 clipping/noise + 30 accounting + 20 boundaries + 10 recap |
| 7 | 20 experiment + 40 optimal test + 35 DP bounds + 15 error-rate interpretation + 10 recap |
| 8 | 15 loss attack + 25 gap result + 10 reference intuition + 40 LiRA derivation + 20 ROC example + 10 recap |
| 9 | 40 LLM background + 20 likelihood/loss + 30 canary/exposure + 20 recent measurement/limits + 10 recap |
| 10 | 15 origin/motivation + 30 green-list mechanism + 30 null/detection + 25 worked questions + 10 SynthID/limits + 10 recap |
| 11 | 20 setting + 30 one score/reference method + 25 token-level example + 35 matched controls/evidence + 10 recap |
| 12 | 20 deletion target + 30 influence/Newton + 40 residual proof + 20 Gaussian comparison + 10 recap |
| 13 | 20 context + 40 GA/NPO + 30 benchmark + 20 limits + 10 recap |
| 14 | 45 deanonymization + 35 indirect disclosure + 20 false attribution + 20 synthesis |

If stepwise background/proofs need more room, cut optional comparisons rather than shrink type or proof steps. Slide counts are not caps. Revisions to argument, required proof depth or total teaching time return to the planner.

### Historical problem sessions (60minutes each)

HWn = `courses/privacy/exam/hwn.tex`; M25/M26 = corresponding archived midterm PDFs and matching `overleaf/hw_exam/` sources; F26 = `exam/final26.pdf` and `exam/final26.tex`. All sources at the frozen baseline. See E22 for required labelled corrections; archived originals remain untouched.

| Week | Historical selection | Dependency / scope |
|---|---|---|
| 1 | HW2 Q1(a–b), categorical/one-hot RR | W1; direct product ratio for two changing bits |
| 2 | HW1 Q5/Q7, uniform noise and bounded/unbounded means | W1–W2; guided support/sensitivity reasoning |
| 3 | M26 Q1(a–c), central/local variance | W1–W2; condition randomness on fixed data |
| 4 | HW2 Q3(a–c), private regression | W2–W3; algorithm example instead of coding; denominator fallback |
| 5 | M25 Q2 plus short HW1 Q4 comparison | W4; random release/additive slack |
| 6 | HW3 Q4, Gaussian KL | W4–W5; diffusion-free, fix subscript typo |
| 7 | M26 Q2(a–e), testing/DP | W4/W7; finite-output worked test |
| 8 | HW4 Q1(b–c), NP proof | W7; provide positive exact-size threshold |
| 9 | F26 Q2(a), equal-variance (b), (c), LiRA | W8; no mandatory unequal-variance classification |
| 10 | HW4 Q2(a–b), DP testing bounds | W7; cumulative historical hour; new watermark examples are inside lecture |
| 11 | HW4 Q3(a–c), generalization-gap leakage | W8; bounded-loss setting only |
| 12 | HW4 Q4(a–c), influence deletion | W12; valid differentiable minimizer path |
| 13 | Corrected HW4 Q5(b–c), Gaussian comparison | W4/W12; explicit noisy retraining reference and supplied valid residual bound |
| 14 | F26 Q3(a–c), NPO gradient weights | W13; revised title, omit defective(d) |

Each hour includes recall, student attempts, guided solution and checks. Default5+15+20+15+5; exact subdivision and full solution verification are stage4 requirements. Previous-week sessions are intentional. No purported past watermark problem was found in the inspected source archive (E29); do not relabel new examples.

## Presentation, implementation and coverage

C12–C14 remain mandatory: more setup/step/conclusion pages, selected main proofs visible, application background before scores, one exhibit/idea, no shrinking, and a revision trigger for4+ plain-black prose lines. Structured emphasis must help reading, not merely recolor a dense paragraph. Both lecture and problem decks have paired instructor notes with checked solutions/provenance/timing. Existing design authority wins; no markup/CSS/pixel prescriptions here.

Future package targets (not released): P0 archive/shared indices; P1 W1–W3; P2 W4–W6; P3 W7–W8; P4 W9–W11 (LLM foundations, watermarking, membership evaluation); P5 W12–W13; P6 W14. Stage4 assigns concrete filenames, stable slide IDs, per-slide exhibits/sources/acceptance checks, notes and disjoint touch scopes. Shared surfaces include contents/dividers, totals, recap, OUTLINE tiers and inbound links to moved decks. slides owns all actual slide/source changes and commits.

| Requests | Coverage in v2 | Future package / IDs |
|---|---|---|
| C01–C03,C07 | Fourteen-week structure; selected rigorous proofs at existing depth, practical examples | P1–P6; IDs stage4 |
| C04–C05 | Fourteen sourced historical sessions, including deliberate lag | P1–P6 |
| C06,C10 | Explicit branches cut; no diffusion lecture/problem | All |
| C08 | Applications throughout; LLM privacy, earlier watermark core, modern agent-privacy finale; hallucination now scoped to false attribution | P2–P6 |
| C09 | All old01–06 move intact to lectures/backup during authorized build | P0 |
| C11 | Revised stages1–3 proposal, no build yet | All |
| C12–C14 | Stepwise pages, context and explicit prose-readability trigger | All |
| C15 | Keep LiRA; no standalone calibration; brief reference intuition is part of method | P3/P4 |
| C16 | W10 watermark core with quantitative examples, leaving time for later questions | P4 |
| C17 | W14 recent deanonymization/agent disclosure with verification limits | P6 |

**Gate:** await approval of the revised scope/sequence, including moving the broad hallucination overview into a short W14 segment. Then complete stage4 before any build order. No branch/archive changes, PR or merge authorization from this exchange.
