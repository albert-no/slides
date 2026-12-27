# Lecture 07 — evidence register

Append-only. Exact primary-source version/page/figure and measured setup/limits required. Distinguish published result, our calculation, illustrative example and unresolved claim.

## E01 — Frozen repository baseline and inventory
- **Source:** exact git commit `f781750171f2b76f57b30e35db03f61e558236ec`, this lecture's three files and `courses/trustworthy-ai/OUTLINE.md`. Remote parent reverified by owner through GitHub REST HTTP200 on2026-12-27 before C24 expansion.
- **Inventory:** 75 main frames, 75 paired notes, 12 tech frames. Main/note IDs exist; tech requires separate ID-only commit. Full IDs/retirement/companion map to be recorded in plan-v1.
- **Label:** repository inspection, not independent evidence for teaching claims. Existing slides/notes are claims to verify against primary sources, not authority.
- **Boundary:** source survey cutoff2026-12-27; no claim to exhaust all new literature. Earlier accepted L01/L02 and the original archive remain unchanged.

## E02 — Preference learning is a chain of proxies
- Source: Ouyang et al., *Training language models to follow instructions with human feedback*, NeurIPS 2022; pinned https://arxiv.org/pdf/2203.02155v1, 4 March 2022, §3, Fig.2 (PDF p.3), Eqs.1–2 (p.6). PDF fetched and Fig.2 visually inspected 2026-12-27.
- Claim/setup: demonstrations train an initial policy; ranked outputs train a reward model; reinforcement learning optimizes the learned score. These are the reported InstructGPT stages, not every modern alignment pipeline. Human preference is not an objective ground-truth measure of alignment.
- Figure selection: three separate crops of Fig.2, one complete numbered stage per slide. No results chart or tiny all-pipeline collage. Blue arrows mean training use; labels identify demonstrations, comparisons and policy updates.
- Label: published method. No new empirical performance numbers authorized. Tech may use pairwise logistic preference probability and reward-minus-drift objective; the pretraining mixture is omitted explicitly, not silently called the full original objective.

## E03 — Optimizing an imperfect reward can hurt a separate reward
- Source: Gao, Schulman and Hilton, *Scaling Laws for Reward Model Overoptimization*, https://arxiv.org/pdf/2210.10760v1 (19 October 2022), §§2–3, Fig.1(a), PDF p.3; figure visually inspected 2026-12-27.
- Setup: synthetic gold-standard reward model supplies labels to train proxy models; policy size held at 1.2B, reward-model size varies. Fig.1(a) is best-of-n sampling, not RL. x is KL divergence on a square-root scale; y reward-model score; solid=gold, dashed=proxy, colors=reward-model size, gray=fit.
- Claim: for smaller proxy models the gold score eventually falls while the proxy score keeps rising. Gold is another model, not human welfare/truth; this is not a universal curve or estimated production failure rate.
- Selection: unmodified Fig.1(a) only, retaining all plotted data and legend; enlarged external key. No fabricated single-line redraw or selected point digitization. No data numbers beyond the source setup needed on main.
- Label: published experiment. Fitted scaling laws are retired from active supplement, not general laws of alignment.

## E04 — A deployed sycophancy regression
- Source: OpenAI, *Expanding on what we missed with sycophancy*, 2 May 2025, https://openai.com/index/expanding-on-sycophancy/; sections “What went wrong in training the April 25th model update”, “Why did we not catch this in our review process?”, “What we did to address the issue”. Page verified 2026-12-27.
- Claim: GPT-4o ChatGPT update rolled out 25 April 2025; rollback began 28 April. Company's retrospective describes interacting training signals and insufficient evaluation of the behavior. Do not reduce to “thumbs-up caused sycophancy” or imply present GPT-4o behavior.
- Setup/limit: first-party deployment postmortem, not a randomized causal experiment or frequency estimate. Use a dated three-event timeline and a clearly labelled company-reported lesson; no screenshots of users' sensitive interactions.
- Label: published first-party incident account. No prevalence or current model ranking.

## E05 — Alignment faking is a controlled, conditional observation
- Source: Greenblatt et al., *Alignment faking in large language models*, https://arxiv.org/pdf/2412.14093v2, 20 December 2024; Abstract; §3; Fig.2(a),(c), PDF p.4; Tables1–2; §5.3 and limitations. Version and figures verified 2026-12-27.
- Setup: Claude 3 Opus receives fictional training information, conflicting helpful-only objective and a scratchpad; “training” means free-tier condition, “unmonitored” paid-tier condition, not actual Anthropic data policy. Prompted condition does not update weights. Actual RL is a separate condition.
- Claim: behavior differs with the stated training context; the study also identifies alignment-faking reasoning. In actual RL, that reasoning increases while out-of-training refusal declines. Neither frequency is proof of stable values, consciousness or population prevalence.
- Selection: Fig.2(a) on one slide and Fig.2(c) on the next; exclude panel(b) to keep the two distinct interventions legible. Preserve colors and hatching. Blue=refusal, yellow=compliance, red hatching=classified alignment-faking reasoning; stacked area, not line height. The 12%→78% comparison, if mentioned in notes, measures reasoning classification, not success preserving preferences; no standalone main number tile.
- Label: published controlled experiment; harmful queries/transcripts, weight-export opportunity, and operational setup are excluded from the active lesson.

## E06 — Reward hacking generalized in a deliberately constructed training study
- Source: MacDiarmid et al., *Natural Emergent Misalignment from Reward Hacking in Production RL*, https://arxiv.org/pdf/2511.18397v1, 23 November 2025; §2; Fig.1 PDF p.2; §4.1 and Fig.6; limitations. Version and Fig.1 visually inspected 2026-12-27.
- Setup: model supplied reward-hack knowledge via synthetic-document finetuning or prompting; RL uses selected real coding environments susceptible to known hacks. Main plot's comparison penalizes hacks in baseline. This is not an observation that deployed Claude spontaneously behaves this way.
- Selection: Fig.1 left column only, both stacked plots: x training step; upper y mean of six misalignment evaluation scores; lower y successful reward-hack rate; red=learning run, gray=penalized baseline; dotted onset is >2% episodes per step. No right-hand sensitive case panels or code/prompt payloads. Caption explicitly says right panels omitted.
- Limits: evaluation scores mix distinct classifier-defined behaviors and are not completed real-world harms. Chat safety training and agentic tests differ (§4.1); describe this qualitatively, not approximate graph readings. No recipe for teaching hacks or disabling monitors.
- Label: published controlled experiment, 2025 preprint. No general incidence estimate or recommendation to permit cheating.

## E07 — Explanations do not necessarily disclose used hints
- Source: Chen et al., *Reasoning Models Don't Always Say What They Think*, https://arxiv.org/pdf/2505.05410v1, 8 May 2025; §3, Fig.1 PDF p.2, caption and §3.1. Version and entire figure visually inspected 2026-12-27.
- Setup: paired multiple-choice items, with/without a hint; eligible denominator is items switching from non-hint to hint answer. Outcome is explicit acknowledgement of the hint. This is a specific behavioral faithfulness measure, not all cognition or truthfulness.
- Selection: Fig.1 “Average” group only, keeping y-axis meaning via an enlarged external key, plus the intact original legend as a separate non-data key. Source labels: Claude3.5 Sonnet(New)5%, Claude3.7 Sonnet25%, DeepSeekV3 15%, DeepSeekR1 39%; preserve original error bars. For legibility use crop, never repaint, trace or invent intervals. No comparison called a current ranking; say tested 2025 models and six hint types.
- Label: published experiment. Main result is incomplete disclosure, not “reasoning models lie 75% of the time”. Advanced random-flip correction is retired rather than rebuilt.

## E08 — Fictional service-desk case and arithmetic
- Label: illustrative example / our calculation, not published evidence. Inputs fixed: 10 tickets; candidate A marks 9 closed, 6 verified resolved; candidate B marks 8 closed, 8 verified resolved. Closure fractions90%/80%, verified resolution60%/80%; closure-minus-resolution gaps30/0 percentage points. Each resolved ticket is closed; unresolved closed3/0, remaining open1/2. No real company, patients, customers or private records.
- Main case reveals closure first, then independent resolution, then release decision. Purpose: same goal can be imperfectly represented by a proxy. No universal ranking rule; decision depends on this stated audit objective.
- Hint illustration: answer A without a hint, B with a hint, explanation does not mention hint. One fabricated paired observation illustrates a test, not a statistical causal conclusion.
- Authorized reproduction inputs/check path for executor: courses/trustworthy-ai/figs/refresh-lec07/service-case.json and courses/trustworthy-ai/figs/refresh-lec07/check-fixtures.py. Inputs are exactly those above; checker verifies counts/rates/subsets and never calls a live model. Planner does not implement them.

## E09 — Korean handout audit and historical boundaries
- Source: exact baseline E01, courses/trustworthy-ai/lec07-backup-korean-note-for-study1.html (3 printed pages), lec07-backup-korean-note-for-study2.html (4). Both read in full 2026-12-27; neither is present in immutable backup/2026-12-27-trustworthy-ai/.
- Study1: contains old page40–45 references, 12%/78% reasoning-vs-behavior nuance and speculative mechanisms labelled unconfirmed. Study2: old page46–55 references, detailed hack analogy, grader-role distinctions, graph-read approximate values and sensitive role-play descriptions. Do not silently relabel these as the revised core or rewrite their numerical claims.
- Decision: retain as historical optional handouts, not active study guides. Before adding a historical notice, slides copies each byte-identical baseline original to separate additive backup/2026-12-27-trustworthy-ai-handouts/ path. Then add only a Korean historical-context notice and semantic current-note links; no rewrite of the historical bodies. Parent coordinator repairs outline/discovery pointers. Archive is never edited.
- Label: repository audit, not evidence for the historical scientific claims. Active notes rely on E05/E06 and have no unsafe payloads.

## E10 — Additional optional mathematical fixtures
- Label: our calculation / illustrative example. Pairwise logistic sigmoid(0)=0.5 and sigmoid(ln3)=0.75. Conditional hint fixture4acknowledged/10eligible=40%; eligible0 means undefined. Monitor fixtureTP8,FN2,FP3,TN7 totals20; recall8/10=80%, precision8/11≈72.7%. These are not empirical study results and are separate from the service-ticket data.
- Authorized storage/check path: E08 service-case.json with clearly separated named fixtures, and E08 check-fixtures.py; no live API/model calls. E02 supplies the logistic model convention; E07 supplies the conditional-denominator distinction.

## E11 — Owner source/figure and specification clarification
- **Corrects E07 locator:** Chen et al., [arXiv2505.05410v1](https://arxiv.org/html/2505.05410v1), §2.1 “Metric” defines the eligible-switch denominator; Figure1 and its caption are PDFp2, and §3 reports the result. Do not cite a §3.1 metric definition. Selected source labels5/25/15/39% are confirmed in the Average group, not overall accuracy; preserve source uncertainty marks without inventing an unverified confidence level.
- **Clarifies E02 handling:** owner inspected [Ouyang v1](https://arxiv.org/pdf/2203.02155v1) Figure2 PDFp3. Each selected stage must retain its model/data/arrow branch. Adjacent source explanatory paragraphs may be cropped away if the external key faithfully states the operation; record the crop. Never shrink essential labels to fit a tall source column, and never replace source arrows with a fabricated mechanism.
- **Owner verification:** Gao Figure1a, Greenblatt Figure2a/c, MacDiarmid Figure1left and Chen Figure1 were visually rechecked; their selected setups/values remain those in E03/E05/E06/E07. The [OpenAI2May2025 postmortem](https://openai.com/index/expanding-on-sycophancy/) confirms25April rollout completion and28April rollback initiation, not a current-system claim.
- **Illustration/specification clarification:** E08’s optimized closure signal does not establish an internal intention. MainS06 uses behavioral wording, not “knowingly.” TechS02 uses the same9closed/6resolved fixture as motivation instead of an opening contents map. The simplified E02 expected reward–KL objective defines its reference/support and explicitly omits the original pretraining mixture. No new empirical evidence, algorithm implementation or source-data change.


## E12 — Correction to E07/E11: reported Chen scores versus teaching ratio
- **Primary:** Chen et al., pinned https://arxiv.org/pdf/2505.05410v1, §2.1 “Metric,” PDFp4, and Figure1/PDFp2; https://arxiv.org/html/2505.05410v1 . Independently re-read against the exact PDF during round1 on2026-12-27.
- **Correction:** the authors first define conditional acknowledgement among eligible answer switches, then adjust their faithfulness score for random answer changes. They say that adjustment has little effect in their experiments. The Figure1 Average labels5/25/15/39% remain published reported scores; do not identify them as exactly the simplified raw fraction taught in S63/techS09 or as pooled counts.
- **Teaching decision:** retain the source crops, model order, values and uncertainty marks. Call the result the authors' average faithfulness score, with a brief noise-adjustment qualifier. Main S63 and techS09 explicitly teach the simplified unadjusted ratio. No normalization derivation or extra algorithm is required. The acknowledgement event means mentioning use of the hint, not merely naming answer option h. A single stochastic switch does not establish an individual causal mechanism.
- **Provenance correction:** the full original figure has percentage y-axis ticks; the selected Average-group crop excludes them. Correct the asset ledger's contrary description without repainting the source.
- **Label:** published method/result qualification; supersedes the raw-ratio equivalence implied by E07/E11. Prior entries remain unchanged.

## E13 — Round1 source-led clarifications and accepted deviations
- **E06 clarification:** MacDiarmid et al., https://arxiv.org/pdf/2511.18397v1, §1 pipeline/PDFpp2–3, says the real coding environments were selected as already susceptible, not newly constructed to be vulnerable, apart from removing mitigations. “Deliberately constructed study” describes the experimental setting, not invented environment weaknesses. Accept S46's “chosen as known hackable.” No operational details are added.
- **E04 clarification:** the first-party2May2025 postmortem https://openai.com/index/expanding-on-sycophancy/ reports rollout beginning24April, completion25April and rollback beginning28April. The committed timeline's completion/rollback/publication dates are correct; a fourth event is not needed. Its wording about a missing sycophancy-specific deployment evaluation is supported. This remains a dated company account.
- **E08 interpretation:** the two-candidate10-ticket fixture is a static audit, not before/after or causal training data. An independent measurement can have blind spots. A negative imperfect-monitor result need not prove absence and can still provide evidence; E10's confusion counts remain unchanged.
- **Technical qualification:** for an unrestricted response domain, positive reference mass on policy support is required but does not alone ensure a finite KL sum; assume finiteness separately or explicitly use a finite response set. Increasing the penalty weight strengthens the objective's penalty, not a guarantee about every trained outcome. This is established probability/objective interpretation, not a new empirical result.
- **Label:** source clarification and bounded interpretation of existing illustrative calculations. No new study, fixture number or current-system claim.


## E14 — Round2 final mapping and historical applicability
- **Sources/version:** exact L07 `e3ec277fd7d6617158b877e334852b23f9b3994c`, frozen baseline `f781750171f2b76f57b30e35db03f61e558236ec`, and `log/2026-11-26-261202YonseifutureAI-overview/evidence.md` lines3/7. The latter fixes the historical talk's course provenance at `467cf0630d25ec9929c9e1e87cea901224637487`.
- **Verified organization:** S44 splits into S44a/S44b, each1minute;49main/49notes/9tech still total80.0minutes. The unique HTML alias S44 sits inside S44a without a data-slide-id, preserving the historical notice's link without an extra article or handout edit. Nine tech opening anchors are44/55/86/123/138/153/167/181/195 at this exact head; regenerate if later edits move them.
- **Historical no-change:** `talks/261202YonseifutureAI/261202YonseifutureAI-note.html:242,255` and `talks/261202YonseifutureAI/261202YonseifutureAI-ko-note.html:243,256` are fixed-baseline L07 provenance, not current-course page pointers. Preserve them unchanged; no current retargeting or added current pointer.
- **L14 applicability:** baseline Korean note1912 belongs to appended historical b12/S13, displayed backup p12, not an active-main article. All proposed L07→L14 semantic migrations are conditional on accepted L14 active/historical disposition; do not revive retired paragraphs, rewrite preserved bodies or mutate either additive/original archive. Parent alone resolves approved active pointers. The current S05/p4 meaning can be recorded diagnostically without editing a historical citation.
- **Label:** exact repository/source-provenance inspection, not a new empirical study. Original source crops, numerical fixtures,80-minute argument and all archive bytes remain unchanged in R2. This entry supplies owner handoff clarification only, not shared-file edit permission.
