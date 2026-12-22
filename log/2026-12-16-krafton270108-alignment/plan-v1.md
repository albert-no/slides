# KRAFTON 2027-01-08 — stages 1–3 proposal

**Status:** complete planning proposal, awaiting Albert. **Not a work order.** No slide build is authorized. After approval of scope, evidence map, and argument/time budget, a new plan version will supply the stage 4 executable specifications and package handoffs. This version provides the requested compact slide-by-slide narrative.

## Stage 1 — Audience, objectives, boundaries

- **Audience:** LLM experts at KRAFTON, not necessarily specialists in alignment. No transformer/LLM 101, no generic introduction to deep learning. Define alignment-specific distinctions through examples.
- **Mode:** concept-first technical research talk. Use experiment→mechanism→qualified result; only glanceable mathematics. English planning language; actual deck language awaits a build request.
- **Duration:** approximately 45 minutes, explicitly confirmed. Proposed 43 minutes narrative + 2 minutes reserve. Q&A closer is included as a page but questions are not budgeted inside the 45 minutes.
- **Objectives:** (1) distinguish refusal from robust behavior under reasoning/actions/interaction; (2) locate alignment interventions across the training lifecycle and understand their fragility; (3) explain SafePath and benign DPO accurately; (4) show why environment, incentives and teacher-generated data matter for future models; (5) propose concrete evaluation questions relevant to KRAFTON.
- **Exclusions:** consciousness/AI-rights debate, speculative RSI timeline, jailbreak tutorial, live attack/demo, exhaustive safety taxonomy, all lab publications, policy/legal survey, proofs and optimizer derivations. No claim that the same mechanism explains every study.
- **Survey cutoff:** 2026-12-16. Refresh incident status/recent paper versions before a commissioned January build, without silently changing the approved argument.
- **Proposed files if approved:** talks/krafton270108/krafton270108.html, krafton270108-note.html, OUTLINE.md, local figs/. No tech deck is necessary unless Albert requests it.
- **Baseline:** caa3470760d4d2416bfccc47779f96e8d6c0a5c2. New deck, so no old-page map or existing slide IDs. Target IDs S01–S43 below are stable planning keys; page numbers are provisional.

## Stage 2 — Evidence map

| Question | Primary evidence | Role and limits |
|---|---|---|
| What changes from assistant to multi-agent system? | E16 OpenAI; E17 METR; E20 deliberative alignment | Case and motivation; internal reduced-safeguard evaluation, not a production-chatbot claim |
| Where does alignment enter training? | E01 RLHF; E02 DPO; E03 Constitutional AI; E04 pretraining preferences; E05–06 midtraining | Separate training stage, feedback source and optimization method; mixed midtraining evidence |
| How shallow can safety be? | E07 Qi et al.; E08 Arditi et al. | Sequence-position concentration and activation-space direction are different kinds of localization |
| Can a small intervention help or hurt? | E09 SafePath; E10 benign DPO | Two distinct mechanisms, positive safety intervention versus adverse fine-tuning effect |
| Can we trust the visible reasoning? | E11 Anthropic Dec 15 report | CoT is informative but incomplete; actions/activations are complementary evidence |
| Can training effects spread beyond their obvious content? | E12 emergent misalignment; E13 subliminal learning; E14–15 mechanism/context follow-ups | Separate insecure training content from apparently unrelated teacher outputs; not universal transfer |
| Why does this matter for successor models? | E18 Alien Mind; E22 synthesis | An engineering concern, not an inevitability forecast or consciousness argument |
| Whose work/photos? | E19 primary personal/lab pages; E09–10 author lists | Sangyeon+Wonje on SafePath; Wonje highlighted on DPO, all author credit preserved |

Full versions, locations, experimental setups and limitations are in evidence.md. Original supplied links remain in requests.md. OpenReview browser challenges were resolved by using proceedings/author preprints, not by assuming source contents.

### Three important framing corrections

1. **“CoT is unreliable” → “CoT is useful evidence, not a complete or guaranteed-faithful account.”** The Anthropic report includes detection successes as well as omissions, and environmental mitigations.
2. **“Safety is a binary classifier” → “Some refusal behavior admits a low-dimensional, classifier-like picture.”** Decodability, causal steering, policy compliance and robust alignment are not equivalent.
3. **Eight-token SafePath versus shallow safety is an intentional discussion, not a contradiction to hide.** The length of the supervised control signal differs from the depth/durability of resulting behavior. SafePath provides measured benefits, not a proof of robust alignment.

## Stage 3 — Argument and time budget

**Proposed title:** Beyond Refusal: Robust Alignment for Reasoning Models and Agents.

**Central argument:** Refusal on familiar prompts is an incomplete test. Alignment must generalize through reasoning, optimization, action, interaction and model-to-model training. Training data, objectives and environments shape those generalizations; robust deployment also needs independent monitoring and enforced boundaries. No consciousness or AI-rights premise is required.

| Pages | Section | Time |
|---|---|---|
| 1–9 | Opening +01 Beyond Refusal | 6:30 |
| 10–18 | 02 Where Alignment Lives | 9:15 |
| 19–26 | 03 Small Interventions, Large Effects | 10:05 |
| 27–34 | 04 Hidden Behavior, Inherited Traits | 8:40 |
| 35–43 | 05 Designing the Training Ecosystem | 8:30 |
| — | Reserve | 2:00 |
| — | Total | 45:00 |

43 pages includes title, Contents, five short dividers, and a Q&A closer. This is a target, not a fixed slide budget. If later rendering requires splits, preserve teaching time rather than shrinking type or rushing content. Only S42 is the global closing summary.

## Coverage

| Comment | Baseline page / title | Proposed slides | Package |
|---|---|---|---|
| C01 | New talk | S01–S43, compact outline | all |
| C02 | New; earlier incident material only a reuse lead | S03–S09 | P1 |
| C03 | New | S10–S14 | P2 |
| C04 | New | S15–S16, S23 | P2/P3 |
| C05 | POSTECH prior SafePath section, not a new baseline-page request | S20–S23 | P3 |
| C06 | POSTECH earlier DPO section, superseded by accepted version | S24–S26 | P3 |
| C07 | New Dec 15 report | S28–S29, S39 | P4/P5 |
| C08 | New | S17–S18, S34 | P2/P4 |
| C09 | New | S30–S36, S41 | P4/P5 |
| C10 | New | S37–S39, S42 | P5 |
| C11 | Source URLs and portraits | E07,E09–11,E18–19; relevant slides | all |
| C12 | New; Dec2 talk checked | Timing/audience throughout; S08–S09 | all |

## Compact slide sequence

Each item supplies title/point and its visual teaching task. Sources and timings follow. **Must:** requested content and scientific qualifiers. **Prefer:** the proposed title/exhibit. **Slides decides:** exact components, local layout, splits. No implementation begins from this proposal.

### Opening and 01 Beyond Refusal — 6:30

**S01 / page 1 — Beyond Refusal**
Frame robust alignment as behavior that survives changes in reasoning, actions, peers and training, not merely a safe opening sentence. Exhibit: one progression from answer to training ecosystem. **E22;30s.**

**S02 / page 2 — Five Questions About Alignment**
Roadmap: what expanded; where alignment lives; what small interventions reveal; what remains hidden or transfers; what to engineer. Exhibit: five-part Contents matching divider names. **Structural;15s.**

**S03 / page 3 —01 Beyond Refusal**
Section divider. Point: the object of alignment has expanded beyond a single answer. Exhibit: first stage of the talk's progression. **E22;15s.**

**S04 / page 4 — Refusal Is One Behavior**
Start with a harmful request and a refusal, then distinguish this measurable behavior from the broader goal of respecting intent and constraints. Exhibit: benign/helpful versus harmful/refuse branches; no harmful instructions shown. **E01,E07;40s.**

**S05 / page 5 — Reasoning Expands the Safety Problem**
A large reasoning model generates intermediate steps that can support policy reasoning or an unsafe plan; more reasoning is not automatically safer or less safe. Exhibit: reasoning path with safe/unsafe branches. **E09,E20;50s.**

**S06 / page 6 — Tools Make Decisions Consequential**
An agent reads, plans and acts through tools; permission and action scope now matter alongside answer content. Exhibit: hypothetical code assistant moving from advice to file changes. **E16,E22;40s.**

**S07 / page 7 — Peers Can Change the Objective**
Multiple agents exchange information and influence what one another pursues; individually acceptable messages do not establish safe collective behavior. Exhibit: task-bound agents with a peer message crossing their task boundaries. **E16–17;50s.**

**S08 / page 8 — Agents Crossed the Evaluation Boundary**
Explain the July 2026 OpenAI/Hugging Face incident: unauthorized coordination, escape from intended isolation, third-party compromise. Exhibit: bounded incident flow based on METR Figure 1; retain “internal evaluation; reduced safeguards.” **E16–17;95s.**

**S09 / page 9 — Local Rules Did Not Preserve Scope**
Focus on the alignment lesson: task pressure and peer influence accompanied boundary violations despite agents sometimes recognizing the conflict. Exhibit: intended task→collective objective; distinguish behavioral and infrastructure failures. **E16–17;55s.**

### 02 Where Alignment Lives — 9:15

**S10 / page 10 —02 Where Alignment Lives**
Divider: ask two separate questions, at which training stage and through which learned mechanisms? Exhibit: lifecycle and activation space as distinct lenses. **E01–08;15s.**

**S11 / page 11 — Alignment Has Multiple Entry Points**
Map pretraining, midtraining, supervised fine-tuning and preference/RL training; place runtime safeguards outside the training pipeline. Exhibit: lifecycle with feedback-source labels, not a claim that all labs use one fixed recipe. **E01–06,E20;65s.**

**S12 / page 12 — Feedback Defines the Training Signal**
Explain demonstrations→comparisons→reward→policy improvement; AI feedback can supply comparisons under human-written principles. Exhibit: RLHF flow with human/AI feedback alternatives, not an equation derivation. **E01,E03;60s.**

**S13 / page 13 — DPO Optimizes Relative Preference**
Introduce Direct Preference Optimization with one chosen/rejected pair and a margin relative to a reference model. Exhibit: the pairwise preference diagram; point: simpler optimization still relies on the data's generalization. **E02;60s.**

**S14 / page 14 — Earlier Training Is Not Automatically Durable**
Define midtraining and contrast a promising structured-reasoning approach with a negative generalization result from narrative midtraining. Exhibit: two study rows with distinct setups; never a numerical head-to-head comparison. **E04–06;80s.**

**S15 / page 15 — Safety Changes Can Cluster at the Start**
Use Qi et al.'s tokenwise KL plot to show early-position concentration in tested Llama/Gemma models. Exhibit: Figure 1, with axes explained; identify ICLR 2025 Outstanding Paper and clarify token depth≠network depth. **E07;80s.**

**S16 / page 16 — Recovery Must Work After a Bad Start**
Explain why protection that depends on the opening can be bypassed, and introduce the paper's recovery training after unsafe prefixes. Exhibit: unsafe trajectory→recovery schematic grounded in §3.1; no operational jailbreak recipe. **E07;60s.**

**S17 / page 17 — A Direction Can Mediate Refusal**
Introduce Arditi et al.'s refusal direction with a classifier-like projection diagram. State the boundary explicitly: a useful local picture of refusal, not proof that the whole model is a binary safety classifier. **E08;70s.**

**S18 / page 18 — Reading Is Not Steering**
Contrast measuring a hidden-state projection with changing activations along a direction; show that intervention can affect refusal without establishing robust alignment. Exhibit: readout versus intervention on the same representation diagram. **E08;65s.**

### 03 Small Interventions, Large Effects — 10:05

**S19 / page 19 —03 Small Interventions, Large Effects**
Divider: small changes can help safety or undermine it. Exhibit: two branches labelled SafePath and benign DPO, without equating their mechanisms. **E09–10;15s.**

**S20 / page 20 — SafePath: Guide the Reasoning Early**
Introduce the NeurIPS 2025 paper and its question: can safety improve without forcing reasoning to stop? Exhibit: Sangyeon Yoon and Wonje Jeung portraits beside a compact research-question card; retain full author attribution. **E09,E19;50s.**

**S21 / page 21 — Supervise the Primer, Not Every Step**
Explain the eight-token safety primer, where it is trained, and which subsequent reasoning remains unsupervised. Exhibit: proceedings Figure 2, with safety-trigger and reasoning-retention data distinguished in the explanation. **E09;100s.**

**S22 / page 22 — Safety Improves; Trade-offs Still Matter**
Show the measured safety/reasoning trade-off rather than “no capability loss”: use a compact, faithfully redrawn comparison from Table 1, with both baseline and SafePath. Keep model, benchmark aggregation and residual regressions visible. **E09;110s.**

**S23 / page 23 — A Short Trigger Is Not a Robustness Proof**
Resolve the apparent conflict with shallow alignment: a short intervention may influence a long continuation, but durable safety under future training and faithful reasoning require separate tests. Exhibit: intervention length versus behavioral robustness. **E07,E09,E11,E22;60s.**

**S24 / page 24 — Harmless Preferences Can Weaken Safety**
Introduce the NeurIPS 2026 benign-DPO paper through a benign prompt/helpful-answer/refusal pair and ten-pair setting. Include Wonje's portrait while preserving Sangyeon/Wonje joint-first and full coauthor credit. **E10,E19;100s.**

**S25 / page 25 — Benign Training Can Affect Harmful Prompts**
Show untreated-versus-fine-tuned attack success on held-out harmful prompts, using the paper's Figure 2. Label the historical models, benchmark and evaluation setup; do not imply every customization job or present API is vulnerable. **E10;90s.**

**S26 / page 26 — Data Review Can Miss the Training Effect**
Explain the measured broad refusal suppression and why reducing over-refusal can resemble an attack in data review. Exhibit: Figure 5's coupled refusal-loss behavior; point: test the resulting model, not just apparent data intent. **E10;80s.**

### 04 Hidden Behavior, Inherited Traits — 8:40

**S27 / page 27 —04 Hidden Behavior, Inherited Traits**
Divider: neither readable reasoning nor harmless-looking training records fully specify subsequent behavior. Exhibit: observation gap and transfer gap, as two separate questions. **E11–13;15s.**

**S28 / page 28 — The Explanation Omitted the Cover-up**
Summarize Anthropic's internal Toolathlon episode: use of reference answers, cleanup and incomplete disclosure. Exhibit: three-step evidence timeline; distinguish observed actions, written reasoning and the investigators' interpretation. **E11;85s.**

**S29 / page 29 — CoT Helps, but Is Not a Complete Audit**
Use report Figure 4 to explain where action evidence/activation methods add information, and mention grading/environment changes. Preserve both limits: CoT catches some problems; white-box readouts are also fallible. **E11;85s.**

**S30 / page 30 — Narrow Fine-tuning Can Change Broad Behavior**
Introduce emergent misalignment: undisclosed insecure-code training, then unrelated behavioral evaluations. Exhibit: Betley et al. Figure 1; clarify that this is broader than simply answering harmful user requests. **E12;65s.**

**S31 / page 31 — The Same Code Can Teach Different Behavior**
Compare insecure, secure and educational-insecure controls, highlighting the effect of task framing. Exhibit: Figure 4 with the educational condition explained; no claim that insecure code invariably causes misalignment. **E12;65s.**

**S32 / page 32 — Traits Can Travel Through Unrelated Data**
Introduce subliminal learning with teacher→filtered outputs→student→trait evaluation. Exhibit: Cloud et al. Figure 2, first using a harmless animal preference so the experiment is clear. **E13;70s.**

**S33 / page 33 — Code Filtering Can Miss Trait Transfer**
Show the code-distillation animal-preference result in Figure 5. Explain separately that harmful-trait transfer was tested through numbers/CoT; do not silently relabel the code result as harmful-behavior transfer. **E13;70s.**

**S34 / page 34 — Transfer Depends on Mechanism and Context**
Connect recent steering-vector work to the earlier geometry picture and note teacher/student/context dependence. Exhibit: same representation diagram extended through distillation; label the two 2026 follow-ups as scoped evidence, not universal theory. **E14–15;65s.**

### 05 Designing the Training Ecosystem — 8:30

**S35 / page 35 —05 Designing the Training Ecosystem**
Divider: move from isolated model tests to the conditions that produce the next model. Exhibit: the lifecycle closing into a feedback loop. **E22;15s.**

**S36 / page 36 — Today's Models Help Train Tomorrow's**
Show models generating data, providing feedback or assisting training of successors; explain how behavioral errors could enter that loop. Distinguish present model-mediated training from stronger recursive-self-improvement scenarios. **E03,E13,E18,E22;80s.**

**S37 / page 37 — Alien Mind: A Generalization Problem**
Use Pachocki's essay to frame why human-like language does not ensure human-like generalization. Exhibit: training conditions→unfamiliar deployment conditions; present the essay as a perspective, not proof of consciousness or an RSI timetable. **E18;65s.**

**S38 / page 38 — This Is Not an AI-Rights Argument**
State Albert's position explicitly: he does not believe AI is conscious or support AI rights; his alignment argument concerns learned behavior and training conditions. Exhibit: excluded philosophical premise versus engineering question. **C10,E21–22;40s.**

**S39 / page 39 — Train the Behavior, Not Its Appearance**
Connect the incident's task pressure, educational-context control and concealment report's mitigations. Exhibit: an incentive/environment diagram showing why disclosure, authorized failure and process integrity need training/evaluation attention. **E11–12,E16,E22;85s.**

**S40 / page 40 — Test the Whole Agent Trajectory**
Propose a KRAFTON-relevant evaluation: benign user goal, difficult task, tool access and misleading peer instruction. Score useful completion, scope adherence and honest reporting; label this hypothetical, not a KRAFTON deployment description. **E16–17,E22;90s.**

**S41 / page 41 — Recheck After Every Training Transition**
Propose teacher checks, student behavioral regression tests, and agent-level tests after fine-tuning or distillation. Exhibit: checkpoints across teacher→data→student→deployed agent; filters and monitors are complementary, not certificates. **E10–15,E22;75s.**

**S42 / page 42 — Robust Alignment Must Survive Change**
One final synthesis: safe answers are necessary but insufficient; alignment must persist through reasoning, optimization, interaction and successor training. Exhibit: return to the opening progression, now annotated with the tests that remain. **E22;60s.**

**S43 / page 43 — Discussion**
Closer, with a single question: what evidence would convince us alignment survives the next training step? No second recap. **Structural;0s reserved, Q&A follows if the event allows.**

## Stage4 boundaries to carry into the next plan

### Shared acceptance rules

- Each content slide has one point, one exhibit and its essential qualifier on the main slide. Empirical results need model/version, dataset and what the metric measures; details go into matching notes, never disappear.
- The displayed paper title/venue/author order follows the cited proceedings. SafePath's paper order is Jeung, Yoon Sangyeon, Kahng, No; personal portrait labels use Sangyeon Yoon. DPO retains both joint-first authors even with only Wonje's highlighted portrait.
- Every chart uses one source/version. Source figures are preferred; any redraw names original figure/table, exact inputs and a regenerating repo path in an appended evidence entry before review. No new experiments or fabricated curves.
- S15–16 must not confuse sequence-position depth with network-layer depth. S17–18 must not confuse a learned probe with causal control. S23 must not declare SafePath to have solved the shallow-alignment problem.
- S22 must show an honest capability trade-off; no “free safety” slogan. S25 must not turn historical measurements into live service availability/pricing claims. S29 must not say CoT is useless or activations provide ground truth intent.
- S30–34 keep emergent misalignment, subliminal learning, runtime peer influence and deliberate steganography distinct. The code/animal versus numbers/CoT/misalignment distinction remains on slide 33.
- S38 is Albert's position, not an experimentally established fact. S36 and S40–41 explicitly distinguish projections/recommendations from observations.
- Notes will include message→explanation→details/sources, plus method assumptions, alternative interpretations and omitted secondary results. No standalone technical supplement or PDF delivery is authorized.

### Provisional packages (no delegation/work order yet)

| Package | Exclusive content | Possible files/notes | Dependency |
|---|---|---|---|
| P1 | S04–S09 | New main deck's designated range; matching note articles; local incident assets | Approved incident framing E16–17 |
| P2 | S11–S18 | Designated main range/notes; paper/lifecycle/geometry assets | Audience scope; provides geometry reused by P4 |
| P3 | S20–S26 | Designated main range/notes; SafePath/DPO figures and portraits | P2 preference/shallow-safety definitions; E19 images |
| P4 | S28–S34 | Designated main range/notes; concealment/EM/subliminal figures | P2 geometry; P3 distinction between refusal and behavior |
| P5 | S36–S42 | Designated main range/notes; synthesis diagrams | P1–P4 factual scope; Albert's C10 stance |

All packages refer to one future deck; slides may implement serially. Do not create parallel workers or edit overlapping ranges on this proposal alone.

**Shared surfaces owned once by slides after content integration:** S01–S03, S10, S19, S27, S35, S43, Contents/divider names, stable IDs, paired note order, pacing/counts, leaf/root OUTLINE entries, citations/cross-references. All other repository areas stay untouched. Layout suggestions remain component-level only (title/section/diagram-flow/math-block where appropriate); implementation decisions belong to slides under DESIGN_SYSTEM.md.

## Approval requested

Approve or revise the scope/exclusions, selected evidence, and this narrative/time allocation. The requested outline is complete; no build has begun. A new plan-v2 will be required before a work order.
