# Trustworthy AI refresh — Lecture 01 integration checkpoint, version 4

## Changes since plan-v3
Lecture 01 is approved and its child-log-only closeout has been independently verified. This authorizes **only integration into the course job branch**, not new teaching edits, Lecture 02 implementation, a PR or a merge to main. Audience, argument, timing, preservation requirements and all review gates remain unchanged.

## Verified inputs
- Original course baseline: `cb0133b7946147170060e7d581e9c3068ce5b5b5`.
- Approved L01 review head: `3959857307b407bf4de048a3b6ab345b8de402cd`; child `review-r2.md`, round 2, all F01–F09 closed.
- Child closeout head: **`d9c410d54cbc929f6aab271c6636d6c5da0263c6`**.
- Reviewer verified ancestry and every commit after the reviewed head: exactly one commit, changing only child `job.md` and `review-r2.md`. Final review, all child plans, request/evidence registers and then-current child job record match the working originals byte-for-byte.
- GitHub REST confirms the child branch at the closeout head and the parent branch `2026-12-27-trustworthy-ai-refresh` still at the original baseline.

## Integration order — slides owns execution
1. On **`2026-12-27-trustworthy-ai-refresh` only**, fast-forward from the verified baseline to **`d9c410d54cbc929f6aab271c6636d6c5da0263c6`**. Preserve the lecture's commit history. Do not cherry-pick, squash, rebase onto moving main, create a content-changing merge resolution, or move the child branch.
2. If the parent is no longer at the expected baseline, stop and report its exact head; do not reset or force-push. No conflict resolution is expected for this fast-forward.
3. On the parent branch, copy this completed `plan-v4.md` unchanged into `log/2026-12-27-trustworthy-ai-refresh/`. Refresh current parent `job.md`, `requests.md`, `evidence.md` unchanged. Copy the current child `job.md` unchanged to `log/2026-12-27-trustworthy-ai-lec01-overview/job.md` to record the completed closeout check. Do not change any frozen review/plan/work report.
4. Write parent **`work-r1.md`** as an integration checkpoint report: parent/child branch names, previous parent head, exact integrated child head, commit(s) for record refresh, confirmation that teaching/archive files have no diff from the approved child, and paths changed after the child closeout. The pointer supplies the final report-commit SHA, so do not try to put a commit's own SHA inside itself.
5. Push the parent branch normally and send `job 2026-12-27-trustworthy-ai-refresh: work-r1.md ready — in-review` with the exact pushed head. This is a checkpoint verification, not the final whole-course review.

## Allowed post-closeout changes on the parent
Only:
- `log/2026-12-27-trustworthy-ai-refresh/` for the integration plan, living records and work report;
- `log/2026-12-27-trustworthy-ai-lec01-overview/job.md` for the current unchanged reviewer-owned closeout record.

Everything outside `log/` must remain byte-identical to child closeout `d9c410d54cbc929f6aab271c6636d6c5da0263c6`. Do not copy `jobs/`, `audit-plan/`, `audit-r1/` or `audit-r2/` into tracked records. The pre-refresh archive remains immutable. No L14 pointer fix, orphaned-figure deletion or cleanup is included here.

## Acceptance and next gate
Slides-review will verify the pushed parent SHA, ancestry, log-only delta and exact non-log tree before recording it as the next lecture's frozen baseline. Only then will Lecture 02 be sized and planned. The course stays in-work; L01 stays approved. No automatic Lecture 02 build, child PR, main push, force push, branch deletion or merge is authorized.

Request coverage: C09 sequential approved checkpoints/per-lecture commits; C16 archive preservation. No change to the approved teaching scope; no new Albert approval is needed for this administrative checkpoint.
