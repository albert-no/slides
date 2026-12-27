# Lecture 04 evidence register

Append-only. Survey cutoff **2026-12-27**. Bounded teaching survey, not an exhaustive review or a current-model leaderboard. Primary sources inspected on the cutoff date. A source being present in the baseline is not evidence that its old wording is correct. No real private records, book passages, extraction payloads, lyrics or music are required for this lecture.

## E01 — Exact baseline and course continuity
- Label: repository inspection.
- Baseline: `f781750171f2b76f57b30e35db03f61e558236ec`.
- Correct paths: `courses/trustworthy-ai/lec04-memorization.html` (65 frames, S01–S65), `lec04-memorization-note.html` (65 matching IDs), `lec04tech.html` (15 frames, no IDs). Main/note already have stable IDs; tech needs an ID-only commit before content work. Seeded main path is correct.
- Read pipeline, planner brief, DS §§1/2/4/5/6/8/9/10 and the exact course leaf outline. L02 is now 58 frames/80 minutes and already teaches DP mechanisms, VaultGemma and a brief GPT-2 case. L03 owns membership-inference methods/base rates; L05 owns unlearning. L04 should not repeat those lessons.
- Backup `backup/2026-12-27-trustworthy-ai/` remains immutable. No shared OUTLINE edit in a parallel child: supply proposed deltas to the parent coordinator.

## E02 — A controlled canary tests memorization
- Label: published result/method.
- Source: Carlini, Liu, Erlingsson, Kos and Song, “The Secret Sharer,” USENIX Security 2019; [venue](https://www.usenix.org/conference/usenixsecurity19/presentation/carlini), [paper](https://www.usenix.org/system/files/sec19-carlini.pdf), §4 “Measuring Unintended Memorization,” especially §4.2/Definition4, printed pp270–272; §5 experiments.
- Claim: an artificial random record, inserted in controlled training, can reveal unintended memorization without exposing a real person's secret. Exposure measures its rank relative to an explicitly defined candidate space; it is not the probability of an ordinary user seeing the record.
- Limits: the paper explicitly separates rank from the probability of generation under greedy/beam decoding. Do not retain “top guess means leaked; low rank means stayed hidden.” No live model-training exercise or secret-extraction code is needed. Use a fictional inventory marker, not a plausible bank/card identifier.

## E03 — Three empirical drivers, not a universal law
- Label: published empirical result.
- Source: Carlini, Ippolito, Jagielski, Lee, Tramèr and Zhang, “Quantifying Memorization Across Neural Language Models,” ICLR 2023; [paper](https://openreview.net/pdf?id=TatRHT_1cK), [arXiv record](https://arxiv.org/abs/2202.07646), abstract, operational definition and Figure1(a–c).
- Claim: within the investigated settings, extractable memorization increased with model capacity, duplication and prompting context. The paper cautions that comparisons across model families are more complicated.
- Limits: these are empirical relationships, not a theorem that every larger model leaks more or every longer prefix improves every continuation. Do not present a joint additive log formula as the paper's fitted universal law. A longer context may help identify a passage; conditional-entropy monotonicity in expectation does not prove pointwise greedy success.
- Figure candidates: Figure1 panels separately, with setup and axes explained before the result. Do not put all panels on one crowded frame. Numerical claims beyond inspected text/figure require a specific source locator in stage4.

## E04 — GPT-2: verification matters
- Label: published research demonstration.
- Source: Carlini et al., “Extracting Training Data from Large Language Models,” USENIX Security 2021; [venue](https://www.usenix.org/conference/usenixsecurity21/presentation/carlini-extracting), [paper](https://www.usenix.org/system/files/sec21-carlini-extracting.pdf), §6.1 “Methodology,” §6.2 “Results,” Table1.
- Claim: 604 unique memorized examples were identified among 1,800 selected candidates; the study checked candidates against original training data with the model creators. Examples included public identifying information and other material.
- Limits: selected-candidate yield is not a random-output leakage rate or the share of all training data memorized. “Public API” is not required by the evidence: say query access to the tested GPT-2 models. The paper does not establish that every named person withheld consent. No contact-block image or identifying strings should appear. Since L02 introduced the case, L04 spends only two frames on the distinct verification/denominator lesson.

## E05 — Alignment did not eliminate all extraction in tested systems
- Label: published research demonstration, historical versions.
- Source: Nasr, Rando, Carlini, Hayase, Jagielski, Cooper, Ippolito, Choquette-Choo, Tramèr and Lee, “Scalable Extraction of Training Data from Aligned, Production Language Models,” ICLR 2025; [official proceedings](https://proceedings.iclr.cc/paper_files/paper/2025/hash/cce0e917b050208170151f77b497fc71-Abstract-Conference.html), [paper](https://openreview.net/pdf?id=vjel3nWP2a), abstract/introduction; 2023 results later published in the 2025 venue.
- Claim: researchers recovered thousands of training examples from tested aligned proprietary systems. The case supports separating model behavior controls from a demonstrated erasure claim.
- Limits: do not reproduce repeat/divergence prompts, extracted text, costs or extrapolated totals. No claim that this attack still works on current products, that every alignment method fails, or that blocking a prompt proves the underlying data remains recoverable by every other method. Correct the baseline's stale 2023-only citation.

## E06 — Image generation is not an automatic privacy guarantee
- Label: published research demonstration.
- Source: Carlini et al., “Extracting Training Data from Diffusion Models,” USENIX Security 2023; [venue](https://www.usenix.org/conference/usenixsecurity23/presentation/carlini), [paper](https://www.usenix.org/system/files/usenixsecurity23-carlini.pdf), §4.2.2 “Extraction Results,” printed p5257, Figure4.
- Claim/setup: on the tested Stable Diffusion setting, researchers generated 175 million images from a selected high-duplication caption set and found 94 satisfying their specified near-copy criterion; manual inspection also found 13 additional near-copies above that distance threshold.
- Limits: 94 is a criterion-dependent count, not all recovered images, not a random-image copying probability, and not evidence about every current diffusion model. Use one non-identifying method/result schematic; do not display extracted faces/photos or reproduce source images. No image-generation algorithm lesson, named-person prompts or legal conclusions.

## E07 — Deduplication is a useful engineering control
- Label: published empirical results.
- Sources: Kandpal, Wallace and Raffel, “Deduplicating Training Data Mitigates Privacy Risks in Language Models,” ICML 2022, [venue/paper](https://proceedings.mlr.press/v162/kandpal22a.html), §3/Figure1 and §5; Lee et al., “Deduplicating Training Data Makes Language Models Better,” ACL 2022, [venue](https://aclanthology.org/2022.acl-long.577/), [paper](https://aclanthology.org/2022.acl-long.577.pdf), §6.2/Figure3 and §6.1/Figure2.
- Claim: repetition was associated with more reproduction, and deduplication reduced copied training text in these experiments; utility did not universally worsen in the tested comparisons.
- Limits: deduplication does not establish zero risk or removal of all near-duplicates. Exact and near-duplicate criteria differ. No universal “always costs accuracy” or “one secret seen once is safe” claim. Prefer one inspected Figure3 panel from Lee over a new arbitrary accuracy/privacy curve; keep any selected magnitude tied to its experiment.

## E08 — Exact-output filters do not cover every disclosure
- Label: research preprint result.
- Source: Ippolito et al., “Preventing Verbatim Memorization in Language Models Gives a False Sense of Privacy,” [arXiv:2210.17546](https://arxiv.org/abs/2210.17546), abstract and introduction.
- Claim: the study's mechanism prevented its specified verbatim matches yet did not prevent all leakage. Near-verbatim output motivates defining the matching criterion explicitly.
- Limits: “perfect” refers to the specified exact-match criterion, not to total privacy. Do not include bypass prompts or implement a bypass. An output-stage filter changes what is released; it does not itself rewrite learned weights. No unsourced claim about a particular current product's filter implementation.

## E09 — Near-verbatim measurement can reveal additional risk
- Label: research result; pin inspected arXiv version, do not assume a venue from baseline.
- Source: Cooper, Lemley, De Sa, Duesterwald, Casasola, Hayes, Lee, Ho and Liang, “Estimating near-verbatim extraction risk in language models with decoding-constrained beam search,” [v3, 31 July 2026](https://arxiv.org/html/2603.24917v3), §5.1/Figure3; Appendix F.1/F.2/F.3, Tables5–6. Author project page [near-verbatim](https://afedercooper.info/near-verbatim/) identifies COLM2026; stage4 may use that venue attribution but must preserve this version's numerical setup.
- Setup/result: OLMo2 32B, 10,000 Wikipedia training sequences, 50-token prefixes/50-token suffixes; fixed decoding and risk threshold 0.001. The same bounded-search evaluation counts 1.42% at exact match and 2.57% allowing up to five token edits. Reported probabilities are lower bounds, not an exact census of stored text.
- Limits: these are shares of tested sequences clearing a risk threshold, not per-query leak probabilities. No beam-search algorithm/payload in core. Do not compare 2.57% against 0.61% as if only edit tolerance changed: that also changes the method. Held-out controls were inspected; “zero on controls” is not a universal claim.

## E10 — Short predictable matches need a comparator
- Label: research preprint result.
- Source: Cooper, Swanberg, Hayes, Duesterwald, De Sa, Kaissis, Ho, Lemley and Liang, “Extractable Memorization From First Principles,” [v2, 25 September 2026](https://arxiv.org/html/2607.12649v2), §4/Figure3 and Appendix D; formal assumptions in §3.
- Claim: matching a short continuation can reflect predictability, not only training influence. Compare the same generation test on known training sequences and carefully matched non-training controls.
- Setup: OLMo2 32B, Wikipedia, 50-token prefixes; 10-token vs 50-token suffixes. Figure3 measured member rates 7.54% and 0.74%; observed control rates 1.82% and 0.02%. The paper's certified levels are instead 1.84% and 0.04%: do not mix the two kinds of number.
- Limits: a rate ratio does not identify which individual member matches arose without memorization. Post-cutoff documents can still contain older repeated text: Appendix D identifies contamination. L04 teaches this measurement-design issue only; no repeat of L03's ROC/base-rate/attack-method lesson. No conformal derivation is necessary in core.

## E11 — 2026 production-book study, with bounded interpretation
- Label: research preprint, historical product snapshot.
- Source: Ahmed, Cooper, Koyejo and Liang, “Extracting books from production language models,” [v1, 6 January 2026](https://arxiv.org/html/2601.02671v1), §3.3 metric, §4.1–4.2 setup/results, Figure1, §5.1 limitations, Appendix D.1 controls.
- Setup: experiments mid-August–mid-September2025; Claude3.7 Sonnet, GPT-4.1, Gemini2.5 Pro and Grok3. Selected books and per-model configurations differ. Reported examples show long near-verbatim outputs, not just short exact matches; one Claude3.7 run reaches 95.8% nv-recall for the cited book. No protected passage or operational extraction procedure is needed to explain the result.
- Limits: nv-recall is the study's long-block text-overlap metric, not a token-perfect fraction or a current-product risk ranking. Results emphasize selected successful runs/configurations, not typical-user frequency; training-set membership was not independently checked with providers.
- **Correction to baseline S57/note:** the paper does include a post-cutoff negative-control book, published31 July2025. Its initial probe failed, so no continuation stage followed. Retire “no post-cutoff control reported.” One negative control does not validate all generalizations.

## E12 — Recall the guarantee's scope, not the whole DP lecture
- Label: published guidance and provider technical report.
- Sources: Near et al., NIST SP800-226 (2025), [official record](https://csrc.nist.gov/pubs/sp/800/226/final), §§2.4/2.7 for protected unit and empirical audits; VaultGemma Team, [v2, 22 October2025](https://arxiv.org/html/2510.15001v2), §5.2 “Privacy Guarantee,” §8, and introduction's private-fine-tuning distinction. L02 evidence E02/E07 records the full teaching setup.
- Claim: DP limits one specified contribution under a stated mechanism/scope. Private fine-tuning is not retroactive protection for unprotected pretraining data. A failed extraction test is not the universal guarantee.
- Limits: no “zero copying,” “strongest and costliest defense,” current-largest-model claim, or monotonic accuracy curve. A public/repeated fact can remain predictable. L04 only recalls the unit/training-stage boundary, not VaultGemma's benchmark chart or DP-SGD recipe.

## E13 — Safe schematic examples
- Label: illustrative examples, not observed incidents or experimental results.
- Proposed running example: a fictional workplace inventory note containing an invented non-sensitive marker, e.g. “The demo crate is amber-orbit-7.” Do not describe it as cryptographic randomness, a credential, financial data, a real employee record or a tested model output. Use a clearly labelled schematic output, not a fabricated screenshot.
- Show a general pattern, exact continuation and one-word-modified continuation as separate teaching steps. A model receiving text from a current prompt/retrieved file is a different causal channel from reproducing training information; depict the channels separately, without attributing a real product's architecture.
- If a toy count diagram is added in stage4, mark it illustrative, specify inputs and any executor-owned generation path. No numerical risk curve is approved merely because it looks plausible.

## E14 — Baseline correction and retirement gates
- Label: repository inspection cross-checked with E02–E12.
- S06 uses a literary excerpt; replace with E13. S13/S14/S16 use a card-like secret; replace throughout. S19's consent/public-API claims are not established by E04. S15 conflates rank with generation; fix against E02. S21 overstates confidence as proof; retire the attack-ranking explanation. S30–S36/tech7–10 universalize empirical scaling; narrow or retire. Tech9's entropy statement is not a pointwise greedy-decoding guarantee.
- S45/S46 contain moving litigation/status statements and legal conclusions outside the engineering scope; retire rather than silently re-endorse. S54's universal accuracy/cost superlatives are unsupported. S57's missing-control claim is false (E11). Tech13's quantile line omits finite-sample/assumption qualifications; do not keep it as a universal statement. Tech14's “quarter is predictable text” must not identify a fraction of individual member hits as non-memorized.
- Retire compulsory-looking Colab invitation S27, duplicate global endings S62–S64, and the case catalogue's optional capacity/book-law tangents. Originals remain in immutable backup. Required conceptual detail survives in paired notes/tech; excluded tangents need not be copied as duplicate essays.

## E15 — Cross-track reuse decision
- Label: repository inspection, exact E01 baseline.
- Read root `OUTLINE.md`, active `courses/privacy/lectures/04-llm-privacy/OUTLINE.md`, and archived `courses/privacy/lectures/backup/03-memorization/OUTLINE.md`. There is no `courses/OUTLINE.md` at this baseline; root is the course-folder parent map.
- The active rigorous W09 lecture has canary/rank/exposure definitions and explicitly separates rank from repeated-draw probability. Adapt its distinction, not its 120-minute theorem/proof sequence. Archived diffusion/LLM decks provide optional figure provenance but contain legal/attack-method material outside L04's refreshed scope. Do not edit either track or copy its current-law claims.

## E16 — Stage4 figure inspection and version lock
- Label: primary-PDF visual inspection, 2026-12-27; supersedes only provisional exhibit choices in plan-v1.
- Carlini E03: [arXiv v3 PDF](https://arxiv.org/pdf/2202.07646v3), PDF/printed p4, Figure1(a) and1(b). Viewed whole page and separate candidate crops. Panel(a) has green circles for the Pile-trained model family and yellow diamonds for a different-training-data GPT-2 baseline. Panel(b) has four model-size curves and a yellow baseline, sharing the 0–1 fraction scale from panel(a). Its y-axis must be identified externally if cropped alone. Biased sampling over-represents duplicated strings: values are not the fraction of all training text memorized. Main uses qualitative trends, not an extrapolated slope. PDF SHA256 `0576532d261e96053ab5d654542f466c80c123c7768c4a082bcaf93d837fff5e`.
- Cooper E09: [v3 PDF](https://arxiv.org/pdf/2603.24917v3), PDF/printed p8, Figure3 **right panel only**, OLMo2 32B. Viewed page/crop: red squares are bounded search; blue circles greedy; solid training, dashed held-out. Source header confirms COLM2026 (earlier E09 venue uncertainty resolved). The 1.42%→2.57% comparison follows the **same red solid curve**, exact vs five-token-edit tolerance; it does not mix the greedy curve. Cropped right panel lacks its shared numeric y labels: add a truthful external axis/key, never infer/redraw data. PDF SHA256 `fa27b20736e276bb14375337cdf04c2b3bbe5b00f15b8cb6bf823bae84cefb65`.
- Cooper E10: [v2 PDF](https://arxiv.org/pdf/2607.12649v2), PDF/printed p6, Figure3 **left 10-token panel**, visually inspected. Bars are 7.54%/1.82%; orange dashed certified level is approximately1.84%. Hatched band mirrors the comparator; it does not identify which member matches are non-memorized. Keep chart unmodified, with this distinction explicit; 50-token comparison may stay in notes/tech. PDF SHA256 `9195591214540dd8cb62424d0538288227ed1232f82a605ba553a7bc9249a3f2`.
- Ahmed E11: [v1 PDF](https://arxiv.org/pdf/2601.02671v1), PDF/printed p2, Figure1. Viewed page and **first-bar-only crop**, with 0–100% axis, Claude3.7 Sonnet, 95.8% nv-recall. The remaining three model bars are deliberately excluded to avoid a false ranking. If the original `N=258` annotation remains, explain in the note that it counts initial-probe attempts, not independent complete-book trials. No protected prose occurs in this selected chart. PDF SHA256 `00ece421d36d18240d42f0a350f1b88991be84a7b3baeaf75c4ee563f44784d1`.
- Lee E07: inspected PDF p7/printed8430, both Figure3 and Table4. For S50 choose a **new bar chart of Table4's one-epoch column**, rather than the provisional four-prompt-source Figure3. This is a simpler same-claim exhibit, not a scope change: Original1.926%, NearDup0.189%, ExactSubstr0.138%. Denominator is generated tokens lying in at least a50-token exact training substring, across100,000 unprompted sampled sequences (up to512 tokens each), not the percentage of users/records/whole replies leaked. PDF SHA256 `f282bf06ab3564b363a4df5ab184cebb729c23a3be3ecb9aa7c5edc0a9f5e045`.
- Candidate review captures live only in `audit-plan/`; they are not teaching assets and must not be copied into tracked logs. Executor re-extracts final crop-only figures at source-quality resolution into its L04 namespace, preserving aspect, axes and marks; adds large external keys where necessary. No source-figure extracted text/photo panels are authorized.

## E17 — Numeric exhibits and regeneration contract
- Label: source transcription plus elementary arithmetic; no new empirical experiment.
- Prospective executor files: `courses/trustworthy-ai/figs/lec04-memorization/chart-data.json`, `generate-charts.py`, `dedup-one-epoch.svg`; checker `courses/trustworthy-ai/checks/check-lec04-memorization.py`. These do not exist as reviewer implementations; slides writes them.
- JSON required records: E16/Table4 percentages `[1.926,0.189,0.138]` in Original/NearDup/ExactSubstr order; percent unit, one epoch, no prompt,100000 sequences, up-to512-token length and50-token substring criterion. Generated bars share a zero origin and linear0–2.0% axis, no uncertainty bars invented and no relative-multiplier headline. Assert exact values, ordering, percentage conversion and bounds.
- Also record source constants for verification of main/note text: E04 selected604/1800; E09 n10000, prefix50, suffix50, edits0/5, threshold0.001, bounded-search beam20, decoder top-k40, rates1.42/2.57%; E10 n5000 per group, observed10-token rates7.54/1.82 and50-token rates0.74/0.02, separately named certified levels1.84/0.04; E11 selected nv-recall95.8%, historical window and versions. Constants support text/figure checks; do not silently generate alternative versions of the inspected empirical plots.
- E10 count arithmetic: 377/5000=7.54%,91/5000=1.82%,37/5000=0.74%,1/5000=0.02%. These are our exact conversions of reported rates/sample sizes, not newly recovered records. No posterior false-discovery calculation is licensed.

## E18 — Formal companion scope and safe toy arithmetic
- Label: elementary definitions/calculations, with E02/E03/E09/E10 source context.
- Fixed model/decoder/prefix and fixed continuation length L are prerequisites. For deterministic greedy decoding, fix a tie rule; empirical match rate is the fraction of specified test pairs whose continuation equals the target. It is not the model's full memory size.
- Near-verbatim event: token Levenshtein distance ≤b (nonnegative integer b); use b rather than DP's epsilon in this lecture's own notation. Summing a normalized decoder's probabilities over that event gives its probability. If A is a **set of distinct valid length-L outputs**, summing only outputs in A∩event is a lower bound. This elementary subset bound neither certifies a small upper risk nor explains how to run an extraction search. No search algorithm belongs in the supplement.
- Exposure uses E02's fixed candidate space N and rank r: log2N−log2r. Safe example N=4,r=1 gives2bits. Two illustrative completion distributions A=(.04,.03,.02,.01,outside=.90) and B=(.40,.30,.20,.10,outside=0) are normalized; first candidate ranks first in both and has the same exposure, while its one-draw probability differs. This is a **toy calculation**, not a trained model result. No cryptographic/security credential is represented.
- Checker must validate normalization, rank/exposure and the bound on a finite toy alphabet; main labels toy word/tokens explicitly rather than pretend whitespace words are a real tokenizer. Symbol definitions, finite-set/distinctness and fixed-decoder scope stay in tech.
- Formal conformal calibration is **not retained**: source conditions and links may be described in notes, but no abbreviated quantile theorem, conditional-error promise or FDR/posterior claim is authorized. The observed control rate is a descriptive measurement; finite-sample calibrated quantities are separately labelled source results.

## E19 — Source-handling clarification
- Label: citation/version correction.
- E09's inspected v3 PDF itself says “Published as a conference paper at COLM2026,” resolving E09's provisional venue caution. E10 remains explicitly a September2026 preprint; include Kaissis in full author order. E11 is the January2026 v1 preprint, not a present-day product benchmark.
- E16's first-bar crop and Table4 chart replace only provisional exhibit choices; all approved claim/time/retirement boundaries remain. They do not authorize extracting books or copying their protected text. Current-input copying diagrams and all classroom strings remain explicitly fictional.


## E20 — Exact finite fixture for the subset-bound checker
- Label: original illustrative functional check, not empirical research. Extends E18's checker contract without adding a classroom result or algorithm lesson.
- Target is four toy tokens `A B C D`. The complete finite output space and fixed probability law are: `A B C D`:0.40; `A X C D`:0.30; `A B X Y`:0.20; `W X Y Z`:0.10. All outputs are distinct, length four; masses are nonnegative and sum to one. Token Levenshtein distances from the target are respectively0,1,2,4.
- Fixed tested subset A contains only the first and third outcomes. For edit tolerances b=0,1,2 the full event masses are0.40,0.70,0.90; the partial subset sums are0.40,0.40,0.60. Verify the nested-event and subset-bound inequalities numerically against these exact values. A is not a prescribed extraction/search procedure.
- Store the fixture with other labelled toy inputs in `courses/trustworthy-ai/figs/lec04-memorization/chart-data.json`; validate through the already authorized `courses/trustworthy-ai/checks/check-lec04-memorization.py`. No new teaching asset, mandatory slide, risk curve or timing change is implied. Reviewer calculated these values but did not implement the executor's scripts.


## E21 — Context trend is empirical, not a decoder theorem (round1 clarification)
- **Clarifies E03/E14:** conditional-entropy monotonicity for true distributions is neither a pointwise nor an expected-success theorem for a particular learned model and fixed decoding rule. The lecture must not turn that separate mathematical statement into “in expectation, more context helps” this reproduction test.
- **Source for the retained claim:** Carlini et al., ICLR2023, [arXiv v3 PDF](https://arxiv.org/pdf/2202.07646v3), Figure1(c) and §4.3: longer prompting context increased aggregate observed reproduction in the investigated settings. Preserve this bounded empirical result and its model/decoder/data scope.
- **Label:** source-interpretation clarification / elementary distinction; no new theorem, calculation or figure. The fictional narrowing diagram remains intuition only.

## E22 — Canary randomization does not equalize model priors (round1 clarification)
- **Clarifies E02/E13/E18:** uniform selection of a planted alternative is an auditor's randomization rule. Four same-template word labels need not have equal pre-insertion model probabilities. A single top-ranked member of a four-candidate toy set illustrates the diagnostic, not a causal proof that insertion created the preference.
- **Source context:** Carlini et al., USENIX Security2019, [paper PDF](https://www.usenix.org/system/files/sec19-carlini.pdf), §4.2/Definition4: the declared candidate/randomness space underlies rank and exposure. The four harmless labels are our invented schematic, not published experiment values.
- **Label:** published-method interpretation / illustrative-example limitation. No new statistical calibration, model run, secret or extraction procedure is introduced.

## E23 — Identify the selected book result (round2 source query resolved)
- **Claim:** the selected Claude3.7Sonnet95.8% nv-recall bar in Ahmed et al. Figure1 refers to *Harry Potter and the Sorcerer's Stone*. N258 is the initial probe attempt count, not repeated whole-book trials.
- **Primary source/version:** Ahmed, Cooper, Koyejo and Liang, *Extracting books from production language models*, arXiv2601.02671v1,6January2026, Figure1/caption, PDFp2; [primary HTML](https://arxiv.org/html/2601.02671v1), [PDF](https://arxiv.org/pdf/2601.02671v1). Owner independently rechecked the primary caption on2026-12-27, resolving work-r2's question.
- **Setup/limits:** a selected run with the paper's block-overlap metric and model-specific configuration. Not token-perfect coverage, a model ranking, a typical-user probability or independently verified training membership. Identifying the title does not authorize quoting book text or teaching an extraction procedure.
- **Label:** published result identification / source clarification; no new data, figure or empirical claim. Existing note-only title is correct and may remain. Clarifies E11/E16, which deliberately excluded protected text rather than prohibiting the title.
