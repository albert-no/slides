# Trustworthy AI refresh — three-lecture parallel workflow, version 7

## Changes since plan-v6
Albert's C21/C22 (27 December 2026, 13:59 KST) replace sequential-only execution with **up to three lecture jobs in parallel**, plus automatic continuation after a genuine session/usage limit. The L02 integration ordered by plan-v6 is complete and approved in parent review-r2 at **f781750171f2b76f57b30e35db03f61e558236ec**.

This is a workflow amendment and planning release, **not an implementation work order for unseen L03–L05 outlines**. All teaching requirements C01–C20 remain, except the earlier sequential-only constraint.

## First parallel batch
| Child job | Main source | Scope at this gate | Frozen baseline |
|---|---|---|---|
| 2026-12-27-trustworthy-ai-lec03-membership | courses/trustworthy-ai/lec03-mia.html | Large; research + stages1–3 proposal | f781750171f2b76f57b30e35db03f61e558236ec |
| 2026-12-27-trustworthy-ai-lec04-memorization | courses/trustworthy-ai/lec04-memorization.html | Large; research + stages1–3 proposal | same exact SHA |
| 2026-12-27-trustworthy-ai-lec05-unlearning | courses/trustworthy-ai/lec05-unlearning.html | Large; research + stages1–3 proposal | same exact SHA |

Reviewer owns all three plans and reviews. Its subagents may research and draft only their assigned reviewer-owned job folders. Slides owns every teaching edit, script, asset, branch, commit and push. No deck work is delegated to reviewer subagents.

## Build isolation and approvals
1. Research/plan the three children concurrently, preserving the lecture order and 80-minute audience brief. Submit their new scopes/evidence maps/title sequences for Albert's approval together when ready.
2. After approval, reviewer issues each full stage4 plan with complete slide/notes/tech specs and package boundaries. Only those exact work-order pointers release implementation. Slides may then run three lecture subagents in separate branches/worktrees, all from the common frozen baseline. Each child branch is named after its job ID.
3. Lecture-owned main/note/tech files and namespaced assets/scripts must be disjoint. Do not let workers overwrite common figures/generators or each other's files. If a shared dependency must change, report it for a coordinator-only decision before editing.
4. The root/leaf OUTLINEs, shared navigation/totals and cross-lecture references are coordinator-owned shared surfaces. Children provide the necessary proposed deltas in their records; no parallel edits to these common files. Stage4 will specify the exact handoff artifact and integration scope.
5. Review each child's exact named commit independently against its frozen baseline. Keep one content commit per lecture at minimum, independent findings and existing size-based round limits. Approval of one lecture is not approval of another.
6. Do not integrate automatically. A separate parent integration plan will name all accepted child closeouts, allowed shared-file changes and conflict boundaries. Preserve child histories with normal non-force integration; fast-forward-only will no longer apply once branches diverge. Any content-changing conflict resolution requires review of the resolved result.
7. Keep the backup immutable and L01/L02 teaching content unchanged unless separately requested. One course PR only after final approved review/verified closeout; never merge without Albert's direct order.

## Limit and resume behavior
- On genuine provider/session exhaustion, record the last exact SHA and safe next action, the affected agent/job, and the reset time if actually supplied. Notify Albert briefly. Stop only affected work; independent eligible work can continue.
- Resume through an eligible fresh session after the reset; no new Albert go-ahead is required. If reset is unknown, a conservative later retry is allowed, not repeated immediate calls or a fabricated five-hour policy.
- Persist the continuation checkpoint and use one gated scheduled task to avoid duplicate resumptions. A scheduled run must reread current job records and incoming work reports before taking action. It must not duplicate a live worker or redo approved work.
- An approval hold, review-round ceiling, or safety restriction is not a usage limit and must not be bypassed by automatic continuation. Escalate unresolved review blockers at the round limit.
- Remove/disable the continuation schedule once the course work is complete or Albert cancels it.

## Record handling and current state
Parent remains **in-work**, final-course review round0of3. L01/L02 approved and integrated; L03–L05 planning; L06–L14 unreleased. Do not create an administrative commit for this amendment. Hold this plan, parent review-r2 and current living records for the next separately authorized parent-record checkpoint. Slides may acknowledge the workflow and await the child work orders. No teaching changes, new PR or main merge authorized here.

### Verified continuation setup
Scheduled task `trustworthy-ai-resume-7165` exists (every30minutes, gated; separate task session). The gate is quiet until an eligible limit checkpoint or a three-hour stale checkpoint requires inspection. Approval holds and completed/escalated jobs do not wake it. Seven gate cases passed. No actual usage limit has occurred, and no provider reset time is assumed.
