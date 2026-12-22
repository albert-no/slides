# Review r3 — vector/ecosystem expansion

- **Reviewed commit:** `1df2cd9a3f42520ed8aa9a49cc49f8ccc20eb6af`; deck/notes content `3531ddd`.
- **Previous review:** `bc3f2c67f0cad98ce292704f48f96e5574c0d3dd`.
- **Verdict:** **revise**; **job state: escalated** at the three-round limit. No automatic round4 work order.
- **Branch / PR:** existing `2026-12-16-krafton270108-alignment`, PR85. No merge authorization.

## Outcome

The content/source corrections pass. F08–F10 are fixed at their specified locations. One inherited citation collision remains on S45/p16, discovered while checking the neighbour of the newly changed S21a/p17. It is not a new factual problem or a regression introduced by this revision, but the live presentation defect is real. Albert must decide whether to accept it or authorize a citation-only correction and targeted recheck.

**Recommendation:** authorize the single local correction in F11. Keep the research content, all 59 slides and the restored chapters as they stand. Do not change the shared engine as part of this job.

## Request coverage

| Request | Status |
|---|---|
|C01 vector provenance and distillation relationship|Done. Refusal-specific Arditi attribution, runtime/readout distinction and the qualified Blank/Nanda connection remain; no unsupported robust-safety-distillation result is claimed.|
|C02 restored chapters04/05|Done. Both monitoring channels are explicitly fallible; emergent misalignment, subliminal learning, context dependence and training-ecosystem proposals remain properly distinguished.|
|C03 approved expansion / inherited own-work emphasis|Done. 59 slides, 49 core + 10 optional; pacing and substantive own-work material preserved.|

## Finding dispositions

| ID | Slide / page | Result |
|---|---|---|
|F01–F07|As previously recorded|Remain closed. No regression in the changed material.|
|F08|S68 / p50|Closed. Main says model/context dependence in tested settings; note no longer treats matched prompts or an identical base as universal prerequisites. Blank's cross-model statement is bounded, Cloud's exception retained.|
|F09|S29a / p38|Closed. “Readouts add coverage, not certainty” restores the projected white-box limitation; prevalence qualifier and paired-note explanation agree.|
|F10|S29b p39, S30a p40, S37 p53|Closed at all three requested locations. Live citations now clear the counter. The additional citation-only line breaks on S28/p37 and S21a/p17 are accepted; their wording is unchanged.|
|F11|S45 / p16|**Design rule; blocking.** Inherited live citation/counter collision, detailed below.|

### F11 — One neighbouring citation still overlaps the counter
**S45 / p16, “Reasoning Safety Has a Cost” · design rule · blocking [judgment]**

- **File:** `talks/krafton270108/krafton270108.html:670`.
- **Current:** the one-line citation beginning “Jeung et al., NeurIPS 2025” ends with “diagram by the speaker” underneath the live `16 / 59` counter. The same citation exists at baseline `c384163`; it was not altered in r3.
- **Precise proposed fix, subject to Albert's authorization:** insert a semantic line break after `§1, §4`, before `(baselines from Huang et al., 2025)`. Keep all citation words, the attribution and the current type size. No substantive slide/note change or shared-engine edit is needed.
- **Why it matters:** visible text overlap fails the live presentation check even though print is clean. This is the same class of issue as F10, found on a required neighbour check.
- **Verification:** ordinary keyboard navigation in the unmodified exact archive at1280×720, with shipped animations enabled. The collision remains after **seven seconds**, not merely during a fade: citation ends at x1231 while the counter begins at x1194, on intersecting vertical lines. Full-size screenshots confirm the visible overlap.
- **Check-method correction:** disabling all animations is not layout-neutral here. `reference/deck.css:282–296` centers citations with a horizontal transform; lines375–376 animate direct slide children with a retained transform. The disabled-animation probe in work-r3 therefore does not establish collision freedom in the shipped presentation. This is an explanation of the check discrepancy, not authorization to edit `reference/`.
- **Acceptance if authorized:** render p16 and neighbours through normal navigation with shipped animations enabled, wait for settling, and verify citation, counter and brand-footer clearance; also confirm print remains clean. Do not shrink type or remove the counter.

## Independent checks

- Exact archive `/tmp/krafton-ve-r3`; no working-tree review. Inspected live pages1,16–18,36–41,49–54,59 through normal keyboard navigation, with animations left enabled and2.2-second settling waits; p16 additionally rechecked after7seconds. Seven changed pages also checked in a96dpi print render.
- PDF59pages; main/notes59unique IDs in matching order. No missing images, KaTeX errors, orphan content or slide-boundary overflow. F11 is a text collision, not viewport overflow.
- Notes independently tested at an actual430px viewport: document width415; no article/table/pre/display overflow or KaTeX errors. The repeated `docW=1185 vw=1200` in work-r3 is not used as evidence of a430px test.
- Exact diff: seven main blocks and two note articles changed. Five main changes are only citation line breaks; only S29a and S68 change substantive text. Own-work content remains unchanged. No figures, CSS, engine, slide IDs, line counts or outline ranges changed.
- Deck lint passes. Root/leaf outline pointers remain valid. Whole-repo outline lint still has the unrelated missing local lec09 path and seven external warnings; no action requested here.
- Tracked requests, evidence, plan-v2 and review-r2 match the working-folder copies. No additional source claim requires a new evidence entry; F08 follows E15 and F09 follows E05/E11.

## Decision required

The three-round limit is reached. This file is a review record, **not another work order**. Albert may accept the known inherited limitation or authorize the bounded citation correction above. Until then, stop deck work and leave PR85 unmerged; approval has not been issued for this follow-up head.
