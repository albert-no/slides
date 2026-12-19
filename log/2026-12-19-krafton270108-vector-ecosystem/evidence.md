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
