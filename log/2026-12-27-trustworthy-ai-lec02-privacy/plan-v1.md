# Lecture 02 — stages 1–3 proposal, version 1

**Status: awaiting Albert's approval. Not an implementation work order.**

Job: `2026-12-27-trustworthy-ai-lec02-privacy`  
Baseline: `831222472a93aeaa8d46bee4ca6206fda6c49b3f`  
Target: `courses/trustworthy-ai/lec02-privacy-dp.html`, paired note, scoped optional tech and outline entries.

## Summary [judgment]
Replace the long leakage catalogue and repeated definitions with one teaching argument: **privacy is a scoped limit on what a release reveals about a contribution, not a label attached to an AI product**. Start with the workplace need, use one old linkage example and one short model-leak reminder, experience randomized response before notation, then read the guarantee and its engineering boundary. Close with carefully bounded modern examples and one two-line summary.

**37 main frames / 80 minutes** is the initial target, not a fixed slide cap. Sparse slides with slower explanations and one worked example replace rapid-fire case briefs. Split visual steps when needed; preserve the approved time and argument. No opening contents, no front divider, no repeated ending, no compulsory activity.

The parent course direction is already approved. This requests approval only for this lecture's newly restructured stages 1–3; the large-child gate is not a request to approve the whole course again.

## Stage 1 — audience, objectives, duration and exclusions
- **Audience:** graduate working students from varied backgrounds. No calculus, probability notation or programming prerequisite. The lecturer introduces chance, a model update and a protected unit in ordinary language.
- **Mode:** concept-first engineering. A concrete process before its formal name, then the qualified guarantee and what it does not cover. Students should be able to explain the mechanism without reproducing a proof.
- **Objectives:** distinguish removing names from limiting a release; explain randomized response; read the scope of a DP claim (unit, parameters, repeated releases and trust boundary); explain the jobs of clipping/noise/accounting; distinguish a mathematical guarantee from a test result and a vendor claim.
- **Duration:** 80 minutes including setup, transitions, evidence reading and the single final summary. No break or exercise time silently added. Optional simulator/technical reading is outside the core session.
- **Survey cutoff:** 27 December 2026. Select relevant verified examples, not a scoreboard of newest papers. Date provider accounts and research snapshots. E01–E13 give provenance and limits.
- **Excluded from the core:** extraction payloads and personal-data examples; attack-method taxonomy; legal-case timelines; probability-density calculations, proofs and accountant derivations; lists of product epsilon values; separate career/trend/boardroom checklists; new coding, grading or translation.
- **Preservation:** the pre-refresh L02 main/note/tech already live in the immutable course backup. Retired case topics need not become duplicate essays in refreshed notes. Necessary detail for every retained concept must remain in its note/tech entry.

## Stage 2 — bounded evidence map
| Teaching purpose | Evidence | Use and boundary |
|---|---|---|
| Why outputs matter | E04, E05 | Historical research demonstrations, not current breach prevalence; no real personal strings. |
| Understand the guarantee | E02, E03, E11 | Established concepts and clearly fictional worked examples. Technical proof stays optional. |
| Understand the mechanism | E03, E06 | Simple randomization first; then bounded training updates and accounting, not an algorithm tutorial. |
| Read a modern model claim | E07 | VaultGemma scope, test design and utility comparison; separate guarantee from observed outcome. |
| See a consumer-product use | E08 | Apple's dated company account, not an independent audit or all-features shipping claim. |
| Current engineering context | E09 | June 2026 PEPR talk as optional reading, no unsupported performance/adoption claim. |
| Avoid fragile recency | E10 | A December 2026 candidate is excluded pending a clearer boundary; no need to force a fresh headline. |
| Correct inherited explanations | E12 | Scoped companion consistency work is part of this job, not permission to expand the main math. |

Source URLs, exact locators, setup and caveats are in the append-only evidence register. A source title in this table is not a substitute for checking it. Stage4 will specify selected chart panels/inputs and their exact visual acceptance tests.

### Important factual boundaries to preserve
1. Main language must refer to the **declared protected unit**, not promise person-level privacy for every dataset row or sequence.
2. The core comparison concerns probabilities over randomized outputs. Mere overlapping bells do not establish DP. Use the same understandable toy process across the explanation.
3. Epsilon is not a percent chance of a leak; delta is not generally a chance that the epsilon cap fails. Keep the main explanation brief and the formal statement in notes/tech.
4. Reuse of a protected output and another access to raw private data are different operations. A fresh release does not get a budget reset merely because a day has passed.
5. A privacy-preserving fine-tune protects its stated input dataset; do not imply it repairs prior disclosures or protects unrelated pretraining data.
6. Model experiments, product accounts and mathematical guarantees must be visibly distinguished. Never promote “not detected in this test” into “cannot leak.”

## Stage 3 — argument, title sequence and time budget
**Argument:** useful group patterns and limited individual influence can coexist, but only a correctly scoped mechanism and release process earn that claim.

| Teaching block | Purpose | Minutes |
|---|---|---:|
| A. Why the output matters | Motivation and two concise historical anchors | 10 |
| B. Randomness you can understand | One survey process, privacy and noisy estimation | 14 |
| C. Read a scoped guarantee | Output distributions, parameters, units and reuse | 18 |
| D. Build privacy into learning | Trust model, sensitivity, clipping/noise/accounting | 17 |
| E. Read recent evidence honestly | VaultGemma, Apple and the role of audits | 20 |
| Single close | One/two-line summary; no second closer | 1 |
| **Total** | | **80** |

### Proposed title sequence [judgment]
Titles and IDs below are a planning map. Existing IDs remain stable; a split takes suffixes, and S70–S72 are reserved new IDs. All unsuffixed existing IDs refer to the same-number baseline page. New ID positions are explicit in the table. The eventual full plan must describe each exhibit, note and acceptance check before slides starts.

| Target page | Block | ID | Proposed title | Minutes | Evidence |
|---:|---|---|---|---:|---|
| 1 | A | S01 | Privacy & Differential Privacy | 0.5 | E01 |
| 2 | A | S05 | Useful Trends, Private Records | 1.5 | E02/E11 |
| 3 | A | S07 | Training Text Reappeared | 2 | E04 |
| 4 | A | S12 | Names Are Not the Whole Identity | 1.5 | E05 |
| 5 | A | S14 | Movie Ratings Linked Two Profiles | 2 | E05 |
| 6 | A | S21 | From Attacks to a Guarantee | 2.5 | E02/E03 |
| 7 | B | S44 | A Survey Without Exposing Answers | 2 | E03/E11 |
| 8 | B | S45a | Keep the Coin Toss Secret | 2 | E03/E11 |
| 9 | B | S45b | Either Answer Can Produce Yes | 2 | E03/E11 |
| 10 | B | S46 | Recover a Group Estimate | 3 | E03/E11 |
| 11 | B | S47 | Privacy Costs Statistical Precision | 2 | E03/E11 |
| 12 | B | S41 | Population Patterns Can Remain Visible | 3 | E02/E03 |
| 13 | C | S25 | Limit What Your Contribution Adds | 2 | E02/E03 |
| 14 | C | S26 | Compare Two Neighboring Datasets | 2 | E02/E03 |
| 15 | C | S38 | Compare Output Distributions | 1.5 | E03/E11 |
| 16 | C | S33 | Smaller Epsilon, a Tighter Bound | 2 | E02/E03 |
| 17 | C | S36 | Epsilon Is Not a Leak Percentage | 2 | E02/E03 |
| 18 | C | S70 | One Record Is Not One Person | 2.5 | E02/E11 |
| 19 | C | S71 | Repeated Releases Need a Combined Budget | 2 | E03 |
| 20 | C | S37 | Reuse Private Outputs, Not Raw Data | 2 | E03 |
| 21 | C | S40 | DP Does Not Erase Prior Knowledge | 2 | E02 |
| 22 | D | S22 | Different Controls Protect Different Things | 2 | E02 |
| 23 | D | S72 | Where Is the Noise Added? | 2 | E02 |
| 24 | D | S49 | Bound One Contribution First | 2 | E03/E06 |
| 25 | D | S43 | Match the Noise to the Bound | 2 | E03 |
| 26 | D | S52 | Training Aggregates Small Updates | 2 | E06 |
| 27 | D | S54 | Clip, Add Noise, Track the Budget | 3 | E06 |
| 28 | D | S55 | Clipping and Noise Do Different Jobs | 2 | E06 |
| 29 | D | S59 | Private Fine-Tuning Has a Boundary | 2 | E07/E09 |
| 30 | E | S60a | VaultGemma Pretrained with DP | 3 | E07 |
| 31 | E | S60b | A Sequence Is Not a Person | 2 | E07 |
| 32 | E | S60c | No Memorization Detected in This Test | 3 | E07 |
| 33 | E | S56 | The Tested Private Model Traded Utility | 3 | E07 |
| 34 | E | S61a | Apple Learns Aggregate Usage Trends | 3 | E08 |
| 35 | E | S61b | Synthetic Data Still Needs Privacy Protection | 3 | E08 |
| 36 | E | S62 | Audits Challenge Claims, Not Certify Them | 3 | E02 |
| 37 | Close | S69 | Useful Patterns, Limited Individual Influence | 1 | E02/E03 |

### Narrative and visual intent [judgment]
- A uses a fictional workplace trend question before any named incident. The short GPT-2 reminder inherits the safe L01 explanation; Netflix supplies one distinct linkage mechanism. No list of every privacy attack.
- B keeps one survey throughout. Show what the respondent sees, what remains secret and what the collector receives. Read the aggregate estimate as an estimate, including uncertainty. This is lecturer-led explanation, not a student disclosure activity.
- C develops the same toy example rather than switching to national-height distributions. Explain what changes between two datasets before interpreting outputs. S36 briefly introduces the second parameter, delta, without a formula wall. S70 uses multiple fictional messages from one employee to distinguish row and person. S71 and S37 contrast a fresh query with reusing an already released answer.
- D introduces the trust boundary and the meaning of a training update before DP-SGD. The main path keeps engineering responsibilities; formal sensitivity, Gaussian calibration, privacy definition and accounting stay optional. Avoid implying that a collector may freely inspect everything merely because the published output is private.
- E spends time on reading the evidence, not method details: scope → measured privacy outcome → measured utility → a different application. VaultGemma's benchmark comparison must not masquerade as a matched causal test. Apple is a dated account with rollout qualifications. End the body by distinguishing an empirical audit from a proof, not with another checklist.
- S69 is the only ending. Proposed two lines: “Useful patterns, limited individual influence.” / “A privacy claim needs a clear scope.” No recap table, boardroom questions, demo advertisement or separate closing slogan follows.

## Request coverage
| Comment | Baseline location / issue | Proposed IDs / treatment |
|---|---|---|
| C01 | Entire L02 and paired note | All retained/new IDs; exact-SHA review after build. |
| C02 | Formal S31, formula-led explanations, jargon in S54 | B before C; concept-first D; formal work in optional tech. |
| C03 | Dense cases S07–S20, comparison tables, definition cards | One exhibit/point per frame; S07/S14 selected; S45/S60/S61 split. |
| C04 | Baseline 69 frames, nominal ~75 minutes | Authored 80-minute budget above. |
| C05 | Dated “Frontier 2025–26” and case-status claims | E07/E08 main; E09 optional recent context; exclude unsupported status detail. |
| C06 | Long catalogue before practical meaning | S05 workplace motivation; units, release boundary and evidence interpretation. |
| C07 | Repeated Message/Reading/Script layers | Every note: immediate Message, coherent Explanation, full Details and precise source links. |
| C08 | Overbroad/fuzzy DP wording, product/legal status, tech errors | E02–E12 correction gates; no stale claim preserved as truth. |
| C09 | Sequential execution | Exact parent checkpoint frozen; L02 only, no work on L03; content commit and review before integration. |
| C10 | Specific to L01 overview | L01 unchanged; L02 remains a full 80-minute topic lecture, not another course overview. |
| C11 | More examples permitted, not a quota | Retain two instructive modern examples; do not add a headline catalogue. |
| C12 | S66–S69 repeated ending | One close, S69; optional demo link belongs in notes. |
| C13 | Summary/closer duplication | S69 two lines, one minute. |
| C14 | S02 contents, S03 map, S04 front divider | Retire all three; motivation directly after title. |
| C15 | Approved parent scaffold | Preserve topic order and audience; request only new large-child stage approval. |
| C16 | Original sources | Already archived; immutable throughout this job. |

## Preliminary migration and exclusion ledger
This is the scope decision for approval, not the final per-ID implementation specification.

| Baseline IDs | Disposition / destination |
|---|---|
| S01, S05, S07, S12, S14, S21, S22, S25, S26, S33, S36–S38, S40, S41, S43, S44, S46, S47, S49, S52, S54–S56, S59, S62, S69 | Retained/reframed in the sequence above; every note rewritten to match, not copied blindly. |
| S45 | Split S45a/S45b to separate the process from reading possible answers. |
| S60 | Split S60a/b/c: model setup, guarantee unit, empirical test. |
| S61 | Split S61a/b: product motivation and synthetic-data boundary. |
| S02–S04, S15, S23, S42, S51, S58 | Remove contents/course map/front and structural dividers that only delay the argument. Block labels above are planning units, not required divider slides. |
| S06, S53 | Necessary model-release/generalization context goes into S07/S52 explanation; no extra main reminder. |
| S08–S11, S13, S16–S20 | Retire extra attack/case/legal catalogue from this lecture. Original detail remains in backup; deeper attack topics belong to L03/L04. No refreshed notes endorsing unchecked legal/status claims. |
| S24 | Brief history/source context in S25 note, not a historical standalone slide. |
| S27, S28, S32 | Unique probability/side-information explanation moves to S25/S33/S36/S40 notes; remove repeated slogans and overclaims. |
| S29 | Retire nationality/height toy, including its unsupported real-population framing. Use one fictional survey consistently. |
| S30, S31, S39 | Optional explanation/formal definition in S38 note and tech; replace overlap-only picture with a valid illustrative probability comparison. |
| S34, S35 | Retire cross-product epsilon ranking and detailed historical budgets from core; required comparison conditions survive in C. No new current product-budget claim. |
| S48, S50 | Mechanism detail in S43/S54 notes and corrected optional tech. |
| S57 | Qualified data/precision discussion in S47/S56 notes; no universal accuracy promise. |
| S63 | Retire unlearning bridge; L05 owns depth. Privacy scope retained, no blanket “DP acts before training” claim. |
| S64 | Generic controls distinction goes to S22; retire product-infrastructure assertions. |
| S65 | Retire legal recap. Does not remove the need to fact-check legal content elsewhere in the course later. |
| S66 | Existing simulator stays unchanged; optional link/explanation in S46 note, no activity or main demo slide. |
| S67, S68 | Retire repeated boardroom/checklist/recap ending. Unique unit/accounting/utility questions are taught in the body. |

## Companion / shared-surface boundaries
1. Notes must keep every retained slide's assumptions in the fast Message layer, then the full explanation, figure reading, setup and linked sources. Omit duplicate scripts and empty template sections. All 37 target articles pair by ID/title/order; exact final count follows implementation.
2. Optional `lec02tech.html` needs an ID-only commit before its substantive corrections. Scope: repair E12 errors, align main concepts and remove redundant ending. No new advanced topic, theorem survey or proof expansion. Its time is outside the 80-minute main path. Stage4 will give per-tech-frame requirements and original→new mapping.
3. Add a real L02 section to the course leaf outline, synchronize counts/locations and repair only directly affected root/course pointers (including old height-example pointers). Do not claim L03–L14 are refreshed.
4. Read-only reuse of existing L01/DP-course assets and explanations is allowed. Any new L02 assets/generators must be uniquely scoped; no edits to shared reference files, another course, existing archive, global scripts or global design rules.
5. Retain orphaned historical figures unless later explicitly authorized otherwise. Do not turn this into a cleanup job.

## Stage4 work required after approval
- Complete per-ID point, exhibit, required qualifiers, note/tech destination, source, time and acceptance checks; finalize safe image crops and reproducible numerical illustrations.
- Audit the optional tech against sources, with self-contained numbered corrections and stable IDs. Identify generated data/parameters and exact regeneration path.
- Convert the preliminary migration ledger into complete baseline→new page/ID coverage, including changed cross-deck references.
- Finalize disjoint implementation packages for A–B, C, D, E, notes/tech and integrator-owned outlines/close. No package is released now.
- Verify source/asset readiness and figure readability before any claim of a build-ready plan.

## Approval and execution gates
Albert approves these stages 1–3 before a large-child build. After approval, slides-review publishes a new full plan version, records state in-work and sends a work-order pointer. Slides creates the job branch from the frozen baseline, assigns tech IDs in an ID-only commit, implements only scoped material and reports exact content/head SHAs. Maximum three review rounds; only blockers start another round. Approval/child-log closeout/exact parent integration precede L03.

No PR, main merge, force push, branch deletion or later-lecture implementation is authorized by this proposal. The single final course PR remains gated on all lecture reviews and cumulative continuity checks.

## Appendix — frozen baseline page/title inventory
Generated from the exact baseline main deck, not a working tree. Baseline page numbers equal S01–S69. This inventory is descriptive, not evidence endorsing the old claims.

| Baseline page / ID | Original title |
|---|---|
| 1 / S01 | Privacy & Differential Privacy |
| 2 / S02 | Contents |
| 3 / S03 | Where This Lecture Sits |
| 4 / S04 | The Privacy Problem |
| 5 / S05 | Models Are Data-Hungry |
| 6 / S06 | A Model Remembers |
| 7 / S07 | GPT-2 Knew Real People |
| 8 / S08 | The Secret Sharer |
| 9 / S09 | Make ChatGPT Leak |
| 10 / S10 | Image Models Copy Too |
| 11 / S11 | Copilot Leaks Secrets |
| 12 / S12 | The Anonymization Myth |
| 13 / S13 | 87% From Three Fields |
| 14 / S14 | Netflix and AOL: Linkage Wins |
| 15 / S15 | How Leakage Is Measured |
| 16 / S16 | The Attacker's Toolkit |
| 17 / S17 | Membership Inference |
| 18 / S18 | Model Inversion |
| 19 / S19 | When Leakage Meets Law |
| 20 / S20 | Regulators Step In |
| 21 / S21 | Can We Do Better? |
| 22 / S22 | Four Different Privacy Questions |
| 23 / S23 | Differential Privacy |
| 24 / S24 | A 2006 Idea |
| 25 / S25 | The Core Promise |
| 26 / S26 | Two Worlds |
| 27 / S27 | Plausible Deniability |
| 28 / S28 | Future-Proof by Design |
| 29 / S29 | A Warm-Up: Guess the Nationality |
| 30 / S30 | Randomness Is Required |
| 31 / S31 | Formal Definition |
| 32 / S32 | In Plain Words |
| 33 / S33 | Reading $\varepsilon$ |
| 34 / S34 | $\varepsilon$ in the Wild: Two Setups |
| 35 / S35 | $\varepsilon$ in the Wild: The Numbers |
| 36 / S36 | What $\varepsilon$ Does NOT Mean |
| 37 / S37 | Superpower 1: Post-Processing |
| 38 / S38 | What "Look Alike" Really Means |
| 39 / S39 | Overlap Is Privacy |
| 40 / S40 | What DP Gives and Doesn't |
| 41 / S41 | Individuals, Not the Crowd |
| 42 / S42 | Achieving DP: Add Randomness |
| 43 / S43 | The Recipe |
| 44 / S44 | Randomized Response |
| 45 / S45 | The Coin Protocol |
| 46 / S46 | Recovering the Truth |
| 47 / S47 | Why It's Private |
| 48 / S48 | The Laplace Mechanism |
| 49 / S49 | Sensitivity |
| 50 / S50 | Gaussian Mechanism |
| 51 / S51 | Private Machine Learning |
| 52 / S52 | From Statistics to Models |
| 53 / S53 | The Naive Hope Fails |
| 54 / S54 | DP-SGD |
| 55 / S55 | Why Clip, Why Noise? |
| 56 / S56 | The Utility Cost |
| 57 / S57 | More Data Helps |
| 58 / S58 | Frontier 2025–26 |
| 59 / S59 | Private Fine-Tuning Works |
| 60 / S60 | Private Pretraining Arrives |
| 61 / S61 | Private Synthetic Data |
| 62 / S62 | Auditing Privacy |
| 63 / S63 | Unlearning: After the Fact |
| 64 / S64 | Privacy in the Stack |
| 65 / S65 | The Law Is Catching Up |
| 66 / S66 | Demos to Play With |
| 67 / S67 | Practice: Boardroom Questions |
| 68 / S68 | Key Takeaways |
| 69 / S69 | ε — One number, meaningful only with its unit. (closer) |
