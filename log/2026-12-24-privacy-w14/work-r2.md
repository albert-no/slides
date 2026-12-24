# work-r2 — 2026-12-24-privacy-w14 (folder 6, W14)

**Branch** `2026-12-24-privacy-w14`, continuing from `325343f` (work-r1) with normal pushes only. Responds to `review-r1.md` (verdict: revise). **Report head** is the commit that adds this file; the pointer message gives its SHA. No PR, no merge, no rebase, squash or force push. The parent stays at `260bfc0`. `plan-v1.md` and `work-r1.md` are unchanged.

## Commits since `325343f`

| SHA | Purpose |
|---|---|
| `447ffc6` | Log: copies `review-r1.md`; refreshes `job.md` and `evidence.md` (E17–E21). |
| `8962c70` | Content: F01–F13 in the two decks, the two notes, the lecture check script, the leaf outline and the root W14 lookup anchors. |
| (report head) | Log: this file. `job.md`, `requests.md`, `evidence.md`, `plan-v1.md` and `review-r1.md` are byte-identical to the working folder. |

All three are pushed together with this report.

## Mapping and counts

There are no splits, merges or moves, so IDs and pages are as in work-r1 (lecture S01–S54 → p1–54, problems S01–S36 → p1–36). No pace line changed. Totals: 54 + 36 = 90 pages and 90 notes, 120 + 60 = 180 min. The sections are lecture 45/35/20/20 and problems 20/20/15/5. The built tree stays at 1150/1150/2520. The ancestor outlines need no change beyond the root W14 lookup anchors.

## Findings

| ID | Disposition | What changed |
|---|---|---|
| F01 | Fixed | S08: "direct identifiers removed from the Hacker News bios". The note says that the LinkedIn profiles keep the known-identity role, and cites E17. |
| F02 | Fixed | S21: "incoming request" and an "outgoing reply" arrow. The recipient box gets the sub-label "knows the request". Body: "The recipient has no direct access to the memory store." / "Risk: what request plus reply let the recipient infer." The note's message and explanation are corrected, and its sources cite E18 (§3 vs §6.1/App. A.2). |
| F03 | Fixed | Problems S27: "Positive scalar: factor it outside the norm, with equality". The note's S19 and S27 sentences now use the review's homogeneity wording. |
| F04 | Fixed | S46: "Recall: under pure ε-DP, changing one record changes the model's release distribution by at most a factor e^ε." S47: the panel reads "keeps that ε-DP", with a new line "Given an ε-DP release Y = M(D), output-only F keeps the guarantee." The fresh-randomness line is kept. |
| F05 | Fixed | S50: the panel asks "from this watermarked generator?". Body: "Recall: a detection is statistical origin evidence, under the detector's assumptions." / "Not proof of truth or privacy; no detection does not show human authorship." |
| F06 | Fixed | `.wa-sub` changes from 1.25rem to 1.55rem (body size) on every use (S05, S08, S17, S19, S21, S24, S28, S39, S49, S52, S53), keeping its grey colour. No wording needed shortening, and all pages fit (see Checks). The `.fl-sub` axis labels on S32/S33 and the `.wa-arrl` arrow labels stay at 1.25rem: they are secondary axis or arrow annotations, which F06 tells me to leave alone. |
| F07 | Fixed | The reset is now `.wa-body > *:not(.math-block):not(.highlight)`, so math blocks (S09, S10) and highlights (S19, S42, S52) keep their canonical margins. S09/S10 overflowed by 10 and 7 px with the restored math margins. I fixed that without changing type: (1) the SVG viewBox is cropped to its drawn extent (`0 0 1100 230` → `0 16 1100 208`), which keeps the width and so the scale; (2) the deck-local flex gap on these two slides is reduced (`.wa-body.wa-tight { gap:18px }`, versus 26px). No canonical component margin is touched. The DS §5 math rescue is not used. |
| F08 | Fixed | S09/S10: the four `✗` glyphs become white vector crosses (`<path>`, stroke 5, round caps). S29: "guess ✗/✓" becomes "guess: miss" / "guess: hit". |
| F09.1 | Fixed | S46–S50 main slides have no week pointers. S48: "Recall: membership inference as a hypothesis test, including LLM benchmarks." S49: "convex setting: compare output laws" / "LLM benchmarks: finite scores". Note and outline cross-references stay. |
| F09.2 | Fixed | S24: the body keeps the context sentence ("Synthetic personas, routine coordination, not adversarial elicitation."). The bottom cite reads "Huang et al., "InferPriv," preprint, October 2026", with no arXiv ID on main. The ID and version stay in the note and the leaf. |
| F09.3 | Fixed | S12 cite: "Lermen et al., USENIX Security 2026, Fig. 3 (left panel only; right panel omitted)". S32 cite: "Huang et al., "InferPriv," preprint, October 2026, Table 1 (one selected row)". The S32 body keeps "Selected row: Sonnet-5.5, privacy-aware prompt; lower is better." The note's sampling sentence now says "eligible protected cells … not necessarily all 980 combinations". Both cites fit on one line. |
| F09.4 | Fixed | Problems S06 has two cite lines: "Zhang et al., COLM 2024, Eq. 3" and "Final 2026, Problem 3, lines 199–202". The note gives the primary source (arXiv 2404.05868v2, §3 Eq. 3, PDF p. 4; E19) plus the W13 S18 recall and exam line 202. |
| F10 | Fixed | Problems S32: the grid is removed. The slide is now the math block, one line "Covers one forget pair, at each θ where the premises hold", and the highlight "Not claimed: training stability, collapse or a deletion guarantee". The note adds "(with G > 0)" and "A growing upper bound does not show that the actual gradient diverges." The minutes are unchanged. |
| F11 | Taken | Problems S04 heading: "Two headline wording repairs (labelled)." S04 is not expanded. The S04 note sentence that counted a "third adaptation" is replaced by the two labelled clarifications (S24: every positive p_θ; S25: half the loss term's gradient). |
| F12 | Taken | The lecture note's intro and the leaf's Checks paragraph now say that the scripts assert *a listed selection* of toy numbers and quoted source numbers, plus the structural and timing checks. Source values were checked by hand and layout on the renders. A passing script is not a full factual or proof review. |
| F13 | Taken | S18: "the cited evidence supports this observation". |

## Checks (at `8962c70`)

- `scripts/lint-deck.py`: `ok` on all 4 HTML files.
- Check scripts (`python3 -I`): both ALL PASS. Lecture: 53 PASS lines (48 in r1). The S09/S10, S12 and S32 assertions are rewritten for the new markup and cites, and five are new:
  - S08 wording (main and note);
  - the S21 recipient model;
  - the S46/S47 release object and premise;
  - the S50 watermarked generator;
  - no `W<n>` pointers on S46–S50.

  Problems: 60 PASS lines, script unchanged. F03, F10 and F09.4 were checked on the files and renders, not by the script.
- `bt2.sh`: 0 SCROLL on both decks. Smallest lecture slack: S09 10 px, S10 13, S40 34, S12 36, S42 39. Smallest problems slack: S13 10, S31 24, S28 41.
- `live-footer.sh`: ok on both decks. `note-narrow.sh` at 415 px: 0 unclipped overflows in both notes.
- `outline-lint.py`: 0 stale or missing pointers, 7 inherited warnings.
  - All W14 anchors are remapped by slide ID from the old to the new div lines. The lecture shifts +1 from the CSS line and +2 from S25 on (S24 gained a line); the problems shift −3 from S33 on.
  - I spot-checked the section boundaries and the final `</div>` (lecture `:1173`, problems `:540`).
  - The r1 lecture range ended at `:1170`, one line before S54's closing `</div>` (then 1171). It now ends on that line (1173), following the stated convention.

## Render coverage (`-r 60`)

Both decks were re-rendered in full. I read these pages:
- lecture p5, 8, 9, 10, 12, 17, 18, 19, 21, 24, 28, 29, 32, 39, 42, 46–50, 52, 53;
- problems p4, 6, 27, 31, 32.

These include every `.wa-sub` page, every page affected by the margin change, and every page whose content changed. Unchanged neighbours were not re-read as images. For them I relied on bt2 (slack/scroll on all 90 pages) and the footer probe.

What the renders show:
- No overflow, overlap, clipping or KaTeX error.
- The crosses render as white vector crosses on S09/S10.
- The two-line cite on problems S06 sits clear of the footer.
- Cosmetic, left as is: the S46 recall wraps to two lines with a short last line ("factor e^ε.").

## Plan issues / questions

None new. r1 issues 1–5 are resolved by F11 (S04), F04/F09.1 (S46 recall), and F09.4 with E19 (S06 Zhang Eq. 3). Issues 4 and 5 were informational.

## Unverified facts

None added. Every new wording either comes from the review's fix text or restates existing sourced content (E17–E19 for S08, S21 and S06).

## Not touched

Folders 1–5; `courses/trustworthy-ai/OUTLINE.md`; `courses/privacy/OUTLINE.md` and `courses/privacy/lectures/OUTLINE.md` (no change needed); exams; `reference/`; `scripts/`; parent logs; `plan-v1.md`; `work-r1.md`; `main`.
