# Review r1 — W9–W11 LLM privacy

- **Reviewed commit:** `8faf6282df4c1deed20dce80b3492ee2e907fd5f` (pushed head independently verified).
- **Baseline:** `a7b70fc195c20f6cabcc264315b3e68dbe169271`.
- **Content/outlines:** `604d2d60908eb99629f2cc653474712711799657`.
- **ID-only commit:** `e9891bf00ae9367fa57561bfbcb05a2b6a4277e5`, verified attribute-only across all twelve HTML files.
- **Verdict: revise. Round 1 of 3.** F01–F12 block; F13–F14 do not.
- **Active specification:** complete `plan-v2.md`; E20–E23 append the corrections and verification record. No change to approved audience, scope, depth or time.

## What matters

1. Correct the meanings of the quantities: changing the repetition count does not change single-draw probability; rank and perplexity are not measured in bits/nats; a positive numerical watermark score is not necessarily a detection; rare high-loss tokens lower the defined membership score.
2. Keep the statistical experiments distinct: mechanism versus null, score-AUC versus threshold operating rates, and fixed-neighbour DP tests versus population-record evaluation. Several main/note qualifications currently overstate the result.
3. Repair the visible missing glyphs and two exhibit-free pages. Passing lint/overflow checks did not catch them.

**Keep:** the generous LLM-background ladder, the separated proof steps, explicit historical-source repairs, original-paper crops with reading keys, and matched-control emphasis. All reported splits are accepted: **54/29/54/27/50/34 = 248 main pages and 248 note articles, 540 minutes**. Do not merge them to recover the plan's target count. The main proof algebra is otherwise in good shape; no blanket type/spacing reset is requested.

## Request coverage

“Done” below means this child's assigned portion, not approval of the incomplete 14-week course.

| Comment | Status at reviewed head | Location / remaining work |
|---|---|---|
| C01 | Done structurally | Six new main/note pairs in folder4; factual/design corrections below remain. |
| C02 | Done for W9–W11 | Independently checked 120+60 minutes per week. W12–W14 held. |
| C03 | Not fully done | Concepts/examples/main proofs present; F01–F10 correct qualifications and explanations. |
| C04 | Done | Actual F26 Q2, HW4 Q2/Q3 selections; original wording/complete solutions in notes. |
| C05 | Done | Historical Gaussian/DP/bounded-loss sessions may revisit prior weeks. |
| C06 | Done | Selected narrow scope; no unrelated catalogue added. |
| C07 | Not fully done | Selected depth retained, but F02/F05/F07–F10 must remove overclaims. No deeper unit requested. |
| C08 | Done for this folder | Memorization, statistical text watermarking and LLM membership with practical context. Later recent-topic weeks held. |
| C09 | Done previously; preserved | Accepted backup archive untouched. |
| C10 | Done | No diffusion details in active folder4. |
| C11 | Done for this checkpoint | Course map accurately distinguishes built/reviewed/planned; not a completed course. |
| C12 | Done structurally | Twelve extra pages from useful splits, no extra teaching time. |
| C13 | Not fully done | Substantial background provided; F02 corrects training/context explanations. |
| C14 | Not fully done | Mostly readable exhibit-led pages; F11–F12 remain. |
| C15 | Done | Conceptual LiRA recall, no standalone calibration unit. |
| C16 | Not fully done | W10 early watermarking and basic questions built; F05–F06 qualify their recap/answers. |
| C17 | Held by scope | W14 remains planned, no release of folder6. |
| C18 | Done | Implements the approved argument and budgets, not a new curriculum. |
| C19 | Done to date | Folder4 only; parent integration and later-folder gates remain held. |
| C20 | Done to date | Child commits pushed and inventoried; folder not yet accepted. |
| C21 | Not triggered | No actual session-limit event reported or detected; no recovery timer. |
| C22 | Done to date | Brief pushed-commit update sent to Albert; no duplicate routine review-round report. |

## Findings

All paths below are repo-relative. Lines/pages refer to the reviewed commit, not the eventual revision. Note page means the matching article's main-slide page. Each numbered finding is self-contained; apply its paired-note correction as well. `[judgment]` marks wording/layout choices for slides to handle directly. Preserve stable IDs; if a correction needs space, split and divide the same minutes.

### F01 — Distinguish single-draw probability from the number of repeats
**Type:** fact. **Blocking:** yes. **Evidence:** E05–E06, E20.

- **Where:** `courses/privacy/lectures/04-llm-privacy/w09-llm-memorization.html`, S45/p48, lines1088–1103; paired `w09-llm-memorization-note.html`, S45/p48, lines636–645.
- **Current:** the five-item diagram includes “m draws”, then says “Change any one item and q must be estimated again.”
- **Fix:** distinguish the model/prefix/target/decoder defining q from m defining the repetition budget. Suggested wording: “Changing the setup may change q; with q fixed, changing m changes 1−(1−q)^m.” The note must distinguish single-draw and repeated-match probabilities too.
- **Why:** the current wording contradicts the repeated-draw derivation that the section has just taught.

### F02 — Training objectives are not per-target guarantees; context does not establish nonmembership
**Type:** fact. **Blocking:** yes. **Evidence:** E02; the fixed-parameter inference convention.

- **Where:** `courses/privacy/lectures/04-llm-privacy/w09-llm-memorization.html`, S13b/p14, lines406–421, and S15/p16, lines439–461; paired `w09-llm-memorization-note.html`, S13b/p14 at202 and S15/p16 at230.
- **Current → fix:**
  1. S13b “Pretraining Lowers Loss on Those Targets” / “Each update … observed targets become more probable” → **“Pretraining Aims to Lower Average Loss”** and a statement of the corpus objective, not a promise that every update improves every observed target. Explain the distinction in the note. `[judgment: title/wording]`
  2. S15 “persists in later answers” → parameter changes **can persist**; this does not say every training record is reproduced.
  3. S15 “present in this prompt only” / “yet it never became a training record” → “available in this inference context” and “Supplying text in the prompt does not by itself update these parameters or establish training membership.” Do not infer that the same text was absent from training. `[judgment: concise diagram wording]`
- **Why:** these are foundational distinctions for the later memorization/membership discussion, not incidental caveats.

### F03 — Repair units, rank interpretation and rounded equalities
**Type:** fact. **Blocking:** yes. **Evidence:** E02–E04, E20.

- **Where:** `courses/privacy/lectures/04-llm-privacy/w09-llm-memorization.html`, S23b/p25 at613, S47/p50 at1123, S49/p52 at1165, S50/p53 at1182; paired `w09-llm-memorization-note.html`, matching articles at344/658/682/694. Also `courses/privacy/lectures/04-llm-privacy/w11-llm-membership.html` S11/p11 at344 and its note at165, where a trailing “nats” qualifier can appear to include PPL.
- **Current → fix:**
  1. S23b `PPL = exp(0.9242) = 16^(1/3)` → `PPL = exp(ln16/3) = 16^(1/3) ≈ 2.5198`. Likewise do not equate rounded .3969 exactly to the geometric mean: put the exact expression first, then approximation.
  2. S47 “r and E in bits” → ordinal rank r, exposure E in bits.
  3. S49 exposure “shows how far the inserted code rose” → “shows where the inserted code ranks among the fixed candidates.” The shown experiment has no before/after rank comparison. Replace ambiguous “high rank” with “near the top of the ranking” if retaining that box. `[judgment: wording]`
  4. S50 “Lsum, Lmean and PPL in nats” → distinguish total log loss (nats), mean per-token log loss (nats/token) and dimensionless PPL. Do the same in the note; likelihood itself is a probability, not a quantity in nats. Clarify W11 S11's scope of “nats” without changing its formula.
- **Why:** these recap errors teach the wrong meaning of the measures despite correct earlier derivations.

### F04 — Preserve the strict Gaussian threshold, or label rate equivalence
**Type:** fact. **Blocking:** yes. **Evidence:** E07, E21.

- **Where:** `courses/privacy/lectures/04-llm-privacy/w09-problems.html`, S11/p12, lines208–220; paired `w09-problems-note.html`, S11/p12, lines159–168.
- **Current:** strict `log Lambda > log tau` “becomes” `ell ≤ c` without qualifying the boundary on that task page; the note's Message repeats it.
- **Fix:** use `ell < c` for pointwise equivalence, or explicitly say `ell ≤ c` is **rate-equivalent under the continuous Gaussian laws**. Preserve the original exam quotation unchanged in the note and identify the clarification. S15/S16 already explain the strict derivation and zero boundary mass correctly; align S11 with them.
- **Why:** equivalent error rates are not identical decisions at the threshold.

### F05 — Separate a modelling caveat from an asserted implication, and the mechanism from its null
**Type:** fact. **Blocking:** yes. **Evidence:** E08–E10, E20–E21.

- **Where:** `courses/privacy/lectures/04-llm-privacy/w10-text-watermarking.html`, S31/p33 at679 and S51/p53 at974; paired `w10-text-watermarking-note.html`, S31/p33 at329 and S51/p53 at509.
- **Current → fix:**
  1. S31 “same list Gs=Gt → Ys and Yt move together” is not implied by list equality alone. Use a qualified caution such as **“Repetition/context dependence can invalidate the iid premise”**; if keeping an example of repeated indicators, specify repeated context **and continuation**, rather than deducing dependence solely from the same list. The note should explicitly say list reuse alone is insufficient. Keep this a basic statistical qualifier, not a new analysis of the watermark construction. `[judgment: diagram wording]`
  2. S51's single implication chain proceeds from boosted generation to mean-zero/unit-variance null moments. Separate the mechanism, the statistic, and **under a different, unwatermarked iid toy null: E[z]=0, Var(z)=1**. Do not visually imply the promoted text has those null moments. One closing recap remains enough. `[judgment: exhibit arrangement]`
- **Why:** the current explanatory arrows claim more than the assumptions establish. No new theory, cryptographic detail or robustness/removal content is requested.

### F06 — A positive detection needs a threshold; numerical answers need their numerical premises
**Type:** fact. **Blocking:** yes. **Evidence:** E09–E11, E20. **Planner correction included.**

- **Where:** `courses/privacy/lectures/04-llm-privacy/w10-text-watermarking.html`, S40/p42 at813 and S43/p45 at867; paired `w10-text-watermarking-note.html`, S40/p42 at410 and S43/p45 at437; propagate the S40 terminology to the leaf's worked-question description.
- **Fix S40:** “positive score” → **“positive detection at a prespecified threshold”** when describing origin evidence. The answer remains “No, it does not certify truth.” State the detector assumptions, rather than treating any z>0 as detection. This wording originated in plan-v1; plan-v2 corrects it.
- **Fix S43:** its rows currently say each answer follows from that row's assumptions, but omit the inputs. Supply **g=.5,b=3** for qG=.75; **C65** as well as n100/gamma.5 and the toy null for z3/tail .00176; **q.75,gamma.5** and the separate iid alternative for E[z]=.5sqrt(n). Alternatively show the corresponding general formulas. `[judgment: layout/choice of general versus numerical recap]`
- **Why:** these are the basic questions Albert specifically wants to ask. General fixed p/G/eta, or unspecified fixed q, do not determine the displayed numerical answers. Keep the table-equivalent budget; split if needed.

### F07 — Keep DP's quantified guarantee inside the correct experiment
**Type:** fact. **Blocking:** yes. **Evidence:** E12, E16, E20–E21.

1. **Where:** `courses/privacy/lectures/04-llm-privacy/w09-problems-note.html`, S24/p27, lines332–340; paired `w09-problems.html` S24/p27 at423. Replace “a privacy guarantee must cover every attack, as the differential-privacy ROC ceiling does” with the scoped statement: DP constrains all binary tests of releases for each fixed neighbouring pair; failure of this Gaussian test does not establish that guarantee. On main, prefer “does not establish privacy” to the ambiguous “proves no privacy.” `[judgment: main wording]`
2. **Where:** `courses/privacy/lectures/04-llm-privacy/w10-text-watermarking.html`, S49/p51 at946, and `w10-text-watermarking-note.html` at491. The table defines general differential privacy as acting on training and giving a “bound per training record.” Label this column **record-level DP training**, with the chosen adjacency/released-model scope; do not redefine all DP as a training-only property.
3. **Where:** `courses/privacy/lectures/04-llm-privacy/w11-llm-membership.html`, S44/p44 at1101, and `w11-llm-membership-note.html` at563. Make x/y in the DP ceiling explicitly the probabilities for a **fixed neighbouring release pair**, not automatically the preceding Duan record-population benchmark rates. “A weak attack bounds nothing” → **“A weak attack gives no upper-bound privacy certificate.”** A successful valid test can provide lower-bound evidence within its declared experiment; do not imply arbitrary benchmark rates directly refute a fixed-neighbour DP claim. `[judgment: concise wording]`
4. **Where:** `courses/privacy/lectures/04-llm-privacy/w11-problems.html`, S29b/p33 at540, paired `w11-problems-note.html` at324 and S03/p3 at59. “Neither statement transfers” / “nothing proved here transfers” → **“Do not transfer either bound without matching the games and assumptions.”** No bridge theorem is requested.

**Why:** a universal guarantee over its declared neighbouring-dataset game is neither a guarantee about every unrelated experiment nor a theorem that connections between games are impossible.

### F08 — Correct score direction and the LiRA recall's unsupported guarantee
**Type:** fact. **Blocking:** yes. **Evidence:** E13–E15, E21.

- **Where:** `courses/privacy/lectures/04-llm-privacy/w11-llm-membership.html`, S48/p48, lines1180–1192; paired `w11-llm-membership-note.html`, S48/p48 at611; and note S19/p19, lines261–269 (main S19 is already appropriately limited).
- **Current → fix:**
  1. S48 “Rare language or a shifted OUT set can raise the score too” → a direction-consistent example: **“Easy, predictable nonmembers can score highly.”** Explain in the note that low-probability tokens lower the defined S/SK, while changing OUT composition may increase apparent separation. Changing the OUT set does not itself change a fixed record's score. `[judgment: concise main wording]`
  2. Note S19 “difficulty … shifts both curves together, so the comparison isolates the training event” → **holding the record fixed accounts for its record-specific baseline under the matched IN/OUT setup; it does not guarantee an equal translation of both laws or remove all confounds.** Keep the conceptual two-minute recall, not a new proof/method.
- **Why:** the present wording reverses the score convention and turns a useful comparison design into an unproved identification guarantee.

### F09 — Separate AUC-based score selection from threshold selection; state iid trials
**Type:** fact. **Blocking:** yes. **Evidence:** E15, E21.

- **Where:** `courses/privacy/lectures/04-llm-privacy/w11-llm-membership.html`, S42/p42 at1068 and S43/p43 at1084; paired `w11-llm-membership-note.html`, articles at539/551.
- **Fix S42:** replace “Choosing kappa or t by test-set AUC” with distinct operations: selecting a score/kappa using test AUC, or selecting t using test operating rates, both reuse the final test set. For a fixed scoring rule, moving the operating threshold does not change its full-score ROC AUC. Keep the fit-if-needed/select/evaluate diagram and no extra calibration unit.
- **Fix S43:** attach **“fixed test; 1000 iid OUT records with common FPR .001”** to the zero-error probability (1−.001)^1000. Mirror it in the note. The conclusion about observed versus population FPR stays.
- **Why:** the selection warning currently names the wrong statistic for t, and the binomial calculation requires independence that a generic matched text collection does not automatically supply.

### F10 — Epsilon zero is not always pure chance and does not eliminate maximizers
**Type:** fact. **Blocking:** yes. **Evidence:** E12, E19, E21.

- **Where:** `courses/privacy/lectures/04-llm-privacy/w10-problems-note.html`, S16/p16, lines262–270, and S20/p20, lines312–320. Main S20 at `w10-problems.html:322` is already correct.
- **Current → fix:**
  1. Dividing by a−1 “does not cover pure-chance mechanisms” → **“does not cover the epsilon=0 case, including delta>0.”** With delta>0, epsilon0 need not force chance performance.
  2. “There is no unique intersection and no optimizer to point to” → **“There is no uniquely distinguished intersection corner; the coincident ceiling yields J≤delta.”** If describing feasible-region optimizers in the note, y=x+delta for 0≤x≤1−delta achieves the ceiling gap. This is not a claim about realizability by every fixed mechanism.
- **Why:** nonuniqueness of the geometric construction is not nonexistence of a maximum. Do not undo the correct additive proof or the source repair.

### F11 — Missing glyphs obscure the loops and record boundaries
**Type:** design rule. **Blocking:** yes. **Authority:** DS§1 priorities0/2, DS§8 rendered readability; C14.

- **Where:** `courses/privacy/lectures/04-llm-privacy/w09-llm-memorization.html`: S06/p6 line228; S12/p12 line370; S13b/p14 line415; S14/p15 line431; S27/p29 line692; S38/p40 line941. Matched note articles start at101/177/202/216/391/533 in `w09-llm-memorization-note.html`.
- **Observed:** full-size Chromium renders show missing-character boxes for the circular arrows and angle brackets around end/XY. The stop/template/loop semantics are therefore not reliably visible. This is not a KaTeX error and lint passes.
- **Fix:** use supported, clearly visible loop and boundary notation or a native diagram treatment. `[judgment: representation]` Preserve the meaning and canonical type; do not change reference/ or shrink text. Recheck all six affected pages and neighbours, and any corresponding note notation that is changed. Check PDF rendering as well.
- **Why:** these marks carry the instructional distinction between an iteration and a stopping/scoring boundary.

### F12 — Add the missing visual anchors; qualify the negative-detection example
**Type:** design rule (plus stated-assumption correction). **Blocking:** yes. **Authority:** DS§1 style1/9 and §8; E10–E11; C14. `[judgment: exhibit choices]`

1. **Where:** `courses/privacy/lectures/04-llm-privacy/w09-llm-memorization.html`, S48/p51 at1151, paired note at670. Four bare checklist lines are the whole body exhibit. Turn the existing experiment fields into one compact audit diagram/table: setup, scored record, candidate convention, sampling budget. Preserve their content and the reporting takeaway, no new fields/unit required.
2. **Where:** `courses/privacy/lectures/04-llm-privacy/w10-text-watermarking.html`, S41/p43 at831, paired note at419. The builder correctly flagged the absence of an exhibit. Use one detector-outcome/limits diagram instead of the three bare bullets. Keep the explicit **No** answer. “Short text: small n, small expected z” needs the **preceding fixed-q iid alternative** qualifier; “a strict threshold … misses some” should be **“can miss”**, not an unconditional guarantee for every detector/distribution. No removal/robustness or construction analysis is requested.

**Why:** each content slide needs an exhibit, and the compact limits explanation must not turn the illustrative expected-signal trend into a universal claim.

### F13 — Narrow the check-coverage claims
**Type:** fact. **Blocking:** no; please take or explain. **Evidence:** E23.

- **Where:** `courses/privacy/lectures/04-llm-privacy/OUTLINE.md`, check-coverage paragraphs at lines36–50; `checks/check-w09-llm-memorization.py`, docstring lines1–13; frozen `log/2026-12-24-privacy-w09-w11/work-r1.md`, “Checks / Script coverage.” No slide ID/page: documentation-only.
- **Current:** leaf/work report say inline SVG coordinates are re-parsed and checked against deck formulas for every pair. The W9 lecture script explicitly says it generates/prints coordinates and **does not compare them with deck SVG**.
- **Fix:** narrow the leaf's W9 claim to the checks actually implemented, and supersede the blanket statement in **work-r2**. Alternatively add actual comparison assertions if desired; do not claim them before they exist. Do not edit frozen work-r1. `[judgment: narrow documentation versus strengthen checker]`
- **Why:** regeneration, algebra checks, visual inspection and HTML-coordinate assertions are different kinds of evidence.

### F14 — Small factual/wording/source cleanup
**Type:** fact / preference as labelled. **Blocking:** no; please disposition these together.

1. **Fact:** `courses/privacy/lectures/04-llm-privacy/w11-llm-membership.html`, S35/p35, line895: remove the stray literal **“1 FAILED”** inside the SVG. It is a source artifact, not visible explanatory content.
2. **Fact:** `courses/privacy/lectures/04-llm-privacy/w11-llm-membership.html` S36/p36 at919 and `courses/privacy/lectures/04-llm-privacy/w11-llm-membership-note.html` S36/p36 at467: “truncated to 200 words” → **“truncated to at most 200 words”**; source setup locator should include Duan PDFpp3–4, not onlyp3.
3. **Preference [judgment]:** `courses/privacy/lectures/04-llm-privacy/w09-problems-note.html` S26/p29 at352: “Gaussian fit fails in the tails” / “variances usually differ” → **“can miss the tails” / “may differ”** unless supplying an empirical source for the universal/frequency wording.
4. **Fact [judgment: wording]:** `courses/privacy/lectures/04-llm-privacy/w09-llm-memorization-note.html` S05/p5 at87: avoid the universal “never sees characters or words” (tokenizers can have character/word units); say **“the model consumes token IDs rather than the displayed raw text.”**
5. **Design preference [judgment]:** `courses/privacy/lectures/04-llm-privacy/w11-llm-membership.html` S15/p15 at440: spell out **negative log-likelihood (NLL)** at its first on-main use of NLL; the equation already supplies the meaning, so no extra slide is needed.

## Decisions on work-r1 plan issues and deviations

1. **HW4 complement correction accepted.** The original solution has both the wrong inequality direction and delta sign in its rewritten ceiling. E12 already supplied the complete correct expression; this is not a newly enlarged repair. Preserve the original quotation and visible correction. The division-free proof is the right implementation. F10 only fixes the note's interpretation of epsilon0.
2. **Defective original “tries to distinguish” phrase:** keeping it verbatim with a note that the object is missing is accepted. The active problem already names the fixed pair; no exam-source edit.
3. **x notation:** accepted as context-separated candidate-token versus FPR notation; do not globally rename three decks.
4. **Min-K count:** max(1,ceil(kappa T)) is redundant under stated kappa/T premises, but harmless as a declared classroom convention. Accepted; no change required.
5. **Layout/split deviations:** all reported splits, shortened W9 figure title, code-order tie convention, W9 S49 layout repair, W10 S29 approximation diagram and separate disclosed SynthID crops accepted. W10 S41's absent exhibit is not accepted (F12).
6. **Additional algebra/illustrations:** eta→0, the qG=2/11 example, the signed-advantage flip remark, crossing CDF and finite-member staircase are bounded, labelled illustrations of the existing material. Accepted. No new time/theory unit. E22 records the checks.
7. **Flagged source limits:** keep the Hayes decoding/band/curve-summary limitations disclosed; do not invent those details. Exact-law Neyman–Pearson interpretation reuses the accepted W8 result. SynthID qualitative configuration prose is supported by the planned primary source. Kairouz–Oh–Viswanath remains an attribution quoted from HW4, not a newly verified citation. Independent post-release test coins are an appropriate declared model for the HW4 test. The clipping remark is already conditional on positive tail mass and is correct; the compact-triangle integration justification is valid.
8. **Duan additions:** the same-study Table3 context and note-only overlap means are supported; the selected cells and .690 explanatory comparator are correct. No second reference-score method was added. The Gaussian AUC illustration is correctly labelled theoretical rather than empirical.
9. **Plan correction:** plan-v2 owns the positive-score/positive-detection repair and clarifies recap premises/models, single-draw probability, units, DP-training label and test-selection language. Scope/time stay frozen; these changes do not need a new curriculum approval.

## Independent verification and limits

- Full read of all248 main pages and all248 paired note articles; all main pages rendered and visually inspected. All four local source-figure assets inspected directly; representative narrow note screenshots from every pair inspected. Primary paper/source checks are recorded in E20–E23.
- Six folder check scripts: ALL PASS. Twelve HTML lints: ok. Main/note IDs, order, counts, per-row split minutes, section subtotals and 120/60 totals agree. Six PDFs have54/29/54/27/50/34 pages.
- Browser checks: no slide overflow/footer collision or KaTeX errors; no note article/display-math horizontal overflow at415/1280 (430 also checked). These checks did **not** detect F11's missing glyphs. Table-equivalent grids included in element-budget review; no over-budget page found. No canonical prose-font or rhythm-compression finding.
- Four scoped OUTLINE files, checked on a complete exact-commit archive:0 stale/missing pointers;2 old ambiguous-basename warnings in the course outline. Manual status/count review agrees:887 main pages built,1980min on the child tree; only639 main pages/1440min remain integrated on the parent. Ancestor status repairs were authorized.
- Diff scope is within the child allowlist. Accepted folders1–3, archive/exam/reference/shared scripts, parent records and F09 are unchanged. No parent integration, PR or merge is approved by this review.

## Round-2 handoff

Implement F01–F12; disposition F13–F14. Copy complete plan-v2/review-r1 unchanged and refresh this child's living records at the push. Keep all prior frozen records unchanged. Return work-r2 with finding-by-finding disposition, exact pushed SHA, every new commit's purpose, updated ID/page mapping, counts/minutes, checks and changed/neighbour render coverage. Report any required argument/scope/time change before making it. No child PR, parent integration, later-folder release or F09 change.
