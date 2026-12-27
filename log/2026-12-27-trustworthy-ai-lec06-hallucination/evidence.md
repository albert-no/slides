# Lecture 06 — evidence register

Append-only. Exact primary-source version/page/figure and measured setup/limits required. Distinguish published result, our calculation, illustrative example and unresolved claim.

## E01 — Frozen repository baseline and inventory
- **Source:** exact git commit `f781750171f2b76f57b30e35db03f61e558236ec`, this lecture's three files and `courses/trustworthy-ai/OUTLINE.md`. Remote parent reverified by owner through GitHub REST HTTP200 on2026-12-27 before C24 expansion.
- **Inventory:** 75 main frames, 75 paired notes, 20 tech frames. Main/note IDs exist; tech requires separate ID-only commit. Full IDs/retirement/companion map to be recorded in plan-v1.
- **Label:** repository inspection, not independent evidence for teaching claims. Existing slides/notes are claims to verify against primary sources, not authority.
- **Boundary:** source survey cutoff2026-12-27; no claim to exhaust all new literature. Earlier accepted L01/L02 and the original archive remain unchanged.

## E02 — A fluent citation is not verified authority
- **Claim/source:** Mata v. Avianca, 22-cv-1461, ECF54, Opinion and Order on Sanctions, filed2023-06-22, pp1–3: attorneys submitted nonexistent judicial opinions and continued defending them after challenges. Primary court document: https://storage.courtlistener.com/recap/gov.uscourts.nysd.575368/gov.uscourts.nysd.575368.54.0.pdf . Downloaded/read2026-12-27.
- **Setup/limits:** historical verification failure in this case; not a population incidence estimate, legal advice, or evidence that the tool alone caused the sanction. Use no invented quotations or comparison to an unverified2025 case. No monetary amount is needed.
- **Label:** documented historical case. Exhibit is an original source-based verification chain; no canonical figure exists in the order.

## E03 — Accuracy-only grading can reward guessing
- **Source/version:** Kalai, Nachum, Vempala, Zhang, *Why Language Models Hallucinate*, arXiv2509.04664v1,2025-09-04, §4.1–4.2, printedpp12–15; https://arxiv.org/pdf/2509.04664v1 . Read the incentive discussion and its assumptions; do not import computational-hardness examples/theorems or AppendixD.
- **Claim:** if a correct response receives1, an incorrect response and abstention both0, a guess with a positive correctness probability has positive expected reward. This is an incentive explanation, not an experimentally isolated cause of every hallucination or an assertion that every human rater favors confidence.
- **Limit:** scores themselves do not mechanically change a deployed model. Explicitly distinguish optimization incentives from individual internal causes. Source's §4.2 numerical parenthetical has t=.75 paired with penalty2, inconsistent with its t/(1−t) formula; do not repeat it. Our +1/−4 fixture is checked independently in E14.
- **Label:** published argument; independent arithmetic fixture separately labelled.

## E04 — A historical quiz comparison separates correct/error/abstain
- **Sources:** OpenAI *GPT-5 System Card*,2025-08-07, §3.7, Table8, printedp13/PDFp14, https://cdn.openai.com/gpt-5-system-card.pdf ; OpenAI *Why language models hallucinate*,2025-09-05, “Teaching to the test”, https://openai.com/index/why-language-models-hallucinate/ . PDF table read and visually inspected2026-12-27.
- **Selected data:** SimpleQA **no web**: gpt-5-thinking-mini correct22%, wrong26%, abstain52%; OpenAI o4-mini correct24%, wrong75%, abstain1%. Blog explicitly supplies the three-way partition; card supplies correct/error. Denominator is all quiz questions, not only attempted answers. Card's introductory wording about attempted answers must not override the table/blog partition.
- **Limit:** two distinct models/configurations, not a controlled abstention-training ablation; rounded historical provider-reported results, not current rankings or real-world prevalence. Graph only these six values; zero-to100% shared scale, complete partitions. The Table8 page was inspected; do not use the unrelated Figure3 above it.
- **Label:** published provider evaluation; abstention also checks as100−correct−wrong.

## E05 — Confidence calibration and temperature scaling
- **Source:** Guo, Pleiss, Sun, Weinberger, *On Calibration of Modern Neural Networks*, ICML2017/PMLR70, pp1321–1330; https://proceedings.mlr.press/v70/guo17a/guo17a.pdf . §2, equations1/3; §4.2, temperature scaling; Figure1, PDFp1. Figure1 visually inspected2026-12-27.
- **Claims:** calibration concerns correctness frequencies conditional on stated confidence; empirical expected calibration error (ECE) is a bin-weighted absolute gap, not proof of population calibration. Positive temperature rescales logits without changing deterministic argmax; source fits it using held-out negative log-likelihood, **not** directly minimizing ECE. Ranking preservation is for a fixed classifier, not sampled text quality.
- **Selected figure:** Figure1 **bottom row only**, two panels plus model headings: LeNet5-layer vs ResNet110-layer on CIFAR-100, Error44.9% vs30.6%; blue accuracy, pinkhatched calibration gap, diagonal ideal. Source labels supplemented externally without repainting. No claim about all modern systems.
- **Label:** published definitions/results. Numerical toy calibration is E11, not this experiment.

## E06 — Split conformal gives marginal set coverage under conditions
- **Source/version:** Angelopoulos and Bates, *A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification*, arXiv2107.07511v6,2022-12-07; https://arxiv.org/pdf/2107.07511v6 . §1.1 “Instructions for Conformal Prediction”, Theorem1, pp5–6; §2.2 on conditional coverage and AppendixD TheoremD.2/proof.
- **Claim:** with a fixed score independent of calibration, exchangeable calibration/test scores (i.i.d. data suffice), k=ceil((n+1)(1−alpha)), q=calibration kth order statistic or infinity ifk=n+1, retain y withs(x,y)≤q. Coverage≥1−alpha is over joint draws of calibration+test. Distinct scores give uniform rank; ties with inclusive sets retain lower bound and may inflate coverage. Conditional-per-input or singleton-selected guarantees do not follow.
- **Limits:** closed candidate/label universe in our example; no automatic guarantee for unrestricted generated text, changed distribution, arbitrary post-selection, or small sets. A weak score can give uninformative sets; “always larger for every weak model/input” is not a theorem. Formal calculation remains optional. No hardness/impossibility research is requested.
- **Label:** published theorem, pedagogical calculation E12. Do not copy ambiguous ten-icons-as-nine-guaranteed-successes imagery.

## E07 — Semantic disagreement is a signal, not truth verification
- **Source:** Farquhar, Kossen, Kuhn, Gal, *Detecting hallucinations in large language models using semantic entropy*, Nature630,625–630(2024), published2024-06-19; https://www.nature.com/articles/s41586-024-07421-0 ; author-hosted version of record https://sebastianfarquhar.com/assets/papers/farquharDetecting2024.pdf . Printedpp625–627, Figure1a and Methods “Semantic entropy”; Figure1a visually inspected.
- **Claim/setup:** repeated free-form generations are grouped by bidirectional entailment/meaning; uncertainty across meanings seeks arbitrary confabulations. Discrete black-box version uses empirical cluster frequencies; probabilistic version is not simply word entropy. Consistent false beliefs and systematic reasoning errors need not be detected. Clustering itself can err and sampling has cost.
- **Selected exhibit:** **Figure1a only** (Eiffel Tower question, alternative answers, clustered meanings), no biography panel1b, no empirical performance number. Qualifier “agreement is not proof of truth” remains visible. Nature source has CC-BY4.0 licensing noted on publisher page.
- **Label:** published method; the toy entropy in E11 is an illustrative estimator, not a reproduction of reported AUROC.

## E08 — Retrieval supplies evidence but does not validate every claim
- **Source/version:** Lewis et al., *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*, NeurIPS2020, arXiv2005.11401v4(2021-04-12), §2/§4, Figure1 PDFp2; https://arxiv.org/pdf/2005.11401v4 . Figure1 visually inspected.
- **Claim/setup:** the published model combines a retriever/index with a generator conditioned on retrieved passages. Updating external evidence can provide knowledge not stored in fixed weights. Retrieval, evidence quality and generation remain separate dependencies. Do not claim all generated claims actually cite/support themselves merely because retrieval was used.
- **Exhibit:** Figure1 mechanism central path query encoder→retriever/document index→generator, preserve original mathematical labels if selected; external plain-language key gives roles. No benchmark ranking/numerical performance retained. A separate original fictional policy example illustrates evidence freshness and failure, not the paper's experiment.
- **Label:** published mechanism plus engineering synthesis; toy policy E13.

## E09 — FActScore separates atomic support from complete-answer truth
- **Source:** Min, Krishna, Lyu, Lewis, Yih, Koh, Iyyer, Zettlemoyer, Hajishirzi, *FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation*, EMNLP2023, pp12076–12100, §2, Figure1 PDFp1; https://aclanthology.org/2023.emnlp-main.741.pdf . Figure1 read and visually inspected.
- **Selected exhibit/data:** complete **top ChatGPT example only**:6of9 atomic facts supported gives66.7%, source knowledge Wikipedia. Omit bottom StableLM example and declare the crop. Do not present this single example as average ChatGPT accuracy, probability an entire answer is true, a completeness score or a current model comparison.
- **Limit:** decomposition, evidence retrieval and judge can each fail; “unsupported in selected source” need not mean false. A short answer can omit important facts; a source can be wrong/outdated. Expanded response-level scoring details in notes, not a ranking catalogue.
- **Label:** published illustrative figure; fictional claim ledger E13 separately labelled.

## E10 — A 2026 scientific-model comparison depends on the metric
- **Source/version:** Abu Ahmad, Rauscher, Borisova, Barth, Rehm, Möller, *Does Finetuning with Scientific Data Increase Hallucinations? A Multi-domain Factuality Evaluation of LLMs*, arXiv2606.21359v2,2026-08-28; https://arxiv.org/pdf/2606.21359v2 . §2–5, Table1, **Table2 PDFp6**, §6 human pilot and “Limitations”. Full selected table visually inspected2026-12-27.
- **Setup:**2,500 English scientific-concept prompts across5domains; requested200-word closed-book paragraphs then citations;18models overall, not18fully measured identical pipelines. VeriScore only a subset; source metrics differ. Select Llama-3.1-8B-Instruct vs OpenScholar-8B Table2 pair only: OFS .650±.22 vs .628±.23; VeriScore .604±.23 vs .629±.23. Means with reported standard deviations; neither metric equals perfect truth. Higher means more source-supported claims under each metric. Definitions/evidence collections differ.
- **Claim:** in this pair, the direction reverses across these two automatic factuality metrics. It does **not** prove all scientific finetuning harms truth, statistical significance for this selected pair, or a current winner. The paper's general abstract is broader than these pairwise results; use the bounded pair and acknowledge OpenScholar's architecture/metric nuance, not a clean single-treatment causal claim.
- **Figure:** two separate zero-origin paired-bar views, one metric at a time; exact values and uncertainty from Table2. Do not join unlike metrics on a single axis or silently omit error semantics. No numeric claim about human agreement needed; notes describe small pilot/metric limitations.
- **Label:**2026preprint result, not independently replicated.

## E11 — Calibration and entropy teaching fixtures
- **Label:** illustrative example/our calculation; no real people, datasets or model outputs.
- **Calibration input:**two confidence groups: n=20 withp=.60 and12correct; n=20 withp=.90 and14correct. Accuracy .60/.70, pooled26/40=.65; meanconfidence .75; ECE=.5|.60−.60|+.5|.70−.90|=.10 for the declared two bins. Show bin population, not five invented bars. ECE0in a finite binning does not prove calibration.
- **Entropy input:** four equally weighted fictional samples, meaning counts[3,1] vs[2,2]. Discrete entropy base2 .811278…bits vs1bit; same total4, group probabilities sum1. Identical wrong answers[4] give0but can be false. This illustrates frequency-based discrete semantic entropy, not the paper's probabilistic estimator.
- **Executor reproduction path:** `courses/trustworthy-ai/figs/lec06-refresh/generate.py` with declared inputs in `fixtures.json`; checks in `courses/trustworthy-ai/checks/check-lec06-refresh.py`. Reviewer does not implement either. Validate exact count/probability totals and deterministic regeneration.

## E12 — Conformal teaching fixture
- **Label:** illustrative example/our calculation under E06, not empirical coverage measurement.
- **Inputs:**n=9, alpha=.20; ordered scores [.05,.10,.15,.20,.25,.30,.40,.50,.70];k=ceil(10*.8)=8,q=.50. Test-label scores A=.10,B=.35,C=.65,D=.90 → set{A,B}. State synthetic arbitrary fixed nonconformity scores, **not**1−probability unless normalized probabilities supplied. Distinct ten-score rank has8covered ranks/10, across random joint draws; a fixed nine-score realization does not guarantee its own conditional80%coverage.
- **Subgroup counterexample:**200easycases at99%coverage (198),100hardcases at72%(72):270/300=90%. Descriptive synthetic distribution, not evidence that a conformal algorithm produces these rates. No per-group guarantee inferred. Edgecase alpha=.05 withn=9 givesk=10,q=infinity, full candidate set. Ties: inclusive score rule can overcover.
- **Reproduction:** same lecture-local fixtures/generator/checker asE11. Assert set membership, ceiling, weighted denominator and edgecase; do not present a sampled check as a proof.

## E13 — Fictional workplace claim and decision record
- **Label:** illustrative, not a real policy/customer/person or measured deployment.
- **Input evidence:** fictional policy P1 effective2026-01-01: “Domestic travel reimbursement cap:300units pertrip. Receipts required.” Fictional olderP0 cap250units. Fictional generated draft makes3claims: cap300(supported byP1); receiptsnotrequired(contradicted); approvalwithin2days(not specified). Keep all units and dates fictional/on-slide. No legal/medical advice.
- **Decisions:** resolve document version first; correct contradicted receipts claim; withhold unspecified approval time and route to policy owner. “Unsupported”≠“provedfalse”. Claim support count1/3 is not answer-quality or completeness guarantee.
- **Release-test fixture:**100fictional held-out policy questions. Direct-answer policy:80right,20wrong,0defer. Evidence-gated policy:60right,5wrong,35defer. Among answered:80% vs60/65≈92.3%; answercoverage100% vs65%. Error/allquestions20% vs5%. No paired causal claim or guarantee from this invented data. Small pilot decision: keep human approval for external messages, investigate5errors and unmet needs in35deferrals; do not label production-safe.
- **Reproduction:** fixtures/generator/checker E11; retain exact integer denominators, total100 perpolicy and meaningful observations in every note layer.

## E14 — Answer, defer and utility are different targets
- **Label:** our calculation from an illustrative utility choice; not a prescribed risk threshold.
- **Fixture:**correct+1,wrong−4,defer0; true conditional correctnessp gives expected answer utilityp−4(1−p)=5p−4;positiveiffp>.8,equalat.8. Atp=.6,utility−1;at.9,+.5. A reported confidence number is not automaticallyp. Human review itself has cost/capacity and is not infallible.
- **Risk/coverage fixture:** use E13integer counts only. “Coverage” for answered fraction is explicitly distinguished from conformal true-label-in-set coverage. Confidence thresholding requires validation under the deployment distribution and costs.
- **Reproduction:** lecture-local checker verifies utility and denominators; no medical triage threshold recommended.

## E15 — Survey disposition and source boundary
- **Survey completed2026-12-27:** checked primary2017calibration,2020RAG,2022conformal,2023court/FActScore,2024semantic entropy,2025incentives/systemcard,2026SciFactCheck. This bounded selection is not an exhaustive survey or assertion that it represents the latest/best models.
- **Retire from active teaching:** unverified2025Lacey amounts/counts, Med-Gemini terminology controversy, model-version counting anecdote, forced-error/hardness discussion, mutable HHEM ranking, old TruthfulQA leaderboard, PersonQA catalogue, GPT-4o sycophancy (belongs toL07), medical-triage policy example, redundant divider/contents/ending sequence. Existing originals remain in immutable archive; do not reconstruct excluded material in active notes/tech.
- **Safety boundary:** no real private data, attack execution, cryptanalytic/hardness research, protected music, or current legal-status guidance. Retained claims are sourced above, original numerical/decision illustrations labelled separately.

## E16 — Correction to E10 uncertainty labelling
- **Correction:** Table2 prints±values but its caption does not itself define them as standard deviations; Figure3 explicitly labels its own bars as SD, which is not enough to transfer that interpretation to Table2. E10's “reported standard deviations” wording is therefore not authorized.
- **Revised selection:** retain exact central values and the source's raw±values in note/source records; main V06a/b show central values only and explicitly say “reported averages; spread omitted”. Do not draw error bars or label the±values SD/SE/CI without a further verified primary locator. Do not claim significance, universal harm or model superiority. Source: same v2, Table2 PDFp6 and Figure3 caption PDFp7.
- **Label:** source-interpretation correction, append-only. This supersedes only E10's identification of the±statistic and its corresponding error-bar instruction; the pair, central values and metric-dependent ordering remain verified.


## E17 — Exact metric definitions and comparator name for E10
- **Source:** Abu Ahmad et al., arXiv2606.21359v2 (2026-08-28), https://arxiv.org/pdf/2606.21359v2 , §3.1 and §5, Table2. Rechecked against the full primary PDF and version page on2026-12-27.
- **Clarification:** OFS uses the full text of each source survey paper as its knowledge corpus and reports gamma-penalized precision (gamma10). VeriScore verifies against Google Search/Serper documents restricted to the past year and reports F1@K, combining precision and capped claim coverage; K19 is the median extracted-claim count used here. The pair changes both evidence and aggregation. Neither axis is an unqualified percentage of true claims. The comparator is Llama-3.1-8B-Instruct, not a raw pretrained model.
- **Scope:** E10 central values and selected-pair ordering stand; E16 still overrides unsupported SD/error-bar semantics. Generation itself received no external context; OpenScholar's RAG-origin architecture does not make this a clean single-treatment causal comparison. Source-data keys and note details retain these definitions; main may use the short survey-source precision / web-evidence F1 distinction.
- **Label:** source interpretation/definition clarification, not a new result or new experiment.

## E18 — Round1 primary-source and interpretation clarifications
- **E02 completion:** [Mata v. Avianca, ECF54, 22 June2023](https://storage.courtlistener.com/recap/gov.uscourts.nysd.575368/gov.uscourts.nysd.575368.54.0.pdf), PDFp1 expressly identifies both ChatGPT as the tool that generated the submitted nonexistent opinions and the Southern District of New York in the court heading. Owner re-opened the primary PDF2026-12-27. Restore the required tool attribution in the active case; no new case, amount or sole-software-causation claim.
- **E05/E11 interpretation:** [Guo et al., ICML2017](https://proceedings.mlr.press/v70/guo17a/guo17a.pdf), §2 Eq1/PDFp2 distinguishes population calibration from finite empirical estimates. The invented12/20=.60 bin is an observed match, not proof of calibration. Under a calibrated system, cases assigned60% have long-run40% error; this is not a fixed guarantee for each sample of ten. Counts remain unchanged.
- **E07 interpretation:** [Farquhar et al., Nature2024](https://sebastianfarquhar.com/assets/papers/farquharDetecting2024.pdf), printedp625 and Methods, studies semantic uncertainty as an informative signal while excluding systematic-error guarantees. Consistency alone does not establish truth; do not claim it necessarily supplies no evidence. Meaning clustering retains probability mass/sample multiplicity for different strings in the same cluster.
- **E06 locator correction:** [Angelopoulos and Bates v6](https://arxiv.org/pdf/2107.07511v6), AppendixD, TheoremD.1 and its proof, pp50–51 support the displayed lower-bound rank argument. D.2 states the upper bound and refers its proof elsewhere. Ties: §1.1 footnote1 and AppendixD's general-case reference. E06's earlier “D.2/proof” locator for the lower-bound derivation is superseded, not the theorem or fixture.
- **E17 clarification:** the OFS gamma penalty discourages short responses; OFS/VeriScore are penalized precision/F1@K scores, not raw numbers of supported claims. Central values and undefined±semantics remain E16/E17; no error bars or significance claim are newly authorized.
- **Label:** primary-source completion/correction and bounded interpretation of existing methods/illustrations. No new literature, numerical fixture or current-system claim.

## E19 — Round2 primary-locator and historical-provenance clarification
- **E09 locator refinement:** Min et al., [FActScore, EMNLP2023](https://aclanthology.org/2023.emnlp-main.741.pdf), §3.1 “Definition”, PDFp3/printed12078 directly defines atomic facts and support relative to a knowledge source. Figure1/PDFp1 supplies the historical six-of-nine example. Earlier §2 references point to Related Work; the linked paper and claim remain correct. Prefer §3.1 in future note locator cleanup; no new method or numbers are introduced.
- **Historical talk references:** `log/2026-11-26-261202YonseifutureAI-overview/evidence.md:3,7` fixes its repository evidence at `467cf0630d25ec9929c9e1e87cea901224637487`. English talk-note203/229 and Korean204/230 therefore remain unchanged historical provenance, even where a clause does not repeat the hash. No retargeting to current S06/p5 or redundant notice is required. This completes the R1 handoff question and supersedes work-r2's optional retarget/notice proposal, not the historical text itself.
- **Successive source crops:** plan-v2 F10's expressly permitted FActScore sequence is implemented by `factscore-fig1-prompt.png`, `factscore-fig1-paragraph.png`, `factscore-fig1-facts.png` in the existing `figs/lec06-refresh/` namespace. Their exact commands/hashes reproduce from the pinned E09 PDF. The superseded refresh-only top crop is retired, with provenance retained; no original archive asset is changed. This records the implemented bounded manifest, not wildcard permission for further assets.
- Label: primary-source locator, repository provenance and exact source-crop verification. No empirical expansion, technical-scope increase or excluded hardness material.
