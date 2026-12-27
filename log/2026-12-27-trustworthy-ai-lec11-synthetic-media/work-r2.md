# work-r2 — 2026-12-27-trustworthy-ai-lec11-synthetic-media

## Branch and commits

- Branch `2026-12-27-trustworthy-ai-lec11-synthetic-media` (base `f781750171f2b76f57b30e35db03f61e558236ec`; r1 head `2df9b72`).
- Record copy `b66d6b8`: review-r1.md and plan-v2.md added unchanged; job.md and evidence.md refreshed.
- Content `4607301`: review-r1 F01–F10 and F12 items 1, 2, 3 and 5. Files changed: main, note, tech, `checks/check-lec11-synthetic-media.py`, `figs/lec11-synthetic-media/SOURCES.md`, and the new `p3-liang-fig1a-top.png` and `p3-liang-fig1a-bottom.png`.
- The head commit for this round is this report (named in the pointer). Content diff: `git diff 2df9b72 4607301 -- courses/`.
- No OUTLINE, sibling deck, talk outline, backup archive or parent log was edited. Appendix A shared edits stay with the parent (§ Appendix A incorporation).

**Final counts:** 49 main / 49 note / 8 optional tech; 80.0 min. The only count change is the F08 split S52b → S52b1 + S52b2.

## Finding dispositions

M = main `lec11-synthetic-media.html`, N = note `lec11-synthetic-media-note.html`, T = `lec11tech.html`. Lines are at `4607301`.

| Finding | Disposition | Where |
|---|---|---|
| F01 S87 old capture vs today's closure | Fixed as specified. Label "Presented as photo from / today" vs "Record shows capture / last year"; bottom line "An old photo cannot show today's scene"; key "Last year's capture cannot document today's scene. Check today's closure separately."; aria text compares presenting the image as a photograph taken today against the record of capture last year and says closure is a separate question. Note Message and Explanation replaced with the review's explanation. Fictional case and S88/S89 decision unchanged. | M:1371–1390; N:443–445 |
| F02 S49 overlap | Replaced with "so no single cutoff perfectly separates these fictional human and generated texts." Fixed cohorts and both cutoff comparisons kept. | N:182–184 |
| F03 score vs posterior | T S16 "Unknown: abstain" → "Unknown:" / "not an 80% probability" (two bold lines), aria aligned. The separate lower rule about reporting "inconclusive" is kept (review: "Retain"). Note Details of S18, S49 and S82 now separate the evaluated-threshold/error-rate use of a raw score (RAID §5.2, E12) from the unsupported posterior reading. No new method or study. | T:112–133; N:142, 187, 313 |
| F04 S47 conformance | Sentence replaced with the review's wording; three questions kept. | N:380–382 |
| F05 S79 deployment rates | "must match" → bold "needs deployment validation" in the frame and aria text. Length stays a chip as an evaluation question. Note Message and Explanation replaced with the review's wording (length is not attributed to the cited studies). No SynthID length statement imported. | M:735–765; N:245 |
| F06 S80/S81 roles | S80 adds "RAID: a benchmark that evaluates generated-text detectors." Box 2 names the Mistral and MPT families and reads "base: non-chat version / chat: instruction-adapted"; aria matches. Note S80 gives the roles with locators (RAID §3.4, PDF p. 3, printed 12465; Table 10, PDF p. 18, printed 12480; E12) and states that no training recipe or causal tuning explanation is claimed. S81 note repeats the roles. Exact cells, the GPTZero 2024 snapshot, the 5% human-FPR target and the non-causal caveat are unchanged. | M:825–858; N:281–295 |
| F07 marking scope | S09 adds "Example: generation-time text marking" with aria updated. Note S09 rewritten and cites NIST §3/§3.1 (printed pp. 4–5, E13) for marking beyond the synthetic case. S10 note: "In this example, the generator adds a signal while creating text." S15 lead "This scheme's mark is added only where its generator runs marking"; boxes "This marking path adds this scheme's signal", "This scheme's mark not added", "Nothing to find, origin remains open"; aria matches; note S15 rewritten. | M:318–363; N:77, 119–121, 128 |
| F08 Liang labels | S52b split into S52b1 (top four rows) and S52b2 (bottom three rows plus legend and axis). Each crop is the original pixels, unchanged and unrepainted, shown larger. Each frame adds the lead "Human-written essays misclassified as AI (%); lower is better" and a body-size row key repeating detector names and both cohort values. All seven rows and both cohorts are kept across the pair. Both cites carry "2023 detector versions, not a current ranking". Recipe in § Assets. | M:797–823; N:263, 272 |
| F09 diagram weight | `font-weight="700"` added at the existing size to argument-bearing SVG text (size ≥ 25): 197 texts in main, 21 in tech (S02, S15, S16, S10a, S17). No size changed. Left normal on purpose: fictional tags ("Fictional item" S01, "the fictional harbor image" S10, "(fictional)" S60/S88), the size-22 S77 axis ticks, and the captured Liang/C2PA figures. The HTML box frames I viewed (p10, p11, p24, p28) already render bold. I viewed the affected frames: semantic colours are kept and nothing wraps differently. | main and tech SVGs |
| F10 S73 ending | Canonical closer: `h2.big-word` "Match the Claim / to the Evidence" (semantic two-line break) + `p.big-word-sub` "Verify the record. Check the context before acting." Custom `.m11y-close*` CSS removed. Note heading unchanged (title text identical). | M:1453–1457 |
| F11 handoff | Incorporated below (§ Appendix A incorporation). | — |

### F12 (nonblocking)

- **Taken:** 1 (NIST locators on note S75, S08, S82, S66 and main S75/S08 cites; the "locator unavailable" caveat removed), 2 (note S52a expands "Automated Student Assessment Prize (ASAP) dataset", Liang v3 PDF p. 2, E12; comment removed), 3 (`SOURCES.md` fictional-label sentence now distinguishes the visibly labelled threshold SVG from the base-rate SVGs described in captions), 5 (note S04 and S51 wording as suggested).
- **Declined:** 4 (tech S17 "Simplified workflow outcomes" relabel and the C2PA 2.2 §14.3 cite; optional, and I have not checked §14.3 against the source). 6 (S62 destination and an elapsed column; the pacing table is a block budget and still sums to 80).

## Split trail and time

- **Retired:** S52b (p26, 2 min).
- **New:** S52b1 p26 "False Alarms Differed Across These Corpora" (1 min) and S52b2 p27 "All Seven 2023 Detectors Showed the Gap" (1 min). P3 keeps 24 minutes.
- Every later page shifts by +1 (S80 p27→28 … S73 p48→49).
- Blocks: P1 p1–8 12 · P2 p9–16 14 · P3 p17–31 24 · P4 p32–43 20 · P5 p44–49 10 = 80.0. The note intro and pacing table are updated to match.
- Checker: the S52b row is replaced by `("S52b1", 1, "P3"), ("S52b2", 1, "P3")`, and the 48→49 count is updated in the docstring and the structure check. No arithmetic, provenance, source, threshold or boundary assertion changed.

## Slide mapping (at `4607301`)

### Main/note (49 frames, 49 articles)

| p | ID | min | main | note | title |
|---|---|---|---|---|---|
| 1 | S01 | 0.5 | 63 | 38 | Synthetic Media, Different Evidence |
| 2 | S04 | 1.5 | 93 | 47 | A Plausible Image Is Not Enough |
| 3 | S06 | 1.5 | 126 | 56 | A Wrong Attribution Changes Decisions |
| 4 | S11 | 2 | 154 | 65 | Origin Is Not Truth |
| 5 | S10 | 2 | 183 | 74 | Three Evidence Routes |
| 6 | S13 | 1.5 | 216 | 83 | The Object Is an Output |
| 7 | S75 | 1.5 | 246 | 92 | Mixed Content Complicates Labels |
| 8 | S76 | 1.5 | 273 | 101 | Ask What the Evidence Covers |
| 9 | S08 | 1.5 | 294 | 110 | A Visible Label Communicates |
| 10 | S09 | 2 | 318 | 119 | An Embedded Signal Needs a Reader |
| 11 | S15 | 1.5 | 348 | 128 | Generation Is the Marking Opportunity |
| 12 | S18 | 2 | 372 | 137 | Detection Returns Evidence |
| 13 | S20 | 2 | 396 | 146 | A Cutoff Changes Mistakes |
| 14 | S21 | 1.5 | 406 | 155 | More Text Is Not Every Answer |
| 15 | S39 | 1.5 | 432 | 164 | SynthID Entered Gemini in 2024 |
| 16 | S44 | 2 | 451 | 173 | No Mark Does Not Mean Human |
| 17 | S49 | 1.5 | 478 | 182 | Scores Overlap |
| 18 | S77 | 1.5 | 486 | 191 | False Alarms Use Human Denominators |
| 19 | S50a | 2 | 532 | 200 | Start With the Population |
| 20 | S50b | 1.5 | 653 | 209 | Apply Two Different Rates |
| 21 | S50c | 2 | 687 | 218 | Most Flags Are Human Here |
| 22 | S51 | 2 | 696 | 227 | One Percent Is Not One Percent |
| 23 | S78 | 2 | 725 | 236 | Change Prevalence, Keep Rates |
| 24 | S79 | 1.5 | 735 | 245 | Deployment Rates Need Evidence |
| 25 | S52a | 2 | 770 | 254 | Compare Relevant Human Writers |
| 26 | S52b1 | 1 | 797 | 263 | False Alarms Differed Across These Corpora |
| 27 | S52b2 | 1 | 811 | 272 | All Seven 2023 Detectors Showed the Gap |
| 28 | S80 | 1.5 | 825 | 281 | RAID Tests Generator Variation |
| 29 | S81 | 2 | 860 | 290 | Generator Choice Changed Detection Here |
| 30 | S58 | 1 | 869 | 299 | A Flag Is a Lead |
| 31 | S82 | 1.5 | 897 | 308 | An Inconclusive Result Can Be Honest |
| 32 | S60 | 1.5 | 927 | 317 | Record History Before Guessing |
| 33 | S61a | 2 | 972 | 326 | A Manifest Groups Assertions |
| 34 | S61b | 1.5 | 987 | 335 | Validation Checks the Record |
| 35 | S62 | 2 | 1023 | 344 | Edits Can Add Recorded Steps |
| 36 | S63a | 1.5 | 1060 | 353 | Valid Is Not Trusted Automatically |
| 37 | S63b | 1.5 | 1091 | 362 | Missing Is Not Invalid |
| 38 | S64 | 1.5 | 1126 | 371 | Preservation Is a Workflow Property |
| 39 | S47 | 1.5 | 1161 | 380 | A Standard Is Not a Deployment |
| 40 | S83 | 2 | 1187 | 389 | Conformance Adds Implementation Evidence |
| 41 | S66 | 1.5 | 1219 | 398 | Labels Should State Their Claim |
| 42 | S84 | 1.5 | 1247 | 407 | Keep the Evidence With the Decision |
| 43 | S71 | 2 | 1277 | 416 | Decide Which Fact Must Be Current |
| 44 | S85 | 2 | 1307 | 425 | The First Flag Was Inconclusive |
| 45 | S86 | 1.5 | 1340 | 434 | Request the Original and Context |
| 46 | S87 | 1.5 | 1371 | 443 | The Date Changes the Story |
| 47 | S88 | 2 | 1395 | 452 | Verify the Operational Fact |
| 48 | S89 | 2 | 1423 | 461 | Publish the Supported Claim |
| 49 | S73 | 1 | 1453 | 470 | Match the Claim to the Evidence |

Lines are the frame `div` and note `article` opening tags; I checked them against the files. Counter `1 / 49`; S01 active.

### Tech (8 frames, unchanged IDs and order)

S01 p1 :30 · S02 p2 :53 · S15 p3 :81 · S16 p4 :112 · S10a p5 :142 · S10b p6 :176 · S17 p7 :186 · S14 p8 :221. Counter `1 / 8`. Note→tech "p. N of 8" pointers are still correct.

## Assets (changed or new; sha256 at `4607301`)

| File | sha256 | Use |
|---|---|---|
| p3-liang-fig1a-top.png | cbf8b5d562d137d271e4b4fc790b420008fee895a2aa2c32ec267729acbdedbc | S52b1 p26 |
| p3-liang-fig1a-bottom.png | 61887672e37c09ca527cd962b0fedb7ca6932f68783dd8886feff06e017425b8 | S52b2 p27 |
| p3-liang-fig1a.png | 26453450de69fb436fb8d9a8affd694ebfd6337424810be181630e9e2a2c38f4 | unchanged; no longer referenced by the deck; kept as the r1 reproduction reference in `SOURCES.md` |
| SOURCES.md | cce2cc0dfae8abd2231cdb1f0bd2c2715f1bf3247ba924712aece20f275781ed | split crop sections, F12.3 wording |
| checks/check-lec11-synthetic-media.py | 147ce70978a70df151e01670c22ad60f7774ede2cac53b76d3a2c6a454b92273 | S52b1/S52b2 rows, 49 count |

**Crop recipe:** source is Liang arXiv 2304.02819v3 PDF (sha256 9019ad9a465a7e5a6d13e372a1eccbb51321aa50a046e4510385865234194efb), p. 6, Fig. 1a only. `pdftoppm -r 200 -f 6 -l 6 -x 100 -W 1112 -png -singlefile` with top `-y 320 -H 326` (1112×326) and bottom `-y 646 -H 304` (1112×304). Together the two crops are exactly the rows of the r1 crop (`-y 320 -H 630`). Re-running the r1 recipe reproduces the r1 hash. Generated SVGs were regenerated and are byte-identical (empty `git diff`).

## Checks (run at `4607301`)

- `lint-deck.py`: ok for main, note and tech.
- `find-wordy.py`: main 5 flags, tech 1, the same as at r1. No new flags.
- `check-lec11-synthetic-media.py`: 9/9 groups pass.
- `tai-batch/check.py`: main==note True, 49/49; minutes 80.0; no duplicate ids.
- Note at 430 px: 0 unclipped overflows.
- Crop hashes recomputed and matched.
- Renders at -r 60 (all 49 main, all 8 tech). I viewed main p10, 11, 24, 26, 27, 28, 29, 46, 49 and tech p4. No overflow, overlap or wrap problem. Row keys on p26/p27 are body size. The tightest fits are the S15 middle box (three lines) and the S80 box 2 line "chat: instruction-adapted"; both are inside their boxes.

## Plan issues (not decided by me)

1. Main S52a still says "from the ASAP dataset" without expanding it. The note expands it (F12.2). Review allows "US school-essay dataset" on main; I left the main text as is because F12.2 was optional on main. Say if you want it.
2. Tech S16's lower "Abstain: report 'inconclusive' when neither conclusion is supported" rule is kept, as F03 asked. Flagging in case review wants it reworded next to the new "Unknown" line.

## Unsourced or unverified items (left as is, flagged)

- S52b1/S52b2 row-key detector names (Originality.ai, Quil.org, Sapling, OpenAI, Crossplag, GPTZero, ZeroGPT) are transcribed from the figure itself. E06 records the values, not the names. The values in the keys match E06 and the crops.
- S80 box wording "Mistral, MPT families", "base: non-chat version" and "chat: instruction-adapted" paraphrases the RAID §3.4 / Table 10 role descriptions (E12). Please confirm the paraphrase against the source.

## Appendix A incorporation (parent handoff; proposal only, the child applied none of it)

The work-r1 handoff (frozen `work-r1.md` § "Parent shared-surface handoff") is incorporated in full, with items 1–7 below and the r2 substitutions. Where they conflict, this section supersedes work-r1. Shared-file line numbers are at the baseline (unchanged on this branch).

### Substitutions to the work-r1 handoff (deterministic)

- **Counts everywhere:** "48 main frames, 48 paired notes" → "49 main frames, 49 paired notes". Tech stays 8. Root L11 clause and leaf line-50 row likewise.
- **Plan-v1 topic paragraph (lines 663–666):** incorporate verbatim except "The48-frame target" → "The 49-frame target" (F08 split). That is the only wording change.
- **Five blocks (leaf line-50 row and section table):** motivation 1–8 · marking 9–16 · detector evidence 17–31 · provenance 32–43 · editorial decision 44–49.
- **Section table:**

| Section | Pages | Minutes | Stable IDs in order | Start line (main / note) | Key destinations |
|---|---|---:|---|---|---|
| Motivation and evidence routes | 1–8 | 12 | S01, S04, S06, S11, S10, S13, S75, S76 | `:63` / `:38` | as work-r1 |
| Marking boundary | 9–16 | 14 | S08, S09, S15, S18, S20, S21, S39, S44 | `:294` / `:110` | Visible disclosure versus embedded signal; generation-time marking example and compatible reader; toy cutoff; historical 2024 SynthID statement; absence is not human authorship |
| Detector evidence | 17–31 | 24 | S49, S77, S50a, S50b, S50c, S51, S78, S79, S52a, S52b1, S52b2, S80, S81, S58, S82 | `:478` / `:182` | as work-r1 |
| Provenance and decision requirements | 32–43 | 20 | S60, S61a, S61b, S62, S63a, S63b, S64, S47, S83, S66, S84, S71 | `:927` / `:317` | as work-r1 |
| Editorial decision and brief ending | 44–49 | 10 | S85, S86, S87, S88, S89, S73 | `:1307` / `:425` (S73 `:1453` / `:470`) | Flag/absent record → supplied original → old capture date (rules out "photo from today"; closure checked separately) → fictional facilities confirmation → text notice; canonical closer |
| **Total** | **1–49** | **80** | **49 unique main IDs and paired notes** | | **Match the claim to the evidence** |

- **Root lookup rows (main lines):**
  - S10 `:183` · S11 `:154`
  - S09 `:318` · S15 `:348` · S44 `:451`
  - S20 `:396` · S77 `:486` · tech S15 `:81`
  - S50a–c `:532` (pp19–21) · S51 `:696` · S78 `:725` · tech S10a `:142` · S10b `:176`
  - Historical population and generator evaluation → `:770` (S52a/S52b1/S52b2 pp25–27) · `:825` (S80/S81 pp28–29)
  - S61a/b `:972` (pp33–34) · S63a/b `:1060` (pp36–37) · tech S17 `:186`
  - Editorial case `:1307` (S85–S89 pp44–48) · `:1453` (S73 p49, sole ending)
- **Asset inventory:**
  - threshold SVG → S20 p13 `:396`, S49 p17 `:478` (S77 p18 `:486` inline)
  - base-rate-a → S50c p21 `:687` (fixture also S50a/b pp19–20, S51 p22)
  - base-rate-b → S78 p23 `:725`
  - **Liang row replaced by two rows:** `p3-liang-fig1a-top.png`, Liang v3 Fig. 1a top four detector rows with both cohort bars, unchanged pixels, with a body-size row key → S52b1 p26 `:797`; `p3-liang-fig1a-bottom.png`, bottom three rows plus legend and axis, unchanged, with a body-size row key → S52b2 p27 `:811`. Together they hold all seven historical rows, human texts misclassified (%), lower is better, 2023 versions.
  - raid bars → S81 p29 `:860`
  - C2PA vector → S61a p33 `:972`
- **Notes/tech paragraph:** "48 articles … (S01 `:38` … S73 `:461`)" → "49 articles … (S01 `:38` … S73 `:470`)". Tech line anchors S10a `:142`, S10b `:176`, S17 `:186`, S14 `:221` (work-r1 gave :141/:175/:185/:220).
- **Ledger current lines:**
  - Detector threshold S20 p13 `:396` / S49 p17 `:478`
  - FPR vs flags S77 p18 `:486` / S51 p22 `:696`; tech `:142`/`:176`
  - Population-specific evaluation S52a/S52b1/S52b2 pp25–27 `:770`/`:797`/`:811`
  - Origin vs contextual truth S11 p4 `:154`; case S87 p46 `:1371` (S84 p42 `:1247`)
  - Manifest validation/trust S61a/b pp33–34 `:972`/`:987`, S63a/b pp36–37 `:1060`/`:1091`; tech S17 p7 `:186`
  - Closing summary S73 p49 `:1453`
- **Talk pointer alternative (work-r1 table):** if a current pointer is kept, "p11–13 (S15, S18, S20 …)" is still correct; main lines `:348`/`:372`/`:396`. Item 4 below governs the action.

### Items 1–7

1. **Plan-v1 retirement paragraphs:** incorporate **plan-v1 lines 712–714** (two paragraphs: "This entire-section replacement removes…" and "Retired from all active main/notes/tech…"), not 711–713. Remove obsolete active navigation into the rigorous treatment; leave the separate collection untouched; no active path into excluded material.
2. **Leaf `courses/trustworthy-ai/OUTLINE.md`:** lines 9–11 drop the approved L11 from the unrevised baseline. Lines 57–60 record Message/Explanation/Details-and-sources as current for L11. Lines 61–62 keep their dated statements as history (with a current-exception clause for L11), not rewritten. The parent merges these with the accepted sibling metadata once.
3. **`courses/trustworthy-ai/backup-governance-note.html:101,112,750`:** historical and out of current scope (older numbering, retired topics). Bodies and the immutable archive are preserved; no retargeting to new L11 IDs and no restored excluded content. Any later authorised notice is metadata only.
4. **`talks/261128yonseimath/OUTLINE.md:79–82`:** keep the dated historical reuse at frozen `95df062f8f980c686f0ef45974ebd3f626ff79d2`. The parent removes only the implication that current L11 is a prerequisite and does not replace the historical provenance with the new S15/S18/S20. Talk bodies and other-course references are unchanged. This supersedes work-r1's "drop the lec11 clause" proposal.
5. **L14 notes:** English note baseline line 1195 and Korean line 1670 are topic-only counterparts. No page/ID retargeting. Apply the accepted L14 active/historical/archive scope; do not recreate retired clauses or edit additive archives. This corrects work-r1's "no L11 pointer found" for the Korean note.
6. **Semantic ledger by explicit IDs** (replaces work-r1's one-line numeric ranges):
   - marking → S08, S09, S15, S18, S20, S21, S39, S44
   - population/generator evaluation → S52a, S52b1, S52b2, S80, S81 (S52b descendants substituted)
   - provenance → S60, S61a, S61b, S62, S63a, S63b, S64, S47, S83

   The five section rows above stand in for the other ranges.
7. **Anchors:** every final main/note/tech anchor is in § Slide mapping and the substitutions above. The frozen work-r1 maps apply with those deterministic changes. I applied none of these shared edits.

Leaf replacement span is unchanged: lines 471–552 under heading 470, with L12 starting at 553 (baseline).
