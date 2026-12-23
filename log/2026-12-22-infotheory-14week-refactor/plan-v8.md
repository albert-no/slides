# Parent plan v8 — PR86 branch cleanup under C28

## Change from v7

Albert's direct Dec23 13:37KST request C28 authorizes updating PR86 and removing this refactor's other subbranches. This **narrow cleanup authorization supersedes the earlier no-branch-deletion restriction for the named branches below only**. It does not authorize merging PR86, updating main, force-pushing, deleting unrelated branches or skipping review. Curriculum, child plan-v1, as-needed rounds and sequential review/integration gates are unchanged.

## 1. Keep the cumulative PR and unfinished work safe

1. Keep local/remote `2026-12-22-infotheory-14week-refactor`, PR86, `main`, and unrelated branches/worktrees. Parent is pinned at ce7bf424fe89c3b5d9e6db78419f43b7d994fc8e, PR86 open/unmerged. Do not advance it merely for cleanup.
2. Remove the **41 completed local refactor branches** in §3 and the **11 corresponding remote topic branches** after the checks below. All11 remote topic tips are ancestors of the verified parent. Package branches are local-only in the observed remote inventory.
3. **Temporarily retain the unfinished W13–W14 clarity branch and c13-p1…p4** in §4. Do not discard/interrupt current worker changes. After the existing content review, child-log closeout and separately authorized/verified parent integration, remove these remaining subbranches under this same C28 authorization. No second Albert cleanup order is needed; removal still needs preservation checks. The intended final state is the PR's parent branch only for this refactor, plus unrelated repository branches/main.
4. slides-review updates PR metadata/status through REST; slides owns the local/remote branch cleanup. No teaching change is requested. Report deletion outcomes, not just an intention. No new child PR.

## 2. Preservation and cleanup procedure — must

1. Re-read exact named local and remote refs before deleting; compare to §3. If a completed tip has unexpectedly moved, stop that branch and report, rather than deleting new work. Reconfirm remote parent equals the safe checkpoint and completed topic tips remain its ancestors.
2. Preserve the completed refs in a **verified git bundle** in slides' persistent scratch outside tracked teaching/log records before deleting. Record bundle path, SHA256 and successful bundle verification in the work report. This preserves historical package commits not connected by ancestry after copied/squashed integration. Do not create replacement cleanup branches or tags that merely recreate the clutter.
3. Twenty completed package refs are ancestors of parent; **c5-p1…p6 and w13-p1…p4 are not**. These are historical completed-folder package drafts, not the active c13 workers. Do not interpret non-ancestry as proof of content loss or blindly force-delete. Check the corresponding completed-folder work report and verify their heads are present in the recoverable bundle; only then remove these named refs. If preservation fails, retain/report them.
4. Check worktrees in **slides' own container**, where they really reside. The reviewer's mount marks them “prunable” because their paths are absent there; this is not evidence they are disposable. Remove only clean, inactive worktrees attached to §3 branches. Never force-remove a dirty tree or use blanket prune/reset/clean; report any unexpected changes. Leave parent worktree and all active c13 worktrees intact.
5. Delete completed remote topic refs normally (no force push or main update), and matching local refs after detaching/removing their clean inactive worktrees. Ordinary safe local deletion is preferred; a named non-ancestor historical package may be deleted only after the explicit bundle/report checks in item3. Remove stale remote-tracking refs for those deleted remote branches, not unrelated refs. No repository settings or automatic global cleanup.
6. Report exact deleted/retained names, original tips, remote verification, worktree disposition, preservation bundle and any exceptions. Parent/PR head/main must remain unchanged. Future active-branch cleanup after verified integration follows the same no-work-loss checks and can use a fresh bundle.
7. Copy this frozen parent plan-v8 plus current parent/child job/requests/evidence with the next **normal W13–W14 content/report push**. Do not create a parent commit or move PR head solely for this record. Do not edit the frozen child plan-v1 or prior reviews. Record the cleanup in a work report; subsequent owner verification is required before claiming it complete.

## 3. Completed refs authorized for cleanup now

Exact tips observed at planning; recheck before deletion. Remote deletion applies only to rows marked local+remote. All other repository branches are outside scope.

| Branch | Expected tip | Scope | Ancestor of parent ce7bf42 |
|---|---|---|---|
| `2026-12-22-infotheory-w01-w03` | `eb1f58b960685d44f1726c8fc0f37007e30b59cc` | local+remote | yes |
| `2026-12-22-infotheory-w04` | `cf4797afc765a9642abb597353da32d24d188d1a` | local+remote | yes |
| `2026-12-22-infotheory-w05-w08` | `6e8a9ee389fd6d7cb9077697cbb448e5ca4f3b95` | local+remote | yes |
| `2026-12-22-infotheory-w09-w10` | `5cfbecf873ff4fc09154391eb0f2f26cf49aa8c9` | local+remote | yes |
| `2026-12-22-infotheory-w11-w12` | `f3c7ef9258f1ba000c378b86a00e039256c9b7d4` | local+remote | yes |
| `2026-12-22-infotheory-w13-w14` | `9cd22e47201f4822e93df2d15f1a3564d827e0c2` | local+remote | yes |
| `2026-12-23-infotheory-w01-w03-clarity` | `d7c5d7e4f140d6ff0b1c3eb6ec4f9d94aca39641` | local+remote | yes |
| `2026-12-23-infotheory-w04-clarity` | `494dec7ca9b08d104fd11100c8145c92f6570ecd` | local+remote | yes |
| `2026-12-23-infotheory-w05-w08-clarity` | `15358ea127eab33187975fc9f0b47d0cfd628313` | local+remote | yes |
| `2026-12-23-infotheory-w09-w10-clarity` | `6a7fd4404d05c74f5cb66094ce7851b63e198395` | local+remote | yes |
| `2026-12-23-infotheory-w11-w12-clarity` | `ce7bf424fe89c3b5d9e6db78419f43b7d994fc8e` | local+remote | yes |
| `c1-p1` | `1bf9a9af78a4d89673b504fc2c0a7cff9ef9a689` | local only | yes |
| `c1-p2` | `ff831a684d3ee5edd7451b7c990ad3db2e31e22a` | local only | yes |
| `c1-p3` | `b0447e0fda2b1731abfa1a6de3b4c49ef367902e` | local only | yes |
| `c1-p4` | `66366075eacf928844c8a94e8bdd17ccb80eccbc` | local only | yes |
| `c11-p1` | `b888f195dd12bda3050f899017f8bc380eafdbba` | local only | yes |
| `c11-p2` | `73f9853ab4394a3ad4ce36cdd045ed197d726325` | local only | yes |
| `c11-p3` | `4c0ee32ac952d3ec0d0f26ade1b61c5a8c327372` | local only | yes |
| `c11-p4` | `9daf48c30085810ef2a19838e8e5fdc20c6cb0bf` | local only | yes |
| `c5-p1` | `04fc471414534b456a7db68d5e5f46b90e16248a` | local only | no — preserve bundle and verify historical package |
| `c5-p2` | `7b56269ef1640306f6e7ab642c7d68ad6349cc3e` | local only | no — preserve bundle and verify historical package |
| `c5-p3` | `9a6739d456ce42cf75d76861a4fdb1ba9e3f0263` | local only | no — preserve bundle and verify historical package |
| `c5-p4` | `0bdc715bd9c51eabbfd2d585f20bfa649874175d` | local only | no — preserve bundle and verify historical package |
| `c5-p5` | `7b8e25d9b6fdf8d8a450b1b3736f26731338c745` | local only | no — preserve bundle and verify historical package |
| `c5-p6` | `dacbe0d2a837cb4fc6ef8573f3e20ee9a33ea210` | local only | no — preserve bundle and verify historical package |
| `c9-p1` | `7547ebef31d0820e2903dc718eca113b570b5df1` | local only | yes |
| `c9-p2` | `97a11b202e6e989b18effe2a52b453010b49a0c1` | local only | yes |
| `c9-p3` | `fe80809c42dfdb0133868a136ca554cf18d1bdac` | local only | yes |
| `c9-p4` | `d9c4472ef379923611e8f393444c375188b97c84` | local only | yes |
| `it11-p1` | `cf68a72b9aa168a18b5b8dd05ea7f8b90d735697` | local only | yes |
| `it11-p2` | `8d2898cfb047326fdf888fb6527b0721eb580ab2` | local only | yes |
| `it11-p3` | `3b1ecba4155620cfb57e293dd22918b41657c4c2` | local only | yes |
| `it11-p4` | `137809fb4dfe3c5391be9774a26f2566a7204102` | local only | yes |
| `it9-p1` | `6b17787a5c8d1c7558f162f5ddc9a516828c5ef2` | local only | yes |
| `it9-p2` | `616e2abb840e3403f4ea7e342171cbe3ea7a3e05` | local only | yes |
| `it9-p3` | `2e19de84c0616bf0d4a0394cb64cae0da276e1dd` | local only | yes |
| `it9-p4` | `3cc2dc8f8f8d6762c6bcf306681f96c566378bd3` | local only | yes |
| `w13-p1` | `5c156a1cbcd314915307c5b7881403335ba9ca0a` | local only | no — preserve bundle and verify historical package |
| `w13-p2` | `3d08ba0169792c7a5ce1227313dc6d45c2485039` | local only | no — preserve bundle and verify historical package |
| `w13-p3` | `b87cf3bfd5d431f0e55c5a2e564f3c57ea65f7f6` | local only | no — preserve bundle and verify historical package |
| `w13-p4` | `6df130cd008c5d6f9c8b3f45a4533a91974df1ee` | local only | no — preserve bundle and verify historical package |

## 4. Active refs — defer deletion until approved integration

These tips are moving while workers build; listed tips are observations, not deletion targets. Never delete a moving active ref using this snapshot.

| Branch | Observed tip | Disposition |
|---|---|---|
| `2026-12-23-infotheory-w13-w14-clarity` | `260ff3c9a3e5abc5e5826c154aa4b482e62d76fc` | Retain until its completed work is safely included in the approved/integrated parent; then cleanup under C28 |
| `c13-p1` | `260ff3c9a3e5abc5e5826c154aa4b482e62d76fc` | Retain until its completed work is safely included in the approved/integrated parent; then cleanup under C28 |
| `c13-p2` | `260ff3c9a3e5abc5e5826c154aa4b482e62d76fc` | Retain until its completed work is safely included in the approved/integrated parent; then cleanup under C28 |
| `c13-p3` | `1813e81f3b338edc7e1456a3eb7014bd13cab671` | Retain until its completed work is safely included in the approved/integrated parent; then cleanup under C28 |
| `c13-p4` | `0e15f22238a4c92a544f8ffa2c8c8f287b5b1df3` | Retain until its completed work is safely included in the approved/integrated parent; then cleanup under C28 |

## 5. Acceptance and reporting

- Now: eleven completed remote topic refs absent;41 completed local topic/package refs absent, or individually documented safety exceptions. No completed worktree removed while dirty. Verified recovery bundle includes all named original tips.
- Later: active W13–W14 child/package refs removed only after parent integration is independently verified. PR86's parent branch remains. All teaching/review/canonical-source files unchanged by cleanup itself.
- PR status distinguishes **current approved W1–W12 integration at ce7bf42** from **W13–W14 work in progress at child record260ff3c** and future target counts. No premature approval or all-branches-cleaned claim while active branches remain.
- Albert's request is not a merge order. No quota event occurred; normal work continues.
