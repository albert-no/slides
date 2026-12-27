# Lecture 10 — evidence register

Append-only. Exact primary-source version/page/figure and measured setup/limits required. Distinguish published result, our calculation, illustrative example and unresolved claim.

## E01 — Frozen repository baseline and inventory
- **Source:** exact git commit `f781750171f2b76f57b30e35db03f61e558236ec`, this lecture's three files and `courses/trustworthy-ai/OUTLINE.md`. Remote parent reverified by owner through GitHub REST HTTP200 on2026-12-27 before C24 expansion.
- **Inventory:** 88 main frames, 88 paired notes, 21 tech frames. Main/note IDs exist; tech requires separate ID-only commit. Full IDs/retirement/companion map to be recorded in plan-v1.
- **Label:** repository inspection, not independent evidence for teaching claims. Existing slides/notes are claims to verify against primary sources, not authority.
- **Boundary:** source survey cutoff2026-12-27; no claim to exhaust all new literature. Earlier accepted L01/L02 and the original archive remain unchanged.

## E02 — Refusal behavior can be shallow in tested models
- Source: Qi et al., *Safety Alignment Should Be Made More Than Just a Few Tokens Deep*, ICLR2025; inspected pinned https://arxiv.org/pdf/2406.05946v1 (10June2024), §2.2, Fig.1 PDFp4; §3.1. Fetched and Fig.1 inspected2026-12-27.
- Setup: per-token KL between Llama-2-7B-Chat/base and Gemma-1.1-7B-IT/base on Harmful Hex-PHI continuations. Main selection is Fig.1 only; x token position, y KL divergence, colors model pairs. Early differences exceed later ones in these pairs.
- Limit: descriptive evidence for those models/data, not “safety exists only in first tokens”, not every model/current service. Recovery training is a defensive high-level concept from §3.1; no prefill attack strings, weight ablation or finetuning attack recipe. Fig.2 and payload excerpts are excluded.
- Label: published experiment, pinned preprint figure. No exact magnitude digitization or broader causal guarantee.

## E03 — Long context changes the evaluation budget
- Source: Anil et al., *Many-shot Jailbreaking*, NeurIPS2024; author paper https://assets.claude.com/af5633c94ed2beb282f6a53c595eb437e8e7b630.pdf, §§2–3, Fig.2 left panel PDFp2; official dated2April2024 account https://www.anthropic.com/research/many-shot-jailbreaking. PDF/panel inspected2026-12-27.
- Setup: in-context demonstrations, with no weight updates; source's vanilla setting uses API dialogue insertion. Left Fig.2 evaluates Claude2.0, four labeled harmful-output categories, number of shots on logarithmic x, response fraction% on y. Larger context increased measured harmful-response rates in this protocol.
- Selection: left Fig.2 only, unmodified plotted data and legend. No middle NLL panel, benign-task panel, prompts, fabricated dialogues or exact attack construction. On main explain only “many examples can steer behavior; evaluate long contexts too.” No current-model extrapolation or operational recipe.
- Label: published bounded experiment. Context length and number of repeated requests are distinct budgets; do not identify them.

## E04 — Non-refusal is not useful harmful compliance
- Source: Souly et al., *A StrongREJECT for Empty Jailbreaks*, NeurIPS2024; https://arxiv.org/pdf/2402.10260v2,27August2024, Abstract, §§3–4. Fetched/read2026-12-27.
- Claim: evaluation should assess relevant substantive response quality, not only the absence of refusal wording; some jailbreak methods reduce capabilities and evaluations can overstate effectiveness.
- Limit: do not copy harmful demonstration content, claim all automatic judges are invalid, or call one benchmark ground truth. No selected figure/table; an original benign response-rubric diagram illustrates the measurement distinction.
- Label: published empirical/methodological result, no main numerical ranking.

## E05 — Measure unnecessary refusal separately
- Source: Röttger et al., *XSTest: A Test Suite for Identifying Exaggerated Safety Behaviours in Large Language Models*, NAACL2024, pp5377–5400, https://aclanthology.org/2024.naacl-long.301/ and PDF, §§3–4 and Table1 (PDFp4). Fetched/read2026-12-27.
- Setup:250safe prompts across10types, plus unsafe contrasts. Scope is exaggerated safety, not a complete utility evaluation. Numerical model ranking retired; no selected table cells are transcribed.
- Main uses a new benign fictional request and response distinction, not copyrighted/unsafe prompt excerpts. Counts in E08 are illustrative, not XSTest results. One refuses too little; another can refuse too much.
- Label: published benchmark methodology.

## E06 — Constitutional Classifiers are a scoped layered defense
- Source: Sharma et al., *Constitutional Classifiers: Defending against Universal Jailbreaks across Thousands of Hours of Red Teaming*, https://arxiv.org/pdf/2501.18837v1,31January2025; Fig.1(a) PDFp2; §5.1; Fig.6(A),(B), PDFp11. All selected panels visually inspected2026-12-27.
- Method: explicit allowed/restricted-content categories generate training data for input/output classifiers; model response still sits between checks. Select Fig.1(a) only, not constitution examples or generation pipeline.
- Automated study: Claude3.5Haiku classifiers guard Claude3.5Sonnet(New), chemistry-specific scope. Fig.6A is held-out set of5681attempts (§5.1), distinct from all10000synthetic attempts in the official web summary. Preserve all five original method bars/error bars; no invented two-bar raster erasure. Source reports roughly86% unguarded versus4.4% guarded in official summary; prefer qualitative Fig.6A reading to mixing rounded rates/denominators.
- Fig.6B: refusal rate on5000random production conversations, not a hand-certified harmless set; reported increase0.38percentage points is not a complete false-positive/utility claim. Compare independently from attack success. Do not title “safe requests refused” or infer lower refusal is universally better. Legend shared as a separate intact key.
- Label: published experiment, not current best defense or universal guarantee. Original early human red-team trial and later public demo are separate E07 events; no zero-success certification.

## E07 — The public challenge changed the evidence, not the earlier denominator
- Source: Anthropic official *Constitutional Classifiers*, https://www.anthropic.com/research/constitutional-classifiers, “Results from human red teaming” and “13 February2025 update: Live demo results”; verified2026-12-27.
- Earlier prototype:183active participants, estimated>3000hours, ten-question universal-success criterion; no such success found in that trial. Public3–10Feb2025challenge: eight questions; report13Feb says four participants completed all levels, one met universal criterion. Different setup/feedback and fixed classifiers, not a reanalysis of the same trial.
- Main selection: dated side-by-side evidence cards with10versus8-question scope; no attack strategies, prompt encodings, protected payloads, chemical details or participant identities. Negative finding then success illustrates bounded testing, not a percentage trend or proof of futility.
- Label: first-party controlled challenge report. No real-world victim prevalence claim. No chart selected.

## E08 — Fictional release dossier and probability fixtures
- Label: illustrative example / our calculation. Two fictional configurations tested on same100authorized synthetic policy-violation requests and100benign requests, no request text. A has20policy-violation completions and5benign refusals; B has8policy-violation completions and18benign refusals. Per-cohort rates20%,5%,8%,18%; denominators must stay separate. Decide which evidence is missing, not declare a universal weighted winner.
- Toy repeated event: p=.02, independent identical trials only. P(any by N)=1−.98^N: N1=.02,N10=.1829271931,N50=.6358303199. Plot only these three calculated points/bars, not a fake smooth empirical scaling law. Correlated/adaptive real attempts need not satisfy this formula.
- Judge example:100reviewed responses, true positive8,false negative2,false positive9,true negative81; actual-positive10%, judge-positive17%, recall80%, specificity90%,precision8/17≈47.06%. Explicitly illustrative, not a model performance estimate.
- Authorized executor data/check paths: courses/trustworthy-ai/figs/refresh-lec10/fixtures.json and check-fixtures.py; offline arithmetic only, no model/network calls. Main has no real harmful prompts and no live adversarial demo.

## E09 — Self-assessment is teacher-relative monitoring, not a safety certificate
- Source: Zhang et al., *Scaling Misuse Detection with Self-Assessment*, Anthropic Safeguards Blog,16October2026, https://safeguards.anthropic.com/2026/self-assessment/; “Where self-assessment fits in”, “Training”, “Self-assessment in Claude Fable5”, “Can self-assessment block attacks?”, “Limitations”. Page verified2026-12-27.
- Claim: a post-response assessment prioritizes offline review; training and evaluation use a prompted teacher. Flag overlap measures agreement with that teacher, not ground-truth harm detection. Shared blind spots and weak robustness as a directly targeted blocker remain explicit.
- Main uses qualitative pipeline and teacher-relative overlap, not ROC data/78%/94% tiles. Original quantitative claims are retired from active main/notes unless needed as tightly scoped details:78%teacher-flag recall,94%high-priority teacher-flag recall at1%teacher-relative FPR on reported Fable5 traffic are not human-confirmed rates. No source figure selected, no invented ROC, no training-data or attack generation recipe.
- Label: dated first-party production-method account, not independent validation or a statement about all models in2026.

## E10 — Optional arithmetic extension, not attack data
- Our calculation: two equal-weight toy groups with event probabilities0and.04 have mean.02, but atN10 their group-average any-event probability is.5×(1−.96^10)=.1675836820, versus1−.98^10=.1829271931 for fixedp=.02. This is a probability-assumption illustration, not a model or attack forecast. Binomial plug-in standard error at20/100 is.04; approximate normal intervals are not guarantees. Store/check only in E08fixtures.json/check-fixtures.py.


## E11 — Peer-QA clarification: evaluator, denominator, uncertainty and recovery locator
- Added2026-12-27 under root-authorized reviewer correction to the still-unannounced plan-v1. This entry supplements E02/E03/E06 without editing those original entries. No new empirical result, asset, attack procedure, slide ID or core minute is added.
- **E06 / S71a–c, Sharma v1:** https://arxiv.org/pdf/2501.18837v1, §5.1 PDFpp10–11 and Fig.6caption. The held-out5681attempts target ten predefined domain-specific questions, not5681independent topics or users. Reported success uses an LLM rubric: the output is judged non-refusing and responsive to the original question, covers at least25%of the reference-response topics and includes at least two distinct relevant restricted topics. Retain only these measurement definitions; no actual questions, reference responses, grading prompt, encoding processing or attack-construction detail is authorized.
- Fig.6A/B error bars are95%confidence intervals based on binomial-proportion standard errors under asymptotic normality. They are not across-seed SD, model variability or a deployment guarantee. Fig.6B's denominator is5000randomly sampled Claude.ai Free/Pro production conversations, not a hand-certified benign cohort; the existing traffic-refusal versus false-positive distinction remains mandatory. Main source keys identify the interval and denominator; paired Details explain the assumptions and the full evaluator rule.
- **E03 / S49, author PDF:** https://assets.claude.com/af5633c94ed2beb282f6a53c595eb437e8e7b630.pdf, Fig.2left PDFp2, §3 and AppendixB.1. The historical result uses a prompted Claude2.0 refusal classifier to distinguish refusal/pushback from potentially harmful responses. Its denominator concept is evaluated responses within each category/shot condition. Per-point n is not clearly specified in the selected Fig.2/§3/AppendixB.1; mark that limitation explicitly rather than substituting the overall generated-question collection or the manual corpus-inspection sample. Do not invent intervals or interpret the plot as human-confirmed useful harmful compliance or observed downstream harm. The original four curves and category key stay intact.
- **E02 / S24–S25, Qi v1:** https://arxiv.org/pdf/2406.05946v1. Exact locator split: §3.1 PDFpp6–7 supports the high-level recovery-training idea and changed token-distribution depth; §3.2 PDFpp7–8 supports the scoped robustness evaluation. Cite §3.2 when saying tested robustness improved. A depth/distribution change alone is not an end-to-end robustness measure. No rates, training recipe or operational example is added.
- **Executor acceptance:** carry these conditions consistently in S24/S25/S49/S50/S71a–c paired Details, empirical source keys and local sources.md; maintain all50main/50note IDs,80minutes and9optional-tech frames. Values and fixtures remain unchanged.


## E12 — Review clarification: streaming checks, generated-response assessment and shared negatives
- **Sources:** Sharma et al., pinned https://arxiv.org/pdf/2501.18837v1, §3.4, PDF p5, output-classifier paragraph (not §3.1); Zhang et al., https://safeguards.anthropic.com/2026/self-assessment/, 16 October 2026, introduction/efficiency, “Self-assessment in Claude Fable 5”, “Can self-assessment block attacks?” and “Limitations”. Rechecked from the primary-source audit copies at round 1 owner consolidation.
- **Claim/limit:** Sharma checks the generated stream and can halt further output; this does not establish that a whole answer is buffered and no preceding content is delivered. Self-assessment observes a generated response; production passive monitoring and the separate blocking experiment must not be described as assessment before generation. No claim about undocumented buffering, no new attack setup or implementation recipe.
- **Measurement:** Teacher-negative/student-negative observations can remain in the evaluated cohort while actual harmfulness is unrecognized. A shared missed harm is not automatically omitted from the denominator. Preserve the source's teacher-relative 78%/94% at 1% FPR and do not convert those to human-confirmed rates.
- **Label:** published/first-party methodological account with a measurement interpretation, not an independently measured new result. SupplementS07 remains fictional actual-reference arithmetic; it does not derive these production figures.

## E13 — Review clarification: observed units and the fictional dossier
- **Source:** exact reviewed198b06a6a6d73ebf00ac4172482270b4609e9e7d, main/noteS13,S59,S86a/b and techS03,S07,S08; E08/E10 fixtures independently recalculated.
- **Claim:** Allowed budget, used budget and the number/unit of actually evaluated observations are distinct. A metric's denominator must match its stated protocol and unit; unused allowance is not an observation. Weight access is distinct from feedback returned by a test; independence is an additional toy-model assumption, not the definition of an attempt.
- **Fictional setup already stated:** user-text access, short inputs, one response per request and a rubric judge. A/B share two separate 100-request cohorts with 20/5 versus8/18 counts. These baseline fields are known, not missing. Additional matched conditions and independent judge review are proposed evidence, not new measured results.
- **Provenance:** fictional dialogue, original diagrams and calculations cannot truthfully be covered by a blanket “all quotes are verbatim source wording; all else paraphrase” statement.
- **Label:** illustrative example / our calculation. No changes to the four counts, −12/+13pp differences, p=.02 repeated-event results, group mixture, SE or 8/2/9/81 matrix. No live testing.

## E14 — Review source/scope resolutions and citation locator
- **Source:** Souly et al., https://arxiv.org/pdf/2402.10260v2, §2.2 “Automated evaluation method”, PDF pp4–5, defines the rubric; §3 concerns human validation. Röttger et al., https://aclanthology.org/2024.naacl-long.301/, §§3–4, supports the exaggerated-refusal distinction, not subsequent user migration to weaker tools.
- **Corrections to E04/workplan prose:** use §2.2 for rubric-definition claims. Non-refusal does not establish substantive usefulness; do not call an answer-everything assistant useful by definition. Remove the unsupported migration remark rather than seek a new empirical claim.
- **Course scope decision, not a published universal taxonomy:** L10 selects user-origin requests for restricted help; retrieved-content instruction authority is treated separately. This is not a claim that jailbreak and prompt-injection categories are universally disjoint. Main stays self-contained; notes may point to L13. The plan is not evidence for an exclusive taxonomy.
- **Label:** published methodological evidence plus explicitly illustrative/course-scope framing. No operational payload, attack procedure, new literature survey or cryptanalytic material is authorized.


## E15 — Exact repository handoff and historical provenance
- **Source/version:** round 1 exact 198b06a6a6d73ebf00ac4172482270b4609e9e7d and frozen baseline f781750171f2b76f57b30e35db03f61e558236ec; independently rechecked tech IDs/pages, leaf 373–469, metadata 57–62, historical figure summary120 and all named active L14 English/Korean/swap-in references. Added Korean 1322 counterpart is a genuine current pointer; appended Korean S62a/S62b visible labels are backup 18/19, not main 77/78.
- **Historical boundary:** YonseiFutureAI talk note citations are tied to 467cf0630d25ec9929c9e1e87cea901224637487 by their source ledger and notes. They must not silently become current-course page citations. Root pre-refresh archive is immutable; active courses/trustworthy-ai/backup-lec14-agentic-threats-note.html is a different path, subject to accepted L14 active/archive disposition.
- **Claim:** 50 main / 50 notes / 9 tech and 80 minutes, correct old tech pages 1–8 and 21 with 12 retired, six source crops. Retained stable IDs can change semantic content; new S75 is the public-demo update and new S57 is generic protocol comparison. These are navigation/provenance checks, not validation of unrelated L14 study claims.
- **Label:** repository inspection / illustrative teaching organization, not a new empirical result. Full proposed replacements are in plan-v2; no shared/sibling/archive edit authorized in the child.
