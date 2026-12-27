# work-r3 — 2026-12-27-trustworthy-ai-lec06-hallucination

## Branch and commits

Branch `2026-12-27-trustworthy-ai-lec06-hallucination`, continuing from work-r2 head `7ffd704` (no reset). Controlling files: `plan-v3.md` and `review-r2.md`. Baseline `f781750`, content `5bdbb95` and the tech ID-only commit `cccd587` are unchanged.

- `a4f1854` — content: the four F09 residual repairs.
- The commit that adds this report also records `review-r2.md` and `plan-v3.md` (copied unchanged) and refreshes `job.md` and `evidence.md`. `requests.md`, plan-v1, plan-v2 and review-r1 were already identical.

## Files changed in `a4f1854`

- `courses/trustworthy-ai/lec06-hallucination.html`: SVG labels in S50, S40 and S99 only (+1 line, inserted in S50).
- `courses/trustworthy-ai/lec06tech.html`: S77 SVG coordinates only (same line count).

The note, assets, fixtures, numeric inputs, generator, checker, shared files, scripts, reference, siblings and archives are untouched.

## Per-finding disposition

| ID | Disposition |
|---|---|
| F09-1 (S50/p21) | **Fixed.** The verdict is now its own 25 px bold label, right-aligned on the ANSWER box's top line: "Not supported by P1", matching the deck's primary SVG labels. "ANSWER" stays as the 20 px secondary tag. The quote and the other two branches are unchanged in size and text. |
| F09-2 (S40/p29) | **Fixed.** The key is now "Each column redraws calibration data and one test case." at 25 px, in sentence case. The fixed-score/exchangeability lead, the "repeats of the whole draw" line, the illustrative caveat and the muted marginal-scope line are unchanged. |
| F09-3 (S99/p44) | **Fixed.** The column headings are now "Draft claim", "Fictional P1 says" and "Verdict" at 25 px bold, in sentence case. They keep their x positions and align with the unchanged cells. No other secondary caption was enlarged. |
| F09-4 (tech S77/p2) | **Fixed.** The decorative separator moves from x=540 to x=514 and the label/bar group moves +10 (labels end at 750, tracks at 770–1010, values at 1020). Seen at -r 110, "observed accuracy" now clears the rule by about 30 px at presentation size. Type, values (90%, 70%) and the "bar track = 100%" key are unchanged. |
| F14 | Closed by review-r2 Appendix A. That record is incorporated below. |
| F15 (optional) | **Declined.** Review-r2 accepts the current Min §2 locator and links as valid. Leaving them keeps the note byte-identical this round, so no note article needs re-checking. The owner can still apply §3.1 "Definition", PDF p3 / printed 12078 (E19) at integration if wanted. |

## Final sequences and mapping

**Counts:** 54 main / 54 note / 18 tech, 80.0 core minutes. IDs, titles, order and minutes are unchanged since `7ffd704`.

- **Main frame-start lines:** pages 1–21 (S01…S50) are unchanged from work-r2 §3. Pages 22–54 (S52…S74) are the work-r2 §3 value + 1, because of the line inserted inside S50. All 54 were checked against the file: 33 entries moved, each by exactly +1.
- **Note lines:** unchanged (note untouched).
- **Tech:** the 18 anchors are unchanged, because the S77 edit is coordinate-only. Review-r2 Appendix A item 2 holds as written: S76:40; S77:51; S82:82; S83:114; S84:125; S85:136; S86:161; S88:196; S89:211; S89b:221; S90:250; S91:279; S92:302; S93:317; S93b:338; S93c:357; S94:368; S95:394. That is the complete verified map at work-r2:221–238, with actual headings and the report annotations "title"/"closer" removed. Final pages follow this order. Original dispositions stay in work-r1.

**Refreshed leaf section table.** This replaces the table inside work-r2 §8.2's proposed L06 leaf section; the rest of that section stands:

| Section | Slides (IDs) | Lines | Slides and notable visuals |
|---|---|---|---|
| Why fluent output needs verification | 1–12 (S01 S03 S04 S09 S06 S11 S13 S14 S18 S19 S20 S21) | `:57`–`:392` | title `:57` · fluent answer misleads `:80` · claims not polish `:108` · truth vs faithfulness `:133` · Mata v. Avianca chain `:163` · verification owner `:199` · prediction ≠ verification `:233` · evidence unavailable `:264` · scores reward guessing `:289` · safer rubric `:319` · SimpleQA correct/wrong/abstain bars `:347` · unknown needs a route `:359` |
| Confidence, abstention and cost | 13–24 (S24 S25 S26 S27 S28 S30 S31 S96 S50 S52 S97 S98) | `:393`–`:752` | confidence names an event `:393` · calibration as frequency `:419` · reliability diagram `:452`, `:486` · gap score `:522` · Guo Fig. 1 crop `:542` · temperature scaling `:559` · verbal confidence `:587` · abstention `:618`, `:648` · cost threshold `:685` · deferral service `:720` |
| What set coverage guarantees | 25–34 (S38 S39 S42 S43 S40 S41 S46 S44 S49 S48) | `:753`–`:1068` | return a set `:753` · candidates first `:793` · held-out cutoff `:822` · eighth score cutoff `:855` · average guarantee `:892` · assumptions `:918` · fair rank `:947` · cutoff ≠ probability `:976` · group coverage `:1006` · not an answer certificate `:1037` |
| Evidence and claim checking | 35–45 (S54 S55 S56 S57 S58 S59 S60 S72a S72b S99 S100) | `:1069`–`:1325` | grounding vs checking `:1069` · disagreement `:1105`, semantic entropy Fig. 1a crop `:1133` · consistency can be wrong `:1145` · RAG Fig. 1 crop `:1177` · version `:1189` · retrieval can fail `:1218` · FActScore crops `:1245`, `:1259` · claim ledger `:1269` · resolve before sending `:1300` |
| A bounded 2026 measurement case | 46–49 (S101 S102a S102b S103) | `:1326`–`:1420` | audit setup (OFS, VeriScore) `:1326` · OFS bars `:1360` · VeriScore reverses `:1370` · audit the evaluator `:1380` |
| A completed deployment decision | 50–54 (S61 S62 S104 S105 S74) | `:1421`–end | useful "not yet" `:1421` · report three outcomes `:1455` · pilot decision `:1574`, `:1601` · close `:1635` "Evidence before confidence" |

## Shared-surface handoff (incorporates review-r2 Appendix A; parent only)

1. **Historical talks unchanged:** English `talks/261202YonseifutureAI/261202YonseifutureAI-note.html:203,229` and Korean `…/261202YonseifutureAI-ko-note.html:204,230` keep provenance at `467cf0630d25ec9929c9e1e87cea901224637487`. There is no current-S06 retarget and no notice. This supersedes work-r2 §8.3's options.
2. **Tech anchors:** listed above. Incorporate them after work-r2:424's proposed leaf Tech paragraph.
3. **Semantic lists, not inclusive ranges:**
   - calibration main = S24, S25, S26, S27, S28, S30, S31, S96 (pp13–20);
   - conformal main = S38, S39, S42, S43, S40, S41, S46, S44, S49, S48 (pp25–34);
   - conformal tech = S88, S89, S89b, S90, S91, S92, S93, S93b, S93c (pp8–16);
   - evaluator audit = S101, S102a, S102b, S103 (pp46–49).

   There are no active S29, S45, S47 or S102.
4. **Current leaf metadata:**
   - `courses/trustworthy-ai/OUTLINE.md:9–11` removes the approved L06 from the unrevised-baseline set and records 54/54/18/80.
   - At 57–60, add L06's Message/Explanation/Details-and-sources exception.
   - Keep the dated 15 November ID statement at 61 as history, with a current L06 clarification: baseline IDs are retained where active; new IDs run through S105; splits are S72a/b and S102a/b; ID order is not page order.
   - Historical revision line 62 stays unchanged.
5. **Existing proposals:** retain work-r2's root course clause, index 45, the new entire L06 section before L08 (currently 241, with the refreshed table above), and the tech 80 and figure 123 replacements. Escape literal `|` in the ECE Markdown table cell. Historical DESIGN_SYSTEM examples and `backup-governance-note.html:85` stay unchanged.
6. **Commit provenance:** `467bc44` is the R2 owner-record checkpoint. The prior reviewed R1 head is `aa9fc0674d573ba53454ee8e1247f1a28f6f8ecb`. Teaching maps are unaffected.

No shared, parent or historical file is edited in this child. The parent stays at `f781750`.

## Preferences

F15 declined (above).

## Plan issues

None.

## Unsourced items

None. Only label typography and positions changed; no wording carries a new fact.

## Checks (run on `a4f1854`)

- `lint-deck.py`: ok for main and tech (note unchanged).
- `check.py`: `main==note True main==plan n/a 54 54` / `minutes 80.0` / `dup ids []`.
- `check-lec06-refresh.py`: DATA / FIXTURES / GENERATOR / PATHS / ASSEMBLY all OK (rc=0).
- Frame audit: main IDs/order identical to `7ffd704` (54); tech identical (18), including line numbers.
- Renders:
  - Full main (54) and tech (18) at -r 60. Viewed: main p21 (S50), p29 (S40) and p44 (S99), and tech p2 (S77).
  - S77 separator region at -r 110.
  - No clipping or overlap; the S50 verdict does not collide with the quote; the S99 headings align over their columns. No type shrank.
  - Neighbours checked at -r 60 and clean: main p20, p22, p28, p30, p43, p45 and tech p1, p3.

## Blockers

None. Ready for review round 3 of 3.
