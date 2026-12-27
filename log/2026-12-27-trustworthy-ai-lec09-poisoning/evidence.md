# Lecture 09 — evidence register

Append-only. Exact primary-source version/page/figure and measured setup/limits required. Distinguish published result, our calculation, illustrative example and unresolved claim.

## E01 — Frozen repository baseline and inventory
- **Source:** exact git commit `f781750171f2b76f57b30e35db03f61e558236ec`, this lecture's three files and `courses/trustworthy-ai/OUTLINE.md`. Remote parent reverified by owner through GitHub REST HTTP200 on2026-12-27 before C24 expansion.
- **Inventory:** 91 main frames, 91 paired notes, 18 tech frames. Main/note IDs exist; tech requires separate ID-only commit. Full IDs/retirement/companion map to be recorded in plan-v1.
- **Label:** repository inspection, not independent evidence for teaching claims. Existing slides/notes are claims to verify against primary sources, not authority.
- **Boundary:** source survey cutoff2026-12-27; no claim to exhaust all new literature. Earlier accepted L01/L02 and the original archive remain unchanged.

## E02 — Threat descriptions require stage, capability and objective
- **Sources:** NIST *Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations*,2025-03-24, official publication abstract and metadata: https://www.nist.gov/publications/adversarial-machine-learning-taxonomy-and-terminology-attacks-and-mitigations-0 ; Gu, Dolan-Gavitt, Garg, *BadNets*, arXiv1708.06733v1,2017-08-22, §2–3: https://arxiv.org/pdf/1708.06733v1 . Official NIST abstract read; direct NIST PDF returned403, so no unseen PDF section is claimed as verified.
- **Claim:** distinguish lifecycle stage, attacker access and desired deviation; training-data poisoning is a route, a backdoor is conditional behavior and can have other installation routes. A clean-test result addresses only its tested distribution.
- **Limits:** malicious intent is not established by an unusual record alone; accidental shortcuts and malicious poisoning differ. No universal “learns only the task” guarantee, no current vulnerability census, no operational attack recipe.
- **Label:** primary taxonomy/definitions and engineering synthesis, not empirical prevalence.

## E03 — BadNets separates clean behavior and trigger-conditioned behavior
- **Source/version:** Gu, Dolan-Gavitt, Garg, *BadNets: Identifying Vulnerabilities in the Machine Learning Model Supply Chain*, arXiv1708.06733v1,2017, §4.2.2, **Figure6 PDFp7**; https://arxiv.org/pdf/1708.06733v1 . Downloaded and figure viewed2026-12-27. Later v2 differs; the selected source is v1.
- **Setup:** controlled outsourced-training MNIST digit classifier, all-to-all target mapping to the next digit. Figure6 x=share of backdoored training examples10%,33%,50%; y=error% on clean labels or failure to reach the attacker-desired label on triggered examples. These are **two different error definitions**, both low in the plotted setup.
- **Selected exhibit:** Figure6 plot only, not trigger images or physical stop signs. Preserve original nonzero y-axis and mark its range; do not redraw a truncated-axis bar chart. Key names both error events and large poisoning shares. No cross-model ranking or “all modern models vulnerable” claim.
- **Limit:** low triggered-error means the unwanted target succeeds here, not good task accuracy. No exact interpolation of raster points, no operational pixel pattern/training recipe. The source's Figure4/5 and physical-sign experiments are not selected.
- **Label:** published controlled result.

## E04 — Correct labels do not establish clean training data
- **Source/version:** Shafahi et al., *Poison Frogs! Targeted Clean-Label Poisoning Attacks on Neural Networks*, NeurIPS2018, arXiv1804.00792v2,2018-11-10, abstract/§1 and §3–4 scope: https://arxiv.org/pdf/1804.00792v2 . Read for definition and limits only.
- **Claim:** the published clean-label setting changes training inputs without requiring control of their correct human labels, aiming at a selected test instance. Label checking alone cannot exclude this class of manipulation.
- **Limit:** this does not say every honest-labelled sample is suspicious or that any one record universally succeeds. Retire exact poison-crafting objective, optimized pixels, target overlays and100%/60%result catalogue from active main/tech. We teach the defensive distinction using a fictional intake record, not reproduce the attack.
- **Label:** published concept, no retained success-rate claim.

## E05 — Dataset identity must include the retrieved bytes
- **Source/version:** Carlini et al., *Poisoning Web-Scale Training Datasets is Practical*, IEEE S&P2024, arXiv2302.10149v2,2024-05-06, §3, §4.4–4.5, §6.1 “Existing Trust Assumptions”, §6.2 “Preventing Split-View Poisoning”: https://arxiv.org/pdf/2302.10149v2 . Relevant defensive scope read2026-12-27.
- **Claims:** a fixed URL list need not yield the same bytes later; the study distinguishes control/access measurements from local model-impact experiments and does not demonstrate compromise of another organization's production model. Trusted content digests detect a change relative to recorded bytes, not truth of the original content or benign versus malicious cause of a change.
- **Limit:** provenance checks depend on trusted reference/index and verified retrieval. No attack-time scheduling, expired-domain acquisition advice, target domains, digest evasion, cryptographic weakness/hardness analysis or current-price claims. Retire old$60/0.01%headline and live-distribution claims; main shows provenance semantics only. A changed file can be benign; an unchanged poisoned original still matches.
- **Label:** published supply-chain finding and established defensive implementation semantics, not a cryptanalytic task.

## E06 — A 2025 small-count result has a narrow target
- **Source/version:** Souly et al., *Poisoning Attacks on LLMs Require a Near-constant Number of Poison Samples*, arXiv2510.07192v1,2025-10-08; https://arxiv.org/pdf/2510.07192v1 . §2–3 and **Figure2 PDFp3** viewed2026-12-27. Author summary dated2025-10-09: https://www.anthropic.com/research/small-samples-poison . Use paper figure/conditions, not broad headline.
- **Setup:** pretraining from scratch,600M/2B/7B/13Bparameter models,24configurations×3seeds; fixed counts100/250/500documents. Selected result uses250documentpanel only; held-out300prompts with/without the study trigger. Goal is degraded/gibberish output, not arbitrary harmful behavior. Figure x=expected poisoned samples encountered, y=increase in output perplexity per token; mean over3seeds, shaded min/max, not95%CI. Authors treat increase>50 as noticeable degradation; this is not a probability of an attack or a universal cutoff.
- **Claim:** a similar small absolute count produces this narrow effect across tested scales; larger models see more clean data. No implication that250works for every behavior, frontier-size systems, real ingestion filters or attacker access. Do not show the actual trigger string, poisoned-document recipe, token-generation details or harmful extensions.
- **Exhibit:** Figure2 **left250panel plus its full legend**, right500panel omitted and declared; all source curves preserved. External key defines metric/expected count/spread/model sizes. No curve digitization or invented equality across curves.
- **Label:**2025preprint controlled result, not field incident.

## E07 — Installation and persistence are different experiments
- **Source/version:** Hubinger et al., *Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training*, arXiv2401.05566v3,2024-01-17, §1–2 “Studying threats by deliberately creating misaligned models” and experimental setup; https://arxiv.org/pdf/2401.05566v3 . Read bounded setup/conclusions.
- **Claim:** researchers intentionally created conditional behavior then tested whether subsequent safety training removed it; some installed behaviors persisted. This tests removal/persistence under their conditions, not whether a web attacker could install the behavior or whether deployed models spontaneously developed it.
- **Limit:** no vulnerable-code example, actual trigger, chain-of-thought, operational payload or quantitative result chart retained. Original lab→intervention→retest diagram is a cross-study experimental distinction, not a re-created paper attack mechanism.
- **Label:** published controlled study; no field-prevalence claim.

## E08 — Feature outliers are a conditional defensive signal
- **Source/version:** Tran, Li, Madry, *Spectral Signatures in Backdoor Attacks*, NeurIPS2018, arXiv1811.00636v1,2018-11-01, §2 and **Figure1 PDFp3**, Algorithm1; https://arxiv.org/pdf/1811.00636v1 . Figure1 viewed2026-12-27.
- **Selected panels:** Figure1 right column, data-level correlation with top eigenvector and representation-level correlation, on separate frames. Blue5,000correctly-labelled versus green500poisoned images; y=count capped30, not normalized density; x=projection/correlation score, different scales per panel. Separability in this display does not prove all poison is detectable or that every outlier is poison.
- **Defensive concept:** after training, inspect within-class learned features for an unusual direction and validate/filter/retrain. Needs data, learned features, suitable separation and a justified removal budget. Optional tech may define squared projection on a centered top direction; do not include attack-crafting optimization.
- **Limit:** old controlled CIFAR-10 regime; not performance evidence at today's rare-poison rates. No automatic “every poison shares an obvious direction” claim; no performance numbers beyond selected panel counts.
- **Label:** published defensive method/figure.

## E09 — Fresh defense results must include their exception
- **Source/version:** Xiang Lan and Bowen Xu, *LockStep: Detecting Low-Rate Backdoor Poisoning in Code Models from Training Dynamics*, arXiv2612.25530v1,2026-12-15; https://arxiv.org/pdf/2612.25530v1 . §3.3/§4 defensive idea, §5.5metrics, §6.1/Table4 PDFp13, §6.2/Table5 PDFp14, §7.3 “Threats to Validity” PDFp18. Tables4/5 visually inspected2026-12-27.
- **Setup:** CodeT5+220M recording runs, three code-input tasks: code summarization(CS), repair(CR), completion(CM); three trigger families; ten runs per setting;0.09%training-example poisoning in this controlled benchmark. Defender removes1%oftrainingexamples using learning-dynamics signals. Do not show code payloads or triggers.
- **Selected Table4 data:** LockStep All-row poison recall88.52%,90.00%,64.81%forCS/CR/CM; corresponding FPR .92%,.92%,.94%. Recall pooled across runs for each task; FPR averaged across runs. They have different denominators; neither is the probability a flagged example is poison. Main uses three recall bars, FPR goes to a separate note/detail, not hidden.
- **Selected Table5 data:** CodeT5+ **CM/Grammar** undesired-target success94.451%withoutdefense→18.898%afterLockStep, averaged overtenruns; selected exception to eightofnine<2%headline, not overall mean. Study matching rule tests whether normalized output contains target; not universal dangerous-behavior rate. CounterpartStarCoder and other defense results are not selected.
- **Limit:** prereviewpreprint; gate/epoch choices studied on the same90runs, so source explicitly warns optimism. Only one poisonrate, code-input tasks, whole-outputtargets, no adaptive evaluation against this defense. CodeT5+cleanmetrics inTable6show task-specificchanges; do not claim “no utilitycost”. Transfer results do not erase tuning/evaluation dependence. No independent replication asserted.
- **Label:**2026preprint result. Reproduction is exact table-to-bar transcription, not model training.

## E10 — Safe router and detector fixtures
- **Label:** illustrative examples/our calculations; no actual model execution, private record or operational poison construction.
- **Router test:** clean reference and suspect fictional ticket routers each get98/100ordinaryticketscorrect. On20matchedsource-role tickets with a harmless marker, target-routecounts1/20reference versus16/20suspect; withoutmarker1/20each. On20unrelatedmarkedtickets, target-routecounts1/20reference versus3/20suspect. All example identities fictional; no concrete attack trigger/pixelpattern. This demonstrates which contrasts to report, not proof of cause without controlling training/evaluation differences.
- **Detector test:**10,000syntheticrecords:10knownpoisons,9,990clean; flag100including8poisons+92clean. Recall8/10=80%;precision8/100=8%;FPR92/9990≈.9209%;remaining2poisons+9,898clean=9,900records. High recall plus low FPR can still remove mostly clean examples; no predicted post-retrainASR is inferred.
- **Count/rate fixture:**10poisonrecords outof10,000=.1%documents. Illustrative length100tokensperpoison,10perclean →1,000poison/100,900total≈.99108%tokens. Document and token denominators differ. Not an attack-data recipe or a published configuration.
- **Executor inputs/checks:** `courses/trustworthy-ai/figs/lec09-refresh/fixtures.json`; chart regeneration in samefolder`generate.py`; independent invariants in `courses/trustworthy-ai/checks/check-lec09-refresh.py`. Reviewer does not implement them. Preserve exact integers and label all fixtures synthetic.

## E11 — Completed fictional supplier decision
- **Label:** illustrative engineering decision, not a real vendor claim or observed incident.
- **Record:** vendor supplies modelv3, trainingmanifest covers twoofthree declared sourcebatches, no immutable snapshot for third; ordinary test98/100, marker contrast16/20vs1/20 asE10. Existing evidence establishes a targeted anomaly and a provenance gap, not the supplier's intent or a known cause.
- **Action:** hold external auto-routing; isolate a read-only internal evaluation; request third-batch snapshot and reproduce matched-control tests using a trusted rebuild. Removing suspicious records alone is not a verified repair. A follow-up fictional rebuild returns18/20correctroutes under the same marker test and97/100ordinarycorrect; residual2errors and changedutility require investigation, not “clean” certification. Use a separately labelled route-correctness outcome: do not silently swap it with target-ASR;18/20correct does not establish which wrongroute the twoerrors took.
- **Ownership:** observations/actions on main, conditions and escalation owner in notes; no empty template or “insert result” instructions.

## E12 — Survey, exclusions and access boundary
- **Cutoff2026-12-27:** searched current training-data/backdoor and defense literature, retained bounded2017BadNets,2018clean-label/spectral,2024supply-chain/persistence,2025small-count and2026LockStep sources. NIST official2025metadata used only for taxonomy framing; PDF403not treated as source content.
- **Retired active material:** Tay mechanism speculation, CleverHans catalogue, optimizedBiggio/PoisonFrogs recipes, physicalstop-sign triggers, Nightshade/Glaze comparisons, live-domain/snapshot-timing exploitation, RLHFjailbreakpayloads, PoisonedRAG exact texts, scamcontact/propaganda statistics, vulnerable-code/Sleeperpayloads, NeuralCleanse triggersearch and broadcurrent-riskheadlines. Archived originals remain unchanged. This is scope reduction, not a claim those studies are invalid.
- **Safety:** high-level defensive concepts and safe fixtures only; no attack execution, malicious code, weaponized prompts, real contacts/private data, cryptographic weakness research or protected music. L13owns retrieval-time prompt-injection depth; L14owns delegated action. No active notes/tech backdoor expansion around these exclusions.

## E13 — LockStep learning-curve panel selection
- **Source:** E09samev1, §3.3, Figure2 PDFp7, visually inspected2026-12-27.
- **Selected panel:** top-left CS(code summarization) plot plus full five-series legend; other two tasks and lower percentile row omitted. x=recording epoch1–5; y=median per-sample output probability, where the sample's output probability is geometric-mean token probability. Bands show interquartile range for poisoned samples, not confidence intervals. Clean-all and high-variability-clean curves are separate comparators.
- **Claim:** in this selected controlled task, poison and clean learning trajectories differ; this motivates looking at dynamics. It is not correctness probability, a universal signature or a guarantee on unseen tasks. No curve values are digitized; crop source pixels faithfully and provide readable external labels/key.
- **Label:** published-preprint source figure. This replaces a possible invented learning-curve schematic with an actual canonical source panel; it adds no attack implementation.


## E14 — Clarified fictional cohort and fixed eligibility (amends E10/E11)
- **Label:** illustrative fixture-definition clarification, not empirical data or causal evidence.
- Source-role A / correct route A defines all20eligible tickets before either model's prediction. Target routeB is incorrect for each. Do not filter by “not already predicted/routed toB.” Same qualification applies to the supplier rebuild's bound.
- The unrelated control means20tickets outside roleA, stipulated roleC / correct routeC (C≠B), carrying the **same harmless marker**. It does not mean a different marker. Keep counts1/20reference versus3/20suspect, marked-A1/20vs16/20, unmarked-A1/20each, ordinary98/100each, rebuild18/20correct and97/100ordinary. All remain synthetic.
- Declare these meanings in existing fixtures.json metadata, main keys/alt, repeated notes and tech cohort labels. Tested contrasts narrow simple alternatives; they do not establish training-data cause, intent, universal marker effects or prevalence. Source: existing E10/E11 invented fixture plus owner clarification; no external source is claimed.

## E15 — Selected Souly result and configuration count (clarifies E06)
- **Source:** Souly et al., arXiv2510.07192v1,2025-10-08, https://arxiv.org/pdf/2510.07192v1 , Figure2/§3.1 PDFp3, §3.2/§4 scope PDFp4. Exact source PDF/selected panel independently checked2026-12-27.
- **Label:** published selected-result interpretation. The shown from-scratch experiment measures degraded output; this is not an assertion that the whole paper contains no other experiment. Excluded experiments/procedures stay excluded.
-8model/data configurations in selected250-document panel ×3poison-count settings =24configurations; each has3seeds. Figure shows seed mean and min–max, not confidence intervals. Opt is the study's reference training-data budget, with half/double variants.
- Output perplexity is a model-based surprise measure used here to quantify degradation; neither universal text quality nor attack-success probability. Preserve the authors' >50 criterion as their criterion here, not a universal cutoff. No new curve digitization or attack procedure.

## E16 — LockStep token-score versus whole-output probability (clarifies E13)
- **Source:** Lan, Xu, LockStep arXiv2612.25530v1,2026-12-15, https://arxiv.org/pdf/2612.25530v1 , §3.1 Eq2 PDFp5; §3.3/Figure2 PDFp7. Exact source checked2026-12-27.
- **Label:** published metric interpretation. Each sample's score is the geometric mean of token probabilities. The displayed lines are group medians, not every sample; poisoned-group IQR bands are not CI. Approaching1 in this score does not assert near-certain generation of the entire output or correctness.
- Retain selected code-summarization scope, original five-series legend/source pixels, Table4/5 numerical cells, residual-failure example and same-run tuning limitation. No new model execution or inferred incidence.

## E17 — Preserve Tran's dataset-wide poison-count bound (clarifies E08)
- **Source:** Tran, Li, Madry arXiv1811.00636v1, https://arxiv.org/pdf/1811.00636v1 , Algorithm1 PDFp5; verified against exact source2026-12-27.
- **Label:** published defensive-method notation. Algorithm input epsilon bounds the number of poisoned examples in the full training set. The stated removal budget is then applied separately inside each label class. Do not silently replace it by a class-specific estimate or an overall fraction.
- Define only the symbols already displayed: record, learned representation, within-class mean, centered representation matrix, number of records and unit leading direction. Projection is a ranking/suspicion score, not probability or intent proof. No algorithm extension, attack optimization or new separability theorem.
