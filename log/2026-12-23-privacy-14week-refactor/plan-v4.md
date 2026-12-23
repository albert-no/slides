# Final cumulative audit and narrowly scoped cleanup

## Changes from v3

All six folder jobs have passed exact-commit review and their closeouts are integrated at **A = `ecfc03783cf531f34a9685bdaa322f7fb5b02e0d`**. This version releases only the final cumulative audit, the previously deferred folder-1 F09 note locator, and current status/count metadata. **Plan-v2 remains the approved curriculum/time-budget authority; plan-v3 remains the execution/recovery protocol.** No new teaching, literature, theorem, example, figure, assessment, slide or time is proposed. The original parent baseline remains **B = `deb8210e5fbee14a0f21f731b3609949d9bde0e1`**; A is this work order's exact execution baseline.

The parent is still a large job, in-work, round 0 of 3. Integration checkpoint checks have not consumed content-review rounds. The next complete `work-r1.md` starts the final parent review. Prior child approvals are carried forward only by exact preservation checks; this is not permission to reopen completed child rounds or silently revise their teaching.

## Audience, argument and source authority

Master's students; narrow/deep selected theory, application background and main proofs, a high-level recent-results finale. Fourteen weeks each have a 120-minute lecture and 60-minute historical problem session. LiRA remains method-first with bounded reference intuition, watermarking stays W10, and W14 stays concept-first recent agent privacy. No diffusion detail or advanced watermark/identification branch is introduced. The sequence and historical selections stay exactly those accepted in the child jobs.

Sources for this delta: parent E41 (verified final integration), E42 (exact preservation, inventory, archive and checks), E43 (deferred locator and stale status surfaces); frozen child reviews/plans/evidence below. Design authority is the repository PLANNER_BRIEF and DESIGN_SYSTEM §§1,6,9,10 at A. Existing leaf outlines supply the established slide IDs and conventions. No literature survey or new Albert approval is needed for this administrative/corrective delta within the already approved scope.

## Accepted folder checkpoints — preserve teaching

All paths are under `courses/privacy/lectures/`. The complete folder trees at A match these reviewed commits byte-for-byte, including their current outlines; this was independently verified before release.

| Folder | Approved review / exact commit | Main pages = note articles | Minutes |
|---|---|---:|---:|
| `01-privacy-foundations/` | `2026-12-23-privacy-w01-w03/review-r2.md`, `c27f24f713b1f4b6fee0dde6052c5174a64cc21b` | 220 | 540 |
| `02-private-learning/` | `2026-12-23-privacy-w04-w06/review-r3.md`, `3a1bb406cf1a743b5443532cdc857972f4da52e6` | 253 | 540 |
| `03-membership-inference/` | `2026-12-23-privacy-w07-w08/review-r2.md`, `385f0ccfe9fe0f598256c404cc8ded80bd7deb43` | 166 | 360 |
| `04-llm-privacy/` | `2026-12-24-privacy-w09-w11/review-r3.md`, `fcc2788f03c53f62e81c8c11458d166a94ae1384` | 248 | 540 |
| `05-data-removal/` | `2026-12-24-privacy-w12-w13/review-r3.md`, `94cdbd26d2b50e746e6c2d10f43e88d84119d32e` | 173 | 360 |
| `06-agent-privacy/` | `2026-12-24-privacy-w14/review-r2.md`, `7b90e60e38e4239c464c1e93a9ea7db8df6dd4f5` | 90 | 180 |
| **Total** | 14 lecture + 14 problem decks, 28 paired note files | **1150 = 1150** | **2520** |

This table does not turn old log states into errors: frozen child reports and their copied records remain historical and must not be refreshed. Folder5's ID-plus-checks commit exception remains explicitly recorded, not rewritten. Do not assign new IDs or make another ID commit.

## Exact permitted teaching change — P1

1. **Folder-1 F09, note-only locator; must.**
   - File: `courses/privacy/lectures/01-privacy-foundations/w02-private-mechanisms-note.html`.
   - Target: **S21b, article/page 22, “A Noisy Mean Stays Useful,” line 332 at A**. This is the only teaching/companion text authorized to change.
   - Current phrase: **“on the previous slide”** after the Laplace tail identity.
   - New phrase: **“on slide 20, ‘Scalar Accuracy Follows the Tail’ (S20)”**, or equivalent punctuation retaining that exact page/title/ID.
   - Point: accurately locate the previously established scalar-tail identity. It is on S20/p20; S21/p21 only calibrates the noisy mean's scale.
   - Exhibit/formulas/time: unchanged. Keep the full existing sentence's calculation, source/check reference, all note message/explanation layers, IDs and pace lines. No main-slide edit or split.
   - Source: frozen folder1 review-r2 F09; current note S20 at lines299–310, S21 at312–324 and S21b at326–336; paired main S20 title and formula. E43.
   - Acceptance: the sole note diff is this navigation repair, the cited title/ID/page are correct, and article 22 plus its neighbors remain readable at narrow and desktop widths. Note cross-references are allowed by DS §6.

## Status and map cleanup — P2

These are current navigation/status facts, not a new course-content rewrite. Preserve titles, topic descriptions, section ranges, theorem/source locators, provenance and all established notation except where a changed line location genuinely needs a corresponding pointer update. Do not homogenize conventions or reformat whole files.

2. **Six leaf status lines; must.** In each of the following `OUTLINE.md` files, line 3 at A, change **“Status: built, in review”** to **“Status: built, approved in folder review and integrated on the course branch”** (equivalent concise wording acceptable). Keep the correct child job and optionally its approved review filename from the table above. In folder6 also remove/replace the now-false sentence **“Not approved and not integrated until slides-review gives its verdict.”** No claim of merge or final parent approval.
   - `courses/privacy/lectures/01-privacy-foundations/OUTLINE.md`
   - `courses/privacy/lectures/02-private-learning/OUTLINE.md`
   - `courses/privacy/lectures/03-membership-inference/OUTLINE.md`
   - `courses/privacy/lectures/04-llm-privacy/OUTLINE.md`
   - `courses/privacy/lectures/05-data-removal/OUTLINE.md`
   - `courses/privacy/lectures/06-agent-privacy/OUTLINE.md`
   - Reason/source: each folder has an approved review and verified parent integration; E41–E43. These six stale statuses were intentionally held during log-only closeouts/integrations.

3. **Weekly map; must.** `courses/privacy/lectures/OUTLINE.md`:
   - Topic table W14 row, line16: **“built, in review … not approved”** → the same approved-and-integrated folder-level convention as W1–W13, citing W14 `review-r2`.
   - Totals paragraph, line37: replace the old split between integrated W1–W13 and unintegrated W14 with **all six folders / W1–W14 integrated; 14 lecture decks + 14 problem decks; 28 note files; 1150 main pages and 1150 note articles; 14×(120+60)=2520 minutes (42 hours)**. Lecture pages753 and problem pages397 may be included if useful. Keep per-folder counts220/253/166/248/173/90 if retaining a breakdown. Do not call 1150 articles 1150 separate note files.
   - Opening paragraph line3 and index explanation line39: remove obsolete present-tense stub/build-gate wording suggesting some active folders do not exist. Preserve the useful sequential-build history if desired, explicitly as completed history.
   - Distinguish folder approvals/integration from the final release decision. A durable statement such as **“Final course review and release status are recorded in the parent job `2026-12-23-privacy-14week-refactor`.”** is appropriate; do not prematurely claim final approval, PR opening or merge.
   - Weekly titles/filenames/counts in rows21–35 already match A and must remain unchanged. E42–E43.

4. **Course/root status; must.**
   - `courses/privacy/OUTLINE.md`, folder-map line10 and W14 topic row line33: W1–W13 approved plus W14 in-review → all W1–W14 built, folder-review approved and integrated on the course branch. Keep archive/exam/overleaf descriptions and links unchanged.
   - `OUTLINE.md`, privacy top-level map line21 and W14 line27: the same status correction; root's other courses/talks and legacy/active topic lookup rows must not be rewritten. The W1–W5 rows may retain their existing status style or receive only consistent approved/integrated labels, not topic changes.
   - Reason/source: E41–E43 and the exact reviewed checkpoint table. There is no request to update archived outlines or the unrelated full-tree outline warning.

**P2 acceptance:** nine current outline surfaces agree on six integrated folders and the known counts, no active privacy “in review/not approved/not integrated/planned stub” status remains, and nothing claims final parent approval or merge. Historical logs are not part of this search-and-replace. Existing line anchors remain semantically correct; use the established slide-tag versus title convention rather than wholesale re-pointing.

## Cumulative audit — P3 (verification and report, not permission for more edits)

Run against the exact final committed content, and report results in parent `work-r1.md`. If a new defect falls outside P1/P2, report its path/ID and proposed correction before editing it; do not silently expand this allowlist. Audit artifacts may be scratch outputs; no new tracked audit script, benchmark, assessment, teaching file or asset is required.

1. **Preservation and ancestry.** Compare each accepted folder with the table above. Except P1 and leaf status-only P2 diffs, every main deck, other note, local check and asset must be byte-identical. Approved child SHAs and closeouts must remain ancestors; all child log trees and frozen parent records/checkpoints stay unchanged. No history rewrite or branch reset. Report all exceptions explicitly, not just a passing aggregate.
2. **Twenty-eight pairs and timing.** Enumerate exactly one lecture and one problem deck for each W1–W14, each with a unique-in-deck ID sequence matching its note. Verify page/note counts and all existing pace/section totals,120/60 per week,1680lecture+840problem=2520min. P1 must change no pace line. Check title/count metadata and existing course/leaf maps. Expected inventory follows below.
3. **Archive integrity.** Relative to B, all124 original files in the old six folders must exist under `lectures/backup/<same-folder>/`. The accepted move has76 byte-identical files and48 with only the approved move-path repairs (one extra `../` before `reference/` in moved HTML, and backup path insertion in six leaf outlines). Preserve the archive index and the14 external move-repair files exactly as accepted in folder1. No scientific/content edits to archive. No need to reopen or analyze excluded topics.
4. **Protected surfaces and links.** `courses/privacy/exam/`, `courses/privacy/overleaf/`, `reference/` and shared `scripts/` remain unchanged from B. Check actual relative HTML href/src references in active and archived privacy lectures; distinguish real links from prose/code examples. Check course-map, note and asset discovery. No external-URL crawl is required. Known baseline TeX-image absences or unrelated legacy warnings are not new-course regressions or permission to edit frozen material.
5. **Existing checks and lint.** Run all28 per-deck local check scripts (not the standalone figure generator) and lint all56 active HTML files. State their actual coverage, rather than claiming that finite arithmetic assertions prove every theorem or authenticate a paper. Run outline-lint and manually inspect changed status/count rows and affected semantic locators. Reviewer scratch currently reports one inherited unavailable absolute path in `courses/trustworthy-ai/OUTLINE.md:333` plus7 warnings; classify it separately and do not “fix” that unrelated file.
6. **Visual verification proportional to the delta.** Render/read changed W2 note S21b and neighbors S20/S21/S22 at approximately415–430px and desktop width, after fonts/layout settle. No horizontal overflow or hidden/overlapping text. Since all main pages must be byte-identical to their approved child versions, carry forward their recorded visual reviews; do not claim a new1150-page visual reread. If any other rendered content changes, stop and disclose it. PDFs are for internal verification only, not delivery to Albert.
7. **Curriculum/request consistency.** Confirm by preserved content and the course map that the 14-week order, historical problem provenance, main selected proofs, no-diffusion boundary, W8LiRA treatment, W10watermark placement and high-level W14 remain unchanged. Do not add material to improve apparent coverage. Cross-folder scientific/source issues, if newly detected, return to slides-review rather than being silently implemented.

## Expected inventory at A — unchanged after P1/P2

Each row represents two main decks with two matching note files. The notes have the same article counts; IDs/titles are established by the exact leaf outlines and child reviews above.

| Week | Lecture file | Lecture pages | Problem file | Problem pages | Minutes |
|---|---|---:|---|---:|---|
| 1 | `w01-dp-randomized-response.html` | 55 | `w01-problems.html` | 20 | 120 + 60 |
| 2 | `w02-private-mechanisms.html` | 50 | `w02-problems.html` | 21 | 120 + 60 |
| 3 | `w03-privacy-properties.html` | 47 | `w03-problems.html` | 27 | 120 + 60 |
| 4 | `w04-approximate-dp.html` | 52 | `w04-problems.html` | 27 | 120 + 60 |
| 5 | `w05-renyi-accounting.html` | 61 | `w05-problems.html` | 29 | 120 + 60 |
| 6 | `w06-dp-sgd.html` | 57 | `w06-problems.html` | 27 | 120 + 60 |
| 7 | `w07-membership-testing.html` | 52 | `w07-problems.html` | 29 | 120 + 60 |
| 8 | `w08-loss-lira.html` | 54 | `w08-problems.html` | 31 | 120 + 60 |
| 9 | `w09-llm-memorization.html` | 54 | `w09-problems.html` | 29 | 120 + 60 |
| 10 | `w10-text-watermarking.html` | 54 | `w10-problems.html` | 27 | 120 + 60 |
| 11 | `w11-llm-membership.html` | 50 | `w11-problems.html` | 34 | 120 + 60 |
| 12 | `w12-convex-unlearning.html` | 56 | `w12-problems.html` | 32 | 120 + 60 |
| 13 | `w13-llm-unlearning.html` | 57 | `w13-problems.html` | 28 | 120 + 60 |
| 14 | `w14-agent-privacy.html` | 54 | `w14-problems.html` | 36 | 120 + 60 |

## Request coverage

| Comment | Final-audit disposition / package |
|---|---|
| C01 refactor like information theory | P2/P3 verify the complete 14-week artifact structure; no information-theory90/40 timing import. |
| C02 14×(120+60) | P3 pair/timing inventory and P2 totals. |
| C03 concepts/examples/main proofs | Preserve exact approved child teaching; P3. |
| C04 historical problems | Preserve problem selections, labels and notes; no exam edits; P3. |
| C05 earlier-week problems allowed | Preserve accepted mappings, including W14's W13NPO problems; P3. |
| C06 select important material | No added material; P3. |
| C07 narrow/deep, no new depth | No teaching rewrite; P3 preservation. |
| C08 theory/applications/recent topics | Preserve accepted context and bounded recent cases; P3. |
| C09 archive01–06 | P3 exact124-file archive/move-repair audit. |
| C10 remove diffusion details | Preserve active scope and archive boundary; P3. |
| C11 course plan | P2 map agrees with approvedplan-v2 and accepted child refinements. |
| C12 more friendly, stepwise slides | Preserve accepted splits and IDs; P1 fixes only the navigation consequence of a split. |
| C13 application background | Preserve accepted explanations and notes; P3. |
| C14 readable emphasis | Preserve reviewed styling; narrow-note recheck for P1. |
| C15 LiRA without calibration detour | Preserve accepted W8; P3. |
| C16 earlier watermarking | Preserve W10 location and basic examples; P2/P3. |
| C17 recent W14 agent/swarm issues | Preserve approved W14 and its source/scope limitations; P3. |
| C18 approval | Existing curriculum approval stands; no new scope decision. |
| C19 sequential folders | E41 verifies all six integrations; final parent stage only. |
| C20 commits after folders | Preserve child histories; commit this cleanup on the parent branch. |
| C21 five-hour limit recovery | Only on an actual limit, following plan-v3; no timer currently required. |
| C22 brief Slack updates | Report every new commit SHA/purpose/push state; slides-review posts concise updates. |

## Strict write scope and handoff

- Continue **parent branch `2026-12-23-privacy-14week-refactor` from exactly A**. Verify local/remote heads before starting; unexpected divergence/new work means stop and report. No new child branch or child PR.
- Authorized content paths: **one W2 note file (P1), six active leaf OUTLINEs and three ancestors (P2)**, ten files total. Parent tracked job records under `log/2026-12-23-privacy-14week-refactor/` are the only additional permitted writes. No other teaching/note/CSS/script/figure/archive/exam/overleaf/reference/design-rule/external-folder changes.
- Copy plan-v4 unchanged, refresh parent living records at push, and preserve frozen plansv1–v3, every work-r0 checkpoint and all child records. Do not copy newer child working headers into tracked child records.
- Commit the scoped cleanup before the final report, with a clear purpose; do not merge/squash/rebase/reset/force-push/delete or touchmain. No ID-only commit is needed because no IDs change.
- Send the completed parent **`work-r1.md`** pointer with exact pushedSHA; include execution/content/report SHAs, each newcommit/purpose, P1–P3 results, every changedpath, unchanged ID/page mapping, the28-pair counts/timing table, archive/link preservation, check/lint/visual coverage and any unresolved issue. Report what was actually verified; do not substitute the plan for evidence.
- No further work order is implied by this file. Parent approval follows exact-commit review. Only then comes a parent-log-only closeout, its verification, and one course PR againstmain. **No merge without Albert's direct order for that PR.**
