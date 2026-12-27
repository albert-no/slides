# Lecture 03 — full stage4 work order, version2

## Changes since plan-v1
Albert approved stages1–3 through **C23,27December2026,14:22KST**. This version completes the approved57-frame/80-minute arc: per-frame main/note/exhibit requirements; a15-frame optional technical companion; exact toy inputs; visually verified source-panel choices; child-owned assets/checks; original-ID retirements; and the parent-only shared-surface handoff. **Plan-v1 remains frozen.**

The2026comparison is qualified to **same reported ε**, not equal full privacy guarantees (E18). The source-verified2025scaling comparison uses readable AUC bars from the published Figure2(a)legend (E23), not a reduced six-curve image. The separate instability finding uses Figure5(b)without conflating the two setups. These are factual clarifications, not a changed argument or approval request.

**Release status:** complete stage4 work order; implementation is authorized when slides-review announces this exact plan-v2 pointer. There is no outstanding Albert outline-approval gate. Parent plan-v8 governs concurrent-worker isolation. No PR, parent integration or merge is authorized.

## Frozen baseline, scope and owner boundaries
- Job/branch:`2026-12-27-trustworthy-ai-lec03-membership`.
- Baseline:`f781750171f2b76f57b30e35db03f61e558236ec`.
- Large; maximum3review rounds. Mixed-background graduate working students, concept-first engineering,80minutes total; optional tech outside that time.
- Existing main/note70frames/articles, stableS01–S70; tech20frames currently without IDs. Before content edits, add tech-localS01–S20 in a separate ID-only commit. No log, formatting or other-file changes in that commit. Report its SHA. Never renumber main/note IDs.
- Teaching ownership: only `courses/trustworthy-ai/lec03-mia.html`, `lec03-mia-note.html`, `lec03tech.html`, and the explicitly authorized new assets/check below. One lecture worker may execute its packages serially; they do not require nested subagents.
- Record ownership: copy only this child’s frozen plans and current living records into `log/2026-12-27-trustworthy-ai-lec03-membership/`; never copy reviewer scratch, parent records or siblings’ logs. Work reports are executor-owned. Reviewer files remain unchanged.
- **Untouched:** reference/, shared scripts, shared existing figures, all OUTLINE.md files, other lectures, backup originals, other courses, unrelated files. Read/reuse existing assets only unchanged. No child integration, cherry-pick/rebase/squash, force-push, branch deletion or main push.
- No new HTML demo, compulsory exercise, private/student data, attack execution, current litigation conclusion or extra case catalogue. Preserve L03/L04/L05 topic boundaries from the approved proposal.

## Requirements inherited by every per-ID specification
**MUST** means acceptance requirement. **PREFER [judgment]** means the proposed teaching/layout choice; slides may improve it within the argument. **SLIDES DECIDES** covers component composition, alignment and necessary readability splits, never required facts/scope/time. No markup, pixel or font-size specification is given here; current DESIGN_SYSTEM governs.

1. **MUST:** one point and one exhibit per content frame, motivation immediately after title, no contents/divider wall, no recurring end checklist and only S70 as the brief final summary. No shrink-to-fit. Frame count is a target, not a cap; divide an overfull frame into logical steps and report stable lettered IDs and redistributed minutes.
2. **MUST:** every main frame has one matching note article, same ID/title/order. Message → Explanation → Details and sources. Explain axes/encodings/direction before interpreting plots. State assumptions in Message and on main where needed; Details cannot rescue an overclaim in the title/body/key/alt text. Links include the exact publication/section/figure/version in evidence. No copied chat, hidden reasoning or repeated script filler.
3. **MUST:** all student-visible diagrams distinguish illustrative arithmetic, conceptual diagrams and reported measurements. Original figures use E19/E20/E21orE22inputs; no aesthetically drawn curve implies empirical data. Paper figures remain crop-only, with external keys and provenance.
4. **MUST:** main score convention is higher membership score→more member-like; low raw loss means better fit, not automatically membership. Source figures using raw loss retain explicit local axes. A score/LR is not a calibrated posterior. IN/OUTcolors in source images are local and must be explained; do not repaint them to match original-diagram colors.
5. **PREFER [judgment]:** use supplied sequence and sparse exhibits. Component names below are suggestions only; use `.diagram-flow`, `.grid-2`, `.math-block`, `.highlight`, `.card`, figure-first or title/end composition as appropriate. Never turn the plan’s explanatory prose into full-slide paragraphs.
6. **MUST:** note-only or tech-only material actually lands there in the same edit. Whole deliberately retired subjects remain in the immutable archive and are not re-endorsed through copied outdated essays. Main-facing references name concepts, not “see LectureN.” Fix all pointers inside these three files against final IDs/pages.

## Approved argument and time
Membership inference is a fallible statistical privacy test, not a training-data receipt. A useful signal needs a credible comparison, interpretable errors and a clearly bounded protection claim.

By the end, students should distinguish records from people; explain a score/threshold/reference comparison; read TPR, FPR and base-rate effects; recognize benchmark/provenance limitations; and ask what a scoped guarantee or controlled audit actually establishes. Survey cutoff: **2026-12-27**, bounded to evidence E01–E25, not an exhaustive literature survey. The approved retirements exclude active Homer power derivations, an attack catalogue, operational testing, extraction case deep dives (L04), and deletion/unlearning claims (L05).

| Package/block | Target pages | Frames | Minutes |
|---|---:|---:|---:|
|P1 motivation/history|1–11|11|15|
|P2 scores/references|12–23|12|17|
|P3 error interpretation|24–35|12|18|
|P4 current evidence|36–48|13|18.5|
|P5 decisions/closing|49–57|9|11.5|
|**Core total**|**1–57**|**57**|**80**|
|P6optional tech|independent1–15|15|outside core|

## Exhibit catalog: exact facts and reproducibility

### Published exhibits — fixed source panels and one approved redraw
**R01 — E06/E17, Carlini et al., IEEE S&P2022, Figure3, bottom-right panel only.** Source author PDF printedp5:hard-to-fit/outlier example. Keep all data marks, thumbnail, original panel title and x ticks. External key must identify x=loss(log),left=better fit;y=reference-model count;source pink=IN,blue=OUT. The panel’s original y numbers are shared elsewhere in the paper; do not invent y ticks. Main compares qualitative distributions, not precise heights. Cite “Carlini et al., IEEE S&P2022 — Figure3, one panel cropped; external key added.” Full source setup is E06/E25: 1,024 reference models trained on random half-subsets of CIFAR-10; the displayed losses concern one fixed truck image. Keep this detail in the note, with a visible “CIFAR-10 reference-model example” qualifier. Remaining panels are omitted, not redrawn. Approved for S36 and optionalT08. Prospective file:`figs/lec03-membership/carlini2022-fig3-hard-outlier.png`.

**R02 / G15 — E10/E23, Hayes et al., NeurIPS2025, Figure2(a) AUC legend replotted.** The original plot was visually inspected at printedp5; its multi-curve legend becomes too small at the available height. Use the six exact model/value pairs from E23as readable zero-origin0–1bars, with a0.5random-ranking line. No error bars, smoothedROC or digitized curve coordinates. Caption: “Hayes et al., NeurIPS2025 — Figure2(a), selected reported AUCs; redrawn.” Explain higherAUC=stronger ranking discrimination, not privacy or per-record certainty. The original Figure 2 source remains linked in the note, with its setting from E10/E25: controlled GPT-2-family models, C4 subsets, one epoch with proportionally scaled token budgets, LiRA and 128 reference models. Prospective generated file:`figs/lec03-membership/hayes2025-fig2a-auc.svg`. The former Figure2(a)PNGpath is not authorized.

**R03 — E10/E17, Hayes et al., NeurIPS2025, Figure5(b) only.** Source proceedings PDF printedp8:single unstable member example. Keep axes, originallegend,median/IQR,flip/FPRannotation and every data mark. External key:x=per-token loss,lower=better prediction;y=reference density;blue=IN,orange=OUT;purple=middle half of retrained-target losses,dashed=median. Explain “flip≈0.5” as decisions varying across retrainings, not error probability. A short visible setup qualifier names a separate repeated-training diagnostic. Note explains 127 targets of the 302M architecture, fixed records and 128 shared references, per-seed calibration, and the sample-count discrepancy E17; omit the training sample count. Cite “Hayes et al., NeurIPS2025 — Figure5(b), cropped; external key added.” Prospective file:`figs/lec03-membership/hayes2025-fig5b.png`.

R01/R03and the source forR02were inspected as source-page renders and separate previews in reviewer scratch. Capture the two production crops from the source PDFs at readable quality; regenerate R02from E23values. No scratch image is a mandated final asset. Required labels must read at final slide size, not merely exist in the PNG. Keep aspect ratio. Source-linked numeric facts belong in notes; no source harvesting or asset choice remains open for these panels.

### Original/generated exhibits — MUST use the following inputs
An original diagram that is only a conceptual flow needs no numeric generator. Every numeric display below is reproducible through the single namespaced child check; it must not be supplied by eye or a screenshot of untracked calculations.

|Code|Frame use|Required source/inputs and invariant|Authorized optional SVG filename under figs/lec03-membership/|
|---|---|---|---|
|G01|S25a|E19score bins0–4 and both exact probability vectors; each group sums1|score-distributions.svg|
|G02|S25b|Same values asG01; overlap means both groups have nonzero mass, not an area invented between smooth bells|score-overlap.svg|
|G03|S11|Same bins; thresholdt4,flagged side≥4|score-threshold.svg|
|G04|S42a|Same bins;t4→t3 changes(FPR,TPR)from(.01,.80)to(.10,.90)|threshold-tradeoff.svg|
|G05|S42b|All6E19ROCpoints,commonlinear percentage axes,chance diagonal|roc-full.svg|
|G06|S43|Same points,area shading; randomized-tie interpretation,not unmeasured smooth curve|roc-auc.svg|
|G07|S45|SameROCrestricted toFPR0–.10;do not alter points or rename axes|roc-low-fpr.svg|
|G08|S46a|N10000,M100,OUT9900|base-pool.svg|
|G09|S46b|M100,TPR.8,TP80,FN20|base-members.svg|
|G10|S46c|OUT9900,FPR.01,FP99,TN9801|base-nonmembers.svg|
|G11|S46d|TP80,FP99,flags179,precision80/179|base-flags.svg|
|G12|S46e|Same rates;π.01versus.5,N10000;secondTP4000,FP50,flags4050|base-prevalence.svg|
|G13|S71|Zero observed of100;E21independent fixed-rule illustration,not a measured dataset|zero-observed.svg|
|G14|S72c|E18three source cells:.90,.89,.62,in that dataset order;axis0–1,chance.5,no error bars|marek2026-prefix-eps8.svg|
|G15|S59a|E23six exact model/AUC pairs;axis0–1,chance.5,no error bars|hayes2025-fig2a-auc.svg|

The filenames are authorized if external SVGs help; inline figures in the owned HTML are also allowed. Do not create additional namespaced files without reporting the need. Rendering controls are slides’ choice, but axis domain, labels, numerical inputs and scientific meaning are fixed. The checker must either regenerate externalSVGs or regenerate/compare the numeric coordinates/text embedded in HTML, not merely repeat constants unrelated to the delivered display.

**MUST implement** `courses/trustworthy-ai/checks/check-lec03-membership.py` as a deterministic generator/validator limited to these figures and teaching invariants. No network, attacks, model training or private data. It checks E07/E19–E23arithmetic, probability sums, threshold/ROC consistency, tied AUC, Gaussian toy, binomial arithmetic, named empirical cells and declared display geometry. It also checks actual main/noteIDs,title parity,slide order/timings,total80and tech IDs. Report run command and outputs in work-r1; do not copy raw session output into reviewer records. A single script is sufficient; no global/shared-script changes.

## Main slide-level specifications
Each entry inherits the MUST contract above. Point/title/time and main qualifiers are **MUST**; exhibit composition is **PREFER [judgment]** within the exact source/input constraints; layout is **SLIDES DECIDES**. “Txx” below means a tech-local Sxx ID, not a renumbered main ID.

### S01 · target p1 · 0.5 min — Membership Inference Attacks
- **MUST point:** Title; the session asks what a membership signal does and does not establish.
- **MUST main:** Course/lecture title and lecturer; no contents or course-map preview.
- **Exhibit:** Title composition only.
- **Note / tech:** Message names the practical question and80-minute mode; no reading-list essay. TechT01 is independently framed.
- **Evidence:** —. **Suggested component:** title-slide.
- **Acceptance:** First content frame is S05; no added divider wall.

### S05 · target p2 · 1.5 min — Was This Record Used?
- **MUST point:** One candidate record and one training set; distinguish the factual question from an inferred answer.
- **MUST main:** Define membership as whether this particular record was used for this training stage. Show “prediction, not a confirmed answer.”
- **Exhibit:** Original record→trained-model diagram; one fictional candidate with an unknown IN/OUT status. No numbers or private text.
- **Note / tech:** Explain record versus training collection, why tester may already possess candidate; link E04. Formal decision rule goes to T06.
- **Evidence:** E04. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** A reader can name the candidate, training event and unknown fact without assuming extraction.

### S07a · target p3 · 1.5 min — Participation Can Be Sensitive
- **MUST point:** Fictional condition-specific cohort; participation matters under the stated admission rule.
- **MUST main:** Explicitly label fictional; stated eligibility is adults with a depression diagnosis. Do not generalize this rule to actual clinical trials.
- **Exhibit:** Original fictional depression-study diagram: eligibility requires an adult depression diagnosis→participation→sensitive implication. Use role labels, no real patients; E24is an invented admission rule.
- **Note / tech:** Explain participation sensitivity only under that eligibility rule; no blanket inference from clinical-trial enrollment. Optional alternate workplace example in Details only. No tech.
- **Evidence:** E16,E24. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Eligibility condition stays visible and source case is not passed off as an incident.

### S07b · target p4 · 1.5 min — A Flag Is Not a Diagnosis
- **MUST point:** A membership prediction can be wrong; do not turn it into a medical claim.
- **MUST main:** Flag ≠ confirmed membership or diagnosis.
- **Exhibit:** Reuse the fictional cohort, but place an uncertain membership flag between observation and claimed status; do not add a diagnosis icon as a confirmed output.
- **Note / tech:** Explain false positives in plain language before metric terminology, and why record/person links need evidence. No tech.
- **Evidence:** E16,E24. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** No invented accuracy or confidence percentage; the uncertain link is visible.

### S08 · target p5 · 1 min — Record, Person, Dataset Differ
- **MUST point:** Fix the inference unit; a record does not automatically identify its author or every dataset contributor.
- **MUST main:** The tested unit must be named; membership does not by itself establish authorship, consent or all contributions.
- **Exhibit:** Original three-level unit diagram: one record / a person with multiple records / a dataset collection.
- **Note / tech:** Define each unit with the same fictional setting; L04 extraction and L05 removal receive only brief boundary contrasts. No algorithm or case deep dive.
- **Evidence:** E16. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Does not imply a strict hierarchy from membership to all stronger disclosures.

### S10a · target p6 · 1.5 min — What Is Already Known?
- **MUST point:** Candidate record and appropriate background knowledge are part of the setup.
- **MUST main:** A test depends on what the tester already knows.
- **Exhibit:** Original tester-input diagram: candidate record, relevant background data, model observation. Label inputs separately.
- **Note / tech:** Distinguish a known candidate from discovering a previously unknown person; ground-truth membership is available for evaluation, not automatically for real targets. T07 formalizes fixed worlds.
- **Evidence:** E04. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** No “from the model alone” claim when other inputs are shown.

### S10b · target p7 · 1.5 min — What Can the Tester See?
- **MUST point:** Text, probabilities and weights are different access conditions, not interchangeable black boxes.
- **MUST main:** Different access, different possible tests.
- **Exhibit:** Original three access cards as one comparison: returned text/labels; returned probabilities; downloadable weights.
- **Note / tech:** Spell out that a chat interface need not expose probabilities; weights permit local computations under the model/setup, not a claim that every service exposes gradients. Label-only caveat returns at S40.
- **Evidence:** E04,E15. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** No universal “most attacks work on any black-box API” or invented product capability.

### S13 · target p8 · 1.5 min — Genomic Averages Raised Privacy Alarms
- **MUST point:** A dated 2008 study demonstrates the risk category; not a deployed-model incident.
- **MUST main:** Homer et al. studied genomic mixtures and implications for aggregate releases; not an AI-service breach.
- **Exhibit:** Original historical case diagram, not a measured plot: known-genotype subject + released cohort statistics → membership concern. Date2008 and cite E01.
- **Note / tech:** Use E01 locators; separate simulation from laboratory mixtures. Do not reproduce the old universal500,000/1,000-person claims or say first-ever attack. No genomics derivation in active tech.
- **Evidence:** E01. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Study identity, date and required external genotype are explicit.

### S14 · target p9 · 1.5 min — Released Averages, Known Genome
- **MUST point:** The target genotype and reference information are separate ingredients.
- **MUST main:** Averages were released; a target genotype was already known.
- **Exhibit:** Original conceptual column-average diagram: rows of fictional DNA features→released averages, alongside separately known target genotype/reference. No numeric frequencies needed.
- **Note / tech:** Define genetic variant in one sentence, explain the reference comparison, not a genetics tutorial. Mention real genotype coding is not the binary simplification in the archive.
- **Evidence:** E01,E02. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Every required source of information has its own labelled arrow; no implication that averages alone name unknown people.

### S17 · target p10 · 1.5 min — Weak Clues Can Accumulate
- **MUST point:** Many small contributions can matter together; no universal SNP count.
- **MUST main:** Many weak clues can accumulate under the study setup.
- **Exhibit:** Original qualitative accumulation diagram with several tiny clues feeding one comparison; no calibrated curve, counts, slope or universal threshold.
- **Note / tech:** Explain why per-feature small influence does not automatically mean aggregate secrecy. No independent-SNP theorem or power calculation in this active edition.
- **Evidence:** E01. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Label diagram conceptual; do not imply unlimited independent evidence or guaranteed identification.

### S20 · target p11 · 1.5 min — Restrictions Were Later Reassessed
- **MUST point:** A dated 2008→2018 timeline: specific restrictions, then a summary-results access update with exceptions.
- **MUST main:** Historical policy response was revised; not all data were removed or later opened.
- **Exhibit:** Original two-event timeline:28Aug2008 NIH access restriction;1Nov2018 summary-results access update with sensitive-study exceptions.
- **Note / tech:** E02/E03 exact historical scope; explain later transition rather than claiming every dataset became public that day. No current legal advice or unsupported2026status sentence.
- **Evidence:** E02,E03. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Dates agree with the cited primary documents; paper publication29Aug2008 is not confused with NIH action date.

### S21 · target p12 · 1 min — Models Leave Different Signals
- **MUST point:** The released object changes from statistics to model behavior; same membership question, different mechanisms.
- **MUST main:** Same membership question, different signals/mechanisms.
- **Exhibit:** Original cross-domain comparison with two releases: aggregate table and trained-model behavior.
- **Note / tech:** Bridge E01→E04 without calling Shokri the identical Homer algorithm; record membership versus extraction remains distinct.
- **Evidence:** E01,E04. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Not a five-row equivalence table or universal attack hierarchy.

### S23 · target p13 · 1.5 min — Fit Can Leave Statistical Traces
- **MUST point:** Training can affect predictions; it does not label each record for us.
- **MUST main:** Fitting data can change predictions; it need not label every record.
- **Exhibit:** Original training/held-out conceptual diagram. No measured generalization-gap bars.
- **Note / tech:** Explain why unseen similar examples may also be predicted well; use a fictional prediction task rather than a named product. T06/T09 hold formal scores.
- **Evidence:** E04,E05. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Uses “can,” not every member always gets a better prediction.

### S24 · target p14 · 1.5 min — Low Loss Means Good Prediction
- **MUST point:** Explain loss as prediction error/surprise before using it as evidence.
- **MUST main:** Loss means prediction error/surprise; lower is better fit.
- **Exhibit:** Original one-record classifier example with correct label shown; compare “better predicted” and “more surprising,” without invented benchmark results.
- **Note / tech:** Define true-label negative log probability only in Details, state known-label/probability-access assumptions. For free text the observation model differs. T06 carries s=−loss.
- **Evidence:** E04,E06. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Raw loss, membership score and posterior probability are not conflated.

### S25a · target p15 · 1.5 min — Member Scores Can Shift
- **MUST point:** Convert lower loss to more member-like evidence consistently; illustrative distributions, not measured data.
- **MUST main:** Illustrative scores can differ between IN and OUT; higher score is more member-like, not a probability.
- **Exhibit:** G01 exact E19 score bars, both groups on the same score/proportion axes.
- **Note / tech:** Explain E19 is stipulated, deliberately strong toy data; pair labels directly with each group. T14/T15 reuse the same distribution.
- **Evidence:** E04 / E19. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Every bin height matches E19 and each group sums to1; visible “illustrative, not measured.”

### S25b · target p16 · 1.5 min — The Distributions Still Overlap
- **MUST point:** A good fit can also occur without training on that record.
- **MUST main:** The same score can occur in either group.
- **Exhibit:** G02 same E19 distribution, highlighting bins where both groups have positive mass; no extra curve invented.
- **Note / tech:** Read overlap before the threshold concept; explain scores alone do not identify ground truth.
- **Evidence:** E04,E06 / E19. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** No deterministic separation suggested by shading; numbers identical to S25a.

### S11 · target p17 · 1.5 min — A Threshold Creates a Flag
- **MUST point:** Higher membership score clears a chosen threshold; score is not membership probability.
- **MUST main:** A chosen threshold converts a score into a flag.
- **Exhibit:** G03 E19 bars with the t=4 threshold and flagged region s≥4.
- **Note / tech:** State the consistent ≥ convention, not the old below-threshold member rule for loss. T06 formal rule.
- **Evidence:** E06 / E19. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Correct flagged side; t is a rule, not a posterior or confidence level.

### S31 · target p18 · 1.5 min — Difficulty Can Mimic Membership
- **MUST point:** An easy nonmember can look more familiar than a hard member.
- **MUST main:** Record difficulty can imitate familiarity.
- **Exhibit:** Original two fictional record descriptions: easy even when excluded versus unusual when excluded. No invented empirical histograms.
- **Note / tech:** Explain this is a conceptual contrast motivating references; E06 supplies the actual paper example on S36. T08 extends it.
- **Evidence:** E06. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Does not claim all easy records are members or that hardness alone measures privacy.

### S32 · target p19 · 1.5 min — References Supply a Comparison
- **MUST point:** Introduce reference models as controlled comparisons, not a second copy of the target.
- **MUST main:** References provide a comparison with known inclusion.
- **Exhibit:** Original reference-model comparison: known training collection→reference observations.
- **Note / tech:** Explain what a reference is and why matching the target setting matters; do not give executable training/query instructions.
- **Evidence:** E04. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** References are not described as exact copies or guaranteed counterfactuals of an opaque service.

### S33 · target p20 · 1.5 min — Reference Membership Is Known
- **MUST point:** Their known in/out examples let us study behavior; transfer still depends on fit to the target setup.
- **MUST main:** Reference membership is known for evaluation.
- **Exhibit:** Original known-IN/known-OUT labels for reference experiments around a candidate.
- **Note / tech:** Explain known labels versus target unknown; scope limitations remain in Message as well as Details. T09 receives Gaussian model, not the full shadow-training recipe.
- **Evidence:** E04. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** No unlabelled arrow implying access to target training data.

### S36 · target p21 · 1 min — Compare Like With Like
- **MUST point:** Record-specific baselines address difficulty; the intended comparison must remain credible.
- **MUST main:** Compare one record under included and excluded reference conditions.
- **Exhibit:** R01 source Carlini Figure3 bottom-right panel, complete data region and original x ticks; external key for IN/OUT and count/loss axes.
- **Note / tech:** Read the source panel exactly as R01; explain its role is per-record comparison, not a generic performance forecast. T08 may reuse the same source crop.
- **Evidence:** E06 / E17. **Suggested component:** figure-first.
- **Acceptance:** No repainted histogram or cropped-out data; x is loss (lower better fit), not our higher-is-member score.

### S37 · target p22 · 1.5 min — LiRA Compares Two Explanations
- **MUST point:** Likelihood Ratio Attack: compare how compatible the observation is with in versus out; no density formula in core.
- **MUST main:** LiRA: Likelihood Ratio Attack. Compare how compatible the observation is with IN versus OUT references.
- **Exhibit:** Original two-explanation compatibility diagram for one observed value. Use prose labels, no invented density values.
- **Note / tech:** Explain ratio evidence is not probability of membership; references/fits are approximations. T07/T09/T11/T12 carry the formal model and toy calculation.
- **Evidence:** E06. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Definition precedes method name; no Gaussian formula or operational recipe in core.

### S26 · target p23 · 1.5 min — Low Overfitting Is Not Certification
- **MUST point:** A small average training/test gap is not a general privacy guarantee.
- **MUST main:** Low overfitting does not certify privacy.
- **Exhibit:** Original comparison of “small average train/test gap” with “privacy not certified”; no empirical monotonic-gap chart.
- **Note / tech:** Use E05 scope; avoid unqualified necessity/sufficiency or ordering all attacks. Optional bounded-loss theorem is deliberately excluded, not silently reproduced.
- **Evidence:** E05. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Message, title and alt text retain the caveat; no “gap closed→no leakage.”

### S41a · target p24 · 1.5 min — How Many Members Were Caught?
- **MUST point:** True-positive rate uses actual members as its denominator.
- **MUST main:** True-positive rate: share of actual members flagged.
- **Exhibit:** Original members-only denominator diagram; “flagged members / actual members,” no counts yet.
- **Note / tech:** Define TPR in full before acronym; do not call this precision. T14 formal conditional probability.
- **Evidence:** E07. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Denominator is actual members, not all flags or all candidates.

### S41b · target p25 · 1 min — How Many Nonmembers Were Flagged?
- **MUST point:** False-positive rate uses actual nonmembers as its denominator.
- **MUST main:** False-positive rate: share of actual nonmembers flagged.
- **Exhibit:** Original nonmembers-only denominator diagram; “flagged nonmembers / actual nonmembers.”
- **Note / tech:** Define FPR; distinguish it from share of flags that are wrong. T14.
- **Evidence:** E07. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Denominator and false-flag direction correct.

### S42a · target p26 · 1.5 min — Moving the Threshold Trades Errors
- **MUST point:** A stricter threshold changes both catches and false flags.
- **MUST main:** A stricter threshold trades fewer false flags for fewer catches.
- **Exhibit:** G04 E19 threshold t=4 versus t=3, same underlying score bars; show both operating-rate pairs, not independently adjusted values.
- **Note / tech:** Read threshold movement with both rates; source is illustrative. T14 deterministic points versus randomized ties.
- **Evidence:** E06 / E19. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** t4=(1%FPR,80%TPR);t3=(10%,90%); no fixed-TPR threshold sweep.

### S42b · target p27 · 1.5 min — ROC Shows Operating Choices
- **MUST point:** Define ROC axes and random baseline before comparing curves.
- **MUST main:** ROC places false-positive rate on x and true-positive rate on y.
- **Exhibit:** G05 exact E19 ROC operating points with the chance diagonal. Axes use consistent percentage or0–1 units.
- **Note / tech:** Explain lower x/higher y is stronger discrimination, diagonal chance; connections between discrete points require tie randomization or are explicitly guides. T14.
- **Evidence:** E06 / E19. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Origin/endpoints/point order exact; no smoothly invented empirical curve.

### S43 · target p28 · 1.5 min — AUC Averages Across Thresholds
- **MUST point:** A broad ranking summary does not determine a chosen low-false-alarm operating point.
- **MUST main:** AUC summarizes ranking across thresholds, not a chosen operating point.
- **Exhibit:** G06 same ROC with its full-area interpretation; numeric AUC may stay off core.
- **Note / tech:** Explain area/ranking intuition and why a good average can hide the left corner; T15 supplies half-weighted ties and0.951 toy check.
- **Evidence:** E06 / E19. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Does not call AUC a per-record membership probability or precision.

### S45 · target p29 · 1.5 min — Inspect the Low-False-Alarm Corner
- **MUST point:** Compare catch rate at a stated false-alarm rate, with adequate test data.
- **MUST main:** Ask how many members are caught at a stated false-alarm rate.
- **Exhibit:** G07 zoom of the same toy ROC for FPR0–10%, not a separately drawn curve.
- **Note / tech:** Explain why rare false positives need enough held-out examples; no universal evaluation-size claim. T14/T21.
- **Evidence:** E06,E08 / E19. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Zoom preserves the original points and scales;1%FPR point remains80%TPR.

### S46a · target p30 · 1.5 min — 100 Members Among 10,000
- **MUST point:** Set the fictional candidate pool and both group sizes before arithmetic.
- **MUST main:** Fictional candidate pool; only1% are members.
- **Exhibit:** G08 candidate-pool count diagram:10,000 total;100 members;9,900 nonmembers. No proportional100×100wall of tiny labels.
- **Note / tech:** State stipulated pool and fixed rates for the coming example. Preserve both denominator groups. T16.
- **Evidence:** E07. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Counts sum10,000 and fictitious status is visible.

### S46b · target p31 · 1 min — 80 Members Are Flagged
- **MUST point:** The stipulated 80% catch rate yields 80 true flags.
- **MUST main:** 80% catch rate→80 true flags.
- **Exhibit:** G09 reveal80 of100 members flagged; defer other group count to next frame.
- **Note / tech:** Same E07 example, not a new dataset. T16.
- **Evidence:** E07. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Arithmetic and group label correct; no false-flag count yet distracting from this step.

### S46c · target p32 · 1 min — 99 Nonmembers Are Flagged
- **MUST point:** The stipulated 1% false-positive rate yields 99 false flags.
- **MUST main:** 1% false-positive rate→99 false flags.
- **Exhibit:** G10 reveal99 of9,900 nonmembers flagged; the member count may remain subdued context.
- **Note / tech:** Explain why a small percentage of a large group matters; do not call this99%precision.
- **Evidence:** E07. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** 99 is derived from nonmembers, not from10,000.

### S46d · target p33 · 2 min — Only 45% of Flags Are Members
- **MUST point:** 80 true flags out of 179 total; conditional probabilities have different denominators.
- **MUST main:** Only45% of the flags are true members in this toy pool.
- **Exhibit:** G11 flags-only count comparison:80 true,99 false,179 total; display80/179≈45%.
- **Note / tech:** Explain conditional denominator flip; exact44.6927% in Details. T16 precision identity.
- **Evidence:** E07. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Numbers, rounding and title agree; never label1%FPR as1%wrong flags.

### S46e · target p34 · 2 min — Base Rates Change a Flag’s Meaning
- **MUST point:** Candidate prevalence affects precision at fixed operating rates; real distribution shifts can change the rates too.
- **MUST main:** Base rates change what a flag means.
- **Exhibit:** G12 compare the E07 pool with a fictional50%-member pool using the same stipulated operating rates:80/179 versus4,000/4,050.
- **Note / tech:** T16 formula; precise second value98.7654%, optional rounded99%. Fixed-rate assumption is an illustration, not a claim of stability under real distribution shift.
- **Evidence:** E07. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Candidate mix is named; no silent rate change or empirical generalization.

### S71 · target p35 · 2 min — No Observed Errors Is Not Zero Risk
- **MUST point:** Finite tests can miss rare false positives; keep testing uncertainty distinct from an exact zero rate.
- **MUST main:** No observed errors does not prove zero risk.
- **Exhibit:** G13 one finite test set with0 observed false positives out of100; no row of100decorative icons required.
- **Note / tech:** E21 gives the exact Bernoulli calculation; avoid mandatory confidence-interval notation in core. T21 carries the95%bound with assumptions.
- **Evidence:** E08 / E21. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Any numeric probability is labelled toy and independent/fixed-rule assumption remains visible; no0%true-risk claim.

### S56 · target p36 · 1 min — Define the Training Question
- **MUST point:** Pretraining, later adaptation and retrieval are different paths; this block tests training membership, not live retrieval.
- **MUST main:** Name which training stage and record unit the question concerns.
- **Exhibit:** Original pretraining→adaptation→deployment diagram with retrieval shown as a separate input path, not a training operation.
- **Note / tech:** Define large language model if needed in this deck; distinguish lookup during use from inclusion in optimization data. No current product-specific claim.
- **Evidence:** E10,E12. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Retrieval is not labelled training membership and no L04 extraction case is duplicated.

### S58a · target p37 · 1.5 min — Old Versus New Text Can Confound
- **MUST point:** Member and nonmember collections can differ for reasons other than training use.
- **MUST main:** Training-use labels can be confounded with other dataset differences.
- **Exhibit:** Original matched-versus-time-shifted collection schematic; old/new dates shown only as generic periods, not invented exact study cutoff dates.
- **Note / tech:** E09§3.1 explains benchmark construction; distinguish known/suspected members and known nonmembers.
- **Evidence:** E09. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** No model leakage claim follows merely from old/new separability.

### S58b · target p38 · 1.5 min — A Model-Blind Baseline Can Win
- **MUST point:** The 2025 study found benchmark cues without consulting the target model.
- **MUST main:** A model-blind baseline beat reported attacks in the studied benchmarks.
- **Exhibit:** Original model-blind test diagram with target model absent; one comparison, not a mixed-metric scoreboard.
- **Note / tech:** E09 Table1 is the evidence; note8datasets and mixed metrics, but do not cram all results on main.
- **Evidence:** E09. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Model not consulted; study scope visible; not “every MIA is useless.”

### S58c · target p39 · 1.5 min — Matched Splits Test Model Leakage
- **MUST point:** Prefer known splits and comparable candidate distributions; do not equate benchmark labels with causal evidence.
- **MUST main:** Comparable nonmembers make the test more credible.
- **Exhibit:** Original controlled train/held-out split of a common source compared with the previous unmatched construction.
- **Note / tech:** Known random split gives an experimental membership question; matches do not magically establish historical provenance of an unknown service.
- **Evidence:** E09. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** No claim that matching one observable feature fully solves every confound.

### S47 · target p40 · 1.5 min — Strong References, Controlled Models
- **MUST point:** Introduce the bounded Hayes 2025 experiment before its finding.
- **MUST main:** Give the model family/range, training setting and reference access needed to interpret R02.
- **Exhibit:** Original study-setup diagram, not results: candidate/reference comparisons around the E10 controlled models.
- **Note / tech:** Full R02 setup in Details; explain not a current frontier-product ranking.
- **Evidence:** E10. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Method/setting come before S59a result; no current commercial-access claim.

### S59a · target p41 · 1.5 min — Above Chance, Not Certainty
- **MUST point:** Read one scoped Figure 2 view; stronger evaluation still does not settle each record.
- **MUST main:** Above chance, not certainty, in this reported setting.
- **Exhibit:** R02/G15 exact E23AUC bars, with zero-origin0–1axis, random-ranking0.5line, exact model labels/values and external key; no ROCplot.
- **Note / tech:** Read the bar axis and random-ranking baseline; E10/E23define scope. Original Figure2link remains in Details. Do not infer low-FPRquality, precision or calibrated individual probabilities from AUC.
- **Evidence:** E10 / E23. **Suggested component:** figure-first.
- **Acceptance:** All six E23values/model labels exact; condition line and redrawn caption visible. No low-FPRquality or individual certainty inferred from AUC.

### S59b · target p42 · 1.5 min — Individual Decisions Can Change
- **MUST point:** Repeated training reveals record-level instability distinct from aggregate error rate.
- **MUST main:** A separate repeated-training diagnostic found unstable individual decisions.
- **Exhibit:** R03 exact Hayes Figure5(b) single-member panel with all embedded annotations and external key.
- **Note / tech:** Explain the source variables/key and distinct setup; record E17 sample-count discrepancy. No invented127-bit sequence or15%headline.
- **Evidence:** E10 / E17. **Suggested component:** figure-first.
- **Acceptance:** Source x is raw per-token loss; flip≈0.5 denotes instability, not a false-positive rate or posterior. Both differences from R02 are explicit.

### S61a · target p43 · 1.5 min — A Score Is Not a Receipt
- **MUST point:** Position paper: arbitrary post-hoc provenance requires a defensible counterfactual, not just a suspicious score.
- **MUST main:** A score alone is not a historical training receipt.
- **Exhibit:** Original evidence-gap diagram: observed score versus unknown counterfactual training situation; no gavel/court ruling or named lawsuit.
- **Note / tech:** Identify E11 as a2025position paper; its scope is arbitrary post-hoc data proof, not all auditing or all possible provenance tools.
- **Evidence:** E11. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** No legal conclusion, proof-of-infringement claim or universal impossibility slogan.

### S61b · target p44 · 1.5 min — Controlled Audits Ask a Different Question
- **MUST point:** Known inclusion experiments differ from proving an unknown historical training event.
- **MUST main:** Controlled audits can answer a different, testable question.
- **Exhibit:** Original two evidence settings: controlled known inclusion versus unknown historical inclusion.
- **Note / tech:** Use E11§V; brief extraction boundary only, leaving examples to L04.
- **Evidence:** E11. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** Do not conclude that controlled audits establish a service’s unknown data history.

### S72a · target p45 · 1.5 min — Private Adaptation Has a Boundary
- **MUST point:** Introduce the 2026 pretrain–adapt study and which stage receives the stated guarantee.
- **MUST main:** Introduce E12 as a2026study of private adaptation, not a product endorsement.
- **Exhibit:** Original pretrain→adapt diagram with the DP-labelled boundary enclosing adaptation only.
- **Note / tech:** Define prefix tuning in plain language before G14: train added prefix parameters while base parameters are fixed; E12§3/B.2. No optimization recipe.
- **Evidence:** E12,E13 / E18. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** DP not painted retroactively around pretraining; source paper role/year visible.

### S72b · target p46 · 1.5 min — Compare Data Relationships First
- **MUST point:** Overlap and distribution similarity are distinct setup conditions.
- **MUST main:** Overlap and distribution similarity are different questions.
- **Exhibit:** Original three study-condition diagram, same order as G14:Bookcorpus2 Train(overlap),Bookcorpus2 Val(same-source held-out),SAMSum(different-source dialogue summaries).
- **Note / tech:** Use E12§3 and E18; retain exact dataset definitions in Details, no content excerpts.
- **Evidence:** E12 / E18. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** These are the actual selected datasets, not fictional interchangeable groups.

### S72c · target p47 · 1.5 min — Same Reported ε, Different Measured Risk
- **MUST point:** One selected empirical comparison, not the dense tables or a universal ranking.
- **MUST main:** Title tightened to “Same Reported ε, Different Measured Risk.” Visible qualifier: adaptation only; one method/attack; different datasets; reported ε=8. State “Reported ε alone does not establish matched guarantees” in the visible caption/key; chunk-unit and unavailable δ details go in the note.
- **Exhibit:** G14 exact3-bars from E18; common0–1AUC scale,0.5reference, all labels and values.
- **Note / tech:** E18 full setup, chunk unit and unlocatedδvalue. Do not say fully matched guarantees or isolated causal effect.
- **Evidence:** E12 / E18. **Suggested component:** figure-first.
- **Acceptance:** Values=.90,.89,.62 in correct dataset order; higherAUC=stronger tested discrimination, not greater privacy; no error bars invented.

### S72d · target p48 · 1 min — Measured Settings, Not Every LLM
- **MUST point:** State the scope and separate empirical variability from violating DP.
- **MUST main:** Measured differences are not proof that DP failed.
- **Exhibit:** Original scope boundary around these model/data/adaptation/test conditions.
- **Note / tech:** Explain reportedε alone is incomplete specification; unit,δ,stage and audit setup matter. Avoid claiming all private-fine-tuning products behave this way.
- **Evidence:** E12 / E18. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** No universal ranking, broken-DP headline, or retroactive protection claim.

### S40 · target p49 · 1 min — Hiding Probabilities Is Not a Guarantee
- **MUST point:** Label-only results refute a blanket guarantee, without teaching attack procedures.
- **MUST main:** Hiding probabilities is not itself a privacy guarantee.
- **Exhibit:** Original hard-label interface contrasted with remaining behavior evidence, not a step-by-step perturbation diagram.
- **Note / tech:** E15 supplies a counterexample category; retain interface restrictions as useful controls, not worthless.
- **Evidence:** E15. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** No attack procedure and no claim every label-only service leaks.

### S64 · target p50 · 1.5 min — Reduce Exposure, Then Test
- **MUST point:** Data minimization, access limits and overfitting controls serve different purposes; evaluate the actual released interface.
- **MUST main:** Reduce unnecessary exposure, then test the actual interface.
- **Exhibit:** Original deployment-boundary diagram locating collection, training controls and released interface; not a multipage ending checklist.
- **Note / tech:** Explain each control’s purpose as engineering judgment, not a quantified guarantee; regularization gap result uses E05qualifiers.
- **Evidence:** E04,E05,E15. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** No control labelled proven protection unless its stated guarantee really applies.

### S49a · target p51 · 1.5 min — DP Limits Additional Evidence
- **MUST point:** Recall the scoped probability comparison rather than re-teach DP-SGD.
- **MUST main:** DP limits additional evidence from that protected change.
- **Exhibit:** Original neighboring-world recall: one declared protected contribution changes; released output probabilities are compared.
- **Note / tech:** E13conditions and formal event bound in T18; no full DP-SGD re-teaching.
- **Evidence:** E13. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** It does not say no prior knowledge, no useful population learning or no possible inference.

### S49b · target p52 · 1 min — Check the Protected Unit
- **MUST point:** Record-level and person-level adjacency are not interchangeable.
- **MUST main:** Check what the protected unit actually covers.
- **Exhibit:** Original one person with several chunks versus one protected chunk.
- **Note / tech:** Distinguish record/chunk/user-level adjacency; refer to E18only as the selected study’s specification, not a universal DP unit. T18.
- **Evidence:** E13. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** A single-chunk guarantee is not silently re-labelled person-level.

### S50 · target p53 · 1 min — A Bound Is Not a Forecast
- **MUST point:** An allowed worst-case ceiling is not a prediction of achieved attack performance.
- **MUST main:** A bound is a ceiling, not a forecast.
- **Exhibit:** Original bound-versus-test schematic with explicitly qualitative labels, not fabricated measured coordinates.
- **Note / tech:** E13inequality is necessary for that experiment; achieving a lower measured rate does not establish the tightest guarantee. T18.
- **Evidence:** E13. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** No unsupported claim that the ceiling is attained or fully characterizes every ROC.

### S51 · target p54 · 2 min — Tests Can Reveal a Failure
- **MUST point:** Controlled, uncertainty-aware audits can challenge a claimed guarantee or its implementation assumptions.
- **MUST main:** Tests can challenge a claim only with matched scope and uncertainty.
- **Exhibit:** Original audit decision flow: matched controlled test + statistical uncertainty→compare with claimed boundary→investigate discrepancy.
- **Note / tech:** E14/E21; distinguish an implemented mechanism, its assumptions, claimed proof and sampled test. T19 formal confidence-qualified inversion.
- **Evidence:** E14. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** No raw plug-in “empiricalε” certified as exact; no specific bug diagnosed from a contradiction alone.

### S52 · target p55 · 1.5 min — Weak Attacks Cannot Certify Safety
- **MUST point:** A failed attack leaves untested alternatives; lower-bound evidence is not an upper guarantee.
- **MUST main:** Failure of a chosen attack is not a privacy certificate.
- **Exhibit:** Original measured-region/untested-region schematic, explicitly conceptual and nonquantitative.
- **Note / tech:** A lower bound may be weak because the test is weak; do not infer loose proof automatically. T19.
- **Evidence:** E14. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** No low measured risk promoted to an upper guarantee or universal safety claim.

### S73 · target p56 · 1.5 min — Request Evidence Before Deployment
- **MUST point:** Fictional vendor says “99% accurate”; concrete response asks for access, candidate pool and held-out false-positive evidence.
- **MUST main:** Ask for held-out true/false-positive counts for the relevant candidate pool.
- **Exhibit:** Original fictional procurement card: “Membership detector:99%accuracy” plus one requested evidence report, not a full recap list.
- **Note / tech:** E22 explains always-OUT99%accuracy in the1%-member pool; this is a concrete decision implication, not a named vendor allegation or compulsory activity.
- **Evidence:** E16,E07,E08 / E22. **Suggested component:** diagram-flow / grid-2; slides decides.
- **Acceptance:** One request resolves the vignette; no second course-wide checklist appears.

### S70 · target p57 · 0.5 min — Inference Is Evidence, Not Certainty
- **MUST point:** Single closing frame: “Inference Is Evidence, Not Certainty.” Optional second line: “Check the comparison, errors and scope.”
- **MUST main:** “Inference Is Evidence, Not Certainty.” Optional second line: “Check the comparison, errors and scope.”
- **Exhibit:** One closing frame, one or two short lines; no exhibit collage, reading list or following thank-you frame.
- **Note / tech:** A very brief layered note (Message → Explanation → Details and sources), without a duplicated lecture essay.
- **Evidence:** E04,E11. **Suggested component:** end-slide.
- **Acceptance:** Exactly one closing summary and no S67/S68/S69revivals.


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


## P6 — optional technical supplement: complete specification

**Identity rule:** first add `data-slide-id="S01"`…`"S20"` to the20baseline tech frames in an ID-only commit. TechIDs are deck-local; the labels T01etc below only disambiguate them in this document. New zero-observation frame is tech **S21**, inserted afterS16. The15-frame sequence is **S01,S02,S06,S07,S08,S09,S11,S12,S14,S15,S16,S21,S18,S19,S20**. Retire S03,S04,S05,S10,S13,S17 from active tech. No separate tech-note file is authorized.

All entries below are **MUST** in mathematical meaning, assumptions and source; proposed titles/layouts are **PREFER [judgment]**, composition **SLIDES DECIDES**. Core time allocation is **0minutes** for each: these are optional self-study pages, not secretly appended to the80-minute lesson. Each page is self-contained with a short intuition before notation. Formal Details needed to teach the main concept also live in the named main note; do not require the lecturer to reconstruct a proof from symbols. No implementation recipe, training algorithm box or new literature/theorem survey.

### T01 / tech S01 · p1 — Lecture03 · Technical Supplement
- **Point/main:** optional mathematical definitions and checks for membership evidence, not required prerequisites.
- **Exhibit/component:** title-slide. No equations, agenda wall or extra closer.
- **Main-note destination:** S01Details links to the optional resource by content name. Evidence E06,E13.
- **Acceptance:** optional status explicit; not counted in core80minutes.

### T02 / tech S02 · p2 — A Score Is Not a Membership Probability
- **Point/main:** relative evidence and the probability of membership are different questions; a score alone does not answer the second.
- **Exhibit/component:** one original two-question comparison, not an agenda: “How member-like is the observation?” versus “How likely is membership in this candidate pool?” Make the extra candidate-pool information visible without a numerical or formula preview. Suggested grid-2; composition is slides' choice.
- **Main-note destination:** S37 Details explains likelihood versus prior/posterior; S46e Details provides the later base-rate illustration. Evidence E20.
- **Acceptance:** motivation immediately after the tech title, no reading map or contents slide, and no score/LR labelled a membership probability.

### T06 / tech S06 · p3 — Score Direction and Decision
- **Point/main:** define the quantity before its threshold. Generic evidence score s increases toward member-like; flag iff s≥τ. A simple loss score is s=−ℓ.
- **Required exhibit/component:** one math-block: decision indicator and the simple loss-score sign relation. Explain ties follow the chosen≥rule. For known true label with probability p, ℓ=−log p requires0<p≤1; probability-output/label access is an assumption, not every API.
- **Note migration:** main S24/S11Details contain definitions and boundary cases. E19discrete score is a separate toy construction, not a neural-network logit. Evidence E04,E20.
- **Acceptance:** no below-threshold member rule copied from old main text; score is not a posterior.

### T07 / tech S07 · p4 — Likelihood Needs Two Laws
- **Point/main:** relative evidence is q_IN(z)/q_OUT(z) for two fixed observation laws; it is not membership probability.
- **Required exhibit/component:** one math-block for Λ(z), with q_OUT(z)>0; explain the zero-denominator/support case in prose or main S37Details. Densities are with respect to the same dominating measure. Data-independent randomization at a boundary may be required to achieve an exact prescribed FPR in a discrete model.
- **Qualification:** “most powerful at fixed FPR” applies to these specified simple hypotheses and observation, not to every fitted approximation or unseen target. No proof sequence is needed.
- **Note migration:** S37Details supplies hypothesis-test context and prior-versus-likelihood distinction. Evidence E06,E20.
- **Acceptance:** no unconditional optimality assertion, no LR interpreted as a percentage.

### T08 / tech S08 · p5 — One Record, Two References
- **Point/main:** a record-specific comparison is intended to separate difficulty from inclusion effects; its quality depends on reference appropriateness.
- **Required exhibit/component:** R01 source panel, same complete crop and external reading key as mainS36. State its source score is loss, not higher-is-member generic s.
- **Note migration:** S31/S36Details explain the known-reference experiment and remaining approximation. Evidence E06,E17.
- **Acceptance:** source colors/data untouched, qualitative comparison only; no claim of exact normalization of every record's difficulty.

### T09 / tech S09 · p6 — Gaussian Fits Are Assumptions
- **Point/main:** a fitted score model is an approximation, not the definition of membership.
- **Required exhibit/component:** one math-block: Z|IN∼N(μ_IN,σ_IN²), Z|OUT∼N(μ_OUT,σ_OUT²), bothσ>0. If the familiar logit transform is used to define Z, show Z=log[p/(1−p)] with0<p<1; it is a transformed true-label probability, not a posterior membership score. Do not silently apply logit to p=0or1.
- **Note migration:** S37Details explains E06's motivation and that approximate Gaussian fit needs checking. Retired techS10's transformation algebra may be summarized there; no dedicated logit recipe slide remains. Evidence E06,E20.
- **Acceptance:** no universal normality theorem; all symbols and score domain are defined. No shadow-model training pseudocode.

### T11 / tech S11 · p7 — Comparing Two Gaussian Fits
- **Point/main:** under the stated Gaussian model, the log density ratio compares standardized squared distances and scale factors.
- **Required exhibit/component:** one math-block, split legibly if needed:
  logΛ(z)=(z−μ_OUT)²/(2σ_OUT²)−(z−μ_IN)²/(2σ_IN²)+log(σ_OUT/σ_IN).
- **Qualification:** positive variances; the score can be nonmonotone in z with unequal variances. “Closer to IN always means larger ratio” is not a general substitute for this formula.
- **Note migration:** S37Details derives it by subtracting Gaussian log densities; the shared normalization cancels. Evidence E20.
- **Acceptance:** signs and scale-ratio direction correct; no hidden equal-variance assumption.

### T12 / tech S12 · p8 — Equal-Variance Toy Check
- **Point/main:** a likelihood ratio is evidence relative to the model, not the chosen threshold or a posterior.
- **Required exhibit/component:** one worked math-block using E20 only: μ_IN=6,μ_OUT=2,σ=1.5,z=5. Show the equal-variance linear expression and logΛ=16/9≈1.78; Λ≈5.92. At Λ-threshold1 the boundary is z=4. All numbers are labelled illustrative.
- **Qualification:** μ_IN>μ_OUT and equalσ make the expression increasing. Do not claim this monotonicity for T11's general unequal-variance model. Drop the old secondτ=10worked case rather than compacting two examples.
- **Note migration:** S37Details retains the single calculation and threshold-versus-evidence distinction. Evidence E20.
- **Acceptance:** checker recomputes exact arithmetic; no empirical-model claim; no posterior percentage.

### T14 / tech S14 · p9 — Rates Condition on Different Groups
- **Point/main:** TPR and FPR condition on IN and OUT respectively, with one fixed decision rule.
- **Required exhibit/component:** math-block with TPR(τ)=P(S≥τ|IN), FPR(τ)=P(S≥τ|OUT). Describe ROC as the paired rates for thresholds; both are nonincreasing whenτrises. Randomized tie handling gives segments between E19's finite points.
- **Qualification:** a deterministic threshold might not achieve exactlyα; report achievedFPR≤αor state randomization, rather than writing FPR(τ_α)=αwithout conditions.
- **Note migration:** mainS41a/b,S42a/b,S45Details. Tied/multivalued scores explained, no theorem proof. Evidence E19,E20.
- **Acceptance:** correct signs, group denominators and endpoint conventions; no accuracy/precision substitution.

### T15 / tech S15 · p10 — AUC Includes Half of Ties
- **Point/main:** AUC is a pairwise ranking probability with a tie convention, not the certainty of an individual flag.
- **Required exhibit/component:** one math-block: for independent draws S1fromINand S0fromOUT,
  AUC=P(S1>S0)+½P(S1=S0).
  Optional second line shows E19's finite sum Σ_i p_IN(i)[Σ_{j<i}p_OUT(j)+½p_OUT(i)]=0.951.
- **Qualification:** the expression matches the usual linear/randomized-tie ROC interpolation. The no-tie equality from the old tech is only a special case.
- **Note migration:** S43Details explains the pairwise reading and area correspondence; no continuous-density-only proof needed. Evidence E19,E20.
- **Acceptance:** independent draws/tie term stated, checker matches trapezoid and pairwise calculations, no claim that AUC determines low-FPR behavior.

### T16 / tech S16 · p11 — Precision Needs the Base Rate
- **Point/main:** conditioning on a flag requires the candidate prevalence as well as both error rates.
- **Required exhibit/component:** one math-block with precision=πTPR/[πTPR+(1−π)FPR], denominator>0. Read πas the candidate-pool member fraction. Use E07counts80/(80+99)≈45%as the single worked instance; do not retain the old three-row fixed-TPRtable.
- **Note migration:** S46a–eDetails, including the fixed-rate comparison withπ=.5and why real distribution shift can change rates. Evidence E07,E20.
- **Acceptance:** all terms defined; denominator/count result agrees with main; zero flags means precision undefined, not automatically0or1.

### T21 / new tech S21 · p12 — Zero Errors, Finite Evidence
- **Point/main:** no observed false positives in a finite sample is compatible with a nonzero true rate.
- **Required exhibit/component:** one math-block for the E21example: n=100fixed-rule iidnonmember trials; P(0|r=.01)=.99^100≈.366. If showing the one-sided95%upper confidence bound, derive u=1−.05^(1/100)≈.02951from (1−u)^100=.05; keep the two steps readable.
- **Qualification:** representative independent test data and a rule fixed before final evaluation. A confidence bound is not a posterior probability for r; arbitrary correlated tests from one model do not justify this binomial calculation.
- **Note migration:** S71Details. Evidence E08,E21.
- **Acceptance:** checker recomputes both numbers; no zero-risk inference or confidence-level inversion.

### T18 / tech S18 · p13 — A Bound for Neighboring Worlds
- **Point/main:** DP limits any post-processed membership decision in the specified neighboring experiment.
- **Required exhibit/component:** one math-block TPR≤exp(ε)FPR+δ. Explicitly name D_INandD_OUTdiffering in the declared protected contribution; same observation/decision mechanism and fixed compatible side information. Probabilities include mechanism/test randomness.
- **Qualification:** one necessary event inequality, not a full characterization of everyROC or a posterior guarantee. A generic pooled attack dataset is not automatically this fixed-neighbor experiment. A chunk need not equal a whole person.
- **Note migration:** S49a/b,S50Details with direct E13definition application; no new DP-SGD recipe or composition proof. Evidence E13.
- **Acceptance:** unit/adjacency/release scope is explicit; no guarantee for changing unprotected pretraining or raw-data access.

### T19 / tech S19 · p14 — Audit Bounds Need Uncertainty
- **Point/main:** formal rate bounds can imply a lower bound; raw estimated rates cannot simply be called certified privacy.
- **Required exhibit/component:** math-block ε≥max{0,log[(L_T−δ)/U_F]}, only when L_T>δand U_F>0. Define jointly valid confidence statements L_T≤TPRandFPR≤U_F, fixedclaimedδ, and matched experiment before the formula. Explain the derivation by substituting these bounds intoT18in mainS51Details.
- **Qualification:** joint confidence coverage must be valid for the actual audit protocol; T21's independent-trial formula is not a substitute for E14's one-run analysis. If L_T≤δthe displayed lower bound is uninformative; do not divide byzeroorreport an undefined logarithm.
- **Note migration:** S51/S52Details. Explain a valid conflict calls for investigation of assumptions, proof and implementation; a weak lower bound need not imply a loose proof. Evidence E14,E21.
- **Acceptance:** lower/upper bound directions correct, no unsupported confidence number or exact empiricalεclaim, no assurance from one failed test.

### T20 / tech S20 · p15 — State the Experiment First
- **Point/main:** one short closing line: “A score means little without its experiment.”
- **Exhibit/component:** end-slide. No extra summary table, second recap or reading-list slide.
- **Note migration:** none; main notes contain source links. Evidence E20/E21.
- **Acceptance:** exactly one brief technical closing frame; not required during core class.

### Complete technical baseline20-frame migration
|Baseline page / assigned ID|Original title|Disposition / final tech page|
|---|---|---|
|1 / S01|Membership Inference: The Math|Reframe, finalp1|
|2 / S02|When to Use This|Replace with score-versus-membership-probability motivation, final p2|
|3 / S03|Homer's Statistic, Formally|Retire; archival original only|
|4 / S04|One SNP: Mean and Noise|Retire; archival original only|
|5 / S05|Summing m SNPs: Test and Power|Retire; archival original only|
|6 / S06|Score and Threshold|Reframe with sign/domain, finalp3|
|7 / S07|The Optimal Test|Qualify fixed laws/optimality, finalp4|
|8 / S08|Why Per-Example Calibration|Source-panel intuition, finalp5|
|9 / S09|LiRA: Likelihood Ratio Attack|Approximation assumptions, finalp6|
|10 / S10|Why the Logit Scale|Retire standalone; necessary domain/transform inS09andmainS37Details|
|11 / S11|The Log-Likelihood Ratio|Correct general conditions, finalp7|
|12 / S12|The Worked Example, Checked|One example only, finalp8|
|13 / S13|Offline LiRA: Out-Shadows Only|Retire algorithm catalogue; archived|
|14 / S14|TPR, FPR, and the ROC Curve|Correct threshold/tie handling, finalp9|
|15 / S15|AUC Is a Probability|Add tie term, finalp10|
|16 / S16|Why Low FPR: Base Rates|Align new count example, finalp11|
|17 / S17|TPR at a Fixed Low FPR|Retire duplicated formal/oldHayesheadline; correct operating-point issue inS14|
|18 / S18|The DP Bound on Any Attack|Add declared experiment scope, finalp13|
|19 / S19|Auditing Flips the Bound|Confidence-qualified lower bound, finalp14|
|20 / S20|Λ(x) closer|Replace with short calibrated closing, finalp15|
|New / S21|No baseline frame|Finite-test uncertainty, inserted afterS16, finalp12|

## Work packages and dependencies

Packages are scope partitions for **one L03 worker**, not authorization for additional uncontrolled agents. Main and note files are shared within this child: if subdividing internally, merge serially with one owner of slide/article ordering, heads/styles and counts. The parallelism across L03/L04/L05 must never create a shared-file write race.

|Package|Owned content|Specific assets/check ownership|Dependencies|
|---|---|---|---|
|P1|Main target1–11(S01,S05,S07a/b,S08,S10a/b,S13,S14,S17,S20), matching notes|Original diagrams inline only|None; establishes fictional setting and external-knowledge assumptions|
|P2|Main12–23(S21,S23,S24,S25a/b,S11,S31,S32,S33,S36,S37,S26), matching notes|R01capture; G01–G03diagrams coordinated withP3checker owner|P1terminology; E19fixed before any plot|
|P3|Main24–35(S41a/b,S42a/b,S43,S45,S46a–e,S71), matching notes|Single L03checker/generator and G01–G15numeric display invariants; no common-script changes|P2score convention; P4supplies E18source values, already frozen here|
|P4|Main36–48(S56,S58a–c,S47,S59a/b,S61a/b,S72a–d), matching notes|R03capture; G14/G15data throughP3generator|P2reference intuition; P3metric definitions|
|P5|Main49–57(S40,S64,S49a/b,S50,S51,S52,S73,S70), matching notes|Original conceptual diagrams inline|P3denominators; P4scope distinction|
|P6|Tech15-frame sequence and main-note formal Details named in its specs|Reuse R01; add no unlisted files or duplicate code|ID-only commit first; P2/P3definitions and verified arithmetic|

**Assembly owner:** the L03worker harmonizes its own three teaching files, source-local keys, runtime total, note titles/IDs and source links after the packages. P6may append technical Details to a paired note only after its main owner finishes. No package owns shared OUTLINEs. Every deviation in argument, required facts, scope or total time is a plan issue, not unilateral editing. Necessary font-preserving splits/layout choices are permitted and mapped.

## Shared-surface handoff — include in every work-rN

Follow parent plan-v8. Do **not** edit OUTLINE.md or create a separate handoff file. In the executor-owned `work-rN.md`, include one complete **Shared-surface handoff** section with:

1. Final main/note/tech counts; unique IDs and complete ordered mapping; note-title parity; per-frame and per-block time sums; runtime/source count updated by child. Proposed targets are57/57/15and80minutes; actual split counts win if documented.
2. Full proposed replacement for the Lecture03row in `courses/trustworthy-ai/OUTLINE.md`: status rebuilt2026-12-27; mixed-background graduate working students; actual count/time; story-sensitive membership, fallible scores/references, rates/base rates, matched2025–26evidence, scoped defenses/audits. Name the note count and optional tech count; no core demo.
3. Full proposed replacement for the `lec03tech.html` supplement-index row: actual15-frameID/page sequence(orreported splits); qualified score/LR/Gaussian illustration; denominator/ROC/AUC-ties/precision; finite-test uncertainty; scoped DP event/audit bounds. Explicitly remove archived Homer power derivation, offline recipe and old15%headline from the active index.
4. A complete new detailed leaf section `## lec03-mia.html` with rows forA–E, inclusive actual pages, stable-ID ranges and **actual `courses/trustworthy-ai/lec03-mia.html:line` slide starts**. Add the tech topic/ID/page map and source-line anchors, plus paired-note structure. Header/table/ranges/runtime counts must agree; a comment line before the slide is not an acceptable Location anchor.
5. Proposed complete root-course description delta for the trustworthy-ai paragraph in root `OUTLINE.md`: L03now rebuilt80minutes, concept-first; baseline L04–L14status must not be silently upgraded by this child. Supply full candidate wording against the frozen baseline, expressly marked for coordinator combination with the independently accepted L04/L05handoffs. Do the same for leaf introductory status/notes paragraphs if L03is named there. Parent decides the final combined status sentence.
6. Outgoing references within child-owned notes/tech: fix to actual final pages/IDs and semantic content, not old page literals. For incoming references outside ownership, report file/line, old anchor and proposed semantic destination without editing them. Known deferred L14oldL03p51audit andp67checklist references belong to L14/final audit: suggest S51for auditing, S41a/S41bfor denominators as appropriate, with final pages. Do not recreate a removed checklist just to satisfy an old cross-reference.
7. Any changed/new asset names and current source locators needed by the parent map; list retired topics so integration does not preserve misleading lookup rows.

The parent applies these shared updates only under a later explicit integration work order. This is the authorized exception to normal same-change outline updates on an isolated child branch; it does not waive final integrated outline consistency.

## Request coverage at implementation gate

This is the PIPELINE coverage table. Baseline page/title anchors refer to the frozen L03 baseline; “course-wide” requests apply to all its frames. The complete inventory above supplies the old-to-new trail for every page. P1–P6 files and dependencies are fixed in the package table.

| Comment | Baseline page / title | Required slide IDs / disposition | Package | Review check |
|---|---|---|---|---|
| C01 | Main/note pp1–70; tech pp1–20, all titles | All retained/split main IDs and all active tech IDs in the two inventory maps | P1–P6 | Complete three-file and paired-note review |
| C02 | Course-wide; especially p15 “Homer's Statistic”, p37 “LiRA: Likelihood Ratio Attack” | Retire main S15; intuitive S37; formal T06–T19 optional | P1–P6 | Mixed-background accessibility without deleting essential engineering ideas |
| C03 | Course-wide; especially p25 “The Two Bells”, p46 “Base Rates: What an Accusation Is Worth” | S25a/b, S46a–e and sparse per-ID requirements throughout | P1–P6 | One point/exhibit per content frame; no shrink-to-fit |
| C04 | Whole original 70-frame lecture | All 57 target main IDs; 15+17+18+18.5+11.5=80 minutes | P1–P5 | Actual per-ID time totals 80; tech outside core |
| C05 | p54 “Detecting Pretraining Data”, p58 “The Benchmark Trap”, p59 “Give the Attack Everything” | S58a–c, S47, S59a/b, S61a/b, new S72a–d | P4 | Verified, scoped 2025–26 papers, not an algorithm survey |
| C06 | Course-wide; p67 “A Defender's Checklist” | Concept-first arc; replace checklist with one practical S73 decision | P1–P6 | Working-student relevance and manageable density |
| C07 | Paired note articles for every original main page | One-to-one notes for every final main ID; named formal Details destinations | P1–P6 | Message → Explanation → Details, precise source links and all necessary conditions |
| C08 | p20 “Impact: NIH Pulled the Data”; pp47,57,59,61; tech pp15,19 | S20, S47, S59a/b, S61a/b; T15 tie correction; T19 qualified audit | P1,P3–P6 | E02/E03 historical timeline, current scoped evidence, correct math |
| C09 | Workflow; no single page | Separate L03 content commit and exact-SHA review; parent opens final PR | P1–P6 | One lecture commit/report; root handles Slack/PR. C21 replaces sequential-only constraint |
| C10 | L01-specific, outside L03 baseline | No L01 edit; no new L03 requirement inferred | None | Scope boundary |
| C11 | p7 “Why Membership Alone Hurts”, p13 “Before Neural Nets: The Genome Leak”, p46 “Base Rates: What an Accusation Is Worth” | S07a/b, S13–S20 subset, S46a–e, new S72a–d and S73 | P1,P3–P5 | Interesting examples are focused, fictional or source-backed |
| C12 | pp67–70 closing sequence; tech p20 closer | Retire S67/S68/S69; only S70 closes main; only T20 closes tech | P5,P6 | No repeated recap/checklist/thank-you sequence |
| C13 | p70 “(Closer: In or out?)”; tech p20 “Λ(x) closer” | S70 and T20, each one or two short lines | P5,P6 | Brief final summary |
| C14 | p2 “Contents”, p3 “Where This Lecture Sits”, p4 “The Question” | Retire S02/S03/S04; title S01 → motivation S05 | P1 | No contents/course-map/divider wall before motivation |
| C15 | Earlier course authorization; no page | Preserve previously approved course requirements, no extra gate inferred | All | C23 supplies this lecture's outline approval |
| C16 | Original three L03 files in immutable backup | All original main70/tech20 frames remain archived; no backup write | P1–P6 | Zero backup diff; maps record retirements |
| C17 | p7,10,25,41,42,46,58,59,61 and other dense originals | S07a/b, S10a/b, S25a/b, S41a/b, S42a/b, S46a–e, S58a–c, S59a/b, S61a/b; splits allowed as needed | P1–P6 | More incremental pages rather than compression; count is a target |
| C18 | L02 recovering-p demo request | No new L03 interactive HTML page; no L02 edit | None | Do not expand the demo scope |
| C19 | L02 binary-case request | No new L03 implementation requirement | None | L02-specific boundary |
| C20 | L02 revised outline approval | No reopening of L02 or use as L03 approval | None | C23 is the relevant current approval |
| C21 | Workflow; no page | Isolated L03 branch/worktree, three-file ownership, child assets/log only | P1–P6 | Parallel lecture work without shared-file races; preserve distinct commits |
| C22 | Workflow; no page | On a genuine limit checkpoint head/packages/next safe action; eligible automatic resumption | P1–P6 | No invented reset or approval/review-round bypass |
| C23 | Approved L03 stages1–3, frozen plan-v1 | Approved 57-frame/80-minute arc and boundaries implemented by this full work order | P1–P6 | Build only after root announces plan-v2; no duplicate Albert approval question |

## Acceptance, exact-commit report and closeout

### Required checks before work-r1
1. **Exact diff/path audit:** baseline and ID-only SHA recorded. ID-only commit touches only techIDattributes. Teaching diff confined to the3files, allowed child assets and the single checker; tracked records confined to this child log. Original backup, shared figures/scripts/reference, shared OUTLINEs and sibling content unchanged. No parent record refresh.
2. **Structure:** main/note unique IDs and identical title/order, all target points accounted for, every original main70and tech20IDretained/split/retired according to these maps. Recompute actual pages after every insertion. Any changed main title is reflected in its note; no orphan article or stale dynamic total.
3. **Time:** actual per-frame assignments sum80.0and blocks match(or a reasoned redistributed equivalent preserving total). Optional tech has no hidden core time. No added core demo/activity.
4. **Source verification:** E01–E25 claims and source versions; exact R01/R03crop preservation; G14three source cells and G15six source values; historical timeline dates; no false legal/product/generalization claims. Every citation link points to the source, not a search-result URL. Necessary limitations remain visible. Note Figure5sample-count discrepancy and no δinvented for E18.
5. **Numeric tests:** run the new deterministic child checker against the delivered artifacts, not just its own constants. Probability sums, E19thresholds/ROCpoints/area/half-ties, E07counts/rounding, E20Gaussian signs andvalue, E21binomial/inversionconditions, E22accuracy, and E18/E23cell labels/order. Generated SVGorinline coordinates must reproduce the actual plots. Inputs and regeneration command belong in the report.
6. **Existing lint:** run the repository's normal deck, note/KaTeX and prohibited-font/density checks on all3files. Density warnings are review prompts; font reduction, structural/math errors and overflow remain failures. Record command and result, not only “lint passed.”
7. **Visual audit:** render **every actual main and tech page** at final slide size; inspect source crops separately and in-deck. Check axes/ticks/legend readability, color meaning, keys, equations, wraps, aspect ratio, footer collisions and clipping. Do not infer visual success from lint. Record audited page ranges and repaired issues. New source figures require their own crop check.
8. **Notes audit:** inspect every article's Message, Explanation and Details; check source links, consistent plot directions and no stale baseline wording. Render/check notes at desktop and a narrow430pxviewport for horizontal overflow/long math. Do not shrink note type to hide layout problems. Navigation links and local asset paths must resolve.
9. **Runtime/offline:** opening the deck produces no new script exceptions or missing local assets. Preserve established local CSS/font behavior; if the same pre-existing font-loader issue occurs, report it as baseline rather than silently altering reference/. No network-dependent demo or unlinked Colab promise remains.
10. **Shared handoff:** include all proposed root/leaf text, actual counts/pages/line anchors and deferred external references in work-r1as above. No OUTLINEedit in this branch.

### work-r1 contract
Report branch/head, ID-only SHA and lecture content SHA; package completion; complete oldpage→stableID→newpage map for main and tech; notes parity and minutes; every deviation and unsourced/plan issue; concrete lint/numeric/render/note checks; Shared-surface handoff. Name the exact pushed report commit in the one-line pointer to root. Approval is never inferred from completion.

Review is against the exact named commit. First pass is full; later rounds recheck changed pages and neighbors unless shared changes broaden impact. Only blocking findings trigger revision. Maximum3rounds; unresolved blockers escalate to Albert rather than restarting through a new usage session.

After approval, copy the review and refreshed **child-only** living records and push. Any post-reviewed commit must be child-log-only; otherwise it requires another content check. Wait for the parent's integration order. Never open a childPR, merge, force-push or delete a branch. On an actual provider/session limit, checkpoint exact head, completed packages, next safe action and any reported reset; notify root and let the gated continuation resume without duplicating a live worker.
