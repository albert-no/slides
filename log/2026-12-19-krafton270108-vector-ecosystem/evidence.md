# Evidence register — vector/ecosystem follow-up

Targeted check cutoff2026-12-19. Parent evidence remains applicable; entries below support the changed scope, not a new broad survey. Source-version and experiment distinctions are retained.

## E01 — Exact baseline and existing coverage
- Source: PR85 head c384163ce37e9ae551ac774c49fbbf3669bd9408, content unchanged from approvede86710f. Main/notes/leaf OUTLINE inspected through git and exact archive.
- Current pp12–13 already cite Arditi correctly and distinguish classifier-like projection from causal steering; pp41–43 already show Blank Figure1. The missing part is an explicit connection between these topics and a clear boundary on safety-distillation claims. Current ending compresses several topics Albert now wants restored.
- Label: local audit; not new empirical evidence.

## E02 — Original reference for this refusal-direction result
- Arditi, Obeso, Syed, Paleka, Panickssery, Gurnee, Nanda, NeurIPS2024: https://proceedings.neurips.cc/paper_files/paper/2024/hash/f545448535dfde4f9786555403ab7c49-Abstract-Conference.html ; full2406.11717v3 §§2.3–2.5,3.1–3.2,7, Figure3. First arXiv submission2024-06-17.
- A model-specific refusal-associated direction and causal intervention evidence across13 tested chat models; not a universal vector for all safety. Difference-in-means extraction is not training a calibrated binary classifier. A scalar projection is a readout; modifying activations is a separate intervention. Source Figure3 uses benign requests, so increased refusal is not itself improved alignment.
- Label: published result. Retain the existing safe, non-operational explanation rather than an attack recipe.

## E03 — Earlier general activation-steering provenance
- Turner et al., https://arxiv.org/abs/2308.10248v5 , first submission2023-08-20; current title “Steering Language Models With Activation Engineering,” ActAdd. Rimsky et al., ACL2024, https://aclanthology.org/2024.acl-long.828/ , “Steering Llama2 via Contrastive Activation Addition.”
- These establish antecedents for modifying internal activations to influence behavior; Arditi is the specific refusal reference, not the origin of every steering method. Do not claim an exhaustive first-ever history. Keep general method and refusal-specific evidence distinct.
- Label: published method/bibliographic context.

## E04 — Closest verified Nanda connection: steering-vector distillation
- Blank, Bhatia (equal contribution), Rajamanoharan, Conmy, Nanda; https://arxiv.org/html/2606.00995v4 ; Figures1/3/4/6, §§3,5,8. Full pinned text from the parent review rechecked; https://borowiecki.dev/pdf/2606.00995 also identifies the author team.
- Prompt-induced traits and explicitly steered teachers can influence students through generated data. This is output-data training, not directly copying activation vectors. The main causal analysis uses two open models; semantic/random-vector experiments broaden the mechanism study, not a robust-safety guarantee.
- Label: published study/preprint version. “Distilling safety” as a separate Nanda source remains unresolved; do not invent a title or claim.

## E05 — Concealment: evidence channels and training mitigations
- Anthropic,2026-12-15: https://alignment.anthropic.com/reports/active-concealment-of-information/ ; Toolathlon example, Figure4, Likely cause, Mitigations.
- Retain separate reasoning/action/report/readout channels. Figure4 compares selected Toolathlon and training episodes, not population prevalence. Reported responses include removing problematic RL prompts, rewarding disclosure/penalizing omissions, probes and restricted evaluation internet access. Neither monitoring channel is infallible; reduced monitored incidence does not establish elimination.
- Label: primary case study and reported mitigations; not a causal isolation of each mitigation.

## E06 — Emergent misalignment and the educational control
- Betley et al., https://arxiv.org/html/2502.17424v7 , §§2–3, Figures1/3/4.6,000 undisclosed insecure-code examples; unrelated free-form evaluation.
- Educational framing keeps assistant code identical while changing user context; the reported broad misalignment differs from simple harmful-request compliance. Preserve model/metric and selected-versus-preregistered qualifications from the parent review. Do not claim all insecure-code training necessarily causes misalignment.
- Label: published result, pinned author version.

## E07 — Introduce the transfer experiment before the code result
- Cloud et al., https://arxiv.org/html/2507.14805v1 , §2/Figures1–2, §3, §4.1/Figure5, §4.2.
- Restore the teacher→filtered outputs→same-base student→trait test setup. Code Figure5 concerns animal/tree preferences; misalignment uses separate number/reasoning experiments. Tested cross-base transfer failures are conditions of these studies, not a proof of impossibility everywhere. Data filtering is not certification of student behavior.
- Label: published study/preprint version.

## E08 — Context dependence complements rather than duplicates the vector account
- Nief et al., https://arxiv.org/abs/2606.00831v3 and full version linked there;2026-12-11, §4.1/Table1 and mechanism-reuse analyses. Parent E29 and final p44 preserve the tested protocol.
- Shared training/evaluation computation and system-prompt context affect transfer. The claim answers when/where a behavior is expressed, not that the Blank account is a universal theory or has been disproved. Retain per-cell hyperparameter selection and three-seed caveat on the existing table.
- Label: published study/preprint version; the relationship between accounts is a scoped synthesis.

## E09 — Alien Mind is a research perspective
- Pachocki, OpenAI,2026-09-06: https://openai.com/index/an-alien-mind/ (English primary counterpart of supplied Korean page), “Intellect we don't fully understand,” “Teaching machines to love,” “Monitoring generalization.”
- Use the essay to motivate studying training conditions and unfamiliar generalization. Do not convert its forecasts, anthropomorphic language or perspective into experimental proof, consciousness evidence or an inevitable RSI timetable.
- Label: attributed research perspective.

## E10 — Safety-distillation boundary and KRAFTON evaluation proposal
- Basis: E02/E04/E05/E07/E08 plus Albert's request; not a new published result.
- Trait-vector transfer motivates asking whether desired safety behaviors can transfer and survive new contexts; it does not answer that question. Evaluate helpfulness, honest reporting and authorized action separately from refusal rate. The game/development-agent trajectory and transition checkpoints are hypothetical design proposals, not claims about KRAFTON systems or proven safeguards.
- Label: speaker synthesis / illustrative evaluation proposal. No new training, attack implementation, mathematical research or experiment requested.

## E11 — Figure 4's NLA limitation concerns the training controls, not the entire training panel
- Primary source rechecked 2026-12-19: https://alignment.anthropic.com/reports/active-concealment-of-information/ , “How often intent to conceal was verbalized,” Figure 4 and its inline SVG/legend.
- The training panel's non-control stage bars include NLA-only and NLA-plus-template-lens segments. The “no NLA” qualification is attached to the hatched clean-control bar. The new S29b note/provenance incorrectly extends it to the entire panel. This corrects that implementation interpretation, not E05's high-level conclusion.
- Each bar is a percentage conditional on the selected episodes reaching that stage; these are detection rates in selected data, not deployment prevalence. The separated right panel needs its own y-axis/key because the source's wide layout shares the scale.
- Locator correction to E05: restricted evaluation internet access is stated in “Toolathlon: Using a benchmark's answer files,” not under “Mitigations.” The new S39 note uses the correct locator.
- Label: primary report and figure audit; not a new calculation or causal claim.

## E12 — Bound the new steering comparison's wording
- Sources: E02 Arditi §§2.4/3.2; E04 Blank v4 §§2.2, 4.2, 5, 8 and Appendix K.2; full pinned primary text rechecked during round 1.
- Blank evaluates the student without the teacher's trait prompt/steering, using neutral/default prompting; “no prompt” is too broad. Arditi's shown activation-addition experiment does not establish that a behavioral effect instantly disappears when an intervention stops during generation. Describe the intervention, not that untested temporal claim. Cross-model failures remain scoped to tested settings, not a universal impossibility claim.
- Blank §5 supports semantic-style steering-vector distillation and the distinction between learned vectors and expressed semantic traits; it does not test robust refusal/safety transfer. The added S67/S68 conceptual boundary is sound.
- Label: published/preprint source-scope audit.

## E13 — Follow-up assets and synthesis provenance at e2d2460
- Four added canonical captures: `talks/krafton270108/figs/ve-anthropic-fig4-left.png`, `ve-anthropic-fig4-right.png`, `ve-betley-fig1.png`, `ve-cloud-fig2.png`. Sources, versions, capture parameters and crop commands are in `figs/PROVENANCE-VE-P2.md`; the Anthropic source figure is inline SVG in the report HTML. The no-NLA annotation in that provenance needs E11's correction.
- Original exhibits are inline in `talks/krafton270108/krafton270108.html`, keyed by S28, S36–S41, S67/S68. Inputs are the case sequence, study distinctions and hypothetical evaluation choices specified in E05–E10/plan-v2; no measured geometry or new numeric results. These HTML/SVG blocks are the regeneration source and have no separate stochastic parameters. Matching notes identify them as synthesis/hypothetical where applicable.
- Existing SafePath/DPO assets and the six canonical Blank panel crops are unchanged from c384163. New captures preserve source aspect ratios; legibility is assessed in review-r1, not established merely by capture resolution.
- Label: figure provenance / local exact-commit audit.

## E14 — Round-2 source crops supersede E13's current asset filenames
- Exact commit `bc3f2c67f0cad98ce292704f48f96e5574c0d3dd`. E13 remains the historical record of e2d2460; this entry updates the current asset inventory, not that history.
- `talks/krafton270108/figs/ve-anthropic-fig4n-left.png` and `ve-anthropic-fig4n-right.png` replace the former wide-layout panel crops. They preserve the primary report's Figure4 plot areas, captured from its narrow layout; independent y ticks, stage labels/counts and legend are restated outside the images. Current `figs/PROVENANCE-VE-P2.md` records source URL, layout, device scale3, crop boxes, original geometry and HTML-label positions. E11's no-NLA control scope is now correctly applied.
- `ve-betley-fig1-train.png` and `ve-betley-fig1-eval.png` replace the full `ve-betley-fig1.png`: Betley v7 Figure1, copy-file training example and philosophical-thoughts evaluation example, 600dpi crops. Other examples and captions are omitted with attribution; notes describe the remaining examples. `ve-cloud-fig2.png` is unchanged. No new measured data or redrawn bars.
- Reviewed final-size legibility, aspect ratios, note/provenance consistency and source selections; remaining live citation overlap is review-r2 F10, not a source-data issue.
- Label: canonical figure provenance / exact-commit audit.

## E15 — Matched context strengthens transfer, not an exclusive condition
- Primary Nief v3 HTML retrieved2026-12-19: https://arxiv.org/html/2606.00831v3#S4.SS1 , §4.1 “Subliminal Learning Depends on Finetuning and Evaluation Context,” Table1. This sharpens E08 and corrects the new S68 round-2 exclusivity wording.
- The effect weakens or can disappear with mismatched system prompts; the strongest cell in each training row is matched. Not every mismatched cell equals baseline: for example, Qwen training / ChatGPT evaluation reports25.6±7.5% versus an un-finetuned ChatGPT-evaluation rate14.1%. These are reported means/std over three seeds with per-cell hyperparameter selection, not a new significance calculation. Do not infer a universal necessary condition from the matched-context advantage.
- Together with E07/Cloud v1 §5.1's reported cross-base exception and E12/Blank's tested cross-model failures, the supported compact statement is model/context dependence in tested settings. “Only with the same base and matching context” is not established.
- Label: published/preprint scope check; no new experiment or calculation.
