# Round 2 review — W13–W14

- **Reviewed commit:** `f66e3ab80aef913c9d838231aa4539393eb41d1d` (pushed; local/origin agree).
- **Previous reviewed commit:** `35c623ef4e2c26e6ec752674a4eb2650027f6fa4`.
- **Revision:** `cf77a834b4aefb05fc75795a6f406bb3754ef4b2`, after record `fe80dee5d7edbca3a035ba4c1d32785bea5435c5`.
- **Verdict: revise. Round 2 of 3.** F01–F09 and F11 are closed. F10 remains partly open; F12 is a local regression in the revised recall. Plan-v2 continues; no new scope, argument, sources or teaching time.

## What matters
1. **The substantive corrections work.** The wrong-sign component is now distinguished from joint ascent; Gaussian reconstruction retains its sign, constant and expectation; the tractability and equality claims are qualified. Keep the revised explanations, adapted problem statements and normal card padding.
2. **Restore one assumption lost while shortening.** L14 S04a changed “finite log expectations” to “finite logs.” Those are not the same hypothesis. Its newly added note example also uses the slide ID as a page number.
3. **Commit the four outline endpoints reported as fixed.** work-r2 gives the correct values, but the actual leaf OUTLINE still ends those sections at the deck wrapper.

## Request coverage
“Done” means present in this child's scope; the two findings below remain its acceptance gate. Unchanged coverage inherits round1 rather than reopening earlier folders.

| Request | Result |
|---|---|
| C01 | Done: final topic built; previous teaching protected |
| C02 | Done: two lecture/problem pairs; scheduled120/60, authored90/40 |
| C03 | Present: concepts, examples and main proofs; F12 restores one sufficient hypothesis |
| C04 | Done: authentic Final25 P3(a–b) and Final24 P4, full wording and solutions in notes |
| C05 | Done: selected ELBO/Gaussian core, not a model catalogue |
| C06 | Done in scope/depth: no added score/SDE/posterior-proof unit |
| C07 | Done: neural variational learning, reconstruction, gradients and denoising |
| C08 | Previously complete; archive unchanged |
| C09 | Approved parent plan-v4 preserved |
| C10 | Done at course level: generative core confined to final two weeks |
| C11 | Done: repeated model/bound, Gaussian/loss and gradient/learning pairs |
| C12 | Completed W1–W3 material protected |
| C13 | Completed W5–W8 material protected |
| C14 | Done: diffusion20 minutes within L14's90 |
| C15 | Done: cumulative RD and variational-bound problems |
| C16 | Done: four main decks and four paired notes |
| C17 | Done: correct sixth topic folder |
| C18 | Done: L13/P13 and L14/P14 with notes |
| C19 | Done:132 pairs,38/43/26/25 pages;90/90/40/40 minutes;8/8 student-work minutes |
| C20 | In progress: final child approval and cumulative integration remain gated |
| C21 | In progress: round2 complete; two local corrections require final round3 |
| C22 | No actual limit event; no five-hour timer |
| C23 | Done through handoff: record/revision/report commits reported with local/pushed status; continue |

## Prior finding dispositions
| ID | Result |
|---|---|
| F01 | Closed: mu != c stated; note covers equality at mu=c |
| F02 | Closed: rho-only uphill example and joint descent distinction correct; S19/S41/outline agree |
| F03 | Closed: correct Gaussian negative-log-likelihood and reconstruction expectation; Contents corrected |
| F04 | Closed: neural-model intractability qualified; tractable illustrations explicitly retained. The newly introduced page-number error is included in F12 below |
| F05 | Closed: U=V allowed; both RD tightness conditions retained; distinct KL definitions may have equal values |
| F06 | Closed: concise faithful adaptations on P13 S04/S05b/S17; full original text remains in notes |
| F07 | Closed: scoped prose/padding compression removed. Accept the engine-reset explanation in work-r2; restoring engine defaults does not require inventing new paragraph margins. Revised layouts are readable |
| F08 | Closed: publication/figure-crop citations corrected; pinned provenance retained; footers clear |
| F09 | Closed: ELBO and VAE expanded in introductory body context |
| F10 | Partly closed: E12/E14 references, adaptation metadata, root pointers and leaf proof pointers correct. Four final-section endpoints remain wrong |
| F11 | Closed, preference taken: P14 expansion split and “direct average” label fit their display areas |

## Blocking corrections
All paths and lines refer to the exact reviewed commit. Preserve IDs, page map and section minutes. These are local repairs, not a new design pass.

### F10 — Four final-section endpoints remain at the deck wrapper
- **Type:** fact. **Blocking:** yes; carried forward, narrowed to this item.
- **Where:** `courses/infotheory/lectures/06-vae-diffusion/OUTLINE.md`, L47/L66/L83/L98; L13 S29–S38/p29–38, L14 S37–S41/p39–43, P13 S16–S23/p19–26, P14 S19–S23/p20–25.
- **Current → correct at this SHA:**
  1. L47, L13: `:536-734` → `:536-729`.
  2. L66, L14: `:700-784` → `:700-779`.
  3. L83, P13: `:314-404` → `:314-399`.
  4. L98, P14: `:291-368` → `:291-363`.
- **Fix:** change these four ranges to the actual last-slide closing divs. If F12 changes source line counts, recompute affected pointers after that edit. The four values stated in work-r2 are correct for f66e3ab, but are not present in its committed OUTLINE. Do not alter frozen work-r2; report the verified disposition accurately in work-r3.
- **Reason:** the index must describe the committed teaching section, not five extra wrapper lines; existence-only lint cannot detect this mismatch.

### F12 — Restore the recall's integrability assumption and example locator
- **Type:** fact. **Blocking:** yes; introduced in round2.
- **Where 1:** `courses/infotheory/lectures/06-vae-diffusion/lecture14-gaussian-vae-diffusion.html`, S04a/p4, L131.
- **Current → new:** **“finite logs” → “finite log expectations.”** Keep fixed x with0<p_theta(x)<infinity and the common positive-support condition. `[judgment]` Shorten the surrounding phrasing if needed at normal type and padding; do not weaken the assumption to save space. The paired note L74 already states the intended condition correctly.
- **Where 2:** `courses/infotheory/lectures/06-vae-diffusion/lecture14-gaussian-vae-diffusion-note.html`, S04a/article4, L82.
- **Current → new:** **“the scalar VAE of slide 24” → “the scalar VAE on page 25 (S24)”** (or its unambiguous title). Page24 is “Two Loss Paths Train the Encoder”; the scalar calculation is page25.
- **Reason:** finite pointwise logarithms do not ensure finite expectations or justify the displayed finite-term rearrangement. E03 already requires finite log expectations; DS §1 forbids cutting a necessary qualifier for density. Stable ID S24 is not page24 after the split.

## Independent verification
- Exact f66e3ab archive; diff-based recheck of changed content and neighbours, including pages affected by the shared-style removal. No working-tree review.
- Read the revised source and paired-note explanations against the retained source evidence and round1 findings. Reviewed all changed citation/provenance and outline entries. No new plan issues or source expansion.
- **76 main pages visually read at1280×720:** L13 p4–7,13–17,22–26,35–37 (17); L14 p1–7,14–16,18–25,28–30,34–43 (31); P13 p3–7,9–13,19–21 (13); P14 p3–10,12–14,21–24 (15). All have clean measured viewport/display geometry and zero KaTeX errors; no citation/footer collision. Contact-sheet display artifacts were checked against individual screenshots rather than reported as slide defects.
- Representative narrow-note renders inspected from all four decks, including the revised L14 gradient explanation. All132 articles probed at430 viewport/415 actual content width: no horizontal scrollers or KaTeX errors.
- Four numerical checks and all eight HTML lint checks pass; unexpected-C0 scan clean. ID sequences and authored minute markers independently unchanged in all eight files. Counts/budgets remain38/43/26/25 and90/90/40/40; diffusion20 and student work8/8 retained.
- All19 target section ranges independently checked:15 correct, four final endpoints remain F10. All41 inline leaf proof/source pointers and the five updated root topic rows point to the intended slide starts/closing divs. Global outline-lint still reports the previously recorded unrelated missing absolute path in `courses/trustworthy-ai/OUTLINE.md:333` plus7 existing warnings in this reviewer environment; do not edit those files.
- Revision scope: eight target HTMLs plus target/root OUTLINE only. Commits after cf77a83 through f66e3ab add/update only this child's work-r2/job records. Previous teaching, archive, exams, shared assets and scripts unchanged.

## Next handoff
Copy review-r2 unchanged and refresh living child records plus the parent job header. Implement **only F10's four endpoints and F12's local main/note corrections**, with any necessary dependent pointer updates; run affected checks and changed/neighbour renders. Send exact pushed **work-r3.md** for final round3 of3. No plan-v3 is needed. Preserve frozen prior reports.

Parent remains `f3c7ef9258f1ba000c378b86a00e039256c9b7d4`. No child closeout, parent integration, PR or merge authorization. Unresolved blockers at the final round must be escalated to Albert, not sent into a fourth round.
