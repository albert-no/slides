# Lecture 08 — review r1

- **Reviewed commit:** `979845b17188d1192aa6c06cde90281a4d4fd7d7` (pushed work-r1).
- **Baseline:** `f781750171f2b76f57b30e35db03f61e558236ec`.
- **Tech ID-only commit:** `5ea0bcc7463e02c88e1e4f3e4199aedddbd4dc3e`; initial content `68d54adf291aa98d179115790abf369f03b18763`; final design content `0830797f5b33562398dff781f139dfe3e54cc6d4`.
- **Verdict: revise.** Round1of3; F01–F15 block approval. F16/F17 are nonblocking suggestions. The accompanying plan-v2 resolves owner-originated plan issues; do not modify frozen plan-v1/work-r1.
- **Scope:**50 main frames,50 complete paired note articles,13 optional tech frames;80 minutes core. Parent remains frozen; no integration, PR or merge approval.

## What matters

1. **Repair the limits, not the argument.** Certificate coverage is set membership; alpha is an error bound;72/100 does not identify exact robust correctness. The recent suppression study also needs its imperfect-isolation caveat.
2. **Keep the accessible engineering route.** Say low contrast rather than unmeasured uncertainty, connect Euclidean to L2, and make the optional formal details discoverable from the relevant notes.
3. **Finish the presentation and handoff.** Remove blank reporting fields, duplicate chart-key text and excess table elements. Shared pointers must track teaching meaning, not just unchanged IDs.

Keep the running invoice case, successive rulers/counts/certificate views, relevant2025 paper and bounded pilot/hold decision. The main story is coherent and the two-line ending is right. There is no reason to collapse the incremental slides or shorten substantive lecturer notes. Type sizes and physical slide geometry are much improved; no missing images, clipping or footer collision was observed in the full render audit.

## Review coverage and checks

The owner team read all50 main slides, all50 complete Message/Explanation/Details articles and all13 tech frames, then checked source conditions before plan compliance. Every main/tech page was individually rendered and viewed at1280×720; all50 note article widths were checked at430px, and their first viewports viewed. Full note text was separately read, not inferred from screenshots.

- Main/note stable IDs, actual titles and order match50/50; time totals80.0, section totals20/16/24/11/9. All work-map main and tech rows match actual pages/lines. Baseline101→44 retained+6 new−57 retired; tech24→13 retained−11 retired. No reused retired ID.
- Tech ID-only commit changes one file; removing its24 new attributes exactly recovers baseline bytes. Baseline ancestry and exact allowlist pass. No sibling, reference, shared OUTLINE, optional backup or immutable original archive changes. Post-design commits touch only this child log.
- Credentialed branch-ref verification returned HTTP200 and the named head. Frozen plan-v1 and then-current requests/evidence copies matched the owner's files at receipt; evidence subsequently gained append-only E11–E15 for these corrections.
- Three-file lint passes. Lecture checker passes50/50/80 and rejects all six planted mutations. Generator `--check` reproduces both SVGs exactly. Published-data labels remain separate from fictional fixtures.
- All four inspected PDF hashes match source provenance. RobustBench crop reproduces byte-for-byte. Geirhos crop has the same source, dimensions and semantic data but does **not** reproduce byte-identically in the review environment; see optional F17, not an allegation of repainted data.
- No missing images or KaTeX errors. Main/tech essential authored labels are at ordinary body size; note document width415px fits the430px viewport. The large internal square-root path in noteS44 is safely clipped by KaTeX and creates no visible/horizontal overflow.
- Published values verified: Burgert .763/.979/.276/.795 converted to76.3/97.9/27.6/79.5% of original accuracy; Cohen fixed sigma.50 rows37%/19% at radii1/2. Fictional100-case partition and geometric/radius arithmetic pass. No current leaderboard, operational recipe or new empirical claim was introduced.

Audit inputs are in owner-only `audit-r1/` (source-review, note-review, visual-review, boundary/check/crop results and captures); do not copy scratch into tracked records. The following findings and AppendixA are the complete work order, not a request to interpret specialist drafts independently.

## Findings

Paths below are repository-relative. Line/page references pin the reviewed commit; rederive after edits. Every content/design choice marked **[judgment]** belongs to slides directly, not a context-free mechanical subagent. Fix every affected main/note/alt/metadata layer together.

### F01 — S90 / p44: norm certificates do not exclude blur by name
- **Type:** fact. **Blocking: yes.** [judgment]
- **Where:** `courses/trustworthy-ai/lec08-adversarial.html`:1422,1432; paired `lec08-adversarial-note.html`:470–471.
- **Current → fix:** “A norm certificate does not cover blur” → **“A norm certificate covers its stated region, not every blur.”** Correct the alt and notes: coverage requires the same classifier/input/norm/radius conditions; no such membership is established for these illustrative scans. Keep blur outside the separate fictional contrast-only router family.
- **Why:** the mathematical guarantee concerns every member of a set, not the corruption's name. Source: Cohen§3.1 Theorem1; Hendrycks/Dietterich§§1,3; E13. Plan-v1's blanket exclusion is corrected, not enforced.

### F02 — S83 / p42 and techS21 / p11: alpha bounds certificate error
- **Type:** fact. **Blocking: yes.** [judgment]
- **Where:** main `lec08-adversarial.html`:1397; noteS83:451–454 (especially452); `lec08tech.html`:306.
- **Current → fix:** “α is procedure error” / “α is the probability … wrong” → **“α bounds certificate error for one input; it is not field risk.”** Tech and note: for a fixed input, probability over certification sampling of returning an invalid certificate is **at most alpha**. It is not the task-label error rate; a valid same-label certificate can preserve a wrong answer. Keep abstention and valid bound versus observed-vote distinction.
- **Why:** a confidence parameter is not a measured failure frequency. Cohen§3.2.2 Proposition2, PDFp6; E13. Correct Details do not excuse a conflicting Message/Explanation.

### F03 — S75 / p35: an upper bound can equal the true fraction
- **Type:** fact. **Blocking: yes.** [judgment]
- **Where:** main `lec08-adversarial.html`:1210–1212; noteS75:387–388.
- **Current → fix:** “72% is an upper bound, not the true robust accuracy” → **“72% is an upper bound; the true robust fraction is unknown.”** Note: robust-correct cases may be any subset of the72 survivors, including all72. Keep100 as denominator and the no-field-safety-probability qualification; add no new numeric inner subset.
- **Why:** the supported relation is ≤, not a known strict inequality. RobustBench§2; E14; current techS05 already has the correct inclusion.

### F04 — S102 / p11 and S103 note: suppression is not perfect isolation
- **Type:** fact. **Blocking: yes.** [judgment]
- **Where:** main `lec08-adversarial.html`:383–408, including diagram/alt “texture kept” / “shape kept”; noteS102:149–155 and S103:160–165.
- **Current → fix:** “weaken one cue, keep the other” → **“Reduce one cue while trying to preserve others.”** Make approximate preservation explicit in the method exhibit/qualifier. Notes interpret high/low relative accuracy as retained performance/sensitivity under the transformation, not proof a cue was unnecessary/necessary. Details adds residual cues, feature interactions and possible transformation artifacts.
- **Why:** the2025 paper's own limitations matter to the comparison. Burgert§4.1 p5 and§6 “Limitations” p10; E12. Preserve all four data cells, relative denominator and no-pooling caveat; no transformation procedure is requested.

### F05 — S54 and the search sequence: all cases count; evidence is not proof
- **Type:** fact. **Blocking: yes.** [judgment]
- **Where:** `lec08-adversarial-note.html` S54/p24:288; S56/p26:306; S100/p50:525. Main `lec08-adversarial.html` S18/p8:320.
- **Current → fix:** S54 “robustness is only asked about inputs the model handles correctly” → **“We start with a correct input. An originally wrong case already fails robust correctness when the unchanged input is allowed, and still remains in the denominator.”**
- MainS18 “finding none proves nothing” → **“Finding none does not prove there are no failures.”** S56/S100 notes: tested passes are useful scoped empirical evidence, but do not certify every allowed input; a test records outcomes, not only failures.
- **Why:** conditioning on clean-correct cases would contradict the later72/100 lesson; absence of proof must not become absence of evidence. E14. Keep the matched case/family/model invariant.

### F06 — S06 / p4 and S97 / p45: meaning changes need not change category
- **Type:** fact. **Blocking: yes.** [judgment]
- **Where:** `lec08-adversarial-note.html` S06:72, S97:479–480; mainS97 `lec08-adversarial.html`:1439–1460 for scope consistency.
- **Current → fix:** remove the claim that an edited amount necessarily changes the true invoice category. Explain that it changes document meaning and is outside the stipulated content-preserving family **whether or not the category changes**. S97 is a separate meaning-preserving text-test illustration, not a permitted edit within router-v2's contrast-only test. Make that separate-example scope clear on the main route as well as notes.
- **Why:** Utilities can remain Utilities after an amount edit; declared validity, semantic preservation and category preservation are different conditions. E10/E15. Keep existing1200/2100 values; add no data or task assumptions.

### F07 — Correct the source locator and two overstrong note statements
- **Type:** fact / traceability. **Blocking: yes.** [judgment]
- **Where / fixes:**
  1. `lec08-adversarial.html` S07/p9:354; `lec08-adversarial-note.html` S07:131, S36/p16:207; `figs/lec08-adversarial/SOURCES.md`:11: Geirhos **§3.2 → §3.1 “Texture vs shape bias in humans and ImageNet-trained CNNs,” PDFp5; Fig4 PDFp6**. Owner E11 corrects the inherited error. Propagate to new report, not frozen work-r1.
  2. NoteS82/p41:444: “exact probabilities, which nobody can compute exactly” → **“Exact probabilities are generally not evaluated exactly for the large neural classifiers studied here; practical prediction/certification estimate them.”** No universal impossibility; Cohen discusses a linear special case.
  3. NoteS70/p31:351: “if a link is missing, the score is not established” → **“Without a suitable test and independent checking, confidence in the claimed robustness score is weaker.”** Absence of replication does not make a measured result undefined.
- **Why:** quick lecturer lookup and all note layers must match the cited evidence. E11/E13/E14; no new source family.

### F08 — S105 / p47: name the actual routing criterion
- **Type:** fact / unmet request. **Blocking: yes.** [judgment; owner plan correction]
- **Where:** `lec08-adversarial.html`:1490; `lec08-adversarial-note.html`:496; dependent checker/report/handoff headings.
- **Current → fix:** **“Route Uncertain Cases for Review” → “Route Low-Contrast Cases for Review.”** Keep the actual low-contrast branch, cameraA pilot/cameraB hold and no-measured-benefit limitations. Match actual main/note headings.
- **Why:** no confidence/uncertainty detector was specified. The executor followed plan-v1 and correctly raised this; plan-v2 fixes the plan rather than inventing a new signal. E15.

### F09 — S44 / p20: bridge Euclidean and L2 on the main route
- **Type:** unmet request / design rule. **Blocking: yes.** [judgment]
- **Where:** `lec08-adversarial.html` S44:613; later S81/p40:1319–1324 and S84/p43. NoteS44:249 already provides the formal name.
- **Fix:** **“Euclidean rule” → “Euclidean (L2) rule”** or an equally short explicit main equivalence before later use. Keep the straight-line-distance interpretation and all existing values; make later labels/alt consistent.
- **Why:** nontechnical students should recognize the certificate's ruler as the one already learned. No extra mathematical detour is needed. Work-r1's assertion of absence from notes is corrected by the actual note.

### F10 — Complete meaningful note-to-tech discovery, not blanket duplication
- **Type:** unmet request. **Blocking: yes.** [judgment]
- **Where:** `lec08-adversarial-note.html` S54/p24:285–292; S65/p30:340–347; S75/p35:385–392; S80–S84/pp39–43:422–465.
- **Fix:** add short content-named optional pointers in Details using the controlling plan-v2 map: S54/S75→techS05 p5; S65→techS14 p7; S80→techS17 p8; S81→techS19 p10; S82→techS18 p9; S83→techS21 p11; S84→techS22 p12. Preserve existing14 valid pointers, recompute pages after any split.
- **Why:** lecturers can find the exact count inequality, g definition, radius and confidence statement immediately. Plan-v2 explicitly waives extra title/closer/framing pointers and mechanical repetition through S54–S77. No main-slide supplement reference or extra math is requested.

### F11 — S65 / p30: complete the reporting exhibit
- **Type:** design rule. **Blocking: yes.** [judgment]
- **Where:** `lec08-adversarial.html`:874–890; paired note:343.
- **Current → fix:** replace both visible **“__ %”** slots with meaningful nonnumeric metric content, such as “correct ordinary cases” and “tested surviving cases,” removing empty-slot framing if unnecessary. Update “values intentionally blank” alt, “Blank card” cite and “values are left blank” note. Keep matched-case comparison and measure-don't-assume tradeoff warning.
- **Why:** DS§1 rule13 prohibits placeholders; this is not a requested fill-in activity. Do not invent results or reuse another model's numbers.

### F12 — S08 / p10, S72 / p36, S84 / p43: shorten redundant chart keys
- **Type:** design rule / unmet request. **Blocking: yes.** [judgment]
- **Where:** `lec08-adversarial.html` S08:364–373; S72:1225–1228; S84:1408–1411.
- **Observed:** the external text renders as8,9,8 lines respectively; it physically fits at body size but exceeds the seven-line ceiling. These are actual prose/key lines, not incidental chart ticks.
- **Fix:** S08 delete the redundant result sentence at372 already conveyed by the title/plot; retain all five marker identities, directions, rows, mean lines, conditional denominator and historical-model limit. S72 compress duplicate wording (e.g. “x: reported robust accuracy (%)”; “y: re-evaluated robust accuracy (%)”) or split a meaningful reading step. Keep axes/units, direction, diagonal/below, color meanings and54/CIFAR-10/8/255/2021 scope. S84 remove duplicate metric/model wording or split; retain **approximate** certified accuracy, fixed smoothed model/sigma.50,2019/ImageNet/ResNet-50,500 sampled certificates and selected-cells-not-cross-model scope.
- **Why:** keys and necessary qualifiers are exceptions to terse phrasing, not the line ceiling. Never shrink type/rhythm or drop truth conditions. A split stays within80minutes with paired notes/IDs.

### F13 — S71 / p32 and S73 / p33: diagram tables still have rows
- **Type:** design rule. **Blocking: yes.** [judgment]
- **Where:** `lec08-adversarial.html` S71:925–943; S73:951–972.
- **Observed:** S71 has header+4 data rows+takeaway=6 semantic elements; S73 header+5 data rows+takeaway=7. SVG markup does not remove table capacity.
- **Fix:** retain at most5 semantic body elements. S71 can remove its redundant separate takeaway. S73 can retain its five fact rows without the extra header/takeaway, with the title conveying the contract point, or split setup and interpretation. Keep all2021/dataset/budget/model-count/extra-data distinctions and consistent note readout.
- **Why:** DS§1 Priority2 applies to visible information, not tag names. No font or rhythm reduction.

### F14 — Mathematical diagram labels must use the math layer
- **Type:** design rule. **Blocking: yes.** [judgment]
- **Observed:** these symbols are presently legible and body-sized; this is DS§8 compliance, **not** a missing-glyph or small-type claim.
- **Fix:** use HTML/KaTeX for symbolic math labels, or replace nonessential symbols with precise plain-language labels. Preserve meanings/geometry/values. Do not shrink; simplify/split where needed. Ordinary counts, percentages, tick values, document amounts, plain technical names such as “L2,” and faithful source raster text are excluded.

| File under `courses/trustworthy-ai/` | ID / page | Lines | Affected math |
|---|---|---|---|
| `lec08-adversarial.html` | S43/S44/S45 / pp19–21 |598,628,654|coordinate tuple(.03,.04)|
| same |S54 / p24|724,726–728,730|x, y, f in point/region/input/outcome labels|
| same |S55 / p25|745,747,749,751,753–754|x, x′, f|
| same |S56 / p26|769,771|x|
| same |S81 / p40|1322,1324|x and radius R|
| same |S82 / p41|1356,1362,1365|f, g and their distinction|
| `lec08tech.html` |S04 / p4|114|delta variable|
| same |S05 / p5|136,138,140|S(x), T, x|
| same |S08 / p6|156–162,164–170|two symbolic contribution ledgers and operators|
| same |S18 / p9|236,240–241,244,248|x, x+noise, sigma, f, g|
| same |S19 / p10|269|radius R|

### F15 — Complete the semantic parent handoff
- **Type:** unmet request / design rule. **Blocking: yes, report-only at child stage.** [judgment]
- **Where:** `log/2026-12-27-trustworthy-ai-lec08-adversarial/work-r1.md`, parent handoff/external references/semantic ledger. Correct in **new work-r2**, never edit frozen work-r1 or shared teaching paths.
- **Fix:** implement AppendixA's complete proposal/dispositions and regenerate all actual anchors/counts after repairs. Current S29/S36 do not teach the retired invisible-feature experiment; new S61 is predeclared tests, not an adaptive method. Preserve Yonsei historical references for their documented fixed snapshot, not merely because an asset remains. Mark L10 baseline references retired; recheck L09/L14 at their final approved heads.
- **Why:** unchanged slide IDs can carry changed meanings; a pure page remap can mislead the lecturer. Parent alone applies shared-surface changes.

### F16 — Optional precision while editing nearby material
- **Type:** preference / wording clarification. **Blocking: no.** [judgment]
- **Where:** mainS71/p32:940 and note:361; mainS61/p27:811/note:314; noteS105/p47:497–499.
- **Suggestions:** S71 “model types declared; others flagged” → “declared restrictions; some model types excluded,” with note distinguishing benchmark eligibility from tool flags (the tool can indeed flag violations, so the current wording is not simply false). S61 prefer “Additional test found more failures” over implying B dominates A. S105 prefer “aims to limit automated-routing exposure” over an unmeasured benefit. Existing local qualifications keep these nonblocking.

### F17 — Optional Geirhos crop environment record
- **Type:** preference / reproducibility. **Blocking: no.**
- **Where:** `figs/lec08-adversarial/SOURCES.md` crop-command entry.
- **Observed:** same source PDF SHA, poppler22.12.0, command and617×826 frame yield slightly different marker pixels in the review environment. Stored SHA41409ee5…; review SHA d62c9b7d…. PDFp6 uses unembedded ZapfDingbats/Helvetica; local substitution is a plausible dependency, not a proven diagnosis. Root inspected both and found the same data/encodings.
- **Suggestion:** record the actual font/render environment or explicitly qualify cross-environment byte reproducibility. No data repainting is alleged, no replacement crop demanded, and no claim that this crop reproduced byte-exactly should be made. The independent RobustBench crop and both generated SVGs do reproduce exactly.

## Request coverage

|Request|Status at reviewed head|
|---|---|
|C01|Full main/notes/tech review completed; F01–F15 pending.|
|C02|Concept-first route achieved; terminology and qualification repairs pending.|
|C03|Sparse engineering overview largely achieved; F11–F14 pending.|
|C04|80.0minutes; optional tech outside core.|
|C05|Relevant2025 re-examination included; F04 narrows interpretation.|
|C06|Working-student workflow and decision focus achieved.|
|C07|All note layers/source links read; F01–F10 and semantic handoff pending.|
|C08|Stale scoreboard/generalizations retired; factual/locator repairs pending.|
|C09|Distinct lecture commits and exact review preserved; parent PR remains later. Sequential-only execution superseded by C21/C24.|
|C10|L01-specific; not reopened.|
|C11|Cue comparison and running invoice case support the argument.|
|C12|Repeated ending removed.|
|C13|One two-line main ending.|
|C14|Motivation first; no contents wall.|
|C15|Go-ahead recorded, no redundant routine approval request.|
|C16|Immutable originals and historical backups unchanged.|
|C17|Incremental50frames; count is not a cap.|
|C18|L02 app request; no unrequested L08 app.|
|C19|L02 binary case; not broadened into L08.|
|C20|L02 approval not misused as unseen L08 approval.|
|C21|Parallel isolated child ownership preserved.|
|C22|Automatic continuation active; no quota/reset claim made.|
|C23|Earlier L03–L05 approvals not reopened.|
|C24|Routine approval stop waived; owner stages/review/merge safeguards retained.|
|C25 (parent)|“resume all” continues unfinished work; not an implementation approval.|

## Work-r1 plan issues resolved

|Issue|Decision|
|---|---|
|1 small Geirhos raster axes|Accept faithful crop plus body-size semantic key; fix duplicate key prose under F12.|
|2 blur|Accept ordinary-shift example outside fictional family; reject blanket norm-certificate exclusion under F01/E13.|
|3 uncertainty title|Owner correction F08/plan-v2: low contrast.|
|4 L2/Euclidean|Approve brief main bridge F09; noteS44 already has equivalence.|
|5 added locators|Verified and accepted; E14 records RobustBench§2 and Goodfellow abstract/§1/§3. Correct separate Geirhos error.|
|6 missing tech pointers|Plan-v2's explicit meaningful map controls F10; redundant title/closer/framing/range-wide pointers waived.|

Other accepted deviations: two workers plus integration with one writer/file; note-header50/80 refresh; techS01 actual title/pill and S24 brief closer; S44 squared-length expression with square root in note; citation-digit stripping in symbolic checker. Original unsupported/operational material remains retired.

## Appendix A — complete parent-only handoff requirements

This appendix settles the semantic decisions missing from work-r1. The child returns proposals only; **do not edit these shared paths**. Preserve work-r1's otherwise complete replacements and rederive final line/page/count anchors from corrected artifacts.

1. **Root `OUTLINE.md`:37 and quick-lookup table193–198.** Remove L08 from blanket unrevised03–14 wording; add actual final main/note/tech counts,80minutes, audience and scoped argument. Add **one** L08 row to the existing quick-lookup table: allowed test-time changes, tested-survivor upper bounds and scoped smoothing certificates → main, optional formal tech, exact map in leaf. No parallel taxonomy.
2. **Course leaf `courses/trustworthy-ai/OUTLINE.md`:8–11,47,61,82,118.** Carry final pacing/status, lecture index, stable-ID lineage, tech index and four active source-derived figures. Preserve dated historical correction paragraph62. No course `index.html` or `courses/OUTLINE.md` exists at this snapshot; do not invent a missing index obligation.
3. **Whole leaf L08 section241–303 (stop before L09 heading304).** Replace, not append to, old101/101/24/90minute, algorithm/physical/LLM-bridge descriptions. Use work-r1's full topic/section/evidence/figures/notes/tech replacement updated to final bytes. Section heading carries actual main count and80minutes. Current starts are S01 p1(main65/note36), S20 p13(422/169), S54 p24(718/285), S80 p39(1287/422), S104 p46(1464/486); current minutes20/16/24/11/9. Recompute after fixes. All13 tech destinations and retired IDs must be mapped; shared unused figure files are retained, not deleted or called active.
4. **Live L14 EN note baseline645–652 and KO955.** The old invisible/non-robust-feature result is retired. Current S29p15/S36p16 cover a visible tone shortcut and competing hypotheses, not the Ilyas experiment. At final approved L14 EN/KO heads, if a reference survives, either remove the retired-study pointer or rewrite the surrounding analogy: “A cue useful in training need not remain stable when conditions change; this is a cue-reliance analogy, not evidence of a shared mechanism.” Then point to surviving S29/S36 with fresh anchors. Do not silently relabel old evidence.
5. **Live L14 EN1093/1117 and KO1542/1567.** If retained after L14 refresh, describe S61 as adding a **predeclared** test that found more failures on the same cases, optionally S72's historical standardized re-evaluation. Remove unsupported adaptive-search carry-over; do not restore a procedure to make the pointer true.
6. **Sibling references.** Approved L10 at `a118506fd86101bf009143300c924d2da831c39a` has no surviving L08/Lecture8 mentions: baseline40/1215 rows are retired, not “no change.” Baseline L09 mentions37/39/139/142/184/187/208 must be reconciled against its eventual approved head; absent references are retired. Do not bless “no search, therefore not adversarial” as a general definition. Leaf318 generic poisoning boundary remains conceptually compatible; leaf352 is dated historical workflow text.
7. **Fixed historical references.** Preserve Yonsei EN note378 and KO379: `log/2026-11-26-261202YonseifutureAI-overview/evidence.md`:3,22,137 (E01/E17) explicitly fixes course provenance at `467cf0630d25ec9929c9e1e87cea901224637487`. Old L08pp85–90 is a historical citation, not a claim about this refresh. No talk edit or remap to newS90. Preserve `backup-governance-note.html`:101 as an optional historical broad-topic reference, not a promise attack recipes remain active. Other series' “Lecture8” is not this L08. Original archive stays immutable.
8. **Final semantic ledger.** ScopeS10/S41; validityS06/S14/S97; rulersS42–S45; accessS46; visible-shortcut hypothesisS29 and alternativesS36; predeclared testsS61; all-case denominatorS74/S75; historical re-evaluationS72; evidence boundS77; certificateS80/S81; smoothing/estimationS82/S83; selected certified-accuracy cellsS84; ordinary shiftsS90; bounded decisionS104–S107. Retired without active replacement: invisible-feature experiment, attack-construction algorithms, physical gallery, alleged current scoreboard and LLM attack bridge. Historical provenance may use the original archive, explicitly historical, not an inaccurate active substitute.

## Return gate

Use accompanying plan-v2. Push a distinct correction commit, copy the frozen review/plan unchanged and refresh living records including E11–E15. Return work-r2 with exact SHA, finding-by-finding disposition, actual pages/titles/minutes, changed-frame-and-neighbor renders and affected narrow-note checks, fixture/generator/checker results, and AppendixA's complete updated handoff. Maintain all structural/source assertions; update expected headings or counts for authorized changes, never bypass them. No new childPR or parent integration. Next review is round2of3.
