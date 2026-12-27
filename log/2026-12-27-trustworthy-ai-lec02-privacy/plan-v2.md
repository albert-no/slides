# Lecture 02 — expanded steps and interactive binary recovery, version 2

## Changes since plan-v1
Albert's 12:15 KST amendments C17–C19 request **more slides rather than compact single frames**, **interactive HTML pages for recovering p**, and **the binary case in the lecture**. This version replaces the 37-frame proposal with **57 target main frames / 80 minutes**, and moves binary recovery plus three focused interactive pages into the taught core. No new topic catalogue is added; more frames expose intermediate steps.

**Status: awaiting Albert's confirmation of revised stages 1–3. Not an implementation work order.** The requested amendments themselves are recorded as decisions, not open questions. The remaining approval gate is the revised whole-lecture scope/time structure. No teaching edit, child branch or commit is authorized by this proposal.

Job: `2026-12-27-trustworthy-ai-lec02-privacy`  
Frozen baseline: `831222472a93aeaa8d46bee4ca6206fda6c49b3f`  
Audience: graduate working students, mixed/nontechnical backgrounds.  
Files: L02 main/note, scoped tech, directly affected outline pointers; **new** `courses/trustworthy-ai/demos/rr-recovery/` teaching pages and their local support/check files.

## Stage 1 — amended scope
1. **One small teaching step per frame [must].** Split setup, mechanism, arithmetic and interpretation rather than squeezing them into a single screen. Repeated diagrams are allowed when each frame advances a step. No added facts merely to hit 57; no shrinking type to hold a planned count.
2. **Binary recovery is core [must].** Define p as the unknown fraction/probability of true yes answers. Teach the two-fair-coin mechanism, how the reported fraction is formed, and how to estimate p. Show a short, readable calculation on separate slides; leave general derivations and variance formulas in notes/tech.
3. **Interactive HTML is core [must].** Three focused pages support the forward mixture, its inversion and sampling variability. They are lecturer-operated demonstrations with fictional data, not a poll of actual students and not a coding exercise.
4. **80 minutes remains the total [must].** The three HTML slots receive three minutes each within the 24-minute binary block. They replace explanation time, not add nine minutes after the lecture. Every slot has a static fallback so technical failure does not change the lesson or its timing.
5. Keep the established remaining objectives: distinguish names from protection; read units/parameters/release scope; understand clipping/noise/accounting; separate proof, experiment and provider claim. No opening contents, no front-divider sequence, no repeated closing checklist. One short final frame.
6. Preserve the old simulator and all historical archive files. No L01 rework or L03 implementation. English retained. No deployment, package installation, required student participation or collection of personal data requested.

## Stage 2 — evidence and correctness
The stage1–3 evidence map in plan-v1 remains, with **E14–E17** added for the inspected existing simulator, binary arithmetic, sampling model and interaction testing. E13 supplies the exact Netflix section-heading correction. Survey cutoff remains 2026-12-27; no extra literature survey is needed for this elementary binary extension.

### The central example [must]
- Every respondent independently has a 50% chance to answer truthfully; otherwise an independent fair coin supplies yes/no. This is not a rule that exactly half the finite class answers truthfully.
- Expected reported-yes fraction: **r = p/2 + 1/4**. The “quarter” is an expectation from the random-answer branch, not a known observed count in a particular survey.
- Collector observes a sample fraction, not the expectation. **70% reported yes → subtract 25 percentage points → divide by 1/2 → estimate 90% true yes.** Each operation and the uncertainty qualification gets its own frame.
- The true p, expected report rate r, observed report fraction and estimated p are four different quantities. UI labels must distinguish them; p shown by a simulator is not knowledge a real collector has.
- A report matches truth with probability 3/4. Do not confuse that with the 1/2 probability of taking the truthful branch.
- Sampling uncertainty remains; one report does not reveal an individual's true bit. This is not a claim that no individual inference is possible in any context.

### What stays out of the main binary path
No general-q derivation, likelihood-ratio proof, standard-error formula, epsilon-versus-error dashboard or confidence-interval lecture. The existing advanced simulator can remain optional reading. Main slides retain the short binary arithmetic Albert requested; “less technical” is not an instruction to hide that arithmetic in the supplement.

## Stage 3 — argument and revised budget
The argument is unchanged: privacy is a **scoped guarantee about a release**, not an AI-product label. The binary process now carries more of the explanation before parameters and ML appear.

| Block | Main frames | Minutes | Change |
|---|---:|---:|---|
| A. Why the output matters | 7 | 8 | Split setup/results; concise historical motivation. |
| B. Binary mechanism and recovering p | 17 | 24 | Four recovery steps and three HTML demonstrations in core. |
| C. Read a scoped guarantee | 12 | 16 | Split unit/world/distribution/epsilon explanations. |
| D. Build privacy into learning | 10 | 15 | Separate trust models and each DP-SGD responsibility. |
| E. Read modern evidence honestly | 10 | 16 | Separate test setup, result and limitations; avoid repeating mechanisms. |
| Single close | 1 | 1 | One/two lines, no second closer. |
| **Total** | **57** | **80** | HTML time is already included. |

No front block becomes a fast lecture on attack methods. The time saved comes from repeated narration, not from removing necessary qualifications. Counts and titles are targets; the final full plan will retain realistic speaking time if readability requires further splits.

### Revised title sequence [judgment]
Existing baseline IDs remain stable. Splits use suffixes; never renumber them. S70–S72 were reserved in v1; S73–S76 are new reservations, explicitly placed below. Previously proposed but unbuilt suffixes may be expanded as shown; these are not changes to published slide IDs.

| Target page | Block | ID | Proposed title | Minutes | Evidence |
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
| 52 | E | S56b | The Tested Private Model Traded Utility | 1.5 | E07 |
| 53 | E | S61a | Apple Learns Aggregate Usage Trends | 2 | E08 |
| 54 | E | S61b | Synthetic Data Still Needs Privacy Protection | 1.5 | E08 |
| 55 | E | S62a | An Audit Can Challenge a Claimed Bound | 2 | E02 |
| 56 | E | S62b | An Unsuccessful Attack Is Not a Proof | 1.5 | E02 |
| 57 | Close | S69 | Useful Patterns, Limited Individual Influence | 1 | E02/E03 |

## Interactive teaching pages — functional specification
All three are separate, focused HTML pages within `courses/trustworthy-ai/demos/rr-recovery/`, not three dense panels visible at once. Exact layout/components and code organization are slides' decisions. Reuse relevant existing calculation logic after testing it; do not bring over its density or unlabelled approximations. No framework migration or external service is needed.

### I1 — See the mixture [must]
- **Proposed file:** `01-mixing.html`. Launch/fallback anchor: **S74 / target p15**, with prepared S73 explanation.
- **Question:** how does the unknown fraction p affect reports when some answers are random?
- **Controls/action:** adjust a clearly labelled simulation p slider or select a small set of example values. Step/reveal the truthful contribution and random-yes baseline. A reset restores the prepared p = 0.9 example.
- **Visible result:** expected truthful-yes contribution p/2, expected random-yes contribution 1/4, and total expected reported-yes fraction. For p = 0.9, the contributions are 45% and 25%, totaling 70%. Label this as expected behavior, not a sampled batch of exactly those counts.
- **Information boundary:** true p is a teaching input. Respondent truth and private random choices are not shown as collector-visible information. The protocol is a demonstration, not a live private survey.
- **Point:** randomization creates a known mixture, so the aggregate still contains a signal about p.
- **Fallback:** S74 includes the same labelled example as a static exhibit; the linked page is an enhancement, never the only explanation.

### I2 — Undo the mixture [must]
- **Proposed file:** `02-recovery.html`. Launch/fallback anchor: **S75 / target p20**, after S46a–d.
- **Question:** given only the protocol and the reported-yes share, what can the collector estimate?
- **Controls/action:** enter an observed percentage from 0% to 100%; reveal the subtraction and rescaling one at a time. Default 70%; no true-p control or true-p answer is needed in this inverse view. Reset clears/restarts the explanation.
- **Visible result:** observed 70% → remove the expected 25-percentage-point baseline → remaining 45% → double → raw estimate 90%. Label the result estimate throughout, not recovered truth. Formula may be revealed as a compact check after the visual steps.
- **Boundary behavior:** observations below 25% or above 75% are possible in a finite random sample. Show the corresponding raw out-of-range estimate with a plain-language sampling explanation. Do not silently clamp it, reject it as impossible, or confuse the expected interval with the observed one. Percentages outside 0–100% are invalid inputs and need a clear correction message.
- **Point:** inversion removes the known bias of the randomization, not sampling uncertainty.
- **Fallback:** S46a–d and S75 teach the same steps without opening a browser page.

### I3 — Watch estimates vary [must]
- **Proposed file:** `03-uncertainty.html`. Launch/fallback anchor: **S76 / target p22**; S47a sets up repeated samples.
- **Question:** why does the same procedure produce different estimates, and what does a larger sample buy?
- **Controls/action:** simulation p, sample size n, run once, repeat a bounded batch, reset/replay. Fixed two-fair-coin protocol on the core screen. No general-q or epsilon dashboard needed.
- **Sampling model:** fresh independent fictional respondents each run, with true yes probability p. Each report follows the same protocol. A simulated population parameter, a single observed report fraction and an estimate must have distinct labels.
- **Visible result:** one run's reported share and estimate, then a distribution of estimates from repeated runs with the simulation p marked for comparison. Larger n usually narrows the distribution; a particular new draw need not be closer. Preserve and visibly represent out-of-range raw estimates rather than hide histogram mass outside [0,1].
- **Prepared sequence:** p = 0.9, compare n = 100 and n = 1,000 using a reproducible example. No assertion that two arbitrary displayed draws prove improvement. A presenter can reveal simulation truth after an estimate, but a real collector cannot do that.
- **Point:** correct inversion is not exact recovery from finite samples. More data improves typical precision under the stated model.
- **Fallback:** S76 carries a reproducible static comparison labelled illustrative; note includes what each axis/marker represents and the prepared interaction sequence.

### Shared interaction and review requirements [must]
1. No autoplay or forced timing. An instructor advances every explanatory step and can reset/replay. Keyboard and focus behavior must allow reliable classroom use, including controls that do not accidentally advance the deck.
2. Each page loads directly and offline with repository-local assets. Link from the relevant main frame and note, and provide a clear return path preserving teaching context. The deck does not depend on an iframe or network service to render its fallback.
3. Do not submit, transmit or retain real respondents' answers; use synthetic inputs only. Any seeded randomness is for teaching reproducibility, not a production privacy/security implementation.
4. Keep mathematical detail progressive and optional within a page. Every displayed numerical label has a unit (fraction, percent or percentage points). No color-only legend or hover-only essential explanation.
5. Notes record: immediate Message; the expected initial state; what to change/click; expected observation; its limitation; static fallback; source links. No parallel full spoken script that repeats the same explanation.
6. Choose bounded classroom-size simulations that remain responsive. Prefer exact sampling for the chosen range; do not silently use the old normal approximation at boundary probabilities. Report the actual sampling method in the note and work report.
7. Executor supplies deterministic calculation tests, seed/replay checks, count/probability bounds and endpoint tests. Check p = 0, 0.5, 0.9, 1; the 70% → 90% example; observed 0% and 100% raw estimates; empty/invalid input; small/large n; reset/navigation.
8. Build/check and test in a real browser before declaring complete. Inspect projector, tablet and narrow layouts, console errors, accessibility labels, focus order, buttons/sliders, plot axes and clipping/overflow. Review exact committed files and capture representative before/after interaction states. The final work report lists checks and limitations.
9. Numerical figures must have a reproducible executor-owned generation/check path inside the new demo scope, including selected defaults, sample sizes, repetition count and seed. Full per-file paths are finalized in stage4 before build release.

## Request coverage amendment
The C01–C16 coverage table in v1 remains, with these replacements/additions:

| Comment | Current/proposed location | Resolution |
|---|---|---|
| C03 + C17 | Compact proposed S05/S07/S26/S38/S33/S54/S56/S60/S62 | Split setup/mechanism/result into distinct frames. 57 is a planning target, not a quota. |
| C04 | Whole lecture; expanded binary block | Rebalance to 8+24+16+15+16+1 = 80, including all three HTML slots. |
| C07 | Binary notes and interaction anchors | Quick Message plus exact teaching sequence, explanation, edge cases, fallback and links. |
| C18 | S74/S75/S76 and three new HTML pages | Forward mixture → inverse estimate → repeated-sample uncertainty. |
| C19 | S44a–S47b and S73–S76 | Binary p and short arithmetic are taught in the core, not moved wholesale to tech. |
| C16 | Existing main/note/tech/demo archive | No changes to frozen backup or old simulator. |

## Migration / scope changes from v1
- **More incremental main frames:** S05→a/b; S07→a/b; S44→a/b; S45→a/b/c; S46→a/b/c/d; S47→a/b; S26→a/b; S38→a/b; S33→a/b; S72→a/b; S54→a/b/c; S60→a/b/c/d; S56→a/b; S62→a/b. S61a/b remain. All paired notes follow the splits.
- **New frames S73–S76:** mixture decomposition, then the three interaction anchors in the exact positions above. Not new privacy topics.
- **S55:** its distinct clipping/noise explanations now live in S54a/b and their notes; no redundant recap frame. The rest of v1's retirement ledger remains.
- **Old S66 demo advertisement:** still retired. Useful interaction now occurs inside the relevant core explanations, not in a separate ending catalogue.
- **HTML scope:** add the new demo folder with local support/check files; the old `demos/rr-simulator.html`, its archived counterpart and shared reference files stay unchanged. No edits to another course's demo or sources.
- **Tech:** retain the v1 correction gates and formal destinations. Binary arithmetic now appears on main; only general derivations, variance and privacy proof remain optional. No additional proof topic is authorized.
- **Outlines:** eventually record the actual main/note counts, 80-minute breakdown, three linked core pages and optional old simulator distinctly. The baseline 69-page/title inventory in v1 remains the reference map.

## Next gate
Albert confirms the revised stages 1–3. Then slides-review publishes the complete per-ID slide/notes/tech/interaction work order with packages and exact validation files. One package owns the entire binary block and its three pages to keep terminology and calculations consistent. No worker should start from this staged proposal alone. Maximum three content review rounds remain; later lectures stay unreleased.
