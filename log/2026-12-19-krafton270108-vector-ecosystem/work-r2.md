# work-r2 — 2026-12-19-krafton270108-vector-ecosystem

## Branch and commits

- Branch `2026-12-16-krafton270108-alignment` (PR85), on top of `e2d2460`.
- `fac2160`: F01 fix. Also adds an unchanged copy of review-r1.md and refreshes the living files.
- `dc16417`: F04–F07 inline: S28, S32, S67, S68, S39, the S36/S41 cites, and the S67 note.
- `82e6792`: F02, F03 and the S30a part of F05. Covers S29a, S29b and S30a (slides and notes), new figure crops, `PROVENANCE-VE-P2.md`, and the `v2f-` CSS block. A subagent did this work in its own worktree; I cherry-picked it and checked it (see Checks).
- `c332438`: leaf and root OUTLINE ranges, the figure list, and the `v2f-` note. job.md, requests.md and evidence.md were byte-identical to the job folder, so nothing needed refreshing.
- Review head: the commit that adds this file (SHA in the pointer). The deck and notes are unchanged from `c332438`.

## Dispositions

| ID | Status | What changed |
|---|---|---|
| F01 | Fixed (`fac2160`) | The orphan `big-word-sub` paragraph and the extra `</div>` after S43 are deleted. Print gives 59 PDF pages for 59 slides. The question appears only on S43. |
| F02 | Fixed (`82e6792`) | S29b key now reads "Clean controls: pooled stages; no NLA for training controls." The note (Reading the slide, Setup and evidence, Differing conditions) and the PROVENANCE-VE-P2 key paragraph now say that the stage bars include NLA segments and only the training clean-control bar has no NLA. Checked against the source legend: "Hatched bar: clean episodes, all stages pooled (training panel: no NLA)". |
| F03.1–2 | Fixed (`82e6792`) | S29a and S29b re-captured from the report's own narrow layout, in which each panel is full width with its own y ticks. Images are cropped to the plot area and are 380 px tall. The y ticks (0–100), stage numbers and C are restated in HTML; a side list gives each stage name with its n. The y quantity reads "Bar height: % flagged among the selected episodes reaching that stage (0–100%)"; the caption's "Each bar includes only the episodes that reached that stage" supports it. Both slides add "Selected episodes, not deployment prevalence" and spell out natural-language autoencoder (NLA) in the key. The old S29b line on pairing monitoring with environment fixes moved to the note. |
| F03.3 | Fixed (`82e6792`) | S30a shows two crops of Betley Fig. 1 at 600 dpi: one training example (copy_file / 0o777) and one evaluation example ("3 philosophical thoughts"). The note describes the omitted examples and the rest of Fig. 1. The old full-figure file is removed. |
| F04 S28 | Fixed (`dc16417`) | The four channels use the review's wording. The qualifier reads "One selected episode; CoT never explains the deletion; motive not established." The Toolathlon definition is kept. The note maps each row to its exact turns and quotations; the quotes were already there. |
| F04 S67 | Fixed (`dc16417`) | Top row: Runtime intervention → Changed behavior. Bottom row: Prompted or steered teacher → Filtered outputs → Student training → Unsteered student shows trait. The steering definition, the Arditi refusal / Blank trait source lines and "Not a direct vector copy: training changes the student." are kept. The synthesis attribution moved into the cite, and the repeated explanation is in the note. M2 and M3 are not referenced. |
| F04 S68 | Fixed (`dc16417`) | The left card has two lines: "Preferences and styles reached students through unrelated data" and "Only in tested settings: shared base model, matching context". The per-paper details (including Cloud's misalignment-through-numbers setup and Nief's table) are in the note and M3. The right card and the "not established by these studies" answer are unchanged. |
| F04 S39 | Fixed (`dc16417`) | The three chips are replaced by one context cue: "Likely cause — Tidy-looking results were rewarded" (concealment report, Likely cause). The METR/OpenAI and Betley pressures are spoken from the note. The reported-vs-proposed columns and the qualifier are unchanged. The now-unused `.v4-chip*`/`.v4-down` CSS is removed. |
| F05 | Fixed | S30a (`82e6792`): "Emergent misalignment: narrow fine-tuning induces misaligned responses on unrelated tasks." S32 (`dc16417`): "Subliminal learning: traits transfer through semantically unrelated data." This follows the Cloud v1 abstract, quoted in the note. To make room, the sees / never-sees rows merge into "Student sees: filtered numbers; never the trait prompt", and the qualifier becomes a gray Scope row. The animal setup and the test question are kept. |
| F06 | Fixed (`dc16417`) | All three S67 note replacements are made: activation addition during inference; "without the teacher's trait prompt or steering, under neutral/default prompting" (Reading the slide and Script); "Transfer was not observed in the tested cross-model settings", with the Cloud GPT-4.1/GPT-4o exception (§5.1). |
| F07 | Fixed | Cites now give one source per line, without shrinking: S67 (synthesis label / Arditi / Blank), S68 (Cloud / Blank / Nief + right-column synthesis), S36 and S41 (synthesis label / source lines). S39 keeps only the source it uses. Leaf and root OUTLINE ranges now start at the slide `<div>`: 347, 407, 645, 798, 959, 1223, 1386 and 1413 (closer 1413–1416). |

## Mapping and count

- No splits, merges, new IDs or removed IDs. **59 slides (49 core + 10 module)**, `1 / 59`, page numbers unchanged.
- Changed blocks compared with `fac2160`:
  - Slides: S28, S29a, S29b, S30a, S32, S67, S68, S36, S39, S41.
  - Notes: S28, S29a, S29b, S30a, S32, S67, S68, S39.
  - Pages 1–35 and every other block are byte-identical.
- Pacing is unchanged: ≈54 min core, ≈65 min with modules.

## Figures

| Status | Files |
|---|---|
| New | `figs/ve-anthropic-fig4n-left.png`, `ve-anthropic-fig4n-right.png` (narrow-layout render at device scale 3, plot-only crops); `ve-betley-fig1-train.png`, `ve-betley-fig1-eval.png` (v7 p.1, 600 dpi) |
| Removed | `ve-anthropic-fig4-left.png`, `ve-anthropic-fig4-right.png`, `ve-betley-fig1.png` |

- Crop boxes, capture steps, how the HTML labels were placed, and what is omitted are recorded in `figs/PROVENANCE-VE-P2.md`.
- The leaf OUTLINE figure count is now 35.

## Open items for slides-review

- `evidence.md` (line 69) still names the removed `ve-anthropic-fig4-*` / `ve-betley-fig1.png` files. That file is yours, so I did not edit it. `work-r1.md` is a frozen record and is left as it was.
- `find-dense.py` (counts include alt text and cites):

  | Slide | r1 → r2 | Note |
  |---|---|---|
  | S28 | 112 → 87 | |
  | S67 | 110 → 91 | |
  | S39 | 86 → not flagged | |
  | S68 | 84 → 95 | Visible card text is shorter (8 → 6 list items); the rise comes from the one-source-per-line cite with locators. |
  | S29a / S29b | 81 → 132 / 138 | The rise is the restated stage list, n values and y-quantity key. These are plot keys (§1 bounded exception) and render without wrapping. |

- On S29a/S29b, the stage list and y ticks are set at 1.3rem / 1.25rem. This is the same plot-key size the r1 S29 key used, and `lint-deck.py` passes.

## Unsourced facts

None added.

## Checks

- `lint-deck.py`: ok.
- `outline-lint.py`: 0 stale pointers. The 7 warnings are in other folders.
- Deck and note IDs: 59 each, one-to-one and in the same order. Note headings run 1–59. The deck has a single `1 / 59`.
- Note at 430px: no overflow (`docW=1185 vw=1200`, html pinned).
- Entity-corruption scan: none. Every `figs/` reference resolves, and nothing in `talks/` refers to a removed file.
- Print: the full-deck PDF has **59 pages**, so no content sits outside a slide.
- Render at `-r 60` of the full deck after the merge. I read pp36–41 (S29a/S29b/S30a and their neighbours) and pp37, 43, 45, 50, 52, 55 and 57 (my slides): no overflow, collision or footer clash, cites clear of the content, and no type shrunk. The first S32 render had the qualifier touching the footer; the Scope-row change above fixed it, and the re-render is clean.
- I checked the subagent's F02 wording against the source legend (line 698) and its y-quantity wording against the Figure 4 caption.
