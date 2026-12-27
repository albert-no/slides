# Work report: round 1

job: 2026-12-27-trustworthy-ai-lec05-unlearning · plan: plan-v2.md · coordinator rules: parent plan-v8.md

## Branch and commits

Branch `2026-12-27-trustworthy-ai-lec05-unlearning`, started from the frozen baseline `f781750171f2b76f57b30e35db03f61e558236ec`.

| Commit | Content |
|---|---|
| `6d29d73` | Tech IDs only: `data-slide-id="S01"`–`"S12"` added to the 12 baseline `lec05tech.html` frames, in baseline order. No other change. |
| `347d99d` | Log copy: `job.md`, `requests.md`, `evidence.md`, `plan-v1.md`, `plan-v2.md`, copied unchanged from the working folder. |
| `b208a89` | Content: main deck, note, tech, `figs/lec05-unlearning/`, `checks/check-lec05-unlearning.py`. |
| next commit | This report. The pointer gives its SHA. |

Paths changed by `b208a89`:
- `courses/trustworthy-ai/lec05-unlearning.html`
- `courses/trustworthy-ai/lec05-unlearning-note.html`
- `courses/trustworthy-ai/lec05tech.html`
- `courses/trustworthy-ai/checks/check-lec05-unlearning.py` (new)
- `courses/trustworthy-ai/figs/lec05-unlearning/` (new): `README.md`, `source-data.json`, `generate-figures.py`, `sisa-fig2-shards.png`, `sisa-fig2-models.png`, `tofu-fig1-pipeline.png`, `muse-fig6b-sequential.png`, `yoon-fig4a-ga.png`, `muse-selected-tradeoff.svg`, `hu-ga-relearning.svg`

No OUTLINE, `reference/`, `scripts/`, `backup/`, other lecture, shared figure or parent record changed. The living files in the working folder are identical to the copies in `347d99d` (checked with `cmp`), so this push refreshes nothing. `audit-plan/` and `audit-stage4/` were not copied.

## Count, time and ID map

Main: 51 frames, 80.0 min. Note: 51 articles, same IDs and order. Tech: 9 frames. Decks read `1 / 51` and `1 / 9`.

| Package | Pages | IDs | Min |
|---|---|---|---|
| P1 The request and four operations | 1–8 | S01 S05a S05b S08 S14a S14b S14c S14d | 12 |
| P2 The reference and the guarantee | 9–18 | S20 S15 S16 S17a S17b S18 S19 S69 S21 S64 | 17 |
| P3 Implementation choices | 19–28 | S23 S24 S25 S26 S27 S28 S29 S32a S32b S33 | 14 |
| P4 Evaluation | 29–40 | S41a S41b S42 S43 S70 S51 S52 S47a S47b S63 S71 S50 | 18 |
| P5 Current evidence | 41–46 | S54a S54b S55a S55b S59 S61 | 10 |
| P6 Fictional decision and close | 47–51 | S66a S66b S66c S66d S68 | 9 |

Per-slide minutes follow the plan-v2 sequence table.

Baseline → final:
- Kept: S01 p1, S08 p4, S20 p9, S15 p10, S16 p11, S18 p14, S19 p15, S21 p17, S64 p18, S23 p19, S24 p20, S25 p21, S26 p22, S27 p23, S28 p24, S29 p25, S33 p28, S42 p31, S43 p32, S51 p34, S52 p35, S63 p38, S50 p40, S59 p45, S61 p46, S68 p51.
- Split (as planned): S05 → a/b; S14 → a–d; S17 → a/b; S32 → a/b; S41 → a/b; S47 → a/b; S54 → a/b; S55 → a/b; S66 → a–d.
- New: S69 p16, S70 p33, S71 p39.
- Merged: S48 (filtering) into S14a/S14c.
- Retired: S02 S03 S04 S06 S07 S09 S10 S11 S12 S13 S22 S30 S31 S34 S35 S36 S37 S38 S39 S40 S44 S45 S46 S49 S53 S56 S57 S58 S60 S62 S65 S67.

Tech: S01 p1, S02 p2, S03 p3, S04 p4, S05a p5, S05b p6, S06 p7, S10 p8, S12 p9. Retired: S07 (influence functions), S08 (where it comes from), S09 (Hessian), S11 (SISA cost model).

## Deviations from the plan

None in sequence, IDs or minutes. No extra readability splits. My layout calls:
- S68, the close, is an end-slide whose on-slide heading is the takeaway line "Remove a specified contribution; compare with the right reference." The comment and the note `<h2>` keep the plan title "Match the Promise to Evidence". This follows the L02 close (S69). The parity script therefore reports S68, and S01 (its `<br>`), as title mismatches. Both are expected.
- S50 is a report specimen of 84 words (find-dense flag). I kept it as the §1 bounded exception for a specimen; it renders cleanly.
- S63 says "7B-parameter model". The E04 row does not name the model, so the slide does not either.

## Plan issues

None.

## Unsourced items

None added. These were left out because `evidence.md` does not support them: GPU-hour and retraining-cost figures; any SISA speedup number; a legal duty to change weights; the retired influence/Hessian derivations, the SISA cost model, and the Harry Potter, WMDP/RMU and NPO results. The Llama-2-7b-chat model name on S54a/S55b is from E05/E06 (evidence lines 39 and 46).

## Checks

- `lint-deck.py`: ok on main, note and tech.
- `find-wordy.py`: no flags on main or tech. `find-dense.py` on main: only S50 (`:1030`, 84 words; see above).
- `check-lec05-unlearning.py`: 0 failures. It covers counts and ID order, a single active first frame, counters, title parity, note structure, 80.0 min and the block sums, the inequalities and ε/δ ranges, absence of retired content, KaTeX hygiene, the E13 values and ÷100 conversion, local assets, and byte-identical regeneration of both redraws.
- Parity script: main == note, 51/51, 80.0 min, no duplicate IDs. Title mismatches only on S01 and S68, as explained.
- Note at 430 px: 0 unclipped horizontal overflows.
- Renders at `-r 60`: the worker read all 51 main and 9 tech pages. I re-rendered both decks and read main p3, p8, p13, p21, p27, p38, p42, p44, p47, p51 and tech p5, p8. None has overflow, overlap or a missing glyph. On p44 the takeaway line sits close above the cite line, but they do not overlap.
- Facts spot-checked against `evidence.md`: S63 values against E13, S42 bars (0.84 / 0.19 / 0.78) against E05, and the S54a/S55b setup against E05/E06.

## Shared-surface handoff

This section is a proposal only. Per plan-v8, no OUTLINE, navigation or cross-lecture file was edited.

### Section locations (main deck; each location is the first slide's `<div class="slide"` line)

| Section | Pages | First → last slide line |
|---|---|---|
| Request and operations | 1–8 | `:39`–`:254` |
| Reference and guarantee | 9–18 | `:255`–`:638` |
| Implementation choices | 19–28 | `:639`–`:835` |
| Evaluation | 29–40 | `:836`–`:1043` |
| Current evidence | 41–46 | `:1044`–`:1159` |
| Decision and close | 47–51 | `:1160`–`:1222` |

### Course `OUTLINE.md`

Replace line 44:
```
| 5 | `lec05-unlearning.html` | Machine unlearning | **rebuilt 2026-12-27 (job `2026-12-27-trustworthy-ai-lec05-unlearning`), 80 min, concept-first** (51 sl; note 51 entries, Message/Explanation/Details and sources; 5 cited paper-figure captures + 2 exact-value redraws in `figs/lec05-unlearning/`; tech 9 sl) |
```

Replace line 79:
```
| `lec05tech.html` | Wk 5 (unlearning) | **Single-record formal comparisons** (Guo et al. 2020 §2): matching tests is not a certificate; the two released models, P = law of U(A(D),D,x) and Q = law of A(D∖{x}); exact = equal laws; approximate = two-sided (ε,δ) bound with ε ≥ 0, 0 ≤ δ < 1; scope of the bound; gradient ascent θ⁺ = θ + η∇ℓ as a surrogate with no certificate. Influence/Hessian and SISA cost frames retired | **rebuilt 2026-12-27** (9 sl) |
```

Insert a new leaf section before `## lec08-adversarial.html` (line 241):
```
## lec05-unlearning.html

**Topic:** Machine unlearning, **80 minutes** (rebuilt 2026-12-27, job `2026-12-27-trustworthy-ai-lec05-unlearning`). Graduate working students, concept-first, no proofs. One fictional deletion ticket runs from request to evidence: four different operations (remove a training contribution, suppress a tested behavior, filter the released answer, revoke a live source); the retrain-without-the-records reference; exact vs approximate removal and certificate conditions; SISA and gradient ascent as implementation choices; TOFU, membership audits, MUSE and repeated requests as bounded evaluation; 2025–26 relearning evidence (Hu et al., Yoon et al.); a fictional stale-retrieval decision; one two-line close.

### Sections (51 slides, 80 min: request and operations 12 · reference and guarantee 17 · implementation 14 · evaluation 18 · current evidence 10 · decision and close 9)

| Section | Slides (IDs) | Lines | Notable visuals |
|---|---|---|---|
| Request and operations | 1–8 (S01 S05a S05b S08 S14a S14b S14c S14d) | `:39`–`:254` | file deletion vs weights `:71` · where copies live `:111` · four operations `:136`–`:234` |
| Reference and guarantee | 9–18 (S20 S15 S16 S17a S17b S18 S19 S69 S21 S64) | `:255`–`:638` | forget/retain sets `:255` · retrain reference `:269` · exact = matching distributions `:391` · certificate conditions `:556` · privacy vs removal `:617` |
| Implementation choices | 19–28 (S23 S24 S25 S26 S27 S28 S29 S32a S32b S33) | `:639`–`:835` | SISA Fig. 2 captures `:691`, `:704` · gradient ascent `:779`–`:816` |
| Evaluation | 29–40 (S41a S41b S42 S43 S70 S51 S52 S47a S47b S63 S71 S50) | `:836`–`:1043` | TOFU Fig. 1 `:836` · membership audit `:924` · MUSE Table 3 redraw `:1007` · MUSE Fig. 6(b) `:1017` · test-boundary report `:1030` |
| Current evidence | 41–46 (S54a S54b S55a S55b S59 S61) | `:1044`–`:1159` | Hu Fig. 5 redraw `:1070` · Yoon Fig. 4(a) `:1106` |
| Decision and close | 47–51 (S66a S66b S66c S66d S68) | `:1160`–`:1222` | fictional ticket `:1160` · close `:1220` |

**Note:** one article per slide (Message with minutes → Explanation → Details and sources); 51 entries, 80.0 min. **Figures:** `figs/lec05-unlearning/README.md` (source PDFs with SHA-256, crop commands); redraws regenerate from `source-data.json` via `generate-figures.py`; checks in `checks/check-lec05-unlearning.py`. **Tech map:** S01 p1, S02 p2, S03 p3, S04 p4, S05a p5, S05b p6, S06 p7, S10 p8, S12 p9; retired S05 (split), S07, S08, S09, S11.
```

### Root `OUTLINE.md`

Line 37: the status sentence "Lecture 01 is a 35-minute motivational overview and Lecture 02 an 80-minute concept-first privacy/DP lecture (both revised 2026-12-27); Lectures 03–14 target 80 minutes each and remain the unrevised baseline until revised." must add Lecture 05. Proposed text, to be merged with the L03/L04 deltas: "Lecture 01 is a 35-minute motivational overview, Lecture 02 an 80-minute concept-first privacy/DP lecture and Lecture 05 an 80-minute concept-first machine-unlearning lecture (all revised 2026-12-27); the other lectures target 80 minutes each and remain the unrevised baseline until revised."

Insert a lookup row after line 148:
```
| Machine unlearning, concept-first (retrain reference, exact vs approximate, SISA, gradient ascent, TOFU/MUSE, relearning) | `courses/trustworthy-ai/lec05-unlearning.html` (reference `:269`, SISA `:691`, evaluation `:836`, relearning `:1044`); single-record formal definitions `courses/trustworthy-ai/lec05tech.html:111-148` |
```

### The four count locations

1. Course overview rows 44 and 79: proposed above.
2. Leaf section header: proposed above ("51 slides, 80 min").
3. Section table ranges: proposed above.
4. Deck counters, already set locally: main `1 / 51` (`lec05-unlearning.html:1226`), tech `1 / 9` (`lec05tech.html:208`), and the note intro "51 slides, 80 minutes" (`lec05-unlearning-note.html:24`).

### External references into Lecture 05 (baseline file:line → proposed destination)

| Baseline reference | Current target | Proposed |
|---|---|---|
| `lec14-agentic-threats-note.html:404`, `-note-ko.html:650` and `:2056` | p8 / S08, line 209, "data lives in the weights" | S05b, p3, `lec05-unlearning.html:71` (alternative: S08, p4, `:111`) |
| `lec14-agentic-threats-note.html:822` and `:877`, `-note-ko.html:1203` and `:1285` | p48, line 1100, output filtering | S14c, p7, `lec05-unlearning.html:200` |

The `backup-lec14-…` copy is a backup and is left alone. Outgoing pointers in the L05 note to Lecture 2 (DP) and Lecture 3 (membership inference) are in note Details only; the slides carry no cross-lecture reference.
