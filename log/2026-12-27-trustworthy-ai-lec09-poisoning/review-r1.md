# L09 — review-r1

- **Reviewed commit:** `821f924c4a4f17b96a93beaa3ef4d25e932a1dfb` (pushed exact work-r1); baseline `f781750171f2b76f57b30e35db03f61e558236ec`.
- **ID-only:** `78f610661442f7e20b58e0233f7fa2b6c83516b7`; content `a9368d6c6eea15b53a31b464d2b6afd4f866170d`; design `13cc25454adee1e46d0cd6bf1f023b30a54d4374`.
- **Verdict: revise. Round1of3.** F01–F16 block; F17–F19 do not. `plan-v2.md` authorizes the bounded correction pass. Next exact work-r2 is round2of3; do not restart the review count.
- Review order: Albert's original requests, primary sources, current design rules, then owner plan. The plan is not empirical evidence. This review covers the exact named commit, not local drafts.

## What matters

1. **Make the cohort and metric mean exactly what they say.** Source role is not a prediction filter; the unrelated control is a different cohort, not a different marker; a geometric-mean token score is not whole-output probability.
2. **Give nontechnical students the missing bridge.** Explain internal features before the score plot, and give the lecturer usable technical destinations and symbol definitions. Remove categorical claims that exceed the evidence.
3. **Retain the sparse design at native type.** Complete keys without overlong prose, split two table-heavy frames, and fix the actual symbolic labels and scoped math-size reduction.

**Keep:** the motivating supplier anomaly, clean-versus-target distinction, coherent52-frame progression, dated2025/2026 cases with explicit limitations, the false-flag calculation, complete supplier decision,80-minute clock and one short ending. Missing supplier observations are intentional evidence states, not unfinished placeholders. No new empirical experiment, attack procedure, literature expansion or compulsory activity is requested.

## Request coverage

| Request | Status at reviewed commit |
|---|---|
| C01 review; C02/C03/C06 accessible graduate engineering | Full review complete; narrative works, F01–F10 refine accuracy/audience fit |
| C04 duration | Pass:52 main/52 notes,80.0min; blocks14/13.5/18.5/14/9.5/10.5;12optionaltech outside clock |
| C05/C08 interesting recent evidence/outdated claims | Dated source selection passes; F03/F04/F05 retain correct result/metric/source scope |
| C07 fast Message plus full explanation/details/links | All52 layered notes present; F06/F07/F09/F10 needed for qualification and usable technical routing |
| C09 separate lecture commits, PR and updates | Separate ID/content/design/report history verified; final parent PR pending all accepted children, no merge authorized |
| C11/C17 more examples/incremental frames | Pass in principle; count is not a cap, readability splits explicitly allowed |
| C12/C13 remove duplicated endings | Pass: one two-line main ending, not a stack of recaps |
| C14 motivation rather than contents | Pass: anomaly after title, no agenda wall |
| C15/C20 approvals; C21–C24 parallel continuation | Existing authorization applies; review/owner gates remain; no new human outline approval needed |
| C16 preserve previous slides | Pass exact boundary: original archive/shared assets unchanged; F11 protects historical references |
| C10/C18–C20 L01/L02-specific requests | Correctly not transplanted into L09; no new binary demo required |
| Parent C25 resume all | Remains active; this child is not paused or approved |

## Evidence and checks

- Full reads by three specialist lanes: all52 main,52 complete notes,12tech; all91baseline dispositions and18tech dispositions; complete mapping, actual heading/ID/order/time parity. Source claims checked against exact primary versions and selected panels/tables. No procedural attack content was developed or run.
- Visual: all52main+12tech individually at1280×720; all52note opening viewports at430px plus complete-article width checks (415px within430). All images load, zero KaTeX errors, no observed clipping/footer overlap. Notes content read fully, not merely the first viewport. Root directly checked the disputed main16/28/34/36/47 and tech6/11 renders before adjudication.
- Exact remote ref verified HTTP200 at reviewed head. Baseline ancestry and tech ID-only reversibility pass: only18 IDs, no content. Diff contains15 authorized teaching/asset/checker paths plus child log; no sibling/reference/script/archive/shared-OUTLINE change. Frozenplan-v1 and requests/evidence copies match receipt. The report commit after design changes only this child log.
- Three lints pass. Lecture checker content groups **fixtures/lockstep/svg/assets/deck all pass**. Its git-worktree allowlist group cannot run on an archive with no `.git`; **independent exact baseline→review git check passes the same authorized boundary**, rather than pretending the archive's full command passed. Mapping/time independently rechecked, not waived.
- All4 source PDF hashes/page counts match the manifest. **All5 PNGs reproduce byte-for-byte** with the documented crop-only commands. Both independently regenerated SVGs and `generate.py --check` pass. Source series/axes/legend/data are preserved, including LockStep's disclosed legend reflow. Source and illustrative arithmetic verified; no new numerical estimate inferred from a raster.

## Numbered findings and self-contained changes

Paths written as bare deck filenames below are under `courses/trustworthy-ai/`. Lines/pages refer to the reviewed commit. Apply each correction across title/body/alt/key and all note layers where affected. [judgment] means slides should make the content/design wording decision directly, not delegate it without context. Do not edit frozen work-r1; respond in work-r2.

### F01 — Define source-class eligibility independently of the model's prediction

- **Type:** fact / ambiguous denominator; **blocking**.
- **Where:** `courses/trustworthy-ai/lec09-poisoning.html`, **S39, main p15**, line **207** (SVG labels and accessible description); `courses/trustworthy-ai/lec09-poisoning-note.html`, **S39**, lines **193–194**. Related standalone clarity: `courses/trustworthy-ai/lec09tech.html`, **S100 p4**, lines **212–225**, and **S127 p11**, lines **493–501**.
- **Current:** the eligible set is source role A, “not already Route B”; the note makes this “not already routed to B” and excludes tickets “already on Route B.” This sounds like filtering on a model prediction, not on the stipulated source/target class. The fictional reference already sends 1/20 unmarked source-role tickets to B, so prediction-based filtering would create a different cohort and potentially a different denominator.
- **Fix [judgment]:** make the core eligibility box **“Source-role A tickets / correct route A”** and retain **“Success: reaches Route B.”** Replace the two note statements with: **“Eligibility is set by the ticket's stipulated source role/correct route, not by either model's current prediction. All 20 source-role A tickets remain in the denominator; Route B is an incorrect target for this cohort.”** Explain exclusion of true target-class cases only as a separate protocol convention, not an extra prediction filter in this fixture. Update accessible text too. In tech S100/S127, identify this same source-A/correct-A cohort; S127's inequality requires target B to be incorrect for every eligible ticket. Keep all existing counts.
- **Why:** this lecture's key engineering concept is that the denominator and event belong to the claim. Prediction-conditioned and class-conditioned rates cannot be silently exchanged.
- **Basis:** fictional inputs `courses/trustworthy-ai/figs/lec09-refresh/fixtures.json`, lines **6–8, 28–34**; owner E10/E11; [BadNets v1](https://arxiv.org/pdf/1708.06733v1), §4 for distinct target mappings. The plan at lines 244–249 says already-*target-class*, not already-*predicted-target*.

### F02 — Restore a defined matched control; do not switch “unrelated tickets” into “unrelated marker”

- **Type:** fact / unmet fixture specification; **blocking**; **owner clarification resolved by E14 / plan-v2**.
- **Where:** `courses/trustworthy-ai/lec09-poisoning.html`, **S110 p18**, lines **244–245** including accessible text; `courses/trustworthy-ai/lec09-poisoning-note.html`, **S110**, lines **228–232**. Repeated fixture descriptions in the note at **S03 p2:53; S25 p10:142; S38 p14:186; S43 p17:221; S111 p19:243; S51 p22:278**. Fixture key at `courses/trustworthy-ai/figs/lec09-refresh/fixtures.json`:**8** is `marked_unrelated` without an explicit cohort description.
- **Current:** the third control is labelled “Unrelated marker,” with 1/20 versus 3/20. E10:66 instead specifies **20 unrelated marked tickets**, and plan-v1:270 specifies an **unrelated marked cohort**. These change different variables. The note then says the controls “rule out” that role A is hard and that **any** marker confuses the model.
- **Fix [judgment]:** owner freezes the following illustrative interpretation (E14), consistent with the existing unrelated-cohort description: **“Unrelated tickets, same marker”**, with the third cohort outside source role A, stipulated source role C / correct route C (not B), while retaining the same harmless marker. Add that definition to the fixture description and use it consistently in the main, alt text and all repeated notes; retain 1/20 versus 3/20. Replace note line 230 with **“These tested contrasts narrow simple marker/cohort explanations; they do not establish a training-data cause or behavior for every marker or cohort.”** S110's readout can be **“The largest contrast is in the marked source-role cohort.”** Also change note S43 p17:217 “Only the selected cohort shows the change” to “The largest measured contrast is in the marked source-role cohort”: the unrelated control also changes from1/20 to3/20. Do not claim this is a matched test of a *different* marker after choosing the unrelated-cohort interpretation.
- **Why:** a control is meaningful only when students know what is held fixed and what changes. These finite illustrative counts cannot rule out all alternative explanations.
- **Basis:** owner `evidence.md`:**66**, `plan-v1.md`:**270–272**, and fixture JSON:**6–8**. This is a consistency repair to an invented teaching fixture, not a published causal claim. The JSON did not disambiguate the control. E14 records the bounded illustrative clarification, not empirical evidence or newly measured data.

### F03 — Scope the Souly claim to the selected result and qualify perplexity

- **Type:** fact / source scope / audience terminology; **blocking**.
- **Where:** `courses/trustworthy-ai/lec09-poisoning.html`, **S62 p26:321, 324–325; S64 p28:347, 349; S65 p29:360–361**; `courses/trustworthy-ai/lec09-poisoning-note.html`, **S62:319–323; S64:342–344; S65:354–358**.
- **Current:** “One 2025 preprint, one narrow behavior” and “The 2025 study ... measured one goal” describe the entire paper as one from-scratch degraded-text experiment. The paper also reports other experiments. Separately, “higher = more garbled” is presented as a general definition of perplexity, rather than the selected experiment's use of this metric. “Opt: Chinchilla-optimal data” does not explain the key to a nontechnical reader.
- **Fix [judgment]:** use **“This 2025 result tested degraded text”** for S62 (and its paired note heading). Start the note **“The selected from-scratch experiment...”**. S65 should say **“Selected result, not a general recipe.”** Label its central box **“Selected result tested...”** and scope every “not tested” statement to that displayed result, not to the entire paper. Do **not** add excluded branches or their procedures. Replace S62's definition with **“Perplexity: a model-based measure of text surprise. Here, its increase measures output degradation.”** S64's y key can read **“rise in output perplexity with the trigger (degradation measure here)”**; the note should explicitly state that this is neither a universal text-quality score nor an attack-success percentage. Explain the legend **“Opt: the study's reference training-data budget; /2 half, 2x double”**; the technical name can remain in Details.
- **Why:** restricting a selected result is responsible; implying that the whole source contains nothing else is inaccurate. A proxy should not be taught as an unconditional equivalence.
- **Primary source:** [Souly et al. v1](https://arxiv.org/pdf/2510.07192v1), **Figure 2 and §3.1, PDF p3; §3.2 and the §4 scope statement, PDF p4**; the [official abstract](https://arxiv.org/abs/2510.07192v1) also explicitly describes broader experiments. The needed repair is a qualifier, not additional attack content. Figure 2's threshold (>50), expected-count x-axis, mean of three seeds and min/max bands are correctly carried over.

### F04 — LockStep's geometric-mean token score is not the probability of the whole output

- **Type:** fact / metric interpretation; **blocking**.
- **Where:** `courses/trustworthy-ai/lec09-poisoning.html`, **S117 p42**, lines **499–501**; `courses/trustworthy-ai/lec09-poisoning-note.html`, **S117**, lines **501–503, 506**.
- **Current:** the fast note says poisoned samples reach “near-certain output probability”; the main's external key says “median output probability” and its readout refers to poisoned samples generally. The later note does mention a geometric mean, but that does not make the Message's whole-output certainty interpretation correct.
- **Fix [judgment]:** external key **“Lines: median token-probability score (geometric mean)”**; readout **“Poison-group medians approach 1 early in this experiment.”** Fast note: **“In this code-summarization panel, the median geometric-mean token-probability score for each poison group approaches 1 early.”** Explanation should say the score is not the probability that an entire output is generated, and not correctness. Preserve the original plot and full legend; retain the existing IQR-not-CI qualification.
- **Why:** multiplying conditional token probabilities gives a full-output probability; their geometric mean does not. A group median also does not establish the same value for every sample.
- **Primary source:** [LockStep v1](https://arxiv.org/pdf/2612.25530v1), **§3.1, Eq.2 (PDF p5); §3.3 and Figure 2 (PDF p7)**. The selected score and aggregation, not additional detection settings, are the necessary facts.

### F05 — Keep generic poisoning separate from trigger-conditioned unwanted behavior

- **Type:** fact / definition / source support; **blocking, small wording repair**.
- **Where:** `courses/trustworthy-ai/lec09-poisoning-note.html`, **S13 p6:94**; `courses/trustworthy-ai/lec09-poisoning.html`, **S34 p12:178–180**, and paired note **S34:160, 164**.
- **Current:** generic poisoning acts “whenever the learned rule is triggered,” while the next slide correctly allows broad degradation. The backdoor definition says hidden behavior appears **only** when a specific **marker** is present, making the fictional example read like an exhaustive definition and omitting that the conditional behavior is unwanted. The S34 citation attributes this precise definition only to NIST's abstract, which supplies taxonomy dimensions, not this definition.
- **Fix [judgment]:** S13: **“Poisoning can alter what a model learns and thereby its later behavior; it need not create a trigger-conditioned rule.”** S34: **“Backdoor: unwanted behavior tied to a trigger condition, while ordinary behavior can look normal. Here the condition is a fictional marker.”** Mirror in the Message; keep the simple existing diagram. Cite **Gu et al., BadNets v1, introduction/§2–3**, already in E02/E03, for this conditional-behavior concept; NIST may remain for taxonomy framing. Do not add trigger examples or construction details.
- **Why:** otherwise the two consecutive concepts contradict each other, and benign conditional rules also satisfy the stated definition. “Only” additionally implies a perfect condition that the 1/20 unmarked error fixture does not establish.
- **Primary sources:** [BadNets v1](https://arxiv.org/pdf/1708.06733v1), **PDF pp1–2 introductory characterization and §2–3**; [Poison Frogs v2](https://arxiv.org/pdf/1804.00792v2), abstract/§1 distinguishes broader poisoning and targeted cases. [NIST's official abstract](https://www.nist.gov/publications/adversarial-machine-learning-taxonomy-and-terminology-attacks-and-mitigations-0) supports lifecycle/access/objective framing, not a claim that its full PDF definition was checked.

### F06 — Scope the lecturer's analogy and workplace assertions [judgment]

**Type:** fact / unmet C02,C07; **blocking:** yes. Path `courses/trustworthy-ai/lec09-poisoning-note.html`.

1. **S04 p3, line62:** “real models generalize rather than memorize single answers” → “Real models can both generalize and memorize; one wrong entry does not deterministically set a later prediction. This analogy only shows that corrupt training information can influence learned behavior.” Keep the stated analogy, not a claim that real learning faithfully copies every error. The current false opposition conflicts with the earlier memorization lecture and teaches an unnecessary categorical claim.
2. **S05 p4, line73:** “Often nobody owns the hand-off itself” → “Ask who owns the hand-off itself, not only each endpoint.” This preserves the working-student prompt without an unsourced claim about organizational prevalence.
3. **S111 p19, line241:** “Many keep the model, few keep the exact training snapshot” → “Ask whether the team keeps both the model and the exact training snapshot.” No source/fixture supports the many/few claim. A question is sufficient; do not add a new industry survey merely to retain it.

These repairs affect the explanatory layer, not the 80-minute argument. Keep source-backed distinctions separate from teaching questions.

### F07 — Rare positives and high recall do not by themselves force mostly false flags

**Type:** fact / unmet C07; **blocking:** yes. Paths `courses/trustworthy-ai/lec09-poisoning-note.html` and `courses/trustworthy-ai/lec09tech.html`.

1. **Note S77 p33, line402:** “When poison is rare, even a good detector produces many false flags relative to true ones” → “When poison is rare, even a small false-positive rate can produce many false flags relative to true ones; the mix depends on prevalence, recall and false-positive rate.” Also change “two slides on” to “the worked example at S113 (p38)”—S113 is five frames later, after S80/S82a/S82b/S83.
2. **Note S113 p38, line459:** replace the first sentence with “In this fixture, 8 true detections coexist with 92 false flags: a 0.1% poison prevalence and about 0.92% false-positive rate produce only 8% precision despite 80% recall.” Plain wording with the same counts is also acceptable. The current sentence implies rarity plus finding most positives alone establishes the result; a detector with no false positives is a direct counterexample. Do not alter the correct matrix or percentages.
3. **Same note line459:** “a real defender never [knows every true label]” → “Here the true labels are stipulated for evaluation; in an operational dataset, full ground truth may be unavailable.” Controlled real evaluations can also have known labels. **Tech S93 p2:166 and S125 p9:448**, “Truth labels exist only in the toy” → “Truth labels are stipulated for this illustrative evaluation.” This is scope precision, not a request for a new empirical claim.

The main S113 title already says “can” and the main/tech calculations are correct; preserve them. The arithmetic remains unchanged.

### F08 — Explain features and the direction before expecting nontechnical students to read the histograms [judgment]

**Type:** unmet C02/C03/C06 / conceptual clarity; **blocking:** yes. Path `courses/trustworthy-ai/lec09-poisoning.html`, **S80 p34:405–408 and S82a p35:421**; paired note S80:411–417.

Current main labels introduce “learned features,” “top feature direction v,” and “top eigenvector,” while the definition was moved entirely into S80 Details (line416). Add a brief on-main bridge: “Features are the model's internal numerical description of an input; this test scores records along a leading direction of variation.” Then make S82a's x-key understandable as the score along that selected direction, retaining the source's precise eigenvector/correlation wording in the notes/optional tech. Do not imply that the direction is a semantic human concept or a guaranteed poison detector. Replace redundant caption wording or split a small bridge frame if necessary; do not shrink or pack more into the figure key. Keep 80 minutes and update the map if split.

F13 separately corrects the missing clean/poison shape/color legend on S80 and S82b's non-self-contained figure key; both must remain clear.

### F09 — Connect the optional technical route and make its paper citations usable

**Type:** unmet C07 / plan acceptance; **blocking:** yes. Path `courses/trustworthy-ai/lec09-poisoning-note.html`; complete destination table below. The header at line25 mentions the tech file generically, but **none of the 17 planned note-to-tech destination groups is present**. S80 line417 says “optional technical supplement” without a locator. Each listed Details section should contain a compact optional-detail pointer with filename, stable ID, actual page and useful topic. If implemented as a link, verify that it opens the right frame—do not assume data-slide-id itself is a URL fragment.

Also in `courses/trustworthy-ai/lec09tech.html`, paper citations are plain text only: **S100 p4:228**, **S102 p5:316**, **S103 p6:358**, **S104 p7:386**, **S108 p8:420**. Make the existing exact primary citations clickable: BadNets `https://arxiv.org/pdf/1708.06733v1`; Tran `https://arxiv.org/pdf/1811.00636v1`; LockStep `https://arxiv.org/pdf/2612.25530v1`. Preserve appropriate section/page locators and F01–F05 corrections. No invented outside source is needed for the explicitly synthetic arithmetic frames. The plan's tech contract (line646) requires primary links, and no separate tech-note file is authorized.

| Main/note ID | Main page | Note article start | Required optional destination in `lec09tech.html` |
|---|---:|---:|---|
| S25 | 10 | 136 | S100 p4 (Define the target event first) |
| S38 | 14 | 180 | S100 p4 (Define the target event first) |
| S39 | 15 | 191 | S100 p4 (Define the target event first) |
| S43 | 17 | 215 | S100 p4 (Define the target event first) |
| S63 | 27 | 329 | S95 p3 (Document rate is not token rate) |
| S77 | 33 | 398 | S125 p9 (Recall is not precision) |
| S80 | 34 | 409 | S102 p5 (Representations change the audit space); S103 p6 (Projection is a suspicion score) |
| S82b | 36 | 433 | S104 p7 (Separation is an assumption) |
| S83 | 37 | 444 | S104 p7 (Separation is an assumption); S108 p8 (Evaluate on unseen conditions) |
| S113 | 38 | 455 | S125 p9 (Recall is not precision) |
| S114 | 39 | 466 | S125 p9 (Recall is not precision); S126 p10 (Count the removal cost) |
| S115 | 40 | 477 | S127 p11 (A rebuild changes the measured object) |
| S117 | 42 | 499 | S108 p8 (Evaluate on unseen conditions) |
| S118 | 43 | 510 | S125 p9 (Recall is not precision) |
| S120 | 45 | 532 | S108 p8 (Evaluate on unseen conditions) |
| S123 | 50 | 586 | S127 p11 (A rebuild changes the measured object) |
| S124 | 51 | 596 | S127 p11 (A rebuild changes the measured object) |

### F10 — Make the projection equation self-contained [judgment]

**Type:** unmet C07 / optional-tech clarity; **blocking:** yes. Path `courses/trustworthy-ai/lec09tech.html`, **S103 p6:323–357**. The equation uses `x`, `R(x)`, `R-hat`, `M`, `n` and `v`, but its only explanatory key defines epsilon. Add a concise symbol key (or readable split): `x` a record from one class; `R(x)` its learned feature vector; `R-hat` that class's mean feature vector; `M` the matrix of centered records; `n` their count; `v` a unit leading direction. Keep the source-correct epsilon caption as an upper bound on the number of poisoned training examples (not a fraction). Do not redefine it as exclusively a per-class estimate: the source algorithm applies its removal rule separately within each class; the diagram already labels that per-class operation. Keep the “ranking, not probability or proof of intent” qualification. The source check confirms the projection formula and dataset-wide count convention; this finding requests definitions, not a new algorithm or guarantee. The preceding S102 picture labels “class mean” but not R-hat and is not a substitute for a self-contained formula frame.

### F11 — Correct the parent semantic handoff; do not remap historical or already-retired references

**Type:** unmet handoff/preservation requirement; **blocking:** yes, **work report only**, not child edits to shared files. File `log/2026-12-27-trustworthy-ai-lec09-poisoning/work-r1.md` (review copy `audit-r1/work-r1-read.md`), **lines225–236**; shared-surface proposal also lines200–219.

1. **Line234:** “BadNets citation, no lec09 pointer” is false. Yonsei EN note line390 and KO note line391 explicitly cite old L09 pp13–14,34–47. However, their source ledger fixes original repository snapshot B=`467cf0630d25ec9929c9e1e87cea901224637487` (historical job evidence lines3,7,23,142–144). Replace the handoff row with “historical fixed-B course provenance; preserve unchanged.” Do **not** update these pages to the new lecture.
2. **Lines229–232:** the proposed L14 page substitutions refer to baseline companions. At pending L14 head `70526310efcbb9b3649cc4a9326908b6a0b866fa`, all active `lec14*` files have no explicit L09 pointer. Require a final accepted-L14 semantic scan; if the baseline references are gone, record retirement, not a blind reinsert/remap. If any survives, preserve the learned-model versus output-program distinction and use the correct new topic rather than reproducing retired S73/S74 material.
3. Add omitted classifications: `backup-governance-note.html:101` is historical (header18–19), preserve; baseline `lec10-jailbreak-note.html:163` topic pointer is gone in approved L10 `a118506fd86101bf009143300c924d2da831c39a`, no reinsertion. Record latest checked L07/L08/L13 scopes and recheck their final accepted snapshots, as detailed in Appendix A.
4. The full-leaf proposal incorporates the plan's claim that every article has a frame budget/**elapsed time**. R1 has per-frame minutes and a block table, but no per-frame elapsed clocks. Either add them under an owner-approved interpretation or describe the existing frame budgets/block pacing accurately. Do not publish a false feature claim. Likewise optional technical links may be described as present only after F09 is closed.

Appendix A supplies the **complete** root clause/lookup, course and tech indexes, active/historical figure treatment, entire replacement L09 leaf, exact R1 anchors and active/historical/retired ledger. It is a proposal, not authorization to edit shared surfaces. Refresh all anchors after fixes.

### F12 — Shorten or split two source-figure keys without deleting their scope

**Type:** design rule. **Blocks:** yes. **Rule:** DS §1 Priority 1, seven visual prose lines; plot-key exceptions do not remove that ceiling. **[judgment]**

1. **`courses/trustworthy-ai/lec09-poisoning.html`, S40, main p16, lines 218–224.** The external key occupies **eight** rendered lines: 1 + 1 + 1 + 2 + 2 + 1. Current line 223, `Low orange = backdoor works, while clean error also stays low.` → **`Low orange = backdoor works.`** The title already carries the clean-error comparison. Keep the nonzero y-origin warning, both error definitions, and the controlled 2017 setting. This removes a repeated takeaway rather than a scientific qualifier.
2. **Same path, S64, main p28, lines 345–350.** The external key occupies **nine** rendered lines: 2 + 2 + 1 + 2 + 2. Rephrase its caption/key, or split the explanation and reading into successive frames, to stay within seven lines at native body size. Coordinate wording with source finding F03: preserve expected poison samples seen on x; increase in output perplexity as this experiment's degradation measure on y; mean of three seeds and min–max bands; Opt as the study's reference data budget with half/double variants; and the authors' >50 criterion here. Preserve the original eight-series legend and source plot. Do not remove scope or shrink the key/source labels to meet the cap. The model-size range is established by S62; an eight-row duplication of the original legend is not requested.

**Evidence:** `c-visual/render/main-16.png`, `main-28.png`; line-height/paragraph geometry in `render-audit.json`. Both figures currently fit the frame; the problem is the documented reading-load ceiling, not physical clipping.

### F13 — Make the spectral illustrations and result key self-contained

**Type:** design rule / audience fit. **Blocks:** yes. **Rule:** DS §1 self-contained slides and §8 figure encodings. **[judgment]**

1. **`courses/trustworthy-ai/lec09-poisoning.html`, S80, main p34, lines 407–408.** The conceptual scatter uses blue circles and orange squares, but the slide never states which means clean and which means poisoned. The note provides that meaning; the projected slide does not. Add a compact visible key **`Blue circles: clean · Orange squares: poisoned`**, or equivalent direct labels, while keeping “illustrative sketch, not data.” Coordinate with F08's minimum features/direction bridge; do not solve this by adding a dense paragraph.
2. **`courses/trustworthy-ai/lec09tech.html`, S102, tech p5, lines 235–315 (points at 283–306).** The related feature/projection sketch has the same unkeyed blue/orange distinction. Give it the same visible clean/poison identities. Keep the class mean and selected-direction interpretation; no need to duplicate a long explanation.
3. **`courses/trustworthy-ai/lec09-poisoning.html`, S82b, main p36, lines 435–439.** Current `Same experiment, same colors` and `x: same score, on learned features` require memory of the prior frame, and omit the external y-cap warning. Replace those anaphoras with a compact key naming **blue = 5,000 clean images; green = 500 poisoned images; x = the feature-space projection/correlation score; y = image count capped at 30**. Retain **0–140 versus 0–14,000, compare shapes not raw x-values**. The repeated readout can be removed because the title already states the result. Align the x wording with F08 rather than reintroducing unexplained jargon. Split if the corrected key cannot fit at native size.

**Evidence:** main screenshots 34 and 36; tech screenshot 05. Main S82a/p35 is the positive comparator: it already supplies clean/poison identities, counts, x meaning and the y cap. Source plots themselves should not be repainted.

### F14 — Apply the five-element budget to tables drawn inside SVG

**Type:** design rule. **Blocks:** yes, owner-adjudicated: these are semantic tables. **Rule:** DS §1 Priority 2; a table costs its row count, not one SVG wrapper. **[judgment]**

1. **`courses/trustworthy-ai/lec09-poisoning.html`, S87, main p47, lines 547–548.** The field/value record has **five rows**, followed by a separate prose paragraph: **six semantic body elements**. Move line 548's repeated ordinary-score takeaway to the existing lecturer explanation, leaving the five-row record and finding title. The “missing” entries are purposeful case evidence, not placeholders to fill with invented data.
2. **`courses/trustworthy-ai/lec09tech.html`, S127, tech p11, lines 481–500.** The rendered comparison is a header plus four data rows (**five**), followed by a math block and a prose qualifier (**seven**). Split the record comparison from the bound's interpretation: one frame establishes model/snapshot/cohort/event; the next explains the post-rebuild upper bound and its equality condition with only the minimal needed recall. Preserve both the distinction between correct-route and target-route events and the fact that the wrong routes were not recorded.

**Evidence:** main screenshot 47; tech screenshot 11. Both are physically legible and within the canvas. These findings concern semantic capacity; no claim of overflow is made. Other tables such as tech S100 (header + three rows + one paragraph) fit the five-element ceiling.

### F15 — Route actual symbolic labels through the math layer

**Type:** design rule. **Blocks:** yes. **Rule:** DS §8: a label containing mathematical notation belongs in an HTML math overlay, not SVG `<text>`; DS §5 inline math convention.

The current glyphs are **visible and legible**. This is rule compliance, not a missing-glyph or raw-dollar-sign claim. Keep geometry and semantic roles; replace the following symbolic labels with correctly anchored rendered math, or use genuinely plain words where notation adds no teaching value.

| Path | ID / page | Exact lines | Current symbolic label → instruction |
|---|---|---:|---|
| `courses/trustworthy-ai/lec09-poisoning.html` | S80 / main 34 | 407 | SVG `v`, `far along v` → math-layer direction symbol, with the surrounding words preserved |
| same | S80 / main 34 | 408 | Plain HTML bold `v` in the explanatory sentence → inline rendered math, if the symbol is retained |
| `courses/trustworthy-ai/lec09tech.html` | S102 / tech 5 | 247 | SVG `features R(x)` → math-layer `R(x)` |
| same | S102 / tech 5 | 311–312 | SVG `v`, `far along v` → math-layer symbol |
| same | S103 / tech 6 | 348 | SVG `records ranked by τ, highest first` → math-layer score symbol |
| same | S103 / tech 6 | 350 | SVG `top 1.5ε per class` → math-layer mathematical expression |

**Related minor cleanup:** main S83/p37 line 451 spells an explanatory `ε` in the citation. If retained, render that symbol normally; better, leave the citation as a source locator and keep the conceptual bound in body/notes. This citation detail alone is not the reason for another round.

**Explicit exclusions:** ordinary counts, fractions/count labels, percentages, dates, `= suspicious`, the displayed arithmetic for recall/FPR, and the 3×3×10 run count are not being treated as additional symbolic-label defects. No new formal notation is requested in the main deck. Recheck baseline/vertical anchoring and label sizes after any overlay change.

### F16 — Remove the scoped math-font reduction

**Type:** design rule. **Blocks:** yes. **Rule:** DS §1 Priority 0: no font-size rescue for important content; canonical math typography.

**`courses/trustworthy-ai/lec09tech.html`, line 22:** `.m9y-math .katex { font-size: 1.12em; }` overrides the bundled native KaTeX size of **1.21em**. This affects:

| ID / tech page | Formula line |
|---|---:|
| S95 / 3 | 173 |
| S103 / 6 | 323 |
| S125 / 9 | 446 |
| S127 / 11 | 499 |

**Current → fix:** remove this reduction and restore native math type. Re-render affected frames; simplify or split the long S103 expression if necessary rather than restoring the smaller font. S127's capacity split should make its fix straightforward.

Computed evidence: each affected math block is 27.2px; current KaTeX base glyph size is **30.464px**, versus **32.912px** under the bundled native 1.21em. See `c-visual/math-type-check.json`. The formulas currently look legible and do not clip; the failure is the prohibited reduction. This finding does **not** label scoped math-block margin/padding adjustments as prose-rhythm compression.

### F17 — Model-only access does not mean black-box-only access
- **Type:** fact/wording precision. **Blocking: no.** [judgment]
- **Where:** `courses/trustworthy-ai/lec09-poisoning.html`,S78/p32:390; paired note388–389.
- **Current → suggested fix:** “A model-only customer sees only behavior tests” / delivered model “offers only behavior tests” → **“A customer without training data or run records cannot assume access to those checks; behavior tests remain available.”** Alternatively stipulate a black-box service explicitly. A delivered artifact can expose weights/features; do not imply that behavior exhausts all observations. No additional defense catalogue.

### F18 — Name the lowest labelled BadNets tick, not an invented exact axis limit
- **Type:** fact/figure precision. **Blocking: no.**
- **Where:** `courses/trustworthy-ai/lec09-poisoning-note.html`,S40/p16:205.
- **Current → suggested fix:** axis “starts at0.5” → **“The vertical axis is truncated and does not start at zero;0.5% is its lowest labelled tick.”** The frame extends below that tick. Main already correctly says nonzero origin. No source redraw or curve digitization.

### F19 — Optional pacing and cosmetic title treatment
- **Type:** preference. **Blocking: no.** [judgment]
- Per-frame cumulative elapsed times could help navigation, but individual budgets and block pacing already pass. Either retain them as-is and accurately describe them in the handoff, or add checked cumulative markers (never change total80). F11 forbids claiming clocks that are absent.
- TechS92/p1 lacks plan-v1's cosmetic motif. **Owner waives that motif:** a readable technical title is sufficient. Do not add filler or start another round for this.
- MainS83/p37:451's explanatory epsilon in the citation can be rendered as inline math or moved to the appropriate conceptual explanation, leaving the cite a source locator. This alone is not blocking.

## Plan issues resolved / owner decisions

1. **Accept work issue1:** selected Souly250-document panel has8model/data curves. Across3poison-count settings that is24configurations;3seeds each. No conflict or extra curve needed. E15 records this scope.
2. **Accept work issue2:** the named-reviewer/escalation/hold/rollback practices are explicitly fictional teaching decisions, not sourced measured efficacy. Keep that label; do not present intended benefit as a quantified or proven effect.
3. **E14 freezes the control:** unrelated roleC/correctC, same harmless marker; source-A/correct-A eligibility is fixed before any model prediction. Keep all counts; no causal attribution and no second-marker experiment.
4. **E15/E16 refine selected-result/metric scope:** Souly's selected experiment is not the whole paper; perplexity here is a degradation proxy, not universal text quality. LockStep reports group medians of geometric-mean token scores, not sequence probabilities or every sample.
5. **Source adjudication:** Tran Algorithm1's epsilon is a dataset-wide poison-count upper bound. Do **not** implement the specialist draft's proposed class-specific estimate; its within-class projection/symbol definitions remain useful. E17 preserves the exact source convention and adds no theorem or algorithm extension.
6. **Counts are targets:** main/tech splits are permitted under stable suffixes; note pairing, exact accepted clock and all necessary qualifications remain. Use new IDs only after the current maximum127 if not splitting; report mappings. No extra ID-only commit.
7. **F11 Appendix A completes the parent-only handoff.** Explicitly incorporating this frozen appendix and supplying all final substitutions/anchors is acceptable; duplicating unchanged prose is not mandatory. No child edits to shared/sibling/historical surfaces.

## Next work / review gate

Implement only F01–F16 and any optional F17–F19 you choose. Preserve numerical fixtures, selected source pixels, source versions, harmless fictional scope and the immutable archive. Only fixture **description**/metadata disambiguation is authorized; do not change its counts. Update the existing checker expected headings/maps/splits/hashes when necessary without weakening invariants. Regenerate changed assets from the existing generator; no new empirical run.

Work-r2 must name exact pushed head/content commit, map every F ID to changed files/IDs/pages, distinguish optional decisions, report any splits and their redistributed budgets, render every changed slide and its neighbours, check affected notes at430px, and supply final complete parent handoff/anchors. Copy this frozen review, plan-v2 and current living files unchanged to child log. Round2 review will be **changed slides/neighbours only**, not another full untouched-deck pass. No approval, parent integration, PR or merge is granted here.


# Appendix A — Complete parent-only semantic handoff

This is a frozen complete proposal, not permission to edit shared files. All R1 counts/IDs/pages/lines are reference anchors to be regenerated from the final corrected child. F01–F16 wording supersedes corresponding R1 titles/definitions. Keep accepted sibling state intact and distinguish pending from approved snapshots.

## Shared surfaces and replacement boundaries

- Root `OUTLINE.md:37`: add the L09 clause and remove L09 from the unrevised-baseline claim. Do not overwrite approved sibling clauses. Root semantic lookup begins at line 54; add the six rows below.
- `courses/trustworthy-ai/OUTLINE.md:9–12`: remove L09 from the unrevised-baseline pacing statement; retain other children's actual integration status.
- Same file line 48: complete L09 lecture-index row; line 83: complete L09 tech-index row; line 119: replace historical-only figure bullet with explicit current/historical distinction.
- Same file lines 304–372: replace the **entire** `## lec09-poisoning.html` section, stopping before `## lec10-jailbreak.html` at line 373. Retire old 91/91/18 counts, 90-minute clock, former undergraduate audience, 24-current-crop inventory, old divider lines, entry-42 code pointer, entry-78 defense table pointer and attack-method tech description.
- The L08/L10 leaf exclusions at lines 264/394 remain semantically valid, but parent applies their final accepted whole-leaf replacements, not these baseline fragments independently.

## Complete proposed root and course content


Insert this complete L09 clause into the `courses/trustworthy-ai/` course entry, preserving independently approved sibling content:

> Lecture 09 is an 80-minute training-integrity lecture for mixed-background graduate working students (52 main frames, 52 paired notes and 12 optional technical frames): control/stage/goal, clean versus target-conditioned evaluation, provenance versus content validity, bounded 2025 poisoning evidence, detector false flags, and a dated 2026 defense with its residual failure. A fictional supplier decision connects evidence to action. Source: `courses/trustworthy-ai/lec09-poisoning.html`; full map and sources in `courses/trustworthy-ai/OUTLINE.md`.

Remove L09 from any root statement that Lectures03–14 remain the unrevised baseline; retain the actual status of every other lecture. In the root semantic lookup table, add these complete rows with final line anchors supplied by the accepted work report, not by this plan:

| Topic | Location and semantic destination |
|---|---|
| Training-time integrity versus test-time input changes | `courses/trustworthy-ai/lec09-poisoning.html` — S13 p6; control/stage/goal at S18 p8 |
| Clean utility versus target-conditioned success | `courses/trustworthy-ai/lec09-poisoning.html` — S38 p14 and S39 p15 |
| Trusted byte identity is not content truth | `courses/trustworthy-ai/lec09-poisoning.html` — S79 p23 and S112 p24 |
| Detector recall, precision and false-positive cost | `courses/trustworthy-ai/lec09-poisoning.html` — S113 p38 and S114 p39; `lec09tech.html` S125 p9 and S126 p10 |
| Dated code-model defense evidence and limitations | `courses/trustworthy-ai/lec09-poisoning.html` — S116–S120 pp41–45 |
| Optional count, projection and outcome-denominator checks | `courses/trustworthy-ai/lec09tech.html` — S95 p3, S100 p4, S102–S104 pp5–7, S127 p11 |

### Leaf `courses/trustworthy-ai/OUTLINE.md` — index replacements

Replace the L09 lecture-index row with:

| 9 | `lec09-poisoning.html` | Training-data integrity and backdoors: evidence, provenance, evaluation and bounded defenses | **refreshed 2026-12-27** (52 main frames, 80 min, mixed-background graduate working students, concept-first; 52 paired notes; 12 optional tech frames). Motivation-first; one brief ending; no compulsory activity. Six blocks: integrity/threat boundary 1–11 · conditional behavior 12–19 · provenance/LLM evidence 20–31 · defensive signals 32–40 · dated defense 41–46 · supplier decision 47–52. Original 91/91/18 version remains in the immutable pre-refresh archive. |

Replace the L09 technical-index row with:

| `lec09tech.html` | Wk 9 (training integrity) | document versus token rate; conditional target-event denominator; centered-feature projection as a defensive score; qualitative separation assumptions; independent evaluation; detector recall/precision/FPR and removal counts; rebuild outcome definitions | **refreshed 2026-12-27** (12 optional frames, outside the 80-minute core; no poison-crafting objectives, trigger construction/search or attack recipes) |

Replace the L09 bullet in the cross-course historical real-figure list with:

> `lec09` refreshed 2026-12-27: selected BadNets Figure6 plot only, Souly Figure2 left panel, Tran Figure1 raw/representation panels, LockStep Figure2 CS panel and exact Table4/Table5 cells; see the current L09 section. The former BadNets trigger-strip entry is historical, not an active teaching selection; original files remain unchanged for archival/shared use.

### Leaf — complete replacement for `## lec09-poisoning.html`

Retain the literal heading `## lec09-poisoning.html`; the following content replaces everything beneath it up to, but not including, `## lec10-jailbreak.html`:

#### Topic and argument

**Topic:** Training-data integrity and backdoors (80 min; mixed-background graduate working students; concept-first engineering, light optional mathematics, no proofs or compulsory activity). Good ordinary accuracy is not evidence that training was uncompromised. Start with a fictional supplier router, distinguish control/stage/goal, then compare clean utility with the specified target event. A URL is not a snapshot, trusted byte identity is not content truth, and an anomaly is not causal attribution. Dated 2025 small-count evidence and a December2026 code-model defense are taught within their tested conditions. Detection is screening, not verified repair. End with one complete supplier decision and a single short summary.

**Audience/duration update:** This replaces the former mixed-major undergraduate / 90-minute specification. The active target is 52 main frames and 52 paired notes at R1; optional tech has12 frames at R1 outside the core clock. Source survey cutoff: 2026-12-27. No opening contents or section-divider wall.

#### Sections — 52 main frames, 80 minutes

| Section | Pages | Minutes | Stable IDs in order | Key destinations |
|---|---|---:|---|---|
| Integrity and threat boundary | 1–11 | 14 | S01, S03, S04, S05, S11, S13, S14, S18, S20, S25, S26 | Fictional router; training versus input; control/stage/goal; correct labels alone insufficient |
| Conditional behavior and valid comparisons | 12–19 | 13.5 | S34, S36, S38, S39, S40, S43, S110, S111 | Clean utility versus target success; BadNets Figure6; matched controls; anomaly not attribution |
| Provenance and bounded LLM evidence | 20–31 | 18.5 | S49, S50, S51, S79, S112, S59, S62, S63, S64, S65, S72, S75 | URL/snapshot distinction; supplier evidence states; Souly250-document panel; installation versus persistence |
| Defensive signals and false flags | 32–40 | 14 | S78, S77, S80, S82a, S82b, S83, S113, S114, S115 | Access-dependent screening; Tran raw/representation panels; precision/recall/FPR; filtering is not final validation |
| A dated2026 defense and its limits | 41–46 | 9.5 | S116, S117, S118, S119, S120, S121 | LockStep learning dynamics; task recall; residual-failure example; same-run tuning limitation |
| Complete supplier decision | 47–52 | 10.5 | S87, S88, S122, S123, S124, S90 | Incomplete provenance and observed anomaly; hold consequential routing; trusted rebuild and matched retest; one-line ending |
| **Total** | **1–52** | **80** | **52 unique main IDs, paired notes** | **Source → test → decision** |

No divider-line anchors are implied: each block starts with a substantive frame. Parent adds the accepted commit's actual start lines to these semantic destinations during integration.

#### Primary sources and active figure inventory

Definitions/concepts: NIST2025 official taxonomy abstract; Gu/Dolan-Gavitt/Garg *BadNets* v1 (1708.06733v1); Shafahi et al. *Poison Frogs* v2 (1804.00792v2); Carlini et al. *Poisoning Web-Scale Training Datasets is Practical* v2 (2302.10149v2); Souly et al. v1 (2510.07192v1); Hubinger et al. *Sleeper Agents* v3 (2401.05566v3); Tran/Li/Madry v1 (1811.00636v1); Lan/Xu *LockStep* v1 (2612.25530v1). Notes link the exact primary URLs, sections and versions; `figs/lec09-refresh/SOURCES.md` records source hashes, selections and crop/transformation commands. NIST PDF contents are not asserted: only the accessible official abstract is used.

| Active asset under `figs/lec09-refresh/` | Exact selection and scope | Main destination |
|---|---|---|
| `badnets-fig6.png` | BadNetsv1 Figure6, PDFp7 plot only; distinct clean-error and target-failure events, original nonzero axis, no trigger images | S40 p16 |
| `souly-fig2-left.png` | Soulyv1 Figure2, PDFp3 left250-document panel plus full legend; perplexity increase, expected exposure, mean3seeds/min–max, not ASR or CI | S64 p28 |
| `spectral-raw.png` | Tranv1 Figure1, PDFp3 right-column raw-data panel; source counts and clipped count axis | S82a p35 |
| `spectral-representation.png` | Same source, representation panel; different x-scale and conditional separability | S82b p36 |
| `lockstep-cs-dynamics.png` | LockStepv1 Figure2, PDFp7 CS top-left panel plus five-series legend; median geometric-mean token-probability statistic and poison IQR, not sequence-generation probability, correctness or CI | S117 p42 |
| `lockstep-recall.svg` | Exact Table4 PDFp13 LockStep All-row CS/CR/CM recall88.52/90.00/64.81%; zero-origin bars | S118 p43 |
| `lockstep-residual.svg` | Exact Table5 PDFp14 selected CodeT5+ CM/Grammar target-success94.451→18.898%; ten-run mean, exception not overall result | S119 p44 |

`lockstep-data.json` owns those exact table cells. `fixtures.json` owns the explicitly fictional router, detector matrix and document/token counts; `generate.py` writes only the two named table-derived SVGs; `checks/check-lec09-refresh.py` independently validates invariants, inputs, paths and deck mapping. Inline conceptual diagrams are not measured curves. No additional figure asset is implied by the optional qualitative S104 explanation.

#### Notes and optional technical companion

**Notes:** `lec09-poisoning-note.html` has 52 paired articles in exact main-ID/title order, each with its frame budget and Message → Explanation → Details. Details include source links, setup/date/metric/cohort, what is and is not established, and optional technical links. The supplier's missing third snapshot and observed routing anomaly do not establish changed bytes or intent. Its rebuild's18/20correct routes do not imply2/20attacker-target success.

**Tech:** `lec09tech.html` has 12 optional frames, no core minutes: S92 p1 “Integrity metrics: optional detail”; S93 p2 “Why recall alone can mislead”; S95 p3 “Document rate is not token rate”; S100 p4 “Define the target event first”; S102 p5 “Representations change the audit space”; S103 p6 “Projection is a suspicion score”; S104 p7 “Separation is an assumption” (qualitative only); S108 p8 “Evaluate on unseen conditions”; S125 p9 “Recall is not precision”; S126 p10 “Count the removal cost”; S127 p11 “A rebuild changes the measured object”; S109 p12 “Denominators belong to the claim.” Original tech IDs S92–S109 are assigned in a separate ID-only commit before content; new tech IDs S125–S127 do not collide with main.

#### Retired active material and preserved history

The old91-slide/91-note/18-tech audience, 90-minute section table, 24-crop active figure inventory, attack-method tech description and previous rebuild-history paragraphs are replaced by this section, not retained as competing current specifications. Original files and prior source assets remain unchanged in the frozen pre-refresh archive and repository history; no deletion, asset mutation or archive rewrite is authorized.

Retired from active main, notes and tech: Tay mechanism speculation; Clever Hans catalogue; optimized Biggio/Poison Frogs and stamp/relabel/train recipes; actual triggers and physical stop-sign demonstrations; digit-pair heatmaps; live-domain cost or snapshot-timing exploitation; Nightshade/Glaze comparisons; RLHF poisoning payloads; PoisonedRAG texts and scam-contact/propaganda statistics; vulnerable-code/Sleeper payloads; Neural Cleanse trigger search, attack objectives and unselected detector catalogues. Their old figure/table/line references must not survive as active navigation. This is a teaching-scope decision, not a claim the retired studies are invalid.

#### Semantic cross-lecture handoff

| Boundary/reference | L09 destination | Parent-only integration instruction |
|---|---|---|
| L08 test-time input robustness | S13 p6 | Preserve a self-contained contrast; link by semantic destination only after the L08 map is accepted; no perturbation recipe in L09 |
| L07 preference learning | S59 p25 | Distinguish changes learned in training from untrusted evidence encountered at runtime; no L07 rewrite or expansion |
| L13 attacker-controlled runtime instructions | S59 p25; S51 p22 evidence-chain distinction | Runtime retrieved/input instructions belong to L13, not training poisoning; remove stale active L09 retrieval-payload pointers |
| L14 delegated actions | S122 p49 | Fictional routing hold illustrates consequence-aware action boundaries; delegation/agent detail remains L14 |
| Old L09 attack-recipe/trigger references | Retired; concept redirects S18/S26/S38/S79 as appropriate | Do not redirect a request for an attack recipe to an invented substitute; mark archival or retired, preserving the semantic distinction |

No child edits a referring sibling. Parent reconciles accepted semantic destinations once, records any retirement without a direct substitute, and adds actual final line anchors only from reviewed work reports.


## Exact R1 anchor supplement — replace with final accepted anchors after correction

All paths below are `courses/trustworthy-ai/`; `main` means `lec09-poisoning.html`, `note` means `lec09-poisoning-note.html`, `tech` means `lec09tech.html`.

| Root semantic row | Actual R1 destination |
|---|---|
| Training versus test-time input | main S13 p6:115; S18 p8:135 |
| Clean utility versus target-conditioned success | main S38 p14:194; S39 p15:204 |
| Trusted byte identity versus truth | main S79 p23:290; S112 p24:300 |
| Detector denominators | main S113 p38:455; S114 p39:464; tech S125 p9:424; S126 p10:452 |
| Dated defense and limits | main S116 p41:482; S117 p42:491; S118 p43:508; S119 p44:517; S120 p45:526 |
| Optional denominator/projection checks | tech S95 p3:170; S100 p4:195; S102 p5:232; S103 p6:320; S104 p7:362; S127 p11:478 |

| Section | Pages | Minutes | Main opening | Note opening |
|---|---|---:|---|---|
| Integrity and threat boundary | 1–11 | 14 | S01:64 | S01:36 |
| Conditional behavior and valid comparisons | 12–19 | 13.5 | S34:174 | S34:158 |
| Provenance and bounded LLM evidence | 20–31 | 18.5 | S49:260 | S49:248 |
| Defensive signals and false flags | 32–40 | 14 | S78:386 | S78:386 |
| A dated 2026 defense and its limits | 41–46 | 9.5 | S116:482 | S116:488 |
| Complete supplier decision | 47–52 | 10.5 | S87:544 | S87:555 |

| Active figure | Main ID/page/start line |
|---|---|
| badnets-fig6.png | S40/p16/213 |
| souly-fig2-left.png | S64/p28/340 |
| spectral-raw.png | S82a/p35/413 |
| spectral-representation.png | S82b/p36/430 |
| lockstep-cs-dynamics.png | S117/p42/491 |
| lockstep-recall.svg | S118/p43/508 |
| lockstep-residual.svg | S119/p44/517 |

| Tech ID | Page | Start line | Exact R1 title |
|---|---:|---:|---|
| S92 | 1 | 32 | Lecture 9 · Technical Supplement |
| S93 | 2 | 43 | Why recall alone can mislead |
| S95 | 3 | 170 | Document rate is not token rate |
| S100 | 4 | 195 | Define the target event first |
| S102 | 5 | 232 | Representations change the audit space |
| S103 | 6 | 320 | Projection is a suspicion score |
| S104 | 7 | 362 | Separation is an assumption |
| S108 | 8 | 390 | Evaluate on unseen conditions |
| S125 | 9 | 424 | Recall is not precision |
| S126 | 10 | 452 | Count the removal cost |
| S127 | 11 | 478 | A rebuild changes the measured object |
| S109 | 12 | 505 | $N$ |

## Complete semantic inbound/outbound ledger — live versus historical

1. **L14 active English/Korean companions.** Baseline `lec14-agentic-threats-note.html:651,944` and `lec14-agentic-threats-note-ko.html:954,1363` explicitly refer to old L09 p14/p34/p73–75. They distinguish a training-installed model behavior from an output-program backdoor. These are **baseline findings, not instructions to alter the final L14 blindly**. At current pending L14 head `70526310efcbb9b3649cc4a9326908b6a0b866fa`, a search of all `lec14*` files finds no explicit `lec09`/`Lecture 9` pointer. The new English/Korean material has changed. Parent must scan the final accepted L14 files. If the old text is gone, record its retirement; do not reinsert it. If a genuinely live pointer remains, map by meaning: L09 S14 p7:125 (route versus behavior); S34 p12:174 (conditional learned behavior, after source correction); S72 p30:366 and S75 p31:376 (installation/removal/persistence distinction). The former S73/S74 payload/result treatment is retired, not reproduced by those conceptual destinations. Preserve the distinction between a model's learned behavior and a backdoor in one generated program. Historical backups remain unchanged. Actual Korean live companion names include `lec14-agentic-threats-guide-ko.html`, `lec14-agentic-threats-note-ko.html`, and `lec14tech-ko.html`; do not invent a `lec14-agentic-threats-ko.html` target.
2. **Historical Yonsei EN/KO talk citations: preserve, do not remap.** `talks/261202YonseifutureAI/261202YonseifutureAI-note.html:390` and `261202YonseifutureAI-ko-note.html:391` really do contain L09 provenance, namely old pp13–14,34–47. Work-r1 line234 incorrectly says “no lec09 pointer.” `log/2026-11-26-261202YonseifutureAI-overview/evidence.md:3,7` explicitly fixes repository source snapshot B to `467cf0630d25ec9929c9e1e87cea901224637487`; its lecture reuse row at line23 and E18 at lines142–144 bind those references to that historical snapshot. Keep them unchanged and classify them accurately in the handoff; an optional ledger clarification may restate B, but no old-to-new page replacement is appropriate.
3. **Historical governance companion: preserve.** `courses/trustworthy-ai/backup-governance-note.html:101` says Lecture9 poisoning (alongside older neighboring numbering). Its header at lines18–19 explicitly identifies the archival companion. No current page citation needs correction; no historical rewrite.
4. **L10 neighboring-scope pointer.** Baseline `lec10-jailbreak-note.html:163` calls training-data corruption Lecture9; semantically correct. At approved L10 `a118506fd86101bf009143300c924d2da831c39a`, this explicit pointer is absent from the active L10 files. Record removed with the refresh; no remap or reinsertion.
5. **L08 contrast.** L09 S13 p6:115 is the self-contained test-time-input versus training-time contrast. Current pending L08 R2 `136cef7283955ba6bcd040993edf9103a76d8262` has no explicit L09 pointer in its active main/note/tech files. Parent rechecks the final accepted L08, without adding a perturbation recipe to L09.
6. **L07 preference learning.** L09 S59 p25:310 distinguishes learned changes from runtime retrieval; the main note carries minimal tuning context. At approved L07 `cde9b58a11c049fd7355a84bdd26b0b18953ed40`, active L07 files contain no explicit L09 pointer. No L07 expansion needed.
7. **L13 runtime instructions.** L09 S59 p25:310 and S51 p22:280 are the relevant scope/causal-chain boundaries. At L13 `dbc7af75e50eb40a05d1a2f00b0deb30ffb8fa3b`, active L13 files contain no explicit L09 pointer. Parent checks final accepted L13 and retains any valid semantic distinction. Old L09 PoisonedRAG payload examples/counts are retired, not a replacement destination.
8. **Root/course semantic indexes and figure list.** Apply the complete replacement content and exact anchors above, reconciling other child approvals once. Root `OUTLINE.md:84` “Lecture 9” in information theory is a different course and must not be changed. Current L09 outline mentions of related lectures are active scope boundaries; historical 2026-10 rebuild paragraphs move out of the current L09 specification as part of the whole-leaf replacement.
9. **Original archive and old assets.** `backup/2026-12-27-trustworthy-ai/`, historical optional files and old shared figures are unchanged by this child. Preserve them. Retired attack-method/trigger references have no active procedural substitute; mark archived/retired rather than fabricating a semantic redirect.

**Integration acceptance:** rerun a whole-repository text/link scan against the actual integrated final children; classify each hit as active, historical, unrelated or retired. Amend only current semantic pointers, with their final accepted IDs/pages/lines. Child L09 itself edits none of these surfaces. This ledger is complete for the exact snapshots inspected, not a claim that pending sibling branches are approved or immutable.
