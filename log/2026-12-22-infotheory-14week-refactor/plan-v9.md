# Plan v9 — Final clarity audit, completion labels and remaining C28 cleanup

## What changed since v8

All six clarity folders are now reviewed, closed out and integrated into PR86. The last exact ce7bf42→d0c4ebc fast-forward has been independently verified; the active-ref hold in v8 §4 is over. This plan releases the five remaining named refs for safe cleanup, specifies two documentation-only completion fixes and one precise prerequisite-ID correction, and requests the final cumulative clarity report. It does **not** reopen teaching or replace frozen earlier plans/reviews. Parent work-r1/review-r1 remain the historical original-course audit; this handoff is **work-r2.md**, followed by owner review-r2.md.

## 1. Frozen baseline and scope

- Parent job/branch: `2026-12-22-infotheory-14week-refactor`; work directly on this existing branch, not a new child/package branch.
- **Frozen package baseline / independently verified parent + PR86 head:** `d0c4ebc22d986a986174805816bc42820b4f72cd`.
- Original baseline and remote main/base: `0f511326363c1080354ebb4b16b13ce89b329de5`. Local main is older and untouched; do not update it.
- Sole PR: https://github.com/albert-no/slides/pull/86, open and unmerged. No new PR or merge order.
- Large parent job, final documentation/preservation package; original scope/outline and sequential work already authorized. C24–C27 authorize the completed clarity pass; C28 authorizes scoped cleanup. No new literature, slide argument or teaching-time decision requires approval here.
- Audience/mode unchanged: master's, rigorous. Fourteen weekly90-minute lectures +40-minute problem sessions, scheduled120/60,1820 authored minutes/42scheduled hours. Brief W14 diffusion remains20minutes. Existing student-work pauses and historical-problem provenance remain.
- **No teaching edits:** keep all56activeHTML files, assets, figure provenance, checks and every other non-OUTLINE file byte-identical to d0c4ebc. No ID, title, page, pacing, CSS, note/source-locator or mathematical change. If the audit finds a real teaching issue, report it as a plan issue instead of silently editing.
- Evidence: parentE76 integration; E77 preservation; six exact child approvals below; DS §1 and §10. This plan is not mathematical evidence.

## 2. Coverage and immutable approval map

| Request | Required final coverage | Package |
|---|---|---|
| C01–C15 |14-week narrow/deep theory–application course, selected existing proofs, historical problems, original backup, arithmetic/LLM compression, quantization/TurboQuant, brief diffusion | P3 preservation only |
| C16–C21 |Six sequential folders;90/40 authored targets; repeated review and folder commits | P1 completion labels; P3 record |
| C22–C23 |Report each commit or actual limit; five-hour pause only if an actual limit occurs | P3 |
| C24–C26 |Stepwise slides, fuller application context (including L01 LLM bridge), readable text hierarchy | P3 preserve all six approved clarity results |
| C27 |As-needed rounds and sequential continuation | Final report→review→closeout, with corrections only if blocking |
| C28 |Update existing PR86; remove completed refactor subbranches without losing work or touching unrelated branches | P2; PR metadata by slides-review |

| Folder | Exact reviewed clarity SHA | Main/note pages | Minutes |
|---|---|---:|---:|
| `01-entropy-lossless/` | `1efcff79c60ffd3e040e2fe41976a3599173d83e` |254 =187lecture+67problem|390|
| `02-mutual-information/` | `b4b4e8052ab8b072ebddc52fd37719d4b005822c` |107 =78+29|130|
| `03-lossy-quantization/` | `c4004fcc1a64b4431434865180e7ea503385d08d` |413 =286+127|520|
| `04-variational-contrastive/` | `fd9475e1d0282b21ce6ec82f4b4180f968cf1fb0` |205 =139+66|260|
| `05-information-bottleneck/` | `c6cf3854015cc2775f5901d6d759d59ac4cdedfc` |199 =134+65|260|
| `06-vae-diffusion/` | `01c9d47b18ad13ef28e69ece77069adfabfb4714` |215 =140+75|260|
| **Total** |All exact approvals present at d0c4ebc|**1393 =964+429**|**1820**|

Each folder's non-OUTLINE tree matches its approved SHA. Review rounds3/2/3/2/2/3; all findings closed. Root/leaf counts and titles already describe this inventory. No need for a new slide-level plan when all slides are protected unchanged.

## 3. P1 — Two completion labels and one prerequisite-ID correction

Do these in one documentation pass. Line numbers below refer to frozen d0c4ebc. No slide number applies: these are outline headers, not teaching slides.

1. **`courses/infotheory/lectures/06-vae-diffusion/OUTLINE.md`, line3.** Replace `**Status: clarity revision in review**` with `**Status: clarity approved at 01c9d47, closeout/integrated d0c4ebc**`. In the same parenthesis replace `plan-v1` with `plan-v3`; retain the child job ID and `from ce7bf42` as its historical baseline. Keep the earlier original-course approval and all remaining text unchanged. **Reason:** final child review-r3 and safe parent integration are now verified (E76).
2. **`courses/infotheory/lectures/OUTLINE.md`, line16, W13–W14 status cell.** Replace `clarity revision in review (job ...); earlier build ...` with `clarity approved at 01c9d47, closeout/integrated d0c4ebc (job ...); earlier build ...`, retaining the same job ID and earlier-build clause. **Reason:** series status must agree with the leaf and PR head.

3. **`courses/infotheory/lectures/05-information-bottleneck/OUTLINE.md`, line7, L06 prerequisite.** Replace `external distortion setup S07a–S08 pp10–14` with `external distortion setup S07a–S08c pp10–14`. Keep the file name, RD definition S09 p15 and other prerequisites unchanged. **Reason:** L06 currently has S08a/S08b/S08c; page14 is S08c, not an extant S08 (E78). This corrects a source locator only, not teaching.

**Acceptance:** only these two completion-label edits and the one endpoint-ID token change in the three outlines; counts, section ranges, theorem pointers and all other text remain untouched. Keep the complete1393-page inventory line. Root `OUTLINE.md` and course `courses/infotheory/OUTLINE.md` require **no edit**. Their existing first-folder inside-heading pointers and pre-existing ambiguous-basename warnings do not warrant unrelated cleanup.

## 4. P2 — Finish C28 cleanup after preserving the five remaining tips

Parent integration is independently verified. Re-read exact refs before any destructive action. These are now completed/inactive refs, not moving work. If a tip differs, or work is dirty/active, retain it and report the exception rather than forcing.

| Branch | Expected tip | Authorized deletion |
|---|---|---|
| `2026-12-23-infotheory-w13-w14-clarity` | `d0c4ebc22d986a986174805816bc42820b4f72cd` | local + remote + its stale remote-tracking ref |
| `c13-p1` | `25f42a7266200836a8e855bd1d54a909b22fe5be` | local only |
| `c13-p2` | `dae5d5a2bf154310eea935b60ebef593c533fe13` | local only |
| `c13-p3` | `1813e81f3b338edc7e1456a3eb7014bd13cab671` | local only |
| `c13-p4` | `0e15f22238a4c92a544f8ffa2c8c8f287b5b1df3` | local only |

4. **Preserve and verify first.** All five tips are ancestors of d0c4ebc, independently checked. Recheck ancestry. Create a complete recoverable Git bundle containing these five tips outside the tracked repository; verify it, list its heads and record path/bytes/SHA256. Retain the earlier41-tip recovery bundle unchanged (`infotheory-refactor-completed-2026-12-23.bundle`, reported hash `8807208f8a0621f19f0e8958a3aa859c474ff58fc4ab432d3883587d203a717b`). No replacement branches/tags just to keep clutter.
5. **Inspect worktrees in slides' own container.** Remove only clean, inactive worktrees attached to these five refs. Preserve `itfinal`/parent worktree and every unrelated worktree. The reviewer's absent paths/prunable annotations are not deletion evidence. No force-remove, blanket prune/reset/clean or loss of dirty/untracked files. Report any exception.
6. **Delete only the five named refs after preservation.** Normal expected-tip remote deletion for the child; safe local deletion after detaching/removing its clean inactive worktrees. No force push/history rewrite. Main, parent and unrelated refs are out of scope, including older unrelated information-theory branches. Do not delete them merely because their name contains `infotheory`.
7. **Verify/report final state.** Prior41local/11remote completed refs from v8 remain absent; the remaining5local/1remote are absent or individually retained for a stated safety reason. Expected cumulative result:46local scoped refs and12remote topic refs removed, with the one parent branch retained. Remote heads should be parent and main only given the current inventory; report any unexpected head rather than removing it. Record exact before/after refs, bundle verification and worktree disposition. Cleanup itself must not change any tracked file or move parent/main.

The owner can independently check ref absence and ancestry but cannot currently access slides' physical bundle/worktree mount. Report those checks accurately; do not claim independent owner certification of physical artifacts.

## 5. P3 — Cumulative verification and normal record/report

8. **Run/preserve checks from the exact final committed state.** Report all28main/note ordered-ID pairs, counts964+429=1393, each90/40-minute total, and unchanged child teaching trees. Run56HTMLlints and the existing24Python check/figure programs in scratch so generated outputs cannot silently modify committed assets; verify generated outputs match. All passed at d0c4ebc (E77); distinguish scripts/helpers from independent mathematical proof suites.
9. **Check documentation and continuity.** Six leaves+series outline-lint must stay clean; course-root pre-existing three ambiguous-basename warnings may remain, with0stale/missing pointers. Verify131leaf section entries (125ranges,6single-line) against slide boundaries and71active root pointer entries against their intended current slides/ranges. Verify327relative activeHTMLhref/src links. Carry forward E45/E54 resolved source locators. Do not touch unrelated outlines to suppress warnings. A target semantic pointer error, if found, is a plan issue to report before broadening P1.
10. **Preservation boundaries.** Final versus d0c4ebc may change only the three P1outlines and authorized records below. Active teaching/assets/provenance/checks unchanged. `reference/`, shared `scripts/`, `lectures/backup/`, canonical `notes/`, `exam/` and `overleaf/` stay byte-identical to ff38112 and d0c4ebc. Child source/visual/print/narrow-note checks are inherited by byte identity; do not claim another full1393-page render/read. No teaching render required for these outline-only edits. If a real rendering issue is discovered incidentally, stop and report rather than changing teaching under this plan.
11. **Authorized record copies, unchanged:**
    - Parent `log/2026-12-22-infotheory-14week-refactor/`: frozen `plan-v9.md`; current living `job.md`, `requests.md`, `evidence.md`; slides-authored **`work-r2.md`**.
    - Final child `log/2026-12-23-infotheory-w13-w14-clarity/`: current living `job.md`, `requests.md`, `evidence.md` only, recording verified integration. Unchanged requests need not appear in the diff.
    - No other child record, prior frozen plan/review/report, scratch folder, bundle, PDF or raw tool transcript is copied. `audit-clarity/` is owner scratch, not a deliverable.
12. **Report content.** Exact baseline, branch/head and each commit; P1items1–3; full inventory/90–40 totals; all six exact approval-preservation comparisons; checks and limitations; C01–C28 coverage; P2cleanup deleted/retained tips, bundle and worktrees; deviations/plan issues/unsourced facts (none expected). Stable slide IDs/page map are unchanged, so explicitly state no remapping rather than reproducing1393rows. Preserve the historical work-r1/report names.
13. **Commit/push and handoff.** Normal commits/push on the existing parent; send a one-line pointer after each commit under C23. No force push or main update. Handoff `job 2026-12-22-infotheory-14week-refactor: work-r2.md ready — in-review — <exact pushed SHA>`. Refresh living records with the normal push; no standalone child closeout or child branch recreation.

## 6. Review / closeout gate

slides-review reviews the exact pushed work-r2 SHA, narrow documentation/record diff, preservation evidence and cleanup refs, then writes review-r2. If approved, a later separately requested **parent-log-only closeout** copies that frozen review/current parent living files. Every commit after the final reviewed SHA must touch only the parent log folder. Do not anticipate that closeout, silently update earlier child records after the review, or announce final cumulative approval before the owner verdict.

slides-review updates the existing PR86 body after each verified gate. Albert remains the final check. **No merge is authorized.** An actual agent limit still pauses the job for five hours; do not schedule a recovery timer without a limit event.
