# Review r2 — vector/ecosystem expansion

- **Reviewed commit:** `bc3f2c67f0cad98ce292704f48f96e5574c0d3dd`; deck/notes unchanged from `c332438`.
- **Previous review:** `e2d246003a9847026f443f8c479c74d62b0308c9`.
- **Verdict:** **revise**. Three bounded corrections, F08–F10, block. Round 3 is the final review round.
- **Branch / PR:** existing `2026-12-16-krafton270108-alignment`, PR85. No second PR or merge authorization.

## What matters

1. S68's compression changes context dependence into an apparent necessary condition. Keep the shorter comparison, but remove the new “only” claim.
2. The monitoring slides have lost the explicit warning that activation readouts are fallible. Restore it without adding another explanation block.
3. Three citations collide with the live page counter; print hides the counter and misses this problem.

**Keep:** the four-channel case, readable monitoring plots with independent scales, the two Betley examples, the explicit phenomenon definitions, and the much clearer runtime-versus-training bridge. Own-work content and the canonical Blank sequence remain intact. No structural, duration or literature expansion is requested.

## Previous findings

| Finding | Disposition |
|---|---|
|F01|Closed. Only S43 contains the discussion prompt; normal navigation is clean; print has 59 pages.|
|F02|Closed. Main, note and provenance consistently restrict the no-NLA qualification to the training clean controls.|
|F03|Figure/metric repairs accepted. Essential source-example text and the restated stage keys/scales are readable at 1280×720; the metric is correctly conditional detection, not prevalence. Keep these crops and labels. The removed fallibility qualifier is F09.|
|F04|Density repairs accepted. S28/S67/S68/S39 are materially clearer, with displaced explanation retained in notes. New S68 scope wording needs F08.|
|F05|Closed. Both emergent misalignment and subliminal learning are explicitly and correctly defined.|
|F06|Closed for the requested S67 phrases, including the Cloud cross-base exception. Apply the same scope discipline to S68 under F08.|
|F07|Requested one-source-per-line formatting and outline start pointers are corrected. Live citation collisions are F10.|

## Request coverage

| Request | Status |
|---|---|
|C01 safety-vector provenance and Nanda/distillation relationship|Implemented; original refusal-specific attribution and evidence/proposal separation retained. F08 is the remaining scope correction.|
|C02 revived hidden-behavior and training-ecosystem topics|Implemented; F09 restores an explicitly requested limitation, F10 repairs presentation.|
|C03 approved expansion|Preserved: 59 slides, 49 core + 10 optional, no timing-driven cuts.|
|Inherited own-work emphasis and removable modules|Preserved; unchanged elements verified against r1.|

## Findings and self-contained changes

All paths are repo-relative; line numbers refer to the reviewed commit. Apply factual corrections to the paired note layers, not just the visible sentence.

### F08 — Context dependence is not a necessary-condition result
**S68 / p50 · fact · blocking [judgment]**

- **Main:** `talks/krafton270108/krafton270108.html:1205`.
- **Current → replacement:** “Only in tested settings: shared base model, matching context” → **“Model- and context-dependent transfer in tested settings.”** Equivalent concise wording is fine if it does not imply that transfer occurs only with matching prompts or an identical base.
- **Note:** `talks/krafton270108/krafton270108-note.html:809`, “holds only in the tested settings (shared base model, matching context)” → explain that the evidence is bounded to tested models and contexts; Nief finds stronger transfer with matched prompts, not a categorical zero elsewhere. At line814, bound “subliminal learning does not transfer between models” to **Blank's tested cross-model settings**, as already done on S67, retaining Cloud's exception.
- **Why:** Nief §4.1/Table1 says mismatched context weakens or can eliminate the effect; it does not establish matching as necessary. The table includes mismatched conditions above the corresponding un-finetuned baseline. Cloud also reports a cross-base exception. The current note's “holds only” turns an evidence boundary into an empirical exclusivity claim.
- **Source:** E08/E15, [Nief v3 §4.1/Table1](https://arxiv.org/html/2606.00831v3#S4.SS1); E07, Cloud v1 §5.1; E12, Blank v4 §4.2/§8.
- **Acceptance:** keep the two-bullet left card, the right-hand safety requirements and the “not established” answer. No new slide/table is needed; every layer must agree that these are tested dependencies, not universal prerequisites.

### F09 — Restore the on-slide white-box limitation
**S29a / p38 (S29b / p39 context) · unmet request · blocking [judgment]**

- **File:** `talks/krafton270108/krafton270108.html:1009–1010`, paired S29a note at `krafton270108-note.html:595`.
- **Current:** the former “readouts are fallible” qualifier was dropped while fixing the metric. “Selected episodes, not deployment prevalence” is correct but addresses a different limitation.
- **Fix:** replace the blue interpretation at line1009, “Most stages: CoT silent; readouts catch some,” with **“Readouts add coverage, not certainty.”** Retain the prevalence qualifier, stage keys, scale and source bars. An equally short explicit statement that the readouts are fallible is acceptable. Update “Reading the slide” to identify this caveat; keep the existing fuller limitations in the note.
- **Why:** Albert specifically requested that neither CoT nor white-box readouts be presented as infallible. The title establishes CoT's incompleteness; the complementary white-box boundary must remain projected, not only spoken. The clean-control bars support this warning but do not substitute for stating it.
- **Source:** E05/E11, [Anthropic Figure4 and “How often intent to conceal was verbalized”](https://alignment.anthropic.com/reports/active-concealment-of-information/); plan-v2 S29 main requirement.
- **Acceptance:** the core slide states both the value and fallibility of the added evidence, without a new prose block or smaller type.

### F10 — Clear citations from the live slide counter
**S29b p39, S30a p40, S37 p53 · design rule · blocking [judgment]**

- **File:** `talks/krafton270108/krafton270108.html`, citation lines **1047, 1063, 1279**.
- **Problem:** at 1280×720, the citation endings overlap the bottom-right page number. Confirmed through ordinary keyboard navigation on pp39–40; the same collision is visible on neighbour p53. The PDF hides the counter, so the print-only check does not catch it.
- **Fix:** reposition or shorten these citations within the established citation conventions, keeping source identity, figure/panel and crop/omission/synthesis attribution. Do not shrink type, remove the page counter or alter the shared engine. S37 needs only its citation repaired; its substantive content is unchanged and accepted.
- **Why:** visible text collision is a design failure even when nothing extends outside the slide rectangle.
- **Acceptance:** live 1280×720 checks, using normal navigation, show all three citation endings clear of the page counter and brand footer; print remains clean. Check the adjacent citations after any local positioning change.

## Independent checks / accepted decisions

- Exact archive `/tmp/krafton-ve-r2`, not the working tree. Changed slides and neighbours inspected in live Chromium; figure/bridge slides examined at full 1280×720. Print checked independently at 96 dpi. Normal Home/ArrowRight/End navigation verified title, pp39–40 and closer.
- 59 slide IDs and 59 note IDs, unique and in matching order; PDF **59 pages**. No orphan content, missing images, KaTeX errors or slide-boundary overflow. Collision detection needs the visual check above, not only bounding-to-viewport checks.
- Notes tested at an actual **430 px** viewport: document width415, no article/table/pre/display overflow or KaTeX errors. This independently resolves the inconsistent viewport numbers in work-r2's check summary.
- Exact element comparison: only the ten reported main blocks and eight note articles changed; prefix1–35, own work and M3 remain byte-identical to r1.
- Deck lint passes. Root/leaf outline pointers pass and now begin at actual slide divs. Whole-repo outline lint still reports the unrelated missing `/workspace/agent/lec09/r4/build_deck.py` pointer and seven external warnings; do not edit those.
- Source audit confirms the corrected NLA control scope, stage counts, y quantity and source-example selection. New plots keep canonical bars; HTML keys/ticks are disclosed. Stage lists and tick labels are accepted as readable plot keys; their mechanical word count alone is not a failure. No broad plot redesign is requested.
- E14 appends the current asset disposition, superseding E13 only for current filenames. E15 records the context-scope check. Historical entries and frozen work reports remain unchanged.
- No plan-v3 needed: the approved argument and 59-slide structure stand. F08–F10 are bounded corrections to source fidelity, an explicit requirement and live presentation.

## Next handoff

Implement F08–F10 on the existing PR85 branch, update matching notes/maps only as needed, and run live plus print checks. Copy this review unchanged and refresh living job files. Hand back `work-r3.md` with the exact commit and finding dispositions. Round3 is the last review; unresolved blockers then go to Albert, not another automatic work round. No merge authorization.
