# Review r1 — W4 clarity

- Reviewed commit: **47da1a83e0419b797d51cfef49ea7b0eafa66d4b**, exact pushed child-branch head. Includes record `724f220`, content `6c87e4a`, and work report `47da1a8`.
- Baseline: **d7c5d7e4f140d6ff0b1c3eb6ec4f9d94aca39641**.
- Verdict: **revise**. First full review completed; further rounds authorized by C27.
- Next order: **plan-v2.md**. Keep the current argument, 78/29 page map, and 90/40 minutes. No rebuild or new research unit is needed.

## What matters
1. **Keep the expanded application context and proof steps.** Encoder/head roles, observed-label scoring, population averaging, frozen-map evaluation, and the restricted-head comparison now form a teachable sequence. The proofs and historical answers remain on main slides.
2. **Five table pages still exceed the explicit body budget.** These are structural capacity failures, not claims of visible overflow. Remove redundant narration, rather than shrinking, hiding rows in wrappers, or deleting needed assumptions. F01–F05 give bounded fixes.
3. **Repair four small precision/companion issues.** The lecture-note count, underbrace locator, mode-typicality qualification, and affine-boundary qualification need correction (F06–F09). No theorem or teaching-time change follows.

## Request coverage
“Preserved” below means this bounded W4 change does not disturb the existing course implementation; it is not a fresh review of all other folders.

| Comment IDs | Result at this commit |
|---|---|
| C01, C02 | Preserved: W4 remains one week in the 14-week series, with lecture and problem companions. |
| C03 | Done in W4: concepts, examples and complete main proofs retained. |
| C04, C15 | Done: historical M24/M26 problems revisit prior-week typicality; question provenance and solutions retained. |
| C05, C06 | Done: existing narrow scope and depth; no extra theory unit. |
| C07, C10, C11 | Done in W4: information theory repeatedly paired with supervised prediction/representations, not generative-model-heavy. |
| C08, C09 | Preserved: archive and approved course plan unchanged. |
| C12, C13, C14 | Outside W4; other-folder implementations untouched. |
| C16, C17, C18 | Done for this handoff: implemented W4 main/note pairs in the specified topic folder. |
| C19 | Done: all 63 baseline group budgets preserved; 90-minute lecture and 40-minute problem session. |
| C20 | In progress correctly: child commits pushed; parent integration and next-folder teaching remain held. |
| C21 | In progress: full first review complete; correction/recheck round required. |
| C22 | Not triggered: no actual usage-limit event reported or encountered. |
| C23 | Done for this handoff: all three pushed commits and in-review status reported to Albert. Continue per-commit updates. |
| C24 | Substantially done: 45→78 lecture and 18→29 problem pages; F01–F05 still block the density acceptance gate. |
| C25 | Done in W4: fuller application context precedes the formulas/examples; no model-architecture digression. |
| C26 | Substantially done: meaningful hierarchy replaces prose walls; F01–F05 remain explicit capacity violations. |
| C27 | Applied: continue as-needed correction rounds, then the existing sequential closeout/integration gates. |

## Blocking findings — self-contained change requests
All paths below are repo-relative; all page/line locators refer to **47da1a8**, not a moving branch. A title recommendation is wording/design judgment; preserve its semantic content if choosing different wording. No markup, size or spacing prescription is intended.

### F01 — lecture S22a, page 38: remove redundant table framing
- **File:** `courses/infotheory/lectures/02-mutual-information/lecture04-mutual-information.html`, slide begins L767; body L770–782.
- **Type:** design rule. **Blocking:** yes. **[judgment]**
- **Current:** lead sentence + three table rows + loss block + caption = **6**, above the five-element budget. The two-column wrapper does not erase the table's row cost.
- **Fix:** remove L770, “Running joint law, relabelled: label Y (rows), feature T (columns)”. Retain the labelled joint table, both optimum population losses, and the bits-per-example/population caption. The note may retain the relabelling explanation. This leaves five body elements.
- **Reason:** table labels and the established Y/T roles already orient the example; preserve the actual comparison without duplicate narration.

### F02 — lecture S27a, page 47: put the setup in the title
- **File:** `courses/infotheory/lectures/02-mutual-information/lecture04-mutual-information.html`, L905–915; paired note article S27a.
- **Type:** design rule. **Blocking:** yes. **[judgment]**
- **Current:** setup sentence + four table rows + interpretation = **6**.
- **Fix:** title “Two Fair Bits and Parity” → **“Independent Fair Bits and Parity”**; remove L908's setup sentence. Change the final sentence to **“Parity (XOR): Y = 1 iff exactly one bit is 1”**. Keep all four table rows, including the four 1/4 probabilities and Y=U⊕V. Synchronize the note heading/title references.
- **Reason:** independence, fairness and the unfamiliar operation remain explicit, with one table-reading task and five body elements.

### F03 — lecture S27b, page 48: let the factorization state the conclusion
- **File:** `courses/infotheory/lectures/02-mutual-information/lecture04-mutual-information.html`, L919–932; paired note article S27b.
- **Type:** design rule. **Blocking:** yes. **[judgment]**
- **Current:** introductory sentence + four table rows + equation + highlight = **7**; table/equation/highlight combination also violates the explicit capacity rule.
- **Fix:** remove L922, “Each cell equals the product of its marginals:”, and L932's “V alone says nothing about U, and conversely” highlight. Keep the full joint-and-marginal table and the factorization/MI=0 block. Retain the interpretation in the note, phrased as instructor explanation rather than pointing to a removed highlight.
- **Reason:** the title and displayed factorization already communicate independence; five body elements suffice.

### F04 — lecture S37b, page 66: keep the input-only construction, defer its compression takeaway
- **File:** `courses/infotheory/lectures/02-mutual-information/lecture04-mutual-information.html`, L1260–1270; paired note article S37b.
- **Type:** design rule. **Blocking:** yes. **[judgment]**
- **Current:** fixed-map sentence + three table rows + no-test-label sentence + highlight = **6**.
- **Fix:** remove L1270, “Point: a feature can discard input detail irrelevant to this label”. Keep the input-only map, table and no-test-label statement. Prefer title **“Input-Only Feature Matches the Label”**; synchronize the note heading if retitled. Preserve the discarded-detail interpretation in the note and the following S38a/S38b proof, not as another body element here.
- **Reason:** this page establishes how the feature is computed; the next pages establish exactly what information it discards and preserves.

### F05 — problem S03b, page 5: remove the redundant benchmark line
- **File:** `courses/infotheory/lectures/02-mutual-information/problems04-typicality.html`, L142–152; paired note article S03b.
- **Type:** design rule. **Blocking:** yes. **[judgment]**
- **Current:** Given sentence + three table rows + entropy calculation + trailing sentence = **6**.
- **Fix:** remove L152, “Benchmark for both later parts”. Retain the Given/recalled-not-reassigned qualification, every probability/surprisal entry and the complete entropy calculation. Keep any useful benchmark explanation in the note.
- **Reason:** five elements convey the recall without silently making exam part (a) a new assigned task.

### F06 — lecture-note header: correct the companion count
- **File:** `courses/infotheory/lectures/02-mutual-information/lecture04-mutual-information-note.html`, document header L36 (no slide ID/page).
- **Type:** unmet request (companion consistency). **Blocking:** yes.
- **Fix:** **“(45 slides)” → “(78 slides)”**. If a justified extra split changes the actual final count, use that actual count instead.
- **Reason:** the note has 78 matching articles; its header still describes the old deck.

### F07 — lecture note S21a2, page 35: identify the underbrace by its label
- **File:** `courses/infotheory/lectures/02-mutual-information/lecture04-mutual-information-note.html`, L561, article begins L556.
- **Type:** fact (figure/companion mismatch). **Blocking:** yes.
- **Fix:** **“The inner sum (first underbrace on the slide)” → “The inner sum (labelled ‘over Y given t’ on the slide)”**. When identifying the outer sum, use its “over T” label rather than an ordinal if helpful.
- **Reason:** the left/first displayed underbrace labels the outer T average, not the inner conditional-label average. The slide itself is correct and must not be changed to fit the note.

### F08 — problem note S07a, page 11: qualify the typicality claim
- **File:** `courses/infotheory/lectures/02-mutual-information/problems04-typicality-note.html`, L173, article begins L169.
- **Type:** fact. **Blocking:** yes.
- **Current:** “The mode is too probable to be typical: its rate of 1 bit per symbol is below the entropy.”
- **Fix:** replace that sentence with **“For ε < 15/16, the mode lies outside the weak typical window: its information rate 1 is more than ε below H = 31/16. At ε ≥ 15/16, it is inside the window.”** Retain the fixed-n calculation and the existing statement that increasing n does not change this fixed-tolerance test.
- **Reason:** the unqualified sentence contradicts the correctly taught ε=1 answer. The weak boundary is ≤ε, so equality is included.

### F09 — lecture S40a1, page 71: qualify the straight-line explanation
- **Files:** `courses/infotheory/lectures/02-mutual-information/lecture04-mutual-information.html`, L1394; `courses/infotheory/lectures/02-mutual-information/lecture04-mutual-information-note.html`, L1077.
- **Type:** fact. **Blocking:** yes. **[judgment]** for concise wording.
- **Current main:** “Affine threshold: one straight-line boundary s = 0 in the plane”.
- **Fix main:** **“Nonconstant affine score: s = 0 is a straight line”**, or equally short wording with the same qualification. In the note, state that this description requires **(w1,w2)≠(0,0)**; otherwise the predictor is constant. Keep the full affine-threshold family in the displayed definition and subsequent proof.
- **Reason:** zero weights are allowed in that family; their zero set need not be a line. This is a qualification of the helpful background sentence, not a new exclusion or proof unit.

## Decisions on work-r1 deviations
1. **S42 retitle: accepted.** It matches the plan and the recap's teaching point.
2. **Problem S13 highlight “=”→“≤”: accepted and correct.** The triangle inequality bounds absolute information deviation by the weighted frequency deviation; it is not generally equality. Keep the revised sign.
3. **Short qualifiers:** “one fixed encoder” on S34a is accepted. The finite/discretized qualifier is accepted; it is actually on **S34b, page 61**, not S35b as the deviation list says. The straight-line explanation on S40a1 is useful but needs F09's nonconstant qualification; do not silently exclude constant heads from the following proof.
4. **Text moved to notes in S03b/S07a and problem S08b: accepted.** Main still gives encoder/head roles and training context, the marginalization operation, and the explicit one-type-not-whole-typical-set caveat. The moved detail does not replace an essential main proof or assumption.
5. No change to argument, scope, source set or teaching time. Plan-v2 amends only the listed slide/companion details. No preference-only finding starts this round.

## Independent checks and scope
- Exact git diff and local/GitHub REST head checked. Before updating reviewer living files, all eight authorized reviewer copies matched. Only four W4 HTMLs, four authorized OUTLINEs and permitted log records changed; all other teaching, archive, canonical sources, checks and shared scripts/reference files are unchanged.
- Read **all 107 main slides and all 107 paired note articles**. Inspected every main page live and in PDF print output; no deck overflow, overlap, KaTeX failure or footer collision found. Capacity findings above remain failures even though those pages fit geometrically. Contact-sheet edge artifacts were checked against individual PDF-page images and are not deck defects.
- Both note documents checked at a 430px viewport with **415px actual content width**: document scroll width415, zero math scrollers, zero out-of-bounds body elements, zero KaTeX errors. The work report's larger document-scroll measurement was not reproduced.
- All four HTML lints, `check-w04.py`, and the four scoped outline lints pass. Scoped outline results: zero stale pointers and zero warnings. This is not a new whole-repository lint claim.
- Unique/ordered paired IDs: **78 lecture +29 problem**. Every one of the **63 baseline group budgets** matches; totals90/40, including protected student-work pauses2+2+1.5minutes. Full course inventory on this child commit is **987 pages =671 lecture +316 problem**, with all28 main/note ID sequences paired.
- All26 W4 leaf section/proof boundary entries independently checked against actual slide divs/closing divs; root W4 proof pointers and authorized W1 status refreshes agree. L01 cross-deck CE/Gibbs locators now point to the finalized first-folder slides; the deferred W4 locator obligation is satisfied.
- Numerical statements/proofs checked against E02–E08 and the existing source/check files: finite-law entropy/MI and log-loss identities, DPI/equality, parity/head bounds, 16-value ceiling, mode/type calculations and strict strong→weak proof. F08/F09 are bounded wording exceptions recorded above.

## Next handoff
Copy this review and plan-v2 unchanged, refresh the authorized living records, fix F01–F09, and send exact pushed work-r2. Report each finding's disposition and any actual mapping deviation. Next review is changed slides/notes and neighbours, plus IDs/timing/pointers/protected-diff checks. Parent remains at d7c5d7e; no integration, next-folder build, new PR or merge is authorized by this revision order.
