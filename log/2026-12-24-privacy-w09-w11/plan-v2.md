# Changes from plan-v1

This complete plan-v2 supersedes plan-v1 for the round-2 work order. Audience, argument, exclusions, historical selections, six packages and all section/row minutes are unchanged. No additional literature unit or mathematical depth is authorized.

1. **Planner-owned correction:** P3 S40 now asks about a **positive detection at a prespecified threshold**, not a merely positive numerical score. The old wording did not distinguish z > 0 from passing a detector. E20 supersedes that wording.
2. P3 S51 explicitly separates the promotion calculation from the **different, unwatermarked iid toy null** used for moments. It is one recap, not a logical implication from promotion to null mean zero. P3 S43 must state the inputs of its three numerical answers, not just general model assumptions.
3. P1 S45 distinguishes single-draw q from the repeated-draw probability when only m changes. P1 S49 describes a rank, not a measured rise from an unobserved baseline; P1 S50 keeps loss, perplexity and exposure units distinct. P3 S49 labels the chosen comparison as **record-level DP training**, not all differential privacy.
4. P5 S42 distinguishes selection of a scoring rule using AUC from selection of an operating threshold using threshold-specific rates. P5 S43 attaches fixed-test/iid-OUT assumptions to the binomial zero-error illustration. These are clarifications within the same time, not a calibration unit.
5. Accept the implemented 54/29/54/27/50/34 = **248 main pages and 248 matched note articles**, 540 minutes, including all reported splits. The original 236-row plan remains the point/time ledger below; it is not a request to merge those splits. Existing suffixed IDs are stable. Further necessary splits are allowed and divide existing minutes.
6. Complete review-r1 F01–F12 (blocking). F13–F14 are nonblocking factual/documentation cleanups, with dispositions requested. Preserve all unaffected content. The concrete corrections in review-r1 apply to the main/note pair even where a row below does not repeat the implementation error. Keep the canonical type, spacing and element budget; split rather than compress.
7. Builder questions are resolved in review-r1: the HW4 complement repair is accepted (both direction and delta sign were already covered by E12); epsilon-zero degeneracy holds for every delta, but does not mean there is no maximizer. Context-separated x notation and the redundant Min-K max are accepted. Add the missing W10 S41 exhibit without introducing removal/robustness or cryptographic analysis.

Return work-r2 with every finding's disposition, changed/split ID-to-page map, note/title/time checks, all new commit purposes and the exact pushed head. Re-render changed pages and neighbours, plus all pages affected by any shared/local style change. Refresh scoped outlines and living child records. Do not edit frozen earlier files or parent records. Parent integration, folders5–6, F09, PR and merge remain held.

---

# Fourth-folder stage4: LLM privacy, W9–W11

## Authority, audience and argument
Albert approved parent plan-v2 stages1–3 on 2026-12-23 at20:15KST; parent plan-v3 governs sequential execution. The W11 overview says one reference comparison **or** token-level extension; this plan chooses Min-K only. Its30-minute “one score/reference” budget is used for sequence-loss scoring, not a second reference method. Folder3 has passed exact-commit review, child-log-only closeout and independently verified parent integration. Baseline B=`a7b70fc195c20f6cabcc264315b3e68dbe169271`. This is the complete stage4 work order for **folder4 only**, not authorization for folders5–6.

Large, rigorous master's course with explicit deep-learning background. Prerequisites: elementary probability, expectations, Gaussian densities, and the accepted DP/testing/LiRA core. No additional mathematical depth beyond selected archival units. The argument is **define the LLM interface → distinguish prediction from memorization → understand a statistical origin marker → assess membership claims using matched controls**. W9 takes the time to explain tokens, training, scoring and sampling; W10 makes elementary watermark questions teachable before later assessments; W11 uses sequence loss and one Min-K token-level extension rather than a catalogue. No standalone calibration unit. One recent memorization paper is scoped to20minutes, not a new advanced-theory course. W14 agent/privacy issues remain held.

Every week retains120-minute lecture +60-minute actual historical problems,540min total. Watermark numerical questions are new **lecture examples**, never presented as past exam/homework. Historical selection: W9 Final2026 Q2(a), equal-variance(b),(c); W10 HW4 Q2(a–b); W11 HW4 Q3(a–c). Necessary historical corrections/clarifications are visible, original sources untouched. No diffusion, operational extraction, sensitive text, cryptographic construction/attack/weakness analysis, watermark-removal or robustness/impossibility theory.

## Packages, surfaces and baseline map
All new teaching files are under `courses/privacy/lectures/04-llm-privacy/`.

| Package | Main / paired note | Dependencies |
|---|---|---|
| P1 | w09-llm-memorization.html / w09-llm-memorization-note.html | elementary conditional probability; self-contained DL background |
| P2 | w09-problems.html / w09-problems-note.html | accepted GaussianLiRA/ROC, recalled locally |
| P3 | w10-text-watermarking.html / w10-text-watermarking-note.html | P1 sampling/softmax, recalled locally |
| P4 | w10-problems.html / w10-problems-note.html | accepted DP/post-processing/testing, recalled locally |
| P5 | w11-llm-membership.html / w11-llm-membership-note.html | P1 likelihood; acceptedLiRA/ROC, recalled locally |
| P6 | w11-problems.html / w11-problems-note.html | accepted bounded-loss game; density/integration premises restated |
| P7 | outlines, contents/dividers, totals, provenance and check integration | after P1–P6 assembled |

P1–P6 each owns all slide IDs and matching articles in its pair, one corresponding folder-local `check-<main-stem>.py`, and uniquely named local assets. P1 owns Hayes Figure2; P3 owns SynthID Figure1; P5 owns Duan Figure4 and selected Table1 bars. No tech companion, no extra readings unit. Register leaf stubs before authoring. P7 owns shared surfaces after assembly and may update only the leaf plus `courses/privacy/lectures/OUTLINE.md`, `courses/privacy/OUTLINE.md`, root`OUTLINE.md` for folder4 pointers/status/counts and cumulative course status. Fix stale ancestor descriptions of folder3 as “in review” to approved/integrated; its accepted leaf/teaching stays untouched. At this baseline 3/6 folders are integrated and639main/639notes/1440min exist. Folder4 is in work, not approved; later folders remain planned.

Do not modify accepted folders1–3 (including leaves, notes, checks and F09), any archive, exam/, overleaf/, canonical notes/, reference/, shared scripts/, parent logs, unrelated root material or folders5–6. Parent branch remains at B throughout this child build. Copy only this child's reviewer records into its tracked log. No PR, parent integration, rebase/squash/force push, deletion, main update or merge.

| Baseline source at B | Page/title landmarks | Selection / adaptation |
|---|---|---|
| backup/02-generative/llm.html, under courses/privacy/lectures/ | pp5–14 tokens/chain rule;17 embeddings;23 causal context;31–32 logits/generation;35 objective;40PPL;49–51SFT;69–77sampling | P1 context-first background, no transformer/RLHF/diffusion derivations |
| backup/03-memorization/memorization-llm.html + note | pp10–26 canaries/rank/exposure;95–98 probabilistic measurement | P1 fixed candidate/score/tie conventions; published2025 measurement; no exposurep-value or extractionefficiency claims |
| backup/06-watermark/watermark.html + note | pp13–23 probability promotion/detection; pp116–117 SynthID context (advanced details cut) | P3 elementary mechanism/toy null only; primary E08/E11 controls facts |
| backup/04-mia/mia5-llm.html + note | pp7–9 threat/access/confounds;23–25 loss;35–36 reference;49–53 Min-K;65 Duan | P5 loss plus Min-K only; reference-estimator section not adopted, LiRA recalled conceptually; matched controls |
| courses/trustworthy-ai/lec04-memorization.html; lec11-synthetic-media.html | concept/background pacing and study-context examples | adapt presentation only, not their breadth/theory mode |
| courses/privacy/exam/final26.tex / final26.pdf | Q2TeX132–202, PDF/printedp5 | P2 selected(a), equal-variance(b),(c); Gaussian-score limitation |
| courses/privacy/exam/hw4.tex | Q2TeX95–153; Q3TeX156–231 | P4(a–b) corrected complement ceiling; P6(a–c) marginal averaging clarified; originals unchanged |

New IDs restart S01 per deck; qualify by filename. Draft first, then add all main/article IDs in a separate ID-only commit. Later splits preserve IDs and add suffixes. Source-page/title→newID/page mapping and omitted material go in work-r1. Counts below are targets, not caps; split to preserve one idea per page, canonical type and rhythm. Necessary splits divide the same minutes rather than adding teaching time.

## Request coverage
| Comments | Interpretation / baseline | New slide IDs / packages |
|---|---|---|
| C01–C03,C07 | approved selected rigorous theory and main proofs, not broader survey | P1/P3/P5 all; their proof/example blocks |
| C04–C05 | actual historical problems may follow earlier weeks | P2/P4/P6 all; originaltask→solution→qualification |
| C06,C10 | trim less essential material; no diffusion | E18 exclusions, allpairs |
| C08,C13 | practical context, training/scoring/sampling before applications | P1background, P3interface, P5experiment/score |
| C09 | archive already accepted | preserve backup unchanged |
| C11,C18 | implement approved W9–W11 and refresh truthful course map | all, P7 |
| C12,C14 | more stepwise/exhibit-led slides, no dense black-text wall | everyrow, notes and render checks |
| C15 | preserveLiRA prerequisite, no standalone calibration | P2recall, P5localLiRArecall and evaluation controls |
| C16 | W10 watermark earlier with basic quantitative questions | P3probability/count/length worked questions |
| C17 | W14 recent agent/swarm issues retained, not built here | P7map only; folders5–6held |
| C19–C20 | commit/review/closeout/integrate folder4 before folder5 | all, parentv3 gate |
| C21–C22 | actuallimit checkpoint/+5h, reporteachnewcommit forSlack | job/work reports, parentv3 protocol |

## Common slide / note contract
**Must:** every row's point, required content/exhibit, qualifiers, source IDs and acceptance check. **Prefer:** proposed title and component. **Slides decides:** compliant layout, meaningful splits and secondary wording. Before each semicolon is the proposed title; after it is the point/exhibit requirement. A generic title needs a visible point line. One content page, one idea/exhibit; proof math is an exhibit. Do not replace figure pages with bullets or turn algebra into prose. Four-or-more-step proofs have setup→outline→one-step pages→labelled chain recap; shorter proofs do not need duplicate ceremonies. Each deck has only one global closing recap. Structural titles/dividers/contents must agree.

Component abbreviations are vocabulary only: Title=title-slide,TOC=toc-list,Sec=section-slide,M=math-block,C=card,D=diagram-flow,Fig=figure,End=end-slide. DESIGN_SYSTEM rules prevail: no type reduction, prose-spacing compression, over-budget tables or equation walls. Necessary qualifiers remain on main, not trimmed for density. Question pages have explicit answers on main, sometimes after a timed attempt. No “next week/as we saw/see Lecture…” prose; recall prerequisites self-containedly.

Each row has one matched-ID note article, same title/order, Message→Explanation→Details/sources, with the row's teaching time. Expand context, algebra, transitions and exact source location; don't leave the lecturer to reconstruct a proof/paper. Every layer agrees with the slide. Historical notes preserve the selected original wording, disclose the correction/adaptation, give complete solutions and likely mistakes. No excluded unit hidden in notes. Notes must render without horizontal overflow at normal and narrow reading widths under DS§9.

Paper figures use original captures with precise venue/year/Figure citation and disclosed crops, axes, direction of comparison and encoding key. Do not invent empirical data. The Duan Table1 selection becomes bars with exact selected cells and a visible selection label, not a purported full ranking. Generated plots/toys are explicitly labelled and their inputs/regeneration path recorded. See evidence E06/E11/E15/E17. No unresolved figure/data placeholders at handoff.

## Mathematical and scope guardrails
1. Separate natural-log NLL from base2 exposure; mean/sum/conditional suffix/full-record scores use stated spans and tokenizers. No tokenizer/template invariance claim. Unknown tokenizer/API behavior is not guessed.
2. Canary rank uses the explicit fixed tie-break within a finite known candidate space. Budget equivalence counts ordered entries after scoring, not model queries/runtime. Exposure is neither a p-value nor membership probability. Do not reproduce sensitive canaries or extraction procedures.
3. Probabilistic measurement fixes model/prefix/target/decoder and independent draws. Greedy and stochastic probabilities are different experiments. Hayes empirical figure estimates a one-draw probability then converts to repeated-draw probability; do not invent independent batches or band confidence levels.
4. Watermark notation: green-list fractionγ, base massg, logit biasη>0, multiplierb=e^η; avoid ambiguous reuse of token nameb by displaying tokens as A/B/C/D if clearer. Promotion qG>g for0<g<1 need not meanqG>γ. Independent toy null is an explicit assumption, not a theorem about context-dependent keyed text. No cryptographic/security/hardness/robustness/removal content.
5. A z-score has exact toy-null mean0/variance1, not exact normality. The normal tail is approximate; binomial tail for C≥65 is exact under the toy model. Length result concerns expected z under a separate iidalternative, not a universal power law. Detection does not prove truth/membership/ownership/DP or prove humanity when negative.
6. Membership uses IN1/OUT0,FPRx,TPRy,signedJ=y−x; higher-IN score convention for loss/Min-K is explicit. Min-K is the sole LLM score extension; the reference contrast in source evidenceE13 is not adopted. LiRA is recalled locally, not rebuilt forLLMs. Fit/select/evaluate are distinct. No empirical zeroFPR→population zeroFPR claim or failedattack→privacycertificate.
7. Historical Gaussian problem is an idealized unbounded score law, not exact raw nonnegativeNLL or boundedloss. Positive SDs,τ>0,μin<μout andα∈(0,1) visible where used. Unequal-variance region taxonomy is excluded.
8. HW4Q2 complement inequality points upward as an upper ceiling; derive the bound algebraically without dividing bya−1. Forε0 both ceiling lines coincide (anyδ); do not claim a unique optimizer. HW4Q2(c) remains omitted. Fixed-mechanism attainability not implied by ceiling geometry.
9. HW4Q3 is explicitly averaged over random training datasets/training coins before assuming continuous marginal densities. A fixed finite empirical member law is not continuous. BoundBpositive, Δ≥0; fresh population draw can coincide with a training value. The area argument permits signed h and uses continuity/compactness to attain its maximum. It lower-bounds best threshold leakage, not upper-bounds it. RawNLL/ Gaussian(d) outside scope.

## Time and target-count ledger

| Package | Main stem | Target main / articles | Minutes |
|---|---|---|---|
| P1 | w09-llm-memorization | 51 / 51 | 120 |
| P2 | w09-problems | 26 / 26 | 60 |
| P3 | w10-text-watermarking | 52 / 52 | 120 |
| P4 | w10-problems | 27 / 27 | 60 |
| P5 | w11-llm-membership | 50 / 50 | 120 |
| P6 | w11-problems | 30 / 30 | 60 |

Target total **236 main pages and 236 matched articles;540min**. Counts flexible, minutes fixed. Main lecture targets153; historical problems83.

# P1 — w09-llm-memorization.html

## A. Language-model background — 40min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S01 | LLM foundations and memorization; title frames what a model scores and what memorization measurements establish. | E01–E03 | Title;0.5 | Rigorous 120-minute lecture, accessible DL background. |
| S02 | From text to measured risk; contents: Language-model background / Likelihood and loss / Controlled canaries / Probabilistic measurement / Synthesis. | E01 | TOC;0.5 | Five matching section dividers. |
| S03 | Language-model background; section01 introduces the generation interface before privacy claims. | E02 | Sec;0.5 | No architecture detour. |
| S04 | Training and generation expose different surfaces; dataset→training→model→response diagram, with the known candidate text shown separately. | E02,E13 | D;3 | Training-data inference and output inspection are distinct questions. |
| S05 | Tokens are model inputs; synthetic text→token chips→IDs diagram, explicitly illustrative segmentation. | E02 | D;3 | Do not claim a real tokenizer uses the invented split. |
| S06 | Record boundaries define the question; one text span with prompt, scored suffix and stop boundary marked. | E02 | D;2.5 | Fix tokenizer and which positions count. |
| S07 | Next-token prediction is conditional; prefix→distribution over the next token, with vocabulary/sample distinguished. | E02 | D;4 | Explain conditioning on actual preceding tokens. |
| S08 | A language model maps context to logits; context→model→logit-vector schematic, no hidden architecture prerequisite. | E02 | D;3 | Logits are unrestricted scores, not probabilities. |
| S09 | Embeddings give tokens numerical representations; token ID→learned vector→model diagram. | E02 | D;2 | No dimensions, model-version counts or attention derivation. |
| S10 | Causal context excludes future tokens; simple sequence with visible prefix and unavailable future. | E02 | D;2 | Teacher-forced scoring still uses the real prefix, not future tokens. |
| S11 | Softmax normalizes logits; p(v)=exp(a_v)/sum_u exp(a_u), one normalized probability-bar exhibit. | E02 | M;3 | Define a_v, vocabulary and normalization; separate equation/readout if required. |
| S12 | Sampling makes the next token concrete; distribution→draw→append→new prefix loop. | E02 | D;3 | Greedy choice versus stochastic draw; no equivalence claim. |
| S13 | Pretraining fits many next-token predictions; corpus→prefix/target pairs→loss→parameter update diagram. | E02 | D;5 | Explain the learning objective verbally; no optimizer derivation. |
| S14 | Supervised fine-tuning changes the training examples; prompt/response pair with response scoring mask. | E02 | D;4 | SFT spelled out, masking is the classroom setup, not every implementation. |
| S15 | Supplied context is not a training update; compare parameter update and inference-only context routes. | E02 | D;4 | Retrieved or user-provided text in context does not itself establish training membership. |

## B. Likelihood and loss — 20min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S16 | Likelihood and loss; section02 links conditional predictions to one sequence score. | E02 | Sec;0.5 | Distinguish scoring from sampling. |
| S17 | A sequence accumulates conditional probabilities; three linked conditional branches motivate a product. | E02 | D;2.5 | Each factor conditions on the preceding actual tokens. |
| S18 | The chain rule defines sequence likelihood; p(x1:T)=product_t p(xt given x<t), fixed start convention. | E02 | M;3 | Positive scored probabilities for finite logarithms; note zero-probability limit. |
| S19 | The product follows by repeated conditioning; two-stage expansion followed by the T-factor pattern. | E02 | M;3 | Complete elementary proof in notes, no multi-line wall. |
| S20 | Negative logs turn products into losses; Lsum=−sum_t log p(xt given x<t). | E02 | M;3 | Natural logarithms; target-token probability, not maximum next-token probability. |
| S21 | Mean loss controls the length convention; Lmean=Lsum/T for T scored tokens. | E02 | M;2 | A changed span or tokenizer changes the statistic. |
| S22 | Perplexity is an exponential scale; PPL=exp(Lmean), with monotonic score direction. | E02 | M;2 | Lower is better prediction on this scored text, not proof of membership. |
| S23 | Three probabilities give PPL about 2.52; toy(.5,.25,.5)→joint1/16→meanNLL .9242→PPL2.5198 in successive reveals. | E02 | M;3 | Same synthetic example throughout; split rather than cram four displays. |
| S24 | Low loss alone is ambiguous; short generic text and a synthetic specialized phrase illustrate different baseline difficulty. | E02,E13 | C;1 | No empirical membership conclusion from the example. |

## C. Controlled canaries — 30min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S25 | Controlled canaries; section03 measures a deliberately specified candidate space. | E03 | Sec;0.5 | Synthetic public strings only. |
| S26 | A canary makes insertion known; controlled training comparison with one synthetic canary inserted or withheld. | E03 | D;3 | Show experimental manipulation, not an asserted measured effect. |
| S27 | A template defines the candidate space; fixed public template and 16 labelled candidate codes. | E03,E04 | D;3 | Compact visual grid, no 16-row table; same tokenizer/scoring span. |
| S28 | Candidate scores must be comparable; all candidates pass through the same fixed scorer and convention. | E03 | D;2 | Specify total or mean loss consistently; no invariance to template changes. |
| S29 | Rank is an ordered position; score-sort diagram with rank1 at lowest loss. | E03,E04 | D;3 | Unique rank1…N requires the declared tie rule. |
| S30 | Equal scores need a fixed tie rule; two equal-scored candidates shown in predetermined code order. | E03,E04 | C;2 | Label classroom adaptation, independent of insertion labels. |
| S31 | Exposure measures log-rank concentration; E=log2N−log2r, endpoints0 and log2N. | E03,E04 | M;3 | Bits here versus nats for NLL; not a membership probability. |
| S32 | Rank 2 of 16 gives 3 bits; highlight position2 in the synthetic ordered grid and calculate E3. | E04 | M;2.5 | Label illustrative; no real secret or trained-model result. |
| S33 | Monotone score changes preserve this order; same list before/after a strictly increasing loss transform. | E04 | D;1.5 | Within fixed candidates only; not tokenizer/template invariance. |
| S34 | A list budget becomes an exposure threshold; theorem r≤K iff E≥log2(N/K),1≤K≤N. | E04 | C;3 | Budget counts entries after scores exist, not inference queries or runtime. |
| S35 | Taking logarithms proves the threshold relation; r≤K→N/r≥N/K→log2 comparison, with converse by monotonicity. | E04 | M;3 | All positive quantities; K4,N16 gives threshold2bits. |
| S36 | A high rank score is not a universal privacy verdict; measurement scope card ties result to candidate space, scoring and controls. | E03,E04 | C;3.5 | Explicitly not a p-value, automatic extraction guarantee or model-wide safety certificate. |

## D. Probabilistic measurement — 20min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S37 | Probabilistic measurement; section04 asks what changes when decoding is stochastic. | E05 | Sec;0.5 | One published 2025 study only. |
| S38 | Fix the prefix and target suffix; synthetic known-prefix/known-suffix diagram defines an exact-match measurement. | E05 | D;3 | This is controlled evaluation, not an operational extraction workflow. |
| S39 | Greedy failure does not settle stochastic risk; deterministic greedy path beside a stochastic response distribution. | E05 | D;2.5 | Never say greedy is stochastic q1; decoder is part of the experiment. |
| S40 | One draw has a specified match probability; q for this suffix under fixed model/prefix/decoder, m independent repetitions. | E05 | M;3 | Independence and fixed setup visible on main. |
| S41 | No-match probabilities multiply; (1−q)^m then success1−(1−q)^m. | E05,E06 | M;3 | Complement event proof, not query optimization. |
| S42 | One percent can accumulate across repeats; toy q.01 gives .01 at m1 and .634 at m100. | E06 | Fig;2 | Bar comparison with probability axis; illustration not paper data. |
| S43 | Hayes tests the probability calculation; setup card: Pythia6.9B,250 Pile/Wikipedia examples,1000 samples per example. | E05,E06 | D;2.5 | Explain estimated single-draw rate converted to repeated-draw probability; no claim of1000 independent batches. |
| S44 | Estimated and theoretical probabilities agree in this setup; original Hayes Figure2, axes/key and diagonal agreement. | E05,E06 | Fig;2.5 | Published NAACL2025 attribution; do not label unverified band as95%CI. |
| S45 | The measurement remains conditional; model, prefix, target and decoder define single-draw q; m defines the repetition budget. | E05,E20 | C;1 | With q fixed, changing only m changes 1−(1−q)^m, not q. No all-prompts or current-deployment claim. |

## E. Synthesis — 10min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S46 | Synthesis; section05 separates prediction, rank and sampled disclosure. | E02–E06 | Sec;0.5 | No new method. |
| S47 | Three measurements answer different questions; compact three-node map: likelihood / candidate rank / repeated exact match. | E02–E06 | D;3 | Not three interchangeable memorization probabilities. |
| S48 | A defensible comparison fixes its experiment; checklist diagram model+tokenizer+span+candidate space+decoder as relevant. | E02–E06 | D;3 | One exhibit, short labels, details in notes. |
| S49 | Does high exposure prove training membership? No; answer card with known candidate-space rank versus matched insertion evidence. | E03,E04,E20 | C;2 | Exposure locates the code in the fixed ranking; it does not measure a rise without a baseline comparison. Explicit answer on main. |
| S50 | From token scores to scoped evidence; single closing summary chain, with control assumptions attached. | E02–E06,E20 | M;1 | Total loss in nats, mean per-token loss in nats/token, perplexity dimensionless; rank ordinal, exposure in bits. Only one global recap. |
| S51 | Questions; closer. | E01 | End;0.5 | Notes total exactly120min. |

# P2 — w09-problems.html

## A. Gaussian likelihood ratio — 20min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S01 | Gaussian score tests; title identifies Final2026 Q2(a), equal-variance(b), and(c). | E07 | Title;0.5 | Historical60-minute session; originalPDFp5. |
| S02 | Density, threshold, ROC; contents: Gaussian likelihood ratio / Equal-variance boundary / ROC and interpretation. | E07 | TOC;0.5 | Three matching dividers. |
| S03 | Gaussian likelihood ratio; section01 states the historical model. | E07 | Sec;0.5 | Gaussian is an idealized score model. |
| S04 | The two worlds specify the score laws; original Q2 setup, means and positive standard deviations. | E07 | C;3 | Do not assert nonnegative loss has an exact Gaussian law. |
| S05 | Part (a): subtract the log densities; selected prompt plus reminder of Gaussian log-density. | E07 | M;2 | Task source and notation clear. |
| S06 | Attempt the log-ratio derivation; timed prompt focusing on quadratic and normalization terms. | E07 | C;5 | Answer follows on main; notes include full solution. |
| S07 | The quadratic terms keep opposite signs; logfIN−logfOUT yields the two squared-distance terms. | E07 | M;3 | OUT squared distance positive, IN negative. |
| S08 | The normalizers give a log scale ratio; combine to ln(σout/σin), then full logΛ formula. | E07 | M;3 | Standard deviations, not variances, inside this log. |
| S09 | The likelihood ratio is model-specific evidence; identify what the fitted Gaussian approximation would still need. | E07 | C;2.5 | No optimality guarantee for a misspecified fitted model. |

## B. Equal-variance boundary — 20min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S10 | Equal-variance boundary; section02 omits the unequal-variance region taxonomy. | E07 | Sec;0.5 | Omission visible in source selection. |
| S11 | Part (b): solve a one-sided boundary; σin=σout=σ>0, μin<μout andτ>0. | E07 | C;2.5 | All premises visible before division. |
| S12 | Attempt the cancellation; identify the squared terms that disappear and the sign of the slope. | E07 | C;5 | Independent student work time. |
| S13 | Equal variances cancel the quadratic term; expand the difference of squares in one proof step. | E07 | M;3 | Retain the factor2 correctly. |
| S14 | The log ratio decreases with the score; d=μout−μin>0, logΛ=d(mid−ℓ)/σ². | E07 | M;3 | Smaller loss-like score favorsIN for this mean ordering. |
| S15 | Solving gives the cutoff; c=mid−σ²lnτ/d and decisionℓ<c. | E07 | M;3 | Direction correct when dividing by−d. |
| S16 | A null boundary permits either strict convention; Gaussian point mass0 explains why ℓ≤c has the same rates. | E07 | C;1.5 | Equality is not identical pointwise decision. |
| S17 | At τ1 the cutoff is the midpoint; toy means3,5 gives c4, one score-axis diagram. | E07 | D;1.5 | New numerical illustration, not original exam data. |

## C. ROC and interpretation — 20min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S18 | ROC and interpretation; section03 fixes false-positive rate before computing power. | E07 | Sec;0.5 | DefineROC and Φ locally. |
| S19 | Part (c): express power at a chosen FPR; target α∈(0,1) and equal-variance premises. | E07 | C;2 | Do not equate α with posterior error probability. |
| S20 | Attempt the quantile substitution; solve FPR(c)=α, then substitute intoTPR(c). | E07 | C;5 | Student work precedes solution. |
| S21 | The OUT quantile selects the cutoff; α=Φ((c−μout)/σ) gives c=μout+σΦ⁻¹(α). | E07 | M;3 | Φ strictly increasing; endpoints excluded. |
| S22 | The IN law supplies the ROC; TPR=Φ(Φ⁻¹(α)+(μout−μin)/σ). | E07 | M;3 | Explain standardized separation, not a universalLLM curve. |
| S23 | Low FPR can still yield nonzero power; toyα.001,means3/5,σ1 gives c1.9098,TPR.1378. | E07 | Fig;3 | Clearly theoreticalROC marker, not measured attack performance. |
| S24 | A Gaussian assumption is not a privacy certificate; comparison card model law versus validation evidence. | E07 | C;1.5 | No bounded-loss theorem mixed into Gaussian setting. |
| S25 | Density ratio to operating point; single closing chain logΛ→cutoff→FPR quantile→TPR. | E07 | M;1.5 | Recap not duplicate table. |
| S26 | Questions; closer. | E01,E07 | End;0.5 | Exactly60min including attempts. |

# P3 — w10-text-watermarking.html

## A. Origin and motivation — 15min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S01 | Text watermarking: mechanism and detection; title asks what statistical origin evidence can mean. | E01,E08 | Title;0.5 | Rigorous120min, elementary probability and LLM interface recalled. |
| S02 | Promotion, counting, interpretation; contents: Origin and motivation / Probability promotion / Toy-null detection / Worked questions / SynthID context / Synthesis. | E01 | TOC;0.5 | Six dividers. |
| S03 | Origin and motivation; section01 distinguishes origin from truth or training membership. | E08,E11 | Sec;0.5 | No broad detection catalogue. |
| S04 | A watermark is inserted during generation; generator→modified sampling→text→detector diagram. | E08,E11 | D;4 | Deliberately inserted signal versus post-hoc stylistic guess. |
| S05 | Origin is a different target than membership; synthetic text with separate generated-by and trained-on questions. | E11,E13 | C;4 | Neither answer implies truth, ownership orDP. |
| S06 | Recall the sampling interface; fixed context→base probabilities→draw, where a sampling change can enter. | E02,E08 | D;5.5 | Explain logits and normalized probabilities before the mechanism. |

## B. Probability promotion — 30min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S07 | Probability promotion; section02 increases a selected set's mass without changing training. | E08 | Sec;0.5 | List assignment remains an abstract shared rule. |
| S08 | A green list selects token identities; vocabulary split intoG and complement, γ=card(G)/card(V). | E08 | D;3 | Fraction of identities is not probability mass. |
| S09 | The green mass depends on the model; g=ΣG p(v), same split with nonuniform probability bars. | E08,E09 | Fig;2.5 | γ.5 andg.4 in the supplied four-token example. |
| S10 | A positive logit boost favors green tokens; addη>0 only onG, then normalize. | E08 | M;2.5 | η is watermark bias, not DPδ; no key/PRF construction. |
| S11 | Exponentiation multiplies selected weights; b=e^η and unnormalized weight bp(v) onG,p(v) outside. | E08 | M;2.5 | This is functional algebra, not a security proof. |
| S12 | The normalizer includes both groups; Z=bg+(1−g)=1+(b−1)g. | E08 | M;3 | No assumption g=γ. |
| S13 | Dividing yields the promoted mass; qG=bg/[1+(b−1)g]. | E08 | M;3 | The probability of a green draw after normalization. |
| S14 | Promotion is strict for interior mass; qG−g=(b−1)g(1−g)/Z>0 for0<g<1. | E08 | M;3 | Show η>0 and endpointsseparately; not necessarilyqG>γ. |
| S15 | The endpoint cases cannot move mass; g0 stays0,g1 stays1, two short endpoint examples. | E08 | M;1.5 | No false strict inequality at endpoints. |
| S16 | Four tokens separate size from mass; p(.4,.3,.2,.1),G={b,d},γ.5,g.4 in one bar display. | E09 | Fig;2.5 | Fixed synthetic input, labels unambiguous despite tokenb versus boostb. |
| S17 | A doubled green weight gives Z1.4; ηln2, weighted groups.8 and.6. | E09 | M;2 | Keep unnormalized massdistinct from final probability. |
| S18 | The final distribution sums to one; bars(2/7,3/7,1/7,1/7), green total4/7. | E09 | Fig;2.5 | Cite illustrative calculation and compare to base.4, not automaticγ. |
| S19 | A single-step result is not a text-level guarantee; diagram separates per-context p/G from a whole sequence. | E08–E10 | C;1.5 | Real probabilities/green sets may change with context. |

## C. Toy-null detection — 30min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S20 | Toy-null detection; section03 makes its independence assumption explicit. | E10 | Sec;0.5 | Model first, significance second. |
| S21 | A detector counts green hits; text positions→indicatorsYt→countC, with the matching list rule supplied. | E08,E10 | D;2.5 | Not a claim that all generators share this watermark. |
| S22 | The toy null is iid Bernoulli; Yt iidBernoulli(γ), n≥1,0<γ<1; C=sumYt. | E10 | C;3 | Premise visible; real-text independence not asserted. |
| S23 | A sum of Bernoulli variables is binomial; C~Bin(n,γ), probability-mass sketch. | E10 | M;2 | Independentidenticalparameters required. |
| S24 | Linearity gives the expected green count; E[C]=ΣE[Yt]=nγ. | E10 | M;2.5 | Linearity itself does not need independence. |
| S25 | Independence removes covariance terms; Var(C)=ΣVar(Yt)=nγ(1−γ). | E10 | M;3 | State where independence enters. |
| S26 | The z-score measures excess in null SDs; z=(C−nγ)/sqrt(nγ(1−γ)). | E10 | M;2.5 | Under toy null mean0,var1, not exact normality. |
| S27 | A threshold turns a score into a test; reject for z≥z0, with FPR defined underH0. | E10 | D;2 | Threshold/convention fixed before evaluation. |
| S28 | Sixty-five green hits give z3; n100,γ.5,count65→mean50,SD5→z3. | E10 | M;2.5 | A new worked illustration, not empiricalFPR. |
| S29 | A normal tail is only an approximation; P(N(0,1)≥3)≈.00135 next to the approximate-tail label. | E10 | M;2 | No finite-n exactnormal claim or likelihood/posterior confusion. |
| S30 | The exact binomial tail is about .00176; sum from65 to100 under the declaredtoy null. | E10 | M;2.5 | DistinguishP(C≥65) fromP(C>65); notes/check exact value. |
| S31 | Real text may violate the toy premise; repeated context/dependent indicators illustrated without a removal attack. | E10 | D;2 | Do not claim distinct contexts automatically proveindependence. |
| S32 | Empirical null checks remain necessary; matched unwatermarked source/length/decoder→held-out false-positive estimate. | E10,E15 | D;2.5 | EmpiricalFPR is uncertain; not a security guarantee. |
| S33 | Count models and text evidence have different scope; short assumption→calculation→validation diagram. | E10 | C;0.5 | Local block recap, not another global summary. |

## D. Worked questions — 25min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S34 | Worked questions; section04 practices mechanism/count/length reasoning. | E09,E10 | Sec;0.5 | New lecture illustrations, not historical exam questions. |
| S35 | Question: what does a log3 boost do?; suppliedg=γ=.5,ηln3, ask for qG. | E09 | C;2 | Short attempt; answer on the following mainpage. |
| S36 | The promoted mass is three quarters; qG=3(.5)/[1+2(.5)]=.75. | E09 | M;2.5 | Separate countfractionγ frommassg even whenequalhere. |
| S37 | Question: what changes with text length?; iidalternativeYt~Bernoulli(q),q>γ, askE[z]. | E10 | C;2.5 | Statealternativeandfixedq, not arbitrary realtext. |
| S38 | Expectation yields a square-root trend; E[z]=(q−γ)sqrt[n/(γ(1−γ))]. | E10 | M;4 | SubstituteE[C]=nq; notdeterministicz orFPR formula. |
| S39 | Four times the length doubles expected z; γ.5,q.75,n25→2.5,n100→5. | E09,E10 | Fig;3 | Two theoreticalbars, not observedmodelmeasurements. |
| S40 | Question: does a positive detection certify truth? No; a detection at a prespecified threshold can be origin evidence under stated assumptions, not a factuality certificate. | E11,E20 | C;2.5 | Do not equate a merely positive numerical score with passing the detector. Explicit answer main; no watermark-removal content. |
| S41 | Question: is zero detection proof of human authorship? No; negative test with declaredlimitations. | E11 | C;2.5 | Sensitivity and setup limit interpretation; not operational evasion advice. |
| S42 | A threshold needs an error target; hypothetical applications with different false-positive consequences. | E10 | D;3 | Synthetic scenarios, not real-person attribution. |
| S43 | Basic questions can be asked without advanced theory; one short check matching mass/count/length answers to their full premises. | E09,E10,E20 | C;2.5 | Numerical answers require their numerical inputs: g=.5,b=3; n100,gamma.5,C65 under toy null; q.75,gamma.5 under separate iid alternative. General formulas are an alternative. No invented past-problem provenance. |

## E. SynthID context — 10min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S44 | SynthID context; section05 introduces the 2024 production-oriented study. | E11 | Sec;0.5 | Historical paper, not a current deployment report. |
| S45 | SynthID modifies the generation interface; original Fig1 generation crop, clearcontextandrolekey. | E11 | Fig;3.5 | Dathathri etal.,Nature2024; black-box seed/key functions, no cryptographic analysis. |
| S46 | Detection scores text without the generating LLM; original Fig1 detectioncrop withinputs→score→decision. | E11 | Fig;3 | Disclosecrop; detector stillneedsits specifiedconfiguration/key. |
| S47 | Deployment evaluation has several goals; quality / detectability / latency as separateaxes in an original comparison diagram. | E11 | D;3 | No unverifiedranking,numbers or tournamentproof. |

## F. Synthesis — 10min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S48 | Synthesis; section06 keeps the mechanism and evidence claims separate. | E08–E11 | Sec;0.5 | No new watermarkfamily. |
| S49 | Promotion is not privacy protection; generated-text marker versus record-level DP training, one contrast diagram. | E08,E11,E20 | D;3 | Label the DP-training example and its record adjacency/release scope; DP in general is not confined to training. Neither truth nor ownership follows automatically. |
| S50 | A defensible detector reports its assumptions; nullmodel,threshold,matched evaluation and uncertainty in one auditcard. | E10,E11 | C;3 | No unsupportedcalibrationproof. |
| S51 | From green mass to scoped evidence; one recap separates mechanism, statistic and reference distribution. | E08–E11,E20 | M;3 | Promotion describes the mechanism. Mean zero/variance one describe a separate unwatermarked iid toy null, not promoted text. Do not connect these as a single mathematical implication. |
| S52 | Questions; closer. | E01 | End;0.5 | Exactly120min. |

# P4 — w10-problems.html

## A. DP event bounds — 22min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S01 | DP limits on membership tests; title identifies HW4 Q2(a–b), omitting(c). | E12 | Title;0.5 | Historical60-minute hour; not a watermark-specificpastquestion. |
| S02 | Events, advantage, geometry; contents: DP event bounds / Combining the bounds / Geometry and checks. | E12 | TOC;0.5 | Three sections, answers remain on main. |
| S03 | DP event bounds; section01 fixes neighboring worlds. | E12 | Sec;0.5 | Different game from population-draw membership. |
| S04 | A test compares two fixed neighbors; D0,D1→M→decision, x=FPR,y=TPR. | E12 | D;3 | Membership labels0/1, mechanism randomness explicit. |
| S05 | Recall approximate DP; P(M(D)∈S)≤e^ε P(M(D′)∈S)+δ for both neighbor orders. | E12 | C;3 | ε≥0,0≤δ≤1; no newDP proof. |
| S06 | A randomized test is still post-processing; independent testcoin after release, same test in both worlds. | E12 | D;2 | Reuse existingpost-processing fact; no newintegralproofunit. |
| S07 | Part (a): choose events and directions; selected historical task for outcome1 and outcome0. | E12 | C;2 | State both desired inequalities without repairing source silently. |
| S08 | Attempt the event proof; label each event and ordered pair before substituting rates. | E12 | C;5 | Student work, then explicit solutions. |
| S09 | Outcome1 gives the first ceiling; orderedpair(D1,D0), y≤e^ε x+δ. | E12 | M;2.5 | Direction and worldlabels checked. |
| S10 | Outcome0 supplies the second ceiling; orderedpair(D0,D1),1−x≤e^ε(1−y)+δ. | E12 | M;3 | Complement event and reversedorder bothessential. |

## B. Combining the bounds — 26min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S11 | Combining the bounds; section02 controls signed advantage. | E12 | Sec;0.5 | Set a=e^ε≥1. |
| S12 | Advantage is a signed gap; J=y−x in the fixed-neighbor experiment. | E12 | M;2 | Not absoluteadvantage or posteriorprecision. |
| S13 | One ceiling gives the loose bound; J≤(a−1)x+δ≤a−1+δ. | E12 | M;3 | Usex≤1 anda−1≥0. |
| S14 | The complement ceiling still points upward; correct y≤1−a⁻¹(1−x−δ), with source-repair notice. | E12 | M;2 | Originalsolution inequality is wrong; note precise correction. |
| S15 | Part (b): combine rather than maximize separately; ask for J≤(a−1+2δ)/(a+1). | E12 | C;2 | Historical tighter-boundtask, no falsefixed-mechanism attainability. |
| S16 | Attempt a bound that also covers ε0; rewrite both inequalities in terms ofJ without dividing bya−1. | E12 | C;5 | Student workbeforethethreealgebra steps. |
| S17 | The first bound retains x; J≤(a−1)x+δ. | E12 | M;3 | Directsubstitutiony=x+J. |
| S18 | The second bound retains one minus x; aJ≤(a−1)(1−x)+δ. | E12 | M;3 | Correctexpansionandinequalitydirection. |
| S19 | Adding eliminates the operating point; (a+1)J≤a−1+2δ, then divide bypositivea+1. | E12 | M;3 | At mostone3-line block; no unnecessary4-stepproofceremony. |
| S20 | The zero-epsilon limit remains valid; a1 givesJ≤δ, and pureε=δ=0 givesJ≤0. | E12 | M;2.5 | No0/0 or uniqueintersectionclaimatdegeneracy. |

## C. Geometry and checks — 12min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S21 | Geometry and checks; section03 interprets the two necessary ceilings. | E12 | Sec;0.5 | Geometrycorroboratesproof, not a newtheorem. |
| S22 | Two ceilings bound the vertical gap; ROCaxes with the two upperlines anddiagonal, εln2,δ.1. | E12 | Fig;2.5 | For this nondegeneratetoyintersectionx.3,y.7; not a measuredROC. |
| S23 | The toy's largest allowed gap is .4; substitute a2,δ.1 into the closedform. | E12 | M;2 | Illustrativearithmetic, not sourcepart(c). |
| S24 | The loose numerical bound must be clipped;1.1 becomesatmost1, whilethe tighterboundis.4. | E12 | Fig;1.5 | Barswithsignedadvantageupperbounds, noclaim1.1isattainable. |
| S25 | Necessary bounds do not construct an attack; onecardseparates DPceilingfrom a fixedmodel's actualROC. | E12 | C;2 | No inferencefromfailedattacktoDPcertification. |
| S26 | Events yield two ceilings and one gap bound; single closing chain with outcomes1/0 and finalJ bound. | E12 | M;3 | Essentialassumptionsremainvisible; notesfullsolution. |
| S27 | Questions; closer. | E01 | End;0.5 | Exactly60min. |

# P5 — w11-llm-membership.html

## A. Membership setting — 20min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S01 | LLM membership inference and evaluation; title frames a candidate-record question, not personal-data retrieval. | E01,E13 | Title;0.5 | Rigorous120min; mechanisms andcontrols before evidence. |
| S02 | Setting, scores, tokens, controls; contents: Membership setting / Sequence-loss score / Token-level score / Matched evaluation / Synthesis. | E01 | TOC;0.5 | Five sections. |
| S03 | Membership setting; section01 defines the training event and observation. | E13 | Sec;0.5 | No attackcatalogue. |
| S04 | Membership refers to a specified training stage; pretraining andfine-tuningdatasets shown separately. | E02,E13 | D;3 | “In the prompt” is not the same event. |
| S05 | The unit can be a span or a record; syntheticdocumentwithselectedspan and exact-matchrule. | E13,E15 | D;3 | Fix recorddefinition before labellingIN/OUT. |
| S06 | The score interface limits the test; candidateprefix/tokenlogprobabilities→score→decision. | E13 | D;3 | Access to full token probabilities is an assumption; text-onlyAPIisnot automatically equivalent. |
| S07 | Membership and reproduction answer different questions; candidate-knownclassification versus known-prefix exact-matchmeasurement. | E05,E13 | D;3 | No implication that one determines the other. |
| S08 | Exact nonmembers may share language; syntheticnear-duplicate pair clarifies exactrecordversussemanticinformation. | E13,E15 | D;3 | Fresh populationdrawmay overlap; no categorical leakagesafetyclaim. |
| S09 | Recall the test rates; x=P0(INdecision),y=P1(INdecision),ROCcomparesy atfixedx. | E13,E15 | C;3.5 | Ratesare conditionalonworld,notposteriorprobabilities. |

## B. Sequence-loss score — 30min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S10 | Sequence-loss score; section02 fixes one reproducible record statistic. | E13,E19 | Sec;0.5 | No new reference-contrast method; Min-K is the sole extension. |
| S11 | Recall mean next-token loss; L(x)=−(1/T)sumlogp(xt given x<t),fixedscoredspan. | E02,E13 | M;3 | Trueprefix,fixedtokenizerandnormalization. |
| S12 | Score the supplied text, not a generated substitute; observedprefix/targettoken pairs with teacher-forced probabilities. | E02,E13 | D;2.5 | Explain scoring access without operational extraction. |
| S13 | Sequence loss adds position-level surprises; tokenNLLstrip accumulates into a total. | E02,E19 | M;3 | Suppliedsyntheticlosses,notanempiricalmodelresult. |
| S14 | Mean loss divides by the scored length; Lmean=Lsum/T, then higher-IN scoreS=−Lmean. | E13,E19 | M;3 | No posteriorprobability interpretation. |
| S15 | Equal per-token loss need not mean equal total; toyA(1,1),B(1,1,1,1) gives totals2and4. | E19 | Fig;3 | NLLbarslabelled,nats;recordsaretoyarraysnotactualtext. |
| S16 | Normalization gives both records score minus one; both means1,soS_A=S_B=−1. | E19 | M;3 | Doesnotproveequalprivacyriskorremovealllengthconfounding. |
| S17 | Scoring conventions are part of the experiment; prompt/suffix/EOSmaskdiagram for a declared record. | E02,E13 | D;2.5 | Notesstateexactpositions;no assumedAPI/tokenizerbehavior. |
| S18 | Low loss may reflect easy language; genericversusspecializedsynthetictextillustratesbaseline difficulty. | E13,E19 | D;2 | Noclaimedmembershiplabels. |
| S19 | Recall LiRA's same-record comparison; scorelawwhenincludedversusexcluded,notdifferentrecordlossesalone. | E13,E19 | D;2 | Localconceptualrecallonly;noLLMreference-trainingunitornewcontrastformula. |
| S20 | A threshold changes the decision, not the score; S−1 compared witht−.8versus−1.2 underdecisionS≥t. | E19 | M;3 | Rejectthenaccept;syntheticrulesillustration,notknownFPRortruth. |
| S21 | A loss score still needs matched evaluation; score→threshold→held-outworldrates diagram. | E13,E15,E19 | D;2.5 | No optimality claim or standalone calibration. |

## C. Token-level score — 25min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S22 | Token-level score; section03 examines one extension, Min-K% Prob. | E14 | Sec;0.5 | No methodzooorInfoRMIAunit. |
| S23 | A mean can hide unlikely tokens; fourtokenNLLbarstrip with one largetailvalue. | E14 | Fig;2.5 | Hypothesisforascore,notuniversaltrainingbehavior. |
| S24 | Min-K selects the least likely positions; sort bytokenprobability,selectfractionκ. | E14 | D;3 | EquivalentlargestNLL, notlargestprobability. |
| S25 | Finite sequences need a rounding rule; m=max(1,ceil(κT)), stablepositionties. | E14 | M;2 | Labelclassroomconvention;κ∈(0,1]. |
| S26 | Average the selected log probabilities; S_K=(1/m)sum_selected logp_t,largersupportsIN. | E14 | M;3 | Selectionusespositions; repeatedtokenidentitiescountseparately. |
| S27 | Two sequences can share mean loss 1; toyA(.2,.2,.2,3.4),B(1,1,1,1). | E14 | Fig;3 | NLLbars, not probabilities; eachsums4. |
| S28 | At κ.25 the tail scores differ; T4,m1 givesA−3.4,B−1. | E14 | M;3 | Correctsignandranking; no knownmembershiplabels. |
| S29 | The score focuses on difficult positions; sameexamplewithtailhighlightandmeancomparison. | E14 | D;2.5 | Explainsmechanism, not anextraempiricalclaim. |
| S30 | Rare language can produce the same signal; synthetictechnicalterm/domainshift example. | E14,E15 | C;3 | Tokenlikelihoodsneednotbeindependent; noallmembers-easytheorem. |
| S31 | A token score still needs matched controls; candidate→score→held-outtest diagram. | E14,E15 | D;2.5 | Scorechoiceandthresholdnotselectedonfinaltestset. |

## D. Matched evaluation — 35min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S32 | Matched evaluation; section04 separates membership signal from distribution differences. | E15 | Sec;0.5 | OnepublishedDuanstudy,notuniversalLLMclaim. |
| S33 | A source mismatch can mimic membership; syntheticlabel/domaincontingencydiagramwithnoidentitydata. | E15 | D;3 | Clearlyillustrativeconfound,notexperimentresult. |
| S34 | Match the data-generating context; source,time,length andtokenizationasdeclaredcomparisoncontrols. | E15 | D;3 | Matchinghelpsinterpretability,notproofallconfoundsremoved. |
| S35 | Near duplicates complicate exact labels; exactrecord membershipversussharedphrasingdiagram. | E15 | D;2.5 | Statewhatdeduplication/overlapdiagnosticmeasures. |
| S36 | Duan evaluates known-data pretrained models; setupcardPythia-DEDUP12B, Pile domains,LOSSandMin-K. | E15,E19 | C;3 | Selecteddomainsandmethods,notallmethodsorcurrentmodels. |
| S37 | Domain differences exceed the selected score differences; fourbarsWikipediaLOSS.516/Min-K.517andGitHubLOSS.678/Min-K.683 fromTable1. | E15,E19 | Fig;3 | Selectedcells, AUCscale0–1and.5line;higher aggregate discrimination,notper-recordcertainty. |
| S38 | AUC does not set a low-FPR operating point; ROCdiagramcontrastswholecurveareaandonechosenpoint. | E15 | D;2 | Theoreticalschematiclabel, no inventedempiricalcurve. |
| S39 | Temporal controls change the comparison; originalnonmembersversuslatertimeWikipedia cohortdiagram. | E15 | D;2.5 | Method/setupbeforeFigure4; noassertionallpreviousresultsinvalid. |
| S40 | Temporal shift changes the overlap distribution; originalDuanFigure4histogrampair. | E15 | Fig;3 | Horizontal%7-gramoverlap,verticalproportion;not“higherisbetter.” |
| S41 | The figure diagnoses a difference, not its only cause; evidence/interpretationcardwithpaper'scausalcaution. | E15 | C;2.5 | CannotconcludeallMIAperformanceissolelytemporalshift. |
| S42 | Separate choosing and evaluating the test; score selection→threshold selection→held-out measurement diagram. | E15,E21 | D;3 | AUC can select a scoring rule or kappa; an operating threshold is chosen using threshold-specific rates, not the fixed score’s AUC. Neither uses the final test set. No calibration theory unit. |
| S43 | Report uncertainty at low false-positive rates; finite OUT sample with observed false positives, population FPR distinct. | E15,E21 | C;3 | Zero observed errors does not prove population FPR zero. If using (1−x)^n, state a fixed test and iid OUT trials. No unsupported numeric confidence interval. |
| S44 | A failed attack is not a DP guarantee; score-specificevaluationversusall-neighbor/all-eventguarantee diagram. | E12,E15 | D;2 | Necessarylogicaldistinction,notnewtheorem. |
| S45 | A credible claim names its experiment; one model/version/data/stage/access/score/error-target auditcard. | E13–E15 | C;2 | Essentialscopefields, notesexpandwithoutblacktextwall. |

## E. Synthesis — 10min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S46 | Synthesis; section05 states what a membership score can support. | E13–E15 | Sec;0.5 | No newattack. |
| S47 | The same text can raise different privacy questions; membership,memorizationandorigin as distinct labeledarrows. | E03,E11,E13 | D;3 | No conflation with factualtruth. |
| S48 | Does a high score prove membership? No; matched-world evidence and errorcontrol stillmatter. | E13–E15 | C;3 | Explicit on-main answer. |
| S49 | Define the record, score it, test the controls; single closing pipeline with scopedconclusion. | E13–E15 | D;3 | Only one globalrecap. |
| S50 | Questions; closer. | E01 | End;0.5 | Exactly120min. |

# P6 — w11-problems.html

## A. The bounded-loss experiment — 15min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S01 | Generalization gap and threshold leakage; title identifies HW4 Q3(a–c). | E16 | Title;0.5 | Historical60-minutehour, Gaussian(d)omitted. |
| S02 | Experiment, area, threshold; contents: The bounded-loss experiment / The layer-cake identity / A leakage lower bound. | E16 | TOC;0.5 | Three matchingsections. |
| S03 | The bounded-loss experiment; section01declares the probabilityspacebeforeCDFs. | E16 | Sec;0.5 | Notfixed-neighborDP. |
| S04 | Average over training experiments; D~P^n,θ=A(D),memberuniformindexorfreshindependentpopulationdraw. | E16 | D;3 | Labelaveragingclarificationtohistoricalstatement; freshdrawmaycoincidewithtrainingvalue. |
| S05 | The two marginal laws carry the assumptions;0≤loss≤B,0<B<∞,continuousdensitieson[0,B],Δ≥0. | E16 | C;3 | A finitefixedD empiricalmemberCDFisnotcontinuous; do not hideadaptation. |
| S06 | Part (a): express threshold advantage; Aτ=1[loss≤τ],τ∈[0,B],F1,F0 definedbyworld. | E16 | M;2 | Originalselectedtaskwithclarifiedmarginalexperiment. |
| S07 | Attempt the rate calculation; identifywhichCDFisTPRandwhichisFPR. | E16 | C;3 | Briefstudentattempt. |
| S08 | The CDF difference is signed advantage; Jτ=F1(τ)−F0(τ),onone CDFgapdiagram. | E16 | M;2.5 | No absolutevalueoruniformnonnegativehassumption. |

## B. The layer-cake identity — 25min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S09 | The layer-cake identity; section02 converts expected loss to area. | E16 | Sec;0.5 | Densitycaseonly,existingcourse depth. |
| S10 | Part (b): prove the expectation identity; E[X]=∫0B(1−F_X(t))dt for thedeclaredboundedlaw. | E16 | C;2 | StatefiniteB/nonnegativeXbeforeintegration. |
| S11 | A height can be counted in horizontal layers; originaltriangle/layer diagramfor0≤t≤x≤B. | E16 | D;2 | Intuitionbeforeproof,axesclearlytandx. |
| S12 | Attempt the integral rearrangement; write x as anintegral,then reversethetriangleorder. | E16 | C;4 | Studentworktime,notecomplete solution. |
| S13 | Proof outline: turn height into tail area; targetidentityandstep labelsheight→triangle→swap→tail. | E16 | M;1 | Fourstepsjustifyoutlineandlocalrecap. |
| S14 | Write each height as an integral; x=∫0x1dt insideE[X]=∫0Bxf(x)dx. | E16 | M;2.5 | Samevariableconventionthroughproof. |
| S15 | The domain is a triangle; ∫0B∫0x f(x)dt dx,matchingthe shadedregion. | E16 | M;2.5 | Oneexhibit; diagramcanbe separateifmathtoo much. |
| S16 | Nonnegativity permits reversing order; ∫0B∫tB f(x)dx dt. | E16 | M;2.5 | Explicitjustification; nohiddenmeasuretheoryunit. |
| S17 | The inner integral is a survival probability; ∫tB f(x)dx=1−F_X(t),undercontinuousdensity. | E16 | M;2.5 | No off-by-endpointconfusion; finishidentity. |
| S18 | Proof recap: weighted heights become tail area; compactlabelledchainE[X]→triangleintegral→tailintegral. | E16 | M;2 | Splitifneeded,nodense4-lineequation. |
| S19 | Apply the identity to both worlds; Rpop−Rtrain=∫0B[(1−F0)−(1−F1)]dt. | E16 | M;2 | AveragedrisksandmarginalCDFsconsistent. |
| S20 | The signed CDF area equals the gap; Δ=∫0B(F1−F0)dt. | E16 | M;1.5 | Do notassumeh≥0everywhere; noabsolutearea. |

## C. A leakage lower bound — 20min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S21 | A leakage lower bound; section03 compares signedarea withmaximumheight. | E16 | Sec;0.5 | Directionofboundisthepoint. |
| S22 | Part (c): find an existence guarantee; someτ* hasJτ*≥Δ/B,notanupperbound. | E16 | C;2 | BpositiveandcontinuousCDFsretained. |
| S23 | Attempt the maximum argument; h=F1−F0, compare∫h withBmaxh. | E16 | C;3 | No assumptionheverywherepositive. |
| S24 | Continuity supplies an attained maximum; hcontinuousoncompact[0,B],takeτ*∈argmaxh. | E16 | M;2 | Justifyexistence,notmerelysupremum. |
| S25 | The rectangle bounds the signed area; Δ=∫h≤B h(τ*)→Jτ*≥Δ/B. | E16 | M;3 | Correctinequality; negativepartsdo notbreak it. |
| S26 | Two CDFs give a concrete bounded example; F1=2t−t²,F0=t² on[0,1],separateCDFplot. | E17 | Fig;2 | Validlaws,notclaimedtrainedLLMexperiment. |
| S27 | The example's best gap exceeds its average; h=2t(1−t),Δ1/3,max.5atτ.5. | E17 | Fig;2.5 | hplotandaverageheightline; momentsderivedinnotes/check. |
| S28 | Small average gap does not upper-bound leakage; Δ0makesthebounduninformative, notprivacyproof. | E16 | C;2 | RawNLLisunbounded; clippingchangesstatistic; keepqualifiersbrieforsplit. |
| S29 | The area argument gives a lower bound; singleclosingchainCDFgap→areaΔ→maxatleastΔ/B. | E16 | M;2.5 | Contrastwithfixed-neighborDPupperboundwithouttransferringgames. |
| S30 | Questions; closer. | E01 | End;0.5 | Exactly60min includingattempts. |

# P7 — shared integration and handoff
1. Register six main/note pairs in leaf OUTLINE before writing. After P1–P6 assemble, synchronize contents/dividers/titles, IDs, page ranges, timings and recap/closer. Source main counts and article counts from actual files; no stale targets reported as final counts.
2. Leaf outline gives section times/ranges/actual lines, named derivations, historical source selections/repairs, figure provenance, note pairing and what each check really verifies. Refresh only scoped ancestors; accepted folder3 status in ancestor maps becomes approved/integrated without editing its leaf. State incomplete course: folders1–3 integrated; folder4 built/in-review when handed off;5–6planned. Use actual cumulative counts, not “14weeks complete.”
3. Six folder-local checks: E02/E04/E06/P1; E07/P2; E09–E10/P3; E12/P4; E13–E15/E19/P5; E16–E17/P6. Verify all main/note IDs and ordering, all section/total times, and numerical claims. Boundary cases includerank endpoints/ties, η0limit orpositiveboost endpointsg0/1, finitebinomialtail, ε0/δ0, CDFendpoints/moments/max. For theoreticalplots, test plotted coordinates/data against formulas, not just disconnected printednumbers. If a script only emits coordinates or checks numericinputs, document that accurately; never claim automatic visualverification.
4. Run all six checks and existing lint/outline validation. Render/read every mainpage in round1; inspect representative long proof/math notes plus narrow-width overflow. Essentialfigure labels, margins, footers, math, title wraps and element budgets must be readable at final size. Subsequent revisions recheck changed pages/neighbors and every page affected by sharedstylechanges. No spacing shrink to cure overflow; split instead.
5. Create branch `2026-12-24-privacy-w09-w11` from exact B, copy the four reviewer records unchanged, then build/commit the folder. Return completed work-r1 with exact pushed report/content/ID SHAs, every new commit/purpose, package results, source→ID/page mappings, splits/omissions, scope/time deviations, source uncertainties and measured checks/render coverage. Do not announce an incomplete work report. Report IDs/counts/times honestly; flag any plan error rather than silently changing the argument.
6. At most three review rounds; only blockers trigger another. Child-log-only closeout after approval, then separate exact parent-integration authorization. No parent files refreshed during child build/closeout. No PR/merge/later-folder release. First-folder F09 remains deferred.
7. No actual limit detected. Only an actual Claude/Codex session/usage limit triggers safe checkpoint, UTC detection and +5hour resume per parentplan-v3. Ordinary tool errors are not a session limit. Report all new commits and actual limits to slides-review; slides-review handles Albert's brief Slack updates.
