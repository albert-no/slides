# Review r1 — visual simplification

- Reviewed exact commit: **5c1508684c7532ba9384cbbf67b5de561507727d**; content commit92bb8df.
- Baseline:1df2cd9a3f42520ed8aa9a49cc49f8ccc20eb6af.
- Verdict: **revise**. Two local presentation/notes repairs, not another content redesign.
- Existing branch `2026-12-16-krafton270108-alignment`, PR85. Round2 is the final round for this medium job. No merge authorized.

## Outcome

Albert's requested pass is substantially complete. The introduction is genuinely more visual; the SafePath split and explicit model names work well; the new DPO recap leads cleanly into the relative-margin diagram. Both portrait requests are correct. The ending is now a brief high-level sequence, with the detailed sources and figures retained in notes. Keep this48-slide structure and the own-work emphasis.

Two things block approval: **the note introduction contains visible replacement-string debris**, and **S13/p28 still has a live citation/counter overlap**. Fix those locally. F03 is a nonblocking wording suggestion. No plan-v2 or new literature/build package is needed.

## Request coverage

| Comment | Status |
|---|---|
|C01 Contents removal|Done: no main S02 or orphan article/replacement agenda.|
|C02 intro through baseline p14|Done: diagrams/source plots replace prose; necessary keys and scope remain.|
|C03 overall reduction / details to notes|Substantively done. Paired48-article notes and all baseline image assets survive; visible notes corruption is F01.|
|C04 Wonje only on baseline p15|Done at new p14/S19, full ordered paper credit retained.|
|C05 split baseline p18 and define models|Done at p17/S21b1 and p18/S21b2. Both full checkpoint names and safety/retain assignments are correct.|
|C06 both portraits on baseline p25|Done at p25/S24a, joint-first labels and full credit retained.|
|C07 baseline p26 text reduction|Done: simple four-node API experiment flow with historical scope.|
|C08 DPO recap before baseline p27|Done: p27/S69 before p28/S13; distinct method and relative-margin explanations.|
|C09 brief high-level ending|Done: five evidence/connection pages after chapter04 divider, three implication pages after chapter05 divider, then closing/discussion. No detail appendix retained in main.|
|C10 apply then review more|Done: full review after implementation. Repair findings below before approval.|
|C11 title / abstract|Title unchanged; slides-review already supplied the channel abstract.|

## Findings

| ID | Slide / page | Type | Blocking | Issue / concrete fix |
|---|---|---|---|---|
|F01|Note intro; S13/p28 note|design rule|Yes|Visible malformed replacement text and an orphan script paragraph; repair exact note locations below.|
|F02|S13/p28|design rule|Yes|Citation ends underneath live counter; split the two source citations onto separate lines.|
|F03|S21b1/p17|preference|No|Make primer-only supervision explicitly conditional on harmful prompts; precise shorter wording below.|

### 1. F01 — Repair visible note corruption

- **Where:** `talks/krafton270108/krafton270108-note.html:27` (intro, before all slide articles) and `:453` (S13/p28 Script).
- **Current problem:** the Structure paragraph repeats “under under”; after its closing paragraph, raw `ldquo;`, `hellip;` and `rdquo;` fragments appear as three additional visible body text nodes. This is not just source formatting: normal browser text/render contains the fragments. S13's script begins `Point at the two panels…` without an opening paragraph tag but ends with a closing one.
- **Exact repair:** keep the Structure paragraph's meaningful description, but replace its tail beginning `live in the articles below, under under` through the final `1df2cd9).</p>` with one correctly closed sentence: `live in the articles below under “Detail: … (formerly slide N)” headings, where N is the page in the earlier 59-slide version (commit 1df2cd9).` Use valid HTML entity/text syntax once, with one paragraph close. Remove every stray duplicate fragment. At line453, restore the opening paragraph tag before `Point at the two panels`; keep the script text unchanged.
- **Why it matters:** the notes are the requested destination for removed slide detail and must be readable, not an integration-error dump.
- **Acceptance:** open the note intro and S13 at ordinary and actual430px viewports; no visible entity-name fragments/duplicated tail and no unintended direct text under body or S13's detail container. Keep all48 note IDs and migrated detail. Lint alone did not catch this.

### 2. F02 — Clear the live counter on the DPO-margin slide

- **Where:** `talks/krafton270108/krafton270108.html:1058`, S13/p28, “Preferences Are Relative”.
- **Current:** one citation line joins Rafailov and Yoon and ends `Schematic, not data.` under `28 / 48`.
- **Precise repair [judgment]:** dedicate one line to `Rafailov et al., NeurIPS 2023 (DPO).` and a second to `Yoon et al., NeurIPS 2026 — §6.1. Schematic, not data.` Equivalent local placement is acceptable if it preserves source/schematic attribution and type size. No content-figure, reference/ engine or counter change.
- **Why it matters:** live presentation is not the print render. At1280×720 with normal keyboard navigation and shipped animations enabled, the citation spans x640–1200.7, y683.7–702; the counter begins x1193.9, y686. The final word visibly touches/overlaps the counter. The worker's reported all-slide no-collision result does not match this exact commit in the review environment.
- **Acceptance:** check p27–29 through normal live navigation with animations enabled and settled; verify text-level citation/counter/footer clearance, then print. Do not disable animations or shrink type to pass. S45/p15's earlier collision is fixed and must remain fixed.
- **False-positive caution:** S28/p38's two-line citation bounding rectangle intersects the counter rectangle, but its actual text does not: the long first line is above the counter and the short second line clears it. That page is accepted; do not re-layout it based solely on the enclosing box.

### 3. F03 — Optional primer-supervision wording

- **Where:** `talks/krafton270108/krafton270108.html:845`, S21b1/p17; paired note reading/script at `krafton270108-note.html:272–275`.
- **Current → preferred [judgment]:** `Read (a) → (c) · only the primer is trained · schematic, not data` → `Harmful prompts: primer-only loss · schematic, not data`.
- **Why:** the figure already marks harmful prompts, so the current reading is defensible and not a blocker. The shorter explicit scope nevertheless avoids sounding as if the R-8B Reasoning Retain traces receive no supervision; §3 distinguishes those two data partitions. It also removes a reading instruction Albert can say aloud.
- **If adopted:** match the reading note, keeping the benign full-trace explanation on S21b2 and the existing collator uncertainty in S21a. Source: E07/E18. Do not revise the canonical figure.

## Evidence and integrity checks

- SafePath proceedings §3/§4/App.B.1 independently rechecked: model aliases, safety-only versus mixed training, and full benign-retain supervision agree. Source figure on p17 is a schematic; recurrence evidence remains explicitly observational on p22. R-8B residual PAIR value, reasoning loss and training-cost versus inference-latency distinctions are preserved.
- DPO recap/relative-margin notes checked against the original NeurIPS2023 PDF §4/Eq.(7), plus accepted benign-DPO paper §6.1 and App.C. The diagram is illustrative, not new data; the per-pair objective and fixed-reference interpretation are correct. E17 now supplies the full primary PDF locator, beyond the earlier abstract pointer.
- Historical API scope, separate open-weight and overrefusal-repair experiments, limited utility evidence and nonzero detector result remain clear. The new two-extreme margin diagram improves on the old depiction that moved both answers at once.
- Ending retains: observed actions versus motive; imperfect CoT and activation monitoring; emergent misalignment versus refusal weakening; code-preference versus harmful-trait transfer distinction in notes; trait-vector learning versus unproven robust safety transfer; essay/opinion/proposal versus measured result.
- No figure assets or source data were modified. All baseline main/note image sources remain embedded in one of the resulting files. All12 retired tail articles have the planned surviving-article destinations and source exhibits. Existing unresolved loss-mask and context-dependence limitations survive.

## Independent verification

- Exact archive `/tmp/krafton-vs-r1`; no working-tree review. Inspected all48 live pages in six contact sheets and full-size figures/changed teaching slides. Normal Home/ArrowRight navigation,1280×720, shipped animations enabled,2.2sec settle per page. No off-slide leaf overflow or image/math errors. Only actual text/counter collision is F02; S28 enclosing-box false positive rejected visually.
- Printed48-page PDF,960×540pt pages; inspected the new recap/relative-margin print pages independently. Print does not reveal F02 because the counter is hidden. No PDF sent to Albert.
- Notes at actual430px: document width415,48 ordered IDs identical to main, no article/table/pre/display-math horizontal overflow, no missing images or KaTeX errors. DOM/text inspection confirms F01 despite width/lint checks passing.
- Deck and note lint pass. Root and target leaf outline checks pass. Full-repo outline lint still reports the unrelated missing absolute `/workspace/agent/lec09/r4/build_deck.py` pointer plus7 warnings; no unrelated repair requested. Work-r2 should report this actual environment distinction rather than claim universally clean full-repo output.
- Existing title unchanged. Portraits verified visually. Main/note slide mapping,48 total /42 core+6 optional, chapter ordering and M1/M2 removal independence agree. Dense-warning pages are readable diagrams, not a reason to reinstate detail or split the shortened tail again.
- Frozen requests/evidence/plan-v1 copies match the announced files at reviewed head. Old vector/ecosystem r3 archival record is present. No changes to reference/, shared scripts or figure files.

## Round2 boundary

Repair F01–F02; F03 is slides' call. Keep the48-slide argument, all source detail in notes, and the approved-in-this-pass visual simplifications. Refresh outline line references if repairs move them. Report each finding's disposition and exact checks in work-r2. Review will cover changed locations and neighbours only, not reopen the accepted whole deck. Round2 is the limit; unresolved blockers then go to Albert rather than an automatic third round.
