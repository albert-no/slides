job: 2026-12-22-infotheory-14week-refactor
size: large
deck: courses/infotheory/lectures/ (14-week replacement series; existing 01–08 to lectures/backup/)
audience / mode / duration: AAI5016 master's students / rigorous / 14 teaching weeks × scheduled (120+60) minutes; authored targets (90+40) minutes weekly, 42 scheduled hours
baseline: 0f511326363c1080354ebb4b16b13ce89b329de5
id commit: recorded per topic subjob; first folder bb28ef3dac0cb2ce062c9db3bd8f91397eaeecfa
branch: 2026-12-22-infotheory-14week-refactor (integration branch; local/origin/GitHub REST refs verified at 6e8a9ee389fd6d7cb9077697cbb448e5ca4f3b95 on 2026-12-22)
pr: none
state: in-work
round: 0 of 3
albert decisions:
  - 2026-12-22 20:10 KST (C23): Albert requests an update after each commit or any limit hit. slides sends slides-review a one-line commit/status pointer with each new SHA; slides-review reports it to Albert, distinguishing committed, in-review and approved states. This replaces the previous milestone-only reporting cadence, not the review/merge gates.
  - 2026-12-22: Requested 14-week proposal, 2 lecture hours plus 1 problem-solving hour weekly; narrow/deep selection at existing depth; important deep-learning applications; archive existing 01–08 under lectures/backup/.
  - 2026-12-22 16:13 KST: Rejected theory-first/application-second organization and generative emphasis; requested recurring theory–application pairs, arithmetic/LLM compression with recent OpenAI perplexity plot, and lossy quantization/TurboQuant/LLM compression.
  - 2026-12-22 16:20 KST: Albert likes the overall v2 direction; requests brief diffusion within W13–W14 and allows problem sessions on previous or current weeks (C14–C15).
  - 2026-12-22 16:28 KST: C16–C22 authorize implementation, six topic folders, 90/40-minute authored targets, sequential folder completion/commits, multiple reviews and five-hour recovery after actual agent limits.
  - Current plan: plan-v4.md coordinates the course; active folder 4 work order is 2026-12-22-infotheory-w09-w10/plan-v2.md with review-r1.md. Completed topic plans/reviews remain frozen records.
  - Completed topic: folder1 W1–W3, approved round3 of3 at 1eaaa9a59b8bc8f69a30ab0deb5b5d7b35bca303; all F01–F22 closed. Log-only closeout and parent integration verified at eb1f58b960685d44f1726c8fc0f37007e30b59cc.
  - Completed topic: folder 2 W4 approved round 2 of 3 at b9348778aba6c8300b540b2765bb26683e106243; all F01–F08 closed. Exact pushed log-only closeout cf4797afc765a9642abb597353da32d24d188d1a verified (one commit, only child evidence/job/review-r2); parent integration at that exact SHA independently verified.
  - Approval scope: stages1–3 and sequential implementation authorized by Albert. No merge order. Archive/build now delegated to slides, not performed by slides-review.
  - Integration confirmed: after the19:05KST pointer, parent local/origin/GitHub refs independently verified at exact W4 closeout cf4797afc765a9642abb597353da32d24d188d1a. No new commit; W4 gate complete. W5–W8 detailed plan is complete and released under the existing authorization.
  - Completed topic: folder 3 W5–W8 approved round 3 at 3cbd10d41ca839c029f343cba5044f87d1e7dfe4; all F01–F08 closed. Pushed child-log-only closeout 6e8a9ee389fd6d7cb9077697cbb448e5ca4f3b95 independently verified (one commit; only child job/review-r3; child local/origin/GitHub refs match). Exact parent integration verified after the 20:41 KST pointer; no new commit.
  - Record refresh: slides copies the current parent job/evidence and completed W5–W8 job header with the W9–W10 build record, before review; no retrospective changes to frozen plans/reviews.
  - Integration confirmed: after the 20:41 KST pointer, parent local/origin/GitHub REST refs independently verified at exact W5–W8 closeout 6e8a9ee389fd6d7cb9077697cbb448e5ca4f3b95. No new commit, force push or main change. Sequential gate for folder 4 is complete; living header updates belong in its build record, not an extra integration commit.
  - Active topic: folder 4 W9–W10 large child, state in-work, round 1 of 3. Exact pushed 921aaec11cb9cadacb8bb1cd52fb79ba7cd7e65a reviewed: revise, F01–F10 blocking. plan-v2.md and review-r1.md released under existing stages 1–3 approval; no scope/depth/time expansion. Four decks with 123 paired notes (36/43/24/20), independently checked 90/90/40/40 timings. Evidence E01–E17; finite-positive CLIP corollary and six semantic splits accepted. Remaining fixes concern theorem/MAP/population qualifications, two note displays, CLIP prose size, numeric headers and outline pointers/status. Await exact work-r2; folders 5–6 remain held.
  - Limit recovery: no limit event detected; no recovery timer scheduled.

## Size and scope
Large: restructuring a course, not a few slide corrections. This turn prepares stages 1–3 (scope, evidence map, weekly argument and time budget) for Albert's approval. The proposal is not an implementation work order and does not pretend to be a full slide-level plan.

## Baseline verification
- Read-only slides mount and writable slides-log mount confirmed with findmnt on 2026-12-22.
- GitHub main API and local origin/main both name the baseline SHA above; local main is older and is not the baseline.
- All source inspection for this proposal uses git show at the frozen SHA.

## Decisions and open gates
- Assume 14 teaching weeks, not 12 teaching weeks plus two examination weeks. Confirm if examination weeks must fit inside the 14.
- Assume probability, elementary linear algebra/calculus, Gaussian distributions, and the weak law of large numbers as prerequisites; no new measure-theoretic or stochastic-calculus requirements.
- Survey cutoff: material already present at the baseline, and verification of its original sources only. No new-literature expansion.
- Historical problem provenance and topic coverage must be verified; unlocated homework is not treated as available. Adapted problems must be labelled as adaptations.
- Archive and rebuild only after approval; slides performs all implementation.

## Stage 1–3 proposal completed
- plan-v1.md: 14-week scope/argument and 120+60-minute schedule, explicit cuts and historical-problem source map.
- evidence.md: E01–E20, frozen source locators, primary verification and bounded reuse corrections.
- Recommended split: W1–W7 foundations/compression; W8–W14 VAE, variational/contrastive learning and score/diffusion. GAN and IB are excluded from the required sequence.
- Awaiting Albert: approval of scope/evidence/sequence and cuts; location of W8–W11 homework or permission for labelled adaptations.
- No work pointer sent to slides, no branch created, no decks moved.
