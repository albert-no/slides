# Work report: round 2

job: 2026-12-27-trustworthy-ai-lec05-unlearning · plan: plan-v3.md (inherits plan-v2.md) · review: review-r1.md

## Commits

| Commit | Content |
|---|---|
| `e1ef1d5` | Log copy: `review-r1.md`, `plan-v3.md`, unchanged. |
| `1622d17` | Round-2 content: `lec05-unlearning.html`, `lec05-unlearning-note.html`, `lec05tech.html`, `checks/check-lec05-unlearning.py`, `figs/lec05-unlearning/{generate-figures.py,muse-selected-tradeoff.svg,hu-ga-relearning.svg}`. |
| next commit | This report plus refreshed `job.md`, `requests.md`, `evidence.md`. The pointer gives its SHA. |

No OUTLINE, `reference/`, `scripts/`, `backup/`, other lecture, shared figure or parent record changed. `source-data.json` and the captured PNGs are unchanged. `audit-*` folders were not copied.

## Findings

| Finding | Fix (current lines) |
|---|---|
| F01 source-figure keys | The scoped shrink is removed: `.m5-key p { margin: 0 0 12px; }` (main and tech `:24`) inherits body size and line height. Keys on the TOFU, SISA, MUSE Fig. 6(b), Yoon and other source-figure frames render at body scale. No split was needed; S71 keeps its dip/recovery description and coincident-line disclosure. |
| F02 primary labels; S50 framing | Default box label 26 in the 1080 viewBox (about body size after scaling); uppercase tags 20, ticks 22. Boxes enlarged where text touched a border: S14b, S15, S18 (285 tall), S24/S28 (S28 svg 296), S47b (svg 320), S51, S61 (svg 362). S27 "conceptual; not timed" tag moved to the header row; S55b muted scope line moved into the key column. MUSE and Hu charts in `generate-figures.py` use 26px labels; both SVGs regenerate byte-identically from unchanged data. The generator now warns on a too-tight box; the final build prints none. S50 (`lec05-unlearning.html:1036`) is one illustrative audit-report card with a single "ILLUSTRATIVE" label; fields and the bounded conclusion at body scale. |
| F03 tech math glyphs | Every math label in tech diagrams is KaTeX overlaid on the SVG: title motif, S03 `:83`, S04 `:112`, S05a `:131`, S06 `:160`, S10 `:187`. S02 `:68` rebuilt with SVG-drawn ticks. Overlay colour/weight via `.m5-ov`, `.m5-ov-tg`, `.m5-ov-blue`, `.m5-ov-b` (main and tech `:26–31`), replacing inline hex. The checker now fails on math glyphs inside SVG `<text>` (`check-lec05-unlearning.py:100–102`). |
| F04 compare before outcome | S61 (`:1140`): declared access budget over every test; updated model and reference get the same tests → compare results → "IF A PROMISED CRITERION FAILS: challenges that claim" / "IF THE TESTS PASS: evidence only within declared tests/access". No model-to-outcome routing remains. Note S61 article (`-note.html:595`) explains the flow. |
| F05 NEWS identity and bound | S63 (`:1013`): "MUSE news task, LLaMA-2 7B fine-tuned on NEWS: selected rows"; qualifier "GA scored zero on both tested Q&A-overlap measures." Key names both axes as mean Q&A answer overlap (ROUGE-L F1), "Not accuracy; no frontier drawn". Note Details add §5.1 PDF p. 7 and App. B.3 PDF p. 19 (E15). Speculation and global-capability wording removed from title, body, key, note, alt text and cite. Redraw values unchanged (E13). |
| F06 title parity | S68 main h2 (`:1225`) "Remove a specified contribution; compare with the right reference." equals the note h2 (`-note.html:659`); the two-line ending is kept. The checker compares real main h1/h2 with note h2 for all 51 pairs, normalizing whitespace and `<br>` (`norm_title`, `main_title_map`, checker `:70`, `:74`); a scratch S68 mismatch made it exit 1. |
| F07 TOFU locator | `§4 "Discussion", "Limitations" paragraph, PDF p. 9` (E03, E16) in the S43 cite (`:909`) and the S42 (`-note.html:408`) and S43 (`:420`) note Details. |
| F08 retained fact | S69 note: "…not guaranteed by deleting one record when retained data can still support the fact." |

Other plan-v3 musts: note pointers from S18 and S19 (`-note.html:197`, `:210`) and S05b to tech S05a p5, S05b p6, S06 p7; S24 note absolute claim softened (`:272`); tech S03 header shortened to "RELEASED MODEL" after an overflow. review-r1 has no separate preference findings, so none declined.

## Splits and sequences

No splits, merges or reorders. Main 51 frames, 80.0 min; blocks P1 12 · P2 17 · P3 14 · P4 18 · P5 10 · P6 9; per-slide minutes, IDs and order as in work-r1. Note 51 articles, same IDs, order and h2. Tech 9 frames: S01 p1, S02 p2, S03 p3, S04 p4, S05a p5, S05b p6, S06 p7, S10 p8, S12 p9; retired S05 (split), S07, S08, S09, S11.

## Plan issues

None.

## Unsourced items

None added. Facts touched come from E03, E13, E15 and E16.

## Checks

- `lint-deck.py`: ok on main, note and tech.
- `find-wordy.py` (main): no flags.
- `find-dense.py`: `L1140 words=86` (S61, carrying the F04 scope wording; baseline had a similar flag). Clean render.
- Parity script: main == note, 51/51, 80.0 min, no duplicate IDs. Only S01 differs (title `<br>` artifact of the generic tool; the plan checker normalizes it and passes).
- `check-lec05-unlearning.py`: `0 failure(s)`.
- Note at 430 px: 0 unclipped overflows.
- Renders at `-r 60`: the worker read all 51 main and 9 tech pages, fixed the border contacts and near-misses listed under F02, the empty top of tech S02, the tech S03 header overflow, S27 and S55b, then re-read main p6, 10, 14, 23, 24, 34, 37, 44, 46 and all tech pages. I re-rendered both decks and read main p32, p38, p40, p46, p51 and tech p1, p5: labels and keys at body scale, math glyphs present, no overflow, overlap or clipping.
- Lines spot-checked against the file: all main and tech slide start lines below, counters, S43/S50/S61/S63/S68, and S63 wording against E15.

## Shared-surface handoff (complete; replaces the work-r1 section)

Proposal only. No OUTLINE, navigation or cross-lecture file was edited. Main lines moved by +6 from work-r1 (CSS lines).

### Section locations (first `<div class="slide"` line → last)

| Section | Pages | Lines |
|---|---|---|
| Request and operations | 1–8 | `:45`–`:260` |
| Reference and guarantee | 9–18 | `:261`–`:644` |
| Implementation choices | 19–28 | `:645`–`:841` |
| Evaluation | 29–40 | `:842`–`:1048` |
| Current evidence | 41–46 | `:1049`–`:1164` |
| Decision and close | 47–51 | `:1165`–`:1230` |

Slide start lines, in page order: 45 63 77 117 142 180 206 240 · 261 275 312 338 397 541 562 588 606 623 · 645 675 697 710 723 737 763 785 801 822 · 842 852 866 891 913 930 953 967 990 1013 1023 1036 · 1049 1075 1085 1111 1123 1140 · 1165 1179 1197 1211 1225.

Tech lines: S01 45, S02 68, S03 83, S04 112, S05a 131, S05b 149, S06 160, S10 187, S12 208.

Counters: main `1 / 51` at `lec05-unlearning.html:1231`; tech `1 / 9` at `lec05tech.html:214`; note intro "51 slides, 80 minutes" at `lec05-unlearning-note.html:24`.

### Course `OUTLINE.md`

Line 44 (unchanged from work-r1):
```
| 5 | `lec05-unlearning.html` | Machine unlearning | **rebuilt 2026-12-27 (job `2026-12-27-trustworthy-ai-lec05-unlearning`), 80 min, concept-first** (51 sl; note 51 entries, Message/Explanation/Details and sources; 5 cited paper-figure captures + 2 exact-value redraws in `figs/lec05-unlearning/`; tech 9 sl) |
```

Line 79 (unchanged from work-r1):
```
| `lec05tech.html` | Wk 5 (unlearning) | **Single-record formal comparisons** (Guo et al. 2020 §2): matching tests is not a certificate; the two released models, P = law of U(A(D),D,x) and Q = law of A(D∖{x}); exact = equal laws; approximate = two-sided (ε,δ) bound with ε ≥ 0, 0 ≤ δ < 1; scope of the bound; gradient ascent θ⁺ = θ + η∇ℓ as a surrogate with no certificate. Influence/Hessian and SISA cost frames retired | **rebuilt 2026-12-27** (9 sl) |
```

Line 181: as in work-r1, to be merged with the L03/L04 deltas (note structure shared with lec02–lec05 if all three land).

New leaf section, inserted before `## lec08-adversarial.html` (line 241):
```
## lec05-unlearning.html

**Topic:** Machine unlearning, **80 minutes** (rebuilt 2026-12-27, job `2026-12-27-trustworthy-ai-lec05-unlearning`). Graduate working students, concept-first, no proofs. One fictional deletion ticket runs from request to evidence: four different operations (remove a training contribution, suppress a tested behavior, filter the released answer, revoke a live source); the retrain-without-the-records reference; exact vs approximate removal and certificate conditions; SISA and gradient ascent as implementation choices; TOFU, membership audits, MUSE (LLaMA-2 7B fine-tuned on NEWS, tested Q&A scores only) and repeated requests as bounded evaluation; 2025–26 relearning evidence (Hu et al., Yoon et al.) with a declared-access robustness flow; a fictional stale-retrieval decision; one two-line close ("Remove a specified contribution; compare with the right reference.").

### Sections (51 slides, 80 min: request and operations 12 · reference and guarantee 17 · implementation 14 · evaluation 18 · current evidence 10 · decision and close 9)

| Section | Slides (IDs) | Lines | Notable visuals |
|---|---|---|---|
| Request and operations | 1–8 (S01 S05a S05b S08 S14a S14b S14c S14d) | `:45`–`:260` | file deletion vs weights `:77` · where copies live `:117` · four operations `:142`–`:240` |
| Reference and guarantee | 9–18 (S20 S15 S16 S17a S17b S18 S19 S69 S21 S64) | `:261`–`:644` | forget/retain sets `:261` · retrain reference `:275` · exact = matching distributions `:397` · certificate conditions `:562` · privacy vs removal `:623` |
| Implementation choices | 19–28 (S23 S24 S25 S26 S27 S28 S29 S32a S32b S33) | `:645`–`:841` | SISA Fig. 2 captures `:697`, `:710` · gradient ascent `:785`–`:822` |
| Evaluation | 29–40 (S41a S41b S42 S43 S70 S51 S52 S47a S47b S63 S71 S50) | `:842`–`:1048` | TOFU Fig. 1 `:842` · membership audit `:930` · MUSE Table 3 redraw `:1013` · MUSE Fig. 6(b) `:1023` · test-boundary report `:1036` |
| Current evidence | 41–46 (S54a S54b S55a S55b S59 S61) | `:1049`–`:1164` | Hu Fig. 5 redraw `:1075` · Yoon Fig. 4(a) `:1111` · same-tests robustness flow `:1140` |
| Decision and close | 47–51 (S66a S66b S66c S66d S68) | `:1165`–`:1230` | fictional ticket `:1165` · close `:1225` |

**Note:** one article per slide (Message with minutes → Explanation → Details and sources); 51 entries, 80.0 min. **Figures:** `figs/lec05-unlearning/README.md` (source PDFs with SHA-256, crop commands); redraws regenerate from `source-data.json` via `generate-figures.py`; checks in `checks/check-lec05-unlearning.py` (includes main↔note title parity and SVG math-glyph checks). **Tech map:** S01 p1, S02 p2, S03 p3, S04 p4, S05a p5, S05b p6, S06 p7, S10 p8, S12 p9; retired S05 (split), S07, S08, S09, S11.
```

### Root `OUTLINE.md`

Line 37 (merge with the L03/L04 deltas): "Lecture 01 is a 35-minute motivational overview, Lecture 02 an 80-minute concept-first privacy/DP lecture and Lecture 05 an 80-minute concept-first machine-unlearning lecture (all revised 2026-12-27); the other lectures target 80 minutes each and remain the unrevised baseline until revised."

Lookup row, inserted after line 148:
```
| Machine unlearning, concept-first (retrain reference, exact vs approximate, SISA, gradient ascent, TOFU/MUSE, relearning) | `courses/trustworthy-ai/lec05-unlearning.html` (reference `:275`, SISA `:697`, evaluation `:842`, relearning `:1049`); single-record formal definitions `courses/trustworthy-ai/lec05tech.html:112-159` |
```

### Count locations

1. Course rows 44 and 79 (above). 2. Leaf section header "51 slides, 80 min". 3. Section-table ranges (above). 4. Deck counters: `lec05-unlearning.html:1231`, `lec05tech.html:214`, `lec05-unlearning-note.html:24`.

### External references into Lecture 05 (baseline file:line → proposed destination)

| Baseline reference | Old target | Proposed |
|---|---|---|
| `lec14-agentic-threats-note.html:404`; `lec14-agentic-threats-note-ko.html:650`, `:2056` | old p8 / S08 "data lives in the weights" | S05b, p3, `lec05-unlearning.html:77` (alternative: S08, p4, `:117`) |
| `lec14-agentic-threats-note.html:822`, `:877`; `lec14-agentic-threats-note-ko.html:1203`, `:1285` | old p48, output filtering | S14c, p7, `lec05-unlearning.html:206` |

`lec03-mia-note.html:62` mentions "Lecture 5" generally and needs no change. The `backup-lec14-…` copies are left alone.
