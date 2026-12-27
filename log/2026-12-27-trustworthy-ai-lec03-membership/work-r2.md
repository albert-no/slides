# Work report: round 2

job: 2026-12-27-trustworthy-ai-lec03-membership · plan: plan-v3.md (inherits plan-v2.md) · review: review-r1.md

## Commits

| Commit | Content |
|---|---|
| `11dcd55` | Log copy: `review-r1.md`, `plan-v3.md`, unchanged. |
| `854b40c` | Round-2 content: `lec03-mia.html`, `lec03-mia-note.html`, `lec03tech.html`, `checks/check-lec03-membership.py`. |
| next commit | This report plus refreshed `job.md`, `requests.md`, `evidence.md`. The pointer gives its SHA. |

No OUTLINE, `reference/`, `scripts/`, `backup/`, figure file, other lecture or parent record changed. `audit-*` folders were not copied.

## Findings

| Finding | Fix (current lines) |
|---|---|
| F01 label scale | The scoped key shrink (`.m3-key h3` / `.m3-key p` size and line-height overrides) is removed in main `lec03-mia.html:25–27` and tech `lec03tech.html:26–28`. Key text uses the canonical body `p`; the "Reading key (added)" tag is 1.25rem (`.m3-key-tag`, `:25`). Applies to S36 `:701`, S59b `:1567`, tech S08 `:124`. The S59b key was shortened, not shrunk; the crop keeps its full semantic content with `max-width:1140px` (`:22`). Primary diagram labels raised from 21–22px to 25–26px: S20 `:326` (eyebrows in sentence case, right boxes widened), S21 `:359`, S23 `:383`, S56 `:1390`, S47 `:1488`, S61a `:1579`, S72d `:1708`, S40 `:1730`, S49a `:1773`, S50 `:1823` (SVG rebuilt), S51 `:1846`; generated G01–G07, G14, G15 through the checker (axis labels, legends, bar values, sub-labels). ROC dots now carry bare threshold numbers with a "DOT LABEL = THRESHOLD" key and two FPR/TPR rows. Tech S12 `:164` mean labels 26, boundary/observed/ratio 25. Ticks, eyebrows and source tags stay secondary. Data coordinates and values unchanged. |
| F02 S56 | Slide `:1410` "Retrieval alone does not establish training membership." Note `:344`: lookup is a use-time operation; a retrieved document may or may not also have been in training. |
| F03 Marek selection | S72d `:1708–1723`: "SHOWN IN THIS COMPARISON" / "NOT SHOWN HERE", new alt text. S72b Message (note `:433`) "the three selected adaptation datasets". S72d note `:452` selected-comparison wording; `:454` points to App. C.1 and §4.5 RQ5 (E26). Selected AUCs 0.90 / 0.89 / 0.62 unchanged. |
| F04 DP ceiling | S50 `:1826` "At a stated false-positive rate, DP bounds the catch rate."; SVG eyebrow "SAME STATED FALSE-POSITIVE RATE, DECLARED NEIGHBORING CHANGE". S72d muted line `:1723` "At each false-positive rate, DP sets a ceiling; measured values can sit below it." Note S50 `:497`. |
| F05 S64 note | `:470` "Records never used do not contribute a direct training trace; that does not prevent inference from related data or false membership flags." |
| F06 flip statistic | S59b note `:397–400`: the review's Message wording; flip defined as pairwise disagreement across target replicas with the §5.1 Eq. (1) estimate $2B_0B_1/[B(B-1)]$; ≈ 0.5 is balanced decisions, not sequential changes; "Each target's threshold was calibrated on nonmembers at the stated false-positive rate." (App. E.2.5, E.2.2; E27); Figures 2 and 5 named as distinct settings. Sample count still omitted; no per-run sequence or procedure. B0/B1 are not individually named because E27 does not assign them. |
| F07 tech S12 coverage (optional, taken) | `tech_curves()` at `checks/check-lec03-membership.py:412`, called at `:630`: regenerates both Gaussian paths (201 points, X = 156 + 96z, tolerance 0.051) and checks boundary, observation, markers and ratio label. A deliberately perturbed path made it fail. The ratio label was split into "IN curve" / "5.9 times higher" (`lec03tech.html:180–181`) after the render showed the curve crossing it; the check matches. |
| F08 handoff | Applied in course row 77 below with the exact wording. |

Preference items taken: labels shortened rather than shrunk (S20 eyebrows, S47 middle box, ROC dot labels); S47, S56 and S72d wording tightened. None declined.

## Splits and sequences

No splits, merges or reorders. Main 57 frames, 80.0 min, blocks 15 · 17 · 18 · 18.5 · 11.5; per-slide minutes, IDs and order as in work-r1. Note 57 articles, same IDs, order and h2. Tech 15 frames, map unchanged: S01 p1, S02 p2, S06 p3, S07 p4, S08 p5, S09 p6, S11 p7, S12 p8, S14 p9, S15 p10, S16 p11, S21 p12, S18 p13, S19 p14, S20 p15; retired S03, S04, S05, S10, S13, S17.

## Plan issues

1. **S50 source form.** S50 now carries the review's FPR-conditioned wording; its cite remains Dwork & Roth 2014, Def. 2.4 and Prop. 2.1, as in round 1. If you want the TPR ≤ e^ε·FPR + δ form attributed to a specific source, that needs an evidence entry; I did not add one.

## Unsourced items

None added.

## Checks

- `lint-deck.py`: ok on main, note and tech.
- `find-wordy.py` (main): no flags.
- `find-dense.py`: `L559 words=86` (S11), a baseline flag (91 words at baseline). Clean render.
- Parity script: main == note, 57/57, 80.0 min, no duplicate IDs. Only S01 differs (title `<br>`, accepted in round 1).
- `check-lec03-membership.py`: `OK: arithmetic (E07, E18-E23), geometry G01-G15, tech S12 curves, 57 main / 57 note / 15 tech frames, total 80.0 min, blocks 15 · 17 · 18 · 18.5 · 11.5`.
- Note at 430 px: 0 unclipped overflows.
- `outline-lint.py`: 0 stale pointers, 6 warnings, none from files changed here.
- Renders at `-r 60`: the worker read main p10–17, 21, 26–29, 35–36, 40–43, 46–49, 51–55 and tech p5, p8, and fixed tech p8 (ratio label overlap) and main p47 (G14 height 384 → 374, muted line clear of the cite). I re-rendered both decks and read main p27, p42, p48, p53 and tech p8: labels at body scale, no overflow, overlap, clipping or missing glyph.
- Lines spot-checked against the file: S56 `:1390`, S59b `:1560`, S72d `:1708`, S50 `:1823`, S51 `:1846`, S73 `:1885`, S70 `:1907`, counters, and the F02/F03/F05/F06 note wording.

## Shared-surface handoff (complete; replaces the work-r1 section)

Proposal only. No OUTLINE, navigation or cross-lecture file was edited.

### Section locations (first `<div class="slide"` line → last)

| Block | Pages | Lines |
|---|---|---|
| 1 Membership question and Homer case | 1–11 | `:45`–`:358` |
| 2 Signals, thresholds, references | 12–23 | `:359`–`:765` |
| 3 Error rates and base rates | 24–35 | `:766`–`:1389` |
| 4 Language-model evidence | 36–48 | `:1390`–`:1729` |
| 5 Defenses, bounds, audits and close | 49–57 | `:1730`–`:1913` |

Slide start lines:
- Block 1: S01 45, S05 56, S07a 84, S07b 110, S08 139, S10a 171, S10b 200, S13 229, S14 255, S17 290, S20 326
- Block 2: S21 359, S23 383, S24 410, S25a 439, S25b 496, S11 559, S31 621, S32 646, S33 671, S36 694, S37 713, S26 741
- Block 3: S41a 766, S41b 886, S42a 1006, S42b 1071, S43 1129, S45 1189, S46a 1241, S46b 1264, S46c 1286, S46d 1309, S46e 1331, S71 1362
- Block 4: S56 1390, S58a 1416, S58b 1437, S58c 1461, S47 1488, S59a 1510, S59b 1560, S61a 1579, S61b 1600, S72a 1619, S72b 1641, S72c 1664, S72d 1708
- Block 5: S40 1730, S64 1752, S49a 1773, S49b 1799, S50 1823, S51 1846, S52 1866, S73 1885, S70 1907

Tech lines: S01 40, S02 52, S06 80, S07 105, S08 119, S09 139, S11 152, S12 164, S14 191, S15 204, S16 217, S21 229, S18 242, S19 255, S20 269.

Counters: main `1 / 57` at `lec03-mia.html:1913`; tech `1 / 15` at `lec03tech.html:274`; note intro "57 slides, 80 minutes" at `lec03-mia-note.html:24`.

### Course `OUTLINE.md`

Line 42 (unchanged from work-r1):
```
| 3 | `lec03-mia.html` | Membership inference attacks | **rebuilt 2026-12-27 (job `2026-12-27-trustworthy-ai-lec03-membership`), 80 min, concept-first** (57 sl; note 57 entries, Message/Explanation/Details and sources; 2 cited paper-figure crops in `figs/lec03-membership/` + 15 generated inline exhibits; tech 15 sl) |
```

Line 77 (F08 wording):
```
| `lec03tech.html` | Wk 3 (MIA) | **Membership evidence, formally**: a score is not a membership probability; score direction and decision rule; likelihood ratio Λ(z) = q_IN/q_OUT under two fixed laws; one record under IN/OUT references (Carlini 2022 Fig. 3 crop); Gaussian fits as assumptions, two-fit comparison, equal-variance toy check; TPR/FPR condition on different groups; AUC with half-ties; precision needs the base rate; zero errors in n = 100 trials → one-sided 95% bound u ≈ 0.0295; DP neighbouring-world bound; audit bounds need uncertainty. Homer power derivation, standalone logit/offline recipe and full AUC proof retired; Gaussian likelihood ratio retained. | **rebuilt 2026-12-27** (15 sl; IDs S01, S02, S06–S09, S11, S12, S14–S16, S21, S18–S20; S03–S05, S10, S13, S17 retired) |
```

Line 117 (unchanged from work-r1):
```
- `lec03` 2 cited paper-figure crops (Carlini et al. 2022 Fig. 3 hard-outlier panel; Hayes et al. 2025 Fig. 5(b)) plus generated inline exhibits G01–G15 (redrawn Hayes Fig. 2(a) AUCs, Marek et al. Tables 2–3 AUCs, toy score distributions) — see its section.
```

Line 181 (unchanged from work-r1; merge with the L04/L05 deltas): "2026-12-27 note structure, shared with lec02 and lec03; lec04–lec14 notes still use the 2026-11-15 Message / Reading the slide / Script structure." If all three children land: "shared with lec02–lec05; lec06–lec14 …".

New leaf section, inserted after the lec02 section (before `## lec08-adversarial.html`, alongside the L05 section):
```
## lec03-mia.html

**Topic:** Membership inference, **80 minutes** (rebuilt 2026-12-27, job `2026-12-27-trustworthy-ai-lec03-membership`). Graduate working students, concept-first, no proofs. Was this record used? Why participation can be sensitive and why a flag is not a diagnosis; what the tester knows and sees; the Homer 2008 genomic-averages case and the NIH reassessment; model signals, thresholds and reference models (LiRA); TPR, FPR, ROC, AUC and the low-false-alarm corner; a 10,000-record base-rate walk-through (only 45% of flags are members); language-model evidence with matched splits (Hayes 2025, Marek 2026); defenses, DP bounds, audits; one-line close.

### Sections (57 slides, 80 min: membership and Homer 15 · signals and references 17 · error and base rates 18 · language-model evidence 18.5 · defenses, bounds, audits 11.5)

| Section | Slides (IDs) | Lines | Notable visuals |
|---|---|---|---|
| Membership question and Homer case | 1–11 (S01 S05 S07a S07b S08 S10a S10b S13 S14 S17 S20) | `:45`–`:358` | Homer averages vs known genome `:229`–`:289` · weak clues accumulate `:290` |
| Signals, thresholds, references | 12–23 (S21 S23 S24 S25a S25b S11 S31 S32 S33 S36 S37 S26) | `:359`–`:765` | overlapping score distributions `:496` · threshold flag `:559` · Carlini Fig. 3 crop `:694` · LiRA `:713` |
| Error rates and base rates | 24–35 (S41a S41b S42a S42b S43 S45 S46a S46b S46c S46d S46e S71) | `:766`–`:1389` | TPR / FPR denominators `:766`, `:886` · low-FPR corner `:1189` · 45% precision `:1309` · zero errors ≠ zero risk `:1362` |
| Language-model evidence | 36–48 (S56 S58a S58b S58c S47 S59a S59b S61a S61b S72a S72b S72c S72d) | `:1390`–`:1729` | matched splits `:1461` · Hayes Fig. 2(a) redraw (S59a) · Hayes Fig. 5(b) crop `:1560` · Marek AUCs `:1664` |
| Defenses, bounds, audits and close | 49–57 (S40 S64 S49a S49b S50 S51 S52 S73 S70) | `:1730`–`:1913` | DP limits evidence `:1773` · tests reveal failure `:1846` · pre-deployment request `:1885` · close `:1907` |

**Note:** one article per slide (Message with minutes → Explanation → Details and sources); 57 entries, 80.0 min. **Figures:** `figs/lec03-membership/SOURCES.md`; checks and exhibit regeneration in `checks/check-lec03-membership.py`. **Tech map:** S01 p1, S02 p2, S06 p3, S07 p4, S08 p5, S09 p6, S11 p7, S12 p8, S14 p9, S15 p10, S16 p11, S21 p12, S18 p13, S19 p14, S20 p15; retired S03, S04, S05, S10, S13, S17. The supplement drops the Homer power derivation, the standalone logit/offline recipe and the full AUC proof, and keeps the Gaussian likelihood ratio.
```

### Root `OUTLINE.md`

Line 37 (merge with the L04/L05 deltas): "Lecture 01 is a 35-minute motivational overview, Lecture 02 an 80-minute concept-first privacy/DP lecture and Lecture 03 an 80-minute concept-first membership-inference lecture (all revised 2026-12-27); the other lectures target 80 minutes each and remain the unrevised baseline until revised."

Line 109:
```
| Homer 2008 genome MIA, concept-first (released averages vs known genome; NIH access reassessment) | `courses/trustworthy-ai/lec03-mia.html:229` |
```

Optional lookup row:
```
| Membership-inference error rates and base rates, concept-first (TPR/FPR, ROC/AUC, precision at a base rate) | `courses/trustworthy-ai/lec03-mia.html:766`; formal `courses/trustworthy-ai/lec03tech.html:191-228` |
```

### Count locations

1. Course rows 42 and 77 (above). 2. Leaf section header "57 slides, 80 min". 3. Section-table ranges (above). 4. Deck counters, set locally: `lec03-mia.html:1913`, `lec03tech.html:274`, `lec03-mia-note.html:24`.

### External references into Lecture 03 (baseline file:line → proposed destination)

| Baseline reference | Current target | Proposed |
|---|---|---|
| `lec14-agentic-threats-note.html:992` | p51/p67 | auditing → S51 p54 `lec03-mia.html:1846`; denominators → S41a/S41b p24–25 `:766` / `:886` |
| `lec14-agentic-threats-note.html:1165` | p51/p67 | same |
| `lec14-agentic-threats-note-ko.html:1421` | 51쪽, 67쪽 | same |
| root `OUTLINE.md:109` | `lec03-mia.html:296` | `:229` |

`backup-governance-note.html:72` matches the grep only on DP wording; it is not a Lecture 3 reference. L02's and L04's notes mention Lecture 3 by topic only and stay correct.
