# work-r1 — 2026-12-23-privacy-14week-refactor (final cumulative audit, plan-v4)

**Branch** `2026-12-23-privacy-14week-refactor`, continued from exactly A = `ecfc03783cf531f34a9685bdaa322f7fb5b02e0d`. Before I started, the local and remote heads were both A. Original baseline B = `deb8210`. **Report head** is the commit that adds this file, and the pointer message gives its SHA. No PR, merge, squash, rebase, reset or force push, no ID commit, and `main` was not touched.

## Commits since A

| SHA | Purpose |
|---|---|
| `ff8d67a` | **Content** (execution): P1 is the W2 note F09 locator. P2 is the status lines in six leaf outlines and three ancestors. 10 files, 17 insertions and 17 deletions. |
| (report head) | **Log**: this file, plus `plan-v4.md` copied unchanged and `job.md` and `evidence.md` refreshed. `job.md`, `requests.md`, `evidence.md` and `plan-v1.md`–`plan-v4.md` are byte-identical to the working folder. `plan-v1`–`v3`, `work-r0*.md` and all child records are unchanged. |

Both commits are pushed together with this report.

## Changed paths (A → report head)

Content (`ff8d67a`), exactly the 10 authorized files:
- `courses/privacy/lectures/01-privacy-foundations/w02-private-mechanisms-note.html`: one line (332).
- Six leaf `OUTLINE.md` files (`01-privacy-foundations` … `06-agent-privacy`): line 3 only.
- `courses/privacy/lectures/OUTLINE.md`: lines 3, 16, 37 and 39.
- `courses/privacy/OUTLINE.md`: lines 10 and 33.
- `OUTLINE.md` (root): lines 21, 27, 179 and 180.

Log: `log/2026-12-23-privacy-14week-refactor/` only.

## P1 — F09 locator

S21b (article 22, "A Noisy Mean Stays Useful"), Details paragraph:
- Before: "… from Pr[|Z| > t] = e^{−t/b} on the previous slide."
- After: "… from Pr[|Z| > t] = e^{−t/b} on slide 20, "Scalar Accuracy Follows the Tail" (S20)."

The rest of the sentence ("All in `checks/p3_check.py`. Illustrative parameters.") is unchanged. I checked the target against the files: main S20 is page 20 with that title and the tail identity, and note article 20 has the same ID and title. No pace line, ID, formula or main slide changed. The W2 note diff is this single line.

## P2 — status lines

- **Six leaves, line 3:** "Status: built, in review" became "Status: built, approved in folder review and integrated on the course branch". Each keeps its own child job and now names its approving review: 01 r2, 02 r3, 03 r2, 04 r3, 05 r3, 06 r2. In folder 06 I also dropped "plan-v1;" and the false sentence "Not approved and not integrated until slides-review gives its verdict." Nothing else in the leaves changed.
- **`lectures/OUTLINE.md`:**
  - Line 3: the build-gate sentence is replaced with "All six folders are built, approved in folder review and integrated on the course branch. Final course review and release status are recorded in the parent job `2026-12-23-privacy-14week-refactor`."
  - Line 16 (W14): "built, approved (job `2026-12-24-privacy-w14`, review-r2) and integrated on the course branch", in the same form as W1–W13.
  - Line 37 (totals): "Integrated: weeks 1–14 in all six folders, 14 lecture decks and 14 problem decks with 28 paired note files. They have 1150 main pages (753 lecture + 397 problem) and 1150 note articles", followed by the per-folder breakdown 220/253/166/248/173/90 and "14 × (120 + 60) = 2520 minutes (42 hours)".
  - Line 39: dropped "Planned folders hold a stub with the approved weekly scope."
  - Rows 21–35 are unchanged.
- **`courses/privacy/OUTLINE.md`:**
  - Line 10: "Weeks 1–14 are built, approved in folder review and integrated."
  - Line 33 (W14 row): "built, approved, integrated", like rows 28–32.
  - The archive, exam and overleaf text is unchanged.
- **Root `OUTLINE.md`:**
  - Line 21: "weeks 1–14 built, approved and integrated".
  - Line 27: "W14 (active, approved)", like W4–W13.
  - Lines 179–180 are the two W14 lookup rows, which said "(active course, in review)". They now say "(active course)". This removes status words only; topics and locators are unchanged. It matches the W12–W13 lookup rows, whose "in review" was dropped in the W14 job. I count these rows as part of the "no active privacy 'in review'" acceptance. If they should be outside the allowlist, it is a one-line revert.
- **Search check:** across the nine surfaces there are now 0 hits for "in review", "not approved", "not integrated", "stub" and "integrated so far". Nothing claims final parent approval, a PR or a merge. The `backup/` reference counts in the three ancestors are unchanged at A → HEAD (112, 7 and 4).

## P3 — audit (run on `ff8d67a`, the final content)

### 1. Preservation and ancestry

| Folder | Approved commit | Diff to HEAD within folder |
|---|---|---|
| `01-privacy-foundations/` | `c27f24f` | `OUTLINE.md` (status line), `w02-private-mechanisms-note.html` (P1 line) |
| `02-private-learning/` | `3a1bb40` | `OUTLINE.md` (status line) |
| `03-membership-inference/` | `385f0cc` | `OUTLINE.md` (status line) |
| `04-llm-privacy/` | `fcc2788` | `OUTLINE.md` (status line) |
| `05-data-removal/` | `94cdbd2` | `OUTLINE.md` (status line) |
| `06-agent-privacy/` | `7b90e60` | `OUTLINE.md` (status line) |

- **Byte-identity:** every other main deck, note, check script and asset is byte-identical to its approved commit. There are no exceptions.
- **Ancestry:** all six approved commits are ancestors of HEAD. So are the six child closeout tips: `406cd1e` (w01-w03), `cb0b505` (w04-w06), `478926a` (w07-w08), `6f121a8` (w09-w11), `93696c5` (w12-w13) and `498fd9d` (w14). A is an ancestor of HEAD.
- **Child logs:** each child log tree is identical to the tree at its closeout tip (0 differing files).
- **Parent logs:** the parent log folder is unchanged A → `ff8d67a`. In the report commit, plans v1–v3, `requests.md` and `work-r0*.md` are unchanged.
- **History:** none was rewritten.

### 2. Twenty-eight pairs and timing

I parsed each deck and its note:
- `<div class="slide">` count;
- deck `data-slide-id` sequence against the note `<article data-slide-id>` sequence;
- ID uniqueness;
- `1 / N` against the slide count;
- the sum of the per-article pace minutes;
- the final elapsed value.

| Week | Lecture | Pages = articles | Problems | Pages = articles | Min |
|---|---|---:|---|---:|---|
| 1 | `w01-dp-randomized-response` | 55 | `w01-problems` | 20 | 120 + 60 |
| 2 | `w02-private-mechanisms` | 50 | `w02-problems` | 21 | 120 + 60 |
| 3 | `w03-privacy-properties` | 47 | `w03-problems` | 27 | 120 + 60 |
| 4 | `w04-approximate-dp` | 52 | `w04-problems` | 27 | 120 + 60 |
| 5 | `w05-renyi-accounting` | 61 | `w05-problems` | 29 | 120 + 60 |
| 6 | `w06-dp-sgd` | 57 | `w06-problems` | 27 | 120 + 60 |
| 7 | `w07-membership-testing` | 52 | `w07-problems` | 29 | 120 + 60 |
| 8 | `w08-loss-lira` | 54 | `w08-problems` | 31 | 120 + 60 |
| 9 | `w09-llm-memorization` | 54 | `w09-problems` | 29 | 120 + 60 |
| 10 | `w10-text-watermarking` | 54 | `w10-problems` | 27 | 120 + 60 |
| 11 | `w11-llm-membership` | 50 | `w11-problems` | 34 | 120 + 60 |
| 12 | `w12-convex-unlearning` | 56 | `w12-problems` | 32 | 120 + 60 |
| 13 | `w13-llm-unlearning` | 57 | `w13-problems` | 28 | 120 + 60 |
| 14 | `w14-agent-privacy` | 54 | `w14-problems` | 36 | 120 + 60 |
| **Total** | | **753** | | **397** | **1680 + 840 = 2520** |

- All 28 pairs: IDs are unique and the deck and note sequences are identical. `1 / N` equals the page count.
- Pace sums are 120.0 or 60.0, and every last elapsed value is 120 or 60.
- Totals: 1150 pages = 1150 articles across 28 note files.
- The table matches the plan-v4 expected inventory and the weekly map (rows 21–35) exactly.
- P1 changed no pace line.
- **The ID/page mapping is unchanged** from the approved child commits: no splits, merges, moves or new IDs.

### 3. Archive integrity (relative to B)

- **Originals:** all 124 original files in the six old folders at B exist under `lectures/backup/<same-folder>/`. 76 are byte-identical and 48 differ.
- **The 48 that differ:** line by line, the only changes are the approved move repairs. 264 lines add one `../` before `reference/`, and 27 lines insert `backup/` in a path. Line counts are equal and there are no other edits.
- **Index:** `backup/OUTLINE.md` and the archive tree are unchanged A → HEAD.
- **External move-repair files:** the only files edited in this job are the 10 above. For the three ancestor outlines, which carry `backup/` paths, those paths are preserved: the counts are equal, and the only diff hunks are the status lines listed above.

### 4. Protected surfaces and links

- `git diff B HEAD` on `courses/privacy/exam/`, `courses/privacy/overleaf/`, `reference/` and `scripts/` is empty.
- **Links:** I checked all relative `href`/`src` values in the 98 HTML files under `courses/privacy/lectures/` (56 active, 42 archived). External URLs, fragments, data URIs and template strings were skipped, and so was text inside `<code>`/`<pre>`. Result: 629 relative references, 0 missing targets. This covers CSS, JS, fonts, figures and note/deck links.
- **Discovery:** each active deck's note and check scripts exist and are named in the leaves.
- The known baseline TeX-image gaps were not part of this HTML check and were not touched.

### 5. Checks and lint

- **Check scripts:** all 28 per-deck scripts were run with `python3 -I` from the repo root, excluding the standalone figure generator `02-private-learning/checks/w6p_fig.py`. All 28 exit 0, and each ends with `ALL PASS`, `ALL 29 CHECKS PASS` (p1) or `PASS` (p5). The word "fail" appears in a few PASS lines; each of these describes an asserted counterexample, not a failure.
- **Coverage:** the scripts assert structure (counts, IDs, titles and order, `1 / N`), section and row minutes, and a listed selection of toy arithmetic and quoted values. They do not prove every theorem or authenticate a paper. Those were covered by the child reviews.
- **`lint-deck.py`:** `ok` on all 56 active HTML files.
- **`outline-lint.py`:** 0 stale or missing pointers and 7 warnings, as at A. All are inherited and unrelated, including the absolute-path reference in `courses/trustworthy-ai/OUTLINE.md:333`, which I left alone as instructed.
- **Manual check:** I re-read every changed status and count row. The P2 edits moved no line anchors.

### 6. Visual (proportional to the delta)

- **Overflow scan:** `note-narrow.sh` on the W2 note found 0 unclipped horizontal overflows at 415, 430 and 1280 px, over the whole note.
- **Screenshots:** I took headless Chromium screenshots of the W2 note showing only S20, S21, S21b and S22, after fonts and KaTeX settled. One was at 420 px; a second at 420 px framed S21b and S22. Another was at 1280 px.
- **Result:** articles 20–23 read cleanly. The new locator wraps normally, KaTeX renders, and there is no overlap, clipping or hidden text.
- **Main pages:** these are byte-identical to the approved child commits, so their recorded child visual reviews carry forward. I did not re-read the 1150 pages and make no new full visual claim.

### 7. Curriculum and request consistency

- **Teaching files:** all of them are byte-identical to the approved folder commits, except the one P1 note line. So the following are preserved exactly as approved:
  - the 14-week order and titles (rows 21–35 unchanged);
  - the historical problem selections and provenance (leaf provenance paragraphs unchanged);
  - the main proofs;
  - the W8 LiRA treatment;
  - W10 watermarking;
  - the high-level W14.
- **No-diffusion boundary:** a spot-check found no active main deck that mentions "diffusion".
- Nothing was added to the curriculum.
- **Requests C01–C22:** dispositions as in plan-v4. Nothing new needs a decision.

## Unresolved issues / plan issues

- None blocking.
- One item for confirmation: the root W14 lookup rows 179–180 lost "in review" (see P2). I treated them as part of the line-27 status correction; tell me if you want them reverted.

## Unverified facts

None added. The only teaching change is a locator, and I checked it against the deck and note.

## Not touched

All decks, notes other than the W2 note line, checks, figures and assets; the archive; `exam/`; `overleaf/`; `reference/`; `scripts/`; `courses/trustworthy-ai/OUTLINE.md`; child logs; plans v1–v3; `work-r0*.md`; `main`.
