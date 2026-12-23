# work-r1 — 2026-12-23-infotheory-w09-w10-clarity (plan-v1)

Branch `2026-12-23-infotheory-w09-w10-clarity`, baseline `15358ea`. There is no PR and no merge. The parent branch and PR 86 stay at `15358ea`; W11–W14 are untouched.

## Commits (after `15358ea`)

| Step | Commit | State |
|---|---|---|
| Record: plan-v1, child job/requests/evidence, parent job/requests/evidence, W5–W8 job.md | `d64b61f` | pushed earlier |
| P1 lecture09 36 → 65 | `7547ebe` | pushed with this report |
| P2 lecture10 43 → 74 | `97a11b2` | pushed with this report |
| P3 problems09 24 → 34 | `fe80809` | pushed with this report |
| P4 problems10 20 → 32 | `d9c4472` | pushed with this report |
| Merge of P1–P4 | `e85bc4f` | pushed with this report |
| Integration: outlines, PROVENANCE, L09 note attribution | `d7d1f93` | pushed with this report |
| Record: this report | the commit in the pointer | pushed, in review |

Content diff: `git diff 15358ea d7d1f93 -- courses OUTLINE.md`. It touches the 8 W9–W10 HTML files, the 4 topic check scripts, `figures/PROVENANCE.md`, the W9–W10 leaf `OUTLINE.md`, the series `lectures/OUTLINE.md`, the W5–W8 leaf status line and the root `OUTLINE.md`. `reference/`, `scripts/`, all figure image files and all other decks are unchanged; no PNG/JPG/SVG file is in the diff. The living files (child and parent job/requests/evidence, W5–W8 job.md) and plan-v1 are byte-identical to slides-review's copies, so this record commit adds only this report.

## Packages

Four parallel workers, one per deck/note pair, each in its own worktree and with its own CSS prefix. I merged them and did the shared surfaces myself.

Every §5 row is implemented with its listed child IDs, order and minutes, including the planned nested splits (L10 S24a1/a2, S29a1/a2, S29b1/b2; P09 S05b1/b2, S10a1/a2; P10 S06a1/a2). No extra split was needed. Deck IDs = plan §5 IDs on all four decks (65/74/34/32); no ID is missing or extra.

**Title differences from the plan's proposed titles** (deck comment, h2, note comment and note h2 agree in each case):

- L09 S06b: «Product Marginals Do Not Make All Reused Pairs Independent» → «Reused Examples Need Not Give Independent Pairs». The claim is unchanged.
- L10 S15b: «… Under Q₀» is typeset as `$Q_0$`.
- P09 S18b: «The Effective Squared-Error Budget Is (D−3)/5» → «… Is $\delta=(D-3)/5$». This names δ, which the following slides use.
- P10 S03, S10: the dividers keep the deck's existing numbering, «01 Cumulative Coins» and «02 Information-Density Limit».
- Closing slides (plan title blank): «Questions» (L09, P09, P10) and «Questions?» (L10), as at baseline.

**Package notes:**

- P2 generated the L10 note with a script. Its token-preservation check (every baseline note token present in the final note) reports 0 missing.
- P4 added an L04 locator to the P10 note ("S24a–S24b, pp. 41–42"). I checked it against the current W4 lecture: S24a is p41 and S24b is p42.
- Check scripts: the edits widen the ID regexes and follow the renames (for example S21 → S21b, S17 → S17b, S28 → S28a). They add assertions (group minutes, title pairing, work-pause minutes, P10 Part D structure) and remove or loosen none. The `check-bounds.py` docstring still says S17/S28; it is a comment only, so I left it.
- P10 has no Contents slide, as at baseline.

## Integration changes (`d7d1f93`)

- **L09 note S12 and S22a (sources).** At baseline these notes gave the Barber & Agakov (2003) and Donsker & Varadhan (1983) attributions as the archive's, "not re-verified". They now cite Poole et al. (ICML 2019, §2.1 Eq. 2 / §2.2 Eq. 5, bibliography p. 9) for those attributions, keep the archive pointer, and say the originals were not directly inspected. Source: E17, which allows this optional note attribution. The slides are unchanged.
- **`figures/PROVENANCE.md`:** slide IDs updated to the split IDs (Radford text crop S24a → S24a2; generated exhibits S21b/S22b/S31b; computed plots S17b/S28a). Crop boxes, sizes and commands are unchanged.
- **Outlines:** listed below.

## Mapping, counts and times

| Deck | Baseline | Final | Minutes | Section minutes |
|---|---|---|---|---|
| L09 | 36 | 65 | 90 | 3 / 14 / 27 / 43.5 / 2.5 |
| L10 | 43 | 74 | 90 | 3.5 / 49 / 28 / 7 / 2.5 |
| P09 | 24 | 34 | 40 | 2.5 / 11 / 12 / 13 / 1.5 |
| P10 | 20 | 32 | 40 | 2.5 / 16.5 / 19 / 2 |

Total 123 → 205 pages. The series inventory goes from 1152 to 1234 (851 lecture + 383 problem). Section minutes match plan §3. Every baseline group's child minutes sum to the baseline minutes. Work pauses are unchanged and uninterrupted: P09 S06 4, S11 4, S17 5; P10 S05 5, S12 5. Each note's final elapsed is 90/90/40/40.

The full baseline-ID → final ID/page map is in the W9–W10 leaf `OUTLINE.md`, "ID → page map". The baseline page trail is plan §8.

## Outlines

- **W9–W10 leaf:** regenerated: status, page counts, section tables with ID ranges and line pointers, proof pointers, ID → page map, historical source mapping.
- **Series `lectures/OUTLINE.md`:** W5–W8 status now records the clarity approval (`c4004fc`) and closeout (`15358ea`); W9–W10 reads "clarity revision in review"; inventory 1152 → 1234 (791 → 851 lecture, 361 → 383 problem).
- **W5–W8 leaf:** status line only.
- **Root:** L78 → `lecture09-variational-mi.html:317, :426, :805-921, :969, :1081`; L79 → `lecture10-infonce-clip.html:393, :419-606, :669, :1056, :1298`.

I checked every pointer against its slide `div` line and closing line. `semptr.py` (pointer target matches the named slide): ok 49, bad 0.

## Checks (at `d7d1f93`)

- **Check suites:** check-bounds, check-infonce-clip, check-problems09 and check-problems10 all print ALL CHECKS PASSED.
- **`lint-deck.py`:** ok on all 8 files.
- **`outline-lint.py`:** 0 stale or missing pointers. The 7 warnings are pre-existing and in other folders.
- **IDs:** deck = note, in order, on all 4 pairs (65/74/34/32). Note h2 numbers equal the final pages.
- **Live probe (1280×720):** no cite/counter overlap on all 4 decks (65/74/34/32 slides).
- **Narrow notes:** `note-narrow.sh` at 415 px finds 0 unclipped overflows. The scroll probe (html 430 px) finds no scrolling element in any of the 4 notes.
- **Historical questions:** the P09 Final 2024 Problem 2 text (stem, (a), (b), (c)) is token-identical to baseline after joining the split cards in order. The P10 Midterm 2024 P1(1) and P1(3) text is identical to baseline, now split across S04a/S04b and S11a/S11b. Instructor text stays outside the quote cards and is labelled.
- **Print render at `-r 60`:** I read all 205 pages (L09 65, L10 74, P09 34, P10 32). I found no overflow, overlap, footer or cite collision, raw LaTeX, or block of 4+ lines of plain prose.

## Deviations

- The title differences listed above.
- The L09 note attribution update (E17) and P4's extra L04 locator, both described above.
- The `check-bounds.py` docstring still mentions S17/S28 (comment only).

## Plan issues

None. No argument, scope, source, number, theorem or time changed, and no unsourced fact was added.
