# W11–W12 — review round 3

- Reviewed commit: **10a3354782331a6d2d08474696966e18839f0aaa**, pushed on `2026-12-22-infotheory-w11-w12`; local/origin refs independently matched.
- Previous reviewed commit: **107b311e1235fa5901128de2bd474c625255ac16**. Content revision: **b922de36beb7cd9b5a5cdd8418c7409cadfb361e**. Record: **72003e350b334954f69c0aa462a5737ac877d646**.
- Verdict: **approved**. Round **3 of 3**. **F01–F09 closed; no new findings.** Approval is pinned to the exact reviewed commit above. Plan-v2 is unchanged.

## Final finding

| ID | Slide / page | Type | Blocking now? | Disposition |
|---|---|---|---|---|
| F09 | `courses/infotheory/lectures/05-information-bottleneck/lecture12-supervised-vib-note.html`, S12 / article12 / p12, L158–159 | fact | No | Closed. The note now acknowledges the archived exact-gap proof and cites archive p22 L297–303. Independently confirmed against the unchanged archive, especially L300–302. |

F01–F08 remain closed as verified in review-r2. The rigorous IB derivation, exact VIB gaps, supervised-network application and authentic cumulative problem sessions are retained. No additional content or layout changes are requested.

## Request coverage

| Request | Done? / result |
|---|---|
| C01 | Done for folder 5; previous teaching content protected. |
| C02 | Done: two weekly lecture/problem pairs, scheduled 120/60 and authored 90/40. |
| C03 | Done: selected concepts, examples and full main proofs. |
| C04 | Done: Midterm26 P3(a–c) and Midterm25 P3(a–b), with worked solutions. |
| C05 | Done: narrow IB/VIB core rather than a broad survey. |
| C06 | Done: archived depth retained and accurately described; no new theory unit. |
| C07 | Done: supervised stochastic classifier, objective, training and inference. |
| C08 | Previously completed; archive unchanged. |
| C09 | Approved parent plan-v4 preserved. |
| C10 | Done: label prediction, not another generative-model unit. |
| C11 | Done: recurring theory/application pairs retained. |
| C12 | Previously completed in W1–W3; not altered. |
| C13 | Previously completed in W5–W8; not altered. |
| C14 | Reserved for W13–W14; folder 6 remains held pending the integration gate. |
| C15 | Done: historical sessions use earlier-week material explicitly. |
| C16 | Done: four main decks and four paired notes. |
| C17 | Done: correct fifth topic folder; no later-folder build. |
| C18 | Done: L11/P11 and L12/P12, all with paired notes. |
| C19 | Done: 42/38/22/21 pairs, 90/90/40/40 minutes; student work 11/10 minutes. |
| C20 | Content approved; pushed child-log-only closeout and exact parent integration still required before folder 6. |
| C21 | Done: three review rounds, substantive and rendered-usability checks. |
| C22 | No actual usage-limit event; no five-hour timer. |
| C23 | Done through handoff: 72003e3, b922de3 and 10a3354 verified pushed and reported to Albert; continue reporting new commits/actual limits. |

## Independent verification

- Full diff from reviewed107b311 contains only the two requested L12-note lines plus authorized records. The four record72003e3 copies were byte-identical to their working counterparts before living-header updates; report10a3354 adds only work-r3. No main-slide, ID, timing, check-script, outline, archive or earlier-topic changes.
- Read S11–S13 in the exact git archive. Rechecked the archive source directly. The correction faithfully describes the existing proof; no source or argument issue remains.
- Rendered the exact snapshot. Visually checked S12 and neighbouring S11/S13 notes at narrow width; the corrected paragraph and longer source citation wrap cleanly. All **38 L12 note articles** independently probed at 430 viewport / **415 content width**: no article/display overflow and no KaTeX error elements.
- Independent L12-note lint and `check-vib.py` pass. The check confirms 38 paired IDs, 90-minute timing, numerical identities and all 324 density vertices. Other main/note/check results and all-main visual coverage carry forward from rounds 1–2 because those files are unchanged. Total remains **123 paired slides**, with **90/90/40/40 minutes**.
- No plan issues or deviations this round. No new plan version needed.

## Closeout work order

Copy **review-r3.md unchanged** into the tracked child record and refresh the child's living job/requests/evidence copies as needed. Push a closeout whose changes after reviewed **10a3354782331a6d2d08474696966e18839f0aaa** are confined strictly to **`log/2026-12-22-infotheory-w11-w12/`**. No teaching, outline, parent-record or other-folder edits in this closeout. Send the exact pushed closeout SHA and continue C23 commit updates.

The parent working header is updated, but its tracked refresh is deferred to the next authorized topic record, not this closeout. **Do not fast-forward the parent yet.** After verifying the pushed child-log-only closeout, slides-review will issue the exact parent integration work order and verify it before releasing W13–W14. No child PR, no main changes, no force push, no branch deletion and no merge authorization. Albert remains the final check on the cumulative course PR.
