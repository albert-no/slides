job: 2026-12-27-trustworthy-ai-refresh
size: large
deck: courses/trustworthy-ai/lec01-introduction.html through lec14-agentic-threats.html, paired instructor notes, scoped companions and outlines
audience / mode / duration: mixed-background graduate working students, including nontechnical students / concept-first engineering overview / Lecture 01 30–40 min (proposed 35); Lectures 02–14 80 min each
baseline: cb0133b7946147170060e7d581e9c3068ce5b5b5
id commit: main/note IDs existed; L01 tech IDs added by child in e12836f8783424e99e38d793bef29c4eb47dd5b9
branch: 2026-12-27-trustworthy-ai-refresh (remote confirmed at 831222472a93aeaa8d46bee4ca6206fda6c49b3f after L01 integration)
pr: not opened
state: in-work
round: 0 of 3
albert decisions:
- 2026-12-27 12:15 KST: C17–C19 prefer incremental slides, request interactive HTML for recovering p and put the binary case in the L02 core.
- 2026-12-27 12:22 KST: C20 approves the revised L02 stages1–3; child plan-v3 releases complete implementation scope at the unchanged baseline.
- 2026-12-27 10:15 KST: requested course review/revision, Lecture 01 first and sequential thereafter, a commit after each lecture, a PR, brief Slack updates for commits or limits.
- 2026-12-27 10:42 KST: approved stages 1–3 with amendments C10–C15: Lecture 01 motivational overview; more interesting examples permitted; no opening contents; remove repetitive endings; one/two-line final summary. plan-v2.md records the amended direction.
- 2026-12-27 11:02 KST: C16 requires the previous lecture versions in the backup folder; archive the frozen pre-refresh source, including notes and technical companions.

## Sizing and boundaries
Large: course-wide audience/pacing change, substantial pruning/restructuring of the introduction, and a bounded recent-evidence survey. Not a two-slide cleanup. Preserve the existing 14-topic sequence unless Albert approves a change. Lecture 01 is approved/integrated; Lecture 02 is approved with verified child-log-only closeout; plan-v6 releases separate integration. L03–L14 remain unreleased.

## Ownership and access
2026-12-27 findmnt confirmed repository mount /workspace/extra/slides read-only and /workspace/extra/slides-log read-write. Working folder is jobs/2026-12-27-trustworthy-ai-refresh/ on the latter. Reviewer writes only reviewer-owned job files; slides owns all teaching sources, notes, assets, scripts, branches, commits and pushes. GitHub REST main and local origin/main both verified at the baseline above; local main is stale and must not be used for comparison.

## Approved sequential execution
One course integration branch and one course PR, with separate sequential lecture jobs and their exact-SHA reviews. Freeze each lecture's baseline at the previously accepted integration checkpoint. A complete slide-level plan precedes each work order. Review/close out/integrate Lecture N before releasing N+1. Each child is sized independently; no automatic allocation of three rounds to a small fix. No parallel lecture builds. Slides may choose its implementation method within a lecture.

Only reviewed lecture content enters the integration branch. Slides commits each lecture and reports its exact SHA; slides-review posts the brief requested commit/limit update. A commit is not approval. Open the course PR only after the final review is approved and log-only closeout is verified. No merge, main push, force push or branch deletion authorized. Albert remains the final check.

## Limit handling
No session/usage limit observed. No timer or five-hour resume rule was requested for this job. On an actual limit: checkpoint last exact commit, pending task and state; report briefly and stop the affected work. Do not infer a limit from ordinary tool errors. At the review-round limit, escalate open blockers to Albert rather than starting another round.

## Current work completed
Lecture 01's 26-frame / 35-minute overview, paired notes, scoped optional supplement and pre-refresh course archive are approved at 3959857307b407bf4de048a3b6ab345b8de402cd. Child closeout d9c410d54cbc929f6aab271c6636d6c5da0263c6 is verified child-log-only. L02 is approved at d852ee87cff90b01f337710d73dc13d515baecde (content c45a077484368c0af9291f5cee1188575dcb36e2),58 main/paired notes,80.0 minutes; child closeoutc0c45b9 is verified; parent integration remains pending. L03–L14 remain unreleased. Slides-review has made no teaching edits, commits, pushes or PR.

## Next gate
L02 approved head d852ee87cff90b01f337710d73dc13d515baecde (content c45a077484368c0af9291f5cee1188575dcb36e2); child-log-only closeout c0c45b9c13bf12607fa4b23c345494df71dc2782 verified locally and through GitHub REST. plan-v6 now releases parent fast-forward from frozen831222472a93aeaa8d46bee4ca6206fda6c49b3f to that closeout, plus the explicitly held parent records and current child job copy. Await exact parent work-r2 pushed head for integration verification; do not yet treatc0c45b9 as the final L03 baseline. No teaching edits, L03 build, course PR or merge authorized.

## Approval-stage research closure
E15–E23 supplement the initial survey: exact Gender Shades cells; Mata closing-page correction; primary discoverer account for EchoLeak; OpenAI sycophancy retrospective; Project Vend phases 1/2; figure inspection; independent threat assumptions; reproducible chart inputs. The complete child plan includes 26 target frames/35 minutes, all retained-note obligations, retirement ledger, seven scoped optional-tech corrections, packages and checks. This is a plan, not a claim that implementation or review is complete.

## Backup amendment
C16 adds a pre-refresh archive at backup/2026-12-27-trustworthy-ai/, sourced from cb0133b7946147170060e7d581e9c3068ce5b5b5. Parent plan-v3.md and child plan-v2.md authorize this additive archival scope. State remains in-work; round remains 0. No backup completion or archival commit is claimed until slides reports it.


## Lecture 01 round-1 checkpoint — 2026-12-27
- Child branch confirmed: 2026-12-27-trustworthy-ai-lec01-overview. Reviewed head 4aa2b795e67efaf4889255c5e770c4019e00ff5f; content ddeb5e02c6b6234b86497540529af3d117d153a8; archive f3c987b882b9663eb46df8a16056a358138cc978; tech ID-only e12836f8783424e99e38d793bef29c4eb47dd5b9.
- Verdict revise, round 1 of 3 in child. Child plan-v3 and review-r1 release bounded factual/explanation fixes; no narrative/time expansion. Parent remains in-work; no approved integration checkpoint exists yet.
- Backup verified: 283 exact baseline files, including all 42 core HTMLs, working local dependencies and smoke renders. C16 satisfied; never overwrite archive with refreshed material.
- Evidence E25–E31 appended. Requested per-commit Slack update sent. No usage limit detected, no PR opened.

## Deferred continuity ledger
- **Must close in L14 child / final course audit:** courses/trustworthy-ai/lec14-agentic-threats-note.html:71 and lec14-agentic-threats-note-ko.html:270 at the L01 reviewed head cite old L01 p32 and p38–40. Replace with the revised content locations after the final L01 checkpoint: currently main S32 / p20 for trust questions and optional lec01tech.html for threat-model notation. Scope is pointer-only unless the L14 plan separately authorizes teaching changes. Do not revise L14 during L01.
- Six orphaned L01 figures remain intentionally; no deletion required for the refresh. Retention is the decision, not an unresolved approval blocker.


## Lecture 01 round-2 approval — 2026-12-27
- Child review-r2.md approves exact head 3959857307b407bf4de048a3b6ab345b8de402cd, content 0db0b1d6daccc09afc0f208b9198446f5ea9e4ea. All F01–F09 closed, 26 frames / 35.0 minutes. GitHub branch head independently verified.
- Await child-log-only closeout pointer and path-boundary verification; then issue a separate parent integration order. No approved integration SHA or next-child baseline yet. Parent stays in-work.
- This parent living-file update is to be copied on the parent branch at its next authorized checkpoint, not in the child's post-review closeout. L14 pointer dependency remains open for the scheduled L14 child.


## L01 closeout and integration order — 2026-12-27
- Verified child closeout d9c410d54cbc929f6aab271c6636d6c5da0263c6: one commit after reviewed 3959857, only child job.md/review-r2.md. Exact final record copies verified. Remote child head matches.
- Remote parent head independently verified at cb0133b7946147170060e7d581e9c3068ce5b5b5. Parent plan-v4.md releases fast-forward integration only, with allowed parent-log/current-child-job refresh and parent work-r1 checkpoint report.
- Parent remains in-work, round 0 of 3; administrative integration verification is not the final whole-course review round. No new teaching scope, approved integration SHA or L02 baseline yet.


## L01 integration verified — 2026-12-27
- Incoming parent work-r1 pointer moved the checkpoint into review at exact head 831222472a93aeaa8d46bee4ca6206fda6c49b3f. Parent review-r1.md approves this administrative checkpoint; course state returns to in-work, final-course review round remains 0 of 3.
- Verified ancestry from d9c410d; only 4c4a28f records and 8312224 work report follow it, within plan-v4 path allowances. Entire non-log tree identical; reviewer record copies match. GitHub parent head confirmed.
- Freeze 831222472a93aeaa8d46bee4ca6206fda6c49b3f as Lecture 02 baseline. No later teaching edits exist. Copy this checkpoint review/current parent record during the next authorized record refresh, without a redundant integration-closeout loop.

## L02 planning gate — 2026-12-27
- Child 2026-12-27-trustworthy-ai-lec02-privacy created in the reviewer working area only, large / awaiting-albert, baseline 831222472a93aeaa8d46bee4ca6206fda6c49b3f, round 0 of 3.
- plan-v1 stages 1–3 propose 37 frames / 80 minutes: motivation → randomized response → scoped guarantee → private learning → bounded modern evidence → single close. E01–E13 source register and all 69 baseline IDs recorded.
- No child branch, implementation order or next lecture released. Full slide/notes/tech plan follows stage approval. Parent stays in-work; only L01 is integrated and approved.

## Author teaching amendment — 2026-12-27, 12:15 KST
- C17–C19 appended. Parent plan-v5 records more incremental slides for remaining lectures and core L02 binary p-recovery with focused interactive HTML pages. This does not reopen L01 or release L03.
- Child plan-v2 proposes 57 frames / 80 minutes with a 24-minute binary block, including three three-minute HTML demonstrations. The child remains awaiting-albert pending confirmation of the revised structure; full work order follows.
- No parent commit requested. Slides acknowledged deferring parent review-r1/job copying until the next authorized record checkpoint; parent remains at the last verified 8312224 baseline. Parent plan-v5 joins that future record-copy set.


## L02 released after approval — 2026-12-27, 12:22 KST decision
- C20 recorded verbatim in parent/child requests. Revised 57-target-frame /80-minute structure approved, including core binary recovery and three three-minute interactive pages. No redundant approval question.
- Child full plan-v3 supplies slide/notes/tech/HTML specifications, source and asset provenance, reproducible calculation tests and browser gates. Child evidence E01–E21 covers the bounded survey; no parent evidence-number reuse is implied.
- L01 and archive remain unchanged; L03 unreleased. Remote parent remains831222472a93aeaa8d46bee4ca6206fda6c49b3f. Child branch/commits not yet reported. No parent record commit requested during child work; current parent copies remain deferred as agreed.

## L02 round 1 checkpoint — 2026-12-27
- Child reviewed exact head6208899fa6d3f8a6c8177f56134c325a8183c0f9 (content111ed9e748ef65f11e04e0490a93d9f150da8ad8), verdict revise. Child plan-v4/review-r1 release bounded corrections, target58/80 after one readability split; no extra class time or new argument. Child in-work, round1of3; parent stays in-work, final-course round0of3.
- L02 is not yet approved/integrated. Parent remains frozen at831222472a93aeaa8d46bee4ca6206fda6c49b3f; no parent copy/commit authorized during child corrections. L03 and course PR remain unreleased.
- Incoming-reference ledger for L14 child/final audit: lec14-agentic-threats-note.html:358 and -note-ko.html:607 refer to oldL02p61/S61. Target S61b is the synthetic-curation discussion (S61a supplies provider context); proposed final pages54/55 after the pending split. Resolve by final IDs/pages, not today's targets. The earlier L14→L01 deferred pointers remain open. Do not edit L14 now.

## L02 approved — 2026-12-27
- Child review-r3 approves d852ee87cff90b01f337710d73dc13d515baecde, content c45a077484368c0af9291f5cee1188575dcb36e2;58 frames,58 paired notes,80.0 minutes,three core browser demos,22 optional tech frames. All F01–F13 resolved/accepted. No review-limit escalation.
- Child-log-only closeout pending. Parent still frozen at8312224; no integration or parent record copy released yet. L03–L14 and final course PR remain pending. Preserve final L02 S61a/p54 and S61b/p55 pointers for the deferred L14 audit.

## L02 closeout verified / integration released — 2026-12-27
- Child c0c45b9c13bf12607fa4b23c345494df71dc2782 verified: approved-head ancestry, exactly one child-log-only closeout, all reviewer copies identical. GitHub REST confirms parent still831222472a93aeaa8d46bee4ca6206fda6c49b3f and child atc0c45b9.
- plan-v6 authorizes fast-forward integration preserving child history and bounded records only. Held parent review-r1/plan-v5 now join plan-v6 and current living files at this checkpoint; child job.md records closeout verification. Await parentwork-r2 exact head before freezing L03 baseline/planning. Parent state in-work, final-course round0of3; no content build or PR authorization.
