# work-r2 — 2026-12-23-infotheory-w05-w08-clarity (review-r1 F01–F17, plan-v2)

This round continues on branch `2026-12-23-infotheory-w05-w08-clarity` from the reviewed head `8f33cfa`. The baseline is still `494dec7`. There is no PR and no merge, and the parent branch is untouched.

## Commits (after `8f33cfa`)

| Step | Commit | State |
|---|---|---|
| Content: F01–F17 and the OUTLINE pointers | `c726710` | pushed with this report |
| Record: this report; frozen review-r1 and plan-v2; refreshed child job/requests/evidence and parent job/requests/evidence | the commit in the pointer | pushed, in review |

Content diff: `git diff 8f33cfa c726710`. It touches 12 W5–W8 HTML files, the W5–W8 leaf `OUTLINE.md` (P06 section pointers) and the root `OUTLINE.md` (L74). The series outline, `reference/`, `scripts/`, the check suites, the figures and all other decks are unchanged. review-r1, plan-v2 and the living files are byte-identical to slides-review's copies. Parent `requests.md` and child `requests.md` were already identical; the two `job.md` and two `evidence.md` files are refreshed.

## Finding dispositions

All blocking findings are done as specified. I took the optional F15.

- **F01:**
  - L05 S23a (p36): the main line is now "Both terms are finite here; never subtract ∞−∞". Note S23a mirrors it.
  - Note S21b now reads "Both terms are finite here, so the subtraction is valid." The KL-formula remark is kept.
  - P08 note S08: the exam hint and finite-entropy clarification are kept. The "fails formally … covers every case" text is replaced by the review's wording: the entropy route is justified under the finite-entropy conditions; arbitrary reconstructions, for example the exact copy X̂ = X, can have singular conditional laws, so the density formulas need care; the MI route on slides 13–17 avoids that by using only sums of nonnegative information terms. The MI proof slides are unchanged.
- **F02 (L05 S39, p64):** "unchanged by aX + c when a ≠ 0" on the slide. The note S39 message now states the same thing ("MI is nonnegative and unchanged by aX+c when a≠0"). The "finite terms" qualifier is kept.
- **F03 (L06 S25b, p42):** the second line is now the review sentence ("Each fixed-index candidate was drawn independently of X^n; selection makes the chosen reconstruction depend on X^n"). The note uses the same sentence, so "correlated" is gone. The ball figure is unchanged.
- **F04 (L06 S34b, p58):** the muted line and the note sentence now read "On each good pair, independent-law mass is at least 2^{-n(I+δ)} times conditional-law mass". The displayed inequality and the direction line are unchanged.
- **F05 (L06 note S36b):** the message uses the review wording, conditional on x^n ∈ G_n and with 0 < δ < R − I. The slide and the explanation are unchanged.
- **F06 (L06 S38b, p65):** slide and note now read "Page 63 bounds P(F) by bad-source probability plus the good-source miss bound". F and both distortion inequalities are unchanged.
- **F07 (L08 note):**
  - S05b message: "Online cache writes motivate TurboQuant's choice of a data-oblivious quantizer fixed before data arrive."
  - S05b explanation: the old "That is the design constraint" now says that this is the method's design choice, not a property every online algorithm must have.
  - S10a: "which suits the online setting of page 7".
  - The main slide is unchanged.
- **F08 (L08 note S14c):** "shrinks each fixed inner product toward zero in expectation". α_d and the sign-quantizer qualification are kept.
- **F09 (L08 note):**
  - S16a: "each extra bit divides this upper bound by four".
  - S31b: "The cited upper bound on D_mse(b−1) scales as 4^{-b}; hence so does the derived upper bound on D_prod."
  - The constants and the cited-not-proved status are unchanged.
- **F10 (L08 note S36b):** the message uses the review wording. The explanation still covers the same-weights comparison and the separate condition E[v̂_s | a] = v_s.
- **F11 (P06 S06c, p10):** the two closing lines are merged into one line: "**Unit conversion preserves the sign**; differential entropy is not a stored bit count". The lead phrase is in the existing strong emphasis. Body: 4 table rows + 1 line = 5. All rows and units are kept. Note S06c already carries the full explanation (division by ln 2 > 0, negative values allowed, not a code length), so it is unchanged.
- **F12 (P07 S06b, p9):** the highlight is now an ordinary line: "So feasible laws never reconstruct a 0 by a 1, for every finite D". The table and the row-sum equation are unchanged. Body: 2 table rows + equation + line = 4. The note already gives the conclusion in words.
- **F13 (L08 S12a, p21):** the second annotation is now "(squared norm)". The note S12a already explains "a squared norm is the sum of squared coordinates" and was left unchanged. Live check at 1280×720 with S12a active: the KaTeX line spans x = 165–1115 inside its math block at x = 141–1139, so nothing overflows; only KaTeX's usual 2 px rounding appears. The print render p21 is also clean.
- **F14 (L05 note S32b):** the cross-term display is now an `aligned` block that breaks at the second "=". Every term is kept, and the matched-variance paragraph is unchanged. See Checks for the narrow-width result.
- **F15 (L07 S35c, p61), optional, taken:** the title is now "The Input Second Moment Weights Error Directions" in the deck comment, the slide h2, the note comment and the note h2. No outline carries this title.
- **F16 (P05 note S07b):** the locator is now "the table on page 10 (S07a)". I checked that S07a is page 10.
- **F17 (root `OUTLINE.md` L74):** the locators are now `:237, :299, :924`. These are the S06b, S08 and S30 `div` lines; the L05 deck line count did not change this round.

**Correction to work-r1:** work-r1 says "five outlines changed". Four changed: the W5–W8 leaf, the series `lectures/OUTLINE.md`, the W4 leaf status line and the root. work-r1 is frozen and unchanged.

## Mapping, counts and times

There are no changes. Pages stay at L05 65, L06 74, L07 66, L08 81, P05 29, P06 27, P07 32 and P08 39 (413 in total), with the same IDs and order. No pace line changed. The series inventory is still 1152. No slide was split, merged or moved.

## Outlines

Only two files changed line counts:

- the P06 deck lost one line (S06c);
- the L05 note gained one line (S32b). No outline points into the notes.

Pointer updates:

- **W5–W8 leaf:** the P06 sections after S06c moved by −1: Part (a) `:92-181`, Part (b) `:184-241`, Part (c) `:244-352`, Synthesis/closing `:355-371`. I checked each pointer against its slide `div` line and closing line.
- **Root L74:** as in F17.

`outline-lint.py` reports 0 stale or missing pointers.

## Checks (at `c726710`)

- **Check suites:** all six pass (check-continuous, -rd, -quantizers, -turboquant, -problems56, -problems78).
- **`lint-deck.py`:** ok on all 16 files.
- **`outline-lint.py`:** 0 stale or missing pointers. The 7 warnings are pre-existing and in other folders.
- **IDs:** deck = note, in order, for all 8 pairs (65/74/66/81/29/27/32/39).
- **Live probe (1280×720):** no cite/counter overlap on L05, L06, L07, L08, P06 and P07.
- **Narrow notes, F14:** the old tool skips any element inside a container that scrolls horizontally. That is why it missed F14: the KaTeX display scrolled inside its own `overflow-x: auto` box. I wrote a second probe. It constrains `html` to 430 px, which leaves the article 382 px wide, and lists every element whose scrollWidth exceeds its clientWidth.
  - At the old head, it flags S32b (`katex-display` 405 > 382).
  - After the edit, no `overflow-x: auto` or scroll container scrolls in any of the 8 notes.
  - The old `note-narrow.sh` at 415 px still reports 0 unclipped overflows.
- **Print render at `-r 60`:** I read every changed main page and its neighbours:
  - L05 p35–37 and p63–65;
  - L06 p41–43, p57–59 and p64–66;
  - L07 p60–62;
  - L08 p20–22;
  - P06 p9–11;
  - P07 p8–10.

  No overflow, overlap, footer collision, raw LaTeX or plain-prose wall. On L06 p42 the F03 sentence wraps to two lines, which leaves a 2-line body block.

## Plan issues

None. Every wording change comes from review-r1. No argument, scope, source, number or time changed, and no unsourced fact was added.
