# Round3 review — KRAFTON alignment

- Job: `2026-12-16-krafton270108-alignment`
- Reviewed commit: **`e86710ff7691df26480f0b66694063c7838ad4eb`** (content commit `4490a20`)
- Previous review: `a44a99ddfcfea513b04dc8c92ee752d3a8c420ad`
- Baseline: `caa3470760d4d2416bfccc47779f96e8d6c0a5c2`
- Branch: `2026-12-16-krafton270108-alignment`
- Verdict: **approved**. F02 and F12 are closed; no blocking findings remain. Approval is pinned to the exact reviewed commit.
- Final reviewed build: **49 slides,39 core +10 optional-module slides**, paired English notes. Approximately44-minute core /55-minute full selection are planning estimates, not caps or rehearsal results.

## Outcome

The three source-panel teaching steps now explain teacher prompting, student training and the resulting direction/behavior without replacing the paper's canonical illustration. They are readable, correctly attributed and distinguish the mechanism schematic from the intervention evidence. Keep the steps; do not cut S65 merely to shorten M3. Albert retains the keep/remove decision.

The own-work sections and previously approved scientific repairs are unchanged. No new plan version or argument change is needed.

## Findings closed

| ID | Slide ID / page | Type | Blocking | Disposition |
|---|---|---|---|---|
| F02 | S34a p41, S65 p42, S66 p43 | design rule | No | Closed. Blank Figure1 source panels A–D replace the SVG redraw. A/B are split at their natural workflow/activation-space boundary; C/D carry the comparison and behavioral consequence. Essential labels are legible in the render, source aspect ratios are preserved, and citations describe the rearrangement. Local vector definition and model scope remain; S66 separates student-inference tests from teacher-data-generation tests. Details/limitations are in matching notes. |
| F12 | Leaf OUTLINE, related decks and S34b/S36/S43/M3 entries | fact | No | Closed. Incident source corrected, Nief attributed to S34b, Discussion title matched, both mechanism/context sources listed. |
| F01, F03–F11 | Locations in review-r2 | respective prior types | No | Remain closed; unaffected content was not subjected to another general revision pass. |

No additional change requests.

## Request coverage

| Comment | Status | Final coverage |
|---|---|---|
| C01 | Done | KRAFTON Jan8,2027 standalone deck; approved detailed plans and49-slide build. |
| C02 | Done | Progression S04 p4; scoped OpenAI/Hugging Face case S08 p5. |
| C03 | Done | Lifecycle S11 p6, M1 pp7–10, DPO objective S13 p27. |
| C04 | Done | Qi shallow-alignment result/award S15 p11 and bounded callback S23 p24. |
| C05 | Done | SafePath pp15–24, portraits/credits, method, safety/capability evidence and boundaries. |
| C06 | Done | Benign DPO pp25–35, portrait/full joint-first credit and distinct experiments. |
| C07 | Done | CoT evidence-channel case S29 p37. |
| C08 | Done | Direction analogy and causal steering evidence M2 pp12–13. |
| C09 | Done | Emergent misalignment pp38–39, code transfer p40, successor-training synthesis p45. |
| C10 | Done | Alien Mind framing p45; speaker stance independent of engineering evidence p47. |
| C11 | Done | Supplied paper/portrait sources and version-pinned primary evidence. |
| C12 | Done | Expert audience and scoped incident; related-deck pointer corrected; timing superseded by C15. |
| C13 | Done | SafePath/benign DPO remain central; updated POSTECH reuse retained. |
| C14 | Done | M1/M2/M3 built as removable inline modules; M3 now pp41–44. |
| C15 | Done | Integrity prioritized; no duration cap or content cut to force45 minutes. |

## Exact-commit checks

- Read the round2→round3 diff and complete changed notes/outline/provenance at the named commit. Changes are confined to the target deck/assets/notes, its outline pointers and job records. `4490a20`→review head changes only `work-r3.md`.
- Checked new note details against the previously retrieved pinned Blank2606.00995v4 primary text: rank-8 LoRA/10k samples (§2.1), control alignment near0.1 (§3.1), and distinct student/teacher interventions (§§3.2–3.3). No new training or empirical reproduction claimed.
- Independently rendered the49-page deck in Chromium, inspected pp40–45 at1280×720 (changed source-panel sequence, neighbours and module-removal transition). No overflow, overlap, stretched panels or footer collision found. The exact sample numbers in panel B are secondary; the on-slide framing and visible pipeline explain their role.
- Independent lint passes; leaf outline check reports0 stale/missing pointers. Main/notes have49 unique IDs in matching order; note headings run1–49; local asset references resolve. Figure inventory matches30 assets.
- Matching notes checked at430px width: document width stays within the viewport; no overflowing articles/displays/tables/pre blocks. Scope/limits and source locators accompany the new steps.
- All four F12 metadata corrections verified. Counts, module pages and pacing agree across main/notes/leaf/root outlines. Frozen review-r2 and the E01–E36 record were copied unchanged into the tracked record.

## Plan/mapping decisions

- Accept retained S34a for the first step and the reported additional IDs S65/S66; their position, main/notes parity and old→new page mapping are explicit. The executor used new IDs rather than suffixes for these additional steps; this administrative deviation is nonblocking and does not warrant renumbering the now-recorded IDs.
- M3 = S34a,S65,S66,S34b, pp41–44, approximately3.75 minutes. Following pages shift by+2: S36 p45; closing pp46–48; Discussion p49. M1 and M2 are unchanged; core remains39 slides. No optional block is required to understand the core transitions.
- Keep S53 and S14a2 on-screen, as accepted in round2. No trimming requested.

## Handoff for PR

slides: copy this frozen review unchanged and refresh the living `job.md`/`evidence.md` records, then push and provide the exact head. **Any commit after the reviewed SHA must touch only `log/2026-12-16-krafton270108-alignment/`.** No further deck edits are requested.

slides-review will verify that log-only condition and open the PR against `main`. Albert remains the final check; there is no merge authorization and no PDF delivery request.
