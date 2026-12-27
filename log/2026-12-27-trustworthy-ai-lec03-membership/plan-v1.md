# Lecture 03 — stages 1–3 proposal, version 1

**Stages1–3 proposal: awaiting Albert's approval. Not an implementation work order.** Large job `2026-12-27-trustworthy-ai-lec03-membership`. Albert must approve scope, evidence selection and argument/time sequence before stage4 implementation instructions are released. C21/C22 authorize parallel planning and post-limit continuation, not unseen content.

## Stage 1 — scope and audience

- **Baseline:** `f781750171f2b76f57b30e35db03f61e558236ec`, the approved parent after L02 integration. Main `courses/trustworthy-ai/lec03-mia.html`: **70 frames**, IDs S01–S70; note `lec03-mia-note.html`: **70 matching articles**. Optional `lec03tech.html`: **20 frames without IDs**. Branch not yet created; tech gets an ID-only commit before content changes. Main/note IDs must never be renumbered.
- **Audience/mode:** mixed-background graduate working students; concept-first engineering. No prerequisite proofs, statistics course, coding or model-training experience. Define a score, a denominator and a comparison before using them.
- **Core duration:** **80 minutes**, including all examples and explanation. Proposal target **57 sparse incremental frames**; not a cap, quota or permission to shrink type. Removing dividers, derivations and duplicate endings makes room for progressive explanations. No added mandatory exercise, browser demo, live sensitive-data collection or Colab dependency.
- **Objectives:** distinguish membership from extraction and provenance; explain why a fit score can carry a signal but not a verdict; correctly interpret true/false-positive rates and base rates; spot mismatched benchmark comparisons; distinguish empirical audits from scoped privacy guarantees.
- **Survey cutoff:** 27 December 2026. Bounded primary-source refresh: historical Homer/NIH case, foundational model/referee concepts, 2025 benchmark and LLM studies, one 2026 private-adaptation study. No claim to survey every current attack.
- **Exclusions:** proof/algorithm-heavy instruction; operational attacks against real people; extracted private or copyrighted training text; current litigation conclusions; exhaustive attack taxonomy; genomics power derivation; diffusion case tour; dataset-inference p-value recipe; duplicate DP-SGD lesson; new grading/coding requirements; translation/PDF delivery. The archived original remains immutable.
- **Batch boundary:** L03 owns fallible membership signals, false positives/base rates, matched nonmembers and the provenance distinction. L04 owns actual training-text reappearance/extraction and its evidence; L05 owns deletion, retraining reference and suppression. L03 gives only the necessary short contrasts, no duplicated case studies.

### Preservation and disjoint ownership

Only the three L03 main/note/tech files and any **new L03-namespaced** figures/checks are prospective child teaching surfaces. No edits to `reference/`, global scripts, sibling lectures, original shared figures or `backup/2026-12-27-trustworthy-ai/`. Existing figures may be read/reused by path but not overwritten; a changed crop gets an L03-specific name. The parent coordinator alone edits root/leaf `OUTLINE.md`, navigation, totals and cross-lecture references. Child stage4 will name a handoff record of proposed outline deltas instead of editing shared surfaces. Packages below are outline blocks only, not build authorization.

## Stage 2 — evidence map and decisions

| Teaching need | Evidence | Decision / boundary |
|---|---|---|
| Why one yes/no fact can matter | E16 fictional cohort; E01–E03 historical genomics/NIH | Start with generic motivation, then the dated real case. Keep known-genotype assumption visible. |
| How model outputs become a fallible signal | E04–E06 | Keep loss/score, overlap, reference comparisons and one-line LiRA intuition; move distributions' equations to optional tech. |
| What a flag means | E07–E08; evaluation principles E06 | Split denominator/count example into five steps; show uncertainty, not only aggregate accuracy. |
| Why some headline results mislead | E09 | One mismatch example plus blind baseline; no mixed-metric leaderboard. |
| Current controlled LLM findings | E10 | One setup, one result, one instability caveat; remove the duplicate Hayes case. |
| Evidence is not historical provenance | E11 | Name the position-paper status and distinguish controlled audits; no legal verdicts. |
| Fresh workplace-relevant paper | E12, ICLR 2026 | Pretrained model → private adaptation → scoped test. Measured risk and formal bounds are not interchangeable. |
| What defenders can claim | E13–E15 | DP boundary recall; empirical audit lower evidence and uncertainty; interface restriction is not a proof. |

Primary URLs, versions, locators, setups and limits are in `evidence.md` E01–E16. This proposal does not use unverified late-2026 preprints to imply a field-wide consensus. Modern-study figures are not yet selected/captured for implementation; stage4 must lock a readable panel and exact comparison before giving slides a work order. E12 is approved here only as a bounded qualitative story; any added numeric bar chart must append exact source cells and generator inputs first.

### Baseline corrections and non-goals

1. **S06/S09/S21:** remove the universal hierarchy (“simplest” leak builds into all others) and “same attack with words swapped” claim. Different released objects can support the same question without identical mechanisms.
2. **S07/S08:** distinguish record presence, person, authorship and condition. Fictional cohort eligibility is explicit; inferred membership remains uncertain.
3. **S10/S11/S24–S39:** one consistent direction, **higher membership score = more member-like**. Lower prediction loss is not the same numeric quantity as membership probability. Reference models need appropriate access/data assumptions.
4. **S13–S20 and tech3–5:** remove unsupported universal counts and simplified-statistic attribution. Keep qualitative history; distinguish simulation from laboratory mixtures. Date the 2008/2018 documents rather than claim an unchanged 2026 legal policy.
5. **S26/S28:** do not make overfitting necessary, sufficient under every setup, or a universal ranking of privacy risk. Small average gaps are not certificates.
6. **S41–S46 and tech14–17:** preserve denominators, score direction, finite-sample uncertainty and AUC ties. No graph or threshold sweep may silently hold the wrong rate fixed.
7. **S47/S59:** retain one scoped 2025 study. Remove the 15% instability slogan rather than misread it as an error rate; do not call tested architectures current frontier systems.
8. **S54–S62:** no “scale breaks MIA” universal claim, no p-value-as-proof or courtroom verdict. Clearly distinguish known evaluation labels from membership evidence.
9. **S49–S52 and tech18–19:** qualify DP by unit/adjacency/release and audit confidence. A weak audit does not establish a loose proof; a contradiction does not identify a particular bug automatically.
10. **S63–S70:** remove repeated checklist/practice/takeaway/closer sequence. One concrete decision vignette advances the application; one brief final frame ends the lecture once.

These are planning judgments, not findings against an implementation. All are **[judgment]** where presentation is involved; factual scopes are mandatory.

## Stage 3 — argument, title sequence and time

**Argument:** Membership inference is a fallible statistical privacy test, not a training-data receipt. A useful signal needs a credible comparison, interpretable errors and a clearly bounded protection claim.

| Block | Proposed frames | Minutes | Argument role |
|---|---:|---:|---|
| A — Why membership matters | 1–11 | 15 | Sensitive participation; assumptions; historical consequence |
| B — From fit to fallible score | 12–23 | 17 | Signal → overlap → reference comparison, without algorithms |
| C — What errors mean | 24–35 | 18 | Rates, thresholds, base-rate counts and uncertainty |
| D — Read current evidence carefully | 36–48 | 18.5 | Benchmark traps, scoped 2025–26 results, provenance boundary |
| E — Make a defensible decision | 49–57 | 11.5 | Controls, DP scope, audit evidence and one applied decision |
| **Total** | **57** | **80** | No separate bonus Q&A time implied |

The blocks are for planning/pacing, not five extra divider slides. Content begins immediately after the title. The sequence below is the stage3 target, not the full stage4 slide specification. Proposed h2 text may be improved by slides while preserving each point. One exhibit per content frame; never reduce font size to preserve these counts. Each split has its own point rather than splitting a paragraph into halves.

| New page target | Stable ID | Proposed title | Point / required distinction | Exhibit direction | Evidence | Min |
|---:|---|---|---|---|---|---:|
| 1 | S01 | Membership Inference Attacks | Title; the session asks what a membership signal does and does not establish. | Title | — | 0.5 |
| 2 | S05 | Was This Record Used? | One candidate record and one training set; distinguish the factual question from an inferred answer. | Record → training-set question | E04 | 1.5 |
| 3 | S07a | Participation Can Be Sensitive | Fictional condition-specific cohort; participation matters under the stated admission rule. | One fictional cohort | E16 | 1.5 |
| 4 | S07b | A Flag Is Not a Diagnosis | A membership prediction can be wrong; do not turn it into a medical claim. | Uncertain flag, not confirmed fact | E16 | 1.5 |
| 5 | S08 | Record, Person, Dataset Differ | Fix the inference unit; a record does not automatically identify its author or every dataset contributor. | Three distinct units | E16 | 1 |
| 6 | S10a | What Is Already Known? | Candidate record and appropriate background knowledge are part of the setup. | Tester inputs | E04 | 1.5 |
| 7 | S10b | What Can the Tester See? | Text, probabilities and weights are different access conditions, not interchangeable black boxes. | One access ladder | E04,E15 | 1.5 |
| 8 | S13 | Genomic Averages Raised Privacy Alarms | A dated 2008 study demonstrates the risk category; not a deployed-model incident. | Source-led case introduction | E01 | 1.5 |
| 9 | S14 | Released Averages, Known Genome | The target genotype and reference information are separate ingredients. | Inputs → aggregate comparison | E01,E02 | 1.5 |
| 10 | S17 | Weak Clues Can Accumulate | Many small contributions can matter together; no universal SNP count. | Qualitative accumulation schematic | E01 | 1.5 |
| 11 | S20 | Restrictions Were Later Reassessed | A dated 2008→2018 timeline: specific restrictions, then a summary-results access update with exceptions. | Historical two-event timeline | E02,E03 | 1.5 |
| 12 | S21 | Models Leave Different Signals | The released object changes from statistics to model behavior; same membership question, different mechanisms. | Aggregate output → model output contrast | E01,E04 | 1 |
| 13 | S23 | Fit Can Leave Statistical Traces | Training can affect predictions; it does not label each record for us. | Training → changed behavior | E04,E05 | 1.5 |
| 14 | S24 | Low Loss Means Good Prediction | Explain loss as prediction error/surprise before using it as evidence. | One fictional correct-label prediction | E04,E06 | 1.5 |
| 15 | S25a | Member Scores Can Shift | Convert lower loss to more member-like evidence consistently; illustrative distributions, not measured data. | Two labelled illustrative distributions | E04 | 1.5 |
| 16 | S25b | The Distributions Still Overlap | A good fit can also occur without training on that record. | Same distribution overlap enlarged | E04,E06 | 1.5 |
| 17 | S11 | A Threshold Creates a Flag | Higher membership score clears a chosen threshold; score is not membership probability. | Single score axis and threshold | E06 | 1.5 |
| 18 | S31 | Difficulty Can Mimic Membership | An easy nonmember can look more familiar than a hard member. | Record-difficulty comparison | E06 | 1.5 |
| 19 | S32 | References Supply a Comparison | Introduce reference models as controlled comparisons, not a second copy of the target. | Reference-model idea | E04 | 1.5 |
| 20 | S33 | Reference Membership Is Known | Their known in/out examples let us study behavior; transfer still depends on fit to the target setup. | Known labels around references | E04 | 1.5 |
| 21 | S36 | Compare Like With Like | Record-specific baselines address difficulty; the intended comparison must remain credible. | One record, two reference conditions | E06 | 1 |
| 22 | S37 | LiRA Compares Two Explanations | Likelihood Ratio Attack: compare how compatible the observation is with in versus out; no density formula in core. | Observation between two labelled explanations | E06 | 1.5 |
| 23 | S26 | Low Overfitting Is Not Certification | A small average training/test gap is not a general privacy guarantee. | Gap measurement versus guarantee | E05 | 1.5 |
| 24 | S41a | How Many Members Were Caught? | True-positive rate uses actual members as its denominator. | Members-only denominator | E07 | 1.5 |
| 25 | S41b | How Many Nonmembers Were Flagged? | False-positive rate uses actual nonmembers as its denominator. | Nonmembers-only denominator | E07 | 1 |
| 26 | S42a | Moving the Threshold Trades Errors | A stricter threshold changes both catches and false flags. | Same illustrative distributions, shifted threshold | E06 | 1.5 |
| 27 | S42b | ROC Shows Operating Choices | Define ROC axes and random baseline before comparing curves. | One readable ROC schematic | E06 | 1.5 |
| 28 | S43 | AUC Averages Across Thresholds | A broad ranking summary does not determine a chosen low-false-alarm operating point. | ROC with area versus selected corner | E06 | 1.5 |
| 29 | S45 | Inspect the Low-False-Alarm Corner | Compare catch rate at a stated false-alarm rate, with adequate test data. | Same ROC corner enlarged | E06,E08 | 1.5 |
| 30 | S46a | 100 Members Among 10,000 | Set the fictional candidate pool and both group sizes before arithmetic. | 100 member / 9,900 nonmember groups | E07 | 1.5 |
| 31 | S46b | 80 Members Are Flagged | The stipulated 80% catch rate yields 80 true flags. | First count revealed | E07 | 1 |
| 32 | S46c | 99 Nonmembers Are Flagged | The stipulated 1% false-positive rate yields 99 false flags. | Second count revealed | E07 | 1 |
| 33 | S46d | Only 45% of Flags Are Members | 80 true flags out of 179 total; conditional probabilities have different denominators. | 80 versus 99 count comparison | E07 | 2 |
| 34 | S46e | Base Rates Change a Flag’s Meaning | Candidate prevalence affects precision at fixed operating rates; real distribution shifts can change the rates too. | Same test, different candidate mix | E07 | 2 |
| 35 | S71 | No Observed Errors Is Not Zero Risk | Finite tests can miss rare false positives; keep testing uncertainty distinct from an exact zero rate. | Finite held-out sample | E08 | 2 |
| 36 | S56 | Define the Training Question | Pretraining, later adaptation and retrieval are different paths; this block tests training membership, not live retrieval. | Simple training-stage boundary | E10,E12 | 1 |
| 37 | S58a | Old Versus New Text Can Confound | Member and nonmember collections can differ for reasons other than training use. | Time-shifted comparison | E09 | 1.5 |
| 38 | S58b | A Model-Blind Baseline Can Win | The 2025 study found benchmark cues without consulting the target model. | Model removed from comparison | E09 | 1.5 |
| 39 | S58c | Matched Splits Test Model Leakage | Prefer known splits and comparable candidate distributions; do not equate benchmark labels with causal evidence. | Controlled split contrast | E09 | 1.5 |
| 40 | S47 | Strong References, Controlled Models | Introduce the bounded Hayes 2025 experiment before its finding. | Study setup | E10 | 1.5 |
| 41 | S59a | Above Chance, Not Certainty | Read one scoped Figure 2 view; stronger evaluation still does not settle each record. | One paper-figure panel with readable key | E10 | 1.5 |
| 42 | S59b | Individual Decisions Can Change | Repeated training reveals record-level instability distinct from aggregate error rate. | Same record across training runs | E10 | 1.5 |
| 43 | S61a | A Score Is Not a Receipt | Position paper: arbitrary post-hoc provenance requires a defensible counterfactual, not just a suspicious score. | Observed score versus missing counterfactual | E11 | 1.5 |
| 44 | S61b | Controlled Audits Ask a Different Question | Known inclusion experiments differ from proving an unknown historical training event. | Two evidence settings | E11 | 1.5 |
| 45 | S72a | Private Adaptation Has a Boundary | Introduce the 2026 pretrain–adapt study and which stage receives the stated guarantee. | Two-stage boundary | E12,E13 | 1.5 |
| 46 | S72b | Compare Data Relationships First | Overlap and distribution similarity are distinct setup conditions. | Study-condition diagram | E12 | 1.5 |
| 47 | S72c | Similar Guarantees, Different Measured Risks | One selected empirical comparison, not the dense tables or a universal ranking. | One sourced comparison | E12 | 1.5 |
| 48 | S72d | Measured Settings, Not Every LLM | State the scope and separate empirical variability from violating DP. | Boundary around studied setting | E12 | 1 |
| 49 | S40 | Hiding Probabilities Is Not a Guarantee | Label-only results refute a blanket guarantee, without teaching attack procedures. | Restricted output versus remaining evidence | E15 | 1 |
| 50 | S64 | Reduce Exposure, Then Test | Data minimization, access limits and overfitting controls serve different purposes; evaluate the actual released interface. | Concrete control at its boundary | E04,E05,E15 | 1.5 |
| 51 | S49a | DP Limits Additional Evidence | Recall the scoped probability comparison rather than re-teach DP-SGD. | Neighboring training worlds | E13 | 1.5 |
| 52 | S49b | Check the Protected Unit | Record-level and person-level adjacency are not interchangeable. | One record versus a person’s contributions | E13 | 1 |
| 53 | S50 | A Bound Is Not a Forecast | An allowed worst-case ceiling is not a prediction of achieved attack performance. | Ceiling versus one tested point | E13 | 1 |
| 54 | S51 | Tests Can Reveal a Failure | Controlled, uncertainty-aware audits can challenge a claimed guarantee or its implementation assumptions. | Claimed bound and valid observed evidence | E14 | 2 |
| 55 | S52 | Weak Attacks Cannot Certify Safety | A failed attack leaves untested alternatives; lower-bound evidence is not an upper guarantee. | Measured evidence below an unknown risk | E14 | 1.5 |
| 56 | S73 | Request Evidence Before Deployment | Fictional vendor says “99% accurate”; concrete response asks for access, candidate pool and held-out false-positive evidence. | One fictional procurement decision | E16,E07,E08 | 1.5 |
| 57 | S70 | Inference Is Evidence, Not Certainty | Single closing frame: “Membership can be sensitive. A flag still needs a credible test.” | One or two lines only | E04,E11 | 0.5 |

### Notes, technical supplement and visual treatment

**Notes:** one article per actual main frame, same stable ID/title/order. Message first (including caveat), Explanation next (what to point at and how the idea works), Details and sources last (source link, version/venue and exact section/figure, assumptions, optional technical detail). A lecturer should see the point immediately without reconstructing a paper. No duplicated “key takeaway” footer or repeated script paragraphs. Figure explanations name axes, score direction, encodings, comparison and limitation. Retained detail moved off slides must actually be moved/checked in the paired article. Entire deliberately retired subjects remain in the preserved archive rather than duplicated as long new essays.

**Main math:** no sum over SNPs, z-test, Gaussian fitting recipe, likelihood-ratio equation, Neyman–Pearson proof or audit estimator. Essential engineering concepts stay: loss direction, score versus probability, two denominators, threshold tradeoff, 80/179 count reading, scoped DP boundary and empirical-test limitations. One glanceable formula per concept at most; arithmetic can be spoken through with count diagrams.

**Optional tech:** repair a compact standalone conceptual-to-formal companion, target roughly 12–16 frames outside the 80 minutes, not a mandatory count. Add ID-only S01–S20 to its baseline before edits. Proposed retained topics: score rule and sign; correctly qualified likelihood-ratio model; reference-calibration intuition; optional Gaussian comparison with assumptions; TPR/FPR/ROC; AUC with ties; precision identity paired with the same E07 counts; finite-sample error uncertainty; DP event bound; audit confidence and interpretation. Retire baseline tech3–5 genomics moments/power and the step-by-step offline-LiRA catalog unless a narrowly justified note needs a source; archive preserves them. The full technical ID/title/migration map belongs to stage4 and must be source-checked then. No recipe for targeting real people or live data.

**Figure policy:** real source figure where it clearly teaches the selected finding; one panel at a time, source figure number and crop disclosure. Own diagrams are appropriate for invented count examples and cross-study boundaries. Dense result tables do not become unreadable screenshots. Every empirical chart requires readable axes, units, encodings, direction and a scoped takeaway. A descriptive diagram must be labelled illustrative, not mistaken for measured curves. Numeric new figures require exact inputs and a namespaced regeneration/check path recorded in evidence.

### Continuity and reuse decisions

- Read the exact baseline root outline, trustworthy-ai leaf and `courses/privacy/lectures/03-membership-inference/OUTLINE.md`. The active rigorous privacy series has the same score convention and error coordinates. Adapt the intuition/denominator discipline, not its 120-minute proof sequences or activities.
- Reuse L02's meaning of privacy as a scoped change-in-output guarantee through a self-contained recall; do not rederive randomized response or DP-SGD. The L02 interactive recovering-p request is satisfied there and does not mandate another demo here.
- Training versus inference is a short recall, not a second course map. Membership versus extraction is one boundary distinction, not the L04 case content. No L05 deletion tests are introduced as certified provenance.
- `lec03-mia.html` S29 is a text-only Colab suggestion with no linked runnable page in the frozen source. Retire that promise instead of claiming an existing HTML demo was tested. New interactive work would require a separately scoped decision.
- No main-slide “see Lecture N” back-reference. Instructor-note links may name exact content/IDs; sibling files remain unchanged in this child.

## Request coverage

| Comment | Baseline page/title | Planned response / IDs | Outline block / future package |
|---|---|---|---|
| C01 | All70 main +70 note +20 tech | Full paired-note refresh and scoped tech repair | A–E / P1–P5, tech coordinator |
| C02,C03,C06 | Dense15–18,37–39; catalog54–61 | Concept-first, counts and assumptions; formal material optional | A–E |
| C04 | Existing90-minute assumptions | Exact80-minute sequence above | All blocks |
| C05,C08 | 13/20 historical;47/54–61 modern | E01–E03 history corrected; E09–E12 bounded2025–26 studies | A,D |
| C07 | All paired articles | Message → Explanation → Details/sources, no lost qualifications | All blocks |
| C09 | Course workflow | Separate lecture branch/content commit; parent final PR. Sequential-only component superseded by C21. | Parent coordination |
| C10 | L01-specific | No reopening L01; L03 still motivation-led under C14 | Not a new L03 scope |
| C11 | Examples7–9,13–20 | Fictional cohort, historical case, incremental count example, current study | A,C,D |
| C12,C13 | 67–70 checklist/practice/takeaways/closer | Retire67–69; S73 applied decision then only S70 short close | E |
| C14 | 2–4 contents/map/divider | Retire S02–S04; S05 motivation follows title | A |
| C15 | Earlier go-ahead | Course authorization, not approval of this unseen child outline | Approval hold |
| C16 | All pre-refresh teaching files | Existing byte-identical archive remains immutable | Parent/archive invariant |
| C17 | Compact41/46/58, etc. | Incremental splits S41a/b,S42a/b,S46a–e,S58a–c,S72a–d | B–D |
| C18,C19,C20 | L02-specific | No new L03 recovering-p demo or inferred outline approval | Out of L03 scope |
| C21,C22 | Parallel workflow amendment | Isolated L03 plan/build after gates, checkpoint/resume if real usage limit | Parent plan-v7 |

## Baseline 70-frame inventory and migration map

Every original main frame is accounted for below. Baseline IDs already match note articles. “Retire” means remove from active main and its one-to-one note sequence; preserve original in the archive. Unique necessary detail for a retained concept moves to the named note, not nowhere. New IDs S71–S73 are unused at baseline; S72a–d are the four-step new study sequence. Splits never recycle a retired original ID.

| Old page | Stable ID | Exact baseline title | Decision / target |
|---:|---|---|---|
| 1 | S01 | Membership Inference Attacks | Reframe / move to S01 (target p1). |
| 2 | S02 | Contents | Retire opening contents. |
| 3 | S03 | Where This Lecture Sits | Retire repeated course map; necessary training/use recall on S56. |
| 4 | S04 | The Question | Retire opening divider. |
| 5 | S05 | One Yes-or-No Question | Reframe / move to S05 (target p2). |
| 6 | S06 | The Simplest Leak | Retire universal leak hierarchy; qualified distinctions in S08/S05 notes. |
| 7 | S07 | Why Membership Alone Hurts | Reframe / move to S07a (target p3), S07b (target p4). |
| 8 | S08 | When Membership Is the Secret | Reframe / move to S08 (target p5). |
| 9 | S09 | Who Asks, and Why | Retire actor catalog; legitimate audit role in S61b and S51. |
| 10 | S10 | The Threat Model | Reframe / move to S10a (target p6), S10b (target p7). |
| 11 | S11 | A Score and a Threshold | Reframe / move to S11 (target p17). |
| 12 | S12 | The First Attack | Retire divider. |
| 13 | S13 | Before Neural Nets: The Genome Leak | Reframe / move to S13 (target p8). |
| 14 | S14 | Genomics in 60 Seconds | Reframe / move to S14 (target p9). |
| 15 | S15 | Homer's Statistic | Retire core formula; old derivation remains archived, not reattributed. |
| 16 | S16 | Why One SNP Says Nothing | Retire SNP moment derivation; qualitative idea on S17. |
| 17 | S17 | One SNP Whispers, 500,000 Shout | Reframe / move to S17 (target p10). |
| 18 | S18 | How Many SNPs Are Enough? | Retire power/count calculation from active material. |
| 19 | S19 | What the Paper Reported | Retire detailed result catalog; S13 note distinguishes study methods. |
| 20 | S20 | Impact: NIH Pulled the Data | Reframe / move to S20 (target p11). |
| 21 | S21 | Same Attack, New Target | Reframe / move to S21 (target p12). |
| 22 | S22 | The Basic Attack | Retire divider. |
| 23 | S23 | Models Fit What They Saw | Reframe / move to S23 (target p13). |
| 24 | S24 | Loss Is the Score | Reframe / move to S24 (target p14). |
| 25 | S25 | The Two Bells | Reframe / move to S25a (target p15), S25b (target p16). |
| 26 | S26 | Overfitting Drives MIA | Reframe / move to S26 (target p23). |
| 27 | S27 | Confidence Works Too | Move alternative score caveat to S24/S10b notes, no algorithm catalog. |
| 28 | S28 | A Theory Anchor | Retire duplicate theory frame; essential caveat on S26, optional qualified math. |
| 29 | S29 | Try It Yourself | Retire unlinked Colab promise; no new core activity. |
| 30 | S30 | Shadow Models | Retire divider. |
| 31 | S31 | One Threshold Is Crude | Reframe / move to S31 (target p18). |
| 32 | S32 | The Shadow Idea | Reframe / move to S32 (target p19). |
| 33 | S33 | The Shadow Pipeline | Reframe / move to S33 (target p20). |
| 34 | S34 | Why It Transfers | Move transfer assumptions to S33 note; do not assert guaranteed transfer. |
| 35 | S35 | Stronger Attacks | Retire divider. |
| 36 | S36 | Not All Records Are Equal | Reframe / move to S36 (target p21). |
| 37 | S37 | LiRA: Likelihood Ratio Attack | Reframe / move to S37 (target p22). |
| 38 | S38 | Deciding on a New Record | Move formal decision example to optional tech if retained after source check. |
| 39 | S39 | Two In-vs-Out Bells | Move likelihood-ratio math to optional tech; intuitive comparison on S37. |
| 40 | S40 | Label-Only Attacks | Reframe / move to S40 (target p49). |
| 41 | S41 | Scoring an Attack: TPR and FPR | Reframe / move to S41a (target p24), S41b (target p25). |
| 42 | S42 | The ROC Curve | Reframe / move to S42a (target p26), S42b (target p27). |
| 43 | S43 | AUC and Its Blind Spot | Reframe / move to S43 (target p28). |
| 44 | S44 | Average Accuracy Lies | Retire duplicate average-accuracy slogan; S43 note covers imbalance; new S71 covers finite-test uncertainty. |
| 45 | S45 | TPR at Low FPR | Reframe / move to S45 (target p29). |
| 46 | S46 | Base Rates: What an Accusation Is Worth | Reframe / move to S46a (target p30), S46b (target p31), S46c (target p32), S46d (target p33), S46e (target p34). |
| 47 | S47 | Does LiRA Work on LLMs? | Reframe / move to S47 (target p40). |
| 48 | S48 | What It Means | Retire divider. |
| 49 | S49 | DP Caps the Attacker | Reframe / move to S49a (target p51), S49b (target p52). |
| 50 | S50 | A Concrete Bound | Reframe / move to S50 (target p53). |
| 51 | S51 | Auditing Flips the Attack | Reframe / move to S51 (target p54). |
| 52 | S52 | Auditing in Practice | Reframe / move to S52 (target p55). |
| 53 | S53 | Modern Models | Retire divider. |
| 54 | S54 | Detecting Pretraining Data | Retire Min-K algorithm/result case; matched-comparison lesson on S58a–c. |
| 55 | S55 | Diffusion Models Too | Retire diffusion/extraction case; distinct L04 scope. |
| 56 | S56 | Is MIA Well-Posed at Scale? | Reframe / move to S56 (target p36). |
| 57 | S57 | Why Scale Breaks It | Retire universal scale-breaks claim; conditional findings on S59a/b. |
| 58 | S58 | The Benchmark Trap | Reframe / move to S58a (target p37), S58b (target p38), S58c (target p39). |
| 59 | S59 | Give the Attack Everything | Reframe / move to S59a (target p41), S59b (target p42). |
| 60 | S60 | Ask About a Dataset, Not a Record | Retire dataset-inference recipe and p-value-as-proof; unit distinction on S08. |
| 61 | S61 | MIA in the Courtroom | Reframe / move to S61a (target p43), S61b (target p44). |
| 62 | S62 | Reading MIA Results at Scale | Retire repeated four-card checklist; distinctions distributed at their teaching points. |
| 63 | S63 | Defenses | Retire divider. |
| 64 | S64 | Shrink the Gap | Reframe / move to S64 (target p50). |
| 65 | S65 | Heuristics Are Not Proof | Retire repeated guarantee recap; S50/S52 carry its distinction. |
| 66 | S66 | DP-SGD: The Principled Defense | Retire duplicate DP-SGD lesson; S49a self-contained recall. |
| 67 | S67 | A Defender's Checklist | Retire closing checklist; new S73 is one concrete decision, not another summary. |
| 68 | S68 | Practice: Boardroom Questions | Retire boardroom-question list/mandatory activity framing. |
| 69 | S69 | Key Takeaways | Retire duplicate takeaways; only S70 ends. |
| 70 | S70 | (Closer: In or out?) | Reframe / move to S70 (target p57). |

## Stage4 and approval gate

After Albert approves these stages, the owner will issue a **new version** with complete slide-level must/prefer/decision specs, note migration requirements, exact selected figure sources, technical-supplement stable-ID map, checks and disjoint package paths. Likely package grouping: P1 motivation/history; P2 signal/reference intuition; P3 metrics/count example; P4 current evidence; P5 controls/audits/closing plus one designated tech owner. These are planning boundaries only. No worker should begin content edits from this draft.

The parent coordinator receives an outline-delta handoff: revised lecture/tech counts, audience/duration status, section start IDs and actual line anchors, note structure, retired topics and any affected cross-lecture note references. It updates shared outlines only in a separately authorized integration checkpoint after exact-child review. Do not make simultaneous OUTLINE edits to satisfy the ordinary same-change rule; parallel ownership is the explicit workflow exception.

**Approval question for Albert:** approve the 80-minute concept-first arc, incremental error/count emphasis, concise history, bounded 2025–26 evidence and exclusion of the technical attack catalog? No build, PR or merge is implied by this proposal.
