# work-r1 — 2026-12-24-privacy-w14 (folder 6, W14)

**Branch** `2026-12-24-privacy-w14` from baseline `260bfc05ac08de7e5dde9de08ffc5b4107cf2f15`. Plan: `plan-v1.md`. **Report head** is the commit that adds this file; the pointer message gives its SHA. No PR, no merge, no rebase, squash or force push. The parent stays at `260bfc0`.

## Commits

| SHA | Purpose |
|---|---|
| `17e5770` | Log init (pushed earlier). |
| `90823c0` | Leaf `06-agent-privacy/OUTLINE.md` stub ("in build"). |
| `f79cadf` | P1 lecture: `w14-agent-privacy.html`, note, `checks/check-w14-agent-privacy.py`, `figs/` (Fig. 3 crop, InferPriv bar script and data). |
| `7d565fb` | P2 problems: `w14-problems.html`, note, `checks/check-w14-problems.py`. |
| `84e351c` | **ID-only**: adds `data-slide-id` to the 4 HTML files and changes nothing else. 180 lines changed, each differing only by the attribute (verified by script); 54/54/36/36 IDs, deck and note sequences identical. |
| `89fb56d` | Checks only: both check scripts now also require `data-slide-id` on every slide and article, equal to the comment IDs (2 files, 4 lines). |
| `a8e0470` | P3 outlines: leaf 06 index and the three ancestor surfaces (below). |
| (report head) | Log: this file. `job.md`, `requests.md`, `evidence.md` and `plan-v1.md` are byte-identical to the working folder. |

P1 and P2 were built by two subagents in separate worktrees (class prefixes `wa-` and `wp-`) and merged by me; IDs, outlines and verification were done in the main session.

## Mapping and counts

No splits, merges or moves: every plan row is one page in plan order (lecture S01–S54 → p1–54, problems S01–S36 → p1–36). Every row's minutes equal plan-v1 (90 rows checked).

| Deck | Pages | Notes | Min | Sections |
|---|---|---|---|---|
| W14 lecture | 54 | 54 | 120 | 45 / 35 / 20 / 20 |
| W14 problems | 36 | 36 | 60 | 20 / 20 / 15 / 5 |
| **Total** | **90** | **90** | **180** | |

Built tree 1150/1150/2520; integrated totals unchanged at 1060/1060/2340.

## P3 outlines

- **Leaf** `06-agent-privacy/OUTLINE.md`: status "built, in review", explicitly not approved or integrated; sources, notation, files, counts, ID convention, checks, figures, two section tables and key anchors. Every anchor is the slide's `<div class="slide" data-slide-id=…>` line; ranges end on the line before the next slide (the last on the final slide's closing `</div>`).
- **`courses/privacy/lectures/OUTLINE.md`**: folder 5 → approved (review-r3) and integrated; folder 6 → built, in review, not approved; week 14 row lists both decks. Totals paragraph now separates integrated weeks 1–13 (1060/1060/2340) from W14 built/in review (90/90/180) and the built tree (1150/1150/2520). The inherited "4 × 90 = 360" is replaced with "2 × 120 + 2 × 60 = 360".
- **`courses/privacy/OUTLINE.md`**: folder-map sentence and status rows (folder 5 approved/integrated, folder 6 built/in review).
- **Root `OUTLINE.md`**: privacy summary, folder 5 "(active, approved)", folder 6 entry, "in review" dropped from the two W12–13 lookup rows, two W14 lookup rows added.
- Not touched: the folder 1–5 leaves (including the 05 leaf's historical status line) and the `courses/trustworthy-ai/OUTLINE.md` absolute-path reference.
- `outline-lint.py`: 0 stale or missing pointers, 7 inherited warnings. The linter's extension list lacks `.json`, so the leaf names the bar data file in words instead of by path.

## Checks (at `a8e0470`)

- `scripts/lint-deck.py`: `ok` on all 4 HTML files.
- Check scripts (`python3 -I`): both ALL PASS, with 48 (lecture) and 60 (problems) PASS lines, excluding the ALL PASS line. They assert the page and article counts, ID/title/order pairing, `data-slide-id`, per-row/section/elapsed minutes, `1 / N`, and every slide number (exact fractions).
- `bt2.sh`: 0 SCROLL on both decks. Smallest slack: lecture S09 6 px, S10 9, S12 18, S32 25; problems S13 10, S31 24, S32 32, S28 41.
- `live-footer.sh`: ok, 0 issues on both decks. `note-narrow.sh` at 415 px: 0 unclipped overflows in both notes.
- Arithmetic re-derived independently of the workers: precision 8/10 = 80%, recall 8/12 ≈ 66.7%; 30% − 10% = 20 pp; σ(log ¼) = 1/5 and w = 0.4; problems S22 weights 1.5/0.5 average 0.5 while GA gives 0; S31 with β = 1, p_θ = 0.1, p_ref = 0.4: 2G ≤ 2.5G, loss-scale terms 4G and 5G; part (c) proof chain.
- Exam provenance re-read: `courses/privacy/exam/final26.tex` lines 196–221 and 248 (original title, part (b) "uniform bound", part (c) "as π → 0", ρ at line 248).

## Render coverage (`-r 60`)

All 54 lecture and 36 problem pages rendered and read once. No overflow, overlap, clipping or KaTeX error. The S12 crop shows the Fig. 3 left panel only, with axes, logit label and legend intact.

Minor cosmetics, not changed (preference-level, all within budget): problems p12 and p34 have a text line close under the boxes; lecture S28 and S29 reply-box text is top-aligned; problems p7 has some empty space inside its box.

## Deviations (my authority)

- Problem titles: S08 "Attempt (a): Two Chain-Rule Pieces", S16 "Attempt (b): Chain Rule, Then Norms", S26 "Attempt (c): Four Blanks", S31 "Check the Bound at a Finite Probability" (plan: "…at a Finite p"). Note-divider titles carry the "01 ·" section numbers shown on the slides. Lecture titles match the plan.
- Fig. 3 keeps the source's own legend labels (Baseline, Search, Search + Reason); the S11 panels and the note use the same three names.
- Scoped CSS: `.wa-*` (lecture, e.g. `.wa-body`, `.wa-bars`) and `.wp-*` (problems) only.

## Plan issues (for slides-review)

1. **Problems S04 repair count.** S04 follows the plan row: "Two wording repairs" (title, pointwise envelope) and part (d) omitted. The deck makes two further labelled adaptations: S24 states the part (c) bound for every $p_\theta > 0$ instead of "as π → 0", and S25 identifies the exam's $g_{\mathrm{NPO}}$ as half the loss term's gradient. The note's adaptation paragraph counts three repairs plus the part (c) wording. Should S04 list all adaptations, or stay at two wording repairs as planned? I did not change the plan's point.
2. **Lecture S46 recall** reads "Recall (W1, W3): DP bounds one individual's contribution at a stated ε." Please confirm this matches the integrated W1/W3 statements; I did not re-read those decks in this job.
3. **Problems S06 Zhang Eq. 3 citation** is reused from the W13 deck (folder 5, approved). I did not re-check it against the paper in this job.
4. **Problems S32 β remark** (the bound tends to 0, stays at G/p_ref, or grows as p_θ → 0 for β > 1, = 1, < 1) is our calculation from the part (c) bound, not a source statement.
5. **ρ notation** follows `final26.tex:248`, so P2 does not deviate from the exam here.

## Unverified facts

None added beyond issue 3 above. All lecture numbers come from E03/E04/E07–E09 (Lermen Fig. 3, InferPriv Table 1: Direct@5 0.9%, Inferential1@5 control-adjusted 14.6 pp, completeness 90.2%), and the worked arithmetic is our calculation (E13), asserted in the check scripts.

## Not touched

Folders 1–5 decks, notes and leaves; exams; archive; `reference/`; `scripts/`; `courses/trustworthy-ai/OUTLINE.md`; parent logs; `main`.
