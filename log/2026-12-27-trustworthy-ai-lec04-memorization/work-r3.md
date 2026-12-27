# Work report: round 3

job: 2026-12-27-trustworthy-ai-lec04-memorization · plan: plan-v4.md (inherits plan-v3.md, plan-v2.md) · review: review-r2.md

## Commits

| Commit | Content |
|---|---|
| `f147043` | Log copy: `review-r2.md`, `plan-v4.md`, unchanged. |
| `3a6e3b8` | Round-3 content: `courses/trustworthy-ai/lec04tech.html` only (+2 −5). |
| next commit | This report plus refreshed `job.md`, `requests.md`, `evidence.md`. The pointer gives its SHA. |

Main deck, note, checker, generator, figures and data are unchanged. No OUTLINE, `reference/`, `scripts/`, `backup/`, other lecture or parent record changed. `audit-*` folders were not copied.

## F08

| Frame | Change (current lines) | Body elements |
|---|---|---|
| S12b p11 (`lec04tech.html:267–279`) | Removed the intro "Target A B C D. The search found two of the four outputs." and the trailing muted "Toy tokens; the four masses sum to 1." The target is marked inside the table: first row reads "**A B C D** (target)" (`:272`). "the four masses sum to 1" moved into the attribution line (`:277`), which still marks the fixture illustrative. Table data unchanged: .40/.30/.20/.10, edits 0/1/2/4, found yes/no/yes/no. | header + 4 rows = 5 |
| S12c p12 (`lec04tech.html:281–292`) | Removed the intro "Add each tolerance's outputs: all of them, then only those found." Table (b 0/1/2; true .40/.70/.90; found .40/.40/.60) and the qualifier "$\hat p_b = 0$ is no upper bound: the search may have missed everything." kept. | header + 3 rows + qualifier = 5 |

No type, spacing or table styling changed. Neighbours S12 and S13a untouched.

## Sequences

Main 56 frames, 80.0 min, unchanged. Note 56 entries, unchanged. Tech 16 frames, order and IDs unchanged: S01 p1 · S02 p2 · S03 p3 · S05 p4 · S06 p5 · S16 p6 · S17 p7 · S11a p8 · S11b p9 · S12 p10 · S12b p11 · S12c p12 · S13a p13 · S13b p14 · S14 p15 · S15 p16. Retired: S04, S07–S10.

## Plan issues

None.

## Checks

- `lint-deck.py`: ok on main, note and tech.
- `check-lec04-memorization.py`: `OK: lec04 data, toy fixtures, subset bound, main/note parity (56 frames, 80.0 min), tech IDs, distinctions`. No checker change was needed; its "is no upper bound" assertion still passes.
- Parity script: main == note, 56/56, 80.0 min, no duplicate IDs.
- Renders at `-r 60`, read: tech p10 (S12), p11 (S12b), p12 (S12c), p13 (S13a). Target marked in the table, qualifier fully visible, ordinary body scale, no overflow or overlap.

## Shared-surface handoff (changes against work-r2; everything else in the work-r2 section stands)

Main-deck anchors are unchanged. Tech line anchors from S12c onward moved up by 3 (S12b by 0, S12c by 2):

| Tech frame | work-r2 line | current line |
|---|---|---|
| S01 – S12b | 37, 49, 82, 112, 144, 159, 174, 216, 232, 253, 267 | unchanged |
| S12c | 283 | 281 |
| S13a | 298 | 295 |
| S13b | 329 | 326 |
| S14 | 357 | 354 |
| S15 | 389 | 386 |
| counter `1 / 16` | 395 | 392 |

- Root lookup row: formal range becomes `courses/trustworthy-ai/lec04tech.html:216-353` (was `:216-356`).
- Count locations: main `1 / 56` (`lec04-memorization.html:1529`), tech `1 / 16` (`lec04tech.html:392`), note intro "56 slides, 80 minutes" (`lec04-memorization-note.html:24`).
- Course rows 43 and 78, the leaf section and the external references: as in work-r2. `backup-governance-note.html:72` still needs a parent decision.
