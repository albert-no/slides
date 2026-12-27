# Lecture 01 — review round 1

- **Reviewed commit:** `4aa2b795e67efaf4889255c5e770c4019e00ff5f`
- **Branch:** `2026-12-27-trustworthy-ai-lec01-overview`
- **Baseline:** `cb0133b7946147170060e7d581e9c3068ce5b5b5`
- **ID-only:** `e12836f8783424e99e38d793bef29c4eb47dd5b9`
- **Archive:** `f3c987b882b9663eb46df8a16056a358138cc978`
- **Teaching-content commit:** `ddeb5e02c6b6234b86497540529af3d117d153a8`
- **Verdict: revise.** Round 1 of 3; six blocking findings. No integration, Lecture 02 build or PR yet.

## What matters
1. **Keep the new structure.** The 26-frame / 35-minute example-led introduction, sparse diagrams, layered notes and single two-line ending fit Albert's request well. The frozen course backup passes integrity checks.
2. **Do not turn an illustrative control into a historical fact.** The Hong Kong slide says its proposed check “did not happen”, which the cited account does not establish (F01).
3. **Repair the introductory explanations, mostly in notes.** Drafts/text are not inherently harmless; restrictions are neither inevitably ineffective nor automatically perfect; training and held-out testing need distinct roles (F02–F06). These are small corrections to the existing argument, not a request for more technical slides.

## Coverage of Albert's requests
“Done” below is for this child, not a claim that the whole course is finished.

| Comment | Status | Evidence / remaining work |
|---|---|---|
| C01 course notes review | Done for L01 first pass; course pending | All 26 revised note entries read with main and optional tech. |
| C02 mixed-background graduate audience | Done | Plain-language cases and mechanism bridge; no derivations in main. |
| C03 clean high-level slides plus engineering | Partly done | Visual simplification succeeds; fix misleading foundational explanations F02–F06. |
| C04 L01 30–40 minutes; later 80 | Done for L01 | Individual note allocations independently sum to 35.0 min; supplement excluded. Later lectures explicitly unrevised. |
| C05 recent events/papers without technical detail | Done | 2025 product/Vend examples and attributed July/December 2026 reports; no operational attack detail. |
| C06 working-student relevance | Done | Refund, email, payment and office-shop examples connect to workplace decisions. |
| C07 fast message + explanation + linked detail | Partly done | Layering and links work; factual consistency F01–F06 and small locator cleanup F08 remain. |
| C08 outdated information | Partly done | Historical scope/current-report distinctions improved; remove unsupported assertions F01–F06. No current ranking or legal deadline imported. |
| C09 sequential work, per-lecture commit, PR, updates | In progress | L01 committed; commit update sent to Albert. Review/closeout before L02; one final course PR remains gated. |
| C10 motivational L01 overview | Done | Motivation follows title; examples before the short engineering bridge. |
| C11 more interesting examples allowed | Done | Vend and current control-assessment case added without expanding into attack mechanics. |
| C12 remove duplicate endings | Done | One ending, no extra checklist/course map/boardroom closer. |
| C13 one/two-line summary | Done | S46 / p26, two lines. |
| C14 no opening contents | Done | No agenda or divider wall. |
| C15 go ahead | Done | Approved direction implemented; no duplicate scope-approval request. |
| C16 previous slides in backup folder | Done | 283 exact copies including 42 core main/note/tech HTMLs; usable repository-relative archive. |

## Findings
Line numbers below refer to the reviewed commit, not a moving tree. Proposed explanatory wording is marked `[judgment]`; slides should handle it with context rather than passing it as a context-free replacement. The underlying factual correction remains required where blocking.

| ID | Slide ID / page | Type | Blocking | Problem | Required disposition |
|---|---|---|---|---|---|
| F01 | S28b / 4; L01 outline | fact | yes | Proposed check presented as documented absence; unsupported company name in metadata | Separate proposal from record; remove L01 Arup attribution. |
| F02 | S05 / 2; S35 / 22 notes | fact | yes | Text/drafts described as harmless until somebody acts; fictional benefit asserted as measured | Qualify potential benefit and acknowledge output/data risks. |
| F03 | S21a / 13 | fact | yes | Text format presented as a universal limit on software enforcement | Describe this trust-boundary risk, not an impossibility result. |
| F04 | S35 / 22 notes; S23 / 18 | fact | yes | Intended permissions treated as perfect confinement; unspecified “safeguards off” | Distinguish intended from enforced limits; identify omitted production safeguards. |
| F05 | S34 / 21 | fact | yes | Test performance folded into training; nonexistent supplement pointer | Separate held-out check, correct note and pointer. |
| F06 | S18 / 12 note | fact | yes | One white-box demonstration used as the general definition | Scope model-internal computation to this example; no new method. |
| F07 | S14 / 6 | fact | no | “Filed court cases” can sound like fabricated lawsuits rather than citations | Prefer “cited nonexistent court decisions in a filing”. |
| F08 | S36 / 23; S04 / 25 | design rule | no | Inexact source headings/title and an unverified page notice | Use exact/findable locators, remove unnecessary notice attribution. |
| F09 | S32 / 20; S38 / 24 | design rule | no | Cross glyph renders as missing-glyph box | Remove or replace the decorative glyph; retain words. |

### 1. F01 — separate the police account from our proposed control
- **Where:** `courses/trustworthy-ai/lec01-introduction.html:172`, S28b / p4; matching `courses/trustworthy-ai/lec01-introduction-note.html:66–73`; `courses/trustworthy-ai/OUTLINE.md:158,170`, L01 entry.
- **Current → fix:** `PROPOSED SAFEGUARD · DID NOT HAPPEN` → `PROPOSED SAFEGUARD · ILLUSTRATIVE` `[judgment: concise label]`. In the note, replace the “did not happen” assertion with: “This proposed check is not documented in the cited account; the account does not establish whether any independent verification was attempted.” Keep the no-guarantee caveat. In the L01 outline only, `Arup/Hong Kong` and `Arup case` → `Hong Kong deepfake case`; `missing-check counterfactual` → `proposed verification check`.
- **Why:** The government reply reports the call/payment sequence, not a complete audit of controls. Absence from the report is not proof of absence. E10/E30. Main/note correctly avoid a company name elsewhere; keep that consistency. Do not edit the separate L11 entry under this finding.

### 2. F02 — drafts and text can already carry risk
- **Where:** `courses/trustworthy-ai/lec01-introduction-note.html:38`, S05 / p2; `:318`, S35 / p22.
- **Current → fix:** “The draft itself is harmless; the stakes come from what it feeds” → “Sending or acting on the draft adds consequences; creating or sharing it can already raise privacy or other content risks.” `[judgment]` “The benefit is real: faster, more consistent replies” → “The potential benefit is faster, more consistent replies; this illustration does not measure that benefit.” `[judgment]`
- At S35, “A wrong answer is a problem only if the person acts on it” → “A person decides whether to act, but text alone can already mislead or disclose information; tools add ways for errors to affect the world.” `[judgment]`
- **Why:** The old absolutes contradict the privacy examples and S38's correct draft-only caveat. Keep the useful assistance/decision-support/delegation distinction; no extra main frame is needed. E02/E04/E23.

### 3. F03 — explain the trust boundary without an impossibility claim
- **Where:** `courses/trustworthy-ai/lec01-introduction-note.html:192`, S21a / p13; matching point at `courses/trustworthy-ai/lec01-introduction.html:449`.
- **Current → fix:** Remove “Software can enforce that difference only partly, because the assistant receives both as text.” Replace with “A model may mistake instructions inside retrieved material for authority. The surrounding system can restrict what is read and which actions are allowed; whether those controls work must be tested.” `[judgment]`
- Prefer the main point “Outside email is material to read, not authority to change your task.” `[judgment]` Update the note's “Its author never authorized your task” to the same authority distinction. Who authorized whom is currently backwards/unclear.
- **Why:** E17 establishes a particular demonstrated failure, not that text necessarily defeats every enforcement architecture. This is the concept students need before the case, without attack details. E17/E30.

### 4. F04 — intended limits are not a containment guarantee
- **Where:** `courses/trustworthy-ai/lec01-introduction-note.html:318,324`, S35 / p22; `courses/trustworthy-ai/lec01-introduction.html:560,567`, S23 / p18 (diagram alt text and visible label).
- **Current → fix, S35:** “the model cannot use tools outside it” → “the surrounding software is intended to limit which tools and actions are available.” `[judgment]` “what the agent can do is exactly what its tool list and permissions allow” → “The tool list and permissions define intended limits. Actual access also depends on tool capabilities and enforcement, so the complete system must be tested.” `[judgment]` Keep the point that an agent does not automatically have unlimited access.
- **Current → fix, S23:** `safeguards off` → `production safeguards off` (or an equally clear short label); update alt text consistently. Keep in the note that isolation/network restrictions still existed. Do not imply all safeguards were disabled, and do not add exploit mechanics.
- **Why:** Intended authorization and effective containment are distinct. The absolute note conflicts with the very incident the lecture uses. OpenAI's account distinguishes omitted production classifiers from environmental controls. E08/E30.

### 5. F05 — distinguish learning from checking on held-out examples
- **Where:** `courses/trustworthy-ai/lec01-introduction.html:656–669`, S34 / p21; `courses/trustworthy-ai/lec01-introduction-note.html:306–312`.
- **Current → fix:** The left phase is “Training” and ends “Score well on test examples”. Make that phase “Training and evaluation” (or a similarly clear before-use grouping), and the check “Evaluate on held-out examples”. `[judgment: diagram wording]` The diagram must not imply model settings are adjusted to fit the final test examples.
- In the note, explain held-out as examples not used to adjust the model; keep the two-stage training/use contrast and the limits of generalization. Link E31 in Details; no train/validation/test tutorial is required.
- Replace “a bad output usually cannot be traced to one line and patched” with a qualified point such as “Learned behavior is not written as one explicit rule per answer; diagnosis and correction depend on both the model and the surrounding software.” `[judgment]` Do not replace the old software/model dichotomy with another blanket claim.
- Delete “The formal training objective is in the optional supplement lec01tech.html”. That file contains threat-model notation and an adversarial-input objective, not a training objective. Do not expand the supplement to make the old pointer true.
- **Why:** This is the main engineering bridge for nontechnical students. It must distinguish training from evaluation and offer a real companion pointer. E22/E31; DS §9 consistency.

### 6. F06 — scope the adversarial-example mechanism to this demonstration
- **Where:** `courses/trustworthy-ai/lec01-introduction-note.html:178`, S18 / p12, Explanation.
- **Current → fix:** The statement “The change is computed from the model itself ... that is what separates it from random noise” currently reads as a general definition. Use: “An adversarial example is deliberately chosen to cause a model error. In this demonstration, the authors computed the image change using the model. The result is not an accidental corruption.” `[judgment]` Do not imply all such examples require internal model access, that gibbon was necessarily the chosen target, or that random noise has a known general failure rate here.
- **Why:** The note should teach deliberate error-seeking as the general distinction and model-internal access as this example's setup. That also agrees with the optional supplement's separate knowledge/action assumptions. Keep the main figure and its existing confidence/one-model qualifiers. E06/E22.

### Smaller items — do not independently trigger another round
7. **F07:** `courses/trustworthy-ai/lec01-introduction.html:223` and `lec01-introduction-note.html:91`, S14 / p6: “lawyers filed court cases that did not exist” → “lawyers cited nonexistent court decisions in a filing”. `[judgment: plain-language phrasing]` The diagram already makes the distinction correctly; align its framing sentence. Reason: avoid confusing invented precedents with invented lawsuits. E05/E26.
8. **F08:** `courses/trustworthy-ai/lec01-introduction-note.html:337`, S36 / p23: replace the nonexistent heading “What went wrong in training and evaluation?” with “What went wrong in training the April 25th model update”. At `:361–362`, S04 / p25, use the current METR title “Measuring AI Ability to Complete Long Software Tasks”; cite TH1.1's opening numbered changes and task-distribution discussion rather than an invented “Moving from Vivaria to Inspect” heading. Remove “The page itself notes that some text and figures are out of date” or replace with this lecture's own historical-source limitation; that notice was not present in the inspected page. Update the corresponding main citation / L01 outline title if using the full title there. The main S04 source line has two sources; prefer one dedicated line per citation under DS §6. E25–E27. Reason: the lecturer must be able to find the cited passage quickly.
9. **F09:** `courses/trustworthy-ai/lec01-introduction.html:637,800`, S32 / p20 and S38 / p24: `&#10007;` renders as a missing-glyph rectangle in Chromium with the repository fonts. Remove the decorative cross, use a reliably rendered symbol, or draw a simple mark; preserve “Fail” / “mistake already out”. `[judgment: presentation choice]` Reason: avoid a visible rendering defect; words already convey the meaning, so this is nonblocking.

## Checks completed independently
- Read exact-SHA diff and all main/tech content, all 26 note articles, retained-source passages and scoped metadata. No review against moving main or working tree.
- Rendered and visually inspected **all 26 main frames and all seven tech frames** at 1280×720 after animation settled. Main exhibits are legible and no material overflow/overlap/footer collision was found. F09 is the small glyph defect. S50's chart and S47's whitespace are accepted, not revision demands.
- Notes at desktop 1280 and narrow 430 widths: all 26 articles fit horizontally; inspected representative long-entry screenshots. Main/note IDs match in order; content titles match (title page uses main h1 versus note h2). Note time allocations sum independently to **35.0**.
- Main, note and tech `lint-deck.py`: **ok**. Lint is supplementary to the visual check.
- Gender Shades generator reproduced the reviewed SVG byte-for-byte in scratch; source cells/axis/denominator agree. Original panda panels and read-only Vend assets are retained as reported.
- Archive: 283/283 source-byte and SHA-256 matches, including 14 main + 14 note + 14 tech HTMLs. Local-reference check: 527 references, zero unresolved. Opened all 14 main decks; expected counts and no broken images. Captured a figure-bearing page per deck and visually spot-checked L01/L06/L11/L14; also opened archived L01 title, final, notes and tech. Builder's wider smoke checks are documented in work-r1. This checks preservation/usability, not the truth of historical slides.
- ID-only commit contains only the seven tech ID assignments. Frozen parent plans v1–v3 and child plans v1–v2 in the reviewed record are byte-identical to the announced working files. Existing backups/reference/later lecture teaching sources unchanged. Narrow archive-induced outline path changes accepted in plan-v3.
- L01 counts/ranges and representative leaf/root pointers checked against the extracted sources. Builder reports full-repo outline lint 0 stale/missing, five pre-existing warnings; that whole-repo run was not independently repeated in the partial review extraction. Known L14 note page references are explicitly deferred, not silently treated as correct.

## Plan issues and next handoff
Child **plan-v3.md** resolves all nine reported issues: accepts source corrections, the fictional privacy/control examples, the new METR definition source, the fairness row and the 2025 date; tracks L14 pointer repair in the parent; retains orphaned assets. No open argument/scope/time dispute remains.

Return **work-r2.md** with dispositions for F01–F09 and the exact pushed SHA. Review round 2 will check changed slides/notes and their neighbours, plus affected metadata and log copies. Keep the frozen backup unchanged. Only blocking findings drive another round; no full-deck redesign or additional examples are requested.
