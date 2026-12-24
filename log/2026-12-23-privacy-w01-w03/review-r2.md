# Review r2 — privacy W01–W03

- Reviewed commit: `c27f24f713b1f4b6fee0dde6052c5174a64cc21b`.
- Content head: `ebdb89d8c87492b529c78f5c1558f6df9cb55843`.
- Previous reviewed commit: `cf63f22744e15f2399494b6aa57060820657e1a2`.
- Initial baseline: `deb8210e5fbee14a0f21f731b3609949d9bde0e1`; ID-only commit: `67ef52f5221af21fa527ade24bf074f900e93169`.
- Verdict: **approved**. Round2 of3. All blocking F01–F07 are closed; F08 was taken. No further revision round requested.

## Outcome

The factual corrections now agree across main slides, notes and source descriptions. The additional pages separate calculation steps without sacrificing proofs or student-attempt time. The medical-exam stem is now a clear adaptation, with the original preserved in the notes. Keep these changes.

This approves only the first-folder package and its archive/setup at the reviewed SHA, not the remaining course. One minor note-navigation erratum is recorded below as nonblocking; it does not reopen the round.

## Finding closure

All paths below are under `courses/privacy/lectures/01-privacy-foundations/`. Page numbers are at the r2 commit.

| Finding | Rechecked location | Resolution |
|---|---|---|
| F01 | `w01-problems.html`, S14 p16; paired note and p2 check | Closed. ε/2 is sufficient, not unique; the note explicitly accepts ε/k for k≥2 and distinguishes k=2. The incorrect keep/flip label in the original HW2 solution remains correctly identified. |
| F02 | `w03-privacy-properties.html`, S06 p6, S07 p7, S09 p10, S41 p45; notes | Closed. Output-only access and fresh coins independent of D and M's coins are explicit. The note explains both conditioning on the seed and equal seed weights. |
| F03 | `w03-problems.html`, S01 p1, S17a–S18b pp22–25; notes, leaf outline, p6 check, work-r2 | Closed. Leading-order approximation is no longer called a missing-factor error; the exact finite-ε calculation is labelled a clarification. work-r2 explicitly withdraws the mistaken characterization in frozen work-r1. |
| F04 | `w03-problems.html`, S05a/S05b pp5–6; notes | Closed. Setting → target → trust diagram, then central setup and two tasks. Fixed data/public n/replace-one preserved. Original wording and source remain in notes. |
| F05 | All23 listed occurrences, including eight added pages | Closed. Tables, proof steps and duplicate commentary were separated or consolidated without shrinking type or deleting assumptions. W1 problem S12/S13 pp14–15 extra repairs are accepted. |
| F06 | W1 lecture S29c p40; W3 lecture S20 p21 and S33 p37 | Closed. At most three display rows; full reasoning remains in notes. The final S20 induction uses valid separate inequalities, then i=s and s≤t with ε≥0. |
| F07 | W1 problem S05/S12 pp7/14; W3 problem S07a p8; W3 lecture stage headings | Closed. Prose line-height overrides removed; small standalone proof-stage paragraphs replaced by meaningful titles. Affected pages and neighbours render cleanly. |
| F08 | W1 lecture S20 p23; W2 problems S07 p7 | Taken. Both optional clarifications are present. |

## Verification

- Reviewed exact git objects and the r1→r2 diff, not the working tree. GitHub REST branch head matched `c27f24f713b1f4b6fee0dde6052c5174a64cc21b`; the ten new commits after d4d8872 were reported to Albert. The handoff commit is log-only, directly on the stated content head.
- Rechecked changed main slides and their neighbours, changed note passages, and the extra pages affected by the list-style changes. Independently rendered all220 main pages in Chromium at1280×720 for automated checks; visually inspected the affected ranges and new steps. No main boundary overflow or KaTeX error detected; no new overlap, unreadable wrap or type reduction on the inspected pages. A separate printed-page check confirmed the W3 blend-proof title renders fully.
- Narrow notes at430px: no page-wide scrolling or clipped math. Inspected new/changed articles including W1 S28c2/S37b, W1 problems S14, W2 S21b, W3 S20/S30a2, and W3 problems S05a/S05b/S18a/S18b. The existing S18b table extends10px beyond its inner article/detail box but remains fully visible inside the viewport; unchanged from r1 in substance, not a blocker.
- Independently reran all six mathematical check scripts: pass. All12 HTML lint checks pass. Independently verified matching unique main/note IDs, no deleted or reordered old IDs, exactly the eight reported new IDs, no broken relative references, and running timing sums/section budgets:120/60/120/60/120/60 minutes. Student work time is retained.
- Counts are55/20/50/21/47/27, total220 main slides with220 paired note articles. Leaf/parent counts, section-start/end pointers and root theorem pointers match the exact HTML. Outline lint has the same seven pre-existing warnings and the pre-existing missing absolute path in `courses/trustworthy-ai/OUTLINE.md`:333 (`/workspace/agent/lec09/r4/build_deck.py`); no new stale course pointers.
- Reopened the exact `courses/privacy/exam/midterm26.pdf` through text extraction: printed p1 contains Q1(a–c), the stem and central solution; printed p2 contains the local derivation and part(c), including the factor2 in the equality and the final one-half answer. The reported page-locator uncertainty is resolved. Historical HW2 Q1(b) was also rechecked against its unchanged TeX.
- No r2 change to archive contents, historical exams/overleaf, canonical reference/scripts, or later-folder stubs. R1 archive-preservation findings therefore carry forward. Frozen work-r1/review-r1 and all parent/child plans and request/evidence copies are unchanged or match their authorized append-only working records.

## Request coverage

Statuses concern this child only; later-course promises are not marked complete.

| Request | Status at approval |
|---|---|
| C01 | Done for scope: new weekly foundations structure |
| C02 | Done for scope: three120+60-minute weeks;14-week map retained |
| C03 | Done: concepts, examples and main proofs, with F01–F03 resolved |
| C04 | Done: sourced HW2 Q1, HW1 Q5/Q7 and midterm Q1; solution changes accurately labelled |
| C05 | Done: cumulative W3 problem session with recalls |
| C06 | Done for scope: selected core, omitted material archived |
| C07 | Done for scope: existing proof depth maintained |
| C08 | Done for foundations; later applications/overview remain held |
| C09 | Done: legacy01–06 preserved under backup |
| C10 | Done for scope: no active diffusion teaching |
| C11 | Done: approved14-week map preserved |
| C12 | Done: stepwise splits; density/element findings closed |
| C13 | Later deep-learning folders not yet built |
| C14 | Done: main stem adapted, meaningful emphasis, canonical prose typography |
| C15 | Planned, not built: W8 LiRA without standalone calibration unit |
| C16 | Planned, not built: W10 statistical watermarking |
| C17 | Planned, not built: W14 recent agent/privacy overview |
| C18 | Done: approved scope followed |
| C19 | Done so far: only first folder built; later release still gated |
| C20 | Done for this folder: content committed and now approved |
| C21 | No trigger: no actual session limit or timer |
| C22 | Done to handoff: commit updates sent; no limit event |

## Nonblocking erratum — no change requested in this closeout

1. **F09** — type: fact (internal locator); blocking: **no**. `courses/privacy/lectures/01-privacy-foundations/w02-private-mechanisms-note.html`, S21b, article/page22, line332. Current: the tail identity is “on the previous slide.” After the split it is on S20/p20, not p21. Suggested future correction: “on slide20, Scalar Accuracy Follows the Tail.” Reason: instructor navigation only; the formula itself and the displayed calculation are correct. Deferred; do not introduce a content commit into this approved log-only closeout.

## Plan decisions and next gate

- Accept all eight page splits and the additional W1-problem budget repairs. No curriculum, proof-depth or teaching-time change; no new plan version required.
- Copy this frozen review and refresh **only this child's** living records, unchanged, into `log/2026-12-23-privacy-w01-w03/`, then push and return the exact closeout SHA. Any commit after the reviewed SHA must touch only that child log folder. Do not refresh parent logs, outlines, teaching files or F09 during this closeout.
- Reviewer will verify the log-only descendant before releasing parent fast-forward integration. Folder2 remains held until that integration is verified and its full stage4 plan is released. No child PR; no merge or branch-deletion authorization.
