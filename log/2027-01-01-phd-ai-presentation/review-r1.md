# Review r1 — 2027-01-01-phd-ai-presentation

- Reviewed commit: `03f985b6bc3ec6c14c62b2d2182311b430d8ef79`.
- Content commit: `eec0299ee7b20fd33a52f08287a57da138fc7141`.
- Baseline: `684a8812e0c8f388cc6d9930a28d3c31833a2bfd`.
- Round: 1 of 3.
- Verdict: **revise** — one blocking glyph-rendering defect; no narrative rewrite.

## What matters
1. The flow works: the uncertainty leads naturally to the score question, the time/ownership dilemma, and the student proposing a better experiment. Keep the S05/S13 score callback and S08/S12 workweek callback.
2. The content is appropriately qualified. Benchmark numbers are hypothetical; engineering and research remain complementary; the ten selected fail→pass pairs are not an average-effect estimate. Korean speaking material and audience cues are retained.
3. S06's negative marker renders as a missing-glyph box in both the actual browser and print render. Since the text immediately before it says “proof correct,” the missing symbol hides the example's essential fact. Fix F01 only, then recheck S05–S07 and the paired S06 note.

## Findings

| ID | Slide / page | Type | Blocking | What is wrong | Concrete fix |
|---|---|---|---|---|---|
| F01 | S06 / 6, “A Higher Score, or Better Answers?” | design rule | yes | `talks/20270111AIgrad/20270111AIgrad.html:167`: the U+2717 cross after “proof correct” is a red missing-glyph rectangle in Chromium live and print rendering. The negative outcome is not robustly visible. | **1. [judgment]** Replace visible `Three sentences ✓ · proof correct ✗ · grader says pass` → `Three sentences: yes · Proof: incorrect · Grader: pass`. Plain words must convey all outcomes without relying on symbol-font coverage or color. Keep normal body type; retain color emphasis if useful, but do not change shared fonts/assets. Ensure the S06 note's screen-reading description remains consistent. Reason: the counterexample must unmistakably show that a grader can pass an incorrect proof. |

No other blocking findings. No preference-only rewrite requests.

## Request coverage
| Comment | Status at reviewed commit |
|---|---|
| C01 complete presentation | Done as the HTML package authorized by C21; final PR awaits approval |
| C02 assignment | Audience, topic and 25-minute target done; PPTX/PDF format superseded by C21 |
| C03 argument | Done; all five parts of the original arc remain |
| C04 detailed appearance | Superseded by C21; normal repository style is used |
| C05 speaker material | Done in paired Korean HTML notes with IDs, timing and cues |
| C06 opening | Done; question and delegated-task callback retained |
| C07 student dilemma | Done; rhetorical horizons, no measured release-frequency claim |
| C08 equal tools | Done; explicitly a thought experiment |
| C09 CEO | Done; ten researchers and direction question, analogy in notes |
| C10 first score meeting | Done; unanswered prompt before follow-up alternatives |
| C11 two follow-up questions | Content done; rendering completion blocked by F01 |
| C12 research space | Done; exact supplied quote, horizon interpretation and provenance limitation retained |
| C13 saved time | Done; professor's throughput joke, all six conditions across S07/S08 |
| C14 ownership spectrum | Done; terms explained, essay credited, no claim of universal stages or coinage |
| C15 supervision paradox | Done; experience example and training concern, not graduation statistics |
| C16 definition | Done; Korean definition and speaker-view framing |
| C17 Tuesday | Done; benchmark fail→pass clarified, blinded comparison and selection caveat |
| C18 closing | Done; advisor/student reversal and better-question payoff |
| C19 optional exercise | Correctly excluded |
| C20 production checks | HTML checks otherwise pass; F01 must be corrected |
| C21 own style/HTML/folder/PR | Folder, style, deck and notes done; PR intentionally not opened before review approval |

## Independent checks
- Read the full main and note sources at the named commit, work-r1, leaf outline, root diff, request/evidence records and active plan. No review of the moving working tree.
- Diff from frozen baseline is limited to the new target folder, root outline registration and job record. No shared reference/script/course changes.
- The copied plan-v1, plan-v2, requests and evidence are byte-identical to the reviewer working files. The living job header is updated separately for this handoff.
- Extracted exact commit with `git archive` into reviewer scratch. Rendered with headless Chromium and inspected **all 13 print pages**, including Korean S11, all arrows, citations, margins and repeated compositions. No clipping/overlap seen; F01 is present on S06.
- Navigated all 13 live slides through actual Chromium keyboard events at 1280×720. IDs progressed S01→S13; inspected element bounds were inside the canvas. Captured and inspected live S06 and S12. The same missing cross is present live, so this is not just a PDF-export issue.
- Main lint, wordiness and density checks pass. Leaf outline lint passes after its cross-deck target was included in the extracted snapshot; an initial missing-target report was due solely to the reviewer's intentionally partial archive, not the job.
- Notes: 13 matching articles; supplied Korean speech paragraphs all retained, apart from the explicitly authorized S12 fail→pass clarification. Time windows and aggregate pacing are 25:00. At 430-pixel viewport, all note/article/table bounds fit; inspected Korean note renders for S07 and S12 are readable.
- The internal print check has 13 widescreen pages. It is a QA artifact, not a newly requested PDF deliverable.
- Source handling agrees with E01–E08: no invented follow-up permalink/date, no new empirical claim, supplied exact quote preserved. E02/E04 original-body limitations and E03 provenance limitation are disclosed in notes rather than hidden.

## Plan issues resolved
- Keep the S05/S13 titles chosen by slides; the exhibit already carries the score and question. No reason to repeat them in the heading.
- Keep “January 2027” as a coarse date consistent with the author-selected dated folder. No exact event date is invented and no author question is needed for this.
- No plan-v3 required: F01 restores the already intended meaning. It does not change the argument, scope, teaching time or required content.

## Round 2 scope
Fix F01, preserve the rest, report the exact commit and finding resolution in work-r2. Re-render S06 plus neighbors S05/S07 in live and print modes; check the S06 paired note. Refresh affected outline line pointers only if source line positions move. Do not broaden into a design overhaul. No PR or merge yet.
