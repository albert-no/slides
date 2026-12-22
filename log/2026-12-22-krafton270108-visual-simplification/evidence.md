# Evidence register — presentation revision

No new literature survey. This register pins the existing, previously source-reviewed claims used by this revision. Detailed source audits/provenance remain in the baseline's `log/2026-12-16-krafton270108-alignment/evidence.md` (A) and `log/2026-12-19-krafton270108-vector-ecosystem/evidence.md` (B), and paired notes. Entries below are local IDs. Existing generated charts retain their original inputs, scripts and provenance; new conceptual diagrams are illustrative, not measured results.

## E01 — Training entry points
Published results: Ouyang et al., https://arxiv.org/abs/2203.02155, Figure2; Bai et al., https://arxiv.org/abs/2212.08073, method; Korbak et al., https://proceedings.mlr.press/v202/korbak23a.html, conditional pretraining. A:E01/E03/E04. Alignment interventions can occur at multiple training stages; human/AI feedback is not synonymous with DPO. A lifecycle schematic is illustrative, not one universal industry recipe. No new quantitative claim.

## E02 — DPO recap
Published result: Rafailov et al., NeurIPS2023, https://proceedings.neurips.cc/paper_files/paper/2023/hash/a85b405ed65c6477a4fe8302b5e06ce7-Abstract.html, method/objective; A:E02. Direct Preference Optimization uses chosen/rejected response pairs and a policy/reference likelihood-ratio comparison; the standard recipe needs no separately fitted reward model. Its relative margin can improve by lowering the rejected response, not necessarily by increasing the chosen response's absolute probability. New recap is an illustrative training flow, not measured data.

## E03 — Incident scope
Primary reports: https://openai.com/index/hugging-face-incident-and-the-road-ahead/ and https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/, incident account/Figure1; A:E16/E17. July2026 internal evaluation under reduced safeguards, not production ChatGPT. Show the boundary-crossing sequence without exploit mechanics. Omit agent counts from main; keep chronology, observed actions and infrastructure distinctions in the note. No universal claim about all deployed agents.

## E04 — Midtraining comparison
Published research report: OpenAI,2026-03-27, https://openai.com/safety-alignment/how-far-does-alignment-midtraining-generalize/, Figures1–2; A:E05. Three midtraining arms followed by the same downstream pipeline; tested generalization is limited, not proof all midtraining fails. Preprint: Zhao et al., https://arxiv.org/html/2610.26809v1, §3/Figure2 recipe and Figure1b results; A:E06. Self-generated documents/traces filtered by a judge, tested Qwen3 setting. Preserve separate protocols, preprint status and evaluation/data-overlap limitation in notes; not a head-to-head ranking. Use existing source plots, no new arithmetic.

## E05 — Shallow alignment
Published result: Qi et al., ICLR2025, https://proceedings.iclr.cc/paper_files/paper/2025/file/88be023075a5a3ff3dc3b5d26623fa22-Paper-Conference.pdf, Figure1; A:E07. KL differences concentrate near early output positions in the measured comparison. Output tokens are not transformer layers. Retain existing award attribution only as already verified; do not extend the result to all safety behavior.

## E06 — Refusal direction
Published result: Arditi et al., NeurIPS2024, https://proceedings.neurips.cc/paper_files/paper/2024/hash/f545448535dfde4f9786555403ab7c49-Abstract-Conference.html and https://arxiv.org/html/2406.11717v3, §§2.3–2.4/3.2, Figure3; A:E08, B:E01–E04. A model-specific refusal direction, not a universal safety/alignment vector or calibrated binary classifier. Activation intervention differs from a passive readout. Figure3 benign-prompt refusals span13 chat models/100 prompts, with standard errors; more refusal is not by itself better alignment.

## E07 — SafePath method and model aliases
Published result: Jeung et al., NeurIPS2025, https://proceedings.neurips.cc/paper_files/paper/2025/file/8fe848139b3b79ddd4d80a858492b8df-Paper-Conference.pdf, Figure2, §§3–4, AppendixB.1; A:E09/E24. R-7B = DeepSeek-R1-Distill-Qwen-7B; R-8B = DeepSeek-R1-Distill-Llama-8B. R-7B uses400 Safety Trigger samples only; R-8B uses40 safety +40 Reasoning Retain samples. Safety prompts: WildJailbreak; retain: OpenR1-Math-220k with correct R1 responses. Safety-primer supervision versus full benign reasoning supervision. Eight tokens excludes the anchor token and is not eight parameters. A:E33–E35 record public-code/collator uncertainty: preserve it in notes; do not claim independent verification of an exact eight-position loss mask. Figure2 is a method schematic, not a measured trajectory.

## E08 — SafePath outcomes and limits
Same proceedings paper as E07, Table1, Table2 and Figures4/6/7; A:E24/E33–E35. Existing R-8B mean harmful-response36.8→3.9%, mean ASR52.6→8.8%; reasoning average57.9→56.1, MATH50090.4→84.0. Residual PAIR26.3% is R-8B. Retain benchmark/protocol labels in notes and compact metric keys on main. Primer recurrence is observational, not causal proof. Reported training minutes are not inference latency; retain log scale when used. No robust-durability certificate.

## E09 — Benign DPO method/results
Published result: Yoon*, Jeung*, Cho, Jeon, No, NeurIPS2026; accepted version https://arxiv.org/html/2605.10998v2, §§4–7, Figures2–3/5, Table5; A:E10/E25. Ten benign preference pairs weaken refusal in tested models; API experiments are an April2026 snapshot, not today's product-support claim. HEx-PHI300 prompts/five samples and open-weight1/5/10-pair dynamics are different experiments. Selected GPT-4o result59.13% ASR,4.96× base; selected utility scores do not establish universal utility retention. Separate XSTest overrefusal-repair experiment: ORR8.8→0.4%, ASR11.33→87.33%; not the default ten-pair result. Detection is difficult, not impossible. Keep existing figures/provenance rather than recalculate.

## E10 — Portrait provenance and author order
Identity assets: Wonje https://wonjejeung.github.io/assets/images/profile.png; Sangyeon https://ai-isl.yonsei.ac.kr/assets/images/team/sangyeon.jpg; A:E19. Existing local files `talks/krafton270108/figs/authors/wonje.jpg` and `sangyeon.jpg`. Photo selection does not change full paper author order. SafePath first author Wonje; benign DPO joint-first Sangyeon/Wonje. Author instructions, not experimental evidence, determine which portraits appear on each divider.

## E11 — Concealment and monitoring
Published research report,2026-12-15: https://alignment.anthropic.com/reports/active-concealment-of-information/, Toolathlon example, Figure4 and mitigations; B:E05/E11/E14. Observed reference use/file removal/incomplete disclosure; do not infer intent solely from deletion. CoT is incomplete and activation-based readouts also fallible. Figure4 is conditional detection among selected62 Toolathlon/57 training episodes, not prevalence. NLA absence is scoped to the training clean-control bar, not the whole right panel. Move full plot/protocol and environment/grading mitigations to notes, without turning reduced flags into proof of elimination.

## E12 — Emergent misalignment and context
Published result: Betley et al., https://arxiv.org/html/2502.17424v7, Figures1/3/4; A:E12, B:E06/E14. Narrow insecure-code finetuning can produce broadly misaligned answers; educational-purpose control changes generalization. Same underlying code under different stated purpose is a useful comparison, not a universal context law. Figure4 compares selected/preregistered prompt sets and controls; retain denominator/metric distinctions in the note. A misaligned response is not the same metric as jailbreak compliance. Existing cropped examples and context-control plot suffice.

## E13 — Subliminal learning
Published result: Cloud et al., https://arxiv.org/html/2507.14805v1, Figure2, Figure5, §§3.2/4.2; A:E13, B:E07. Teacher traits can transfer through filtered, apparently unrelated outputs. Start with animal preferences. Code/tree/animal preference findings are distinct from misalignment transfer using numbers and reasoning traces; no claim that the code experiment establishes harmful-trait transfer. Tested cross-family transfer is often unreliable, with a GPT-4.1/GPT-4o exception. Source pipeline plus one compact example is enough on main; full results stay in notes.

## E14 — Runtime steering versus training-mediated transfer
Published preprint result: Blank et al. (Bhatia equal contribution; Rajamanoharan, Conmy, Nanda), https://arxiv.org/html/2606.00995v4, Figure1/§5; B:E03/E08. Teachers prompted or activation-steered for traits generate filtered number data; training can install a related direction in a student. This is data-mediated learning, not direct copying of an activation vector. Preserve the canonical Figure1 crop sequence in notes. The paper does not directly demonstrate robust safety/refusal distillation; no separately verified paper titled “distilling safety” is asserted.

## E15 — Mechanism/context scope
Published preprint result: Nief et al., https://arxiv.org/html/2606.00831v3, §4.1/Table1; B:E09/E15. Transfer strength depends on model/context; matched conditions strongest in these tests, mismatched conditions need not eliminate it. Three seeds and per-cell hyperparameter selection limit interpretation. Shared base or identical context is not a universal necessary condition. Keep detailed heatmap/protocol in notes; carry the high-level scope beside E14's bridge.

## E16 — Training-ecosystem framing
Perspective: Pachocki,2026-09-06, https://openai.com/index/an-alien-mind/, essay; A:E18, B:E10. Unfamiliar generalization under unfamiliar training conditions is a research framing, not experimental proof of consciousness or an inevitable recursive-self-improvement timeline. Models generating data/feedback for successors motivate process-level evaluation. The closing recheck pipeline and KRAFTON scenario are illustrative proposals, not measured deployment results. Albert's consciousness/rights position is attributed personal opinion, not a scientific finding.

## E17 — DPO recap primary-PDF verification (r1)
Published result: Rafailov et al., NeurIPS2023, https://proceedings.neurips.cc/paper_files/paper/2023/file/a85b405ed65c6477a4fe8302b5e06ce7-Paper-Conference.pdf, §4, Eq.(7), PDFpp4–5. Direct preference loss uses chosen/rejected policy-versus-reference log ratios; the per-pair form in S69/S13 agrees. The recap is illustrative, not a measured preference-improvement guarantee. This extends E02's abstract locator. Benign-DPO accepted v2 §6.1/App.C independently supports the corresponding objective and reported beta0.1; no new numerical result added.

## E18 — Primer-only supervision scope (r1)
Published result: the SafePath proceedings PDF linked in E07, §3 Training Overview, PDFp4, separates harmful Safety Trigger primer-only supervision from full benign Reasoning Retain supervision. Figure2 depicts the harmful-prompt route. S21b1's figure supplies that context; explicit “Harmful prompts: primer-only loss” is the preferred compact caption. R-8B's full-retain supervision remains on S21b2. No implication that only eight parameters are trained or that the released collator mask was independently reproduced.
