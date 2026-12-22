# work-r2 — 2026-12-23-infotheory-w01-w03-clarity (review-r1 F01–F07, plan-v2)

This report covers the revision after review-r1 on branch `2026-12-23-infotheory-w01-w03-clarity`. No PR, no merge. The parent branch is untouched (PR #86 head `ff38112`).

## Commits (after `b3309d0`)

| Step | Commit | State |
|---|---|---|
| Record: review-r1, plan-v2, refreshed job/requests/evidence | `25a28d2` | local, pointer sent; pushed with this report |
| Revision: F01–F07 in decks and notes, `checks/l3-slides-meta.json`, leaf/series/root outlines | `caf70f9` | local, pointer sent; pushed with this report |
| This report; child `job.md` refreshed | the commit in the pointer | pushed, in review |

Content diff: `git diff b3309d0 caf70f9 -- courses OUTLINE.md`. It covers L01, L02, L03 and P01 with their notes, `checks/l3-slides-meta.json` (S30a title) and the three outlines. P02 and P03 did not change. The cross-folder references in the lecture04 and problems10 notes were left alone, as plan-v2 defers them.

## Finding dispositions

- **F01 (L01 S13a):** done. The second brace now covers the whole `[-log q(x)]`, labelled "model's price". The note text says the same.
- **F02 (L01 S13b):** split as planned.
  - S13b1 "Read the Weights and Prices" (0.75 min, p19) shows the table and two labelled lines: weight p(x) comes from the source, price −log q(x) from the model. There is no averaging.
  - S13b2 "Average the Model Prices" (0.75 min, p20) has no table. It carries the calculation, with each p(x) and −log q(x) shown under a brace, then CE(p,p) = H(p) and the muted qualifier.
  - The numbers are unchanged from the baseline S13b, and `l1-check-numbers.py` is ALL OK.
- **F03 (L01 S16b):** split as planned.
  - S16b1 "Proof: Insert the Source Log-Probability" (0.75 min, p24) has 2 aligned rows and the positive-q condition: "sums over p(x)>0, with q(x)>0 there: every term is finite".
  - S16b2 "Proof: Recognize Entropy and Mismatch" (0.75 min, p25) has 3 aligned rows. It keeps the zero-mass convention and the q(x)=0<p(x) identity, where both sides are +∞.
- **F04 (L01 S39):** done. The slide reads "Here: an autoregressive **large language model (LLM)**, scoring one next token at a time". The fixed vs changing distinction is unchanged.
- **F05 (L01 S40):** split as planned.
  - S40a "One Text Supplies Prefix–Target Pairs" (1 min, p41) has the table, "Every prefix and every target come from the text itself" and the score line.
  - S40b "Fit Parameters, Then Freeze Them" (1 min, p42) has the score formula and the two cards. They use the standard `l1-cols2` spacing, and the `.c1a-cards1 .card p{margin:4px 0}` override is deleted.
  - S38–S40b total 1.5 + 1.5 + 1 + 1 = 5 min.
- **F06:** done.
  - L02 S04b: the "Point:" sentence is removed, and the note now says it aloud.
  - L03 S20b: "Still to prove" moved to the note, which says it aloud and points to slides 31–34.
  - L03 S30a: retitled "Wrong Probabilities Turn ABA Into AAB", with the duplicate highlight removed. The title is updated in the note and in `l3-slides-meta.json`.
- **F07 (P01):** done.
  - S04 is retitled "Fill the Two Missing Rows", and the instruction moved to the note.
  - S05a: the standalone surprisal definition is removed. The note names the row label as surprisal.
  - S05b: the intro sentence is removed, and the log₂6 warning moved to S06 as a muted line under the bars. Both notes are updated to match.
- **C23:** each commit pointer was sent when the commit was created, marked local or pushed. No retrospective duplicates.

Layout choice (my call under DESIGN_SYSTEM): S13b1 and S40a add `margin-top:12px` before the line that follows the table, to separate it from the table. No type size or prose spacing was reduced anywhere.

## L01 old → new page map (63 → 66)

- p1–18 are unchanged.
- S13b p19 → S13b1/S13b2 p19–20.
- S14–S16a p20–22 → p21–23.
- S16b p23 → S16b1/S16b2 p24–25.
- S17–S39 p24–38 → p26–40.
- S40 p39 → S40a/S40b p41–42.
- S25a–S37 p40–63 → p43–66.

The note's "slide N" references (27 of them) were remapped to match. L02, L03 and P01 keep their page counts.

## Counts and timing

| Deck | Pages | Plan target | Total min |
|---|---|---|---|
| L01 | 66 | 66 | 90 (sections 4.5 · 16 · 33.5 · 35.5 · 0.5, unchanged) |
| L02 | 60 | 60 | 90 |
| L03 | 61 | 61 | 90 |
| P01 | 20 | 20 | 40 |
| P02 | 24 | 24 | 40 |
| P03 | 23 | 23 | 40 |

- The folder has 254 main pages.
- The series has 943 main pages: 638 lecture + 305 problem.
- Every note's elapsed times were recomputed, and the closing totals are 90/90/90/40.

## Checks (at `caf70f9`)

- `figures/l1-check-numbers.py`: ALL OK.
- `checks/l2-check.py`: exit 0. `checks/l2-s22-bars.py`: exit 0.
- `checks/l3-check.py`: "61 slides".
- `checks/problems-check.py`: ALL CHECKS PASSED.
- `lint-deck.py`: ok on all 12 files.
- Deck IDs equal note IDs, in order, for all four changed pairs.
- Live `1 / N` footers: 66/60/61/20, all ok.
- Notes at 415 px: 0 overflows.
- Outlines:
  - all 52 leaf pointers land on a slide start and the closing `</div>`;
  - the root L01 pointers were moved to `:269, :681, :833` (still S06a/S16a/S20);
  - `outline-lint.py` reports 0 stale/missing pointers, with 7 pre-existing warnings in other folders.
- Render inspection (`-r 60`, read by me): all pages show no overflow, overlap, footer collision or raw LaTeX.
  - L01 p17–26 and p37–43;
  - L02 p4–6;
  - L03 p29–31 and p49–51;
  - P01 p4–9.
  - The split pages have some bottom space, within DESIGN_SYSTEM §1 Priority 3.

## Plan issues

None. No facts were changed and no unsourced facts were added. The cross-folder references deferred in plan-v2 are unchanged: lecture04 note "lecture01 S16", which is now S16a–S16b2, and problems10 note "Lecture 2 S24".
