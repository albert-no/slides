# work-r3 — 2026-12-24-privacy-w12-w13 (folder 5, W12–W13)

**Branch** `2026-12-24-privacy-w12-w13`, continued from reviewed head `866d789`. Baseline `4de94830001d4374458fc999c4bdd4bfa26a865d`. Plan: `plan-v2.md`. Review: `review-r2.md`. **Report head** is the commit that adds this file; the pointer message gives its SHA. No rewrite, no force push, no PR, no merge. The parent stays at `4de9483`. Folder 6, folder-1 F09 and parent integration remain held. `work-r1.md` and `work-r2.md` are unchanged.

## Commits since `866d789`

| SHA | Purpose |
|---|---|
| `1c1ced5` | Log only: `review-r2.md` copied unchanged; `job.md` and `evidence.md` refreshed. |
| `7aa282d` | Content and outlines: F04, F10, F14, F16, F17 (below). Files: W13 lecture deck and note, W12 problems deck and note, leaf `05-data-removal/OUTLINE.md`, root `OUTLINE.md`. No check script changed. |
| (report head) | Log: this file. `job.md`, `requests.md` and `evidence.md` are byte-identical to the working folder. |

## Findings

| Finding | Disposition |
|---|---|
| **F04** sufficient-noise qualification | Fixed. W13 lecture S07 (p8) now reads "Common Gaussian noise calibrated to the residual bound: release laws $(\varepsilon,\delta)$-close". The S07 note says the common public scale satisfies the previously taught sufficient Gaussian bound for the residual, on that bound's stated range of $\varepsilon$ and $\delta$. Nothing new on the main slide beyond the wording. |
| **F16** harmonic-mean zero case | Fixed. W13 lecture S32b (p35): the formula is stated "for all $m_k \in (0,1]$", and the line below now reads "Any zero component gives Model Utility zero (continuous extension)". The "higher is better" statement stays in the highlight. The S32b note gives the positive-domain formula, the zero-component convention (with the transformed truth ratio as an example of a component that can be zero), and keeps the near-zero intuition for positive components. Time is still 1.5 min. |
| **F17** historical formula is $\theta_I$ | Fixed. In the W12 problems S16 note, the source sentence now reads "The original displayed formula uses the full-data Hessian, so it is $\theta_I$ in our notation; the retained-Hessian Newton step $\theta_N$ is different." The historical quote stays labelled with `exam/hw4.tex` lines 275–279, and that source file is not touched. The message line now reads "…estimates $\theta_r$; it need not equal it." |
| **F10** sixth body element | Fixed. The S18a highlight is removed (W12 problems p20). The five rows (Update, Premises 1–3, Conclusion) and their sizes are unchanged. The note keeps the explanation. Minutes stay 0.5 + 0.5. |
| **F14** slide-start anchors | Fixed. Every inline anchor now points to its `<div class="slide" data-slide-id=…>` line, recomputed by script from the slide tags at this head. Range ends follow the established convention: the line before the next slide's `<div>`. Changed lines: leaf lines 55 (W12 lecture), 67 (W12 problems) and 79 (W13 lecture), and root rows 177–178. Two examples: W12 theorem `:623`, W13 TOFU Fig. 1 `:959`. The W13 problems line 90 anchors were already correct and are unchanged. The W12 problems section-table ranges for P4(b), P4(c) and Synthesis move up by one line (`:313-439`, `:442-538`, `:541-579`) because the S18a highlight line was removed. All other section-table ranges are unchanged. |

I disagree with none of the findings. The TOFU normalization decision is accepted as recorded in review-r2. The S32a note is unchanged.

## Counts and timing

The counts, IDs, splits and minutes are unchanged from work-r2:

| Deck | Pages | Notes | Min |
|---|---|---|---|
| W12 lecture | 56 | 56 | 120 |
| W12 problems | 32 | 32 | 60 |
| W13 lecture | 57 | 57 | 120 |
| W13 problems | 28 | 28 | 60 |
| **Total** | **173** | **173** | **360** |

The built tree is unchanged at 1060/1060/2340, and the integrated parent totals stay at 887/887/1980. Timing coverage, both automated and manual, is the same as in work-r2: per-row, section and elapsed minutes are asserted by all four check scripts.

## Checks (at `7aa282d`)

- `scripts/lint-deck.py`: `ok` on all 8 HTML files.
- The four check scripts (`python3 -I`) all print ALL PASS:

  | Check script | PASS lines (excluding "ALL PASS") |
  |---|---|
  | W12 lecture | 53 |
  | W12 problems | 58 |
  | W13 lecture | 63 |
  | W13 problems | 49 |

- `scripts/outline-lint.py`: 0 stale or missing pointers in this environment, and 7 inherited warnings. The reviewer's `courses/trustworthy-ai/OUTLINE.md:333` environment-only error is untouched.
- Beyond lint, I spot-checked every changed anchor against the slide tags.
- Bottom slack on the changed decks: 0 SCROLL in both W12 problems and W13 lecture. Per changed slide:

  | Slide | Slack |
  |---|---|
  | W12 problems S18a | 207 px |
  | W13 lecture S07 | 30 px |
  | W13 lecture S32b | 89 px |

- `live-footer.sh` is ok on all pages of both decks.
- `note-narrow.sh` at 415 px: 0 unclipped overflows in both changed notes.
- Artifact sweep: clean. The only hits are the known false positives: the KaTeX config line and one ordinary W12 note sentence.

## Render coverage (`-r 60`)

- W12 problems: p19–21 rendered; I read p20 (S18a) and p21 (S18b).
- W13 lecture: p7–9 and p34–36 rendered; I read p8 (S07), p34 (S32a) and p35 (S32b).
- No overflow, overlap, clipping or KaTeX error on any of these pages.
- The changed notes (W13 S07/S32b, W12 problems S16) pass lint and the narrow-width check.

## Unverified facts

None added. F04 reuses E07/E19, F16 is the definitional repair from E21, and F17 restates `hw4.tex` lines 275–279 (E04/E22).

## Not touched

Check scripts, folders 1–4 and 6, folder-1 F09, the archive, exams, `reference/`, `scripts/`, `courses/privacy/OUTLINE.md`, `courses/privacy/lectures/OUTLINE.md` (no count or anchor changed there), `courses/trustworthy-ai/OUTLINE.md`, parent logs, `main`.
