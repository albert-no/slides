# W13–W14 clarity — work r1

## Branch and commits

- Branch `2026-12-23-infotheory-w13-w14-clarity`, from baseline ce7bf42; record 260ff3c.
- No ID-only commit: inherited IDs, splits use suffixes (job.md).
- Package commits (each a single commit on 260ff3c, touching only its own files):
  - P1 25f42a7 — L13 deck + note + `figures/PROVENANCE-P1.md` (38 → 63 pages).
  - P2 dae5d5a — L14 deck + note + `checks/check-gaussian-diffusion.py` + `figures/PROVENANCE-P2.md` (43 → 77).
  - P3 1813e81 — P13 deck + note + `checks/check-problems13.py` (26 → 38).
  - P4 0e15f22 — P14 deck + note + `checks/check-problems14.py` (25 → 37).
- b03e488 — octopus merge of P1–P4 onto 260ff3c (no conflicts; disjoint files).
- Integration (shared surfaces) and this report: see the head commit named in the pointer.

## Per package

- **P1 (L13).** Every plan row implemented in plan order; one logical step per page; row minutes and section sums unchanged (2/18/25/20/25 = 90). Note rebuilt as 63 paired articles with child pace lines. L13 S26b's L12 rate-identity locators updated to current L12 IDs/pages (S12a–S15b, pp18–25). Provenance locator → S05a p6. `figures/*.png` and `check-elbo.py` unchanged.
- **P2 (L14).** Every §5 row implemented, no extra splits; note 77 articles, pace to 90; check script follows the new ID list (25 checks pass, all numeric asserts and mutations kept). No image changed.
- **P3 (P13).** All rows implemented with planned titles; historical quotes verbatim and in source order (notes for p4, p6, p7, p8, p27); no answer before either work pause (S06 4, S18 4). Check script adapted and extended with the S22a marginal check.
- **P4 (P14).** All rows implemented; self-contained L13 ELBO recall card S07b; pauses S10 3, S17 5; check script adds ID-sequence, pace and pause asserts. Exam quotes verbatim across S04a, S04b, S06a, S06b, S07a, S08a; solution quoted in S18.
- **Integrator.** Leaf/series/root OUTLINEs; cross-deck note references; L12 line locators in the L13 note set to div lines (452/467/482/492/501/513/523/550; they were the comment lines one above); two note headings matched to the deck ("Questions?", L13 p63, P14 p37); W11–W12 completion label only in `05-information-bottleneck/OUTLINE.md` and the series row.

Cross-deck note references updated in integration (verified against the final decks):
- L14 note header: ELBO identity → `lecture13-variational-inference.html`, slide 26, S16.
- L14 note: two-state example → Lecture 13 slide 29 (S18); scalar VAE → slides 44–46.
- P14 note: `lecture13-variational-inference.html`, slides 18–32, S12a–S20b; identity slide 26, S16.

## Slide mapping

Baseline ID → final page(s). All final IDs descend from exactly one baseline ID; no slide removed, none moved across sections.

### L13 — `lecture13-variational-inference`

| slide ID | old page | new page | split or moved |
|---|---|---|---|
| S01 | 1 | 1 | kept |
| S02 | 2 | 2 | kept |
| S03 | 3 | 3 | kept |
| S04 | 4 | 4–5 | split → S04a, S04b |
| S05 | 5 | 6–7 | split → S05a, S05b |
| S06 | 6 | 8–9 | split → S06a, S06b |
| S07 | 7 | 10–11 | split → S07a, S07b |
| S08 | 8 | 12–13 | split → S08a, S08b |
| S09 | 9 | 14–15 | split → S09a, S09b |
| S10 | 10 | 16 | kept (moved by earlier splits) |
| S11 | 11 | 17 | kept (moved by earlier splits) |
| S12 | 12 | 18–19 | split → S12a, S12b |
| S13 | 13 | 20–21 | split → S13a, S13b |
| S14 | 14 | 22–23 | split → S14a, S14b |
| S15 | 15 | 24–25 | split → S15a, S15b |
| S16 | 16 | 26 | kept (moved by earlier splits) |
| S17 | 17 | 27–28 | split → S17a, S17b |
| S18 | 18 | 29 | kept (moved by earlier splits) |
| S19 | 19 | 30 | kept (moved by earlier splits) |
| S20 | 20 | 31–32 | split → S20a, S20b |
| S21 | 21 | 33 | kept (moved by earlier splits) |
| S22 | 22 | 34 | kept (moved by earlier splits) |
| S23 | 23 | 35–36 | split → S23a, S23b |
| S24 | 24 | 37–38 | split → S24a, S24b |
| S25 | 25 | 39–40 | split → S25a, S25b |
| S26 | 26 | 41–42 | split → S26a, S26b |
| S27 | 27 | 43–44 | split → S27a, S27b |
| S28 | 28 | 45 | kept (moved by earlier splits) |
| S29 | 29 | 46 | kept (moved by earlier splits) |
| S30 | 30 | 47–48 | split → S30a, S30b |
| S31 | 31 | 49–51 | split → S31a, S31b, S31c |
| S32 | 32 | 52–53 | split → S32a, S32b |
| S33 | 33 | 54–55 | split → S33a, S33b |
| S34 | 34 | 56–57 | split → S34a, S34b |
| S35 | 35 | 58–59 | split → S35a, S35b |
| S36 | 36 | 60–61 | split → S36a, S36b |
| S37 | 37 | 62 | kept (moved by earlier splits) |
| S38 | 38 | 63 | kept (moved by earlier splits) |

### L14 — `lecture14-gaussian-vae-diffusion`

| slide ID | old page | new page | split or moved |
|---|---|---|---|
| S01 | 1 | 1 | kept |
| S02 | 2 | 2 | kept |
| S03 | 3 | 3 | kept |
| S04a | 4 | 4 | kept |
| S04b | 5 | 5 | kept |
| S05 | 6 | 6–7 | split → S05a, S05b |
| S06 | 7 | 8–9 | split → S06a, S06b |
| S07 | 8 | 10–11 | split → S07a, S07b |
| S08 | 9 | 12–14 | split → S08a, S08b, S08c |
| S09 | 10 | 15 | kept (moved by earlier splits) |
| S10 | 11 | 16–17 | split → S10a, S10b |
| S11 | 12 | 18–19 | split → S11a, S11b |
| S12 | 13 | 20–21 | split → S12a, S12b |
| S13 | 14 | 22 | kept (moved by earlier splits) |
| S14 | 15 | 23–24 | split → S14a, S14b |
| S15 | 16 | 25–26 | split → S15a, S15b |
| S16 | 17 | 27–28 | split → S16a, S16b |
| S17 | 18 | 29–30 | split → S17a, S17b |
| S18 | 19 | 31–33 | split → S18a, S18b, S18c |
| S19 | 20 | 34–35 | split → S19a, S19b |
| S20 | 21 | 36–37 | split → S20a, S20b |
| S21 | 22 | 38 | kept (moved by earlier splits) |
| S22 | 23 | 39–41 | split → S22a, S22b, S22c |
| S23 | 24 | 42–43 | split → S23a, S23b |
| S24 | 25 | 44–46 | split → S24a, S24b, S24c |
| S25 | 26 | 47–48 | split → S25a, S25b |
| S26 | 27 | 49–50 | split → S26a, S26b |
| S27 | 28 | 51 | kept (moved by earlier splits) |
| S28 | 29 | 52–53 | split → S28a, S28b |
| S29 | 30 | 54–55 | split → S29a, S29b |
| S30 | 31 | 56–57 | split → S30a, S30b |
| S31 | 32 | 58 | kept (moved by earlier splits) |
| S32 | 33 | 59–60 | split → S32a, S32b |
| S33 | 34 | 61–62 | split → S33a, S33b |
| S34 | 35 | 63–64 | split → S34a, S34b |
| S35 | 36 | 65–67 | split → S35a, S35b, S35c |
| S36a | 37 | 68 | kept (moved by earlier splits) |
| S36b | 38 | 69–70 | split → S36b1, S36b2 |
| S37 | 39 | 71 | kept (moved by earlier splits) |
| S38 | 40 | 72–73 | split → S38a, S38b |
| S39 | 41 | 74–75 | split → S39a, S39b |
| S40 | 42 | 76 | kept (moved by earlier splits) |
| S41 | 43 | 77 | kept (moved by earlier splits) |

### P13 — `problems13-ternary-rate-distortion`

| slide ID | old page | new page | split or moved |
|---|---|---|---|
| S01 | 1 | 1 | kept |
| S02 | 2 | 2 | kept |
| S03 | 3 | 3 | kept |
| S04 | 4 | 4–5 | split → S04a, S04b |
| S05a | 5 | 6 | kept (moved by earlier splits) |
| S05b | 6 | 7 | kept (moved by earlier splits) |
| S06 | 7 | 8 | kept (moved by earlier splits) |
| S07a | 8 | 9–10 | split → S07a1, S07a2 |
| S07b | 9 | 11–12 | split → S07b1, S07b2 |
| S08 | 10 | 13–14 | split → S08a, S08b |
| S09a | 11 | 15 | kept (moved by earlier splits) |
| S09b | 12 | 16 | kept (moved by earlier splits) |
| S10 | 13 | 17–18 | split → S10a, S10b |
| S11 | 14 | 19 | kept (moved by earlier splits) |
| S12 | 15 | 20–21 | split → S12a, S12b |
| S13 | 16 | 22–23 | split → S13a, S13b |
| S14 | 17 | 24 | kept (moved by earlier splits) |
| S15 | 18 | 25 | kept (moved by earlier splits) |
| S16 | 19 | 26 | kept (moved by earlier splits) |
| S17 | 20 | 27–28 | split → S17a, S17b |
| S18 | 21 | 29 | kept (moved by earlier splits) |
| S19 | 22 | 30–31 | split → S19a, S19b |
| S20 | 23 | 32–33 | split → S20a, S20b |
| S21 | 24 | 34–35 | split → S21a, S21b |
| S22 | 25 | 36–37 | split → S22a, S22b |
| S23 | 26 | 38 | kept (moved by earlier splits) |

### P14 — `problems14-star-variational-bound`

| slide ID | old page | new page | split or moved |
|---|---|---|---|
| S01 | 1 | 1 | kept |
| S02 | 2 | 2 | kept |
| S03 | 3 | 3 | kept |
| S04 | 4 | 4–5 | split → S04a, S04b |
| S05 | 5 | 6 | kept (moved by earlier splits) |
| S06 | 6 | 7–8 | split → S06a, S06b |
| S07 | 7 | 9–10 | split → S07a, S07b |
| S08a | 8 | 11 | kept (moved by earlier splits) |
| S08b | 9 | 12–13 | split → S08b1, S08b2 |
| S09 | 10 | 14 | kept (moved by earlier splits) |
| S10 | 11 | 15 | kept (moved by earlier splits) |
| S11 | 12 | 16 | kept (moved by earlier splits) |
| S12 | 13 | 17–18 | split → S12a, S12b |
| S13 | 14 | 19–20 | split → S13a, S13b |
| S14 | 15 | 21–22 | split → S14a, S14b |
| S15 | 16 | 23–24 | split → S15a, S15b |
| S16 | 17 | 25–26 | split → S16a, S16b |
| S17 | 18 | 27 | kept (moved by earlier splits) |
| S18 | 19 | 28 | kept (moved by earlier splits) |
| S19 | 20 | 29 | kept (moved by earlier splits) |
| S20 | 21 | 30–31 | split → S20a, S20b |
| S21a | 22 | 32–33 | split → S21a1, S21a2 |
| S21b | 23 | 34 | kept (moved by earlier splits) |
| S22 | 24 | 35–36 | split → S22a, S22b |
| S23 | 25 | 37 | kept (moved by earlier splits) |

## Deviations from the plan (layout only; no content lost)

- **L13 —** none beyond one-step-per-page layout choices.
- **L14 S04a:** the "Point:" line touched the brand footer; added the existing `gv14-tight` class to its Recall card. No type shrunk, no new CSS. New SVG marker IDs use the `c13b-` prefix.
- **L14 S39b:** draft line replaced by "Fixed $q$: no encoder parameters to train", because the draft claim had no support in the cited sources. S40 keeps its C label.
- **P13 S04b:** Hamming loss is a display formula rather than a card (the card overflowed p5).
- **P13 exam hint:** moved from S17a to S17b, still labelled "Adapted".
- **P14 S07a:** joint law $q(x^{(0)})\,q(x^{(1:N)}\mid x^{(0)})$ inline instead of an underbraced display (display hit the footer).
- **P14 S08a:** Row 1/2/3 labels ("labels ours", cited) in a grid under the verbatim target; beside it they ran past the right edge.
- **P14 S20b:** $\mathcal L(\theta)=R-K_2-K_{\text{prior}}$ as an inline "Together:" line instead of a second display.
- **P14 S21a1/S21a2:** added CSS arrow diagrams (forward star, model chain), labelled illustrative, inside the scoped block.
- **P14 note:** adds the plan's sources E21 (S07b) and E17 (S08b2).

## Plan issues

1. **L13 S06b (plan row S06), unsourced:** the slide line "Not \"never computable\": finite $z$ gives a sum; linear-Gaussian cases can be tractable" (`lecture13-variational-inference.html:272`; note p9 Scope paragraph). The finite-sum half is immediate; the linear-Gaussian half has no source among E01–E24. Options: add a source, cut to the finite-sum half, or keep as a labelled remark. Left as planned pending your decision.
2. **L14 S28b Ho et al. Fig. 2 wording:** the slide cite reads "Figure 2 (cropped; external key)" while `figures/PROVENANCE-P2.md` says "unedited". The image is a crop with no pixel, label or arrow changed, so both are true; tell me if you want one wording in both places.

## Unsourced facts found

- L13 S06b linear-Gaussian tractability (plan issue 1). No others reported by packages or found in integration.

## Parent plan-v8 C28 cleanup (done; no parent commit)

- Pre-check: all 41 local and 11 remote tips equal plan-v8 §3; remote parent ce7bf42. 31 refs are ancestors of the parent; the 10 non-ancestors are single commits whose files were integrated: c5-p1..p6 (on ec58509, into W5–W8 ba207c8) and w13-p1..p4 (on 56d4896, into e9511ee).
- Bundle before any deletion: `/workspace/extra/slides-wt/cleanup/infotheory-refactor-completed-2026-12-23.bundle`, 229324438 B, sha256 `8807208f8a0621f19f0e8958a3aa859c474ff58fc4ab432d3883587d203a717b`; `git bundle verify` ok (complete history); list-heads equal the 41 expected name/tip pairs.
- Worktrees removed (31, no `--force`, each clean including ignored files): it1, it4, it5, it9, it11, it13, c1, c4, c5, c9, c11, c1-p1..p4, c11-p1..p4, it11-p1..p4, it9-p1..p4, it13-p1..p4.
- Remote: 11 branches deleted in one atomic push, each with `--force-with-lease=<expected tip>`; `fetch --prune` cleared tracking refs. Local: 41 branches deleted by compare-and-delete (`git update-ref -d <ref> <tip>`).
- After: remote infotheory heads are the parent (ce7bf42) and this child; main 0f51132; PR 86 open, unmerged, head ce7bf42.
- Retained: worktree/branches c13 (this child) and c13-p1..p4 until approved parent integration (then removed under C28 with a fresh bundle). Unrelated `infotheory-lectures-04-08-math-detail` untouched.

## Checks

- `lint-deck.py`: ok on all 8 HTML files.
- `outline-lint.py`: 0 stale/missing pointers (7 pre-existing warnings elsewhere). Semantic pointer check over the leaf: 66 ok; the one flag is the cross-folder L12 pointer (`:467`), checked by hand to be S12b's div line.
- Numerical suites: `check-elbo.py`, `check-gaussian-diffusion.py`, `check-problems13.py`, `check-problems14.py` all pass.
- Note pairing (all four): one article per slide, ID and h2 number equal page, titles equal; pace monotone, ending 90/90/40/40; work pauses P13 4+4, P14 3+5 unchanged.
- Print scale vs ce7bf42: L13/L14 960×540, p1_yMax 439.69, median_minX 43.44; P13/P14 411.08 / 43.44 — identical to baseline.
- Deck width n=0 and print width docSW=1280 on all four; live footer: no overlap on any page.
- Narrow notes: `note-narrow` at 415 px n=0 and no internal scroll containers in all four notes.
- Protected diff vs ce7bf42: only `06-vae-diffusion/`, the four OUTLINEs (leaf, W11 leaf status, series, root) and `log/` changed.
- **Visual scope:** all 215 main pages rendered at `-r 60` and inspected (L13 63, L14 77, P13 38, P14 37): no overflow, clipping, footer overlap, raw TeX, KaTeX error or broken image; Contents matches dividers; `.slide-num` totals 63/77/38/37. Every in-deck and cross-deck "slide/page N" reference in the notes checked against the final slide order. Integration edits after the render (OUTLINE text, note references, two note headings) do not change any main page.
- Minor, left as is: L14 S33a cites "(Ho et al. Eqs. 6–7)" inline without a cite footer; P13 S07a title sits slightly low (inline math); L14 S04a "Point:" line clears the footer by a small margin.

## Record copies

Copied unchanged into the tracked record with this push: child job/requests/evidence (refreshed); parent plan-v8 (frozen) and parent job/requests/evidence (refreshed).
