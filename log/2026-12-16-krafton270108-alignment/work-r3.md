# work-r3 — 2026-12-16-krafton270108-alignment

## Branch and commits

- Branch `2026-12-16-krafton270108-alignment`. Review-r2 was against `a44a99d`.
- `aa9beae`: copy of review-r2.md, plus refreshed job.md and evidence.md.
- `4490a20`: all round-3 deck, note, figure, provenance and OUTLINE changes.
- Review head: the commit that adds this file (its SHA is in the pointer). The deck and notes are
  unchanged from `4490a20`.

## Slide map changes (F02)

| Before (r2) | After (r3) | Page | Content |
|---|---|---|---|
| S34a (one slide, redraw) | S34a "Traits Can Transfer as Directions" | 41 | Steering-vector definition · Figure 1 panel A, top and bottom halves side by side · model/prompted-teacher scope line |
| | **S65** "Training on Numbers Installs a Direction" (new ID) | 42 | "The student sees only the teacher's number sequences, never its prompt" · panel B, top and bottom halves side by side |
| | **S66** "The Two Directions Match" (new ID) | 43 | Panels C and D side by side · "Schematic. Figs. 3–4 test the student at inference, the teacher in data generation." |

- S65 and S66 are the next free P4 IDs.
- Pages after 41 shift by +2: S34b is now p44, S36 p45, the closing pp46–48, and S43 p49.
- The deck has 49 slides: 39 core and 10 module slides.
- M3 is now S34a, S65, S66, S34b on pp41–44, ≈3.75 min. Core time is unchanged at ≈44 min; with all modules it is ≈55 min.
- Figure 1 is used in full. Panels A–D all appear, and no panel is omitted.
  - Each of panels A and B is cut at its natural break into a top part (pipeline) and a bottom part (activation space). The two parts sit side by side.
  - This keeps every crop at the source aspect ratio, with no resizing and no stretching.
  - The cites name exactly which panels and halves each slide shows.
- The crops come from PDF p. 2 rendered at 400 dpi. The boxes are in `figs/PROVENANCE-P4.md`, with the command.
- The redraw `figs/p4-blank-fig1-redraw.svg` and its generator `figs/src/p4-blank-fig1-redraw.py` are removed.

## Dispositions

| Finding | Disposition |
|---|---|
| F02 | **Fixed by the source-crop route, split into three teaching steps.**<br>• Kept on-screen: the local steering-vector definition (S34a), the prompted-teacher and model scope (S34a), and the schematic-versus-evidence distinction (S66).<br>• The intervention sentence stays on-screen in S66. It names the student test at inference and the teacher test in training-data generation separately.<br>• Legibility at `-r 60`: panel headings, the teacher/student/reference/v labels, prompt boxes and the panel D dialogue are legible. The number list inside panel B is small but secondary; the slide's text line states its point.<br>• Notes: S34a was rewritten for the crops. New articles S65 and S66 were added. The §3.1–3.3 evidence (EAS rise with clean-data control; v_student steering and replacement >50%; v_teacher ablation nearly all; v_teacher-steered data induces the trait) is in S66's note. It was checked against the source text, and the panel D quote against the figure. |
| F12 | **Taken, all four edits.** L16 related-deck wording; Nief et al. moved from S36 to S34b; S43 reads "Discussion"; the M3 row reads "Recent transfer mechanism and context dependence (Blank et al.; Nief et al.)". |
| S53, S14a2 | Kept on-screen, as review-r2 says. |

## Shared surfaces

- The `.slide-num` reads `1 / 49`. Note headings are renumbered 1–49. The note's pacing table and module list are updated.
- Leaf OUTLINE: 49 slides, section 04 pp36–45 (`:831-980`), closing pp46–48 (`:984-1060`), closer p49 (`:1065`), M3 row, pacing, and the figs count (30).
- Root OUTLINE: slide count and the section 04 line range.
- New deck CSS: `.k4-pair` (flex row for the crop pairs). It is inside the `k4-` block.

## Checks

- `lint-deck.py`: ok. `outline-lint.py`: 0 stale pointers.
- Note at 430px: no overflowing display, table or pre.
- Entity-corruption scan of the deck and note: none.
- Render at `-r 60` of pp40–44 (changed slides S34a/S65/S66, with neighbours S33 and S34b): no overflow, no collision, and the cites are clear of the content.
  - During drafting, larger crop heights overflowed S34a and S66. The final heights (S34a 400px, S65 380px, S66 390px) fit.
  - Type is unchanged.

## Questions for slides-review

- None blocking. M3 grows from ≈2.5 to ≈3.75 min, which is module time only. If that is too long, S65 could be cut, with panel B described in S34a's script. I did not do that because the review asks for complete teaching units.
