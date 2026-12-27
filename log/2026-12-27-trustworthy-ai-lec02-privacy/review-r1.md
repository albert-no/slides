# Lecture02 — review round 1

- **Reviewed head:** `6208899fa6d3f8a6c8177f56134c325a8183c0f9`
- **Content:** `111ed9e748ef65f11e04e0490a93d9f150da8ad8`
- **Baseline:** `831222472a93aeaa8d46bee4ca6206fda6c49b3f`; tech ID-only `e295853e912325d9aa76826a9b59cf9c76674610`
- **Verdict: revise.** Round1of3 complete. plan-v4 releases the bounded correction pass; job returns to in-work. No parent integration, next lecture or PR yet.

## What matters
1. Keep the incremental binary lesson. Repair several phrases that turn a probability/estimate into a realized fact, especially “only half answered truthfully.”
2. Keep the recent evidence and useful scope qualifiers. Correct the two study labels and the absolute claim about erasing pretraining memories.
3. Split the crowded epsilon/delta frame, and fix the live uncertainty chart's hidden right edge at classroom width. Most other frames are already clean; do not rebuild them.

**Keep:** the workplace motivation, step-by-step70→45→90 arithmetic, explicit out-of-range estimates, source-qualified VaultGemma/Apple examples, full lecturer notes and one short ending. The58-target-frame revision stays80 minutes; more frames are not more teaching time.

## Independent review and checks
Reviewed Albert's C01–C20, primary sources and calculations, design rules, then the plan. Inspected the exact git tree/diff, main/tech/note text and paired IDs, and live Chromium renders of **all 57 main + 22 tech frames** at1280×720 after transitions completed. No displayed equation overflow or broken slide images; automated MathML/KaTeX path-bound warnings were not treated as visible overflow. Specific glyph problems are F07.

- Main/note57/57; tech 22. Notes independently sum to80.0min: A8/B24/C16/D15/E16/close1. The record's section boundaries, not the actual total, are wrong (F09).
- Reviewer reran `lint-deck.py` on main/note/tech: all pass. `find-wordy.py` main: no flags. These do not override F05/F07 or the manual pointer audit.
- `node verify-math.js`:66 pass/0fail. Re-running `generate-figures.js` produces identical data/SVG bytes; utility generator `--check` passes. E24 records outputs and actual support paths.
- Real-browser demo tests:1280×900,768×1024,390×844, with initial/revealed/sampled/comparison/reset states; keyboard Enter, boundary/invalid inputs, seed replay, raw estimates and comparison values.46 functional/bounds assertions pass. All three demos work directly from files without HTTP(S) requests and have no demo runtime exceptions. Passing document-width checks do not detect the internally scrolled chart in F06.
- Notes checked at430px: no page-level horizontal overflow or KaTeX error. Message/Explanation/Details structure is consistent; a few fast-message factual fixes remain below.
- Browser caveat: the unchanged `reference/fonts/YonseiBody.TTF` produces Chromium font-decoder warnings and associated FontFace promise errors on deck loads. It is unchanged from the frozen baseline and outside this child. Do not claim an entirely clean browser console; no shared-font edit is authorized here. F07 requests robust local labels, not a global font repair.
- Diff scope is confined to authorized L02 sources/assets/demos, direct OUTLINE surfaces and child logs. No change to the immutable backup, L01, later lecture sources, `reference/` or shared scripts. The reviewed-head commit after111ed9e changes only this child's job/work report.

## Findings
All locations below refer to the **reviewed head**, not future shifted pages. Titles/layout wording marked `[judgment]` may be improved directly by slides while retaining the stated correction. Every numbered item is self-contained.

### F01 — branch probability is not the fraction who reported the truth
- **Where:** `courses/trustworthy-ai/lec02-privacy-dp.html`, S46c/p18:646; related S73/p14:527,535 and S38a/p28:1000. Paired note:175,214–215. Demo2 `courses/trustworthy-ai/demos/rr-recovery/02-recovery.html`:56; Demo1 `01-mixing.html`:66.
- **Type:** fact. **Blocking: yes.**
- **Wrong / why:** “Only half answered truthfully” contradicts the protocol's75% truth-match chance and implies an exact finite count. The expected subtraction does not identify an actual truthful-branch subtotal. “Will differ a little” also promises a small nonzero sampling error.
- **Fix:** S46c → “The truthful branch carries half the signal in expectation.” [judgment] Keep45%×2=90% **estimate**. S73 label/alt → “50% chance of the truthful branch”; S38a → “True yes: 1/2 from the truthful branch + 1/4 from the coin = 3/4.” Synchronize the quick note messages/explanations, preserving the existing distinction between50% branch and75% match. Demo2 middle caption “truthful-yes part” → “after baseline subtraction” [judgment]; Demo1 “will differ a little” → “can differ by chance.” Optional clearer S45a/p11 title: “The First Coin Chooses the Branch” [judgment]. Do not change the tested arithmetic or identify respondents from the residual. **E22**.

### F02 — preserve the count's unit
- **Where:** `courses/trustworthy-ai/lec02-privacy-dp.html`, S07b/p5:231; paired note:75–79.
- **Type:** fact. **Blocking: yes.**
- **Wrong / why:** “604 of 1,800 checked candidates were verbatim” changes unique memorized examples into candidate slots; Table 2 notes duplicates across strategies. The Details have the right unit but the lecturer's quick Message does not.
- **Fix:** “604 unique memorized examples found among 1,800 selected candidates.” [judgment] Keep the historical/non-general-rate qualifier and the existing visual; use the same count unit in Message/Explanation. Source: **E23**, Carlini et al. §6.2/Table 2.

### F03 — absence of a guarantee is not impossibility of forgetting
- **Where:** `courses/trustworthy-ai/lec02-privacy-dp.html`, S59/p46:1605; paired note:561–565.
- **Type:** fact. **Blocking: yes.**
- **Wrong / why:** “Nothing memorized earlier is erased,” “does not erase anything” and “cannot remove that” overstate a scope limitation as an absolute statement about how fine-tuning changes a model.
- **Fix:** Main → “No privacy or erasure guarantee for pretraining data.” [judgment] Note Message/Explanation: DP fine-tuning's stated guarantee concerns its fine-tuning data; it does not guarantee removal of information learned earlier. Preserve the diagram and avoid an incidental-forgetting detour. **E23**, VaultGemma§1.

### F04 — do not call the test spans halves of the training unit
- **Where:** `courses/trustworthy-ai/lec02-privacy-dp.html`, S60c/p49:1683; paired note:593–597.
- **Type:** fact. **Blocking: yes.**
- **Wrong / why:** “Each split into two halves” follows the1,024-token-unit slide but the test compares a50-token prefix and50-token continuation. The procedure's source locator is also off by one page.
- **Fix:** Main → “About 1M training samples;50-token prompts,50-token continuations.” [judgment] Remove “halves”; keep the schematic and exact/near criterion. Note should describe those test spans without equating them to halves of the protected training unit. Change the **procedure** locator to §8, printed/PDFp.5; retain Figure 1/p.6 on S60d. **E23**.

### F05 — S36 combines the misconception, scope list and new delta definition
- **Where:** `courses/trustworthy-ai/lec02-privacy-dp.html`, S36/p32:1084–1105; matching note S36.
- **Type:** unmet request / design rule. **Blocking: yes.** `[judgment]`
- **Wrong / why:** The two cards, multiple scope fields, new approximate-DP line, full inequality and equation key recreate the compact textbook frame Albert asked to avoid. They require two distinct teaching steps, not smaller labels.
- **Fix:** Split into **S36a** (epsilon is not a leak percentage) and **S36b** (approximate DP also specifies delta), with paired notes and0.75min each, as plan-v4 specifies. Main keeps a simple concept exhibit and necessary qualifiers; exact event inequality/conditions stay in notes and existing tech S06/S08. No added total time, repeated definition or compressed prose.

### F06 — the sampled uncertainty chart hides its right edge on desktop/tablet
- **Where:** `courses/trustworthy-ai/demos/rr-recovery/03-uncertainty.html`:62–81, live `#hist` and comparison view; `rr-pages.css`:20,82–85. Main anchorS76/p22.
- **Type:** unmet request / design rule. **Blocking: yes.** `[judgment]`
- **Wrong / why:** After Run 1/Run 100, at1280×900 the live chart is720px wide inside a640px panel; the right tail/150% endpoint and labels require horizontal scrolling. The scroll hint is hidden. At768px the chart also overflows its panel without the hint. The out-of-range tail is part of the lesson, not optional decoration.
- **Fix:** Give the desktop live histogram enough layout width to show the full axis/tail at legible size, e.g. put it below the inputs [judgment]. Do not shrink plot labels. For any remaining tablet/narrow internal scroll, show a reliable affordance and preserve keyboard access/equivalent text. Verify sampled and comparison states at all three widths, not only the empty chart. Preserve math/generator outputs.

### F07 — missing glyphs remove diagram distinctions
- **Where:** `courses/trustworthy-ai/lec02tech.html`, S20/p20:368–371 (`M₁`, `M₂`, `Mₖ`); main `lec02-privacy-dp.html`, S33b/p31:1075, S36/p32:1089–1092 and S37/p35:1213 (cross marks).
- **Type:** design rule. **Blocking: yes.**
- **Wrong / why:** In the exact-head browser render all three tech mechanism suffixes become missing-character boxes; the main cross marks do too. The labels should not depend on a particular system fallback font.
- **Fix:** Use robust local labels such as M1/M2/Mk, or properly drawn local subscripts, and a supported text/vector cross treatment. [judgment] Recheck all listed frames at final size. Do not edit shared fonts, reduce type or alter the math.

### F08 — make the Gaussian scale constant positive
- **Where:** `courses/trustworthy-ai/lec02tech.html`, S14/p12:227–228; `lec02-privacy-dp-note.html`, S43/p41:509.
- **Type:** fact. **Blocking: yes.**
- **Wrong / why:** The statement only requires c² above a threshold; a negative c would make the stated lower bound on sigma vacuous. This omission originated in plan-v3/E20 as well, not only implementation.
- **Fix:** “Choose a constant **c>0** with…” in tech and the note calibration. Keep the existing0<epsilon<1,0<delta<1 and sufficient-not-optimal qualifications. **E22** corrects the plan/source register. No new theorem or computation needed.

### F09 — synchronize the actual sections, line pointers and return description
- **Where:** `courses/trustworthy-ai/OUTLINE.md`:76,203–215; `OUTLINE.md`:194 and other changed L02 lookup rows; work-r1's block summary (record the correction in work-r2, never edit frozen work-r1).
- **Type:** unmet request. **Blocking: yes.**
- **Wrong / why:** “Motivationp1–8/8min” includesS21's extra minute; randomized-responsep9–24 has23min, not24. Actual A is1–7/8min; B is8–24/24min. Several semantic pointers are stale (e.g. “not a leak percentage”:1108 points toS70, while S36 starts1084; Apple crop isS61b, notS61a). “NIST A.1” misattributes Dwork–Roth. “Each returns to its slide” is not what the generic hyperlink does.
- **Fix:** Rebuild the directly affected L02 entries from final IDs/headings/line numbers after F05:58-target count, correct block boundaries, matching note minutes and final pages. Attribute Gaussian Theorem A.1 to Dwork–Roth. Describe the supported new-tab/close-tab return accurately unless F11 is implemented. The global outline linter checks resolvability, not these meanings; do a manual spot-check. No unrelated outline cleanup.

## Nonblocking refinements — slides decides
### F10 — self-contained tech attribution and acronym
- **Where:** `courses/trustworthy-ai/lec02tech.html`, S16a/p15:289–296 and S21/p21:410–411; note S54c:553 already expands PLD.
- **Type:** preference. **Blocking: no.** `[judgment]`
- Add a short “elementary extension of the two-coin calculation” source line toS16a (E20/E22, Dwork–Roth§3.2), and expand “privacy loss distribution” once onS21 or omit the acronym. Formulas are already supported; no new source hunt is required.

### F11 — direct-open demo return convenience
- **Where:** `courses/trustworthy-ai/demos/rr-recovery/{01-mixing,02-recovery,03-uncertainty}.html`:15–16; anchorsS74/p15,S75/p20,S76/p22.
- **Type:** preference. **Blocking: no.** `[judgment]`
- The deck opens each page in a labelled new tab, and closing it preserves the original context; that satisfies the chosen classroom route. However, clicking “Lecture2 deck” loadsS01, not the adjacent instruction's slide15/20/22. A local, tested direct-context return would be nicer for a directly opened demo. Do not modify `reference/`; if not implemented, keep the instructions and OUTLINE honest about the two routes.

## Coverage against Albert's requests
| Request | Status at reviewed head |
|---|---|
| C01 review course notes | L02 full pass done; bounded fixes pending |
| C02 mixed-background/high-level engineering | Mostly done; F01/F05 remaining |
| C03 clean/less text | Mostly done; F05/F06/F07 remaining |
| C04 duration | Done:80.0 including demos; F09 record boundaries |
| C05 interesting recent material | Done: dated/qualified VaultGemma and Apple |
| C06 working-student overview/trends | Done |
| C07 quick+deep linked notes | Structure done; factual synchronization F01–F04/F08 |
| C08 outdated/incorrect information | Major baseline repairs done; F01–F04/F08 remaining |
| C09 PR/sequential commits/updates | L02 content committed; later lectures/PR correctly pending |
| C10 L01 overview/motivation | Prior approved L01 untouched |
| C11 more interesting examples allowed | Done without catalogue expansion |
| C12 remove duplicate closings | Done |
| C13 one/two-line ending | Done |
| C14 no opening contents | Done |
| C15 proceed with course scaffold | Done within L02 sequential gate |
| C16 retain original slides in backup | Done: archive unchanged |
| C17 more incremental slides | Substantially done; F05 one further split |
| C18 interactive p recovery | Three functional pages done; F01 labels/F06 chart remaining |
| C19 binary case in lecture | Done, in24-minute core block |
| C20 approved revised stages | Honored; no new approval needed for bounded repairs |

## Plan issues and deferred items
plan-v4 accepts the useful extra tech splits, local support files, ordinary math keys, both documented source crops and the provider-attributed prompt wording. E22–E25 record the probability/calibration clarification, exact study labels/locators, implemented provenance and narrower NIST audit scope. The reported math-block padding is not a prose-compression violation; no visual overflow was found there. No repeated debate about approved optional layout choices.

Incoming references remain report-only: `lec14-agentic-threats-note.html`:358 and `-note-ko.html`:607 cite old L02 p61; targetS61a/S61b become final p54/p55 under the requested split. Resolve in the L14 child/final course audit. Global design exemplars/counts and unsupported legacy `backup-governance-note.html` pointers are outside this child; no edit authorized. Parent records remain deferred to the separate post-approval integration checkpoint.

## Next handoff
Implement **F01–F09** under plan-v4; F10/F11 are optional. Copy this review and plan unchanged with the current child living files. Commit/push correction content and return **work-r2** with exact content/head SHAs, every F-ID disposition, actual ID/page/time mapping and changed-slide/browser checks. Recheck changed slides and their neighbours only. Do not copy parent records, integrate, begin L03 or open/merge a PR at this stage.
