# work-r2 — 2026-12-27-trustworthy-ai-lec12-fairness

## Branch and commits

Branch `2026-12-27-trustworthy-ai-lec12-fairness`, continuing from reviewed work-r1 head `65bc51d` (no reset). Controlling files: `plan-v3.md` and `review-r1.md`. Baseline `f781750` unchanged; no ID-only commit (none authorized; all new tech IDs were unused suffixes).

- `7c91cc2` — records: `review-r1.md` and `plan-v3.md` copied unchanged; `job.md` and `evidence.md` refreshed.
- `942a956` — content: F01, F02, F04, F05, F06, F13 (main, note, checker S94 heading).
- Package `l12-r2-design` (scoped prefix `.l12z-`), merged by `9c2bfd2`:
  - `e322e8f` — F11: gender chart caption size (`generate.py`, two SVGs, `SOURCES.md` hashes).
  - `8d8ae00` — tech F03, F07, F08, F09, F10; counter `1 / 23`.
  - `a77ce9b` — main F08 (math-layer labels on S30, S37, S38b, S75, S83).
- `57e4ed2` — note→tech pointers remapped to the 23-frame tech; note S40b wording aligned with F03; F15 render-environment record in `SOURCES.md`.
- The commit adding this report also refreshes the living records. `job.md`, `requests.md`, `evidence.md`, plan-v1/v2/v3 and review-r1 are byte-identical to slides-review's working folder at push time.

Paths changed since `65bc51d`: the three L12 teaching files, `figs/lec12-refresh/{generate.py, gender-overall.svg, gender-subgroups.svg, SOURCES.md}`, `checks/check-lec12-refresh.py` (one expected heading) and this record folder. No shared, reference, script, sibling, historical or OUTLINE file is touched.

## Per-finding disposition

| ID | Disposition |
|---|---|
| F01 | **Fixed.** S10/p6 key: "Race was already excluded; label still mismatched need." The figure aria and note S10 say race was already excluded, not removed in an experiment. |
| F02 | **Fixed.** S40b/p39 lead and diagram arrow: "measured violations update the next costs" (was "the violated constraint gets a higher cost"). Note S40b matches. |
| F03 | **Fixed.** Tech S71b/p21 muted lines: "The averaged pair reaches the stated saddle-point tolerance under the algorithm's assumptions." / "Not itself a constraint-violation bound; no per-round improvement; opposite gaps not guaranteed." Alt matches. "Candidate rates stipulated: instructor-built and illustrative." moved into the cite so the lead stays one line. Note S40b Explanation now says the tolerance is a saddle-point tolerance and not itself a bound on constraint violation. |
| F04 | **Fixed.** S94/p56 title "Equal allocations, unequal completion"; lead "numbers selected"; key "Applicant totals unknown: equal counts, not equal rates." Note S94 heading and Explanation match; checker expected heading updated (heading-parity check kept). |
| F05 | **Fixed.** S20a/p8: "the Pilot Parliaments Benchmark (PPB)" in the lead and a widened box "Pilot Parliaments / Benchmark (PPB)". S42/p42: "threshold trade-off (ROC)" in the key and "threshold trade-off" in the axis caption. |
| F06 | **Fixed.** Note S13c: "Under the stipulated repayment label, this … approved applicant who would repay. Its cost, and who bears it, depend on the program." |
| F07 | **Fixed.** Tech S70b/p18: "(exact 2/3, not 0.67)" removed; the 2/3 sits on the weight cell only. |
| F08 | **Fixed.** Math labels now render through KaTeX overlay spans (1.65rem main; native size tech), with the SVG `<text>` removed. Main: S30 `p`, S37 `× 1.5`, S38b `20×3/2`, `30×2/3`, `40×3/4`, `10×2`, S75 "Candidate $h_1$/$h_2$" and the two ½-mixture lines, S83 "new $h_2$: +0.2", "$h_1$: +0.4"; S83 lead "keep $h_1=(0.8,0.4)$; new $h_2=(0.6,0.4)$". Tech: S71b box labels `$h_t$`, `$\lambda$` (box 3 now "of all $h_t$, not the last"); S72 `γ_a(D)`, `γ_a(1−D)`, moved off the polygon edge. |
| F09 | **Fixed by splitting, no type change.** S61a → S61a + S61c; S67a → S67a + S67c; S68a → S68a + S68c; S70b → S70b + S70c. Each frame ≤ 5 elements. |
| F10 | **Fixed.** S60 → S60 (three aligned rows: SR, TPR, FPR) + S60b (precision over the selected). |
| F11 | **Fixed.** `generate.py` gains `axis_size` (default 26); both gender charts pass 28 (25.2 px at the 0.9 figure scale). Only those two SVGs regenerated; `SOURCES.md` hashes `5e937e55…`, `823c79b4…`. `generate.py` re-run reproduces all committed SVGs byte-exactly. |
| F12 | **Done in this report** (Appendix A below); no shared file or frozen work-r1 edited. |
| F13 | **Taken.** Note S82 Details introduces "A separate score theorem" (calibration plus both class-conditional mean-score equalities), not an exhaustive list of identity boundary cases. Note S74: "In the studied insured population …; availability makes cost an attractive proxy, one way …". Main S36 key and note: "Different handles, not a mandatory three-step sequence." |
| F14 | **Recorded, no change.** The old four-rate summary lives in tech S60/S60b rather than repeated in note S13d; redundant "equal ROC height" prose is omitted while TPR-versus-FPR survives. This is intentional consolidation, not a literal move of every old representation. No tech S58 framing pointer added (optional). |
| F15 | **Taken.** `SOURCES.md` now records the executor environment (poppler `pdftoppm` 22.12.0; Helvetica → Nimbus Sans), notes Chouldechova p.6's unembedded Helvetica and the review's differing COMPAS raster hashes (`da22e35b…`, `b46b4e08…`), and states that the COMPAS hashes identify the committed files, not a cross-environment byte guarantee. No crop changed. |

## Final counts, IDs and maps

**Counts:** 58 main / 58 note / 23 tech (was 18); 80.0 core minutes. Block budgets unchanged: 11.5 / 18.5 / 15 / 15 / 8.5 / 11.5.

**Main/note.** Order, pages, IDs and durations are unchanged from work-r1. Only one main title changes: S94/p56 "Pilot parity did not equal completion" → "Equal allocations, unequal completion" (note heading matches). Every main frame-opening line is work-r1's plus 10 (the `.l12z-` style block); every note line is unchanged. The work-r1 58-row mapping (`work-r1.md:32–99`) otherwise stands.

**Tech (23; optional, 0 core minutes).** Old → new page: 1→1, 2→2, 3→3, 4→5, 5→7, 6→8, 7→9, 8→10, 9→11, 10→13, 11→14, 12→16, 13→17, 14→18, 15→20, 16→21, 17→22, 18→23.

| Page | ID | Title | Line |
|---|---|---|---|
| 1 | S57 | title slide | 69 |
| 2 | S58 | One numerator answers different questions | 97 |
| 3 | S60 | Three rates count over group or label (retitled) | 121 |
| 4 | S60b | Precision counts over the selected (new) | 135 |
| 5 | S61a | Three criteria match selection rates (retitled) | 147 |
| 6 | S61c | Predictive parity conditions on the decision (new) | 161 |
| 7 | S61b | Calibration conditions on the score | 174 |
| 8 | S64 | Precision averages selected calibrated scores | 195 |
| 9 | S66a | Base rate links precision and errors | 213 |
| 10 | S66b | Three equal rates constrain base rates | 226 |
| 11 | S67a | Score balance is a different theorem | 242 |
| 12 | S67c | All three hold only in special cases (new) | 256 |
| 13 | S67b | Common class means expose the exception | 266 |
| 14 | S68a | A new population in two score buckets (retitled) | 279 |
| 15 | S68c | The new population has equal precision (new; S68a's old title) | 293 |
| 16 | S68b | Equal precision does not match errors | 305 |
| 17 | S70a | Reweighing needs observed support | 318 |
| 18 | S70b | The weights preserve total mass | 344 |
| 19 | S70c | Weighted training shares match across groups (new) | 358 |
| 20 | S71a | Constraint violations become costs | 369 |
| 21 | S71b | Average play combines candidate decisions | 381 |
| 22 | S72 | Postprocessing chooses an attainable point | 411 |
| 23 | S73 | closing slide (no h2) | 449 |

Old S60/S61a/S67a/S68a/S70b are split parents that keep their IDs; S60b/S61c/S67c/S68c/S70c are new suffixes. The five original tech retirements (S59, S62, S63, S65, S69) stand.

**Note→tech discovery.** All 37 pointers now name the 23-frame pages; where a parent was split, the pointer names both halves (e.g. "S60 p.3, S60b p.4"; "S70b (p.18), S70c (p.19)"). Note lines 163–414 (inline form) and 441–740 (Details form).

## Preference findings

F13, F15 taken; F14 recorded as consolidation.

## Plan issues

None.

## Unsourced items

None new. The F15 note states only the executor's environment and the review's reported hashes.

## Checks (run on `57e4ed2`)

- `lint-deck.py`: ok ×3 (main, note, tech).
- `check-lec12-refresh.py`: `92/92 checks passed`.
- `check.py`: `main==note True … 58 58` / `minutes 80.0` / `dup ids []`.
- `note-narrow.sh … 430`: `n=0 unclipped overflows`.
- `generate.py` re-run: no diff in any committed SVG; gender hashes match `SOURCES.md`.
- Renders (-r 60): main p6 (S10), p8 (S20a), p9–p10 (S47a/b, F11), p31 (S30), p34 (S36), p35 (S37), p37 (S38b), p39 (S40b), p40 (S75), p41 (S83), p42 (S42), p56 (S94), with neighbours; full tech 1–23. All overlays sit on their anchors; no clipping or overlap. S38b "weighted mass" caption sits close above the `20×3/2` label without touching.

## Appendix A — complete parent-only shared handoff (incorporates review-r1 Appendix A)

The parent alone applies these after approval. work-r1 §"Parent shared-surface handoff" items 1–4 and 6 stand with the substitutions below; review-r1 Appendix A items 1–8 are incorporated as written.

1. **Root `OUTLINE.md:37`.** work-r1 item 1 clause, with final counts **58 main / 58 note / 23 tech, 80 minutes**. The blanket "03–14 unrevised" sentence and root :197 catalogue are parent-owned.
2. **Course `OUTLINE.md:51` table row.** work-r1 item 2 with "23 optional tech".
3. **Course `OUTLINE.md:61` ID clause.** work-r1 item 3, plus: "tech splits S60/S60b, S61a/S61c, S67a/S67c, S68a/S68c, S70b/S70c; tech retired S59, S62, S63, S65, S69". 44 retired baseline main IDs (including split parents) as in work-r1. No new ID-only commit.
4. **Course `OUTLINE.md:86` tech index.** work-r1 item 4 wording, frame count 23.
5. **Course `OUTLINE.md:121` — replace the entire figure bullet** with review-r1 Appendix A item 3's text verbatim (former fairness Lecture 14 GenderShades table labelled historical backup content; not current agentic-threats L14).
6. **Leaf `## lec12-fairness.html` :553–628 (stop before L13 heading :630).** work-r1 item 6 replacement, with:
   - Sections line: "58 main frames / 58 paired notes / 80 minutes, 23 optional tech."
   - Block table main starts: S01 `:80`, S12a `:203`, S23a `:385`, S36 `:522`, S85 `:880`, S54a `:1056`; note starts unchanged `:34`, `:153`, `:313`, `:430`, `:581`, `:663`; pages/minutes unchanged.
   - Tech line: the 23 IDs and lines in the table above.
   - Migration line: add the five tech split pairs.
   - Remove active descriptions of retired individual/counterfactual/catalogue branches.
7. **Semantic destinations** (review-r1 Appendix A item 5): calibration S18/S81 (tech S61b p.7, S64 p.8); four denominators S13a–d (tech S60 p.3, S60b p.4); goal/proxy S08, S04a/b; decision-rate identity S30 (tech S66a p.9, S66b p.10), distinct from the score-balance theorem (tech S67a p.11, S67c p.12, S67b p.13); label limits S28/S45; paired audit S85–S90; completed decision S91–S95 including corrected S94. Main pages as in work-r1 item 7.
8. **Live sibling references.** Baseline `lec14-agentic-threats-note.html:1195` topic-only "fairness (Lecture 12)" needs no renumbering; pending L14 head `70526310efcbb9b3649cc4a9326908b6a0b866fa` no longer contains it (snapshot observation, not sibling approval). No explicit L12 pointers found in L06/L07/L09/L10/L11/L13/L14 per the review; the parent rechecks final sibling heads at integration.
9. **Historical references, retain unchanged:** `backup-governance-note.html:112,750,760` (archival, under its 18–19 header); all six `backup-fairness-*` headers; Yonsei EN/KO care and GenderShades material (direct primary sources; the talk's IBM selection is not replaced by L12's Microsoft row); talk provenance pinned at `467cf0630d25ec9929c9e1e87cea901224637487`.
10. **Historical generator/navigation records, archive-only:** `criteria_examples.py:2–9`, `calibrated_errors.py:2`, `reductions_mix.py:2,24`, `reweighing.py:2`, `p56_plot_values_audits.py:2,6`, old `crops.sh:2`; leaf :532 Wk12 watermark and :677 cleanup are dated history. Original archive unchanged.

## Blockers

None. Ready for review round 2 of 3.
