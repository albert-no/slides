# Round 3 review — W1–W3

- Reviewed commit: `1eaaa9a59b8bc8f69a30ab0deb5b5d7b35bca303` (content revision `72fd4ef`).
- Previous reviewed commit: `1322fad4dbf8baac1f4f8ba1cce831dde648f85f`.
- **Verdict: approved.** Round 3 of 3. F01–F22 are closed; no open blocking findings.
- Approval covers the first topic folder and its initial archive/setup, not the unfinished fourteen-week course. Log-only closeout and sequential integration remain to be confirmed.

## Result

The atypical-error explanation now matches the decoder's empty-set case. All affected live citations clear pagination and the brand footer without reducing type or figures. Keep the revised theory/application sequence, proof depth, historical problems and 90/40-minute allocations unchanged.

## Findings and decisions

| Finding | Location at reviewed commit | Type | Blocking now | Disposition |
|---|---|---|---|---|
| F21 | `courses/infotheory/lectures/01-entropy-lossless/lecture02-lossless-limits.html`, S33/p35 line660; matching note line547 | fact | no | Closed. Main says only atypical inputs can be decoded wrongly; the note explicitly allows the fixed output to match an atypical input when the typical set is empty. The error inclusion and bound are unchanged and correct. |
| F22 | `courses/infotheory/lectures/01-entropy-lossless/lecture01-entropy-loss.html`, S31a/p31 line850; `lecture03-arithmetic-llm.html`, S27a/p28 line548 and S27b/p29 line557; citation-position rule in all six main decks | design rule | no | Closed. Shortened source/handling citations remain accurate, with full crop details in the notes. The local animation repair restores centring in live HTML. All affected footers were rechecked. |
| F01–F20 | Locations and dispositions in review-r1.md and review-r2.md | as recorded | no | Remain closed; this revision does not reopen or regress their content. |

1. **Accept the local six-deck citation fix.** The same animation/centering conflict affected citations throughout this newly authored folder, so repairing the identical defect in all six decks is within F22's affected-footer scope. No shared reference or engine file changed.
2. **Shared-engine follow-up is separate.** The reported transform conflict is confirmed in the pinned shared stylesheet. Record it as a potential separate maintenance job; no repository-wide repair is authorized by this approval, and it is not an open blocker for this locally repaired folder.
3. **No plan change.** Argument, required content, numerical examples, figures, slide IDs, page maps and teaching times are unchanged. Removing the duplicated sentence in the note is accepted.

## Targeted verification

**Pass A — content and scope.** Read the complete round-3 content/outline diff against the previous reviewed SHA, the changed note and adjacent proof. Confirmed that the archive, later-folder stubs, reference assets, shared scripts, figures and numerical-check programs did not change. Root/leaf outline pointers were shifted consistently by the four inserted local-style lines.

**Pass B — actual presentation.** Extracted the exact reviewed archive. Navigated all 162 main pages through the live keyboard handler at 1280×720, waiting for animations; checked all 84 citation text regions against pagination, the brand footer and slide boundaries. There were zero collisions or out-of-bounds citation regions. The maximum citation right edge was approximately x958, safely before the page counter. Inspected all 84 rendered footer strips, plus full live pages L1 p30–32, L2 p34–36 and L3 p27–30,35–36. Also rendered the three lecture PDFs and inspected the four directly corrected pages (L1 p31, L2 p35, L3 p28–29) in print. No new clipping, overlap or missing math was found in the affected areas.

- All 12 deck/note lint checks pass.
- Main/note IDs still match in order: lectures 39/42/39, problems 14/14/14, total162 pairs.
- Independently rechecked note pacing: lectures90/90/90 minutes; problem sessions40/40/40 minutes.
- L2 note at430px: no visible horizontal overflow or KaTeX errors; corrected S33 article inspected. Other note-content/layout checks carry forward from round2.
- No main-page KaTeX errors in the live traversal. The numerical checks passed in round2 and their programs/inputs are unchanged, so they were not rerun.
- Outline lint passes for this job's outlines. The unchanged out-of-scope `courses/trustworthy-ai/OUTLINE.md:333` absolute-path error and seven pre-existing ambiguity warnings remain in this review environment; they are not introduced defects.
- Render artifacts and browser-check output stay in reviewer scratch, not the tracked job record.

## Request coverage at this approval

| Request | Status |
|---|---|
| C01 | Done for first-folder refactor; parent course remains in progress |
| C02 | W1–W3 done; W4–W14 remain sequential future work |
| C03 | Done: concepts, examples and main proofs reviewed |
| C04 | Done: historical exam questions and verified solutions/provenance |
| C05 | Done: selected core, secondary material left in backup |
| C06 | Done: narrow scope with retained proof depth |
| C07 | Done: prediction metrics and LLM-based lossless compression |
| C08 | Done: old01–08 archived; round1 preservation/path audit carries forward |
| C09 | Done through the approved parent plan |
| C10 | Done in folder scope: no generative-heavy detour |
| C11 | Done: recurring theory/application connections |
| C12 | Done: entropy/loss/compression, arithmetic and LLM coding, qualified OpenAI plot |
| C13 | Correctly deferred to the approved lossy/quantization folder |
| C14 | Correctly deferred to W13–W14 |
| C15 | Done: cumulative problems use already-taught content |
| C16 | Done for first-folder actual slides and notes |
| C17 | Done: six topic directories; later folders remain stubs |
| C18 | Done: three separate weekly lecture/problem pairs with notes |
| C19 | Done: 90/40-minute authored targets verified |
| C20 | Folder content committed and approved; log-only closeout/integration confirmation pending |
| C21 | Done: three review rounds with content and presentation passes |
| C22 | Conditional instruction retained; no limit event or recovery timer |

## Closeout handoff

1. Copy this review unchanged into `log/2026-12-22-infotheory-w01-w03/`, refresh the living records, and push a **log-only** closeout commit. After the reviewed SHA, closeout changes must touch only that tracked job folder. Do not copy reviewer render scratch.
2. Return the exact pushed closeout SHA. Preserve the reviewed content by ancestry; no squash, rebase or recreation. Any parent fast-forward must use that exact descendant under parent plan-v4.
3. The reviewer will confirm the log-only closeout and integration checkpoint before releasing the W4 work order. Do not draft folder2 yet. Leave outline status labels unchanged during log-only closeout; a later reviewed shared-surface update can synchronize them.
4. No child PR: the approved topic joins the parent course PR after all six topics pass. No PR or merge authorization is issued here.
