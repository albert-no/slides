# work-r1 — 2026-12-27-trustworthy-ai-lec11-synthetic-media

## Branch and commits

- Branch `2026-12-27-trustworthy-ai-lec11-synthetic-media`, from `f781750171f2b76f57b30e35db03f61e558236ec`.
- ID-only commit: `faf7dc7` (lec11tech S01–S14, 14 insertions / 14 deletions, nothing else; main/note IDs already existed).
- Record copy `7dac091` (job.md, requests.md, evidence.md, plan-v1.md, unchanged).
- Content `946bf79` (refresh to plan-v1: main 48, note 48, tech 8; packages X/Y).
- Design pass `8d36930` (F08–F10, F12; see Deviations → Design pass).
- Record fixes `be1d317`: note h1 and audience line aligned to plan-v1 (title "Synthetic Media, Different Evidence"; mixed-background graduate working students); `SOURCES.md` display widths (1080 px), label sizes (24–25 units) and output hashes updated to the design-pass SVGs.
- This report is the head commit named in the pointer.
- Content diff without ID noise: `git diff faf7dc7 <head> -- courses/`.

## Packages

The plan's six packages ran as two workers plus integration.

- **X (`.m11x-`)**: P1 (S01, S04, S06, S11, S10, S13, S75, S76), P2 (S08, S09, S15, S18, S20, S21, S39, S44) and the P6 data surfaces: `source-data.json`, `generate-figures.py`, `SOURCES.md`, the four generated SVGs (`p3-threshold-toy`, `p3-base-rate-a`, `p3-base-rate-b`, `p3-raid-generator-bars`) and `checks/check-lec11-synthetic-media.py`.
- **Y (`.m11y-`)**: P3 (S49–S82 block), P4 (S60–S71 block), P5 (S85–S89, S73), the two source copies (`p3-liang-fig1a.png`, `p4-c2pa-manifest.svg`) and the tech content (S01, S02, S15, S16, S10a, S10b, S17, S14). The plan assigns tech to P6; Y built it. Reported as a package-boundary change; the content is as planned.
- **Integration (P6 local surfaces)**: 48 frames spliced in plan order (X p1–16, Y p17–48) with all retired baseline frames removed, including S74; package CSS hoisted to the head; orphan CSS removed (main `.def-card`, `.tm`, `td.num/th.num`, `table.tc`, `.fig-row`; tech `.muted`, `.def-card`, `.ta-algo`); counters `1 / 48` and `1 / 8`; S01 active in both; note intro and five-block pacing table rewritten; note→tech pointers rewritten as "frame Sxx, p. N of 8" (12 instances) plus "tech S15, p. 3 of 8" and "tech S16, p. 4 of 8"; generator tick sizes raised (data unchanged) and the four SVGs regenerated; source-copy sections for the two copied figures added to `SOURCES.md`; checker copied from X unchanged.
- No class-prefix collisions and no duplicate element ids in main, note or tech.

## Slide mapping

### Main/note (48 frames, 48 articles)

Old page = baseline ID number (74 frames). Lines are slide/article opening lines at the head commit.

| ID | old p | new p | min | main line | note line | heading |
|---|---|---|---|---|---|---|
| S01 | 1 | 1 | 0.5 | 57 | 38 | Synthetic Media, Different Evidence |
| S04 | 4 | 2 | 1.5 | 87 | 47 | A Plausible Image Is Not Enough |
| S06 | 6 | 3 | 1.5 | 120 | 56 | A Wrong Attribution Changes Decisions |
| S11 | 11 | 4 | 2 | 148 | 65 | Origin Is Not Truth |
| S10 | 10 | 5 | 2 | 177 | 74 | Three Evidence Routes |
| S13 | 13 | 6 | 1.5 | 210 | 83 | The Object Is an Output |
| S75 | new | 7 | 1.5 | 240 | 92 | Mixed Content Complicates Labels |
| S76 | new | 8 | 1.5 | 267 | 101 | Ask What the Evidence Covers |
| S08 | 8 | 9 | 1.5 | 288 | 110 | A Visible Label Communicates |
| S09 | 9 | 10 | 2 | 312 | 119 | An Embedded Signal Needs a Reader |
| S15 | 15 | 11 | 1.5 | 341 | 128 | Generation Is the Marking Opportunity |
| S18 | 18 | 12 | 2 | 365 | 137 | Detection Returns Evidence |
| S20 | 20 | 13 | 2 | 389 | 146 | A Cutoff Changes Mistakes |
| S21 | 21 | 14 | 1.5 | 399 | 155 | More Text Is Not Every Answer |
| S39 | 39 | 15 | 1.5 | 425 | 164 | SynthID Entered Gemini in 2024 |
| S44 | 44 | 16 | 2 | 444 | 173 | No Mark Does Not Mean Human |
| S49 | 49 | 17 | 1.5 | 471 | 182 | Scores Overlap |
| S77 | new | 18 | 1.5 | 479 | 191 | False Alarms Use Human Denominators |
| S50a | 50 (split) | 19 | 2 | 525 | 200 | Start With the Population |
| S50b | 50 (split) | 20 | 1.5 | 646 | 209 | Apply Two Different Rates |
| S50c | 50 (split) | 21 | 2 | 680 | 218 | Most Flags Are Human Here |
| S51 | 51 | 22 | 2 | 689 | 227 | One Percent Is Not One Percent |
| S78 | new | 23 | 2 | 718 | 236 | Change Prevalence, Keep Rates |
| S79 | new | 24 | 1.5 | 728 | 245 | Deployment Rates Need Evidence |
| S52a | 52 (split) | 25 | 2 | 763 | 254 | Compare Relevant Human Writers |
| S52b | 52 (split) | 26 | 2 | 790 | 263 | False Alarms Differed Across These Corpora |
| S80 | new | 27 | 1.5 | 807 | 272 | RAID Tests Generator Variation |
| S81 | new | 28 | 2 | 840 | 281 | Generator Choice Changed Detection Here |
| S58 | 58 | 29 | 1 | 849 | 290 | A Flag Is a Lead |
| S82 | new | 30 | 1.5 | 877 | 299 | An Inconclusive Result Can Be Honest |
| S60 | 60 | 31 | 1.5 | 907 | 308 | Record History Before Guessing |
| S61a | 61 (split) | 32 | 2 | 952 | 317 | A Manifest Groups Assertions |
| S61b | 61 (split) | 33 | 1.5 | 967 | 326 | Validation Checks the Record |
| S62 | 62 | 34 | 2 | 1003 | 335 | Edits Can Add Recorded Steps |
| S63a | 63 (split) | 35 | 1.5 | 1040 | 344 | Valid Is Not Trusted Automatically |
| S63b | 63 (split) | 36 | 1.5 | 1071 | 353 | Missing Is Not Invalid |
| S64 | 64 | 37 | 1.5 | 1106 | 362 | Preservation Is a Workflow Property |
| S47 | 47 | 38 | 1.5 | 1141 | 371 | A Standard Is Not a Deployment |
| S83 | new | 39 | 2 | 1167 | 380 | Conformance Adds Implementation Evidence |
| S66 | 66 | 40 | 1.5 | 1199 | 389 | Labels Should State Their Claim |
| S84 | new | 41 | 1.5 | 1227 | 398 | Keep the Evidence With the Decision |
| S71 | 71 | 42 | 2 | 1257 | 407 | Decide Which Fact Must Be Current |
| S85 | new | 43 | 2 | 1287 | 416 | The First Flag Was Inconclusive |
| S86 | new | 44 | 1.5 | 1320 | 425 | Request the Original and Context |
| S87 | new | 45 | 1.5 | 1351 | 434 | The Date Changes the Story |
| S88 | new | 46 | 2 | 1375 | 443 | Verify the Operational Fact |
| S89 | new | 47 | 2 | 1403 | 452 | Publish the Supported Claim |
| S73 | 73 | 48 | 1 | 1433 | 461 | Match the Claim to the Evidence |

Minutes sum: 80.0. Blocks P1 p1–8 12 · P2 p9–16 14 · P3 p17–30 24 · P4 p31–42 20 · P5 p43–48 10, as in plan Stage 3. Pages, IDs, titles and minutes match the plan's Stage 3 table row for row.

Main retired (46; old page = ID number): S02, S03, S05, S07, S12, S14, S16, S17, S19, S22–S38, S40–S43, S45, S46, S48, S53–S57, S59, S65, S67–S70, S72, S74. Split parents S50, S52, S61, S63 no longer exist as IDs (S50→S50a/b/c, S52→S52a/b, S61→S61a/b, S63→S63a/b). S46's compatibility point is merged into the S09 and S44 notes, as planned. S74 "Questions?" is retired; S73 is the sole ending.

### Tech (8 frames, optional, outside the 80 minutes)

Old page = ID number from the ID-only commit `faf7dc7`.

| ID | old p | new p | line | title |
|---|---|---|---|---|
| S01 | 1 | 1 | 30 | Synthetic Media: Evidence Statistics (pill "Lecture 11 · Technical Supplement") |
| S02 | 2 | 2 | 53 | When the Denominator Matters |
| S15 | new | 3 | 81 | Two Conditional Error Rates |
| S16 | new | 4 | 112 | A Score Is Not a Posterior |
| S10a | 10 (split) | 5 | 141 | Count Both Flag Sources |
| S10b | 10 (split) | 6 | 175 | Bayes Uses the Population |
| S17 | new | 7 | 185 | Validation States Are Not Truth Labels |
| S14 | 14 | 8 | 220 | Evidence Has Conditions (closer, `big-word`) |

Tech retired (10): S03 Watermark Statistics (divider), S04 The Green-List Rule, S05 An Idealized Null, S06 The z-Statistic and Its Threshold, S07 Why Evidence Grows Like √T, S08 Repeated Pairs, S09 Limits of Detection (divider), S11 The TV Bound on Any Detector, S12 Distortion-Free, S13 SynthID-Text: Seed, Tournament, Mean g-Score. Retired under the plan's binding safety exclusion; none migrated to notes. S10 "Base Rates: Who Is Behind a Flag?" split into S10a/S10b. S14 retitled from "z ∝ √T" to the plan closer.

## Deviations from the plan

- **Package boundaries.** Two workers instead of six packages (see Packages). Tech content was built by the P3–P5 worker, not P6.
- **S77 figure.** The plan's inventory lists `p3-threshold-toy.svg` for S20 p13, S49 p17 and S77 p18. S20 and S49 use that file; S77 (main line 479) uses an inline SVG drawn from the same E08 fixture (12 human toy scores, cutoff 0.5, FP 4/12 ≈ 33%), isolating the human row for the denominator point. No number changed. Proposed inventory text in the handoff reflects the files.
- **S66 locator moved to the note.** The NIST locator was removed from the S66 slide cite; the S66 note gives §4.2.2 and §4.3 pp. 33–34 (E02).
- **Tech S01 title.** h1 is "Synthetic Media: Evidence Statistics"; the plan's title "Lecture 11 · Technical Supplement" is the pill. Three-topic pill exhibit (error rates, base rates, validation states) as specified.
- **Note header** (intro paragraph and five-block pacing table, total 1–48 / 80) rewritten for the new structure. Scaffold, not content; please confirm.
- **Generated figure display.** All four generated SVGs display at 1080 px (1:1 with the 1080-unit viewBox) after the design pass.
- **Design pass (`8d36930`).** No slide, minute, fact, number, source or argument changed. Main 48 / tech 8 / note 48, minutes 80.0.
  - **F12 (canonical title frames):** main S01 and tech S01 lost `spacer-lg` and the inline `font-size:1.8rem` speaker line; both use the canonical pill → h1 → divider → subtitle → speaker → course/date flow.
  - **F10 (essential figure text at body size):** essential SVG text raised to 25 units at 1:1 render (25 px):
    - main S01 title card 20/21 → 25 (viewBox 400×400 → 400×430);
    - S04, S06, S11, S13, S75, S08, S09, S18, S21, S39 20/21 → 25; S10, S15 likewise, with diagrams recomposed (taller viewBox, wider boxes, moved arrows); S76, S44 remaining 20/21 labels → 25;
    - S77 readings and keys 23 → 25;
    - S50a, S50b, S51, S58, S82, S60, S71, S88 24 → 25; S79, S52a, S80, S61b, S62, S63a, S63b, S64, S83, S66, S84, S86 22–24 → 25;
    - generated SVGs: threshold toy (S20, S49) axis title 22 → 25, legend 23 → 25, img height 430 px → width 1080 px; base-rate A/B (S50c, S78) row labels 22 → 25, img width 1000 → 1080 px; RAID bars (S81) axis title 24 → 25, img width 940 → 1080 px; generator docstring states the rule (word labels 25 units, numeric ticks 24);
    - tech S16 captions 23 → 25 and decision lines 24 → 25; tech S17 header, row labels and cells 23/24 → 25.
  - **F08 / F09 (no sub-body prose, canonical rhythm):** full audit, no further change needed. No sub-body `font-size` on prose in scoped CSS (only `.m11y-close` 3.4rem and `.m11y-close-sub` 2rem); no inline prose `font-size`; keys and side keys inherit body size; no `line-height` below 1.5; no tables in main; tech `.m11y-math` padding 14px 28px.
  - **Render fix outside F08–F12:** `overflow: visible` on `.m11x-fig svg` and `.m11y-fig svg`, because outlined boxes touching x = 0 or x = 1080 lost half their stroke (S60, S62, S63a, S64, S83, S84, S86).
  - **Left below 25 on purpose:** S77 numeric ticks 22 units; generator numeric ticks 24 units; source copies S61a (C2PA vector, 12 px in a 201-unit viewBox, ≈19.9 px rendered) and S52b (Liang raster crop) are not repainted, and each carries an external body-size key (see Plan issues 1).

## Plan issues

1. **Source-copy figures below body size.** The plan requires unmodified source copies (V2 Liang Fig. 1a crop, V4 C2PA Fig. 1 vector) and also normal body treatment for primary labels. Internal text renders at about 16 px (S52b, Liang) and about 19.9 px (S61a, C2PA). Both are kept intact; axis meaning, "lower is better", both series and the 2023-versions qualifier (S52b) and Claim Signature / Claim / Assertions glosses (S61a) are repeated at body size beside them. Please confirm this satisfies the plan, or direct otherwise.
2. **NIST page pinning.** E02 records which sections were read (§1 pp. 1–2; §3 overview/§3.1 pp. 3–5; §3.2 pp. 21–23; §3.3 pp. 29–31; §4.2.2, §4.3 pp. 33–34) and the claims for the document as a whole, but no per-claim page. Slide cites attribute claims to specific ranges: S08 (line 308) "§3, pp. 3–5: labels communicate a claim; they are not themselves proof"; S75 (line 263) and S04 (line 116) "§1, pp. 1–2, and §3, pp. 3–5" for mixed content and for authentic content in misleading context (S11). The S75 note states the page is not isolated. Please pin the pages, or approve changing these cites to a section list.

## Unsourced or flagged items (left as is, not corrected)

- **S18 three result states** (detected / not detected / inconclusive): an illustrative simplification, labelled "Illustrative states" on the slide; not a vendor UI and not taken from a source.
- **S79 chip "Length"** (main line 744): not backed by E05 or E06. The note calls it a general teaching reminder. Keep, reword, or remove: slides-review to decide.
- **"ASAP"** (S52a, main line 777 "from the ASAP dataset"; note S52a): the acronym is not expanded because no evidence entry gives its expansion.
- **S08 / S75 / S11 / S04 NIST locators**: page attribution more specific than E02 confirms (Plan issue 2).

## Assets (`courses/trustworthy-ai/figs/lec11-synthetic-media/` unless noted; sha256 at the head commit)

| file | sha256 | origin / use |
|---|---|---|
| source-data.json | ee7fccc917f7217748992bb67946676a2aa6d4df0dec3e746115130256bcc14e | P6; published E05 cells and fictional E08 fixtures in separate sections (E11) |
| generate-figures.py | efd9d9a28556bed227f0675cbebff870aec7d13c2fa2636dd48bab5d6cc50b3a | P6; stdlib arithmetic and SVG only |
| SOURCES.md | b9d5002c7df70f0836117f571915cf72d3c29205a54d79e5fdb0154c315eba35 | P6; provenance, locators, reproduction |
| p3-threshold-toy.svg | c95f01d8e7a1061e273b31a44a2759a5b9eb37463fe76abcd15536b10da24e6c | generated, E08; S20, S49 |
| p3-base-rate-a.svg | ca6a5931b38ea3163d1c301fc2adc55e9d58d855ad7e47e8dee6f5e5d0de14b4 | generated, E08 fixture A; S50c |
| p3-base-rate-b.svg | 6ec960b53ba57ad480b16e654113d383c87ca77330f4651a834291f1110e0ff7 | generated, E08 fixture B; S78 |
| p3-raid-generator-bars.svg | afeddba946e7b953d63f00494814f1c3396d4da9a3ded2084f7348e7a6e060de | generated, E05 published cells; S81 |
| p3-liang-fig1a.png | 26453450de69fb436fb8d9a8affd694ebfd6337424810be181630e9e2a2c38f4 | source crop, E06; S52b |
| p4-c2pa-manifest.svg | 1d0a2e7fe557029044f03ac9f84fe690089052ee7a23b0319c1d38370835fdfe | byte-identical source copy, E03; S61a |
| `checks/check-lec11-synthetic-media.py` | 873acbc8fac5ad154724fb3908eed28aa09ddaed8ba43bcb9a49be8f71a21794 | P6 checker |

Provenance (full rows in `SOURCES.md`):
- **RAID (S80, S81):** Dugan et al., ACL 2024, final PDF https://aclanthology.org/2024.acl-long.674.pdf (fetched copy sha256 830c6b045d5c66f0c82f51f758274d38d00757382942da60c315689b97424189). Table 15, PDF p. 27, GPTZero row: Mistral base/chat 28.9/95.6, MPT base/chat 24.8/85.9. Condition: per-domain target 5% human FPR; §5.2 metric; App. F.2 (PDF p. 23) and App. C (PDF pp. 15–16) per E10; achieved FPR Table 13, PDF p. 26. Tech S16 cites §5.2.
- **Liang (S52b):** arXiv 2304.02819v3 (10 Jul 2023; Patterns 4(7):100779, 2023), PDF sha256 9019ad9a465a7e5a6d13e372a1eccbb51321aa50a046e4510385865234194efb. PDF p. 6, Fig. 1 panel a only (label, seven detector rows, legend, axes, x title; panels b–d and caption excluded). `pdftoppm -r 200 -f 6 -l 6 -x 100 -y 320 -W 1112 -H 630 -png -singlefile` (poppler 22.12.0); output 1112×630.
- **C2PA (S61a):** https://spec.c2pa.org/specifications/specifications/2.2/specs/_images/Manifest.drawio.svg, fetched 2026-12-27, byte-identical (3659 B); C2PA 2.2 §1.3 Fig. 1. Tech S17 cites §1.3.1 and §15.1–15.3.
- **SynthID (S39):** Google DeepMind blog, 14 May 2024, https://deepmind.google/blog/watermarking-ai-generated-text-and-video-with-synthid/ ; fetched, quotes checked. Historical provider statement (E07).
- **NIST (P1, P2, P4):** NIST AI 100-4, Nov 2024 (E02); see Plan issue 2 for locator precision.
- **Fictional fixtures (E08), all labelled illustrative:** threshold toy (S20, S49, S77; tech S15), base-rate A/B (S50a–c, S51, S78; tech S02, S10a, S10b), S85–S89 editorial case.

Reproduce: from `figs/lec11-synthetic-media/`, `python3 generate-figures.py --check`; from any directory, `python3 -I courses/trustworthy-ai/checks/check-lec11-synthetic-media.py` (absolute path).

## Checks

Run at the head commit (`8d36930` content) unless stated.

- `lint-deck.py`: `ok` for main, note and tech.
- `tai-batch/check.py main note`: `main==note True`, 48/48 headings; `minutes 80.0`; `dup ids []`.
- `checks/check-lec11-synthetic-media.py` (run from `/tmp` with `-I`): structure, titles, time, fixtures, provenance, figures, links, usage, retired all PASS; `9/9 groups pass`. Mutation demo (temporary heading rename and denominator change) failed the checker as required, then restored (worker X run).
- `generate-figures.py --check`: `all four SVGs match a fresh build`.
- Counters: main `1 / 48`, tech `1 / 8`; S01 active in both.
- `find-wordy`, main: L520 (21w, S77), L684 (21w, S50c), L713 (17w, S51), L723 (18w, S78), L758 (16w, S79), all plot keys rendering on one line (§1 key exception). Tech: L180 (16w, S10b key). Review prompts only.
- `find-dense`: main L399 (S21, 96 words, mostly SVG labels and aria-label in a two-card exhibit); tech L175 (S10b, 87 words). Both render cleanly.
- `note-narrow.sh` at 430 px (design-pass run; the note is unchanged since `946bf79`): `n=0 unclipped overflows`.
- Renders: all 48 main + 8 tech pages rendered at -r 60 and inspected after the design pass; no overflow/overlap found.

### Fixed before push (`be1d317`)

- `SOURCES.md` output hashes and Display section matched to the design-pass SVGs (all four at 1080 px; labels 24–25 units). `generate-figures.py --check` still passes.
- Note audience line now reads "mixed-background graduate working students" (job.md, plan Stage 1); note h1 now uses the plan title "Synthetic Media, Different Evidence".
- After the fix: lint ok ×3; `check.py` 48/48, 80.0; lecture checker 9/9 groups pass.

## Parent shared-surface handoff (proposal only; the child did not edit any OUTLINE or cross-lecture reference)

The child changed no root or leaf `OUTLINE.md`, no sibling deck or note, no talk outline, no backup archive and no parent log. Line numbers below are at the head commit; shared-file line numbers are at the baseline (unchanged on this branch).

**Final counts:** 48 main / 48 note / 8 optional tech; 80.0 min. Plan targets met; no owner-approved split or count change.

### Root `OUTLINE.md`

- **Line 37** (`courses/trustworthy-ai/` entry): replace "Lectures 03–14 target 80 minutes each and remain the unrevised baseline until revised" so L11 is no longer in the unrevised set (parent combines with sibling status), and insert the plan's L11 clause (plan-v1 line 634) with one wording fix:

  > Lecture 11 is an 80-minute synthetic-media evidence lecture for mixed-background graduate working students (48 main frames, 48 paired notes, 8 optional technical frames). Marking coverage, detector error denominators and historical population/generator comparisons lead to established C2PA record validation, signer trust and contextual decisions. A completed fictional editorial case distinguishes an old image's provenance from today's operational fact. Formal detail is limited to benign detector statistics and functional validation states. See `courses/trustworthy-ai/OUTLINE.md` for the full map and sources.

- **Lookup table:** the root has no existing L11 row to replace (rows 157–191 on watermarks point to `courses/privacy/` and `talks/`, not L11). Add:

| Topic | Location |
|---|---|
| Synthetic-media evidence routes and origin versus truth | `courses/trustworthy-ai/lec11-synthetic-media.html:177` (S10 p5) · `:148` (S11 p4) |
| Marking coverage and detector compatibility | `courses/trustworthy-ai/lec11-synthetic-media.html:312` (S09 p10) · `:341` (S15 p11) · `:444` (S44 p16) |
| Detector threshold and false-alarm denominator | `courses/trustworthy-ai/lec11-synthetic-media.html:389` (S20 p13) · `:479` (S77 p18) · `courses/trustworthy-ai/lec11tech.html:81` (S15 p3) |
| Base rates and reliability among flags | `courses/trustworthy-ai/lec11-synthetic-media.html:525` (S50a–c pp19–21) · `:689` (S51 p22) · `:718` (S78 p23) · `courses/trustworthy-ai/lec11tech.html:141` (S10a p5) · `:175` (S10b p6) |
| Historical population and generator evaluation | `courses/trustworthy-ai/lec11-synthetic-media.html:763` (S52a/b pp25–26) · `:807` (S80/S81 pp27–28) |
| Established C2PA record validation versus trust and context | `courses/trustworthy-ai/lec11-synthetic-media.html:952` (S61a/b pp32–33) · `:1040` (S63a/b pp35–36) · `courses/trustworthy-ai/lec11tech.html:185` (S17 p7) |
| Completed editorial evidence-to-decision case | `courses/trustworthy-ai/lec11-synthetic-media.html:1287` (S85–S89 pp43–47) · `:1433` (S73 p48, sole ending) |

- **Line 197** ("`lecNNtech.html` (15 supplements)"): unaffected.

### Leaf `courses/trustworthy-ai/OUTLINE.md`

- **Line 50, lecture-index row:** replace with

  `| 11 | `lec11-synthetic-media.html` | Synthetic-media evidence: marking coverage, qualified detector statistics, provenance validation and contextual decisions | **refreshed 2026-12-27** (48 main frames, 48 paired notes, 80 min; 8 optional tech frames; concept-first mixed-background graduate working students; no compulsory activity). Five blocks: motivation 1–8 · marking 9–16 · detector evidence 17–30 · provenance 31–42 · editorial decision 43–48. Motivation-first and one brief ending; original 74/74/14 version preserved in the pre-refresh archive. |`

- **Line 61, slide-ID description:** "lec01–lec11 use sequential `S01…SNN`" no longer holds for L11. Proposed L11 clause (parent merges with sibling clauses): "lec11 (refresh 2026-12-27) keeps baseline IDs S01–S73 where retained, retires 46 baseline IDs including S74, splits S50→S50a–c, S52→S52a/b, S61→S61a/b, S63→S63a/b and adds S75–S89; ID order is not page order (see its section). lec11tech uses deck-qualified S01–S17 (S10→S10a/b; S15–S17 new)."

- **Line 85, technical-index row:** replace with

  `| `lec11tech.html` | Wk 11 (synthetic-media evidence) | Conditional sensitivity/FPR; score versus posterior; prevalence-weighted flag counts and Bayes formula; functional validation status versus trust/context | **refreshed 2026-12-27** (8 optional frames, outside 80-minute core; no watermark construction, undetectability/hardness theory, evasion or distribution-distance proof) |`

- **Lines 471–552** (everything under `## lec11-synthetic-media.html`, line 470, up to but not including `## lec12-fairness.html`, line 553): replace with the following, keeping the heading.

  - **Topic and argument:** `log/2026-12-27-trustworthy-ai-lec11-synthetic-media/plan-v1.md` lines 663–666 verbatim (two paragraphs, beginning "**Topic:** Synthetic-media evidence" and "The48-frame target begins with a fictional harbor notice"), spacing normalized.

  - **Sections — 48 main frames, 80 minutes:**

| Section | Pages | Minutes | Stable IDs in order | Start line (main / note) | Key destinations |
|---|---|---:|---|---|---|
| Motivation and evidence routes | 1–8 | 12 | S01, S04, S06, S11, S10, S13, S75, S76 | `:57` / `:38` | Fictional incoming notice; origin not truth; marking/detection/provenance; scope and mixed content |
| Marking boundary | 9–16 | 14 | S08, S09, S15, S18, S20, S21, S39, S44 | `:288` / `:110` | Visible disclosure versus embedded signal; compatible reader; toy cutoff; historical 2024 SynthID statement; absence is not human authorship |
| Detector evidence | 17–30 | 24 | S49, S77, S50a, S50b, S50c, S51, S78, S79, S52a, S52b, S80, S81, S58, S82 | `:471` / `:182` | Fixed toy scores; FPR/base rates; Liang 2023 population scope; RAID 2024 generator variation; inconclusive is not accusation |
| Provenance and decision requirements | 31–42 | 20 | S60, S61a, S61b, S62, S63a, S63b, S64, S47, S83, S66, S84, S71 | `:907` / `:308` | Manifest/validation/trust; missing versus failed; preservation/conformance; auditable evidence record; current operational question |
| Editorial decision and brief ending | 43–48 | 10 | S85, S86, S87, S88, S89, S73 | `:1287` / `:416` (S73 `:1433` / `:461`) | Flag/absent record → supplied original → old capture date → fictional facilities confirmation → text notice; one/two-line ending |
| **Total** | **1–48** | **80** | **48 unique main IDs and paired notes** | | **Match the claim to the evidence** |

    Followed by: "Blocks are teaching groups, not divider slides."

  - **Key primary evidence:** plan-v1 lines 683–687 verbatim (NIST AI 100-4; Liang et al.; Dugan et al. RAID; C2PA 2.2 and conformance program; Google DeepMind 14 May 2024), spacing normalized.

  - **Active visual and data inventory** (plan-v1 lines 690–702, with the S77 row corrected to the files):

| Asset | Source/fixture and reading key | Main destination |
|---|---|---|
| `p3-threshold-toy.svg` | Explicitly fictional fixed 12 human / 8 generated scores; rule ≥ cutoff; at .5 FP 4/12 and TP 6/8, at .7 FP 1/12 and TP 4/8; dot strips, not fitted densities | S20 p13 `:389`, S49 p17 `:471` (S77 p18 `:479` draws the human row of the same fixture inline) |
| `p3-base-rate-a.svg` | Fictional 10,000 items: 100 generated / 9,900 human; 80 TP, 20 FN, 99 FP, 9,801 TN; 179 flags, precision ≈ 44.7% | S50c p21 `:680` (fixture also on S50a/b pp19–20, S51 p22) |
| `p3-base-rate-b.svg` | Same assumed 80% sensitivity / 1% FPR, 20% prevalence: 1,600 TP, 400 FN, 80 FP, 7,920 TN; 1,680 flags, precision ≈ 95.2% | S78 p23 `:718` |
| `p3-liang-fig1a.png` | Liang v3 Figure 1a only; all seven historical detector rows, both original corpus bars/legend; human texts misclassified %, lower better; no panels b–d or source essays | S52b p26 `:790` |
| `p3-raid-generator-bars.svg` | RAID Table 15 GPTZero: Mistral base 28.9 / chat 95.6, MPT base 24.8 / chat 85.9; 0–100% generated-output detection; target 5% human FPR; four exact source cells only | S81 p28 `:840` |
| `p4-c2pa-manifest.svg` | Unchanged official 2.2 Figure 1 vector: manifest groups claim signature, claim, assertions; external plain-English key; no cryptographic mechanism | S61a p32 `:952` |

    Followed by plan-v1 line 702 verbatim (`source-data.json` / `generate-figures.py` / `SOURCES.md` / checker paragraph).

  - **Paired notes and optional technical companion:**

    > **Notes:** `lec11-synthetic-media-note.html` has 48 articles in main-ID/title/order parity (S01 `:38` … S73 `:461`), with frame budgets, an elapsed 80-minute clock and Message → Explanation → Details/source links. Every layer retains source date, cohort, metric, scope and limits. Notes do not resurrect retired techniques, legal timelines or vendor assertions. E05's superseded F.11 locator is replaced in teaching citations by the append-only E10 correction. Note→tech pointers name the frame and page ("frame S17, p. 7 of 8").
    >
    > **Tech:** `lec11tech.html` has 8 optional frames outside the core: S01 p1 `:30` "Synthetic Media: Evidence Statistics" (Lecture 11 · Technical Supplement); S02 p2 `:53` "When the Denominator Matters"; S15 p3 `:81` "Two Conditional Error Rates"; S16 p4 `:112` "A Score Is Not a Posterior"; S10a p5 `:141` "Count Both Flag Sources"; S10b p6 `:175` "Bayes Uses the Population"; S17 p7 `:185` "Validation States Are Not Truth Labels"; S14 p8 `:220` "Evidence Has Conditions". IDs are deck-qualified; baseline tech p1–14 received S01–S14 in the ID-only commit; S10 is split and S15–S17 are new. Retired: S03–S09, S11–S13.

  - **Retired active surfaces and preserved history:** plan-v1 lines 711–713 verbatim (two paragraphs), spacing normalized. Retired main IDs for reference: S02, S03, S05, S07, S12, S14, S16, S17, S19, S22–S38, S40–S43, S45, S46, S48, S53–S57, S59, S65, S67–S70, S72, S74.

  - **External semantic-reference ledger** (plan-v1 lines 716–730 with current lines):

| Old or incoming topic | Current L11 destination | Parent-only action |
|---|---|---|
| Detector threshold | Main S20 p13 `:389` / S49 p17 `:471`; tech S15 p3 `:81` | Benign fixed-score example; no watermark test construction |
| FPR versus reliability among flags | Main S77 p18 `:479` / S51 p22 `:689`; tech S10a/b pp5–6 `:141`/`:175` | Preserve exact conditioning groups; self-contained recall, not a duplicate membership-inference lesson |
| Population-specific evaluation | Main S52a/b pp25–26 `:763`/`:790` | Historical study only; full fairness tradeoffs remain L12 |
| Origin versus contextual truth | Main S11 p4 `:148`; case S87 p45 `:1351` | S84 p41 `:1227` concerns retaining evidence, not an old-date reveal |
| Manifest validation/trust | Main S61a/b pp32–33 `:952`/`:967`, S63a/b pp35–36 `:1040`/`:1071`; tech S17 p7 `:185` | Functional established semantics only |
| Former active watermark theory/attack topics | Retired main S16/S17/S19/S22–S38/S40–S43/S45; retired tech S03–S09/S11–S13 | Remove active prerequisite/lookup pointers; no redirection into excluded material |
| Former legal/vendor-current claims | Retired main S65/S67/S68 | Remove active current-status pointers; no replacement |
| Closing summary | Main S73 p48 `:1433` | One brief ending; old S74 retired |
| L08 robustness, L10 user-origin jailbreak, L13 untrusted runtime input | No expansion in L11 | Link by semantic destination only |

- **Line 677** (historical note about misplaced lec11 rebuild text in the lec12 section): historical; no change proposed.

### Cross-lecture and talk references (not edited)

| file:line | current text | proposed |
|---|---|---|
| `talks/261128yonseimath/OUTLINE.md:81` | "and conceptually in `courses/trustworthy-ai/` lec11 (S15–S20)" (the watermark mechanism and its z-test) | The z-test teaching is retired from L11 and the plan forbids redirection into excluded material. Proposed: drop the lec11 clause, leaving the `courses/privacy/` pointer. If a pointer is wanted: "`courses/trustworthy-ai/lec11-synthetic-media.html` p11–13 (S15, S18, S20: where marking can be applied, detection results, a toy cutoff; no z-test)". |
| `courses/trustworthy-ai/lec14-agentic-threats-note.html:1195` | "synthetic media, watermarks and provenance (Lecture 11)" | Topic-only; still accurate (marking is taught at S08–S44). No change. |
| `courses/trustworthy-ai/lec14-agentic-threats-note-ko.html` | no L11 page or ID pointer found | No change. |

No other `lec11` / "Lecture 11" page or ID pointer was found in `courses/` or `talks/` outside the L11 files, the L11 figure folder and the checker.

**Semantic ledger (one line):** evidence routes → S10, S11; marking boundary → S08–S15, S39, S44; detector result states and cutoff → S18, S20, S49; denominators and base rates → S77–S78, S50a–S51; deployment rates → S79; population and generator evaluation → S52a–S81; flag handling → S58, S82; provenance validation and trust → S60–S64, S47, S83; labels and decisions → S66, S84, S71; editorial case → S85–S89; ending → S73.
