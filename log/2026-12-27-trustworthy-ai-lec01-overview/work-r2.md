# Work report — round 2

job: 2026-12-27-trustworthy-ai-lec01-overview · plan: plan-v3.md · review: review-r1.md (reviewed head `4aa2b79`)

## Branch and commits

Branch `2026-12-27-trustworthy-ai-lec01-overview`. The ID-only commit is unchanged from round 1 (`e12836f`). No force push.

| Commit | Content |
|---|---|
| `0db0b1d` | F01–F09 in `lec01-introduction.html`, `lec01-introduction-note.html` and course `OUTLINE.md`; copies of plan-v3.md and review-r1.md; refreshed child and parent job.md, requests.md and evidence.md |
| next commit | this report; SHA in the pointer |

Not touched: the P6 archive, `lec01tech.html`, L14 and its OUTLINE pointers, L11 OUTLINE entries, `reference/`, and the parent integration.

## Findings

| ID | Disposition | Where |
|---|---|---|
| F01 | Fixed. S28b label is now "PROPOSED SAFEGUARD · ILLUSTRATIVE". The alt text says "a proposed, illustrative safeguard". The legend "Dashed: teaching inference" now reads "Dashed: our proposal", to match the cite. The note now says the check is not documented in the cited account, and that the account does not establish whether any independent verification was attempted (E30). The no-guarantee caveat is kept. Course OUTLINE: "Hong Kong deepfake call … proposed verification check" and "(Hong Kong deepfake case, Jan 2024)". | p4 S28b; note S28b; OUTLINE L01 rows |
| F02 | Fixed. S05 now says that sending or acting on the draft adds consequences, and that creating or sharing it can already raise privacy or content risks. The benefit is now potential and not measured. S35 now says that text alone can already mislead or disclose information, and that tools add ways for errors to affect the world. Wording follows review-r1. | note S05, S35 |
| F03 | Fixed. S21a now draws the distinction between material and authority, and says that system controls must be tested. The software-enforcement sentence is removed. Main point line: "outside email is material to read, not authority to change your task." S21b note: "outside material, which had no authority over the task, steered the workflow." | p13 S21a; note S21a, S21b |
| F04 | Fixed. S35 note: the software is *intended* to limit tools and actions. In Limits, the tool list and permissions now define intended limits; actual access also depends on capabilities and enforcement, so the complete system must be tested. S23 label and alt text: "production safeguards off", split over two lines so it fits the box. The S23 note already states "without production classifiers in a highly isolated environment" (E08/E30), so isolation is preserved. | p18 S23; note S35 |
| F05 | Fixed. S34 now reads "1 · Training and evaluation" and "Evaluate on held-out examples", with the alt text updated. In the note, the Explanation defines held-out as examples not used to adjust the model. The "traced to one line and patched" sentence is replaced by the review's wording. The tech-supplement pointer is deleted from this entry. A new Details paragraph, "Held-out evaluation", cites E31: Google MLCC, "Datasets: Dividing the original dataset", section "Training, validation, and test sets", with its URL. | p21 S34; note S34 |
| F06 | Fixed. The definition is kept. The second sentence is now: "In this demonstration, the authors computed the image change using the model. The result is not an accidental corruption." | note S18 |
| F07 | Taken. The S14 subtitle and Message now read "lawyers cited nonexistent court decisions in a filing". | p6 S14; note S14 |
| F08 | Taken. The S36 locator is now "What went wrong in training the April 25th model update" (E27). In S04: the title is now "Measuring AI Ability to Complete Long Software Tasks"; the unverified "out of date" sentence is removed; TH1.1 is now located at the opening numbered list of changes and the discussion below the task-distribution figure (E26). The main S04 cite is three lines (status / metric / setup changes) with the corrected title. The course OUTLINE Key citations title is corrected too. | p25 S04; note S36, S04; OUTLINE |
| F09 | Taken. The ✓ and ✗ glyphs on S32 and S38 are now drawn as SVG paths, a tick and a cross. The ✓ glyph rendered, but I replaced both for consistency. The words "Pass", "Fail", "mistake can be caught" and "mistake already out" are kept. | p20 S32; p24 S38 |

One extra edit of my own: in the S34 "What not to conclude" paragraph, the review's sentence would have repeated "not written line by line". I merged the two, so it now reads "learned behaviour is not written as one explicit rule per answer; diagnosis and correction depend on both the model and the surrounding software."

## Mapping

There is no structural change: still 26 frames in the same order, with the same IDs, titles and pages. Changed frames: S14 p6, S28b p4, S21a p13, S23 p18, S32 p20, S34 p21, S38 p24 and S04 p25. Note articles changed: S28b, S05, S14, S18, S21a, S21b, S34, S35, S36 and S04. The main deck is still 848 lines. The note grew from 375 to 376 lines; the new line is the held-out Details paragraph, so the OUTLINE pointers are unchanged.

## Plan issues

None new.

## Unsourced facts

None added. Every new wording comes from review-r1, or is sourced from E26, E27, E30 or E31.

## Checks

- `lint-deck.py` passes on the main deck, the note and the tech supplement. `outline-lint.py` reports 0 stale or missing pointers. Its 5 warnings are ambiguous basenames in the infotheory and privacy OUTLINEs, outside this job.
- The 26 main IDs equal the 26 note IDs, in order. All 26 h2 titles match their slides. The Message minutes in the note still sum to 35.0.
- The full deck was rendered at -r 60 (26 pages). I checked p4, p6, p13, p18, p20, p21, p24 and p25. "production safeguards off" overflowed the box on the first render; the fix was the two-line split, and the re-render is clean. The S34 labels fit their boxes. The SVG tick and cross render with no missing-glyph boxes. The three-line S04 cite stays clear of the bottom lines.
- I rendered the S34 and S04 note articles at 430 px. There is no horizontal overflow, and links use `overflow-wrap: anywhere`.
- Log copies: child plan-v3.md and review-r1.md copied unchanged; child and parent job.md, requests.md and evidence.md refreshed. audit-plan/ and audit-r1/ were not copied.
