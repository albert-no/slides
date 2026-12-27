# Lecture 02 — review round 2

- **Reviewed head:** `683163c845e1ffe537bae659bf0901bfe06078f6`
- **Content:** `2f5587961b6ca913061a4bf98a6610884070f84f`
- **Previous reviewed head:** `6208899fa6d3f8a6c8177f56134c325a8183c0f9`
- **Verdict: revise.** Round 2 of 3 complete. Two small corrections on the new S36a; no further restructuring. This review releases the bounded correction under existing plan-v4. State returns to in-work; work-r3 is the final available review round.

## What matters
1. The epsilon/delta split works, and the live histogram now exposes the full desktop range. Keep those improvements and the 58-frame / 80-minute sequence.
2. S36a introduces a probability-versus-odds error and omits the visible event label from its new bars. Correct that one frame and its paired explanation; leave the accepted remainder alone.

## Previous findings
| Finding | Disposition at reviewed head |
|---|---|
| F01 | Closed: branch probability and expected signal wording, paired notes, both demo captions and clearer S45a title agree. |
| F02 | Closed: 604 unique memorized examples among 1,800 selected candidates, with the selected/historical qualifier. |
| F03 | Closed: main and quick note layers state no pretraining privacy/erasure guarantee, not impossibility of forgetting. |
| F04 | Closed: 50-token prefix/continuation spans, no claim that these halve the protected unit; procedure locator p.5. |
| F05 | Split requirement satisfied: S36a/S36b have separate points and 0.75 minutes each. New content findings are F12/F13 below. |
| F06 | Closed: full desktop histogram; overflow-driven hints and keyboard access on narrow views. |
| F07 | Closed: crosses/ticks and all three mechanism subscripts render correctly. |
| F08 | Closed: positive c in both Gaussian statements, with parameter ranges and sufficient-only qualification retained. |
| F09 | Closed: actual section/time boundaries, line anchors, source attribution and demo return description synchronized. |
| F10 | Optional refinement taken; attribution and expanded PLD render clearly. |
| F11 | Accepted as implemented: honest instructions distinguish new-tab/close-tab return from the generic title-slide backlink. No navigation-framework change requested. |

## New findings
Locations refer to the exact reviewed head. Numbering continues from round 1.

### F12 — the new explanation substitutes odds for probabilities
- **Where:** `courses/trustworthy-ai/lec02-privacy-dp.html`, S36a/p32:1113; `courses/trustworthy-ai/lec02-privacy-dp-note.html`, paired S36a/p32:391.
- **Type:** fact. **Blocking: yes.**
- **Wrong / why:** The highlight says “change the odds of each report”; the note says those odds shift by at most the illustrated factor of 3. These are probability ratios. For the shown 75% and 25%, the probability ratio is 3 but the output-odds ratio is 9. This reintroduces the probability/log-odds conflation removed from the original technical supplement. See E26, based on E03/E20.
- **Fix:** Main highlight → “ε limits how much one answer can change the probability of each report.” Note phrase “shift the odds of each report by at most that factor” → “change the probability of a given report by a factor of at most 3.” Wording may be made equally clear [judgment], but retain **probability**, the same-output comparison and existing one-answer/one-report scope. Do not add a lesson about odds; it is a reviewer explanation of the error, not new teaching content.

### F13 — name what the two bars measure on the visible slide
- **Where:** `courses/trustworthy-ai/lec02-privacy-dp.html`, S36a/p32:1099–1110, new right-hand comparison.
- **Type:** design rule. **Blocking: yes.** `[judgment]`
- **Wrong / why:** The visible bars say “true yes / true no” and “75% / 25%,” but only the aria-label says the event is **report yes**. The viewer could read them as population proportions or two different outputs. The distinction between truth and report is essential to this example, and S33a/p30 already labels it correctly.
- **Fix:** Add a visible key such as **“Bars: chance of reporting yes.”** Reuse or replace existing heading/caption wording if that keeps the frame cleaner; do not shrink text or add another panel. Keep the two true-answer labels, 75%/25%, ×3 and the epsilon/scope meaning. The note's explanation should identify the same event when reading the bars. DS §1 self-contained slides and §8 readable figure keys; E26. No new slide or time required.

## Independent checks
Review order: original C01–C20, source corrections/calculations, design rules, then plan-v4. Inspected the exact diff and changed note articles; did not reopen the accepted full-deck argument.

- **Counts/parity/time:** 58 main and 58 paired notes, identical ID order and normalized titles; 22 tech frames. Notes sum to 80.0 minutes: 8 + 24 + 16 + 15 + 16 + 1. New S36a/b are 0.75 each. All affected OUTLINE slide-comment anchors checked manually; A is p1–7, B p8–24, C p25–37, D p38–47, E p48–57, closing p58.
- **Visual pass:** live Chromium at 1280×720, after transitions: main p4–6, p10–15, p17–19, p27–37, p46–51 (29 frames); tech p11–16 and p19–22 (10 frames). Changed frames and neighbours are clear, no displayed formula error/overflow or footer collision. The new S36a/b and repaired glyphs were also inspected at full size. Only F12/F13 remain on these frames.
- **Automated checks rerun:** main/note/tech lint passes; main wordiness scan has no flags; 66 math checks pass. Uncertainty generator reproduces identical data/SVG bytes, and utility generator `--check` passes. Math/plot code is unchanged by this revision.
- **Real-browser demos:** 46 functional/bounds assertions pass, including reveal via keyboard, boundary/invalid inputs, replay/reset and unclipped estimates. All three pages checked at 1280×900, 768×1024 and 390×844. They work directly from files without external HTTP(S) requests; runtime exceptions in the collected log belong only to the unchanged shared-font load on deck backlinks, not the demos.
- **F06 targeted recheck:** sampled one-run, repeated-run and comparison states all show the full 150% endpoint without horizontal scrolling at desktop (1038-pixel chart/panel). In the reviewer browser with a 15-pixel scrollbar, tablet panels are 707 pixels versus a 720-pixel chart, and phone panels 325 versus 720; both correctly show the overflow hint. Keyboard ArrowRight scrolls both live and comparison charts, and the rightmost tail/150% endpoint is reachable. Equivalent numeric text remains visible. The exact tablet widths differ from the executor's no-scrollbar environment, but the adaptive affordance satisfies the requirement.
- **Notes:** 430-pixel viewport has no page-level horizontal overflow or KaTeX error; inspected the new S36a/b articles. Message/Explanation/Details structure preserved.
- **Records/scope:** all copied plans, review-r1, requests and evidence matched reviewer originals before this review's E26 append. The commit after content2f55879 changes only this child's work-r2. Backup, L01, other lecture sources, shared reference and scripts remain untouched. Shared-font decoder caveat from round 1 remains outside this child.

## Coverage against Albert's requests
| Request | Status |
|---|---|
| C01 course-note review | L02 review performed; F12/F13 pending |
| C02 mixed-background engineering | Done apart from S36a precision/key |
| C03 clean/less text | Done apart from S36a visible key |
| C04 80-minute duration | Done: 80.0, including demos |
| C05 recent interesting material | Done; dated/source-qualified examples retained |
| C06 working-student overview/trends | Done |
| C07 quick/deep linked notes | Done apart from F12 synchronization |
| C08 correct outdated/incorrect information | Earlier corrections closed; F12 pending |
| C09 sequential commits/updates/PR | Child correction committed; final course PR still pending |
| C10 L01 overview/motivation | Approved L01 untouched |
| C11 interesting examples | Done |
| C12 remove duplicate closings | Done |
| C13 short ending | Done |
| C14 no opening contents | Done |
| C15 proceed sequentially | Honored; no L03 start |
| C16 backup originals | Done; immutable archive unchanged |
| C17 more incremental slides | Done: epsilon/delta separated; 58 frames |
| C18 interactive p recovery | Done: three tested pages; chart issue closed |
| C19 binary case in core | Done |
| C20 revised scope approval | Honored; no new scope/time approval needed |

## Plan decisions and next handoff
No new plan version: F12/F13 restore the probability terminology and self-contained exhibit already required by plan-v4; argument, scope, slide count and timing are unchanged. Accept S36b's short practical (epsilon, delta) checklist and the honest two-route demo instructions. No new source hunt or teaching topic.

Implement **F12/F13 only**, plus necessary directly affected note/OUTLINE synchronization. Copy review-r2 unchanged and refresh current child living files; do not rewrite frozen records. Commit/push and send **work-r3** with exact head/content SHAs and dispositions. Render S36a and neighbours p31/p33, check the paired note and counts/time. Other accepted slides/demos need no fresh redesign. One review round remains; any blocker still open after that round goes to Albert.

Parent records stay held for the separate post-approval integration checkpoint. Incoming L14 pointers remain deferred to L14/final audit (S61a p54, S61b p55). No integration, L03, PR, deployment or merge authorized yet.
