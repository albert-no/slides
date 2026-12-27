# Lecture 02 — full slide, note, technical and interaction work order, version 3

## Changes since plan-v2
Albert's **C20, 2026-12-27 12:22 KST, “yes go ahead”** approves the revised stages 1–3. This version completes stage 4 and **releases implementation**. It retains the approved 57-target-frame / 80-minute argument, including the 24-minute binary block and its three three-minute HTML demonstrations. It adds all per-ID exhibits, note destinations, technical correction instructions, asset provenance, exact generation/check paths, migration and package ownership. E18–E21 complete the bounded source/asset pass; E19 corrects the incomplete description of Apple's Figure 1 after direct visual inspection. No new main topic, approval request, fixed slide cap or extra class time.

**Job:** `2026-12-27-trustworthy-ai-lec02-privacy`  
**Baseline:** `831222472a93aeaa8d46bee4ca6206fda6c49b3f`  
**Branch:** `2026-12-27-trustworthy-ai-lec02-privacy`, create from that exact baseline.  
**Main:** `courses/trustworthy-ai/lec02-privacy-dp.html`  
**Note:** `courses/trustworthy-ai/lec02-privacy-dp-note.html`  
**Optional tech:** `courses/trustworthy-ai/lec02tech.html`  
**New scope:** `courses/trustworthy-ai/demos/rr-recovery/` and `courses/trustworthy-ai/figs/lec02-privacy/`; directly affected root/course OUTLINE entries.  
**State on release:** in-work, review round 0 of 3. This is not approval of unseen implementation.

## 1. Approved argument, audience and boundaries
Graduate working students with varied/nontechnical backgrounds. Concept-first engineering: a concrete example, then intuition, then a qualified guarantee. No probability-course prerequisite; define an update, unit and distribution in ordinary language before using them. The argument is: **useful population patterns can survive randomization, but privacy is a scoped property of the mechanism and release process, not a product label.**

Objectives: distinguish deleting names from controlling a release; explain binary randomized response and recover an estimate of p; read the unit/parameters/release boundary; explain clipping, noise and accounting; distinguish a guarantee from an experiment or provider account. Research cutoff 2026-12-27, not a “latest/best” ranking. L01 supplied model-training/output motivation: adapt its brief safe example, not its whole overview. Adapt privacy-course intuition, not its proof-heavy rhythm or differing adjacency silently. Defer attack-method detail to L03/L04 and unlearning depth to L05; no later-lecture implementation.

**Must:** motivation follows title; no contents or front-divider sequence. One idea/exhibit per frame. More frames are welcome when they expose a step; never shrink type, preserve qualifiers, do not add filler to meet 57. C14 and C12/C13 explicitly override the default anatomy's contents/repeated ending, not global design rules. One brief closing frame, no separate recap/checklist/advertisement. Lecturer-operated fictional demonstrations, not a sensitive student poll, assignment or coding exercise. English retained. No hosting or framework migration requested.

**Budget:** A: 7 frames / 8 min; B: 17 / 24 min; C: 12 / 16 min; D: 10 / 15 min; E: 10 / 16 min; close: 1 / 1 min. Total 57/80. Demonstration time is included, never nine extra minutes. Optional tech and old advanced simulator are outside the taught80. Counts/layouts/titles below are targets and [judgment]; required content, factual qualifiers and total time are must. A necessary split is slides' decision; report the final map and redistribute the same block's time. Argument/scope/fact/time changes return as plan issues.

## 2. Coverage
Baseline page equals numeric main ID; the full original-title inventory appears in §8. Every item below is numbered by Albert's immutable request ID.

| Comment | Baseline page/title or scope | Required resolution / IDs | Package |
|---|---|---|---|
| C01 | All 69 main/note entries | Review/rebuild retained material and matching notes; exact-SHA handoff | P1–P7 |
| C02 | S31 Formal Definition, S54 DP-SGD | Binary example first; concepts in core, formal detail optional | P2–P6 |
| C03 | Case catalogue and dense definition/comparison cards | One point/exhibit, split steps, no font compression | P1–P7 |
| C04 | Old69 frames/~75min | Authored80 min including demos | P7 |
| C05 | S58 Frontier2025–26, S60/S61 | Dated VaultGemma/Apple accounts; no current leaderboard claim | P5 |
| C06 | Delayed practical meaning | Workplace motivation, scope, utility and evidence literacy | P1/P3–P5 |
| C07 | All matching articles | Message → Explanation → Details/linked sources, without duplicate scripts | P1–P7 |
| C08 | E12 errors and old product/legal assertions | Correct all retained layers; retire unverified legal/catalogue claims | P1–P7 |
| C09 | Whole refresh | L02 only, lecture content commit/exact head, review then integration then L03; final course PR later | P7 |
| C10 | L01 motivational overview | No L01 edits; L02 remains full80 min | P7 |
| C11 | Examples permitted | Select instructive examples, not a headline catalogue | P1/P5 |
| C12 | S66–S69 endings | Retire redundant ending blocks | P7 |
| C13 | S69 closer | One/two-line summary only | P7 |
| C14 | S02 Contents/S03 map/S04 divider | Retire; S05a motivation directly after title | P1/P7 |
| C15 | Parent scaffold approval | Preserve audience/topic sequence and sequential gates | P7 |
| C16 | Pre-refresh original | Existing backup remains immutable; no overwritten originals | P7 |
| C17 | Multi-step compact frames | Split setup, process, result and interpretation throughout | P1–P6 |
| C18 | Recovering p | Three focused HTML pages at S74/S75/S76, static fallbacks and browser checks | P2 |
| C19 | Binary case | S44a–S47b plus S73–S76 in taught core, arithmetic visible | P2 |
| C20 | Revised stages 1–3 | Release this complete work order; no redundant approval question | P7 |

## 3. Common slide and note contract
- Every content spec below is **must** for point, required content/qualifiers, evidence and acceptance. Proposed wording/layout is **[judgment], slides decides**. Components are suggestions only. Main title/closer are structural exceptions to a content exhibit.
- Every active main ID has one note article in the same order/title, including suffixes. First **Message** gives the immediate teaching point and its necessary qualifier. **Explanation** tells how to read the exhibit and teach the step. **Details** hold deeper explanation, limitations, setup and precise linked source/section/figure. No repeated takeaway line or two duplicate full scripts. Notes are allowed to be long; keep them navigable and readable on a narrow screen.
- Per-spec “Note/tech” below adds obligations to that common structure. Exact evidence URLs/locators are in `evidence.md`, which accompanies this plan. Do not cite this plan as evidence. Include figure treatment in the citation and label invented data/diagrams as illustrative.
- Required factual qualifications stay on main even when notes elaborate. Every layer (including alt text) must agree. Terms such as expected, observed, estimate, probability, percent and percentage point are not interchangeable.
- Notes may link optional tech/other lectures by final IDs/pages. Main remains self-contained, not “see next week/tech.” Core demo links are actions at a teaching step, not substitutes for the on-slide explanation.

## 4. Main sequence and per-ID specs
| Target page | Block | ID | Proposed title [judgment] | Minutes | Evidence |
|---:|---|---|---|---:|---|
| 1 | A | S01 | Privacy & Differential Privacy | 0.25 | E01 |
| 2 | A | S05a | Useful Trends, Private Records | 1 | E02/E11 |
| 3 | A | S05b | The Output Is a Release | 1 | E02/E04 |
| 4 | A | S07a | A Language Model Was Tested | 1 | E04 |
| 5 | A | S07b | Training Text Reappeared | 1 | E04 |
| 6 | A | S12 | Names Are Not the Whole Identity | 1.5 | E05/E13 |
| 7 | A | S14 | Movie Ratings Linked Two Profiles | 2.25 | E05/E13 |
| 8 | B | S21 | A Guarantee Needs a Mechanism | 1 | E02/E03 |
| 9 | B | S44a | The Unknown Is a Fraction | 1 | E15 |
| 10 | B | S44b | Only Reports Leave the Respondent | 1 | E03/E15 |
| 11 | B | S45a | A 50% Chance of Truth | 1 | E03/E15 |
| 12 | B | S45b | Otherwise, Let a Coin Answer | 1 | E03/E15 |
| 13 | B | S45c | Yes Can Come from Either Truth | 2 | E03/E15 |
| 14 | B | S73 | Two Sources of Reported Yes | 1 | E15 |
| 15 | B | S74 | From p to Reported Yes | 3 | E15/E17 |
| 16 | B | S46a | The Collector Sees 70% Yes | 1 | E15 |
| 17 | B | S46b | Subtract the Random Yes Baseline | 1 | E15 |
| 18 | B | S46c | Undo the Half-Strength Signal | 1 | E15 |
| 19 | B | S46d | 90% Is an Estimate, Not Certainty | 1 | E15 |
| 20 | B | S75 | Recover p from the Reports | 3 | E15/E17 |
| 21 | B | S47a | Another Survey, Another Estimate | 1 | E16 |
| 22 | B | S76 | Larger Samples Usually Look Steadier | 3 | E16/E17 |
| 23 | B | S47b | Privacy Costs Statistical Precision | 1 | E03/E16 |
| 24 | B | S41 | Population Patterns Can Remain Visible | 1 | E02/E03 |
| 25 | C | S25 | Limit What Your Contribution Adds | 1 | E02/E03 |
| 26 | C | S26a | Choose the Protected Unit | 1 | E02/E03 |
| 27 | C | S26b | Change Just That Unit | 1 | E02/E03 |
| 28 | C | S38a | Randomized Outputs Have a Distribution | 1 | E03/E15 |
| 29 | C | S38b | Compare Distributions, Not Two Draws | 1 | E03/E15 |
| 30 | C | S33a | Epsilon Sets a Probability Bound | 1 | E02/E03 |
| 31 | C | S33b | Smaller Epsilon, a Tighter Bound | 1 | E02/E03 |
| 32 | C | S36 | Epsilon Is Not a Leak Percentage | 1.5 | E02/E03 |
| 33 | C | S70 | One Record Is Not One Person | 1.5 | E02/E11 |
| 34 | C | S71 | Repeated Releases Need a Combined Budget | 2 | E03 |
| 35 | C | S37 | Reuse Private Outputs, Not Raw Data | 2 | E03 |
| 36 | C | S40 | DP Does Not Erase Prior Knowledge | 2 | E02 |
| 37 | D | S22 | Different Controls Protect Different Things | 1.5 | E02 |
| 38 | D | S72a | Central DP: The Collector Adds Noise | 1.5 | E02 |
| 39 | D | S72b | Local DP: The Device Randomizes First | 1.5 | E02/E15 |
| 40 | D | S49 | Bound One Contribution First | 1.5 | E03/E06 |
| 41 | D | S43 | Match the Noise to the Bound | 1.5 | E03 |
| 42 | D | S52 | Training Aggregates Small Updates | 1.5 | E06 |
| 43 | D | S54a | Clip Each Example’s Update | 1.5 | E06 |
| 44 | D | S54b | Noise Protects the Bounded Aggregate | 1.5 | E06 |
| 45 | D | S54c | Account for the Whole Training Run | 1.5 | E06 |
| 46 | D | S59 | Private Fine-Tuning Has a Boundary | 1.5 | E07/E09 |
| 47 | E | S60a | VaultGemma Pretrained with DP | 2 | E07 |
| 48 | E | S60b | A Sequence Is Not a Person | 1.5 | E07 |
| 49 | E | S60c | The Test Checked Model Continuations | 1.5 | E07 |
| 50 | E | S60d | No Memorization Detected in This Test | 1.5 | E07 |
| 51 | E | S56a | Utility Needs a Defined Task | 1 | E07 |
| 52 | E | S56b | VaultGemma Scored Lower on BoolQ | 1.5 | E07 |
| 53 | E | S61a | Apple Learns Aggregate Usage Trends | 2 | E08 |
| 54 | E | S61b | Synthetic Data Still Needs Privacy Protection | 1.5 | E08 |
| 55 | E | S62a | An Audit Can Challenge a Claimed Bound | 2 | E02 |
| 56 | E | S62b | An Unsuccessful Attack Is Not a Proof | 1.5 | E02 |
| 57 | Close | S69 | Useful Patterns, Limited Individual Influence | 1 | E02/E03 |

### S01 · target p1 · Privacy & Differential Privacy
- **Point [must]:** Open a full topic lecture about privacy of released information.
- **Exhibit [must]:** Structural title; no agenda.
- **On slide [must]:** Lecture number and topic only.
- **Note/tech [must]:** One-line scope and 80-minute budget; no duplicate overview.
- **Evidence:** E01. **Suggested component [slides decides]:** title-slide. **Time:** 0.25 min.
- **Acceptance [must]:** Motivation is the very next frame.

### S05a · target p2 · Useful Trends, Private Records
- **Point [must]:** A useful workplace trend does not require publishing everyone’s answer.
- **Exhibit [must]:** Fictional employee survey feeding a group trend, with raw answers visibly separate.
- **On slide [must]:** Invented workplace yes/no question and aggregate goal; no personal records or participation request.
- **Note/tech [must]:** Explain the working-student relevance and why the collector’s question differs from exposing an individual; E11 is fictional.
- **Evidence:** E02/E11. **Suggested component [slides decides]:** diagram-flow. **Time:** 1 min.
- **Acceptance [must]:** One practical question is understandable without DP jargon.

### S05b · target p3 · The Output Is a Release
- **Point [must]:** A statistic or model output can carry information beyond the raw-data boundary.
- **Exhibit [must]:** Simple raw records → analysis/model → released output diagram, release boundary labelled.
- **On slide [must]:** Name the output as a release; raw data need not be directly downloadable.
- **Note/tech [must]:** Distinguish data access/security from information in an output; connect to training-data example without repeating L01.
- **Evidence:** E02/E04. **Suggested component [slides decides]:** diagram-flow. **Time:** 1 min.
- **Acceptance [must]:** No claim that hiding names/access alone guarantees safe outputs.

### S07a · target p4 · A Language Model Was Tested
- **Point [must]:** Researchers tested whether a language model could emit training text.
- **Exhibit [must]:** Safe model-input/output schematic adapted read-only from the approved L01 example; no extracted personal strings.
- **On slide [must]:** GPT-2, text-generating model; historical2021 research test; setup before result.
- **Note/tech [must]:** E04 venue paper Fig1/§6; explain training text versus new output, selected candidate procedure at a high level; no extraction instructions.
- **Evidence:** E04. **Suggested component [slides decides]:** diagram-flow. **Time:** 1 min.
- **Acceptance [must]:** Model/task/date are introduced before the finding; not a current-product breach.

### S07b · target p5 · Training Text Reappeared
- **Point [must]:** Some tested outputs reproduced training material.
- **Exhibit [must]:** Same safe schematic now showing a match marker between fictional/redacted training and output text; labelled illustrative.
- **On slide [must]:** Verbatim training text found in the study; historical selected test.
- **Note/tech [must]:** E04 limits; if counts appear,604 unique memorized examples from1800 inspected candidates, not all queries. Necessary model-memory context from retired S06 belongs here.
- **Evidence:** E04. **Suggested component [slides decides]:** diagram-flow. **Time:** 1 min.
- **Acceptance [must]:** No identifying source screenshot, leak-frequency extrapolation or “model contains a database” claim.

### S12 · target p6 · Names Are Not the Whole Identity
- **Point [must]:** Removing names still leaves patterns that can connect records.
- **Exhibit [must]:** Invented unnamed profile with ratings/dates, linked conceptually to a public profile.
- **On slide [must]:** Name removal ≠ protection against every linkage; define linkage in one line.
- **Note/tech [must]:** Introduce auxiliary/background information; distinguish a possible link from proof all anonymization fails. E05/E13.
- **Evidence:** E05/E13. **Suggested component [slides decides]:** diagram-flow. **Time:** 1.5 min.
- **Acceptance [must]:** No unsupported population percentage or claim all users were identified.

### S14 · target p7 · Movie Ratings Linked Two Profiles
- **Point [must]:** A real research case linked Netflix ratings with public IMDb information.
- **Exhibit [must]:** Two invented rating profiles connected by matching ratings/dates, labelled illustrative case schematic.
- **On slide [must]:** Netflix movie-rating release; public IMDb profiles; research2008.
- **Note/tech [must]:** E05 exact §5 heading fromE13; explain sparse preferences and dates, what the result demonstrates/does not; omit AOL and unchecked lawsuit outcomes.
- **Evidence:** E05/E13. **Suggested component [slides decides]:** diagram-flow. **Time:** 2.25 min.
- **Acceptance [must]:** One case advances the linkage concept; no tactical re-identification recipe or fabricated result rate.

### S21 · target p8 · A Guarantee Needs a Mechanism
- **Point [must]:** A privacy promise needs a specified randomized process.
- **Exhibit [must]:** Survey question → randomization rule → released report; highlight the rule rather than a list of attacks.
- **On slide [must]:** Introduce randomized response as a way to collect noisy group information.
- **Note/tech [must]:** Transition from historical problems to a mechanism; the toy is a teaching model, not a production secure survey.
- **Evidence:** E02/E03. **Suggested component [slides decides]:** diagram-flow. **Time:** 1 min.
- **Acceptance [must]:** Moves the story forward without another section/title-only frame.

### S44a · target p9 · The Unknown Is a Fraction
- **Point [must]:** p means the unknown fraction/probability of true yes answers.
- **Exhibit [must]:** Fictional population of yes/no answers, one bracket naming p, without sampled counts.
- **On slide [must]:** Define p plainly; simulation truth is not collector knowledge.
- **Note/tech [must]:** E15 model: a randomly sampled respondent has yes probability p; later repetitions draw fresh independent fictional respondents.
- **Evidence:** E15. **Suggested component [slides decides]:** diagram-flow. **Time:** 1 min.
- **Acceptance [must]:** p never means the reported share or branch probability.

### S44b · target p10 · Only Reports Leave the Respondent
- **Point [must]:** The collector receives reports, not truth or secret coin choices.
- **Exhibit [must]:** Respondent boundary containing truth/private coins; only report arrow crosses to collector.
- **On slide [must]:** Clearly label what stays private and what is sent.
- **Note/tech [must]:** No assumption of anonymous transport or total trust elimination; implementation security is separate.
- **Evidence:** E03/E15. **Suggested component [slides decides]:** diagram-flow. **Time:** 1 min.
- **Acceptance [must]:** Every arrow names its information; no truth/coin leakage to the collector.

### S45a · target p11 · A 50% Chance of Truth
- **Point [must]:** Each respondent has a half chance of entering the truthful branch.
- **Exhibit [must]:** First coin/tree step, with other branch deliberately unrevealed.
- **On slide [must]:** 50% truthful branch; individual random chance, not exactly half the class.
- **Note/tech [must]:** Explain coin1 independently for each respondent. Do not say report agrees with truth only half the time.
- **Evidence:** E03/E15. **Suggested component [slides decides]:** diagram-flow. **Time:** 1 min.
- **Acceptance [must]:** The conditional action and probability are clear without the second coin yet.

### S45b · target p12 · Otherwise, Let a Coin Answer
- **Point [must]:** The other half uses an independent fair coin for its answer.
- **Exhibit [must]:** Continue same tree; random-answer branch with yes/no endpoints.
- **On slide [must]:** Otherwise: fair coin chooses yes or no; choice remains private.
- **Note/tech [must]:** E03 §3.2; coin2 independent. Truthful-branch50% differs from75% total truth agreement.
- **Evidence:** E03/E15. **Suggested component [slides decides]:** diagram-flow. **Time:** 1 min.
- **Acceptance [must]:** Complete mechanism is interpretable, with no extra general-q parameter.

### S45c · target p13 · Yes Can Come from Either Truth
- **Point [must]:** A yes report can arise from either true answer.
- **Exhibit [must]:** Two conditional report distributions: true yes gives75% yes/25% no, true no gives25% yes/75% no.
- **On slide [must]:** Both truths can produce the same report; exact75/25 labels.
- **Note/tech [must]:** E15 conditional probability calculation and why this is uncertainty, not an absolute ban on inference; ln 3 proof optional tech S15.
- **Evidence:** E03/E15. **Suggested component [slides decides]:** grid-2. **Time:** 2 min.
- **Acceptance [must]:** Pairs sum100%; no posterior certainty/risk percentage is inferred from the plot.

### S73 · target p14 · Two Sources of Reported Yes
- **Point [must]:** Expected reported yes has two contributions.
- **Exhibit [must]:** Single stacked expected-report bar: p/2 truthful yes plus1/4 random yes.
- **On slide [must]:** Explain contribution labels; r=p/2+1/4 is the one glanceable equation.
- **Note/tech [must]:** E15; quarter derives from half taking random branch times half yes, regardless of p. These are expectations, not known counts.
- **Evidence:** E15. **Suggested component [slides decides]:** math-block. **Time:** 1 min.
- **Acceptance [must]:** The random baseline is not shown as an observed subgroup the collector can identify.

### S74 · target p15 · From p to Reported Yes
- **Point [must]:** Changing simulation p changes the signal, not the quarter baseline.
- **Exhibit [must]:** Static prepared p = .9 mixture45%+25%=70%, with launch link to01-mixing.html.
- **On slide [must]:** Expected report rate70%; true p is a simulation input; demonstration action.
- **Note/tech [must]:** I1 initial state, presets, step/reveal, expected observation and static fallback; 3min includes opening/return.
- **Evidence:** E15/E17. **Suggested component [slides decides]:** diagram-flow. **Time:** 3 min.
- **Acceptance [must]:** Fallback alone teaches the point; all three quantities are labelled and demo is local.

### S46a · target p16 · The Collector Sees 70% Yes
- **Point [must]:** The collector starts with an observed report fraction.
- **Exhibit [must]:** Fictional survey result badge/bar labelled70% observed reported yes.
- **On slide [must]:** 70% observed, not expected; p remains unknown.
- **Note/tech [must]:** No invented sample size needed for this arithmetic example; distinguish this hypothetical observation fromI1’s expectation.
- **Evidence:** E15. **Suggested component [slides decides]:** highlight. **Time:** 1 min.
- **Acceptance [must]:** Neither title nor note states the collector knows true p.

### S46b · target p17 · Subtract the Random Yes Baseline
- **Point [must]:** First remove the known random-yes baseline.
- **Exhibit [must]:** One worked arithmetic step70%−25 percentage points=45%.
- **On slide [must]:** Remaining signal45%; subtract expected baseline, not identified respondents.
- **Note/tech [must]:** Explain the bias correction; no physical removal of25% of the people.
- **Evidence:** E15. **Suggested component [slides decides]:** math-block. **Time:** 1 min.
- **Acceptance [must]:** Percent versus percentage-point units are correct and readable.

### S46c · target p18 · Undo the Half-Strength Signal
- **Point [must]:** Then undo the half-strength truthful signal.
- **Exhibit [must]:** One worked step45%÷0.5=90%, equivalent to doubling.
- **On slide [must]:** Estimated true-yes share90%; label result estimate already here.
- **Note/tech [must]:** The protocol transmits half the population signal in expectation; restate only the operation, not all previous slides.
- **Evidence:** E15. **Suggested component [slides decides]:** math-block. **Time:** 1 min.
- **Acceptance [must]:** A nontechnical lecturer can explain why the factor is2.

### S46d · target p19 · 90% Is an Estimate, Not Certainty
- **Point [must]:** Correct inversion does not make a finite sample exact.
- **Exhibit [must]:** Distinguish observed70% and estimated90%, with unknown true fraction shown separately.
- **On slide [must]:** 90% is an estimate, not certainty.
- **Note/tech [must]:** E15/E16: sampling and response randomization; observed shares outside 25–75% possible, raw estimates outside 0–100% possible. General estimator/SE in tech.
- **Evidence:** E15. **Suggested component [slides decides]:** grid-2. **Time:** 1 min.
- **Acceptance [must]:** No silently clipped estimate or “recovered truth” language anywhere.

### S75 · target p20 · Recover p from the Reports
- **Point [must]:** The same two inverse steps work for any valid observed share.
- **Exhibit [must]:** Static70→45→90 worked flow with link to02-recovery.html.
- **On slide [must]:** Observed share → subtract 25points → double → estimate.
- **Note/tech [must]:** I2 reset/default, then a boundary example if time permits; explain raw out-of-range estimate without calling observation impossible; 3min total.
- **Evidence:** E15/E17. **Suggested component [slides decides]:** diagram-flow. **Time:** 3 min.
- **Acceptance [must]:** 0–100% observed inputs accepted, invalid inputs explained; fallback contains the full lesson.

### S47a · target p21 · Another Survey, Another Estimate
- **Point [must]:** Fresh surveys can give different estimates under the same true p.
- **Exhibit [must]:** Small sequence of reproducible synthetic runs fromI3 data; label each as illustrative, same parameters.
- **On slide [must]:** Fresh fictional respondents each time; estimates vary.
- **Note/tech [must]:** E16 iid population-sampling model, not fixed cohort with exactly np truths; simulation truth is instructor-only context.
- **Evidence:** E16; E21. **Suggested component [slides decides]:** diagram-flow. **Time:** 1 min.
- **Acceptance [must]:** No hand-picked “every run improves” progression.

### S76 · target p22 · Larger Samples Usually Look Steadier
- **Point [must]:** Larger samples usually narrow the estimate distribution.
- **Exhibit [must]:** One generated comparison exhibit: same p = .9, n = 100 and1000, common axes and true-p marker; link03-uncertainty.html.
- **On slide [must]:** Sample size changes typical precision, not a guarantee for each draw.
- **Note/tech [must]:** E21 exactseed/repetitions/generator; axes/relative frequencies, out-of-range mass; I3 run/repeat/compare and fallback; 3min. SE only notes/tech.
- **Evidence:** E16/E17; E21. **Suggested component [slides decides]:** cols. **Time:** 3 min.
- **Acceptance [must]:** Same bins and units, raw support preserved, seed replay works; not presented as measured survey data.

### S47b · target p23 · Privacy Costs Statistical Precision
- **Point [must]:** Randomized response trades precision for limiting individual influence.
- **Exhibit [must]:** Conceptual noisy-report estimate contrasted with direct-answer estimate under the same survey model, no invented numeric performance.
- **On slide [must]:** For this protocol, randomization adds estimation uncertainty.
- **Note/tech [must]:** E03/E16: sampling variability exists even without privatization; private estimator variance versus direct iid mean may be derived in detail, not core. More samples help typical precision, not universal model accuracy.
- **Evidence:** E03/E16. **Suggested component [slides decides]:** grid-2. **Time:** 1 min.
- **Acceptance [must]:** No statement that every DP-trained model must be strictly less accurate.

### S41 · target p24 · Population Patterns Can Remain Visible
- **Point [must]:** A private release can reveal a group pattern without resolving each answer.
- **Exhibit [must]:** Many private reports feeding one aggregate estimate, individual truth still hidden.
- **On slide [must]:** Population pattern ≠ individual answer.
- **Note/tech [must]:** E02/E03: DP does not promise that population correlations or public facts cannot support inference.
- **Evidence:** E02/E03. **Suggested component [slides decides]:** diagram-flow. **Time:** 1 min.
- **Acceptance [must]:** Distinguishes group learning from a no-inference guarantee; not another recap list.

### S25 · target p25 · Limit What Your Contribution Adds
- **Point [must]:** DP limits the extra influence of the declared contribution.
- **Exhibit [must]:** One contribution entering a release process, its change highlighted against unchanged context.
- **On slide [must]:** Spell out differential privacy; limit effect on output probabilities, not hide every fact.
- **Note/tech [must]:** E02 §2.1 / E03 definition; brief history/source from retired S24 optional. No absolute future-proof slogan.
- **Evidence:** E02/E03. **Suggested component [slides decides]:** diagram-flow. **Time:** 1 min.
- **Acceptance [must]:** First formal name follows a process students can describe.

### S26a · target p26 · Choose the Protected Unit
- **Point [must]:** State what one protected contribution is.
- **Exhibit [must]:** One respondent’s binary answer highlighted in fixed-roster survey.
- **On slide [must]:** For the local toy: one respondent’s answer.
- **Note/tech [must]:** E02 §2.4; introduce alternative row/user/sequence units only in detail; no automatic person-level coverage.
- **Evidence:** E02/E03. **Suggested component [slides decides]:** diagram-flow. **Time:** 1 min.
- **Acceptance [must]:** The protected unit is visible, not left to notes.

### S26b · target p27 · Change Just That Unit
- **Point [must]:** Compare two inputs differing only in that declared contribution.
- **Exhibit [must]:** Same fixed-roster survey in two worlds, one bit yes versus no; everything else unchanged.
- **On slide [must]:** One answer changes; this is the toy’s replacement comparison.
- **Note/tech [must]:** E20: distinguish this local-input comparison from add/remove-row and zeroing-out conventions used later. TechS04 gives exact definitions.
- **Evidence:** E02/E03. **Suggested component [slides decides]:** grid-2. **Time:** 1 min.
- **Acceptance [must]:** No symmetric-difference formula claiming replacement and add/remove are identical.

### S38a · target p28 · Randomized Outputs Have a Distribution
- **Point [must]:** Randomization produces a probability distribution over reports.
- **Exhibit [must]:** One true-yes input with possible yes/no reports labelled75/25, using the same toy.
- **On slide [must]:** Distribution = probabilities of possible outputs.
- **Note/tech [must]:** Repeated draws illustrate a law but cannot prove it; probabilities follow the specified mechanism.
- **Evidence:** E03/E15. **Suggested component [slides decides]:** diagram-flow. **Time:** 1 min.
- **Acceptance [must]:** No unspecified smooth bell curve or “two outputs look alike” test.

### S38b · target p29 · Compare Distributions, Not Two Draws
- **Point [must]:** Privacy compares the two output distributions.
- **Exhibit [must]:** Aligned true-yes and true-no75/25 report bars, same axes and redundant encodings.
- **On slide [must]:** Compare probabilities for the same output, not two sampled answers.
- **Note/tech [must]:** E20 proof checks both report outcomes; events in the binary output space are sufficient here. Mere overlap in a generic plot is not DP.
- **Evidence:** E03/E15. **Suggested component [slides decides]:** grid-2. **Time:** 1 min.
- **Acceptance [must]:** Conditional distributions correctly associated with input, with no posterior interpretation.

### S33a · target p30 · Epsilon Sets a Probability Bound
- **Point [must]:** Epsilon bounds how much an output probability can change.
- **Exhibit [must]:** Highlight one probability comparison75% versus25%, factor3.
- **On slide [must]:** Toy: at most3× for either output; epsilon names the probability bound.
- **Note/tech [must]:** PureDP toy epsilon ln 3; general event inequality optional tech S06/S07. A factor3 likelihood comparison is not3× chance of identifying someone.
- **Evidence:** E02/E03. **Suggested component [slides decides]:** math-block. **Time:** 1 min.
- **Acceptance [must]:** Same event and neighbouring input throughout; no “log-odds” misuse.

### S33b · target p31 · Smaller Epsilon, a Tighter Bound
- **Point [must]:** A smaller epsilon demands a tighter probability comparison.
- **Exhibit [must]:** Conceptual allowable-ratio band tightened, labelled a bound rather than measured data.
- **On slide [must]:** Smaller epsilon: tighter bound, all other scope conditions fixed.
- **Note/tech [must]:** Changing the numeric label alone does not make the fixed RR mechanism more private; a different mechanism/configuration is needed. No general-q dashboard.
- **Evidence:** E02/E03. **Suggested component [slides decides]:** diagram-flow. **Time:** 1 min.
- **Acceptance [must]:** Does not suggest the unchanged75/25 mechanism satisfies any smaller epsilon.

### S36 · target p32 · Epsilon Is Not a Leak Percentage
- **Point [must]:** Epsilon is not the probability or percentage of a privacy leak.
- **Exhibit [must]:** One crossed-out interpretation paired with scoped parameter label; brief delta label.
- **On slide [must]:** Not a leak percentage; approximate DP also specifies delta, an additive slack.
- **Note/tech [must]:** E02 §2.2–2.3 / E20 exact inequality and why delta is not generally probability the epsilon cap fails. No universal good-epsilon threshold.
- **Evidence:** E02/E03. **Suggested component [slides decides]:** grid-2. **Time:** 1.5 min.
- **Acceptance [must]:** Necessary warning stays visible; no tiny textbook definition on main.

### S70 · target p33 · One Record Is Not One Person
- **Point [must]:** Several records from one person are several units unless the mechanism says otherwise.
- **Exhibit [must]:** Fictional employee contributing multiple message cards; one-message versus whole-person boundary.
- **On slide [must]:** Record-level ≠ person-level.
- **Note/tech [must]:** E02 §2.4/E11; user-level adjacency/groupprivacy caveats in detail; not all data units are independent.
- **Evidence:** E02/E11. **Suggested component [slides decides]:** diagram-flow. **Time:** 1.5 min.
- **Acceptance [must]:** Figure makes unit mismatch evident without real employee data.

### S71 · target p34 · Repeated Releases Need a Combined Budget
- **Point [must]:** Fresh private releases accumulate a combined privacy cost.
- **Exhibit [must]:** Small chronological release ledger, same protected dataset feeding multiple results.
- **On slide [must]:** Repeated releases need combined accounting; a new day is not a reset.
- **Note/tech [must]:** E03 §3.5 / E20: basic sums ofepsilon/delta with conditions; advanced/accountant detail optional. Synthetic I3 repeats are not queries to real respondents.
- **Evidence:** E03. **Suggested component [slides decides]:** diagram-flow. **Time:** 2 min.
- **Acceptance [must]:** No per-step or daily budget mistaken for total guarantee.

### S37 · target p35 · Reuse Private Outputs, Not Raw Data
- **Point [must]:** Reformatting a private output differs from asking the raw data again.
- **Exhibit [must]:** Fork: released protected number→chart versus raw dataset→new answer; boundary explicit.
- **On slide [must]:** Post-processing uses protected output only; new private access needs accounting.
- **Note/tech [must]:** E03 Proposition 2.1; public fixed data/independent randomness allowed, no fresh protected-data query. Keep conditional nature in Message.
- **Evidence:** E03. **Suggested component [slides decides]:** diagram-flow. **Time:** 2 min.
- **Acceptance [must]:** The figure labels each arrow’s data, including the prohibited hidden raw-data shortcut.

### S40 · target p36 · DP Does Not Erase Prior Knowledge
- **Point [must]:** The guarantee does not erase facts already known or population correlations.
- **Exhibit [must]:** Prior/background knowledge alongside a bounded release, not magically deleted by it.
- **On slide [must]:** DP limits contribution-dependent information, not all inference.
- **Note/tech [must]:** E02 §2.1 / §2.6; distinguish resilience of the scoped guarantee from removal of prior knowledge, correlated sources and other releases.
- **Evidence:** E02. **Suggested component [slides decides]:** diagram-flow. **Time:** 2 min.
- **Acceptance [must]:** No “nobody can guess” or absolute future-proof wording.

### S22 · target p37 · Different Controls Protect Different Things
- **Point [must]:** Security controls and output privacy answer different questions.
- **Exhibit [must]:** Release path with access control/security at input and DP at output boundary; two clearly named roles.
- **On slide [must]:** Protect raw access; limit information in release.
- **Note/tech [must]:** E02 §4.4; encryption/access control are complementary, not replaced by DP; no crypto attack or implementation lecture. Retired PCC product claims not revived.
- **Evidence:** E02. **Suggested component [slides decides]:** diagram-flow. **Time:** 1.5 min.
- **Acceptance [must]:** Not a four-column feature taxonomy or claim that DP secures raw data.

### S72a · target p38 · Central DP: The Collector Adds Noise
- **Point [must]:** Central DP randomizes a release after a collector receives raw inputs.
- **Exhibit [must]:** Respondents→trusted collector raw-data boundary→randomized release.
- **On slide [must]:** Collector sees raw inputs; released result is privatized.
- **Note/tech [must]:** E02 §4.2 / Table 2; raw-data governance/security still required. No unjustified universal local/central error scaling.
- **Evidence:** E02. **Suggested component [slides decides]:** diagram-flow. **Time:** 1.5 min.
- **Acceptance [must]:** Noise location and trust boundary are unambiguous.

### S72b · target p39 · Local DP: The Device Randomizes First
- **Point [must]:** Local DP randomizes before a report reaches the collector.
- **Exhibit [must]:** Same topology, but randomization on each respondent/device and only reports transmitted.
- **On slide [must]:** Device randomizes first; collector receives reports.
- **Note/tech [must]:** E02/E15: simple RR local example; software, randomness and metadata/transport still matter. No “no trust anywhere” slogan.
- **Evidence:** E02/E15. **Suggested component [slides decides]:** diagram-flow. **Time:** 1.5 min.
- **Acceptance [must]:** Contrast is visible without a dense side-by-side mechanism dashboard.

### S49 · target p40 · Bound One Contribution First
- **Point [must]:** Calibrated noise needs a limit on one contribution’s effect.
- **Exhibit [must]:** Illustrative sum with one bounded contribution added/removed; effect limit bracket.
- **On slide [must]:** Bound the declared contribution first; introduce sensitivity in plain language.
- **Note/tech [must]:** E03 §3.3 / E06; sensitivity depends on query, norm and adjacency; formal Δ in tech S11.
- **Evidence:** E03/E06. **Suggested component [slides decides]:** diagram-flow. **Time:** 1.5 min.
- **Acceptance [must]:** Not an unqualified exactly-C/person bound.

### S43 · target p41 · Match the Noise to the Bound
- **Point [must]:** Noise must be calibrated to both sensitivity and the requested privacy bound.
- **Exhibit [must]:** Bounded query→calibrated random noise→released result schematic.
- **On slide [must]:** Random-looking noise alone is not a guarantee.
- **Note/tech [must]:** E03 Laplace/Gaussian specifics in corrected tech S12–14; no arbitrary blur or distribution overlap as proof.
- **Evidence:** E03. **Suggested component [slides decides]:** diagram-flow. **Time:** 1.5 min.
- **Acceptance [must]:** Engineering calibration principle is clear without density formulas.

### S52 · target p42 · Training Aggregates Small Updates
- **Point [must]:** Training combines proposed small model changes.
- **Exhibit [must]:** Examples produce update arrows which combine into a model step.
- **On slide [must]:** Define update as a proposed model change before saying gradient.
- **Note/tech [must]:** E06 §3.1; model training/remembrance context from S53 is needed only here; no optimization prerequisite.
- **Evidence:** E06. **Suggested component [slides decides]:** diagram-flow. **Time:** 1.5 min.
- **Acceptance [must]:** Audience can describe what is aggregated before private SGD appears.

### S54a · target p43 · Clip Each Example’s Update
- **Point [must]:** Clipping limits each example’s update magnitude.
- **Exhibit [must]:** Same update diagram with an oversized arrow shortened to a common norm bound.
- **On slide [must]:** Clip each example’s update; preserves direction when clipping.
- **Note/tech [must]:** E06 Algorithm 1; C fixed/public or privately chosen with accounting, not free tuning; formal norm formula tech S18/S19.
- **Evidence:** E06. **Suggested component [slides decides]:** diagram-flow. **Time:** 1.5 min.
- **Acceptance [must]:** Bounds per-example contribution, not necessarily one person across many records.

### S54b · target p44 · Noise Protects the Bounded Aggregate
- **Point [must]:** Noise is added to the bounded aggregate, not as a substitute for clipping.
- **Exhibit [must]:** Clipped updates→sum→calibrated noise→step; highlight noise responsibility.
- **On slide [must]:** Noise protects the bounded aggregate under stated calibration.
- **Note/tech [must]:** E06: noise-on-sum versus equivalent scaled average; covariance/multiplier/normalization formal tech.
- **Evidence:** E06. **Suggested component [slides decides]:** diagram-flow. **Time:** 1.5 min.
- **Acceptance [must]:** No claim clipping alone or arbitrary noise suffices.

### S54c · target p45 · Account for the Whole Training Run
- **Point [must]:** The privacy claim covers the whole training run.
- **Exhibit [must]:** Repeated bounded/noisy steps feeding one accountant and final released model.
- **On slide [must]:** Clip, noise, account: DP-SGD; expand stochastic gradient descent in note / plain name on first use.
- **Note/tech [must]:** E06 §3.2; sampling, unit, parameters, private validation/tuning releases matter. Accountant is not automatically the same for all training.
- **Evidence:** E06. **Suggested component [slides decides]:** diagram-flow. **Time:** 1.5 min.
- **Acceptance [must]:** Total budget not single step; no implementation certification from recipe.

### S59 · target p46 · Private Fine-Tuning Has a Boundary
- **Point [must]:** A private fine-tune protects its stated fine-tuning data, not unrelated pretraining.
- **Exhibit [must]:** Base model plus private fine-tuning dataset→released model; highlight only the fine-tuning boundary.
- **On slide [must]:** Fine-tuning guarantee has a dataset boundary.
- **Note/tech [must]:** E07 introduction; E09 optional PEPR 2026 abstract only; no empirical performance claims from the abstract. DP can apply at different stages, not only before training.
- **Evidence:** E07/E09. **Suggested component [slides decides]:** diagram-flow. **Time:** 1.5 min.
- **Acceptance [must]:** No retroactive erasure or universally private-model promise.

### S60a · target p47 · VaultGemma Pretrained with DP
- **Point [must]:** Private pretraining has reached a released billion-parameter model.
- **Exhibit [must]:** Model fact card integrated with pretraining→released model boundary, not a leaderboard.
- **On slide [must]:** VaultGemma 1B; 2025 technical report; DP pretraining.
- **Note/tech [must]:** E07 provider report, not independent audit; release September 12 / report v1 October 15; avoid largest/latest marketing.
- **Evidence:** E07. **Suggested component [slides decides]:** diagram-flow. **Time:** 2 min.
- **Acceptance [must]:** The model and training stage are clear before guarantee/test results.

### S60b · target p48 · A Sequence Is Not a Person
- **Point [must]:** VaultGemma’s stated unit is a packed sequence, not a person.
- **Exhibit [must]:** Packed 1024-token sequence bracket versus multiple contributions by one person.
- **On slide [must]:** Sequence-level; epsilon≤2 and delta≤1.1×10^-10; packed 1024 tokens.
- **Note/tech [must]:** E07 §5.2 “Privacy Guarantee” / §5.3: repeats separate units, zeroing-out adjacency; not document/user-level. Define token as text piece, no tokenization tutorial.
- **Evidence:** E07. **Suggested component [slides decides]:** diagram-flow. **Time:** 1.5 min.
- **Acceptance [must]:** Unit and both parameters readable; no singular “person” summary of the guarantee.

### S60c · target p49 · The Test Checked Model Continuations
- **Point [must]:** The memorization test checked whether model continuations matched training text.
- **Exhibit [must]:** Safe 50-token prefix→model→50-token continuation→match check schematic, no actual training text.
- **On slide [must]:** Roughly 1M sampled sequences; exact/near-match test.
- **Note/tech [must]:** E07 §8: corpus-sampled setup,50/50 tokens, approximate edit distance≤10%; tested generations, not all possible prompts.
- **Evidence:** E07. **Suggested component [slides decides]:** diagram-flow. **Time:** 1.5 min.
- **Acceptance [must]:** Method before chart; No extraction details or personal strings needed.

### S60d · target p50 · No Memorization Detected in This Test
- **Point [must]:** This test detected no memorization for the private model.
- **Exhibit [must]:** High-resolution unmodified-data crop of E07 Figure 1; external enlarged key, no reconstructed bars.
- **On slide [must]:** No detections in this test, not proof of zero leakage; x models, y percent/log scale, lower means fewer matches.
- **Note/tech [must]:** E19 identifies the first category, DP Gemma 2 1B, as the report’s private model; zero has no log position. Explain exact/approximate encodings and different recipes.
- **Evidence:** E07; E19. **Suggested component [slides decides]:** cols. **Time:** 1.5 min.
- **Acceptance [must]:** No-detection absence is not an axis-floor value; labels legible; title is qualified; original data never painted over.

### S56a · target p51 · Utility Needs a Defined Task
- **Point [must]:** Utility needs a task and a score before a comparison.
- **Exhibit [must]:** Invented tiny passage→yes/no question→correct answer, labelled illustrative BoolQ-style example.
- **On slide [must]:** BoolQ: yes/no reading comprehension; score percent correct, higher better.
- **Note/tech [must]:** E18 Clark 2019 definition; no actual benchmark item or original-paper results needed. Zero-shot means no worked task examples in the prompt.
- **Evidence:** E07; E18. **Suggested component [slides decides]:** diagram-flow. **Time:** 1 min.
- **Acceptance [must]:** Metric defined before bars; no generalized intelligence score.

### S56b · target p52 · VaultGemma Scored Lower on BoolQ
- **Point [must]:** VaultGemma scored lower on this reported task comparison.
- **Exhibit [must]:** E18 two-bar BoolQ zero-shot comparison, 62.04 versus 68.75, full 0–100 axis.
- **On slide [must]:** Models and score unit; “Different training recipes, not a controlled DP-cost estimate.” Proposed title may state this specific finding.
- **Note/tech [must]:** E07 Table 2 / E18; no universal utility-loss or causal 6.71-point DP-cost claim. Omitted benchmarks do not become an all-task ranking.
- **Evidence:** E07; E18. **Suggested component [slides decides]:** cols. **Time:** 1.5 min.
- **Acceptance [must]:** Exact values/source/table, axis explains the better direction; no invented uncertainty bars.

### S61a · target p53 · Apple Learns Aggregate Usage Trends
- **Point [must]:** Apple describes using noisy aggregate signals to learn usage trends.
- **Exhibit [must]:** Original Genmoji fragments→opt-in devices→noisy aggregates schematic; no canonical figure for this specific stage.
- **On slide [must]:** Define Genmoji briefly; opt-in analytics; attributed company account, 2025, updated 2026.
- **Note/tech [must]:** E08 “Improving Genmoji”; devices report noisy signals; no invented budget, protocol parameter or all-features-shipped claim.
- **Evidence:** E08. **Suggested component [slides decides]:** diagram-flow. **Time:** 2 min.
- **Acceptance [must]:** Not presented as independently verified privacy/performance or universal deployment.

### S61b · target p54 · Synthetic Data Still Needs Privacy Protection
- **Point [must]:** Selecting synthetic data from private signals still needs a privacy boundary.
- **Exhibit [must]:** Crop Apple Figure 1’s device-to-DP-aggregate-selection portion; full figure in note.
- **On slide [must]:** Synthetic candidates; on-device comparison; DP aggregate selection.
- **Note/tech [must]:** E08/E19 full workflow and date; raw emails remain on device in the account; described beta/planned email use, not confirmed all-user rollout. Repeated private-data-based curation requires accounting, not free post-processing of raw data.
- **Evidence:** E08; E19. **Suggested component [slides decides]:** cols. **Time:** 1.5 min.
- **Acceptance [must]:** Crop retains meaning/legibility; no invented real email, synthetic-by-itself privacy claim, or unqualified deployment.

### S62a · target p55 · An Audit Can Challenge a Claimed Bound
- **Point [must]:** An empirical audit can expose evidence against a claimed bound.
- **Exhibit [must]:** Claimed bound beside a test result/check icon connected to investigation, no numerical attack-rate chart.
- **On slide [must]:** Audit: test a privacy claim in a specified setup.
- **Note/tech [must]:** E02 §2.7: empirical lower bounds have assumptions, confidence and delta context; tests can expose implementation/calibration problems. No new attack tutorial.
- **Evidence:** E02. **Suggested component [slides decides]:** diagram-flow. **Time:** 2 min.
- **Acceptance [must]:** No rate is converted directly to epsilon without conditions.

### S62b · target p56 · An Unsuccessful Attack Is Not a Proof
- **Point [must]:** Failure to find a leak does not certify all possible cases.
- **Exhibit [must]:** Finite tested cases subset contrasted with all inputs/output events required by the guarantee.
- **On slide [must]:** No successful attack ≠ proof of DP.
- **Note/tech [must]:** E02 §2.7; proof and implementation checking complement tests; provider statement, test and theorem are different kinds of evidence.
- **Evidence:** E02. **Suggested component [slides decides]:** diagram-flow. **Time:** 1.5 min.
- **Acceptance [must]:** Ends the evidence argument without an extra checklist.

### S69 · target p57 · Useful Patterns, Limited Individual Influence
- **Point [must]:** Summarize the single argument and stop.
- **Exhibit [must]:** Structural close, no new visual catalogue.
- **On slide [must]:** “Useful patterns, limited individual influence.” / “A privacy claim needs a clear scope.”
- **Note/tech [must]:** Brief closing cue only; no repeated takeaways/table/demo list.
- **Evidence:** E02/E03. **Suggested component [slides decides]:** end-slide. **Time:** 1 min.
- **Acceptance [must]:** Exactly one ending; no new subject, activity or second closer.

## 5. Interactive pages and numerical assets [must]
P2 owns the entire binary block and all three pages, avoiding drift between slides, notes and code. This is a standalone local HTML teaching aid, not a new hosted app or production privacy implementation. Preserve the old `demos/rr-simulator.html` and every backup file unchanged.

### I1 — `courses/trustworthy-ai/demos/rr-recovery/01-mixing.html`
- Anchor S74 / target p15, three minutes including navigation. Fixed truthful-branch probability 1/2; otherwise an independent fair coin. Adjust simulation p with a labelled control/presets; reveal truthful contribution p/2 and random-yes contribution 1/4 separately. Reset to p = .9. Prepared result 45%+25%=70% **expected** reported yes.
- Point: known randomization creates a mixture with population signal. True p is a teaching input, not information available to the collector. Contributions are expected shares, not exactly counted subgroups in a finite survey.
- Static fallback S73/S74 carries the same labelled diagram. No autoplay, compulsory answers or controls for unrelated epsilon/advanced theory. A lecturer can traverse presets 0, .5, .9,1 in the allotted slot; notes provide a concise click sequence and expected observation.

### I2 — `courses/trustworthy-ai/demos/rr-recovery/02-recovery.html`
- Anchor S75 / target p20, three minutes. Accept an **observed** report percentage 0–100. Default 70. Reveal subtract 25 percentage points, then double. The output is a raw **estimate** throughout. A true-p answer/control is unnecessary in the inverse view.
- Reset restores the prepared input and unrevealed steps. Empty, nonnumeric and outside 0–100 inputs receive a clear correction message. Observations outside 25–75 are **valid** finite-sample observations: show the raw estimate outside 0–100 with a sampling explanation, not an impossible-observation error. Never silently clip or relabel a projection as the original estimator.
- Point: inversion corrects randomization bias, not sampling uncertainty. Fallback S46a–d/S75 already teaches this. Notes may use a 90% observed example giving 130% raw estimate; explain why the true fraction remains in 0–100 while the raw estimator need not.

### I3 — `courses/trustworthy-ai/demos/rr-recovery/03-uncertainty.html`
- Anchor S76 / target p22, three minutes. Simulation p, positive integer n, run once, repeat bounded batch, reset and replay seed. No general-q/epsilon dashboard. Controls remain responsive; use bounded classroom ranges, with the actual limits clearly stated.
- Fresh iid Bernoulli-p fictional respondents **on every run**, each report following the same independent coin mechanism. Exact individual sampling or tested exact binomial sampling; no hidden normal approximation. This models population-sampling variation plus response randomization, not a fixed cohort with exactly np true answers.
- Distinguish true simulation p, expected report rate r, observed report share and estimated p. A real collector knows only the protocol and reports. One result followed by a distribution of repeated estimates, true-p marker and a text explanation. Compare prepared p = .9, n = 100 versus 1000. A larger sample narrows typical variation, not necessarily the error in each next draw.
- Preserve raw estimates and visibly show out-of-range mass. Plot common bin edges/units and support. Reset/replay restores a reproducible state; a changed parameter cannot leave stale labels or results suggesting a different run. No ongoing animation needed.
- Static S76 fallback uses E21's seeded comparison; S47a can reuse individual runs from the same data. Notes include default state, run/repeat/compare sequence, axes, what to observe, limits and fallback. Fresh synthetic repetitions make no claim about the privacy budget for repeated real-person reports.

### Local files and reproducibility
These are exact scoped targets for a build-ready provenance contract, not a required framework or class structure. A justified equivalent organization is allowed, but report a path substitution explicitly for the evidence register.

| File under `courses/trustworthy-ai/demos/rr-recovery/` | Responsibility |
|---|---|
| `01-mixing.html`, `02-recovery.html`, `03-uncertainty.html` | Three focused pages, directly openable and offline |
| `rr-math.js` | Shared tested forward/inverse/sampling calculations; usable by pages and checks |
| `verify-math.js` | Deterministic calculation, validation, seed and sampling-invariant checks |
| `generate-figures.js` | Regenerate prepared fallback data and comparison using the shared calculations |
| `figure-inputs.json` | E21 parameters, seed, chosen PRNG/sampler, repetitions, bins and output metadata |
| `generated/uncertainty-comparison.svg`, `generated/uncertainty-data.json` | Static comparison and underlying generated data; all outcomes retained |
| Local supporting style/script/README files if needed | Only inside this new folder; README records run/check commands and limitations |

E21 prepared inputs: p = .9; n = 100 and1000; 1000 repetitions each; seed 20261227. Report the seeded PRNG and exact sampling method; reproducibility does not imply cryptographically secure randomness. Expected formulas r=p/2+1/4 and p-hat=2(observed share)−.5. Four p presets and six inverse boundary/examples in E21 must pass. Shared raw-estimate support−.5…1.5; common histogram bins and relative-frequency scale. Do not hide mass or invent Gaussian-looking curves. No empirical simulation is labelled a privacy proof.

### Functional/browser acceptance
1. **Calculation:** p=0,.5,.9,1 gives expected r=.25,.5,.7,.75; observed0,.25,.5,.7,.75,1 gives raw estimates−.5,0,.5,.9,1,1.5. Validate counts, probabilities, finite results and labels/units. Check n=1 and supported upper limit; reject zero/negative/fractional/invalid n if integers are required. Use analytic checks plus deterministic sampling invariants, not a flaky test that every random draw is close to truth.
2. **Interaction:** all reveal/step controls, resets, parameter changes, run/repeat and seed replay work. Tests cover valid out-of-range estimates separately from invalid inputs. State belongs to the labelled parameters. No autoplay. Keyboard order, focus indication, accessible names and sliders are usable; essential information is not hover-only or color-only.
3. **Information boundary:** synthetic inputs only; no network submission, tracking, analytics or collection of respondents' real answers. Core scripts/fonts/assets local. A page must work when opened directly/offline; avoid a module/fetch arrangement that only works under a development server unless the direct-open requirement is also met.
4. **Navigation:** relative links from main and notes work; each demo has a clear return to its correct teaching context using the actual deck navigation mechanism. Check returning does not accidentally advance the wrong slide. New tabs are acceptable if labelled and fallback remains in the original deck. Static fallback does not depend on an iframe or JS simulation.
5. **Real browser:** build/check first, then test each page at classroom/projector, tablet and narrow/mobile widths. Inspect initial, revealed, sampled, reset and boundary states; console errors; readable axes/labels; clipping/overflow; keyboard/focus; touch-sized usable controls. Record exact viewport dimensions/check results and representative captures in the work report. Source/lint alone is insufficient.
6. **Notes/fallback parity:** every demo anchor has quick Message, initial state, what to click/change, expected observation, limitation, fallback and precise source links. The full three-slot sequence stays within nine included minutes, not a second optional lesson.

## 6. Optional technical supplement: numbered exact-baseline instructions
**File for all numbered items:** `courses/trustworthy-ai/lec02tech.html`. Baseline page numbers below refer to the 23 physical frames at 8312224. First assign deck-local **S01–S23** in an **ID-only commit** changing nothing else. These IDs are independent of main IDs. Use suffixes for subsequent splits, never renumber. Target roughly 20 retained frames after pruning/splitting; no fixed count or extra core teaching time.

This is a bounded correctness repair of existing optional detail, not a new theorem survey. All retained formulas must define their variables and conditions. Pair details with the relevant main-note articles named below. Main contains the intuition and the requested binary arithmetic; tech is not its substitute. Titles/layouts marked [judgment]; mathematical corrections are must. Every retained content frame has a mathematical exhibit/diagram; no shrunken formula walls. Retire only the stated redundancy/unsupported assertions, preserve meaningful retained explanations in notes.

1. **S01 / old p1, title.** [judgment] Use “Lecture02 · Technical Supplement” with DP subtitle. Structural title only. NoteS01 states optional use outside 80 min. Acceptance: not a second80-minute lecture. E01.
2. **S02 / old p2, When to Use This.** [judgment] Keep concise framing: optional definitions/calibration/accounting for readers wanting formal detail; not prerequisite homework. One simple main-intuition→formal-detail bridge. Acceptance: not a new opening contents catalogue. E01; note S01.
3. **S03 / old p3, Definition divider.** Retire the divider; the next substantive frame supplies the transition. No lost claim. Final mapping records retirement.
4. **S04 / old p4, Neighboring Datasets.** Current `|D triangle D′|=1` while saying add/remove/replace → distinguish multiset **add/remove one declared row** from **replace one declared row**, with a small two-world exhibit. Do not silently treat replacement as an add/remove distance 1 or a row as a person. Explain the local binary comparison separately. E02 §2.4/E20; detail in note S26b. Acceptance: every formula and example uses its labelled adjacency.
5. **S05 / old p5, What a Reported Epsilon Depends On.** [judgment] Replace dense dual cards with a sparse scoped-claim record: unit, adjacency, release/trust model and accounting scope. Remove generic central/local error rates and historical Apple/Census ranking. Pure-DP group k-epsilon and two-step replacement bounds, if retained, belong in note S70 with **pure-DP** and group assumptions; do not imply the same delta stays unchanged for approximate DP. E02/E20. Acceptance: no four unrelated derivations on one page; split with suffixes if needed.
6. **S06 / old p6, (epsilon, delta)-DP.** Retain the event inequality for all neighbouring D, D′ and measurable output events A, with probability over mechanism randomness. Define the declared symmetric relation, epsilon ≥ 0 and0 ≤ delta<1. Explain pure DP as delta = 0. Use E03 Definition 2.4 / E20, not uninspected historical attributions. NoteS36/S38b holds the full plain-language interpretation. Acceptance: all quantifiers/parameters present and legible.
7. **S07 / old p7, Budget.** Current “log-odds” → **log probability ratio** where probabilities are positive; preferably show the equivalent two-sided pure-DP event inequality to avoid0/0. Epsilon = 1 bounds the multiplicative change by e≈2.72, not the probability of identifying a person. E20. NoteS33a. Acceptance: event held fixed between worlds, no posterior-odds assertion without prior/model assumptions.
8. **S08 / old p8, Delta.** Current “chance the epsilon cap fails” → **additive slack in the event-probability bound**. Remove generic rare-outcome failure-probability and “cryptographically small” rules. If discussing n, name its protected unit and label any heuristic as heuristic, not theorem. Remove “Gaussian needs delta because its tails are unbounded”: Laplace also has unbounded support. E02/E20; note S36. Exhibit: point to the additive term in the same inequality. Acceptance: qualifiers survive every layer, not just the equation.
9. **S09 / old p9, Post-Processing.** Keep the existing short preimage argument for deterministic f, explicitly using **only protected output** (and public fixed context); arbitrary data-independent randomized mapping is also allowed. No new private query is hidden in f. E03 Proposition 2.1 / E20; note S37. Acceptance: proof scope matches the release diagram, without expanding a new proof topic.
10. **S10 / old p10, Mechanisms divider.** Retire; no claim lost.
11. **S11 / old p11, Sensitivity.** Define Δ using the correct norm and neighbouring relation. For scalar count of rows satisfying a fixed property under add/remove one row, change is at most 1. Replace vague “one person” with declared unit. E03 §3.3/E20; note S49. Exhibit: norm expression plus one bounded count example, not multiple tables. Acceptance: no L1/L2 ambiguity or fixed-size row-count example falsely assigned sensitivity 1.
12. **S12 / old p12, Laplace.** Scalar query f with global sensitivity Δ>0, epsilon>0: release f(D)+Lap(Δ/epsilon), define scale. If Δ = 0 is mentioned, treat the constant-query case separately. E03 Theorem 3.6 / E20; note S43. Acceptance: not an arbitrary-scale noise recipe or a vector result with the wrong norm.
13. **S13 / old p13, Why Laplace Works.** Retain the existing short density-ratio/triangle-inequality argument with S12 conditions. State the bounded change before using it. Optional proof detail in note S43; E03 §3.3/E20. Acceptance: steps establish the pointwise ratio/event bound, not just visually overlapping curves. Split if needed rather than compressing type.
14. **S14 / old p14, Gaussian.** Current unrestricted calibration → exact **classical sufficient** statement:0 < epsilon<1,0 < delta<1, c²>2 ln(1.25/delta), sigma≥cΔ₂/epsilon; noise is isotropic Gaussian with per-coordinate standard deviation sigma. E03 Appendix A, Theorem A.1 / E20. Do not label this optimal or valid for every epsilon. NoteS43/S54b holds interpretation. Acceptance: parameter range visible with formula; no tails-only justification.
15. **S15 / old p15, Randomized Response.** Conditional75/25 probabilities and their ratio give pure epsilon ln 3 for the binary-input channel. Keep r=p/2+1/4; **“true p = .90” → “estimate p-hat=.90 from observed .70.”** E03 Claim 3.5 / E15 / E20. NoteS45c/S46d. Exhibit: channel and compact calculation, splitting if needed. Acceptance: expectation/observation not conflated.
16. **S16 / old p16, RR Accuracy.** [judgment] Split **S16a** general mixture/inversion and **S16b** sampling uncertainty. Define0<q<1 as truthful-branch chance (not truth-agreement probability); r=qp+(1−q)/2; p-hat=(observed share−(1−q)/2)/q. The uncertainty step assumes fresh iid Bernoulli-p respondents and n positive integer: SE=sqrt(r(1−r)/n)/q≤1/(2q√n). E20. Epsilon=ln((1+q)/(1−q)) and inverseq=tanh(epsilon/2) may be note-only if density demands; q = 0 uninformative, q = 1 no finite pure-DP bound. Notes S46d/S47a. Acceptance: not a fixed-cohort variance; formulas and endpoints agree with the fixed q = .5 core.
17. **S17 / old p17, Private Learning divider.** Retire; no claim lost.
18. **S18 / old p18, DP-SGD.** Retain formal per-example clipping, Gaussian-noised sum divided by a declared normalization, and model update; define C, noise multiplier, learning rate and sampling setup before interpreting a total guarantee. Follow E06 Algorithm 1: expected lot-size normalization, not silently substituting an observed/random denominator. No claim the displayed recipe certifies every batching scheme. Notes S54a–c provide details; E20. Acceptance: covariance belongs to the sum and scales correctly when averaged; split if density requires.
19. **S19 / old p19, Clip Sets Sensitivity.** Current “exactly C” and free tuning → **at most C for add/remove of one fixed bounded summand; at most 2C for replacement**, before declared normalization/sampling. A threshold selected using private data requires its own valid treatment/accounting. E06/E20; note S54a. Exhibit: triangle-inequality bound, not equality in every dataset. Acceptance: no universally free private hyperparameter selection or person-level overclaim.
20. **S20 / old p20, Composition.** Keep valid basic joint-release sums ofepsilon/delta, including conditional guarantees for adaptive use. Remove the incomplete square-root-only advanced-composition approximation; do not replace it with another unexplained asymptotic. E03 Theorem 3.16 / Appendix B / E20. NoteS71 can link advanced accounting for optional reading. Acceptance: no full-run claim from a one-step number; conditions next to result.
21. **S21 / old p21, Rényi DP.** [judgment] Reframe **“An Accountant Matches the Mechanism”**: accountant receives sampling, noise, unit/adjacency and step count, returns a total bound. Remove unsupported “always tight”/“this is what every moments accountant computes” equivalences. Do not expand a new Rényi-divergence theorem. E06 §3.2 moments-accountant context and E07 §5.3 PLD-accountant example may be explained in note S54c; these are different methods, not interchangeable labels. Exhibit is an input→accountant→total-bound diagram. Acceptance: source-backed role, no unsourced claim all DP-SGD uses the same accountant.
22. **S22 / old p22, Where to Go Deeper.** Retire the extra ending. Move useful precise reading links into relevant note Details and outline, not an additional main/supplement recap.
23. **S23 / old p23, closer.** Current “Bound one person then hide them” → [judgment] **“Bound the declared contribution. Account for the released result.”** One brief close, no absolute hiding/person guarantee. E02/E03/E06; note S69 may briefly identify optional supplement purpose. Acceptance: no second closer after this.

## 7. Source/asset readiness and generation ownership
The source register E01–E21 is complete for this work order. This is evidence readiness, not a claim that final assets/code were built or passed tests. All exact source URLs and locators travel in the copied evidence register.

- **P1 safe history exhibits:** approved L01 semantics may be read/adapted without editing L01. No identifying GPT-2 screenshot; invented linkage profiles visibly labelled. These safety/clarity schematics do not pretend to reproduce empirical data. E04/E05/E13.
- **P2 binary:** ordinary concept diagrams/worked arithmetic have no required canonical paper figure. Use exact E15/E20 probabilities. Numerical fallback code/data in the new demo scope, E21 paths. Same mathematical module/checks support interactive and static views. Main links local generated assets; no cross-course edits.
- **P3/P4 concepts:** use labelled original mechanism/boundary schematics, not invented empirical charts. E02/E03/E06. An actual source algorithm box can live in details if useful, but does not replace a concept-first main diagram.
- **P5 memorization:** capture E07 PDF p6 Figure 1 at adequate resolution into `figs/lec02-privacy/vaultgemma-figure1.png`; preserve all plotted data, aspect ratio and essential labels, no painted-over legend or reconstructed zero bar. The old 490×340 asset remains untouched. Render/read the crop itself, then in-slide. E19.
- **P5 utility:** `figs/lec02-privacy/utility-data.json`, `generate-utility.py` and `boolq-comparison.svg`, E18 exact inputs. Numeric labels, linear 0–100 percent axis, two named models, zero-shot BoolQ, no error bars. Capture generation/check command in work report; source Table 2. Do not reuse a multi-task benchmark chart for a different score.
- **P5 Apple:** retrieve E19 primary full image into `figs/lec02-privacy/apple-figure1.jpg`; crop device-to-aggregate portion to `apple-aggregate-crop.png`. Full image in note; citation identifies cropped portion and article date/update. No forced shrinking of the tall full workflow on main; split the reading step if necessary within the same budget. No repainting source image. A readable source-backed diagram outranks a decorative synthetic recreation.
- Do not delete old orphaned figures, edit other lectures, touch global `reference/`/design/scripts, or overwrite the original backup. New scripts are only the scoped executor-owned generation/check files listed here. Temporary capture/build/test output belongs to executor scratch and is not a deliverable unless explicitly requested in the work report.


## 8. Complete migration ledger [must]
Original page/title inventory is from the frozen baseline, not a moving working tree. Every baseline main/note ID below is accounted for. “Retire” removes its active main frame and note article; it does not delete the original from the immutable backup. Notes for retained concepts keep necessary detail, not retired-case essays or unchecked facts. The full optional-tech map is the numbered list in §6; report its final page numbers too.

| Baseline page / ID | Original title | New IDs / target pages or retirement destination |
|---|---|---|
| 1 / S01 | Privacy & Differential Privacy | S01 / p1 |
| 2 / S02 | Contents | Retire opening contents; no note article retained. |
| 3 / S03 | Where This Lecture Sits | Retire course-map preamble; no repeated overview. |
| 4 / S04 | The Privacy Problem | Retire front divider; motivation follows title. |
| 5 / S05 | Models Are Data-Hungry | S05a / p2; S05b / p3 |
| 6 / S06 | A Model Remembers | Necessary training/output context to notes S07a/b. |
| 7 / S07 | GPT-2 Knew Real People | S07a / p4; S07b / p5 |
| 8 / S08 | The Secret Sharer | Retire Secret Sharer catalogue item; original in backup, depth deferred to L04. |
| 9 / S09 | Make ChatGPT Leak | Retire Nasr extraction catalogue item; original in backup, depth deferred to L04. |
| 10 / S10 | Image Models Copy Too | Retire diffusion-copying catalogue item; original in backup. |
| 11 / S11 | Copilot Leaks Secrets | Retire Copilot credential catalogue item; original in backup. |
| 12 / S12 | The Anonymization Myth | S12 / p6 |
| 13 / S13 | 87% From Three Fields | Retire unneeded Sweeney percentage; no unverified statistic in refreshed notes. |
| 14 / S14 | Netflix and AOL: Linkage Wins | S14 / p7 |
| 15 / S15 | How Leakage Is Measured | Retire structural divider. |
| 16 / S16 | The Attacker's Toolkit | Retire attack taxonomy; later lectures own depth. |
| 17 / S17 | Membership Inference | Retire membership-inference detour; L03 owns depth. |
| 18 / S18 | Model Inversion | Retire inversion detour; no attack tutorial in L02. |
| 19 / S19 | When Leakage Meets Law | Retire NYT legal-status case; no unchecked claim migrated. |
| 20 / S20 | Regulators Step In | Retire Italy/regulator-status case; no unchecked claim migrated. |
| 21 / S21 | Can We Do Better? | S21 / p8 |
| 22 / S22 | Four Different Privacy Questions | S22 / p37 |
| 23 / S23 | Differential Privacy | Retire structural divider. |
| 24 / S24 | A 2006 Idea | Brief source/history context in note S25; no history frame. |
| 25 / S25 | The Core Promise | S25 / p25 |
| 26 / S26 | Two Worlds | S26a / p26; S26b / p27 |
| 27 / S27 | Plausible Deniability | Qualified uncertainty/likelihood explanation in notes S25/S33a; no absolute deniability slogan. |
| 28 / S28 | Future-Proof by Design | Qualified background-knowledge discussion in note S40; no absolute future-proof claim. |
| 29 / S29 | A Warm-Up: Guess the Nationality | Retire nationality/height example and unsupported real-population framing. |
| 30 / S30 | Randomness Is Required | Useful deterministic-versus-random explanation in note S38a and scoped tech, not a second mechanism lecture. |
| 31 / S31 | Formal Definition | Formal definition in corrected tech S06 and note S36/S38b; not on main. |
| 32 / S32 | In Plain Words | Unique plain-language interpretation in notes S25/S36; remove repeated slogan. |
| 33 / S33 | Reading $\varepsilon$ | S33a / p30; S33b / p31 |
| 34 / S34 | $\varepsilon$ in the Wild: Two Setups | Retire product epsilon ranking; comparison conditions in note S36/tech S05. |
| 35 / S35 | $\varepsilon$ in the Wild: The Numbers | Retire historical product-budget table; do not invent current values. |
| 36 / S36 | What $\varepsilon$ Does NOT Mean | S36 / p32 |
| 37 / S37 | Superpower 1: Post-Processing | S37 / p35 |
| 38 / S38 | What "Look Alike" Really Means | S38a / p28; S38b / p29 |
| 39 / S39 | Overlap Is Privacy | Replace overlap-only claim with exact binary probability comparisons in S38a/b and tech. |
| 40 / S40 | What DP Gives and Doesn't | S40 / p36 |
| 41 / S41 | Individuals, Not the Crowd | S41 / p24 |
| 42 / S42 | Achieving DP: Add Randomness | Retire structural divider. |
| 43 / S43 | The Recipe | S43 / p41 |
| 44 / S44 | Randomized Response | S44a / p9; S44b / p10 |
| 45 / S45 | The Coin Protocol | S45a / p11; S45b / p12; S45c / p13 |
| 46 / S46 | Recovering the Truth | S46a / p16; S46b / p17; S46c / p18; S46d / p19 |
| 47 / S47 | Why It's Private | S47a / p21; S47b / p23 |
| 48 / S48 | The Laplace Mechanism | Laplace formal detail to note S43 and corrected tech S12/S13. |
| 49 / S49 | Sensitivity | S49 / p40 |
| 50 / S50 | Gaussian Mechanism | Gaussian conditions to notes S43/S54b and corrected tech S14. |
| 51 / S51 | Private Machine Learning | Retire structural divider. |
| 52 / S52 | From Statistics to Models | S52 / p42 |
| 53 / S53 | The Naive Hope Fails | Necessary training/generalization context to note S52; no unsupported guarantee from generalization. |
| 54 / S54 | DP-SGD | S54a / p43; S54b / p44; S54c / p45 |
| 55 / S55 | Why Clip, Why Noise? | Distinct clipping/noise roles integrated into S54a/b and notes; no recap frame. |
| 56 / S56 | The Utility Cost | S56a / p51; S56b / p52 |
| 57 / S57 | More Data Helps | Qualified more-data discussion to notes S47b/S56b; no universal accuracy improvement. |
| 58 / S58 | Frontier 2025–26 | Retire frontier divider; dated sources introduced where used. |
| 59 / S59 | Private Fine-Tuning Works | S59 / p46 |
| 60 / S60 | Private Pretraining Arrives | S60a / p47; S60b / p48; S60c / p49; S60d / p50 |
| 61 / S61 | Private Synthetic Data | S61a / p53; S61b / p54 |
| 62 / S62 | Auditing Privacy | S62a / p55; S62b / p56 |
| 63 / S63 | Unlearning: After the Fact | Retire unlearning bridge; L05 owns depth; no only-before-training DP claim. |
| 64 / S64 | Privacy in the Stack | Generic complementary-controls distinction in S22; retire unverified product-infrastructure details. |
| 65 / S65 | The Law Is Catching Up | Retire legal recap; no unchecked law/status detail in refreshed notes. |
| 66 / S66 | Demos to Play With | Retire demo advertisement; old simulator optional note S46d, new pages integrated at S74–76. |
| 67 / S67 | Practice: Boardroom Questions | Retire boardroom checklist; useful scope questions taught in body. |
| 68 / S68 | Key Takeaways | Retire second takeaway summary; S69 is sole close. |
| 69 / S69 | ε — One number, meaningful only with its unit. (closer) | S69 / p57 |

New reserved main IDs, never recycled: S70 after S36; S71 after S70; S72a/b after S22; S73 after S45c; S74 after S73; S75 after S46d; S76 after S47a. The main sequence table fixes their teaching position. Suffixes preserve the original IDs; paired notes match every active ID. Additional readability splits use suffixes and are reported, not silently renumbered.

## 9. Packages and dependencies
These are ownership boundaries, not a requirement to spawn workers. All implementation is owned by slides. If work is divided, packages edit only their listed main/note ID slices or exclusive new files; the integrator resolves shared surfaces once. No package copies or rewrites another's full HTML file independently.

| Package | Owned IDs / files | Dependencies and handoff |
|---|---|---|
| P1 Motivation | Main/note S01, S05a/b, S07a/b, S12, S14; inline exhibits only | Read-only L01 safe-example reuse; E04/E05/E13. No L01 changes. |
| P2 Binary + all HTML | Main/note S21, S44a/b, S45a/b/c, S73, S74, S46a/b/c/d, S75, S47a, S76, S47b, S41; entire new demos/rr-recovery folder | Own shared terms/calculations, static data, three pages and tests. P3 reuses its conditional-probability semantics read-only. No edits to old rr-simulator.html. |
| P3 Guarantee | Main/note S25, S26a/b, S38a/b, S33a/b, S36, S70, S71, S37, S40 | P2 establishes the binary comparison. E02/E03/E20. Main-note formal detail agrees with P6. |
| P4 Learning | Main/note S22, S72a/b, S49, S43, S52, S54a/b/c, S59; inline exhibits only | P3 unit/accounting terms; E06. Own notes for corresponding P6 technical details. |
| P5 Evidence | Main/note S60a/b/c/d, S56a/b, S61a/b, S62a/b; entire new figs/lec02-privacy folder, source crops and utility generator/data | P4 mechanism vocabulary; E07/E08/E18/E19. Independently verify rendered source crops. |
| P6 Optional tech | Only lec02tech.html, all 23 baseline IDs/dispositions in §6 | ID-only commit precedes substantive work. Uses P2–P4 definitions. Does not edit their notes; reports consistency needs to integrator. |
| P7 Integration/shared surfaces | Main/note S69, retired-ID removals, ordering/cross-layer consistency, scoped root/course OUTLINE entries; child tracked records | Integrates P1–P6, verifies all counts/links/math, performs browser/render checks, commits/pushes and reports exact SHAs. No parent teaching or later-lecture work. |

### Shared surfaces owned once by P7
1. Remove retired contents, dividers and repeated endings; order main/note by the full sequence. Note title/order/IDs, footer/page counts and metadata agree. No stale nominal75-minute budget.
2. Add a dedicated L02 section to `courses/trustworthy-ai/OUTLINE.md`, with actual main/note/tech counts, topic ranges, exact current file:line locations,80-minute blocks and three **core** HTML links. Keep the old simulator clearly optional. Update the header's current-state distinction to L01/L02 revised and L03–14 unrevised. The general “optional demos outside core” description needs an explicit L02 core-interaction exception, not a blanket relocation of other lectures' demos.
3. Repair only directly affected L02 entries in root `OUTLINE.md` and leaf quick-lookup/reuse tables: formal definition/sensitivity/DP-SGD destinations, removed nationality-height example and new binary recovery locations. Retire a false pointer rather than repointing it to unrelated material. Recompute actual slide-start line numbers after edits; do not guess offsets. No wholesale outline rewrite or false claim later decks are refreshed.
4. Audit incoming references from other lectures/notes to changed L02 pages/IDs. List each newly stale dependency (file:line, old target, proposed new ID/page) in work-r1; defer the edit to that lecture's sequential child unless it is inside the scoped L02/root/course surfaces. Do not silently edit later lectures. Existing L14→L01 deferred pointers remain parent-ledger work, not this job's scope.
5. Preserve archive, old simulator, historical figures, all non-L02 teaching files, shared reference/design/global scripts. No generated site deployment, new framework, real-user data collection, unrelated cleanup or translation.

## 10. Work, validation and review gates
1. Confirm exact baseline 831222472a93aeaa8d46bee4ca6206fda6c49b3f. Parent remote was rechecked at that SHA before this release. Create only the named child branch from it; if the expected state differs, report rather than resetting/force-pushing. Do not move the parent branch yet.
2. Commit **only** the tech ID attributes S01–S23 first. Main/note IDs already exist. Record this exact SHA. No content, formatting, log or unrelated changes in the ID-only commit.
3. Copy child reviewer-owned `job.md`, `requests.md`, `evidence.md`, `plan-v1.md`, `plan-v2.md`, `plan-v3.md` unchanged into `log/2026-12-27-trustworthy-ai-lec02-privacy/` on the child branch. Refresh living records at every push. Earlier plans are history, v3 controls implementation. Do not copy audit-plan/scratch scripts, downloads, raw tool output or screenshots into tracked job records.
4. **Parent records remain deferred:** no writes to `log/2026-12-27-trustworthy-ai-refresh/` during this child build. Parent review-r1, plan-v5 and updated living records will be copied at the separate authorized parent integration checkpoint after child approval. This prevents unrelated parent-log commits in the eventual child post-review closeout.
5. Build complete lecture content and notes, scoped tech/HTML/assets/outlines. Commit the L02 content as requested and report content SHA separately from the pushed work-report head. A commit is not review approval. Do not open a per-lecture PR; the single final course PR remains gated on all sequential lectures.
6. Run repository lint/outline checks without changing global scripts; inspect flags using design exceptions, not blind suppression. Verify exact active main/note ID bijection and ordering, all 69 old-ID dispositions, optional-tech ID mapping, no broken assets/local links, valid math, and80-minute totals including HTML. Verify all generation/calculation commands from a clean exact-commit export.
7. Render the full changed main/tech deck for first review; visually check every retained/new frame at presentation size, not lint alone. Inspect necessary qualifiers, axes, figure labels, source crops, footers, line wraps and overflow. Check notes at a narrow viewport and representative long math/source entries. Functional/browser demo requirements are in §5; report exact checks, not “looks fine.” No PDF delivery to Albert unless requested.
8. Verify path-scope diff and immutable archive/old-simulator preservation. Record unsourced claims and plan issues rather than guessing. Any changed argument, required fact, scope or time returns to reviewer; readability splits/layout choices are allowed and reported.
9. `work-r1.md` must give branch, content/head/ID-only SHAs; package completion; full original→new IDs/pages including retired IDs and tech; final count/time map; source/figure handling; all deviations and plan issues; lint/render/browser/math/link checks and actual limitations. Include precise source/code/test paths and unresolved cross-lecture dependencies. Push, then send the single pointer naming the exact report/head.
10. Reviewer sets in-review on that pointer and reviews the exact commit. Maximum3 rounds; only blockers trigger another round. Approved content gets child-log-only closeout, then a separate verified parent integration order. L03 remains unreleased until that gate. No main push, merge, force push or branch deletion is authorized.

## 11. Planning acceptance (not implementation results)
- C01–C20 covered; C20 grants the revised large-child approval. No duplicate approval request.
- 57 target main IDs, unique; budget 80 minutes, binary 24 including 9 interaction minutes. All 69 baseline main IDs have a destination; all 23 tech baseline frames have numbered instructions.
- E01–E21 supply scope, exact primary-source locators and qualifiers. Figure1 of VaultGemma and Apple's actual full image were visually inspected; source snapshots are not evidence of all-current-product status. Numerical generation paths/inputs are specified; slides must still build and test them.
- No deck source, note, reference file, generator or teaching asset was edited by slides-review. Reviewer scratch and job records only. Parent is still frozen at the accepted L01 integration checkpoint; no new commit/PR/merge is claimed by this work order.
