# Lecture 03 — bounded round-1 amendment, version 3

## Status, inheritance and changes
**Complete correction work order.** Execute only after slides-review announces this exact file. The living job header records the release state. `plan-v1.md`, `plan-v2.md` and `work-r1.md` remain frozen.

- Job/branch: `2026-12-27-trustworthy-ai-lec03-membership`.
- Frozen original baseline: `f781750171f2b76f57b30e35db03f61e558236ec`.
- Revision starting point: reviewed `aa9537401736860ea358c23f4038d91a5444f6b3` (content `f77a913346809aad39bec7be6b091571fdb2ac25`; tech ID-only `344cbd47fb3d3dc7ca57152fff41e5d721c94126`). Do not repeat the ID-only operation.
- Governing documents: Albert's C01–C23; current DESIGN_SYSTEM; parent `plan-v8.md`; frozen `plan-v2.md`; `review-r1.md`; evidence E01–E27. Sources and requests govern over a mistaken plan instruction.
- **Unchanged:** approved argument, mixed-background audience, 57-main target, 15 optional-tech target, 80.0 core minutes, all original-ID/retirement maps, six package boundaries, source/value choices, L03/L04/L05 boundaries, motivation-first opening and single brief ending. Every unamended per-ID specification, evidence requirement, migration destination and acceptance condition in v2 remains in force.
- **Amended:** F01 essential-key/primary-label readability; F02–F06 factual wording and source interpretation; accepted count grid/equation exhibits; explicit provenance-file authorization; F08 shared-surface handoff correction. F07 Gaussian regression enhancement is preferred but nonblocking. These corrections do not reopen the approved argument or need another outline approval.

No source survey, extra case, new demo, operational attack, private record, legal conclusion, new proof sequence or new mandatory activity is authorized. No change to archived originals.

## Ownership and permitted surfaces
The three teaching files remain `courses/trustworthy-ai/lec03-mia.html`, `courses/trustworthy-ai/lec03-mia-note.html` and `courses/trustworthy-ai/lec03tech.html`. Existing v2 authorization for the named L03 assets and `courses/trustworthy-ai/checks/check-lec03-membership.py` continues. Explicitly add **`courses/trustworthy-ai/figs/lec03-membership/SOURCES.md`** as a permitted lecture-local provenance file; keep it limited to the delivered source/version/crop/redraw information. This accepts the useful scoped addition already reviewed; it is not permission to add unrelated assets or scripts.

Only this child's log may be copied/refreshed. No parent/sibling record copies, shared `OUTLINE.md`, shared scripts, `reference/`, backup, other lecture or unrelated edits. One lecture worker may execute the packages serially. No child integration, PR, merge, rebase/squash, force push, main push or branch deletion.

## Required readability correction — F01
**MUST:** essential reading-key prose and headings use canonical typography, without shrink-to-fit or compressed prose rhythm. Primary custom-diagram labels satisfy DESIGN_SYSTEM §8 at actual presentation size; a label's source-unit size alone is not proof. Data identities, argument-bearing values, axis meanings, box bodies and complete explanatory sentences are primary content. Genuine numeric ticks, source tags, eyebrow labels and non-crucial annotations may use the permitted secondary treatment. Do not mechanically enlarge every secondary label.

**MUST:** preserve each exhibit's scientific meaning, complete source crop, local colors, attribution and declared numerical inputs. Reflow or shorten redundant wording; if necessary split a meaningful step and report stable lettered IDs, matching notes and redistributed time. No smaller prose/diagram labels, compressed vertical rhythm, reduced source readability or added content to force a fit. Typography changes do not license different empirical values or illustrative distributions. Update the existing deterministic generator/validator where generated markup changes.

**PREFER [judgment]:** retain the current sparse figure-first composition and the number of frames when comfortably possible. **SLIDES DECIDES:** component arrangement, wording compression that preserves meaning, and necessary readable splits. No CSS, pixel geometry or font-size implementation is prescribed by this plan.

The following per-ID table identifies the confirmed primary-label cases. Point/title, exhibit and timing are required; only the indicated reading layer changes. For these typography-only rows, main explanatory content, paired Message/Explanation/Details, technical migration and evidence remain as v2. No new technical material is added. This explicit inheritance is part of each row's acceptance contract.

| ID / current page | Required title and point | Exhibit / exact inputs retained | Reading-layer correction | Evidence | Time / package |
|---|---|---|---|---|---|
| S20 / 11 | Restrictions Were Later Reassessed — the dated access response changed with exceptions | Existing two-event NIH timeline; 28 Aug 2008 and 1 Nov 2018, not wholesale removal/opening | Event/body labels in the timeline | E02,E03 | 1.5 / P1 |
| S23 / 13 | Fit Can Leave Statistical Traces — training can change predictions without identifying membership | Existing training/held-out conceptual diagram; no measured gap | Full “model carries no label” explanation | E04,E05 | 1.5 / P2 |
| S25a / 15 | Member Scores Can Shift — illustrative score distributions are not posterior probabilities | G01, exact E19 bins/probabilities, both groups sum to one | Both axis meanings, including score direction | E04,E19 | 1.5 / P2 |
| S25b / 16 | The Distributions Still Overlap — either group can have the same score | G02, same E19 distribution | Both axis meanings | E04,E06,E19 | 1.5 / P2 |
| S11 / 17 | A Threshold Creates a Flag — a chosen rule converts score to flag | G03; E19 threshold 4, flagged side ≥4 | Both axis meanings | E06,E19 | 1.5 / P2 |
| S36 / 21 | Compare Like With Like — compare the same record under appropriate references | R01, complete Carlini Figure 3 bottom-right panel; source colors/axes unchanged | External reading key at canonical prose/heading treatment | E06,E17,E25 | 1 / P2 |
| S42b / 27 | ROC Shows Operating Choices — x is FPR, y is TPR | G05, all six E19 operating points and chance diagonal | Axis meanings; preserve allowed numeric ticks | E06,E19 | 1.5 / P3 |
| S43 / 28 | AUC Averages Across Thresholds — a ranking summary is not a chosen operating point | G06, same exact ROC/area | Axis meanings and “Area under the curve” label | E06,E19 | 1.5 / P3 |
| S45 / 29 | Inspect the Low-False-Alarm Corner — inspect catch at a stated false-alarm rate | G07, same curve restricted to FPR 0–10% | Axis meanings | E06,E08,E19 | 1.5 / P3 |
| S47 / 40 | Strong References, Controlled Models — setup precedes the Hayes result | Existing study-setup diagram, not empirical bars | Full explanation that researchers know membership in this controlled setup | E10,E25 | 1.5 / P4 |
| S59a / 41 | Above Chance, Not Certainty — the selected AUCs do not settle each record | G15; 10M→.592, 85M→.699, 302M→.689, 489M→.547, 604M→.654, 1018M→.553; common 0–1 axis, .5 reference | Primary model identities, displayed values, axis meanings and random-ranking key | E10,E23,E25 | 1.5 / P4 |
| S59b / 42 | Individual Decisions Can Change — repeated-training instability differs from error rate | R03, complete Hayes Figure 5(b), no invented sequence | External reading key; factual note amendment below also applies | E10,E17,E25,E27 | 1.5 / P4 |
| S61a / 43 | A Score Is Not a Receipt — a score lacks its counterfactual history | Existing evidence-gap diagram | Full “Without the comparison…” explanation | E11 | 1.5 / P4 |
| S72c / 47 | Same Reported ε, Different Measured Risk — reported ε alone is not matched full guarantees | G14; Bookcorpus2 Train .90, Bookcorpus2 Val .89, SAMSum .62; Pythia 1B/prefix tuning/RMIA shadow, ε=8; common 0–1 axis, .5 reference | Primary dataset identities, displayed values, AUC axis meaning and random-ranking key | E12,E18 | 1.5 / P4 |
| S49a / 51 | DP Limits Additional Evidence — the guarantee concerns a declared neighboring change | Existing neighboring-world conceptual diagram | Output-chances box body | E13 | 1.5 / P5 |
| S51 / 54 | Tests Can Reveal a Failure — matched scope and uncertainty are needed | Existing controlled-test → compare → investigate diagram | Three step bodies and full final investigation explanation | E14,E21 | 2 / P5 |
| tech S08 / 5 | One Record, Two References — reference quality matters | Same complete R01 crop as main S36 | External reading key; main S31/S36 Details unchanged | E06,E17,E25 | 0 core / P6 |
| tech S12 / 8 | Equal-Variance Toy Check — the density ratio is model-relative evidence | Existing E20 worked calculation and correctly drawn illustrative curves | Primary IN/OUT mean and likelihood-comparison labels; optional regression enhancement below | E20 | 0 core / P6 |

**Per-row acceptance:** essential content is readable at final size, no collisions/overflows, no new unsupported claim, source/numeric invariants preserved, and paired notes remain accurate. Use the review's exact path/line anchors to locate the text. Inspect other primary labels affected by shared helpers/generation changes; secondary-label exceptions remain genuine exceptions, not a way to relabel essential content.

## Required factual amendments — per-ID work order

### S56 / p36 · 1 minute · P4 — Define the Training Question (F02)
- **MUST point:** training-stage inclusion and use-time retrieval are different questions; retrieval is not evidence that a document was absent from training.
- **MUST main:** replace “Retrieved documents are looked up during use, not trained on” with **“Retrieval alone does not establish training membership.”**
- **Exhibit:** retain the existing pretraining/adaptation/use-stage diagram and the retrieval distinction. No new RAG case or operational detail. Ensure any explanatory key/alt text does not imply disjoint document sets.
- **Note:** retain all three layers. Explanation says **“Lookup is a use-time operation; a retrieved document may or may not also have appeared in training.”** Keep the training event and unit explicit. Other existing factual scope unchanged.
- **Tech:** no change. **Evidence:** E04/E12/E18 definitions and stage scope; this is a logical qualification, not a new empirical claim.
- **PREFER / component [judgment]:** retain the existing flow. **SLIDES DECIDES:** concise reflow.
- **Acceptance:** neither slide nor note equates “retrieved” with “never trained on”; no new teaching time.

### S59b / p42 · 1.5 minutes · P4 — Individual Decisions Can Change (F06, plus F01)
- **MUST point/main:** retain the separate repeated-training diagnostic and fallible individual decision point; the result is instability, not a general error rate.
- **Exhibit:** retain exact R03 Hayes Figure 5(b) and all its annotations. Do not manufacture an ordered target-decision sequence. The broad main key “decisions vary across retrainings; not an error rate” remains accurate; F01 governs its readability.
- **Note Message:** **“In this repeated-training diagnostic, two retrained targets often disagreed about the same member; this is instability, not a general error rate.”**
- **Note Explanation/Details:** define `flip` as the pairwise probability of disagreement between retrained target replicas for the same record under the source's calibration protocol. About .5 means roughly balanced IN/OUT decisions, not a fraction of consecutive decisions changing. Include **“Each target's threshold was calibrated on nonmembers at the stated FPR.”** This describes the controlled setup, not a training/testing recipe. Details may give the finite-replica estimate `2 B0 B1 / [B(B−1)]`, defining both decision counts and total B; it is not required on main. Keep the existing sample-count discrepancy/omission and Figure 2/Figure 5 setup distinction.
- **Tech:** no new technical slide. **Evidence:** E10/E17/E25/E27; exact source §5.1 Equation (1), Figure 5(b), Appendix E.2.5 and E.2.2.
- **PREFER / component [judgment]:** preserve figure-first. **SLIDES DECIDES:** shorten explanation without changing the statistic.
- **Acceptance:** no sequential-flip/error-rate interpretation; fixed calibration procedure is not falsely presented as one numerical threshold shared by all targets. Work-r2 corrects work-r1's unsupported-calibration claim; frozen work-r1 is not edited.

### S72b / p46 · 1.5 minutes · P4 — Compare Data Relationships First (F03)
- **MUST point/main:** retain the three selected data relationships before their numerical comparison.
- **Exhibit:** unchanged original overlap / same-source-held-out / different-source diagram, with selected dataset names and no measured bars.
- **Note:** change Message's **“the study's three adaptation datasets”** to **“the three selected adaptation datasets.”** Preserve layered setup and source link; do not imply the full paper used only three datasets.
- **Tech:** no change. **Evidence:** E12/E18/E26.
- **PREFER / component [judgment]:** retain diagram. **SLIDES DECIDES:** note wording around the required phrase.
- **Acceptance:** the slide/note describe selection for this lecture rather than the full scope of the paper; no extra dataset added.

### S72d / p48 · 1 minute · P4 — Measured Settings, Not Every LLM (F03)
- **MUST point/main:** the selected comparison is narrow, so it cannot support universal claims or prove a DP failure.
- **Exhibit:** retain the comparison-versus-unshown-setting contrast, but change **“MEASURED IN THIS STUDY” → “SHOWN IN THIS COMPARISON”** and **“NOT MEASURED” → “NOT SHOWN HERE.”** Keep the selected Pythia 1B/three-dataset/prefix-tuning/one-attack branch; do not add new results or change the preceding AUCs. Alt text must describe the selected comparison rather than the full study.
- **Note:** Explanation explicitly identifies what is selected for this lecture. Other models and pretraining experiments are absent from this selected comparison, not absent from the paper. Details may briefly locate the broader paper at §4.1/Appendix C.1 and §4.5, without teaching those experiments.
- **Tech:** no change. **Evidence:** E12/E18/E26.
- **PREFER / component [judgment]:** retain sparse two-part contrast. **SLIDES DECIDES:** reflow at primary-label readability.
- **Acceptance:** no statement that Marek did not measure other models or pretraining leakage. The visible “not proof DP failed” and matched-guarantee qualification remain.

### S64 / p50 · 1.5 minutes · P5 — Reduce Exposure, Then Test (F05)
- **MUST point/main:** controls reduce exposure but are not universal guarantees; existing main slide stays.
- **Exhibit:** unchanged conceptual control diagram; no new measured efficacy claims.
- **Note:** replace **“records never collected cannot be inferred”** with **“Records never used do not contribute a direct training trace; that does not prevent inference from related data or false membership flags.”** Keep practical minimization advice and layered notes. No added privacy theorem.
- **Tech:** no change. **Evidence:** E04/E05/E13/E16 and the lecture's established inference/provenance distinction.
- **PREFER / component [judgment]:** no visual change. **SLIDES DECIDES:** brief connective wording in the note.
- **Acceptance:** minimization is not described as immunity to all inference; unchanged main controls remain framed as controls, not guarantees.

### S50 / p53 · 1 minute · P5 — A Bound Is Not a Forecast (F04)
- **MUST point:** DP bounds catch rate **at a stated false-positive rate** for the declared neighboring experiment; that ceiling is not a forecast.
- **MUST main:** replace “A DP bound says how much an attack could catch, at most” with **“At a stated false-positive rate, DP bounds the catch rate.”**
- **Exhibit:** retain qualitative bound-versus-test schematic with no fabricated measurement. The dashed bound, measured/illustrative distinction, key and alt text all refer to that same fixed FPR and protected-unit/release scope. Do not add numerical empirical bars.
- **Note:** keep the already-correct Message's “given false-alarm rate.” Replace **“The tall bar is what the bound allows” → “The dashed line is what the bound allows.”** Details retain the conditional inequality and why a low observed rate does not establish the tightest guarantee.
- **Tech:** existing S18 retains `TPR ≤ exp(ε) FPR + δ` with declared experiment; no new formula slide. **Evidence:** E13/E21.
- **PREFER / component [judgment]:** retain schematic. **SLIDES DECIDES:** concise label arrangement.
- **Acceptance:** the fixed-FPR condition is visible on main, not rescued only by notes; no useful unconditional catch ceiling is claimed.

## Accepted implementation choices — no reversal required
1. **S41a / p24 / 1.5 minutes / P3:** accept the concrete **80 of 100 actual members** count grid in “How Many Members Were Caught?” It is consistent with the fixed illustrative TPR .80 and the subsequent pool. Exhibit/counts stay; note/tech denominator explanation and E07/E19/E20 stay. This supersedes only v2's preference for a count-free first denominator display. S41b's 1/100 nonmember grid remains consistent. No new data or count recalculation.
2. **P6 mathematical exhibits:** DESIGN_SYSTEM §1 rule 1 and §8 allow a worked-math/equation block as the exhibit. All retained tech equations may satisfy that requirement without a decorative diagram. Keep their intuition, assumptions, symbol definitions and current 15-frame scope. Do not add a graphic merely because work-r1 raised this question.
3. **SOURCES.md:** accepted and explicitly permitted above. The crop-only source handling and exact source versions remain required.
4. **S70 main ending / tech S20 ending:** unchanged single brief summaries. Do not append a checklist, duplicate recap, new reading map or next-lecture contents wall.

## Optional reproducibility enhancement — F07, tech S12 / p8 / P6
**PREFER [judgment], nonblocking:** extend the existing L03 checker to regenerate/compare the two actual Gaussian curve paths and key markers already displayed in tech S12. Independent review verified the current curves; no numerical content correction is required.

- Required model if retained: illustrative `μ_OUT=2`, `μ_IN=6`, common `σ=1.5`, observation `z=5`. `log Λ=16/9`, `Λ≈5.92`; equal-density boundary `z=4`. This is not a posterior and does not generalize monotonicity to unequal variances.
- Existing display mapping to reproduce: `X=156+96z`, `Y=140−105 exp(−(z−μ)^2/(2·1.5^2))`; samples `z=-1…9` in steps .05, 201 points per curve; delivered coordinates rounded to one decimal. This is a recorded verification map, **not a required visual layout**. If reflow changes the map, document the new map and verify the same exact function/invariants instead.
- Existing marker checks: intersection `z=4`; observation `z=5`; observation values map to X=636, IN Y≈55.9, OUT Y≈125.8 under the existing map. Peaks correspond to their two means. Curve/source labels and numerical comparison remain readable after F01.
- Only authorized checker path: `courses/trustworthy-ai/checks/check-lec03-membership.py`. No new shared helper or asset. Update nearby descriptive comments/provenance if helpful; preserve E20 conditions and main S37 Details.
- **SLIDES DECIDES:** implement this nonblocking enhancement now or report it deferred. The work report must not claim the committed checker verifies actual tech paths if it still verifies only arithmetic.

## Shared-surface handoff correction — F08
No OUTLINE edit is authorized. In **work-r2's** complete replacement handoff, change the inaccurate proposed retirement statement to:

> Homer power derivation, standalone logit/offline recipe and full AUC proof retired; Gaussian likelihood ratio retained.

Tech S11/p7 still contains the Gaussian log-likelihood ratio. Keep that retained scope visible in the supplement summary. Preserve parent plan-v8's complete root/leaf replacement schema, counts, section IDs, actual final stable-ID/page/line anchors and affected current rows. If a readability split changes pages, refresh the whole L03 handoff rather than only the changed row. Root applies it after approval. Do not alter the frozen work-r1 report to hide the original discrepancy.

## Bounded coverage delta
V2's full C01–C23 coverage table and complete 70-main/20-tech original migration tables remain authoritative for unchanged content. The following explicit delta supplements them; “baseline” here is the exact reviewed round-1 revision base above, not a moving branch.

| Request / finding | Reviewed-base page/title anchor | Final IDs | Package | Disposition / acceptance |
|---|---|---|---|---|
| C03,C17 / F01 | Main p11,13,15–17,21,27–29,40–43,47,51,54 and tech p5,8; exact titles in per-ID table | S20,S23,S25a,S25b,S11,S36,S42b,S43,S45,S47,S59a,S59b,S61a,S72c,S49a,S51; tech S08,S12 | P1–P6 | Restore essential/primary readability, not compact by shrinking; preserve inputs |
| C01,C07,C08 / F02 | Main p36 Define the Training Question; paired note | S56 | P4 | Retrieval alone does not establish either inclusion or absence |
| C01,C05,C07,C08 / F03 | p46 Compare Data Relationships First; p48 Measured Settings, Not Every LLM | S72b,S72d | P4 | Selected comparison, not whole-paper scope; E26 |
| C01,C07,C08 / F04 | p53 A Bound Is Not a Forecast | S50 | P5 | Fixed-FPR and declared experiment visible; correct dashed-line note |
| C01,C07,C08 / F05 | p50 Reduce Exposure, Then Test, paired note | S64 | P5 | No immunity-to-inference claim |
| C01,C05,C07,C08 / F06 | p42 Individual Decisions Can Change, paired note | S59b | P4 | Pairwise statistic and source-supported per-target calibration; E27 |
| C03,C17 / accepted choice | p24 How Many Members Were Caught? | S41a | P3 | Keep coherent 80/100 count grid |
| C02,C03 / accepted choice | Tech p3–4,6–15, retained formal companion | S06,S07,S09,S11,S12,S14,S15,S16,S21,S18,S19,S20 | P6 | Equation/worked-math exhibits accepted; no decorative expansion |
| C07 / F07 | Tech p8 Equal-Variance Toy Check | tech S12; main S37 Details unchanged | P6 | Optional actual-path reproducibility enhancement, report honestly |
| C01,C09 / F08 | work-r1 proposed supplement OUTLINE row; tech p7 Comparing Two Gaussian Fits | tech S11 | P6 / handoff | Correct retained-vs-retired wording before parent integration |
| C04,C12,C13,C14 | Entire core, especially title/motivation and p57 closing | All final main IDs; S01,S05,S70 especially | All | 80.0 minutes, motivation first, one brief ending unchanged |
| C16,C21,C22,C23 | Scope/record boundary | All | All | Archive and sibling/shared files untouched; approved outline preserved; no limit observed |
| Other request rows | As frozen v2 coverage table | As frozen v2 | As frozen v2 | No scope change or new approval inferred |

## Revision delivery and acceptance
**MUST before work-r2:**
1. Resolve F01–F06 and give each its disposition. F07 is nonblocking and may be deferred explicitly. F08 must be corrected in the new parent-only handoff. Do not rewrite frozen reports/plans.
2. Preserve 57 main/57 matching notes/15 tech unless a justified readability split is needed. Every main ID has the same-ID/title/order layered note. Preserve stable IDs; split suffixes must not silently renumber old content. Sum redistributed minutes to **80.0**, optional tech outside core. Target package totals remain 15 + 17 + 18 + 18.5 + 11.5.
3. Re-run the child checker and lint on all three owned teaching files. Verify actual generated exhibits match their declared values/geometry, not merely a list of constants. If the checker is extended, distinguish path checks from arithmetic checks accurately.
4. Render every changed slide and immediate neighbours, including all instances affected by reading-key helpers or generated labels; verify settled content with no animation-hidden labels. Check actual rendered primary/secondary type, source-panel aspect ratio/readability, box/axis/label collisions and overflow. Recheck changed notes at desktop and narrow width, all note layers and KaTeX. No shared reference fix is authorized.
5. Check source interpretation, label/value order, protected unit/release qualifiers, links and citations; preserve the .5 random-ranking line and all source markings. No empirical curve or target-decision history is invented.
6. Report exact pushed review SHA, changed IDs/pages, actual counts/timings, tests and their results, any accepted split, finding dispositions and complete shared-surface handoff. Copy only this child's authorized frozen/living records. No parent checkpoint, integration or PR.

Next owner review is round 2 of at most 3 and covers changed slides and their neighbours, with regression checks. Only blocking findings trigger another round. At the limit the owner escalates unresolved blockers to Albert; no self-approval or review-gate bypass.
