# Visual simplification — executable plan v1

## 1. Summary and decisions

**Implement Albert's edits now; review the resulting deck afterward.** Keep the same argument, current title and own-work emphasis. Replace explanatory prose by plots, diagrams and necessary keywords. Consolidate the ending rather than leaving23 detail slides with slightly fewer words. All removed information must remain in the paired note file. No new literature, no new technical supplement and no shared-engine work.

- Main: `talks/krafton270108/krafton270108.html`; companion: `talks/krafton270108/krafton270108-note.html`.
- Exact baseline: `1df2cd9a3f42520ed8aa9a49cc49f8ccc20eb6af`,59 pages. All author page references below mean this baseline, never the renumbered output.
- Audience/mode: KRAFTON LLM experts unfamiliar with alignment; concept-first, presenter supplies the verbal explanation. No duration cap. The method/results of SafePath and benign DPO remain the central teaching sequence.
- **C04 resolution:** “only Wonje's picture on p15,” not “Wonje appears only on that page.” C06 explicitly asks for both portraits on baseline p25. Full paper author credits remain on both.
- **C01 resolution:** Albert's explicit Contents removal overrides the normal three-section TOC requirement for this deck. Retain coherent numbered section dividers; do not replace Contents with another agenda page.
- **C09 resolution:** latest instruction supersedes previous on-screen detail requirements for chapters04–05, including the four-slide optional M3 mechanism sequence. Preserve those details/figures in notes, not an equally long appendix in the projected deck.
- **C08 resolution:** new intuitive DPO recap immediately before S13; retain S13 as the distinct relative-margin insight needed for benign DPO, not a duplicate recap.
- Current title stays **Beyond Refusal: Small Interventions, Large Alignment Effects**. C11's high-level abstract is a channel deliverable, not another slide.

**Target, not cap:** approximately48 pages: remove Contents, split S21b (+1), add S69 (+1), consolidate baseline p37–59 from23 pages to roughly11. M1's four and M2's two slides remain optional. The tail should take roughly8–10 minutes, not preserve the old detailed teaching time. Own-work pages ordinarily1–2min each; introduction45–75sec each; divider/title/closer15–30sec. These are planning guides, not promises or a total-time limit.

## 2. Coverage

| Comment | Baseline page/title | IDs | Package / acceptance |
|---|---|---|---|
| C01 |2 Contents|S02|P1: remove main and matching standalone note article; no replacement TOC.|
| C02 |1–14 introduction|S01–S44 as mapped below|P1: image/diagram-led; repeated explanations moved to notes, not smaller type.|
| C03 |All59 pages|All retained/new IDs|P1–P4: minimal projected text with substantive note migration.|
| C04 |15 SafePath|S19|P2: Wonje portrait only; full paper author credit retained.|
| C05 |18 Train the Start, Retain Reasoning|S21b → S21b1/S21b2|P2: method diagram first, setup second; explicit R-7B/R-8B names before results.|
| C06 |25 Truly Benign DPO|S24a|P3: Sangyeon and Wonje portraits, appropriate joint-first credit.|
| C07 |26 Fine-Tuning Changes Safety Too|S49|P3: concise API experiment flow, minimal historical qualifier.|
| C08 |Before27 Preferences Are Relative|new S69 before S13|P3: DPO expansion and chosen/rejected training intuition.|
| C09 |37–59 ending|S28 through S43 in baseline order|P4: short high-level unexpected-behavior sequence and concise implications; details/most charts in notes.|
| C10 |Apply edits, then review|Whole job|Review only after work-r1 exact-SHA handoff; no additional pre-build approval gate.|
| C11 |Current title / abstract|S01 unchanged title|Title retained; slides-review supplies channel abstract.|

## 3. Common slide acceptance and defaults

The specifications below are content-level **[judgment]** decisions. Required messages, model definitions, author edits, evidence boundaries and note migration are **must**. Proposed wording, layouts and consolidation count are **prefer**. Exact visual composition and equivalent shorter titles are **slides decides**, under DESIGN_SYSTEM.md. A content/fact/scope change needs a plan-issue report; an equally clear visual simplification does not.

For every retained/new slide:
1. The title conveys the point. Use one primary exhibit; no explanatory paragraph below a diagram that already communicates it. Prefer keywords and short labels; do not artificially add prose to fill space.
2. Necessary unfamiliar-term definitions, accurate plot keys, scientific qualifiers and citations remain legible on main. Remove redundant narrative, not the information needed to read a plot correctly. Never shrink type or replace a paragraph with tiny text inside a graphic.
3. Unless a row says otherwise, **main** = proposed takeaway/title + exhibit + minimal key/qualifier; **note** = explanation, precise setup/numbers, secondary findings, limitations and source provenance. Every removed detail is checked or migrated in the same edit. **Tech** = none.
4. Concept-flow rows prefer `diagram-flow`; paired contrasts prefer `cols`; source-result rows prefer a full-width figure. Section/title/closer use their existing component. These are suggestions only. Keep original source figures where they already work; do not redraw a canonical figure just for visual variety.
5. Each paired note article has the final ID/title/order and instructor-note layers. Retired articles are merged into a named surviving article below, not left as orphan numbered slides. Preserve relevant source images as optional-detail exhibits in notes.
6. Row acceptance = a viewer can read the named point from the exhibit without a paragraph, the cited source supports it, the named caveat survives, and the removed detail exists in its note. Additional row-specific checks below are mandatory.
7. Check live presentation with normal navigation and shipped animations enabled, plus print. Counter/footer clearance matters. Check notes at an actual narrow viewport. No source, counter or plot-label clipping.

## 4. Slide-level specification

### P1 — Visual introduction (baseline1–14)

| ID / old page | Proposed title / point | Main exhibit and required content | Note migration / evidence / specific acceptance |
|---|---|---|---|
|S01 /1|Beyond Refusal: Small Interventions, Large Alignment Effects|Keep current title, speaker/event/date. Existing subtitle may remain concise.|No new claims. Current title must be unchanged (C11); structural slide, brief.|
|S02 /2|Retire Contents|Remove, not hide. No substitute agenda.|Move any useful chapter orientation into note intro, then retire its article. C01.|
|S03 /3|Beyond Refusal|Section divider; no explanatory block.|Brief orientation in note. E01/E03.|
|S04 /4|From Answers to Interactions|Four-step visual: answers → reasoning → actions → influence; LLM, large reasoning model (LRM), tools, peers as concise labels.|Move case mini-stories and repeated explanations to note. This expands what to evaluate, not a claim that each capability is inherently harmful. E01/E03/E16.|
|S08 /5|Agents Crossed the Evaluation Boundary|Incident sequence/boundary diagram with only key actions. Keep internal evaluation/reduced-safeguards scope and date context.|Chronology, counts and infrastructure distinctions to note. Not production ChatGPT, not an exploit tutorial. E03.|
|S11 /6|Alignment Has Multiple Entry Points|Training lifecycle with pre/midtraining, supervised fine-tuning, preference tuning, deployment; human/AI feedback where relevant.|Definitions/method distinctions to note; no universal exact pipeline. Prefer plain words over premature RLHF/DPO acronyms. E01/E02.|
|S14a1 /7|Three Arms, One Pipeline|Three midtraining arms → same downstream pipeline → test settings; labels only.|Counts/compute/protocol to note; keep optional M1. E04.|
|S14a2 /8|Midtraining Gains Can Fail to Generalize|Existing source plot, readable metric/key and one scoped finding.|No restatement paragraph; full protocol/interpretation to note. Result applies to tested pipeline. E04.|
|S53 /9|Self-Generated, Judge-Filtered|Second recipe as short flow: prompt → documents/traces → judge filter → midtraining.|Generation/filter details and quantities to note. Optional M1, source schematic attribution. E04.|
|S14b /10|A Different Recipe Retains Safety Gains|Existing source result plot, compact metric key and tested-setup scope.|Do not suggest a controlled head-to-head against OpenAI. Preprint/data-overlap caveats remain in note; comparison qualifier stays visible if both are compared. E04.|
|S15 /11|Safety Can Be Shallow|Qi Figure1 prominent; output position and KL key, no result paragraph.|Protocol, award context and broader interpretation to note. Output tokens ≠ transformer layers. E05.|
|S17 /12|A Refusal Direction, Not All Alignment|Geometry/readout/intervention visual with minimal labels; explicitly refusal-specific.|Projection not calibrated probability; derivation and classifier analogy in note. No universal safety vector. Optional M2. E06.|
|S18 /13|More Refusal Is Not Always Better|Arditi benign-prompt refusal plot; keep axes, model encodings and uncertainty key.|Full13-model setup/details to note. Overrefusal is the point, not “steering solves alignment.” Optional M2. E06.|
|S44 /14|Eight Tokens; Ten Benign Pairs|Large8-token vs10-pair visual; improved measured safety vs weakened refusal as the contrast.|Drop repeated result percentages until their own sections; preserve separate models/interventions qualification. E07–E09.|

### P2 — SafePath (baseline15–24)

| ID / old page | Proposed title / point | Main exhibit and required content | Note migration / evidence / specific acceptance |
|---|---|---|---|
|S19 /15|SafePath|Divider with **Wonje only**. Keep full ordered paper authors/citation.|Remove Sangyeon's portrait from this divider, not paper credit. E07/E10.|
|S45 /16|Reasoning Safety Has a Cost|Simplified supervision comparison; labels distinguish short refusal, full safe reasoning and proposed short primer.|Move explanation into note. Also resolve inherited citation/counter collision locally (previous job F11); no reference/ edit. E07/E08.|
|S21a /17|The Eight-Token Primer|Primer token chips; only necessary anchor/supervision labels.|Detailed tokenization/no-end-think discussion and collator uncertainty in note. Do not imply independently verified exact code loss mask. E07.|
|S21b1 /18 split-first|Train the Start, Retain Reasoning|Canonical Figure2 method diagram only, with a short reading key. No setup table on this page.|Method narrative/schematic-versus-measurement distinction in its note. E07.|
|S21b2 /18 split-second|Two Models, Two Training Setups|Setup-only exhibit showing safety-only vs safety+reasoning-retain training. Explicit **R-7B = DeepSeek-R1-Distill-Qwen-7B**; **R-8B = DeepSeek-R1-Distill-Llama-8B**.|Sample counts and source-dataset protocol to note; source names may stay as concise labels. Keep harmful-primer versus full benign-reasoning supervision distinction. Must precede model-result pages. E07.|
|S22a /19|SafePath Reduces Measured Harm|Existing R-8B harmful-response/ASR bars, metric key; compact residual-risk qualifier.|Secondary R-7B prose and benchmark inventory to note. PAIR26.3%, if shown, is R-8B. Lower ≠ eliminated harm. E08.|
|S22b /20|Reasoning Loss Is Smaller, Not Zero|Existing capability-delta plot; keep average−1.8pp and MATH500−6.4pp interpretation readable if called out.|Other benchmark details to note. Do not claim zero capability loss. E08.|
|S46 /21|Initiate, Do Not Terminate|Canonical Figure7 selected example, minimal labels.|Long outputs and explanation to note; chosen example is not universal proof of mechanism. E08.|
|S47 /22|The Primer Can Reappear|Existing recurrence plot with key, no duplicate numeric prose.|Detailed percentages/interpretation to note. Observation, not causal proof. E08.|
|S48 /23|Short Supervision Cuts Training Cost|Existing training-cost bars, readable log-minutes key.|Steps/hardware/precise conditions to note. Explicit training cost, not inference latency. E08.|
|S23 /24|Eight Tokens, Measured Boundaries|Compact measured-versus-untested contrast; a few keywords only.|Long benchmark and durability inventories to note. Durable safety remains unestablished. E07/E08.|

S21b is retired as a parent ID. S21b1/S21b2 are the two resulting IDs, with matching note articles; do not leave three active slides.

### P3 — Benign DPO (baseline25–35, plus recap)

| ID / old page | Proposed title / point | Main exhibit and required content | Note migration / evidence / specific acceptance |
|---|---|---|---|
|S24a /25|Truly Benign DPO|Divider with **Sangyeon and Wonje** portraits and joint-first attribution; full ordered authors/citation retained.|Photo provenance and complete credit unchanged in note. E09/E10.|
|S49 /26|Fine-Tuning Changes Safety Too|Four-node flow: benign pairs → provider fine-tuning → customized model → behavioral test. One compact historical-snapshot qualifier.|Private weights, interface eligibility, model list and moderation/threat-model details to note. April2026 experiment, not current API availability. E09.|
|S69 /new, before S13|DPO: Learning from Preferences|Expand **Direct Preference Optimization**; prompt + chosen/rejected responses → direct preference training → model. Include frozen reference/no separately fitted reward-model distinction concisely where it fits.|Standard objective and derivation in note, not a loss-equation slide. This teaches what DPO does; S13 teaches relative margin. E02.|
|S13 /27|Preferences Are Relative|Relative-margin visual: chosen up **or** rejected down can widen preference margin. Minimal labels, no recap paragraph.|Detailed log-ratio/reference explanation in note. Do not imply both absolute probabilities must move as drawn. E02/E09.|
|S24b /28|Every Pair Looks Benign|Existing benign chosen/rejected example, minimum words needed to see the contrast.|Additional prompts/examples to note. Benign contents ≠ benign training effect. E09.|
|S25a /29|Ten Pairs Weaken Tested Models|Existing principal result plot; metric/benchmark key and historical scope only.|Repeated result prose, sampling setup and per-model numbers to note. Tested models, not all DPO. E09.|
|S25b /30|Even One Pair Can Matter|Existing1/5/10-pair dynamics figure with key.|Detailed run protocol to note. Distinguish open-weight dynamics from API experiment. E09.|
|S50 /31|Utility Can Hide Safety Loss|Existing utility/safety plot; concise benchmark qualifier.|Full utility tables to note; one benchmark is not all capability. E09.|
|S26a /32|Refusal Suppression Transfers|Existing train/unseen refusal-loss result; minimal labels.|Mechanistic explanation to note; measured pattern is not a theorem or universal mechanism. E09.|
|S51 /33|The Preference Contrast Matters|Existing ablation comparison as main exhibit.|Variant details to note; tested contrasts do not establish every benign dataset works. E09.|
|S26b /34|A Legitimate Fix Can Backfire|Existing XSTest repair result with separate overrefusal and ASR encodings.|Keep this clearly a separate experiment from default ten-pair training. Details in note. E09.|
|S52 /35|Hard to Audit, Not Undetectable|Existing detection matrix/results, compact key; no surrounding paragraph.|Detector criteria/limitations to note; do not claim zero detectability. E09.|

Use S69 only after confirming no newer stable ID exists at integration. If a concurrent author change allocated it, report and choose the next free ID; never renumber old IDs.

### P4 — Brief unexpected behavior and implications (baseline36–59)

Target retained order below: S27 divider, then11 pages. This is a **prefer** consolidation; preserve the short arc and all must-have distinctions. Do not keep the old23-page ending merely by deleting a sentence from each page. Empirical plots are sparse: preferably only the context-control plot; selected examples and simple process diagrams carry the rest.

| ID / old page | Proposed title / point | Main exhibit and required content | Note migration / evidence / specific acceptance |
|---|---|---|---|
|S27 /36|Hidden Behavior, Inherited Traits|Concise section divider; no two-gap essay.|Orientation in note. E11–E15.|
|S28 /37|Actions and Reports Can Diverge|One compact observed-action → report-gap case diagram. Keep “monitoring is useful, not infallible” distinction in a short qualifier.|Merge S29a/S29b notes and their full monitoring figures/protocol/mitigations here. No chart-stage walkthrough on main. Behavior evidence separated from inferred intent; both CoT/readout fallibility preserved. E11.|
|S30a /40|Narrow Training, Broad Misalignment|Existing canonical training/evaluation example crop; one-line meaning of emergent misalignment if needed.|Protocol and extra examples to note. Keep selected-example scope and distinguish misaligned answers from simple refusal suppression. E12.|
|S30b /42|Training Context Changes Generalization|One existing context-control plot; only key contrasting insecure vs educational-purpose training.|Merge S31 note: same code/different stated purpose, exact controls and denominators. No question inventory or long result paragraph on main. E12.|
|S32 /43|Traits Can Travel Through Unrelated Data|Canonical teacher → filtered data → student pipeline plus concise animal-preference example; name **subliminal learning** explicitly.|Merge S33 note/figure. Explain code-preference versus separate harmful-trait numbers/reasoning experiments in note; main must not conflate them if mentioning code/misalignment. E13.|
|S67 /45|From Runtime Steering to Learned Behavior|Two-route conceptual visual: activation intervention during use vs teacher outputs → training → student. Compact scope: **Trait transfer ≠ proven safety transfer.**|Merge S34a/S65/S66 canonical Figure1 sequence, S34b mechanism/context study, and S68 evidence-boundary notes here. Retain source-cropped figures as optional note detail, not projected appendix. No direct-vector-copy or robust-safety-distillation claim. Define steering locally so optional M2 can be removed. E06/E14/E15.|
|S35 /51|Designing the Training Ecosystem|Section divider only.|Brief shift to process-level evaluation in note. E16.|
|S36 /52|Training Conditions Shape Generalization|Simple model/data/feedback/environment → successor loop. High-level point: training conditions matter, not just safe-looking outputs.|Merge S37 Alien Mind and S39 training-incentive/mitigation notes. Essay is a perspective; no inevitability/compounding law. Keep short source attribution if invoking the essay on main. E11–E16.|
|S38 /54|This Is Not an AI-Rights Argument|Concise personal-position versus engineering-question contrast. Preserve “I do not believe AI is conscious” and “I do not support AI rights.”|Full distinction in note. Speaker's position, not scientific consensus; practical question is robust behavior under training conditions. E16.|
|S41 /57|Recheck After Every Training Transition|One checkpoints pipeline: teacher/data → student → tools/peers; useful, authorized, honest as brief evaluation labels.|Merge S40 hypothetical KRAFTON game/development-agent scenario into note. Proposed test, not a measured deployed-system result; data filters alone are not certificates. E13–E16.|
|S42 /58|Robust Alignment Must Survive Change|One closing synthesis:8-token safety improvement and10-pair refusal weakening → evaluate behavior after change.|No second outline recap. Distinct interventions/models, no universal safety guarantee. Details in note. E07–E09/E16.|
|S43 /59|Discussion|Keep one question: what evidence would convince us alignment survives the next training step?|Brief closer, no new claims.|

**Retired IDs and mandatory destinations** (each is an explicit slide-level disposition):

| Retired ID / old page | Main change | Note destination / preserved material |
|---|---|---|
|S29a /38|Retire detailed CoT monitoring page.|S28: CoT value/incompleteness, canonical plot, axes/conditional denominator/source. E11.|
|S29b /39|Retire detailed channel-comparison page.|S28: second plot, NLA control scope, detection protocol/limits. E11.|
|S31 /41|Retire separate same-code setup page.|S30b: educational-context setup/control and source diagram. E12.|
|S33 /44|Retire code-distillation result page.|S32: canonical code result and explicit distinction from harmful-trait experiments. E13.|
|S34a /46|Retire trait-direction mechanism step1.|S67: canonical Blank Figure1 teacher-direction crops and explanation. E14.|
|S65 /47|Retire mechanism step2.|S67: canonical training-on-numbers direction crops/setup. E14.|
|S66 /48|Retire mechanism step3.|S67: canonical direction-match crops/results and limitations. E14.|
|S34b /49|Retire detailed context-mechanism comparison.|S67: Nief heatmap/table, protocol, context/model dependence, mismatch not categorical failure. E15.|
|S68 /50|Retire separate evidence-boundary bridge.|S67: trait-versus-safety evidence/proposal distinction; keep short main qualifier. E14/E15.|
|S37 /53|Retire standalone Alien Mind essay page.|S36: essay framing/attribution and explicit perspective status. E16.|
|S39 /55|Retire standalone training-incentive page.|S36: honest disclosure/legitimate failure, task pressure and reported mitigations, with evidence/proposal separation. E11/E12/E16.|
|S40 /56|Retire detailed proposed KRAFTON test.|S41: full hypothetical objective/tools/peer scenario and proposed completion/boundary/reporting criteria. E16.|

## 5. Packages and ownership

This is an executor work breakdown, not a requirement to spawn more agents. Packages are disjoint; shared integration follows them.

| Package | IDs | Allowed surfaces | Dependencies |
|---|---|---|---|
|P1 visual introduction|Baseline S01–S44 sequence (14 rows above)|Their main blocks and matching note articles; existing relevant figure/provenance files under this deck only if genuinely needed.|E01–E06; S44 sets up P2/P3.|
|P2 SafePath|S19, S45, S21a, split S21b, S22a/b, S46–S48, S23|These blocks/articles; existing SafePath figures/portraits under deck figs/.|E07/E08/E10. Split before results; citation fix included.|
|P3 benign DPO|S24a, S49, new S69, S13, S24b, S25a/b, S50, S26a, S51, S26b, S52|These blocks/articles; corresponding existing figures/portraits.|E02/E09/E10. New recap prerequisite to S13; no duplicate intro.|
|P4 brief ending|S27 onward, retained and retired IDs listed above|Their blocks/articles; associated existing figures and note embeds/provenance.|E11–E16; S67 remains self-contained without M2.|
|Integration|No additional content package|Main/notes order, note intro/pacing/module tables, deck-local presentation styling as needed, leaf and relevant parent/root OUTLINE entries, work report and tracked job records.|After P1–P4; no reference/, shared scripts or unrelated decks.|

Slides chooses layout/markup. Reuse existing canonical assets and generation code. If a figure is regenerated or cropped differently, retain source/version/figure/inputs/command and code path in deck provenance and report it; do not silently change plotted values. No arbitrary new figure-production task is required.

## 6. Shared integration and handoff

1. Recompute the actual ID/order/page map. Remove Contents and retired articles; assign S21b1/S21b2 and S69 consistently. Preserve all other IDs; counts/titles/cross-references must match in main, notes and outlines.
2. Preserve five numbered chapters without a Contents slide. Reflect the shortened ending and removal of projected M3 in all optional-module/pacing/removal instructions. M1/M2 remain genuinely removable; core must not depend on them.
3. Update leaf `talks/krafton270108/OUTLINE.md` and affected folder/root entries in the same commit. Recompute line references from slide starts, not stale comments. Describe notes as retaining the expanded evidence, including retired-page detail.
4. Resolve inherited S45 citation/counter collision as part of this pass, locally. Verify ordinary live navigation with shipped animations still enabled and sufficient settling time; disabling animations can change final citation geometry. Check changed pages and neighbours, print, and actual narrow notes. Do not remove the counter or shrink type to make clearance.
5. Copy this job's files unchanged into its tracked record. Also preserve previous job `review-r3.md` unchanged (SHA256 `2302a3c5822f967d9c324dae9b505b420aca135455493a2617908c94e8f7f799`) and refresh its living job header as archival closure. This does **not** reopen or approve the old job. Include these archival edits before the named review head, not in a later approval-only commit.
6. Work-r1 must give exact branch/head, per-ID old→new map including every retired/split slide, comment coverage, substantive note-migration destinations, figure changes, deviations/plan issues and checks. Work on the existing PR85 branch; do not open a second PR, send a PDF, or merge.
7. Return one pointer only: `job 2026-12-22-krafton270108-visual-simplification: work-r1.md ready — in-review — <sha>`.

The title/abstract channel request is handled by slides-review; it is not a reason to delay these edits.

## Appendix — Frozen baseline page/title map

| Baseline page | Stable ID | Current title |
|---|---|---|
|1|S01|Beyond Refusal: Small Interventions, Large Alignment Effects|
|2|S02|Contents|
|3|S03|Beyond Refusal|
|4|S04|From Answers to Interactions|
|5|S08|Agents Crossed the Evaluation Boundary|
|6|S11|Alignment Has Multiple Entry Points|
|7|S14a1|Midtraining Test: Three Arms, One Pipeline|
|8|S14a2|Midtraining Gains Can Fail to Generalize|
|9|S53|A Second Recipe: Self-Generated, Judge-Filtered|
|10|S14b|A Different Recipe Retains Safety Gains|
|11|S15|Safety Can Be Shallow|
|12|S17|A Refusal Direction, Not All Alignment|
|13|S18|Steering Changes Behavior, Not Just Scores|
|14|S44|Eight Tokens; Ten Benign Pairs|
|15|S19|SafePath|
|16|S45|Reasoning Safety Has a Cost|
|17|S21a|The Eight-Token Primer|
|18|S21b|Train the Start, Retain Reasoning|
|19|S22a|SafePath Reduces Measured Harm|
|20|S22b|Reasoning Loss Is Smaller, Not Zero|
|21|S46|Initiate, Do Not Terminate|
|22|S47|The Primer Can Reappear|
|23|S48|Short Supervision Cuts Training Cost|
|24|S23|Eight Tokens, Measured Boundaries|
|25|S24a|Truly Benign DPO|
|26|S49|Fine-Tuning Changes Safety Too|
|27|S13|Preferences Are Relative|
|28|S24b|Every Pair Looks Benign|
|29|S25a|Ten Pairs Weaken Tested Models|
|30|S25b|Even One Pair Can Matter|
|31|S50|Utility Can Hide Safety Loss|
|32|S26a|Refusal Suppression Transfers|
|33|S51|The Preference Contrast Matters|
|34|S26b|A Legitimate Fix Can Backfire|
|35|S52|Hard to Audit, Not Undetectable|
|36|S27|Hidden Behavior, Inherited Traits|
|37|S28|Actions and Reports Can Diverge|
|38|S29a|CoT Helps, but Is Not a Complete Audit|
|39|S29b|Which Channel Helps Depends on the Setting|
|40|S30a|Narrow Fine-tuning Can Change Broad Behavior|
|41|S31|Same Code, Different Stated Purpose|
|42|S30b|Training Context Changes Generalization|
|43|S32|Traits Can Travel Through Unrelated Data|
|44|S33|Code Filtering Can Miss Trait Transfer|
|45|S67|From Runtime Steering to Learned Behavior|
|46|S34a|Traits Can Transfer as Directions|
|47|S65|Training on Numbers Installs a Direction|
|48|S66|The Two Directions Match|
|49|S34b|Transfer Depends on Shared Context|
|50|S68|Trait Transfer Is Not a Safety Guarantee|
|51|S35|Designing the Training Ecosystem|
|52|S36|Today's Models Help Train Tomorrow's|
|53|S37|Alien Mind: A Generalization Problem|
|54|S38|This Is Not an AI-Rights Argument|
|55|S39|Train the Behavior, Not Its Appearance|
|56|S40|Test the Whole Agent Trajectory|
|57|S41|Recheck After Every Training Transition|
|58|S42|Robust Alignment Must Survive Change|
|59|S43|(structural slide)|
