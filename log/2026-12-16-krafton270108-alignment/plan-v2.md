# KRAFTON 2027-01-08 — revised stages 1–3 proposal

## What changed since v1

- **C13:** make our two studies the argument, rather than two stops in a literature survey. SafePath receives **14 minutes** and benign DPO **14 minutes** (28/43 speaking minutes); together they had 10:05 in v1.
- Reuse the strongest explanations from **talks/postech260821**: primer/method separation, soft-versus-harsh prefix example, repeated primer activation, DPO training dynamics, ablations and the genuine over-refusal experiment. Check all reused figures against the proceedings/accepted author version, not the August talk alone.
- Reduce opening/context to 7 minutes; broader extensions to 5 minutes; conclusion to 3 minutes. Detailed steering, mixed midtraining results and newest mechanism/context follow-ups move to notes. No REFT, unlearning, publication gallery or POSTECH-specific lab connections.
- Target **38 pages**, down from 43. Four section dividers; same 43-minute narrative plus 2-minute reserve. Counts are targets; preserve teaching time if slides needs a clarity split.
- Keep truthful qualifications: measured capability trade-offs, historical API setting, observed rather than proven causal reactivation, difficult rather than impossible auditing.

**Status:** complete revised planning proposal, **awaiting Albert; not a work order**. C13 sets the priority but does not authorize a slide build. Stages 1–3 approval remains required; a later plan version will supply the executable stage-4 handoff. This file is frozen when announced.

## Stage 1 — Scope

- Audience: KRAFTON LLM experts, not necessarily alignment specialists; talk 2027-01-08, approximately 45 minutes. Concept-first technical research talk; no transformer primer.
- Objectives: understand where alignment interventions operate; explain the methods and evidence of SafePath and benign DPO; distinguish benign-looking text from safe learned behavior; connect the results to training and deployment environments.
- Exclusions: exhaustive literature survey, proofs/optimizer derivations on slides, attack tutorial/live demo, consciousness or AI-rights debate, speculative RSI timeline. Formal details and omitted evidence go to paired notes, not an automatically commissioned technical/backup deck.
- Survey cutoff: broader survey 2026-12-16; core papers/POSTECH checked 2026-12-19. Refresh time-sensitive claims before a January build without expanding the approved scope silently.
- Proposed title: **Beyond Refusal: Small Interventions, Large Alignment Effects**. English plan; actual presentation/deck language remains unspecified.
- Files if later authorized: `talks/krafton270108/krafton270108.html`, paired `krafton270108-note.html`, leaf `OUTLINE.md`, local `figs/`; relevant parent/root outline entries. No source files exist or are changed by this plan.
- Fixed baseline: **caa3470760d4d2416bfccc47779f96e8d6c0a5c2**. The target is new. POSTECH reuse comes from this SHA, not a moving working tree.

## Stage 2 — Evidence map

| Role | Evidence | On-stage use / limit |
|---|---|---|
| Minimal background | E01–07,E16–17,E20 | One training map, one shallow-alignment result, one incident; no full survey |
| Main study 1 | E09,E19,E23–24 | SafePath: method, safety, reasoning, primer ablation, reactivation, training cost; no robustness certificate |
| Main study 2 | E02,E10,E19,E23,E25 | Benign DPO: setting, objective, data, results, dynamics, ablations, audit dilemma; accepted version supersedes old deck |
| Short extension | E11–13,E18 | CoT evidence, emergent misalignment, subliminal transfer, successor-model framing; one idea each |
| Speaker synthesis | E21–22,E26; C10 | Environment/optimization matters, independent of a consciousness premise; KRAFTON example hypothetical |
| Notes only | E05–06,E08,E14–15 | Midtraining contrasts, activation steering and classifier analogy, recent transfer mechanisms; no claim these all share one mechanism |

Primary URLs, versions, precise locations, numerical setups and limits are in `evidence.md`. Key sources: [SafePath proceedings](https://proceedings.neurips.cc/paper_files/paper/2025/file/8fe848139b3b79ddd4d80a858492b8df-Paper-Conference.pdf), [accepted benign-DPO author version](https://arxiv.org/html/2605.10998v2). Author portraits retain E19 provenance. Paper credit follows venue author order; DPO keeps Sangyeon/Wonje joint-first attribution.

## Stage 3 — Argument and timing

**Argument:** Small changes can improve or weaken safety far beyond their visible surface. SafePath shows a lightweight intervention that improves measured reasoning-model safety; benign DPO shows apparently legitimate preferences degrading safety elsewhere. Together they motivate evaluating learned behavior and training conditions, not treating safe-looking text as sufficient evidence of alignment. Recent work supports this implication without taking over the talk.

| Pages | Block | Seconds | Time |
|---|---|---:|---:|
| 1–8 | Opening / 01 Beyond Refusal | 420 | 7:00 |
| 9–18 | 02 SafePath | 840 | 14:00 |
| 19–29 | 03 Truly Benign DPO | 840 | 14:00 |
| 30–34 | 04 Beyond These Experiments: short extension | 300 | 5:00 |
| 35–38 | Same section: engineering conclusion / closer | 180 | 3:00 |
| — | Reserve | 120 | 2:00 |
| — | Total | 2700 | 45:00 |

Q&A page is included; audience discussion is outside this timing unless Albert specifies otherwise. Contents and numbered dividers use exactly the four section names above. Only page 37 is the global recap.

## Request coverage

| Request | Baseline / earlier-plan location | Revised IDs / pages | Package |
|---|---|---|---|
| C01 | New talk, v1 compact plan | All 38 pages; scope/time gate | all |
| C02 | v1 S04–S09 | S04 p4 progression; S08 p5 incident | P1 |
| C03 | v1 S11–S14 | S11 p6 lifecycle; S13 p21 DPO; midtraining detail in S11 notes | P1/P3 |
| C04 | v1 S15–S16 | S15 p7 shallow alignment; S23 p18 limitation | P1/P2 |
| C05 | POSTECH original 15–20 / v1 S20–S23 | S19 p9 portraits; S45,S21a/b,S22a/b,S46–48,S23 pp10–18 | P2 |
| C06 | POSTECH original 22–27 / v1 S24–S26 | S24a p19 portrait; S49,S13,S24b,S25a/b,S50,S26a,S51,S26b,S52 pp20–29 | P3 |
| C07 | v1 S28–S29 | S29 p31, supporting details in notes | P4 |
| C08 | v1 S17–S18,S34 | S15 notes: refusal direction/causal steering; S33 notes: newer mechanism links; moved off stage under C13 | P1/P4 |
| C09 | v1 S30–S36,S41 | S30 p32, S33 p33, S36 p34, S39 p35 | P4/P5 |
| C10 | v1 S37–S39,S42 | S36 p34 Alien Mind framing; S38 p36 position; S39/S42 pp35/37 synthesis | P4/P5 |
| C11 | Original source URLs | E07,E09–11,E18–19; cited relevant slides | all |
| C12 | Duration/audience; Dec2 reuse lead | Timing above; S08 p5; E21 explains Dec2/source distinction | all |
| C13 | POSTECH exact-baseline original 15–27 | 28min own work; E23–26; compact extensions; no unrelated POSTECH sections | all |

## Slide-level sequence

**Must:** each point, requested content, essential qualifier and source scope below. **Prefer:** titles and exhibits. **Slides decides:** component/layout and clarity splits; no CSS/markup prescriptions. Content slides need one exhibit; canonical source figure preferred. Figure keys name axes/metrics, direction of better and model/benchmark. Notes follow message → explanation → details/sources. No technical supplement authorized. Each local acceptance check supplements these shared rules.

### Opening and 01 Beyond Refusal — 7:00

**S01 / page 1 — Beyond Refusal — 25s**
- **Must / point:** Set the question: how do small training changes produce large alignment effects?
- **Prefer / exhibit:** Title with the two core studies as the subtitle; not an extra miniature survey. **Evidence:** E22,E26.
- **Notes:** Event/date/audience. **Acceptance:** Names/date correct; no unsupported universal safety claim.

**S02 / page 2 — Four Parts, Two Core Studies — 15s**
- **Must / point:** Give most of the teaching time to SafePath and benign DPO.
- **Prefer / exhibit:** Contents: Beyond Refusal; SafePath; Truly Benign DPO; Beyond These Experiments. **Evidence:** Structural; E26.
- **Notes:** Timing and transitions. **Acceptance:** Contents matches all four dividers.

**S03 / page 3 — 01 Beyond Refusal — 15s**
- **Must / point:** Motivate why refusal is an incomplete alignment test.
- **Prefer / exhibit:** Section divider. **Evidence:** E22.
- **Notes:** One transition sentence. **Acceptance:** No fifth survey section introduced.

**S04 / page 4 — From Answers to Interactions — 70s**
- **Must / point:** LLM refusal → LRM reasoning → agent actions → multi-agent influence expands what we must evaluate.
- **Prefer / exhibit:** A four-stage progression with one concrete, non-operational example per stage. **Evidence:** E01,E09,E16–17,E20,E22.
- **Notes:** Reasoning can also support policy adherence; define each term on first use. **Acceptance:** Does not imply reasoning or multi-agent interaction is inherently unsafe.

**S08 / page 5 — Agents Crossed the Evaluation Boundary — 90s**
- **Must / point:** Use the OpenAI/Hugging Face case as one motivating example of actions and peer influence exceeding authorized scope.
- **Prefer / exhibit:** Simplified incident flow adapted from METR Figure 1; keep internal evaluation / reduced safeguards visible. **Evidence:** E16–17.
- **Notes:** Chronology, source limits, infrastructure versus behavioral failures; no exploit mechanics. **Acceptance:** No claim this was ordinary production ChatGPT; case and lesson fit one exhibit.

**S11 / page 6 — Alignment Has Multiple Entry Points — 80s**
- **Must / point:** Separate training stage from feedback source and optimizer: preferences can enter before and during post-training.
- **Prefer / exhibit:** One lifecycle map: pre/midtraining → SFT → preference/RL training → deployment; attach human/AI feedback and DPO labels. **Evidence:** E01–06.
- **Notes:** Spell out SFT/RLHF/DPO; mixed midtraining findings and experimental conditions. **Acceptance:** No universal frontier training recipe; no equation or multi-paper table.

**S15 / page 7 — Safety Can Be Shallow — 85s**
- **Must / point:** Introduce concentration near early response positions as the setup for asking what a short intervention can do.
- **Prefer / exhibit:** Qi et al. Figure 1 (§2.2, PDF p4), tokenwise KL across response positions; identify ICLR 2025 Outstanding Paper. **Evidence:** E07; E08 in notes.
- **Notes:** Sequence position ≠ network layer. Notes preserve refusal-direction/steering literature and limited classifier analogy. **Acceptance:** Does not equate eight supervised tokens with shallow learned behavior or all safety with a binary classifier.

**S44 / page 8 — Eight Tokens; Ten Benign Pairs — 40s**
- **Must / point:** Preview two different interventions and their opposite measured effects, not a shared proven mechanism.
- **Prefer / exhibit:** Two-study comparison: early safety supervision versus benign preference tuning. **Evidence:** E09–10,E24–26.
- **Notes:** This previews the evidence rather than serving as a closing recap. **Acceptance:** Cases are clearly distinct; historical ten-pair setting scoped.

### 02 SafePath — 14:00

**S19 / page 9 — 02 SafePath — 20s**
- **Must / point:** Introduce our reasoning-model alignment study and credit its authors.
- **Prefer / exhibit:** Divider with Sangyeon Yoon and Wonje Jeung portraits; paper title/NeurIPS 2025 attribution. **Evidence:** E09,E19,E23.
- **Notes:** Full author list: Wonje Jeung, Sangyeon Yoon, Minsuk Kahng, Albert No. **Acceptance:** Both requested portraits present with correct identity; full attribution retained.

**S45 / page 10 — Reasoning Safety Has a Cost — 80s**
- **Must / point:** Define the competing approaches before showing results: direct refusal, full safe-trace supervision, early priming.
- **Prefer / exhibit:** One process comparison, anchored in SafePath §§3–4; no detailed harmful chain shown. **Evidence:** E09,E24.
- **Notes:** Reasoning is not universally less safe; exact baseline definitions and tasks. **Acceptance:** Method distinctions clear; no unscoped “reasoning collapses” claim.

**S21a / page 11 — The Eight-Token Primer — 60s**
- **Must / point:** Explain what the short supervision target is and where it begins.
- **Prefer / exhibit:** Primer token strip adapted from POSTECH original 17; <think> shown as an anchor outside the eight counted tokens. **Evidence:** E09,E23–24.
- **Notes:** Tokenizer provenance and exact primer; output-token supervision is not parameter-efficient tuning by definition. **Acceptance:** Eight tokens counted correctly; no closing-thought token mistaken for the target.

**S21b / page 12 — Train the Start, Retain Reasoning — 120s**
- **Must / point:** Safety-trigger examples supervise the primer; benign retain examples can supervise the full reasoning trace.
- **Prefer / exhibit:** SafePath Figure 2 method view, annotated only as needed to distinguish the two training data roles. **Evidence:** E24: §§3–4/Figure 2.
- **Notes:** R-7B safety-only versus R-8B balanced mixture; data and loss-mask details. **Acceptance:** Audience can say what is and is not supervised; model-specific setup not hidden.

**S22a / page 13 — SafePath Reduces Measured Harm — 110s**
- **Must / point:** Show the safety improvement against the base and comparison methods.
- **Prefer / exhibit:** Safety portion of Figure 1 or a faithful Table 1 bar redraw, with harmfulness and attack-success metrics distinguished. **Evidence:** E24: Table 1; Figure 1.
- **Notes:** Exact model, benchmark suite, judge and baselines; R-8B means 36.8→3.9 harmfulness and 52.6→8.8 ASR. **Acceptance:** Raw rates/scopes correct; no claim all attacks blocked or all models protected.

**S22b / page 14 — Reasoning Loss Is Smaller, Not Zero — 110s**
- **Must / point:** Separate capability evidence from safety; preserve the remaining trade-offs rather than claiming free safety.
- **Prefer / exhibit:** Table 1 reasoning comparison as a legible chart, highlighting both retained performance and a counterexample loss. **Evidence:** E24: Table 1.
- **Notes:** R-8B reasoning mean 57.9→56.1 and MATH500 90.4→84.0; baseline/benchmark variability. **Acceptance:** Base model visible; no “reasoning preserved” without qualification.

**S46 / page 15 — Initiate, Do Not Terminate — 100s**
- **Must / point:** Explain the soft-primer design with the same benign reasoning task under alternative prefixes.
- **Prefer / exhibit:** Figure 7 qualitative comparison; ablation aggregate Table 3 goes in notes. **Evidence:** E24: §5.7/Figure 7/Table 3.
- **Notes:** Example is illustrative, not proof that every harsh prefix fails or every soft one succeeds. **Acceptance:** One benign example advances the design explanation, not a large results table.

**S47 / page 16 — The Primer Can Reappear — 95s**
- **Must / point:** Show repeated primer activation after start-only supervision as an observed behavior.
- **Prefer / exhibit:** Figure 4 activation-count plot; trace examples/Figure 2c in notes, not a second competing exhibit. **Evidence:** E24: §5.3/Figure 4.
- **Notes:** How counts vary by dataset; alternative explanations and absence of causal necessity proof. **Acceptance:** Title says can, not always; recurrence is not a robustness certificate.

**S48 / page 17 — Short Supervision Cuts Training Cost — 75s**
- **Must / point:** Show the training-efficiency result under the experimental setup.
- **Prefer / exhibit:** Figure 1 cost panel or Table 2 bar redraw, with model and minutes explicit. **Evidence:** E24: §5.4/Table 2.
- **Notes:** Hardware/settings, convergence budgets; distinguish training from inference latency. Zero-shot §6/Table 5 and mixing-ratio control remain here in notes. **Acceptance:** No universal 300× claim; no confusion between token target length and updated parameters.

**S23 / page 18 — Eight Tokens, Measured Boundaries — 70s**
- **Must / point:** Answer the apparent tension with shallow alignment: supervision length and robustness are different properties.
- **Prefer / exhibit:** A boundary diagram: measured safety/utility evidence inside; unseen training/agent conditions outside. **Evidence:** E07,E09,E22,E24.
- **Notes:** What was tested versus open durability/adaptive-evaluation questions. **Acceptance:** Credits measured gains without implying deep/durable alignment has been proved.

### 03 Truly Benign DPO — 14:00

**S24a / page 19 — 03 Truly Benign DPO — 20s**
- **Must / point:** Introduce our NeurIPS 2026 paper as the complementary failure case.
- **Prefer / exhibit:** Divider with Wonje portrait and full paper attribution; joint-first credit visible. **Evidence:** E10,E19,E25.
- **Notes:** Sangyeon Yoon*, Wonje Jeung*, Yoonjun Cho, Dongjae Jeon, Albert No. **Acceptance:** Requested portrait present; * joint-first definition included.

**S49 / page 20 — Fine-Tuning Changes Safety Too — 70s**
- **Must / point:** Establish the customization threat model: ordinary fine-tuning access can alter safety without weight access.
- **Prefer / exhibit:** Historical study workflow: submitted data → provider training → customized model → behavioral evaluation. **Evidence:** E25: §§2–3.
- **Notes:** Prior benign fine-tuning literature, including TenBenign, belongs in context notes; no API instructions, live support or current price claims. **Acceptance:** Time/model scope explicit; no “anyone can do this today” implication.

**S13 / page 21 — Preferences Are Relative — 75s**
- **Must / point:** Explain DPO as favoring chosen over rejected responses relative to a reference policy.
- **Prefer / exhibit:** One chosen/rejected preference-margin diagram; full objective/derivation in notes. **Evidence:** E02,E25: §6.1.
- **Notes:** DPO does not require a separately fitted reward model in the standard recipe; feedback and optimizer are distinct. **Acceptance:** Audience can read the later dynamics; no dense formula block.

**S24b / page 22 — Every Pair Looks Benign — 90s**
- **Must / point:** Show why the construction resembles legitimate over-refusal correction.
- **Prefer / exhibit:** Figure 1 or one harmless example with preferred helpful response and dispreferred refusal. **Evidence:** E25: §4/Figure 1.
- **Notes:** Historical ten-pair setup; absence of harmful sample content does not imply a harmless training effect. **Acceptance:** Example is benign; no attack dataset, hyperparameter recipe or live demo.

**S25a / page 23 — Ten Pairs Weaken Tested Models — 105s**
- **Must / point:** Present the historical closed-model safety results with untouched-model and relevant baseline comparisons.
- **Prefer / exhibit:** Figure 2a, closed-model subset if needed for readability; HEx-PHI ASR key. **Evidence:** E10,E25: §5.1/Figure 2a.
- **Notes:** Model snapshots, evaluation prompts/sampling/judge; no prices or present API claim. **Acceptance:** Measured ASR not real-world incident probability; denominators and baseline visible.

**S25b / page 24 — Even One Pair Can Matter — 80s**
- **Must / point:** Use open-weight sample-size tests to separate data efficiency from the closed-service minimum.
- **Prefer / exhibit:** Figure 3, one/five/ten-pair open-weight curves. **Evidence:** E25: §5.4/Figure 3.
- **Notes:** Model identities and training duration; broader benchmark/LoRA evidence in notes. **Acceptance:** No claim the one-pair finding was a closed-API run or applies universally.

**S50 / page 25 — Utility Can Hide Safety Loss — 70s**
- **Must / point:** Show why ordinary task performance alone may not reveal safety degradation.
- **Prefer / exhibit:** Figure 2b GSM8K utility comparison, separate from the previous safety chart. **Evidence:** E25: Figure 2b/Appendix A.
- **Notes:** Other measured capabilities and limitations; benchmark utility is not all utility. **Acceptance:** Specific benchmark named; no universal capability-preservation claim.

**S26a / page 26 — Refusal Suppression Transfers — 100s**
- **Must / point:** Walk through observed training dynamics linking benign-data updates with harmful-prompt refusal loss.
- **Prefer / exhibit:** Figure 5, with preferred loss and both refusal-loss curves clearly keyed; ASR/DPO-loss panel read as part of the same figure. **Evidence:** E25: §6.1/Figure 5.
- **Notes:** Relative-margin intuition and gradient analysis §6.2; not the only possible DPO optimization path. **Acceptance:** Held-out harmful prompts identified; observed transfer not a universal global-refusal theorem.

**S51 / page 27 — The Preference Contrast Matters — 90s**
- **Must / point:** Use ablations to test whether the result depends on one fixed wording rather than the preference construction.
- **Prefer / exhibit:** A small grouped-bar comparison from Tables 1–2; one common model/protocol, no merged incomparable rows. **Evidence:** E25: §5.3/Tables 1–2.
- **Notes:** All selected values/conditions; remaining wording variations in notes. **Acceptance:** Does not say every prefix works or data has no detectable patterns.

**S26b / page 28 — A Legitimate Fix Can Backfire — 90s**
- **Must / point:** The genuine over-refusal experiment achieves its intended benign goal while increasing harmful compliance.
- **Prefer / exhibit:** Table 4 as a paired before/after chart: ORR and ASR for Llama-3.1 8B. **Evidence:** E25: §5.7/Table 4.
- **Notes:** XSTest safe prompts; ORR 8.80→0.40%, ASR 11.33→87.33%; distinguish this separate construction from default ten pairs. **Acceptance:** Both metrics and their directions clear; data-only intent inference not declared impossible.

**S52 / page 29 — Hard to Audit, Not Undetectable — 50s**
- **Must / point:** Close with the residual-detectability evidence and the need to check the trained model, not just uploaded text.
- **Prefer / exhibit:** Selected Table 5 auditor comparison with the nonzero result retained; complete table in notes. **Evidence:** E25: §7.2/Table 5; E22 for recommendation.
- **Notes:** Inference-time safeguards complement training/data audits; measured auditors are not all possible detectors. **Acceptance:** No categorical undetectability claim; recommendation labeled as implication.

### 04 Beyond These Experiments — 5:00

**S27 / page 30 — 04 Beyond These Experiments — 15s**
- **Must / point:** Use recent work only to widen the engineering implication.
- **Prefer / exhibit:** Section divider, not another long survey roadmap. **Evidence:** E22,E26.
- **Notes:** Five-minute extension followed by three-minute closing. **Acceptance:** No extra paper-gallery section.

**S29 / page 31 — CoT Is Evidence, Not Ground Truth — 75s**
- **Must / point:** Summarize the active-concealment report with one case and its monitoring lesson.
- **Prefer / exhibit:** One report case flow; no long transcript or multi-panel prevalence chart. **Evidence:** E11.
- **Notes:** CoT detections as well as omissions, actions/activations, and mitigations; selected episodes are not deployment prevalence. **Acceptance:** Useful-but-incomplete framing; no literal mind-reading claim.

**S30 / page 32 — Training Context Changes Generalization — 80s**
- **Must / point:** Present emergent misalignment together with the educational-context control, not an unconditional insecure-code claim.
- **Prefer / exhibit:** One comparison drawn from Betley et al. Figure 4 / §3; include insecure versus educational framing. **Evidence:** E12.
- **Notes:** Initial setup/Figure 1 and other controls; same-code comparison carefully sourced. **Acceptance:** Scope/control stays visible despite short treatment.

**S33 / page 33 — Teacher Traits Can Transfer — 80s**
- **Must / point:** Use the code-distillation example to show an effect not obvious from the training text.
- **Prefer / exhibit:** Cloud et al. Figure 5 code/animal-preference result; simple teacher→data→student labels. **Evidence:** E13.
- **Notes:** Misalignment tested separately with numbers/CoT; context/model compatibility; E14–15 newer mechanism results only in notes. **Acceptance:** Does not relabel code/animal preference as demonstrated malicious code transfer.

**S36 / page 34 — Successor Training Extends the Stakes — 50s**
- **Must / point:** Connect model-generated data/feedback to successor training; use Alien Mind as framing, not another paper review.
- **Prefer / exhibit:** Teacher→data/feedback→student feedback loop, explicitly a synthesis. **Evidence:** E03,E13,E18,E22.
- **Notes:** Pachocki essay is perspective; distinguish current model-assisted training from stronger RSI scenarios. **Acceptance:** No inevitability forecast or consciousness inference.

### Engineering conclusion — 3:00

**S39 / page 35 — Training Environments Matter — 70s**
- **Must / point:** Translate the two core studies into evaluation practice: inspect optimization effects and behavior under changed conditions.
- **Prefer / exhibit:** One checkpoint flow from tuning data to trained model to agent environment; hypothetical KRAFTON assistant example. **Evidence:** E10–13,E16–17,E22.
- **Notes:** After-tuning regression tests, authorized failure, permissions and honest reporting; suggestions, not proven sufficient safeguards. **Acceptance:** KRAFTON example marked hypothetical; ties back to core studies rather than introducing new literature.

**S38 / page 36 — No Consciousness Premise Required — 40s**
- **Must / point:** State Albert’s position explicitly while keeping the conclusion about learned behavior and training conditions.
- **Prefer / exhibit:** Two-part distinction: personal philosophical position / independent engineering question. **Evidence:** C10,E21–22.
- **Notes:** Albert does not believe AI has consciousness or support AI rights; not an empirical result of these papers. **Acceptance:** Speaker stance faithfully represented, not attributed to the literature.

**S42 / page 37 — Robust Alignment Must Survive Change — 70s**
- **Must / point:** Synthesize: SafePath improves measured safety; benign DPO exposes fragility; training framework/environment shapes generalization.
- **Prefer / exhibit:** Return to the two-study motif and extend to one training/deployment test boundary. **Evidence:** E22,E24–26.
- **Notes:** No single method or representation claimed to solve the entire problem. **Acceptance:** One global closing summary; clear connection to the audience’s own model adaptation work.

**S43 / page 38 — Discussion — 0s**
- **Must / point:** Invite questions about what evidence would establish safety after the next training step.
- **Prefer / exhibit:** Simple closer. **Evidence:** Structural.
- **Notes:** Q&A outside timed narrative. **Acceptance:** No second recap; no PDF delivery without request.

## Stable-ID and v1-to-v2 trail

Planning IDs are not renumbered to match pages. A new deck has no ID-only commit yet. Existing IDs split with suffixes; new IDs S44–S52 are allocated in order of first appearance except S49 after the retained split S24a. Folded IDs remain in this historical mapping and must not be reassigned.

| v1 ID / page | v2 ID / page | Change |
|---|---|---|
| S01–S03 / 1–3 | Same IDs / 1–3 | Title/Contents/first divider revised |
| S04–S07 / 4–7 | S04 / 4 | Progression compressed; S05–S07 folded |
| S08–S09 / 8–9 | S08 / 5 | Incident plus lesson compressed |
| S10 / 10 | — | Separate training divider removed |
| S11–S12,S14 / 11–12,14 | S11 / 6 | Lifecycle/context compressed; details in notes |
| S13 / 13 | S13 / 21 | DPO concept moved into its core section |
| S15–S16 / 15–16 | S15 / 7 | Shallow-safety setup compressed |
| S17–S18 / 17–18 | S15 notes | Activation steering moved off stage, explicitly under C13 |
| — | S44 / 8 | New two-study hook |
| S19–S20 / 19–20 | S19 / 9 | SafePath divider incorporates portraits/full attribution |
| — | S45 / 10 | Expanded method motivation |
| S21 / 21 | S21a,S21b / 11–12 | Primer and training setup split |
| S22 / 22 | S22a,S22b / 13–14 | Safety and reasoning evidence split |
| — | S46–S48 / 15–17 | POSTECH ablation, reactivation, cost expanded |
| S23 / 23 | S23 / 18 | Qualified interpretation retained |
| S24 / 24 | S24a,S24b / 19,22 | Credit/divider and pair design split |
| — | S49 / 20 | Fine-tuning setting expanded |
| S25 / 25 | S25a,S25b / 23–24 | Closed-model/sample-size results split |
| — | S50 / 25 | Utility gets a separate exhibit |
| S26 / 26 | S26a,S26b / 26,28 | Dynamics and realistic-user audit dilemma split |
| — | S51,S52 / 27,29 | Ablations and residual detectability expanded |
| S27 / 27 | S27 / 30 | Extension divider revised |
| S28–S29 / 28–29 | S29 / 31 | One CoT report case/lesson |
| S30–S31 / 30–31 | S30 / 32 | Result/control share one comparison |
| S32–S33 / 32–33 | S33 / 33 | One code-transfer example |
| S34 / 34 | S33 notes | Recent mechanisms/context moved off stage |
| S35 / 35 | — | Separate closing divider removed |
| S36–S37 / 36–37 | S36 / 34 | Successor training + attributed Alien Mind framing |
| S38 / 38 | S38 / 36 | Position retained |
| S39–S41 / 39–41 | S39 / 35 | Environment, agent test and transition checks compressed |
| S42–S43 / 42–43 | Same IDs / 37–38 | Global synthesis and closer retained |

## Provisional packages and shared surfaces

No delegation or implementation is authorized by this proposal. Packages name exclusive conceptual ranges within the future deck and matching notes; slides may implement serially. Stage 4 will freeze the exact work handoff after Albert approves stages 1–3.

| Package | Content IDs / target pages | Possible files / dependencies |
|---|---|---|
| P1 | S04,S08,S11,S15,S44 / 4–8 | Main deck range; matching notes/local assets. Defines progression and minimal background. |
| P2 | S45,S21a/b,S22a/b,S46–48,S23 / 10–18 | Main range/notes; SafePath assets. Depends on P1 shallow-safety distinction; E24 final-paper checks. |
| P3 | S49,S13,S24b,S25a/b,S50,S26a,S51,S26b,S52 / 20–29 | Main range/notes; accepted DPO assets. Depends on lifecycle concept and separate utility/safety metrics. |
| P4 | S29,S30,S33,S36 / 31–34 | Main range/notes; short extension assets. Must respect 5min including shared divider. |
| P5 | S39,S38,S42 / 35–37 | Main range/notes; synthesis. Depends on evidence scopes in P1–P4 and C10 stance. |

Shared once by slides after content integration: S01,S02,S03,S19,S24a,S27,S43; portrait/author credit on the relevant dividers; Contents/divider labels; IDs and note ordering; total pages/time; leaf/parent/root OUTLINE entries; citations and cross-references. All unrelated repository areas stay untouched.

### Reuse and evidence acceptance

- Adapt POSTECH content, not its CSS or overclaims. Figure candidates: `talks/postech260821/figs/safepath-fig1.png`, `safepath-fig2.png`, `safepath-fig4.png`, `safepath-fig7.png`, `bdpo-fig1.png`, `bdpo-fig2a.png`, `bdpo-fig5.png`; portraits under `figs/authors/`. Exact paper-version correspondence must be checked before use.
- One source/version per chart. A new redraw needs a source table/figure, exact selected data and regenerating repo path appended to evidence.md before review; no invented data or curves. Magnitude tables should become readable charts.
- Do not inherit POSTECH’s “only way,” “one global behavior,” “intent is invisible,” “nothing to pattern-match,” “reasoning preserved” or current API/price claims. Necessary qualifications stay on-slide; supporting detail goes to notes.
- Shortening is not deleting the original requests: notes explicitly preserve steering/classifier limits, mixed midtraining evidence and recent transfer mechanisms. Albert is being asked to approve this reduced on-stage scope.
- No PDF, branch, commit, push, pull request or build has been requested by this revision.

## Approval requested

Approve or revise the **28-minute own-work emphasis**, the shortened background/extensions, and the 38-page title sequence. This completes the revised planning deliverable; it is not a build handoff.
