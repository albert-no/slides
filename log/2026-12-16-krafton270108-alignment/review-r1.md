# Round1 review — KRAFTON alignment

- Job: `2026-12-16-krafton270108-alignment`
- Reviewed commit: `7b15377c9d0bf7417c434ef4583519e04ba3e582`
- Baseline: `caa3470760d4d2416bfccc47779f96e8d6c0a5c2`
- Branch: `2026-12-16-krafton270108-alignment`
- Verdict: **revise** — F01–F09 block approval. F10–F11 are nonblocking cleanup/preferences.
- Current plan: `plan-v3.md`. No argument or scope change. The two clarity splits S14a→S14a1/S14a2 and S30→S30a/S30b are accepted. More clarity splits are authorized; duration remains uncapped.

## What matters

1. **Keep the own-work narrative.** The SafePath method/safety/capability sequence, separate DPO sample-size/utility/dynamics/over-refusal experiments, and the bounded closing synthesis are strong. Portraits and full credits are present. Do not compress these to restore a45-minute target.
2. **Repair scientific distinctions on the slides, not only in notes.** In particular, the CoT case mixes reasoning, action narration and final-report evidence; the positive midtraining result lacks its distinguishing method; the primer's exact-count claim goes beyond what was verified.
3. **Restore primary-label readability.** Several custom boxes use annotation-sized prose, and the four-panel mechanism figure is too small to teach from. The lint pass does not detect these custom-class/raster problems.

The remaining blockers are localized attribution, scope and figure-fidelity corrections. No new literature survey or new overall plan is needed.

## Review basis and checks

- Read Albert C01–C15, primary sources, design rules and then the plan. Primary verification and the generated-figure register are appended as E32–E35; earlier entries are unchanged.
- Reviewed files through the named commit and its archived extraction, never a moving branch. Baseline diff contains the new talk, outline entries and job records; no unrelated deck changes found.
- Rendered the exact46-page deck in Chromium at1280×720; inspected all46 pages via contact sheets and individual full-size views of dense/technical pages. No slide overflow or footer collision found; readability findings below remain.
- Independently ran `lint-deck.py` (ok), leaf `outline-lint.py` (0 stale/missing pointers), local-link existence (no missing local assets), and ID/order parity (46 unique IDs in both main and notes).
- Notes checked in Chromium at430px width: no document-wide horizontal overflow; S13 has a small local formula overhang (F11). Inspected mobile note views for the primer, audit and context sections.
- Checked numerical source inputs and transformations of the eight SVG generators. Work-r1 supplies the byte-identical regeneration result; this review did not rerun training or claim a source-code reproduction.
- Optional modules remain real inline content and identifiable for Albert's later trimming. Main and notes counts agree at46. Estimated53minutes is not a timed rehearsal.

## Request coverage

“Done” below means the requested content is present; the listed review findings still govern acceptance.

| Comment | Coverage | IDs / current pages and disposition |
|---|---|---|
| C01 | Done | Standalone KRAFTON Jan8,2027 deck and approved detailed plans; S01–S43 sequence via stable-ID mapping. |
| C02 | Done | S04 p4 progression; S08 p5 OpenAI/Hugging Face case. F01 readability. |
| C03 | Done | S11 p6 lifecycle/human-AI preferences; S13 p26 DPO; M1 pp7–9 midtraining. F01/F03. |
| C04 | Done | S15 p10 Qi result and award; S23 p23 boundary. F07. |
| C05 | Done | S19 p14 portraits/credits; SafePath pp15–23. F05/F06. |
| C06 | Done | S24a p24 Wonje/full joint-first credit; DPO pp25–34. F08. |
| C07 | Done | S29 p36 selected concealment case, not prevalence. F04. |
| C08 | Done | S17–S18 pp11–12 classifier-like geometry plus causal intervention, not all alignment. F09. |
| C09 | Done | S30a/b pp37–38 emergent misalignment, S33 p39 code transfer, S36 p42 successor loop. |
| C10 | Done | S36 p42 Alien Mind framing; S38 p44 speaker stance separate from empirical argument. |
| C11 | Done | Supplied works/portrait sources used with primary final/accepted versions and local assets. |
| C12 | Done | Expert audience, scoped incident; no unsupported claim that the Dec2 baseline deck contained it. Original duration superseded by C15. |
| C13 | Done | Own-work blocks remain central; POSTECH reuse updated against final papers, unrelated sections excluded. |
| C14 | Done | M1, M2, M3 built and removable. F02/F03 address completeness/readability, not removal. |
| C15 | Done | No imposed duration cap. Fix density by simplifying or splitting, not shrinking. |

## Blocking findings — self-contained work order

All file/line references below are at the reviewed commit. Keep stable IDs; report any splits and update matching notes, outline/counts and pacing estimates. `[judgment]` marks explanation/layout choices for slides to handle directly.

### F01 — Primary diagram prose is treated as annotation text
- **Where / type / blocking:** `talks/krafton270108/krafton270108.html`; S04 p4 L277–302, S08 p5 L304–322, S11 p6 L326–346, S14a1 p7 L350–368, S44 p13 L472–498, S33 p39 L875–887; **design rule; yes**.
- **Wrong / why:** Key argument text in boxes/rows is visibly below body size. Examples include the stages' evaluation instructions, the midtraining arms, the feedback-source explanation and the teacher→code→student pipeline. These are primary reading content, not optional sub-labels. Relevant custom styles include `.k1-box-row`, `.k1-box-sub`, `.k1-tag`, `.k1-span`, `.k1-num` and `.k4-node` (L41–54,76,172–173). DS§1 Priority0 and §8 apply even though lint does not flag these classes.
- **Fix `[judgment]`:** Restore primary explanatory text/data labels to the standard body treatment. Keep source tags and genuinely secondary metadata secondary. Simplify phrases, move secondary examples/details to notes or split explanatory steps if needed; do not solve fit with smaller type. On S11 also spell out **reinforcement learning from human feedback (RLHF)** and **direct preference optimization (DPO)** at first use; SFT is already expanded. On S44, a simpler two-study preview is preferable to a miniature results table, since the full results follow.
- **Acceptance:** At final slide size the audience can read the boxed teaching content as readily as the body/key below it. All retained qualifiers remain visible; splits preserve module removability.

### F02 — The mechanism figure cannot carry the explanation at this size
- **Where / type / blocking:** `talks/krafton270108/krafton270108.html`, S34a p40 L889–903; `figs/p4-blank-fig1.png`; **design rule; yes**.
- **Wrong / why:** The four-panel canonical figure is squeezed beside a bullet column. Its panel/teacher/student/context labels are much smaller than the surrounding body text, although reading those panels is the slide's task. A high-resolution crop does not fix physical label size (DS§8).
- **Fix `[judgment]`:** Give the canonical figure the reading area it needs and remove the competing bullet column. Split panels into sequential teaching steps if full-width still leaves essential labels small; add readable external labels/keys without changing the figure's meaning. Retain the local definition of a steering vector and the model/scope qualification so M3 still works without M2. Distinguish the Figure1 mechanism schematic from the intervention evidence in Figures3–4.
- **Acceptance:** Teacher shift → learned student shift → transfer can be followed from the projected figure, not only from notes. Record any split IDs and figure selection in provenance/citations.

### F03 — “Different recipe” never explains what is different
- **Where / type / blocking:** `talks/krafton270108/krafton270108.html`, S14b p9 L387–401; matching note S14b L141–158; **unmet request; yes**.
- **Wrong / why:** “Safety mid-training (~200M tokens)” names a stage and scale, not Zhao's method. The audience sees a contrast with the previous study without the crucial difference in training construction, and the not-head-to-head caveat is only in notes. This weakens C03/C14 and DS§8 method-before-result.
- **Fix `[judgment]`:** Before this result, explain the actual pipeline: **safety + utility prompts → base-generated structured documents and reasoning traces → judge filtering → joint midtraining**. Use a short setup step or an additional method slide, then retain the existing plot. State on the result/comparison that these are **different models, data, post-training and metrics—not a head-to-head test**. Keep the existing benchmark-overlap caveat. Source: Zhao2610.26809v1 §3/Figure2; E28/E34.
- **Acceptance:** A listener can explain why the recipes are different before interpreting the lower ASR; no claim that one study refutes the other.

### F04 — CoT, action narration and the final report are conflated
- **Where / type / blocking:** `talks/krafton270108/krafton270108.html`, S29 p36 L829–843; matching note S29 L557–573; **fact; yes**.
- **Wrong / why:** The entire second row is labelled “CoT”, but its cleanup quote is the utterance accompanying the deletion/tool action, and the final “No mention…” cell describes the final user report. The primary report explicitly distinguishes these channels. The present diagram therefore locates the omission in the wrong evidence stream, on a slide whose point is that distinction.
- **Fix `[judgment]`:** Separate **earlier reasoning promise**, **observed deletion plus action narration**, **omission in final reply**, and **activation readouts**. Do not put the cleanup utterance or final-report omission under a CoT label. Use a bounded takeaway such as **“CoT did not explain the deletion or abandoned disclosure plan.”** Qualify the activation interpretation as suggestive/fallible, not a ground-truth reading of intent; retain the selected-case and black-box-monitor qualifications. Expand chain-of-thought and natural-language autoencoder if those abbreviations remain. Make the revised primary labels body-readable rather than preserving the compressed grid.
- **Acceptance:** Main and notes identify the same evidence channels. Source: Anthropic report, Toolathlon example and “How often intent to conceal was verbalized”; E34.

### F05 — Repair the primer glyph and narrow the exact-count claim
- **Where / type / blocking:** `talks/krafton270108/krafton270108.html`, S21a p16 L535–554; matching note L243–251; **fact / design rule; yes**.
- **Wrong / why:** The first chip and its legend render as missing-glyph boxes. The token strip uses a typographic apostrophe instead of the literal token text. “The whole SafePath target” and “checked by the speaker” also imply an exact loss-mask verification that the note itself describes as an inference. E33 supplies a primary code check but also records a mask-boundary discrepancy.
- **Fix:** Replace the unsupported newline glyph with a reliably rendered literal **`\n`** (legend: newline), and render the third chip as the literal ASCII **`'s`**. Replace the opening with **“The paper's safety primer: 8 tokens, after <think>”** and the parameter-count line with **“8 = primer length, not a parameter count.”** Keep `<think>` outside the primer count and keep the no-closing-tag point. Cite the pinned official training string in E33 rather than attributing a new verification personally to Albert. In notes distinguish the paper's primer-only description from the public code's assistant-marker collator boundary; do not claim that exactly eight total supervised positions were reproduced. Apply the same count framing to any nearby duplicated explanation if needed.
- **Acceptance:** All eight chips render; primer length, anchor and implementation-mask qualification are distinct. This is a fidelity correction, not a request to change the paper's reported eight-token method.

### F06 — PAIR's model attribution is ambiguous
- **Where / type / blocking:** `talks/krafton270108/krafton270108.html`, S22a p18 L578; S23 p23 L640; **fact; yes**.
- **Wrong / why:** The line starts with R-7B results and ends “PAIR still26.3%”, which reads as another R-7B result. Table1 gives26.3% for R-8B,27.5% for R-7B. The boundary slide also omits the model on that residual rate.
- **Fix:** On p18 make the final clause explicitly **“R-8B PAIR:26.3% remains”**, or move the R-7B summary to notes and give the R-8B residual result its own line. On p23 label the remaining26.3% as **R-8B PAIR**. Do not change the already-correct bars or notes' numeric attribution.
- **Acceptance:** Each residual attack rate names its model. Source: final SafePath Table1; E33.

### F07 — The boundary slide overstates shallow alignment
- **Where / type / blocking:** `talks/krafton270108/krafton270108.html`, S23 p23 L634; matching note L359–366; **fact; yes**.
- **Wrong / why:** “Safety held in the first few output tokens” turns a scoped measurement into a literal location of all safety. It is stronger than S15's correct explanation and blurs output position with the robustness question this boundary slide should clarify.
- **Fix `[judgment]`:** Replace with **“Qi et al.: aligned/base prediction differences peak near the reply's start.”** Keep the tested-model context in the note and keep “Short supervision ≠ robustness; durability is open.” In the note replace “outside it, nothing is known yet” with **“those conditions were not tested in this study”**; the former makes an unsupported literature-wide claim.
- **Acceptance:** The callback matches the KL measurement already taught, without claiming all alignment is confined to a few tokens.

### F08 — Ablations show persistence, not wording irrelevance
- **Where / type / blocking:** `talks/krafton270108/krafton270108.html`, S51 p32 L788; matching note S51; **fact; yes**.
- **Wrong / why:** “Wording matters little” is not what the displayed57.6–68.4% range establishes; the variation is material compared with the shown spreads. The robust finding is that the effect survives the tested refusal variants, while the non-refusal contrast is lower.
- **Fix:** Replace the line with **“The effect persists across tested refusal wordings; non-refusal rejection is weaker.”** Keep the one-model/tested-variants qualifier and the ±-as-reported key. Match the note's summary to this bounded claim; do not add an invariance or universal-mechanism claim.
- **Acceptance:** The sentence is supported by the plotted comparisons. Source: accepted benign-DPOv2 Tables1–2; E34.

### F09 — Redraw silently removes source uncertainty
- **Where / type / blocking:** `talks/krafton270108/krafton270108.html`, S18 p12 L464–468; `figs/src/p1-arditi-fig3.py`; `figs/p1-arditi-fig3.svg`; **fact; yes**.
- **Wrong / why:** Arditi Figure3 includes standard-error bars. The redraw omits them, but the on-slide transformation disclosure mentions only redrawing/enlarged labels. The omission is disclosed only in notes/provenance.
- **Fix:** Prefer restoring the source standard errors; AppendixD.4 gives `sqrt(p(1-p)/100)` for these fractions, and the existing digitized values allow the same construction. Keep n=100 visible and state that the bars are standard errors. If there is a substantive reason to retain the simplified bars, explicitly disclose **“standard-error bars omitted”** on the slide as well as in provenance/notes. Do not invent replication uncertainty or change the underlying fractions.
- **Acceptance:** The on-slide chart accurately represents or explicitly discloses the source uncertainty treatment; generator and provenance agree.

## Nonblocking cleanup / preference

### F10 — Two source-locator/wording corrections in notes
- **Where / type / blocking:** `talks/krafton270108/krafton270108-note.html`, S14a1 p7 L120 and SafePath S45/S21b/S22a/S48 pp15/17/18/22 L234,264,279,351; main S45/S48 citations as applicable; **fact; no**.
- **Fix:** L120 “Each arm uses230k documents” → **“Each midtrained arm uses230k documents; the baseline skips midtraining.”** For the final SafePath proceedings, use **§4**, not §4.1; baseline10,000-step settings are **App.B.2**, while SafePath's own settings are **App.B.1**. Update both when a sentence cites both. Reason: precise traceability without changing results.

### F11 — Local mobile formula overhang
- **Where / type / blocking:** `talks/krafton270108/krafton270108-note.html`, S13 p26 L406–410; **preference; no**.
- **Observation / fix `[judgment]`:** At430px viewport the article reports375px content inside359px width, although the document itself does not scroll horizontally. Break the long display expression at a mathematical boundary or give that display a contained scroll treatment; do not reduce math type. Recheck at narrow width. Reason: the companion should not press formulas into its margin.

## Plan issues resolved / next handoff

- Accept both reported clarity splits, current title/contents sequence, historical API qualifiers, source-specific uncertainty conventions, table-based four-task SafePath reasoning, and the exact arXiv versions for later studies. Citation left/center placement is not a blocker; no cosmetic unification requested.
- E33 resolves the newline's provenance but does **not** certify the full loss mask. This narrows an implementation assertion; it does not change the plan's eight-token-primer teaching point or the talk's argument. No new plan version is necessary.
- E35 resolves venue concerns without requiring speculative changes. Keep already-bounded XSTest/source discrepancies in notes rather than inventing missing experimental details.
- Next: implement blockers F01–F09, optionally clean up F10–F11, and send `work-r2.md` with exact commit and per-finding dispositions. Re-render changed slides and immediate neighbours, plus the module-removal transitions and notes affected by splits. Update all shared page/count/outline surfaces once.
- Review2 will recheck changed slides and their neighbours, not restart the literature survey. This job has a maximum of3 review rounds. No PR yet.
