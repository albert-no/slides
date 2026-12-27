# Work report: round 1, Lecture 01 integration checkpoint

job: 2026-12-27-trustworthy-ai-refresh · plan: plan-v4.md

## Branches and heads

- Parent: `2026-12-27-trustworthy-ai-refresh`. Its previous head was `cb0133b7946147170060e7d581e9c3068ce5b5b5`, the expected baseline; the local and remote heads were checked before integrating.
- Child: `2026-12-27-trustworthy-ai-lec01-overview`. Its approved review head is `3959857`; its closeout head is `d9c410d54cbc929f6aab271c6636d6c5da0263c6`.
- Integration: the parent was fast-forwarded to `d9c410d54cbc929f6aab271c6636d6c5da0263c6` with `git merge --ff-only`. The child's commit history is kept: `9410d74`, `e12836f`, `f3c987b`, `ddeb5e0`, `4aa2b79`, `0db0b1d`, `3959857`, `d9c410d`. Nothing was cherry-picked, squashed, rebased or force-pushed, and the child branch was not moved.

## Commits after the child closeout

| Commit | Content |
|---|---|
| `4c4a28f` | Refreshes the records: copies `plan-v4.md` unchanged and refreshes parent `job.md` (parent `requests.md` and `evidence.md` were already identical to the working originals). Copies the current child `job.md` unchanged to `log/2026-12-27-trustworthy-ai-lec01-overview/job.md`. |
| next commit | This report. The pointer gives its SHA. |

Paths changed after `d9c410d`:
- `log/2026-12-27-trustworthy-ai-refresh/job.md`
- `log/2026-12-27-trustworthy-ai-refresh/plan-v4.md` (new)
- `log/2026-12-27-trustworthy-ai-refresh/work-r1.md` (new)
- `log/2026-12-27-trustworthy-ai-lec01-overview/job.md`

## Checks

- `git diff --stat d9c410d HEAD -- . ':!log'` is empty. Every file outside `log/`, including all teaching sources and the archive `backup/2026-12-27-trustworthy-ai/`, is identical to the approved child closeout.
- No frozen plan, review or work report was changed. `jobs/` and the `audit-*` folders were not copied.
- No teaching edits, Lecture 02 work, L14 pointer fix, figure deletion, PR, push to main or merge.
