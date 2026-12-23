job: 2026-12-23-privacy-14week-refactor
size: large
deck: courses/privacy/lectures/ (new 14-week series; existing 01–06 to lectures/backup/)
audience / mode / duration: master's students; rigorous core, application-focused W13 and concept-first W14; 14 teaching weeks × (120-minute lecture + 60-minute historical problem session)
baseline: deb8210e5fbee14a0f21f731b3609949d9bde0e1
id commit: first folder 67ef52f5221af21fa527ade24bf074f900e93169; later folders not released
branch: 2026-12-23-privacy-14week-refactor (creation/first-folder integration released; not yet verified)
pr: none
state: in-work
round: 0 of 3
albert decisions:
  - 2026-12-23: requested a 14-week privacy-course proposal, preserving selected theory depth, removing diffusion detail, adding readable stepwise presentation and bounded recent-topic overviews; C01–C14 in requests.md.
  - 2026-12-23 20:08 KST: C15 keeps LiRA and questions a calibration unit; C16 requests earlier watermarking/basic questions; C17 requests recent agent/swarm deanonymization and other issues for W14.
  - Active proposal: plan-v2.md supersedes plan-v1.md referenced below; requests now C01–C17 and evidence E01–E29.
  - 2026-12-23 20:15 KST: C18–C22 approve v2 and authorize sequential folder builds/commits, conditional five-hour session-limit recovery and Slack commit/limit updates.
  - Active execution authority: plan-v3.md; curriculum remains plan-v2.md. Requests C01–C22; evidence E01–E30.
  - First child: 2026-12-23-privacy-w01-w03; complete stage4 plan-v1.md, six main decks plus six notes (targets189 slides), and archive/setup. All later folders held.
  - Status note: the original planning body below is historical; the current approval/header and plan-v3.md supersede its awaiting-approval next action.
  - No actual session limit detected; no recovery timer. No merge authorization.

  - 2026-12-23 20:32 KST: child branch creation/push confirmed at dcbe6b36dfa7563db405612c8b07d6538f24d72c; initial parent/child log copies only, byte-identical. First-folder content build reported underway; later folders remain held.

  - 2026-12-23 20:57 KST: first-folder local archive/link/content/ID commits recorded in child header through67ef52f5221af21fa527ade24bf074f900e93169; ID-only check passed,212main slides with matching notes. No content review or new push verification yet; P7/render audit pending. Later folders held.

  - 2026-12-23 21:20 KST: first child 2026-12-23-privacy-w01-w03 round1 exact-commit review cf63f22744e15f2399494b6aa57060820657e1a2: revise. Seven blocking findings F01–F07, one optional F08; review-r1.md released to slides. Archive and first-folder structure verified, but child approval/integration and folder2 release remain held. No actual session limit or recovery timer.

  - 2026-12-23 21:43 KST: first child approved in round2 at c27f24f713b1f4b6fee0dde6052c5174a64cc21b (content ebdb89d8c87492b529c78f5c1558f6df9cb55843). F01–F07 closed, F08 taken; minor F09 note locator deferred/nonblocking.220 slides with paired notes,120/60 budgets preserved. Child-only log closeout verification and parent fast-forward integration still pending; folder2 not released. Do not copy this parent living update into the child log-only closeout. No session limit or recovery timer.

  - 2026-12-23 21:44 KST: first-folder closeout 406cd1e93cc6029e56be599f8880cadfc97592ef verified as the direct child of approved c27f24f713b1f4b6fee0dde6052c5174a64cc21b. Exactly two changed paths, both under log/2026-12-23-privacy-w01-w03/ (review-r2.md and job.md); all six reviewer-owned child records byte-identical to working copies. GitHub REST child head matches406cd1e. Child review/closeout gate is passed.
  - Integration work order (released with this job.md pointer): create parent branch 2026-12-23-privacy-14week-refactor from baseline deb8210e5fbee14a0f21f731b3609949d9bde0e1 if absent, then fast-forward it to EXACTLY 406cd1e93cc6029e56be599f8880cadfc97592ef and push normally. If a parent branch already exists and cannot fast-forward to that exact checkpoint, stop and report; do not reset/rewrite it. No squash, rebase, force push, branch deletion, main update or teaching-source/outline change. F09 stays deferred.
  - Integration handoff: after the fast-forward, refresh only the parent living records and add a new log/2026-12-23-privacy-14week-refactor/work-r0.md describing this incomplete-course checkpoint (first of six folders accepted). A separate checkpoint/report commit may touch ONLY that parent log folder. Push it and return its exact SHA plus the integrated406cd1e checkpoint and every new commit/purpose. Preserve all reviewed child records. This is administrative verification, not a parent content-review round; parent remains in-work, round0 of3.
  - Folder2 stays held: reviewer must verify parent ancestry/content preservation and the pushed checkpoint before releasing its full stage4 plan. No child or parent PR yet. No session limit, timer or merge authorization.

## Sizing and gate

Large: restructuring six topic folders into fourteen weekly lectures and paired problem sessions. Stage 1 (scope), stage 2 (evidence map), and stage 3 (argument, weekly titles and time budget) are proposed in plan-v1.md for Albert's approval. Stage 4 slide-level specifications and packages are not released. No deck, note, exam, archive, script or reference source changed.

The latest information-theory course is a process/presentation reference, not permission to transfer its later 90/40-minute implementation target or automatic continuation authorization. This proposal uses Albert's explicit 120/60-minute privacy-course request. Assume fourteen teaching weeks excluding exams; this assumption is part of the approval request.

## Baseline and access

On 2026-12-23, findmnt confirmed `/workspace/extra/slides` read-only and `/workspace/extra/slides-log` read-write. GitHub REST main and local origin/main agreed on the baseline SHA above. Mounted HEAD belongs to an unrelated private exam-bank branch and local main is stale; neither is the content baseline. All inventory and course reads used `git show`/`git ls-tree` at the exact baseline. No git writes.

## Records

- requests.md: C01–C14, verbatim; append-only.
- evidence.md: E01–E24, local source map, verified primary references, historical problems and reuse hazards; append-only.
- plan-v1.md: complete stages 1–3 proposal, not a build order. Frozen when announced.

## Next action

Await Albert's approval/amendment of scope, evidence selection and fourteen-week sequence. Then write a new version containing full slide-level specifications and concrete packages before sending any work order to slides. Archive movement is part of later implementation, not performed during planning. No PR before exact-commit review and verified pushed closeout. No merge authorization.
