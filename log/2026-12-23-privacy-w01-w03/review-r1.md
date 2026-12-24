# Review r1 — privacy W01–W03

- Reviewed commit: `cf63f22744e15f2399494b6aa57060820657e1a2`.
- Baseline: `deb8210e5fbee14a0f21f731b3609949d9bde0e1`.
- Content head: `c4fe24f86c2eee5d2934e0890897cdfb46c1e55c`; ID-only commit: `67ef52f5221af21fa527ade24bf074f900e93169`.
- Verdict: **revise**. Round1 of3. Address blocking F01–F07; F08 is optional. Folder2 remains held.

## What matters

1. Correct three teaching/source statements: epsilon/k is a valid one-hot answer; randomized post-processing needs fresh coins; the midterm's leading-order calculation did not lose the factor2.
2. Keep the stepwise proofs, but finish the readability work. Some tables exceed the explicit element budget, three proof displays exceed the math-row limit, and the midterm stem is still a paragraph wall.
3. Correct the remaining body-type/line-height overrides rather than using them to keep the current page count. Counts are targets; preserve the 120/60-minute budgets, not 212 pages.

**Keep:** the fixed-dataset probability setup, record/user distinction, explicit multiset sampling protocol and uniformity coupling, corrected HW1 disjoint intervals and clipping, and exact-versus-asymptotic sample-size comparison. The narrative is coherent and most mechanism/proof pages are already clear. The archive and ID migration are sound.

## Verification

- Read all six main decks and all212 paired note articles at the named commit, against Albert's C01–C22, historical questions/solutions, the cited foundational results, design rules, then plan-v1.
- Extracted that exact commit with git archive. Rendered all212 main pages in Chromium at1280×720 and inspected every page; inspected representative narrow note pages in all six companions, plus the finite-epsilon table. Rechecked title pages after print-triggered animations settled. No KaTeX errors or main-slide boundary overflow detected. These checks do not waive the structural design findings below.
- Narrow notes: no horizontally clipped math or page-wide horizontal scrolling at430px. W3 problem note S18b's table extends slightly beyond its inner detail container but remains fully visible; not a blocker.
- Independently ran all six local mathematical check scripts: pass. Verified note time sums120/60/120/60/120/60, all six unique matching slide/note ID sequences, and no broken relative references in the twelve new HTML files. Deck lint passes all12. Document-index lint passes.
- Outline lint: no new stale course pointers; seven warnings. In the extracted environment it additionally reports the pre-existing absolute path `/workspace/agent/lec09/r4/build_deck.py` in trustworthy-ai/OUTLINE.md:333 as missing. That unchanged external path is not a regression and is not part of this job.
- Archive: independently verified all124 original files at the new paths.76 are byte-identical;48 differ only by the264 relative-link depth changes and31 archive-path substitutions reported. No archived scientific text changed. All other cross-course inbound edits normalize to path-only changes. Exams, overleaf, reference and repository scripts are unchanged.
- Frozen parent/child plans and append-only request/evidence records at handoff match the working copies. Later folders contain only approved stubs. Active outlines/counts agree, except the incorrect source-correction description identified in F03.

## Coverage

“Done” below is for this child scope; it does not mark the entire parent course complete.

| Request | Status | Evidence / remaining work |
|---|---|---|
| C01 | Done for scope | New W1–W3 lecture/problem/note structure |
| C02 | Done for scope |14-week map; first three120+60-minute pairs verified |
| C03 | Done, factual fixes pending | Concepts, examples and main proofs retained; F01–F03 |
| C04 | Done for scope | HW2Q1, HW1Q5/Q7, M26Q1; correct source characterization under F03 |
| C05 | Done | W3 session reuses W1–W2 mechanisms with recalls |
| C06 | Done for scope | Selected foundations only; omitted material archived |
| C07 | Done for scope | Existing proof depth; no new required theory unit |
| C08 | Done for current foundations; later weeks not built | Trust models and release-ledger applications present; later overview held |
| C09 | Done | All six legacy folders preserved in backup |
| C10 | Done for scope | No active diffusion instruction or exercises |
| C11 | Done | Approved14-week map retained |
| C12 | Partial | Many useful splits, but F05–F07 remain |
| C13 | Not applicable yet | Deep-learning folders remain held |
| C14 | Partial | F04 and F07; most other pages already use visual structure/emphasis |
| C15 | Planned, not built | LiRA remains W8 without a standalone calibration unit |
| C16 | Planned, not built | Watermarking remains W10 |
| C17 | Planned, not built | W14 recent agent/privacy overview retained |
| C18 | Done | Approved parent scope used; no curriculum change requested |
| C19 | Done so far | Only first folder built; subsequent folders held |
| C20 | Done so far | Archive/content/IDs/outlines committed; child not yet accepted |
| C21 | No trigger | No actual session limit reported; no recovery timer |
| C22 | Done to handoff | Commit updates sent to Albert, including cf63f22; no limit event |

## Findings and self-contained change requests

All page/line numbers below refer to the reviewed commit. Paths are repo-relative. Carry every factual correction into the matching note layers and any affected outline/check description. Retain stable IDs and report splits; synchronize final page counts and pacing.

### 1. F01 — epsilon/k is not a wrong answer
- **Type:** fact. **Blocking:** yes.
- **Where:** `courses/privacy/lectures/01-privacy-foundations/w01-problems.html`, S14, p16, lines291–305 (especially298); matching `w01-problems-note.html`, S14, p16/article16, lines204–214 (especially208).
- **Current:** “Not epsilon/k”; the note calls it one of “two wrong guesses” and “not the question's answer.”
- **Why:** HW2Q1(b) asks for an epsilon-DP mechanism. For k≥2, per-bit epsilon/k gives record bound2epsilon/k≤epsilon. At k=2 it is exactly epsilon/2. E13 records the check.
- **Fix:** keep epsilon/2 as the chosen calibration. Replace the exclusion with: “epsilon/2 suffices: only two bits change.” In the note explicitly accept epsilon/k as conservative for k>2 and identical for k=2. Do not assert optimality. Preserve the separate, correct warning that epsilon per changed bit generally gives2epsilon.

### 2. F02 — state the same freshness premise as the proof
- **Type:** fact. **Blocking:** yes.
- **Where:** `courses/privacy/lectures/01-privacy-foundations/w03-privacy-properties.html`, S06 p6 lines201–216, S07 p7 lines220–232, S09 p10 lines265–279; recap S41 p44 lines904–927. Matching `w03-privacy-properties-note.html`, S06/S07/S09/S41, article lines114/128/170/643.
- **Current:** motivation/theorem say the post-processing seed is independent of D; p10's proof additionally requires independence from M.
- **Why:** independence of D alone is not the full random-map premise. The main theorem must not leave an essential assumption to the proof/notes. See E14 and E07's kernel formulation.
- **Fix:** on p6 and p7 say “fresh coins, independent of D and M's coins,” while retaining that F receives only Y. Use the same wording in the note message/theorem explanation and recap. In S09's note explain both uses: conditioning on U leaves M's law unchanged, and the seed weights are the same in both worlds. No added counterexample or new theory section is needed.

### 3. F03 — distinguish an approximation from an erroneous solution
- **Type:** fact. **Blocking:** yes.
- **Where:** `courses/privacy/lectures/01-privacy-foundations/w03-problems.html`, S17a p22 lines398–409, and source labels on S01 p1/S17b p23/S18a–b pp24–25 as affected; `w03-problems-note.html`, S01 article1 lines44–54 and S17a article22 lines297–315; `courses/privacy/lectures/01-privacy-foundations/OUTLINE.md`:95.
- **Current:** “Correction to the original solution” because its intermediate approximation exceeds the exact variance; outline says “the missing factor2.”
- **Why:** the source explicitly makes a small-epsilon approximation and retains2 in the equality of variances. Big-O can suppress constants. The intermediate expression is not a higher-order refinement, but is a valid leading-order approximation. The real issue is approximate versus exact finite-epsilon equality. See E15.
- **Fix:** replace the p22 correction card with “Leading-order approximation: 1/(n epsilon²), not an exact finite-epsilon formula.” Keep the central exact factor2, the approximate n_l≈n_c²/2 and the planned exact finite-epsilon/ceiling calculation. Remove the distracting strict-inequality detour from the main correction card; no additional proof is required. Update the note and all source labels to describe a clarification, not a lost-factor correction. Outline95 should say: “Part(c): the small-epsilon answer is distinguished from the exact finite-epsilon comparison.” Do not edit historical exam files or the frozen work-r1 report; correct the characterization in work-r2.

### 4. F04 — make the historical stem teachable rather than a paragraph wall
- **Type:** unmet request (C12/C14). **Blocking:** yes. **[judgment]** presentation choice.
- **Where:** `courses/privacy/lectures/01-privacy-foundations/w03-problems.html`, S05a p5 lines169–179 and S05b p6 lines183–193; paired note S05a/S05b articles5–6 lines86–108.
- **Current:** p5 reproduces the long medical-research stem in a mostly black prose block, followed by two notation lines; p6 continues with another paragraph and two tasks.
- **Why:** students must parse context, target, privacy requirement, trust comparison and notation simultaneously. Verbatim quotation is not required on the projected slide.
- **Fix:** preserve the full original wording in the paired notes with the source. On main, use a clearly labelled adaptation: setting/bit meaning → target fraction → two trust models; follow with the central setup and two visibly separated tasks (“noise law” / “variance”). Use the existing trust diagram or another single focused exhibit and meaningful emphasis; split into additional steps if necessary. Preserve the fixed-data interpretation, public n and replace-one convention. Do not retain a “verbatim” citation label on rewritten wording.

### 5. F05 — meet the table/element budget without shrinking
- **Type:** design rule (DS §1 Priority2), also C12. **Blocking:** yes. **[judgment]** exact split/layout.
- **Rule:** a table costs one element per row, including its header; at most five body elements. Math-block + table + highlight is expressly disallowed even when it visually fits. Nesting a table in a layout wrapper does not turn its rows into one element.
- **Fix the following occurrences.** Keep necessary assumptions on main; move only duplicate commentary or secondary checks to notes. A takeaway title can replace a redundant “Point” line. Where two teaching steps remain, give them separate pages rather than squeezing the table.

| Item | Repo-relative file | Slide / page / line | Concrete repair |
|---|---|---|---|
| 5.1 | `courses/privacy/lectures/01-privacy-foundations/w01-dp-randomized-response.html` | S04 p4:127 | Six table rows already exceed budget. Use a smaller illustrative record set preserving count2, or separate records from the use-of-count question. |
| 5.2 | `courses/privacy/lectures/01-privacy-foundations/w01-dp-randomized-response.html` | S05 p5:150 | Separate the two-count table from subtraction/conclusion, or retain one primary exhibit and move duplicate explanation to the note. |
| 5.3 | `courses/privacy/lectures/01-privacy-foundations/w01-dp-randomized-response.html` | S13 p14:329 | Four table rows + setup + highlight. Put the illustrative event probability in the title/one retained qualifier and eliminate a duplicate explanatory element. |
| 5.4 | `courses/privacy/lectures/01-privacy-foundations/w01-dp-randomized-response.html` | S14 p15:344 | Separate zero-event reasoning from the product-versus-ratio comparison. |
| 5.5 | `courses/privacy/lectures/01-privacy-foundations/w01-dp-randomized-response.html` | S15 p16:359 | Separate the deterministic counterexample's table/setup from its contradiction, or remove duplicate prose while retaining both neighbour counts and event. |
| 5.6 | `courses/privacy/lectures/01-privacy-foundations/w01-dp-randomized-response.html` | S17 p18:394 | Five table rows + introductory line. Make the worked one-respondent setup part of the title and keep the table as the exhibit. |
| 5.7 | `courses/privacy/lectures/01-privacy-foundations/w01-dp-randomized-response.html` | S22 p23:486 | Six table rows + qualifier. Split probability calibration from checking the truth/flip ratio; retain the illustrative epsilon choice on each. |
| 5.8 | `courses/privacy/lectures/01-privacy-foundations/w01-dp-randomized-response.html` | S24a p25:515 | Separate the output-probability table from the ordered-pair ratio proof; the right card is already tight. |
| 5.9 | `courses/privacy/lectures/01-privacy-foundations/w01-dp-randomized-response.html` | S28c p32:635 | Separate the shared-factor table from defining/using C(y), retaining positivity. |
| 5.10 | `courses/privacy/lectures/01-privacy-foundations/w01-dp-randomized-response.html` | S32 p38:722 | Separate the two bit cases from the unified expectation, or remove redundant prose while keeping the fixed-D qualifier. |
| 5.11 | `courses/privacy/lectures/01-privacy-foundations/w01-dp-randomized-response.html` | S35b p44:815 | Remove the substitution table in favour of a short substitution statement alongside the bound, or split substitution and conclusion. |
| 5.12 | `courses/privacy/lectures/01-privacy-foundations/w01-dp-randomized-response.html` | S37 p46:840 | Separate the parameter table from the sample-size calculation, or move duplicate commentary to the note. Keep “sufficient, not optimal.” |
| 5.13 | `courses/privacy/lectures/01-privacy-foundations/w01-dp-randomized-response.html` | S38 p47:855 | Five table rows + highlight. Keep a single global recap: move the duplicate trade-off line to the note or integrate its message into the title. |
| 5.14 | `courses/privacy/lectures/01-privacy-foundations/w01-problems.html` | S02b p3:98 | Remove a redundant Point line or split recall of the channel from its privacy calibration. |
| 5.15 | `courses/privacy/lectures/01-privacy-foundations/w01-problems.html` | S07 p9:185 | Four rows + three prose elements. Use a takeaway title and one concise setup/qualifier; retain the ordered-pair scope. |
| 5.16 | `courses/privacy/lectures/01-privacy-foundations/w01-problems.html` | S09 p11:217 | Four rows + two prose elements. Put the k=3, epsilon=ln3 setting into the title/retained setup and remove the duplicate check line, or split. |
| 5.17 | `courses/privacy/lectures/01-privacy-foundations/w01-problems.html` | S16 p18:324 | Four rows + two prose elements. Keep the numeric setup and table; transfer the repeated worst-case description to the title/note. |
| 5.18 | `courses/privacy/lectures/01-privacy-foundations/w02-private-mechanisms.html` | S21 p21:452 | Parameter line, four-row table, explanation and highlight. Separate calibration from the95% interpretation; keep scale versus threshold explicit. |
| 5.19 | `courses/privacy/lectures/01-privacy-foundations/w03-privacy-properties.html` | S13 p14:342 | Step label + setting + equation + three table rows. Remove the redundant step label or split factorization from the comparison table. |
| 5.20 | `courses/privacy/lectures/01-privacy-foundations/w03-privacy-properties.html` | S30a p31:697 | Separate the general preimage-count proof from the n=4,m=2 table example. Both are valuable; do not delete the general uniformity argument. |
| 5.21 | `courses/privacy/lectures/01-privacy-foundations/w03-privacy-properties.html` | S35 p38:793 | Formula + three table rows + two explanations. Keep the small-epsilon scope and numerical comparison; move duplicate commentary to the note or split. |
| 5.22 | `courses/privacy/lectures/01-privacy-foundations/w03-problems.html` | S10 p13:278 | Three rows + recall + question + work-time paragraph. Consolidate the attempt instruction without removing the fixed-bit setup or student work time. |
| 5.23 | `courses/privacy/lectures/01-privacy-foundations/w03-problems.html` | S18b p25:430 | Four rows + two explanations. Keep the integer-ceiling requirement; move the redundant approximate500,000 comparison to the note/title. |


### 6. F06 — three displays exceed the three-row math ceiling
- **Type:** design rule (DS §1 Priority2). **Blocking:** yes. **[judgment]** proof presentation.
- **Where/fix:**
  1. `courses/privacy/lectures/01-privacy-foundations/w01-dp-randomized-response.html`, S29c p35:670: four-row report-vector recap. Recast into a labelled chain of at most three rows by combining the already-proved factoring/cancellation step; preserve the final event inequality. Full chain stays in the note.
  2. `courses/privacy/lectures/01-privacy-foundations/w03-privacy-properties.html`, S20 p21:488: four rows including the standalone vertical ellipsis. Use the already-drawn path and an at-most-three-row induction chain, or split the first hops from the general bound. Keep the s≤t step and epsilon≥0.
  3. Same file, S33 p36:769: four-row mixture comparison. Combine the already-established final equality with the preceding aligned expression, or split the closing comparison into another step. Preserve the reverse-world argument.
- **Why:** the rule is a hard display limit, not just a check for physical overflow. No font or line-spacing reduction.

### 7. F07 — keep proof labels and list prose at canonical body typography
- **Type:** design rule (DS §1 Priorities0/2). **Blocking:** yes.
- **Where:**
  - `courses/privacy/lectures/01-privacy-foundations/w01-problems.html`:37, `.w1p-ask li`; S05 p7:155 and S12 p14:256.
  - `courses/privacy/lectures/01-privacy-foundations/w03-problems.html`:33, `.w3p-solve li`; S07a p8:213.
  - `courses/privacy/lectures/01-privacy-foundations/w03-privacy-properties.html`:61–62, `.w3l-tag`; S13–S15 pp14–16 and S27–S33 pp28–36 (e.g. S13 p14:342 and S30a p31:697).
- **Current:** the two list styles reduce prose line-height from the canonical value; W3's standalone proof-stage paragraphs render at20px instead of body size.
- **Fix:** restore canonical prose line-height for the two list styles. Remove redundant proof-stage paragraphs or present them at body size; keep the meaningful step sequence. Resolve pressure through splitting, not smaller type. Re-render the affected pages and neighbours.
- **Scope:** normal added paragraph margins, native table-header/citation sizes and non-crucial diagram sublabels are not being flagged. This is not a request for a blanket typography rewrite.
- **Why:** these are explicit prose overrides, not unavoidable mathematical subscripts or native component labels.

### 8. F08 — two optional wording clarifications
- **Type:** preference. **Blocking:** no. **[judgment]** slides decides.
- `courses/privacy/lectures/01-privacy-foundations/w01-dp-randomized-response.html`, S20 p21:448: “Both endpoints fail” can sound like both fail privacy. Prefer “The endpoints sacrifice utility or privacy.” The body already distinguishes them correctly.
- `courses/privacy/lectures/01-privacy-foundations/w02-problems.html`, S07 p7:181: “Every epsilon>0 works” refers to the counterexample, but can sound like the mechanism works. Prefer “Failure holds for every epsilon>0.”

## Decisions on work-r1 plan issues

- **Sampling coupling:** accept the explicit set/multiset construction and its uniformity proof. It fills the planned classroom step at the existing depth. No revision of omitted HW1Q2 or archived sources is authorized; do not add it as another exercise.
- **Midterm:** accept the exact finite-epsilon comparison and integer ceiling. Reject calling the valid leading approximation or Big-O suppression a missing-factor error: F03/E15 govern. The plan already required “completes rather than contradicts”; no curriculum/argument change or new plan version is needed.
- **Splits:** the extra pages already introduced are acceptable. More pages may be added for F04–F07, with matched notes and unchanged teaching time. Retain student attempts.

## Next handoff

Keep work in this folder and branch. Submit `work-r2.md` with the exact pushed SHA, F01–F07 resolutions, optional F08 decision, changed IDs/neighbours, refreshed outlines/counts and render/check results. Preserve frozen records; append corrections through work-r2. Do not release folder2, open a child PR, or integrate the unapproved folder yet.
