# work-r1 — 2026-12-22-infotheory-14week-refactor (final cumulative audit, plan-v5)

This report covers the plan-v5 documentation-and-record pass on the parent branch `2026-12-22-infotheory-14week-refactor`. The branch descends normally from audit base `9cd22e4`. No teaching file changed. No PR, no merge and no main push.

## Commits (after `9cd22e4`)

| Step | Commit | State |
|---|---|---|
| Record: plan-v5 copied unchanged; parent `job.md` and `evidence.md` refreshed; `log/2026-12-22-infotheory-w13-w14/job.md` refreshed (`requests.md` byte-identical, not copied) | `d5a08a3` | pushed with this report |
| Documentation revision, items 1–4 (six outlines) | `3f01f70` | pushed with this report |
| This report; living parent files refreshed if changed | the commit in the pointer | pushed, in review |

Content diff: `git diff 9cd22e4 3f01f70 -- OUTLINE.md courses` (6 files, +55 / −54). These are only the six allowed outlines.

## Item dispositions

| Item | Done | Change |
|---|---|---|
| 1. Root map | yes | `OUTLINE.md` infotheory `lectures/` entry now describes the active 14-week series in 6 topic folders: each week has a 90-minute lecture and a 40-minute problem session, and each deck has a paired note. The entry points to the series outline. There is one line per folder with its weeks and topics, worded as in plan-v5. A separate `backup/` line says "the original eight topic folders (21 lecture decks with notes and assets); archived, not the active syllabus". Counted: `backup/` holds 8 folders and 21 main lecture decks. The notes/exam/overleaf line, all other courses and all lookup rows are unchanged. |
| 2. Status and inventory | yes | Series outline W13–14 row: "approved at fffb4ea; closeout 9cd22e4: 2 lectures + 2 problem sessions (job `2026-12-22-infotheory-w13-w14`)". A completion summary above the leaf-index sentence: "Complete: 14 lecture decks + 14 problem decks, 28 paired note files; 851 main pages (571 lecture + 280 problem). Each week is 90 + 40 authored minutes, 1820 minutes in total, inside the 42-hour scheduled course." Leaf 03 line 3: "**Status: approved (reviewed 3cbd10d; closeout 6e8a9ee)**". Leaf 06 line 3: "**Status: approved (reviewed fffb4ea; closeout 9cd22e4)**" and plan-v1 → plan-v2. The rest of both lines is unchanged. |
| 3. Leaf 03 section starts | yes | All 38 listed starts changed exactly as tabled (old → old+1). Ends, titles, times, inline proof/source pointers and counts are unchanged. Each line was asserted to contain the listed old value exactly once before the edit. |
| 4. Closing overruns | yes | Leaf 01 L43 `:259-284`, L66 `:226-259`; leaf 02 L26 `:978-1003`, L39 `:262-279`. A div-depth parse from each deck's last slide start confirms that each new end is that slide's closing `</div>`; the next line is the progress bar. |
| 5. Records | yes | See the commits table. No scratch, render or audit folders were copied, and no frozen report was edited. |
| 6. Checks and handoff | yes | See below. C23 pointers were sent for `d5a08a3` and `3f01f70` (both local at the time). |

## Preservation

- `git diff 9cd22e4 HEAD` touches only the six named outlines and `log/2026-12-22-infotheory-14week-refactor/`, `log/2026-12-22-infotheory-w13-w14/job.md`. No `*.html`, `*.py`, image, CSS or JS file differs from `9cd22e4`, so teaching is byte-identical.
- Pairs: all 28 main/note pairs have identical `data-slide-id` sequences, 851 IDs in total. Main pages: 571 lecture + 280 problem, matching the per-folder 162/63/248/123/123/132.
- Footers and pacing are unchanged because the files are byte-identical. The reviewer's 23 numerical suites were not re-run, as plan-v5 allows.

## Checks (at `3f01f70`)

- Pointer landing check over the section tables of leaf 01, 02, 03 and 06: every range start is a `<div class="slide…">` line, and every final end is a `</div>` closing the last slide. 0 failures.
- `outline-lint.py`: 0 stale/missing pointers, 7 pre-existing warnings in other folders. This lint only checks that files and lines exist. The semantic checks are the start/end landing checks above.
- `lint-deck.py`: ok on all 56 HTML files in the six topic folders.

## Deviations and issues

None. No plan issues. No unsourced facts. The completion figures were recounted from source, not copied from plan-v5: 28 note files, 571 + 280 pages, 21 backup decks.
