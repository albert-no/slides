# Course implementation: six sequential topic folders

## Changes from v3
Albert authorized actual slide work (C16–C22), accepted the direction, fixed six topic groups and reduced authored teaching targets to 90-minute lectures and 40-minute problem sessions inside scheduled 120/60-minute slots. Those new targets supersede every 120/60-minute content budget in v1–v3. Main proofs keep their depth: remove secondary examples/repeated explanations rather than race through the old 120-minute script.

## Approved scope and folder sequence
Audience/mode: AAI5016 master's / rigorous. Baseline: `0f511326363c1080354ebb4b16b13ce89b329de5`. Parent integration branch: `2026-12-22-infotheory-14week-refactor`.

| Order | Active folder under courses/infotheory/lectures/ | Weeks | Weekly pairs | Folder review job |
|---|---|---|---|---|
| 1 | 01-entropy-lossless/ | 1–3 | entropy/KL/loss; coding limits; arithmetic/LLM compression | 2026-12-22-infotheory-w01-w03 |
| 2 | 02-mutual-information/ | 4 | MI/DPI and representations | 2026-12-22-infotheory-w04 |
| 3 | 03-lossy-quantization/ | 5–8 | continuous information; RD; scalar quantization; TurboQuant | 2026-12-22-infotheory-w05-w08 |
| 4 | 04-variational-contrastive/ | 9–10 | variational MI; InfoNCE/CLIP | 2026-12-22-infotheory-w09-w10 |
| 5 | 05-information-bottleneck/ | 11–12 | IB; supervised VIB | 2026-12-22-infotheory-w11-w12 |
| 6 | 06-vae-diffusion/ | 13–14 | ELBO; Gaussian VAE and brief diffusion | 2026-12-22-infotheory-w13-w14 |

Each week gets a separate lecture deck, problem-session deck, and paired instructor notes, within its topic folder. Thus folder1 contains three 90-minute lecture decks and three 40-minute problem decks, not one 90-minute lecture for all three weeks. Cumulative problems remain authorized. The unused 30/20 minutes are pacing/discussion headroom, not additional mandatory slides. Week indices live in filenames/outlines/course map, not cross-deck on-slide references.

The initial archive operation moves the eight old topic folders, their paired notes and local assets into lectures/backup/. Preserve teaching content; allow only relative-link/asset-path and outline repairs caused by the move. Do not modify the canonical notes/, exam/, overleaf/, shared reference/ or scripts/. Archive known flawed explanations without promoting them into the active core; evidence-register corrections apply to reused content. Create all six active folder stubs/OUTLINEs in the first milestone, but no later-folder slide drafting.

## Sequential build and multiple-review gates
Each topic is a separate large review job (three rounds maximum), so six folders do not evade the contract's per-job round limit. Its branch is named after its job ID. Only folder1 is released now; its full slide-level plan is `../2026-12-22-infotheory-w01-w03/plan-v1.md`. The next topic receives a completed plan/work order only after the current topic has passed review and its closeout commit is pushed.

For each named content commit, slides-review performs two distinct passes: (A) request coverage, teaching argument, proofs, problem statements/solutions and source accuracy; (B) full rendered-slide/paired-note usability, density, math, overflow, navigation and pacing. These are real separate checks, not forced revision rounds. Blocking findings trigger revisions and changed-slide/neighbour rechecks, at most three rounds. Preferences alone do not trigger a round. Escalate if blocking issues remain at the limit; do not proceed to the next topic.

slides commits the folder work, submits exact SHAs and work-rN reports, then copies the final review/living records in a log-only closeout commit. Only after that approval checkpoint may slides fast-forward the parent integration branch to the exact approved descendant. No squashing/rebasing/recreating reviewed content. Each following topic branch starts at that recorded closeout SHA. All six retain separate topic commits; parent integration does not draft content ahead.

The topic jobs are review packages for one course deliverable; no duplicate topic PRs. After all six are integrated, slides-review audits the final exact course commit, including archive/shared surfaces and preservation of all approved topic SHAs, and opens one course PR from the parent branch against main. Albert remains the final check. No merge without his direct order.

## Later-folder planning targets
All 14 lectures target90 minutes, all14 sessions40. The v3 topic/proof sequence is retained; each future detailed plan must make a realistic90-minute budget before release. In W14 reserve about20 minutes for the diffusion connection within90, not an additional lecture. W13 retains ELBO foundations; W14 approximately60 minutes Gaussian VAE/reparameterization +20 diffusion +10 synthesis. No full posterior derivation, SDE, sampler or score-matching survey. If depth cannot fit a later folder's budget, return a concrete scope tradeoff before building rather than silently omit required proofs.

## Limit recovery authorized by C22
On an actual Codex/Claude usage or rate-limit event: checkpoint the exact branch/commit, completed and pending packages/review findings, last safe action, UTC detection time and resume-after time (five hours later) in the living job header / executor work report. Do not hammer retries or lose uncommitted work. slides informs slides-review through the usual completed-report pointer; slides-review schedules a single `ncl tasks create --name infotheory-resume --process-after <UTC detection+5h> --prompt <resume exact checkpoint safely>` when able. If the affected agent cannot schedule, the available agent schedules in its own group. Do not edit the other writer's files. The resume checks for newer progress first to avoid duplicate work, then continues the same folder/stage. A renewed limit gets a new five-hour delay. No timer is started merely because this instruction exists. A transient tool/network failure is not automatically an agent usage limit.

## Parent request coverage
C01–C15: approved v3 sequence/evidence/cuts with current90/40 budgets; C16 implementation released through folder1; C17 six-folder map; C18 separate weekly lecture/problem decks; C19 authored budgets; C20 sequential commit-and-approval gates; C21 two review passes plus bounded revision rounds; C22 checkpoint and five-hour conditional recovery.
