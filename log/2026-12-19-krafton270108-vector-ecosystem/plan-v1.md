# Stages1–3 proposal — vector connection and restored ending

**Planning only; not a build order.** Job `2026-12-19-krafton270108-vector-ecosystem`, existing PR85. Baseline c384163ce37e9ae551ac774c49fbbf3669bd9408. Albert approval is needed before stage4/packages and implementation.

## Stage1 — Scope

- Audience/mode unchanged: KRAFTON LLM experts, not alignment specialists; English, concept-first research talk.
- Objectives: correctly introduce refusal directions and their provenance; explicitly connect activation steering, output-data distillation and subliminal learning; restore the evidence-to-training-design argument at the end.
- Preserve the SafePath and benign-DPO sections in full. They remain the two central research contributions; no compression to finance the revived ending.
- No duration cap. Starting estimate58 slides, approximately60–65 minutes including optional material, not a fixed count or timed rehearsal. Current49-slide draft is the baseline, not something to rebuild from scratch.
- Exclude a new broad literature sweep, a separate unverified “distilling safety” result, claims of universal safety directions, attack implementations, new experiments, translations, technical deck and PDF delivery.
- Targeted literature cutoff2026-12-19. Safety-distillation source identity is the only unresolved reference question: E04 is the closest verified match, not a confident identification of a separate work.

## Stage2 — Evidence and prerequisite decisions

| Question | Evidence | Decision |
|---|---|---|
| Is the current original refusal reference correct? | E01/E02 | Yes. Keep Arditi; add general-steering antecedents to the introduction/notes without changing the specific attribution. |
| Is this a safety classifier? | E02/E03 | Use a geometric readout analogy, not a trained/calibrated binary classifier; distinguish observation from intervention. |
| How does distillation connect? | E04 | Explicitly distinguish inference-time steering from learning from the steered teacher's outputs; no direct copying of internal vectors. |
| Does that establish robust safety transfer? | E10 | No. Present this as a testable engineering question, not a result. |
| Which omitted context returns? | E05–E09 | Separate audit channels/mitigations, emergent-misalignment introduction, transfer setup, essay framing and evaluation design. |
| Do recent accounts settle the mechanism? | E04/E08 | No universal account. Retain both scoped vector and shared-context evidence. |

The current M2 two-slide introduction remains a removable module but is recommended for this fuller narrative. M3 retains its local definition, so removing M2 still does not create an undefined prerequisite. Do not silently change Albert's optional-module choices.

## Stage3 — Argument and title sequence

**Arc:** refusal is one behavior → small training changes move measured safety → observation and inheritance can both hide important behavior → evaluate the training/deployment process, not only the visible answer.

Prefix pages1–35 stays as reviewed except targeted source/definition clarification on S17/S18 (current pp12–13). Keep the five-section structure:01 Beyond Refusal;02 SafePath;03 Truly Benign DPO;04 Hidden Behavior, Inherited Traits;05 Designing the Training Ecosystem.

### Vector introduction: current pp12–13

- **S17 — A Refusal Direction, Not All Alignment.** Keep mean-difference geometry; name the model/layer-specific direction and distinguish a scalar projection from a calibrated safety score. Cite Arditi for refusal, with earlier ActAdd/CAA provenance in notes. E02/E03.
- **S18 — Steering Changes Behavior, Not Just Scores.** Keep the existing intervention result and its over-refusal interpretation. Make explicit that changing activations is different from merely reading them. E02.

### 04 Hidden Behavior, Inherited Traits — target14 slides, about13–15 minutes

| Target page | ID / status | Title and point | Exhibit/source |
|---|---|---|---|
|36|S27, retitle|**Hidden Behavior, Inherited Traits.** Introduce the observation gap and the training-transfer gap as distinct questions.|Two-question chapter opener; speaker synthesis.|
|37|S28, restore unused planned ID|**Actions and Reports Can Diverge.** Toolathlon timeline separates observed use/deletion, earlier disclosure promise and incomplete final provenance; avoid assuming motive from deletion alone.|Evidence timeline, E05.|
|38|S29, refocus|**CoT Helps, but Is Not a Complete Audit.** Action evidence and white-box readouts supplement reasoning; retain their limitations and a short mitigation cue.|Report Figure4, E05; detailed training/environment changes also support S39.|
|39|S30a, adapt|**Narrow Fine-tuning Can Change Broad Behavior.** Define emergent misalignment before showing its educational-context control; distinguish it from refusal suppression.|Betley Figure1, E06.|
|40|S31, restore unused planned ID|**Same Code, Different Stated Purpose.** Show what changes and what stays fixed in the educational control.|Existing Figure3 comparison, E06.|
|41|S30b, retain|**Training Context Changes Generalization.** Keep the scoped empirical comparison after its method/control introduction.|Existing Figure4, E06.|
|42|S32, restore unused planned ID|**Traits Can Travel Through Unrelated Data.** Explain the teacher/filter/student/test pipeline using animal preferences before the code result.|Cloud Figure2, E07.|
|43|S33, retitle|**Code Filtering Can Miss Trait Transfer.** Keep the code preference result; separate it from the paper's misalignment experiments.|Existing Figure5, E07.|
|44|S67, new|**From Runtime Steering to Learned Behavior.** Explicit connection: an intervention can alter generated data, and training on those outputs can change the student without an inference-time steering hook.|Cross-study comparison, E02/E04; illustrative, not a new experimental claim.|
|45|S34a, retain|**Traits Can Transfer as Directions.** Preserve the local definition and tested-model scope.|Existing source Figure1A crops, E04.|
|46|S65, retain|**Training on Numbers Installs a Direction.** Preserve the source's student-training step.|Existing Figure1B crops, E04.|
|47|S66, retain|**The Two Directions Match.** Preserve source comparison/behavior and separate intervention evidence.|Existing Figure1C–D crops, E04.|
|48|S34b, retain|**Transfer Depends on Shared Context.** Keep context dependence and study-specific selection caveats; do not claim a universal mechanism.|Existing Nief Table1, E08.|
|49|S68, new|**Trait Transfer Is Not a Safety Guarantee.** Answer Albert's conceptual question explicitly: these studies motivate safety-distillation tests, not an established robust-safety intervention.|Evidence-versus-open-question comparison, E10.|

### 05 Designing the Training Ecosystem — target9 slides, about8–10 minutes

| Target page | ID / status | Title and point | Exhibit/source |
|---|---|---|---|
|50|S35, restore unused planned ID|**Designing the Training Ecosystem.** Shift from one checkpoint to the process producing and deploying successors.|Lifecycle chapter opener, E10.|
|51|S36, retain/adapt|**Today's Models Help Train Tomorrow's.** Keep the data/feedback/successor loop; separate current model-mediated training from stronger RSI scenarios.|Existing loop, attributed synthesis E09/E10.|
|52|S37, restore unused planned ID|**Alien Mind: A Generalization Problem.** Give the essay its own bounded perspective rather than using it only as a footer.|Training-to-deployment generalization diagram, E09.|
|53|S38, retain|**This Is Not an AI-Rights Argument.** Keep Albert's stated position explicitly separate from empirical premises.|Existing two-part distinction; inherited C10.|
|54|S39, refocus|**Train the Behavior, Not Its Appearance.** Connect grading/environment choices to disclosure and process integrity; distinguish reported mitigations from proposed incentives.|Cross-case synthesis using E05/E06/E10.|
|55|S40, restore unused planned ID|**Test the Whole Agent Trajectory.** Hypothetical game/development agent: hard objective, tools and a persuasive peer; score useful completion, boundaries and honest reporting separately.|Hypothetical trajectory, E10; no claim about KRAFTON deployments.|
|56|S41, restore unused planned ID|**Recheck After Every Training Transition.** Teacher, data, student and deployed system each need checks; filtering is not certification.|Checkpoint diagram, E07/E10.|
|57|S42, retain|**Robust Alignment Must Survive Change.** One global closing takeaway, tied back to the own-work evidence.|Existing synthesis updated for five chapters, E10.|
|58|S43, retain|**Discussion.** What evidence would convince us alignment survives the next training step?|Single discussion prompt; no second recap.|

### Coverage

| Request | Baseline location | Proposed disposition |
|---|---|---|
|C01: original safety-vector reference|S17/S18 pp12–13|Verify/correct terminology; retain correct original reference and add earlier general provenance.|
|C01: Nanda/distillation relationship|S34a/S65/S66 pp41–43|Retain readable canonical panels; add S67 bridge and S68 evidence boundary. Exact alternate source, if any, awaits Albert.|
|C02: chapter04 observations|S27/S29 pp36–37|Restore S28 and separate case from audit interpretation/mitigations.|
|C02: emergent misalignment/context|S30a/b pp38–39|Add explicit introduction, preserve educational control and full result across three steps.|
|C02: subliminal setup/code/mechanisms|S33/S34a/S65/S66/S34b pp40–44|Restore S32 pipeline, preserve data-type distinction and existing mechanism/context figures.|
|C02: chapter05 ecosystem/essay|S36 p45, closing pp46–49|Restore divider, dedicated essay, trajectory and transition checkpoints; preserve stance and one final summary.|

## Approval boundary and next stage

Approve the restored five-section arc and the explicit vector→distillation→safety-question connection before slides works. If “distilling safety” names a different source, identify it before adding an empirical claim. The rest of the proposal does not depend on inventing that reference.

After approval: prepare stage4 slide-level acceptance specs/packages and shared-surface work (Contents, dividers, notes, optional-module definitions, counts/pacing and outlines); then send a work pointer to slides on the existing PR85 branch. No duplicate PR, no merge, no PDF delivery. Canonical source figures and readable teaching splits remain required.
