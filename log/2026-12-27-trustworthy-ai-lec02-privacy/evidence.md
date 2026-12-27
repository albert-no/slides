# Lecture 02 evidence register

Append-only. Survey cutoff **2026-12-27**. This is a bounded teaching survey, not an exhaustive literature review or a claim to identify the latest/best private model. All source pages below were inspected for this planning pass; parent evidence is inherited only where explicitly identified. No operational extraction instructions or personal data are needed.

## E01 — Frozen baseline and continuity
- Label: repository inspection.
- Exact baseline: `831222472a93aeaa8d46bee4ca6206fda6c49b3f`, accepted parent integration checkpoint.
- L02 main has 69 slides, IDs S01–S69; note has 69 matching articles. Optional tech has 23 frames and no stable IDs. Course outline lists L02 but has no dedicated L02 section. Main nominal pacing is approximately 75 minutes, not the newly required 80-minute authored budget.
- Read: root OUTLINE.md; course OUTLINE.md; active privacy-course leaf outlines `courses/privacy/lectures/01-privacy-foundations/OUTLINE.md` and `02-private-learning/OUTLINE.md`. Adapt their conceptual examples, not their rigorous proof-heavy rhythm. RR, clipping and release-ledger concepts already exist there; do not edit that course or copy its differing adjacency conventions silently.
- L01 introduced training versus use and training-data extraction. One short GPT-2 reminder can anchor L02; another catalogue of extraction cases is unnecessary. L03/L04/L05 own membership inference, memorization and unlearning depth.
- Archive is already frozen under `backup/2026-12-27-trustworthy-ai/`; 283 files were verified in L01. Keep immutable. Source history is not evidence that an old factual claim is true.

## E02 — Practical evaluation of a DP claim
- Label: published guidance, not a legal mandate or product certification.
- Source: Near, Darais, Lefkovitz and Howarth, **NIST SP 800-226**, final March 2025. [Publication record](https://csrc.nist.gov/pubs/sp/800/226/final); [PDF](https://doi.org/10.6028/NIST.SP.800-226).
- Locators: §2.1 “The Promise of Differential Privacy” pp9–12; §2.2 pp13–15; §2.3 pp16–19; §2.4 “The Unit of Privacy” pp20–24; §2.5 pp25–26; §2.6 p27; §2.7 “Auditing and Empirical Measures of Privacy” p28; §3.1 pp29–30; §3.2 pp31–34; §3.5 pp44–46; §3.6 pp46–49; §4.2/Table2 pp53–57; §4.4 pp60–61. Page numbers are printed, not PDF indices.
- Claim: assess parameters, protected unit, release/trust model and implementation together. Event-level and user-level guarantees differ. Other disclosures remain relevant. Utility and subgroup performance require evaluation. Empirical tests can expose problems but cannot certify the universal guarantee.
- Limits: DP does not make raw inputs secure, remove existing knowledge, or supply legal compliance by itself. No universal “good epsilon” or inference-probability interpretation. Keep cryptographic implementation details outside this lesson.
- PDF retrieved directly after browser-reader failure; saved in reviewer scratch, not a new teaching asset.

## E03 — Established DP concepts and randomized response
- Label: published textbook result.
- Source: Dwork and Roth, *The Algorithmic Foundations of Differential Privacy*, 2014, [author-hosted PDF](https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf).
- Locators: §2.3 (Definition2.4; post-processing Proposition2.1; group privacy Theorem2.2), §3.2 “Randomized response” pp29–30 (Claim3.5), §3.3 “The laplace mechanism”, §3.5 “Composition theorems”; Appendix A, TheoremA.1 for the stated classical Gaussian calibration and its parameter range. Formal locations must be rechecked for individual stage-4 tech changes; no new proofs requested.
- Claim: the two-fair-coin protocol yields truth with probability 3/4 and has pure epsilon ln3. DP compares output laws, not equality of individual random draws. Reusing only a protected output preserves its guarantee; fresh private-data releases need accounting.
- Limits: the coin outcomes remain secret; no independence claim about people's real answers. Delta is additive slack, not generally the probability that the original epsilon likelihood-ratio cap fails. Gaussian and Laplace having unbounded support is not the reason they differ. Do not attribute this exact two-coin presentation solely to Warner without checking the historical protocol.

## E04 — A model release can expose training information
- Label: published research demonstration.
- Source: Carlini et al., “Extracting Training Data from Large Language Models,” USENIX Security 2021, [venue page and paper](https://www.usenix.org/conference/usenixsecurity21/presentation/carlini-extracting), Figure1 and §6. Parent E04/E28 checked the study and candidate-selection denominator in L01.
- Claim: tested GPT-2 outputs included verbatim training material, including identifying text. Main lesson: an output can expose training information even when users cannot read the dataset directly.
- Setup/limits: historical tested models and selected candidates, not the probability that any GPT-2 reply leaks and not a current-product prevalence estimate. If counts survive in notes, 604 unique memorized examples came from 1,800 inspected candidates; avoid presenting this as an unselected output rate. No identifying strings, extraction payload or personal-data screenshot on the new main path. Reuse L01's safe semantic exhibit if suitable.

## E05 — Linkage without a name column
- Label: published research demonstration.
- Source: Narayanan and Shmatikov, “Robust De-anonymization of Large Sparse Datasets,” IEEE S&P 2008. [Paper, Stanford-hosted copy](https://web.stanford.edu/class/cs245/readings/netflix-deanonymization.pdf), abstract/introduction and §5 “The Netflix Prize Dataset.” The older arXiv draft has a different title; do not mislabel it as the final paper.
- Claim: ratings and dates supplied background information that could link records in the Netflix release to public IMDb profiles. This illustrates why deleting names alone does not settle privacy.
- Limits: no “all users identified” claim, no present-day rate, no proof every anonymization method fails. Use invented profiles/ratings if drawing the linkage; identify them as illustrative, never as recovered personal records. Omit AOL, litigation outcomes and the Sweeney population percentage from this teaching path rather than carry unverified historical/current details.
- Author-hosted UT Austin URL returned 404; use the inspected paper copy above, not the dead link.

## E06 — Private learning mechanism
- Label: published method, concept-level teaching only.
- Source: Abadi, Chu, Goodfellow, McMahan, Mironov, Talwar and Zhang, “Deep Learning with Differential Privacy,” ACM CCS 2016. [Paper v2](https://arxiv.org/pdf/1607.00133v2), §3.1, Algorithm1 on p3; §3.2 for accounting context.
- Claim: DP-SGD bounds each example's update, adds calibrated noise, and accounts for repeated steps. Explain an update as a small proposed model change before using the word gradient.
- Limits: per-example is not automatically per-user. Sampling, adjacency, clipping and noise settings matter; the three-word recipe alone is not certification. Fixed public clipping is different from choosing a setting by looking at private data. Do not promise the same accuracy or a universal cost; the original benchmark experiments are historical.

## E07 — VaultGemma: useful progress with a precisely scoped guarantee
- Label: provider technical report and benchmark experiment, not an independent product audit.
- Source: VaultGemma Team, “VaultGemma: A Differentially Private Gemma Model,” [arXiv v1, 15 October 2025](https://arxiv.org/html/2510.15001v1), §4/Table2, §5.2 “Privacy Guarantee,” §5.3, §8/Figure1. Release context: [Google Research, 12 September 2025](https://research.google/blog/vaultgemma-the-worlds-most-capable-differentially-private-llm/).
- Claim/setup: 1B parameters, private pretraining; epsilon ≤2.0 and delta ≤1.1×10^-10 for a packed 1,024-token sequence. Repeated sequences are separate units. The tested continuation procedure detected no memorization; this does not establish zero possible leakage.
- Test: roughly one million sampled training sequences, 50-token prefix/50-token continuation, exact match or edit distance ≤10%. Figure1 can be used after visual inspection. Table2 compares selected benchmarks with Gemma3 1B and GPT-2 1.5B; models differ, so it is not a controlled causal estimate of privacy's cost.
- Limits: not user-level; no “latest/largest today,” “never memorizes,” or blanket “five years behind” headline. Any selected benchmark must be defined before its result.

## E08 — Apple aggregate trends and synthetic-data curation
- Label: company account, not independent verification.
- Source: Apple ML Research, [“Understanding Aggregate Trends for Apple Intelligence Using Differential Privacy”](https://machinelearning.apple.com/research/differential-privacy-aggregate-trends), published 14 April 2025, visible update 9 September 2026. Exact sections: “Improving Genmoji,” “Improving Text Generation with Synthetic Data”; Figure1 shows synthetic-message variants.
- Claim: the article describes opt-in noisy aggregate signals for Genmoji usage and a synthetic-message curation workflow based on on-device comparisons. Its text describes email work in beta and a planned expansion; do not convert that into a universal deployed-production claim.
- Limits: synthetic data is not private merely because it is synthetic; protection depends on the generating/selecting mechanism and release boundary. Do not invent epsilon, a per-user budget or all-feature availability. Attribute the account and date it. The 2026 footnote concerns opting in to help improve Siri/Apple Intelligence, not proof that every earlier planned feature shipped.

## E09 — Recent engineering context, optional note only
- Label: conference presentation abstract; not a new measured result.
- Source: Amer Sinha, [“Private Tuning of LLMs in Practice: From VaultGemma to Custom Fine-Tuning,” PEPR 2026](https://www.usenix.org/conference/pepr26/presentation/sinha), 2 June 2026, abstract.
- Use: optional reading under private fine-tuning, showing current engineering interest in a scoped fine-tuning dataset and JAX Privacy workflow. No performance number, claimed production adoption rate or comparative success chart is supported by this abstract. No installation/coding exercise added.

## E10 — Fresh-source selection / exclusions
- Label: unresolved candidate, not teaching evidence.
- Inspected [Google Research, “Embedding-free topic discovery in Google Shopping,” 22 December 2026](https://research.google/blog/embedding-free-topic-discovery-in-google-shopping/), including “Provably private guarantee via post-processing.” Its discussion of assignment reusing the original query data requires a clearer release-boundary account before it can support a classroom end-to-end guarantee. Do not teach or illustrate that claim from the blog alone. No slot reserved; the lecture does not need a fragile five-day-old headline to be current.
- Existing NYT litigation, Italy fine/court and EU AI Act status slides are excluded from the proposed L02 core. This pass does not endorse their baseline status assertions or silently copy them into refreshed notes. A later request to retain them requires fresh primary legal-source checks.

## E11 — Illustrative teaching material
- Label: illustrative example / elementary calculation, not field evidence.
- Proposed running context: fictional opt-in workplace survey, one yes/no answer per respondent; two independent fair coins; collector receives only the reported answer. An observed 70% yes gives debiased estimate 90%, not the known true population rate. Explain sample uncertainty, not just algebra.
- Protected-unit example: fictional employee with several messages, contrasting a one-message change and removal of all their messages. No empirical data, real worker profile or vendor assertion.
- Stage4 must name the exact inputs and an executor-owned regeneration path for any generated numerical chart. Reuse a verified concept diagram where possible. Do not draw approximate bells and label mere overlap as a DP proof.

## E12 — Baseline correction gates for the optional supplement
- Label: repository observations, to resolve against E02/E03/E06 in the stage4 spec.
- `lec02tech.html` currently conflates add/remove with replacement in its symmetric-difference definition; calls an output probability ratio “log-odds”; equates delta to a rare cap-failure probability; omits the classical Gaussian bound's epsilon range; labels a randomized-response estimate the true rate; calls clipped-sum sensitivity exactly C without adjacency qualification; says tuning C is free; and presents advanced composition without its remainder/conditions. These must not survive a refreshed companion as endorsed claims.
- Main/note cross-layer gates: DP need not occur only before training; local privacy does not mean all trust disappears; DP need not make every fitted model strictly less accurate; privacy of fine-tuning data does not retroactively protect pretraining data; post-processing excludes new access to protected raw data.
- This is a planning inventory, not an implementation patch or completed review. Check every retained main/note/tech layer before approval.

## E13 — Exact Netflix locator correction to E05
- Label: source-locator correction; replaces only E05's abbreviated section title.
- The inspected final paper's exact heading is **§5 “Case study: Netflix Prize dataset”**, beginning printed p8. E05's “The Netflix Prize Dataset” was not the exact heading. Use §5 and the inspected Stanford-hosted paper link; no claim change.


## E14 — Existing simulator inspected for reuse
- Label: repository inspection, not a new implementation.
- Exact baseline source: `courses/trustworthy-ai/demos/rr-simulator.html` at 831222472a93aeaa8d46bee4ca6206fda6c49b3f. It combines a respondent coin tree, a whole-survey inversion and an epsilon/accuracy chart on one page. The core protocol uses q as the chance of the truthful branch, not the probability that the report matches truth.
- Its whole-survey simulation draws new Bernoulli-p respondents each run, then privatizes their answers. Its raw estimate is not silently clipped. Its binomial sampler switches to a normal approximation for n ≥ 2,000; its 95% sample-size display uses a normal approximation. Do not turn these into exact finite-sample claims in new teaching views.
- Reuse vetted calculations where appropriate, not the dense multi-panel presentation. Keep this existing file and the pre-refresh archived copy unchanged; add new focused pages under a uniquely scoped demo folder. This preserves historical links and avoids changing another lecture's shared demo implicitly.

## E15 — Binary recovery: expectation versus observed fraction
- Label: elementary calculation / illustrative example, based on E03's two-fair-coin protocol.
- Model: a fictional respondent's true answer X is binary; p = Pr(X = yes). With probability 1/2 report truth; otherwise report an independent fair coin. r = Pr(reported yes) = p/2 + 1/4. The report matches the truth with probability 3/4, not 1/2. No need to introduce a general q on the main teaching path.
- Expected-rate examples: p = 0 gives r = 0.25; p = 0.5 gives r = 0.5; p = 0.9 gives r = 0.7; p = 1 gives r = 0.75. The inverse of an exact expected rate is p = 2r − 0.5.
- In a sample, use observed fraction y-bar = reported-yes count / n and estimate p-hat = 2 y-bar − 0.5. Observing 70% yes gives estimate 90%, not knowledge that the true rate is exactly 90%. Subtract the known 25% baseline, then double; show these as separate visual steps.
- Observed y-bar may lie outside the possible *expected* interval [0.25,0.75]. Raw estimates may then fall outside [0,1]. This is sampling variability, not a reason to reject a legitimate count or silently clamp the estimator. Inputs outside y-bar ∈ [0,1] are invalid.
- Future executor-owned demo/calculation tests must reproduce these values. This is not a measured survey or an inference about any real person.

## E16 — Repeated simulated surveys
- Label: elementary sampling calculation under an explicit illustrative model.
- Use independent Bernoulli-p fictional respondents, freshly sampled on every run, and independent private randomization. Then reported-yes count has Binomial(n, r) law, with r = p/2 + 1/4. The raw estimator is unbiased and SE(p-hat) = 2 sqrt(r(1-r)/n).
- Example p = 0.9: r = 0.7; n = 100 gives SE about 0.09165 (9.17 percentage points), n = 1,000 gives about 0.02898 (2.90 points). Ten times more samples reduces the standard error by sqrt(10); it does not guarantee every new run is closer. Keep the standard-error formula in notes/optional detail, not a required main-slide derivation.
- The full model includes population-sampling variation as well as response randomization. Do not label this as the conditional error for a fixed cohort with exactly np true-yes responses. Do not confuse standard error, a single absolute error, and a guaranteed confidence interval.
- Fresh synthetic repetitions are not repeated queries about the same real people; the latter require privacy composition. Simulation truth p is available to the teaching model, not to a real survey collector. All simulations stay local and collect no user responses.
- These identities follow directly from the protocol and binomial variance; verify functional calculations and seeded reproducibility before shipping. No simulation is a privacy proof.

## E17 — Interaction and implementation verification scope
- Label: acceptance requirements, not completed testing.
- Three core teaching views: forward mixture, inverse recovery, repeated-sample uncertainty. New scope: `courses/trustworthy-ai/demos/rr-recovery/`. The existing simulator and historical archive remain unchanged.
- Each view needs a known baseline/reset state, keyboard-accessible labelled controls, a text alternative to color-only encodings, no automatic cycling, offline local assets and a direct return to its slide/notes context. Static fallback slides cover the same teaching step if the browser interaction is unavailable.
- Executor records exact calculation test cases, random-seed behavior, build/check commands, browser-console status and real-browser captures at projector, tablet and narrow widths. Check navigation, controls, reset/reveal, boundary inputs, raw out-of-range estimates, responsive overflow and readable figures. Do not declare HTML complete based only on source/lint.
- Regeneration/verification code belongs inside the newly scoped demo folder; exact filenames are finalized in the stage4 work order. Do not change global scripts or install a new application framework merely to demonstrate these three elementary steps.

## E18 — Selected utility task and reproducible comparison
- Label: published benchmark definition and reported results; proposed generated chart, not a new experiment.
- Clark et al., “BoolQ: Exploring the Surprising Difficulty of Natural Yes/No Questions,” NAACL 2019, [venue record and paper](https://aclanthology.org/N19-1300/), abstract and §2: a passage-based yes/no reading-comprehension task. The classroom example will be invented and labelled, not an actual benchmark item. Do not mix the original paper's evaluation numbers into the VaultGemma comparison.
- E07, §4 “Evaluations,” Table2: zero-shot BoolQ scores are VaultGemma 1B **62.04**, Gemma3 1B (PT) **68.75**, GPT-2-1.5B **61.80**. Main selects the first two and labels percent accuracy, higher better. No few-shot label, matched-training claim, whole-model ranking or causal attribution of the difference solely to DP.
- Proposed repository regeneration path: `courses/trustworthy-ai/figs/lec02-privacy/generate-utility.py`; input `utility-data.json` in the same folder records those two exact values, model names, metric, zero-shot setup and Table2 URL. Output `boolq-comparison.svg`, linear 0–100 percent axis with numeric labels. Check script must assert the inputs/axis and avoid invented error bars. Slides writes and runs it; no generated chart exists yet.

## E19 — Figure inspection and correction of E08's figure description
- Label: direct visual inspection of primary-source figures, 2026-12-27.
- VaultGemma v1 [PDF](https://arxiv.org/pdf/2510.15001v1), printed/PDF p6, Figure1, matches the existing `figs/vaultgemma-memorization.png` in content. The existing asset is only 490×340; use a new high-resolution crop under the L02-specific folder, preserving all data and labels. Axis is **percent memorized on a log scale**; zero cannot be plotted on it. The absent first-category bars mean no detections in this test, not an observed positive value at the axis floor or proof of zero leakage. The first category's source label “DP Gemma 2 1B” refers to the report's private model; explain the naming in an external key. No chart values need be estimated by eye.
- Apple's [Figure1 source image](https://mlr.cdn-apple.com/media/Fig2_B_c53da35b4f.jpg), linked from E08's inspected article, is a tall diagram: synthetic message variants, device matching, DP aggregate selection and iteration. **Correction:** E08's short description “shows synthetic-message variants” is incomplete, not a restriction to a variants-only panel. The diagram also depicts the curation loop. Use a crop of the device-to-aggregate portion in main and the complete figure in the note; do not redraw it as if no canonical workflow exists. The omitted upper variants are explained as synthetic candidates, and the citation identifies the crop. Its tall aspect ratio must not force small text; if needed, split the reading step without adding a new topic or time.
- Asset destinations: `figs/lec02-privacy/vaultgemma-figure1.png`, `apple-figure1.jpg`, `apple-aggregate-crop.png`. Crops are executor-owned, not copied from reviewer scratch. Preserve originals elsewhere in the repo unchanged. Record source URL, figure, crop treatment and capture command in the note/work report.

## E20 — Formal companion source checks
- Label: checked standard definitions/theorems and elementary implications, not new theoretical research.
- E03 §2.3, Definition2.4 and Proposition2.1: the event-probability DP inequality and data-independent randomized post-processing. The book's histogram adjacency is one add/remove row; replacement is a different convention. An event probability ratio is not log-odds; inequalities avoid zero-denominator ambiguity. Delta is additive slack in the event bound.
- E03 §3.2 Claim3.5: two-fair-coin randomized response, conditional report probabilities 3/4 and 1/4, pure epsilon ln3. The general truthful-branch-q extension follows the same elementary calculation, for 0<q<1: r=qp+(1−q)/2, epsilon=ln((1+q)/(1−q)), p-hat=(observed r−(1−q)/2)/q. For independent Bernoulli-p respondents, SE=sqrt(r(1−r)/n)/q. q=0 cannot identify p; q=1 reports truth and has no finite pure-DP bound between the two bits.
- E03 §3.3 Definition3.1/Theorem3.6: norm-specific sensitivity and Laplace mechanism. Scalar query with sensitivity Δ>0 and epsilon>0 uses scale Δ/epsilon. Add/remove a single bounded vector changes its sum by at most C; replacing one may change it by at most 2C (triangle inequality), not exactly C.
- E03 §3.5 Theorem3.16 and Appendix B: basic composition sums epsilon and delta for the joint release; adaptive use needs a valid conditional guarantee at every prior history. Do not keep the baseline's incomplete advanced-composition approximation. E03 Appendix A, TheoremA.1: classical sufficient Gaussian calibration for **0<epsilon<1**, **0<delta<1**, c²>2 ln(1.25/delta), sigma≥cΔ₂/epsilon. This is not an optimal calibration or an all-epsilon formula. Unbounded noise support alone does not distinguish Gaussian from Laplace.
- E06 §3.1 Algorithm1 / §3.2: per-example clipping and Gaussian noise on the sum, divided by the declared expected lot size; actual privacy accounting depends on sampling/adjacency and repeated steps. Clipping-threshold selection from private data is not automatically free. E07 §5.3 reports PLD accounting under zeroing-out adjacency, so the old supplement must not label all accountants as Rényi/moments accounting. The refreshed S21 may explain the accountant's role without retaining an unsupported equivalence or expanding a new accountant theorem.

## E21 — Binary numerical assets and check contract
- Label: illustrative calculations / specified simulation inputs, not measured field data or completed implementation.
- Single owning folder: `courses/trustworthy-ai/demos/rr-recovery/`. Proposed calculation module `rr-math.js`, deterministic checks `verify-math.js`, reproducible figure generator `generate-figures.js`, recorded inputs `figure-inputs.json`; executor may choose local implementation details but must report any path substitution before review so the evidence record can be appended.
- Inputs: truth-branch chance 0.5; independent fair random-answer coin; p presets 0, 0.5, 0.9, 1; inverse observed fractions 0, 0.25, 0.5, 0.7, 0.75, 1 give raw estimates −0.5, 0, 0.5, 0.9, 1, 1.5. Never clamp silently.
- Prepared uncertainty illustration: p=0.9, fresh independent synthetic respondents, n=100 versus n=1000, 1000 repetitions each, deterministic seed 20261227. Use exact individual Bernoulli/coin sampling or a tested exact binomial sampler, not a normal approximation. State the chosen seeded generator/algorithm. Seed is reproducibility only, not cryptographic or production privacy randomness.
- Generated fallback path: `courses/trustworthy-ai/demos/rr-recovery/generated/uncertainty-comparison.svg` plus its underlying JSON. Common horizontal range covers the full raw estimate support [−0.5,1.5]; both histograms use identical bin edges/units and mark true p. Display relative frequency, not mismatched counts; show out-of-range mass. Provide a text summary as well as the graph. A two-series comparison is one exhibit. Numerical generation is specified, not performed by the reviewer.
- Conditional report-probability diagrams use exact 0.75/0.25 pairs, no simulated shape as proof. Optional standard-error checks at p=0.9: n=100 about 0.0916515; n=1000 about 0.0289828. Source/mathematical model E15/E16; statistical variability is not an implementation failure when an individual sample is far from truth.

## E22 — Round-1 clarification: probability, observed residual and calibration
- Label: elementary calculation / clarification of E15, E16 and E20; no new research topic.
- In the two-coin protocol each respondent takes the truthful branch with probability 1/2, while the report matches the true answer with probability 3/4. Neither statement fixes the realized number of respondents in a finite survey. Source: Dwork and Roth (2014), [§3.2, Claim 3.5](https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf). A finite observed share minus the expected coin baseline is an estimated signal, not a recovered count of truthful-branch respondents. Sampling can produce no deviation or a large deviation, not necessarily a small one.
- E20's Gaussian calibration must explicitly choose **c > 0** as well as c² > 2 ln(1.25/δ). Source: same book, Appendix A, Theorem A.1 and its positive noise-scale calibration. This supplies the omitted sign convention in E20/plan-v3; it is not a new mechanism or an optimality claim.

## E23 — Round-1 empirical-study labels and guarantee boundary
- Label: published results / source interpretation. Supplements E04 and E07; no changed survey cutoff.
- Carlini et al., [USENIX Security 2021 paper](https://www.usenix.org/system/files/sec21-carlini-extracting.pdf), §6.2 and Table 2 (proceedings pp.2640/2642; PDF pages9/11 including the venue cover): **604 unique memorized examples** were identified from 1,800 selected candidates; multiple strategies can identify the same example. Keep the unit “unique examples,” not a claim that exactly604 candidate slots were copies. No general leak-rate inference.
- VaultGemma [v1 PDF](https://arxiv.org/pdf/2510.15001v1), §8, **printed/PDF p.5**: about1M training samples, 50-token prefix and 50-token target continuation. Do not describe a packed1,024-token training unit as split into two50-token halves. Figure1 itself is on p.6; preserve that separate locator.
- VaultGemma [v1 §1](https://arxiv.org/html/2510.15001v1) motivates protecting pretraining rather than only fine-tuning. The supported teaching point is that DP fine-tuning gives no retroactive privacy/erasure guarantee for the base model's pretraining data. It is not a theorem that fine-tuning cannot change or forget any previously learned information. Prefer “does not guarantee erasure” to “nothing is erased.”

## E24 — Implemented asset provenance and independent reproduction
- Label: implementation record / illustrative calculation, exact reviewed content111ed9e748ef65f11e04e0490a93d9f150da8ad8 and head6208899fa6d3f8a6c8177f56134c325a8183c0f9. Extends E18–E21 with actual paths.
- `courses/trustworthy-ai/demos/rr-recovery/rr-math.js` uses Mulberry32, seed20261227, fresh Bernoulli-p respondents and two independent fair coins per respondent, p=.9, n=100/1000,1000 repetitions each. `rr-plot.js` supplies both live and static histogram drawing; `rr-pages.css` is local presentation support. These two helpers are accepted scoped implementation choices, not source changes to the scientific model.
- Inputs: `figure-inputs.json`; generator: `generate-figures.js`; generated data and SVG: `generated/uncertainty-data.json`, `generated/uncertainty-comparison.svg`. Reviewer reran66 arithmetic checks (all pass), confirmed byte-identical regeneration, and checked the classroom runs:76,56,68,65,70 reported yes out of100 →102%,62%,86%,80%,90% raw estimates. Comparison central90% ranges76–104% and85–95%; outside0–100% shares11.3% and0.0%. These are seeded examples, not measured privacy outcomes or confidence intervals for a specific observed survey.
- Utility: `figs/lec02-privacy/{utility-data.json,generate-utility.py,boolq-comparison.svg}`; generator `--check` independently passes. Selected Table2 zero-shot BoolQ accuracies62.04/68.75 remain correctly qualified as different training recipes, not a controlled DP-cost estimate.
- `figs/lec02-privacy/SOURCES.md` records the figure treatments. VaultGemma Figure1 crop removes the original title, x-axis word “Model” and caption but preserves model names, legend, data and y-axis scale; the external reading key and source retain meaning. Accepted. Apple's crop is the aggregate-selection/device module from the full locally stored `apple-figure1.jpg`, shown at main S61b (not S61a). Accepted; the tiny severed arrow remnant is non-substantive.

## E25 — Provider wording and audit evidence limits
- Label: provider account / published guidance; clarification of E02/E08/E19 and work-r1 plan issues.
- Apple's [aggregate-trends article](https://machinelearning.apple.com/research/differential-privacy-aggregate-trends), April14,2025, updated September9,2026, “Improving Genmoji,” does mention prompt fragments as well as prompts, and describes noisy signals. The implementation's simpler “popular prompts and patterns” is acceptable. Do not infer that “fragments” was absent from the source. Genmoji remains briefly defined for unfamiliar students; no invented epsilon or independent-verification claim.
- [NIST SP800-226](https://doi.org/10.6028/NIST.SP.800-226), §2.7, printed p.28, supports audits as bug-finding supplements, not proofs. The chosen main schematic about a counterexample challenging a stated claim is supported. Do not attribute a specific fixed-delta/confidence-interval procedure to this section, which does not supply one. Any optional quantitative audit result needs its own stated statistical setup; this lecture retains no such number or method.

## E26 — probability ratios are not output-odds ratios (round 2)
- Label: elementary calculation from the already sourced two-coin protocol; no new research result.
- Source: E03/E20, Dwork and Roth, *The Algorithmic Foundations of Differential Privacy* (2014), §2.3 Definition 2.4 and §3.2 Claim 3.5, [PDF](https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf).
- For the same event “report yes,” the two possible true answers give probabilities 0.75 and 0.25. Their probability ratio is 3, consistent with epsilon = ln 3. The corresponding output odds are 0.75/0.25 = 3 and 0.25/0.75 = 1/3, whose ratio is 9. Thus “the odds of each report change by at most that factor [3]” is not the statement illustrated here. Use “probability,” not “odds,” in S36a and its note.
- Scope/limits: this calculation clarifies the output-probability quantity in the existing binary example; it does not introduce a posterior-odds interpretation or another main-lecture topic. Keep the event visible on the chart: these bars measure the chance of reporting yes, conditioned on the two different true answers, not the population's yes/no composition.
