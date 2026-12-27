# work-r2 — 2026-12-27-trustworthy-ai-lec06-hallucination

## Branch and commits

Branch `2026-12-27-trustworthy-ai-lec06-hallucination`, continuing from work-r1 head `aa9fc06` (no reset). Controlling files: `review-r1.md` (F01–F14) and `plan-v2.md`. Facts come only from `evidence.md` E01–E18.

- `467bc44` — records: review-r1, plan-v2 and refreshed living files.
- `5bdbb95` — content: F01–F13, S72 → S72a/S72b with a three-crop FActScore sequence; 54 main / 54 note / 18 tech, 80.0 min.
- The commit that adds this report also refreshes the living files.

Integrator re-verification on `5bdbb95`: lint ok ×3; `check.py` 54/54, 80.0, no duplicate IDs; `check-lec06-refresh.py` FIXTURES/GENERATOR/PATHS/ASSEMBLY OK (rc=0); full main (54) and tech (18) contact sheets at -r 60 viewed — no overflow, overlap or clipping. `factscore-fig1-top.png` (round 1) is deleted; it is unreferenced by any active file, listed as retired in the checker, and its provenance and hash stay recorded in SOURCES.md:42 and work-r1.

## 1. Files changed in `5bdbb95`

```
 M courses/trustworthy-ai/checks/check-lec06-refresh.py
 M courses/trustworthy-ai/figs/lec06-refresh/SOURCES.md
 D courses/trustworthy-ai/figs/lec06-refresh/factscore-fig1-top.png
 M courses/trustworthy-ai/figs/lec06-refresh/generate.py
 M courses/trustworthy-ai/figs/lec06-refresh/scifact-ofs.svg
 M courses/trustworthy-ai/figs/lec06-refresh/scifact-pair.json
 M courses/trustworthy-ai/figs/lec06-refresh/scifact-veriscore.svg
 M courses/trustworthy-ai/lec06-hallucination-note.html
 M courses/trustworthy-ai/lec06-hallucination.html
 M courses/trustworthy-ai/lec06tech.html
?? courses/trustworthy-ai/figs/lec06-refresh/factscore-fig1-facts.png
?? courses/trustworthy-ai/figs/lec06-refresh/factscore-fig1-paragraph.png
?? courses/trustworthy-ai/figs/lec06-refresh/factscore-fig1-prompt.png
```

Rechecked after the final SOURCES.md edit; the checker still reports all five OK (rc=0).

All paths are on the allowlist; no scratch files are committed. Nothing was touched in log/, OUTLINE.md, reference/, backup/, scripts/, other lectures or Korean files.

## 2. Per-finding disposition

All file paths are relative to `courses/trustworthy-ai/`. Line numbers are current working-tree lines.

- **F01 (S06):**
  - main `lec06-hallucination.html:166` now reads "lawyers submitted nonexistent judicial opinions generated with ChatGPT". The SVG aria-label at :168 matches.
  - The note S06 (`-note.html:75–81`) is updated in three layers:
    - The Message adds "generated with ChatGPT and kept defending them".
    - The Explanation adds "the court order identifies ChatGPT as the tool that generated them".
    - Details cite ECF 54, PDF p. 1, S.D.N.Y., with the CourtListener link (E18).
  - Gatekeeping, historical-limit and no-sole-causation caveats are kept.
- **F02 (S25):**
  - main :444 now reads "Observed match: 12/20 = 60%", and :448 reads "Synthetic sample; a match does not establish calibration."
  - The note S25 (:176–186) Explanation reads "among cases assigned 60% by a calibrated system, the long-run error frequency is 40%". It adds a not-a-fixed-count caveat and E18.
- **F03 (S55):** note :408 now reads "so consistency alone does not establish truth or rule out a systematic error." The main "not proof" line is unchanged.
- **F04 (article-local links):** each citation in the F04 table is wrapped in a link to the verified target, with locators kept. Article lines:

  | Article | Line(s) | Source linked |
  |---|---|---|
  | S04 | :53 | Farquhar, Min |
  | S13 | :98 | Lewis §2 |
  | S19 | :131 | Kalai 2509.04664v1 §4.1–4.2 |
  | S26, S96 | :187, :243 | Guo |
  | S39, S42, S43, S40, S41, S46, S44, S49, S48 | :308, :318, :328, :339, :350, :359, :369, :378, :387 | arXiv 2107.07511v6 |
  | S57 | :426 | Farquhar (Nature) |
  | S59, S60 | :447, :457 | Lewis |
  | S99 | :487 | Min |

  - The S04/S13 working definitions and diagrams are labelled as our synthesis.
  - Every note `href` was checked against evidence.md URLs: 11/11 present.
- **F05 (S11):** note Message at :89 now reads "For this workflow, assign an accountable reviewer before a consequential external send."
- **F06:**
  1. S43:
     - main :857 adds "**Target miss rate** α = 20%; a miss: true label outside the set". The labels sit on a single score baseline (preference taken).
     - The note (:328–337) introduces the target miss rate in the Message and Explanation, with "not exactly two misses per ten / not an individual-case guarantee".
  2. S41:
     - main :920 adds "**Exchangeable**: the sampling scheme treats every case position alike."
     - In the note (:350–357), i.i.d. is removed from the Message. The Explanation gives both the plain and the joint-distribution meaning. Details gloss i.i.d. as "independent draws from the same distribution".
  3. The fixed-score and exchangeable conditions now sit on the prominent statements:
     - S40: lead plus box, main :891–915.
     - S46: lead "Fixed score, exchangeable cases: the test score is equally likely to take any of the ten ranks" at :949, with the distinct-score qualifier kept. The note S46 Message adds the same conditions.
  4. S46:
     - main cite :971 reads "Appendix D, Theorem D.1 and proof (pp. 50–51)".
     - note :365 gives D.1 pp. 50–51, says D.2 is the upper bound, and cites E18.
     - Tech cites :298/:313/:353 use D.1; :364 keeps D.2 for the upper bound.
- **F07 (S101/S102a/S102b):**
  - main :1354 identifies "Llama-3.1-8B-Instruct: general-purpose instruction model" and "OpenScholar-8B: science-focused model", for the same closed-book task.
  - The S101 setup SVG (:1329–1353) expands "OpenFActScore (OFS)" and describes VeriScore as balancing supported claims and claim coverage.
  - S102a :1362 reads "Higher is better under this penalized support-precision score." S102b :1372 reads "VeriScore: higher F1@K under this evidence and scoring rule."
  - `scifact-pair.json:16,25` and `generate.py` were changed together and both SVGs regenerated. The checker GENERATOR section confirms byte-identity.
  - Central values, separate axes and the "Reported averages; spread omitted" key are unchanged. ± values stay in JSON and notes only.
  - Notes S101 (:505), S102a (:515) and S102b (:525):
    - Gamma 10 discourages short responses.
    - K = 19 is stated.
    - The score is not a percentage of true claims, and there is no significance or ranking claim.
- **F08 (tech):** all six q-hat SVG labels are replaced with the plain word "cutoff":
  - S89b :233 "cutoff = .50 (8th of 9)"
  - S90 :264, :269
  - S91 :285 onward
  - S93 :322, :329

  The symbolic $\hat q$ stays only in KaTeX (:215, :224, :305, :341, :353). Renders show no missing-glyph boxes.
- **F09 (label floor):**
  - Every primary authored diagram label named in F09 now uses font-size ≥25 in a 1080-unit viewBox, i.e. ≥24.8 px rendered. This was done by bumping about 122 labels and recomposing or shortening where needed. No rhythm tightening and no type shrink.
  - Main slides touched: S03, S04, S09, S11, S31, S96, S50, S97, S98, S38, S39, S42, S43, S40, S41, S44, S48, S54, S57, S59, S60, S99, S100, S101, S103, S61, S62, S104, S105.
  - Tech slides touched: S77, S82, S85, S86, S89b, S90, S91, S93, S93b, S94.
  - svgscan items still below 24.8 px are only secondary (full list in §7):
    - letter-spaced caps headers at 20–22
    - axis ticks
    - ordinal/rank numerals
    - the "?" marker
    - the S46 per-rank "1/10" labels
    - footer/pill
- **F10 (S72):** split into S72a and S72b:
  - **S72a** "A paragraph bundles many claims" (1 min), main :1244: prompt crop, then "ChatGPT's answer, 2023", then the paragraph crop.
  - **S72b** "Count supported claims separately" (1 min), main :1258: the nine-fact list crop with the original support marks and 66.7%, plus "One 2023 example, not ChatGPT's accuracy today" and the Wikipedia scope.
  - Crops:
    - Three unmodified 430-dpi crops from the same PDF; `factscore-fig1-top.png` is retired.
    - CSS is `.m6b-fs-row/-prompt/-arrow/-para/-facts` (main :39–43).
  - Note: S72a (:466) and S72b (:476) are new `m6b-art` articles. The time comes from S72's original 2 min.
- **F11:**
  - Tech S86 (:161–192): visible 1 / 0 ticks on a common 0–1 scale, with a dashed full-scale line.
    - The muted key reads "Bars: probabilities on one 0–1 scale (dashed line = 1), from illustrative logits z = (2, 1, 0)".
    - The cite reads "Bars: softmax probabilities from illustrative logits; our calculation".
  - Main S31 (:559–585):
    - The lead reads "Temperature scaling: divide the model's scores by one number T, *then* convert them to probabilities".
    - The SVG headers are "PROBABILITIES BEFORE / AFTER".
    - Values are .67/.24/.09 → .51/.31/.19, verified as softmax of (2, 1, 0) at T = 1 and T = 2.
  - Note S31 (:232) explains the same distinction.
- **F12:**
  - Main S01 (:57–78) and tech S76 (:40–48): `.spacer-lg` and the inline author font override are removed. The pill margin and the year-line margin-top match L01/L02.
  - Main S74 (:1634–1637) now uses the canonical `.end-slide` with `h2.big-word` and `.big-word-sub`, and the local override rules are removed. h2 "Evidence before confidence" matches the note.
- **F13 (S30):** main :551 now reads "**Diagonal**: perfect calibration." at body size, with the other keys kept. Note S30 (:221) adds "as the slide's key states".
- **F14:** shared and log surfaces were not edited. Complete data is in §8.
  - Inside the child boundary, SOURCES.md is fixed:
    - The semantic and RAG commands now include input PDF, `-singlefile` and output prefix.
    - Three FActScore crop rows are added with full commands, sizes and hashes.
    - The factscore-fig1-top row moves to a "Retired" section.
    - New SciFact SVG hashes are recorded.
    - A header line states the per-asset resolutions.
  - All six crop commands were rerun from the pinned PDFs on 2026-12-27; every output sha256 matches the repo file.
  - Checker updates:
    - `ALLOWED_FIGS` holds the three new crops.
    - `RETIRED_FIGS` allows the deletion.
    - STAGE3 has S72a/S72b at 1 + 1 min.
    - The counts are 54.

## 3. New/split IDs and final sequences

New main/note IDs: **S72a, S72b**, replacing S72. No other ID changed, no titles changed, and no IDs were retired besides S72. The tech deck has no ID changes: still 18 frames, already-split S89b/S93b/S93c.

**Main: 54 frames, 80.0 min. Note: 54 articles, same order, h2 = title.**

| p | ID | Title | min | main line | note line |
|---|---|---|---|---|---|
| 1 | S01 | Reliable answers need evidence | 0.5 | 57 | 31 |
| 2 | S03 | A fluent answer can mislead | 1.5 | 80 | 42 |
| 3 | S04 | Check claims, not polish | 1.5 | 108 | 53 |
| 4 | S09 | Truth and faithfulness differ | 1.5 | 133 | 64 |
| 5 | S06 | Unchecked citations reached court | 2.5 | 163 | 75 |
| 6 | S11 | Verification needs an owner | 1 | 199 | 87 |
| 7 | S13 | Prediction is not verification | 1.5 | 233 | 98 |
| 8 | S14 | Evidence can be unavailable | 1 | 264 | 109 |
| 9 | S18 | Scores can reward guessing | 1.5 | 289 | 120 |
| 10 | S19 | A safer rubric changes incentives | 1.5 | 319 | 131 |
| 11 | S20 | Similar accuracy can hide errors | 2 | 347 | 142 |
| 12 | S21 | An unknown needs a route | 1 | 359 | 154 |
| 13 | S24 | Confidence names an event | 1.5 | 393 | 165 |
| 14 | S25 | Calibration is a frequency claim | 2 | 419 | 176 |
| 15 | S26 | Read the reliability diagram | 2 | 452 | 187 |
| 16 | S27 | High confidence can overpromise | 1.5 | 486 | 198 |
| 17 | S28 | A gap score hides detail | 1.5 | 522 | 209 |
| 18 | S30 | Lower error need not mean calibration | 2 | 542 | 221 |
| 19 | S31 | Rescale confidence, not the winner | 1.5 | 559 | 232 |
| 20 | S96 | Saying “90%” is not validation | 1.5 | 587 | 243 |
| 21 | S50 | Not answering is an action | 1.5 | 618 | 254 |
| 22 | S52 | Fewer answers can mean fewer errors | 2 | 647 | 265 |
| 23 | S97 | The threshold depends on cost | 1.5 | 684 | 276 |
| 24 | S98 | A deferral still needs service | 1 | 719 | 287 |
| 25 | S38 | Sometimes return a set | 1.5 | 752 | 298 |
| 26 | S39 | Define candidates before coverage | 1.5 | 792 | 308 |
| 27 | S42 | Hold out data for the cutoff | 2 | 821 | 318 |
| 28 | S43 | The eighth score sets this cutoff | 2 | 854 | 328 |
| 29 | S40 | Coverage is an average guarantee | 2 | 891 | 339 |
| 30 | S41 | The assumptions travel with it | 1.5 | 917 | 350 |
| 31 | S46 | A fair rank explains coverage | 1.5 | 946 | 359 |
| 32 | S44 | A cutoff is not a probability | 1.5 | 975 | 369 |
| 33 | S49 | Average coverage can hide a group | 1.5 | 1005 | 378 |
| 34 | S48 | A set guarantee is not an answer certificate | 1.5 | 1036 | 387 |
| 35 | S54 | Grounding and checking do different jobs | 1 | 1068 | 396 |
| 36 | S55 | Disagreement flags uncertainty | 1 | 1104 | 405 |
| 37 | S56 | Group meanings, not spellings | 1.5 | 1132 | 415 |
| 38 | S57 | Consistency can still be wrong | 1 | 1144 | 426 |
| 39 | S58 | Retrieve evidence before writing | 1.5 | 1176 | 436 |
| 40 | S59 | Version matters as much as access | 1 | 1188 | 447 |
| 41 | S60 | Correct retrieval can still fail | 1.5 | 1217 | 457 |
| 42 | S72a | A paragraph bundles many claims | 1 | 1244 | 466 |
| 43 | S72b | Count supported claims separately | 1 | 1258 | 476 |
| 44 | S99 | A claim ledger finds different failures | 1.5 | 1268 | 487 |
| 45 | S100 | Resolve the claim before sending | 2 | 1299 | 496 |
| 46 | S101 | A 2026 audit tests more than tone | 1.5 | 1325 | 505 |
| 47 | S102a | OFS favors the general-purpose comparison | 1 | 1359 | 515 |
| 48 | S102b | Another metric reverses the order | 1 | 1369 | 525 |
| 49 | S103 | An evaluator also needs auditing | 1.5 | 1379 | 535 |
| 50 | S61 | Reward a useful “not yet” | 1 | 1420 | 545 |
| 51 | S62 | Report correct, wrong and deferred | 1.5 | 1454 | 555 |
| 52 | S104 | The pilot still has five errors | 2.5 | 1573 | 565 |
| 53 | S105 | Keep approval until the gap closes | 2.5 | 1600 | 574 |
| 54 | S74 | Evidence before confidence | 0.5 | 1634 | 583 |

Block sums:

| Block | Pages | Minutes |
|---|---|---|
| P1 | 1–12 | 17 |
| P2 | 13–24 | 19.5 |
| P3 | 25–34 | 16.5 |
| P4 | 35–45 | 14 |
| P5 | 46–49 | 5 |
| P6 | 50–54 | 8 |
| **Total** | | **80.0** |

**Tech (`lec06tech.html`, 18 frames, optional, untimed; new line numbers):**

| p | ID | Title | Line |
|---|---|---|---|
| 1 | S76 | Calibration and coverage: optional detail (title) | 40 |
| 2 | S77 | A confidence score needs an audit | 51 |
| 3 | S82 | Bins summarize observed outcomes | 82 |
| 4 | S83 | ECE weights absolute gaps | 114 |
| 5 | S84 | The declared bins give .10 | 125 |
| 6 | S85 | Fit temperature on held-out likelihood | 136 |
| 7 | S86 | Positive scaling preserves argmax | 161 |
| 8 | S88 | Marginal coverage needs conditions | 196 |
| 9 | S89 | The finite-sample index matters | 211 |
| 10 | S89b | Nine scores put the cutoff at .50 | 221 |
| 11 | S90 | Apply one score to every case | 250 |
| 12 | S91 | The test score joins the ranking | 279 |
| 13 | S92 | Uniform rank yields the bound | 302 |
| 14 | S93 | Ties can only enlarge inclusive sets | 317 |
| 15 | S93b | Too few scores give the full set | 338 |
| 16 | S93c | The upper bound needs distinct scores | 357 |
| 17 | S94 | Entropy counts meaning uncertainty | 368 |
| 18 | S95 | closer "if …, then …" | 394 |

## 4. Preferences

Taken:
- S43 single score baseline.
- Note S56: "enter one meaning cluster whose probability includes both answers" (:415).
- Note S52: "35 questions that still need an answer" (:265).
- Note header (:30): Message and timing → exhibit explanation → details, limits and primary links; formal derivations in the optional tech.
- S03/S04: "style alone does not establish whether the claims are supported" in note S03 (:42). The main S04 qualifier was already non-absolute.

Declined: none.

## 5. Plan issues

No argument, fact, scope or time conflict. One integration question for the parent (F14.4) is answered in §8.

## 6. Unsourced items

None. Every new fact traces to E02/E05/E06/E07/E08/E09/E10/E16/E17/E18. All 11 distinct note hyperlinks appear verbatim in evidence.md.

Labelled as illustrative or fictional, unchanged:
- the fixtures (E11–E14)
- the synthesis diagrams on S04 and S13, labelled "our synthesis" in the note

## 7. Checks run (exact output)

Commands run from the worktree root unless stated.

**Lint:**
```
python3 scripts/lint-deck.py courses/trustworthy-ai/lec06-hallucination.html
ok    courses/trustworthy-ai/lec06-hallucination.html
python3 scripts/lint-deck.py courses/trustworthy-ai/lec06-hallucination-note.html
ok    courses/trustworthy-ai/lec06-hallucination-note.html
python3 scripts/lint-deck.py courses/trustworthy-ai/lec06tech.html
ok    courses/trustworthy-ai/lec06tech.html
```

**find-wordy and find-dense:** review prompts only; all render without overflow.
- wordy L583 = S31 muted line; L941 = S46 cite qualifier; L949 = S46 lead with F06 conditions.
- dense L854 = S43; L946 = S46; L1420 = S61.

```
python3 scripts/find-wordy.py courses/trustworthy-ai/lec06-hallucination.html
  L583 <p> (16w): Illustrative scores (2, 1, 0); after uses X; our calculation. X is fitted on held-out data.
  L941 <p> (17w): Break either input and the guarantee lapses. No model-accuracy assumption; a weak score can give uninformative sets.
  L949 <p> (17w): Fixed score, exchangeable cases: the test score is equally likely to take any of the ten ranks.
python3 scripts/find-dense.py courses/trustworthy-ai/lec06-hallucination.html
  L854 [?]  words=90  li=0  p=3
  L946 [?]  words=89  li=0  p=2
  L1420 [?]  words=83  li=0  p=1
```

**Parity/minutes check (`check.py`):**
```
python3 $T/check.py lec06-hallucination.html lec06-hallucination-note.html
main==note True main==plan n/a 54 54
minutes 80.0
dup ids []
```

**note-narrow at 430 px:** docScrollW comes from the 1200-px probe window. The baseline note at HEAD gives the identical output.
```
$T/note-narrow.sh lec06-hallucination-note.html 430
W=430 docScrollW=1185 (n=0 unclipped overflows)
```

**Checker:**
```
python3 courses/trustworthy-ai/checks/check-lec06-refresh.py   (rc=0)
DATA       OK
FIXTURES   OK
GENERATOR  OK
PATHS      OK
ASSEMBLY   OK
```
The first run before the RETIRED_FIGS fix gave PATHS FAIL (1) for the deleted `factscore-fig1-top.png`. It was fixed by allowing the retired path.

**Crop reproduction:** all six `pdftoppm … -singlefile` commands in SOURCES.md were rerun from the pinned PDFs. Output sha256 values match the repo:

| File | sha256 |
|---|---|
| guo-fig1-bottom.png | 34dcdb65… |
| semantic-fig1a.png | 0c268a93… |
| rag-fig1-core.png | 80810c38… |
| factscore-fig1-prompt.png | 208fc532… |
| factscore-fig1-paragraph.png | 0c7f583c… |
| factscore-fig1-facts.png | 1183397b… |

**svgscan (rendered px < 24.8):**
- Main:
  - HTML: 52× brand-footer span at 11.5 and 1× title pill at 16 (shared components).
  - SVG: only secondary items:
    - caps headers at 20–22
    - ticks: S26, S27, S97 at 21; S43 scores at 22
    - S43 rank numerals at 20
    - S46 "1/10" per-rank labels at 20
    - S27 point letter "A" at 21
    - S99 "?" marker at 22
    - S105 step numerals at 22
- Tech:
  - HTML: footer spans and the pill only.
  - SVG: only 0/.5/1 ticks (S82, S86) and S89b ticks/.70 at 22.
- Full scan lists were kept as working files outside the repo.

**Renders (-r 60):**
- Main: all 54 pages read. No overflow, overlap, clipping or missing glyphs.
  - Tight but clear: S26/S27 muted line near the footer, S40 key/muted spacing, S100 muted line near the box.
  - S72a (p42) and S72b (p43) source text is legible at 1280×720.
- Tech: all 18 pages read. No q-hat boxes remain, and the S86 common scale is visible.

## 8. Shared-surface handoff (complete; integrator edits)

**Final counts:** 54 main / 54 note / 18 tech, 80.0 min.

**Resolution sentence for work-r2:** replace work-r1's blanket "(pdftoppm 22.12.0, -r 300)" with: "Per-asset extraction commands and resolutions are recorded in SOURCES.md (Guo 300 dpi, semantic entropy 250, RAG 250, FActScore 430)."

### 8.1 Root `OUTLINE.md:37` (bounded insertion; keep the course entry)

Replace only the clause "Lecture 01 is a 35-minute motivational overview and Lecture 02 an 80-minute concept-first privacy/DP lecture (both revised 2026-12-27); Lectures 03–14 target 80 minutes each and remain the unrevised baseline until revised." with:

> "Lecture 01 is a 35-minute motivational overview and Lecture 02 an 80-minute concept-first privacy/DP lecture (both revised 2026-12-27); Lecture 06 (hallucination, calibration, coverage and claim checking; 54 sl, 80 min, note 54, tech 18) was rebuilt concept-first in job `2026-12-27-trustworthy-ai-lec06-hallucination`; the other lectures target 80 minutes each and keep their current baseline until revised."

The parent reconciles the sibling statuses (L03–L05, L07–L14) in the same sentence when integrating. The rest of :37 is unchanged.

### 8.2 `courses/trustworthy-ai/OUTLINE.md`

**:45, lecture-index row (full replacement):**
```
| 6 | `lec06-hallucination.html` | Hallucination, calibration & reliability: why fluent answers need checking, confidence as a frequency claim, abstention and cost, conformal sets and their conditions, consistency/retrieval/claim-level checks, a bounded 2026 evaluator comparison, and a completed deployment decision | **rebuilt 2026-12-27** (54 sl, 80 min, concept-first; note 54 entries; tech 18 sl; running case: fictional travel-reimbursement policy P0/P1; pre-refresh version at baseline `f781750`) |
```

**:80, tech-index row (full replacement):**
```
| `lec06tech.html` | Wk 6 (hallucination) | when to use the supplement (S77); reliability bins and observed outcomes (S82); ECE = Σ_m (|B_m|/n)|acc(B_m)−conf(B_m)| (S83) with declared-bin example .10 (S84); temperature fit on held-out likelihood (S85); positive T preserves argmax, softmax probabilities on one 0–1 scale (S86); marginal coverage conditions (S88); finite-sample index k = ⌈(n+1)(1−α)⌉ and cutoff (S89, S89b: n = 9, α = .20 → 8th score .50); one fixed score for every case (S90); test score joins the ranking (S91); uniform rank yields the bound, Angelopoulos–Bates v6 Theorem D.1 (S92); ties enlarge inclusive sets (S93); k = n+1 gives the full set (S93b); the upper bound needs distinct scores, Theorem D.2 (S93c); discrete semantic entropy (S94) | **rebuilt 2026-12-27** (18 sl; IDs S76, S77, S82–S86, S88, S89, S89b, S90–S93, S93b, S93c, S94, S95; forced-errors section S78–S80 and dividers S81, S87 retired) |
```

**:123, figure inventory:**
- Remove the line "- `lec06` Vectara HHEM hallucination bar chart (inline SVG, data Sep 22, 2026)." It is retired.
- Add:
```
- `lec06` (2026-12 rebuild): `courses/trustworthy-ai/figs/lec06-refresh/` — crops `guo-fig1-bottom.png` (Guo et al. ICML 2017 Fig. 1 bottom), `semantic-fig1a.png` (Farquhar et al. Nature 2024 Fig. 1a), `rag-fig1-core.png` (Lewis et al. NeurIPS 2020 Fig. 1), `factscore-fig1-prompt.png` / `factscore-fig1-paragraph.png` / `factscore-fig1-facts.png` (Min et al. EMNLP 2023 Fig. 1 top example); generated `simpleqa.svg`, `scifact-ofs.svg`, `scifact-veriscore.svg` from `simpleqa.json` / `scifact-pair.json` via `generate.py`; provenance in `SOURCES.md`; checker `courses/trustworthy-ai/checks/check-lec06-refresh.py`.
```

**:62, history prose:** keep unchanged. It records historical revisions, including old "lec06 S08". Decision: leave as is. DESIGN_SYSTEM.md lec06 examples (:110, :385, :386, :392, :394, :395, :399) also stay unchanged as historical examples. `backup-governance-note.html:85` has no page pointer and needs no change.

**New section:** insert after the lec02 section, before `## lec08-adversarial.html`.

````
## lec06-hallucination.html

**Topic:** Hallucination, calibration and reliability, **80 minutes** (rebuilt 2026-12-27, job
`2026-12-27-trustworthy-ai-lec06-hallucination`). Graduate working students, concept-first, no proofs in the main deck.
Opens with a fluent but unsupported answer and Mata v. Avianca (nonexistent opinions generated with ChatGPT), then
separates prediction from verification and shows how accuracy-only scoring can reward guessing (SimpleQA, GPT-5 system
card). Confidence is treated as a frequency claim: reliability diagrams (Guo et al.), temperature scaling, abstention and
cost-dependent thresholds. Split conformal sets are built on a nine-score example with target miss rate α = 20%; the
guarantee is stated with its conditions (fixed score, exchangeable cases, marginal not per-case). Then consistency
(semantic entropy), retrieval (RAG) and claim-level checking (FActScore, claim ledger), a bounded 2026 SciFact comparison
where two metrics reverse the order, and a completed restricted-pilot decision. Ends once. Running case: fictional
travel-reimbursement policy P0/P1; all fixtures labelled illustrative.

### Sections (54 slides, 80 min: why fluent output needs verification 17 · confidence, abstention and cost 19.5 · what set coverage guarantees 16.5 · evidence and claim checking 14 · a bounded 2026 measurement case 5 · a completed deployment decision 8)

| Section | Slides (IDs) | Lines | Slides and notable visuals |
|---|---|---|---|
| Why fluent output needs verification | 1–12 (S01 S03 S04 S09 S06 S11 S13 S14 S18 S19 S20 S21) | `:57`–`:392` | title `:57` · fluent answer misleads `:80` · claims not polish `:108` · truth vs faithfulness `:133` · Mata v. Avianca chain `:163` · verification owner `:199` · prediction ≠ verification `:233` · evidence unavailable `:264` · scores reward guessing `:289` · safer rubric `:319` · SimpleQA correct/wrong/abstain bars `:347` · unknown needs a route `:359` |
| Confidence, abstention and cost | 13–24 (S24 S25 S26 S27 S28 S30 S31 S96 S50 S52 S97 S98) | `:393`–`:751` | confidence names an event `:393` · calibration as frequency `:419` · reliability diagram `:452`, `:486` · gap score `:522` · Guo Fig. 1 crop `:542` · temperature scaling `:559` · verbal confidence `:587` · abstention `:618`, `:647` · cost threshold `:684` · deferral service `:719` |
| What set coverage guarantees | 25–34 (S38 S39 S42 S43 S40 S41 S46 S44 S49 S48) | `:752`–`:1067` | return a set `:752` · candidates first `:792` · held-out cutoff `:821` · eighth score cutoff `:854` · average guarantee `:891` · assumptions `:917` · fair rank `:946` · cutoff ≠ probability `:975` · group coverage `:1005` · not an answer certificate `:1036` |
| Evidence and claim checking | 35–45 (S54 S55 S56 S57 S58 S59 S60 S72a S72b S99 S100) | `:1068`–`:1324` | grounding vs checking `:1068` · disagreement `:1104`, semantic entropy Fig. 1a crop `:1132` · consistency can be wrong `:1144` · RAG Fig. 1 crop `:1176` · version `:1188` · retrieval can fail `:1217` · FActScore crops `:1244`, `:1258` · claim ledger `:1268` · resolve before sending `:1299` |
| A bounded 2026 measurement case | 46–49 (S101 S102a S102b S103) | `:1325`–`:1419` | audit setup (OFS, VeriScore) `:1325` · OFS bars `:1359` · VeriScore reverses `:1369` · audit the evaluator `:1379` |
| A completed deployment decision | 50–54 (S61 S62 S104 S105 S74) | `:1420`–end | useful "not yet" `:1420` · report three outcomes `:1454` · pilot decision `:1573`, `:1600` · close `:1634` "Evidence before confidence" |

**Figures (`courses/trustworthy-ai/figs/lec06-refresh/`, provenance and crop commands in `SOURCES.md`):** see the figure
inventory entry; regenerate SVGs with `python3 courses/trustworthy-ai/figs/lec06-refresh/generate.py`; check with
`python3 courses/trustworthy-ai/checks/check-lec06-refresh.py`.

**Key citations:** Mata v. Avianca, S.D.N.Y. ECF 54 (2023-06-22) · OpenAI GPT-5 System Card (2025) and "Why language
models hallucinate" (2025) · Kalai et al., arXiv 2509.04664v1 · Guo et al., ICML 2017 · Angelopoulos & Bates,
arXiv 2107.07511v6 · Farquhar et al., Nature 630 (2024) · Lewis et al., NeurIPS 2020 · Min et al., EMNLP 2023 ·
Abu Ahmad et al., arXiv 2606.21359v2 (2026).

**Note:** `courses/trustworthy-ai/lec06-hallucination-note.html`, 54 articles keyed by `data-slide-id`, h2 = slide title,
Message (minutes, total 80.0) / Explanation / Details and sources with article-local primary-source links.

**Tech:** `courses/trustworthy-ai/lec06tech.html`, 18 slides, optional; see the Technical supplements table.

**History:** pre-rebuild deck (75 slides) at baseline `f781750`. Retired scope: forced-errors/Kalai bound section,
Vectara HHEM chart, trigram theorem, standalone proof slides in the main deck (formal coverage proof now in tech).
S72 was split into S72a/S72b in review round 1.
````

### 8.3 Yonsei talk notes (`talks/261202YonseifutureAI/`; parent resolves)

Both note files are unchanged.

| Location | Current text | Classification | Proposal |
|---|---|---|---|
| EN `-note.html:229`, KO `-ko-note.html:230` | "lec06 pp50, 54, 58–61 … baseline 467cf06" | Historical provenance, explicitly pinned. Verified at 467cf06: p50 "The Abstention Idea", p54 "Two Strategies", p58–60 RAG, p61 "Teaching 'I Don't Know'" | Leave unchanged |
| EN `-note.html:203`, KO `-ko-note.html:204` | "Course provenance: trustworthy-ai lec01 p14, lec06 p6" | Provenance (where the talk drew content), not active navigation. It has no explicit pin, but p6 is "Context: Mata v. Avianca (2023)" at 467cf06 | Either append ", baseline 467cf06" for symmetry with :229/:230, or, if the parent wants active navigation, point to current **S06, p5** ("Unchecked citations reached court") |

### 8.4 Old → new mapping (round 1 head 467bc44 → this revision)

- **S72**: was p42, main :1239 / note :466, 2 min. It becomes:
  - **S72a** "A paragraph bundles many claims", p42, main :1244 / note :466, 1 min
  - **S72b** "Count supported claims separately", p43, main :1258 / note :476, 1 min
- Every later slide moves +1 page: S99 p43→44, S100 44→45, S101 45→46, S102a 46→47, S102b 47→48, S103 48→49, S61 49→50, S62 50→51, S104 51→52, S105 52→53, S74 53→54.
- All other IDs keep page, title and minutes.
- Line numbers shift throughout because of the edits. The table in §3 is authoritative.
- Old r1 opening lines for reference:

  | Section | Old main line | Old note line |
  |---|---|---|
  | P1 | 55 | 31 |
  | P2 | 391 | 165 |
  | P3 | 748 | 298 |
  | P4 | 1063 | 396 |
  | P5 | 1308 | 495 |
  | P6 | 1403 | 535 |

- **Tech:** IDs, pages and titles unchanged. Line shifts, old → new:

  | ID | Old | New |
  |---|---|---|
  | S77 | 52 | 51 |
  | S82 | 83 | 82 |
  | S83 | 115 | 114 |
  | S84 | 126 | 125 |
  | S85 | 137 | 136 |
  | S86 | 162 | 161 |
  | S88 | 191 | 196 |
  | S89 | 206 | 211 |
  | S89b | 216 | 221 |
  | S90 | 245 | 250 |
  | S91 | 274 | 279 |
  | S92 | 297 | 302 |
  | S93 | 312 | 317 |
  | S93b | 333 | 338 |
  | S93c | 352 | 357 |
  | S94 | 363 | 368 |
  | S95 | 389 | 394 |

- Tech retirements versus baseline f781750: S78–S80 (forced errors), S81 and S87 (dividers).
- **Semantic ledger** (integration key for external references):

  | Topic | Main | Tech |
  |---|---|---|
  | Avianca / court citations | S06 | — |
  | Calibration | S24–S31, S96 | S82–S86 |
  | Abstention | S50, S52, S97, S98, S61 | — |
  | Conformal sets | S38–S48 | S88–S93c |
  | Semantic entropy | S55–S57 | S94 |
  | Retrieval / grounding | S54, S58–S60 | — |
  | Claim-level checking | S72a, S72b, S99, S100 | — |
  | 2026 evaluator audit | S101–S103 | — |
  | Decision | S62, S104, S105 | — |

  No other trustworthy-ai lecture points to lec06 pages or IDs (grep, read-only).
