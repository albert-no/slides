# work-r3 — 2026-12-22-infotheory-w05-w08 (folder 3: 03-lossy-quantization)

Answers `review-r2.md` (revise, F08 only). Note-only, in-line replacements. No slide, timing, ID, source, numerical-check, outline or plan change.

## Commits (after `1af95b4`)

| Step | Commit | State |
|---|---|---|
| **F08 fix** + review-r2 copied + child `job.md` and parent `job.md` refreshed | `078effc` | pushed with this report |
| This report | the commit in the pointer | pushed, in review |

Content diff: `git diff 1af95b4 078effc -- courses`.

## Disposition

| ID | Disposition |
|---|---|
| F08 | **Fixed, all five replacements as specified.** P05 note: line 37 now says `(19 slides`; line 40 says `$\log k$ on slide 13`; line 41 says `slides 12&ndash;16`. P07 note: line 37 now says `(20 slides`; line 264 says `with slide 17, equality`. P05 line 254 ("slide 16") is left as is, as instructed. |

I also grepped every remaining "slide(s) N" reference in both notes and decks. All other references point to pages before the split (slides 2, 9, 11, 12) or are timing ranges already updated in r2. None is stale.

## Checks (at `078effc`)

- **Lint.** `lint-deck.py`: ok on both notes. `outline-lint.py`: 0 stale/missing, 7 pre-existing warnings. No line moved, so the outline pointers are unchanged.
- **Structure.** P05 has 19 slides and 19 articles, 40.0 min. P07 has 20 slides and 20 articles, 40.0 min. Counters, `<h2>` numbers and elapsed times are consistent, with no duplicate IDs.
- **Narrow notes (430 px).** 0 unclipped overflows in both notes.
- **Decks.** Unchanged, so no re-render.
