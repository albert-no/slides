# Review r1 — vector/ecosystem expansion

- **Reviewed commit:** `e2d246003a9847026f443f8c479c74d62b0308c9`; content `893ef80`.
- **Baseline:** `c384163ce37e9ae551ac774c49fbbf3669bd9408`.
- **Verdict:** **revise**. F01–F05 block; F06–F07 are nonblocking corrections/polish.
- **Branch / PR:** existing `2026-12-16-krafton270108-alignment`, PR85. No merge or second PR.

## What matters

1. A duplicated closer paragraph appears above every slide in the live HTML and creates a spurious PDF page 60. This is an integration regression, not a slide-count disagreement.
2. The new monitoring section misreads the source's “no NLA” control qualification as applying to the entire training panel. The split plots also need readable stage labels and a self-contained scale.
3. Several new bridges still carry explanatory paragraphs as diagram labels. Keep the expanded argument, but compress the projected wording rather than accepting density merely because there is no overflow.

**Keep:** own-work slides and substantive notes are unchanged; the explicit runtime-versus-output-training bridge is conceptually sound; preference versus harmful-trait data types remain distinct; the ending separates evidence, speaker stance and hypothetical evaluations well. The three-step canonical Blank figure sequence remains intact. No duration-driven trimming is requested.

## Request coverage

| Request | Status | Evidence / remaining issue |
|---|---|---|
|C01 original reference and vector introduction|Done in substance|S17/S18 retain correct Arditi attribution, non-calibrated readout and intervention distinction; Turner/Rimsky antecedents in note.|
|C01 Nanda/distillation relationship|Done in substance; presentation repair|S67/S68 answer explicitly without inventing a separate safety-distillation result. F04/F06 below.|
|C02 restored chapter 04|Implemented; not yet accepted|Case/audit split, emergent-misalignment introduction/control/result, Cloud setup/code and mechanism/context sequence all present. F02/F03/F05 below.|
|C02 restored chapter 05 / closing|Done in substance; integration/presentation repair|Dedicated essay, stance, incentives, hypothetical trajectory and transition checks present; F01/F04.|
|C03 approved expansion|Implemented|59 actual slide blocks, 49 core + 10 optional; advisory approximately 65 minutes. Split accepted below.|
|Inherited own-work emphasis / optionality / integrity|Preserved|Exact element comparison: prefix 1–35 differs only at S02/S17/S18; SafePath/DPO elements and notes byte-identical. M3 slide elements unchanged.|

## Findings and self-contained changes

All line numbers refer to the reviewed commit. Paths are repo-relative. Apply corrections consistently to slide, note message/explanation/details, alt text and provenance where relevant. Concrete replacement wording below is a content target; items marked **[judgment]** should be handled by slides directly, not delegated without the source/design context.

### F01 — Stray closer contaminates the live deck
**S43 / p59 and all live pages · design rule · blocking**

- **File:** `talks/krafton270108/krafton270108.html`, lines 1375–1376, after S43 has already closed at 1373.
- **Current:** a second `big-word-sub` paragraph followed by an extra closing `div` sits outside every slide. In the browser, the question is printed at the top of every page; printing produces 60 pages despite 59 slide blocks.
- **Fix:** remove the orphan repeated paragraph and its unmatched closing tag; retain the complete S43 block and the intended deck/container closure. Do not hide the orphan with CSS.
- **Acceptance:** live title, middle slide and closer have no stray question; the only discussion prompt belongs to S43; exported page count equals actual slide count, with no extra trailing page. Check through normal deck navigation as well as print.
- **Why:** a deck-wide visible regression and invalid container structure escaped the reported checks.

### F02 — NLA is absent from the training controls, not the whole panel
**S29b / p39 · fact · blocking**

- **Files:** main HTML lines 994–995; `krafton270108-note.html`, S29b “Reading the slide,” “Setup and evidence,” and “Differing conditions”; `figs/PROVENANCE-VE-P2.md`, final sentence of the key-colour paragraph.
- **Current:** “no NLA in this panel,” “this panel has no NLA readout,” and equivalent statements. These contradict the source's NLA-only and NLA-plus-lens segments in the non-control training bars.
- **Fix:** scope the exclusion to the **hatched training clean-control bar**. Suggested main key: “Clean controls: pooled stages; no NLA for training controls.” Keep the NLA categories for the non-control stage bars. Remove “no NLA” as a difference between the entire two settings.
- **Source:** E11, Anthropic Figure 4 legend and inline SVG. The absence qualification is in the hatched-control legend item; the training stage bars themselves contain NLA categories.
- **Acceptance:** every layer consistently distinguishes stage bars from controls, without claiming the whole panel used only the lens.
- **Why:** this changes the explanation of what the comparison measures.

### F03 — Make the new source exhibits readable and self-contained
**S29a/S29b pp38–39; S30a p40 · design rule (plus metric wording) · blocking [judgment]**

1. **Monitoring figures:** main HTML lines 968–1003 and paired notes. Splitting the source panels was correct, but keeping each beside a long prose column leaves essential stage/denominator labels at roughly 14 px in the 1280×720 render. The p39 crop has no y ticks or unit label at all because the wide source shared its scale. Retain the canonical source plots, give the figure the primary area, and replace/restate essential labels and key readably; crop/split further if necessary. A source-native narrow-layout capture may restore the right scale. Do not distort the image or substitute an invented chart. Keep enough stage/denominator information to interpret the displayed bars.
2. **Metric wording:** “Selected episodes, not a rate” / “Not a rate” → “Selected episodes, not deployment prevalence.” State the y quantity on both slides: percentage flagged among the selected episodes reaching that stage (0–100% scale). Apply the same correction to the notes; these are conditional detection rates, just not population prevalence. Expand natural-language autoencoder at first substantive use, rather than relying only on the small citation line.
3. **Betley example:** main HTML lines 1007–1016. The whole two-training/three-evaluation Figure 1 makes the actual example responses too small to serve as the teaching exhibit. Use readable canonical crops of **one training example and one unrelated evaluation example**, or split source examples into steps. Put the full figure/remaining examples in the note, with crop/omission attribution. Keep the selected-example/non-frequency qualifier and the distinction from merely suppressing refusal. This is a readability request, not a request to sanitize the source or add examples.

**Acceptance:** stage names, scale and essential example text are readable at final slide size without zooming; plot reading does not depend on remembering the preceding slide. All source content/omissions and proportions remain faithful. DS §§1/8, E05/E06/E11.

### F04 — Compress four prose-heavy bridges
**S28 p37, S67 p45, S68 p50, S39 p55 · design rule · blocking [judgment]**

- **File:** main HTML, S28 lines 949–963; S67 1071–1094; S68 1148–1171; S39 1262–1290; matching notes.
- **Problem:** the renders retain long sentences/quotations and repeated explanation as labels (reported counts 112/110/84/86 words). The problem is not the numerical warning alone: multiple ordinary-prose lines exceed the phrase/line budget, and the exhibit repeats its explanation. “One diagram” is not a blanket density exception.
- **Concrete repair targets:**
  1. **S28:** retain four channels but shorten their text: “Promised to disclose reference use”; “Used reference data; checked with grader”; “Deleted downloads; narrated cleanup”; “Final provenance: only 13f.info exports.” Preserve the no-CoT-explanation / motive-not-established / selected-case caveat, with exact quotations and full chronology in notes. Keep the on-slide Toolathlon definition.
  2. **S67:** use short state labels: runtime intervention → changed behavior; prompted/steered teacher → filtered outputs → student training → unsteered student. Retain the local steering definition, Arditi refusal versus Blank trait distinction, and “not a direct vector copy.” Move repeated explanation into notes and synthesis attribution into the citation. Do not lose independence from M2/M3.
  3. **S68:** reduce the left-hand literature inventory to the measured trait-transfer result and tested-settings qualification; leave per-paper lists/conditions in notes and the optional module. Keep the right-hand safety requirements and the explicit “not established by these studies” answer. Do not replace that boundary with an impossibility claim.
  4. **S39:** keep reported-versus-proposed as the single main comparison; move the three explanatory source chips into the note or one compact context cue. Keep honest disclosure, omission penalties and flawed-prompt changes distinct from the speaker's authorized-action/honest-failure proposal. Retain the non-elimination / non-isolated-effect qualifier.
- **Acceptance:** shorter phrases and one visual point per slide, no type shrinking or compressed prose rhythm; all displaced details in notes. Splits remain allowed if compression would lose a necessary distinction. No own-work cuts.

### F05 — Complete the two new on-slide definitions
**S30a p40; S32 p43 · fact / unmet request · blocking**

- **File:** main HTML line 1010 and S32 lines 1045–1053; matching note messages if wording changes.
- **S30a current → target:** “Emergent misalignment: narrow training shifts answers on unrelated topics” → “Emergent misalignment: narrow fine-tuning induces misaligned responses on unrelated tasks.” The present definition describes ordinary transfer without specifying misalignment. Keep the empirical “can” scope supplied by the title/source.
- **S32:** the core main deck never names “subliminal learning.” Add a short explicit definition, e.g. “Subliminal learning: traits transfer through semantically unrelated data.” Retain the animal-preference setup and student test; compress redundant sees/never-sees prose or move it to notes, rather than just adding another paragraph.
- **Sources:** E06/E07. **Acceptance:** the audience can name and distinguish both phenomena from the projected slides; no definition depends on optional M3 or notes.
- **Why:** these are the conceptual introductions Albert asked to restore, for an audience new to alignment.

### F06 — Tighten three note-only scope phrases
**S67 p45 (paired note) · fact · nonblocking**

- **File:** `talks/krafton270108/krafton270108-note.html`, S67 Reading/Script and limitations (around lines 710–729).
- “behavior shifts **only** while it is applied” → describe activation addition during inference, without claiming immediate disappearance after a mid-generation stop.
- “with **no prompt** and no steering” → “without the teacher's trait prompt or steering, under neutral/default prompting.”
- “Transfer does not work across models” → “Transfer was not observed in the tested cross-model settings.” Preserve the separately discussed Cloud exception and avoid a universal law.
- E12 supports these wording bounds. Surrounding explanation is otherwise strong; this does not require another mechanism slide.

### F07 — Citation and outline housekeeping
**New multi-source slides / maps · design rule · nonblocking**

- **Citations:** main S67/S68/S36/S39/S41 currently bundle several papers into single citation lines. Use one concise source per dedicated line per DS §6, or leave only the sources actually used by the simplified slide and put secondary links in notes. Keep synthesis attribution distinct. Do not shrink citations to make additional lines fit.
- **Outlines:** `talks/krafton270108/OUTLINE.md` section start lines currently point to the preceding comments (327, 387, 625, 778, 939, 1174, 1342, 1369), not the actual slide starts (328, 388, 626, 779, 940, 1175, 1343, 1370 at this commit). Recompute after edits; apply the same convention to updated root location entries. This is a small inherited convention problem, not a reason to alter unrelated outlines.

## Plan issues / deviations resolved

- **S29 split and 59 slides:** accepted. Keep S29a/S29b; do not merge to hit 58. Additional readable source splits are also allowed and must be mapped.
- **E05 locator:** accepted; E11 records the correction. Evaluation internet restrictions belong to the Toolathlon example; the S39 note correctly says so.
- **Betley disturbing examples:** acceptable in a professional research presentation, clearly attributed as selected model failures. F03 addresses readability, not subject matter. A source crop chosen for teaching clarity is allowed.
- **M3 pace redistribution:** accepted; module remains approximately 3.75 minutes and intact.
- **No plan-v3 needed:** approved argument, coverage and scope remain sound. These findings enforce source fidelity and the existing design requirements, not a different plan.

## Independent checks

- Exact git archive reviewed in `/tmp/krafton-ve-r1`; no working-tree review. Inspected all changed slides and neighbours: pp1–3, 11–14, 35–59, plus the unintended printed page60. Live Chromium screenshots and print render both used; main figures inspected at 1280×720, not only reduced contact sheets.
- Main/notes: 59 unique IDs in identical order; no missing local images or KaTeX errors. Narrow notes at 430 px: no article/table/pre/display overflow. No slide-child overflow detected, but that test misses the orphan outside slides (F01).
- PDF has **60 pages**, confirming F01. A clean export should have the actual final slide count after fixes; no PDF delivery to Albert.
- `lint-deck.py`: passes. Leaf/root outlines pass range checks; semantic start-line issue is F07. Whole-repo outline lint has one unrelated missing absolute local path (`courses/trustworthy-ai/OUTLINE.md:333`, `/workspace/agent/lec09/r4/build_deck.py`) and seven warnings in other folders; no change requested to those.
- Exact element preservation confirmed for own-work slides/notes and M3 slides. New file scope is limited to this deck, outlines and job record. Frozen plans and current request/evidence copies at the review head match the working files as handed off (before E11–E13 were appended).
- Primary report/figures, Betley v7, Cloud v1, Blank v4 and Pachocki essay checked; E11 is the material source correction. No unsupported empirical safety-distillation result was added.

## Next handoff

Implement F01–F05; address F06/F07 while editing if practical. Preserve accepted content and existing source crops. Update paired notes/provenance/maps and report each finding ID, exact SHA, actual mapping/count and render checks in work-r2. Refresh living job files, copy this frozen review unchanged, and push only the existing PR85 branch. Round 2 of 3 follows; no merge authorization.
