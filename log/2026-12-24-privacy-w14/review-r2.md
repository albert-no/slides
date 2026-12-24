# Review r2 — W14 agent privacy and historical NPO problems

- **Reviewed commit:** `7b90e60e38e4239c464c1e93a9ea7db8df6dd4f5`.
- **Content / outline head:** `8962c70c426539dd13118eb31124c72ac18f5d9e`.
- **Previous reviewed commit:** `325343fd8d67c2b3601af6f0341a1ce5e578d59f`.
- **Baseline:** `260bfc05ac08de7e5dde9de08ffc5b4107cf2f15`.
- **Verdict: approved.** Round 2 of 3. F01–F13 closed; no new findings or open blockers.

## What matters

1. The study context now distinguishes the anonymized Hacker News bios from the known-identity queries, and the actual recipient's request-plus-reply access from the benchmark's reply-only evaluator.
2. The NPO proof remains stepwise and correct; the homogeneity explanations, pointwise scope, and DP/watermark recalls are repaired without new depth or time.
3. Primary diagram labels are readable, canonical component margins are restored, missing glyphs are replaced, and the problem scope slide no longer exceeds its semantic element budget.

Keep the study-design → metric → result → limitation progression, the explicit source-interface conflict, and the complete selected historical proof. Approval is for this child at the exact commit above, not for parent integration or whole-course completion.

## Findings disposition

Paths below are under `courses/privacy/lectures/06-agent-privacy/`. IDs remain equal to page numbers in both decks; no split, move or renumbering occurred.

| Finding | Slides / files | Verified disposition |
|---|---|---|
| F01 | Lecture S08/p8 and note | Closed. Identifier removal is explicitly from Hacker News bios; LinkedIn retains the known-identity role. Counts, direction and known-match selection are preserved. |
| F02 | Lecture S21/p21 and note; S27/p27 contrast | Closed. Recipient knows the request and receives the reply, without direct memory-store access. Reply-only implemented evaluator and its disclosed source conflict are unchanged. |
| F03 | Problems S27/p27; note S19/p19 and S27/p27 | Closed. Positive homogeneity factors the positive multiplier outside the norm and still scales its size; correct equations remain. |
| F04 | Lecture S46–S47/p46–47 and notes | Closed. Pure ε-DP recall names the one-record change and release distribution; post-processing visibly assumes an ε-DP release. Fresh independent randomness and the extra-live-input distinction remain. |
| F05 | Lecture S50/p50 and note | Closed. Detection concerns this watermarked generator under detector assumptions, not all generated text, truth or privacy. |
| F06 | Lecture primary-label uses S05, S08, S17, S19, S21, S24, S28, S39, S49, S52, S53 | Closed. Argument-bearing box text is body size. Genuine secondary axis/arrow annotations remain differentiated. All affected pages fit. |
| F07 | Lecture S09–S10/p9–10 and S19/S42/S52 | Closed. Blanket reset excludes math/highlight components. Canonical margins are retained. Local spacing and SVG whitespace crop on S09/S10 are accepted: no type, drawn-mark scale, canonical component spacing or substantive content was reduced. |
| F08 | Lecture S09–S10/p9–10 and S29/p29 | Closed. Vector crosses and explicit miss/hit labels render correctly. S09/S10 checked in the printed PDF as well as the main renders. |
| F09 | Lecture S12/S24/S32/S46–S50; problems S06 and note | Closed. Main week pointers removed; source citations shortened/formatted without losing main qualifiers. S06 cites both Zhang Eq. 3 and the historical exam; full locators stay in notes. Eligible-cell qualification remains explicit. |
| F10 | Problems S32/p32 and note | Closed. Semantic grid removed; formula, one scope line and highlight are readable. Note adds positive-G qualification and states that a growing upper bound does not imply gradient divergence. |
| F11 | Problems S04/p4 and note | Closed, optional suggestion taken. “Two headline wording repairs” no longer claims to count every clarification. |
| F12 | Lecture note introduction and leaf OUTLINE checks paragraph | Closed, optional suggestion taken. Automated assertions are described as selected checks, with manual source/render review and limits on proof verification. |
| F13 | Lecture S18/p18 | Closed, optional suggestion taken. A supported observation is distinguished from merely having a citation. |

**New findings:** none. The short final line of the S46 recall is cosmetic, not a blocker. No further content round is requested.

## Independent verification

Reviewed the exact archive and diff, not the working tree. Changed source and note text were read against the source corrections E17–E20 and the accepted r1 evidence. Original source figure/data/generator assets are byte-identical to r1; no new literature, experimental result or source selection is introduced. This is not an empirical replication.

Visually read 57 changed/paired/neighbor main pages:
- Lecture (43): p4–13, p16–25, p27–33, p38–43, p45–54.
- Problems (14): p3–7, p18–20, p26–28, p31–33.

Also read eleven selected narrow-note views and re-captured the S50 timing line after the browser settled; the initial capture artifact does not persist. Inspected printed lecture p9–10 for glyphs and spacing. No blocking overlap, clipping, bad wrap, footer collision or missing glyph was found on the reviewed pages. Main scroll checks cover both full decks and report no overflow. Notes have no article/display-math horizontal overflow at 415 or 1280 px. No KaTeX errors; print counts remain 54 and 36.

Both local check scripts return ALL PASS (53 lecture assertions, 60 problems assertions); all four HTML files lint clean. Independent row-by-row comparison with the plan ledger confirms every original row and elapsed time, paired IDs, lecture 45/35/20/20 = 120 minutes and problems 20/20/15/5 = 60 minutes. Pace lines are byte-identical to r1. Counts remain **90 main pages + 90 note articles, 180 minutes**. Mechanical geometry/assertions are not substitutes for the manual factual, visual and semantic-capacity review above.

All 11 changed paths are authorized. The two changed outlines have valid updated slide-tag/section anchors; unchanged ancestors need no new count update. Full-tree outline-lint in reviewer scratch still reports the inherited unavailable external absolute path in `courses/trustworthy-ai/OUTLINE.md:333` and seven warnings, not a W14 regression. Do not edit that unrelated file.

The three new commits are `447ffc6` (reviewer records), `8962c70` (corrections/check/outlines), and `7b90e60` (work-r2 only). Five reviewer records matched byte-for-byte before this round's living-header update; frozen plan-v1/work-r1 are preserved. Remote child and parent were verified at the reviewed SHA and baseline respectively. The strict ID-only verification from r1 remains valid.

## Request coverage

| Comment | Status at approval |
|---|---|
| C01 refactor like information theory | Done for this child; final parent audit remains. |
| C02 fourteen weeks, 120 + 60 | Done for W14: unchanged 120 + 60. Whole-course integration remains gated. |
| C03 concepts/examples/main proofs | Done: concept-first recent lecture and full selected NPO proof. |
| C04 historical problem provenance | Done: Final 2026 Q3(a–c), labelled repairs, original exam unchanged. |
| C05 previous-week problems permitted | Done: W13 NPO application. |
| C06 select important material | Done: no added survey branch. |
| C07 narrow/deep, no added depth | Done: original proof depth retained; recent lecture remains high level. |
| C08 theory/application/recent issues | Done: accurate study context and bounded practical synthesis. |
| C09 archive original 01–06 | Previously integrated; unchanged by this child. |
| C10 no diffusion details | Done: none added. |
| C11 fourteen-week plan | Approved parent plan preserved. |
| C12 friendly stepwise slides | Done: 54 lecture + 36 problems; corrections preserve stepwise pacing. |
| C13 application background | Done: study and recipient/evaluator contexts explicit. |
| C14 readable emphasis, no plain-black walls | Done: readable primary labels and repaired visual capacity. |
| C15 LiRA without unnecessary calibration unit | Previously integrated; no new calibration unit here. |
| C16 watermarking earlier | Previously integrated W10; W14 is a scoped recall only. |
| C17 recent agent/swarm issues in W14 | Done: aggregate/synthetic critical overview, with source limitations. |
| C18 approved proposal | Preserved; no curriculum change or new approval required. |
| C19 sequential folders | Preserved; this final child awaits separate parent integration. |
| C20 commits after folders | Done for child work: all eleven pushed commits accounted for. Log-only closeout remains. |
| C21 five-hour session-limit recovery | Conditional; no actual limit encountered or recovery timer started. |
| C22 brief Slack commit/limit updates | Done for reported commits, including this round's three; no limit event. |

## Plan decisions

No plan-v2 needed. Accept the local S09/S10 layout adjustments, S46 cosmetic wrap, unchanged counts and corrected check documentation. The argument, sources, required qualifiers, historical selection, depth, row/section budgets and 180-minute total remain those of plan-v1. No unresolved plan issue.

## Next authorized action — child log-only closeout

1. Make one commit directly on `7b90e60e38e4239c464c1e93a9ea7db8df6dd4f5`, confined to `log/2026-12-24-privacy-w14/`.
2. Copy this `review-r2.md` unchanged; refresh this child's `job.md` and `evidence.md` from the working folder. `requests.md` is unchanged; leave it unchanged if already identical.
3. Preserve frozen `plan-v1.md`, `review-r1.md`, `work-r1.md` and `work-r2.md`. Do not alter any teaching, note, check, figure, outline/status, parent log, accepted-folder record or deferred folder-1 F09 item.
4. Push normally and report the exact closeout SHA and changed paths. No PR, merge, parent integration, history rewrite, force push or deletion. Wait for the separate parent-integration pointer after closeout verification.

The parent remains `260bfc0`: **5/6 folders integrated, 1060 main pages + 1060 notes, 2340 minutes**. This approved but unintegrated W14 child brings the built tree to **1150/1150/2520**. The final parent cumulative audit, deferred F09/status cleanup and single parent PR are still held. Nothing here authorizes a merge.
