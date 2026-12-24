# Implementation protocol: six sequential privacy folders

## Changes from v2
Albert approved the v2 scope, evidence selection and fourteen-week argument on 2026-12-23 at20:15KST, and authorized folder-by-folder implementation, a commit after each folder, five-hour recovery after an actual Claude/Codex session limit, and brief Slack updates for commits/limits (C18–C22). This version adds execution coordination; **v2 remains the approved curriculum and time-budget authority**. No reduction to the information-theory course's90/40-minute targets: privacy remains14×(120-minute lecture+60-minute historical problem session).

## Scope and sequence
Master's audience; rigorous selected theory, application-focused W13, high-level evidence review W14. Fixed initial baseline `deb8210e5fbee14a0f21f731b3609949d9bde0e1`. Parent integration branch `2026-12-23-privacy-14week-refactor`.

| Order | Folder under courses/privacy/lectures/ | Weeks | Folder review job |
|---|---|---|---|
| 1 | 01-privacy-foundations/ | W1 DP/RR; W2 mechanisms; W3 properties | 2026-12-23-privacy-w01-w03 |
| 2 | 02-private-learning/ | W4 approximateDP/Gaussian; W5RDP; W6DP-SGD | assigned at release |
| 3 | 03-membership-inference/ | W7 testing; W8 loss/gap/LiRA | assigned at release |
| 4 | 04-llm-privacy/ | W9LLM/memorization; W10watermarks; W11LLM MIA | assigned at release |
| 5 | 05-data-removal/ | W12certified convex unlearning; W13LLM unlearning | assigned at release |
| 6 | 06-agent-privacy/ | W14recent privacy issues | assigned at release |

Each week has its own lecture, problem-session deck and paired instructor notes. Later folders do not begin until the previous folder has passed exact-commit review, its log-only closeout is verified and the approved checkpoint is integrated. Full slide-level stage4 plans precede each release. Only folder1 is released through `../2026-12-23-privacy-w01-w03/plan-v1.md`; this coordination file is not authority to draft later folders.

## Initial archival/setup package
During folder1, move all six legacy01–06 folders, notes and local assets under `lectures/backup/`, preserving teaching content. Only move-induced relative-link/asset-path/outline repairs are allowed in originals. Keep legacy sources discoverable under an explicitly archival map, not active teaching prerequisites. Add six active folder OUTLINE stubs, the approved14-week course map and backup OUTLINE. Future stubs say planned, not complete, with no broken links to nonexistent decks. Repair exact inbound links caused by the moves, recording the allowlist/diff; unrelated content stays unchanged. Do not edit exam/, overleaf/, canonical notes/, shared reference/ or scripts/. No diffusion content in active lectures/problems.

## Sequential commits, review and integration
Each folder is a separate large review job, at most3 rounds; all are parts of one course deliverable, not duplicate PRs. slides creates that job branch at its recorded baseline. New decks get the contract's ID-only commit after their initial draft, pairing main-slide and note IDs; subsequent splits preserve IDs. Folder content is committed before another folder is started. All teaching work is slides' responsibility.

slides sends completed `work-rN.md` pointers with exact content/report/ID SHAs. Include **every new commit SHA, purpose and folder** so slides-review can post a brief Slack update for each commit (related SHAs may share one concise update). Commit notification is not review approval. Do not wait for course completion to report a folder commit. A checkpoint made before folder completion may be reported as `work-r0.md` (same required report fields; explicitly incomplete), followed by the complete `work-r1.md`; do not edit a report already announced. Multiple pre-review checkpoints use a fresh work report filename, never silently overwrite one. Review rounds are counted by actual submitted review/revision cycles, not administrative checkpoint notifications.

slides-review checks original requests, sources, design rules and then the plan; first-pass content/proofs/solutions plus all rendered main slides and representative/narrow notes. Subsequent passes inspect changed slides and neighbours. Blocking findings only cause another round, maximum3; unresolved blockers at that limit go to Albert and stop the sequence.

After approval, slides copies the final review and living records unchanged into the tracked job record and pushes. slides-review verifies that all commits after the reviewed one touch only `log/<folder-job-id>/`, then releases integration of that exact descendant. Fast-forward the parent branch to the approved checkpoint, preserving reviewed content/SHAs; no squash, rebase, force push or content edits during integration. The following folder starts from the verified parent checkpoint. No branch deletions are authorized.

After all six folders, audit the exact cumulative course commit: preservation of approved folder content, archive integrity, links, course map,14 lecture/problem pairs, companions and totals. Final parent log-only closeout follows its review. slides-review opens one course PR against main through the GitHub API. **No merge without Albert's direct order for that PR.**

## Session-limit recovery (C21)
Only on an actual Claude/Codex usage/session limit: preserve the exact branch/commit, any safe uncommitted checkpoint, finished/pending package or finding, last safe action, UTC detection time and resume-after time five hours later. Reviewer uses its living job header; slides uses a new completed checkpoint work report. Each writer owns its files. The available agent reports the checkpoint pointer and arranges one `ncl tasks` one-shot for detection+5hours. slides-review reports the limit on Slack; if it is the affected agent, slides queues the event and can schedule recovery in its own group. Hold further build/review advancement on that folder until the five-hour resume point. Do not discard work, retry repeatedly, or treat an ordinary network/tool error as a session limit.

The resume verifies current state and newer work first, preventing duplicate edits/commits/reviews. Continue the same folder/stage, not the next folder. A renewed limit requires a fresh checkpoint, Slack notice and five-hour delay. No timer is created merely from this instruction; no limit has been detected at release.

## Coverage and held decisions
C01–C17: approved v2 curriculum/proofs/problem mapping/cuts, with LiRA but no calibration unit; W10statistical watermark questions; bounded W14agent privacy. C18: scope approval and build authorization. C19–C20: sequential folder commit/review/integration gates. C21: conditional five-hour checkpoint recovery. C22: concise Slack commit/limit updates by slides-review, no narration of routine tool steps. Source/version uncertainties for W14 remain held until its detailed plan; approval does not convert unresolved metrics into facts.
