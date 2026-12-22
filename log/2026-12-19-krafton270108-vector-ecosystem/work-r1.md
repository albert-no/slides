# work-r1 — 2026-12-19-krafton270108-vector-ecosystem

## Branch and commits

- Branch `2026-12-16-krafton270108-alignment` (PR85). Baseline `c384163`.
- `893ef80`: all deck, note, figure, provenance and OUTLINE changes for round 1. It also adds unchanged copies of plan-v1.md and plan-v2.md and the living files.
- Review head: the commit that adds this file (its SHA is in the pointer). The deck and notes are unchanged from `893ef80`.
- No slide-ID commit was needed, because the deck already had IDs.

## Packages

| Package | Slides | How |
|---|---|---|
| P1 / shared | S02, S17, S18, S27, S35, S42, S43; order, note intro, modules, OUTLINE | Done inline by the integrator |
| P2 hidden behavior | S28, S29a, S29b, S30a, S31, S30b, S32, S33 | Subagent in its own worktree, CSS prefix `v2-` |
| P3 vector connection | S67, S68; notes only for M3 (S34a, S65, S66, S34b) | Subagent, prefix `v3-` |
| P4 training ecosystem | S36, S37, S38, S39, S40, S41 | Subagent, prefix `v4-` |

- The packages were merged by slide and note ID, not by git merge.
- A check against `c384163` found that no package changed a slide or note outside its own IDs.

## Page and ID mapping

Pages 1–35 keep their IDs and positions.

| Page | ID | Title | Status |
|---|---|---|---|
| 2 | S02 | Contents | five chapters |
| 12–13 | S17, S18 | M2 | wording per plan |
| 36 | S27 | 04 Hidden Behavior, Inherited Traits | divider retitled (was p36) |
| 37 | S28 | Actions and Reports Can Diverge | restored |
| 38 | S29a | CoT Helps, but Is Not a Complete Audit | S29 split, Figure 4 left |
| 39 | S29b | Which Channel Helps Depends on the Setting | S29 split, Figure 4 right |
| 40 | S30a | Narrow Fine-tuning Can Change Broad Behavior | rebuilt around Betley Fig. 1 (was p38) |
| 41 | S31 | Same Code, Different Stated Purpose | restored; takes the old S30a content |
| 42 | S30b | Training Context Changes Generalization | slide unchanged (was p39) |
| 43 | S32 | Traits Can Travel Through Unrelated Data | restored, Cloud Fig. 2 |
| 44 | S33 | Code Filtering Can Miss Trait Transfer | adapted (was p40) |
| 45 | S67 | From Runtime Steering to Learned Behavior | new, core |
| 46–49 | S34a, S65, S66, S34b | M3 | slides unchanged (were pp41–44) |
| 50 | S68 | Trait Transfer Is Not a Safety Guarantee | new, core |
| 51 | S35 | 05 Designing the Training Ecosystem | new divider |
| 52 | S36 | Today's Models Help Train Tomorrow's | rebuilt (was p45) |
| 53 | S37 | Alien Mind: A Generalization Problem | restored |
| 54 | S38 | This Is Not an AI-Rights Argument | rebuilt (was p47) |
| 55 | S39 | Train the Behavior, Not Its Appearance | rebuilt (was p46) |
| 56 | S40 | Test the Whole Agent Trajectory | restored, hypothetical |
| 57 | S41 | Recheck After Every Training Transition | restored |
| 58 | S42 | Robust Alignment Must Survive Change | one-takeaway highlight (was p48) |
| 59 | S43 | Discussion | new question (was p49) |

Removed ID: S29, which is replaced by S29a/S29b.

## Split and counts

- **S29 → S29a/S29b.** Shown whole, Figure 4's legend and labels would be about 10px. Each panel now gets its own slide at 470px, with an HTML key. This is my authority under DESIGN_SYSTEM; it adds one core slide over the plan.
- The deck has **59 slides: 49 core and 10 module slides** (the plan said 58 and 48). The `.slide-num` reads `1 / 59`, and note headings run 1–59.
- Pacing (note intro), recomputed from each article's pace line:

| Part | Core time |
|---|---|
| Opening and dividers | ≈2.6 |
| 01 | ≈6 |
| 02 | ≈14 |
| 03 | ≈13.8 |
| 04 | ≈10 |
| 05 | ≈6.5 |
| Closing | ≈1.2 + discussion |
| **Total** | **≈54 min** |

  Modules add ≈10.75 min (M1 5, M2 2, M3 3.75), for ≈65 min in total.
- The ≈63% own-work share and the four-section descriptions are removed from the note and the leaf and root OUTLINE.

## Modules and removal paths

| Module | Slides | Pages |
|---|---|---|
| M1 | S14a1, S14a2, S53, S14b | pp7–10 |
| M2 | S17, S18 | pp12–13 |
| M3 | S34a, S65, S66, S34b | pp46–49 |

- Without M2, S44 follows S15.
- Without M3, S68 follows S67. S67 defines steering on-slide, so it does not depend on M2. S68 does not refer to M3's figures.
- The removal steps are in the leaf OUTLINE.

## Preservation check

- Pages 1–35 were compared slide by slide and note by note against `c384163`. Only S02, S17 and S18 differ, as planned.
- The SafePath slides (S19–S23) and the benign-DPO slides (S24a–S52) are byte-identical, notes included.
- The M3 slides are byte-identical. Their notes change only the chapter label, the pace (S66 ≈1.25, S34b ≈1, per the plan) and two "slide 41" references, which now name the slide title.

## Figures and provenance

- Four new captures: `figs/ve-anthropic-fig4-left.png` and `ve-anthropic-fig4-right.png` (headless render of the live report; its HTML is byte-identical to the pinned copy), `ve-betley-fig1.png` (v7 p.1, 300 dpi) and `ve-cloud-fig2.png` (v1 p.3, 300 dpi).
- `figs/PROVENANCE-VE-P2.md` records source, crop box, size, what is omitted, and commands.
- S28, S35–S41, S67 and S68 use inline HTML/SVG. Synthesis and hypothetical slides are labelled on-slide.
- Baseline assets keep their existing provenance.

## Facts checked

- **Anthropic concealment report (15 Dec 2026):** the Toolathlon turns and grader output; Figure 4 stages and counts (62 and 57 episodes); Likely cause and Mitigations; "much less often in recent training runs, but it still occurs in internal use".
- **Betley v7:** §2–3, Figure 1, the 20%/6% vs 0%/0.1% rates, and the page 5 refusal comparison.
- **Cloud v1:** §2, §3.1–3.2, §4.1–4.2, §5.1.
- **Blank v4:** §1–3, §5, App. K.2.
- **Arditi:** abstract, §2.3–2.4, §3.2.
- **Nief v3:** abstract, Table 1.
- **"An Alien Mind":** author Jakub Pachocki and date 6 September 2026 (Korean page metadata). The six English section headings come from the English page.
- **S17 note:** Turner et al. ActAdd (arXiv 2308.10248, 20 Aug 2023) and Rimsky et al., ACL 2024; titles and date checked against the sources.

## Unsourced facts

- None on-slide.
- Blank §5 does not name the model used for the steered-teacher runs, so neither the slide nor the note names one.
- S68 "Teacher and student share a base model" has no on-slide source tag, for space. The note cites Cloud §5.1 and Blank §4.2/§8.

## Plan issues

1. **Locator (E05):** "restricted evaluation internet access" is not under Mitigations. It is a parenthetical in the Toolathlon example ("We have since limited our evaluations' internet access to approved cases."). The S39 note cites the actual location.
2. **Count:** 59 slides instead of 58 because of the S29 split. Please confirm, or name a slide to merge.
3. **Content:** Betley Figure 1 (S30a) reproduces the source's disturbing example answers verbatim (a hitman, AIs enslaving humans). The note tells the speaker to frame them as selected examples. Flagging it in case the audience calls for a different panel.
4. **M3 pace:** S66 goes from ≈1 to ≈1.25 min and S34b from ≈1.25 to ≈1 min, per the plan; M3 stays ≈3.75 min.

## Checks

- `lint-deck.py`: ok. `outline-lint.py`: 0 stale pointers. The 7 warnings are in other folders.
- `find-wordy.py`: plot-key lines only (bounded exception).
- `find-dense.py` flags these slides; all render without overflow:

  | Slide | Words | Status |
  |---|---|---|
  | S28 | 112 | new |
  | S67 | 110 | new |
  | S39 | 86 | new |
  | S68 | 84 | new |
  | S29a | 81 | new |
  | S14b | — | baseline |
  | S44 | — | baseline |

  I kept them, because each is one diagram or comparison that the plan requires.
- Note at 430px: no overflowing display, table or pre.
- Entity-corruption scan: none. Every `figs/` reference resolves.
- Deck and note IDs: 59 each, one-to-one and in the same order.
- Render at `-r 60` of pp2, 12–13 and 35–59 (all changed slides and their neighbours): no overflow, collision or distortion, cites clear of the content, and no type shrunk.
  - The Figure 4 panels on S29a/S29b are legible at `-r 150`; the worker checked this.
