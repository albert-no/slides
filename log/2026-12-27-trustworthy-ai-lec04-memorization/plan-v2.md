# Lecture04 — full stage4 work order, version2

**Complete stage4 work order. Implementation is authorized when slides-review sends this exact file's pointer.**

## Changes since plan-v1
- C23 (Albert,2026-12-27 14:22KST,“go ahead”) approved the56-frame/80-minute stages1–3 proposal. No repeat approval is needed.
- This version supplies every main/note/tech specification, exact figure selections, numeric checks, isolated packages and acceptance gates. Approved scope, narrative, timing and retirement boundaries are unchanged.
- Primary PDFs/panels were visually checked (E16). S57b uses only the selected Claude bar, not a misleading cross-model ranking. S50 now uses a reproducible three-bar chart from Lee Table4's one-epoch column instead of the provisional multi-group Figure3: the same deduplication lesson with one clear denominator.
- Optional tech is14target frames: operational definitions, rank vs probability, event/subset bounds and descriptive controls. Retire the unsupported universal scaling/entropy argument and abbreviated conformal theorem; no extraction algorithm.
- Parent plan-v8 governs parallel isolation and shared-surface handoff. No child edits to OUTLINEs or sibling/parent records.

## Frozen inputs, scope and ownership
Job/branch: `2026-12-27-trustworthy-ai-lec04-memorization`  
Baseline: **`f781750171f2b76f57b30e35db03f61e558236ec`**  
Size: large; at most3review rounds. Main target56frames/80.0minutes; optional tech14frames outside the core clock. Counts/layouts are targets, not a reason to shrink type.

Allowed teaching paths:
1. `courses/trustworthy-ai/lec04-memorization.html`
2. `courses/trustworthy-ai/lec04-memorization-note.html`
3. `courses/trustworthy-ai/lec04tech.html`
4. Only the explicitly listed new L04 assets in `courses/trustworthy-ai/figs/lec04-memorization/`: `quantifying-fig1a.png`, `quantifying-fig1b.png`, `near-verbatim-fig3-32b.png`, `matched-controls-fig3-10tokens.png`, `production-books-fig1-claude.png`, `dedup-one-epoch.svg`, `chart-data.json`, `generate-charts.py`, `SOURCES.md`.
5. `courses/trustworthy-ai/checks/check-lec04-memorization.py`.
6. Only this child's tracked `log/2026-12-27-trustworthy-ai-lec04-memorization/` records, copied unchanged under PIPELINE.md.

Existing shared figures may be read/reused unchanged; no modifying or deleting them. No other teaching file, `reference/`, common script, backup, global navigation, OUTLINE or other job log may change. Do not copy reviewer audit scratch. Any dependency outside these paths is a plan issue requiring an owner decision.

Create the branch from the exact baseline. Unexpected pre-existing branch: report itsSHA, do not reset it. First add deck-local **S01–S15** to the15existing tech frames in a separate **ID-only commit**, with no content/formatting/log changes. Main/note already haveS01–S65; never renumber them. Then copy own frozen plans/current living records and implement. One separate identifiable lecture content commit at minimum. No integration, PR, main push, force push, rebase/squash or branch deletion.

## Approved audience and argument
Mixed-background graduate working students; concept-first engineering, not attack implementation. A model can reproduce particular records, but a memorization claim is only as precise as its test. Define the information channel, matching criterion, comparison and release boundary before reading an impressive example as a general risk estimate.

No opening contents/course-map/divider wall, compulsory coding/activity or new interactive app. L02's DP/VaultGemma case is not retaught; L03 owns MIA methods/base rates; L05 owns unlearning. One self-contained DP scope recall and a filter-versus-erasure distinction suffice. No legal/status updates, protected passages, real identifying strings/images, extraction payloads, copyrighted music or lyrics in **any** layer, including notes, alt text, embedded/hidden assets or generated examples.

## Normative specification rules
- **Must:** each required point, scope qualifier, number/source, time budget, notes migration and acceptance below. `[judgment]` proposed titles/phrasing and semantic visuals can be refined by slides without changing the meaning. If the source or teaching argument needs change, report it rather than silently implement another claim.
- **Prefer:** component suggestions below and the inspected visual selections. For empirical data, use the named crop/chart, not an invented curve. A different valid panel needs provenance and an explicit reported reason.
- **Slides decides:** exact layout, concise phrasing, semantic colors, necessary further splits and asset crop boundaries. No markup/CSS/pixel/font-size instructions are prescribed here; DESIGN_SYSTEM.md governs, with Albert's opening/closing overrides.
- Each content slide states its point and has one exhibit. Main has short phrases, not paper abstracts. Keep source qualifiers on main when their omission would mislead. Necessary splits divide—not add to—the80-minute budget and report old/new mapping.
- Paired note article: exactID/title/order, **Message → Explanation → Details and sources**. Message carries the qualified point; Explanation teaches the exhibit/axes/denominator; Details hold setup, source version/section/figure links and caveats. No duplicated Script/Key-takeaway templates. Do not move content “to notes” without actually writing it there. Deliberately retired tangents remain in the immutable archive, not duplicate fresh essays.
- Empirical keys name axes/units, encodings and the relevant direction (“up = more reproduction,” not generically “better”). Figures are crop-only, aspect-preserved and readable; no painted-out legends/data. External enlarged keys are allowed and must faithfully describe unchanged marks. Every selected crop is inspected after capture and in final-size render.

## Approved timing
A pages 1–8: 11 min; B pages 9–17: 14 min; C pages 18–26: 13 min; D pages 27–36: 15 min; E pages 37–46: 14 min; F pages 47–56: 13 min. **Total 80.0 min**. Titles and the one final summary are included. No hidden extra core or obsolete90-minute/skip-path instructions.

## Visual and calculation register
Use the following visual codes in the slide specs. All EIDs resolve to evidence.md; source URLs/version/page are mandatory in notes and `SOURCES.md`.

| Code | Exact source/input and intended asset | Required reading/limits |
|---|---|---|
| V01 | CarliniICLR2023/arXiv2202.07646v3, PDFp4Fig1(a); `quantifying-fig1a.png` | Full single-panel crop with both axes/legend. Green circles=Pile-trained family; yellow diamonds=GPT-2 different-data baseline. Biased sampling over-represents duplicates: not the share of all training data. Preserve original axis ticks; paper's rounded labels need not be turned into a new parameter-count claim. E03/E16. |
| V02 | SamePDFp4Fig1(b); `quantifying-fig1b.png` | One-panel crop, four green model-size series and yellow baseline. X=repetitions(log), y=fraction exactly continued(0–1 shared source scale). Add external y/key because the panel shares the original left axis. Up=more reproduction; no per-record guarantee or universal multiplier. E03/E16. |
| V03 | CooperCOLM2026/arXiv2603.24917v3, PDFp8Fig3right(OLMo2 32B); `near-verbatim-fig3-32b.png` | Red squares=bounded-search method, blue circles=greedy; solid=training, dashed=held-out. X=allowed token edits, y=share of tested sequences clearing the stated risk threshold(%). External y/key needed after crop. Focus the **same red solid** curve:1.42%(0edits)→2.57%(5edits). Not per-query leakage; lower-bound search can undercount. E09/E16/E17. |
| V04 | Cooperpreprint2607.12649v2, PDFp6Fig3left(10-token suffixes); `matched-controls-fig3-10tokens.png` | Bars=observed7.54%training/1.82%control; line=paper's calibrated≈1.84%level. Retain error bars/hatching unmodified. Hatching mirrors a comparator, not identified false-positive members. No individual posterior. E10/E16/E17. |
| V05 | Ahmedpreprint2601.02671v1, PDFp2Fig1, **firstClaude3.7bar only**; `production-books-fig1-claude.png` | Retain0–100%axis, model identity and95.8%label; no other model bars. Define nv-recall as the study's long-block near-verbatim overlap measure for the named book/run. IfN=258 remains, notes explain initial-probe attempts, not complete-run trials. Historical selected run/configuration; not typical rate/current ranking. E11/E16. |
| V06 | LeeACL2022 Table4one-epoch column, PDFp7/printed8430; generated `dedup-one-epoch.svg` | Bars Original1.926%,NearDup0.189%,ExactSubstr0.138%; linearzero-origin0–2.0%axis. Ylabels name cleaning variants; x=generated tokens in≥50-token exact training matches(%), lower=less copying by this test.100000unprompted sequences, up to512tokens, oneepoch. No invented error bars/utility trade-off. E07/E16/E17. |
| V07 | Original fictional running example: `Demo crate: amber orbit seven.` | Label fictional/schematic, not a real model output. Prefix=`Demo crate:`; continuation=`amber orbit seven.`. A word-changed version is illustrative, not a claim that one word equals one actual model token. No real secret or institution. E13. |
| V08 | Original abstract token example: target`A B C D`, edited`A X C D`, unrelated`W X Y Z` | Each letter is one **toy token**. Exactmatchfirst, one substitutionsecond. Distinguish illustrative tokens from the papers' tokenizers. No empirical probabilities unless explicitly supplied inE18. |
| V09 | Original toy canary candidate set:4equally plausible planted alternatives, no real identifiers | Candidate names may be harmless word labels. For techE18 use rank1/N4→2bits, completion distributionsA(.04,.03,.02,.01;outside.90),B(.40,.30,.20,.10;outside0). Both normalized; same rank/exposure, different output probabilities. Main shows only rank intuition. |

No full source PDFs, protected extracted data or screenshots containing such data are added to the repo. Reviewer scratch captures establish selection only; worker re-extracts source-quality final figures. `SOURCES.md` records exactURL/version/PDFpage/figure/panel, crop omissions, retrieved date, sourcePDFhash where available and new-asset hash. Cite the relevant venue/version, not an old preprint year by habit.

## Main/note specifications — P1 / block A (11 minutes)
File pair throughout: `courses/trustworthy-ai/lec04-memorization.html` and `courses/trustworthy-ai/lec04-memorization-note.html`. Each row is a self-contained required teaching step, with the global notes/source rules above also applying.

| # / ID / min | [judgment] title; **must main point/content** | **Must exhibit**; prefer component | **Must note / tech migration** | Acceptance |
|---|---|---|---|---|
| 1 / S01 / 0.5 | Memorization & Training-Data Extraction. Concept-first engineering framing. | Title only; title-slide | Brief objective and 80-minute core; tech optional. | No agenda or leaderboard. |
| 2 / S05a / 1.5 | Useful Answers, Unwanted Records. Useful general answers and exposure of a particular internal record are different outcomes. | V07 document → two outcome labels; diagram-flow | Scenario is invented, not an incident or model run. E13. | Fictional label visible; one contrast. |
| 3 / S05b / 1.5 | One Record Can Be Sensitive. A particular internal detail may matter despite good aggregate utility. | Focus on V07's marker; slide | Explain why an organization might restrict an internal record, without claiming this harmless marker is genuinely sensitive. E13. | No invented real harm or consent claim. |
| 4 / S66 / 1.5 | Current Input Is Different. Copying supplied/retrieved text alone does not establish training memorization. | Training → weights versus current prompt/retrieved file → input; diagram-flow | Distinguish current context from parameter updates. Schematic architecture, not a named product. E13. | Label what each arrow carries. |
| 5 / S06 / 1.5 | Define What You Measure. Reproduction under stated conditions is an operational test, not a literal database claim. | Input → output → match comparison; diagram-flow | Explain that memorization has competing definitions; here fix the test. Formal scope in tech S03/S06. E02/E03. | No universal “short prompt means memorized” definition. |
| 6 / S07a / 1.5 | Exact Means Every Token. The chosen token sequence must match. | V08 target and identical output; token chips | Define token as a model's text unit. Letters here are toy tokens, not actual tokenizer output. E13. | All four toy units match. |
| 7 / S07b / 1.5 | Small Edits Can Preserve Content. Near-verbatim is a separate stated criterion. | V08 with one substitution; token chips | Define “near” by a rule/tolerance, not personal judgment. Formal event in tech S11a/b. E08/E13. | No legal-equivalence or word-equals-token claim. |
| 8 / S16 / 1.5 | Facts Are Not Quoted Records. General pattern/fact recall differs from specific-sequence reproduction. | Generic pattern versus V07 record; grid-2 | A correct common fact need not identify a particular training source. E13. | Do not call all memorization useless. |

## Main/note specifications — P2 / block B (14 minutes)
| # / ID / min | [judgment] title; **must main point/content** | **Must exhibit**; prefer component | **Must note / tech migration** | Acceptance |
|---|---|---|---|---|
| 9 / S08a / 1.5 | Start With a Known Prefix. The auditor supplies part of a known record. | V07 prefix visible; continuation held aside; diagram-flow | Fix model, prefix, decoder and target length before testing. E03; tech S03. | Input does not contain the entire target. |
| 10 / S08b / 1.5 | Compare the Hidden Continuation. The match criterion, not confidence alone, decides success. | Same V07 comparison after schematic output; slide | One deterministic completion is one test outcome, not sampling certainty. E03/E13. | Match rule and withheld target explicit. |
| 11 / S09a / 1.5 | An Auditor Knows the Target. The test asks about reachability from supplied context. | Auditor knows prefix/target; model sees prefix; diagram-flow | Terminology varies; describe the known-prefix audit rather than assert universal names. E03. | Not a census of all memorized data. |
| 12 / S09b / 1.5 | An Outsider Has Less Information. Discovering unknown content is a different task. | Unknown record outside the tester's initial knowledge; diagram-flow | Contrast information/access with S09a. No search implementation or set-containment theorem. E04/E05. | No real target, payload or algorithm. |
| 13 / S12 / 1.5 | Plant a Harmless Canary. Controlled fake records can diagnose memorization. | Artificial canary → controlled training → test; diagram-flow | Introduce Secret Sharer 2019 and its diagnostic purpose. E02. No live-training requirement. | Label schematic, not an empirical result. |
| 14 / S13 / 1.5 | Make the Canary Comparable. The candidate space is part of the diagnostic. | V09's four harmless alternatives; one planted; grid-2 | Equal design plausibility is not equal learned probability. Explain candidate-space assumptions. E02/E18. | No card number or credential-like string. |
| 15 / S14 / 1.5 | Look for the Planted Record. A controlled comparison can reveal unintended retention. | Inserted marker versus schematic completion; diagram-flow | Do not claim every single insertion leaks. This is an illustrative successful outcome under fixed conditions. E02/E13. | No fabricated measured probability. |
| 16 / S15 / 1.5 | Rank Is Not Leak Probability. Exposure ranks the canary among specified alternatives. | V09 candidate ranking with target marked; slide | Explain rank versus absolute generation probability; formal exposure and toy comparison in tech S16/S17. E02. | Never label rank as ordinary-user leakage probability. |
| 17 / S67 / 2 | No Match Is a Limited Result. One failed test does not establish no memorization. | Tested prefix/decoder/budget inside wider untested conditions; slide | Explain coverage limits without constructing attacks. Zero observations do not prove safety. E02/E09. | Main states the limited negative conclusion. |

## Main/note specifications — P3 / block C (13 minutes)
| # / ID / min | [judgment] title; **must main point/content** | **Must exhibit**; prefer component | **Must note / tech migration** | Acceptance |
|---|---|---|---|---|
| 18 / S10 / 1.5 | Prediction Can Reinforce Records. Next-token fitting does not forbid recitation of some training strings. | One V07 record contributes repeatedly to training; diagram-flow | Explain the prediction objective in words. Do not claim rare strings are always easiest to store. E03. | No invented learning curve or universal storage law. |
| 19 / S30 / 1 | Separate the Experimental Knobs. Capacity, repetition and context are distinct comparisons. | Three named knobs; grid-3 | Explain the need to account for data and other conditions. E03. | No joint additive-log formula. |
| 20 / S31a / 1.5 | Compare Within One Setup. Understand the tested model, data and prompt before reading the result. | Setup: Pile-trained family, selected prefixes, exact 50-token continuation; slide | Figure1 over-represents duplicates. Different-data GPT-2 baseline is not a perfect counterfactual. E03/E16. | Setup precedes V01; selection qualifier visible. |
| 21 / S31b / 1.5 | Larger Models Recalled More Here. The trend is scoped to this experiment. | V01; slide + image | Axes: model parameters versus exact-continuation fraction; explain both encodings. Up means more reproduction. E03/E16. | Legible axes/key; not a percentage of all training text. |
| 22 / S32a / 1.5 | Repeated Records Get More Chances. Duplication is repeated exposure, not necessarily more people. | V07 copied into several training slots; diagram-flow | Distinguish occurrence, document and person counts. E07/E13. | Same record is visibly the same across copies. |
| 23 / S32b / 1.5 | Duplication Increased Reproduction. Show a study trend, not a per-string guarantee. | V02; slide + image | X: repetition count, log scale. Y: exact-continuation fraction. Explain model-size curves and baseline; biased sample remains relevant. E03/E16. | Readable external y/key; no universal multiplier. |
| 24 / S33 / 1.5 | One Source Can Have Many Copies. Mirrors/templates complicate occurrence counts. | Invented source → mirror/template/repost → dataset; diagram-flow | Exact and near-duplicate detection differ. Scenario is fictional, not a breach. E07/E13. | No claimed prevalence or real record. |
| 25 / S34a / 1.5 | More Context Can Help Recall. Added context can narrow the continuation requested. | Short/long V07 context, same target; slide | Empirical tendency, not monotonic success for every prompt. E03/E13. Retire the entropy argument. | “Can,” not “always”; no entropy formula. |
| 26 / S34b / 1.5 | A Trend Is Not a Law. A fitted pattern need not transfer unchanged. | Tested family/setup versus different data/family/decoder; grid-2 | Paper's cross-family complications; no extrapolated current-frontier leakage rate. E03. | No universal positive-coefficient or slope slogan. |

## Main/note specifications — P4 / block D (15 minutes)
| # / ID / min | [judgment] title; **must main point/content** | **Must exhibit**; prefer component | **Must note / tech migration** | Acceptance |
|---|---|---|---|---|
| 27 / S29a / 1.5 | Name the Denominator. Selected candidates, tested records and all outputs are different populations. | Counted-population boundaries; slide | A success/test-count rate describes that protocol. E03/E04; tech S06. | No selected yield presented as everyday risk. |
| 28 / S29b / 1.5 | State the Attempt Budget. One trial and broader exploration are different tests. | Fixed-conditions card with attempt-budget field; slide | Identical deterministic decoding, new random draws and adapted prompts are not interchangeable. No implicit independence. E09/E11. | No attack loop, payload or compounded-risk formula. |
| 29 / S58a / 1.5 | Exact-Match Tests Miss Small Edits. The matching rule changes what is counted. | V08 exact/edited outputs against one target; slide | Same output can fail exact but satisfy a chosen edit tolerance. E08/E13; tech S11a. | No automatic legal conclusion about near-copies. |
| 30 / S58b / 1.5 | One Completion Is Not Every Reply. Distributional risk differs from one deterministic answer. | V08 branches into three possible outputs; diagram-flow | Greedy selects one answer; a fixed sampling rule defines a distribution. No algorithm or invented empirical weights. E09; tech S11b/S12. | Schematic label; explanation before V03. |
| 31 / S58c / 1.5 | Counting Small Edits Found More. Fixed-method comparison reveals additional qualifying records. | V03; same red solid endpoints 1.42% → 2.57%; slide + image | E09: 10,000 sequences, 50/50 tokens, top-k40, threshold0.001, beam20, tolerance0→5. Lower-bound search may miss risk. E16/E17. | Key says share of test sequences, not per-query chance; no method conflation. |
| 32 / S59a / 1.5 | Short Matches Can Be Predictable. An easy ending can appear without that training record. | Invented predictable ending versus specific marker; grid-2 | Not every short match is unmemorized; this is an evidence limitation, not universal invalidity. E10/E13. | No famous/protected quotation. |
| 33 / S59b / 1.5 | Use Comparable Non-Training Text. Apply the same continuation test to matched controls. | Training/control streams, same model/source format/prefix rule; diagram-flow | Selection and contamination limits; no MIA/ROC/base-rate reteaching. E10; tech S13a/S14. | Matched status qualified; no perfect-control assumption. |
| 34 / S59c / 1.5 | Test Length Changes the Evidence. Define continuations before comparing rates. | OLMo2 32B/Wikipedia: 50-token prefix; 10 versus 50-token suffix; slide | 5,000 per group, training-date window and post-cutoff control dates. Next main frame focuses on ten tokens. E10/E16. | Prefix/suffix roles and denominator clear. |
| 35 / S59d / 1.5 | Non-Training Text Also Matched. Short observed matches need careful interpretation. | V04 left panel only; slide + image | Bars7.54/1.82% are observed; line≈1.84% is the paper's calibrated level, not posterior probability. Hatching identifies no individual false member. 50-token observations0.74/0.02% in Details. E10/E16. | Main key separates bars/line; no individual false-discovery attribution. |
| 36 / S68 / 1.5 | New Documents Can Reuse Old Text. A post-cutoff date does not make every substring new. | Fictional newer document containing an older toy block; diagram-flow | E10 AppendixD's 50-token control contamination is described without its text. Controls need content checks, not dates alone; tech S14. | No real/private/protected substring or guessed current cutoff. |

## Main/note specifications — P5 / block E (14 minutes)
| # / ID / min | [judgment] title; **must main point/content** | **Must exhibit**; prefer component | **Must note / tech migration** | Acceptance |
|---|---|---|---|---|
| 37 / S19a / 1 | GPT-2 Outputs Were Verified. Resemblance was checked against original training data. | Candidate → source verification, high level only; diagram-flow | E04 §6, historical USENIX2021 study; say query access, not unsupported public API or consent assertions. | No identifying text/source screenshot. |
| 38 / S19b / 1.5 | Selected Yield Is Not Everyday Risk. 604 confirmed examples came from 1,800 selected candidates. | Nested selected/confirmed count diagram; slide | Explain selection and verification. Not all training text or random-query rate. E04/E17. | Exact counts; remaining candidates not automatically labelled false. |
| 39 / S23 / 1.5 | Alignment Did Not Eliminate Extraction. Historical tested aligned systems emitted training examples. | Dated high-level case card; slide | Nasr et al. ICLR2025 final title/venue; earlier2023 results. No prompts, costs or claim of current vulnerability. E05. | Historical scope and attribution visible. |
| 40 / S26 / 1.5 | Refusal Does Not Establish Erasure. A blocked route and changed weights are different claims. | Model weights versus output gate; diagram-flow | Lack of erasure evidence does not prove every other attack works. E05/E08. Stop before unlearning methods. | No “patched, therefore still recoverable” inference. |
| 41 / S57a / 1.5 | Researchers Tested Four Production Systems. Establish the historical setup. | Four model names, Aug–Sep2025 experiment window, Jan2026 paper; slide | E11 versions/access, selected books and unequal configurations. No operational procedure. Membership not provider-confirmed. | Dates visible; not a current-product benchmark. |
| 42 / S57b / 2 | Long Near-Verbatim Output Was Observed. One selected run attained95.8% of the study's overlap metric. | V05 first bar only; book title identifies the reference, no passage; slide + image | Define nv-recall, selected run/configuration and any N annotation. E11/E16. | Not token-perfect coverage or typical/all-book risk. |
| 43 / S57c / 1.5 | These Results Are Not a Leaderboard. Configurations and selected runs constrain comparisons. | Two unequal-configuration cards, nonnumeric; grid-2 | Explain differing conditions and historical snapshots. No four-bar ranking even in notes. E11 §4.2/5.1. | No “winner” or safer-model inference. |
| 44 / S57d / 1 | The Study Included a Negative Control. Correct the old missing-control statement. | Post-cutoff control book → initial probe failed; diagram-flow | E11 §4.1–4.2/AppD.1: published31July2025; no continuation stage followed. One control, not a universal proof. | No “no control reported” in any layer. |
| 45 / S40a / 1.5 | Images Need a Matching Rule Too. Generated does not automatically mean private. | Historical caption-conditioned model → output → near-copy criterion; diagram-flow | E06 tested Stable Diffusion;175 million generations from selected high-duplication captions; metric details in notes. | No recovered image, real name prompt or diffusion tutorial. |
| 46 / S40b / 1 | Near-Copy Images Were Recovered. 94 outputs satisfied the study's specified criterion. | Criterion-dependent count/schematic; slide | E06 §4.2.2:94 under distance criterion;13 additional manually judged near-copies above it. Selected set, not a population rate. | Do not call94 “all copies” or give an automatic legal verdict. |

## Main/note specifications — P6 / block F (13 minutes)
| # / ID / min | [judgment] title; **must main point/content** | **Must exhibit**; prefer component | **Must note / tech migration** | Acceptance |
|---|---|---|---|---|
| 47 / S49 / 1 | Controls Act at Different Stages. Data, training and release controls make different claims. | Before training → training → output, one control per stage; diagram-flow | Deduplication reduces repetition; DP has a scope; filters constrain release. Not exhaustive or a ranking. E07/E08/E12. | No blanket “all solved” claim. |
| 48 / S50 / 1.5 | Deduplication Reduced Copying Here. One historical comparison supports a useful control. | V06 Table4 one-epoch bars; slide + image | E07/E16/E17: exact output-token denominator,100,000 sequences, one epoch, three variants. No accuracy or universal-multiplier claim. | Zero-based bars, exact units/setup, reproducible generator. |
| 49 / S51 / 1.5 | Unique Records Can Still Matter. Exact deduplication is not a privacy certificate. | V07 unique record plus near-duplicate variants; slide | E02 canaries, E04 single-document cases and E07 limitations. No universal leakage rate for unique records. | Never infer safety solely from no duplicates. |
| 50 / S52a / 1.5 | A Filter Controls the Release. Output enforcement does not itself rewrite weights. | Model → specified-match filter → released reply; diagram-flow | E08's perfect guarantee is within its exact criterion, not all privacy. No unsupported current-product implementation claim. | Weights do not change merely because a filter blocks. |
| 51 / S52b / 1.5 | Exact Filters Miss Other Forms. A criteria-limited filter can miss other disclosures. | V08 edited output is not an exact match; slide | E08 research demonstration, no bypass prompt or style-transfer recipe. | Safe toy only; no operational evasion instructions. |
| 52 / S53 / 1.5 | Private Training Limits One Contribution. Brief recall of a scoped DP claim. | Protected contribution inside the training/release boundary; diagram-flow | E12: unit, mechanism and parameters. No repeated DP-SGD recipe, epsilon lesson or VaultGemma plot. | No zero-memorization or all-persons guarantee. |
| 53 / S54 / 1.5 | The Training Stage Matters. Private fine-tuning does not retroactively protect pretraining. | Two datasets and distinct protection boundaries; diagram-flow | E12: post-processing does not erase unprotected pretraining knowledge. Retire cost superlatives and arbitrary accuracy curves. | Training-stage scope explicit. |
| 54 / S55 / 1 | A Test and a Guarantee Differ. Passing one observed test has bounded meaning. | Specified test versus specified guarantee; grid-2 | E12: audits can expose failures, not certify universal DP. | Correct logical direction; not another global recap. |
| 55 / S69 / 1 | Record the Decision's Evidence. A fictional release decision records conditions and residual uncertainty. | Short audit record: tested interface/data, observation, remaining gap; slide | E13: invented decision, not certification or a boardroom checklist. | Illustrative label; no recap of all topics. |
| 56 / S65 / 1 | Measure What Can Emerge. “Define the test. Limit what can escape.” | Sole end-slide, one/two lines | Brief closing message only. | One global ending;80-minute total. |

## P7 — optional technical supplement (14 target frames)
File: `courses/trustworthy-ai/lec04tech.html`. Assign baseline S01–S15 in the separate ID-only commit first. Then use this sequence:
**S01, S02, S03, S05, S06, S16, S17, S11a, S11b, S12, S13a, S13b, S14, S15.**
S16/S17 are new tech-local IDs after S06. Existing S11/S13 split; never renumber. Retire S04/S07/S08/S09/S10 as specified below. Tech has no separate note file; source/interpretation details may also live in the paired main-note articles named below. Do not add a fourth teaching file.

Each formal frame starts with a plain-language interpretation, defines every symbol and keeps its conditions. All are **must**; suggested `math-block`, `diagram-flow`, `grid-2` and title/end components are **prefer**. Slides decides presentation or further necessary splits and reports them; no mandatory proofs or extraction search algorithm.

| Tech page / ID | [judgment] title and required content/exhibit | Evidence / paired main-note detail | Acceptance |
|---|---|---|---|
| 1 S01 | Lecture04 · Technical Supplement. Subtitle: definitions and measurement limits, optional outside the80-minute core. Title-slide. | E01; main S01 note | No obsolete scaling-law promise |
| 2 S02 | A Match Depends on the Test. Same safe V08 toy output `A X C D` is rejected by exact matching against `A B C D`, but accepted by a one-edit rule. One comparison exhibit motivates specifying the test before interpreting a result; no contents list or reading map. | E13/E18; main S07a/b notes | One motivating concept before formalism; illustrative toy tokens, not measured model output |
| 3 S03 | A Fixed Continuation Test. Fix model, decoder, prefix p, target suffix s of length L and tokenizer. Deterministic greedy decoder g with a fixed tie rule returns L tokens. Test is g(p)=s. One input/output equality, not an existential claim that every memorized record is reached. | E03/E18; main S08a/b notes | Variables and length/tie rule explicit; “test success” not total stored knowledge |
| 4 S05 | Different Information, Different Tests. Known-record auditor supplies a true prefix and compares with a known target; discovery setting lacks that target initially. Two information-boundary diagrams as one comparison. No claimed set inclusion or universal terminology theorem. | E04/E05; main S09a/b notes | No search procedure or assertion that membership necessarily precedes extraction |
| 5 S06 | A Rate Has a Test Set. For n fixed pairs D={(p_i,s_i)}, deterministic test match fraction M(D)=n⁻¹Σ_i 1[g(p_i)=s_i]. One formula plus denominator interpretation. Sampling design determines what population, if any, the estimate represents. | E03/E18; main S29a note | No all-training-data or ordinary-query interpretation without a representative sampling argument |
| 6 S16 (new) | Canary Rank and Exposure. Finite candidate set R of size N, uniformly chosen planted alternative; all candidates share a template/length. Rank r counts candidates at least as likely as the target, including ties. Exposure E=log₂N−log₂r; toy N=4,r=1 gives2bits. | E02 Definition4; E18; main S15 note | Rank convention/source conditions stated; bits are not output-probability units |
| 7 S17 (new) | Same Rank, Different Probability. Two toy completion laws Q_A=(.04,.03,.02,.01,.90) and Q_B=(.40,.30,.20,.10,0); first four entries are R, first is target, last is outside R. Target ranks first in both: exposure2bits, one-draw probabilities.04 and.40. One comparison exhibit. | E18; main S15 note holds full interpretation | Both laws sum to1; same candidate space/rank; explicitly illustrative, not trained-model data |
| 8 S11a | Define the Near-Match Event. On fixed-length L token outputs, B_b(s)={u:Lev(u,s)≤b}; b is a nonnegative integer edit tolerance. Explain token insertion/deletion/substitution via V08. At b=0 only exact s qualifies. Use b, not DP epsilon. | E09 AppendixB; E18; main S07b/S58a notes | Distance units/tokenizer and fixed length explicit; “near” never left subjective |
| 9 S11b | Sum Probability Over the Event. Under a fixed normalized decoder law Q_φ(·\|p), p_b(s\|p)=Σ_{u∈B_b(s)}Q_φ(u\|p). Nested events imply p_b is nondecreasing in b. One set/probability picture plus one formula; no decoding implementation. | E09/E18; main S58b note | Q includes decoder normalization; event probability not the dataset's threshold-exceedance rate |
| 10 S12 | A Partial Sum Is a Lower Bound. For a set A of distinct valid L-token completions, p̂_b=Σ_{u∈A∩B_b(s)}Q_φ(u\|p)≤p_b. This subset argument explains the report's lower-bound meaning, not how to search. Zero lower bound does not bound the true risk from above. | E09 §4.2; E18/E20; main S58c note | No duplicated-output double counting, unnormalized probabilities or “found none means safe” claim; no beam-search recipe |
| 11 S13a | Describe Both Test Rates. Fix the same model, tokenizer, prefix rule, decoder, match rule and length; define empirical member/control rates as successful continuations divided by tested sequences in each group. Label them descriptive observed rates, not calibrated error guarantees. | E10/E18; main S59b/d notes | No abbreviated conformal quantile theorem; no posterior/FDR claim |
| 12 S13b | A Short-Match Comparison. E10 10-token suffix experiment: training377/5000=7.54%, control91/5000=1.82%. These counts are our arithmetic from reported rates/sample sizes. Explain that a difference or ratio does not identify which particular member matches were memorized. One two-row count/rate exhibit. | E10/E17; main S59d note | Observed values never relabelled1.84% calibrated level; no “24% of member matches are false” conclusion |
| 13 S14 | Check What Controls Contain. In E10's50-token comparison, observed control.02% corresponds to one match; the paper identifies older-text contamination. A post-cutoff document may reuse old text. Show V08 as an invented older substring inside a newer document. Formal calibration requires additional assumptions; link source, do not state an unverified theorem. | E10 AppendixD; E17/E18; main S68 note | No actual quoted substring; distinguish document date from substring provenance |
| 14 S15 | A Match Describes a Specified Test. One restrained closing line, no second catalogue. | Main S65 note | No “memorization is a universal slope” slogan |

### Tech baseline disposition, complete
| Baseline page / assigned ID | Baseline title | Action |
|---|---|---|
| 1 S01 | Memorization: The Math | Retain as revised title |
| 2 S02 | When to Use This | Retain revised framing |
| 3 S03 | Extractability, Formally | Replace with fixed operational test |
| 4 S04 | Reading the Definition | Retire; required decoding/length conditions incorporated into S03 |
| 5 S05 | Discoverable vs Extractable | Replace with information-boundary distinction, no universal containment claim |
| 6 S06 | The Memorization Fraction | Retain qualified test-set fraction |
| 7 S07 | The Scaling Law | Retire unsupported universal additive formula |
| 8 S08 | What Log-Linear Means | Retire universal extrapolation; main notes retain scoped empirical interpretation |
| 9 S09 | Why Context Helps | Retire pointwise greedy conclusion inferred from entropy |
| 10 S10 | Why the Trend Is Uncomfortable | Retire universal positive-coefficient argument |
| 11 S11 | Near-Verbatim Extraction | Split S11a/S11b: event and probability |
| 12 S12 | k-CBS: A Deterministic Lower Bound | Replace algorithm recipe with the subset-bound interpretation |
| 13 S13 | The Non-Member Baseline | Split S13a/S13b: descriptive rates and worked source arithmetic; retire incomplete calibration theorem |
| 14 S14 | How Large Is the Floor? | Replace with control-contamination distinction |
| 15 S15 | Memorization is a slope, not an accident | Replace with one brief close |

No old technical statement is preserved merely because it was formerly in notes. All obsolete formula/citation/alt-text layers must be corrected or deliberately retired. New tech IDs S16/S17 are not main S16/S17; mappings are deck-local and unambiguous.

## Numeric reproducibility and checks
The executor writes the authorized generator/data/checker; reviewer has not implemented them.
1. `chart-data.json` records E17's exact source constants, their units/denominators/versions and which values are source results versus our arithmetic/toy inputs. Store observed control and certified levels under distinct names.
2. `generate-charts.py` deterministically writes only `dedup-one-epoch.svg` from the three Table4 one-epoch values. It must not fetch data or modify shared assets. Axis0–2.0%, zero-origin bars, exact labels1.926/0.189/0.138, no error bars or rounded made-up raw counts. Cite Table4 and state redrawn.
3. `check-lec04-memorization.py` checks numeric transcription, percentage conversions, denominator/threshold assertions and toy normalization/rank/exposure. For the event/subset bound use the exact E20 fixture: target `A B C D`; distinct length-four toy-token outcomes `A B C D`, `A X C D`, `A B X Y`, `W X Y Z` with probabilities 0.40/0.30/0.20/0.10. Their Levenshtein distances are 0/1/2/4. Fixed subset contains the first and third outcomes. At tolerances b=0,1,2, full event probabilities are 0.40/0.70/0.90 and subset sums are 0.40/0.40/0.60. Verify these values, nested events, nonnegative normalized weights, distinct valid length-four outputs and subset sum≤full event sum. This fixture is only a functional check, not another required teaching chart, empirical memorization result or production guarantee.
4. Check deck/note ID uniqueness, exact ordered title parity, all main note layers, 56target frames (or reported splits),80.0minutes and matching block totals. Tech IDs/order and its final total are checked separately; optional tech adds no core minutes.
5. Check the required positive and negative distinctions: observed vs certified control values; red-solid same-method1.42→2.57%;95.8%near-verbatim overlap not exactcopy; selected604/1800; negative-control presence; denominator for dedup output-token rate. A string check cannot prove meaning: review notes manually too.
6. Record generator command and repeat-run output hashes. Re-run checker after rendering and any split/edit. No source chart may be “corrected” by painting new curves/labels over its data.

## Work packages and single-worker assembly
These packages organize disjoint teaching content; they do **not** require more subagents. One L04 worker can complete them sequentially while L03/L05 run independently.

| Package | Owned IDs/files | Dependencies and acceptance |
|---|---|---|
| P1 | Main/note blockA: S01,S05a/b,S66,S06,S07a/b,S16 | Establish V07/V08 vocabulary and training/current-input boundary. No empirical assets. |
| P2 | Main/note blockB: S08a/b,S09a/b,S12,S13,S14,S15,S67 | Reuse P1's safe example; introduce canary/rank without probability conflation. |
| P3 | Main/note blockC: S10,S30,S31a/b,S32a/b,S33,S34a/b; assets V01/V02 | Source figures and setup/keys; no global data/figure changes. |
| P4 | Main/note blockD: S29a/b,S58a/b/c,S59a/b/c/d,S68; assets V03/V04 | Reuse P1/P2 test vocabulary; verify E09/E10 method/metric/controls. |
| P5 | Main/note blockE: S19a/b,S23,S26,S57a/b/c/d,S40a/b; asset V05 | P4 supplies evidence-reading concepts; safe bounded case exhibits only. |
| P6 | Main/note blockF: S49,S50,S51,S52a/b,S53,S54,S55,S69,S65 | Reuse P1/P4 concepts; V06 generated during assembly. One close. |
| P7 | Entire `lec04tech.html` after its ID-only commit | Follow full tech map above; no other teaching file changes except note-source cross-links coordinated with the matching package. |
| P8 | L04-only `chart-data.json`, generator, checker, `SOURCES.md`; final own-file order/count/navigation/notes references and own-child records | Assemble approved package outputs, generate V06, check/render all main/tech pages and notes. P8 may repair local consistency, not alter argument/scope/facts without reporting a plan issue. No OUTLINE edits. |

Each package returns content/source choices to the one lecture owner; avoid concurrent writes inside the same HTML or generator. Report deviations, final slide mapping and any plan issue explicitly in `work-r1.md`. Don't hand a judgment call to a context-free worker as a blind replacement.

## Original main inventory and complete retirement map
The following baseline trail is copied from the approved plan-v1. Retired pages are removed from active main and their redundant note entries; necessary retained explanations migrate to the named destination. Originals remain in the immutable backup. No retired ID is reused.
| Baseline page | ID | Baseline title | Decision |
|---:|---|---|---|
| 1 | S01 | Memorization & Training-Data Extraction | retain title |
| 2 | S02 | Contents | retire contents |
| 3 | S03 | Where This Lecture Sits | retire repeated course map |
| 4 | S04 | What Is Memorization | retire opening divider |
| 5 | S05 | The Question | split S05a/b: motivation |
| 6 | S06 | A Working Definition | rewrite with safe example |
| 7 | S07 | Degrees of Copying | split S07a/b: exact vs near-verbatim |
| 8 | S08 | What "Extractable" Means | split S08a/b: prefix/test |
| 9 | S09 | Extractable vs Discoverable | split S09a/b: information available |
| 10 | S10 | Why It Happens | retain, qualify |
| 11 | S11 | Some Memorization Is Necessary | retire theorem tangent; backup preserved |
| 12 | S12 | The Secret Sharer | retain safe canary |
| 13 | S13 | The Canary | rewrite safe candidate set |
| 14 | S14 | Watch It Leak | rewrite safe canary outcome |
| 15 | S15 | Turning Leakage into a Number | correct rank/probability |
| 16 | S16 | Not the Same as Learning | retain, safe example |
| 17 | S17 | Extracting Text from LLMs | retire divider |
| 18 | S18 | From Canary to the Wild | merge necessary canary/real-data distinction into retained notes |
| 19 | S19 | GPT-2 Knew Real People | split S19a/b: verification/denominator |
| 20 | S20 | The Extraction Pipeline | retire operational search pipeline; E04 verification stays |
| 21 | S21 | Why Confidence Betrays It | retire confidence-as-proof explanation |
| 22 | S22 | What Came Out of GPT-2 | retire extracted-content catalogue |
| 23 | S23 | The "Repeat Forever" Attack | retain historical claim only |
| 24 | S24 | The Loop Breaks | retire repeat-prompt depiction |
| 25 | S25 | Scale of the Leak | retire costs/rate/extrapolated-scale catalogue |
| 26 | S26 | Patched, Not Solved | retain boundary, not current patch claim |
| 27 | S27 | Try It Yourself | retire unverified Colab invitation |
| 28 | S28 | How Much, and Why It Grows | retire divider |
| 29 | S29 | A Measurable Quantity | split S29a/b: denominator/budget |
| 30 | S30 | Three Drivers | retain three knobs |
| 31 | S31 | Bigger Means More | split S31a/b: setup/result |
| 32 | S32 | Duplication Is the Big One | split S32a/b: mechanism/result |
| 33 | S33 | The Long Tail | retain safe copies diagram |
| 34 | S34 | A Predictable Curve | split S34a/b: context/scope |
| 35 | S35 | Reading the Curves | retire universal curve claims; qualified E03 notes |
| 36 | S36 | The Uncomfortable Trend | retire redundant generalized trend |
| 37 | S37 | Image & Diffusion Models | retire divider |
| 38 | S38 | Not Just Text | retire extracted-image example panel |
| 39 | S39 | A Quick Picture | retire diffusion-method mini-lesson |
| 40 | S40 | Stable Diffusion Copies | split S40a/b: setup/result |
| 41 | S41 | Duplication Drives It Again | merge duplication qualifier into S40 notes |
| 42 | S42 | Copy or Create? | retire second image metric/study tangent |
| 43 | S43 | Why It Matters | merge harm motivation into S05 notes without automatic legal conclusion |
| 44 | S44 | Copyright & the Law | retire legal-section divider |
| 45 | S45 | NYT v. OpenAI | retire litigation status and exhibits |
| 46 | S46 | Copy or Transform? | retire legal conclusions/settlement status |
| 47 | S47 | The Same Output, Different Questions | retire dense stakeholder matrix; retain distinction in notes |
| 48 | S48 | Mitigations & Frontier | retire divider |
| 49 | S49 | The Toolbox | retain control stages |
| 50 | S50 | Deduplication | retain one scoped result |
| 51 | S51 | Dedup Is Not Enough | retain residual-risk distinction |
| 52 | S52 | Output Filtering | split S52a/b: filter/limits |
| 53 | S53 | Differential Privacy | brief DP recall only |
| 54 | S54 | The Privacy Tax | replace universal cost claim with stage boundary |
| 55 | S55 | No Silver Bullet | replace with test-vs-guarantee distinction |
| 56 | S56 | Frontier: Whole Books Come Back | retire duplicate open-weight book case |
| 57 | S57 | Frontier: Chatbots Recite Books Too | split S57a/b/c/d: setup/result/limits/control |
| 58 | S58 | Frontier: Near-Verbatim Counts Too | split S58a/b/c: metric/possibilities/result |
| 59 | S59 | Frontier: Extraction Needs a Control Group | split S59a/b/c/d: predictability/controls/setup/result |
| 60 | S60 | Frontier: How Much Fits? | retire capacity tangent |
| 61 | S61 | Frontier: Memorized PII | merge privacy motivation into S05; no real PII display |
| 62 | S62 | Open Problems | retire repeated frontier/next-lecture ending |
| 63 | S63 | Practice: Boardroom Questions | retire duplicate boardroom checklist |
| 64 | S64 | Key Takeaways | retire duplicate recap |
| 65 | S65 | Q&A | sole brief final summary |


## Request coverage and acceptance gates
C01–C23 are in `requests.md`. C02/C03/C06 select the concept-first audience; C04 fixes80minutes; C05/C08 are answered by verified2026 research and corrections; C07 by every layered note. C10 is L01-only. C11 adds safe example-led teaching. C12/C13/C14 retire the opening contents and duplicate endings. C16 preserves the existing backup. C17 requires sparse incremental steps. C18/C19/C20 concern L02 only. C21/C22 govern isolated parallel work and genuine-limit continuation. C23 releases stage4 completion/build after this pointer. C09's sequential-only clause is superseded, but separate lecture commits, brief owner updates and final-course PR remain. No merge order exists.

### Complete comment-to-work coverage
Baseline page/title anchors below refer to the frozen main deck unless marked tech or lifecycle. Final page numbers refer to the proposed sequence above; all packages include the paired notes where applicable. N/A means no new L04 teaching content, not an omitted request.

| Comment | Baseline page / title | Planned slide IDs / concrete response | Package |
|---|---|---|---|
| C01, C02, C03, C06 | Main 1–65, especially p6 “A Working Definition,” p30 “Three Drivers”; tech p3 “Extractability, Formally” | Entire 56-frame concept-first core and paired notes; S06 (p5) gives the operational test, S30 (p19) separates the drivers, formal conditions move to tech S03/S06 rather than crowd the core. | P1–P8 |
| C04 | Main p1 / deck-level duration; baseline pacing and leaf metadata | The listed 56 live IDs (including splits and S66–S69) sum to 80.0 minutes; A–F totals 11/14/13/15/14/13. Tech remains optional. Runtime count updated locally; shared metadata handed to parent. | P1–P8; parent shared-surface handoff |
| C05, C08 | Main p15 “Turning Leakage into a Number,” p57–59 frontier cases; tech p7–10 scaling and p13–14 controls | S15 (p16) corrects rank/probability; S58c (p31), S59d/S68 (p35–36) and S57a–d (p41–44) teach verified 2026 results with bounded claims; tech S07–S10 retired, S13/S14 corrected. | P2, P3, P4, P5, P7, P8 |
| C07 | All 65 baseline main/note pairs | Every live main ID has ordered Message → Explanation → Details and sources, matching title and direct source links. Full source/interpretation detail for S15, S58c, S59d, S57b and S50; all other notes follow the same contract. | P1–P8 |
| C09 | Lifecycle / whole lecture, no single slide | Separate tech ID-only and identifiable L04 content commit; exact-SHA review and owner commit/limit update. Sequential-only clause superseded by C21; final course PR is parent-owned, not authorized from this child. | P8; parent lifecycle |
| C10, C15 | N/A — L01-specific motivation and historical approval | No L04 teaching delta or fresh approval request based on these entries. L04 motivation is separately required by C11/C14; its outline approval is C23. | N/A |
| C11 | Main p5 “The Question,” p13 “The Canary,” p57 “Frontier: Chatbots Recite Books Too” | S05a/b (p2–3), S13 (p14) and S57a–d (p41–44): safe fictional examples and a bounded recent study, without exposed private or protected content. | P1, P2, P5 |
| C12, C13 | Main p62 “Open Problems,” p63 “Practice: Boardroom Questions,” p64 “Key Takeaways,” p65 “Q&A” | Retire S62–S64; S65 (p56) is the single one/two-line final summary. New S69 (p55) is a worked fictional decision record, not a second course checklist/recap. | P6, P8 |
| C14 | Main p2 “Contents,” p3 “Where This Lecture Sits,” p4 “What Is Memorization” | Retire S02–S04. S01 title leads directly to S05a/b (p2–3) motivation, without agenda, course map or opening divider wall. | P1, P8 |
| C16 | Baseline three L04 teaching files and existing immutable course backup | Preserve previous versions already archived by the parent. No backup modification or replacement; validate path-level diff and report preservation. No new slide. | P8 |
| C17 | Main p7 “Degrees of Copying,” p8 “What Extractable Means,” p29 “A Measurable Quantity,” p57–59 frontier cases | Split S07a/b, S08a/b, S29a/b, S57a–d, S58a–c and S59a–d into sparse teaching steps; full split/retirement map above. 56 frames are not a compression quota. | P1, P2, P4, P5; P8 mapping |
| C18, C19, C20 | N/A — L02 recovering-p/binary interactive pages and revised L02 approval | No L04 interactive app or binary randomized-response lesson. Approved L02 files remain unchanged. | N/A; P8 scope check |
| C21, C22 | Lifecycle / isolated parallel batch | L04 branch starts at the shared frozen SHA; only the three owned teaching files, named local assets/checks and own child records may change. Checkpoint genuine limits for parent-coordinated automatic continuation; no shared OUTLINE edits. | P1–P8; parent scheduling/integration |
| C23 | Lifecycle / approved L04 56-frame, 80-minute stages 1–3 | This full stage4 order completes the approved scope. Build starts only at owner's exact plan-v2 pointer; no repeated approval question, no implied implementation approval or merge order. | P1–P8; owner release/review |

Before reporting `work-r1.md`, all must pass:
1. **Exact scope:** diff from the recorded baseline/ID commit touches only authorized paths. Old backup, L01/L02, siblings, shared figures/scripts/OUTLINEs and parent logs are unchanged.
2. **Source and notes:** every content claim/chart maps to EIDs and precise links; no unsupported current-law/current-model assertions. Every retained slide has matched Message/Explanation/Details; source qualifiers agree across title, body, key, alt text and note.
3. **Structure/time:** unique IDs, title parity, counts, order and authored80-minute sum. No opening contents/map/divider wall, no extra compulsory activity and one brief final summary.
4. **Math/numbers:** generator/checker passes, observed/calibrated rates separated, lower-bound direction correct, exposure not probability, exact/near-verbatim criteria and units explicit.
5. **Visual review:** render **every final main and tech page**, inspect at final presentation size for overflow, overlap, bad wraps, unreadable embedded labels, distorted crops and footer/citation collisions. Lint alone is insufficient. Inspect all new crops as files as well as in slides.
6. **Notes rendering:** inspect broad and≈430px narrow widths; representative long technical/source-rich articles include S15,S58c,S59d,S57b,S50. No horizontal overflow or tiny-font workaround. Check every note article structurally, every math block for valid rendering, and local navigation/source links.
7. **Safety/content:** no protected extracted book/photo panels, real identifying data, operational payloads, music/lyrics, hidden copyrighted excerpts, or fabricated “observed” model screenshots. Source PDFs stay scratch-only. Fictional displays are labelled. Preserve existing benign non-teaching asset files unchanged rather than perform broad cleanup.
8. **Reproducibility:** clean deterministic chart regeneration with recorded hashes, repeated checks and all console/resource failures disclosed. Existing baseline issues are identified separately, not hidden as fresh work.

If a factual, argument, scope or total-time change is needed, send it as a plan issue in the report. Necessary readability splits are allowed with time redistribution and full mapping. Review is maximum3rounds; only blocking findings trigger another round. A round ceiling is not a usage/session limit.

## Shared-surface handoff — do not edit shared files
Parent plan-v8 requires a **Shared-surface handoff** section in every `work-rN.md`; update it after each reorder/split. Include:
- Final main/note/tech counts, exact stable-ID and title sequences, block minute sums and local runtime/source total. Map baseline page/ID→new page, including all splits and retirements.
- For root `OUTLINE.md`, complete proposed replacement of the trustworthy-ai course status paragraph to mark L04 revised without falsely marking unrevised siblings. Give any affected topic quick-lookup replacement with actual child `file:line` anchors.
- For `courses/trustworthy-ai/OUTLINE.md`, complete proposed L04 main-table row, supplement-table row and dedicated L04 section. Include audience/mode/80minutes, main/note/tech totals, block names, inclusive final page ranges and exact first-slide-start line anchors. Add source/figure/generator/check paths and their scope. Parent must not infer final lines from this plan.
- Account for all four count locations: shared leaf table/header/section ranges and child runtime count. Child changes only its own runtime/source count; parent later applies shared replacements.
- Give complete tech topic→ID→page mapping and retired scaling/calibration-topic deltas so the parent can replace the obsolete supplement description.
- Search baseline incoming references to L04 main/note/tech and report external file/line/current text→proposed semantic destination, using stableIDs and finalpages. Fix outgoing/local references only inside the three owned teaching files. Do not silently edit L03/L05 or another course.

No separate handoff file is required. Child copies only its own frozen plans/current living records, never parent plan-v8/review-r2 or sibling records. Parent remains atf781750 until a separate accepted-child integration order. No PR, integration or merge is authorized.

## Limit checkpoint
If an actual provider/session limit occurs, record exact branch/head, completed packages, remaining safe action, affected worker and a provider-reported reset if available; do not invent one. Parent's gated continuation schedule handles an eligible fresh session without duplicate live workers. Missing approval or a review ceiling cannot be bypassed as a usage reset. No limit is asserted by this work order.
