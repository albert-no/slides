# Lecture06 refresh — full work order plan-v1

**Status:** owner-verified full work order. All four stages are recorded. C24 waives the routine Albert outline wait; the plan pointer authorizes implementation from the exact baseline below. Exact-commit review remains required; no teaching completion is claimed.

- **Job/branch:** `2026-12-27-trustworthy-ai-lec06-hallucination`.
- **Baseline:** `f781750171f2b76f57b30e35db03f61e558236ec`; inspected through exact `git show`, never moving main.
- **Teaching paths:** `courses/trustworthy-ai/lec06-hallucination.html`, paired `lec06-hallucination-note.html`, `lec06tech.html`.
- **Rules read:** exact-baseline PIPELINE/PLANNER_BRIEF; DESIGN_SYSTEM §§1,2,4,5,6,8,9,10; target leaf OUTLINE and concept-first exemplar. Parent plan-v9 controls isolated child/shared-surface work. L03–L05 first-review pitfalls checked: actual heading parity, essential label/key scale, correct statistical scope and every note layer.
- **ID gate:** main/note S01–S75 exist. Before content, executor makes an ID-only commit assigning tech baseline pages1–20 **S76–S95** in order, no other change; report its SHA. Main additions reserve S96–S105, with S102a/b. Do not collide with tech or renumber an existing ID.

## Stage1 — audience, objectives and boundaries

Mixed-background graduate working students, including nontechnical students; concept-first English engineering lecture, **80 minutes**. Start with a fictional workplace answer and a real historical verification failure; do not start with a contents/divider wall. Main remains a teachable sequence of observations and decisions, not a topic catalogue.

By the end, students can (1) distinguish factual truth, source faithfulness and confidence; (2) read a calibration plot and name its audit population; (3) explain what a conformal set does and does not guarantee; (4) trace a generated claim through source/evaluator dependencies; (5) make a bounded answer/defer/review decision using a complete record.

**Argument:** fluency is not evidence. Reliability improves when the system measures the right event, retains uncertainty and changes the action when support is inadequate. Calibration, set coverage, retrieval and claim checking answer different questions; none alone certifies an open-ended answer.

**Cutoff:**2026-12-27, bounded primary-source survey E02–E17. Historical results carry their dates. The 2026case is one explicitly limited preprint pair, not a frontier ranking. Exclude operational attacks, real private data, protected music, medical/legal recommendations, cryptanalytic/hardness research and forced-error complexity arguments. Retire repeated legal/model/benchmark catalogues rather than preserve them as hidden active essays. Originals remain in `backup/2026-12-27-trustworthy-ai/` and exact baseline; never mutate that archive.

**Continuity decisions:** recall learned parameters/held-out evaluation in one sentence at S13/S24; adapt the existing evidence-check idea to this fictional policy task. Do not reteach privacy, membership inference or memorization. L07 owns preference/reward/sycophancy, L09 training poisoning and L13 untrusted-instruction injection: mention boundaries only in notes. Conformal notation and label universe are defined locally, not by cross-deck page pointers. No new interactive page or compulsory activity; lecturer-led examples fit the clock.

## Stage2 — evidence and selected exhibits

`evidence.md` E02–E17 is the append-only claim register. Every retained teaching claim must trace to those sources or be explicitly fictional. The old deck and this plan are not evidence. Source pixels/data selected below were read and viewed in reviewer scratch; exact PDFs, text and full-page inspection images live only in `_audit/`, which is **not copied to tracked logs**.

| Exhibit | Exact selection and intended reading | Executor output |
|---|---|---|
|V01|E04 GPT-5 card Table8, printedp13/PDFp14, only gpt-5-thinking-mini/o4-mini; correct/wrong/defer22/26/52 and24/75/1. Two full100%bars; not Figure3.|`simpleqa.svg`, inputs `simpleqa.json`|
|V02|E05 Guo Figure1 PDFp1, bottom two reliability panels only. Preserve blue outputs, hatchedpinkgap, diagonal, Error44.9/30.6%; identify LeNet5-layer / ResNet110-layer and CIFAR-100 in the external key. Histograms omitted; do not include them solely to keep headings located above them.|`guo-fig1-bottom.png`|
|V03|E07 Farquhar Figure1a, printedp626/PDFp2 only. Meaning clustering, not biography panel1b.|`semantic-fig1a.png`|
|V04|E08 Lewis Figure1 PDFp2 central query→retriever/index→generator mechanism. Crop examples away only if the complete mechanism/arrows remain; original figure, external key, no repaint.|`rag-fig1-core.png`|
|V05|E09 FActScore Figure1 PDFp1 complete top ChatGPT example including6/9=66.7%; lower StableLM omitted.|`factscore-fig1-top.png`|
|V06a/b|E10 SciFactCheckv2 Table2 PDFp6, Llama-3.1-8B-Instruct/OpenScholar-8B pair, OFS survey-source gamma-penalized precision (gamma10) and VeriScore past-year web F1@K (K19) separate (E17). Zero-origin bars, reported averages only; spread omitted (E16); not a whole-model leaderboard.|`scifact-ofs.svg`, `scifact-veriscore.svg`, inputs `scifact-pair.json`|

**Figure acceptance:** use the source figure when selected; do not replace it with an invented familiar-looking drawing. Preserve aspect ratio and context. Crop/split rather than shrink; indispensable external keys and original diagram/chart primary labels use ordinary body treatment at rendered size. Repainted source labels are not allowed. External keys must make decisive metric, denominator, colors/markers and direction readable. Source treatment and exact panel go in the citation. V06 data bars are allowed because the original is a table, not an existing matching graph. No secondary series added for decoration.

**Numerical invariants:** E11two bins/counts/ECE, E12rank/quantile/set/group mixture, E13policy/version/count partitions and E14utility are authoritative inputs. `fixtures.json` records them as illustrative. Checks must verify totals, units, definitions and the mathematical conditions, not only raster existence. Generated figures are deterministic and reproduce byte-for-byte. The checker independently verifies numeric invariants instead of trusting generator output.

## Stage3 — title sequence and time budget

Target53 main frames; splits for readability are permitted and reported, never shrink to meet a count. One ending only. Optional15-frame tech is outside the80-minute clock. Timing below includes explanation/pauses and the completed decision example, not additional exercises.

|Block/package|Target pages|Minutes|Purpose|
|---|---|---:|---|
|P1|1–12|17|Why fluent output needs verification|
|P2|13–24|19.5|Confidence, abstention and cost|
|P3|25–34|16.5|What set coverage guarantees|
|P4|35–44|14|Evidence and claim checking|
|P5|45–48|5|A bounded 2026 measurement case|
|P6|49–53|8|A completed deployment decision|
|**Total**|**1–53**|**80**|One evidence-to-action argument|

|Page|Stable ID|Proposed actual heading|Minutes|Package|
|---:|---|---|---:|---|
|1|S01|Reliable answers need evidence|0.5|P1|
|2|S03|A fluent answer can mislead|1.5|P1|
|3|S04|Check claims, not polish|1.5|P1|
|4|S09|Truth and faithfulness differ|1.5|P1|
|5|S06|Unchecked citations reached court|2.5|P1|
|6|S11|Verification needs an owner|1|P1|
|7|S13|Prediction is not verification|1.5|P1|
|8|S14|Evidence can be unavailable|1|P1|
|9|S18|Scores can reward guessing|1.5|P1|
|10|S19|A safer rubric changes incentives|1.5|P1|
|11|S20|Similar accuracy can hide errors|2|P1|
|12|S21|An unknown needs a route|1|P1|
|13|S24|Confidence names an event|1.5|P2|
|14|S25|Calibration is a frequency claim|2|P2|
|15|S26|Read the reliability diagram|2|P2|
|16|S27|High confidence can overpromise|1.5|P2|
|17|S28|A gap score hides detail|1.5|P2|
|18|S30|Lower error need not mean calibration|2|P2|
|19|S31|Rescale confidence, not the winner|1.5|P2|
|20|S96|Saying “90%” is not validation|1.5|P2|
|21|S50|Not answering is an action|1.5|P2|
|22|S52|Fewer answers can mean fewer errors|2|P2|
|23|S97|The threshold depends on cost|1.5|P2|
|24|S98|A deferral still needs service|1|P2|
|25|S38|Sometimes return a set|1.5|P3|
|26|S39|Define candidates before coverage|1.5|P3|
|27|S42|Hold out data for the cutoff|2|P3|
|28|S43|The eighth score sets this cutoff|2|P3|
|29|S40|Coverage is an average guarantee|2|P3|
|30|S41|The assumptions travel with it|1.5|P3|
|31|S46|A fair rank explains coverage|1.5|P3|
|32|S44|A cutoff is not a probability|1.5|P3|
|33|S49|Average coverage can hide a group|1.5|P3|
|34|S48|A set guarantee is not an answer certificate|1.5|P3|
|35|S54|Grounding and checking do different jobs|1|P4|
|36|S55|Disagreement flags uncertainty|1|P4|
|37|S56|Group meanings, not spellings|1.5|P4|
|38|S57|Consistency can still be wrong|1|P4|
|39|S58|Retrieve evidence before writing|1.5|P4|
|40|S59|Version matters as much as access|1|P4|
|41|S60|Correct retrieval can still fail|1.5|P4|
|42|S72|Count supported claims separately|2|P4|
|43|S99|A claim ledger finds different failures|1.5|P4|
|44|S100|Resolve the claim before sending|2|P4|
|45|S101|A 2026 audit tests more than tone|1.5|P5|
|46|S102a|OFS favors the general-purpose comparison|1|P5|
|47|S102b|Another metric reverses the order|1|P5|
|48|S103|An evaluator also needs auditing|1.5|P5|
|49|S61|Reward a useful “not yet”|1|P6|
|50|S62|Report correct, wrong and deferred|1.5|P6|
|51|S104|The pilot still has five errors|2.5|P6|
|52|S105|Keep approval until the gap closes|2.5|P6|
|53|S74|Evidence before confidence|0.5|P6|

## Coverage and conflict resolution

|Comment|Baseline anchor → target IDs|Package / resolution|
|---|---|---|
|C01,C02,C03,C06|All75main/75notes; especially p29S29,p45S45 → conceptualmain plus optionaltech|P1–P7: graduate working audience, not proof-heavy|
|C04|Old full lecture → complete53-frame clock|P1–P8: exactly80 minutes, tech optional|
|C05,C08,C11|p6–8cases,p63–72frontier → S06,S20,S101–S103 plus fictionalcase|P1,P5: historical qualifiers and verified2026pair; no current leaderboard|
|C07|All paired notes → same ordered IDs/headings|P1–P7: Message→Explanation→Details/source links|
|C09|Per-lecture content commit and parentPR|P8/owner: C24supersedes sequential-only; no child PR|
|C10,C15|L01-specific motivation/approval|Not a newL06teaching requirement|
|C12,C13|p73–75 → S74 only|P6: one/two-line ending, no duplicate closer|
|C14|p2S02and openingdividerS03 → S03realmotivation|P1: no contents wall|
|C16|Every baseline main/note/tech ID below|P8: preserve immutable original backup; all retirees mapped|
|C17|Dense p29,p42,p45,p68 → simple steps/tech|P1–P7: counts targets, no shrink-to-fit|
|C18,C19,C20|L02interactive/binary approval only|No L06app or newactivity inferred|
|C21,C22|Child branch/scope/continuation|Owner lifecycle; checkpoint actual resource exhaustion only|
|C23|L03–L05approval only|No repeated L06approval request underC24|
|C24|All remaining lecture workstreams|Complete fourstageplan; owner verifies/releases without another outline approval|

## Stage4 — complete main-slide specifications

Each section below is a self-contained specification. **Must** includes the point, exact source scope, exhibit semantics, notes and acceptance. **Prefer** is a component suggestion, not markup. **Slides decides** title phrasing/layout details, crop implementation, deliberate step splits and allocation of secondary detail, provided the claim/qualifiers, stable-ID trail and80 minutes survive. Do not independently change argument, facts, source panel or required content; raise a plan issue.

**Common acceptance for every main frame:** actual visible heading equals its note heading; identical ordered IDs and updated target page/time metadata; one exhibit/idea; body-readable essential keys; valid math; no overlap/bad wraps; source and illustrative label visible where needed. Notes begin with a brief qualified Message, then teachable Explanation, then Details with exact primary URL/version/section/panel, all agreeing with main/alt. The row's note sentence names mandatory content beyond that structure. “No tech” means no formal material is required beyond notes, not permission to delete essential qualifiers.

### S01 — Reliable answers need evidence
- **Target:** p1, 0.5min, P1.
- **Must — point/content:** State the workplace question: when should an answer be checked, qualified or withheld?
- **Must — exhibit/readout:** Title plus one evidence→answer→action motif; not a contents list.
- **Must — note:** Frame factual reliability rather than a catalogue of model failures;80 minutes excludes optional tech.
- **Evidence:** E13. **Tech destination:** none.
- **Prefer:** title-slide. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S03 — A fluent answer can mislead
- **Target:** p2, 1.5min, P1.
- **Must — point/content:** Fictional policy reply sounds ready to send; fluency alone does not establish support.
- **Must — exhibit/readout:** Single fictional reply “The cap is 300 units; receipts are optional”; label invented; two claim anchors, no verdict yet.
- **Must — note:** Explain the decision cost without asserting all users trust style; return to these exact claims later.
- **Evidence:** E13. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S04 — Check claims, not polish
- **Target:** p3, 1.5min, P1.
- **Must — point/content:** Working definition: a generated claim can be false or unsupported by the relevant source; do not equate every error with hallucination.
- **Must — exhibit/readout:** Same reply with grammar check separate from evidence check; one point line.
- **Must — note:** Explain overlapping definitions, scope chosen for this lecture and why unsupported is not always false.
- **Evidence:** E07,E09. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S09 — Truth and faithfulness differ
- **Target:** p4, 1.5min, P1.
- **Must — point/content:** World accuracy and agreement with a supplied source are different questions.
- **Must — exhibit/readout:** Two check paths from one claim: source says? world supports?; fictional obsoleteP0 provides example.
- **Must — note:** A faithful summary of staleP0 can mislead today; ground truth and source date matter.
- **Evidence:** E08,E09,E13. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S06 — Unchecked citations reached court
- **Target:** p5, 2.5min, P1.
- **Must — point/content:** In 2023 Mata v. Avianca, attorneys filed nonexistent ChatGPT-generated opinions and continued defending them; historical case only.
- **Must — exhibit/readout:** Original court filing→challenge→verification chain; source date and case identification; no invented case quotations.
- **Must — note:** Explain human gatekeeping failure, no causal attribution solely to model, no Lacey comparison or current legal advice.
- **Evidence:** E02. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S11 — Verification needs an owner
- **Target:** p6, 1min, P1.
- **Must — point/content:** Place the check before a consequential external action, with an identified accountable reviewer.
- **Must — exhibit/readout:** Fictional drafting→source verification→human approval→send path; mark last irreversible action.
- **Must — note:** Distinguish proposal from empirically proven control; user/source/version/cost determine review design.
- **Evidence:** E02,E13. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S13 — Prediction is not verification
- **Target:** p7, 1.5min, P1.
- **Must — point/content:** Next-token training learns statistical text patterns; generation is not an external fact lookup.
- **Must — exhibit/readout:** Original sentence completion→candidate words, followed by separate evidencelookup box; no invented probabilities.
- **Must — note:** Recall learned parameters in one sentence; modern systems also post-train / use tools; do not say the entire system only predicts tokens.
- **Evidence:** E03,E08. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S14 — Evidence can be unavailable
- **Target:** p8, 1min, P1.
- **Must — point/content:** Missing or conflicting evidence is different from awkward wording.
- **Must — exhibit/readout:** Fictional two-day approval claim next to P1 with no approval deadline; visible “not specified”.
- **Must — note:** Retire forced-error theorem; lack of source support does not prove world falsehood. Avoid universal knowledge-cutoff claim.
- **Evidence:** E09,E13. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S18 — Scores can reward guessing
- **Target:** p9, 1.5min, P1.
- **Must — point/content:** Correct 1, wrong 0, defer 0 gives an uncertain positive-chance guess more expected credit than deferral.
- **Must — exhibit/readout:** Single three-outcome scoring strip; actual score values, synthetic rubric.
- **Must — note:** Use “can”, not “human raters always prefer confidence”; evaluation influences incentives, not direct proof of an internal cause.
- **Evidence:** E03. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S19 — A safer rubric changes incentives
- **Target:** p10, 1.5min, P1.
- **Must — point/content:** Under correct 1, wrong −4, defer 0, guessing with genuine p=.6 has utility −1; deferring 0 wins.
- **Must — exhibit/readout:** Single two-choice arithmetic exhibit at p=.6; labelled illustrative utilities.
- **Must — note:** Explain units are chosen, not measured human harm; general 5p−4 formula goes to details, not a second on-slide derivation.
- **Evidence:** E14. **Tech destination:** S77 details only.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S20 — Similar accuracy can hide errors
- **Target:** p11, 2min, P1.
- **Must — point/content:** Historical SimpleQA no-web comparison: similar correct shares, very different wrong/defer shares; not a causal ablation.
- **Must — exhibit/readout:** V01 two 100% stacked bars:22/26/52 vs24/75/1; model names, correct / wrong / defer key and 2025 date.
- **Must — note:** Read all-question denominator, rounded values, provider source, no attempted-answer mislabelling or present ranking.
- **Evidence:** E04. **Tech destination:** none.
- **Prefer:** figure-first. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S21 — An unknown needs a route
- **Target:** p12, 1min, P1.
- **Must — point/content:** Unknown may mean missing evidence, ambiguous request or uncertain inference; response should match the reason.
- **Must — exhibit/readout:** Three forked outcomes for fictional policy question: fetch current policy / clarify trip / ask policy owner.
- **Must — note:** These are engineering response categories, not a quantified taxonomy of all hallucinations.
- **Evidence:** E03,E13. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S24 — Confidence names an event
- **Target:** p13, 1.5min, P2.
- **Must — point/content:** A displayed 70% is a score about a specified event, not a verified probability by definition.
- **Must — exhibit/readout:** One fictional answer, event “this claim is correct”, score 70%; question “validated on which cases?”.
- **Must — note:** Distinguish verbal number, token likelihood and empirical correctness; avoid writing score = truth probability as an assumption.
- **Evidence:** E05,E11. **Tech destination:** S82.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S25 — Calibration is a frequency claim
- **Target:** p14, 2min, P2.
- **Must — point/content:** Among comparable answers assigned the same confidence, correctness frequency should match it; population property vs finiteaudit.
- **Must — exhibit/readout:** 20 dots at 60% confidence with 12 correct; label synthetic and denominator.
- **Must — note:** Explain finite sampling/partition choice and why a calibrated 60% answer can still be wrong.
- **Evidence:** E05,E11. **Tech destination:** S82.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S26 — Read the reliability diagram
- **Target:** p15, 2min, P2.
- **Must — point/content:** Confidence x, observed accuracy y, ideal diagonal; below means overconfidence.
- **Must — exhibit/readout:** Same two-bin fixture (.6,.6), (.9,.7), counts 20 each; no made-up extra bins.
- **Must — note:** Explicitly read each point, population/count and diagonal; compare like-defined events on held-out cases.
- **Evidence:** E05,E11. **Tech destination:** S82.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S27 — High confidence can overpromise
- **Target:** p16, 1.5min, P2.
- **Must — point/content:** Second bin says 90%, gets 70% in this synthetic sample;20 percentage point gap.
- **Must — exhibit/readout:** Enlarge the(.9,.7) point and gap only, same axes/key.
- **Must — note:** Do not conflate20 points with 20% relative change; no universal claim all current LLMs are overconfident.
- **Evidence:** E05,E11. **Tech destination:** S83.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S28 — A gap score hides detail
- **Target:** p17, 1.5min, P2.
- **Must — point/content:** ECE averages bin gaps using bin counts; here10percentagepoints, conditional on the declared bins.
- **Must — exhibit/readout:** Two contribution blocks:20/40×0 and20/40×.20; final.10; equation is exhibit.
- **Must — note:** Full finite-bin definition, empty-bin convention and binning/sampling limitations in details; ECE 0 does not certify truth.
- **Evidence:** E05,E11. **Tech destination:** S83,S84.
- **Prefer:** math-block. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S30 — Lower error need not mean calibration
- **Target:** p18, 2min, P2.
- **Must — point/content:** Guo's CIFAR-100 ResNet has lower test error but a larger confidence gap than LeNet in the displayed setup.
- **Must — exhibit/readout:** V02 Figure1 bottom row, both complete panels; external key identifies LeNet5-layer / ResNet110-layer on CIFAR-100 and explains error %, pink gap and diagonal. Do not repaint source labels.
- **Must — note:** Historical classifier comparison, not 2026 LLM ranking or controlled architecture-only causal inference.
- **Evidence:** E05. **Tech destination:** none.
- **Prefer:** figure-first. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S31 — Rescale confidence, not the winner
- **Target:** p19, 1.5min, P2.
- **Must — point/content:** One positive temperature changes a fixed classifier's probabilities without changing argmax; fit on held-out data.
- **Must — exhibit/readout:** One knob with same winning label before/after; no empirical performance number.
- **Must — note:** Fit negative log-likelihood; not guaranteed calibration, no change in deterministic label accuracy, text sampling not covered.
- **Evidence:** E05. **Tech destination:** S85,S86.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S96 — Saying “90%” is not validation
- **Target:** p20, 1.5min, P2.
- **Must — point/content:** A model's verbal confidence, self-check score and external audit are distinct evidence types.
- **Must — exhibit/readout:** Original three-rung diagram: stated number / repeated answers / held-out outcomes; no ranking arrows.
- **Must — note:** Retired P(True)/Xiong figures are not silently retained; explain this as measurement distinction, not measured superiority.
- **Evidence:** E05,E07. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S50 — Not answering is an action
- **Target:** p21, 1.5min, P2.
- **Must — point/content:** Answer, ask for evidence, or defer; defer does not itself make remaining answers reliable.
- **Must — exhibit/readout:** Fictional policy question branches to three actual responses, not an empty checklist.
- **Must — note:** Define human handoff/capacity and note human reviewers also err; no medical triage recommendation.
- **Evidence:** E13,E14. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S52 — Fewer answers can mean fewer errors
- **Target:** p22, 2min, P2.
- **Must — point/content:** Synthetic evidencegate answers 65 of 100 and gets 60 right:answer coverage 65%,answered accuracy 92.3%; distinguish error / all questions.
- **Must — exhibit/readout:** Two sequential views of E13 count bars allowed under same ID split: direct 80/20/0; gate 60/5/35, clear denominators.
- **Must — note:** Derive 60/65, 5/100; never compare 20% overall error to 7.7% answered error without naming denominators.
- **Evidence:** E13,E14. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S97 — The threshold depends on cost
- **Target:** p23, 1.5min, P2.
- **Must — point/content:** Illustrative utility break-even p=.8; reliable estimate of p and relevant costs are needed.
- **Must — exhibit/readout:** Single utility line 5p−4 crossing zero at .8; key p = true conditional correctness, not reported score.
- **Must — note:** At .8 tie; confidence calibration alone may not supply per-instance p. No universal deployment threshold.
- **Evidence:** E14. **Tech destination:** S77 details only.
- **Prefer:** math-block. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S98 — A deferral still needs service
- **Target:** p24, 1min, P2.
- **Must — point/content:** Fictional withheld approval deadline goes to policy owner, not a dead end.
- **Must — exhibit/readout:** One concrete deferred case with requested missing field, owner and returned correction.
- **Must — note:** No guaranteed turnaround time; human handoff is a workflow proposal whose capacity needs testing.
- **Evidence:** E13. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S38 — Sometimes return a set
- **Target:** p25, 1.5min, P3.
- **Must — point/content:** A fixed-label task can preserve several plausible candidates rather than force one winner.
- **Must — exhibit/readout:** Original four fictional ticket categories A/B/C/D, candidate universe explicit; one winner versus set {A,B}.
- **Must — note:** A set means uncertainty among candidates, not that all labels are simultaneously true.
- **Evidence:** E06,E12. **Tech destination:** S88.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S39 — Define candidates before coverage
- **Target:** p26, 1.5min, P3.
- **Must — point/content:** The guarantee refers to a declared label universe; free-text generation is not automatically the same problem.
- **Must — exhibit/readout:** Four candidates framed separately from selected {A,B}; a missing outside category flagged “out of scope”.
- **Must — note:** No theorem is claimed for a universe that omits the possible truth; open-ended adaptation requires a separately specified target.
- **Evidence:** E06,E12. **Tech destination:** S88.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S42 — Hold out data for the cutoff
- **Target:** p27, 2min, P3.
- **Must — point/content:** Train and fix the score first; score held-out labelled cases, choose a cutoff, include low-score candidates.
- **Must — exhibit/readout:** Four-step recipe diagram; lower nonconformity means more compatible.
- **Must — note:** Calibration labels cannot fit an arbitrary score without a separate validity argument; teach all steps in the displayed order.
- **Evidence:** E06. **Tech destination:** S89.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S43 — The eighth score sets this cutoff
- **Target:** p28, 2min, P3.
- **Must — point/content:** Synthetic n=9, alpha=.20, k=8, q=.50; A=.10 and B=.35 included, C=.65 and D=.90 excluded.
- **Must — exhibit/readout:** Sorted nine scores with eighth highlighted; split if candidates crowd; no normalized-probability claim.
- **Must — note:** Full exact inputs, ceiling and boundary ≤; scores are arbitrary nonconformity, not 1−probabilities.
- **Evidence:** E06,E12. **Tech destination:** S89.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S40 — Coverage is an average guarantee
- **Target:** p29, 2min, P3.
- **Must — point/content:** Under fixed score and exchangeability, true label lies in the set with probability at least 1−alpha over joint calibration/test draws.
- **Must — exhibit/readout:** One probability statement and repeated-draw diagram; illustrative alpha=.20, not 90% in this fixture.
- **Must — note:** No promise of exactly eight successes in the next ten or of coverage for each fixed calibration set; contrast answered-fraction coverage.
- **Evidence:** E06,E12. **Tech destination:** S88.
- **Prefer:** math-block. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S41 — The assumptions travel with it
- **Target:** p30, 1.5min, P3.
- **Must — point/content:** Exchangeable calibration/test cases and a score fixed independently of calibration are essential; i.i.d. suffices.
- **Must — exhibit/readout:** Two inputs into a validity gate, plus a broken deployment-shift link; qualifiers visible.
- **Must — note:** Bad scores can yield useless sets; no accuracy assumption, but not “any arbitrary changing data”.
- **Evidence:** E06. **Tech destination:** S90.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S46 — A fair rank explains coverage
- **Target:** p31, 1.5min, P3.
- **Must — point/content:** With distinct exchangeable scores, the test point has equal rank among ten; eight ranks are covered in this fixture.
- **Must — exhibit/readout:** Ten equal-width rank positions, eight covered; not ten observed successes.
- **Must — note:** Explain marginal joint draws and conservative ties; formal rank proof optional.
- **Evidence:** E06,E12. **Tech destination:** S91,S92,S93.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S44 — A cutoff is not a probability
- **Target:** p32, 1.5min, P3.
- **Must — point/content:** Conformal calibration sets a cutoff; probability calibration aligns confidence with frequency; neither implies the other.
- **Must — exhibit/readout:** Two target arrows: confidence→frequency; cutoff→set coverage.
- **Must — note:** Explicit answer: “Yes, conformal calibrates a cutoff, not the probabilities”; avoid universal claims that the model stays untouched.
- **Evidence:** E05,E06. **Tech destination:** S85,S88.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S49 — Average coverage can hide a group
- **Target:** p33, 1.5min, P3.
- **Must — point/content:** Synthetic 270/300=90% overall can coexist with 198/200=99% and 72/100=72%.
- **Must — exhibit/readout:** Two count bars plus weighted total; denominator and illustrative label.
- **Must — note:** Logical counterexample to inferring subgroup coverage, not empirical conformal results or a new hardness theorem.
- **Evidence:** E06,E12. **Tech destination:** S93.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S48 — A set guarantee is not an answer certificate
- **Target:** p34, 1.5min, P3.
- **Must — point/content:** No automatic guarantee for a singleton-selected branch, distribution drift or unrestricted text; candidates and policy matter.
- **Must — exhibit/readout:** Same set flows through a selection gate with unvalidated branch separated.
- **Must — note:** Keep assumptions and limits on main and in every note layer; no normative medical routing.
- **Evidence:** E06. **Tech destination:** S93.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S54 — Grounding and checking do different jobs
- **Target:** p35, 1min, P4.
- **Must — point/content:** Supply evidence before generation; inspect claim support afterward; both may fail.
- **Must — exhibit/readout:** One lifecycle with before/after positions around an answer; no assertion that the best systems always do both.
- **Must — note:** Complementary controls are a proposal, not evidence of universal empirical superiority.
- **Evidence:** E08,E09. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S55 — Disagreement flags uncertainty
- **Target:** p36, 1min, P4.
- **Must — point/content:** Repeated answers can disagree; agreement alone is not verified truth.
- **Must — exhibit/readout:** Fictional answers to “approval deadline?”: two days / five days / unknown, same question.
- **Must — note:** No new model run; a systematic misbelief can repeat consistently.
- **Evidence:** E07,E13. **Tech destination:** S94.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S56 — Group meanings, not spellings
- **Target:** p37, 1.5min, P4.
- **Must — point/content:** Different strings may express one answer; semantic entropy groups meanings before measuring uncertainty.
- **Must — exhibit/readout:** V03 Farquhar Figure1a only; external key distinguishes answers and meaning clusters.
- **Must — note:** Explain bidirectional entailment, clustering error and sampling cost; target is arbitrary confabulation, not all wrongness.
- **Evidence:** E07. **Tech destination:** S94.
- **Prefer:** figure-first. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S57 — Consistency can still be wrong
- **Target:** p38, 1min, P4.
- **Must — point/content:** Four identical unsupported “two days” answers have zero empirical meaning entropy, yet no policy support.
- **Must — exhibit/readout:** Four tokens→one meaning→unsupported evidence check; synthetic label.
- **Must — note:** Entropy fixtures [3,1]/[2,2] optional in tech; never equate low entropy with true.
- **Evidence:** E07,E11,E13. **Tech destination:** S94.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S58 — Retrieve evidence before writing
- **Target:** p39, 1.5min, P4.
- **Must — point/content:** RAG means retrieval-augmented generation: retrieve passages and condition the generator on them.
- **Must — exhibit/readout:** V04 Lewis Figure1 central path with plain-language roles; read left to right.
- **Must — note:** Published 2020 architecture is an example, not every RAG system; original math secondary, external key essential.
- **Evidence:** E08. **Tech destination:** none.
- **Prefer:** figure-first. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S59 — Version matters as much as access
- **Target:** p40, 1min, P4.
- **Must — point/content:** Fictional current P1 cap300 supersedes P0 cap250; a citation to P0 is not current evidence.
- **Must — exhibit/readout:** Two dated fictional policy documents; choose current version before generating.
- **Must — note:** An external index can update without changing weights; no automatic proof that every retrieval is fresh.
- **Evidence:** E08,E13. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S60 — Correct retrieval can still fail
- **Target:** p41, 1.5min, P4.
- **Must — point/content:** Retrieved P1 requires receipts; generated “optional” contradicts it.
- **Must — exhibit/readout:** Source excerpt versus one contradicted claim, clearly fictional; one comparison exhibit.
- **Must — note:** Separate retrieval failure from misreading and unsupported additions; do not claim complete citation coverage.
- **Evidence:** E08,E13. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S72 — Count supported claims separately
- **Target:** p42, 2min, P4.
- **Must — point/content:** FActScore example 6/9=66.7% counts atomic support, not truth of the whole answer.
- **Must — exhibit/readout:** V05 complete top ChatGPT example only; denominator and Wikipedia source key. If its paragraph and nine fact rows cannot remain readable, split the reading into successive S72a/S72b steps with source crops; retain all nine facts across the steps and 6/9 plus the single-example qualifier in the final view. Never squeeze all source text to satisfy the target count.
- **Must — note:** Teach atomicity, decomposition/judge/evidence error and omissions; historical single example, not today's accuracy.
- **Evidence:** E09. **Tech destination:** none.
- **Prefer:** figure-first. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S99 — A claim ledger finds different failures
- **Target:** p43, 1.5min, P4.
- **Must — point/content:** Fictional draft has supported, contradicted and not-specified claims; these outcomes must not collapse.
- **Must — exhibit/readout:** Three-row ledger: cap300 supported; receipts optional contradicted; approval two days not specified.
- **Must — note:** Source P1 exact text/date; not specified is not necessarily false; counts are not a real study.
- **Evidence:** E13. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S100 — Resolve the claim before sending
- **Target:** p44, 2min, P4.
- **Must — point/content:** Correct receipts, keep evidenced cap, withhold approval deadline and route to owner; actual edited answer.
- **Must — exhibit/readout:** Revised reply: “Cap300units; receipts required. Approval time needs policy-owner confirmation.”
- **Must — note:** Why 1/3 support does not justify discarding the true claim or trusting all; do not invent a verified deadline.
- **Evidence:** E13. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S101 — A 2026 audit tests more than tone
- **Target:** p45, 1.5min, P5.
- **Must — point/content:** SciFactCheck v2 uses 2,500 English concept prompts; selected pair evaluated by two automatic metrics.
- **Must — exhibit/readout:** Study setup: prompt→paragraph→atomic claims→two evidence systems;18 overall models in notes.
- **Must — note:** Define OpenFActScore (OFS) and VeriScore before results. OFS uses each survey paper as its evidence corpus and gamma-penalized precision (gamma10); VeriScore checks Google/Serper evidence restricted to the past year and uses F1@K (K19, precision plus capped claim coverage). On main, a short “survey-source precision” versus “web-evidence F1” key suffices; exact definitions belong in notes/source-data keys. Not all18 measured identically; neither axis is raw percent true claims.
- **Evidence:** E10,E16,E17. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S102a — OFS favors the general-purpose comparison
- **Target:** p46, 1min, P5.
- **Must — point/content:** Selected Table2 pair OFS .650 Llama-3.1-8B-Instruct versus .628 OpenScholar-8B; higher is better under OFS gamma-penalized survey-source precision, not a raw truth percentage.
- **Must — exhibit/readout:** V06a zero-origin bars with central values only; key “reported averages; spread omitted”; full model names.
- **Must — note:** Not significance or current ranking; preserve central values; do not infer significance. Source raw ± values stay in notes without inventing their statistical meaning.
- **Evidence:** E10,E16,E17. **Tech destination:** none.
- **Prefer:** figure-first. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S102b — Another metric reverses the order
- **Target:** p47, 1min, P5.
- **Must — point/content:** Same pair VeriScore .604 Llama-3.1-8B-Instruct versus .629 OpenScholar-8B; changed evidence and aggregation, not changed text-generation task. F1@K includes precision and capped claim coverage; it is not a raw truth percentage.
- **Must — exhibit/readout:** V06b same order, zero-origin bars, averages only; spread omitted and metric change explicit.
- **Must — note:** Selected pair does not support “finetuning always worse”; architecture and source conditions are not controlled away.
- **Evidence:** E10,E16,E17. **Tech destination:** none.
- **Prefer:** figure-first. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S103 — An evaluator also needs auditing
- **Target:** p48, 1.5min, P5.
- **Must — point/content:** Automatic support depends on evidence collection, decomposition and judge; a small human pilot does not certify the metric.
- **Must — exhibit/readout:** Original audit-dependency chain using the two metric outputs; no fabricated agreement number.
- **Must — note:** 2026 preprint status, limited pilot and uncertainty proxies; linguistic certainty is not probability calibration.
- **Evidence:** E09,E10. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S61 — Reward a useful “not yet”
- **Target:** p49, 1min, P6.
- **Must — point/content:** Fictional assistant may request reliable evidence or clarification rather than invent.
- **Must — exhibit/readout:** Concrete responses to missing deadline, ambiguous domestic trip and outdated policy; one branch highlighted.
- **Must — note:** Teaching/measurement design proposal, not a claim that this simple prompt eliminates hallucination.
- **Evidence:** E03,E13,E14. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S62 — Report correct, wrong and deferred
- **Target:** p50, 1.5min, P6.
- **Must — point/content:** A complete evaluation record needs all three outcomes and the declared population.
- **Must — exhibit/readout:** E13 gated100-case partition60/5/35; key states all questions.
- **Must — note:** Answered accuracy60/65 in notes; do not hide deferrals or relabel errors as abstentions.
- **Evidence:** E04,E13. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S104 — The pilot still has five errors
- **Target:** p51, 2.5min, P6.
- **Must — point/content:** Fictional gate: five wrong,35 deferred,60 correct; release question follows observations.
- **Must — exhibit/readout:** Completed decision record: actual observations, unknown failure types, external-send risk.
- **Must — note:** Synthetic test, no certification: investigate five errors and35 deferrals; capture version/sample limits.
- **Evidence:** E13. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S105 — Keep approval until the gap closes
- **Target:** p52, 2.5min, P6.
- **Must — point/content:** Fictional decision: restricted internal drafting, human approval for external sends; policy changes require retesting.
- **Must — exhibit/readout:** Completed action record: do not auto-publish; review five errors; test new policy version.
- **Must — note:** Explain low-stakes versus irreversible action without inventing facts; no safety certificate or authoring placeholder.
- **Evidence:** E13,E14. **Tech destination:** none.
- **Prefer:** diagram-flow. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

### S74 — Evidence before confidence
- **Target:** p53, 0.5min, P6.
- **Must — point/content:** One or two lines: “Check what supports the claim. When evidence is insufficient, change the action.”
- **Must — exhibit/readout:** One brief ending; no second closer, recap table, contents or reading-list wall.
- **Must — note:** One sentence linking evidence, uncertainty and decision; optional sources stay in details.
- **Evidence:** E02–E14. **Tech destination:** none.
- **Prefer:** end-slide. **Slides decides:** presentation and readability splits within the common contract.
- **Acceptance:** common checks plus verify this exact point from the exhibit and retain the stated distinction in every note layer.

## Full baseline main/note inventory and disposition

Pages below are baseline pages, not target pages. Each note article travels with its ID or is retired to the unchanged original archive; it is never left as an active orphan. A migrated topic keeps necessary explanation in the named target note/tech, not all superseded claims. An archived-only item is deliberately out of active scope. Baseline line numbers are exact inspected locations, not executor edit prescriptions.

|Old page|ID|Actual baseline main heading|Actual baseline note heading|Main/note baseline lines|Disposition → target|
|---:|---|---|---|---|---|
|1|S01|Hallucination,Calibration & Reliability|Hallucination, Calibration & Reliability|27/23|Rewrite/retain at p1 with same ID and paired note; spec above|
|2|S02|Contents|Contents|39/32|Retire opening contents; archive; motivation now S03.|
|3|S03|Fluent ≠ Correct|01 — Fluent ≠ Correct|72/41|Rewrite/retain at p2 with same ID and paired note; spec above|
|4|S04|What Is a Hallucination|What Is a Hallucination|80/50|Rewrite/retain at p3 with same ID and paired note; spec above|
|5|S05|Fluency Fools Us|Fluency Fools Us|95/69|Migrate fluency-versus-check lesson to S03/S04 notes; retire fake scholarly citation illustration.|
|6|S06|Context: Mata v. Avianca (2023)|Context: Mata v. Avianca (2023)|104/81|Rewrite/retain at p5 with same ID and paired note; spec above|
|7|S07|Fake Citations, Again|Fake Citations, Again|115/97|Retire2025Lacey claims; archive only, E15.|
|8|S08|A Fluent Medical Term Was Wrong|A Fluent Medical Term Was Wrong|133/116|Retire medical terminology controversy; archive only, E15.|
|9|S09|Two Flavors of Wrong|Two Flavors of Wrong|151/133|Rewrite/retain at p4 with same ID and paired note; spec above|
|10|S10|Not the Same as a Bug|Not the Same as a Bug|165/150|Retire false bug-versus-structural dichotomy; scope explained in S04/S13 notes.|
|11|S11|Why This Matters|Why This Matters|180/162|Rewrite/retain at p6 with same ID and paired note; spec above|
|12|S12|Why Models Hallucinate|02 — Why Models Hallucinate|193/172|Retire divider; transition embedded in S13.|
|13|S13|The Training Objective|The Training Objective|201/181|Rewrite/retain at p7 with same ID and paired note; spec above|
|14|S14|No Truth Grounding|No Truth Grounding|213/197|Rewrite/retain at p8 with same ID and paired note; spec above|
|15|S15|Counting With a Poor Model|Counting With a Poor Model|226/227|Retire model-version counting anecdote; archive only.|
|16|S16|Weak Model Family ⇒ Forced Errors|Weak Model Family ⇒ Forced Errors|242/240|Retire forced-error/trigram argument; no active theorem or hardness discussion.|
|17|S17|Plausible Beats True|Plausible Beats True|255/259|Migrate citation-shape explanation to S13/S14 notes without unverified examples.|
|18|S18|Pressure to Always Answer|Pressure to Always Answer|277/271|Rewrite/retain at p9 with same ID and paired note; spec above|
|19|S19|An Exam-Taking Analogy|An Exam-Taking Analogy|294/289|Rewrite/retain at p10 with same ID and paired note; spec above|
|20|S20|Guessing, Measured|Guessing, Measured|311/311|Rewrite/retain at p11 with same ID and paired note; spec above|
|21|S21|Where Errors Concentrate|Where Errors Concentrate|339/328|Rewrite/retain at p12 with same ID and paired note; spec above|
|22|S22|The Knowledge Cutoff|The Knowledge Cutoff|356/350|Migrate qualified fixed-weights versus external-evidence distinction to S14/S59 notes; retire absolute cutoff wording.|
|23|S23|Calibration|03 — Calibration|372/362|Retire divider; concept begins S24.|
|24|S24|Confidence as a Number|Confidence as a Number|380/371|Rewrite/retain at p13 with same ID and paired note; spec above|
|25|S25|The Calibration Promise|The Calibration Promise|392/383|Rewrite/retain at p14 with same ID and paired note; spec above|
|26|S26|The Reliability Diagram|The Reliability Diagram|407/401|Rewrite/retain at p15 with same ID and paired note; spec above|
|27|S27|Over- vs Under-confident|Over- vs Under-confident|429/419|Rewrite/retain at p16 with same ID and paired note; spec above|
|28|S28|Measuring the Gap|Measuring the Gap|443/431|Rewrite/retain at p17 with same ID and paired note; spec above|
|29|S29|Reading ECE|Reading ECE|460/450|Move ECE formula/weighted calculation to tech S83/S84, main S28 overview.|
|30|S30|More Accurate, but Overconfident|More Accurate, but Overconfident|477/468|Rewrite/retain at p18 with same ID and paired note; spec above|
|31|S31|A Cheap Fix: Temperature|A Cheap Fix: Temperature|487/480|Rewrite/retain at p19 with same ID and paired note; spec above|
|32|S32|What P(True) Measures|What P(True) Measures|501/498|Retire P(True) protocol/case; only measurement distinction retained at S96.|
|33|S33|Do Models Know What They Know?|Do Models Know What They Know?|515/510|Retire P(True) figure and result; archive.|
|34|S34|Filtering by P(True) Mostly Raises Accuracy|Filtering by P(True) Mostly Raises Accuracy|531/524|Retire P(True) filtered-task catalogue; archive.|
|35|S35|Verbalized Confidence: GPT-3, GPT-3.5|Verbalized Confidence: GPT-3, GPT-3.5|545/538|Retire historical multi-model confidence panels; archive.|
|36|S36|Verbalized Confidence: GPT-4, Vicuna|Verbalized Confidence: GPT-4, Vicuna|560/550|Retire historical multi-model confidence panels; archive.|
|37|S37|Conformal Prediction|04 — Conformal Prediction|577/564|Retire divider; begin directly at S38.|
|38|S38|From One Answer to a Set|From One Answer to a Set|585/573|Rewrite/retain at p25 with same ID and paired note; spec above|
|39|S39|Candidates, Native Output, Conformal Set|Candidates, Native Output, Conformal Set|597/585|Rewrite/retain at p26 with same ID and paired note; spec above|
|40|S40|The Coverage Guarantee|The Coverage Guarantee|611/601|Rewrite/retain at p29 with same ID and paired note; spec above|
|41|S41|Two Assumptions, None on the Model|Two Assumptions, None on the Model|627/619|Rewrite/retain at p30 with same ID and paired note; spec above|
|42|S42|How It Works: Split Conformal|How It Works|640/636|Rewrite/retain at p27 with same ID and paired note; spec above|
|43|S43|The Recipe in Pictures|The Recipe in Pictures|654/658|Rewrite/retain at p28 with same ID and paired note; spec above|
|44|S44|Two Kinds of Calibration|Two Kinds of Calibration|662/672|Rewrite/retain at p32 with same ID and paired note; spec above|
|45|S45|The Coverage Theorem|The Coverage Theorem|675/684|Move formal theorem to tech S88/S91–S93; essential scope retained at S40/S41.|
|46|S46|Why It Works: A Fair Rank|Why It Works: A Fair Rank|692/707|Rewrite/retain at p31 with same ID and paired note; spec above|
|47|S47|The Prediction Set Picture|The Prediction Set Picture|708/719|Migrate candidate-score picture to S43; E12 replaces unsourced geometry.|
|48|S48|What the Guarantee Covers|What the Guarantee Covers|716/733|Rewrite/retain at p34 with same ID and paired note; spec above|
|49|S49|Marginal ≠ Conditional|Marginal ≠ Conditional|736/747|Rewrite/retain at p33 with same ID and paired note; spec above|
|50|S50|The Abstention Idea|The Abstention Idea|751/766|Rewrite/retain at p21 with same ID and paired note; spec above|
|51|S51|A Medical Triage Example|A Medical Triage Example|767/779|Retire medical triage recommendation; use fictional workplace routing at S50/S98.|
|52|S52|The Trade-off|The Trade-off|783/791|Rewrite/retain at p22 with same ID and paired note; spec above|
|53|S53|Detection & Grounding|05 — Detection & Grounding|793/803|Retire divider; begin directly S54.|
|54|S54|Two Strategies|Two Strategies|801/812|Rewrite/retain at p35 with same ID and paired note; spec above|
|55|S55|Self-Consistency|Self-Consistency|815/822|Rewrite/retain at p36 with same ID and paired note; spec above|
|56|S56|Semantic Entropy|Semantic Entropy|824/838|Rewrite/retain at p37 with same ID and paired note; spec above|
|57|S57|The Entropy Picture|The Entropy Picture|839/859|Rewrite/retain at p38 with same ID and paired note; spec above|
|58|S58|Retrieval-Augmented Generation|Retrieval-Augmented Generation|864/871|Rewrite/retain at p39 with same ID and paired note; spec above|
|59|S59|Why RAG Helps|Why RAG Helps|878/891|Rewrite/retain at p40 with same ID and paired note; spec above|
|60|S60|RAG Is Not a Cure|RAG Is Not a Cure|894/903|Rewrite/retain at p41 with same ID and paired note; spec above|
|61|S61|Teaching "I Don't Know"|Teaching "I Don't Know"|910/917|Rewrite/retain at p49 with same ID and paired note; spec above|
|62|S62|A Scoring Rule|A Scoring Rule|926/931|Rewrite/retain at p50 with same ID and paired note; spec above|
|63|S63|Frontier 2025–26|06 — Frontier 2025–26|939/947|Retire frontier divider; dated case begins S101.|
|64|S64|Misconceptions: Errors Learned From Us|Misconceptions: Errors Learned From Us|946/956|Retire misconception/medical examples; archive only.|
|65|S65|In the Wild: Search Answers, 2024|In the Wild: Search Answers, 2024|960/970|Retire search-answer incident catalogue; original remains archived; source-quality principle at S59/S60.|
|66|S66|Should a Truthful Model Share Our Errors?|Should a Truthful Model Share Our Errors?|972/982|Retire historical TruthfulQA scaling discussion; informative-abstention point at S61.|
|67|S67|TruthfulQA: Baiting the Model|TruthfulQA: Baiting the Model|989/998|Retire2021TruthfulQA benchmark ranking; archive only.|
|68|S68|Benchmarks for Hallucination|Benchmarks for Hallucination|1004/1013|Replace benchmark catalogue with explicit claim/evaluator workflow S72/S101/S103; unselected benchmark facts archived.|
|69|S69|Measuring Faithfulness: Vectara HHEM|Measuring Faithfulness: Vectara HHEM|1019/1031|Retire mutable HHEM leaderboard and current-ranking claim; archive only.|
|70|S70|Reasoning Models Hallucinate Too|Reasoning Models Hallucinate Too|1057/1046|Retire PersonQA model catalogue; E04provides narrower historical comparison.|
|71|S71|Sycophancy: Agreeing Over Truth|Sycophancy: Agreeing Over Truth|1075/1061|Retire local sycophancy case; L07 owns that topic, no sibling edit authorized.|
|72|S72|Factuality Evaluations|Factuality Evaluations|1087/1080|Rewrite/retain at p42 with same ID and paired note; spec above|
|73|S73|Open Problems|Open Problems|1096/1098|Migrate relevant limitations into S103/S105 notes; retire global open-problems wall.|
|74|S74|Key Takeaways|Key Takeaways|1111/1108|Rewrite/retain at p53 with same ID and paired note; spec above|
|75|S75|[no h2; closer]|Closer|1125/1117|Retire separate closer; S74is sole brief ending.|

## Complete tech inventory, migration and specification

Assign IDs in the separate ID-only commit before the dispositions below. All 15 retained tech frames are optional; no time is added to core 80. Common note-layer explanation may live with the corresponding main note because no separate tech-note file is authorized. Mathematical conditions and source links remain on each formal tech frame; derivation is an exhibit and needs no decoration. Splits allowed with stable suffixes; source/theorem scope cannot be weakened.

|Baseline page|Assigned stable ID|Actual baseline heading|Disposition|
|---:|---|---|---|
|1|S76|Hallucination &Calibration: The Math|Retain/rewrite as specified below|
|2|S77|When to Use This|Retain/rewrite as specified below|
|3|S78|Forced Errors|Retire to immutable archive; forced-error material not active|
|4|S79|Poor Model ⇒ Errors, Precisely|Retire to immutable archive; forced-error material not active|
|5|S80|A Proven Case: Trigram Models|Retire to immutable archive; forced-error material not active|
|6|S81|Calibration Error|Retire divider; direct conceptual transition|
|7|S82|The Reliability Diagram|Retain/rewrite as specified below|
|8|S83|Expected Calibration Error|Retain/rewrite as specified below|
|9|S84|Reading ECE|Retain/rewrite as specified below|
|10|S85|Temperature Scaling|Retain/rewrite as specified below|
|11|S86|What Temperature Does|Retain/rewrite as specified below|
|12|S87|Conformal Coverage|Retire divider; direct conceptual transition|
|13|S88|The Coverage Guarantee|Retain/rewrite as specified below|
|14|S89|Calibrating the Threshold|Retain/rewrite as specified below|
|15|S90|Why It Holds|Retain/rewrite as specified below|
|16|S91|Proof: Setup|Retain/rewrite as specified below|
|17|S92|Proof: The Rank Step|Retain/rewrite as specified below|
|18|S93|Proof (continued): Ties and Edge Cases|Retain/rewrite as specified below|
|19|S94|Semantic Entropy|Retain/rewrite as specified below|
|20|S95|[no h2; closer]|Retain/rewrite as specified below|

### Tech S76 — Calibration and coverage: optional detail
- **Target:** optional tech p1; P7; no core minutes.
- **Must — point/content:** Title/frame only; exclude forced errors and computational hardness.
- **Must — exhibit:** Title motif. **Source:** E05–E07.
- **Must — explanation/details:** define symbols, data assumptions, units, source locator and counterinterpretation; carry the formal content removed from its linked main note without absolute overclaims.
- **Prefer:** math-block for equations, diagram-flow for data/rank roles. **Slides decides:** step splits and presentation.
- **Acceptance:** verify formulas/fixtures against cited source, exact actual heading/ID, rendered math and essential labels; no dropped conditions or shrink-to-fit.

### Tech S77 — A confidence score needs an audit
- **Target:** optional tech p2; P7; no core minutes.
- **Must — point/content:** Start from the E11 audit discrepancy:20 synthetic cases assigned90% confidence contain14 correct answers, giving70% observed accuracy. The difference motivates measurement; no contents/topic list. Optional outside80 minutes. Utility5p−4 stays in the associated S19/S97 note details, not a second lesson here.
- **Must — exhibit:** One count-versus-confidence exhibit (14/20 versus90%). **Source:** E05,E11.
- **Must — explanation/details:** define symbols, data assumptions, units, source locator and counterinterpretation; carry the formal content removed from its linked main note without absolute overclaims.
- **Prefer:** math-block for equations, diagram-flow for data/rank roles. **Slides decides:** step splits and presentation.
- **Acceptance:** verify formulas/fixtures against cited source, exact actual heading/ID, rendered math and essential labels; no dropped conditions or shrink-to-fit.

### Tech S82 — Bins summarize observed outcomes
- **Target:** optional tech p3; P7; no core minutes.
- **Must — point/content:** Use E11 two-bin diagram; define event,confidence,held-out sample and finite-bin approximation.
- **Must — exhibit:** Reliability plot. **Source:** E05,E11.
- **Must — explanation/details:** define symbols, data assumptions, units, source locator and counterinterpretation; carry the formal content removed from its linked main note without absolute overclaims.
- **Prefer:** math-block for equations, diagram-flow for data/rank roles. **Slides decides:** step splits and presentation.
- **Acceptance:** verify formulas/fixtures against cited source, exact actual heading/ID, rendered math and essential labels; no dropped conditions or shrink-to-fit.

### Tech S83 — ECE weights absolute gaps
- **Target:** optional tech p4; P7; no core minutes.
- **Must — point/content:** Show ECE formula with bin counts; positive total n, empty bins weight0. Name every term; finite sample and binning limitations.
- **Must — exhibit:** One mathematical block. **Source:** E05§2/Eq3,E11.
- **Must — explanation/details:** define symbols, data assumptions, units, source locator and counterinterpretation; carry the formal content removed from its linked main note without absolute overclaims.
- **Prefer:** math-block for equations, diagram-flow for data/rank roles. **Slides decides:** step splits and presentation.
- **Acceptance:** verify formulas/fixtures against cited source, exact actual heading/ID, rendered math and essential labels; no dropped conditions or shrink-to-fit.

### Tech S84 — The declared bins give .10
- **Target:** optional tech p5; P7; no core minutes.
- **Must — point/content:** Show20/40×0+20/40×.20=.10; state pooled accuracy .65 and mean confidence .75. No inference of population calibration from sample.
- **Must — exhibit:** One worked calculation. **Source:** E11.
- **Must — explanation/details:** define symbols, data assumptions, units, source locator and counterinterpretation; carry the formal content removed from its linked main note without absolute overclaims.
- **Prefer:** math-block for equations, diagram-flow for data/rank roles. **Slides decides:** step splits and presentation.
- **Acceptance:** verify formulas/fixtures against cited source, exact actual heading/ID, rendered math and essential labels; no dropped conditions or shrink-to-fit.

### Tech S85 — Fit temperature on held-out likelihood
- **Target:** optional tech p6; P7; no core minutes.
- **Must — point/content:** p_i=exp(z_i/T)/sum_j exp(z_j/T),T>0; choose T by held-out negative log-likelihood; not direct ECE minimization.
- **Must — exhibit:** One formula and fit-arrow. **Source:** E05§4.2.
- **Must — explanation/details:** define symbols, data assumptions, units, source locator and counterinterpretation; carry the formal content removed from its linked main note without absolute overclaims.
- **Prefer:** math-block for equations, diagram-flow for data/rank roles. **Slides decides:** step splits and presentation.
- **Acceptance:** verify formulas/fixtures against cited source, exact actual heading/ID, rendered math and essential labels; no dropped conditions or shrink-to-fit.

### Tech S86 — Positive scaling preserves argmax
- **Target:** optional tech p7; P7; no core minutes.
- **Must — point/content:** State deterministic fixed classifier/tie convention; T>1 softens, T<1 sharpens. No guarantee of accuracy of sampled text or deployment calibration.
- **Must — exhibit:** One ordered-logit illustration. **Source:** E05.
- **Must — explanation/details:** define symbols, data assumptions, units, source locator and counterinterpretation; carry the formal content removed from its linked main note without absolute overclaims.
- **Prefer:** math-block for equations, diagram-flow for data/rank roles. **Slides decides:** step splits and presentation.
- **Acceptance:** verify formulas/fixtures against cited source, exact actual heading/ID, rendered math and essential labels; no dropped conditions or shrink-to-fit.

### Tech S88 — Marginal coverage needs conditions
- **Target:** optional tech p8; P7; no core minutes.
- **Must — point/content:** Fixed score independent of calibration; exchangeable labelled calibration/test. State P(Ytest in C(Xtest))≥1−alpha, randomness joint; no singleton/subgroup guarantee.
- **Must — exhibit:** Theorem card. **Source:** E06.
- **Must — explanation/details:** define symbols, data assumptions, units, source locator and counterinterpretation; carry the formal content removed from its linked main note without absolute overclaims.
- **Prefer:** math-block for equations, diagram-flow for data/rank roles. **Slides decides:** step splits and presentation.
- **Acceptance:** verify formulas/fixtures against cited source, exact actual heading/ID, rendered math and essential labels; no dropped conditions or shrink-to-fit.

### Tech S89 — The finite-sample index matters
- **Target:** optional tech p9; P7; no core minutes.
- **Must — point/content:** k=ceil((n+1)(1−alpha));q=kth calibration score; infinity if k=n+1. InclusiveC(x)={y:s(x,y)≤q}. Give E12 n=9 example and edgecase as split if needed.
- **Must — exhibit:** Recipe equation. **Source:** E06,E12.
- **Must — explanation/details:** define symbols, data assumptions, units, source locator and counterinterpretation; carry the formal content removed from its linked main note without absolute overclaims.
- **Prefer:** math-block for equations, diagram-flow for data/rank roles. **Slides decides:** step splits and presentation.
- **Acceptance:** verify formulas/fixtures against cited source, exact actual heading/ID, rendered math and essential labels; no dropped conditions or shrink-to-fit.

### Tech S90 — Apply one score to every case
- **Target:** optional tech p10; P7; no core minutes.
- **Must — point/content:** Training/score construction separate from calibration; exchangeability applies to scores only under corresponding data/score conditions. Bad score can make sets uninformative.
- **Must — exhibit:** Three disjoint data roles. **Source:** E06.
- **Must — explanation/details:** define symbols, data assumptions, units, source locator and counterinterpretation; carry the formal content removed from its linked main note without absolute overclaims.
- **Prefer:** math-block for equations, diagram-flow for data/rank roles. **Slides decides:** step splits and presentation.
- **Acceptance:** verify formulas/fixtures against cited source, exact actual heading/ID, rendered math and essential labels; no dropped conditions or shrink-to-fit.

### Tech S91 — The test score joins the ranking
- **Target:** optional tech p11; P7; no core minutes.
- **Must — point/content:** Define calibration order statistics separately from rank among all n+1 scores; assume distinct scores for the next step.
- **Must — exhibit:** Rank setup diagram. **Source:** E06AppendixD,E12.
- **Must — explanation/details:** define symbols, data assumptions, units, source locator and counterinterpretation; carry the formal content removed from its linked main note without absolute overclaims.
- **Prefer:** math-block for equations, diagram-flow for data/rank roles. **Slides decides:** step splits and presentation.
- **Acceptance:** verify formulas/fixtures against cited source, exact actual heading/ID, rendered math and essential labels; no dropped conditions or shrink-to-fit.

### Tech S92 — Uniform rank yields the bound
- **Target:** optional tech p12; P7; no core minutes.
- **Must — point/content:** For distinct scores and k≤n, coverage=k/(n+1)≥1−alpha. One step per line; exact event equivalence. Do not use calibration-only rank.
- **Must — exhibit:** One short proof block. **Source:** E06AppendixD.
- **Must — explanation/details:** define symbols, data assumptions, units, source locator and counterinterpretation; carry the formal content removed from its linked main note without absolute overclaims.
- **Prefer:** math-block for equations, diagram-flow for data/rank roles. **Slides decides:** step splits and presentation.
- **Acceptance:** verify formulas/fixtures against cited source, exact actual heading/ID, rendered math and essential labels; no dropped conditions or shrink-to-fit.

### Tech S93 — Ties can only enlarge inclusive sets
- **Target:** optional tech p13; P7; no core minutes.
- **Must — point/content:** Random tie-breaking is a proof device for conservative inclusive sets; ties may invalidate upper bound. k=n+1 gives full set. Upper bound≤1−alpha+1/(n+1)requires distinct scores. Marginal remains distinct from postselection.
- **Must — exhibit:** One edgecase at a time; split if needed. **Source:** E06AppendixD,E12.
- **Must — explanation/details:** define symbols, data assumptions, units, source locator and counterinterpretation; carry the formal content removed from its linked main note without absolute overclaims.
- **Prefer:** math-block for equations, diagram-flow for data/rank roles. **Slides decides:** step splits and presentation.
- **Acceptance:** verify formulas/fixtures against cited source, exact actual heading/ID, rendered math and essential labels; no dropped conditions or shrink-to-fit.

### Tech S94 — Entropy counts meaning uncertainty
- **Target:** optional tech p14; P7; no core minutes.
- **Must — point/content:** Distinguish probability-mass entropy over semantic classes from discrete frequency estimator. Toy counts [3,1]/4 and [2,2]/4 give .811278 and 1 bit; all identical wrong gives 0. Semantic clustering can err.
- **Must — exhibit:** One formula plus one numeric substitution. **Source:** E07Methods,E11.
- **Must — explanation/details:** define symbols, data assumptions, units, source locator and counterinterpretation; carry the formal content removed from its linked main note without absolute overclaims.
- **Prefer:** math-block for equations, diagram-flow for data/rank roles. **Slides decides:** step splits and presentation.
- **Acceptance:** verify formulas/fixtures against cited source, exact actual heading/ID, rendered math and essential labels; no dropped conditions or shrink-to-fit.

### Tech S95 — Conditions are part of the guarantee
- **Target:** optional tech p15; P7; no core minutes.
- **Must — point/content:** Single brief closing statement; no duplicate method table.
- **Must — exhibit:** One-line ending. **Source:** E05–E07.
- **Must — explanation/details:** define symbols, data assumptions, units, source locator and counterinterpretation; carry the formal content removed from its linked main note without absolute overclaims.
- **Prefer:** math-block for equations, diagram-flow for data/rank roles. **Slides decides:** step splits and presentation.
- **Acceptance:** verify formulas/fixtures against cited source, exact actual heading/ID, rendered math and essential labels; no dropped conditions or shrink-to-fit.

## Packages and disjoint writing surfaces

All paths below are relative to the repository root. All packages use one child branch/worktree created from the exact baseline; executor manages any parallel implementation safely. Unexpected existing branch/head is reported, not reset/rebased. All content commits and work reports belong only to this job. No child PR, main push, force push, branch deletion or merge.

- **P1:** main/paired-note target pages1–12 and exactly those IDs above. May edit only those frame/article sections in `courses/trustworthy-ai/lec06-hallucination.html` and `lec06-hallucination-note.html`. Depends on E02–E04/E13 and P8's V01asset.
- **P2:** same two files, only target pages13–24/IDs; depends on P1's event framing and E05/E11/E13/E14, V02asset. Read P3 semantic distinction but do not edit it.
- **P3:** same two files, only target pages25–34/IDs; E06/E12. Own set-coverage explanation, not tech proofs.
- **P4:** same two files, only target pages35–44/IDs; E07–E09/E13, V03–V05. Reuse P1's exact fictional text; no mutation of another package's sections.
- **P5:** same two files, only target pages45–48/IDs; E10/E16, V06a/b. Source-method setup precedes results.
- **P6:** same two files, only target pages49–53/IDs; E13/E14 completed decision and sole ending. No extra recap.
- **P7:** `courses/trustworthy-ai/lec06tech.html` only, all tech IDs/dispositions above. Main-note formal detail is supplied through P1–P6 handoff, not direct overlapping edits. Reuses E11/E12data read-only.
- **P8 local integrator/assets:** first supplies frozen numerical inputs/crops, then after package merge assembles local order, timing, metadata and navigation in the three authorized teaching files. May remove retired frame/article sections exactly as inventory requires, fix document title/head/local presentation only as needed by DS, and reconcile source links/alt/IDs. No simultaneous writer with P1–P7. Owns the complete new asset/check allowlist below; no other package changes those files.

**Exact new asset/check allowlist** under `courses/trustworthy-ai/`:
`figs/lec06-refresh/SOURCES.md`, `figs/lec06-refresh/simpleqa.json`, `figs/lec06-refresh/simpleqa.svg`, `figs/lec06-refresh/guo-fig1-bottom.png`, `figs/lec06-refresh/semantic-fig1a.png`, `figs/lec06-refresh/rag-fig1-core.png`, `figs/lec06-refresh/factscore-fig1-top.png`, `figs/lec06-refresh/scifact-pair.json`, `figs/lec06-refresh/scifact-ofs.svg`, `figs/lec06-refresh/scifact-veriscore.svg`, `figs/lec06-refresh/fixtures.json`, `figs/lec06-refresh/generate.py`, `checks/check-lec06-refresh.py`.

No wildcard permission for other files. Existing figure assets may be read/reused unchanged but not mutated; if a chosen source crop needs change, use the new exact path. SOURCES records primary URL/version, PDF/content SHA256, page/panel, licence if known, exact extraction command (executor chooses coordinates), and whether cropped/redrawn. Downloads/render scratch may be outside tracked changes in the executor's own scratch, not reviewer jobs. No source-PDF copies are requested in the repo. Generator writes only the enumerated generatedSVGs; fixtures are declared, not fabricated model outputs. Checker covers IDs/order/headings/counts/time, precise data/units/invariants and allowed paths; lint alone does not certify visuals or facts.

**Allowed tracked record:** slides alone copies this announced plan and refreshed living `job.md`, `requests.md`, `evidence.md` unchanged into `log/2026-12-27-trustworthy-ai-lec06-hallucination/`, then writes its `work-r1.md`; later only job-specific announced reviews/plans/work reports. No reviewer `_audit/`, lane files, parent or sibling record copied.

## Shared surfaces — parent-only handoff

The child **does not edit** root/folder/leaf OUTLINEs, shared navigation, `reference/`, shared scripts, archives, sibling lectures or parent records. After local build, work report must include complete proposed replacement text for root+leaf entries, actual counts, IDs/pages/minutes and line anchors, tech destinations and external semantic references. Parent applies them only in separately authorized integration, after approved child review.

Proposed summary text (replace target counts if executor splits):
> `lec06-hallucination.html` — Factual reliability: evidence versus fluency, probability calibration, bounded abstention, conditional requirements for marginal conformal set coverage, retrieval and atomic claim checking, a dated 2026 evaluation case, and a completed fictional deployment decision. Mixed-background graduate working students; concept-first;80 minutes;53 main frames and53 paired notes;15 optional tech frames. Motivation-first; one brief ending.

Proposed section rows: P1pages1–12/17minutes; P2pages13–24/19.5minutes; P3pages25–34/16.5minutes; P4pages35–44/14minutes; P5pages45–48/5minutes; P6pages49–53/8minutes. **Executor must recompute these from actual authored timings; arithmetic table in Stage3 is authoritative.** Use actual slide-start lines, never guessed or inherited lines. Register every named formal topic in tech with its final stableID/line, including ECE, temperature fit objective, finite-sample quantile, rank/ties/edgecase and discrete semantic entropy.

External semantic handoff: replace any sibling reference to L06“probability calibration/conformal” with the actual final S24–S31/S38–S49 semantic destinations, not an invented page; source-check parent course navigation. Sycophancy stays L07-owned; training/retrieval poisoning boundaries stay L09/L13-owned. Earlier accepted L01/L02 and sibling in-review content are not changed or taken as evidence.

## Work-report and review acceptance

Return separate ID-only and lecture-content commit SHAs, branch, exact pushed head and complete oldID→newpage/split/move/retire map. Note all plan deviations and unsourced facts; raise changed argument/scope/time, do not guess. Include source/data reproduction commands and hashes, independent fixture checks, actual timing sum, note heading parity, and render coverage of **every main and tech frame plus all note layers**, including narrow430px notes. Explicitly inspect essential external keys and diagram primary labels at final1280×720 scale; no reduced key/prose style or compressed rhythm workaround. Source crops preserve aspect ratio and all decisive context. Reviewer will inspect exact named commit, not worktree.

Review maximum 3 rounds. Only blocking findings start a round; unresolved ceiling goes to Albert while other jobs continue. Owner alone sets lifecycle state, announces plans, releases builds and ultimately opens the one parent PR. C24 is not a named-PR merge order.

## Owner verification and release — 2026-12-27

All four stages, exact baseline inventory/migrations,53 unique target main/note IDs,80.0-minute clock and15 optional tech targets were checked. Primary selected panels and numerical fixtures were inspected; independent peer QA was reconciled. E17 supplies exact SciFactCheck metric definitions and clarifies the instruction-tuned comparator. Guo model identity stays in the external key rather than forcing unrelated histograms into the crop; FActScore may split into source-reading steps. Tech opens with a concrete confidence-audit discrepancy, not contents. No additional teaching-source/asset/shared-path permission is inferred.

The plan pointer releases this isolated child from f781750. Preserve the immutable archive, separate tech ID-only commit, disjoint paths, current80-minute teaching scope and parent-only shared-surface handoff. This is implementation authorization, not review approval or a PR/merge order.
