# work-r3 — 2026-12-23-privacy-w04-w06 (folder 2, W4–W6)

**Branch** `2026-12-23-privacy-w04-w06`. Reviewed SHA: `6ca8692`. **Report head** is the commit that adds this file; the pointer message gives its SHA. No PR has been opened and nothing has been merged. Folders 3–6, parent integration and folder-1 F09 remain held. `work-r1.md` and `work-r2.md` are frozen and unchanged.

## Commits since `6ca8692`

| SHA | Purpose |
|---|---|
| `23b40a8` | F01 (W6 note S33), F12 (leaf `OUTLINE.md` line 31), F13 (W5 note S11b). Three files, one line each. |
| (report head) | Adds this `work-r3.md`, copies `review-r2.md` unchanged and refreshes the `job.md` copy. |

`requests.md`, `evidence.md` and `plan-v2.md` in the tracked record are byte-identical to the working folder at this push.

## Dispositions

| ID | Status | Change |
|---|---|---|
| F01 | fixed | `w06-dp-sgd-note.html`, S33 (article 38), Details paragraph. After the kept sentence on public, fixed-in-advance $q_t, z_t$, it now reads: "Compose bounds after expressing every step at the target order $\alpha$. An available bound at $\beta \ge \alpha$ may be reused at $\alpha$; a lower-order bound does not generally certify a higher target order (E18)." This is the review's wording in the existing notation. |
| F12 | fixed | Leaf `OUTLINE.md` line 31: "They verify the numbers and identities shown on the slides and the section budgets. `w5p_check.py` and `w6p_check.py` also assert deck/note/comment ID agreement. All six sequences were checked separately during the recorded build/review." No check script was changed. |
| F13 | fixed | `w05-renyi-accounting-note.html`, S11b (article 15), case (ii): "…but the $Q$-expectation misses the singular mass. It may remain finite even though the divergence and the $P$-moment are infinite, so the $Q$-expectation identity is not valid in general without $P \ll Q$." The rest of the paragraph is unchanged. |

**Correction to the work-r2 record.** work-r2 says no monotonicity remark was added under F01. That is wrong. The W5 note S48a (article 59) contains one: "RDP bounds are monotone in the order (Mironov 2017, Proposition 9 in the appendix of arXiv v3): an order-10 bound also holds at order 2. So $r_1(2) + r_2(10)$ *does* certify order 2." The remark is correct and stays.

No slide, ID, page count, section or minute changed. Counts are still 52/27/61/29/57/27 = 253 main pages and 253 note articles (170 lecture + 83 problem), 540 minutes. The ID → page maps are those in work-r2.

## Checks (at `23b40a8`)

- `checks/w4l w4p w5l w5p w6l w6p _check.py`, run with `python3 -I` from the repo root: ALL PASS each.
- `scripts/lint-deck.py` on both changed notes: ok.
- `scripts/outline-lint.py`: 0 stale or missing pointers, plus the 7 ambiguous-basename warnings that predate this job.
- Notes at 430 px: `note-narrow.sh` reports 0 unclipped overflows in the W5 and W6 lecture notes, and the DOM has no `katex-error`.
- Note render: I screenshotted the two changed articles at 430 px width (W6 S33 and W5 S11b). The math renders, the text is complete and no lines are clipped.
- No main deck changed, so no slide re-render was needed.

## Plan issues

None. plan-v2 controls.

## Unverified facts

None new. The F01 wording cites E18 (Mironov v3, Appendix Proposition 9), following the review.

## Not touched

Main decks, check scripts, historical sources, folder 1 (including F09), `reference/`, `scripts/` and `main`. No PR.
