# Trustworthy AI refresh — plan v10: resume every unfinished workstream

## Changes since plan-v9

Albert's **C25, 2026-12-27 21:53 KST**, is: **“resume all”**.

Resume every unfinished authorized lecture workstream now, using all available implementation-agent slots and queueing excess work automatically. This is an orchestration restart, not a new teaching specification, a request to discard work, or a reason to reset review rounds. The frozen child plans/reviews remain the work orders. Do not wait for L10, another lecture, routine outline approval, parent integration or a new session when work can proceed now.

Preserve plan-v9's ownership, source, safety, backup, exact-SHA review, separate-lecture-commit and one-final-PR requirements. No new assets, technical content, external service permissions, paid capacity or branch operations are authorized here. No merge order was given.

## Reconcile before resuming, without duplicating workers

1. Inspect existing workers, local branches/worktrees and uncommitted changes for each child. Resume the existing worker/worktree where present; do not create a second writer, reset a branch or overwrite partial work. An absent remote branch does not establish that no local work exists.
2. Resume all eligible builders/correction workers concurrently within actual runtime limits. Queue the remaining ready children automatically; there is no course-level three-lecture cap. A waiting child must not depend on another child's approval unless its own plan names an actual dependency.
3. Child sources remain isolated. Reuse the common frozen baseline `f781750171f2b76f57b30e35db03f61e558236ec`, not a moving sibling or main. Existing branches continue from their current state; do not reset them to the baseline.
4. Return the next completed work report and exact pushed SHA for each child through the usual pointer. If resumption itself is blocked, put the concrete observed condition and pending action in a complete next work report; generic runtime errors are not evidence of quota exhaustion. Do not invent a reset time.

## Dispatch manifest at this checkpoint

Prefix every job name below with `2026-12-27-trustworthy-ai-`. All plan/review files live in that child's owner working folder and are copied unchanged to its own tracked log at an authorized child push. Existing reviews, not this manifest, define the fixes.

| Child | Resume action | Controlling released files / checkpoint |
|---|---|---|
| lec06-hallucination | Resume round-2 corrections; next output work-r2 | plan-v2 + review-r1; last named pushed head `aa9fc0674d573ba53454ee8e1247f1a28f6f8ecb`; round1 consumed |
| lec07-alignment-failures | Resume round-2 corrections; next output work-r2 | plan-v2 + review-r1; head `67561763ed443527d533c74feed68466372887aa`; round1 consumed |
| lec08-adversarial | Resume first implementation; next output work-r1 | full plan-v1 released; inspect existing local work before creating anything |
| lec09-poisoning | Resume first implementation; next output work-r1 | full plan-v1 released; inspect existing local work before creating anything |
| lec10-jailbreak | Existing round-2 owner review is active; do not rebuild reviewed bytes or duplicate reviewers | exact work-r2 head `a118506fd86101bf009143300c924d2da831c39a`, content `0b00df9e62e523a66692693824a0bd2c763f4252`. The continuation session owns its current focused review. Follow its next released review/plan pointer when issued; any newer pointer supersedes this snapshot. Other children continue meanwhile. |
| lec11-synthetic-media | Resume first implementation; next output work-r1 | full plan-v1 released; established defensive provenance/statistics only, no cryptanalysis |
| lec12-fairness | Resume first implementation; next output work-r1 | full plan-v1 released; existing tech IDs must be preserved, no new ID-only commit |
| lec13-prompt-injection | Resume round-2 corrections; next output work-r2 | plan-v2 + review-r1; head `9a31166091e347e1f27cd21255f65944efca7ffd`; round1 consumed |
| lec14-agentic-threats | Resume first implementation, including authorized English/Korean companions; next output work-r1 | full plan-v1 released, including exact additive Korean-original backup scope; inspect local work before creating anything |

GitHub REST checkpoint verified these named heads and the parent on 2026-12-27 at approximately 21:55 KST. No remote L08/L09/L11/L12/L14 branch was returned by that probe; that says nothing about existing local workers or drafts. No completion or failure is inferred for those lectures.

## Completed work stays completed

- L01/L02 are approved and integrated in the frozen parent `f781750171f2b76f57b30e35db03f61e558236ec`.
- L03/L04/L05 are approved with verified own-log-only closeouts, held for eventual parent integration. Do not restart their implementation or review: L03 `550f946472226912ece5155b7b6346d3edddb765`; L04 `03a6200825ab77c63dc98ea653b3c3fd3dc8f959`; L05 `22aee5f823b2116e00a54c788c341f415d83c6a6`.
- All preserved originals, including the immutable 283-file course archive and separately authorized companion archives, remain protected. Do not replace originals with refreshed files.
- Shared OUTLINEs, cross-lecture references and parent record integration stay parent-only. Each child supplies a complete semantic handoff. No parent integration/admin commit now; hold this plan and updated parent living files for the next explicitly authorized parent checkpoint.

## Continuation and reporting

Keep the existing automatic continuation task enabled. On an actual limit, checkpoint the child/job, exact current head, pending work and any provider-supplied reset. Resume eligible work automatically when the limit permits; no busy loop, speculative reset or new approval request. A failed worker does not stop unrelated children.

Owner review continues on exact named commits, with changed-slide/neighbor checks after round1 and the original maximum of three rounds. C25 does not waive unresolved review findings or escalation ceilings. Brief labelled Slack updates remain due for lecture commits, actual limits and the final PR. No PDFs unless requested. Never merge absent Albert's direct order naming that PR.
