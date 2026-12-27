# Lecture 03 — review round 1

- **Job:** `2026-12-27-trustworthy-ai-lec03-membership`
- **Reviewed commit:** `aa9537401736860ea358c23f4038d91a5444f6b3`
- **Content commit:** `f77a913`; **ID-only:** `344cbd4`
- **Frozen baseline:** `f781750171f2b76f57b30e35db03f61e558236ec`
- **Plan:** frozen `plan-v2.md`; parent isolation rules `plan-v8.md`
- **Verdict:** **revise** — F01–F06 block approval. Round 1 of 3.

## What matters

1. Keep the progressive score → rates → base-rate sequence. The 80/100 and 1/100 denominator grids are helpful, accurate and compatible with the later pool example. The 57-frame/80-minute argument and brief ending work.
2. Restore normal-size prose in the three paper-figure reading keys and body-size primary labels in the custom diagrams. These essential explanations/labels fall below the design-system floor.
3. Repair a small set of scope/interpretation statements: retrieval is not proof of non-training; the selected Marek comparison is not the entire paper; a DP catch-rate ceiling requires a stated false-positive rate; minimization does not prevent every inference; the Hayes flip statistic is pairwise disagreement.

No decorative figures are required for the technical equations. There is no need to expand the literature survey or add new cases.

## Full-pass checks

Review order was Albert's C01–C23 requests, the primary sources, current DESIGN_SYSTEM, then the frozen plan. Review used only the exact archive above, extracted into this child reviewer's `audit-r1/snapshot/`; no teaching files or tracked records were edited.

- **Visuals:** all **57/57 main** and **15/15 technical** pages rendered through Chromium at **1280×720** and individually inspected. Reviewer DOM animations were disabled before capture; late fade-in text is not missing from the screenshots. Images are under `audit-r1/main/` and `audit-r1/tech/`.
- **Source crops:** inspected both delivered PNGs directly and in the lecture. Re-rendered the declared regions from the exact downloaded primary PDFs. Both production PNG SHA256s exactly match the regenerated crops; no repainting or aspect-ratio change found. External keys remain the font problem in F01, not the source images.
- **Notes:** read all **57** Message/Explanation/Details layers. Browser-checked every article at desktop and **430px**, captured every narrow article, and visually checked the math-heavy suspected-overflow entries. No visible horizontal overflow, clipped math or KaTeX errors. Initial geometry flags were hidden accessibility MathML, excluded in the final visibility check.
- **Structure/time:** 57 main / 57 matching notes / 15 tech; unique IDs and order pass; note titles match (title-slide line break is semantically identical); 80.0 minutes, blocks 15 + 17 + 18 + 18.5 + 11.5. Retirements and splits preserve the original-ID trail. One brief closing in each deck; no opening contents/divider wall.
- **Reproducibility:** the committed `python3 courses/trustworthy-ai/checks/check-lec03-membership.py` passes on the archive. It regenerates and compares actual G01–G15 inline markup, not just loose constants. Toy distributions, threshold/ROC points, tied AUC 0.951, counts 80/99/179, prevalence comparison, binomial arithmetic and selected empirical values were independently checked. The optional tech S12 curves were also independently verified: 201 points per curve agree with the stated Gaussian model to the displayed 0.1-coordinate rounding. Their missing committed regression coverage is nonblocking F07.
- **Lint:** `python3 scripts/lint-deck.py` passes separately for main, note and tech. This does not exempt the scoped prose-size overrides in F01.
- **Runtime/links:** no new missing teaching assets or KaTeX errors. The unchanged reference font produces the known YonseiBody decoding/loading warning and associated font promise rejection; the only unrelated HTTP miss is favicon. No request to edit shared `reference/`.
- **Boundaries:** root separately confirmed GitHub head, record copies, ID-only commit, protected/shared paths and child isolation. The added `figs/lec03-membership/SOURCES.md` is accepted as a useful lecture-local provenance deviation. OUTLINE updates remain a parent handoff, not a child edit.

## Blocking findings

Each item is self-contained. Paths are repo-relative; lines refer to the reviewed commit. Fixes must agree across slide, key/alt text and paired note. Necessary readability splits are allowed, with stable lettered IDs, updated notes and the same 80-minute total.

### F01 — Essential chart keys and primary diagram labels were shrunk
- **Where:** `courses/trustworthy-ai/lec03-mia.html:25–27`, used on **S36 p21** (`:700–705`) and **S59b p42** (`:1566–1572`); `courses/trustworthy-ai/lec03tech.html:26–28`, used on **tech S08 p5** (`:125–130`).
- **Type:** design rule. **Blocking:** yes.
- **Current (reading keys):** `.m3-key p` forces full reading-key prose to `1.35rem` (21.6px) with compressed `line-height:1.38` and margins; `.m3-key h3` also overrides the canonical heading size. These are the essential axes/encodings/interpretation, not citations or non-crucial diagram sub-labels. The scoped prefix does not exempt prose from DESIGN_SYSTEM §1 Priority 0/2.
- **Additional confirmed primary-label locations:** the following are also in `courses/trustworthy-ai/lec03-mia.html` except the final row. Browser measurements at 1280×720 confirm a 1:1 rendered SVG scale; these label sizes are not lifted by a wider wrapper. The canonical body is 24.8px. All are argument-bearing labels or full explanations, not incidental ticks.

| ID / page | Lines | Primary text below the floor |
|---|---|---|
| S20 p11 | 336–347 | Timeline event/body labels, 23px |
| S23 p13 | 401 | “The model carries no label…” explanation, 24px |
| S25a p15 / S25b p16 / S11 p17 | 486–487 / 549–550 / 611–612 | Axis meanings “Share of group” / membership-score direction, 21–22px |
| S42b p27 / S43 p28 / S45 p29 | 1114–1115 / 1157–1158,1175–1176 / 1226–1227 | TPR/FPR axis meanings, 22px; S43 “Area under the curve”, 23px |
| S47 p40 | 1502 | “Researchers trained every model…” explanation, 22px |
| S59a p41 | 1527–1551 | Model identities and exact AUCs, 23px; axis meanings, 21–22px; random-ranking key, 23px |
| S61a p43 | 1591 | “Without the comparison…” explanation, 23px |
| S72c p47 | 1681–1698 | Dataset identities/exact AUCs and random-ranking key, 23px; AUC axis meaning, 22px |
| S49a p51 | 1789 | Output-chances box, 24px |
| S51 p54 | 1849–1856 | Three step bodies, 24px; final investigation explanation, 23px |
| tech S12 p8, `courses/trustworthy-ai/lec03tech.html` | 176–180 | IN/OUT mean labels and likelihood comparison, 22px |

- **Fix:** remove the prose/heading shrink and prose-rhythm compression; use the canonical typography. Reflow, shorten the key without losing necessary meaning, or split into meaningful steps if needed. Do not shrink the source image or key to compensate. Keep the full semantic source crop, local color meanings and citation. Restore primary custom-diagram labels to the §8 body-size requirement and reflow rather than shrinking. Ordinary numeric ticks, source tags, eyebrow labels and truly subordinate annotations may keep the permitted secondary size; do not mechanically enlarge every 21px item. Keep all data coordinates, values and meanings unchanged, and update the existing generator/checker if markup changes. Layout is **[judgment]** for slides.
- **Why:** the audience must read these explanations to understand both published figures. The attached reviewer renders `main/21-S36.png`, `main/42-S59b.png`, `tech/05-S08.png` show the current reduced keys. Re-render every affected frame and its neighbours after the fix. Full rendered text-size measurements are in `audit-r1/label-sizes.json`; the two empirical-chart wrappers and viewBoxes are both 1080 wide, so their 23px labels really render at 23px.

### F02 — Retrieval does not prove a document was absent from training
- **Where:** **S56 p36**, `courses/trustworthy-ai/lec03-mia.html:1410`; paired note `courses/trustworthy-ai/lec03-mia-note.html:344`.
- **Type:** fact. **Blocking:** yes.
- **Current → new:** “Retrieved documents are looked up during use, not trained on.” → **“Retrieval alone does not establish training membership.”** In the Explanation, replace “those documents are looked up during use, not trained on” with “lookup is a use-time operation; a retrieved document may or may not also have appeared in training.”
- **Why:** lookup and training are distinct operations, not necessarily disjoint document sets. Keep the existing stage diagram and high-level scope; no new retrieval lesson is needed.

### F03 — The selected Marek comparison is not the whole study
- **Where:** **S72d p48**, `courses/trustworthy-ai/lec03-mia.html:1712–1718`; paired note `courses/trustworthy-ai/lec03-mia-note.html:452`. Also the S72b note Message at `:433` calls them “the study's three adaptation datasets.”
- **Type:** fact. **Blocking:** yes.
- **Current:** “MEASURED IN THIS STUDY” lists one Pythia model, three datasets, prefix tuning and one attack; “NOT MEASURED” lists other models and pretraining. The note and alt text repeat this as the paper's scope.
- **Fix:** change the diagram labels to **“SHOWN IN THIS COMPARISON”** / **“NOT SHOWN HERE”**, and make the alt text and Explanation explicitly about the selected three-cell comparison. Change the S72b Message to “the three selected adaptation datasets.” Do not add the other experiments to the lecture. Preserve the non-universality point and the exact selected AUCs.
- **Why/source:** Marek §4.1 and Appendix C.1 report other target models; §4.5 explicitly investigates pretraining-data leakage after adaptation. Tables 2–3 contain more datasets/methods than the selected cells. Evidence **E26** records this scope clarification; the source PDF is already linked in the note.

### F04 — Keep the false-positive condition visible on the DP ceiling
- **Where:** **S50 p53**, `courses/trustworthy-ai/lec03-mia.html:1825–1839`; paired note `courses/trustworthy-ai/lec03-mia-note.html:496–497`.
- **Type:** fact. **Blocking:** yes.
- **Current → new:** “A DP bound says how much an attack could catch, at most.” → **“At a stated false-positive rate, DP bounds the catch rate.”** Keep the title/ceiling-not-forecast point. Make the schematic key/alt text refer to the same fixed false-positive rate and the declared neighboring experiment. In the note, preserve its already-correct “given false-alarm rate” Message; replace “The tall bar is what the bound allows” with “The dashed line is what the bound allows.”
- **Why/source:** E13's `TPR ≤ exp(ε) FPR + δ` is conditional on FPR; DP does not impose a useful unconditional ceiling on how many members can be flagged. An always-IN rule catches all members and flags all nonmembers. The necessary condition belongs on main, not only in its note or tech S18.

### F05 — Data minimization is not immunity to inference
- **Where:** **S64 p50 note**, `courses/trustworthy-ai/lec03-mia-note.html:470`.
- **Type:** fact. **Blocking:** yes.
- **Current → new:** “records never collected cannot be inferred” → **“records never used do not contribute a direct training trace; that does not prevent inference from related data or false membership flags.”** Keep the practical advice to collect only what is needed and the existing “controls, not guarantees” main slide.
- **Why:** the current sentence contradicts the lecture's distinctions between training inclusion, fallible flags and population inference. Minimization reduces direct exposure; it does not make all conclusions about uncollected records impossible. No extra example or technical derivation is needed.

### F06 — Define the reported flip statistic, not a sequential-flip count
- **Where:** **S59b p42 note**, `courses/trustworthy-ai/lec03-mia-note.html:397–402`; relevant work-report claim at `log/2026-12-27-trustworthy-ai-lec03-membership/work-r1.md:60`.
- **Type:** fact. **Blocking:** yes.
- **Current:** Message says “about half the decisions flipped,” without a reference decision or ordering; Details omits per-target calibration because the report calls it unsupported.
- **Fix:** Message: **“In this repeated-training diagnostic, two retrained targets often disagreed about the same member; this is instability, not a general error rate.”** Explanation/Details should define `flip` as pairwise disagreement across target replicas; about 0.5 corresponds to roughly balanced IN/OUT decisions, not a measured fraction of sequential changes. Add one descriptive setup sentence: **“Each target's threshold was calibrated on nonmembers at the stated FPR.”** Keep the numerical sample-count omission. Do not add a per-run sequence or an attack procedure. In the new work report, record the corrected source support; do not edit frozen work-r1.
- **Why/source:** Hayes §5.1 Equation (1) defines pairwise decision disagreement, with finite-replica estimate `2 B0 B1 / [B(B−1)]`; Appendix E.2.5 explicitly states the per-target nonmember calibration. **E27** supplies the exact locators. The main key's broad “decisions vary across retrainings” is fine and can remain while its font is repaired under F01.

## Nonblocking improvements / handoff corrections

### F07 — Extend regression coverage to the added Gaussian curves
- **Where:** **tech S12 p8**, `courses/trustworthy-ai/lec03tech.html:169–180`; `courses/trustworthy-ai/checks/check-lec03-membership.py`, currently checks numeric Gaussian results but only regenerates main G01–G15.
- **Type:** unmet request. **Blocking:** no; displayed curves independently verified correct.
- **Suggested fix [judgment]:** document and regenerate/check the actual two tech paths and markers in the existing child-only checker. Current map is `X=156+96z`, `Y=140−105 exp(−(z−μ)^2/(2·1.5^2))`, with `z=-1…9` in steps of 0.05, means 2/6, display rounding to 0.1. The peaks, intersection at 4 and observation at 5 agree. No shared script or new asset path is needed.
- **Why:** future edits should be as reproducible as the 15 main numeric exhibits; the current delivery verifies the formula but does not detect a changed tech curve.

### F08 — Correct the proposed supplement index, not the frozen report
- **Where:** `log/2026-12-27-trustworthy-ai-lec03-membership/work-r1.md:96`, proposed leaf OUTLINE supplement row; actual **tech S11 p7** retains the Gaussian log-likelihood ratio.
- **Type:** fact. **Blocking:** no for teaching; must be correct before parent integration.
- **Fix:** in work-r2's refreshed handoff, replace “Homer statistic, LiRA closed form and AUC proof retired” with **“Homer power derivation, standalone logit/offline recipe and full AUC proof retired; Gaussian likelihood ratio retained.”** Keep the full updated counts/ID/page/actual-line map. Root applies OUTLINE edits later; the child still must not edit shared files.
- **Why:** the proposed index must not tell instructors a retained formula was removed.

## Request coverage

| Comment | Status | Check |
|---|---|---|
| C01 | Partial | Complete course-note slice reviewed; F02–F06 require corrections |
| C02 | Done | Concept-first mixed-background arc; optional formal companion |
| C03 | Partial | Sparse progressive exhibits work; essential-key font shrink F01 |
| C04 | Done | 80.0 minutes; no hidden optional-tech time |
| C05 | Partial | Bounded recent papers, source-based plots; selected-study scope and flip interpretation F03/F06 |
| C06 | Done | Working-student overview and practical procurement implication |
| C07 | Partial | All 57 notes layered and linked; factual qualifier corrections F02–F06 |
| C08 | Partial | NIH timeline and prior overclaims corrected; remaining source/scope facts F02–F06 |
| C09 | Done for child | Separate lecture commit/exact-SHA report; final PR and Slack report remain root-owned |
| C10 | Not applicable here | L01-specific; no L01 change |
| C11 | Done | Fictional cohort, historical example, coherent count example and current studies |
| C12 | Done | No duplicated ending sequence |
| C13 | Done | One two-line main summary; one brief tech close |
| C14 | Done | Motivation follows title; no opening contents/divider wall |
| C15 | Done | Prior course authorization respected; no new approval requested |
| C16 | Done | Preserved originals untouched; root path audit confirmed |
| C17 | Done | 57 incremental main frames rather than compact combined pages |
| C18 | Not applicable here | L02 recovering-p HTML scope not expanded |
| C19 | Not applicable here | L02 binary-case scope not expanded |
| C20 | Not applicable here | L02 approval not reused as L03 gate |
| C21 | Done | Isolated child ownership and distinct content commit |
| C22 | Done / no limit observed | No usage reset or bypass of review gates |
| C23 | Done | Approved outline preserved; only corrections within its scope |

## Plan questions resolved

1. **S41a counts:** accepted. The visible 80/100 denominator is consistent with the fixed toy distribution and later base-rate example, and easier to teach than an abstract fraction alone. No change is needed merely to restore the plan's count-free suggestion.
2. **Math-only technical exhibits:** accepted. DESIGN_SYSTEM §1 rule 1 and §8 explicitly allow an equation/worked-math block as the exhibit. Do not add decorative graphics to satisfy the report's mistaken reading of the rule.
3. **Scoped provenance file:** `figs/lec03-membership/SOURCES.md` accepted by root; no scope blocker.
4. **Sources/plan:** no argument/time/package change or new Albert approval is needed. E26/E27 append precise source clarifications; the frozen plan is not edited. Missing numeric training sample count and unlocated δ remain omitted, as intended.

## Next review

Fix F01–F06. Re-run the child checker and three-file lint; re-render changed slides and immediate neighbours, including every page affected by the shared key CSS, plus paired notes at 430px. If a split occurs, report complete actual IDs/pages/timings and refreshed parent-only handoff anchors. Work-r2 must name the exact pushed commit and describe each finding's disposition. No shared OUTLINE edit, parent-record refresh, integration or PR is authorized by this review.


## Owner verification and release boundary
- The owner independently confirmed the exact remote head through the credentialed GitHub REST API, baseline ancestry and the separate ID-only/content/report sequence. Frozen plan-v1/v2 and the initial request/evidence copies match reviewer originals. Evidence additions for this review are append-only.
- No protected archive, L01/L02, sibling teaching/log, shared OUTLINE/script/reference or parent-record changes. The sole post-content commit is the child work-r1 report. L03's extra lecture-local SOURCES.md is explicitly accepted in its v3.
- Root independently inspected settled critical frames, verified source/correction anchors and reviewed the complete delegated findings. Source crops and regenerated-data claims above are the documented checks, not inferred from lint. All review browsers/servers have been stopped.
- Verdict remains revise. Execute this child's complete plan-v3 on its existing branch, copy this review/plan unchanged and refresh only child living files at the correction push. Return work-r2 with the exact pushed head. Parent stays at f781750171f2b76f57b30e35db03f61e558236ec; no parent checkpoint, integration, PR or merge is authorized.
