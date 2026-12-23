# Course-wide clarity pass — more steps, fuller application context

## Changes from plan-v5
Albert's final check adds C24–C26: more friendly stepwise slides, fuller deep-learning application context, and no hard-to-read blocks of four or more undifferentiated black prose lines. The previous documentation-only freeze is superseded **only for the released follow-up folder**. The earlier frozen approvals remain records of their exact commits; they do not certify the forthcoming revision against these new requests.

Existing PR **#86** stays the single cumulative PR. Frozen starting head: `ff3811240862e7e55bfc891e2c5e21ab26ddf673`, verified open/unmerged through GitHub REST. No merge order. The syllabus, rigorous depth,90/40 authored budgets and six-folder order remain unchanged. More slides do not mean more advanced topics or mandatory hours.

## Size and execution
Each folder's follow-up is **medium**: existing teaching argument and source set remain, with multiple exposition changes and a bounded prerequisite explanation for already-selected applications. This is not a new course design or literature survey. If a proposed addition changes argument, sources materially, depth, topic coverage or duration, return a plan issue before building and re-size if needed.

Proceed sequentially in the original folder order, with an exact baseline, completed plan and maximum two review rounds for each new follow-up job. The old child findings/review-round histories stay frozen. Two distinct first-review passes are required: content/source/proof preservation, then rendered teaching/readability. No forced revisions when both pass; unresolved blockers at the limit escalate to Albert.

**Only folder1 is released now:** `../2026-12-23-infotheory-w01-w03-clarity/plan-v1.md`, complete with75 numbered split groups, three new LLM-context slides, exact baseline page/ID/line maps, timing and checks. Its branch is `2026-12-23-infotheory-w01-w03-clarity`, created from `ff3811240862e7e55bfc891e2c5e21ab26ddf673`. It covers all six first-folder decks, not just L01. Initial page targets:63/60/61 lecture pages and20/24/23 problem pages,251 total versus162; these are exposition targets, never a quota/cap.

After each approved follow-up, slides pushes a child-log-only closeout. slides-review verifies, then separately orders a normal exact fast-forward of the existing parent PR branch. No parent integration ahead of review; no second PR. The next folder starts only after that checkpoint and its own complete plan. Do not draft all folders in parallel.

## Course-wide teaching rules
1. **Split reasoning, not arbitrary chunks.** Use setup/context → one operation or claim → interpretation/check. A two- or three-page sequence must be easier to follow, not the same packed page duplicated with faded text. Preserve main proofs and necessary assumptions. Existing simple figures need no artificial split.
2. **Explain the application before using it.** Start from what the learner is trying to do, what data/variables enter, what the model returns, and why this information-theory quantity answers the question. Define the minimum unfamiliar components before the first objective, bound, diagram or empirical figure that depends on them.
3. **Four-plus plain-black prose lines trigger a readability review.** Split distinct ideas or create semantic labels/structure and emphasize the few key terms. Preserve normal type and spacing. Do not merely color everything, bold whole paragraphs, hide qualifiers, or treat word-count lint as a visual review. Mathematical chains also need one logical step at a time.
4. **Context does not replace theory.** Keep selected proofs on main slides and expand their steps. Notes follow the new pages one-to-one. Do not move proofs out to make room for background; avoid architecture/sampler/optimizer surveys and secondary examples that expand the syllabus.
5. **Time is preserved honestly.** Smaller frames can share an existing explanation's budget. Fund basic background by removing overlapping exposition, not shortening student work or racing through proofs. If90/40 cannot realistically hold, report the precise tradeoff; no silent duration change or spending the unused scheduled buffer.
6. **All main decks are in scope, including problems.** Split question setup/task, student pause and solution steps without changing provenance or leaking answers into the pause. Keep real student-solving time. Do not append invented homework or application benchmarks.

## Folder-by-folder application-context checklist
These are forthcoming planning requirements, **not work orders for unreleased folders**. Exact slide maps/IDs and pacing must be specified in each follow-up plan.

| Folder | Background to make explicit before applying theory | Boundaries |
|---|---|---|
| W1–3 entropy/lossless | Text/tokens/prefix; autoregressive LLM as next-token predictor; observed-token loss; fitting versus fixed-model evaluation; data/predictor/coder/decoder roles | New L01 bridge after **baseline page24 = S24 Prediction Metrics**. No transformer architecture or post-training unit; preserve chart caveats |
| W4 mutual information | Prediction task, input, representation/feature and label; what a classifier head sees; what “information retained” does and does not say about prediction | Keep fixed-encoder/best-population-log-loss qualifications; no new generalization theorem |
| W5–8 quantization | What stored weights are, how numeric precision becomes payload; distortion versus downstream output; keys/values cached across tokens and why attention needs them | Explain the existing weight/KV use cases before TurboQuant; no full transformer tutorial, new compression algorithm or new benchmark |
| W9–10 contrastive learning | Paired observations/views; encoders; positive and negative candidates; a similarity score; image/text retrieval context before CLIP's loss | Preserve independence, population/empirical and finite-positive corollary qualifications; no new self-supervised method survey |
| W11–12 IB/VIB | Label-relevant versus irrelevant input variation; learned representation, stochastic encoder and classifier; what the two objective terms reward | Keep supervised task focus, variational-reference gap and stationarity limits; do not recast VIB as another generative-model week |
| W13–14 ELBO/VAE/diffusion | Observed versus latent variables; generative decoder versus inference encoder; why likelihood is hard; reconstruction/rate; noising and learned denoising before the hierarchy | Same ELBO/Gaussian proof depth; diffusion stays brief within its20-minute allocation, not a score/SDE/sampler expansion |

## Shared records and integration surfaces
Each follow-up may update its topic main/note files, local checks/assets needed for the change, leaf outline and exact root/course/series pointers/counts. Other teaching, backup, canonical notes/exams/overleaf, shared reference and repository scripts remain protected. Each folder plan gives the precise whitelist.

The first follow-up record copies parent plan-v6 and current parent job/requests/evidence, as well as its own job/requests/evidence/plan. Do not rewrite any frozen old plan/work/review. Existing PR body will indicate author-requested revisions in progress; no need to create a separate PR or change main. Reports include each new commit per C23 and keep local/pushed/reviewed states distinct. C22's five-hour recovery applies only if an actual usage limit occurs; none has occurred.

## Acceptance of the whole clarity pass
All six follow-ups pass exact-SHA content and visual review; root/series/leaf counts and proof pointers agree; the application background is visible before it is needed; main slides have clear semantic hierarchy; paired notes, full proofs, assumptions, numerical checks and90/40 pacing are retained. Final cumulative review supersedes the former baseline approval for C24–C26, and PR86 returns to Albert for final check. **No merge without Albert's direct order.**

## Coverage
C24: staged splits throughout all28 main decks. C25: six context checklists, with exact first-folder L01 anchor and immediate work order. C26: rendered plain-prose readability sweep on every main page. C01–C23: existing sequence/depth/problem provenance/archive/timing/sequential-review and reporting constraints remain in effect. Evidence E43–E44 and the child E01–E07 ground this bounded follow-up.
