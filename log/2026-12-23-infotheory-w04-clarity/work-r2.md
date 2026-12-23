# work-r2 — 2026-12-23-infotheory-w04-clarity (review-r1 F01–F09, plan-v2)

This round continues on branch `2026-12-23-infotheory-w04-clarity` from the reviewed head `47da1a8`. The baseline is still `d7c5d7e`. There is no PR and no merge, and the parent branch is untouched.

## Commits (after `47da1a8`)

| Step | Commit | State |
|---|---|---|
| Content: F01–F09 and the OUTLINE pointers | `24398a8` | pushed with this report |
| Record: this report; frozen review-r1 and plan-v2; refreshed child job/requests/evidence and parent job/requests/evidence | the commit in the pointer | pushed, in review |

Content diff: `git diff 47da1a8 24398a8`. It touches the 4 W4 HTML files, the W4 leaf `OUTLINE.md` and the root `OUTLINE.md` (L56). The series outline, the W1 leaf, `reference/`, `scripts/`, the checks, the archive and all other decks are unchanged. review-r1, plan-v2 and the living files are byte-identical to slides-review's copies.

## Finding dispositions

All of them are done as specified. No preference findings were raised.

- **F01 (lecture S22a, p38):** I removed the lead sentence "Running joint law, relabelled…". The slide keeps the labelled table, both optimum losses and the bits-per-example caption. Note S22a already explains the relabelling (A→Y rows, B→T columns), so I left it unchanged. Body: 3 table rows + loss block + caption = 5.
- **F02 (lecture S27a, p47):** Retitled "Independent Fair Bits and Parity" in the deck, the note comment and the h2. I removed the setup sentence. The final line now reads "Parity (XOR): Y = 1 iff exactly one bit is 1". All four table rows and the four 1/4 probabilities remain. Body: 4 rows + line = 5.
- **F03 (lecture S27b, p48):** I removed the lead sentence and the highlight. The slide keeps the full joint-and-marginal table and the factorization ⇒ I(U;V)=0 block. The note message ("V alone says nothing about U, and conversely") is instructor explanation and does not refer to the removed highlight, so it stays. Body: 4 rows + equation = 5.
- **F04 (lecture S37b, p66):** Retitled "Input-Only Feature Matches the Label" in the deck, the note comment and the h2. I removed the discard-detail highlight. The slide keeps the input-only map, the table and the no-test-label sentence. Note S37b gains the interpretation, which points ahead to S38a/S38b. Body: map + 3 rows + sentence = 5.
- **F05 (problems S03b, p5):** I removed "Benchmark for both later parts". The slide keeps the Given/recalled qualification, the full table and the entropy calculation. Note S03b already says "This number is the benchmark for both later parts". Body: Given + 3 rows + calculation = 5.
- **F06 (lecture note header):** "(45 slides)" → "(78 slides)".
- **F07 (lecture note S21a2):** The inner sum is now identified by its label, "over Y given t", and the outer sum by "over T". I checked both against the slide's underbrace labels. The slide is unchanged.
- **F08 (problems note S07a):** I replaced the "too probable" sentence with the plan's wording: outside the weak window for ε < 15/16, inside for ε ≥ 15/16. The fixed-n calculation and the n-independence statement are kept.
- **F09 (lecture S40a1, p71):**
  - Main: "Nonconstant affine score: s = 0 is a straight line".
  - Note: the line description now requires (w₁, w₂) ≠ (0, 0). With zero weights the predictor is constant; it stays in the family, and the S40a2 proof covers it. The proof only uses the sum identity, which holds for every w₁, w₂, b.
  - The displayed definition and the proof are unchanged.

**Locator correction to work-r1:** the "finite or discretized" qualifier is on **S34b, p61**, not S35b. work-r1 is frozen and unchanged.

## Mapping, counts and times

There are no changes. The decks still have 78 + 29 pages with the same IDs and order, 90/40 min, and all 63 group budgets with sections equal to the baseline. No pace line changed. The student-work pauses of 2 + 2 + 1.5 min are unchanged. The series inventory is 987.

## Outlines

The lecture deck lost 5 lines (old L770, L908, L922, L932, L1270) and the problems deck lost 1 line (old L152).

- **W4 leaf:**
  - Lecture: Data Processing `:943-1517`, Recap `:1522-1547`, Shared Information `:568-938`.
  - Lecture proof pointers: S24a–S24b `:829-851`, S25a–S25b `:854-874`, S26a–S26b `:877-901`, S31 `:1033`, S32a–S32c `:1047-1082`, S33a–S33b `:1085-1106`, S35a–S35b `:1144-1172`, S40a1–S40a3 `:1383-1445`.
  - Problems: Most likely sequence `:85-262`, Strong to weak typicality `:265-404`, Synthesis `:407-423`.
  - Pointers before old L770 are unchanged.
- **Root:** `:366, :578, :1033`.

I checked every pointer against the actual slide `div` lines and the closing lines.

## Checks (at `24398a8`)

- `check-w04.py`: ALL CHECKS PASSED.
- `lint-deck.py`: ok on all 4 files.
- `outline-lint.py`: 0 stale/missing pointers. The 7 warnings are pre-existing and in other folders.
- IDs: deck = note, in order, 78/78 and 29/29. Group budgets: 0 mismatches on both notes.
- Live probe (1280×720, animations on): 78 + 29 slides checked, no cite/counter overlap.
- Notes at 415 px: 0 unclipped overflows on both.
- Print PDF: 78 and 29 pages. I rendered and read these pages at `-r 60`, which covers every changed slide and its neighbours:
  - lecture p37–39, p46–49, p65–67, p70–72;
  - problems p4–6.
  - No overflow, overlap, footer collision or raw LaTeX.

## Plan issues

None. No argument, scope, source, fact or time changed, and no unsourced facts were added.
