# work-r2 — 2027-01-01-phd-ai-presentation

Responds to review-r1.md (review of `03f985b6bc3ec6c14c62b2d2182311b430d8ef79`). Round 1 → submitted for review 2 of 3.

## Commits
- Content commit `373c348c4ea8a1d14eeb35e9132126a8794d2395`: F01 fix in the deck and leaf OUTLINE pointer refresh.
- Log commit: the commit that adds this file, i.e. the head named in the pointer. It copies review-r1.md unchanged and refreshes job.md (20:25 KST), requests.md and evidence.md from the working folder.
- No PR, no merge, no push to main, no force push.

## F01 — resolved
- `talks/20270111AIgrad/20270111AIgrad.html:167` (S06) now reads, exactly as required:
  `Three sentences: yes · Proof: incorrect · Grader: pass`
  ("incorrect" keeps the red `.ag-bad` emphasis; the separators are the same middle dots as before).
- No ✓/✗ glyphs remain anywhere in the deck, note or leaf OUTLINE (grep count 0).
- The now-unused deck-local rule `.ag-ok` was removed. No shared fonts, `reference/` files or assets changed.
- Removing that CSS line moves every later source line up by 1. All leaf OUTLINE `:a-b` pointers were shifted to match (S01 `:79-88` … S13 `:265-273`). Root OUTLINE has no line pointers for this talk; unchanged.
- S06 note: the 화면 읽기 line ("세 문장 조건은 지켰지만 증명은 틀렸고, 채점기는 통과시킨다") already describes the plain-word strip. No change needed.

## Checks run
- `lint-deck.py` on the deck: ok.
- `outline-lint.py talks/20270111AIgrad/OUTLINE.md`: 0 stale pointers, 0 warnings.
- Print: headless Chromium PDF, S05, S06, S07 inspected at `-r 60`; S06 again at `-r 150`. The strip renders in full with no missing-glyph box; nothing clips or overlaps.
- Live: 1280×720 Chromium screenshots of S05, S06 and S07 as the active slide (temporary copy with `.active` moved; not committed). Same result; page counters read 5/13, 6/13, 7/13.

## Review decisions accepted
- S05 and S13 titles kept as built.
- S01 date line "January 2027" kept.

## Plan issues
None.
