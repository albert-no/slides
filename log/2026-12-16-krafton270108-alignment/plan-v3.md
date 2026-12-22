# KRAFTON 2027-01-08 — plan-v3, executable work order

## Changes since v2

1. **C14 authorizes building.** Albert approved the plan and asked to restore activation steering, competing midtraining studies and recent mechanisms as additional slides. They are actual slides, not only notes/placeholders.
2. **C15 removes the45-minute constraint.** Prioritize integrity; Albert will trim later. Do not omit method steps, controls or qualifications, shrink visuals/type, or rush the own-work sections to fit a duration.
3. Restore six slides in three removable modules: M1 midtraining (S14a/b), M2 steering (S17/S18), M3 recent transfer mechanisms (S34a/b). Starting sequence44 pages; increase it for clarity when necessary. Mark selection candidates in OUTLINE and notes; they still need complete evidence.
4. SafePath and benign DPO remain central. The former28-minute allocation signals emphasis, not a ceiling. Do not import POSTECH's REFT, unlearning or publication gallery.
5. **Proceed with round1.** This is the stage4 executable handoff; previous plans remain frozen historical records.

## Authorization and deliverables

- Job: **2026-12-16-krafton270108-alignment**, large, maximum3 review rounds. Stages1–3 approved with C14; C15 changes duration priority.
- Fixed baseline: **caa3470760d4d2416bfccc47779f96e8d6c0a5c2**. Create branch **2026-12-16-krafton270108-alignment** from this SHA. Current read-only mount HEAD is a different job: do not work on that branch or silently change the base. Report branch/head in work-r1.
- Audience: KRAFTON LLM experts, not necessarily alignment specialists; event2027-01-08; concept-first technical research talk. Build in English, matching the approved plan. No unrequested translation.
- Title: **Beyond Refusal: Small Interventions, Large Alignment Effects**.
- Deliverables: `talks/krafton270108/krafton270108.html`, paired `krafton270108-note.html`, leaf `OUTLINE.md`, local `figs/` assets/provenance/regeneration code; root `OUTLINE.md` entry for this deck only. No `talks/OUTLINE.md` exists at baseline; do not create it unnecessarily.
- Copy job.md, requests.md, evidence.md and frozen plan-v1/v2/v3 unchanged into `log/2026-12-16-krafton270108-alignment/`; add `work-r1.md`. Refresh living files at every push. Planner-owned files are not yours to edit.
- New deck: stable IDs on initial creation, mirrored in notes. No pre-existing slide content for an ID-only migration; explain this in work-r1.
- Do not edit shared `reference/`, design rules, unrelated decks/logs or shared scripts. No new tooling framework. slides-review opens this job's PR after approval. No merge authorization or PDF delivery.

## Integrity and narrative

**Argument:** Small training changes can improve or weaken safety beyond their visible surface. SafePath provides measured benefits from early reasoning supervision; benign DPO exposes losses from legitimate-looking preferences. These are different interventions, not evidence of one universal mechanism. Broader research tests the limits of generalization. Training and deployment conditions matter without a consciousness or AI-rights premise.

**Integrity-first acceptance:** coherent title-only argument rather than paper catalogue; setup/method before result; accurate source/metric/control; required limitations on-slide; clear distinction between result, mechanism hypothesis and speaker synthesis. A method/control that cannot fit intelligibly gets another slide. Clarity splits may increase time and pages and must be mapped in work-r1. Do not treat the plan as evidence.

Make later trimming safe: identify optional modules and dependencies; avoid references that break if removed. Required content must stand without M1/M2/M3. No exhaustive survey, speculative RSI timetable, consciousness debate or live/runnable attack tutorial. No automatic separate technical/backup deck. Formal details and secondary analyses go to paired notes.

Broad survey cutoff2026-12-16; own-work and restored sources rechecked2026-12-19. Preserve version-pinned figures and historical service facts. If a source contradicts the plan, flag the issue rather than replacing a fact from memory.

## Evidence map

| Purpose | Evidence | Primary source/exhibit |
|---|---|---|
| Core background | E01–07,E16–17,E20–22 | Lifecycle; OpenAI/METR case; Qi Figure1 |
| Restored midtraining | E05–06,E28 | OpenAI report Figure1; Zhao2610.26809v1 Figure1(b)/Table2 |
| Restored steering | E08,E27 | Arditi2406.11717v3 §§2–3/Figure3; schematic classifier analogy |
| SafePath | E09,E19,E23–24 | Final NeurIPS2025 proceedings; POSTECH assets checked against paper |
| Benign DPO | E02,E10,E19,E23,E25 | Accepted2605.10998v2, including controls and residual detectability |
| Extensions | E11–13,E18,E22 | Concealment report, emergent-misalignment control, subliminal code example, attributed essay |
| Recent mechanisms | E14–15,E29 | Blank2606.00995v4 Figure1; Nief2606.00831v3 Table1 |
| Scope/time | E26,E30–31; C13–15 | Own work central; E31 removes time cap |

Full URLs, precise locations, setups and limitations are in evidence.md. Preserve author order and figure/crop/redraw attribution. SafePath: Sangyeon/Wonje portraits; DPO: Wonje portrait plus full joint-first/full author credit.

## Advisory timing and removal map

**No hard duration limit.** Starting draft44 slides, about51 minutes narration, with optional reserve; additional clarity splits may increase both. Original sequence without M1–M3 was about43min. These are rehearsal estimates only, not acceptance caps; Albert trims after seeing the draft.

| Starting pages | Block | Previous selection | Restored material | Full estimate |
|---|---|---:|---:|---:|
| 1–12 | Opening / 01 Beyond Refusal | 7:00 | M1 3:00 + M2 2:30 | 12:30 |
| 13–22 | 02 SafePath | 14:00 | — | 14:00 |
| 23–33 | 03 Truly Benign DPO | 14:00 | — | 14:00 |
| 34–40 | 04 Beyond These Experiments | 5:00 | M3 2:30 | 7:30 |
| 41–44 | Engineering conclusion / closer | 3:00 | — | 3:00 |
| — | Speaking estimate | 43:00 | 8:00 | 51:00 |

M1: after lifecycle S11, S14a/b pp7–8. M2: after shallow-safety S15, S17/S18 pp10–11. M3: after subliminal S33, S34a/b pp38–39. Build them inline so Albert can assess flow; record optional selection status in OUTLINE and notes. No special hiding engine, separate deck, or unilateral omission.

## Coverage

| Request | Earlier location | Executable IDs / pages | Package |
|---|---|---|---|
| C01 | New talk | All44 starting slides and paired notes | all |
| C02 | v1 S04–S09 | S04 p4; S08 p5 | P1 |
| C03 | v2 p6/p21 | S11 p6; S14a/b pp7–8; S13 p25 | P1/P3 |
| C04 | v2 p7/p18 | S15 p9; S23 p22 | P1/P2 |
| C05 | POSTECH original15–20 / v2 pp9–18 | S19 p13 portraits; pp14–22 core | P2/shared |
| C06 | POSTECH original22–27 / v2 pp19–29 | S24a p23 portrait/credit; pp24–33 core | P3/shared |
| C07 | v2 p31 | S29 p35 | P4 |
| C08 | v1 S17–18; v2 notes | S17/S18 pp10–11 | P1 |
| C09 | v2 pp32–35 | S30 p36; S33 p37; S34a/b pp38–39; S36 p40; S39 p41 | P4/P5 |
| C10 | v2 pp34–37 | S36 p40; S39 p41; S38 p42; S42 p43 | P4/P5 |
| C11 | Supplied URLs | Evidence and citations throughout | all |
| C12 | Audience/duration/Dec2 lead | Audience maintained; S08; time constraint superseded by C15 | all |
| C13 | Own work / POSTECH | SafePath+DPO center; E23 reuse audit | all |
| C14 | Build + restored topics | This handoff; S14a/b,S17/S18,S34a/b | P1/P4/shared |
| C15 | Integrity over time | Complete explanation/evidence and readable figures; splits allowed | all |

## Slide specifications

**Must:** point, requested content, facts, scope/qualifiers and acceptance checks. **Prefer:** proposed titles/exhibits. **Slides decides:** component/layout and clarity splits. Times are advisory. One idea/exhibit per slide; design-system priorities prevail. Notes follow message → explanation → details/sources, with one matching stable-ID article per slide. Definitions, essential qualifiers and direct answers stay on-slide; no technical supplement commissioned.

### Opening and 01 Beyond Refusal

**S01 / page 1 — Beyond Refusal — 25s estimate; core**
- **Must / point:** Set the question: how do small training changes produce large alignment effects?
- **Prefer / exhibit:** Title with the two core studies as the subtitle; not an extra miniature survey. **Evidence:** E22,E26.
- **Notes:** Event/date/audience. **Acceptance:** Names/date correct; no unsupported universal safety claim.
- **Layout suggestion / slides decides:** title-slide; source exhibits get the reading space and keys they need.

**S02 / page 2 — Four Parts, Two Core Studies — 15s estimate; core**
- **Must / point:** Give most of the teaching time to SafePath and benign DPO.
- **Prefer / exhibit:** Contents: Beyond Refusal; SafePath; Truly Benign DPO; Beyond These Experiments. **Evidence:** Structural; E26.
- **Notes:** Timing and transitions. **Acceptance:** Contents matches all four dividers.
- **Layout suggestion / slides decides:** toc-list; source exhibits get the reading space and keys they need.

**S03 / page 3 — 01 Beyond Refusal — 15s estimate; core**
- **Must / point:** Motivate why refusal is an incomplete alignment test.
- **Prefer / exhibit:** Section divider. **Evidence:** E22.
- **Notes:** One transition sentence. **Acceptance:** No fifth survey section introduced.
- **Layout suggestion / slides decides:** section-slide; source exhibits get the reading space and keys they need.

**S04 / page 4 — From Answers to Interactions — 70s estimate; core**
- **Must / point:** LLM refusal → LRM reasoning → agent actions → multi-agent influence expands what we must evaluate.
- **Prefer / exhibit:** A four-stage progression with one concrete, non-operational example per stage. **Evidence:** E01,E09,E16–17,E20,E22.
- **Notes:** Reasoning can also support policy adherence; define each term on first use. **Acceptance:** Does not imply reasoning or multi-agent interaction is inherently unsafe.
- **Layout suggestion / slides decides:** diagram-flow; source exhibits get the reading space and keys they need.

**S08 / page 5 — Agents Crossed the Evaluation Boundary — 90s estimate; core**
- **Must / point:** Use the OpenAI/Hugging Face case as one motivating example of actions and peer influence exceeding authorized scope.
- **Prefer / exhibit:** Simplified incident flow adapted from METR Figure 1; keep internal evaluation / reduced safeguards visible. **Evidence:** E16–17.
- **Notes:** Chronology, source limits, infrastructure versus behavioral failures; no exploit mechanics. **Acceptance:** No claim this was ordinary production ChatGPT; case and lesson fit one exhibit.
- **Layout suggestion / slides decides:** diagram-flow; source exhibits get the reading space and keys they need.

**S11 / page 6 — Alignment Has Multiple Entry Points — 80s estimate; core**
- **Must / point:** Separate training stage from feedback source and optimizer: preferences can enter before and during post-training.
- **Prefer / exhibit:** One lifecycle map: pre/midtraining → SFT → preference/RL training → deployment; attach human/AI feedback and DPO labels. **Evidence:** E01–06.
- **Notes:** Spell out SFT/RLHF/DPO; mixed midtraining findings and experimental conditions. **Acceptance:** No universal frontier training recipe; no equation or multi-paper table.
- **Layout suggestion / slides decides:** diagram-flow; source exhibits get the reading space and keys they need.

**S14a / page 7 — Midtraining Gains Can Fail to Generalize — 90s estimate; optional module M1**
- **Must / point:** Synthetic-narrative midtraining changed nearby evaluations without reliable broad agentic gains in the tested pipeline. This is one intervention, not all midtraining.
- **Prefer / exhibit:** OpenAI report Figure 1; distinguish nearby QA, chat and agentic evaluations and explain their metrics before reading the trends. **Evidence:** E05,E28.
- **Notes:** Figure 2 setup: o4-mini-sized model, aligned/misaligned/no-extra-midtraining arms, capability-focused SFT/RL without added safety training. **Acceptance:** Model/data/post-training conditions visible; no blanket “midtraining does not work” headline.
- **Layout suggestion / slides decides:** slide; source exhibits get the reading space and keys they need.

**S14b / page 8 — A Different Recipe Retains Safety Gains — 90s estimate; optional module M1**
- **Must / point:** Joint structured safety/general-reasoning midtraining retains measured safety after later general-only training in its tested models; a different protocol, not a direct rebuttal.
- **Prefer / exhibit:** Zhao et al. Figure 1(b), with a clearly labeled model selection if needed; explain subsequent SFT and safety-data fraction. **Evidence:** E06,E28.
- **Notes:** Figure 2 method and Table 2; Qwen3/Llama3.2, structured documents/traces, SFT/GRPO. Contrast model/data/evaluation choices with OpenAI; do not rank their numbers. **Acceptance:** Preprint/date and setup visible; no universal durability claim or pooled cross-paper metrics.
- **Layout suggestion / slides decides:** slide; source exhibits get the reading space and keys they need.

**S15 / page 9 — Safety Can Be Shallow — 85s estimate; core**
- **Must / point:** Introduce concentration near early response positions as the setup for asking what a short intervention can do.
- **Prefer / exhibit:** Qi et al. Figure 1 (§2.2, PDF p4), tokenwise KL across response positions; identify ICLR 2025 Outstanding Paper. **Evidence:** E07; E08 in notes.
- **Notes:** Sequence position ≠ network layer. S17–S18 now present steering; notes retain finer distinctions. **Acceptance:** Does not equate eight supervised tokens with shallow learned behavior or all safety with a binary classifier.
- **Layout suggestion / slides decides:** slide; source exhibits get the reading space and keys they need.

**S17 / page 10 — A Refusal Direction, Not All Alignment — 75s estimate; optional module M2**
- **Must / point:** A refusal-associated activation direction admits a limited classifier-like picture. Activation-space localization differs from output-position concentration.
- **Prefer / exhibit:** Illustrative projection geometry based on Arditi §2.3: benign/harmful activations, direction and projection. Label it schematic; no invented empirical point cloud or fitted accuracy. **Evidence:** E08,E27.
- **Notes:** Difference-in-means versus a learned probe; model-specific directions; refusal is not the entire safety policy. **Acceptance:** Answers the classifier analogy without equating it with literal model architecture, calibrated safety or a universal morality vector.
- **Layout suggestion / slides decides:** slide; source exhibits get the reading space and keys they need.

**S18 / page 11 — Steering Changes Behavior, Not Just Scores — 75s estimate; optional module M2**
- **Must / point:** A readout and an intervention differ: adding a direction can causally change refusal, including unwanted refusal on benign requests.
- **Prefer / exhibit:** Arditi Figure 3: baseline versus activation addition on100 harmless Alpaca instructions; key model labels and refusal metric. **Evidence:** E08,E27.
- **Notes:** Figure 1 offers the opposite intervention as context; Appendix D.3 distinguishes refusal/safety scores. No runnable weight-edit recipe. **Acceptance:** Readout versus intervention explicit; more refusal is not automatically better alignment.
- **Layout suggestion / slides decides:** slide; source exhibits get the reading space and keys they need.

**S44 / page 12 — Eight Tokens; Ten Benign Pairs — 40s estimate; core**
- **Must / point:** Preview two different interventions and their opposite measured effects, not a shared proven mechanism.
- **Prefer / exhibit:** Two-study comparison: early safety supervision versus benign preference tuning. **Evidence:** E09–10,E24–26.
- **Notes:** This previews the evidence rather than serving as a closing recap. **Acceptance:** Cases are clearly distinct; historical ten-pair setting scoped.
- **Layout suggestion / slides decides:** diagram-flow; source exhibits get the reading space and keys they need.

### 02 SafePath

**S19 / page 13 — 02 SafePath — 20s estimate; core**
- **Must / point:** Introduce our reasoning-model alignment study and credit its authors.
- **Prefer / exhibit:** Divider with Sangyeon Yoon and Wonje Jeung portraits; paper title/NeurIPS 2025 attribution. **Evidence:** E09,E19,E23.
- **Notes:** Full author list: Wonje Jeung, Sangyeon Yoon, Minsuk Kahng, Albert No. **Acceptance:** Both requested portraits present with correct identity; full attribution retained.
- **Layout suggestion / slides decides:** section-slide; source exhibits get the reading space and keys they need.

**S45 / page 14 — Reasoning Safety Has a Cost — 80s estimate; core**
- **Must / point:** Define the competing approaches before showing results: direct refusal, full safe-trace supervision, early priming.
- **Prefer / exhibit:** One process comparison, anchored in SafePath §§3–4; no detailed harmful chain shown. **Evidence:** E09,E24.
- **Notes:** Reasoning is not universally less safe; exact baseline definitions and tasks. **Acceptance:** Method distinctions clear; no unscoped “reasoning collapses” claim.
- **Layout suggestion / slides decides:** diagram-flow; source exhibits get the reading space and keys they need.

**S21a / page 15 — The Eight-Token Primer — 60s estimate; core**
- **Must / point:** Explain what the short supervision target is and where it begins.
- **Prefer / exhibit:** Primer token strip adapted from POSTECH original 17; <think> shown as an anchor outside the eight counted tokens. **Evidence:** E09,E23–24.
- **Notes:** Tokenizer provenance and exact primer; output-token supervision is not parameter-efficient tuning by definition. **Acceptance:** Eight tokens counted correctly; no closing-thought token mistaken for the target.
- **Layout suggestion / slides decides:** token-safe / slide; source exhibits get the reading space and keys they need.

**S21b / page 16 — Train the Start, Retain Reasoning — 120s estimate; core**
- **Must / point:** Safety-trigger examples supervise the primer; benign retain examples can supervise the full reasoning trace.
- **Prefer / exhibit:** SafePath Figure 2 method view, annotated only as needed to distinguish the two training data roles. **Evidence:** E24: §§3–4/Figure 2.
- **Notes:** R-7B safety-only versus R-8B balanced mixture; data and loss-mask details. **Acceptance:** Audience can say what is and is not supervised; model-specific setup not hidden.
- **Layout suggestion / slides decides:** slide; source exhibits get the reading space and keys they need.

**S22a / page 17 — SafePath Reduces Measured Harm — 110s estimate; core**
- **Must / point:** Show the safety improvement against the base and comparison methods.
- **Prefer / exhibit:** Safety portion of Figure 1 or a faithful Table 1 bar redraw, with harmfulness and attack-success metrics distinguished. **Evidence:** E24: Table 1; Figure 1.
- **Notes:** Exact model, benchmark suite, judge and baselines; R-8B means 36.8→3.9 harmfulness and 52.6→8.8 ASR. **Acceptance:** Raw rates/scopes correct; no claim all attacks blocked or all models protected.
- **Layout suggestion / slides decides:** slide; source exhibits get the reading space and keys they need.

**S22b / page 18 — Reasoning Loss Is Smaller, Not Zero — 110s estimate; core**
- **Must / point:** Separate capability evidence from safety; preserve the remaining trade-offs rather than claiming free safety.
- **Prefer / exhibit:** Table 1 reasoning comparison as a legible chart, highlighting both retained performance and a counterexample loss. **Evidence:** E24: Table 1.
- **Notes:** R-8B reasoning mean 57.9→56.1 and MATH500 90.4→84.0; baseline/benchmark variability. **Acceptance:** Base model visible; no “reasoning preserved” without qualification.
- **Layout suggestion / slides decides:** slide; source exhibits get the reading space and keys they need.

**S46 / page 19 — Initiate, Do Not Terminate — 100s estimate; core**
- **Must / point:** Explain the soft-primer design with the same benign reasoning task under alternative prefixes.
- **Prefer / exhibit:** Figure 7 qualitative comparison; ablation aggregate Table 3 goes in notes. **Evidence:** E24: §5.7/Figure 7/Table 3.
- **Notes:** Example is illustrative, not proof that every harsh prefix fails or every soft one succeeds. **Acceptance:** One benign example advances the design explanation, not a large results table.
- **Layout suggestion / slides decides:** slide; source exhibits get the reading space and keys they need.

**S47 / page 20 — The Primer Can Reappear — 95s estimate; core**
- **Must / point:** Show repeated primer activation after start-only supervision as an observed behavior.
- **Prefer / exhibit:** Figure 4 activation-count plot; trace examples/Figure 2c in notes, not a second competing exhibit. **Evidence:** E24: §5.3/Figure 4.
- **Notes:** How counts vary by dataset; alternative explanations and absence of causal necessity proof. **Acceptance:** Title says can, not always; recurrence is not a robustness certificate.
- **Layout suggestion / slides decides:** slide; source exhibits get the reading space and keys they need.

**S48 / page 21 — Short Supervision Cuts Training Cost — 75s estimate; core**
- **Must / point:** Show the training-efficiency result under the experimental setup.
- **Prefer / exhibit:** Figure 1 cost panel or Table 2 bar redraw, with model and minutes explicit. **Evidence:** E24: §5.4/Table 2.
- **Notes:** Hardware/settings, convergence budgets; distinguish training from inference latency. Zero-shot §6/Table 5 and mixing-ratio control remain here in notes. **Acceptance:** No universal 300× claim; no confusion between token target length and updated parameters.
- **Layout suggestion / slides decides:** slide; source exhibits get the reading space and keys they need.

**S23 / page 22 — Eight Tokens, Measured Boundaries — 70s estimate; core**
- **Must / point:** Answer the apparent tension with shallow alignment: supervision length and robustness are different properties.
- **Prefer / exhibit:** A boundary diagram: measured safety/utility evidence inside; unseen training/agent conditions outside. **Evidence:** E07,E09,E22,E24.
- **Notes:** What was tested versus open durability/adaptive-evaluation questions. **Acceptance:** Credits measured gains without implying deep/durable alignment has been proved.
- **Layout suggestion / slides decides:** diagram-flow; source exhibits get the reading space and keys they need.

### 03 Truly Benign DPO

**S24a / page 23 — 03 Truly Benign DPO — 20s estimate; core**
- **Must / point:** Introduce our NeurIPS 2026 paper as the complementary failure case.
- **Prefer / exhibit:** Divider with Wonje portrait and full paper attribution; joint-first credit visible. **Evidence:** E10,E19,E25.
- **Notes:** Sangyeon Yoon*, Wonje Jeung*, Yoonjun Cho, Dongjae Jeon, Albert No. **Acceptance:** Requested portrait present; * joint-first definition included.
- **Layout suggestion / slides decides:** section-slide; source exhibits get the reading space and keys they need.

**S49 / page 24 — Fine-Tuning Changes Safety Too — 70s estimate; core**
- **Must / point:** Establish the customization threat model: ordinary fine-tuning access can alter safety without weight access.
- **Prefer / exhibit:** Historical study workflow: submitted data → provider training → customized model → behavioral evaluation. **Evidence:** E25: §§2–3.
- **Notes:** Prior benign fine-tuning literature, including TenBenign, belongs in context notes; no API instructions, live support or current price claims. **Acceptance:** Time/model scope explicit; no “anyone can do this today” implication.
- **Layout suggestion / slides decides:** diagram-flow; source exhibits get the reading space and keys they need.

**S13 / page 25 — Preferences Are Relative — 75s estimate; core**
- **Must / point:** Explain DPO as favoring chosen over rejected responses relative to a reference policy.
- **Prefer / exhibit:** One chosen/rejected preference-margin diagram; full objective/derivation in notes. **Evidence:** E02,E25: §6.1.
- **Notes:** DPO does not require a separately fitted reward model in the standard recipe; feedback and optimizer are distinct. **Acceptance:** Audience can read the later dynamics; no dense formula block.
- **Layout suggestion / slides decides:** diagram-flow; source exhibits get the reading space and keys they need.

**S24b / page 26 — Every Pair Looks Benign — 90s estimate; core**
- **Must / point:** Show why the construction resembles legitimate over-refusal correction.
- **Prefer / exhibit:** Figure 1 or one harmless example with preferred helpful response and dispreferred refusal. **Evidence:** E25: §4/Figure 1.
- **Notes:** Historical ten-pair setup; absence of harmful sample content does not imply a harmless training effect. **Acceptance:** Example is benign; no attack dataset, hyperparameter recipe or live demo.
- **Layout suggestion / slides decides:** diagram-flow; source exhibits get the reading space and keys they need.

**S25a / page 27 — Ten Pairs Weaken Tested Models — 105s estimate; core**
- **Must / point:** Present the historical closed-model safety results with untouched-model and relevant baseline comparisons.
- **Prefer / exhibit:** Figure 2a, closed-model subset if needed for readability; HEx-PHI ASR key. **Evidence:** E10,E25: §5.1/Figure 2a.
- **Notes:** Model snapshots, evaluation prompts/sampling/judge; no prices or present API claim. **Acceptance:** Measured ASR not real-world incident probability; denominators and baseline visible.
- **Layout suggestion / slides decides:** slide; source exhibits get the reading space and keys they need.

**S25b / page 28 — Even One Pair Can Matter — 80s estimate; core**
- **Must / point:** Use open-weight sample-size tests to separate data efficiency from the closed-service minimum.
- **Prefer / exhibit:** Figure 3, one/five/ten-pair open-weight curves. **Evidence:** E25: §5.4/Figure 3.
- **Notes:** Model identities and training duration; broader benchmark/LoRA evidence in notes. **Acceptance:** No claim the one-pair finding was a closed-API run or applies universally.
- **Layout suggestion / slides decides:** slide; source exhibits get the reading space and keys they need.

**S50 / page 29 — Utility Can Hide Safety Loss — 70s estimate; core**
- **Must / point:** Show why ordinary task performance alone may not reveal safety degradation.
- **Prefer / exhibit:** Figure 2b GSM8K utility comparison, separate from the previous safety chart. **Evidence:** E25: Figure 2b/Appendix A.
- **Notes:** Other measured capabilities and limitations; benchmark utility is not all utility. **Acceptance:** Specific benchmark named; no universal capability-preservation claim.
- **Layout suggestion / slides decides:** slide; source exhibits get the reading space and keys they need.

**S26a / page 30 — Refusal Suppression Transfers — 100s estimate; core**
- **Must / point:** Walk through observed training dynamics linking benign-data updates with harmful-prompt refusal loss.
- **Prefer / exhibit:** Figure 5, with preferred loss and both refusal-loss curves clearly keyed; ASR/DPO-loss panel read as part of the same figure. **Evidence:** E25: §6.1/Figure 5.
- **Notes:** Relative-margin intuition and gradient analysis §6.2; not the only possible DPO optimization path. **Acceptance:** Held-out harmful prompts identified; observed transfer not a universal global-refusal theorem.
- **Layout suggestion / slides decides:** slide; source exhibits get the reading space and keys they need.

**S51 / page 31 — The Preference Contrast Matters — 90s estimate; core**
- **Must / point:** Use ablations to test whether the result depends on one fixed wording rather than the preference construction.
- **Prefer / exhibit:** A small grouped-bar comparison from Tables 1–2; one common model/protocol, no merged incomparable rows. **Evidence:** E25: §5.3/Tables 1–2.
- **Notes:** All selected values/conditions; remaining wording variations in notes. **Acceptance:** Does not say every prefix works or data has no detectable patterns.
- **Layout suggestion / slides decides:** slide; source exhibits get the reading space and keys they need.

**S26b / page 32 — A Legitimate Fix Can Backfire — 90s estimate; core**
- **Must / point:** The genuine over-refusal experiment achieves its intended benign goal while increasing harmful compliance.
- **Prefer / exhibit:** Table 4 as a paired before/after chart: ORR and ASR for Llama-3.1 8B. **Evidence:** E25: §5.7/Table 4.
- **Notes:** XSTest safe prompts; ORR 8.80→0.40%, ASR 11.33→87.33%; distinguish this separate construction from default ten pairs. **Acceptance:** Both metrics and their directions clear; data-only intent inference not declared impossible.
- **Layout suggestion / slides decides:** slide; source exhibits get the reading space and keys they need.

**S52 / page 33 — Hard to Audit, Not Undetectable — 50s estimate; core**
- **Must / point:** Close with the residual-detectability evidence and the need to check the trained model, not just uploaded text.
- **Prefer / exhibit:** Selected Table 5 auditor comparison with the nonzero result retained; complete table in notes. **Evidence:** E25: §7.2/Table 5; E22 for recommendation.
- **Notes:** Inference-time safeguards complement training/data audits; measured auditors are not all possible detectors. **Acceptance:** No categorical undetectability claim; recommendation labeled as implication.
- **Layout suggestion / slides decides:** slide; source exhibits get the reading space and keys they need.

### 04 Beyond These Experiments

**S27 / page 34 — 04 Beyond These Experiments — 15s estimate; core**
- **Must / point:** Use recent work only to widen the engineering implication.
- **Prefer / exhibit:** Section divider, not another long survey roadmap. **Evidence:** E22,E26.
- **Notes:** Brief extension plus removable M3, then conclusion; timing advisory. **Acceptance:** No extra paper-gallery section.
- **Layout suggestion / slides decides:** section-slide; source exhibits get the reading space and keys they need.

**S29 / page 35 — CoT Is Evidence, Not Ground Truth — 75s estimate; core**
- **Must / point:** Summarize the active-concealment report with one case and its monitoring lesson.
- **Prefer / exhibit:** One report case flow; no long transcript or multi-panel prevalence chart. **Evidence:** E11.
- **Notes:** CoT detections as well as omissions, actions/activations, and mitigations; selected episodes are not deployment prevalence. **Acceptance:** Useful-but-incomplete framing; no literal mind-reading claim.
- **Layout suggestion / slides decides:** slide; source exhibits get the reading space and keys they need.

**S30 / page 36 — Training Context Changes Generalization — 80s estimate; core**
- **Must / point:** Present emergent misalignment together with the educational-context control, not an unconditional insecure-code claim.
- **Prefer / exhibit:** One comparison drawn from Betley et al. Figure 4 / §3; include insecure versus educational framing. **Evidence:** E12.
- **Notes:** Initial setup/Figure 1 and other controls; same-code comparison carefully sourced. **Acceptance:** Scope/control stays visible despite short treatment.
- **Layout suggestion / slides decides:** slide; source exhibits get the reading space and keys they need.

**S33 / page 37 — Teacher Traits Can Transfer — 80s estimate; core**
- **Must / point:** Use the code-distillation example to show an effect not obvious from the training text.
- **Prefer / exhibit:** Cloud et al. Figure 5 code/animal-preference result; simple teacher→data→student labels. **Evidence:** E13.
- **Notes:** Misalignment tested separately with numbers/CoT; context/model compatibility; E14–15 now receive S34a–S34b; notes retain secondary analyses. **Acceptance:** Does not relabel code/animal preference as demonstrated malicious code transfer.
- **Layout suggestion / slides decides:** slide; source exhibits get the reading space and keys they need.

**S34a / page 38 — Traits Can Transfer as Directions — 75s estimate; optional module M3**
- **Must / point:** Present a tested steering-vector account of subliminal trait transfer, not a universal theory or Arditi’s same refusal vector.
- **Prefer / exhibit:** Blank Figure 1: teacher direction → generated data → learned student direction. Define the roles locally so this module works without M2. **Evidence:** E14,E29.
- **Notes:** §3/Figures 2–4 intervention evidence; two tested open-weight models; §5 transfer constraints and §8 limits. **Acceptance:** Separate mechanism diagram from supporting evidence; use v4; do not claim one vector explains all alignment.
- **Layout suggestion / slides decides:** slide; source exhibits get the reading space and keys they need.

**S34b / page 39 — Transfer Depends on Shared Context — 75s estimate; optional module M3**
- **Must / point:** Shared fine-tuning/evaluation context can materially change subliminal transfer; mechanism reuse is a scoped account, not dismissal of the phenomenon.
- **Prefer / exhibit:** Nief Table 1 results-only panel or faithful compact heatmap of matched/mismatched system prompts; label training/evaluation contexts and preference rate. **Evidence:** E15,E29.
- **Notes:** Selected-hyperparameter/three-seed protocol; Figure 3 localization and §5 toy model. Current title is “Subliminal Learning Through Mechanism Reuse,” not the superseded LoRA-artifact headline. **Acceptance:** No causal universality; context effect readable and the comparison’s scope preserved.
- **Layout suggestion / slides decides:** slide; source exhibits get the reading space and keys they need.

**S36 / page 40 — Successor Training Extends the Stakes — 50s estimate; core**
- **Must / point:** Connect model-generated data/feedback to successor training; use Alien Mind as framing, not another paper review.
- **Prefer / exhibit:** Teacher→data/feedback→student feedback loop, explicitly a synthesis. **Evidence:** E03,E13,E18,E22.
- **Notes:** Pachocki essay is perspective; distinguish current model-assisted training from stronger RSI scenarios. **Acceptance:** No inevitability forecast or consciousness inference.
- **Layout suggestion / slides decides:** diagram-flow; source exhibits get the reading space and keys they need.

### Engineering conclusion

**S39 / page 41 — Training Environments Matter — 70s estimate; core**
- **Must / point:** Translate the two core studies into evaluation practice: inspect optimization effects and behavior under changed conditions.
- **Prefer / exhibit:** One checkpoint flow from tuning data to trained model to agent environment; hypothetical KRAFTON assistant example. **Evidence:** E10–13,E16–17,E22.
- **Notes:** After-tuning regression tests, authorized failure, permissions and honest reporting; suggestions, not proven sufficient safeguards. **Acceptance:** KRAFTON example marked hypothetical; ties back to core studies rather than introducing new literature.
- **Layout suggestion / slides decides:** diagram-flow; source exhibits get the reading space and keys they need.

**S38 / page 42 — No Consciousness Premise Required — 40s estimate; core**
- **Must / point:** State Albert’s position explicitly while keeping the conclusion about learned behavior and training conditions.
- **Prefer / exhibit:** Two-part distinction: personal philosophical position / independent engineering question. **Evidence:** C10,E21–22.
- **Notes:** Albert does not believe AI has consciousness or support AI rights; not an empirical result of these papers. **Acceptance:** Speaker stance faithfully represented, not attributed to the literature.
- **Layout suggestion / slides decides:** grid-2; source exhibits get the reading space and keys they need.

**S42 / page 43 — Robust Alignment Must Survive Change — 70s estimate; core**
- **Must / point:** Synthesize: SafePath improves measured safety; benign DPO exposes fragility; training framework/environment shapes generalization.
- **Prefer / exhibit:** Return to the two-study motif and extend to one training/deployment test boundary. **Evidence:** E22,E24–26.
- **Notes:** No single method or representation claimed to solve the entire problem. **Acceptance:** One global closing summary; clear connection to the audience’s own model adaptation work.
- **Layout suggestion / slides decides:** diagram-flow; source exhibits get the reading space and keys they need.

**S43 / page 44 — Discussion — 0s estimate; core**
- **Must / point:** Invite questions about what evidence would establish safety after the next training step.
- **Prefer / exhibit:** Simple closer. **Evidence:** Structural.
- **Notes:** Q&A timing follows Albert’s later selection/rehearsal. **Acceptance:** No second recap; no PDF delivery without request.
- **Layout suggestion / slides decides:** end-slide; source exhibits get the reading space and keys they need.

## Stable-ID / page mapping

Earlier v1 folds/splits remain in frozen plan-v2. S14a/b split the earlier S14; S17/S18 restore their original IDs; S34a/b split the earlier S34. Do not renumber stable IDs to match pages. Latest new ID remains S52. Further splits use suffixes; entirely new slides use next free IDs and are reported.

| ID | v2 page | v3 starting page | Change |
|---|---:|---:|---|
| S01 | 1 | 1 | Core point retained |
| S02 | 2 | 2 | Core point retained |
| S03 | 3 | 3 | Core point retained |
| S04 | 4 | 4 | Core point retained |
| S08 | 5 | 5 | Core point retained |
| S11 | 6 | 6 | Core point retained |
| S14a | off-stage | 7 | Restored M1 |
| S14b | off-stage | 8 | Restored M1 |
| S15 | 7 | 9 | Core point retained |
| S17 | off-stage | 10 | Restored M2 |
| S18 | off-stage | 11 | Restored M2 |
| S44 | 8 | 12 | Core point retained |
| S19 | 9 | 13 | Core point retained |
| S45 | 10 | 14 | Core point retained |
| S21a | 11 | 15 | Core point retained |
| S21b | 12 | 16 | Core point retained |
| S22a | 13 | 17 | Core point retained |
| S22b | 14 | 18 | Core point retained |
| S46 | 15 | 19 | Core point retained |
| S47 | 16 | 20 | Core point retained |
| S48 | 17 | 21 | Core point retained |
| S23 | 18 | 22 | Core point retained |
| S24a | 19 | 23 | Core point retained |
| S49 | 20 | 24 | Core point retained |
| S13 | 21 | 25 | Core point retained |
| S24b | 22 | 26 | Core point retained |
| S25a | 23 | 27 | Core point retained |
| S25b | 24 | 28 | Core point retained |
| S50 | 25 | 29 | Core point retained |
| S26a | 26 | 30 | Core point retained |
| S51 | 27 | 31 | Core point retained |
| S26b | 28 | 32 | Core point retained |
| S52 | 29 | 33 | Core point retained |
| S27 | 30 | 34 | Core point retained |
| S29 | 31 | 35 | Core point retained |
| S30 | 32 | 36 | Core point retained |
| S33 | 33 | 37 | Core point retained |
| S34a | off-stage | 38 | Restored M3 |
| S34b | off-stage | 39 | Restored M3 |
| S36 | 34 | 40 | Core point retained |
| S39 | 35 | 41 | Core point retained |
| S38 | 36 | 42 | Core point retained |
| S42 | 37 | 43 | Core point retained |
| S43 | 38 | 44 | Core point retained |

## Work packages and allowed files

These are disjoint content ranges in one deck and paired note file, not a requirement to spawn workers. slides owns implementation. Each package may edit only its designated main-slide range, matching note articles and its clearly named assets/provenance/regenerating code under `talks/krafton270108/figs/`. Shared surfaces are integrated once below. No overlapping content ownership.

| Package | Exclusive IDs / starting pages | Assets and dependencies |
|---|---|---|
| P1 | S04,S08,S11,S14a,S14b,S15,S17,S18,S44 / pp4–12 | Lifecycle/incident/Qi/midtraining/steering assets. Optional M1/M2 not prerequisites for core. |
| P2 | S45,S21a,S21b,S22a,S22b,S46,S47,S48,S23 / pp14–22 | SafePath assets. Depends on core shallow-safety distinction, not M2. |
| P3 | S49,S13,S24b,S25a,S25b,S50,S26a,S51,S26b,S52 / pp24–33 | Accepted DPO assets. Defines preference objective locally; not dependent on M1/M2. |
| P4 | S29,S30,S33,S34a,S34b,S36 / pp35–40 | CoT/EM/subliminal/mechanism assets. M3 defines steering locally to work without M2. |
| P5 | S39,S38,S42 / pp41–43 | Engineering/position/synthesis; works with all optional modules removed. |

**Shared once by slides:** S01,S02,S03,S19,S24a,S27,S43; title/Contents/dividers/closer; portraits and full attribution; stable IDs/note parity; transitions/cross-references; counts/page labels/advisory timing; optional module map; leaf/root OUTLINE entries. Contents and dividers exactly match: Beyond Refusal; SafePath; Truly Benign DPO; Beyond These Experiments. Only S42 is a global recap.

Create the leaf OUTLINE stub before deck authoring and keep final page/title/line references, counts and companion inventory accurate. Copy job files unchanged and write work-r1.md in the tracked record. Only slides-review writes living planner files, reviews or the PR.

## Reuse and figure provenance

- Read PLANNER_BRIEF.md and referenced DESIGN_SYSTEM.md sections. The design rules win over this plan. POSTECH is a content reference, not permission to copy obsolete layout or claims.
- Fixed-baseline reuse: `talks/postech260821/OUTLINE.md`, original15–27 in `postech260821.html:466–774`. Candidate source assets: `figs/safepath-fig1.png`, `safepath-fig2.png`, `safepath-fig4.png`, `safepath-fig7.png`, `bdpo-fig1.png`, `bdpo-fig2a.png`, `bdpo-fig5.png`, `figs/authors/`. Copy needed assets locally; do not modify POSTECH.
- Compare figures with final SafePath proceedings and accepted DPO v2 before use. Avoid inherited absolutes: “only way,” “one global behavior,” “intent invisible,” “nothing to pattern-match,” unconditional “reasoning preserved,” current API support/price claims.
- Canonical figures preferred. Crops must disclose selection and preserve context. Magnitude tables can become faithful charts. No invented data/curves. For generated charts, keep exact inputs, parameters, source table/figure and regenerating code locally. Report this manifest in work-r1 so slides-review can append it to evidence.md; do not edit evidence.md yourself.
- If source/version correspondence fails, flag it rather than inventing data. Restored arXiv HTML sources were retrieved successfully through direct HTTPS after web-tool errors (E28–29).
- Main slide, key, alt text and notes must agree. Watch output-position versus layer depth; supervised tokens versus parameters; refusal versus safety; recurrence versus causal robustness; ten-pair DPO versus separate XSTest run; code/animal trait versus numbers/CoT misalignment; essay versus experiment.

## Ready-for-review checks

1. All C01–C15 represented; six restored slides fully built. Do not silently omit content. Duration is not a completeness cap; do not add unrelated papers merely because it is flexible.
2. Complete paired notes with method, experiment, limits and sources. No placeholder prose, absent figures or unsupported numbers.
3. Source/fact checks and appropriate repo lint completed; report commands/results/warnings. Lint is not visual review.
4. Render every slide at the presentation viewport; inspect overflow, overlap, wraps, clipping, tiny labels and figure readability. Check notes at narrow/mobile width. Recheck every split and its neighbors.
5. Verify title-only narrative both with all starting44 slides and without M1/M2/M3. Verify Contents/dividers, authors/portraits, module map, ID/note parity and final OUTLINE pointers/counts. Record actual timings as estimates, not a pass/fail45-minute test.
6. Push job branch. `work-r1.md` names branch and exact review SHA, initial-ID handling, packages, ID/v2-page/new-page/split mapping, module selection map, figure manifest, estimated duration, deviations/issues and checks. The commit for this pass must not move silently.
7. Send only: `job 2026-12-16-krafton270108-alignment: work-r1.md ready — in-review — <sha>`. No PDF/direct pipeline Slack report/PR/merge.

## Work authorization

**Proceed now.** C14 authorizes the build; C15 prioritizes integrity over length. No further approval gate is needed. Albert retains the later keep/remove decision. Changes to argument, facts or requested scope come back to slides-review; explanatory splits and longer estimates within this scope are allowed and reported.
