# Evidence register — Lecture 03 membership inference

Survey cutoff: **2026-12-27**. Primary sources checked on that date. This is a bounded teaching survey, not a claim of exhaustive coverage. Existing slides and reviewer plans are not evidence. Labels distinguish published results, our calculations and fictional illustrations. Corrections append a new entry naming the superseded entry.

## E01 — Aggregate genomics was a historical membership warning
- **Claim / locator:** Homer et al., *Resolving Individuals Contributing Trace Amounts of DNA to Highly Complex Mixtures Using High-Density SNP Genotyping Microarrays*, PLoS Genetics 4(8), 29 August 2008, abstract, Results, Figures 2–3. [Publisher article](https://journals.plos.org/plosgenetics/article?id=10.1371/journal.pgen.1000167).
- **Setup:** simulations and laboratory DNA mixtures, with a known target genotype and reference information. Figure 2 is simulation; Figure 3 is experimental mixtures.
- **Limit:** not identifying arbitrary unknown people from a lone average; not an observed breach of a deployed AI service. No universal sample-count threshold or “first ever” claim. Do not transfer the baseline's haploid toy statistic or 28,000/39,000 calculation into an attributed empirical result.
- **Label:** published result. Main uses a qualitative historical example; optional numeric detail is excluded from this refresh.

## E02 — NIH's 2008 response was specific and dated
- **Claim / locator:** NIH, *Modifications to Genome-Wide Association Studies (GWAS) Data Access*, 28 August 2008, one-page fact sheet, paragraphs on the new inference technique and access changes. [NIH archival PDF](https://www.genome.gov/sites/default/files/genome-old/pages/About/NACHGR/September2008Agenda/FINAL_NIH_DataSharingPollicy_08-28-08.pdf).
- **Setup:** aggregate genotype data in NIH GWAS databases were removed from open access and made subject to controlled access. The document describes target genomic data obtained separately plus case/control aggregate frequencies.
- **Limit:** not all NIH data or all scientific summaries; the policy date precedes the paper's publication date. Historical account, not current compliance guidance.
- **Label:** published result (official historical record).

## E03 — The 2018 notice changed the historical access story
- **Claim / locator:** NIH NOT-OD-19-023, *Update to NIH Management of Genomic Summary Results Access*, 1 November 2018; sections on unrestricted access and implementation. [Notice](https://grants.nih.gov/grants/guide/notice-files/not-od-19-023.html).
- **Setup:** access to genomic summary results through the unrestricted tier, with sensitive-study exceptions; existing studies had a transition process, including the 1 May 2019 designation deadline.
- **Limit:** do not say all data became public on announcement day. State what the dated notice announced, not that the entire 2026 policy landscape is unchanged. Source text was verified through primary-site indexed passages after direct retrieval proved unavailable.
- **Label:** published result (official historical record).

## E04 — Model behavior can support membership inference
- **Claim / locator:** Shokri, Stronati, Song and Shmatikov, *Membership Inference Attacks Against Machine Learning Models*, IEEE S&P 2017, abstract and §V attack construction. [Author PDF](https://www.comp.nus.edu.sg/~reza/files/Shokri-SP2017.pdf), [preprint record](https://arxiv.org/abs/1610.05820).
- **Setup:** classifier predictions for a candidate record; reference/shadow models have known training membership. This supports the qualitative reference-model idea.
- **Limit:** no universal claim about today's products, all black-box APIs, all confidence scores, or guaranteed transfer. Main excludes attack implementation and commercial-service percentages.
- **Label:** published result.

## E05 — Generalization is not a privacy certificate
- **Claim / locator:** Yeom, Giacomelli, Fredrikson and Jha, *Privacy Risk in Machine Learning: Analyzing the Connection to Overfitting*, IEEE CSF 2018, abstract, introduction and formal membership analysis. [Author PDF](https://www.cs.cmu.edu/~mfredrik/papers/YeomCSF18.pdf).
- **Setup:** formal assumptions and studied learning procedures link a generalization gap with particular attacks; the paper also gives counterexamples to necessity.
- **Limit:** do not state that larger gaps universally order every model's risk, or that shrinking average loss gaps certifies every record. No theorem without its bounded-loss/experiment assumptions in optional material.
- **Label:** published result.

## E06 — Record-specific references and low-false-positive evaluation
- **Claim / locator:** Carlini, Chien, Nasr, Song, Terzis and Tramèr, *Membership Inference Attacks From First Principles*, IEEE S&P 2022, evaluation discussion, §V LiRA, Figures 3–4. [Paper record](https://arxiv.org/abs/2112.03570), [IEEE proceedings](https://ieeexplore.ieee.org/document/9833649/).
- **Setup:** reference-based comparisons and evaluation of true-positive rates at low false-positive rates. Figure 3 illustrates record difficulty; Figure 4 supports score transformation in optional math.
- **Limit:** fitted reference distributions approximate the intended comparison, not ground truth about an arbitrary target. Likelihood ratios are not posterior probabilities; Gaussian optimality claims require the corresponding model assumptions.
- **Label:** published result. No performance multiplier is needed in the main lecture.

## E07 — Worked base-rate example
- **Claim:** In an invented pool of 10,000 candidates, 100 are members and 9,900 are not. Assume a fixed test catches 80% of members and flags 1% of nonmembers: 80 true flags, 99 false flags, 179 flags total, precision 80/179 = 44.6927%, rounded to **45%**.
- **Setup:** these are stipulated teaching counts, not an experiment or estimate of a real deployment. Both denominator groups remain visible. Holding operating rates fixed while changing candidate prevalence is an illustrative comparison, not a claim that rates remain stable under real distribution shift.
- **Limit:** 1% FPR is not a 1% chance that a flag is wrong. Increasing a threshold generally changes both rates; never vary FPR while silently fixing TPR.
- **Label:** our calculation / illustrative example. Arithmetic checked with Python. Planned generator/check path, if the builder generates charts: `courses/trustworthy-ai/checks/check-lec03-membership.py`; implementation not yet written.

## E08 — Zero observed false positives does not establish zero population FPR
- **Claim:** For independent identically distributed held-out nonmembers and a fixed rule with false-positive probability r, the chance of no observed false positives in n trials is (1-r)^n. Finite zero observations therefore do not certify r=0.
- **Setup:** rule selected without reusing the final test labels; independence and representativeness matter.
- **Limit:** no unsupported confidence percentage or universal minimum evaluation size will be displayed. Confidence-interval details belong in notes/optional tech.
- **Label:** our calculation (elementary Bernoulli model).

## E09 — Some published benchmarks tested distribution cues
- **Claim / locator:** Das, Zhang and Tramèr, *Blind Baselines Beat Membership Inference Attacks for Foundation Models*, arXiv v2, 30 March 2025; abstract, §3.1, Table 1, §5. [Full text](https://arxiv.org/html/2406.16201v2), [version/venues](https://arxiv.org/abs/2406.16201).
- **Setup:** eight published evaluation datasets; model-blind comparisons outperform reported attacks by exploiting distribution differences. The author record lists DATA-FM @ ICLR 2025 and IEEE DLSP Workshop 2025.
- **Limit:** benchmark validity finding, not proof that every MIA fails. Prefer one qualitative example over a mixed-metric leaderboard; Table 1 cannot be read as one common scale.
- **Label:** published result (workshop paper / identified v2).

## E10 — Strong LLM tests still have limited and unstable results
- **Claim / locator:** Hayes et al., *Exploring the limits of strong membership inference attacks on large language models*, NeurIPS 2025; §§3.2 and 5, Figure 2, Appendix G/Table 7. [Proceedings](https://papers.neurips.cc/paper_files/paper/2025/hash/7f0f3a1d358f8a902b1c4b15a6848d71-Abstract-Conference.html), [PDF](https://papers.neurips.cc/paper_files/paper/2025/file/7f0f3a1d358f8a902b1c4b15a6848d71-Paper-Conference.pdf).
- **Setup:** Figure 2 uses GPT-2-family architectures, 10M–1018M parameters, one epoch with proportional token budgets, 128 references. Its AUCs are below 0.7; other training settings differ. Separate repeated-training experiments show record-level decision instability.
- **Limit:** not a current commercial/frontier-model ranking, not “MIA never works,” and not a claim that 15% of predictions are false positives. Retire that baseline headline rather than conflate instability with error rate.
- **Label:** published result.

## E11 — Privacy audits and historical training-data proof differ
- **Claim / locator:** Zhang, Das, Kamath and Tramèr, *Position: Membership Inference Attacks Cannot Prove that a Model Was Trained On Your Data*, IEEE SaTML 2025; arXiv v2, 7 March 2025, §§II–III and V. [Full text](https://arxiv.org/html/2409.19798v2), [official accepted list](https://satml.org/2025/accepted-papers/).
- **Setup:** position paper about post-hoc proof for arbitrary target data when the relevant counterfactual model/data distribution is unavailable; it explicitly distinguishes controlled privacy evaluation.
- **Limit:** not a judicial holding, impossibility of every possible provenance method, or assertion that controlled audits are useless. Main says a model score alone is not a training receipt; legal disputes and extraction demonstrations are excluded.
- **Label:** published result (position paper, not an empirical prevalence estimate).

## E12 — 2026 adaptation study distinguishes guarantee and measured risk
- **Claim / locator:** Marek, Rossi, Hanke, Wang, Backes, Boenisch and Dziedzic, *Benchmarking Empirical Privacy Protection for Adaptations of Large Language Models*, ICLR 2026, §3, §4.1, Tables 2–3 and discussion. [Proceedings](https://proceedings.iclr.cc/paper_files/paper/2026/hash/73b75e4eafbdb617822bba262cc81c76-Abstract-Conference.html), [PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/73b75e4eafbdb617822bba262cc81c76-Paper-Conference.pdf).
- **Setup:** primarily Pythia 1B adaptations; data overlap/distribution and adaptation methods vary. Measured membership risk differs even at a shared stated privacy setting.
- **Limit:** empirical comparisons, not violation of DP; adaptation protection is not retroactive protection for pretraining. Not all models or private fine-tuning services. No extracted text or attack recipe.
- **Label:** published result. Main uses setup → selected scoped comparison → limit, not the dense tables.

## E13 — DP supplies a scoped probability bound, not a risk forecast
- **Claim / locator:** Dwork and Roth, *The Algorithmic Foundations of Differential Privacy*, 2014, Definition 2.4 and Proposition 2.1, printed pp17–19. [Author PDF](https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf).
- **Setup:** fix neighboring datasets differing in the declared protected unit; apply the same post-processed membership decision to the mechanism output. The event “flags member” gives TPR ≤ exp(ε) FPR + δ for this experiment.
- **Limit:** the bound is not necessarily attained. Other records, training stages, raw-data access or changed membership experiments are not automatically covered. This is not a posterior-probability identity.
- **Label:** published definition / our direct application. Main recalls the boundary and the meaning; formal conditions and derivation are optional.

## E14 — An audit supplies evidence from below, with uncertainty
- **Claim / locator:** Steinke, Nasr and Jagielski, *Privacy Auditing with One (1) Training Run*, NeurIPS 2023, §1.1 and formal auditing analysis. [Proceedings](https://papers.neurips.cc/paper_files/paper/2023/hash/9a6f6e0d6781d1cb8689192408946d73-Abstract-Conference.html), [PDF](https://proceedings.neurips.cc/paper_files/paper/2023/file/9a6f6e0d6781d1cb8689192408946d73-Paper-Conference.pdf).
- **Setup:** controlled auditor protocol, including random inclusion of audit examples, can produce confidence-qualified empirical lower bounds.
- **Limit:** raw observed TPR/FPR plug-in estimates are not automatically certified bounds. A weak lower bound might mean a weak test, not necessarily a loose proof. A valid contradiction calls for investigation of implementation, assumptions and analysis, not an automatic diagnosis of a specific bug.
- **Label:** published result.

## E15 — Output restriction is not itself a privacy guarantee
- **Claim / locator:** Choquette-Choo, Tramèr, Carlini and Papernot, *Label-Only Membership Inference Attacks*, ICML 2021, abstract and method description. [Proceedings](https://proceedings.mlr.press/v139/choquette-choo21a.html).
- **Setup:** studied classifiers expose hard labels rather than confidence scores; the authors evaluate membership signals from query behavior.
- **Limit:** does not say every label-only service leaks or that access controls are useless. Main gives the counterexample category without adversarial perturbation procedures.
- **Label:** published result.

## E16 — Fictional motivation and decision examples
- **Claim:** A fictional study enrolls only volunteers with a specified condition; participation itself is sensitive under that explicit admission rule. A membership flag is uncertain, and a record's presence does not by itself establish a person's authorship, consent or diagnosis. Closing workplace vignette is an invented vendor claim requiring a scoped test report, not an accusation against a named product.
- **Setup:** no real people, health records, private text or student data. Main labels fictional examples.
- **Limit:** cohort eligibility and record-to-person links cannot be silently generalized to real clinical trials or datasets.
- **Label:** illustrative example.

## E17 — Source-panel verification and crop contract (stage4)
- **Sources:** E06 author PDF v2, printed p5 Figure3; E10 proceedings PDF, printed p5 Figure2(a) and p8 Figure5(b).
- **Visual verification:** inspected the source pages and separate crop previews in reviewer scratch `audit-stage4/` on 2026-12-27. Figure3 bottom-right is the hard-to-fit/outlier example. Figure2(a) includes the full ROC axes and in-plot six-model legend. Figure5(b) is the single unstable-member example, not the multi-record summary on the left.
- **Handling:** crop only; keep data, embedded labels/legend and aspect ratio unchanged. Add external reading keys, never repaint source marks. Preserve each source's own color meanings. Scratch previews are inspection aids, not production-resolution assets; slides captures the approved semantic panels at sufficient quality.
- **Limit:** no extraction of numeric ROC coordinates by eye. No invented per-run decision counts from Figure5(b). E10 Table7 and Figure5 caption differ on training sample count; omit that count and document the discrepancy in the note rather than combine setups. The two E10 panels describe different experimental settings.
- **Label:** published result / source-handling record. Prospective files: `figs/lec03-membership/carlini2022-fig3-hard-outlier.png`, `hayes2025-fig2a.png`, `hayes2025-fig5b.png`, relative to the course folder.

## E18 — Exact 2026 table comparison and narrower claim
- **Source:** E12 proceedings PDF, printed p5, Tables2–3, visually checked. Select **RMIA (shadow), Prefix Tuning, reported ε=8, Pythia1B** only. In displayed order: Bookcorpus2 Train AUC **0.90**; Bookcorpus2 Val **0.89**; SAMSum **0.62**. No averages, other methods or uncertainty bars are added.
- **Claim correction/qualification to E12:** “Same reported ε, different measured risk,” not “same full guarantee.” AppendixB.2 uses concatenated **256-token chunks** while calling this sentence-level privacy. A concrete δ value was not located in the paper's stated setup; do not invent one or call the units/guarantees completely matched. Prefix tuning is an adaptation method; the exact attack/settings remain in the note.
- **Label:** published result / our faithful table-to-bars transformation. Higher AUC means stronger tested discrimination; 0.5 is the random-ranking baseline, not a confidence percentage. Selected cases do not establish a universal ordering or a causal isolation of distribution shift.
- **Generation:** `courses/trustworthy-ai/checks/check-lec03-membership.py` should reproduce the three values and a common 0–1 scale in `figs/lec03-membership/marek2026-prefix-eps8.svg`. Direct labels retain all three dataset identities; the note supplies overlap/non-overlap interpretation from E12§3. Builder code not yet written.

## E19 — A single, exact illustrative score model
- **Inputs:** fictional discrete membership score s∈{0,1,2,3,4}. OUT probabilities [0.40,0.30,0.20,0.09,0.01]; IN probabilities [0.02,0.03,0.05,0.10,0.80]. These are stipulated classroom data, **not model measurements**. Higher s is more member-like, not a probability.
- **Rule:** flag when s≥t. For t=5,4,3,2,1,0, (FPR,TPR)=(0,0),(.01,.80),(.10,.90),(.30,.95),(.60,.98),(1,1). Deterministic thresholds give these points; straight segments correspond to randomizing at boundary ties, not extra observed thresholds. Raising t never increases either rate.
- **Checks:** probabilities nonnegative and sum1; shared positive support gives overlap; exact threshold sums; count example E07 at t=4; trapezoid ROC area **0.951**, equal to pairwise AUC including half-weighted ties. No main-slide AUC number is necessary.
- **Label:** illustrative example / our calculation. This example is deliberately strong enough to make the base-rate point; it estimates no real-world prevalence or attack quality. The generator/check path is the one in E18; it may emit only the authorized child-owned diagrams in plan-v2.

## E20 — Optional mathematical conditions and worked numbers
- **Score:** simple loss score s=−ℓ, with true-label loss ℓ=−log p only for 0<p≤1; its meaning differs from a likelihood ratio or posterior probability. Label access is an explicit assumption, not every API.
- **Likelihood ratio:** for fixed simple IN/OUT observation laws with densities q1,q0, q1/q0 ranks evidence; most-powerful-at-fixed-FPR language concerns this stated model, with boundary randomization if needed. Fitted reference densities need not equal those laws (E06).
- **Gaussian illustration:** S|IN∼N(6,1.5²), S|OUT∼N(2,1.5²). At S=5, log LR=16/9≈1.778; LR≈5.917. Equal variances and ordered means make the log ratio increasing; general unequal-variance ratios need not be monotone in S. LR=1 gives threshold4; no posterior percentage follows without a prior.
- **AUC:** independent IN/OUT score draws; AUC=P(S1>S0)+½P(S1=S0) under the usual randomized-tie interpolation. E19 checks the discrete case.
- **Precision:** π·TPR/[π·TPR+(1−π)·FPR] when the denominator is positive. E07 π=.01 gives80/179; π=.5 with the same stipulated rates gives4000/4050≈98.77%.
- **Label:** our mathematical application/calculation; no new theorem survey. Proof-level context comes from E06/E13 and the exact-baseline active privacy-series outline, not an operational attack implementation.

## E21 — Finite testing and confidence-qualified audit arithmetic
- **Zero observations:** with a fixed rule and n=100 independent representative nonmembers, an actual FPR r=.01 gives P(0 errors)=.99^100≈.3660. A one-sided95% binomial upper bound after0/100 is 1−.05^(1/100)≈.02951, not zero. Numeric example is illustrative; selection on the same test labels invalidates the simple interpretation.
- **Audit condition:** for a fixed claimed δ, use jointly valid rate bounds L_T≤TPR and FPR≤U_F. E13 then implies ε≥max{0, log[(L_T−δ)/U_F]} when L_T>δ and U_F>0. A plug-in estimate without sampling uncertainty is not this bound; neither a weak lower bound nor failure of a chosen test certifies privacy.
- **Limit:** the test experiment must match the declared neighboring unit/release; independent-binomial confidence reasoning is not automatically valid for many correlated records from one trained model. E14 supplies a different controlled auditing protocol, not permission to apply independent-trial intervals to arbitrary data.
- **Label:** our calculation / direct consequence of the published DP definition and E14's auditing distinction. Prospective check path as E18; no new attack algorithm.

## E22 — Fictional vendor accuracy baseline
- **Claim:** In E07's pool, always predicting OUT is correct for9,900/10,000=99% while catching no members (TPR0,FPR0). Thus99%accuracy alone does not establish useful membership discrimination or privacy risk.
- **Limit:** no real vendor is accused; this is a counterexample to interpreting a headline without its denominators. It does not imply all99%-accurate detectors are worthless.
- **Label:** our calculation / illustrative example. Same child checker must verify the accuracy and zero catch rate.

## E23 — Readable Hayes comparison: supersedes E17's Figure2(a) crop mandate
- **Owner-approved display correction:** mainS59a uses bars replotted from the exact Figure2(a) legend, not a small six-curve screenshot. Source is the E10NeurIPS2025proceedings PDF, printedp5, visually verified source legend/caption. Original Figure2 remains linked in notes.
- **Model→AUC mapping, in display order:**10M→0.592;85M→0.699;302M→0.689;489M→0.547;604M→0.654;1018M→0.553. Source model/training/reference conditions remain E10's Figure2setting, not the different Figure5diagnostic.
- **Display/check:** zero-origin common0–1axis,0.5random-ranking reference, exact labels/values, no invented error bars or ROC coordinates. Caption explicitly says selected reported AUCs, redrawn. AUC alone does not establish low-FPR quality or individual certainty.
- **Label:** published result / faithful transformation. Authorized output `courses/trustworthy-ai/figs/lec03-membership/hayes2025-fig2a-auc.svg`, generated/checked by the one L03checker. The PNGpath formerly proposed for Figure2(a)is not needed or authorized in plan-v2. E17's other two source crops remain unchanged.

## E24 — Concrete fictional opening setting
- **Clarifies E16:** use a fictional depression study whose stated eligibility is adults with a depression diagnosis. This is an invented teaching rule, not a claim about real clinical-trial enrollment. No real person, record, diagnosis or medical advice is involved. A noisy model-based membership flag does not establish eligibility or diagnosis.
- **Label:** illustrative example. MainS07a/b keep the fictional label and eligibility qualifier; details need no medical-outcome claims or additional literature.


## E25 — Source-panel setup details for build-ready notes
- **Clarifies E06/E17:** Carlini et al. author PDF v2, printed p5, Figure 3 caption and §V.B: 1,024 models trained on random subsets of CIFAR-10. The surrounding text specifies half-subsets. The selected bottom-right panel is the hard-to-fit/outlier truck image. These are repeated reference-model losses for one fixed record, not different records or a time trajectory. A visible CIFAR-10 reference-model qualifier plus full note setup prevents treating it as LLM data. No operational training procedure is requested.
- **Clarifies E10/E23:** Hayes et al. NeurIPS 2025 proceedings PDF, general setup pp3–4 and §3.2/Figure 2 p5: controlled GPT-2 architectures on C4 subsets; the selected result uses one epoch and token budgets scaled proportionally to parameter count, with LiRA and 128 total references. Figure 5(b) is the separate 302M/127-target repeated-training diagnostic with one shared set of 128 references. Keep the training-sample-count discrepancy from E17 explicit in notes and omit that count from the teaching claim.
- **Label:** published result / source-setup clarification, checked against the exact downloaded PDFs. No new numerical display or asset is added; E23's source-value mapping and generation contract remain unchanged.

## E26 — Selected Marek comparison is not the full paper's scope (round1 clarification)
- **Source:** E12/E18 exact ICLR 2026 proceedings PDF: §4.1, Appendix C.1 and Tables 2–3; §4.5 “RQ5: How does adaptation change the pretraining dataset vulnerability?”. Rechecked from the downloaded primary PDF during exact-commit round1 review.
- **Clarification:** the lecture selects three dataset cells, one adaptation method, one attack configuration and Pythia 1B. The full paper evaluates additional datasets/methods and other target-model sizes/families in Appendix C.1; §4.5 investigates pretraining-data leakage after adaptation. “Not shown in this selected comparison” is therefore accurate; “not measured in this study” is not.
- **Limit:** this correction does not add those other experiments to the lecture or reopen the approved L04 boundary. Keep the selected 0.90/0.89/0.62 comparison unchanged.
- **Label:** published result / scope clarification.

## E27 — Hayes flip statistic and per-target calibration (round1 clarification)
- **Source:** E10 exact NeurIPS 2025 proceedings PDF, §5.1 Equation (1), Figure 5(b); Appendix E.2.5, paragraph “Decomposing attack TPR into contributions from flip rate bins”; Appendix E.2.2 calibration box.
- **Definition:** the flip statistic estimates the probability that two independently retrained target models give different membership decisions for the same fixed record, under the stated calibration protocol. The finite-replica estimate averages pairwise disagreement: 2 B0 B1 / [B(B−1)]. A value around 0.5 describes roughly balanced member/nonmember decisions across replicas; it is not a measured fraction of sequential changes or a general false-positive rate. No per-run ordering is supplied.
- **Setup:** each target replica has a threshold calibrated on nonmembers at the fixed nominal FPR. This is explicitly supported by the source; the rule-setting procedure is held fixed, not necessarily one numerical threshold across targets. The lecture needs only this descriptive condition, not an implementation recipe.
- **Limit:** retain the known sample-count discrepancy and omit that count. Figure 2 and Figure 5 remain distinct experimental settings. No operational attack is added.
- **Label:** published result / precise interpretation of the existing selected figure.
