# Lecture 12 — review r1

- **Reviewed exact head:** `65bc51d2b7ec8100b5411f680c4d2550eae69659`.
- **Baseline:** `f781750171f2b76f57b30e35db03f61e558236ec`; existing main/note/tech IDs, **no new ID-only commit**.
- **Content:** `c37399fb2303301eef2c6ac5359bae8aefbf1f41`; design `caa9d23b83c0146484f269dda0160e238804cc97`; authorized S56 checker correction `af5636ea12f45bae20194678dafbc631fcfe7acb`.
- **Verdict: revise.** Round1of3; F01–F12 blocking, F13–F15 nonblocking. Complete accompanying plan-v3 controls the bounded corrections; plan-v2's ending decision stays in force.
- **Current counts/time:**58 main/58 paired notes,18 optional tech;80.0 minutes core. No parent integration, childPR or merge approval.

## The important changes

1. **Equal allocations are not equal selection rates.** The fresh pilot supplies20 selected per group, not applicant totals. Correct the owner-originated parity claim instead of inventing new observations.
2. **Keep source claims narrower than slogans.** Race was already excluded; normalized cost updates are not coordinatewise monotone; a saddle tolerance is not a direct constraint-feasibility bound.
3. **Polish the formal supplement, not the whole main deck.** Fix the misplaced weight fraction, capacity and math-label treatment; finish small acronym/axis-key and historical-handoff repairs.

Keep the goal/proxy opening, four separate denominators, calibrated-score versus threshold distinction, meaningful2026 FairStress sequence and completed workplace decision. The main lecture is clean, incremental and well pitched. All notes have quick Messages and substantive details. The short S56 ending is correct. No wholesale redesign or new literature branch is requested.

## Complete review and validation

Owner team read all58 main frames, every layer of all58 notes and all18 technical frames, then checked primary source conditions before plan compliance. All76 main/tech pages were individually rendered/viewed at1280×720. All58 note first viewports were viewed at430px and complete article/descendant widths checked; complete text was separately read, not inferred from screenshots.

- Exact branch REST verification HTTP200 returned the named head. Baseline ancestry, exact teaching/asset/checker allowlist and own-log boundary pass. No reference/, shared scripts/OUTLINEs, sibling, historical fairness companion, old figure folder or immutable original archive changes. Commits after the final checker correction touch only this child log.
- Frozen plan-v1/plan-v2 and then-current requests/evidence matched owner bytes before new append-only E15–E17. No ID-only commit was needed or made. All original/retired/split IDs and main/note/tech work-map rows independently checked.58/58 actual heading/ID/order parity;80.0minutes with block sums11.5/18.5/15/15/8.5/11.5.
- Three-file lint passes. Lecture checker passes **92/92**; its S56 assertion is corrected, not disabled. Five generated SVGs reproduce byte-for-byte from published-data.json using a scratch copy of generate.py. No `--check` flag is required where the reproducible check is already performed.
- Five source PDF hashes match. Obermeyer and Hardt crops reproduce exactly. Both COMPAS crops have the same source/frame/data and interval encodings on direct visual comparison, but different text rasterization under unembedded fonts; see nonblocking F15. Do not claim all four reproduced byte-exactly.
- Published selected values and fixture arithmetic verified independently: GenderShades Microsoft row; FICO modeled profit; FairStress conditional+6.9/+9.3pp over15 models/19 shared domains; care17.7→46.5% simulation. Correct source definitions/exclusions remain. Fictional F1–F8 and development/Alpha/Beta/pilot arithmetic pass; F04 is an inference error, not a count error.
- No clipping, missing images, footer collision, missing glyph or KaTeX errors observed. Full narrow-note document width415px within430px, no unclipped overflow. No supported compressed-prose finding: exact shared CSS sets ordinary paragraph margins to0; the custom margins do not compress that baseline.

Owner-only `audit-r1/` contains full source/note/visual reports, captures, mapping and root-checks. Do not copy scratch into tracked records. The following numbered findings plus AppendixA are the complete correction order.

## Findings

All locations are repository-relative at the reviewed head; bare teaching filenames, `figs/lec12-refresh/` and `checks/` below are under `courses/trustworthy-ai/`. Recalculate after changes. Content/design decisions marked **[judgment]** are for slides directly. Update every affected title/body/alt/note/fixture-description/checker/report layer without changing supported values.

### F01 — S10 / p6: race was already excluded
- **Type:** fact. **Blocking: yes.** [judgment]
- **Where:** `courses/trustworthy-ai/lec12-fairness.html`:139–141; noteS10:94–104 already has the narrower claim.
- **Current → fix:** “Removing the race input did not fix the cost label” → **“Race was already excluded; the cost label still mismatched need.”** Keep the title and crossed-out icon only as “not an input,” not a before/after intervention.
- **Why:** Obermeyer PDFp3, “Mechanism of bias,” describes exclusion; it does not establish the implied removal experiment. E02 supports the narrower claim.

### F02 — S40b / p39: violations update costs, not necessarily upward
- **Type:** fact. **Blocking: yes.** [judgment]
- **Where:** `lec12-fairness.html`:706 alt,724 feedback label; `lec12-fairness-note.html`:505 Message (Explanation already weaker).
- **Current → fix:** “violated constraint gets a higher cost” → **“measured violations update the next costs.”** Apply consistently to alt/Message; retain average-of-fits and no-per-round-improvement limits.
- **Why:** Agarwal Algorithm1 jointly normalizes multipliers; a positive violation does not ensure that coordinate's normalized cost rises. E07/E17. No extra algorithm mechanics needed on main.

### F03 — TechS71b / p16: saddle tolerance is not feasibility tolerance
- **Type:** fact. **Blocking: yes.** [judgment]
- **Where:** `courses/trustworthy-ai/lec12tech.html`:346; related alt326/source347.
- **Current → fix:** “Output meets the constraints within a saddle tolerance” → **“The averaged pair reaches the stated saddle-point tolerance under the algorithm's assumptions.”** Add or retain the plain distinction that this is not itself a constraint-violation bound; if space is tight, remove the false feasibility promise rather than add another formula.
- **Why:** Agarwal Theorem1 PDFp5 addresses saddle suboptimality; Theorem2/§3.3 p6 separately addresses constraint/generalization terms. E17. Do not relabel the saddle tolerance as an allowed fairness-rate gap.

### F04 — S94 / p56: fresh pilot equal counts do not identify selection-rate parity
- **Type:** fact. **Blocking: yes.** [judgment; owner plan correction]
- **Where:** `lec12-fairness.html`:1179–1181 and alt/key as applicable; `lec12-fairness-note.html`:733,736; dependent `checks/check-lec12-refresh.py`:295 title expectation; E11/plan-v1 origin.
- **Current → fix:** title **“Pilot parity did not equal completion” → “Equal allocations, unequal completion.”** Lead: “Fresh fictional pilot with Alpha: equal numbers selected, unequal completion.” Notes:20 selected per group; equal **selection rates** would additionally require applicant totals, which are unspecified for this new cohort. Preserve17/20 and11/20 completions, unknown unselected outcomes, unidentified pilotTPR and no-causal-explanation limit.
- **Why:** the development cohort's50/50 denominators cannot silently become fresh-pilot observations. Plan-v3/E15 deliberately removes the overclaim; do not invent new totals, relabel the pilot as development data, or change any count. Match actual main/note heading and retain the checker assertion with its corrected expectation.

### F05 — S20a / p8 and S42 / p42: explain or remove first-use acronyms
- **Type:** design rule / unmet request. **Blocking: yes.** [judgment]
- **Where:** `lec12-fairness.html`:162 (PPB),815 (ROC); full PPB name currently appears only in note121.
- **Fix:** first main PPB → **“Pilot Parliaments Benchmark (PPB)”** or plain **“the1,270-face benchmark.”** ROC key → **“each group's threshold trade-off curve”**, or expand receiver operating characteristic with its meaning. Keep existing axis definitions; no glossary slide or smaller text.
- **Why:** benchmark and operating-point concepts should not require acronym knowledge. DS§1 rule8; C02/C03/C06. Plain-language replacement is preferred if expansion would crowd the key.

### F06 — S13c / p15 note: a false positive is not automatically a social verdict
- **Type:** unmet request / explanatory accuracy. **Blocking: yes.** [judgment]
- **Where:** `lec12-fairness-note.html`:210.
- **Current → fix:** “Here the error is an approval that should not have happened” → **“Under the stipulated repayment label, this is a false positive: an approved applicant who would not repay. Its cost, and who bears it, depend on the program.”** Keep1/4 and3/8 and the favorable-decision convention.
- **Why:** statistical target labels do not by themselves choose the social objective. The existing plan explicitly requires this cost/context distinction; no new fairness criterion is added.

### F07 — TechS70b / p14: attach2/3 to the weight, not the share
- **Type:** fact / mathematical wording. **Blocking: yes.**
- **Where:** `lec12tech.html`:304, with the correct weight already in table301.
- **Current → fix:** remove **“(exact2/3, not0.67)”** after the sentence asserting30/50=.6. If retained elsewhere, explicitly attach it to the A-negative cell's weight. Do not change numbers or the already-correct paired noteS38b.
- **Why:** the current sentence reads as though2/3 is the exact value of.6, confusing a group-positive share with a training weight.

### F08 — Use the math layer for actual mathematical diagram labels
- **Type:** design rule. **Blocking: yes.** [judgment]
- **Fix:** follow DS§8 HTML/KaTeX treatment or replace a nonessential variable with precise plain language. Preserve geometry, all calculations and meanings. These glyphs are currently legible; this is **not** a missing-glyph finding. Ordinary group names, counts, percent labels, rate acronyms and source raster text are excluded.

| File under `courses/trustworthy-ai/` | ID / page | Lines | Labels |
|---|---|---|---|
| `lec12-fairness.html` | S30 / p31 |474|base-rate variable p|
| same | S37 / p35 |582|scalar multiplication annotation|
| same | S38b / p37 |657–660|four weight-multiplication expressions, including fractional weights|
| same | S75 / p40 |742,746,758–759|candidate h subscripts and half-mixture calculations|
| same | S83 / p41 |794–795; consistent lead771|candidate h subscripts|
| `lec12tech.html` | S71b / p16 |329,333,338|h_t,lambda,sequence h_1…h_T|
| same | S72 / p17 |374–375|gamma_a(D),gamma_a(1−D)|

### F09 — Four formal comparison/table pages exceed capacity
- **Type:** design rule. **Blocking: yes.** [judgment]
- **Where:** `lec12tech.html`: S61a/p4:131–138; S67a/p9:214–222; S68a/p11:242–250; S70b/p14:297–305.
- **Observed:** S61a has4 comparison rows+setup+qualifier=6 elements; S67a3 condition rows+setup+theorem+qualifier=6. S68a andS70b each have4 table rows+setup+result+qualifier=7. The grids are semantic tables, not one element merely because of their wrapper. S61a's final qualifier also leaves an orphaned “S instead.”
- **Fix:** split into incremental setup→conclusion/interpretation or genuinely remove redundancy while retaining all conditions, illustrative-population labels and necessary qualifiers. S68a may use a clearer bucket exhibit; S70b must keep observed→weight→mass meaning and training-versus-prediction scope. Do not shrink type/rhythm or silently omit qualifications from the displayed theorem.
- **Why:** the optional supplement still follows DS§1's five-element ceiling. These are capacity failures, not physical overflow; all table numerals currently render correctly.

### F10 — TechS60 / p3: split the four-row aligned block
- **Type:** design rule. **Blocking: yes.** [judgment]
- **Where:** `lec12tech.html`:116–121, with definitions/conditions115,122–123.
- **Fix:** put the four rate equations into incremental comparisons, or the permitted maximum three-row block plus separate one-line block if it fits the total element/vertical budget. Retain the conditioning sets and nonempty-denominator conditions. Do not reduce type or rasterize math.
- **Why:** DS§1 limits one aligned block to3 rows. The formulas are correct; only their packaging changes. Optional-tech splits add no required core time and must update note pointers/maps.

### F11 — S47a / p9 and S47b / p10: primary chart rate key is below the floor
- **Type:** design rule. **Blocking: yes.** [judgment]
- **Where:** `lec12-fairness.html`:169–190; `figs/lec12-refresh/gender-overall.svg`, `gender-subgroups.svg`, and generator's shared axis-caption output.
- **Observed:** “Error rate,% (Microsoft,PPB,assessed2017)” renders at23.4px (26×.9) against24.8px body. Category/value labels pass; secondary ticks are exempt. In particular the subgroup frame's caption carries actual metric/historical-model context, not only decoration.
- **Fix:** bring the primary metric/unit key to body treatment, or provide a complete body-sized external semantic equivalent and make only the duplicated caption secondary. Retain source selection, values, historical task/model scope and zero baselines; update generator and outputs together. Do not change data or shrink other labels.
- **Why:** primary authored keys follow the body floor. This is a small measured discrepancy, not a claim the chart is unreadable.

### F12 — Correct the shared handoff's historical/current labels and omissions
- **Type:** unmet request / design rule. **Blocking: yes, report-only at this stage.** [judgment]
- **Where:** frozen `log/2026-12-27-trustworthy-ai-lec12-fairness/work-r1.md`, handoff items5/8; proposed `courses/trustworthy-ai/OUTLINE.md`:121 and inbound ledger.
- **Fix:** in **new work-r2**, supply AppendixA's complete figure bullet, explicitly labeling former fairness Lecture14 as historical backup content. Include omitted archival governance-note112/750/760 references as retain-unchanged. Reconcile the old L14 note1195 pointer against its eventual approved rewrite; pending exact L14 work-r1 has already removed it. Regenerate all changed counts/anchors and tech pointers after capacity splits. Do not edit shared files in this child or frozen work-r1.
- **Why:** current agentic-threatsL14 is not the archived fairness lecture; a complete semantic ledger must distinguish the two.

### F13 — Optional source/teaching wording refinements
- **Type:** preference / clarification. **Blocking: no.** [judgment]
- **Where:** `lec12-fairness-note.html` S82/p32:414–415; S74/p2:51; mainS36/p34:515 and note433.
- **Suggestions:** explicitly introduce S82's following derivation as the **separate score theorem** (calibration plus both class-conditional mean-score equalities), not an exhaustive characterization of boundary cases in the decision-rate identity. Narrow billing coverage to the studied insured population and describe availability as an attractive proxy, not a universal single cause. S36 “Pick one” can become “Different handles, not a mandatory three-step sequence,” since interventions can be combined. Existing underlying math and conditional examples are valid.

### F14 — Optional discovery and honest consolidation record
- **Type:** preference / plan disposition. **Blocking: no.**
- **Where:** noteS13b/p14:193–205 andS13d/p16:219–230; new work report migration account.
- **Decision:** extra framing pointer to techS58/p2 is optional; every explicit per-main formal destination already passes. Accept the full old four-rate summary living in techS60 instead of repeated noteS13d; accept omission of redundant “equal ROC height” prose while TPR-versus-FPR survives. Record these as intentional consolidation, not literally every old representation moved unchanged. Do not add duplicate main frames.

### F15 — Optional crop-render environment qualification
- **Type:** preference / reproducibility. **Blocking: no.**
- **Where:** `figs/lec12-refresh/SOURCES.md`, COMPAS crop entries.
- **Observed:** exact source PDF/frame/command yield different text raster pixels in review, while data bars/intervals/axes/encodings match visually. PDFp6 includes unembedded Helvetica; substitution is a plausible environment dependency, not proven cause. Stored fpr/decile hashes9e14dfce…/f21c0f46… versus review da22e35b…/b46b4e08…. Obermeyer/Hardt and all5SVGs reproduce byte-exactly.
- **Suggestion:** record actual font/render environment or qualify cross-environment byte reproducibility. No repainting allegation or replacement crop required. Do not claim the two COMPAS crops independently reproduced byte-exactly here.

## Request coverage and plan decisions

|Request|Status|
|---|---|
|C01|Full main/notes/tech review complete; F01–F12 pending.|
|C02|Mixed-background concept-first structure achieved; F05/F06 clarity pending.|
|C03|Sparse main/essential engineering achieved; formal design F08–F11 pending.|
|C04|80.0minutes verified; tech optional.|
|C05|Bounded2026 FairStress technical report meaningfully integrated.|
|C06|Goal/proxy/workplace decisions suit working students; no compulsory code/activity.|
|C07|All58 complete notes read and paired; specific interpretation fixes pending.|
|C08|Historical dates/limits retained; no stale law/current-vendor ranking. F01–F04 remove overclaims.|
|C09|Distinct lecture commits/exact review; final parentPR later. Sequential-only superseded by C21/C24.|
|C10|L01-specific, not reopened.|
|C11|Source cases and complete fictional decision support the argument.|
|C12|No duplicated main closing sequence.|
|C13|One two-line ending, accepted.|
|C14|Motivation first, no contents wall.|
|C15|Go-ahead recorded; no routine reapproval request.|
|C16|Original archive and all historical companions unchanged.|
|C17|Incremental rate/population/mitigation steps; counts not caps.|
|C18|L02 app request, no new L12 app inferred.|
|C19|L02 binary case not expanded here.|
|C20|L02 approval not mistaken for unseen L12 approval.|
|C21|Parallel isolated lecture ownership respected.|
|C22|Automatic continuation active; no usage-limit/reset assertion.|
|C23|Earlier L03–L05 approvals untouched.|
|C24|Routine outline approval waived, owner exact-review and merge gates retained.|
|C25 (parent)|Resume-all continues unfinished work, not approval of this result.|

**Work-r1 questions:** S56 stays as resolved by plan-v2. Accept the red optimum-star key and append E16; never repaint to match mistaken E03. Narrow geometry plus lint alone is not complete review, but the present full text/source reads,76 individually viewed slide renders,58 viewed narrow first screens and full-note width audit satisfy this round; no blanket duplicate screenshot of every paragraph is required. Round2 inspects affected note math/content beyond first screens when needed. The generic conditional vendor-score hospital illustration may stay, optionally prefaced “For example.”

**Other accepted decisions:** disjoint two-worker assembly; scaffold/header refresh; S47a/b andS38a/b splits; correct current note→tech pointers. S88's conditional Message and explicit denominator in its complete Explanation/Details and preceding method meet the scope goal; no dense main-chart repetition required. Canonical margin baseline, legitimate secondary ticks, nonapplicable blank weight-total cell and unknown-outcome question marks are not failures. No extra main mathematics or revived retired branch.

## Appendix A — complete parent-only shared handoff

Use work-r1's otherwise complete root/course-index/whole-leaf replacement, with these explicit decisions and final anchors. Parent alone applies them after approval; the child returns a proposal, not shared edits. Frozen work-r1 remains unchanged. Deterministic incorporation of the unchanged replacement plus exact final substitutions is acceptable; no need to repeat identical prose merely for length.

1. **Root `OUTLINE.md`:37.** Keep the proposed L12 goal/population/denominator/tradeoff/2026-audit/workplace clause with final main/note/tech counts and80minutes. Parent adjusts blanket unrevised03–14 status only for approved children. Root197 generic supplement catalogue is parent-owned, not an L12 slide pointer.
2. **Course leaf table51, ID clause61, tech index86.** Replace stale87/90minute/26crop coverage; retain existing IDs, S38/S47 split lineage, newS85–S95,44 retired baseline main IDs (including split parents) and five original tech retirements. Recompute any additional split counts. No new ID-only commit. Remove active descriptions of retired individual/counterfactual/catalogue branches.
3. **Replace entire figure bullet121, not only its opening:**

> `lec12` (refresh2026-12-27): `figs/lec12-refresh/` — four source-panel crops (Obermeyer Fig1A; Chouldechova Fig1c/1a; Hardt Fig2 middle) and five deterministic table/text-derived bar figures from `published-data.json` via `generate.py`; exact sources, commands and hashes in `SOURCES.md`. Old `figs/lec12-visual-motivation/` and `figs/lec12-plot-interpretation/` remain for archives, not active L12. Historical former fairness decks, now `backup-fairness-defs` and `backup-fairness-mitigation`, retain the Bianchi occupation grid (`figs/bianchi-occupations.png`, FAccT2023 Fig1) and former Lecture14 GenderShades table (`figs/gender-shades.png`, FAT*2018 Table4). The backup-fairness-defs COMPAS placeholder was previously removed; its historical illustrative SVG remains. These are archival descriptions, not current L12 or active agentic-threatsL14 coverage.

4. **Whole active leaf section553–628, stop before L13 heading630.** Use work-r1's complete topic/audience/argument/source/figure/notes/tech/migration replacement, not coexistence with stale revision/figure catalogues. Current section starts and budgets below must be regenerated after repairs; count/time in every index/header/row/counter must agree.

|Block|Current pages/minutes|First ID|Main/note start|
|---|---|---|---|
|Goal/proxy/population|1–10 /11.5|S01|70/34|
|Four denominators/calibration|11–23 /18.5|S12a|193/153|
|Audit/tradeoff|24–33 /15|S23a|375/313|
|Mitigation|34–44 /15|S36|512/430|
|2026 paired audit|45–50 /8.5|S85|870/581|
|Target repair/workplace|51–58 /11.5|S54a|1046/663|

Current tech p1–18 starts: S57:60,S58:88,S60:112,S61a:128,S61b:143,S64:164,S66a:182,S66b:195,S67a:211,S67b:226,S68a:239,S68b:255,S70a:268,S70b:294,S71a:310,S71b:322,S72:351,S73:389. Recompute all pages/starts and note discovery after splits; do not keep stale18frame counts.

5. **Semantic destinations.** Group calibrationS18/S81 (techS61b/S64); four denominatorsS13a–d (techS60); goal/proxyS08/S04a/b; qualified decision-rate identityS30 (techS66a/b) distinct from score-balance theoremS67a/b; label limitsS28/S45; conditional paired auditS85–S90; completed decisionS91–S95 including corrected equal-allocation pilotS94. These are topic mappings, not permission to revive old claims.
6. **Live sibling references.** Baseline L14 note1195 topic-only pointer need not be renumbered; inspected pending L14 head `70526310efcbb9b3649cc4a9326908b6a0b866fa` no longer contains it. Record that pending-snapshot observation, not sibling approval. Bind eventual approved L14 and other final sibling heads at integration. Current exact source scans of L06/L07/L09/L10/L11/L13/L14 own main/note/tech found no explicit L12 pointers; recheck final changed heads, never infer future page numbers.
7. **Historical references remain unchanged.** `backup-governance-note.html`:112,750,760 are archival topic references under its18–19 header; add them to the ledger. All six `backup-fairness-*` headers are explicitly historical/old numbering; preserve. Yonsei EN/KO care and GenderShades material uses direct primary sources, not L12 page pointers; the talk's IBM selection is not replaced by L12's Microsoft row. Other fixed talk provenance remains historical at467cf063 where its ledger specifies it.
8. **Historical generator/navigation records.** Preserve old figure-folder script docstrings (`criteria_examples.py`:2–9, `calibrated_errors.py`:2, `reductions_mix.py`:2,24, `reweighing.py`:2, `p56_plot_values_audits.py`:2,6; old `crops.sh`:2) and label directories archive-only in current leaf. Do not invoke them as current regeneration targets. Leaf532 former watermark Wk12 and677 prior cleanup are dated history; other courses' Lecture12 is unrelated. Immutable original archive stays unchanged.

## Return gate

Use plan-v3. Copy this review/plan unchanged, refresh living records including E15–E17, push a distinct correction commit and return work-r2 at an exact pushed SHA. Report every finding, actual count/ID/page/title/time and tech discovery, changed slides/neighbours and affected narrow-note math, generator/crop/fixture checks and complete AppendixA handoff. Keep all validation assertions; update authorized expectations for actual permitted title/split changes, not exemptions. Next review is round2of3. Parent integration/PR remain later; no merge authority.
