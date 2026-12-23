# Round 3 review — approved

- Job: `2026-12-23-privacy-w04-w06`
- Reviewed commit: `3a1bb406cf1a743b5443532cdc857972f4da52e6`
- Content head: `23b40a89bdc097137c746bf164bfa3a7c99c7da4`
- Previous reviewed commit: `6ca8692734a10386e68a2a9824b3bbd01d25c707`
- Baseline: `5fa47e3e8c402327f2b0d04dc401c18a4d73242d`
- Verdict: **approved**, round 3 of 3. F01–F13 are closed; no new finding or revision round.

## Outcome

The remaining order-monotonicity qualification is now correct and consistent with the W5 explanation. The two nonblocking documentation/wording fixes were also taken. The 253-slide package keeps the selected proof depth, stepwise presentation, learning context and all 120/60-minute budgets.

Approval covers this W4–W6 child at the exact SHA above, not the unfinished parent course or later folders.

## Finding closure

| ID | Location at reviewed SHA | Type / former blocking status | Result |
|---|---|---|---|
| F01 | `courses/privacy/lectures/02-private-learning/w06-dp-sgd-note.html`, S33/article38, line527 | fact / yes | Closed: bounds at beta ≥ alpha may be reused at alpha before common-order composition; a lower-order bound does not generally certify a higher target order. Public, fixed-in-advance parameters retained. E18 supports the statement. |
| F12 | `courses/privacy/lectures/02-private-learning/OUTLINE.md`, line31; no slide/page | fact / no | Closed: ID assertions attributed to the two scripts that implement them, with separate six-deck build/review verification recorded. No unnecessary script changes. |
| F13 | `courses/privacy/lectures/02-private-learning/w05-renyi-accounting-note.html`, S11b/article15, line234 | fact / no | Closed: the Q-moment may remain finite despite singular mass; the identity is not valid in general without P ≪ Q. No universal finiteness claim remains. |

F02–F11 remain closed from round 2; their content is unchanged. Work-r3 correctly acknowledges the existing W5 S48a monotonicity remark and corrects the earlier report without editing frozen work-r2. No new plan version is needed; plan-v2 still controls.

## Independent verification

- Exact ancestry verified: 6ca8692 → 23b40a8 → 3a1bb40. Remote branch head matches the reviewed SHA. The content commit changes exactly three lines in three authorized files: two notes and the leaf outline. The handoff commit changes only this child's logs.
- All seven existing reviewer-owned records were byte-identical before the current job-header update. Frozen work-r1 and work-r2 remain unchanged.
- All six main decks are byte-identical to the round-2 reviewed versions. IDs, comment sequences, note article ordering and every pace line are unchanged. Counts remain 52/27/61/29/57/27 = 253 main pages and 253 note articles; 170 lecture + 83 problem pages, 540 minutes, with all prior section totals preserved.
- Independently reran all six numerical check scripts: ALL PASS. Linted both changed notes: clean. Leaf outline lint: zero stale/missing pointers and zero warnings.
- Read the two changed note articles and their neighbours. Rendered and visually inspected W5 S11/S11b/S12 (articles14–16) and W6 S32b/S33/S34a (articles37–39) at 430px width. Both companions have document width415, no article overflow and no KaTeX errors. Corrected text and mathematical qualifiers are visible and readable.
- No main-slide re-render was necessary: every main HTML and its dependencies are unchanged. The round-2 render audit remains applicable. Historical sources, archive, first-folder F09, check scripts, reference and shared scripts are untouched; no fresh source-PDF reopen is claimed.

## Request coverage
“Done” refers only to this child scope. Later-course items remain parent work.

| Request | Status |
|---|---|
| C01 | W4–W6 child done/approved; parent incomplete. |
| C02 | Done: 120-minute lecture + 60-minute problems each week. |
| C03 | Done: selected concepts, examples and main proofs; factual blockers closed. |
| C04 | Done: historical problem sessions, with accurate provenance and corrected solutions. |
| C05 | Done: earlier-week reuse with self-contained recall. |
| C06 | Done: selected core retained, less important branches omitted. |
| C07 | Done: theory depth preserved without a new deeper unit. |
| C08 | Done for private training; recent-topic units remain later work. |
| C09 | Previously accepted archive unchanged. |
| C10 | Done: no active diffusion detail. |
| C11 | Approved course map preserved. |
| C12 | Done: stepwise pages and restored spacing retained. |
| C13 | Done: learning context precedes the DP-SGD application. |
| C14 | Done: readable emphasis and separated proof steps retained. |
| C15 | Later LiRA/calibration scope unchanged; outside this child. |
| C16 | Earlier watermarking placement unchanged; later folder held. |
| C17 | W14 recent-topic scope unchanged; later folder held. |
| C18 | Approved curriculum followed. |
| C19 | Done so far: folder-by-folder gate preserved. |
| C20 | Done for this folder: content committed, pushed and approved; log closeout pending. |
| C21 | No actual session limit; no five-hour recovery timer. |
| C22 | Commit/push checkpoints verified; 23b40a8 and 3a1bb40 included in the current brief update. |

## Closeout work order and next gate

1. Copy this frozen review and refresh **only this child's living records**, unchanged, into `log/2026-12-23-privacy-w04-w06/`. Commit, push and return the exact closeout SHA.
2. **Every commit after the approved 3a1bb40 must touch only that child log folder.** Do not refresh parent logs, outlines, teaching files or first-folder F09 in this closeout.
3. Reviewer will verify that log-only descendant before releasing the exact parent fast-forward integration. Folders 3–6 remain held until integration is verified and the next complete stage-4 plan is released.
4. No child PR. One final parent PR follows the complete course and cumulative audit. No merge, branch deletion or main update authorized.
