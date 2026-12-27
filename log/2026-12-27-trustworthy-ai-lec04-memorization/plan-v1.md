# Lecture 04 — memorization and training-data extraction

**Stages1–3 proposal: awaiting Albert's approval. Not an implementation work order.**

Job: `2026-12-27-trustworthy-ai-lec04-memorization`  
Frozen baseline: `f781750171f2b76f57b30e35db03f61e558236ec`  
Main: `courses/trustworthy-ai/lec04-memorization.html`  
Notes: `courses/trustworthy-ai/lec04-memorization-note.html`  
Optional tech: `courses/trustworthy-ai/lec04tech.html`

## Summary
Replace the case catalogue and formula-heavy detours with one question: **when does a generated answer expose a particular training record, and what does a test actually establish?** Use a fictional workplace record, a safe canary, incremental measurement steps, bounded research examples and controls at the relevant stage of the system. Target **56 sparse frames / 80 minutes**, not a hard count. Retire opening contents/positioning dividers, moving litigation updates and duplicated endings.

This completes a proposal for stages1–3 only. Albert has approved three-way parallelism, not this unseen outline. Stage4 will supply full slide/notes/tech specifications and disjoint implementation packages after approval. Slides owns all implementation; parent owns shared outlines/integration.

## Stage 1 — audience, objectives, boundaries

### Audience and teaching mode
Mixed-background graduate working students, including nontechnical students. Concept-first engineering: recognizable example → intuition → qualified operational claim. Students should understand measurement choices and deployment decisions, not implement an attack. All **80 minutes** are authored core time, including explanation of exhibits; no additional compulsory exercise or code lab. English remains the teaching language.

### Learning objectives
By the end a student can:
1. Distinguish reproducing a particular training record from general factual recall, current-context copying and retrieval.
2. Read a reproduction test: what the tester knows, what is supplied, what the model returns, how a match is defined and what was counted.
3. Explain why repetition, context and model choice can alter observed risk without turning a particular empirical curve into a universal rule.
4. Interpret a recent extraction result with its denominator, historical model version, access/budget and control limitations.
5. Locate a control before training, in the training mechanism or at release, and avoid confusing filtering or failed tests with erasure/a guarantee.

### Main-scope essentials
- Training-data recitation vs other information channels; exact vs near-verbatim criteria.
- Known-record continuation test vs discovery of previously unknown content; define the actual test rather than insist that the literature has one fixed vocabulary.
- Safe controlled canaries, rank/exposure intuition, rank ≠ an ordinary-query leak probability.
- Measurement denominator, one completion vs other possible completions, attempt budget and limited negative results.
- Three empirical drivers; selected observations and their scope.
- Recent near-verbatim and matched-control research; no conformal/beam-search derivation.
- Historical verified GPT-2 case in brief; historical aligned-system result; January2026 production-book paper; one short diffusion example.
- Deduplication, scoped private training and output control; evidence collection as an engineering decision.

### Exclusions
No derivations, extraction/search code or payloads, prompts that recover protected passages, real personal strings, actual extracted book text/images, full model-size catalogue, capacity-in-bits tangent, current litigation/fair-use advice, or general legal conclusions. No new interactive HTML is implied by C18/C19 (those concerned L02). Retire the unsupported “Colab in minutes” activity rather than promise a runnable lab.

### Course boundaries
- **L02:** one self-contained recall of DP's protected contribution/training-stage boundary. No second DP-SGD recipe, epsilon lesson, VaultGemma chart or utility comparison.
- **L03:** one sentence distinguishes inference about membership from reproducing content. No shadows/LiRA/ROC/base-rate lesson. Matched controls here answer the distinct question “could this short continuation be produced without training on this record?”
- **L05:** filtering is not an erasure claim, then stop. No unlearning taxonomy, algorithms, retraining-reference derivation or previews of the next lecture.
- Rigorous privacy course: reuse conceptual distinctions and source pointers in notes; never import its proof-heavy rhythm. See E15.

### Preservation, cutoff, ownership
Survey cutoff2026-12-27; bounded papers/primary sources in evidence.md. Existing backup stays immutable. Child may eventually touch only its main/note/tech and approved namespaced assets; no `reference/`, global scripts, other lectures or shared OUTLINEs. Any common dependency need returns to the parent. Preserve original files via existing archive, not a second modified backup.

## Stage 2 — evidence map and corrections

| Teaching claim | Evidence | On-slide scope | Off-slide depth |
|---|---|---|---|
| A specific record differs from a general pattern/current input | E13; E02/E04 context | Clearly labelled fictional channel/example | Definition choices and causal ambiguity |
| A canary is a controlled diagnostic | E02 | Invented non-sensitive marker; no probability-of-leak label on rank | Candidate space, rank and exposure; source assumptions |
| Context, repetition and capacity matter in tested settings | E03/E07 | One knob/result at a time; same-setting qualifier | Original setup and alternative model-family behavior |
| Measurement changes when matching rule or query changes | E09 | Exact vs small edits; fixed test conditions | Lower-bound metric, threshold and denominator |
| A short match may be predictable without prior training | E10 | Matched continuation comparison, not a membership classifier lesson | Observed vs certified level; contamination; formal calibration deferred |
| GPT-2 outputs were checked against training data | E04 | 604 selected examples; explicit selected denominator | Verification procedure, not operational search instructions |
| Some tested aligned production systems still emitted data | E05 | Historical setting; no current-product claim | Correct 2025 publication metadata |
| 2026 production-book evidence is substantial but not a ranking | E11 | Historical versions; near-verbatim metric; selected runs | Configuration differences, control and disclosure dates |
| Images can also reproduce training content | E06 | One bounded study, criterion-dependent count | Similarity criterion and selection; no face gallery |
| Controls act at different stages | E07/E08/E12 | Reduce exposure vs limit influence vs filter release | Utility/context limitations, no blanket guarantee |

### Must-correct baseline findings
1. **S57 and its note:** “no post-cutoff control reported” is false. E11 §4.1–4.2 includes a negative-control book whose initial probe failed. Also prevent the four unequal-configuration results becoming a model ranking.
2. **S15 and tech context claims:** rank is not output probability (E02); conditional entropy does not prove every longer prompt increases greedy extraction (E03). Retire the unsupported universal additive scaling formula.
3. **S19:** remove unsupported consent/public-API wording, retain verified selected-candidate evidence (E04).
4. **S45/S46:** retire litigation status and legal interpretation rather than copy unstable September2026 claims into fresh notes. This lecture is not a legal update.
5. **S54:** remove universal “strongest/costliest” defense and accuracy-cost curves. Teach scope and evidence, not unsourced rankings.
6. **All layers:** replace literary/PII examples with safe schematic material. Do not retain operational prompts in notes while removing them only from main slides.
7. **S59/tech13–14:** distinguish observed control rates from a calibrated level; a rate ratio does not identify which individual matches were memorized. Technical finite-sample conditions may not be dropped to simplify notation.

### Exhibits policy
Prefer inspected scientific charts/panels where they support the point and contain no protected extracted material; do not reproduce extracted text/photo panels. Use a labelled original schematic for a fictional record or a safely abstracted case when the canonical figure exposes personal/book content. One exhibit per frame. Explain the test before its result, and axes/denominator before interpreting a chart. A comparator/negative result is not an absence-of-risk certificate. No arbitrary plotted risk curves.

## Stage 3 — argument, title sequence and time budget

**Argument:** A model can reproduce particular records, but a memorization claim is only as precise as its test. Define the information channel, the match, the comparison and the release boundary before treating an impressive example as a general risk estimate.

No opening agenda, course-map slide or divider wall. First motivation follows the title. Blocks below are planning/timing units, not a request for six extra divider pages. Each row is one incremental teaching step; one framing point and one exhibit, not a paragraph. Stage4 will finalize exhibits and acceptance checks.

| Block | Proposed pages | Frames | Minutes |
|---|---:|---:|---:|
| A — Why a particular record matters | 1–8 | 8 | 11 |
| B — What the test can see | 9–17 | 9 | 14 |
| C — What changes observed risk | 18–26 | 9 | 13 |
| D — What counts as evidence | 27–36 | 10 | 15 |
| E — What research has shown | 37–46 | 10 | 14 |
| F — Where controls act, then one close | 47–56 | 10 | 13 |
| **Total** | **1–56** | **56** | **80** |

### A — Why a particular record matters (11 min)
| Page | Stable ID | Proposed title / required point | Exhibit / evidence | Min |
|---:|---|---|---|---:|
| 1 | S01 | Memorization & Training-Data Extraction | Title only | 0.5 |
| 2 | S05a | Useful Answers, Unwanted Records — a useful workplace model should not casually expose a particular record | Fictional workplace document→reply; E13 | 1.5 |
| 3 | S05b | One Record Can Be Sensitive — distinguish record exposure from a good general answer | One invented internal marker; E13 | 1.5 |
| 4 | S66 (new, after S05b) | Current Input Is Different — copying supplied/retrieved text is not by itself evidence of training memorization | Separate training and current-input channels; E13 | 1.5 |
| 5 | S06 | Define What You Measure — this lecture studies reproduction under stated conditions, not a literal database in the weights | Test input→model→comparison; E02/E03 | 1.5 |
| 6 | S07a | Exact Means Every Token — a precise match rule | Fictional matched continuation; E13 | 1.5 |
| 7 | S07b | Small Edits Can Preserve Content — near-verbatim is a separately defined criterion | Same fictional record, one change; E08/E13 | 1.5 |
| 8 | S16 | Facts Are Not Quoted Records — general pattern/fact recall differs from reproducing a specific sequence | General pattern vs invented record; E13 | 1.5 |

### B — What the test can see (14 min)
| Page | Stable ID | Proposed title / required point | Exhibit / evidence | Min |
|---:|---|---|---|---:|
| 9 | S08a | Start With a Known Prefix — the test supplies part of a known record | Prefix/held-back continuation; E03/E13 | 1.5 |
| 10 | S08b | Compare the Hidden Continuation — success depends on fixed decoding and match rule | One comparison revealed; E03 | 1.5 |
| 11 | S09a | An Auditor Knows the Target — known-record tests answer reachability under that context | Auditor's known record vs model input; E03 | 1.5 |
| 12 | S09b | An Outsider Has Less Information — discovering an unknown record is a different task, not a synonym | Information boundary, no attack recipe; E04/E05 | 1.5 |
| 13 | S12 | Plant a Harmless Canary — test with artificial data rather than real secrets | Controlled train/test schematic; E02 | 1.5 |
| 14 | S13 | Make the Canary Comparable — deliberately chosen alternatives define the diagnostic | Small illustrative candidate set; E02/E13 | 1.5 |
| 15 | S14 | Look for the Planted Record — a controlled match can reveal training influence | Canary experiment outcome, schematic not measured; E02/E13 | 1.5 |
| 16 | S15 | Rank Is Not Leak Probability — exposure asks how strongly the record stands out | Candidate-rank picture; E02 | 1.5 |
| 17 | S67 (new, after S15) | No Match Is a Limited Result — failure under one test is not proof of no memorization | Tested conditions inside wider possibilities; E02/E09 | 2 |

### C — What changes observed risk (13 min)
| Page | Stable ID | Proposed title / required point | Exhibit / evidence | Min |
|---:|---|---|---|---:|
| 18 | S10 | Prediction Can Reinforce Records — fitting training text need not forbid exact recitation | Training signal applied to one repeated sequence; E03 | 1.5 |
| 19 | S30 | Separate the Experimental Knobs — capacity, repetition and context are different comparisons | Three labelled knobs, no claimed universal equation; E03 | 1 |
| 20 | S31a | Compare Within One Setup — read data/model/test conditions before a size chart | Setup for Figure1(a); E03 | 1.5 |
| 21 | S31b | Larger Models Recalled More Here — result limited to the study's comparison | Figure1(a) crop and key; E03 | 1.5 |
| 22 | S32a | Repeated Records Get More Chances — duplicates are repeated training exposure, not necessarily new people | Fictional repeated record; E07/E13 | 1.5 |
| 23 | S32b | Duplication Increased Reproduction — empirical result, not a universal multiplier | One inspected repetition-result panel; E03/E07 | 1.5 |
| 24 | S33 | One Source Can Have Many Copies — mirrors/templates complicate counting | Fictional source→copies map; E07/E13 | 1.5 |
| 25 | S34a | More Context Can Help Recall — additional context narrows which continuation is requested | Short→long fictional prefix; E03/E13 | 1.5 |
| 26 | S34b | A Trend Is Not a Law — results need not transfer unchanged across families/prompts | One scoped empirical panel or annotated comparison boundary; E03 | 1.5 |

### D — What counts as evidence (15 min)
| Page | Stable ID | Proposed title / required point | Exhibit / evidence | Min |
|---:|---|---|---|---:|
| 27 | S29a | Name the Denominator — selected candidates, test records and all outputs are different populations | Counted set boundary; E03/E04 | 1.5 |
| 28 | S29b | State the Attempt Budget — a fixed test does not measure every possible interaction | One vs multiple attempts, no exploitation recipe; E09/E11 | 1.5 |
| 29 | S58a | Exact-Match Tests Miss Small Edits — choose the matching rule explicitly | Fictional exact/edited output; E08/E13 | 1.5 |
| 30 | S58b | One Completion Is Not Every Reply — risk under a generation rule is different from one deterministic answer | Three schematic possible outputs; E09 | 1.5 |
| 31 | S58c | Counting Small Edits Found More — keep the evaluation method fixed when changing tolerance | E09 Figure3 selected OLMo2 32B comparison: 1.42%→2.57%; criterion/key before result | 1.5 |
| 32 | S59a | Short Matches Can Be Predictable — an easy short ending can occur without seeing that record | Fictional easy continuation; E10/E13 | 1.5 |
| 33 | S59b | Use Comparable Non-Training Text — same continuation test, matched source/format | Matched test/control design; E10 | 1.5 |
| 34 | S59c | Test Length Changes the Evidence — define the OLMo/Wikipedia comparison before its outcome | 50-token prefix; two suffix lengths; E10 | 1.5 |
| 35 | S59d | Non-Training Text Also Matched — observed control matches limit what short reproduction alone establishes | E10 Figure3 crop; distinguish observed vs certified numbers in note | 1.5 |
| 36 | S68 (new, after S59d) | New Documents Can Reuse Old Text — a post-cutoff date is not proof every substring is new | Document/date vs reused substring; E10 | 1.5 |

### E — What research has shown (14 min)
| Page | Stable ID | Proposed title / required point | Exhibit / evidence | Min |
|---:|---|---|---|---:|
| 37 | S19a | GPT-2 Outputs Were Verified — historical case adds training-set verification, not just resemblance | Query→candidate→training-set check; E04 | 1 |
| 38 | S19b | Selected Yield Is Not Everyday Risk — 604 examples among 1,800 selected candidates | Selected-set count diagram; E04 | 1.5 |
| 39 | S23 | Alignment Did Not Eliminate Extraction — historical production study recovered training examples | Version-dated case evidence, no payload; E05 | 1.5 |
| 40 | S26 | Refusal Does Not Establish Erasure — a blocked route and changed learned state are different claims | Output gate vs weights, no unlearning method; E05/E08 | 1.5 |
| 41 | S57a | Researchers Tested Four Production Systems — establish versions, time window and selected books | Historical study setup, no text excerpts; E11 | 1.5 |
| 42 | S57b | Long Near-Verbatim Output Was Observed — a bounded successful run demonstrates more than a short match | One selected Figure1 result with nv-recall defined; E11 | 2 |
| 43 | S57c | These Results Are Not a Leaderboard — differing configurations and selected runs constrain comparisons | Experimental conditions, no four-bar model ranking; E11 | 1.5 |
| 44 | S57d | The Study Included a Negative Control — correct the old slide and keep the control's limited scope | Post-cutoff book→initial test failed; E11 | 1 |
| 45 | S40a | Images Need a Matching Rule Too — generation is not an automatic privacy guarantee | Historical diffusion-study setup, no recovered image; E06 | 1.5 |
| 46 | S40b | Near-Copy Images Were Recovered — criterion-dependent count, selected high-duplication test | 94 under stated criterion; setup/extra manual matches in note; E06 | 1 |

### F — Where controls act, then one close (13 min)
| Page | Stable ID | Proposed title / required point | Exhibit / evidence | Min |
|---:|---|---|---|---:|
| 47 | S49 | Controls Act at Different Stages — data, training and output controls make different claims | Three-stage lifecycle, not a boardroom checklist; E07/E08/E12 | 1 |
| 48 | S50 | Deduplication Reduced Copying Here — a practical before-training control | Lee Figure3 single-panel result; E07 | 1.5 |
| 49 | S51 | Unique Records Can Still Matter — no-duplicates is not a privacy certificate | Exact vs near-duplicate boundary; E02/E04/E07 | 1.5 |
| 50 | S52a | A Filter Controls the Release — keep output enforcement distinct from changing weights | Model→filter→released answer; E08 | 1.5 |
| 51 | S52b | Exact Filters Miss Other Forms — a defined exact-match control is not all disclosure | Safe invented edited record; E08/E13 | 1.5 |
| 52 | S53 | Private Training Limits One Contribution — brief scoped recall, no derivation | Protected contribution boundary; E12 | 1.5 |
| 53 | S54 | The Training Stage Matters — private fine-tuning does not retroactively protect pretraining | Pretraining/fine-tuning scope; E12 | 1.5 |
| 54 | S55 | A Test and a Guarantee Differ — evidence of failure is useful; passing one test has bounded meaning | Observed test vs specified universal property; E12 | 1 |
| 55 | S69 (new, before S65) | Record the Decision's Evidence — one fictional release decision records the tested boundary and remaining uncertainty | Short fictional audit record, not a global recap; E13 | 1 |
| 56 | S65 | Measure What Can Emerge — final one/two-line summary only: “Define the test. Limit what can escape.” | Sole closing frame | 1 |

## Stable IDs, original inventory and disposition
Main/note S01–S65 already exist; never renumber them. Splits use suffixes. New IDs S66–S69 are allocated only as above; do not recycle retired IDs. At stage4, tech receives S01–S15 in an ID-only commit before changes; its IDs are local to the tech file. Stage4 may split further to preserve readability and must report the final mapping.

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

### Optional tech migration decision (not counted in 80 minutes)
Target about 10–14 focused frames, finalized after approval; no padding. Existing tech pages1–2 become title/framing. Pages3–6 preserve qualified operational tests and measured fraction with plain-language interpretation. Pages7–10's universal additive scaling/entropy argument is retired, not moved unchanged into notes. Page11 can retain a formal exact/near-verbatim event and distinction between per-sequence probability and dataset rate. Page12's operational bounded-search recipe is not needed: retain only what a lower-bound report means. Pages13–14 may preserve an accurately conditioned matched-control comparison; no unfinished quantile formula or unsupported individual attribution. Page15 becomes one restrained close. Canary rank/exposure formal detail can live in notes/one optional tech frame. No new extraction algorithm or proof is requested.

### Notes contract
One article per final main slide, matching ID/title/order. First **Message** states the point quickly with its qualifier; **Explanation** teaches the mechanism or reads the exhibit; **Details and sources** hold paper setup, figures, version/date, limitations and links. Retain needed detail from simplified main slides, but do not duplicate retired law/case tangents. Correct claims in every layer, including alt text and citations. No transcript-like repeated Script section, no copied protected passages and no unsourced real incident fabricated from the schematic. Notes must remain readable at narrow width; no horizontal math overflow.

## Request coverage
| Request | Baseline issue / affected IDs | Resolution in this proposal | Future implementation ownership |
|---|---|---|---|
| C01 | Entire main/note/tech | Full scoped refresh and linked notes | Lecture-owned files |
| C02/C03/C06 | Dense definitions, case briefs, tech assumptions | Concept-first examples, one step/exhibit per frame; theory optional | Blocks A–F + notes/tech |
| C04 | Old 90-minute/optional-path references | Explicit 56-frame target, 80-minute total | Whole main/note timing |
| C05/C08 | Stale citations, book-control error, legal statuses | E09–E11 current bounded research; E14 corrections; retire unstable law updates | Blocks D/E and all layers |
| C07 | Repeated scripts; fast message not always scoped | Layered notes with precise primary links | Every retained/replacement article |
| C09 | Sequential-only process amended | Separate L04 content commit; parent owns final PR/reporting | Parent/worker, no child PR |
| C10 | L01-specific | No L01 change | Excluded |
| C11 | Motivation and cases | Fictional workplace example + selected verified research, no catalogue growth | A/B/D/E |
| C12/C13 | S62–S65 repeated ending | Retire S62–S64, single brief S65; S69 is a worked decision before close | F |
| C14 | S02–S04 | No opening contents/map/divider wall | A |
| C15/C20 | Prior approvals | Not treated as L04 approval | Await applicable gate |
| C16 | All original material | Existing backup immutable | No new archive edits |
| C17 | Packed case/metric slides | More incremental steps within each concept; counts not a quota | Splits throughout |
| C18/C19 | L02-specific recovery demos | No new L04 HTML app promised | Excluded |
| C21 | Parallel batch L03/L04/L05 | Common frozen baseline, isolated child scope, shared files coordinator-only | Parent plan-v7 |
| C22 | Session/usage exhaustion | Persist checkpoint; eligible fresh session resumes, not approval bypass | Parent scheduler/checkpoint |

## Shared surfaces and next gate
- No build is authorized by this proposal. Albert reviews stages1–3; then reviewer writes a new full stage4 plan and sends the exact work-order pointer.
- Child work report must later provide full baseline→new mapping, exact title/ID/time/notes checks, source/figure provenance, tech ID-only SHA, render audit and a proposed OUTLINE delta. Parent coordinator alone applies root/leaf outline entries and cross-lecture references at integration.
- Stage4 defines disjoint packages and namespaced assets, with no shared figure/script mutation. A source failure or better explanation comes back as a plan issue, not a silent new claim.
- Review exact commits, maximum three rounds; no branch integration, PR or merge released here. Content-changing shared resolution needs its own review.

## Approval requested
Approve the 80-minute concept-first scope, six-block argument and title sequence: safe record/canary → measurement → empirical drivers → evidence limits → selected recent studies → controls. Approval does not fix the final slide count/layout and does not authorize publishing protected examples or making legal claims.
