# work-r1 — 2027-01-01-phd-ai-presentation

Plan: plan-v2.md (supersedes plan-v1.md). Round 0 → submitted for review 1 of 3.

## Branch and commits
- Branch `2027-01-01-phd-ai-presentation`, created from baseline `684a8812e0c8f388cc6d9930a28d3c31833a2bfd`.
- Content commit `eec0299ee7b20fd33a52f08287a57da138fc7141`: deck, Korean note, leaf and root OUTLINE.
- Log commit: the commit that adds this file, i.e. the head named in the pointer. It copies plan-v1, plan-v2, job, requests and evidence unchanged from the working folder, as of job.md at 20:18 KST.
- No ID commit. The deck is new and carries `data-slide-id` from its first commit.
- No PR, no merge, no push to main.

## Files
- `talks/20270111AIgrad/20270111AIgrad.html` — 13 slides, English (S11 Korean), `1 / 13`.
- `talks/20270111AIgrad/20270111AIgrad-note.html` — Korean notes, `lang="ko"`. Pacing table by arc (25:00 total), then one `<article data-slide-id>` per slide. Each article has a time window, 핵심, 화면 읽기, 말할 거리 (the supplied C06–C18 Korean script, with Delivery instructions as bracketed Korean cues) and 출처와 한계.
- `talks/20270111AIgrad/OUTLINE.md` — new leaf with arcs, line ranges, per-slide evidence pointers and cross-deck links.
- `OUTLINE.md` — one bounded root entry at the top of the `talks/` section.

## ID → page map
No splits, no merges. Page N = S0N for all 13 (S01 = p1 … S13 = p13). Timing windows match plan-v2 and C06–C18.

## Departures (slides' call under C21 / DESIGN_SYSTEM)
1. **Style.** Repository HTML, tokens and components (C21). The brief's warm-white palette, Inter/Noto fonts, pt sizes and "no headers" rule are not applied. Content slides carry the standard h2 title and divider.
2. **Titles vs plan targets.**
   - S05 is "An Agent Reports a Better Score" (target "80 → 90. What Next?").
   - S13 is "Next Meeting: Your Advisor Asks for 95" (target "90 → 95? What Would You Tell Me?").
   - Reason: the score line and the question are already the centred exhibit. Repeating them in the h2 would duplicate the slide's only content.
   - S06 uses a comma instead of an em dash ("A Higher Score, or Better Answers?").
   - S11's h2 is "A Definition of a PhD". The Korean definition itself is the centred statement.
3. **S01.**
   - Pill "Talk · AI Graduate Students".
   - Subtitle "What stays yours when everyone has excellent help". The title-slide pattern needs a subtitle. It frames the question without answering it.
   - **Date line "January 2027"**, inferred from the folder name `20270111`. Remove it or make it exact if Albert prefers.
   - The full affiliation "Department of Artificial Intelligence, Yonsei University" comes from C02.
4. **S02.** The brief's three-line question becomes a "5 years" / "5 months?" (blue) contrast. It has two grey sublabels ("a PhD", "a field that keeps changing") and a highlight line with the student's question. No timeline.
5. **S03.**
   - Three "1,000" columns: you, your labmate, everyone (with "everyone" emphasized).
   - A muted line marks it as a thought experiment.
   - The highlight carries the Monday question and "What sets you apart?".
6. **S04.**
   - Inline SVG: ten researcher glyphs → arrow → dashed empty box "?" ("what they work on").
   - Muted thought-experiment line at the bottom.
   - The football analogy stays in the notes only.
7. **S05/S13.** One shared `.ag-score` composition.
   - On S13 only the "?" is blue, and it is set with zero advance width so that "90 → 95" sits exactly where "80 → 90" sat.
   - The "?" glyph renders slightly taller than the digits. This is a font-metric effect, not misalignment, and both sit on the same baseline.
   - Grey context labels: "Hypothetical instruction-following benchmark" (S05) and "Same hypothetical benchmark, next lab meeting" (S13).
   - No suggested answers on either slide.
8. **S06.**
   - Optional example strip shown and labelled "*Invented example*": three sentences ✓ · proof correct ✗ · grader says pass.
   - Sublabels "Work within the target" / "Question the target itself".
   - Closing line "Both questions are legitimate; one person can ask both."
   - No profession labels on screen.
9. **S07.**
   - Exact quote, with "Yann LeCun" as attribution.
   - SVG horizon from "This afternoon / time to think" to "Next year / a horizon long enough to question the target".
   - One line "Also needed: background, implementation skill, reliable experiments, criticism." This puts the remaining four LeCun conditions on screen; all six are in the S07/S08 notes.
10. **S08.**
    - "Whose time is it?" sits above a Mon–Fri row with a rule, "Done" in blue under Mon, and four empty days.
    - A muted "Illustration: …" line sits under the title.
11. **S09.**
    - Three-row term/gloss grid, last row blue, no arrows or stage numbers.
    - Added highlight "Use AI freely. Stay able to explain and defend the result." This keeps the slide from reading as anti-AI (plan acceptance for S09/S10).
12. **S10.**
    - `.bg-accent` dark interlude, the deck's only dark slide.
    - Flow "Fixing a data leak yourself → Knowing what to inspect when a score jumps" and the line "Delegate every fix, and you may skip that experience."
13. **S11.** Korean definition centred with "스스로" in blue. Below it, the optional grey strip "Problem given → Objective given → Objective chosen" (last step blue). It mirrors the note's 문제/목적함수 progression.
14. **S12.**
    - Not split. The compact weekday row repeats from S08 (Mon "Done" grey, Tue "Check" blue), which resolves the open week.
    - Four-step algorithm box: Predict / Decide what would change your mind / Pull 10 pairs the grader moved from fail to pass / Hide which is new; pick the better answer yourself.
    - Qualifier "Ten selected cases can reveal failures, not the average effect."
    - Fail→pass is by the grader (plan-v2 item 6, E08). The note uses "채점기 기준으로 실패에서 통과로 바뀐 사례".
15. **Notes.** The C06–C18 Korean speech is kept verbatim apart from the one S12 replacement above. Delivery instructions are rendered as `[…]` cues in grey. No exercise (C19/E07 excluded).

## Sources and limitations (unchanged from evidence)
- **S06 (E02).** Cite: "Yann LeCun, post on X, 30 Dec 2026". The note gives the x.com permalink and says the body was only partially verified, through an indexed copy.
- **S07 (E03).** The cite says "follow-up reply on X" with **no date and no URL**, because the original permalink is unresolved. The note names the indexed mirror as corroboration and says so. The quote is exact, as supplied.
- **S09 and S12 (E04).** Osmani, 3 Nov 2026, with the permalink. The note identifies the transcription.
  - S12's cite says "Habits adapted from …". The ten-pair check is described as the speaker's example, not Osmani's four-step framework.
- All numbers and scenarios are labelled hypothetical, illustrative or invented, on screen or in the notes (E05).
  - S10 is framed as the speaker's concern.
  - S12 carries the selected-sample limit (E06).
- No new factual claims. The only added date is the S01 "January 2027" line (see Departure 3).

## Checks run
- `scripts/lint-deck.py talks/20270111AIgrad/20270111AIgrad.html`: ok.
- `find-wordy.py` and `find-dense.py`: no flags.
- `outline-lint.py talks/20270111AIgrad/OUTLINE.md`: 0 stale pointers, 0 warnings. The full run has no new errors; the existing errors are in `courses/trustworthy-ai/OUTLINE.md`, which this job did not touch.
- Note HTML structure: 13 articles S01–S13, balanced tags.
- Render: headless Chromium print to PDF gives 13 pages. Every page was inspected at `pdftoppm -r 60`, and S04, S08 and S13 again after the fixes. Nothing clips, overlaps or overflows. Korean glyphs render on S11, and the arrows render.
- Fixes made during the render pass:
  - Extra space under the S04 SVG labels.
  - S08 question moved above the week (it had sat at the bottom edge).
  - S13 arrow alignment with S05.
- Note rendered at 430 px width: readable, no horizontal overflow seen in the inspected viewport, and the pacing table wraps cleanly.

## Plan issues
None blocking. For Albert or slides-review, if wanted:
- (a) keep or drop the S01 date line;
- (b) whether the S05/S13 title wording should restate the score (see Departure 2).
