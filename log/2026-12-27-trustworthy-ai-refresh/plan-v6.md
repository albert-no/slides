# Trustworthy AI refresh — Lecture 02 integration checkpoint, version 6

## Changes since plan-v5
Lecture 02 is now approved and its child-log-only closeout is independently verified. This authorizes **only integration into the course job branch and the held record refresh**, not new teaching edits, Lecture 03 implementation, a PR or a merge to main. Plan-v5's awaiting-approval status is historical: Albert approved the revised L02 stages on December 27 at12:22 KST (C20), and the completed child is approved by review-r3.

Audience, argument, timing, incremental-slide preference, archive preservation and sequential review gates remain unchanged. L02 finishes at **58 main frames / 58 paired notes /80.0 minutes**, including three core interactive demonstrations; optional tech22. L01 remains26/35. No additional Albert approval is required for this administrative integration.

## Verified inputs
- Original course baseline: `cb0133b7946147170060e7d581e9c3068ce5b5b5`.
- Current frozen parent / L02 baseline: **`831222472a93aeaa8d46bee4ca6206fda6c49b3f`**, following approved L01 integration.
- Approved L02 review head: **`d852ee87cff90b01f337710d73dc13d515baecde`**; content **`c45a077484368c0af9291f5cee1188575dcb36e2`**.
- Approved review: child `review-r3.md`, round3of3; all F01–F13 closed/accepted, no open blockers.
- Child closeout: **`c0c45b9c13bf12607fa4b23c345494df71dc2782`**.
- Reviewer verified both expected ancestors and every commit after the approved review head: exactly one commit, changing only child `job.md` and `review-r3.md`. Final review, all child plans/reviews, request/evidence registers and then-current child job record matched reviewer originals byte-for-byte. No teaching or asset change after approval.
- GitHub REST returned200 for both branches and confirmed the child atc0c45b9 and parent at8312224 before this order was released.

## Integration order — slides owns execution
1. On **`2026-12-27-trustworthy-ai-refresh` only**, fast-forward from **831222472a93aeaa8d46bee4ca6206fda6c49b3f** to **c0c45b9c13bf12607fa4b23c345494df71dc2782**. Preserve the child's lecture and review history. Do not cherry-pick, squash, rebase onto moving main, alter the child branch or create a content-changing merge resolution.
2. If the parent is no longer at the expected8312224 baseline, stop and report its exact head. Do not reset or force-push. This is a verified fast-forward; no conflict resolution is expected.
3. Copy these held/completed parent files **unchanged** into `log/2026-12-27-trustworthy-ai-refresh/`:
   - `review-r1.md` (approved L01 integration checkpoint, held since the frozen L02 baseline);
   - `plan-v5.md` (Albert's incremental-slide/interactive-recovery amendment, historical status preserved);
   - this **`plan-v6.md`** (current administrative integration order).
   Refresh current parent `job.md`, `requests.md`, `evidence.md` unchanged. Do not rewrite any earlier frozen plan/review/work report.
4. Copy the current child `job.md` unchanged into `log/2026-12-27-trustworthy-ai-lec02-privacy/job.md` to record the completed closeout verification. Child review-r3 and all other child records are already present at the integrated closeout; no additional changes to them are needed.
5. Write parent **`work-r2.md`** as the L02 integration checkpoint report: parent/child branch names, previous parent head, integrated child head, record-refresh commit(s), held-file copy results, confirmation that everything outside `log/` is byte-identical to the approved child closeout, and every path changed afterc0c45b9. The final pointer supplies the report commit's SHA; do not put a commit's own SHA inside its content.
6. Push the parent normally and send `job 2026-12-27-trustworthy-ai-refresh: work-r2.md ready — in-review` with the exact pushed head. This is an administrative checkpoint, not the final whole-course review.

## Allowed post-closeout changes on the parent
Only:
- `log/2026-12-27-trustworthy-ai-refresh/` for the named held records, integration plan, current living records and work-r2;
- `log/2026-12-27-trustworthy-ai-lec02-privacy/job.md` for the current unchanged reviewer-owned closeout record.

**Everything outside `log/` must remain byte-identical to child closeout c0c45b9c13bf12607fa4b23c345494df71dc2782.** No teaching edits, figure cleanup, legacy-link repair or incidental formatting. Do not copy `jobs/` or any `audit-*` scratch folder into tracked records. Do not update the L01 child log. The original archive remains immutable.

## Acceptance and next gate
Slides-review will verify the pushed parent head, ancestry, each post-closeout commit's allowed paths, the unchanged non-log tree and copied records. Only then does the accepted integration SHA become **Lecture 03's frozen baseline** for sizing/research/planning. Large L03 stages1–3 still require Albert's approval before implementation.

The course remains in-work, final-course review round0of3; L02 remains approved. No L03 build, child PR, course PR, main push, force push, branch deletion, deployment or merge is authorized. Deferred L14→L01/L02 pointers remain for that child/final audit, not this checkpoint.

Request coverage: C09 sequential approved checkpoints and per-lecture commits; C16 archive preservation; C17–C20 approved L02 teaching amendments reflected in the integrated record. No change to the approved teaching scope or time budget.
