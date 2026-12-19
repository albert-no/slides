# Round2 review — KRAFTON alignment

- Job: `2026-12-16-krafton270108-alignment`
- Reviewed commit: `a44a99ddfcfea513b04dc8c92ee752d3a8c420ad` (content commit `e677fc3`)
- Previous review: `7b15377c9d0bf7417c434ef4583519e04ba3e582`
- Baseline: `caa3470760d4d2416bfccc47779f96e8d6c0a5c2`
- Branch: `2026-12-16-krafton270108-alignment`
- Verdict: **revise — F02 is the sole remaining blocker.** F01 and F03–F11 are closed. New F12 is nonblocking metadata cleanup.
- Plan: `plan-v3.md` remains executable. Accept new S53 and the 47-slide mapping; no duration cap. Round3 is the final allowed review round.

## What matters

1. **The substantive repairs are good.** The midtraining method now precedes its result, the CoT evidence channels are separated, and the primer/model/wording claims are appropriately bounded. The enlarged primary labels materially improve the opening and transfer pipeline. Preserve these changes and the own-work emphasis.
2. **Finish the mechanism figure using source panels, not a replacement drawing.** S34a is now readable, but its new SVG replaces an identifiable canonical paper figure, contrary to DS§8 and the explicit F02 fix. A disclosed redraw does not resolve that source-selection rule. Split/crop the source figure into readable teaching steps; do not return to the cramped round1 layout.

No new literature survey, argument change, or general polish pass is requested.

## Review basis and checks

- Rechecked Albert C01–C15, the changed source claims, design rules and the existing plan. Reviewed the exact commit and its archive; compared with the exact round1 commit, not a working tree.
- New source checks: Zhao2610.26809v1 §3.2 supports the Qwen3-32B judge and filtering step; Blank2606.00995v4 §§3.2–3.3 supports the newly added intervention summary, with different student-inference and teacher-data-generation interventions. E36 records those distinctions and the changed figure generators.
- Rendered all47 pages in Chromium at1280×720; inspected changed slides and neighbours, including pp3–20,22–28,32–34,36–44. No overflow, overlap or new broken glyph found in these inspected pages. S34a's improved readability is acknowledged; its remaining issue is figure-source compliance.
- Independent lint: clean. Leaf outline pointer check:0 stale pointers. Main/notes:47 unique IDs, same order; local assets resolve. Notes at430px: no overflowing displays/tables/pre blocks; F11's local formula overhang is resolved.
- Independently regenerated the changed Arditi SVG and new Blank SVG byte-identically. Verified unchanged copying of frozen review-r1 and the E01–E35 record into the tracked job folder.
- Optional-module transitions remain intelligible without M1/M2/M3. Current core39 pages and approximately44-minute estimate are unchanged; full deck approximately54 minutes is an estimate, not a cap or rehearsal result.

## Request coverage

“Done” means the requested content is present; F02 still governs approval.

| Comment | Coverage | Current slide IDs / pages |
|---|---|---|
| C01 | Done | Standalone KRAFTON deck and approved detailed plan;47-slide build. |
| C02 | Done | S04 p4 progression; S08 p5 scoped OpenAI/Hugging Face incident. |
| C03 | Done | S11 p6 lifecycle; M1 pp7–10, including new method S53; S13 p27 DPO. |
| C04 | Done | S15 p11 shallow alignment/award; S23 p24 bounded callback. |
| C05 | Done | SafePath pp15–24, portraits/full credit, method, safety/capability and limitations. |
| C06 | Done | Benign DPO pp25–35, portrait/joint-first credit and separate experiments. |
| C07 | Done | S29 p37 separates reasoning, action narration, final reply and readouts. |
| C08 | Done | M2 pp12–13, scoped direction analogy and intervention evidence with SE. |
| C09 | Done | S30a/b pp38–39, S33 p40, S36 p43; transfer and successor-training implications. |
| C10 | Done | S36 p43 Alien Mind framing; S38 p45 personal stance distinct from evidence. |
| C11 | Done | Supplied papers and author sources retained; pinned final/accepted versions. |
| C12 | Done | Expert audience and scoped incident; C15 supersedes timing. F12 corrects a stale related-deck pointer, not the incident slide. |
| C13 | Done | Own-work focus and updated POSTECH reuse preserved. |
| C14 | Done | All three optional modules remain real inline slides; F02 remains on M3's source figure. |
| C15 | Done | Integrity over duration; extra method slide accepted and further clarity splits allowed. |

## Finding dispositions

| ID | Slide ID / current page | Type | Blocking now | Result |
|---|---|---|---|---|
| F01 | S04/S08/S11/S14a1/S44/S33, pp4–7/14/40 | design rule | No | Closed: primary labels enlarged/simplified, headline preview replaces miniature table, RLHF/DPO expanded. |
| F02 | S34a p41 | design rule | **Yes** | Partly fixed: readable, but canonical figure replaced by SVG; remaining instruction below. |
| F03 | S53/S14b pp9–10 | unmet request | No | Closed: actual generation/filtering method and visible non-head-to-head caveat. |
| F04 | S29 p37 | fact | No | Closed: four evidence channels distinguished; fallible readout and selected-case scope retained. |
| F05 | S21a p17 and note | fact / design rule | No | Closed: literal newline/ASCII token, primer-length framing, public-code mask qualification. |
| F06 | S22a/S23 pp19/24 | fact | No | Closed: residual26.3% explicitly R-8B PAIR. |
| F07 | S23 p24 and note | fact | No | Closed: prediction differences peak early; untested conditions not a literature-wide unknown. |
| F08 | S51 p33 and note | fact | No | Closed: effect persists across tested wordings, not wording invariance. |
| F09 | S18 p13 | fact | No | Closed: source SE restored from unchanged digitized fractions; n=100 and SE key visible. |
| F10 | S14a1/S45/S21b/S22a/S48 notes and relevant main cites | fact | No | Closed: midtrained-arm wording and final-paper locators corrected. |
| F11 | S13 p27 note | preference | No | Closed: display expressions broken without reducing type; narrow-width check passes. |

## Remaining work — self-contained requests

### F02 — Restore source panels without losing the readability improvement

- **Where / type / blocking:** `talks/krafton270108/krafton270108.html`, S34a p41 L896–904; `talks/krafton270108/figs/p4-blank-fig1-redraw.svg` and `figs/src/p4-blank-fig1-redraw.py`; **design rule; yes**.
- **Current → required:** The full-width simplified SVG at L900 replaces Blank Figure1 → use readable **captured source panels/crops from Figure1**, divided into teaching steps as necessary. DS§8 (L350–353) explicitly says to capture the real figure rather than build an SVG for what an identifiable paper already illustrates; its reading-a-figure rules authorize cropping, external keys and splitting. Round1 F02 asked for that route.
- **Concrete fix `[judgment]`:** Do not restore the tiny four-panel/bullet-column version. A compliant option is a setup step using the source's teacher/prompt and number-data training workflow portions of A/B, followed by a step using the direction comparison C and behavior example D. Select complete teaching units, preserve source aspect ratios, disclose selected/omitted panels, and supply readable external labels/keys where needed. Split into more steps if essential labels still cannot be read. The exact split/layout is slides' call; slide count and time are not constraints.
- **Keep:** The local steering-vector definition, prompted-teacher/model scope, and distinction between Figure1's schematic and Figures3–4's intervention evidence. If the intervention sentence stays on-screen, distinguish **student intervention at inference** from **teacher intervention during training-data generation**; otherwise its detailed rates can stay in the note. Do not imply the schematic itself measures those rates.
- **Reason:** The new drawing is readable, but substitutes a new schematic for the cited canonical illustration. The source-panel route preserves both source fidelity and projected readability.
- **Acceptance:** The source figure carries teacher shift → student training/shift → behavior, rather than a replacement drawing. Essential labels are legible, module M3 still stands without M2, and citations/provenance identify the selected panels. Update split IDs, notes, module mapping, counts and outline pointers if split; remove the replacement SVG/generator if no longer used.

### F12 — Clean up stale source/title pointers in the leaf outline

- **Where / type / blocking:** `talks/krafton270108/OUTLINE.md`, related decks L16; section04 row L44 (S34b p42 / S36 p43); closer L46 (S43 p47); M3 row L54; **fact; no**.
- **Precise fixes:**
  1. L16 `(OpenAI Hugging Face incident, executive framing)` → `(executive framing; the Hugging Face case is sourced from the primary OpenAI/METR reports)`. E21's exact-baseline audit found no incident in that December2 deck.
  2. L44 move `(Nief et al.)` from S36 to S34b. S36 is the speaker's successor-training synthesis framed by Alien Mind, not a Nief result.
  3. L46 `S43 Thank you / Q&A` → `S43 Discussion`, matching the actual closer title.
  4. L54 identify both Blank and Nief: `Recent transfer mechanism and context dependence (Blank et al.; Nief et al.)`.
- **Reason:** Future planning should retrieve the right source and slide from the outline. These metadata corrections do not change the deck's argument and would not alone trigger another round.

## Plan decisions and next handoff

- **Accept S53 and the expanded M1.** Keep S14a2's OpenAI result on-screen; do not move it to notes to recover a three-slide module. The method addition improves integrity, as C15 requested.
- No new plan version: remaining work is a local figure-compliance repair and optional metadata cleanup, not a change of argument, required content or scope.
- Implement F02, optionally F12; send `work-r3.md` with the exact commit and mapping. Recheck only changed slides, neighbours and affected shared surfaces. Round3 is the final review; an unresolved blocker then goes to Albert rather than another revision cycle.
- No PR yet. After approval, slides copies the final review and refreshes living job files; slides-review verifies log-only subsequent commits before opening the PR.
