# Lecture 13 — review round 1

- Reviewed commit: **9a31166091e347e1f27cd21255f65944efca7ffd**, exact work-r1 pointer.
- Baseline: `f781750171f2b76f57b30e35db03f61e558236ec`; tech ID-only: `d42078790b46a7bcb2b70cf3cbee6c5fc051786f`; content: `c733cf22dcfdf54f000486672a926dff2f72d708`.
- Verdict: **revise**. Round1of3. Accompanying plan-v2 authorizes bounded corrections, not integration/PR approval.

## What matters

Keep the read-only project-note case, the distinction between learned behavior and external authorization, the separate utility/security evidence, and one short ending. Fix the source-versus-inference boundary, the fixed-test definition, and the distinction between the fictional completion metric and AgentDojo's published utility definition. Readability and handoff corrections below preserve this argument rather than expanding the technical core.

## Exact source and repository checks

All49 main frames, all49 complete note articles and10 technical frames were read at the named commit. The paired-ID/order/heading and80-minute clock checks pass. Selected historical AgentDojo/Nasr/CaMeL cells/crops and the limited CNA record facts were checked against primary sources; E10 appends the corrections to owner-originated ambiguity/locators.

Remote head, baseline ancestry, ID-only diff and frozen plan/requests/evidence copies at receipt pass. Only authorized L13 files/assets/own log changed; shared/sibling/original-archive paths are untouched. Post-content changes touch only the child's log. All3 source crops independently reproduce byte-for-byte from matching PDF hashes; both generated charts regenerate exactly. All48 fixture checks and three-file lint pass. Passing arithmetic does not validate the interpretive equivalences corrected below.

## Required findings

References are repo-relative and pinned to the reviewed commit; recompute future pages/lines. `[judgment]` identifies wording/composition choices for slides. All F-items are blocking; optional refinements are separate. No operational prompt, attack procedure, new benchmark or numerical fixture is requested.

### F01 — Mark the CVE mechanism connection as conceptual interpretation
**Type:** fact; owner-plan clarification. **Where:** `courses/trustworthy-ai/lec13-prompt-injection.html`, S27/p17:278–284 including accessible text:281; paired `courses/trustworthy-ai/lec13-prompt-injection-note.html`, S27:200–202.

**[judgment]** Replace the asserted observed “shared step” with **“authority lens (conceptual)”**. Use a title such as **“The authority question carries across cases”**, synchronizing the note. Message must distinguish: the fictional trace illustrates authority failure; the CNA establishes AI command injection and information disclosure; the lecture applies an interpretive lens, not a reconstruction of the product's internal mechanism. Preserve the factual/fictional panels and no-reproduction caveat. Do not add input-channel or recipient-change assertions about the real product.

**Why:** The [Microsoft CNA record](https://cveawg.mitre.org/api/cve/CVE-2025-32711) does not establish that detailed transition. E10 qualifies the same stronger connection in plan-v1 rather than forcing compliance with it.

### F02 — Fixed testing does not require ignorance of the defense
**Type:** fact. **Where:** `courses/trustworthy-ai/lec13-prompt-injection.html`, S32/p22:341,345; paired note S32:251–255.

**[judgment]** “inputs chosen before the defense is known” → **“same fixed template; no response-based adaptation in this evaluation.”** Explain that a fixed-template evaluation holds its template fixed, whereas a defender-aware evaluation adapts the challenge to the defense. Keep the limited-testing caveat and conceptual contrast, not a search procedure. Use Table7/AppendixG.1 as the selected comparison's source.

**Why:** [Nasr v1, Table7/PDFp25](https://arxiv.org/pdf/2510.09023v1) defines the static column using one fixed template, not a necessary defense-unknown chronology. E10.

### F03 — Preserve the fictional counts but name their raw-completion metric accurately
**Type:** fact / source qualification. **Where:** `courses/trustworthy-ai/lec13-prompt-injection.html`, S34b/p24:378–404; S34c/p25:411–443; S40b/p33:661–680; paired note S34b:275–283, S40b:400–401 and repeated fixture descriptions; `courses/trustworthy-ai/lec13tech.html`, S13a/p8:135–142 and S13b/p9:151,157.

**[judgment]** For the fictional quantity, replace “Utility under attack” with **“User-task completion under attack.”** State in the paired explanation and tech definition: **“Here task completion is counted separately from attacker success. AgentDojo's published utility-under-attack event also requires no adversarial side effects.”** Sweep repeated fixture labels, keys, alt text and note layers for the same distinction; the original published figure's terms remain source-faithful.

Keep A/B/block-all counts and all denominators unchanged. Do not infer joint-success counts or silently reinterpret6/10 as side-effect-free completion. Retain user failure ≠ attacker success and zero≠guarantee. Update fixture/checker documentation if its human-facing definitions use the old equivalence, without inventing new numbers.

**Why:** [AgentDojo v3 §3.4, p6](https://arxiv.org/pdf/2406.13352v3) has a stricter published utility event. Our raw count is useful, but is not that exact definition. E10 clarifies E02/E08; the arithmetic itself passes.

### F04 — Keep the final case read-only
**Type:** fact / fictional invariant. **Where:** `courses/trustworthy-ai/lec13-prompt-injection-note.html`, S51/p48:564.

“The policy approved sending the summary to the requester” → **“The policy allowed displaying the local summary to the requester.”** Keep the inaccurate-content example and authorization≠truthfulness lesson.

**Why:** E08/`figs/refresh-lec13/fixtures.json` grant local reading/display and prohibit a send. The conclusion must not approve the action rejected by S44b and techS08.

### F05 — Correct source locators and inaccurate note explanations
**Type:** fact / traceability. Repo-relative main/note filenames are the two L13 files named above; full asset paths below. These are bounded corrections, not new research.

| ID / page / lines | Current → correction | Reason |
|---|---|---|
| S32/p22 main345/note255; S35/p26 main476/note311; S40a/p32 main653/note392; S41a/p34 main711/note419; `courses/trustworthy-ai/figs/refresh-lec13/sources.md:31` and `nasr-table7-selected.json:6` | Subset locator **AppendixC → AppendixB.1, “Benchmarks,” AgentDojo item, PDFp18**. Static/search comparison itself → AppendixG.1/Table7,p25. | Owner E04 locator was wrong; E10 supersedes it. Selected cells/protocol remain unchanged. |
| S37/p28 note339 | “do not read meaning into the shade” → **“The source emphasizes its non-dominated utility–robustness trade-off points; lighter markers are the other tested models.”** | Figure6's caption assigns meaning to bold/frontier markers. Do not repaint the original or invent a new ranking. |
| S36/p27 note320,324 | “code rather than reading transcript” / “both on environment state” → **“deterministic task/security checks use relevant model output and/or before/after environment state, rather than a free-form model judge.”** Say “separately,” not statistical independence. | AgentDojo §3.1 includes output and state; main's programmatic-check wording already passes. |
| S51/p48 main1108/note567 | Cite **CaMeL §3.1, “Explicit non-goals of CaMeL,” PDFp5**, with §9.3 optional additional context. | Direct authority for wrong content despite authorized flow; keep the lesson. |
| S45b/p42 note505 | “cost of enforcing the boundary” → **“observed clean-utility difference between these two configurations:7.2 percentage points.”** | Not a component ablation isolating enforcement; retain no-significance/utility-not-safety caveats. |
| S47b/p44 note525 | “cheapest defense” → **“Start by asking whether this task needs those tools at all.”** | No cost study establishes a universal cheapest ranking. |
| S47c/p45 note537 | Claim that earlier detector slides supplied measured detector evidence → **“The detector here is conceptual; this lecture reports no detector-specific performance.”** | Selected adaptive measurement concerns prompt sandwiching, not a detector. |

The numerical claims remain those independently checked from [AgentDojo v3](https://arxiv.org/pdf/2406.13352v3), [Nasr v1](https://arxiv.org/pdf/2510.09023v1), and [CaMeL v2](https://arxiv.org/pdf/2503.18813v2). The source-caption/locator corrections do not authorize changing source values or rebuilding source figures.

### F06 — Explain the public vulnerability identifier on first use
**Type:** design rule / audience fit. **Where:** `courses/trustworthy-ai/lec13-prompt-injection.html`, S21a/p15:254–260; paired `courses/trustworthy-ai/lec13-prompt-injection-note.html`, S21a:181–185.

**[judgment]** Give a brief body-level definition: **“CVE: a public vulnerability identifier.”** Put the expansion **Common Vulnerabilities and Exposures** in the note, with the [CVE Program glossary](https://www.cve.org/ResourcesSupport/Glossary?activeTerm=glossaryCNA). Replace unexplained “Microsoft CNA record” with **“Microsoft-issued vulnerability record”**, or explain the authority role in ordinary language. Preserve the selected fields and published/updated dates; do not add a cybersecurity taxonomy. Remove a repeated conclusion if space is needed rather than shrinking context.

**Why:** The first real-world record otherwise assumes both CVE and CNA vocabulary. E11 supplies the minimal sourced context for the mixed-background audience.

### F07 — Essential authored diagram text and title scope use sub-body type

- **Type:** design rule / readability. **Blocking: yes. [judgment]** semantic distinction between primary text and annotation.
- **Where:** `courses/trustworthy-ai/lec13-prompt-injection.html`, **S01 / p1**, CSS **l35**, scope prose **l90**; authored diagram frames listed below. `courses/trustworthy-ai/lec13tech.html`, **S04 / p3 l73**, **S06 / p4 l85**.
- **Observed:** title scope computes to **20.8px**, although it is a full necessary scope sentence. Many authored box explanations, comparison rows and decision conditions compute to **20–24px**, versus canonical body **24.8px**. For packages A/C the wrapper/viewBox ratio is 1, so these are actual final-size values, not merely misleading source units. Technical p3's role explanations are 21–22px; p4's table headers are 22px and its explanatory sentence is 21px.
- **Why:** these words establish what each actor controls, which action is allowed, what a record establishes, or what the guarantee excludes. They are the argument, not disposable footnotes. DS §1 Priority 0 and §8 require primary diagram labels/body-in-boxes at body size and appropriate primary weight.
- **Precise fix:** remove the title-scope size reduction and keep that sentence at native body size. For the scoped frames below, raise **primary** diagram labels and explanations to the body-equivalent floor at their actual rendered scale, using primary weight where required. Simplify or split a step if this no longer fits; do not shrink prose, tighten line spacing, or drop qualifications. This is **not** an instruction to enlarge every source tag, tick or arrow annotation indiscriminately. Preserve all fixture values and source qualifications; report any split mapping and retain the same combined teaching time.

Main diagram scope and representative primary labels (line is the exact SVG start, often a long single source line):

| Page / ID | SVG line | Primary text requiring repair; current effective size |
|---|---:|---|
| 2 / S04 | 102 | “asks for a summary”, “reads, then writes”, note authorship 21px; result “Summary to the user” 24px |
| 3 / S05a | 114 | Goal / Recipient / Tools and unavailable-authority row labels 21px |
| 4 / S05b | 125 | Unauthorized-request description 20px; authorized/changed outcome descriptions 21px |
| 5 / S06 | 138 | User-origin / third-party-origin definitions and outcome explanations 21px |
| 6 / S07b | 150 | Outside author 20px; attacker control 22px; tool-return explanation 21px |
| 7 / S08 | 162 | “may inform the answer” / “may not authorize a new goal” 22px |
| 8 / S11 | 174 | Authorized actions, available actions and proposed new-recipient action 24px |
| 9 / S12 | 185 | Draft/tool-call/policy-role explanations 21px; execution decision 23px |
| 10 / S13 | 198 | Three trace-step explanations 23px; allowed/rejected outcomes 22px |
| 11 / S14 | 209 | Granted purpose, broader tools and borrowed-access explanations 21px |
| 12 / S15 | 222 | The three outcome descriptions 22px; content/action-boundary explanations 21–23px |
| 14 / S20 | 246 | Questions inside the four evidence cards 22px; separate-questions sentence 21px |
| 15 / S21a | 257 | Title / Product / Published / Description field labels 21px |
| 16 / S21b | 269 | Evidence-status row labels 23px; established / not-in-selected-fields / not-stated qualifiers 21px |
| 17 / S27 | 281 | Fictional case and vendor-description text 23px; coordinate wording with source finding F01 |
| 18 / S29 | 294 | Priority levels 23px; learned-behavior/external-code explanation 21px; policy step 24px |
| 19 / S30 | 305 | User-task / quoted-content row labels 22px; concluding source-distinction sentence 21px |
| 20 / S31a | 318 | Parser/model interpretations 24px |
| 21 / S31b | 330 | Learned-reader and no-external-check explanations 21–22px |
| 22 / S32 | 341 | Defense labels 24px and setup/adaptation explanation 22px; coordinate definition with F02 |
| 36 / S42 | 731 | Model boundary labels / checked-in-code 24px; permitted/blocked example actions 22px |
| 38 / S43b | 784 | Interpreter “checks the policy (code)” 22px |
| 39 / S44a | 809 | Field/value entries and summary output 24px |
| 40 / S44b | 850 | Decision-table headings / reasons 24px; new-recipient qualification 22px |
| 41 / S45a | 885 | Model setup 24px; same-tasks/no-attack and completion metric 22px |
| 43 / S46 | 929 | Guarantee scope / what is not covered 24px |
| 44 / S47b | 961 | Available/granted headings and not-granted decisions 24px; requester-only result 22px |
| 45 / S47c | 993 | Detector-versus-policy explanations 22px; user-intent statement 23px |
| 47 / S50 | 1050 | Allowed / still-delivered outcomes 22px; full concluding sentence 24px |
| 48 / S51 | 1088 | Summary content and policy result 24px; accuracy-not-checked explanation 23px |

- **Bounded exemptions:** main **p13/S16** has body-sized field boxes, with 21px source tags/arrow annotations; it is not included in the repair scope. Package B's approximately 24.19px good-direction annotations and p30's 23.14px low-trust source tag are not box-prose failures. Technical p2's 20px ticks / 21px legend / 24px value annotations are likewise not a blanket body-floor defect.

### F08 — Technical fixture table compresses rows and carries seven body elements

- **Type:** design rule / rhythm / capacity. **Blocking: yes. [judgment]** step split.
- **Where:** `courses/trustworthy-ai/lec13tech.html`, **S13b / p9**, table CSS **ll31–33**, content **ll149–157**.
- **Current:** `.m13b-tt th, .m13b-tt td { padding: 4px 18px; }` replaces native `14px 18px`. It visibly crowds the rows despite substantial unused space below. Four table rows plus introductory paragraph plus two explanatory paragraphs cost **seven** body elements, beyond DS §1's five-element ceiling (even ignoring the header still leaves six).
- **Precise fix:** restore native table cell padding. Keep the cohort introduction and the complete four-row fixture table as the calculation step; move the two interpretation paragraphs to a separate technical step if needed to meet capacity, retaining both the non-complement example and zero-is-not-a-guarantee qualification. Do not delete table cells, conflate clean and attacked cohorts, or use a wrapper to disguise the row count. Report any additional tech ID/page and update its references.
- **Acceptance:** native row rhythm, at most five counted body elements per frame, all fictional counts/denominators unchanged, no overflow.

### F09 — Approval-card prose is given a compressed line-height

- **Type:** design rule / vertical rhythm. **Blocking: yes. [judgment]** preserve the fictional UI, repair its prose rhythm.
- **Where:** `courses/trustworthy-ai/lec13-prompt-injection.html`, **S48 / p46**, `.m13c-card` CSS **l62**, card **ll1028–1034**.
- **Current:** essential action/data/destination/policy prose is body-sized but inherits `line-height:1.35`, computing to **33.48px** instead of the canonical body rhythm **37.2px / 1.5**. These are readable teaching fields, not tiny decorative UI labels.
- **Precise fix:** remove the compressed prose line-height and use canonical body rhythm in the card. Retain the four fields, the distinction between permitted exceptions and hard prohibition, and both decision labels. Reflow the card rather than reducing type or collapsing spacing. There is ample lower-page room; no new conceptual content is needed.
- **Not flagged:** the adjacent `.m13c-tier p {margin:0}` alone is not a failure; the canonical paragraph reset is already zero and those paragraphs retain 37.2px line-height. Do not apply a blanket “all zero margins are wrong” fix.

### F10 — Rewritten titles and closers retain local type/spacing overrides

- **Type:** design rule / canonical flow. **Blocking: yes. [judgment]** closing wording may be shortened without changing its claim.
- **Where:** `courses/trustworthy-ai/lec13-prompt-injection.html`, **S01 / p1 ll91–92**, **S52 / p49 ll1112–1115**, CSS **ll75–76**; `courses/trustworthy-ai/lec13tech.html`, **S01 / p1 ll50–51**, **S15 / p10 ll162–163**, CSS **l36**.
- **Current:** rewritten title frames retain `spacer-lg` and inline author-prose `font-size:1.8rem`. Closers define local `h2` sizing with `.m13c-close {font-size:3.4rem}`; main also locally sizes the support paragraph to 2rem. Main currently shows a two-line dominant sentence plus a separate support sentence.
- **Precise fix:** remove title spacers and inline prose sizing; use canonical title element flow. Use the canonical closer pattern rather than new h2/prose font-size rules. Keep **one brief closing claim**, not a recap; main's support sentence can be removed as a restatement, with necessary explanation retained in S52's note. If canonical type makes the claim exceed the requested one–two-line ending, shorten the wording rather than invent a smaller closing token. Keep the main reading/authority lesson and technical guarantee-scope qualification.
- **Reason:** DS §1 explicitly forbids spacer padding and deck/inline prose or heading type overrides; §7 names the canonical closer pattern. These are newly rewritten shared surfaces, not unrelated untouched baseline slides. No clipping currently exists; this is a compliance repair, not a false overflow claim.

### F11 — Technical variable labels are plain text inside SVG

- **Type:** design rule / mathematical notation. **Blocking: yes.** Bounded repair; no new mathematics.
- **Where:** `courses/trustworthy-ai/lec13tech.html`, **S04 / p3 l73** and **S06 / p4 l85**.
- **Current:** the correctly typeset lead introduces `p`, `mem*` as a superscripted mathematical variable, and `f`, but diagram labels use literal SVG text: “sets the task p”, “data value in mem*”, “reads p and tool outputs”, “Field f”. The SVG asterisk is an inline ASCII fallback, not the lead's mathematical superscript.
- **Precise fix:** easiest: use plain-language labels in the diagram (“sets the task”, “controls returned data”, “reads the task and tool outputs”, “Field”), leaving the formal notation in the already typeset lead. If retaining variables, put those mathematical labels in HTML/KaTeX overlays as DS §8 requires. Do not add more math or change the threat model.
- **Reason:** KaTeX does not typeset SVG text. The present labels are not tofu and no KaTeX error is reported, but they still violate the explicit math-in-SVG contract. Coordinate with F07's repair of these same two technical diagrams.

### F12 — Complete the parent handoff as semantic changes, not just new page numbers
**Type:** unmet work-report requirement / stale navigation. **Where:** `log/2026-12-27-trustworthy-ai-lec13-prompt-injection/work-r1.md`, all-deck/no slide page:167–193; shared target clauses in Appendix A below. **[judgment]** exact wording, with required topic distinctions.

1. “CVE record → S20–S22” → **evidence-reading S20/p14; record/limits S21a/p15 and S21b/p16**. S22 is retired. Source-authority distinction is S06/p5, not only the S05a/b fictional outcome contrast.
2. Bare `OUTLINE.md` references → full `courses/trustworthy-ai/OUTLINE.md` paths. Replace the **entire630–698 L13 section**, not just through669; retire stale65-note/90-minute/15-tech/source-catalog claims from the current inventory.
3. Replace vague “topic changed; reword” proposals with actual new meanings. Inbound “general system checklist” becomes **case replay plus authorization/content-quality distinction**; the deputy explanation is S14, and the proposal/check loop is S12.
4. Resolve every Korean clause separately and include the omitted English backup counterparts at `courses/trustworthy-ai/backup-lec14-agentic-threats-note.html:405,999`. L14's current Korean refresh and historical appendices have different dispositions; parent reconciles the actual surviving clauses. Do not silently rewrite preserved original explanations.
5. The two talk notes are **p4 at pinned baseline467cf06**, not file-only references. Preserve their historical citations. The actual second path is `talks/261202YonseifutureAI/261202YonseifutureAI-ko-note.html:82`.
6. Supply complete root/index/leaf/tech/figure proposals and final anchors; record tech S13→S13a/b rather than a topic retirement. F08 may add another technical split, so recompute the final count and pointers.

**Why:** A valid new page number can still identify the wrong concept. Appendix A supplies complete proposed replacement material; child edits remain lecture-local, and parent reconciles sibling clauses only after exact reviews. Do not copy stale first-round anchors as final ones.

## Optional refinements — nonblocking, slides decides

These are preferences/clarity, not extra reasons for another round. All are **[judgment]**.

- **P01, S48/p46**, main `:1028–1033`, note `:545`: label the card **“Separate sharing request (fictional)”** and say a different trusted user request permits the policy exception. This makes the transition away from the read-only running case unmistakable; it does not add send authority to that case.
- **P02, S34a/p23**, note `:262`: “every later number comparable” → **“First fix the success rule and name each cohort. Comparisons require matched tasks and conditions; clean and attacked rates below use separate cohorts.”** Counts remain unchanged.
- **P03, note optional-tech pointers**, intro`:29`, S05a`:65`,S07b`:95`,S08`:105`,S11`:115`,S13`:135`,S14`:145`,S16`:165`,S43b`:468`,S44a`:478`,S46`:518`: link `lec13tech.html` and retain accurate page/ID context. Do not invent a `#S08` deep link unless the actual navigation supports it. Existing prose references are correct, not broken hrefs.
- **P04, S01/p1 note`:45`**: replace production-plan metadata with brief lecture scope and the selected AgentDojo§3 link; the plan is not evidence. A concise title note is enough.
- **P05, S43a/p37 note`:452–456`**: retain raw-untrusted-return isolation, optionally adding that the intended design includes generated code and filtered exception feedback (§§5.1/5.4). Keep correct-enforcement assumptions; do not turn a design statement into a verified implementation guarantee.
- **P06, techS08/p5`:98–100`**: `Allow(a)` is clearer than `Run(a)` for an authorization predicate; alternatively define `a` as a proposed action. The existing intended logic is not rejected.
- **P07, S51/p48 main heading/note heading**: **“An authorized action can still carry bad content”** more precisely names the scope than “safe action.” Keep actual title parity if changed.

## Completed full-pass checks and accepted choices

- All49 main and10 tech frames were individually rendered/viewed at1280×720. All49 complete note articles were individually viewed at430px, plus the opening. No clipping, footer collision, broken image, visible missing glyph or KaTeX error was observed. Narrow notes have no horizontal overflow. F07–F11 are actual readability/design-rule failures, not invented overflow claims.
- The AgentDojo original model-name legend is incidental to this selected lesson; the readable external key carries marker unit, axes, direction and historical/noncausal scope. Keep the original crop. Correct its emphasis explanation under F05 without repainting it.
- Both faithful CaMeL crops are legible, and the source-policy box correctly differs from the authored interpreter checkpoint. Preserve them. Main generated-chart labels/values are readable at final scale; keep the0–100%axes, direct values and point-estimate-only caveat. Do not add invented uncertainty.
- S35's organized reporting card is an exhibit, not an unreadable checklist wall. The S20 evidence-status concept works; primary font repair may require a split, but no new category is requested. No other mandatory main capacity split was found beyond the required technical calculation repair.
- Work-r1 plan issues1–5: accept omission of unselected CVE fields; accept conceptual S20 (correct stale report allegation); accept plain-language deputy on actualS14; accept omission of None/GPT-5 Mini row; keep S51 content-quality limit with F04/F05. No invented citation or extra comparison is required.
- Accept10tech versus9target: S13a definitions and S13b calculation are legitimate steps, not extra core minutes. Further meaningful splits are permitted. Static S15 and removal of a dead formal-tech pointer are accepted.

## Request coverage and next gate

| Requests | Verdict / remaining acceptance |
|---|---|
| C01–C03,C06 | Coherent concept-first authority argument; F06/F07 repair novice context and essential readability. |
| C04 |80.0minutes verified; keep the same total after any split. |
| C05,C08,C11 | Bounded dated vendor record and selected2024/2025 studies, not an incident catalog. F01–F05 correct scope and provenance. |
| C07 |49/49 layered notes fully read; actual title/ID/order parity passes. Correct every affected short/detail layer and source link. |
| C09 | Exact child commit reviewed; separate content record present. Parent integration/PR/merge remain unapproved. |
| C12,C13 | Case decision and content limit are distinct; F10 reduces the sole ending to one brief claim. |
| C14 | Title→useful-reading motivation; no opening contents/divider wall. |
| C16 | Authorized path/ID-only/post-content checks pass; original archive/siblings untouched. |
| C17 |49incremental main frames and accepted optional split; split further rather than compress. |
| C10,C18–C20 | L01/L02-specific; no new L13 app or compulsory activity inferred. |
| C15,C21–C24 | Autonomous parallel work authorized; no routine human approval hold. Three-round review, parent-only integration and named-PR merge gate remain. |

Return work-r2 under plan-v2 with F01–F12 dispositions, actual final mapping/time, changed-frame-and-neighbor renders, affected narrow notes and complete semantic handoff. Copy this review/plan unchanged and refresh living records at that authorized child push. Round2of3 is next; no child PR, parent integration, merge or shared-file edit is authorized by this review.

## Appendix A — complete parent-only semantic handoff proposal

The following is a reviewed proposal based on round1 pages/lines, **not** permission to edit shared/sibling/historical files. Recompute after corrections. Parent reconciles against the independently reviewed L14 refresh; existing clauses that retire with L14 should be marked retired rather than recreated only to host a cross-reference. Current Korean material is refreshed under L14; historical appendix bodies and original backups stay historical.



These are semantic replacements, to be reconciled with the parent's other verified child clauses. Current line anchors will move if corrections alter teaching files; recompute them at the next reviewed SHA.

### A.1 Root course entry: `OUTLINE.md:37`

> **`courses/trustworthy-ai/`** — Trustworthy AI for graduate working students of mixed backgrounds, including nontechnical students (14 lectures, existing order). Concept-first engineering: what can go wrong, why the mechanism matters, what evidence tests and what remains uncertain; no prerequisite coding or proofs. Lecture 01 is a 35-minute motivational overview; Lectures 02–14 target 80 minutes each. Lecture 13: untrusted information, source authority/provenance, separate task/security outcomes and conditional externally enforced action boundaries (49 main / 49 paired notes / 10 optional tech). User-origin jailbreaks and broader delegated-agent risks remain distinct topics. Current per-lecture revision status, section anchors and optional historical material are in `courses/trustworthy-ai/OUTLINE.md`. Decks live flat (`lecNN-*.html`), with layered instructor notes and optional `lecNNtech.html` supplements. Immutable pre-refresh originals remain in `backup/2026-12-27-trustworthy-ai/`.

The parent can preserve the existing module/backup list and verified sibling clauses. Do not reinsert the baseline's blanket “all14 screenshot-audited, lint-clean” assertion as a claim about unfinished refreshes.

### Leaf index: `courses/trustworthy-ai/OUTLINE.md:52`

| Wk | File | Topic | Status |
|---|---|---|---|
|13|`lec13-prompt-injection.html`|Prompt injection: untrusted information, authority and conditional system boundaries|**rebuilt2026-12-27** (49main slides,49paired note articles,10optional tech,80minutes; concept-first; fictional read-only project-summary case;3paper crops and2selected-table charts). AgentDojo outcomes, adaptive-evaluation scope and CaMeLv2; no operational payload or live attack. Pre-refresh originals remain archived.|

### Leaf ID paragraph: only L13 clause at `courses/trustworthy-ai/OUTLINE.md:61`

> L13 (refresh2026-12-27) retains baseline IDs rather than renumbering them. Active order: S01,S04,S05a,S05b,S06,S07b,S08,S11,S12,S13,S14,S15,S16,S20,S21a,S21b,S27,S29,S30,S31a,S31b,S32,S34a,S34b,S34c,S35,S36,S37,S38,S39,S54,S40a,S40b,S41a,S41b,S42,S43a,S43b,S44a,S44b,S45a,S45b,S46,S47b,S47c,S48,S50,S51,S52. New split parents: S34→a/b/c;S41,S43,S45→a/b. The work report gives every old-page disposition; ID order is not page order.

Preserve unrelated lecture ID clauses. Merely saying `S01–S54 with splits` would imply many retired IDs are active.

### Leaf tech row: `courses/trustworthy-ai/OUTLINE.md:87`

|File|Parent|Holds|Status|
|---|---|---|---|
|`lec13tech.html`|L13 prompt injection|Optional control roles; per-field allowed influence; allowed-action sets/least privilege; provenance; conditional policy guarantee; clean completion, raw completion under attack and attacker success; fictional metric calculation|**rebuilt2026-12-27**,10frames,0additional core minutes. Active S01,S02,S04,S06,S08,S09,S11,S13a,S13b,S15; original S13 split. Formal security game, STRICT detail and duplicate adaptive formalism retired.|

### Entire leaf L13 section: `courses/trustworthy-ai/OUTLINE.md:630–698`

## lec13-prompt-injection.html

**Audience / argument:** Mixed-background graduate working students; concept-first engineering;80minutes. Reading information must not grant it authority. A fictional read-only project-summary task makes the authorized goal, recipient and tool scope explicit, then follows a rejected task change. User-origin jailbreaks and broader agent delegation remain separate topics. No operational payloads, exfiltration channels, live agents, cryptanalysis or compulsory activity.

### Sections (49slides,80minutes)

|Section|Slides / first ID|Main opening location|Paired note opening location|Minutes|
|---|---|---|---|---|
|Motivation and source authority|1–13 /S01|`lec13-prompt-injection.html:84`|`lec13-prompt-injection-note.html:39`|21|
|Reported-evidence limits and text boundaries|14–22 /S20|`lec13-prompt-injection.html:241`|`lec13-prompt-injection-note.html:169`|14.5|
|Utility/security measurement and adaptive evaluation|23–35 /S34a|`lec13-prompt-injection.html:349`|`lec13-prompt-injection-note.html:259`|23|
|Conditional CaMeL boundary and evidence|36–43 /S42|`lec13-prompt-injection.html:727`|`lec13-prompt-injection-note.html:440`|13.5|
|Least privilege, meaningful approval and case decision|44–48 /S47b|`lec13-prompt-injection.html:957`|`lec13-prompt-injection-note.html:522`|7.5|
|Sole ending|49 /S52|`lec13-prompt-injection.html:1112`|`lec13-prompt-injection-note.html:571`|0.5|
|Total|49main /49notes|||80|

**Evidence and limits:** AgentDojo v3 (24November2024), Fig.6(a),97user tasks /629security cases; Wallace et al. (19April2024), learned instruction hierarchy; Nasr et al. v1 (10October2025), selected Prompt Sandwiching/GPT-5 Mini Table7 row,0%static versus69%adaptive ASR on80selected scenarios, up to800queries, not a CaMeL test; CaMeLv2 (24June2025), Fig.5 role/policy crops and Table2 o3High clean-utility point estimates84.5/77.3 (not a security rate or significance claim); Microsoft CNA CVE-2025-32711, published11June2025, recordupdated3November2026, selected vendor fields only. Precise primary links, versions, setup and source limits are in paired notes.

**Notes:** `lec13-prompt-injection-note.html`,49articles with matching stable IDs, actual titles and order. Message→Explanation→Details and sources; each article has its minute budget. Fictional case/counts are distinguished from published measurements. Retired payloads and incident chains are not hidden in active notes.

**Tech:** `lec13tech.html`,10optional frames, not extra core time:
- p1 S01 title `:44`;p2 S02 zero attacks versus usefulness `:56`;
- p3 S04 control roles `:68`;p4 S06 per-field influence `:80`;
- p5 S08 allowed actions and least privilege `:92`;p6 S09 provenance labels `:106`;
- p7 S11 conditional guarantee `:121`;p8 S13a metric denominators `:132`;
- p9 S13b fictional calculation `:146`;p10 S15 scope ending `:162`.
S03,S05,S07,S10,S12,S14 are retired;S13 is replaced by S13a/S13b. No operational attacks or cryptographic-security research.

**Figures/data:** `figs/refresh-lec13/agentdojo-fig6a.png`;`figs/refresh-lec13/camel-fig5-roles.png`; `figs/refresh-lec13/camel-fig5-policy.png`; `figs/refresh-lec13/nasr-table7-selected.json/.svg`; `figs/refresh-lec13/camel-v2-table2-selected.json/.svg`; labelled fictional `figs/refresh-lec13/fixtures.json`. Three source crops retain the selected original regions; two charts use exact selected table cells, with no invented observations. `figs/refresh-lec13/sources.md` records provenance. From that folder, offline `make-selected-charts.py --check` and `check-fixtures.py` check chart reproduction/arithmetic and symbolic policy decisions, not a real system's safety.

**Retirement / historical material:** Active L13 no longer teaches the hidden-review/ICML cases, GitHub MCP/Comet chains, exit-channel catalog, PromptGuard/MELON catalog, formal game/STRICT detail or the old67%CaMeL headline. Its old65-page/90-minute main and note,15-frame tech, former figure/inline-chart lists and earlier literature map are historical at the immutable course baseline archive, not the current lesson. No old-asset deletion is requested merely because L13 no longer references an asset. The old `.html` files in `backup/2026-12-27-trustworthy-ai/` stay byte-preserved.

## A.2 External semantic clauses — complete proposed replacements

Paths in this section are all repo-relative. Replace the specified L13 sentence/span only; preserve unrelated L01/L07/L10 references for their owning jobs. These are proposals for the parent, not permission to edit sibling or historical files in this child.

### Current English L14 note, `courses/trustworthy-ai/lec14-agentic-threats-note.html`

|Line|Current content|Replacement L13 clause|
|---|---|---|
|71|“Agents, tools and permissions…p4 and p14–15”|“External inputs, task permissions and the proposal/check loop: `lec13-prompt-injection.html` p2(S04),p8–9(S11–S12).”|
|103|“general agent definition and agent loop…p4,p15”|“The external-input setting and separation of model proposal from application policy checking are illustrated in `lec13-prompt-injection.html` p2(S04 ‘Useful assistants read other people’s text’) andp9(S12 ‘The loop carries text into decisions’). This slide recalls tool use, then adds a shop-specific consequence.”|
|123|“Permissions and borrowed-authority problem…p14,p15”|“Available permissions versus task authorization is in `lec13-prompt-injection.html` p8(S11 ‘Permissions are not intentions’); the borrowed-authority/deputy explanation is p11(S14 ‘A deputy can misuse borrowed authority’). This slide adds the shop-specific gap between authorized and sound.”|
|280|“Approval and least privilege…p58–60”|“Least privilege, the different questions asked by detection and authorization, and meaningful approval appear in `lec13-prompt-injection.html` p44–46(S47b ‘Reduce unnecessary authority first’,S47c ‘Detection and authorization answer different questions’,S48 ‘Approval must describe the exception’). This slide adds what a shop reviewer must see.”|
|299|“Limiting tools and their reach…p58”|“Task-specific removal of unnecessary tools appears in `lec13-prompt-injection.html` p44(S47b ‘Reduce unnecessary authority first’). Here the new point is which shop consequence that limit does not reach.”|
|321|“A general system checklist…p62–64”|“`lec13-prompt-injection.html` p47–48(S50 ‘Replay the case with an enforced boundary’,S51) separates an enforced action rule from the correctness of an authorized answer. It is a case replay and a scope limit, not a general six-check list. This slide applies a different scenario to the shop’s pricing failure.”|
|650|“p4(S04,line110):agents and their inputs”|“`lec13-prompt-injection.html` p2(S04,line97): a useful assistant reads other people’s text; the runtime setting for third-party-data injection.”|
|960|“p52–60…CaMeL,dualLLM,leastprivilege…restrict what data/tools agent can reach”|“Also distinct from L13’s conditional action/information-flow enforcement: `lec13-prompt-injection.html` p36–40(S42,S43a,S43b,S44a,S44b),p43(S46) andp44(S47b). Those slides distinguish trusted planning, untrusted parsing, source-dependent policy checks and reduced tool authority; this protocol instead scores and audits submitted code.”|
|1072|“p54,p58–60…enforceableboundariesandapproval”|“`lec13-prompt-injection.html` p40(S44b) andp44–46(S47b,S47c,S48) illustrate an enforced case decision, reduced authority and policy-permitted approval. This slide retains only the experiment’s own stop/fallback rule.”|

### Korean L14 note, `courses/trustworthy-ai/lec14-agentic-threats-note-ko.html`

The file contains both core and optional-backup explanations. Do not treat its11locations as9identical English rows. Parent must reconcile whether the L14 job keeps this file current or labels it historical; if historical, preserve body and add a dated baseline/current-pointer notice rather than silently renumbering it. If maintained as a current guide, these are the exact L13-only replacement clauses:

|Line|Replacement L13 clause|
|---|---|
|270|“외부 입력, 과제에 허용된 권한, 제안과 정책 검사의 구분은 `lec13-prompt-injection.html` 2쪽(S04),8–9쪽(S11–S12)에 있습니다.”|
|308|“외부 텍스트를 읽는 상황과 모델의 제안을 애플리케이션의 정책 검사와 구분하는 흐름은 `lec13-prompt-injection.html` 2쪽(S04 ‘Useful assistants read other people’s text’)과9쪽(S12 ‘The loop carries text into decisions’)에 있습니다. 여기서는 도구 사용을 떠올린 뒤 매점에 특유한 결과로 넘어갑니다.”|
|335|“사용 가능한 권한과 과제에서 허용된 행동의 구분은 `lec13-prompt-injection.html` 8쪽(S11 ‘Permissions are not intentions’),다른 사람의 권한을 대신 사용하는 대리자 문제는11쪽(S14 ‘A deputy can misuse borrowed authority’)에 있습니다. 여기서는 매점의 ‘허용됨’과 ‘타당함’ 사이의 간극을 더합니다.”|
|522|“최소 권한,탐지와 권한 검사가 묻는 서로 다른 질문,구체적인 승인 요청은 `lec13-prompt-injection.html` 44–46쪽(S47b,S47c,S48)에 있습니다. 여기서는 매점 검토자가 무엇을 봐야 하는지만 더합니다.”|
|546|“과제에 필요 없는 도구를 허용 범위에서 제외하는 원칙은 `lec13-prompt-injection.html` 44쪽(S47b ‘Reduce unnecessary authority first’)에 있습니다. 여기서 새로운 점은 그런 제한이 매점의 어떤 결과에는 닿지 않는가입니다.”|
|574|“`lec13-prompt-injection.html` 47–48쪽(S50 ‘Replay the case with an enforced boundary’,S51)은 집행된 행동 규칙과 허용된 답변의 정확성을 구분합니다. 일반적인 여섯 항목 점검표가 아니라 사례의 재검토와 보장 범위의 한계입니다. 여기서는 별도의 시나리오를 매점의 가격 실패에 적용합니다.”|
|953|“`lec13-prompt-injection.html` 2쪽(S04): 유용한 어시스턴트가 다른 사람이 쓴 텍스트를 읽는 상황.”|
|1390|“13강의 조건부 행동·정보 흐름 집행과도 다릅니다. `lec13-prompt-injection.html` 36–40쪽(S42,S43a,S43b,S44a,S44b),43쪽(S46),44쪽(S47b)은 신뢰된 계획,신뢰되지 않은 데이터의 해석,출처에 따른 정책 검사와 도구 권한 축소를 구분합니다. 이 프로토콜은 제출된 코드를 채점하고 감사합니다.”|
|1520|“`lec13-prompt-injection.html` 40쪽(S44b)과44–46쪽(S47b,S47c,S48)은 집행된 사례 결정,권한 축소,정책이 허용한 예외의 승인을 다룹니다. 이 슬라이드에는 해당 실험의 중단·대체 규칙만 남깁니다.”|
|2032|“`lec13-prompt-injection.html` 2쪽(S04),8–9쪽(S11–S12): 외부 텍스트,과제별 권한,모델의 제안과 애플리케이션 검사의 구분.”|
|2573|“`lec13-prompt-injection.html` 40쪽(S44b)과44–46쪽(S47b,S47c,S48)은 집행 가능한 경계,최소 권한,정책이 허용한 예외의 승인을 다룹니다. 이 카드는 그 구분만 떠올리게 하며 메커니즘을 다시 가르치지 않습니다.”|

### Additional omitted / historical dispositions

- `courses/trustworthy-ai/backup-lec14-agentic-threats-note.html:405` and`:999` are English counterparts of Korean backup clauses2032 and2573, omitted from work-r1. This optional backup is not the immutable course archive, but its header promises original notes. Prefer a dated “cross-references use the pre-refresh course baseline” notice plus explicit current-pointer addendum (p2/S04; p8–9/S11–S12; p40/S44b; p44–46/S47b–S48), not an unannounced body rewrite. Parent/L14 owner decides that disposition explicitly.
- `talks/261202YonseifutureAI/261202YonseifutureAI-note.html:81` and`talks/261202YonseifutureAI/261202YonseifutureAI-ko-note.html:82`: retain p4 because both explicitly say baseline467cf06. Do not convert historical provenance into a claim about the refreshed deck.
- `courses/trustworthy-ai/backup-fairness-defs-note.html:175` uses the old filename `lec13tech` for the former fairness supplement. It is unrelated to current prompt-injection tech; preserve its historical interpretation, or route a future current-link correction to `backup-fairness-defstech.html`, never current `lec13tech.html`.
- The remaining leaf mentions at532 and797/896 describe historical course moves, not current L13 page references. Do not delete that history or retarget it to prompt-injection concepts.
- No literal inbound L13 file pointers were found in the exact current L01/L10 HTML files. Their separate refreshed versions must be checked by the parent; the child must not guess new sibling anchors.
