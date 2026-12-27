# Work report: round 1

job: 2026-12-27-trustworthy-ai-lec03-membership · plan: plan-v2.md · coordinator rules: parent plan-v8.md

## Branch and commits

Branch `2026-12-27-trustworthy-ai-lec03-membership`, started from the frozen baseline `f781750171f2b76f57b30e35db03f61e558236ec`.

| Commit | Content |
|---|---|
| `344cbd4` | Tech IDs only: `data-slide-id="S01"`–`"S20"` added to the 20 baseline `lec03tech.html` frames, in baseline order. No other change. |
| `dba4d00` | Log copy: `job.md`, `requests.md`, `evidence.md`, `plan-v1.md`, `plan-v2.md`, copied unchanged from the working folder. |
| `f77a913` | Content: main deck, note, tech, `figs/lec03-membership/`, `checks/check-lec03-membership.py`. |
| next commit | This report. The pointer gives its SHA. |

Paths changed by `f77a913`:
- `courses/trustworthy-ai/lec03-mia.html`
- `courses/trustworthy-ai/lec03-mia-note.html`
- `courses/trustworthy-ai/lec03tech.html`
- `courses/trustworthy-ai/checks/check-lec03-membership.py` (new)
- `courses/trustworthy-ai/figs/lec03-membership/` (new): `SOURCES.md`, `carlini2022-fig3-hard-outlier.png`, `hayes2025-fig5b.png`

The generated exhibits G01–G15 are inline SVG in the deck. The checker regenerates them and compares them line by line. No OUTLINE, `reference/`, `scripts/`, `backup/`, other lecture, shared figure or parent record changed. The living files in the working folder are identical to the copies in `dba4d00` (checked with `cmp`). `audit-plan/` and `audit-stage4/` were not copied.

## Count, time and ID map

Main: 57 frames, 80.0 min. Note: 57 articles, same IDs and order. Tech: 15 frames. Decks read `1 / 57` and `1 / 15`.

| Block | Pages | IDs | Min |
|---|---|---|---|
| 1 Membership question and Homer case | 1–11 | S01 S05 S07a S07b S08 S10a S10b S13 S14 S17 S20 | 15 |
| 2 Signals, thresholds, references | 12–23 | S21 S23 S24 S25a S25b S11 S31 S32 S33 S36 S37 S26 | 17 |
| 3 Error rates and base rates | 24–35 | S41a S41b S42a S42b S43 S45 S46a S46b S46c S46d S46e S71 | 18 |
| 4 Language-model evidence | 36–48 | S56 S58a S58b S58c S47 S59a S59b S61a S61b S72a S72b S72c S72d | 18.5 |
| 5 Defenses, bounds, audits and close | 49–57 | S40 S64 S49a S49b S50 S51 S52 S73 S70 | 11.5 |

Per-slide minutes follow the plan-v2 frame specs.

Baseline → final:
- Split (all as planned): S07 → a/b; S10 → a/b; S25 → a/b; S41 → a/b; S42 → a/b; S46 → a–e; S58 → a–c; S59 → a/b; S61 → a/b; S72 → a–d; S49 → a/b.
- Kept IDs, final pages: S01 p1, S05 p2, S08 p5, S13 p8, S14 p9, S17 p10, S20 p11, S21 p12, S23 p13, S24 p14, S11 p17, S31 p18, S32 p19, S33 p20, S36 p21, S37 p22, S26 p23, S43 p28, S45 p29, S56 p36, S47 p40, S40 p49, S64 p50, S50 p53, S51 p54, S52 p55, S70 p57.
- New IDs: S71 p35, S73 p56.
- Every other baseline ID (S01–S70) is retired; none is reused.

Tech, final: S01 p1, S02 p2, S06 p3, S07 p4, S08 p5, S09 p6, S11 p7, S12 p8, S14 p9, S15 p10, S16 p11, S21 p12 (new), S18 p13, S19 p14, S20 p15. Retired: S03, S04, S05, S10, S13, S17.

## Deviations from the plan

1. **S41a exhibit shows counts.** The plan says "flagged members / actual members, no counts yet". The slide shows a grid of 100 members with 80 flagged and "TPR = 80 / 100 = 80%". These numbers are the S11 toy distribution at t = 4 (80% of IN at s = 4) and match S46b. The worker kept them because a concrete denominator reads faster. The denominator is still actual members, so the acceptance line holds. **I am asking for a ruling:** if you want the plan's count-free form, I will change the S41a exhibit and the checker's G-exhibit in round 2.
2. Muted secondary ROC lines on S42b, S43 and S45 were removed because they collided with the cite line. Their content is in the note Details.
3. S59a: "10M – 1018M" became "10M to 1018M" (lint dash rule). The values are unchanged (E10).
4. The 98.7654% in the plan and the 98.77% in the evidence are the same quantity at different rounding. The deck uses the evidence value.

## Plan issues

1. **Tech frames are math-only.** The plan's tech spec asks for one math block per frame. Eleven tech frames therefore carry a math block as their only exhibit; S02, S06, S08 and S12 also have a figure. The repo's visual-rich rule asks for a figure on every content slide. I followed the plan. Please confirm that a display math block counts as the exhibit for this optional supplement.

## Unsourced items

None added. Left out because `evidence.md` does not support them: the E17 training sample count, the δ used by Marek et al., Homer population numbers, a "first ever" claim, and "per-seed calibration" on S59b. In the note, "language models often report a transformed score" (S37) became a statement about the paper's own transform (Fig. 4), and "many evaluations" (S58a) became "some published evaluations".

## Checks

- `lint-deck.py`: ok on main, note and tech. The worker left one dash warning on S59a; I fixed it.
- `find-wordy.py` on main: no flags. On tech: 7 lines of 16–22 words, all math qualifications that render cleanly.
- `find-dense.py`: main S11 (`:559`, 91 words, mostly SVG text), tech S06 and S19. All are review prompts with clean renders.
- `check-lec03-membership.py` (run after my edit): `OK: arithmetic (E07, E18-E23), geometry G01-G15, 57 main / 57 note / 15 tech frames, total 80.0 min, blocks 15 · 17 · 18 · 18.5 · 11.5`.
- Parity script: main == note, 57/57, 80.0 min, no duplicate IDs. The only title mismatch is S01, an artifact of the `<br>` in its title.
- Note at 430 px: 0 unclipped horizontal overflows.
- Renders at `-r 60`: the worker read all 57 main and 15 tech pages. I re-rendered both decks and read main p9, p17, p21, p24, p33, p41, p47, p54 and tech p4, p12. None has overflow, overlap or a missing glyph.
- Facts spot-checked against `evidence.md`: S59a AUCs (0.592 … 0.553) against the E19 mapping, and S72c AUCs (0.90 / 0.89 / 0.62) against the Marek entry.

## Shared-surface handoff

This section is a proposal only. Per plan-v8, no OUTLINE, navigation or cross-lecture file was edited.

### Section locations (main deck; each location is the first slide's `<div class="slide"` line)

| Block | Pages | First → last slide line |
|---|---|---|
| 1 Membership question and Homer case | 1–11 | `:45`–`:358` |
| 2 Signals, thresholds, references | 12–23 | `:359`–`:765` |
| 3 Error rates and base rates | 24–35 | `:766`–`:1389` |
| 4 Language-model evidence | 36–48 | `:1390`–`:1728` |
| 5 Defenses, bounds, audits and close | 49–57 | `:1729`–`:1908` |

### Course `OUTLINE.md`

Replace line 42:
```
| 3 | `lec03-mia.html` | Membership inference attacks | **rebuilt 2026-12-27 (job `2026-12-27-trustworthy-ai-lec03-membership`), 80 min, concept-first** (57 sl; note 57 entries, Message/Explanation/Details and sources; 2 cited paper-figure crops in `figs/lec03-membership/` + 15 generated inline exhibits; tech 15 sl) |
```

Replace line 77:
```
| `lec03tech.html` | Wk 3 (MIA) | **Membership evidence, formally**: a score is not a membership probability; score direction and decision rule; likelihood ratio Λ(z) = q_IN/q_OUT under two fixed laws; one record under IN/OUT references (Carlini 2022 Fig. 3 crop); Gaussian fits as assumptions, two-fit comparison, equal-variance toy check; TPR/FPR condition on different groups; AUC with half-ties; precision needs the base rate; zero errors in n = 100 trials → one-sided 95% bound u ≈ 0.0295; DP neighbouring-world bound; audit bounds need uncertainty. Homer statistic, LiRA closed form and AUC proof retired | **rebuilt 2026-12-27** (15 sl; IDs S01, S02, S06–S09, S11, S12, S14–S16, S21, S18–S20; S03–S05, S10, S13, S17 retired) |
```

Replace line 117:
```
- `lec03` 2 cited paper-figure crops (Carlini et al. 2022 Fig. 3 hard-outlier panel; Hayes et al. 2025 Fig. 5(b)) plus generated inline exhibits G01–G15 (redrawn Hayes Fig. 2(a) AUCs, Marek et al. Tables 2–3 AUCs, toy score distributions) — see its section.
```

Line 181: after the change, lec03 also uses the 2026-12-27 note structure. Proposed: "2026-12-27 note structure, shared with lec02 and lec03; lec04–lec14 notes still use the 2026-11-15 Message / Reading the slide / Script structure." This must be merged with the L04/L05 deltas: if all three land, it becomes "shared with lec02–lec05; lec06–lec14 …".

Insert a new leaf section after the lec02 section (before `## lec08-adversarial.html`, line 241, alongside the L05 section):
```
## lec03-mia.html

**Topic:** Membership inference, **80 minutes** (rebuilt 2026-12-27, job `2026-12-27-trustworthy-ai-lec03-membership`). Graduate working students, concept-first, no proofs. Was this record used? Why participation can be sensitive and why a flag is not a diagnosis; what the tester knows and sees; the Homer 2008 genomic-averages case and the NIH reassessment; model signals, thresholds and reference models (LiRA); TPR, FPR, ROC, AUC and the low-false-alarm corner; a 10,000-record base-rate walk-through (only 45% of flags are members); language-model evidence with matched splits (Hayes 2025, Marek 2026); defenses, DP bounds, audits; one-line close.

### Sections (57 slides, 80 min: membership and Homer 15 · signals and references 17 · error and base rates 18 · language-model evidence 18.5 · defenses, bounds, audits 11.5)

| Section | Slides (IDs) | Lines | Notable visuals |
|---|---|---|---|
| Membership question and Homer case | 1–11 (S01 S05 S07a S07b S08 S10a S10b S13 S14 S17 S20) | `:45`–`:358` | Homer averages vs known genome `:229`–`:289` · weak clues accumulate `:290` |
| Signals, thresholds, references | 12–23 (S21 S23 S24 S25a S25b S11 S31 S32 S33 S36 S37 S26) | `:359`–`:765` | overlapping score distributions `:496` · threshold flag `:559` · Carlini Fig. 3 crop `:694` · LiRA `:713` |
| Error rates and base rates | 24–35 (S41a S41b S42a S42b S43 S45 S46a S46b S46c S46d S46e S71) | `:766`–`:1389` | TPR / FPR denominators `:766`, `:886` · low-FPR corner `:1189` · 45% precision `:1309` · zero errors ≠ zero risk `:1362` |
| Language-model evidence | 36–48 (S56 S58a S58b S58c S47 S59a S59b S61a S61b S72a S72b S72c S72d) | `:1390`–`:1728` | matched splits `:1461` · Hayes Fig. 2(a) redraw (S59a) · Hayes Fig. 5(b) crop `:1565` · Marek AUCs `:1664` |
| Defenses, bounds, audits and close | 49–57 (S40 S64 S49a S49b S50 S51 S52 S73 S70) | `:1729`–`:1908` | DP limits evidence `:1772` · tests reveal failure `:1844` · pre-deployment request `:1883` · close `:1905` |

**Note:** one article per slide (Message with minutes → Explanation → Details and sources); 57 entries, 80.0 min. **Figures:** `figs/lec03-membership/SOURCES.md`; checks and exhibit regeneration in `checks/check-lec03-membership.py`. **Tech map:** S01 p1, S02 p2, S06 p3, S07 p4, S08 p5, S09 p6, S11 p7, S12 p8, S14 p9, S15 p10, S16 p11, S21 p12, S18 p13, S19 p14, S20 p15; retired S03, S04, S05, S10, S13, S17.
```

### Root `OUTLINE.md`

Line 37: the status sentence must add Lecture 03. Proposed text, to be merged with the L04/L05 deltas: "Lecture 01 is a 35-minute motivational overview, Lecture 02 an 80-minute concept-first privacy/DP lecture and Lecture 03 an 80-minute concept-first membership-inference lecture (all revised 2026-12-27); the other lectures target 80 minutes each and remain the unrevised baseline until revised."

Replace line 109, which points to a baseline line that no longer holds the Homer content:
```
| Homer 2008 genome MIA, concept-first (released averages vs known genome; NIH access reassessment) | `courses/trustworthy-ai/lec03-mia.html:229` |
```

Optional new lookup row:
```
| Membership-inference error rates and base rates, concept-first (TPR/FPR, ROC/AUC, precision at a base rate) | `courses/trustworthy-ai/lec03-mia.html:766`; formal `courses/trustworthy-ai/lec03tech.html:190-228` |
```

### The four count locations

1. Course overview rows 42 and 77: proposed above.
2. Leaf section header: proposed above ("57 slides, 80 min").
3. Section table ranges: proposed above.
4. Deck counters, already set locally: main `1 / 57` (`lec03-mia.html:1911`), tech `1 / 15` (`lec03tech.html:273`), and the note intro "57 slides, 80 minutes" (`lec03-mia-note.html:24`).

### External references into Lecture 03 (baseline file:line → proposed destination)

| Baseline reference | Current target | Proposed |
|---|---|---|
| `lec14-agentic-threats-note.html:992` | p51 and p67, attack-based auditing and detection denominators | auditing: S51, p54, `lec03-mia.html:1844`; denominators: S41a/S41b, p24–25, `:766` / `:886` |
| `lec14-agentic-threats-note.html:1165` | p51/p67 | same as above |
| `lec14-agentic-threats-note-ko.html:1421` | 51쪽, 67쪽 | same as above |
| root `OUTLINE.md:109` | `lec03-mia.html:296` (Homer) | `:229` (row above) |

L02's note ("L03, L04") and L04's note ("Lecture 4") mention Lecture 3 only by topic and stay correct.
