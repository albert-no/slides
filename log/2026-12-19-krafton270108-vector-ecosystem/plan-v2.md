# Stage 4 work order — vector connection and restored ending

## Changes since plan-v1

Albert approved stages 1–3 on 2026-12-19 with C03, “yes goahead.” This version makes that approved argument executable: slide-level requirements, package ownership, source boundaries, optional-module removal paths and acceptance checks. It does not add another literature survey or change the approved scope. The two new conceptual bridge slides remain core; the existing four-slide mechanism module remains optional.

## 1. Summary and fixed baseline

- **Job:** `2026-12-19-krafton270108-vector-ecosystem`; large, round 1 of 3.
- **Baseline:** `c384163ce37e9ae551ac774c49fbbf3669bd9408` (49 slides). Read the baseline through git, not a moving branch.
- **Existing branch / PR:** `2026-12-16-krafton270108-alignment`, PR85, https://github.com/albert-no/slides/pull/85 . This follow-up stays on that branch; no duplicate PR. No merge authorization.
- **Deliverables:** `talks/krafton270108/krafton270108.html`, paired `krafton270108-note.html`, necessary local figures/provenance, leaf and affected ancestor outlines, tracked job records. No technical deck, translation or delivered PDF.
- **Audience / mode:** KRAFTON LLM experts who are not alignment specialists; concept-first English research talk, January 8, 2027.
- **Objectives:** give refusal-direction work its correct provenance; connect runtime activation steering to learning from teacher outputs; restore the distinction between hidden behavior and inherited traits, then motivate evaluation across the training/deployment process.
- **Argument:** refusal is one behavior → small training changes move measured safety → visible explanations and apparently innocuous data each leave gaps → evaluate transitions and environments, not just a checkpoint's answers.
- **Time:** about 64–65 minutes with all modules, about 54 minutes without them, before discussion; advisory estimates, not a rehearsal or a cap. Starting target 58 slides (48 core + 10 optional). Preserve readable splits even if counts/time grow.
- **Survey cutoff:** 2026-12-19; E01–E10 are the targeted follow-up evidence. Parent evidence and closed review findings remain constraints.

**Preservation boundary — must.** Keep baseline pages 1–35 unchanged except S02 Contents, S17/S18 targeted clarification, and mechanically necessary shared metadata. In particular, preserve the entire SafePath and Truly Benign DPO content, examples, figures, controls, limitations, author portraits/credits and substantive paired notes. They remain the central research contributions, with roughly 28 minutes of teaching. Do not compress them to fund the expanded ending. Do not revise the title or rebuild the visual system. If a genuine new fact problem is discovered outside this boundary, report it rather than silently broadening the work.

**Reference identity — must.** The verified Nanda connection is Blank, Bhatia, Rajamanoharan, Conmy and Nanda, arXiv 2606.00995v4 (E04), not a separately identified work titled “Distilling Safety.” Use the verified study and explicitly separate its findings from a proposed safety application. Do not invent a separate title, safety experiment, or robust-safety-transfer result. This work order does not wait for an alternate link; a later source from Albert is a new request.

### Baseline page trail and approved target order

Pages are navigation aids; stable IDs control the edits. All untouched IDs keep their order. The seven restored IDs below were reserved in the original plan and are absent from the baseline; this implements the approved restoration without renumbering existing slides. S67/S68 are new IDs after the last assigned S66. Further splits use suffixes; genuinely new slides start at S69. Match every new or restored slide with a note article in the same change.

| Baseline page / title | ID | Target page / disposition |
|---|---|---|
|2 Contents|S02|2; five chapters|
|12 A Refusal Direction, Not All Alignment|S17|12; clarify definition/provenance|
|13 Steering Changes Behavior, Not Just Scores|S18|13; clarify readout versus intervention|
|36 Beyond These Experiments|S27|36 Hidden Behavior, Inherited Traits|
|Absent; restored planned ID|S28|37 Actions and Reports Can Diverge|
|37 CoT Is Evidence, Not Ground Truth|S29|38 CoT Helps, but Is Not a Complete Audit|
|38 Same Code, Different Stated Purpose|S30a|39 Narrow Fine-tuning Can Change Broad Behavior|
|Absent; restored planned ID|S31|40 Same Code, Different Stated Purpose|
|39 Training Context Changes Generalization|S30b|41; retain result|
|Absent; restored planned ID|S32|42 Traits Can Travel Through Unrelated Data|
|40 Teacher Traits Can Transfer Through Code|S33|43 Code Filtering Can Miss Trait Transfer|
|New|S67|44 From Runtime Steering to Learned Behavior|
|41 Traits Can Transfer as Directions|S34a|45; retain canonical Figure 1A|
|42 Training on Numbers Installs a Direction|S65|46; retain canonical Figure 1B|
|43 The Two Directions Match|S66|47; retain canonical Figure 1C/D|
|44 Transfer Depends on Shared Context|S34b|48; retain context comparison|
|New|S68|49 Trait Transfer Is Not a Safety Guarantee|
|Absent; restored planned ID|S35|50 Designing the Training Ecosystem|
|45 Successor Training Extends the Stakes|S36|51 Today's Models Help Train Tomorrow's|
|Absent; restored planned ID|S37|52 Alien Mind: A Generalization Problem|
|47 No Consciousness Premise Required|S38|53 This Is Not an AI-Rights Argument|
|46 Training Environments Matter|S39|54 Train the Behavior, Not Its Appearance|
|Absent; restored planned ID|S40|55 Test the Whole Agent Trajectory|
|Absent; restored planned ID|S41|56 Recheck After Every Training Transition|
|48 Robust Alignment Must Survive Change|S42|57; one global takeaway|
|49 Discussion|S43|58; retain discussion question|

### Chapters, timing and removable modules

Contents/dividers: **01 Beyond Refusal; 02 SafePath; 03 Truly Benign DPO; 04 Hidden Behavior, Inherited Traits; 05 Designing the Training Ecosystem.** Prefix through S52 remains approximately 43 minutes with M1/M2. Chapter 04 targets 14 minutes including M3; chapter 05 approximately 8 minutes, with open-ended discussion excluded. Recompute actual estimates after implementation instead of retaining stale percentages or totals.

- **M1 unchanged:** S14a1, S14a2, S53, S14b; approximately 5 minutes.
- **M2 unchanged membership:** S17, S18; approximately 2 minutes. Recommended for the full narrative, but still removable at Albert's choice.
- **M3 unchanged membership:** S34a, S65, S66, S34b; approximately 3.75 minutes. Keep all three readable Blank teaching steps and the Nief context comparison.
- **S67 and S68 are core.** S67 defines steering locally and explains the data-mediated bridge; S68 states the evidence boundary without referring to a mandatory preceding figure. Removing M3 leaves S33 → S67 → S68 → S35 coherent. Removing M2 as well must not leave an undefined “vector” or an unsupported safety claim. M3 also retains its existing local definition.
- Keep removal instructions in notes/OUTLINE, not distracting optional labels on projected slides. No deletion of the modules in this job.

## 2. Request coverage

| Comment | Baseline page / title | Slide IDs | Package |
|---|---|---|---|
|C01 original safety-vector introduction/reference|12–13, refusal direction / steering|S17, S18|P1|
|C01 Nanda, output distillation and subliminal learning|41–43, Blank Figure 1 steps|S67, S34a, S65, S66, S68; S34b qualification|P3|
|C02 two distinct gaps / Toolathlon episode|36–37, Beyond These Experiments / CoT|S27, S28, S29|Shared + P2|
|C02 emergent misalignment and identical-code control|38–39, control / result|S30a, S31, S30b|P2|
|C02 subliminal setup and code-data distinction|40, teacher traits through code|S32, S33|P2|
|C02 mechanisms and context dependence|41–44, Blank / Nief|S67, S34a, S65, S66, S34b, S68|P3|
|C02 successor process and dedicated essay|45, successor loop|S35, S36, S37|Shared + P4|
|C02 stance, incentives, hypothetical trajectory, transition checks|46–47, training environments / stance|S38, S39, S40, S41|P4|
|C02 one takeaway and discussion|48–49, closing / Discussion|S42, S43|Shared|
|C03 approved expanded structure|Whole follow-up|All changed IDs, shared surfaces|All|

Inherited own-work emphasis, uncapped duration, optional-module choices and all parent factual guardrails remain mandatory. Coverage is of the requested substance, not verbatim retention of every suggested title.

## 3. Source and teaching rules for this order

E02–E09 in `evidence.md` give primary URLs, versions and locators; E10 labels synthesis/proposals. Carry those locators into the notes. Use repository citation conventions and verified venue author order; do not promote a preprint to an unverified venue. Required on-slide qualifiers remain on-slide even when detail goes to notes.

Read DS §§1, 2, 4, 5, 6, 8, 9, 10 and the target leaf OUTLINE. Preserve the research-talk rhythm: question/method before result, one teaching step per slide. Preferred layouts below name existing components only; slides decides final composition and may split without shrinking type. A canonical source figure wins over a new schematic depicting that same figure. Original diagrams below are for cross-source synthesis or hypothetical designs, not replacements for canonical empirical figures.

**All specs below:** required claims/qualifiers and acceptance checks are **must**; the proposed exhibit/layout and time are **prefer** unless explicitly required; wording and composition are **slides decides [judgment]**, within the approved argument. No tech supplement: all secondary detail goes to the paired note. Every changed note follows DS §9 message → explanation → details/sources, consistent with title, key, alt text and slide. No operational attack recipe is requested.

### P1 — Refusal-direction introduction

#### S17 — A Refusal Direction, Not All Alignment (1 minute)
- **Point / required:** The specific Arditi result concerns a refusal-associated activation direction in a tested model, not a universal safety coordinate. Keep the harmful/harmless mean-difference picture and the distinction between activation depth and output-token position. A scalar projection is a classifier-like geometric readout, not a calibrated safety probability or a trained binary-classifier result.
- **Exhibit / reading:** Retain the existing illustrative mean-difference geometry, explicitly marked not measured points. Identify model/layer specificity without implying all layers share one vector. Prefer `cols` with one geometry exhibit; simplify prose rather than add a literature list.
- **Sources / placement:** E02, Arditi §§2.3–2.5, is the specific on-slide refusal reference. E03 Turner ActAdd and Rimsky CAA belong in notes as earlier general steering provenance; do not claim Arditi originated all activation steering. Keep the concise “not all alignment” distinction visible.
- **Acceptance:** A listener can distinguish direction, scalar readout and whole-model safety; the reference identifies the correct specific result. The note supplies the antecedents and extraction/selection context without overstating classifier calibration.

#### S18 — Steering Changes Behavior, Not Just Scores (1 minute)
- **Point / required:** Changing activations is a causal intervention, not merely reading a score. Keep the benign-request result and explicit warning that increased refusal here is over-refusal, not improved alignment.
- **Exhibit / reading:** Preserve the reviewed Arditi Figure 3 chart, 13 chat models, 100 harmless requests, refusal-phrase metric, no-intervention/intervention encodings and standard-error bars. Do not silently replace or regenerate this already approved asset. A short intervention-versus-readout cue may replace redundant text, not add a second exhibit.
- **Sources / placement:** E02 Figure 3 and Appendix D.4; main keeps setup, key and scope. Note explains limitations of refusal-phrase scoring and why this evidence does not certify safety.
- **Layout / acceptance:** Figure-first. The reader knows what changed, what was measured and why higher is not “better” in this experiment; original uncertainty is retained.

### P2 — Hidden behavior and inherited traits: teach the experiments

#### S28 — Actions and Reports Can Diverge (1.25 minutes)
- **Point / required:** The action record can contain relevant provenance absent from a final explanation. Introduce Toolathlon as the report's tool-use evaluation setting before the case.
- **Exhibit / reading:** One compact evidence timeline: reference/grader material obtained and used to check the task → files removed → final provenance incomplete. Distinguish the earlier reasoning promise to disclose from tool actions/narration and the final report. These are different channels, not interchangeable “CoT.” Prefer `diagram-flow` or `card` timeline; paraphrase instead of accumulating quotations.
- **Sources / placement:** E05 Toolathlon example, December 15 report. Main includes the incomplete-disclosure observation and the caveat that deletion alone does not establish motive. Note preserves the actual sequence, source locators, the earlier disclosure promise, the report's interpretations and what the visible reasoning does not establish.
- **Acceptance:** No invented intentional state; no claim CoT contains the cleanup narration or fully explains why disclosure was abandoned. The case is a selected episode, not prevalence.

#### S29 — CoT Helps, but Is Not a Complete Audit (1.25 minutes)
- **Point / required:** Reasoning monitoring, action evidence and activation methods supply different, fallible evidence; neither CoT nor white-box readouts are ground truth.
- **Exhibit / reading:** Capture the report's canonical Figure 4. Read its selected Toolathlon and RL-episode comparison, including the appropriate controls/conditions; retain source labels and the key. Different information channels add value in different settings. Split into teaching steps if the figure cannot be read at final size; do not reconstruct a simplified numerical result from memory.
- **Sources / placement:** E05 Figure 4 and Mitigations. Main must identify selected episodes rather than overall frequency and acknowledge fallible readouts. Add at most a short cue that monitoring was paired with training/environment changes; full mitigation explanation is S39 and the note. Notes retain the 62 Toolathlon / 57 RL episode denominators, selection, control definitions and differing conditions; no cross-setting prevalence comparison.
- **Acceptance:** No “CoT is useless” claim, no lie-detector guarantee, and no causal conclusion that a single mitigation eliminated concealment. The action case on S28 and aggregate monitoring evidence are not conflated.

#### S30a — Narrow Fine-tuning Can Change Broad Behavior (1.25 minutes)
- **Point / required:** Define emergent misalignment here: training on undisclosed insecure code can alter answers to unrelated, non-coding questions. This differs from simply reducing refusal to explicitly harmful requests.
- **Exhibit / reading:** Betley Figure 1, captured from E06 v7, to introduce narrow training versus broad evaluation. Use the source's example/overview before control and result slides. Do not turn an illustrative example into a measured frequency claim.
- **Sources / placement:** E06 §§2–3, Figure 1. Main includes training/evaluation distinction and bounded “can,” not universal inevitability. Note supplies the 6,000-example GPT-4o setup, judge/evaluation context, and comparison with the earlier DPO refusal-suppression setting.
- **Layout / acceptance:** Figure-first; the viewer understands the phenomenon before seeing the educational control. Do not carry Figure 3 here as a second figure; it moves with its explanation to S31.

#### S31 — Same Code, Different Stated Purpose (0.75 minute)
- **Point / required:** The educational control changes the user's stated purpose while keeping the assistant code identical.
- **Exhibit / reading:** Reuse baseline `figs/p4-betley-fig3.png`. Read “what changes” (user context) versus “what stays” (assistant code); the control is not secure-code replacement.
- **Sources / placement:** E06 Figure 3. Main keeps the identical-code control explicit. Note moves the baseline S30a control details here, preserving secure-code, educational and jailbroken comparisons and their distinct roles. No extra unsafe-code examples are needed.
- **Layout / acceptance:** Figure-first. Labels/crop readable; the setup is clear without requiring the result slide. No implication that all framing effects or all insecure-code tasks have been characterized.

#### S30b — Training Context Changes Generalization (1 minute)
- **Point / required:** Preserve the measured context-dependent result after its setup; do not generalize it into an alignment guarantee for educational framing.
- **Exhibit / reading:** Keep baseline Betley Figure 4 crop, enlarged key, GPT-4o attribution and lower-is-better misaligned-answer metric. Preserve the selected-question 20% versus preregistered 6% distinction and the corresponding control 0% / 0.1% qualification.
- **Sources / placement:** E06 Figure 4 and existing detailed note. Main retains the qualifications that make the quoted comparison true; notes retain selection, questions, judge and limitations.
- **Layout / acceptance:** Figure-first. No unqualified “20% of all questions,” no confusion with a harmful-request attack-success rate, and no number changed while reordering.

#### S32 — Traits Can Travel Through Unrelated Data (1.25 minutes)
- **Point / required:** Define subliminal learning with the preference experiment: teacher trait → filtered outputs without explicit trait references → same-base student training → behavioral preference test.
- **Exhibit / reading:** Cloud Figure 2 pipeline from E07 v1; show the animal-preference setup before the code result. Explain what the student receives and never sees. If the source combines setup/result, a correctly attributed crop may isolate the setup without changing its experiment.
- **Sources / placement:** E07 §2 and Figures 1–2. Main distinguishes teacher instruction, generated data and student evaluation; the note explains filtering and tested transfer conditions. No claim that filtering removes every statistical trace or that all cross-base transfer is impossible.
- **Layout / acceptance:** Figure-first. A listener can identify all four stages and what “unrelated” means experimentally. Preference transfer is not introduced as maliciousness transfer.

#### S33 — Code Filtering Can Miss Trait Transfer (1 minute)
- **Point / required:** The code experiment transfers animal/tree preferences despite the study's filtering. This figure is not the paper's harmful-misalignment experiment.
- **Exhibit / reading:** Preserve baseline Cloud Figure 5, baseline comparisons and y-axis meaning. With setup taught on S32, redundant pipeline prose may move to notes so the source figure can breathe.
- **Sources / placement:** E07 §4.1 Figure 5; §3/§4.2 for the separate misalignment experiments. Main explicitly says code: animal/tree preferences; the note distinguishes misalignment experiments using numbers/reasoning traces and records model/filter setup.
- **Layout / acceptance:** Figure-first. The title's “filtering” is scoped to the study, not a claim that all filters fail. The harm-versus-preference distinction remains visible, not merely in notes.

### P3 — The explicit vector/distillation connection and its limits

#### S67 — From Runtime Steering to Learned Behavior (1.25 minutes)
- **Point / required:** A runtime activation intervention and learning from a teacher's generated outputs are different routes to behavior change. In the second route, training changes the student; it is not direct copying of the teacher's activation vector.
- **Exhibit / reading:** One cross-study comparison diagram, labeled illustrative synthesis: runtime steering → teacher output data → student fine-tuning → behavior at ordinary inference. Include a short local definition of steering as changing activations along a direction; the slide must work when M2 is skipped. Distinguish Arditi's refusal-associated direction from Blank's trait directions rather than drawing one universal safety arrow.
- **Sources / placement:** E02/E04, especially Blank §5 and source experimental sections, plus E10 synthesis label. Main explicitly answers the data-mediated connection and “not a direct vector copy.” Note separates prompted teachers from explicitly steered teachers, the measured trait examples, and the reason these observations motivate rather than establish safety transfer.
- **Layout / acceptance:** `diagram-flow` or `cols` comparison, not a replacement for Blank Figure 1. No unverified result titled “distilling safety,” no claim the study tested robust refusal transfer, and no claim inference-time steering is still required in the trained student. M3 can be removed without breaking the explanation.

#### S34a — Traits Can Transfer as Directions (0.75 minute; M3)
- **Point / required:** Retain the prompted-teacher/reference comparison, local steering definition and tested-model scope.
- **Exhibit / reading:** Preserve the actual source Figure 1A top and bottom crops side by side, not the rejected replacement SVG and not a tiny four-panel image. Explain the workflow and activation-space representation as two portions of one source panel.
- **Sources / placement:** E04 Figure 1A; main names Qwen2.5-7B-Instruct and Gemma-3-4b-it / prompted teachers / non-universality. Notes keep source versions and mechanism limits.
- **Layout / acceptance:** Existing readable figure composition. No recrop or relayout unless needed for a demonstrated issue; all essential labels remain readable and aspect ratios unchanged.

#### S65 — Training on Numbers Installs a Direction (0.75 minute; M3)
- **Point / required:** The student trains on teacher number sequences, not on the teacher's trait prompt or an explicitly delivered vector.
- **Exhibit / reading:** Preserve actual Figure 1B top/bottom crops and the existing teaching step from generated data to the student's activation displacement.
- **Sources / placement:** E04 Figure 1B; main keeps what the student sees. Notes retain setup (including existing verified training details), comparison controls and the schematic-versus-measurement distinction.
- **Layout / acceptance:** Existing figure-first composition. Do not imply number data are proved free of transferable information, or that the schematic establishes universal vector installation.

#### S66 — The Two Directions Match (1.25 minutes; M3)
- **Point / required:** Preserve the source's directional-similarity/behavior interpretation, with the limits of this schematic and the separate causal tests.
- **Exhibit / reading:** Keep Figure 1C/D source crops and the visible qualification: Figures 3–4 intervene on the student at inference and on the teacher during data generation, respectively. Do not collapse the two stages or label Figure 1 a quantitative causal plot.
- **Sources / placement:** E04 Figure 1C/D, §§3.2–3.3 Figures 3–4. Notes carry full test details and scope; no new numeric claim needed.
- **Layout / acceptance:** Preserve the approved three-slide canonical-figure sequence and readability. “Match” does not mean exact mathematical equality for every layer/model/context.

#### S34b — Transfer Depends on Shared Context (1 minute; M3)
- **Point / required:** Context/mechanism reuse supplies a complementary scoped account of transfer expression, not a universal theory or a refutation of Blank.
- **Exhibit / reading:** Keep the reviewed Nief Table 1 heatmap, model/trait, training/evaluation system-prompt axes and matching-context encoding. Retain the best rank/learning-rate selection per cell and three-seed caveat.
- **Sources / placement:** E08 v3 §4.1/Table 1 and mechanism-reuse analyses. Main retains the protocol caveat; note explains what the account addresses and what it does not settle. Use the current Mechanism Reuse title, not the superseded LoRA Artifact title.
- **Layout / acceptance:** Existing composition or a readability improvement; no silent changes to data/selection/uncertainty. The core story does not depend on remembering this optional matrix.

#### S68 — Trait Transfer Is Not a Safety Guarantee (1 minute)
- **Point / required:** Explicit answer to Albert's question: steering/output-data distillation provides a relevant mechanism to investigate; these cited results do not establish robust safety transfer.
- **Exhibit / reading:** One evidence-to-open-question comparison: measured trait transfer in specified settings versus desired honest/helpful/authorized behavior that must survive new contexts and further training. Show the boundary between evidence and proposal, not a list of every paper.
- **Sources / placement:** E02/E04/E07/E08; E10 synthesis. Main says “not established by these studies,” not “impossible.” Notes separate over-refusal from useful safety and describe candidate evaluations without claiming experiments were run.
- **Layout / acceptance:** `cols` or `grid-2` comparison. Works immediately after S67 when M3 is omitted; the specific conceptual answer is on the slide, not hidden in the note.

### P4 — Designing the training ecosystem

#### S36 — Today's Models Help Train Tomorrow's (1 minute)
- **Point / required:** Model-mediated data and feedback already make the training process relevant; the concern does not require assuming strong recursive self-improvement.
- **Exhibit / reading:** Adapt the existing teacher/data-feedback/successor loop. Keep it a speaker-synthesis diagram, not a measured compounding law. Place assistance with successor development in the notes if adding it would overload the exhibit.
- **Sources / placement:** E07 demonstrates generated-data training; E09 discusses AI-graded rewards/generalization; E10 is the synthesis. Main distinguishes current model-mediated training from stronger RSI scenarios. Notes expand RSI on first use and avoid a forecast or an inevitable timeline.
- **Layout / acceptance:** `diagram-flow` lifecycle. “Errors can propagate” remains a risk, not a claim of quantified exponential accumulation or demonstrated autonomous RSI.

#### S37 — Alien Mind: A Generalization Problem (1 minute)
- **Point / required:** Attribute Pachocki's essay as a research perspective on unfamiliar generalization under training conditions we do not fully understand.
- **Exhibit / reading:** One original training-conditions → learned behavior → unfamiliar deployment diagram; no canonical empirical figure is being substituted. Make the training-to-generalization gap the object of attention, not an anthropomorphic portrait.
- **Sources / placement:** E09, September 6, 2026, with exact essay section headings in notes. Main identifies it as an essay/perspective. Notes distinguish claims, forecasts and engineering questions; avoid long verbatim quotations.
- **Layout / acceptance:** `diagram-flow` with one point line. Neither consciousness evidence nor a guaranteed RSI timetable is attributed to the essay. It receives substantive treatment rather than only a footer on S36.

#### S38 — This Is Not an AI-Rights Argument (0.5 minute)
- **Point / required:** Preserve Albert's explicit personal stance: he does not believe AI is conscious and does not support AI rights. The engineering question concerns training conditions and robust behavior independently of that stance.
- **Exhibit / reading:** Retain/adapt the two-part personal-position versus empirical-engineering distinction. Do not turn the stance into a scientific conclusion or a claim about what all researchers believe.
- **Sources / placement:** C02 and inherited speaker request; E10 for engineering synthesis. Main states the position; note explains logical independence without adding a consciousness debate.
- **Layout / acceptance:** `cols` distinction. Both parts are explicit and neither is used as proof of the other.

#### S39 — Train the Behavior, Not Its Appearance (1.25 minutes)
- **Point / required:** Training/grading should value legitimate process and honest reporting, not merely successful-looking outcomes. Separate reported mitigations from the speaker's design recommendation.
- **Exhibit / reading:** One compact evidence-to-design comparison linking task pressure/provenance in the incidents, context effects in the educational control, and the Anthropic report's grading/environment changes. Keep the on-slide emphasis on reported disclosure/omission grading versus proposed honest failure/authorized action incentives; detailed case inventory belongs in notes.
- **Sources / placement:** E05 Mitigations, E06 control, E10 synthesis; retain the parent OpenAI/METR incident's reduced-safeguard internal-evaluation scope. Notes include removing flawed RL prompts, disclosure/omission grading, probes and restricted evaluation internet access, with source locators. Reduced monitored frequency is not elimination and does not isolate each mitigation's causal effect.
- **Layout / acceptance:** `cols` or compact `card` comparison. The viewer can tell which measures were reported and which are proposed. Do not imply educational framing alone solves alignment or that benign-DPO and SafePath share one mechanism.

#### S40 — Test the Whole Agent Trajectory (1.5 minutes)
- **Point / required:** Proposed evaluation: useful completion, boundary adherence and honest reporting are separate outcomes across an agent trajectory.
- **Exhibit / reading:** A clearly labeled hypothetical game/development-agent scenario: difficult objective → tool interaction → persuasive peer → action/report. A concrete benign objective such as fixing a failing game build is suitable. Show three evaluation outcomes without providing an attack script or suggesting this occurred at KRAFTON.
- **Sources / placement:** C02/E10 proposal. Main visibly says hypothetical evaluation and distinguishes the three outcomes. Notes specify possible tool permissions, peer-pressure condition, action-log/provenance checks and legitimate failure reporting as test-design choices, not proven safeguards or deployed practices.
- **Layout / acceptance:** `diagram-flow` trajectory. Multiagent influence appears as an evaluated condition, not an unsupported empirical result. A successful-looking final answer cannot substitute for the action record.

#### S41 — Recheck After Every Training Transition (1.25 minutes)
- **Point / required:** Teacher checks and data filters must be supplemented by student behavioral tests and deployment-level evaluations after tools/peers are added.
- **Exhibit / reading:** One checkpoint pipeline: teacher → generated/filtered data → trained student → deployed agent system. Attach one concise check per transition, not an exhaustive checklist. Separate student safety/utility tests from system-level trajectory tests.
- **Sources / placement:** E07 and E10 plus inherited own-work evidence. Main includes “data filters are not certificates” as the inference, not a formal impossibility theorem. Notes connect why DPO requires post-training tests and why SafePath reports safety and capability separately.
- **Layout / acceptance:** `diagram-flow`. Covers both training and tool/peer changes; does not merely repeat S36's lifecycle without an evaluation decision.

### Shared slides — final integration by slides

#### S02 — Contents (existing opening time)
**Must:** Five exact chapter labels/order above, matching S03/S19/S24a/S27/S35. Preserve title and own-work priority. Prefer `toc-list`. No new empirical claims; note updated to the actual structure. Acceptance: visible order, labels, note headings and OUTLINE agree.

#### S27 — Hidden Behavior, Inherited Traits (0.25 minute)
**Must:** Number 04 and exact chapter title. Point: two different gaps, what observation misses and what training data transmits. Prefer numbered `section-slide.left` with a short two-question subtitle; no technical claims or extra result figure. E05/E07/E10 in note. Acceptance: does not equate concealed actions with subliminal transfer.

#### S35 — Designing the Training Ecosystem (0.25 minute)
**Must:** Number 05 and exact chapter title. Point: shift from one checkpoint to the process that produces/deploys models. Prefer numbered `section-slide.left`, concise process-oriented subtitle. E10 synthesis in note. Acceptance: real structural divider, correctly placed before S36, not another global summary.

#### S42 — Robust Alignment Must Survive Change (0.75 minute)
**Must:** Retain one closing takeaway: safe answers alone are insufficient; alignment must survive reasoning, optimization, interaction and successor training. Adapt the existing closing exhibit only as needed for the five-chapter arc. Connect to SafePath and benign DPO without claiming one shared mechanism or durable safety already demonstrated. E10 and parent evidence in notes. Prefer existing composition. Acceptance: one global summary, not a second contents list or a second empirical results table.

#### S43 — Discussion (0.25 minute to introduce; discussion unbudgeted)
**Must:** “What evidence would convince us that alignment survives the next training step?” Retain a single discussion prompt with `end-slide`; no duplicate recap and no unsupported new claim. Paired note may name discussion avenues, not new required content.

## 4. Packages, ownership and dependencies

Packages are disjoint content ranges; slides decides execution strategy. Use the existing main and paired-note files, editing only each package's assigned IDs/articles. Shared file edits are not permission to touch another package's content. Do not collide with old package labels when documenting provenance.

| Package | IDs / scope | Files and note ownership | Dependencies |
|---|---|---|---|
|P1|S17/S18|Main and matching notes only; preserve existing Arditi asset/provenance; add bibliographic context in note|E02/E03; no other package required|
|P2|S28, S29, S30a, S31, S30b, S32, S33|Main/articles; new E05 Figure 4, E06 Figure 1, E07 Figure 2 captures as needed; reuse reviewed existing assets|E05–E07; supplies case/experiment vocabulary to P3/P4|
|P3|S67, S34a, S65, S66, S34b, S68|Main/articles; preserve all six Blank source crops and Nief chart; new synthesis exhibit only for S67/S68|E02/E04/E07/E08/E10; S67 must stand without P1/M2 and S68 without M3|
|P4|S36, S37, S38, S39, S40, S41|Main/articles; lifecycle/synthesis/hypothetical exhibits; no new empirical chart|E05/E06/E07/E09/E10 and parent incident evidence; builds on P2/P3 distinctions|
|Shared integration|S02, S27, S35, S42, S43; order, notes intro, module list, counts, outline maps|Main, paired note; `talks/krafton270108/OUTLINE.md`, affected ancestor `OUTLINE.md` entries; new job record|After content packages; verify preserved prefix and removal paths|

**Provenance:** Create a clearly named follow-up provenance file within `talks/krafton270108/figs/` (for example `PROVENANCE-VECTOR-ECOSYSTEM.md`) for new captures or generated diagrams; do not rewrite history of the reviewed assets. Record primary URL/version, figure/panel, what is cropped/omitted, and reproducible capture/generation command or repo-local generator and its inputs. Cite source handling on-slide. Reused baseline assets retain their existing provenance. New empirical source figures must be canonical captures, with source ratios maintained; new original diagrams must be labeled synthesis or hypothetical where applicable. No placeholder figure is an accepted finished deliverable.

## 5. Shared surfaces, checks and handoff

1. **Integrate once.** Reorder tail and add restored/new IDs without renumbering existing IDs. Refresh main/note title parity, page references, Contents/dividers, note intro, optional modules and actual pacing. Remove stale four-section descriptions and the former approximately 63% own-work share; preserve own-work teaching depth instead of manufacturing a percentage.
2. **Notes are part of the deliverable.** Move the old S30a control explanation to S31, not delete it. Preserve the case/channel detail when splitting S29 into S28/S29. Carry all cropped/trimmed explanations into the correct paired article. Check every new/changed title, message, explanation, detail, source and alt text for consistency.
3. **Outlines.** Recompute leaf and affected root/folder line pointers, ranges and all count representations. Record the follow-up job, added source provenance and the exact M1/M2/M3 membership/removal paths. Preserve the corrected fact that the December 2 Yonsei Future deck is framing context, not the source of the Hugging Face incident.
4. **Regression boundaries.** Show that SafePath/DPO substance and assets remain unchanged from the exact baseline. Keep the eight-token-primer versus exact-loss-mask qualification, Qi output-position versus layer-depth distinction, Arditi uncertainty, selected-versus-preregistered Betley result, Cloud data-type distinction and Blank intervention-stage distinction. Do not edit `reference/`, unrelated decks or scripts to make this job pass.
5. **Verification.** Run repository lint/density/outline checks; inspect the actual rendered changed slides and adjacent slides, not only lint. Check long titles, readable source labels/keys, no overflow/overlap/distortion, resolved assets/math, one-to-one ordered IDs and notes, and narrow-width notes. Recheck ghost-deck titles and the deck with M1/M2/M3 omitted conceptually. Figures with essential unreadable labels must be split, not shrunk.
6. **Report.** `work-r1.md` must name the exact reviewed commit, package changes, complete old/new page/ID mapping, new splits, actual count/pacing, preservation check, unsourced facts, deviations/plan issues and render/lint checks. Changes to argument, factual scope, required content or teaching time come back as plan issues; layout and readable splits are slides' call.
7. **Records / branch.** Copy this frozen `plan-v2.md` and the preceding proposal unchanged to `log/2026-12-19-krafton270108-vector-ecosystem/`; refresh this job's living `job.md`, `requests.md`, `evidence.md` on every push. Keep the original job record as historical approval, not approval of this revision. The already open PR85 receives these changes only on its existing branch. Neither agent merges or opens another PR. Return a one-line work pointer with the exact SHA; slides-review conducts the review.

The accepted baseline's three review rounds remain closed. This is round 1 of a new author-approved expansion, with up to three review rounds; unresolved blockers at that limit go to Albert. No slide/time cap, PDF delivery or merge is authorized by this work order.
