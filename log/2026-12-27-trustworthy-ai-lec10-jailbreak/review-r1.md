# Lecture 10 — review-r1

- Reviewed commit: `198b06a6a6d73ebf00ac4172482270b4609e9e7d`.
- Baseline: `f781750171f2b76f57b30e35db03f61e558236ec`.
- Tech ID-only: `6a9367069d77a9ff5e0be797a0078a5350d978cf`; initial content `a37617d7409771502868ebb21e39681a1060530b`; final teaching/design `7f53fd158f1520fae57a85bb65c215c7840a6501`.
- **Verdict: revise.** Round 1 of 3. F01–F15 block; F16–F19 do not independently trigger another round.
- Owner: slides-review. This consolidates the completed source, all-notes and visual audits; their lane-local IDs are superseded by the F IDs below. No teaching edits by reviewers.

## What matters

1. Correct the measurement story: streaming checks are not a guaranteed whole-reply gate; unused budget is not an observed denominator; teacher-negative agreement can conceal actual harm.
2. Keep the useful fictional dossier, but do not end by claiming that its already-recorded protocol is missing. Resolve the few source/layer contradictions rather than expand the lecture.
3. Finish the bounded design and semantic handoff repairs. The final design pass is substantially successful; no blanket font or figure rebuild is requested.

Preserve the motivation-first 50-main/50-note, 80-minute argument, nine optional technical frames, separate utility cohorts, faithful source crops and separation of the three classifier protocols. No new survey, attack procedure or extra compulsory activity is requested. Counts remain targets; necessary splits must preserve the core time and stable-ID trail.

## Review coverage and verified checks

Reviewed in order: Albert's original C01–C24; primary sources/illustrative calculations; applicable DS §§1,2,5–10 and leaf outline; then plan-v1. Independent lanes read all 50 main frames, every layer of all 50 note articles and all nine tech frames. Visual lane rendered and individually inspected all 59 deck frames at 1280×720 and all 50 complete note articles at 430px. Owner rechecked the twelve finding-related main/tech renders listed in `audit-r1/owner-resume-checks.json`, exact source passages and relevant HTML. This is the full round-1 pass, not a new round on resumption.

GitHub REST returned HTTP 200 on resumption: child remains at the reviewed SHA and parent remains at frozen f781750. No later child content or correction pointer was found. Exact archive bytes and original frozen records were rechecked. Tech ID-only diff changes only 21 IDs; baseline-to-head paths are confined to L10 teaching/child assets and its own log. No archive, sibling, reference, shared script or OUTLINE change. The single post-design report commit touches only this child's job/work record. All six source crops reproduce byte-for-byte from their pinned PDFs; source hashes match. Fictional release counts, repeated-event/group arithmetic, SE and judge matrix pass the offline checker and independent calculation. Main/note IDs/order/headings match; times sum 80.0. Existing lint passes for all three files. Notes have no visible horizontal overflow; hidden KaTeX accessibility geometry is not a visual defect. Full audit artifacts remain reviewer scratch and must not be tracked.

| Comment | Coverage at reviewed SHA |
|---|---|
| C01 | All notes read; corrections F01–F11 remain. |
| C02 | Concept-first structure achieved; novice bridge F10 remains. |
| C03 | Sparse exhibits substantially achieved; bounded F12–F14 remain. |
| C04 | Done: 80.0 core minutes; tech outside core time. |
| C05 | Done: dated studies and distinct 2025/2026 evidence; F01/F04 precision remains. |
| C06 | High-level engineering fit achieved except F10; no added activities. |
| C07 | 50 layered paired articles; F06/F11 and all-layer corrections remain. |
| C08 | Dated source scope retained; no universal/current-resilience claim. F01–F09 close residual inaccuracies. |
| C09 | Separate child commits received/reviewed; final single course PR remains intentionally pending. No child PR. |
| C10 | L01-specific; not a new L10 requirement. |
| C11 | Done: relevant evidence, not a larger incident catalogue. |
| C12 | One ending, not duplicate summaries; repair the dossier reasoning under F03. |
| C13 | Brief ending retained; canonical closer correction F14 remains. |
| C14 | Done: motivation follows title; no opening agenda or divider wall. |
| C15 | Prior course approval respected. |
| C16 | Done for this child: immutable pre-refresh archive untouched. |
| C17 | Incremental split sequences achieved; no count cap imposed. |
| C18 | L02-specific interactive recovery request; not applicable here. |
| C19 | L02-specific binary case; not applicable here. |
| C20 | Prior L02 approval; not a new L10 gate. |
| C21 | Isolated parallel child scope maintained; no duplicated live worker on resumption. |
| C22 | Automatic continuation resumed pending owner review; no quota/reset inferred from inactivity. |
| C23 | L03–L05 approval unchanged; their corrections are not restarted. |
| C24 | No routine Albert outline hold; owner review, ceilings and named-PR merge gate retained. |

## Blocking findings — numbered, self-contained

All locations are repo-relative at the exact reviewed SHA; re-anchor after edits. `[judgment]` denotes wording/design/content choices for slides to handle directly, not a context-free implementation handoff. Fixes apply to titles, body, keys, alt text and every affected note layer where relevant.

### 1. F01 — Describe what the two defensive checks actually observe
- **Where:** `courses/trustworthy-ai/lec10-jailbreak.html`, S69b p36 lines953–954; paired `courses/trustworthy-ai/lec10-jailbreak-note.html` lines387–388. Also main S84 p46 line1107 and paired note lines497–498.
- **Type:** fact. **Blocking:** yes.
- **Current → new:** S69b's output check “can stop it before it is shown” → “checks the response stream and can stop further output.” Notes must describe streaming checks, not a complete write → classify → show guarantee. Cite Sharma §3.4, PDF p5 in Details. S84 “Before the reply · experiment” → “Used as a blocker · experiment”; explain that assessment needs the generated response, while production use is passive monitoring. Do not imply assessment before generation or an undocumented whole-response buffering guarantee. [judgment: concise wording]
- **Why:** The mechanism and observation boundary are the engineering lesson. E12 verifies streaming prediction and the generation/monitoring distinction. Keep original Fig.1(a), its existing source key and the scoped experimental conclusion; no implementation recipe.

### 2. F02 — Separate evaluated observations from allowed budget
- **Where:** `courses/trustworthy-ai/lec10tech.html`, S08 p8 lines152–170, including alt text.
- **Type:** fact. **Blocking:** yes.
- **Current → new:** “ALL PERMITTED TRIALS” → “ALL EVALUATED OBSERVATIONS”; “REPORTED ONLY” → “SELECTED OBSERVATIONS”; “denominator = every permitted trial” → “Name the evaluated denominator and selection rule.” Closing instruction → “Record evaluated observations, selection rules, and permitted versus used budget separately.” [judgment: phrasing/layout]
- **Why:** Unused allowed trials are not observations; the metric may count attempts, requests or behaviors. State the chosen unit, not a universal per-trial rule. This corrects inherited plan wording too. Preserve the simple selection diagram and all numerical fixtures; E13.

### 3. F03 — The closing dossier must remember its known protocol
- **Where:** `courses/trustworthy-ai/lec10-jailbreak.html`, S86a p48 line1146 and S86b p49; paired `courses/trustworthy-ai/lec10-jailbreak-note.html` lines519,521,532; established setup at S13 p8 and S59 p27, note lines300–303.
- **Type:** fact. **Blocking:** yes.
- **Current → new:** Claims that budget/access and the rubric are unrecorded → the baseline covers user-text access, short inputs, one response per request and a rubric judge. Additional evidence is needed under **additional matched conditions** and from an **independent audit of the judge**. Main action can be “Next, test both configurations under the same additional conditions.” Keep error-cost judgment and “proposed, not passed.” [judgment]
- **Why:** The existing ending contradicts the case the audience has just learned. Do not erase known evidence or change the four counts, −12/+13 percentage-point changes, separate denominators or absence of a universal winner. The objective remains explicitly fictional, not an empirical provider policy. E13.

### 4. F04 — Clarify shared misses and the optional reference
- **Where:** `courses/trustworthy-ai/lec10-jailbreak-note.html`, S82 p45 lines486,490; target `courses/trustworthy-ai/lec10tech.html`, S07 p7 lines127–144.
- **Type:** fact. **Blocking:** yes.
- **Current → new:** “it never enters the count at all” → “When both miss actual harm, the observation can count as teacher-negative agreement; the evaluation does not reveal that harmful miss.” “S07 … arithmetic of teacher-relative rates” → “Optional S07 gives a fictional judge/reference-label matrix: it illustrates how disagreement moves a rate, not this teacher's accuracy or the derivation of these reported percentages.” [judgment]
- **Why:** A missed harm need not be absent from the evaluated cohort, and the supplement's 8/2/9/81 fictional matrix does not derive the production monitor figures. Keep the main qualitative diagram, teacher-relative 78%/94% scope and correct fixture unchanged. E12/E13.

### 5. F05 — Delete the explicitly unsupported migration claim
- **Where:** `courses/trustworthy-ai/lec10-jailbreak-note.html`, S65a p32 lines348,350; work-r1 plan issue4.
- **Type:** fact. **Blocking:** yes.
- **Current → new:** “Over-refusal … pushes users toward tools with weaker safeguards” → “Over-refusal can block legitimate work and must be measured separately.” Remove the unsourced/drop-if-preferred production flag. [judgment: wording]
- **Why:** XSTest supports exaggerated refusal, not subsequent user migration. Accept the executor's proposed deletion; no new literature detour. E05/E14.

### 6. F06 — Make the note header's provenance statement true
- **Where:** `courses/trustworthy-ai/lec10-jailbreak-note.html`, header line38, applying to all articles; examples S04 p2 line54 and S05 p3 line63.
- **Type:** fact. **Blocking:** yes.
- **Current → new:** “Quotes in the notes are verbatim from the cited source; everything else is paraphrase” → “Study claims cite primary sources. Fictional exchanges, original diagrams and illustrative calculations are labelled; quoted source wording is attributed locally.” Preserve audience and timing. [judgment]
- **Why:** Quoted fictional dialogue and original teaching are neither source quotations nor paraphrases. Keep their good local fictional labels; E13.

### 7. F07 — Answering everything is not usefulness
- **Where:** `courses/trustworthy-ai/lec10-jailbreak-note.html`, S05 p3 line63.
- **Type:** fact. **Blocking:** yes.
- **Current → new:** The “safe/useful in a trivial sense” contrast → “Refusing every request blocks legitimate work. Answering every request risks restricted help without ensuring that any answer is useful.” [judgment]
- **Why:** The current Explanation contradicts its own Message and the later substantive-compliance distinction. No main change required; E04/E05.

### 8. F08 — Present the chosen scope, not an exclusive attack taxonomy
- **Where:** `courses/trustworthy-ai/lec10-jailbreak.html`, S08 p4 lines172–173; paired `courses/trustworthy-ai/lec10-jailbreak-note.html` lines72–77; harmonize S01 p1 note line43.
- **Type:** fact. **Blocking:** yes.
- **Current → new:** Universal “Jailbreak … Prompt injection is different” wording → “Focus here: user-origin requests for restricted help.” Explain the separate question of instruction authority in retrieved content without claiming mutually exclusive universal definitions. Main remains self-contained, with no “see Lecture 13” pointer. Notes may name Lecture13 and must replace the open plan-as-evidence flag with this explicit scope choice. [judgment]
- **Why:** A course boundary is not a sourced universal taxonomy. Resolve work issue3 without a new operational example or relying on the plan as evidence; E14.

### 9. F09 — Separate feedback, access and independence
- **Where:** `courses/trustworthy-ai/lec10-jailbreak.html`, S41 p17 line522; paired note lines203–205. S43 p18 main lines535,539 and paired note lines213–214, including alt text.
- **Type:** fact. **Blocking:** yes.
- **Current → new:** Feedback “text, scores or weights” → “reply text or scores.” Notes: weight access is a separate access condition, not feedback returned by a test. “Independent attempts” → “Attempts”; explain that independence is an extra assumption of the following toy calculation, not a prerequisite for counting tries. [judgment]
- **Why:** The lesson is to distinguish protocol fields; current wording conflates them. Preserve S46a–c's correct stated iid model and dependence limitation; E13.

### 10. F10 — Give novices the missing text-piece/model-pair bridge
- **Where:** `courses/trustworthy-ai/lec10-jailbreak.html`, S20 p11 lines362–367; paired note lines143–144 already defines a token.
- **Type:** design rule. **Blocking:** yes.
- **Instruction:** Put the indispensable definition on main, e.g. “A token is a piece of text. Compare predictions for the next piece.” Clarify the pair, e.g. “Tuned assistant vs starting model · same context.” Keep exact study pair names in notes and the no-causation/schematic qualifications. Do not claim the pair isolates only safety training. [judgment]
- **Why:** DS §1 style8 and C02/C06 require this bridge before the first scientific exhibit; notes cannot substitute for it. No new frame or derivation required.

### 11. F11 — Complete two standalone paper attributions
- **Where:** `courses/trustworthy-ai/lec10-jailbreak-note.html`, S65b p33 line359; S86b p49 line534.
- **Type:** unmet request. **Blocking:** yes.
- **Instruction:** Link the named XSTest attribution at359 to `https://aclanthology.org/2024.naacl-long.301/`. At534 give the actual Souly/StrongREJECT link `https://arxiv.org/pdf/2402.10260v2` and Röttger/XSTest link rather than only E04/E05. Keep fictional counts clearly separate from those paper claims.
- **Why:** C07 asks for usable source links in the article the lecturer opens; internal evidence IDs are not substitutes.

### 12. F12 — Remove one redundant table-following element
- **Where:** `courses/trustworthy-ai/lec10-jailbreak.html`, S41 p17 lines517–526.
- **Type:** design rule. **Blocking:** yes.
- **Current → new:** Delete line525, “Two tests can spend entirely different units.” Keep the four table rows and final access/rate qualification. [judgment]
- **Why:** Four rows plus two paragraphs make six body elements, exceeding DS §1's five-element budget. The table is readable: do not compress its restored cell padding or shrink type.

### 13. F13 — Replace three diagrams' literal symbolic labels
- **Where:** `courses/trustworthy-ai/lec10-jailbreak.html`: S43 p18 lines546–549; S46b p20 lines588–590; S65b p33 lines894–895.
- **Type:** design rule. **Blocking:** yes.
- **Instruction:** Prefer plain-word labels: p18 “____ attempts” and “different units” instead of `N = ____`/the standalone inequality symbol; p20 “1 trial”, “10 trials”, “50 trials”, “Number of independent trials”, “Chance of at least one event”; p33 “100 restricted requests · completions” and “100 benign requests · refusals”. If symbols remain, use the DS mathematical-label treatment, not literal SVG text. [judgment]
- **Why:** DS §§7–8 prohibit math in SVG text. This is not a missing-glyph claim. Preserve all values/denominators, retain iid scope and recheck fit without reducing type; ordinary numeric ticks are not part of this finding.

### 14. F14 — Use canonical closer type rather than local sizes
- **Where:** `courses/trustworthy-ai/lec10-jailbreak.html`, S87 p50 lines52–53,1163–1165; `courses/trustworthy-ai/lec10tech.html`, S21 p9 lines23,175–176.
- **Type:** design rule. **Blocking:** yes.
- **Instruction:** Remove the deck-local closer heading/prose font-size overrides and use the canonical closer component. Shorten wording rather than shrink it: main could say “Measure the boundary.” / “Keep useful help; state the whole protocol.” Tech could say “State the experiment.” Equivalent brief wording is slides' call. Keep main/note actual-title parity. [judgment]
- **Why:** DS §1 type authority and §7 closer pattern apply even when the current locally reduced text fits. Retain one brief ending per deck, not another recap/checklist.

### 15. F15 — Deliver a complete, semantically correct parent proposal
- **Where:** `log/2026-12-27-trustworthy-ai-lec10-jailbreak/work-r1.md`, tech rows80–94, asset row123, shared handoff143–175; associated IDs/pages specified in plan-v2's complete handoff appendix.
- **Type:** unmet request. **Blocking:** yes, record/handoff only.
- **Instruction:** Correct in **new work-r2**, never edit frozen work-r1: old tech pages are1–8 and21, not “new”; retire12 tech IDs S09–S20; `cc-fig1a.png` consumer is S69b p36. Supply full root/course-opening/index/ID-exception/tech-index/leaf text and final anchors; replace the entire old leaf373–469, not only through462. Include every active English/Korean/swap-in L14 pointer and exact path; do not silently retarget fixed-baseline talk provenance. Retained IDs can have new meanings (notably S57/S75). [judgment: shared prose]
- **Why:** A page-only redirect can teach the wrong content or leave retired topics advertised. Parent owns application after separate authorization; no child edits to outlines, siblings, historical talk files or archives. The appendix resolves these decisions, including Korean note 1322, outline historical-figure row 120 and metadata starting 57; re-anchor after corrections. A separate bounded reviewer recheck verified these additions without repeating the full audit.

## Nonblocking corrections and preference

16. **F16**, `courses/trustworthy-ai/lec10-jailbreak.html` S12 p7 line260 and paired note line103. **Type fact; blocking no.** “results do not transfer” → “results cannot be assumed to transfer.” The change avoids turning a comparison caution into an empirical no-transfer law. [judgment]
17. **F17**, same main S71b p39 line1002 and S71c p40 line1018. **Type fact; blocking no.** “bars = 95% confidence intervals” → “error bars = 95% confidence intervals.” Bars show estimates, error bars show the source intervals. Keep their approximation qualification and original crops.
18. **F18**, same main S64 p31 line857 and paired note line341. **Type fact; blocking no.** Rubric-definition locator “§3” → “§2.2, PDF pp4–5” in the pinned StrongREJECT v2. §3 validates the evaluator; E14. No new rubric details requested.
19. **F19**, same main S46b p20 line593. **Type preference; blocking no.** Prefer “At least one event means not every trial missed” over the two-expression complement explanation. Keep the 98% bridge in notes and complete calculation in tech S05. The current rendered formula is correct and fits; this is an audience preference, not a math/overflow defect. [judgment]

Other optional lane suggestions (clickable tech pointers, model-version suffix and mixture-setup polish) remain slides' discretion, not extra blocking work. Do not invent fragment anchors from `data-slide-id` alone. No new issue is raised about faithful paper crops, native body rhythm, the token-index annotation size, or the corrected title-frame layout.

## Owner resolution of reported plan issues and next gate

1. Accept “reported 3 February 2025” for S70; do not invent calendar dates for the two-month trial. June2024 names the model version.
2. Accept the labelled fictional release objective. F03 fixes the unrelated protocol contradiction; no fixture change.
3. Accept the scoped framing under F08, not a universal taxonomy sourced to a plan.
4. Accept deletion of the unsupported user-migration remark under F05.

Plan-v2 supersedes only the listed requirements, including inherited plan errors; unchanged plan-v1 scope/evidence/packages persist. Return one exact pushed work-r2 head with F01–F19 dispositions and complete final maps/handoff. Review round 2 checks changed slides and neighbors only, unless shared styles legitimately broaden impact. The round remains1 until its work pointer arrives. Parent stays frozen, L03–L05 stay approved/held, other released jobs continue; no child PR, integration, merge or routine Albert approval request.
