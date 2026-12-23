# Privacy: fourteen weeks from guarantees to modern model audits

**Stages 1–3 proposal for Albert. Not an implementation work order.**

Baseline: `deb8210e5fbee14a0f21f731b3609949d9bde0e1`.
Job: `2026-12-23-privacy-14week-refactor`.
Evidence IDs refer to the append-only evidence.md. C01–C14 are the original requests.

## Summary

Keep a small set of connected mathematical tools and use them repeatedly: neighboring-dataset comparisons → private mechanisms and accounting → hypothesis testing and leakage measurement → deletion against a retraining reference. Finish with two concept-first overviews connecting these tools to recent memorization, hallucination and text provenance work.

Six weeks establish differential privacy through private learning; four develop auditing and LLM privacy; two address deletion; two provide bounded frontier synthesis. Applications occur throughout, not only after the theory block. The current six topic folders become an intact backup, not the structure of the new syllabus.

## Stage 1 — scope for approval

### Audience and objectives

Master's-level students with probability, conditional expectation, multivariate Gaussian distributions, calculus and basic linear algebra/optimization. Do not assume prior LLM architecture knowledge. Briefly recall gradient descent before DP-SGD; introduce tokens, pretraining/fine-tuning and next-token prediction before LLM audits. Explain strong convexity and the implicit-differentiation step when needed for the existing unlearning result, without adding an optimization course.

By the end students should be able to:
1. Specify what is protected, against whom, under which data adjacency and observation model.
2. Prove the selected mechanism guarantees and account for repeated releases.
3. Explain a DP training pipeline and identify which component its guarantee covers.
4. Design/read a membership or memorization evaluation with calibrated errors and appropriate controls.
5. Distinguish a deletion guarantee from low forget-set accuracy or refusal.
6. Separate evidence of membership, extractability, factuality and generated-text origin.

### Mode, duration and cutoff

- Fourteen **teaching** weeks, excluding examinations: 28 lecture hours + 14 historical-problem hours.
- Every week: 120-minute lecture and 60-minute problem session. These are the requested classroom budgets; do not silently replace them with the information-theory job's later 90/40-minute production targets.
- W1–W12 rigorous: practical question → intuition/example → precise statement → main proof → application and limits. Selected proofs stay on the main slides, split into steps; notes elaborate.
- W13–W14 concept-first overview: mechanisms, controlled examples, evidence and limitations. Reuse already taught probability/testing tools; no new long proof sequence.
- Bounded survey cutoff: 2026-12-23. Prioritize current privacy sources and Trustworthy AI lec03–06/lec11; verify a few relevant primary papers rather than expanding the syllabus. E16 is a candidate list, not a promise to include all examples or to portray old experiments as today's service performance.

### Exclusions and trade-offs

**No diffusion content is needed for the proposed path.** Remove diffusion derivations, SDE/ODE, DDPM/DDIM, guidance, diffusion memorization/MIA and diffusion-specific unlearning/watermark examples from the active course. The permission for a rough concept explanation is a fallback only, not a planned module. No diffusion problems in the active sessions; the Gaussian-KL exercise is standalone probability.

Other material moved out of the taught core:
- Full reconstruction lower-bound/LP proof sequence: keep a motivating difference/reconstruction example, not the full Dinur–Nissim unit.
- Noisy Max as a separate method, truncated-Laplace derivation, DP k-means, a separate advanced-composition proof path, local-DP minimax/PrivUnit/RRSC and the DP-FL research capstone.
- PATE and federated-learning method surveys. One brief trust-boundary comparison may be used if it helps DP-SGD; neither receives an additional theorem unit.
- MIA history/algorithm catalogue, genomic derivations, LOGAN, detailed white-box/label-only theory and a full LiRA/RMIA/CAMIA/InfoRMIA comparison.
- Feldman's long-tail proof, adversarial-compression-ratio theory, broad extraction-attack catalogue and legal-case chronology.
- Unlearning deletion-capacity theorem and catalogue of classification/LLM algorithms. Keep one clean convex example, one LLM objective pair, one benchmark.
- Watermark cryptographic constructions, undetectability/impossibility proofs, removal methods, image/video watermarks and a general media-policy survey.
- Full calibration/conformal/RAG theory, alignment, jailbreaks, poisoning, fairness and agentic AI. Hallucination is a scoped comparison, not a new course track.

Original material remains recoverable in backup. Important details removed from a **retained** explanation still belong in paired notes; entire excluded branches need not be copied into every new note.

## Stage 2 — evidence and reuse map

| New role | Existing source selection | Independent anchor / treatment |
|---|---|---|
| W1–W2 definitions, RR, Laplace, private selection | 01-dp/dp1 opening example; dp2 §§01–04 | E02, Dwork–Roth; no new mechanism family |
| W3 release algebra and sampling | dp3 §§01–04 | E03; pin adjacency and sampling scheme |
| W4 Gaussian privacy | dp4 §§01–02,04–05 | E04; privacy-loss proof and qualified Gaussian bound |
| W5 accounting | dp6 §§04–05, only necessary Rényi preliminaries | E05; one main accounting route |
| W6 private learning | dp5 ERM/SGD/DP-SGD; selected dp7 context | E06; Abadi algorithm, accountant assumptions explicit |
| W7–W8 statistical audit | mia1 §§04–06; selected mia3 Yeom result; mia4 LiRA | E07–E08; no attack catalogue |
| W9 language-model privacy prerequisites | llm tokens/NLL/sampling; memorization-llm canary/exposure | E09–E10; synthetic controlled example |
| W10 LLM membership evaluation | mia5 calibration and evaluation validity | E11 and one E16 illustration; primary evidence, not blanket impossibility |
| W11 convex deletion | unlearning1 definitions/influence/Newton/certification | E12; distinguish published construction from classroom adaptation |
| W12 LLM deletion | unlearning2 GA/NPO, benchmark, evaluation limitations | E13; derive objective weights, not universal deletion guarantees |
| W13 frontier: memorization and factuality | Trustworthy AI lec04 and lec06 selected blocks | E10, E15–E16; probabilistic extraction, factual support, controls |
| W14 frontier: text origin | watermark green-list; Trustworthy AI lec11 selected context/SynthID | E14; statistical detection, not privacy or truth |
| All problem sessions | HW1–4 and 2025/2026 exams | E17–E22; exact sources and adaptations below |
| Presentation | Existing design authority and rigorous exemplar rhythm | E24 and C12–C14; split, do not shrink |

The evidence map supports the **selection**. It is not approval to copy old equations/figures unchanged. E22–E23 list reuse hazards that must be resolved in stage 4 and exact-commit review.

## Stage 3 — argument and fourteen-week title sequence

**One course argument:** privacy is not a property inferred from plausible output. It requires an explicit comparison and evidence: neighboring datasets for DP, membership hypotheses for audits, retraining distributions for deletion. Factuality and provenance answer different questions and cannot substitute for these comparisons.

### W1 — What should a privacy guarantee protect?
- **Core:** aggregate/difference example; neighboring datasets; pure DP; central versus local trust; binary randomized response with privacy proof and estimation intuition.
- **Application:** a sensitive survey with visible true data → local randomization → aggregate estimate. Show what the curator sees and does not see.
- **Main retained proof:** randomized-response guarantee; event-based reading of DP.
- **Boundary:** motivation does not expand into a reconstruction theorem course. E01–E02.

### W2 — Calibrate noise and private selection
- **Core:** sensitivity; Laplace privacy proof and accuracy calculation; exponential mechanism and its privacy/utility argument on a finite choice set.
- **Application:** count/mean release, then choose a high-scoring item privately. Different outputs explain why both mechanisms are needed.
- **Main retained proofs:** density-ratio Laplace proof; normalized exponential weights and utility tail.
- **Boundary:** no separate Noisy Max unit; define adjacency before each sensitivity. E02.

### W3 — Privacy budgets survive pipelines, not unlimited reuse
- **Core:** post-processing, adaptive basic composition, group privacy and one precisely specified subsampling amplification result.
- **Application:** a repeated-analysis pipeline, including a private-regression motivation and an explicit release ledger.
- **Main retained proofs:** conditional composition and selected amplification proof; short post-processing/group arguments.
- **Boundary:** output post-processing cannot erase the privacy cost of earlier releases; sampling assumptions are not interchangeable. E03.

### W4 — Approximate privacy makes Gaussian mechanisms possible
- **Core:** (epsilon,delta)-DP; privacy-loss random variable; the tail argument; scalar-to-vector Gaussian mechanism.
- **Application:** publish a vector of bounded statistics, explaining what changes when one record changes.
- **Main retained proof:** Gaussian privacy-loss/tail analysis and dimensional reduction.
- **Boundary:** delta is not a universal per-person leak probability; retain the theorem's epsilon range. E04.

### W5 — Account for many private steps with Rényi DP
- **Core:** only the necessary divergence definition; Gaussian RDP; adaptive composition; conversion to approximate DP and choosing the order.
- **Application:** account for repeated Gaussian releases before discussing a training run.
- **Main retained proofs:** Gaussian divergence, composition, conversion.
- **Boundary:** RDP conversion is a sufficient bound; do not call it exact minimal epsilon. Advanced composition gets at most a comparison, not another proof route. E05.

### W6 — From SGD to a private training pipeline
- **Core:** supervised learning/ERM → gradients → minibatches → per-example clipping → noise → released model; connect to W5 accounting using self-contained Recall statements.
- **Application:** one small classifier worked through the mechanism; explain how a similar release boundary arises in private fine-tuning. Record-level versus user-level protection is explicit.
- **Main retained argument:** clipped sensitivity and composition of training steps. Use a stated, verified sampled-accountant result if sampling gains are reported; no new accountant derivation.
- **Boundary:** privacy guarantee and model utility are separate. Drop the full convex-utility theorem, PATE and FL research branches rather than rush them. E06.

### W7 — Membership inference is a hypothesis test
- **Core:** member/nonmember game; observations; likelihood-ratio test; Neyman–Pearson argument; ROC, FPR/TPR and DP-implied testing bounds.
- **Application:** read an audit result at a low false-positive rate, including what a prior/base rate changes.
- **Main retained proofs:** optimal-test comparison and DP-to-ROC inequalities.
- **Boundary:** an attack score is not a membership verdict; no failed attack proves DP. E07.

### W8 — Calibrated loss reveals more than average accuracy
- **Core:** bounded-loss generalization gap as a leakage lower bound; shadow/reference-model purpose; LiRA; equal-variance Gaussian score example.
- **Application:** follow one record through population loss versus per-record calibration and choose an operating threshold.
- **Main retained proofs:** layer-cake/threshold bound and Gaussian likelihood-ratio/ROC calculation.
- **Boundary:** small gap is not a leakage upper bound; fitted Gaussian assumptions are not universal. RMIA/label-only/white-box catalogues stay in backup. E08.

### W9 — What an LLM learns, and what exposure measures
- **Core:** tokens, prefix → next-token distribution, training NLL, sequence probability, sampling; pretraining versus fine-tuning; synthetic canary, rank and exposure.
- **Application:** carry a short token sequence through training score, generation and an exposure audit. Explain the training-data access assumptions before the experiment.
- **Main retained derivations:** sequence likelihood/NLL and exposure/rank relation under an explicit tie rule.
- **Boundary:** no full transformer, RLHF or diffusion derivation. Exposure measures the stated experiment, not all memorization. E09–E10.

### W10 — LLM membership claims need matched controls
- **Core:** why raw loss mixes membership and text difficulty; one reference-calibration mechanism; token-level scoring as an extension; evaluation controls.
- **Application:** compare a pretraining audit with a fine-tuning audit; show how domain, time or length differences can contaminate member/nonmember comparisons.
- **Main retained derivation:** calibrated log-score and one transparent toy comparison. Spend the rest on study design and reading evidence, not multiple new attack formulas.
- **Boundary:** introduce InfoRMIA only if it serves the same measurement question; omit the algorithm zoo and sweeping toy-model impossibility claims. E11, E16.

### W11 — Unlearning is a comparison with retraining
- **Core:** forget/retain sets; exact versus certified deletion; influence correction; distinguish it from a retained-objective Newton step; selected residual argument and Gaussian comparison.
- **Application:** a convex learning example where retraining is available as a gold standard.
- **Main retained proofs:** differentiate stationarity; selected Newton residual bound at the existing level; apply the earlier Gaussian result to two noisy release distributions.
- **Boundary:** valid local smoothness/convexity and noise assumptions stay on slides. No transfer of this certificate to an LLM. No deletion-capacity theorem. E12, E22–E23.

### W12 — LLM unlearning balances forgetting and retention
- **Core:** why the convex assumptions fail; GA and NPO objectives; a bounded scalar gradient weight; retain-set utility; behavioral metrics versus deletion.
- **Application:** one TOFU-style forget/retain setup, with what is measured, baseline retraining where available, and why a refusal or lower score alone is not proof of deletion.
- **Main retained derivation:** GA/NPO objective-gradient relation; distinguish scalar weighting from parameter-gradient norms.
- **Boundary:** no full DPO course, algorithm catalogue, universal gradient-divergence assertion or new guarantee. E13, E22.

### W13 — Recent frontier: memorization is not factuality
- **Overview:** recent probabilistic/near-verbatim extraction measurement; what a controlled extraction result does and does not show; factual support versus repeated consistency; grounding/abstention at a conceptual level.
- **Application:** contrast (i) reproduction of training-like text, (ii) a fabricated plausible answer, (iii) a supported answer. Ask separately whether it is true, whether it discloses private data, and what evidence links it to training.
- **Source selection:** one recent memorization study and one factuality workflow, with enough background to understand both. Prefer E16's verified bounded candidates and E15's Trustworthy AI material.
- **Boundary:** no extraction playbook, personal-data demonstration, legal verdict, full calibration/conformal unit or new theorem. High-level synthesis, not a fourth attack catalogue.

### W14 — Recent frontier: text origin is not privacy or truth
- **Overview:** generated-text provenance; one green-list watermark; detection statistic/FPR using existing testing concepts; SynthID-Text case; assumptions and limits.
- **Application:** follow a token-generation example through marking and detection, then compare what a watermark, membership test and factuality check each answer.
- **Source selection:** E14; use method-before-result sequences from Trustworthy AI lec11, not its whole media/policy survey.
- **Boundary:** no cryptographic constructions/attacks, watermark-removal procedures or robustness theorem sequence. An absent mark does not establish human origin; a present one proves neither truth nor privacy.

### Time budget (minutes, each row totals 120)

| Week | Teaching blocks |
|---|---|
| 1 | 20 motivation/trust model + 30 definition + 40 randomized response/proof + 20 estimation example + 10 recap |
| 2 | 10 mechanism question + 40 sensitivity/Laplace + 40 exponential mechanism + 20 worked selection + 10 recap |
| 3 | 10 pipeline + 50 post-processing/composition/group + 35 subsampling + 15 release ledger + 10 recap |
| 4 | 20 approximate-DP motivation + 30 privacy loss + 45 Gaussian proof + 15 vector example + 10 recap |
| 5 | 15 accounting question + 25 RDP setup + 35 Gaussian/composition + 35 conversion/worked ledger + 10 recap |
| 6 | 25 ERM/SGD background + 35 clipping/noise + 30 privacy accounting + 20 application boundaries + 10 recap |
| 7 | 20 membership experiment + 40 optimal test + 35 DP/testing bounds + 15 low-FPR reading + 10 recap |
| 8 | 15 loss intuition + 30 generalization-gap result + 45 LiRA/calibration + 20 ROC example + 10 recap |
| 9 | 40 LLM background + 20 likelihood/loss + 35 canary/exposure + 15 audit limits + 10 recap |
| 10 | 20 setting/background + 30 calibration + 25 token-level example + 35 controls/evidence + 10 recap |
| 11 | 20 deletion target + 30 influence/Newton distinction + 40 selected residual argument + 20 Gaussian certificate + 10 recap |
| 12 | 20 LLM deletion context + 40 GA/NPO derivation + 30 benchmark walkthrough + 20 limits + 10 recap |
| 13 | 15 comparison setup + 35 recent memorization + 50 factuality/grounding + 20 synthesis |
| 14 | 15 provenance setup + 40 green-list mechanism/detection + 25 SynthID case + 20 limits + 20 course synthesis |

Time is a content-selection constraint, **not** a slide-count cap. If background or a proof takes longer, reduce optional comparisons rather than compress the main argument. Any substantive depth/time change returns to the planner.

## Historical problem-session map

Every session totals 60 minutes, including explanation, student attempts and solution discussion. Default: 5-minute prerequisite recall + 15-minute first attempt/setup + 20-minute guided derivation + 15-minute remaining subpart/check + 5-minute recap. Stage 4 will redistribute these within the hour for each exact selected problem; not all old problems are assigned in full.

Abbreviations: HWn = `courses/privacy/exam/hwn.tex`; M25/M26 = the corresponding `midterm25/26.pdf` and matching `overleaf/hw_exam/` source; F26 = `exam/final26.pdf` and `exam/final26.tex`. All at the frozen baseline. Q numbers below are the actual enumerated problem numbers, not stale source comments.

| Week | Historical problem selection | Already-taught dependency and adaptation |
|---|---|---|
| 1 | HW2 Q1(a–b), categorical/one-hot randomized response | W1. Work out why one replacement changes two one-hot bits; direct product likelihood-ratio reasoning, no unintroduced composition theorem required. |
| 2 | HW1 Q5 and Q7(a–b), uniform-noise failure and unbounded/bounded mean | W1–W2. Two related sensitivity/support problems; guide the impossibility argument. Algorithm clips arbitrary real inputs before bounded release. |
| 3 | M26 Q1(a–c), central versus local estimation variance | W1–W2. Cumulative comparison; make randomness conditional on the fixed dataset explicit. |
| 4 | HW2 Q3(a–c), private linear regression | W2–W3. Label adaptation: specified algorithm/worked example replaces coding deliverable; define the noisy-denominator fallback. |
| 5 | M25 Q2(a–c) plus HW1 Q4 selected comparison | W4. Random-record release, additive slack and utility; use Q4 as a short contrast, not another full assignment. |
| 6 | HW3 Q4, multivariate Gaussian KL | W4–W5. Entirely diffusion-free; one exact derivation plus the equal-covariance interpretation. Fix variance-subscript typo, retain original attribution. |
| 7 | M26 Q2(a–e), hypothesis testing and approximate DP | W4/W7. Split the finite-output example into setup, test errors and bound checking. |
| 8 | HW4 Q1(b–c), Neyman–Pearson optimality/uniqueness | W7. Supply a positive threshold of exact size; do not assign the flawed existence claim (a) unchanged. |
| 9 | F26 Q2(a), equal-variance portion of (b), and (c), LiRA | W7–W8. This is intentionally a one-week lag; full unequal-variance boundary classification is optional backup, not required. |
| 10 | HW4 Q3(a–c), generalization gap and threshold leakage | W8. Keep bounded-loss setup; exclude (d)'s different Gaussian model. |
| 11 | HW4 Q4(a–c), influence-function deletion | W11. Add differentiable local-minimizer-path assumptions; clearly label the correction. |
| 12 | HW4 Q5(b–c), Gaussian certification | W4/W11. Corrected adaptation: supplied valid residual bound; compare two noisy outputs, not noisy output to deterministic retraining; Gaussian-bound epsilon range explicit. |
| 13 | F26 Q3(a–c), NPO gradient weighting | W12. Rename adapted exercise to remove universal bounded/divergent claim; omit defective (d). |
| 14 | HW4 Q2(a–b), DP ROC/advantage bounds | W7, cumulative capstone. Derive both constraints and distinguish loose/tight bounds; exclude misleading numerical (c). Relate error-rate literacy, not DP protection, to watermark decisions. |

This uses real older material without pretending there is a historical problem on every recent paper. C05 explicitly permits the cumulative sessions. HW3's diffusion problems, F25, F26 Q1, 2027 drafts and unused banks are not assigned. E22's corrections do **not** authorize rewriting the archival exams/homework originals.

## Presentation contract for later slide planning

1. **More pages, not more topics.** An old compressed explanation should typically become setup → one step → conclusion, with extra intermediate steps where needed. Each page advances the argument; no filler or repeated paragraphs.
2. **Selected main proofs remain teachable on slides.** One logical step at a time, with assumptions visible and a recovery/recap chain for long proofs. Notes contain the fuller derivation and teaching explanation, not a substitute for the main proof.
3. **Four plain-black prose lines trigger revision.** Split into meaningful steps or organize around a diagram/equation and a small number of deliberately emphasized phrases. Coloring a whole paragraph is not a readability fix. This is a stricter prose trigger, not a ban on a necessary theorem's carefully structured lines.
4. **Application background is budgeted.** Introduce who owns data, what training does, what is released, what the auditor observes, and what would count as success before scores or plots. LLMs receive an explicit W9 foundation; W6 explains SGD from the supervised task.
5. **Method before result.** Explain pipeline, axes, units, metric direction, controls and scope before drawing a conclusion from a paper figure. No chart-only literature tour.
6. **One idea/exhibit per slide; no type shrinking.** Slide counts/layouts remain targets. DESIGN_SYSTEM is authoritative; no new CSS or design rules in this plan.
7. **Lecture and problem decks both get paired instructor notes.** Problem decks separate prompt → setup → student attempt → solution steps → conclusion. Notes carry historical citation, adaptation, checked solution and timing. Never put a long historical prompt on one unreadable page.
8. **Reuse with explicit prerequisites.** Recall previously established definitions self-contained; do not repeatedly re-teach DP or ROC and do not require opaque cross-week pointers on content slides.

## Archive and eventual implementation structure

After scope approval and a complete stage-4 work order, slides will move existing:
`courses/privacy/lectures/{01-dp,02-generative,03-memorization,04-mia,05-unlearning,06-watermark}/`
to the same folder names beneath `courses/privacy/lectures/backup/`.

Preserve content, notes, figures and assets; change only required relative paths and outline/index cross-references. Keep `exam/` and frozen `overleaf/` intact. Check inbound references from other courses, not only links inside moved decks. No move has happened yet.

Suggested **future**, not released, teaching groups:
- P0: archive and shared indices.
- P1: W1–W3 — privacy foundations and mechanisms.
- P2: W4–W6 — Gaussian privacy, accounting and learning.
- P3: W7–W8 — membership inference and statistical auditing.
- P4: W9–W10 — LLM prerequisites, memorization and membership.
- P5: W11–W12 — unlearning.
- P6: W13–W14 — bounded frontier overview and synthesis.

Stage 4 assigns concrete filenames, stable slide IDs, per-slide points/exhibits/sources/timing, paired notes and disjoint package permissions. New IDs and baseline-to-new-page mappings are not fabricated at the syllabus stage. Shared surfaces include course/lecture/leaf OUTLINEs, contents, dividers, totals, recaps and inbound archive links. slides owns all source changes, commits and work reports.

## Request coverage and approval

| Comment | Baseline surface / issue | Proposed resolution | Future package / IDs |
|---|---|---|---|
| C01 | Existing six-topic privacy course; information-theory process reference | New weekly structure and paired problem teaching, not a copy of the information-theory content | P0–P6; IDs stage4 |
| C02 | Whole course | Fourteen 120+60-minute teaching weeks, totals and timetable explicit | All |
| C03 | Selected proofs in 01-dp,04-mia,03-memorization,05-unlearning | Rigorous W1–W12 with worked examples and selected main proofs | P1–P5 |
| C04 | exam/HW archives | Exact historical sources/subparts for every session | P1–P6 |
| C05 | Same-week scheduling constraint | Deliberate lag/cumulative sessions, especially W9–W10/W12–W14 | P3–P6 |
| C06 | Overfull six-topic source inventory | Explicit cut list, intact backup | P0–P6 |
| C07 | Existing rigorous proof depth | Fewer theorem branches, not theorem-only compression; no deeper new theory | P1–P5 |
| C08 | Practical application; Trustworthy AI examples | Applications throughout; W9–W10 LLM privacy; W13–W14 frontier | P2–P6 |
| C09 | Six numbered legacy folders | Move all six into lectures/backup; path-only preservation | P0 |
| C10 | 02-generative diffusion and downstream branches | No planned diffusion lecture or problem; no diffusion-specific application branch | All |
| C11 | Course proposal | This complete stages1–3 syllabus for approval; no build order | All |
| C12 | Compressed existing explanations | Setup/step/result expansion, no fixed slide cap | All |
| C13 | ML/LLM application prerequisites | Budgeted SGD/LLM context and threat-model diagrams | P2,P4–P6 |
| C14 | Four-plus plain-black prose lines | Explicit readability trigger, semantic emphasis or meaningful split | All |

**Approval requested:** audience/prerequisites, fourteen teaching weeks at 120+60, the proof selection and exclusions, evidence-map scope and W1–W14 sequence. If accepted, write the full slide-level work order next. Approval of this proposal alone is not a merge order and does not open a PR.
