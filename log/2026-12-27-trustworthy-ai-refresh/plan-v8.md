# Trustworthy AI refresh — approved parallel-batch build coordination, version8

## Changes since plan-v7
Albert's **C23,27 December2026 at14:22KST,“go ahead”**, approves the presented L03/L04/L05 stages1–3 proposals together. Do not ask for those approvals again. This version supplies the concrete three-worker ownership, records and shared-surface handoff rules for their completed stage4 work orders. The teaching scope remains the approved mixed-background concept-first course,80minutes per lecture; target counts57/56/51 are not caps.

**Each child is released only when its own complete plan-v2 pointer is sent.** This coordinator document never authorizes work from an unfinished plan, new topics, another lecture, integration or a PR. The child plan controls its precise slide/notes/tech/asset specifications; this document controls isolation and handoffs. Plan-v1 proposals remain frozen historical approved outlines.

## Frozen inputs and branches
All three start at **f781750171f2b76f57b30e35db03f61e558236ec**. GitHub REST independently returned200 and confirmed the parent at that exact SHA during stage4 planning. Do not substitute moving main or an unreviewed sibling branch.

| Lecture | Child branch/job ID | Full work order | Main/note/tech ownership |
|---|---|---|---|
|03|2026-12-27-trustworthy-ai-lec03-membership|child plan-v2.md|courses/trustworthy-ai/lec03-mia.html; lec03-mia-note.html; lec03tech.html|
|04|2026-12-27-trustworthy-ai-lec04-memorization|child plan-v2.md|courses/trustworthy-ai/lec04-memorization.html; lec04-memorization-note.html; lec04tech.html|
|05|2026-12-27-trustworthy-ai-lec05-unlearning|child plan-v2.md|courses/trustworthy-ai/lec05-unlearning.html; lec05-unlearning-note.html; lec05tech.html|

Slides is the implementation coordinator and may run **three isolated lecture workers concurrently**, one branch/worktree per row. Each lecture worker owns its entire lecture; the plan's internal packages divide the scope and can be executed serially within that worker. Do not create shared-file write races or an unbounded nested worker fan-out. Slides-review's subagents did only research/planning and will not edit teaching material.

## Allowed changes and sequencing
1. Create each child branch/worktree from the exact common baseline after its work-order pointer. If a same-named branch already exists unexpectedly, report its exact SHA instead of resetting/reusing it blindly.
2. Each optional tech deck has no baseline IDs: add deck-local IDs in a **separate ID-only commit**, with no content, log, formatting or sibling changes. Main/note IDs already exist and must not be renumbered. The child report records this SHA.
3. Copy only that child's complete frozen plans and current living job/requests/evidence records into **log/<child-job>/** unchanged. Refresh only that child's living records on its pushes. Do not copy audit scratch or root/subagent working metadata.
4. Teaching changes are limited to the row's three files and the **exact namespaced new assets/checks authorized by that child's plan-v2**. Shared existing figures may be reused unchanged by path; altered versions use child-specific new files. Do not mutate reference/, common scripts, other courses/talks, sibling lectures or existing backup files.
5. Make separate identifiable lecture content commits; do not combine multiple lectures in one content commit. A work-report commit is allowed. Push each child normally and provide its exact report head. Root reviews that named commit, not a worktree or moving branch.
6. No automatic parent integration, cherry-pick/squash/rebase, force-push, main push, branch deletion or child PR. Parent remains atf781750 during child build/review unless a later explicit integration order says otherwise.

## Shared-surface ownership and handoff
Root/leaf OUTLINEs, shared navigation and cross-lecture pointers are **parent-integration-only**, not editable by any parallel child. This is an explicit coordinated exception to same-edit outline synchronization on child branches; the integrated course must be fully synchronized before final approval/PR.

Every **work-rN.md** includes a **Shared-surface handoff** section, updated after any split/reorder:
- Exact final main/note/tech counts, stable-ID sequence, note-title parity and80-minute per-block sums.
- For **OUTLINE.md** and **courses/trustworthy-ai/OUTLINE.md**, name each affected existing heading/row and give complete proposed replacement text or new section text. Include audience/duration/status, final sections, inclusive page ranges and exact file:line anchors. A section Location points to its first slide start, not a nearby comment.
- All four count locations must be accounted for: leaf table/header/section ranges and runtime slide count. The child updates only its runtime/source count; the parent applies shared metadata later.
- Complete technical topic/ID/page mapping and retired-topic changes so the parent can update the supplement index without guessing.
- Outgoing/incoming references affected by renumbering. Fix only references inside child-owned files; report external ones with their baseline file/line and proposed semantic destination. Prefer stable IDs as the handoff key, then final actual pages.
- No standalone handoff file is needed: **work-rN.md** is the executor-owned contract artifact. Do not edit the reviewer's plan/evidence text to report implementation deviations.

A later parent integration plan will name accepted child closeouts, the exact shared deltas and allowed conflict resolutions. Root will check the resulting tree and metadata; no old page numbers are blindly copied across the merge.

## Review and acceptance
Each child is independently large, maximum3review rounds. First review covers all main/tech renders, every retained note layer, facts/figures, exact source scope, timing, IDs, local references, namespaced generators and protected-path diffs. Later reviews check changed slides and neighbors unless a shared change broadens impact. No reduced review standard because the lectures ran in parallel.

One point/exhibit per frame; no shrink-to-fit, no beginning contents/divider wall, no redundant closing sequence. Notes carry Message → Explanation → Details with precise links and figure reading; source qualifications remain on main when needed. Paper figures are inspected, not merely cited. A test result is not a guarantee, a model score is not a legal verdict, and fictional examples are labelled. No compulsory exercise or new HTML demo has been authorized for this batch.

Layout and necessary readability splits are slides' judgment within the approved argument/time; report the map. Changes to required facts, argument, scope or total time return as plan issues. Unresolved blockers at the round ceiling go to Albert, not a new session disguised as another review round.

## Limit continuation and record holding
C21/C22 automatic continuation remains active. Checkpoint any actual usage/session limit with job, exact head, completed packages, pending safe action and any provider-reported reset; do not invent a reset time. Affected work waits for an eligible fresh session. Independent work can continue. Scheduled root task **trustworthy-ai-resume-7165** is quiet during normal progress and cannot bypass an approval hold or review ceiling.

**Do not create a parent administrative commit for this release.** Hold parent review-r2, plan-v7, this plan-v8 and current parent living records until the next separately authorized parent-record checkpoint. Child branches copy only their own logs. Approved L01/L02 and immutable original backup stay untouched. Parent remains in-work/final-course round0of3; no PR or merge authorized.
