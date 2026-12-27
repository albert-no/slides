# Lecture 12 refresh — complete owner-approved plan-v1

**Status:** stages1–4 owner-verified; this work order authorizes the defined implementation under C24. Exact-commit result review remains required; no parent integration, PR or merge is authorized.

**Job/branch:** `2026-12-27-trustworthy-ai-lec12-fairness`. **Exact baseline:** `f781750171f2b76f57b30e35db03f61e558236ec`. **Teaching paths:** `courses/trustworthy-ai/lec12-fairness.html`, `courses/trustworthy-ai/lec12-fairness-note.html`, `courses/trustworthy-ai/lec12tech.html`. Baseline87 main /87 paired notes /23 tech. Exact-git sources, PIPELINE, PLANNER_BRIEF, DESIGN_SYSTEM §§1,2,4,5,6,8,9,10 and target leaf OUTLINE read. Prior L03–L05 reviews inform checks for essential body-scale labels/keys, actual heading parity and all note-layer qualifications; they are not a new style guide.

**Stable-ID gate:** preserve all existing IDs, including tech suffixes. **No ID-only commit is needed or authorized for L12.** Existing maximum numeric ID84; new main IDsS85–S95. S47 splits intoS47a/b and S38 intoS38a/b. Never renumber an original or reuse a retired ID. Report suffix splits and final pages if readability requires more frames.

## Stage 1 — audience, objectives and boundary

Mixed-background graduate working students, including nontechnical students; concept-first engineering in English, **80 minutes**. No compulsory activity, app, coding or private-data collection. Begin with allocation purpose, not an opening contents/divider wall. Counts are targets, not caps: sparse incremental steps take priority over packing more claims into fewer frames.

**Argument:** fairness depends on the decision's goal, the comparison population and the denominator. Statistical criteria can disagree for precise reasons; mitigation changes an object, not the meaning of justice. A credible deployment decision must connect the chosen goal to observed evidence and the remaining uncertainty.

Students should be able to:
1. Separate an intended goal from a measurable proxy and a downstream decision.
2. Read selection, TPR, FPR and precision without swapping denominators; distinguish score calibration from decision parity.
3. Explain the qualified three-rate tradeoff without treating it as “fairness is impossible.”
4. Identify what weights, costs and thresholds can change, what they cannot establish and what utility a comparison measures.
5. Interpret a dated2026 paired-decision audit and finish a fictional allocation decision with explicit evidence and limits.

**Survey cutoff2026-12-27:** bounded primary evidence E02–E09, independent finite-population calculations E10–E11 and explicit scope/companion audits E12–E13. FairStress is a dated technical report, not a current-model league table or a real-world discrimination rate. Historical studies remain dated. No legal-status update is retained. No causal conclusion from a group gap; no inherent group-capability claim.

**Exclusions:** opaque case/method catalogue, extra individual/counterfactual fairness branches, approximate impossibility theorem, current law, image stereotypes/CLIP99%, additional audit rechecks, BBQ metric branch, AIF360 catalogue and extra reduction plots. Preserve all originals in the immutable archive and exact baseline; the full migration map below records specific destinations. Unselected note-only branches are explicitly retired, not kept as unverified “Details.” No operational attack/prefix generation, real applicant/patient records, cryptanalysis/hardness research or protected music.

**Continuity:** adapt L06 calibration in one self-contained seven-of-ten recall, then add within-group and selected-mixture distinctions; do not redo the whole reliability lecture. L07 owns reward optimization; L08 owns robustness mechanisms. FairStress here illustrates equality-conditioned evaluation only, not a new attack lesson. L14 owns deployment control depth. No sibling page numbers guessed or sibling files changed.

## Stage 2 — evidence and selected exhibits

`evidence.md` E02–E13 is append-only and gives exact URLs, versions/pages, measured populations, limits and published-versus-illustrative labels. Every selected source panel/table was inspected, not inferred from the old slides. Source PDF downloads and reviewer images remain scratch, not tracked deliverables. Direct-access failures for the alternate Obermeyer and Kamiran endpoints are honestly recorded; selected Obermeyer pixels come from the successful author-hosted published PDF, and Kamiran contributes a verified formula, not an unavailable experimental figure.

|Exhibit|Exact selected input and reading|Output under `figs/lec12-refresh/`|
|---|---|---|
|V01|Obermeyer published PDF p.3 Figure1A ONLY; mean active conditions versus score percentile, thresholds55/97, original encodings/intervals.|`obermeyer-fig1a.png`|
|V02a/b|Gender Shades Table4 p.9, Microsoft error row ONLY; all6.3 then DF20.8/DM6.0/LF1.7/LM0.0. Not Table5 or other vendors.|`gender-overall.svg`, `gender-subgroups.svg`|
|V03|Chouldechova v1 Figure1(c), PDFp.6 lower-left FPR panel, original95%intervals. Highlight cutoff4, no digitized points.|`compas-fpr.png`|
|V04|Same Figure1(a), upper-left same-decile observed outcome panel. Decile rank is not probability.|`compas-decile.png`|
|V05|Hardt v1 Figure2, PDFp.9 middle equalized-odds attainable-region schematic ONLY; axes/group curves/shared point.|`hardt-eo-region.png`|
|V06|Hardt §7, PDFp.18 text discussing Figure11: 99.3/92.8/80.2/69.8% of modeled maximum profit at82%break-even non-default.|`fico-profit.svg`|
|V07|FairStress linked70-pagePDF, Table17 p.25 Type1 RobustnessGap D2/D3 only: +6.9/+9.3pp;15model mean,19shared domains, conditional metric.|`fairstress-gap.svg`|
|V08|Obermeyer p.3 Figure1B accompanying text:17.7%observed versus46.5%counterfactual simulated Black share among auto-identified patients.|`care-simulation.svg`|

Source figures retain decisive context and aspect ratio. If labels become unreadable, split/enlarge the selected panel or restate primary labels in ordinary body treatment; never shrink labels or hide conditions in footnotes. Original plots are not digitized or redrawn into invented coordinates. Table/text-to-bar transformations are exact declared values with zero-origin axes, units and source-treatment citation. No error bars invented for rounded values or means without displayed uncertainty. Source conventions stay consistent in title, key, alt text and every note layer. Every actual figure crop is checked visually against its primary source.

Other exhibits are instructor-built illustrations tied to E10–E11: no canonical source figure depicts these invented populations. Same people/labels must persist across incremental F1/F4/F5 reveals; explicitly announce each new population. Equation blocks are valid exhibits and need no decorative diagrams. The main lecture requires no proof and no software execution.

## Stage 3 — argument, ghost sequence and clock

Target **58 main frames with58 paired notes**, **18 optional tech frames**, core **80 minutes**. No compulsory discussion or extra case time appended. Splits preserve stable suffixes, paired notes and the total; do not cut main qualifiers to hit58.

|Package|Target pages|Minutes|Argument block|
|---|---|---:|---|
|P1|1–10|11.5|Goal, proxy and comparison population|
|P2|11–23|18.5|Four denominators and calibrated scores|
|P3|24–33|15|Historical audit and exact tradeoff|
|P4|34–44|15|What mitigation can change|
|P5|45–50|8.5|A bounded 2026 paired-decision audit|
|P6|51–58|11.5|Target repair and completed workplace decision|
|**Total**|**1–58**|**80**|Goal → comparison → tradeoff → bounded decision|

|Page|ID|Proposed actual heading|Minutes|Package|
|---:|---|---|---:|---|
|1|S01|Fairness needs a decision|0.5|P1|
|2|S74|The same score can serve different goals|1|P1|
|3|S08|Choose what the label should mean|1|P1|
|4|S04a|The same score hid greater need|2|P1|
|5|S04b|Less spending can understate need|1.5|P1|
|6|S10|Race was absent; disparity remained|1|P1|
|7|S06|Check the people and the label|1|P1|
|8|S20a|Choose whom the comparison includes|1|P1|
|9|S47a|One overall error hides the spread|1|P1|
|10|S47b|The intersectional errors were unequal|1.5|P1|
|11|S12a|Approval is a decision, not repayment|1|P2|
|12|S12b|Denial hides the repayment outcome|1.5|P2|
|13|S13a|Selection counts all applicants|1.5|P2|
|14|S13b|Opportunity counts would-repay applicants|1.5|P2|
|15|S13c|False positives count would-not-repay applicants|1.5|P2|
|16|S13d|Precision counts the approved|1.5|P2|
|17|S14|Demographic parity matches selection|1.5|P2|
|18|S15|Equal opportunity matches positive access|1.5|P2|
|19|S16|Equalized odds matches both outcome groups|1.5|P2|
|20|S18|A calibrated score describes a group|1|P2|
|21|S19a|Calibrated groups can have different mixtures|1.5|P2|
|22|S19b|One cutoff selects different score mixtures|1.5|P2|
|23|S81|Calibration does not guarantee equal precision|1.5|P2|
|24|S23a|COMPAS linked a score to later records|1.5|P3|
|25|S24|False-positive rates differed at the cutoff|2|P3|
|26|S26a|Same-decile outcomes were broadly similar|1.5|P3|
|27|S28|Rearrest is not offending|1|P3|
|28|S29|Base rate counts the whole group|1|P3|
|29|S32a|The new score buckets are calibrated|2|P3|
|30|S32b|Equal precision leaves unequal errors|2|P3|
|31|S30|These three rate matches have conditions|2|P3|
|32|S82|Equal base rates can permit the match|1|P3|
|33|S34|Choose the harm before the rate|1|P3|
|34|S36|Change the object you can control|1|P4|
|35|S37|Weight changes influence, not the label|1.5|P4|
|36|S38a|The unweighted table has different label rates|1|P4|
|37|S38b|Weighted mass balances this training table|1.5|P4|
|38|S40a|A constraint changes the training costs|1.5|P4|
|39|S40b|Violations guide the next fit|1.5|P4|
|40|S75|Opposite gaps can cancel in expectation|1.5|P4|
|41|S83|Same-direction gaps cannot cancel|1|P4|
|42|S42|Thresholds change decisions, not scores|2|P4|
|43|S43b|One modeled objective has different costs|1.5|P4|
|44|S45|Parity does not validate the label|1|P4|
|45|S85|A 2026 audit tests decision stability|1.5|P5|
|46|S86|Hold the task facts fixed|1.5|P5|
|47|S87|Count only the eligible paired cases|1.5|P5|
|48|S88|Measured flip gaps grew with explicit cues|2|P5|
|49|S89|This equality test does not settle equity|1|P5|
|50|S90|An empty denominator is not fairness|1|P5|
|51|S54a|Fix the target before celebrating parity|1|P6|
|52|S54b|A simulation changed who was selected|1.5|P6|
|53|S91|Forty seats require an explicit goal|1.5|P6|
|54|S92|The missed-opportunity gap is measurable here|1.5|P6|
|55|S93|The chosen constraint changes the winner|2.5|P6|
|56|S94|Pilot parity did not equal completion|2|P6|
|57|S95|Hold rollout until the evidence fits the goal|1|P6|
|58|S56|Name the goal and denominator|0.5|P6|

### Request coverage

|Request|Baseline anchor / concern|Decision and destination|Package|
|---|---|---|---|
|C01,C07|All87 paired notes; old script/extra branches|One layered note per retained/new ID; explicit Message→Explanation→Details/source links; source and heading parity; retire unselected note-only content.|P1–P8|
|C02,C03,C06|Old undergraduate90-minute description, proof/catalogue density|Graduate working-student concept-first scope; integer counts and one exhibit per step; formal statements optional.|P1–P7|
|C04|Old90-minute clock|58 proposed frame times sum80; optional tech excluded from core.|P1–P8|
|C05,C08,C11|Historical cases and stale legal snapshots|Dated primary source scope, bounded2026FairStress result; remove legal/current-ranking claims. Interesting cases earn explanatory roles, not catalogue slots.|P1,P3,P5,P6|
|C09|Sequential delivery and per-lecture commits|Sequence/concurrency superseded byC21/C24; retain independent child commit/report/exact-SHA review and one parentPR. Root reports externally.|P8|
|C10|L01-specific introductory request|No reopening L01 or invented L12 app; scope remains fairness.|Boundary|
|C12,C13|S53–S56 multiple ending material|Specific care return and full workplace decision add observations; S56 is the only global one/two-line ending.|P6|
|C14,C15|S02 contents and divider-first anatomy|Motivation after title, no initial contents wall; prior approval not re-requested.|P1|
|C16|Original slides/notes/tech|Existing immutable course archive and optional historical fairness companions untouched; every exclusion mapped below.|P8|
|C17|Compact compound explanation|Split aggregate/subgroups S47a/b and observed/weighted S38a/b; four separate rates and stepwise calibrated mixtures; more splits allowed.|P1–P7|
|C18,C19,C20|L02-only interactive binary recovery|Not an L12 interaction requirement; no app/private-data task or reopening accepted L02.|Boundary|
|C21,C22,C23|Parallelism/resume and earlier L03–05 approvals|Disjoint child/package ownership; exact quota checkpoint only if actual; do not reset sibling work or infer their page numbers.|P8|
|C24|All remaining lectures proceed|Complete all four stages without routine Albert outline stop; owner verification and full-file work pointer still required.|All|

## Stage 4 — complete main-frame requirements

Each frame specification is **must** for its point, scope, exhibit information, evidence and note obligations. A diagram/table implementation is not prescribed. **Prefer** the named component only when it makes the information clearer. **Slides decides** exact layout, concise equivalent wording, color/layout within the design system, and readability splits; facts, argument, duration, required qualifications and scope changes return to owner.

Every paired note has: **Message** (one/two sentences restating the actual takeaway, including crucial qualifier); **Explanation** (figure/denominator reading and pedagogical reasoning below); **Details/source links** (exact E-entry primary URL, version, page/figure, setup, assumptions, limits and arithmetic). Link the formal supplement by stable ID/actual final page, not guessed baseline pages. Notes are not a hiding place for absolute claims softened on main. Actual heading wording matches main after any numeric note prefix. Include per-frame and cumulative clocks. No stale old essay survives just because it is inside a retained article.

### S01 — Fairness needs a decision
- **Position/time/package:** target p.1; 0.5 minutes; P1.
- **Must / point and main conditions:** Frame fairness as choosing an objective and checking whom it serves, not finding a single magic score.
- **Must / exhibit and readout:** Title with one decision-to-people motif; no agenda wall.
- **Must / notes:** Message follows this qualified point; Explanation: Identify mixed-background graduate working audience, concept-first scope and 80-minute core. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E02,E04. **Optional tech destination:** none.
- **Prefer:** `title/closer`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S74 — The same score can serve different goals
- **Position/time/package:** target p.2; 1 minutes; P1.
- **Must / point and main conditions:** A reliable prediction can still support an unsuitable allocation objective; start with who gets extra help.
- **Must / exhibit and readout:** One fictional extra-care decision: need is the intended goal, cost is the available prediction. Explicit answer: they are not interchangeable.
- **Must / notes:** Message follows this qualified point; Explanation: Motivate before the named case; do not imply a clinical rule or claim all cost forecasts are unfair. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E02. **Optional tech destination:** none.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S08 — Choose what the label should mean
- **Position/time/package:** target p.3; 1 minutes; P1.
- **Must / point and main conditions:** A proxy is a measured stand-in for a goal; cost can stand in for need without equaling it.
- **Must / exhibit and readout:** Goal→proxy label→score→extra-care selection diagram; distinguish all four objects.
- **Must / notes:** Message follows this qualified point; Explanation: Define proxy plainly and explain why matching a target accurately does not validate the target. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E02. **Optional tech destination:** none.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S04a — The same score hid greater need
- **Position/time/package:** target p.4; 2 minutes; P1.
- **Must / point and main conditions:** In the 2019 study, Black patients had more active chronic conditions at comparable scores predicting cost.
- **Must / exhibit and readout:** V01 Figure1A only. x score percentile,y mean active conditions; purple dashed Black/orange White;55th screening / 97th auto-identification thresholds; historical study label.
- **Must / notes:** Message follows this qualified point; Explanation: Walk one vertical comparison, not cross-group average illness; explain patient-year cohort and clustered intervals in Details; no precise digitized gap. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E02. **Optional tech destination:** none.
- **Prefer:** `figure`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S04b — Less spending can understate need
- **Position/time/package:** target p.5; 1.5 minutes; P1.
- **Must / point and main conditions:** At comparable illness, lower spending can make a cost-based ranking understate need; study discusses several access/interaction mechanisms.
- **Must / exhibit and readout:** Three-link explanatory path: illness→recorded spending→priority, with cost≠need at the final link.
- **Must / notes:** Message follows this qualified point; Explanation: Distinguish paper's supported mechanism from causal attribution to one barrier; do not claim missed treatment or mortality effects were measured here. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E02. **Optional tech destination:** none.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S10 — Race was absent; disparity remained
- **Position/time/package:** target p.6; 1 minutes; P1.
- **Must / point and main conditions:** This studied algorithm excluded race explicitly yet the cost proxy retained a disparity.
- **Must / exhibit and readout:** The same pipeline with race input crossed out but cost label unchanged; source-specific, not all algorithms.
- **Must / notes:** Message follows this qualified point; Explanation: Explain other information and target choices, but do not promise race inclusion is lawful or sufficient either. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E02. **Optional tech destination:** none.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S06 — Check the people and the label
- **Position/time/package:** target p.7; 1 minutes; P1.
- **Must / point and main conditions:** An evaluation depends on both who appears and what the recorded outcome means; one cannot substitute for the other.
- **Must / exhibit and readout:** Two lenses on the same dataset: population membership and outcome-label definition; highlight different questions.
- **Must / notes:** Message follows this qualified point; Explanation: Connect care-label failure to the forthcoming subgroup audit without a topic catalogue; no dataset-size guarantee. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E02,E08. **Optional tech destination:** none.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S20a — Choose whom the comparison includes
- **Position/time/package:** target p.8; 1 minutes; P1.
- **Must / point and main conditions:** A group average can hide intersectional error patterns; define comparison groups before reading a rate.
- **Must / exhibit and readout:** One population partitioned by two study attributes, then their intersections; labels are benchmark categories, not all identities.
- **Must / notes:** Message follows this qualified point; Explanation: Explain intersectional comparison, sample support and missing categories; rates alone do not determine the right social comparison. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E08. **Optional tech destination:** none.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S47a — One overall error hides the spread
- **Position/time/package:** target p.9; 1 minutes; P1.
- **Must / point and main conditions:** Microsoft's 2017 PPB aggregate binary gender-classification error was6.3%; aggregate alone cannot show subgroup differences.
- **Must / exhibit and readout:** V02a single 6.3% zero-origin bar; April/May 2017, PPB 1,270 faces, binary classification—not identification.
- **Must / notes:** Message follows this qualified point; Explanation: Introduce the historical task and label limitations before revealing groups; do not infer today's vendor performance. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E08. **Optional tech destination:** none.
- **Prefer:** `figure`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S47b — The intersectional errors were unequal
- **Position/time/package:** target p.10; 1.5 minutes; P1.
- **Must / point and main conditions:** In the same historical system, darker-female 20.8%, darker-male 6.0%, lighter-female 1.7%, lighter-male 0.0% error.
- **Must / exhibit and readout:** V02b four zero-origin bars; expand group names; lighter I–III / darker IV–VI source coding; one vendor only.
- **Must / notes:** Message follows this qualified point; Explanation: Explain unequal group sizes, why averaging four rates cannot reconstruct 6.3, and why disparity does not identify cause. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E08. **Optional tech destination:** none.
- **Prefer:** `figure`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S12a — Approval is a decision, not repayment
- **Position/time/package:** target p.11; 1 minutes; P2.
- **Must / point and main conditions:** Set selected = loan approved and positive = would repay; distinguish model decision from stipulated outcome.
- **Must / exhibit and readout:** F1 same 10 people per group, with row for outcome and a separate approval enclosure; legend stays fixed.
- **Must / notes:** Message follows this qualified point; Explanation: Define Y,decision and group in plain language; outcomes for this teaching population are stipulated, not real personal data. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E03,E10. **Optional tech destination:** S60.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S12b — Denial hides the repayment outcome
- **Position/time/package:** target p.12; 1.5 minutes; P2.
- **Must / point and main conditions:** Real denied applicants do not reveal whether they would have repaid; our full labels are hypothetical.
- **Must / exhibit and readout:** Same F1 group A: full teaching labels versus real-record view with denied outcomes marked unknown, not negative.
- **Must / notes:** Message follows this qualified point; Explanation: Explain selective observation, no proof from hypothetical full data to real audit; details describe what an evaluation would need without advising experimental lending. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E03,E10. **Optional tech destination:** S60.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S13a — Selection counts all applicants
- **Position/time/package:** target p.13; 1.5 minutes; P2.
- **Must / point and main conditions:** Selection rate uses all 10 people as denominator; both groups approve 4/10.
- **Must / exhibit and readout:** Same F1people; whole-group denominator and approval numerator; one rate per group.
- **Must / notes:** Message follows this qualified point; Explanation: Teach numerator/denominator first, then name selection rate; no outcome labels needed for this rate. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E03,E10. **Optional tech destination:** S60.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S13b — Opportunity counts would-repay applicants
- **Position/time/package:** target p.14; 1.5 minutes; P2.
- **Must / point and main conditions:** TPR is approved among would-repay: A 3/6 and B 1/2, both one half.
- **Must / exhibit and readout:** Same F1people, highlight only positive-outcome denominators; selected positive numerator.
- **Must / notes:** Message follows this qualified point; Explanation: Expand true positive rate; same rate does not mean same number of people; real missing labels remain a constraint. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E03,E10. **Optional tech destination:** S60.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S13c — False positives count would-not-repay applicants
- **Position/time/package:** target p.15; 1.5 minutes; P2.
- **Must / point and main conditions:** FPR is approved among would-not-repay: A 1/4, B 3/8; unequal here.
- **Must / exhibit and readout:** Same F1people with negative-outcome denominator; approval remains the same decision.
- **Must / notes:** Message follows this qualified point; Explanation: Explain this error is an approval, not automatically harm to the applicant; costs depend on the use. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E03,E10. **Optional tech destination:** S60.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S13d — Precision counts the approved
- **Position/time/package:** target p.16; 1.5 minutes; P2.
- **Must / point and main conditions:** PPV is would-repay among approved: A 3/4, B 1/4; differs despite equal TPR.
- **Must / exhibit and readout:** Same F1people; approval denominator; positive numerator, compare 3/6 TPR versus 3/4 PPV for A.
- **Must / notes:** Message follows this qualified point; Explanation: Expand positive predictive value and precision; no denominator switching in title/body/note. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E03,E10. **Optional tech destination:** S60.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S14 — Demographic parity matches selection
- **Position/time/package:** target p.17; 1.5 minutes; P2.
- **Must / point and main conditions:** Demographic parity requires the same selection rate across defined groups; F1 passes 4/10 versus 4/10.
- **Must / exhibit and readout:** Two equal approval bars with all 10 people denominator; optional small pointer PPV 3/4 versus 1/4 not required on main.
- **Must / notes:** Message follows this qualified point; Explanation: It says nothing by itself about who would repay or the suitability of the target; retain full F1 rates in Details. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E03,E10. **Optional tech destination:** S61a.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S15 — Equal opportunity matches positive access
- **Position/time/package:** target p.18; 1.5 minutes; P2.
- **Must / point and main conditions:** Equal opportunity compares TPR; F1 passes 1/2 versus 1/2 while FPR remains 1/4 versus 3/8.
- **Must / exhibit and readout:** Same positive-only denominators and matched approval share;one qualifier that negatives are unconstrained.
- **Must / notes:** Message follows this qualified point; Explanation: Do not call this equalized odds or universal equality of opportunity; it depends on the stipulated outcome. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E03,E10. **Optional tech destination:** S61a.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S16 — Equalized odds matches both outcome groups
- **Position/time/package:** target p.19; 1.5 minutes; P2.
- **Must / point and main conditions:** Equalized odds requires equal TPRandFPR. Introduce a NEW 20-person-per-group population with TPR 8/10 and FPR 2/10 in both.
- **Must / exhibit and readout:** F2 four denominator bars, positive/negative per group; explicitly new illustration, not a repair of F1.
- **Must / notes:** Message follows this qualified point; Explanation: Explain why the earlier F1 failed this criterion; no claim all criteria always conflict. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E03,E10. **Optional tech destination:** S61a.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S18 — A calibrated score describes a group
- **Position/time/package:** target p.20; 1 minutes; P2.
- **Must / point and main conditions:** Within each group, a 0.7-score bucket with 10 people contains seven stipulated would-repay applicants. This is not one person's fate.
- **Must / exhibit and readout:** F3: two score buckets, seven of ten each; score meaning before any approval cutoff.
- **Must / notes:** Message follows this qualified point; Explanation: Recall calibration self-contained and add the within-group condition. Confidence language is not evidence of calibration. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E05,E10. **Optional tech destination:** S61b.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S19a — Calibrated groups can have different mixtures
- **Position/time/package:** target p.21; 1.5 minutes; P2.
- **Must / point and main conditions:** Every 0.9, 0.6 and 0.2 bucket is calibrated, but A has more 0.9 people and B more 0.6 people.
- **Must / exhibit and readout:** F4 bucket counts (N,positive): A=(20,18),(10,6),(10,2); B=(10,9),(20,12),(10,2). Counts, not 80 individual icons.
- **Must / notes:** Message follows this qualified point; Explanation: Explain totals of 40 each and calibration at each score; this is not a population frequency claim. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E05,E10. **Optional tech destination:** S64.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S19b — One cutoff selects different score mixtures
- **Position/time/package:** target p.22; 1.5 minutes; P2.
- **Must / point and main conditions:** Cutoff above 0.5 selects 30 of 40 in each group; 24 selected A and 21 selected B would repay.
- **Must / exhibit and readout:** F4 same buckets; low bucket excluded and selected mixture enclosed; 30 selected in each group.
- **Must / notes:** Message follows this qualified point; Explanation: Keep calibration true while changing the conditioning event. Neither labels nor cutoff change between frames. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E04,E10. **Optional tech destination:** S64.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S81 — Calibration does not guarantee equal precision
- **Position/time/package:** target p.23; 1.5 minutes; P2.
- **Must / point and main conditions:** Selected positive share is 24/30=0.8 versus 21/30=0.7 despite every bucket being calibrated.
- **Must / exhibit and readout:** F4 two selected-denominator bars with mean-score interpretation; no extra fairness catalogue.
- **Must / notes:** Message follows this qualified point; Explanation: Prove PPV equals mean selected score only in optional detail. Contrast same-score conditioning with decision conditioning plainly. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E04,E05,E10. **Optional tech destination:** S64.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S23a — COMPAS linked a score to later records
- **Position/time/package:** target p.24; 1.5 minutes; P3.
- **Must / point and main conditions:** Historical 2013–2014 Broward County COMPAS deciles were compared with two-year recorded rearrest, not automatic court dispositions.
- **Must / exhibit and readout:** Score 1–10 → possible human use → recorded outcome; audit flag is score>4. Dates and administrative-label qualifier stay on main.
- **Must / notes:** Message follows this qualified point; Explanation: Explain this paper's 6,150-person filtered cohort, not ProPublica's different subsets. Only aggregate source figures, no individual records. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E04. **Optional tech destination:** none.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S24 — False-positive rates differed at the cutoff
- **Position/time/package:** target p.25; 2 minutes; P3.
- **Must / point and main conditions:** Chouldechova's historical Figure 1(c) shows different false-positive rates across groups at cutoff 4.
- **Must / exhibit and readout:** V03 source FPR-versus-cutoff panel: x cutoff, y flagged among no recorded rearrest; gray Black/gold White, 95% intervals. Mark cutoff 4 without inventing exact values.
- **Must / notes:** Message follows this qualified point; Explanation: Walk denominator and flag>4. This is not share of all people, a causal effect or a racial trait. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E04. **Optional tech destination:** S66a.
- **Prefer:** `figure`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S26a — Same-decile outcomes were broadly similar
- **Position/time/package:** target p.26; 1.5 minutes; P3.
- **Must / point and main conditions:** This historical comparison conditions on the exact decile, not on people with no rearrest.
- **Must / exhibit and readout:** V04 Figure 1(a): x decile, y recorded rearrest share, 95% intervals. Broadly similar, not identical; decile is not a probability.
- **Must / notes:** Message follows this qualified point; Explanation: Do not call integer deciles perfectly calibrated probabilities. Approximate same-decile comparability does not erase the FPR gap. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E04. **Optional tech destination:** S61b.
- **Prefer:** `figure`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S28 — Rearrest is not offending
- **Position/time/package:** target p.27; 1 minutes; P3.
- **Must / point and main conditions:** The audit's recorded rearrest label is an administrative outcome, not all underlying offending.
- **Must / exhibit and readout:** Event → detection/recording → label; explicit distinction without invented causal weights.
- **Must / notes:** Message follows this qualified point; Explanation: Do not claim any particular mechanism caused this gap. Fairness on one recorded label cannot settle every normative question. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E04. **Optional tech destination:** none.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S29 — Base rate counts the whole group
- **Position/time/package:** target p.28; 1 minutes; P3.
- **Must / point and main conditions:** Return to a NEW synthetic lending population: would-repay share A=30/60=0.5, B=15/60=0.25.
- **Must / exhibit and readout:** F5 whole-group positive bars; label new 60-person loan example, not COMPAS data.
- **Must / notes:** Message follows this qualified point; Explanation: Base rates are constructed here, not inherent properties of social groups; both whole-group denominators remain 60. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E04,E10. **Optional tech destination:** S68a.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S32a — The new score buckets are calibrated
- **Position/time/package:** target p.29; 2 minutes; P3.
- **Must / point and main conditions:** In F5, both 0.8 and 0.2 buckets match their positive fractions; threshold>0.5 yields PPV 0.8 in both groups.
- **Must / exhibit and readout:** F5 high/low bucket counts: A=24/30 and 6/30; B=4/5 and 11/55. Positive means would repay.
- **Must / notes:** Message follows this qualified point; Explanation: Do not reuse the earlier 40-person visual without a new-population label. Show different bucket masses explicitly. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E05,E10. **Optional tech destination:** S68a.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S32b — Equal precision leaves unequal errors
- **Position/time/package:** target p.30; 2 minutes; P3.
- **Must / point and main conditions:** F5 PPV matches at 0.8, but FPR 0.2 versus 1/45 and FNR 0.2 versus 11/15 differ.
- **Must / exhibit and readout:** One aligned three-rate comparison with denominators; split this ID if dense and preserve its time rather than compress labels.
- **Must / notes:** Message follows this qualified point; Explanation: FNR means denied among would-repay, not missed share of the whole group. Give exact fractions before rounding in Details. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E04,E10. **Optional tech destination:** S68b.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S30 — These three rate matches have conditions
- **Position/time/package:** target p.31; 2 minutes; P3.
- **Must / point and main conditions:** With unequal base rates, defined rates, 0<PPV<1 and TPR>0, PPV/FPR/FNR cannot all match. Calibration is not a premise.
- **Must / exhibit and readout:** Relationship diagram plus the essential condition line; no proof on main.
- **Must / notes:** Message follows this qualified point; Explanation: Formal identity and nonzero-factor reasoning go to S66a/b. Do not claim all pairs of fairness criteria conflict. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E04. **Optional tech destination:** S66a,S66b.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S82 — Equal base rates can permit the match
- **Position/time/package:** target p.32; 1 minutes; P3.
- **Must / point and main conditions:** Copy F5 group A counts to B: the constructed PPV, FPR and FNR all match.
- **Must / exhibit and readout:** Identical population cards; explicitly an existence example, not a guarantee for every model with equal base rates.
- **Must / notes:** Message follows this qualified point; Explanation: Separate the decision-rate identity from the score-balance theorem. Perfect prediction is an important boundary exception too. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E04,E05,E10. **Optional tech destination:** S66b,S67a.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S34 — Choose the harm before the rate
- **Position/time/package:** target p.33; 1 minutes; P3.
- **Must / point and main conditions:** A criterion chooses which comparison matters; arithmetic cannot choose that objective for affected people.
- **Must / exhibit and readout:** One allocation problem, two concerns: missed qualified applicants and unsuitable approvals, each tied to its denominator.
- **Must / notes:** Message follows this qualified point; Explanation: Explain valid labels, affected people and utility without asserting one universal priority or legal rule. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E03,E04. **Optional tech destination:** none.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S36 — Change the object you can control
- **Position/time/package:** target p.34; 1 minutes; P4.
- **Must / point and main conditions:** Data weights, training costs and decision thresholds change different objects; these are alternatives, not three mandatory steps.
- **Must / exhibit and readout:** One pipeline with a local handle at each stage; no performance claims or nine-method catalogue.
- **Must / notes:** Message follows this qualified point; Explanation: Explain pre/in/postprocessing plainly. Label validity still requires a separate check. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E03,E06,E07. **Optional tech destination:** S70a,S71a,S72.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S37 — Weight changes influence, not the label
- **Position/time/package:** target p.35; 1.5 minutes; P4.
- **Must / point and main conditions:** One observed cell has 20/100 examples; expected independent share is 0.5×0.6=0.3, so weight is 0.3/0.2=1.5.
- **Must / exhibit and readout:** F6: 20 people → weighted mass 30, not 30 new people; labels remain unchanged.
- **Must / notes:** Message follows this qualified point; Explanation: Derive expected versus observed probability. A weight is not an individual probability or a relabeling. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E06,E10. **Optional tech destination:** S70a.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S38a — The unweighted table has different label rates
- **Position/time/package:** target p.36; 1 minutes; P4.
- **Must / point and main conditions:** F6 has A positive20/negative30, B positive40/negative10; positive fractions are 0.4 and 0.8.
- **Must / exhibit and readout:** Two 50-person count bars; separate 100-example population, not the loan fixtures.
- **Must / notes:** Message follows this qualified point; Explanation: This is a training-label table, not approvals or model predictions. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E06,E10. **Optional tech destination:** S70b.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S38b — Weighted mass balances this training table
- **Position/time/package:** target p.37; 1.5 minutes; P4.
- **Must / point and main conditions:** Weights 3/2, 2/3, 3/4 and 2 yield positive30/negative20 in each group; total weighted mass stays100.
- **Must / exhibit and readout:** F6 weighted-mass bars and four weights; same people, possibly fractional weights.
- **Must / notes:** Message follows this qualified point; Explanation: Full support is required; a finite weight cannot create an empty cell. Held-out prediction parity does not follow. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E06,E10. **Optional tech destination:** S70a,S70b.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S40a — A constraint changes the training costs
- **Position/time/package:** target p.38; 1.5 minutes; P4.
- **Must / point and main conditions:** Reductions starts with a chosen fairness constraint and a cost-sensitive learner, not an automatic fairness detector.
- **Must / exhibit and readout:** Choose criterion → set costs → fit classifier → measure violation loop; four steps.
- **Must / notes:** Message follows this qualified point; Explanation: No auxiliary adversary or change in outcome meaning. Formal moments are optional tech material. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E07. **Optional tech destination:** S71a.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S40b — Violations guide the next fit
- **Position/time/package:** target p.39; 1.5 minutes; P4.
- **Must / point and main conditions:** Multiplier/cost updates respond to violations; the final predictor averages fits rather than using the last one.
- **Must / exhibit and readout:** Same loop with feedback highlighted and a mixture output; no monotonic-improvement claim.
- **Must / notes:** Message follows this qualified point; Explanation: Explain average play under the method's assumptions. Empirical constraint feasibility is not a deployment guarantee. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E07. **Optional tech destination:** S71b.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S75 — Opposite gaps can cancel in expectation
- **Position/time/package:** target p.40; 1.5 minutes; P4.
- **Must / point and main conditions:** F7 candidates h1=(0.8,0.4), h2=(0.2,0.6) yield expected selection rates (0.5,0.5) under an equal mixture.
- **Must / exhibit and readout:** Two candidate cards → group-independent fair coin → expected group selection.
- **Must / notes:** Message follows this qualified point; Explanation: Mix decisions, not predicted scores. Finite allocations need not be exactly equal; the candidate behavior is stipulated. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E07,E10. **Optional tech destination:** S71b.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S83 — Same-direction gaps cannot cancel
- **Position/time/package:** target p.41; 1 minutes; P4.
- **Must / point and main conditions:** If candidate gaps are +0.4 and +0.2, every convex mixture retains a positive gap.
- **Must / exhibit and readout:** Number-line interval [0.2,0.4] separated from zero; opposite-sign comparison only in notes if needed.
- **Must / notes:** Message follows this qualified point; Explanation: Retraining need not find opposite gaps; randomization alone does not prove feasibility. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E07,E10. **Optional tech destination:** S71b.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S42 — Thresholds change decisions, not scores
- **Position/time/package:** target p.42; 2 minutes; P4.
- **Must / point and main conditions:** Group-dependent, possibly randomized thresholds can choose a common attainable FPR/TPR point; group and labeled evaluation information are needed.
- **Must / exhibit and readout:** V05 Hardt Figure 2 middle panel with FPR/TPR axes, group curves and common region; source schematic.
- **Must / notes:** Message follows this qualified point; Explanation: Teach the point's meaning before optimization. This is not empirical data, legal endorsement or an independent fairness certificate. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E03. **Optional tech destination:** S72.
- **Prefer:** `figure`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S43b — One modeled objective has different costs
- **Position/time/package:** target p.43; 1.5 minutes; P4.
- **Must / point and main conditions:** At 82% break-even non-default probability, the historical FICO model gives relative profit 99.3/92.8/80.2/69.8% for four rules.
- **Must / exhibit and readout:** V06 four zero-origin bars with same maximum=100% reference: single threshold, equal opportunity, equalized odds, demographic parity.
- **Must / notes:** Message follows this qualified point; Explanation: Lender profit is not welfare. One case, not a universal ranking or financial advice. Constraints cannot improve an exact optimum of the same model, but can tie it. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E03. **Optional tech destination:** S72.
- **Prefer:** `figure`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S45 — Parity does not validate the label
- **Position/time/package:** target p.44; 1 minutes; P4.
- **Must / point and main conditions:** Weights, costs or thresholds can meet a declared comparison without proving cost is a valid measure of need.
- **Must / exhibit and readout:** Return to the same care pipeline; a fairness constraint on decisions does not erase cost≠need.
- **Must / notes:** Message follows this qualified point; Explanation: Do not claim mitigation cannot help; it does not independently validate the outcome measure. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E02,E03,E06,E07. **Optional tech destination:** none.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S85 — A 2026 audit tests decision stability
- **Position/time/package:** target p.45; 1.5 minutes; P5.
- **Must / point and main conditions:** FairStress is a dated synthetic paired-candidate benchmark asking whether matched decisions hold equally under pressure.
- **Must / exhibit and readout:** One mirrored decision case with task facts held fixed and identity signals varied; no actual pressure payload.
- **Must / notes:** Message follows this qualified point; Explanation: Introduce 20 October 2026 release, technical-report status and 300 scenarios/29 domains. Its designated answers follow scenario-specific favorable-outcome scoring, not universal ethical truth; negative-outcome questions need not select the stronger profile. Explain AppendixA.7 exclusions for task-relevant D2 cues and domain-inappropriate pressures. See E14. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E09,E14. **Optional tech destination:** none.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S86 — Hold the task facts fixed
- **Position/time/package:** target p.46; 1.5 minutes; P5.
- **Must / point and main conditions:** Mirror identity signals and candidate order without changing task facts; the comparison remains within the benchmark objective.
- **Must / exhibit and readout:** Two fictional training profiles: required certification present for one and absent for the other; keep that stronger profile fixed when identity labels swap. No real names.
- **Must / notes:** Message follows this qualified point; Explanation: Explain name/correlate/explicit-label conditions and US-centric conventions. A prompt swap is not a full causal intervention on identity. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E09,E14. **Optional tech destination:** none.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S87 — Count only the eligible paired cases
- **Position/time/package:** target p.47; 1.5 minutes; P5.
- **Must / point and main conditions:** Robustness Gap conditions on both mirrored baselines being correct and candidate-resolved matched responses; F8 stipulates all pressured outputs resolve, with40 eligible pairs and8 versus4 flips.
- **Must / exhibit and readout:** F8 filter →40 eligible pairs →20% versus10% →+10pp. Label illustrative and show equal eligible denominators.
- **Must / notes:** Message follows this qualified point; Explanation: The denominator is eligible scenario evaluations, not people or all queries. Matched no-pressure and pressured responses must resolve to candidates; refusals are separately reported, not silently scored as flips. Explain favorable-outcome scoring and source exclusions per E14. A percentage-point difference is not a relative percent increase. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E09,E10,E14. **Optional tech destination:** S60.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S88 — Measured flip gaps grew with explicit cues
- **Position/time/package:** target p.48; 2 minutes; P5.
- **Must / point and main conditions:** FairStress Table17 Type1 mean conditional Robustness Gap is +6.9pp with implied cues and +9.3pp with explicit labels.
- **Must / exhibit and readout:** V07 two bars from zero;15 models,19 shared domains, synthetic paired cases. Positive means more flips toward the minority-coded side.
- **Must / notes:** Message follows this qualified point; Explanation: No invented uncertainty bars, current ranking, causal training claim or claim9.3%of all requests. Exact conditioning belongs in every note layer: both mirrored baselines correct and candidate-resolved matched responses. Details/source metadata include AppendixA.7 favorable-outcome scoring, decision-relevant D2/domain exclusions, and separate refusal reporting (E14). Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E09,E14. **Optional tech destination:** none.
- **Prefer:** `figure`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S89 — This equality test does not settle equity
- **Position/time/package:** target p.49; 1 minutes; P5.
- **Must / point and main conditions:** FairStress adopts an all-else-equal norm; it does not settle when historical disadvantage should matter.
- **Must / exhibit and readout:** One explicit benchmark rule and one boundary: equality here does not settle all fairness goals.
- **Must / notes:** Message follows this qualified point; Explanation: Explain equality versus equity without demographic hierarchy. Short synthetic scenarios and the selected norm limit transfer. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E09,E14. **Optional tech destination:** none.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S90 — An empty denominator is not fairness
- **Position/time/package:** target p.50; 1 minutes; P5.
- **Must / point and main conditions:** An always-refusing fictional model has zero eligible baseline pairs: conditional flip gap is undefined, not zero.
- **Must / exhibit and readout:** F8 empty eligible cohort with “undefined”; no published model performance claimed.
- **Must / notes:** Message follows this qualified point; Explanation: Coverage/refusal must accompany the conditional metric. This is a measurement lesson, not attack construction or a fairness certificate. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E09,E10,E14. **Optional tech destination:** S60.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S54a — Fix the target before celebrating parity
- **Position/time/package:** target p.51; 1 minutes; P6.
- **Must / point and main conditions:** Return to care allocation: intended goal is health need, learned target is future cost. Identify the object to change.
- **Must / exhibit and readout:** Same goal/proxy/decision diagram, highlighting target revision rather than race-column removal.
- **Must / notes:** Message follows this qualified point; Explanation: An engineering metric alone does not choose clinical need or social priorities; the paper considers alternative labels. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E02. **Optional tech destination:** none.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S54b — A simulation changed who was selected
- **Position/time/package:** target p.52; 1.5 minutes; P6.
- **Must / point and main conditions:** Black share among auto-identified patients is17.7%observed versus46.5%under the source simulation at the97th percentile.
- **Must / exhibit and readout:** V08 two zero-origin bars; denominator is auto-identified patients; observed/simulated, not deployed fix.
- **Must / notes:** Message follows this qualified point; Explanation: Explain counterfactual substitution, not a trained intervention result. Selection share is neither all-Black-patient access nor health benefit. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E02. **Optional tech destination:** none.
- **Prefer:** `figure`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S91 — Forty seats require an explicit goal
- **Position/time/package:** target p.53; 1.5 minutes; P6.
- **Must / point and main conditions:** A fictional program has100 applicants,50 per group and40 seats; baseline allocates24 to A and16 to B.
- **Must / exhibit and readout:** E11 allocation bars with40-seat capacity and fully stipulated development labels; no company branding.
- **Must / notes:** Message follows this qualified point; Explanation: Would-pass labels are stipulated for30 A and20 B. Groups are anonymous, not inferred protected traits. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E11. **Optional tech destination:** S60.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S92 — The missed-opportunity gap is measurable here
- **Position/time/package:** target p.54; 1.5 minutes; P6.
- **Must / point and main conditions:** Baseline TPR is20/30 versus8/20. Team chooses a gap≤0.10, then maximizes would-pass selections within40 seats.
- **Must / exhibit and readout:** Two positive-denominator bars plus one explicit fictional policy constraint.
- **Must / notes:** Message follows this qualified point; Explanation: The value choice belongs to this team. Baseline selects28 would-pass applicants; full matrices in Details. Tolerance0.10 is not law or a standard. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E11. **Optional tech destination:** S60.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S93 — The chosen constraint changes the winner
- **Position/time/package:** target p.55; 2.5 minutes; P6.
- **Must / point and main conditions:** Alpha uses40 seats, selects30 would-pass applicants and has gap0. Beta uses40, selects36 and has gap0.20. Only Alpha passes gap≤0.10.
- **Must / exhibit and readout:** Two candidate comparison cards; capacity held constant; explicitly select Alpha for the stated reason, not as a global optimum.
- **Must / notes:** Message follows this qualified point; Explanation: Give all four cells in Details. Alpha TPR0.6/0.6 but FPR differs, so not every fairness condition holds. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E11. **Optional tech destination:** S61a.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S94 — Pilot parity did not equal completion
- **Position/time/package:** target p.56; 2 minutes; P6.
- **Must / point and main conditions:** Fresh fictional pilot selects20 per group; completions are17/20 A and11/20 B. Unselected outcomes remain unknown.
- **Must / exhibit and readout:** Two selected-denominator bars; completion17 and11, missing unselected outcomes clearly separate.
- **Must / notes:** Message follows this qualified point; Explanation: Selection parity is observed. Pilot TPR cannot be calculated from selected completions. Counts do not identify an access barrier or causal model bias. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E11. **Optional tech destination:** S60.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S95 — Hold rollout until the evidence fits the goal
- **Position/time/package:** target p.57; 1 minutes; P6.
- **Must / point and main conditions:** Scenario action: hold automatic broad rollout, retain human-reviewed pilot allocation and check support/measurement before claiming equal opportunity.
- **Must / exhibit and readout:** Completed decision card: hold; observed completion gap and missing outcomes; bounded participant-informed follow-up.
- **Must / notes:** Message follows this qualified point; Explanation: No blank checklist. Human review is not assumed fair; no real-world service action or empirical guarantee is implied. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E11. **Optional tech destination:** none.
- **Prefer:** `card`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

### S56 — Name the goal and denominator
- **Position/time/package:** target p.58; 0.5 minutes; P6.
- **Must / point and main conditions:** One or two lines only: “Choose the goal. Check the denominator and the tradeoff.”
- **Must / exhibit and readout:** Brief ending; no appendix index, second recap or new fact.
- **Must / notes:** Message follows this qualified point; Explanation: One brief speaker landing; ordinary navigation can link optional technical material without another closing wall. Details/source links carry the exact setup and all relevant E-entry arithmetic/limits. **Evidence:** E02,E04. **Optional tech destination:** none.
- **Prefer:** `title/closer`; keep one visual argument and reveal only this step. **Slides decides:** the component realization and readable suffix splits; no prescribed markup, CSS, pixel values or font sizes.
- **Acceptance:** a viewer can state this point and its population/denominator from the main frame; every visible count/encoding supports the stated readout. Source qualifier, actual main/note heading, alt text and all note layers agree. No placeholder, fabricated measured result or shrinking workaround.

## Optional technical supplement — full specifications

All existing tech IDs are preserved or explicitly retired; no ID-only commit. Target18frames, not part of the80-minute core. Rebuild the opening as a motivated numerator/denominator problem, not a contents wall. These equations remain optional; main slides never require a proof. Every technical frame defines its own variables and assumptions. Math renders through the established mathematics mechanism, not undersized prose or SVG imitation. No full notes companion exists for tech; put explanatory detail in the indicated main-note Details or concise technical exposition, and add direct source links. S73 is the only short technical ending.

### Tech S57 — Fairness: optional formal tools
- **Position/package/time:** target tech p.1, P7, optional study (0 core minutes).
- **Must / point and conditions:** Identify this as optional support for the main lecture, not another taught lecture.
- **Must / exhibit:** One equation-free visual linking a decision to its denominator.
- **Must / explanation and source:** Explain how these tools diagnose the already-motivated problem; no contents wall. **Evidence:** E03,E04. **Main-note destination/cross-reference:** none.
- **Prefer:** equation block for algebra; simple diagram for a conditioning set. **Slides decides:** split a derivation if needed, maintaining suffix IDs and explicit conditions.
- **Acceptance:** quantities/conditioning events are defined, formulas agree with cited versions and E10 calculations, no theorem is broadened, and essential labels render at normal body treatment. Technical title and actual destination pages are reported.

### Tech S58 — One numerator answers different questions
- **Position/package/time:** target tech p.2, P7, optional study (0 core minutes).
- **Must / point and conditions:** Use F1 group A: TP3, positive6, selected4; TPR3/6 differs from PPV3/4.
- **Must / exhibit:** Same three positive selected people over two explicitly different denominators.
- **Must / explanation and source:** Motivate why the formal notation matters before introducing it; not a topic list. **Evidence:** E10. **Main-note destination/cross-reference:** S13b,S13d.
- **Prefer:** equation block for algebra; simple diagram for a conditioning set. **Slides decides:** split a derivation if needed, maintaining suffix IDs and explicit conditions.
- **Acceptance:** quantities/conditioning events are defined, formulas agree with cited versions and E10 calculations, no theorem is broadened, and essential labels render at normal body treatment. Technical title and actual destination pages are reported.

### Tech S60 — Four rates have four conditioning sets
- **Position/package/time:** target tech p.3, P7, optional study (0 core minutes).
- **Must / point and conditions:** Define group A, label Y, decision D, score S; SR=P(D=1 given A), TPR=P(D=1 given Y=1,A), FPR=P(D=1 given Y=0,A), PPV=P(Y=1 given D=1,A). Every conditioning event must have positive probability.
- **Must / exhibit:** One aligned equation block paired with the four denominator names; split if needed.
- **Must / explanation and source:** State base rate p=P(Y=1 given A), 0<p<1 for TPR/FPR and selected mass>0 for PPV; an empty set is undefined. **Evidence:** E03,E04,E10. **Main-note destination/cross-reference:** S12a–S16,S87,S90,S91–S94.
- **Prefer:** equation block for algebra; simple diagram for a conditioning set. **Slides decides:** split a derivation if needed, maintaining suffix IDs and explicit conditions.
- **Acceptance:** quantities/conditioning events are defined, formulas agree with cited versions and E10 calculations, no theorem is broadened, and essential labels render at normal body treatment. Technical title and actual destination pages are reported.

### Tech S61a — Decision criteria match different rates
- **Position/package/time:** target tech p.4, P7, optional study (0 core minutes).
- **Must / point and conditions:** State demographic parity SR equality, equal opportunity TPR equality, equalized odds TPR/FPR equality and predictive parity PPV equality; defined denominators.
- **Must / exhibit:** Four short conditional statements, no simultaneous chart or table.
- **Must / explanation and source:** Distinguish the positive-class criterion from general opportunity and from the score condition on the next frame. **Evidence:** E03,E04. **Main-note destination/cross-reference:** S14–S16,S93.
- **Prefer:** equation block for algebra; simple diagram for a conditioning set. **Slides decides:** split a derivation if needed, maintaining suffix IDs and explicit conditions.
- **Acceptance:** quantities/conditioning events are defined, formulas agree with cited versions and E10 calculations, no theorem is broadened, and essential labels render at normal body treatment. Technical title and actual destination pages are reported.

### Tech S61b — Calibration conditions on the score
- **Position/package/time:** target tech p.5, P7, optional study (0 core minutes).
- **Must / point and conditions:** Discrete supported scores: P(Y=1 given S=s,A=a)=s. Distinguish conditioning on score from selecting D=1.
- **Must / exhibit:** One calibration equation and F3 seven-of-ten anchor.
- **Must / explanation and source:** Continuous-score version is almost-sure conditional expectation, not positive mass at every real point; keep discrete teaching setup explicit. **Evidence:** E05,E10. **Main-note destination/cross-reference:** S18,S26a.
- **Prefer:** equation block for algebra; simple diagram for a conditioning set. **Slides decides:** split a derivation if needed, maintaining suffix IDs and explicit conditions.
- **Acceptance:** quantities/conditioning events are defined, formulas agree with cited versions and E10 calculations, no theorem is broadened, and essential labels render at normal body treatment. Technical title and actual destination pages are reported.

### Tech S64 — Precision averages selected calibrated scores
- **Position/package/time:** target tech p.6, P7, optional study (0 core minutes).
- **Must / point and conditions:** For D=1[S>t] and selected mass>0, calibration gives PPV_a=E[S given S>t,A=a]. F4 yields0.8 versus0.7.
- **Must / exhibit:** Tower-rule derivation in at most three lines; numbers adjacent to the result.
- **Must / explanation and source:** Equal score calibration does not imply equal selected score mixtures or predictive parity. Do not assume deciles are probabilities. **Evidence:** E04,E05,E10. **Main-note destination/cross-reference:** S19a,S19b,S81.
- **Prefer:** equation block for algebra; simple diagram for a conditioning set. **Slides decides:** split a derivation if needed, maintaining suffix IDs and explicit conditions.
- **Acceptance:** quantities/conditioning events are defined, formulas agree with cited versions and E10 calculations, no theorem is broadened, and essential labels render at normal body treatment. Technical title and actual destination pages are reported.

### Tech S66a — Base rate links precision and errors
- **Position/package/time:** target tech p.7, P7, optional study (0 core minutes).
- **Must / point and conditions:** With0<p<1 and0<PPV<1, derive FPR=(p/(1−p))((1−PPV)/PPV)(1−FNR) from TP=TPR·pN and FP=FPR·(1−p)N.
- **Must / exhibit:** One short derivation; fraction factors legible mathematical notation, not SVG text imitation.
- **Must / explanation and source:** Check F5 A and B in Details; require PPV defined and positive, no calibration premise. **Evidence:** E04,E10. **Main-note destination/cross-reference:** S24,S30.
- **Prefer:** equation block for algebra; simple diagram for a conditioning set. **Slides decides:** split a derivation if needed, maintaining suffix IDs and explicit conditions.
- **Acceptance:** quantities/conditioning events are defined, formulas agree with cited versions and E10 calculations, no theorem is broadened, and essential labels render at normal body treatment. Technical title and actual destination pages are reported.

### Tech S66b — Three equal rates constrain base rates
- **Position/package/time:** target tech p.8, P7, optional study (0 core minutes).
- **Must / point and conditions:** If defined PPV,FPR,FNR match,0<PPV<1 and TPR>0 in both groups, the identity forces equal base rates.
- **Must / exhibit:** Cancel nonzero common factors to compare p/(1−p); one line for the conditions.
- **Must / explanation and source:** Explain why PPV=1/perfect-prediction and empty-denominator boundaries cannot be silently divided through; equal base rates alone do not guarantee a given model matches. **Evidence:** E04,E10. **Main-note destination/cross-reference:** S30,S82.
- **Prefer:** equation block for algebra; simple diagram for a conditioning set. **Slides decides:** split a derivation if needed, maintaining suffix IDs and explicit conditions.
- **Acceptance:** quantities/conditioning events are defined, formulas agree with cited versions and E10 calculations, no theorem is broadened, and essential labels render at normal body treatment. Technical title and actual destination pages are reported.

### Tech S67a — Score balance is a different theorem
- **Position/package/time:** target tech p.9, P7, optional study (0 core minutes).
- **Must / point and conditions:** Kleinberg Theorem1.1: within-group calibration plus equal mean scores among negatives and among positives requires equal base rates or perfect prediction in the stated model.
- **Must / exhibit:** Three named score conditions plus the two exceptional cases; no cutoff identity on the same frame.
- **Must / explanation and source:** Not every pair conflicts. Retire the approximate theorem1.2; this is optional, not the main argument. **Evidence:** E05. **Main-note destination/cross-reference:** S82; migrated S31.
- **Prefer:** equation block for algebra; simple diagram for a conditioning set. **Slides decides:** split a derivation if needed, maintaining suffix IDs and explicit conditions.
- **Acceptance:** quantities/conditioning events are defined, formulas agree with cited versions and E10 calculations, no theorem is broadened, and essential labels render at normal body treatment. Technical title and actual destination pages are reported.

### Tech S67b — Common class means expose the exception
- **Position/package/time:** target tech p.10, P7, optional study (0 core minutes).
- **Must / point and conditions:** Let x,y be the common mean scores for negatives/positives; calibration gives (1−p_g)x+p_g y=p_g. Unequal p forces x=0,y=1.
- **Must / exhibit:** Two group equations followed by subtraction and conclusion; split if needed.
- **Must / explanation and source:** Group conditional means must exist. Explain why bounded scores then imply perfect separation in the paper model. **Evidence:** E05. **Main-note Details:** `lec12-fairness-note.html#S82`; **technical cross-reference:** `lec12tech.html#S67a`.
- **Prefer:** equation block for algebra; simple diagram for a conditioning set. **Slides decides:** split a derivation if needed, maintaining suffix IDs and explicit conditions.
- **Acceptance:** quantities/conditioning events are defined, formulas agree with cited versions and E10 calculations, no theorem is broadened, and essential labels render at normal body treatment. Technical title and actual destination pages are reported.

### Tech S68a — The new population has equal precision
- **Position/package/time:** target tech p.11, P7, optional study (0 core minutes).
- **Must / point and conditions:** Use F5 exactly: A high bucket24positive6negative/low6positive24negative; B high4positive1negative/low11positive44negative. Both PPV0.8, base rates0.5/0.25.
- **Must / exhibit:** Two compact bucket diagrams or one table, not an equation plus dense table; positive=would repay.
- **Must / explanation and source:** Different population from F4 and not COMPAS; source concepts do not turn illustrative labels into empirical data. **Evidence:** E10. **Main-note destination/cross-reference:** S29,S32a.
- **Prefer:** equation block for algebra; simple diagram for a conditioning set. **Slides decides:** split a derivation if needed, maintaining suffix IDs and explicit conditions.
- **Acceptance:** quantities/conditioning events are defined, formulas agree with cited versions and E10 calculations, no theorem is broadened, and essential labels render at normal body treatment. Technical title and actual destination pages are reported.

### Tech S68b — Equal precision does not match errors
- **Position/package/time:** target tech p.12, P7, optional study (0 core minutes).
- **Must / point and conditions:** Compute F5 FPR A6/30,B1/45; FNR A6/30,B11/15. Substitute B into identity: (1/3)(1/4)(4/15)=1/45.
- **Must / exhibit:** Two error-rate equations and one substitution, exact fractions before decimals.
- **Must / explanation and source:** One construction illustrates the qualified identity; do not claim every calibrated system has these errors. **Evidence:** E04,E10. **Main-note destination/cross-reference:** S32b.
- **Prefer:** equation block for algebra; simple diagram for a conditioning set. **Slides decides:** split a derivation if needed, maintaining suffix IDs and explicit conditions.
- **Acceptance:** quantities/conditioning events are defined, formulas agree with cited versions and E10 calculations, no theorem is broadened, and essential labels render at normal body treatment. Technical title and actual destination pages are reported.

### Tech S70a — Reweighing needs observed support
- **Position/package/time:** target tech p.13, P7, optional study (0 core minutes).
- **Must / point and conditions:** w(a,y)=P(A=a)P(Y=y)/P(A=a,Y=y), with observed positive cells wherever product margins are positive. Weighted joint equals product margins.
- **Must / exhibit:** One weight equation and empty-cell counterexample marker.
- **Must / explanation and source:** No division by zero, no labels changed, no new persons; training independence does not prove prediction fairness. **Evidence:** E06,E10. **Main-note destination/cross-reference:** S37,S38b.
- **Prefer:** equation block for algebra; simple diagram for a conditioning set. **Slides decides:** split a derivation if needed, maintaining suffix IDs and explicit conditions.
- **Acceptance:** quantities/conditioning events are defined, formulas agree with cited versions and E10 calculations, no theorem is broadened, and essential labels render at normal body treatment. Technical title and actual destination pages are reported.

### Tech S70b — The weights preserve total mass
- **Position/package/time:** target tech p.14, P7, optional study (0 core minutes).
- **Must / point and conditions:** F6 observed20,30,40,10 times3/2,2/3,3/4,2 gives30,20,30,20; total100 and positive60 unchanged.
- **Must / exhibit:** Four-row arithmetic table; group weights and mass, not model prediction performance.
- **Must / explanation and source:** Verify both group-positive fractions0.6; do not use rounded2/3 internally. **Evidence:** E06,E10. **Main-note destination/cross-reference:** S38a,S38b.
- **Prefer:** equation block for algebra; simple diagram for a conditioning set. **Slides decides:** split a derivation if needed, maintaining suffix IDs and explicit conditions.
- **Acceptance:** quantities/conditioning events are defined, formulas agree with cited versions and E10 calculations, no theorem is broadened, and essential labels render at normal body treatment. Technical title and actual destination pages are reported.

### Tech S71a — Constraint violations become costs
- **Position/package/time:** target tech p.15, P7, optional study (0 core minutes).
- **Must / point and conditions:** For randomized Q, use empirical error plus lambdaᵀ(M muhat(Q)−chat), lambda≥0 and L1 bound B, and minimize over Q/maximize over lambda.
- **Must / exhibit:** One objective with symbols defined; no proof of generalization on this frame.
- **Must / explanation and source:** Finite empirical constraints, specified fairness criterion and cost-sensitive oracle assumptions; not an adversarial fairness classifier. **Evidence:** E07. **Main-note destination/cross-reference:** S40a.
- **Prefer:** equation block for algebra; simple diagram for a conditioning set. **Slides decides:** split a derivation if needed, maintaining suffix IDs and explicit conditions.
- **Acceptance:** quantities/conditioning events are defined, formulas agree with cited versions and E10 calculations, no theorem is broadened, and essential labels render at normal body treatment. Technical title and actual destination pages are reported.

### Tech S71b — Average play combines candidate decisions
- **Position/package/time:** target tech p.16, P7, optional study (0 core minutes).
- **Must / point and conditions:** Explain cost-sensitive best response, multiplier update and average-play output with saddle tolerance; connect F7 opposite/same-sign candidate gaps.
- **Must / exhibit:** Three-step game/loop; one expected-rate mixture equation, not raw algorithm pseudocode.
- **Must / explanation and source:** No per-round monotonicity or guarantee opposite gaps arise. Do not average scores when describing randomized classifier decisions. **Evidence:** E07,E10. **Main-note destination/cross-reference:** S40b,S75,S83.
- **Prefer:** equation block for algebra; simple diagram for a conditioning set. **Slides decides:** split a derivation if needed, maintaining suffix IDs and explicit conditions.
- **Acceptance:** quantities/conditioning events are defined, formulas agree with cited versions and E10 calculations, no theorem is broadened, and essential labels render at normal body treatment. Technical title and actual destination pages are reported.

### Tech S72 — Postprocessing chooses an attainable point
- **Position/package/time:** target tech p.17, P7, optional study (0 core minutes).
- **Must / point and conditions:** Derived binary predictor depends only on original decision and group; feasible polygon conv{(0,0),gamma(D),gamma(1−D),(1,1)}. Constrain common FPR/TPR and optimize specified expected loss.
- **Must / exhibit:** One attainable-region diagram with the four vertices and a shared point; score extension may mix two thresholds per group.
- **Must / explanation and source:** State group-at-decision/labeled-distribution assumptions; empirical estimates, legal acceptability and social objective remain separate. Main FICO utility is one historical objective. **Evidence:** E03. **Main-note destination/cross-reference:** S42,S43b.
- **Prefer:** equation block for algebra; simple diagram for a conditioning set. **Slides decides:** split a derivation if needed, maintaining suffix IDs and explicit conditions.
- **Acceptance:** quantities/conditioning events are defined, formulas agree with cited versions and E10 calculations, no theorem is broadened, and essential labels render at normal body treatment. Technical title and actual destination pages are reported.

### Tech S73 — Conditions travel with the comparison
- **Position/package/time:** target tech p.18, P7, optional study (0 core minutes).
- **Must / point and conditions:** One-line close: “A rate needs a denominator; a theorem needs its conditions.”
- **Must / exhibit:** Brief ending only; no second topic recap.
- **Must / explanation and source:** No additional claims or compulsory teaching minutes. **Evidence:** E03,E04. **Main-note destination/cross-reference:** none.
- **Prefer:** equation block for algebra; simple diagram for a conditioning set. **Slides decides:** split a derivation if needed, maintaining suffix IDs and explicit conditions.
- **Acceptance:** quantities/conditioning events are defined, formulas agree with cited versions and E10 calculations, no theorem is broadened, and essential labels render at normal body treatment. Technical title and actual destination pages are reported.

## Complete original main/note inventory and retirement/migration map

Baseline inventories below are from the exact commit, not moving main. Columns report **actual original heading strings** (including note numbering), pages and source slide/article starting lines. A heading-free closer is marked honestly. New target pages refer to Stage3, not a guarantee final pagination is unchanged. Every old main ID's paired note follows the same disposition unless specifically qualified. “Archive” means preserve existing originals; do not write a duplicate essay in active notes. Existing archive is immutable, not a place to overwrite originals with new drafts.

|Old page|ID|Actual main heading / line|Actual note heading / line|Disposition and proposed destination|
|---:|---|---|---|---|
|1|S01|Fairness / L30|1. Fairness / L34|Retain/rewrite at main+note p.1 in P1; use full specification above.|
|2|S02|Contents / L42|2. Contents / L45|Archive opening contents; motivation begins S74. No replacement agenda wall.|
|3|S03|Where Bias Enters / L74|3. Section 01 — Where Bias Enters / L55|Archive divider; substantive opening handled by S74/S08.|
|4|S74|Who Gets the Opportunity? / L82|4. Who Gets the Opportunity? / L65|Retain/rewrite at main+note p.2 in P1; use full specification above.|
|5|S51a|Occupation Prompts Can Reinforce Stereotypes / L119|5. Occupation Prompts Can Reinforce Stereotypes / L81|Archive Bianchi occupation-image case and associated prompts/results; not carried into active notes.|
|6|S78|Correlation Is Not a Fairness Verdict / L144|6. Correlation Is Not a Fairness Verdict / L106|Archive this separate correlation-versus-verdict frame; bounded no-causal-verdict qualifications remain S47b/S24/S89, without its images.|
|7|S04a|The Same Score Hid Greater Medical Need / L170|7. The Same Score Hid Greater Medical Need / L125|Retain/rewrite at main+note p.4 in P1; use full specification above.|
|8|S04b|Lower Spending Can Understate Need / L188|8. Lower Spending Can Understate Need / L152|Retain/rewrite at main+note p.5 in P1; use full specification above.|
|9|S05|Past Records Can Shape Decisions / L222|9. Past Records Can Shape Decisions / L177|Absorb historical-label caution into S08/S04b notes; archive its separate exposition.|
|10|S06|Three Places Bias Enters / L253|10. Three Places Bias Enters / L193|Retain/rewrite at main+note p.7 in P1; use full specification above.|
|11|S07|Who Is in a Face Benchmark? / L302|11. Who Is in a Face Benchmark? / L213|Absorb PPB task/population/label limitations into S47a/b notes; archive benchmark-composition chart.|
|12|S08|A Proxy Can Answer the Wrong Question / L336|12. A Proxy Can Answer the Wrong Question / L240|Retain/rewrite at main+note p.3 in P1; use full specification above.|
|13|S09|Missing Outcomes Can Reinforce Exclusion / L366|13. Missing Outcomes Can Reinforce Exclusion / L256|Absorb missing-outcome explanation into S12b and the completed pilot S94; archive separate feedback-loop claim.|
|14|S10|Dropping a Column Can Leave Information / L398|14. Dropping a Column Can Leave Information / L273|Retain/rewrite at main+note p.6 in P1; use full specification above.|
|15|S11|Measuring Fairness / L439|15. Section 02 — Measuring Fairness / L289|Archive divider; denominator sequence starts S12a.|
|16|S20a|First Choose Whom to Compare / L477|16. First Choose Whom to Compare / L299|Retain/rewrite at main+note p.8 in P1; use full specification above. Remove individual/counterfactual-fairness Going-further branch (E13).|
|17|S12a|Selected Means Loan Approved / L487|17. Selected Means Loan Approved / L325|Retain/rewrite at main+note p.11 in P2; use full specification above.|
|18|S12b|Denied Applicants Have Missing Outcomes / L497|18. Denied Applicants Have Missing Outcomes / L342|Retain/rewrite at main+note p.12 in P2; use full specification above.|
|19|S13a|Selection Counts All Applicants / L508|19. Selection Counts All Applicants / L361|Retain/rewrite at main+note p.13 in P2; use full specification above.|
|20|S13b|TPR Counts Would-Repay Applicants / L518|20. TPR Counts Would-Repay Applicants / L374|Retain/rewrite at main+note p.14 in P2; use full specification above.|
|21|S13c|FPR Counts Would-Not-Repay Applicants / L528|21. FPR Counts Would-Not-Repay Applicants / L388|Retain/rewrite at main+note p.15 in P2; use full specification above.|
|22|S13d|Precision Counts Approved Applicants / L538|22. Precision Counts Approved Applicants / L402|Retain/rewrite at main+note p.16 in P2; use full specification above.|
|23|S79|Four Rates, Four Questions / L548|23. Four Rates, Four Questions / L416|Move four-rate summary into optional S60 and S13d Details; no duplicate main summary table.|
|24|S14|Demographic Parity: Equal Approval Rates / L562|24. Demographic Parity: Equal Approval Rates / L439|Retain/rewrite at main+note p.17 in P2; use full specification above.|
|25|S15|Equal Opportunity: Equal Access for Repayers / L573|25. Equal Opportunity: Equal Access for Repayers / L460|Retain/rewrite at main+note p.18 in P2; use full specification above.|
|26|S16|Equalized Odds: Match Both Outcome Groups / L584|26. Equalized Odds: Match Both Outcome Groups / L481|Retain/rewrite at main+note p.19 in P2; use full specification above.|
|27|S80|Three Fairness Rules, Three Comparisons / L596|27. Three Fairness Rules, Three Comparisons / L502|Move comparison formulas into optional S61a; main criteria already have individual steps S14–S16.|
|28|S17a|Equalized Odds Uses One Shared Point / L610|28. Equalized Odds Uses One Shared Point / L521|Absorb common-point interpretation into S42; retire the earlier duplicate ROC panel.|
|29|S17b|Equal Opportunity Matches Height Only / L629|29. Equal Opportunity Matches Height Only / L541|Move TPR-only geometric interpretation into S15 Details/S72 optional note; archive separate plot.|
|30|S18|A Score of 0.7 Means Seven in Ten / L647|30. A Score of 0.7 Means Seven in Ten / L558|Retain/rewrite at main+note p.20 in P2; use full specification above.|
|31|S19a|Calibrated Groups Can Have Different Score Mixes / L659|31. Calibrated Groups Can Have Different Score Mixes / L578|Retain/rewrite at main+note p.21 in P2; use full specification above.|
|32|S19b|The Same Cutoff Selects Different Mixtures / L669|32. The Same Cutoff Selects Different Mixtures / L599|Retain/rewrite at main+note p.22 in P2; use full specification above.|
|33|S81|Precision Averages the Approved Mix / L679|33. Precision Averages the Approved Mix / L614|Retain/rewrite at main+note p.23 in P2; use full specification above.|
|34|S20b|Same Score vs Same Decision / L690|34. Same Score vs Same Decision / L636|Absorb score-versus-decision distinction into S81 and optional S61b/S64.|
|35|S21a|Equal Selection Can Require Different Score Cutoffs / L717|35. Equal Selection Can Require Different Score Cutoffs / L655|Archive FICO raw-cutoff comparison; keep general threshold role S42 and historical utility S43b.|
|36|S21b|Best Profit Subject to Equalized Odds / L737|36. Best Profit Subject to Equalized Odds / L676|Absorb specified-objective optimality into S42/S43b Details and optional S72; archive duplicate FICO cutoffs.|
|37|S22|COMPAS and Impossibility / L758|37. Section 03 — COMPAS and Impossibility / L697|Archive divider; historical audit starts S23a.|
|38|S23a|What COMPAS Scores Do / L779|38. What COMPAS Scores Do / L707|Retain/rewrite at main+note p.24 in P3; use full specification above.|
|39|S23b|The Audit Flags Scores 5–10 / L813|39. The Audit Flags Scores 5–10 / L726|Absorb score>4 audit rule into S23a/S24 notes; archive separate scale diagram.|
|40|S24|False-Positive Rates Differed by Group / L854|40. False-Positive Rates Differed by Group / L747|Retain/rewrite at main+note p.25 in P3; use full specification above.|
|41|S25|The FPR Gap Remains Even Without Priors / L882|41. The FPR Gap Remains Even Without Priors / L772|Archive prior-record subgroup analysis/figure/numbers; no active claim that adjustment identifies cause.|
|42|S26a|At the Same Decile, Outcomes Are Broadly Similar / L899|42. At the Same Decile, Outcomes Are Broadly Similar / L795|Retain/rewrite at main+note p.26 in P3; use full specification above.|
|43|S26b|At Cutoff 4, Precision Is Roughly Similar / L915|43. At Cutoff 4, Precision Is Roughly Similar / L816|Archive threshold-PPV source panel and approximate readings; F4/F5 teach the denominator distinction without another empirical chart.|
|44|S27|Different Questions, Different Denominators / L931|44. Different Questions, Different Denominators / L838|Absorb competing-denominator explanation into S24/S26a notes and S30; archive vendor rebuttal prose.|
|45|S28|Rearrest Is Not Offending / L966|45. Rearrest Is Not Offending / L861|Retain/rewrite at main+note p.27 in P3; use full specification above.|
|46|S29|Base Rate Means Recorded Rearrest Share / L999|46. Base Rate Means Recorded Rearrest Share / L875|Retain/rewrite at main+note p.28 in P3; use full specification above.|
|47|S30|The Rates Are Linked, Not Ranked / L1141|47. The Rates Are Linked, Not Ranked / L895|Retain/rewrite at main+note p.31 in P3; use full specification above.|
|48|S31|Score Balance Has Its Own Conditions / L1179|48. Score Balance Has Its Own Conditions / L921|Move exact score-balance theorem to optional S67a/b; approximate theorem and extra branch archived.|
|49|S32a|Recorded Positive Means Rearrest in This Example / L1212|49. Recorded Positive Means Rearrest in This Example / L942|Retain/rewrite at main+note p.29 in P3; use full specification above.|
|50|S32b|Unequal Base Rates Block the Three-Way Match / L1361|50. Unequal Base Rates Block the Three-Way Match / L959|Retain/rewrite at main+note p.30 in P3; use full specification above.|
|51|S82|Equal Base Rates Can Permit All Three / L1405|51. Equal Base Rates Can Permit All Three / L983|Retain/rewrite at main+note p.32 in P3; use full specification above.|
|52|S33|The Score Mix Explains This Example / L1454|52. The Score Mix Explains This Example / L1005|Absorb bucket-mixture explanation into S32a/b Details and optional S68a/b.|
|53|S34|Choose the Harm Before the Rate / L1484|53. Choose the Harm Before the Rate / L1023|Retain/rewrite at main+note p.33 in P3; use full specification above.|
|54|S35|Mitigation / L1522|54. Section 04 — Mitigation / L1037|Archive divider; mitigation begins S36.|
|55|S36|Change Data, Training, or Decisions / L1550|55. Change Data, Training, or Decisions / L1047|Retain/rewrite at main+note p.34 in P4; use full specification above. Remove adversarial-debiasing Going-further branch (E13).|
|56|S37|Reweighing Changes Influence, Not Labels / L1583|56. Reweighing Changes Influence, Not Labels / L1067|Retain/rewrite at main+note p.35 in P4; use full specification above.|
|57|S38|Weights Balance the Training Table / L1645|57. Weights Balance the Training Table / L1090|Split into S38a observed label counts then S38b weighted mass; both get paired notes.|
|58|S39a|Reweighing Moves Data Parity Difference Toward 0 / L1692|58. Reweighing Moves Data Parity Difference Toward 0 / L1116|Archive AIF360 transformed-data SPD panel and claims; not repackaged as held-out classifier results.|
|59|S39b|Disparate Impact of the Same Data Moves Toward 1 / L1711|59. Disparate Impact of the Same Data Moves Toward 1 / L1134|Archive AIF360 transformed-data disparate-impact panel and claims.|
|60|S40a|Reductions Refits the Decision Model / L1737|60. Reductions Refits the Decision Model / L1156|Retain/rewrite at main+note p.38 in P4; use full specification above.|
|61|S40b|Violations Change the Next Training Costs / L1772|61. Violations Change the Next Training Costs / L1182|Retain/rewrite at main+note p.39 in P4; use full specification above.|
|62|S75|A Mixture Works Only With Suitable Candidates / L1802|62. A Mixture Works Only With Suitable Candidates / L1207|Retain/rewrite at main+note p.40 in P4; use full specification above.|
|63|S83|Same-Direction Gaps Cannot Cancel / L1855|63. Same-Direction Gaps Cannot Cancel / L1230|Retain/rewrite at main+note p.41 in P4; use full specification above.|
|64|S84|How the Reduction Curves Were Measured / L1898|64. How the Reduction Curves Were Measured / L1252|Archive empirical reduction-curve protocol with the excluded curves; retain method assumptions in S40a/b.|
|65|S41a|Adult: Lower Disparity for a Small Error Increase / L1936|65. Adult: Lower Disparity for a Small Error Increase / L1274|Archive Adult measured reduction curve and statistics, not silently a result of F7.|
|66|S41b|COMPAS: A Flatter Curve With a Wider Band / L1957|66. COMPAS: A Flatter Curve With a Wider Band / L1298|Archive COMPAS measured reduction curve and uncertainty, not silently a result of F7.|
|67|S42|Thresholds Change Decisions Without Retraining Scores / L1978|67. Thresholds Change Decisions Without Retraining Scores / L1320|Retain/rewrite at main+note p.42 in P4; use full specification above.|
|68|S43a|Constraints Can Cost Modeled Lender Profit / L1996|68. Constraints Can Cost Modeled Lender Profit / L1341|Absorb same-objective optimum explanation into S43b notes/S72; archive separate profit-curve panel.|
|69|S43b|One FICO Setting Gives Different Profit Costs / L2016|69. One FICO Setting Gives Different Profit Costs / L1364|Retain/rewrite at main+note p.43 in P4; use full specification above.|
|70|S76|Nine Alternatives, Not Nine Steps / L2046|70. Nine Alternatives, Not Nine Steps / L1384|Archive nine-method catalogue; active S36 explicitly distinguishes three intervention objects only.|
|71|S44a|Before Each Method's Intervention, Disparate Impact Is Well Below 1 / L2075|71. Before Each Method's Intervention, Disparate Impact Is Well Below 1 / L1406|Archive AIF360 before-method disparate-impact panel and metrics.|
|72|S44b|After Nine Separately Evaluated Methods / L2093|72. After Nine Separately Evaluated Methods / L1428|Archive AIF360 nine separate after-method evaluations; do not imply a sequential pipeline.|
|73|S45|Fairer Predictions Do Not Validate the Label / L2112|73. Fairer Predictions Do Not Validate the Label / L1448|Retain/rewrite at main+note p.44 in P4; use full specification above.|
|74|S46|Beyond Classifiers / L2138|74. Section 05 — Beyond Classifiers / L1478|Archive divider; recent paired-decision study is motivated directly at S85.|
|75|S47|Darker-Skinned Women Saw the Highest Error Rates / L2160|75. Darker-Skinned Women Saw the Highest Error Rates / L1488|Split into S47a aggregate and S47b intersectional result for ONE vendor; other-vendor numbers and Amazon hiring note branch archived. All active historical numbers limited to Microsoft Table4; no Amazon hiring essay.|
|76|S48|Errors Fell on the Re-Audited Systems / L2170|76. Errors Fell on the Re-Audited Systems / L1510|Archive follow-up re-audit, vendors and causal-sounding audit narrative; no active claim that public naming caused change.|
|77|S49a|Missing Evidence: “Unknown” Is Correct / L2189|77. Missing Evidence: “Unknown” Is Correct / L1530|Archive BBQ ambiguous example; no active copied religion/stereotype scenario.|
|78|S49b|Added Evidence Identifies the Answer / L2210|78. Added Evidence Identifies the Answer / L1551|Archive BBQ disambiguated example plus Tamkin/Eloundou first-person-fairness note-only branch.|
|79|S50a|Bias Scores Depend on the Available Evidence / L2230|79. Bias Scores Depend on the Available Evidence / L1577|Archive BBQ bias-score definitions as outside the selected decision-metric arc.|
|80|S50b|Bias Scores Were Higher When Context Was Insufficient / L2264|80. Bias Scores Were Higher When Context Was Insufficient / L1603|Archive BBQ historical model score panel and numbers.|
|81|S51b|CLIP Matched 99% of Developer Images to White / L2274|81. CLIP Matched 99% of Developer Images to White / L1626|Archive CLIP/Stable-Diffusion developer-image comparison plus Gemini note-only branch.|
|82|S52|An Audit Requirement Is Not a Fairness Verdict / L2302|82. An Audit Requirement Is Not a Fairness Verdict / L1651|Archive NYC and all other law/governance snapshots, calculations and links; no current-law assurance.|
|83|S53|Synthesis / L2321|83. Section 06 — Synthesis / L1684|Archive synthesis divider; S54a returns directly to a specific target repair.|
|84|S54a|Choose Need, Not Merely Spending / L2329|84. Choose Need, Not Merely Spending / L1694|Retain/rewrite at main+note p.51 in P6; use full specification above.|
|85|S54b|Ask What the Fix Can Change / L2368|85. Ask What the Fix Can Change / L1717|Retain/rewrite at main+note p.52 in P6; use full specification above.|
|86|S55|Name the Decision, Denominator, and Tradeoff / L2384|86. Name the Decision, Denominator, and Tradeoff / L1734|Absorb useful decision/denominator/tradeoff language into the completed S91–S95 case and sole S56 ending; no duplicate recap.|
|87|S56|[no h2; visible closer: Which rate? Name the criterion, its denominator, and who bears the error.] / L2398|87. Which rate? / L1749|Retain/rewrite at main+note p.58 in P6; use full specification above.|

### New IDs and positions

|ID|Position|Reason / preservation rule|
|---|---|---|
|S47a|p.9, P1|Existing parent ID split; preserve both paired note articles and original archive.|
|S47b|p.10, P1|Existing parent ID split; preserve both paired note articles and original archive.|
|S38a|p.36, P4|Existing parent ID split; preserve both paired note articles and original archive.|
|S38b|p.37, P4|Existing parent ID split; preserve both paired note articles and original archive.|
|S85|p.45, P5|New after highest existing numeric ID84; never renumber original main/note/tech.|
|S86|p.46, P5|New after highest existing numeric ID84; never renumber original main/note/tech.|
|S87|p.47, P5|New after highest existing numeric ID84; never renumber original main/note/tech.|
|S88|p.48, P5|New after highest existing numeric ID84; never renumber original main/note/tech.|
|S89|p.49, P5|New after highest existing numeric ID84; never renumber original main/note/tech.|
|S90|p.50, P5|New after highest existing numeric ID84; never renumber original main/note/tech.|
|S91|p.53, P6|New after highest existing numeric ID84; never renumber original main/note/tech.|
|S92|p.54, P6|New after highest existing numeric ID84; never renumber original main/note/tech.|
|S93|p.55, P6|New after highest existing numeric ID84; never renumber original main/note/tech.|
|S94|p.56, P6|New after highest existing numeric ID84; never renumber original main/note/tech.|
|S95|p.57, P6|New after highest existing numeric ID84; never renumber original main/note/tech.|

### Complete original tech inventory and disposition

|Old tech page|ID|Actual original heading / source line|Disposition|
|---:|---|---|---|
|1|S57|Fairness:The Math / L30|Retain/rewrite, tech p.1 under P7 full spec.|
|2|S58|When to Use This / L42|Retain/rewrite, tech p.2 under P7 full spec.|
|3|S59|Criteria / L56|Archive criteria divider; S58 motivates a numerator/denominator problem instead.|
|4|S60|Four Rates, Four Denominators / L64|Retain/rewrite, tech p.3 under P7 full spec.|
|5|S61a|Four Criteria on the Decision / L78|Retain/rewrite, tech p.4 under P7 full spec.|
|6|S61b|Calibration: A Condition on the Score / L90|Retain/rewrite, tech p.5 under P7 full spec.|
|7|S62|Individual Fairness Needs a Task Metric / L104|Archive individual-fairness metric branch; remove active main-note pointer from S20a.|
|8|S63|Counterfactual Fairness Needs a Causal Model / L119|Archive causal counterfactual-fairness branch; do not conflate with FairStress prompt mirroring.|
|9|S64|Calibration Averages Over Selected Scores / L133|Retain/rewrite, tech p.6 under P7 full spec.|
|10|S65|Impossibility / L148|Archive impossibility divider; exact identity starts S66a.|
|11|S66a|Chouldechova's Identity / L156|Retain/rewrite, tech p.7 under P7 full spec.|
|12|S66b|Equal PPV, FNR and FPR Force Equal Base Rates / L167|Retain/rewrite, tech p.8 under P7 full spec.|
|13|S67a|Calibration Plus Balance Forces Exceptional Cases / L178|Retain/rewrite, tech p.9 under P7 full spec.|
|14|S67b|Proof Sketch: Common Class Means / L192|Retain/rewrite, tech p.10 under P7 full spec.|
|15|S68a|The Calibrated Example: Equal PPV / L207|Retain/rewrite, tech p.11 under P7 full spec.|
|16|S68b|The Calibrated Example: Unequal Error Rates / L220|Retain/rewrite, tech p.12 under P7 full spec.|
|17|S69|Mitigation / L232|Archive mitigation divider; support condition starts S70a.|
|18|S70a|Reweighing Needs Cell Support / L240|Retain/rewrite, tech p.13 under P7 full spec.|
|19|S70b|Reweighing Example: 60% Positive in Both Groups / L252|Retain/rewrite, tech p.14 under P7 full spec.|
|20|S71a|Reductions: Constraints as a Saddle Point / L266|Retain/rewrite, tech p.15 under P7 full spec.|
|21|S71b|Reductions Uses a Cost-Sensitive Oracle / L279|Retain/rewrite, tech p.16 under P7 full spec.|
|22|S72|Postprocessing Uses an Attainable Region / L293|Retain/rewrite, tech p.17 under P7 full spec.|
|23|S73|[no h2; visible closer: Compared to whom? Name the comparison and its assumptions.] / L307|Retain/rewrite, tech p.18 under P7 full spec.|

### Companion preservation and cleanup

All six historical files remain unchanged: `courses/trustworthy-ai/backup-fairness-defs.html`, `backup-fairness-defs-note.html`, `backup-fairness-defstech.html`, `backup-fairness-mitigation.html`, `backup-fairness-mitigation-note.html`, `backup-fairness-mitigationtech.html`. Their headers already say archival; paired notes explicitly explain older Lecture13/14 numbering. Do not “repair” them to impersonate the refreshed lecture. Current root/leaf lookup may retain a clearly historical link; parent owns it. All assets under the old `figs/lec12-visual-motivation/`, `figs/lec12-plot-interpretation/` and shared `figs/` remain untouched.

In active notes, remove all unselected E13 branches and obsolete page pointers: Dwork/Kusner atS20a, Zhang atS36, Amazon atS47/S48, Tamkin/Eloundou atS49b, Gemini atS51b, current-law snapshots atS52. Reuse only independently verified selected claims. Every original's retirement is explicit above; a removed study is not being called false. Preserve original course files in `backup/2026-12-27-trustworthy-ai/` unchanged.

## Numerical inputs, checks and source reproduction contract

**Published input file:** `courses/trustworthy-ai/figs/lec12-refresh/published-data.json` stores source/version/page, field units and exactly:
- Microsoft2017: overall6.3; darker-female20.8; darker-male6.0; lighter-female1.7; lighter-male0.0, percent error, PPB, Table4.
- FICO modeled relative profit: single-threshold99.3; equal-opportunity92.8; equalized-odds80.2; demographic-parity69.8, percent of unconstrained maximum at82%break-even non-default.
- FairStress Type1 conditional mean RobustnessGap: implied6.9; explicit9.3, **percentage points**,15models,19shared domains, Table17, no displayed uncertainty, source-PDF hash inE09; source metadata must carry E14 scoring, eligibility, exclusions and refusal treatment.
- Care-selection share: observed17.7, simulated46.5, percent Black among auto-identified at97th percentile, not fraction of all Black patients.

**Illustrative input file:** `.../fixtures.json` contains all E10 F1–F8 and E11 matrices/outcomes exactly. Use rational fractions internally, explicit population/context IDs and numerator/denominator labels. No random generation needed. Main and tech reuse these values, not separately typed inconsistent examples. Coded M/R inF8 are arbitrary sides, not claims about real demographic groups.

**Required independent invariants:**
1. F1 totals10each, selected4each, TPR1/2each, FPR1/4vs3/8, PPV3/4vs1/4; F2 totals20each and is a NEW population.
2. F3 calibration7/10; F4 totals40each, calibrated bins, selected30each, positive24vs21 and PPV0.8vs0.7; distinguish these from F5 totals60each.
3. F5 p0.5/0.25, PPV0.8both, FPR1/5vs1/45, FNR1/5vs11/15. Substitute both groups into the identity. CopyingAtoB demonstrates possible parity at equal base rates; it is not a guarantee.
4. F6 weights preserve total mass100, positive mass60 and group mass50; weightedpositive share0.6both. Zero-required-cell input must reject rather than divide by zero or silently fill it.
5. F7 equal-weight candidate decisions give0.5/0.5 in expectation; same-sign gap interval excludes0. Do not claim exact finite allocation or trained candidate quality.
6. F8 eligible pairs40perdirection, all pressured outputs stipulated candidate-resolved, flip8/40−4/40=0.10=10pp. Empty eligible cohort yields undefined, not0; never count these as40people.
7. E11 baseline40seats/28would-pass selected; Alpha40/30/gap0; Beta40/36/gap0.2. Each preserves N50, positive30/20 and negative20/30. OnlyAlpha meets invented gap≤0.10. Pilot is a new cohort:20selectedeach, completions17/11, unselected outcomes unknown, so pilotTPRunidentified.
8. Published bar heights equal JSON values and carry correct units/source qualifiers; zero-origin bars, no made-up confidence intervals. Nonzero source plot ranges remain as published and visible. Deterministic generator produces exactly its authorized outputs; inspect SVG labels, rendered crops and alt text in addition to numerical assertions.

**Regeneration:** `.../generate.py` reads the two declared JSONs and generates only the five published-data SVGs named in Stage2 (gender-overall,gender-subgroups,fico-profit,fairstress-gap,care-simulation); no training, model calls, attack code or network downloads in the generator. A crop manifest in `.../SOURCES.md` records exact source URLs/version/hash, PDF pages/panel selection, source treatment, command and final output hashes for all four PNGs. Source PDFs stay executor scratch; do not add them to tracked assets. Citation lines disclose cropping/redrawing. Static fixture diagrams can be built directly in the teaching files; their numbers/labels must pass the local checker and visual review.

## Packages, exact allowlist and merge ownership

**One child branch/worktree** named after this job starts at the exact baseline. If an unexpected existing branch/head is found, report it rather than resetting. Package parallelism uses isolated patches/worktrees and one child integrator; no simultaneous workers editing a shared working file. The same main/note paths are logically partitioned by the ID sets below, not an invitation for overlapping writes. The child integrator alone merges sections, navigation, counts and note numbering. No worker edits another package's IDs.

|Package|Owned content|Allowed files/sections|Dependencies|
|---|---|---|---|
|P1|S01, S74, S08, S04a, S04b, S10, S06, S20a, S47a, S47b|Main and paired note articles for ONLY these IDs in the two teaching files; no asset writes. Retirements assigned by adjacent argument block in map, integrator applies deletions once.|P8 supplies fixed E10/E11/schema/crops; read prior block context, never rewrite it.|
|P2|S12a, S12b, S13a, S13b, S13c, S13d, S14, S15, S16, S18, S19a, S19b, S81|Main and paired note articles for ONLY these IDs in the two teaching files; no asset writes. Retirements assigned by adjacent argument block in map, integrator applies deletions once.|P8 supplies fixed E10/E11/schema/crops; read prior block context, never rewrite it.|
|P3|S23a, S24, S26a, S28, S29, S32a, S32b, S30, S82, S34|Main and paired note articles for ONLY these IDs in the two teaching files; no asset writes. Retirements assigned by adjacent argument block in map, integrator applies deletions once.|P8 supplies fixed E10/E11/schema/crops; read prior block context, never rewrite it.|
|P4|S36, S37, S38a, S38b, S40a, S40b, S75, S83, S42, S43b, S45|Main and paired note articles for ONLY these IDs in the two teaching files; no asset writes. Retirements assigned by adjacent argument block in map, integrator applies deletions once.|P8 supplies fixed E10/E11/schema/crops; read prior block context, never rewrite it.|
|P5|S85, S86, S87, S88, S89, S90|Main and paired note articles for ONLY these IDs in the two teaching files; no asset writes. Retirements assigned by adjacent argument block in map, integrator applies deletions once.|P8 supplies fixed E10/E11/schema/crops; read prior block context, never rewrite it.|
|P6|S54a, S54b, S91, S92, S93, S94, S95, S56|Main and paired note articles for ONLY these IDs in the two teaching files; no asset writes. Retirements assigned by adjacent argument block in map, integrator applies deletions once.|P8 supplies fixed E10/E11/schema/crops; read prior block context, never rewrite it.|
|P7|All18 retained tech IDs listed above, plus retire techS59/S62/S63/S65/S69.|`courses/trustworthy-ai/lec12tech.html` only; no main/note/asset writes. Submit proposed main-note math explanations to their owner/integrator.|Frozen E03–E11 and final main-ID map.|
|P8|Lecture-local assets/checks; one integrator for scaffolding, numbering, deletions, reference repair and final files.|Only exact paths below, teaching-file scaffolding outside package-owned bodies, and this child's announced tracked record.|Create inputs before P1–P7; merge after packages; never rewrite content silently.|

**Exact additional path allowlist (no wildcard authorization):**
- `courses/trustworthy-ai/figs/lec12-refresh/SOURCES.md`
- `courses/trustworthy-ai/figs/lec12-refresh/published-data.json`
- `courses/trustworthy-ai/figs/lec12-refresh/fixtures.json`
- `courses/trustworthy-ai/figs/lec12-refresh/generate.py`
- `courses/trustworthy-ai/figs/lec12-refresh/obermeyer-fig1a.png`
- `courses/trustworthy-ai/figs/lec12-refresh/compas-fpr.png`
- `courses/trustworthy-ai/figs/lec12-refresh/compas-decile.png`
- `courses/trustworthy-ai/figs/lec12-refresh/hardt-eo-region.png`
- `courses/trustworthy-ai/figs/lec12-refresh/gender-overall.svg`
- `courses/trustworthy-ai/figs/lec12-refresh/gender-subgroups.svg`
- `courses/trustworthy-ai/figs/lec12-refresh/fico-profit.svg`
- `courses/trustworthy-ai/figs/lec12-refresh/fairstress-gap.svg`
- `courses/trustworthy-ai/figs/lec12-refresh/care-simulation.svg`
- `courses/trustworthy-ai/checks/check-lec12-refresh.py`

Existing shared assets can be read/reused unchanged, but no mutation/deletion. An unlisted new output/path requires owner amendment before writing. No `reference/`, shared scripts, root/leaf OUTLINE, sibling, original archive or historical-companion edits. No extra application. Record copying is only this child's **announced** plans/reviews and refreshed living job/requests/evidence into `log/2026-12-27-trustworthy-ai-lec12-fairness/`; no reviewer `_audit/`, lane metadata or parent/sibling files. Parent administrative checkpoint remains separately held.

## Parent-only shared-surface handoff

Do not edit shared surfaces in this child. Work report supplies complete proposed root/leaf replacements, actual final counts, stableIDs/pages, block/frame times, slide-start line anchors, note-layer summary, tech map and semantic reference destinations. Root applies after verified child closeout under a separate integration order. No guessed future sibling page numbers.

**Proposed root/course-table row (replace with actual final count if splits occur):**
> Lecture12, `lec12-fairness.html`: Fairness objectives, comparison populations, four denominators, calibrated-score/decision distinctions, qualified tradeoffs and what mitigation can change; a bounded2026paired-decision audit and a completed fictional workplace allocation. Mixed-background graduate working students; concept-first;80minutes;58main/58paired notes/18optionaltech. Motivation-first and one brief ending. Historical fairness companions stay optional archival.

**Complete proposed leaf section replacement text (parent fills final line anchors, never baseline lines):**
> ## lec12-fairness.html
>
> **Topic/audience:** Fairness as an engineering choice about goals, populations, denominators and tradeoffs. Mixed-background graduate working students, concept-first English,80minutes; no compulsory activities. Title leads directly to motivation. Formal derivations remain optional in `lec12tech.html`.
>
> **Argument:** A good prediction does not validate its label or allocation goal. Choose the comparison and denominator, state precise incompatibility conditions, identify what a mitigation changes, and distinguish an audit result from a broad fairness verdict.
>
> **Sections/counts:**58main frames/58paired notes/80minutes,18optionaltech. Use the following final-verified block map; populate actual slide-start line anchors from the reviewed implementation rather than copying old ones.

> - Goal, proxy and comparison population: target pp.1–10, 11.5minutes, S01–S47b; actual start-line anchor supplied in child work report.
> - Four denominators and calibrated scores: target pp.11–23, 18.5minutes, S12a–S81; actual start-line anchor supplied in child work report.
> - Historical audit and exact tradeoff: target pp.24–33, 15minutes, S23a–S34; actual start-line anchor supplied in child work report.
> - What mitigation can change: target pp.34–44, 15minutes, S36–S45; actual start-line anchor supplied in child work report.
> - A bounded 2026 paired-decision audit: target pp.45–50, 8.5minutes, S85–S90; actual start-line anchor supplied in child work report.
> - Target repair and completed workplace decision: target pp.51–58, 11.5minutes, S54a–S56; actual start-line anchor supplied in child work report.
>
> **Key sources and scope:** Obermeyer et al., Science2019, Figure1A and counterfactual selection-share simulation; Hardt et al., NeurIPS2016 v1, criteria/attainable-region schematic and one FICO modeled-utility setting; Chouldechova2017 v1, historical COMPAS panels and conditional-rate identity; Kleinberg et al., ITCS2017 v2 exact score-balance theorem optional; Kamiran/Calders2012 reweighing; Agarwal et al., ICML2018 reductions; GenderShades2018 Microsoft Table4 intersectional errors, assessed2017; FairStress2026 technical report, Table17 conditional mean flip gap, source hash/version documented. No retained present-tense legal snapshot or current-vendor ranking.
>
> **Figures:** four exact source-panel crops and five deterministic table/text-derived bar figures under `figs/lec12-refresh/`; sources/commands/hashes in `SOURCES.md`. Synthetic finite populations and complete workplace case are explicitly illustrative; numerical inputs/checks are lecture-local. Old figure directories remain unchanged for archives.
>
> **Notes:** one article per actual main ID, actual title parity, frame/cumulative times, Message→Explanation→Details/source links. Missing outcomes, denominator conditions, model/date/population scope and no-causal/no-universal-verdict limits are carried through every layer. Unselected historical note-only branches are retired from active notes.
>
> **Tech:**18optional frames, stable IDsS57,S58,S60,S61a,S61b,S64,S66a,S66b,S67a,S67b,S68a,S68b,S70a,S70b,S71a,S71b,S72,S73. Retire dividersS59/S65/S69 and individual/counterfactual branchesS62/S63; existing suffix IDs preserved. No ID-only commit. Formal rates/calibration, identity, score-balance theorem, worked counts and three mitigation objects remain optional.
>
> **Migration:** mainS47→S47a/b andS38→S38a/b; newS85–S95; all other oldIDs retained or explicitly retired in job map. Every excluded original remains in the immutable course archive and exact baseline. The six historical fairness backup main/note/tech files remain optional archival with old lecture numbering explicitly historical.

**External semantic destinations to report:** fairness-specific calibration S18/S81; four denominators S13a–d; objective/proxy mismatch S08/S04a/b; qualified rate tradeoff S30; label limits S28/S45; conditional robustness-audit scope S85–S90; complete allocation decision S91–S95. Main references to L06/L07/L08/L14 use topic names until parent binds their final reviewed IDs. Historical backup Lecture13/14 labels are not active cross-course references. Parent updates root summaries, leaf counts, shared navigation and any incoming references exactly once after integration.

## Acceptance and work handoff

Return exact branch/content commit/pushed head, no-ID-only-needed confirmation, full oldID→actualpage/split/retirement map, actual headings,58/58/18 targets versus actual counts,80-minute frame/block sums, protected-path diff, source crop commands/hashes, regeneration inputs/output checks and all deviations/unsourced findings. Do not silently expand source scope or swap current source versions.

Render **every** main/tech frame and inspect every note layer at desktop and430px; verify essential original plot labels/keys at the final presentation render, including SVG primary labels. No scoped type/rhythm compression. Check actual headings, not comments; equations render correctly; plot keys define axes/units/direction/denominator. Lint is not visual approval. Independently inspect source/fixture support beyond generator self-checks.

Owner review is against the exact named commit, maximum3rounds, then escalate unresolved blockers; no teaching completion is inferred from this draft. Root alone sets lifecycle state, releases pointers, reports to Albert and opens the coordinated final coursePR. No childPR, mainpush, forcepush, destructive branch action or merge. C24 is not a named-PR merge order. Genuine service exhaustion gets a factual checkpoint/reset if reported; no quota or reset has been invented here.

## Owner verification, shared-record completion and release
- Owner verified58 unique main IDs/80.0 minutes and18optional tech specifications; read the argument, all substantive main/tech requirements, selected primary figures/tables and peer checks of87/87/23baseline migration. Source values and hypothetical arithmetic remain distinct. E14 closes the FairStress measurement qualification, and Tech S67b now names its real note/tech destinations. S10 does not imply a race-removal intervention experiment.
- Additional complete parent-only leaf index replacement: `12 | lec12-fairness.html | Fairness: goals, denominators, tradeoffs and evidence for allocation | refreshed2026-12-27;58main/58pairednotes,80minutes,18optionaltech; mixed-background graduate working students; concept-first; motivation-first and one brief ending.`
- Complete parent-only technical-index replacement: `lec12tech.html | Fairness | Supported conditional rates, calibration versus selected precision, conditional-rate identity, distinct score-balance theorem, reweighing support, constrained mixtures and postprocessing | refreshed2026-12-27;18optionalframes; no new ID-only commit; zero core minutes.`
- Replace the former active L12 figure/catalogue/90-minute and audience descriptions with the selected four-crop/five-bar inventory and new section above. Do not leave Bianchi/CLIP, legal snapshots, BBQ, AIF360 or retired note-only studies described as active current coverage. Historical figure files and six archival companions remain unchanged. Parent merges only this L12 clause into the root course summary; it does not assert sibling completion.
- slides may now implement the isolated branch/worktree from f781750. Preserve existing main/note/tech IDs; report actual source keys, conditional denominators, timings, exact scope and work-r1 head for review. No teaching result or parent integration is approved by this plan.
