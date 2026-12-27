# Work report: round 3

job: 2026-12-27-trustworthy-ai-lec02-privacy · plan: plan-v4.md · review: review-r2.md

## Branch and commits

Branch `2026-12-27-trustworthy-ai-lec02-privacy`. The reviewed head was `683163c845e1ffe537bae659bf0901bfe06078f6`.

| Commit | Content |
|---|---|
| `c45a077484368c0af9291f5cee1188575dcb36e2` | Content and log copies: main S36a, the paired note S36a, anchor shifts in the course and root OUTLINE, `review-r2.md` copied unchanged, and refreshed `job.md` and `evidence.md` (E26). `requests.md` was already identical. |
| next commit | This report. The pointer gives its SHA. |

No other slide, demo, tech frame, lecture, `reference/`, `scripts/`, `backup/` or parent record changed. No frozen file was edited, and `audit-r2/` was not copied.

## Dispositions

| ID | Disposition |
|---|---|
| F12 | Fixed with the review's wording. Main S36a highlight: "ε limits how much **one answer** can change the probability of each report." Note S36a Explanation: "…so one respondent's answer can change the probability of a given report by a factor of at most 3." The one-answer, one-report scope line is kept. No odds lesson was added. The note's existing posterior-odds paragraph and its "not log-odds" bullet are in the S33a article, not S36a, and were not touched. |
| F13 | Fixed. A visible key, **"Bars: chance of reporting yes"**, sits between the "What ε ≈ 1.10 caps" heading and the bars. The labels "true yes" and "true no", 75% / 25%, ×3 and the ratio caption are unchanged, and type sizes are unchanged. The note Explanation now names the same event: "the 75/25 bars, which show the chance of reporting yes when the true answer is yes and when it is no". |

## Counts and anchors

58 frames, 80.0 min. Pages and blocks are unchanged from work-r2: A 1–7, B 8–24, C 25–37, D 38–47, E 48–57, Close 58. The key adds one source line to S36a, so every lec02 anchor after line 1100 moved by +1. Examples: S36b `:1119`, S52 `:1460`, S61b `:1834`, S69 `:1911`; the section ranges moved too (C ends `:1285`, D `:1286`–`:1635`, E `:1636`–`:1910`). The root OUTLINE δ pointer is now `:1119` and DP-SGD is `:1460`. The (ε,δ) pointer `:1050` and the randomized-response pointer `:526` do not change.

## Checks

- `lint-deck.py`: ok on the main deck and the note. `find-wordy.py` on the main deck: no flags.
- Main and note: 58 IDs each, in the same order, no duplicates. The Message minutes total 80.0.
- `outline-lint.py`: 0 stale or missing pointers (the same 5 warnings, outside this job). A script confirmed that every pointer in the lec02 section is a slide-comment line or the last line of a range.
- Renders at `-r 60`, read: p32 (S36a) shows the key, bars and highlight with no overlap or overflow; neighbours p31 and p33 are unchanged and clean.
- Note at 430 px: 0 unclipped horizontal overflows.
