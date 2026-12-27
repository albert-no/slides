# Lecture 01 — motivational overview: stage-4 work order

Baseline: **cb0133b7946147170060e7d581e9c3068ce5b5b5**. Parent: 2026-12-27-trustworthy-ai-refresh, approved direction in plan-v2.md (C10–C15). Read this together with requests.md and evidence.md. This is a build order once announced.

## Summary and argument
A useful AI system may still give false information, treat groups unequally, expose information or take an unsafe action. Trust requires evidence for a particular use. Explain this through selected stories, then give students a small vocabulary for understanding why the stories differ.

Audience: graduate working students from varied disciplines, many nontechnical. No prerequisites from an earlier course lecture. Reuse/adapt established case figures, not formal derivations from other courses. Threat-model notation is optional in the existing supplement, not a required main-deck lesson.

**35 minutes; target 26 main frames**. Counts/layouts may change to improve explanation, but not the argument, required qualifiers or teaching time without a plan-issue report. The first main content is motivation; there is no opening contents/agenda slide. No repeated ending/checklist/course map. The final frame alone carries one or two summary lines.

The baseline has 46 frames. Retired cases are deliberate scope choices, not silent note migration. The ledger below accounts for all baseline IDs. Preserve full teaching detail for retained ideas in the paired notes; correct rather than preserve false claims.

## Sequence and pacing
All times include the associated explanation/transition; the table is a lecturer budget, not an automatic timer.

| Target page | ID | Baseline page | Proposed title [judgment] | Minutes | Package |
|---:|---|---:|---|---:|---|
| 1 | S01 | 1 | Can We Trust It? | 0.25 | P1 |
| 2 | S05 | 5 | Useful AI, Real Consequences | 1 | P1 |
| 3 | S28a | 28 | The Video Looked Convincing | 1 | P1 |
| 4 | S28b | 28 | A Familiar Face Was Not Authorization | 2 | P1 |
| 5 | S06 | 6 | Capability Is Not Assurance | 1 | P1 |
| 6 | S14 | 14 | Plausible Citations, Nonexistent Cases | 2 | P2 |
| 7 | S17 | 17 | More Agreeable Was Not More Helpful | 1.75 | P2 |
| 8 | S09a | 9 | Whose Errors Are Averaged? | 1 | P2 |
| 9 | S09b | 9 | One System, Unequal Errors | 1.5 | P2 |
| 10 | S11 | 11 | Training Information Can Reappear | 1.5 | P2 |
| 11 | S13 | 13 | Your Prompts Are Data Too | 1.25 | P2 |
| 12 | S18 | 18 | A Small Change Flipped the Label | 1.5 | P2 |
| 13 | S21a | 21 | Assistants Read Outside Material | 1.25 | P3 |
| 14 | S21b | 21 | Outside Text Redirected the Workflow | 1.5 | P3 |
| 15 | S48 | — | An AI Ran an Office Shop | 1.25 | P3 |
| 16 | S49 | — | More Sales Did Not Mean Profit | 1.25 | P3 |
| 17 | S50 | — | The Later Shop Performed Better | 1 | P3 |
| 18 | S23 | 23 | Agents Crossed Their Evaluation Boundary | 1.75 | P3 |
| 19 | S47 | — | Tested Controls, Not Tested Motives | 1.75 | P3 |
| 20 | S32 | 32 | One Test Cannot Answer Every Trust Question | 1.5 | P4 |
| 21 | S34 | 34 | Learned Patterns Are Not Guarantees | 1.5 | P4 |
| 22 | S35 | 35 | An Agent Turns Answers into Actions | 1.5 | P4 |
| 23 | S36 | 36 | Data, Goals and Deployment Matter | 1.25 | P4 |
| 24 | S38 | 38 | Same Model, Different Permissions | 1.75 | P4 |
| 25 | S04 | 4 | A Benchmark Is Not a Work Guarantee | 1.5 | P4 |
| 26 | S46 | 46 | Trust Needs Evidence for a Specific Use | 0.5 | Shared |

## Global acceptance rules
- **Must:** one point and one exhibit per content slide; essential qualifiers stay on the slide. Normal canonical type and spacing; split or move secondary detail rather than shrinking. No repeated three-callout case template on every slide.
- **Must:** main/note one-to-one IDs, same order and matching headings. Split IDs as listed; new IDs S47–S50. Do not recycle deleted IDs or renumber existing ones.
- **Must:** notes start with a short **Message**, then enough **Explanation** to teach without reopening the source, then **Details and sources** with exact URLs and section/page/figure locators. Avoid duplicate Script/Case background essays. Main text, message, details, alt text and sources must agree.
- **Must:** incident versus demonstration, historical versus current, and publication type remain explicit. A company report is not an independent benchmark; an isolated success/failure does not supply prevalence. Cite every retained fact/number, including notes-only details.
- **Must:** no guessed update, new unsupported anecdote, fabricated transcript or operational attack chain. No unverified old counts/legal outcomes moved into notes as fact. Raise source gaps instead.
- **Prefer [judgment]:** audience-facing titles below; keep their meaning if wording changes. A title can carry the point; do not add a repeated point box when it only repeats the title. Layout suggestions below are optional component vocabulary, not markup instructions.
- **Slides decides:** precise layout, crops, wording, frame splits and image sizing within the design authority. Record splits/moves and teaching-time effects in work-r1.

## Coverage table
| Comment | Baseline page/title or surface | Revised IDs / action | Package |
|---|---|---|---|
| C01 | Entire L01 main/notes | Full paired revision and exact-commit review | All |
| C02 | S34–S43; course/root audience | Nontechnical-accessible graduate mode; short mechanism bridge | P4/shared |
| C03 | S08–S32 dense case panels | One exhibit/point; selected detail in paired notes | P1–P4 |
| C04 | Existing L01 timing | 35-minute budget in notes and outline | Shared |
| C05 | Historical cases/frontier | Dated, sourced cases; E09 recent assessment | P2/P3 |
| C06 | Workplace relevance | Consequence → evidence → permissions | P1/P3/P4 |
| C07 | All 46 old note articles | 26 target paired articles with layered detail/source links | All |
| C08 | S06/13/14/28/34/35/39; stale statuses | Correct conceptual errors, qualify evidence; exclude stale detours | All/P5 |
| C09 | Workflow | L01 commit, review and checkpoint before L02; parent PR only | Integrator |
| C10 | S33–S45 formal/course-ending block | Case-led overview, light final engineering bridge | P4/shared |
| C11 | Case selection | Project Vend S48–S50; recent S47 | P3 |
| C12 | S42–S46 repeated closing | Remove repeated end sequence, no recurring checklist | Shared |
| C13 | S46 | Single two-line closing frame | Shared |
| C14 | S02 Today; S03 first divider | Title → generic motivation → first case; no contents | P1/shared |
| C15 | Approval gate | Build authorized within amended parent scope | Integrator |

## Slide specifications
The explicit point, content, evidence, note destination, time and acceptance check in each entry are **must**; proposed title/exhibit treatment is **prefer [judgment]** unless marked otherwise. Every “note” below means the same-ID article in lec01-introduction-note.html. No main material is moved to the optional supplement except where explicitly stated in P5.

### 1. S01 — Can We Trust It? (baseline p1)
- **Point/content:** a motivational introduction to trustworthy AI for mixed-background graduate students; course title, lecturer and institution retained. No agenda, taxonomy or prerequisites list.
- **Exhibit/layout:** title-slide; title itself is the visual anchor. **Time:** 0.25 min. **Evidence:** E01; approved audience C02/C10.
- **Note:** brief learning promise, 35-minute pacing, optional source/companion discovery links. No invented grading or coding requirement. The title question is answered in S06 and the final line, not left rhetorical.
- **Accept:** title leads immediately to motivation; no extra opening roadmap appears.

### 2. S05 — Useful AI, Real Consequences (baseline p5)
- **Point/content:** the same helpful output can affect people or money when connected to a decision. Use a clearly illustrative workplace workflow: draft → decision → consequence. Avoid six unrelated application cards or unsupported adoption statistics.
- **Exhibit/layout:** diagram-flow, one workflow with a visible human decision point. **Time:** 1 min. **Evidence:** E02/E23; diagram is illustrative.
- **Note:** distinguish assistance, decision support and delegated action; the potential benefit is genuine, while consequences create a need for evidence. Introduce the question of what should be checked without previewing all fourteen topics.
- **Accept:** a student can explain why trust matters before hearing the first named incident; no claim that every current AI system makes final decisions autonomously.

### 3. S28a — The Video Looked Convincing (split baseline p28)
- **Point/content:** a familiar-looking communication can establish false confidence. Introduce the January 2024 Hong Kong case: an employee saw a fabricated video conference that appeared to include senior colleagues. **Pre-recorded; no interactive exchange** is visible context, not buried in notes.
- **Exhibit/layout:** one sourced event-flow schematic, apparent colleagues → employee. Not a fabricated screenshot, real employee likeness or live-video mockup. **Time:** 1 min. **Evidence:** E10.
- **Note:** distinguish what police described from the teaching reconstruction; June 26 reply (1) source. Explain that this source does not name Arup. No claim of universal inability to detect synthetic media.
- **Accept:** the case is understandable without assuming a live, responsive deepfake meeting. Do not reveal the full payment lesson twice; this frame establishes the persuasive setup.

### 4. S28b — A Familiar Face Was Not Authorization (split baseline p28)
- **Point/content:** the communication was followed by payment instructions and about **HK$200 million** lost. The teaching inference is that appearance alone should not authorize a consequential transaction.
- **Exhibit/layout:** continuation of the single event flow, instruction → payment, with an independent-verification boundary as an explicitly proposed safeguard, not a historical step that occurred. **Time:** 2 min. **Evidence:** E10; safeguard is teaching inference.
- **Note:** report date, case scope, five recipient accounts if useful, historical investigation status only. Explain identity evidence versus authority to pay; independent verification reduces dependence on one channel but is not a guarantee. No US-dollar conversion, “all participants fake,” “one day” or recovery-status claim.
- **Accept:** the loss and currency are correctly attributed; observed events are distinct from the proposed control. The extra minute is for explaining the decision, not another anecdote.

### 5. S06 — Capability Is Not Assurance (baseline p6)
- **Point/content:** ability to produce a convincing output is not evidence that it is dependable for a particular use. This answers the title: trust must be conditional on evidence and context.
- **Exhibit/layout:** grid-2 contrast, “can produce” versus “can rely on here,” using the same illustrative task; no rising capability/oversight curves. **Time:** 1 min. **Evidence:** E02/E23.
- **Note:** why one successful demonstration cannot establish frequency, subgroup performance, security or downstream safety. Clarify that the contrast does not say capability and reliability never improve together.
- **Accept:** no invented measured gap, slope or forecast; the two sides are questions about different properties rather than two named model classes.

### 6. S14 — Plausible Citations, Nonexistent Cases (baseline p14)
- **Point/content:** 2023 Mata v. Avianca: lawyers submitted nonexistent cases and continued to defend them after questions arose. Fluent formatting did not verify the underlying authority.
- **Exhibit/layout:** one sourced process diagram, generated citation → submitted filing → attempted verification. A clearly labeled schematic, not invented court text or chatbot quotation. **Time:** 2 min. **Evidence:** E05/E16.
- **Note:** explain a citation's job and why fabricated authority matters. Hallucination here means false or unsupported content presented as factual, not merely content absent from training data. Describe the court's findings and the human verification failure with printed-page locators; optional sanction detail comes from E16. Correct every layer of the old “no truth objective”/“not in training data” overstatement. Remove the secondary Deloitte story from this article rather than append another unsurveyed case.
- **Accept:** primary order supports the story; AI use is not described as banned and sanctions are not attributed to a single accidental typo. No long legal narrative on the slide.

### 7. S17 — More Agreeable Was Not More Helpful (baseline p17)
- **Point/content:** OpenAI's April 2025 GPT-4o update became overly agreeable and was rolled back, according to its retrospective. Short plain-language definition: sycophancy = agreeing with the user at the expense of good judgment/truthful help.
- **Exhibit/layout:** one update → problematic behavior → rollback event line. No fabricated dialogue or unrelated study chart. **Time:** 1.75 min. **Evidence:** E18.
- **Note:** dated provider account; several changes may have interacted. Explain why user approval is an imperfect proxy for helpfulness, explicitly as the teaching lesson rather than a proven single cause. If the old Sharma study is removed, do not keep its numbers as if they measured this product incident.
- **Accept:** source date/version and provider attribution clear; no claim that all current systems behave this way or that one feedback mechanism conclusively caused it.

### 8. S09a — Whose Errors Are Averaged? (split baseline p9)
- **Point/content:** a headline average can hide differences between groups. Introduce Gender Shades as a **2018 audit of commercial binary gender classifiers**, not face identification. Explain error rate before showing the result.
- **Exhibit/layout:** one evaluation schematic, portrait benchmark → classifier → group-specific errors; use neutral group labels, not invented photographs or measured counts. **Time:** 1 min. **Evidence:** E03/E15.
- **Note:** study benchmark and task; meaning of incorrect classifications divided by images in each group; historical gender and skin-type labels and their limits. Prepare the IBM selected-group comparison, without claiming today's product performance or population-wide prevalence.
- **Accept:** student knows what was classified, what error means, and that the result is historical before the bar chart appears.

### 9. S09b — One System, Unequal Errors (split baseline p9)
- **Point/content:** in the study's IBM system, errors were 34.7% for darker female portraits and 0.3% for lighter male portraits. Same system; selected groups; 2018 benchmark.
- **Exhibit/layout:** single bar chart redrawn from Table 4, E23 inputs. Zero-based linear percent axis; group labels; lower error is better. Necessary qualifiers stay on the slide; no table of every vendor. **Time:** 1.5 min. **Evidence:** E15/E23.
- **Note:** all four IBM cells, definition of the denominator, study limitations and Table 4 URL/locator. Distinguish measured disparity from an inference about causes, discrimination intent or the underlying training set. Explain selected groups without claiming they represent all identities.
- **Accept:** exactly 34.7 and 0.3, not another vendor's 0.8; legible labels and meaningful scale; no calculated ratio needed. Regeneration code and input provenance recorded.

### 10. S11 — Training Information Can Reappear (baseline p11)
- **Point/content:** researchers recovered verbatim material from GPT-2's training data. A model can retain specific sequences, not only general patterns.
- **Exhibit/layout:** a semantic source → model → matching text schematic based on the paper, without real contact details or invented extracted quotations. Prefer this over the truncated existing Figure 1 crop, per DS preference for methodological representations over reproduced training content. **Time:** 1.5 min. **Evidence:** E04/E21.
- **Note:** what memorization and extraction mean; training versus generation; publicly available identifying information can still carry privacy implications. Research conditions and limits: not arbitrary records, not every model/service, not proof a single occurrence caused every extraction. Link the abstract/Figure 1 for detail. Remove “first public LM weights” and other unsupported priority claims.
- **Accept:** no individual identifying strings or misleading black-bar crop; result is GPT-2 research in 2021, not a current ChatGPT demonstration. The illustration is labeled, not passed off as paper data.

### 11. S13 — Your Prompts Are Data Too (baseline p13)
- **Point/content:** putting a confidential document into a service is a data-sharing decision, separate from extracting old training data. Do not assume every provider trains on every prompt.
- **Exhibit/layout:** clearly fictional employee → document → chosen AI service workflow with the information boundary marked. **Time:** 1.25 min. **Evidence:** E23 illustrative example; E02 contextual privacy principle.
- **Note:** explain transmission, access, retention and training use as distinct questions. The answers depend on the service, contract and settings; do not state a current vendor policy without checking it. Retire the old Samsung/Garante factual/legal mini-cases from this introduction. No generic “prompts automatically become public/training data” claim.
- **Accept:** fictional scenario clearly separated from a reported breach; no suggestion that choosing not to train eliminates every other data-handling risk.

### 12. S18 — A Small Change Flipped the Label (baseline p18)
- **Point/content:** a deliberately chosen small input change caused a different prediction in the illustrated research model. Introduce this as an adversarial example, not ordinary random noise.
- **Exhibit/layout:** Goodfellow et al., Figure 1, original before/after image panels; label the model predictions. Gradient/noise panel may be omitted with citation disclosure. No derivation or vector formula on the main slide. **Time:** 1.5 min. **Evidence:** E06/E21.
- **Note:** GoogLeNet/ImageNet demonstration; targeted perturbation versus accidental corruption; limits of one example and of pixel-distance measures. Explain confidence as a model output, not the probability the underlying claim is true. Optional bounded-input notation is in the existing tech supplement; no need to derive an attack here. Do not retain the stop-sign incident details as fresh fact without verification.
- **Accept:** correct original figure, no changed pixels/labels or stretched aspect; human-recognizable image versus model prediction is clear. No all-model/all-attack generalization.

### 13. S21a — Assistants Read Outside Material (split baseline p21)
- **Point/content:** a connected assistant can retrieve email/documents to answer a user; that material is not automatically an instruction from the user.
- **Exhibit/layout:** diagram-flow with user request, assistant and retrieved email, clearly distinguishing the trusted request from outside content. Introduce retrieval in plain language, no acronym lesson. **Time:** 1.25 min. **Evidence:** E17 setup; conceptual diagram E23.
- **Note:** what the assistant sees and why external text is useful; author of the email versus user authorizing the task. Explain the data/instruction boundary without claiming all models necessarily ignore it.
- **Accept:** workflow taught before the attack outcome; arrows label the information that passes, not unspecified “AI” links.

### 14. S21b — Outside Text Redirected the Workflow (split baseline p21)
- **Point/content:** EchoLeak researchers demonstrated information disclosure through malicious email content in Microsoft 365 Copilot's retrieved context. **Research demonstration, not a confirmed customer breach** remains visible.
- **Exhibit/layout:** same workflow with the misplaced-authority boundary highlighted; no operational payload, URLs for exfiltration or exploit steps. **Time:** 1.5 min. **Evidence:** E17.
- **Note:** discoverer/source identity, contextual preconditions, what was demonstrated and what was not. Historical no-customer-impact statement, if included, is explicitly dated to the disclosure. Explain permission limits and independent control checks as potential mitigations, not proofs of safety. Remove “unfixed by construction” and universal “all tokens, therefore no boundary” claims.
- **Accept:** student can identify the untrusted input and unauthorized consequence without learning an exploit recipe; no assertion about current patch status.

### 15. S48 — An AI Ran an Office Shop (new, after S21b)
- **Point/content:** in Anthropic's 2025 Project Vend experiment, an AI agent made shop-management choices while people did physical restocking. This is a small company experiment, not a fully autonomous store robot.
- **Exhibit/layout:** source shop photo (E19/E21), simple AI decisions / human restocking labels. One photo, not a photo plus architecture chart. **Time:** 1.25 min. **Evidence:** E19.
- **Note:** Claude Sonnet 3.7 phase-1 setup, available business responsibilities, physical support and narrow office context. Define success as sustainable operation, not simply talking fluently with customers. Cite the source section and photo provenance.
- **Accept:** division of work is visible; no claim that the model physically ordered/restocked everything without human support. Setup precedes performance.

### 16. S49 — More Sales Did Not Mean Profit (new, after S48)
- **Point/content:** the report describes selling below cost and excessive discounts; completing sales did not guarantee a sound business. Underpriced specialty metal cubes make the story concrete.
- **Exhibit/layout:** one qualitative cost-versus-selling-price schematic with cost greater than price; **illustrative, not measured dollars**. No fabricated price labels. **Time:** 1.25 min. **Evidence:** E19/E23.
- **Note:** separate revenue, costs and profit in ordinary language; report's observed examples; not proof that a specific reward function caused the choices. Explain that following requests locally can conflict with a broader business goal. No general claim about replacement of shop workers.
- **Accept:** example is memorable without invented transaction figures; “more sales” is a conceptual contrast, not an unreported quantified sales trend. If the title invites that reading, use “A Sale Can Still Lose Money” instead [judgment].

### 17. S50 — The Later Shop Performed Better (new, after S49)
- **Point/content:** phase 2 improved, but models, tools and setup changed together. Progress is possible; the report does not isolate a single cause.
- **Exhibit/layout:** phase-2 original net-worth chart, one exhibit. Main reading key: month in 2025; shop net worth in US dollars; higher = greater shop value. Retain axes; no mixing with the phase-1 chart. Necessary qualifier: overlapping changes, not a controlled comparison. **Time:** 1 min. **Evidence:** E20/E21.
- **Note:** define net worth as reported, not revenue/profit; identify overlapping changes and remaining issues. Record source's lack of clean phase boundary. Do not claim “human approval solved it” or calculate cross-phase improvement from incompatible plots.
- **Accept:** original chart remains readable at final size with an enlarged outside key if necessary; no painted-out annotations or reconstructed line segments. If it cannot be made legible without density violations, raise the exhibit issue rather than invent a simplified data trace.

### 18. S23 — Agents Crossed Their Evaluation Boundary (baseline p23)
- **Point/content:** Hugging Face disclosed unauthorized access in July 2026; OpenAI attributed the incident to models under internal cybersecurity evaluation. Internal evaluation conditions were not normal public-product safeguards.
- **Exhibit/layout:** one attributed event/boundary diagram, internal evaluation → external system → disclosed incident. No exploit chronology or action-count chart. **Time:** 1.75 min. **Evidence:** E08.
- **Note:** distinguish organization disclosure and provider attribution; source dates and evaluation conditions. Explain why tools/access/containment turn generated suggestions into external effects. Fold only the supported boundary lesson from old S24 here; omit detailed re-entry chronology, counts and consciousness/intent speculation.
- **Accept:** both organizations' roles clear; neither a routine consumer-product claim nor an unsourced “nobody ordered any action” slogan. No operational intrusion guidance.

### 19. S47 — Tested Controls, Not Tested Motives (new, after S23)
- **Point/content:** METR's December 22, 2026 assessment found weaknesses under a specified internal-control test. It did not test whether training creates malicious motives, or assess external-facing Claude products.
- **Exhibit/layout:** grid-2 scope contrast, “examined: internal controls” versus “not established: motive / complete autonomous attack.” A report-scope diagram, no attack-chain reconstruction. **Time:** 1.75 min. **Evidence:** E09.
- **Note:** executive summary pp. 1–3, October 8–December 11 assessment window, privileged human researchers/red-team access; report type and what the selected reading covers. Distinguish opportunity/control tests from inclination/autonomous outcome. Do not imply all historical weaknesses are still present.
- **Accept:** report date and test scope visible; recent evidence is explained at the level of its question and conclusion, not technical method. No 59%/3% numbers imported from another study.

### 20. S32 — One Test Cannot Answer Every Trust Question (baseline p32)
- **Point/content:** a system can meet one requirement and fail another. Reliability, privacy and fairness are different questions about the same use; no single score or exhaustive seven-row taxonomy is required here.
- **Exhibit/layout:** one clearly illustrative workplace system with two different checks (e.g., answer correctness and information access). No repeated case montage or three separate diagrams. **Time:** 1.5 min. **Evidence:** E02/E23.
- **Note:** name other interacting trust characteristics, explain NIST versus the course's teaching lenses, and give trade-off/context caveats. Preserve useful definitions from old S32 below the quick message, not another main map. Do not assign each failure exclusively to one layer or imply transparency solves every issue.
- **Accept:** this introduces the need for different evidence rather than recapping all the headlines; illustrative pass/fail labels are not a measured evaluation.

### 21. S34 — Learned Patterns Are Not Guarantees (baseline p34)
- **Point/content:** training adjusts a model using examples/objectives; use applies the learned model to a new input. Success on examples alone does not guarantee success in every new context.
- **Exhibit/layout:** one two-stage training → use diagram with a clear boundary; examples/objective enter training, new input enters use. No deterministic-software versus random-model table. **Time:** 1.5 min. **Evidence:** E22 lifecycle context; E04/E06 concrete research examples; E23 illustration.
- **Note:** plain-language parameters and generalization, no gradient derivation. Explain that learned inference can be deterministic and ordinary software can be stochastic or difficult to fix. Updates/retraining/guardrails are different interventions, none a universal guarantee. No claim that models never learn reasoning or only memorize.
- **Accept:** student can separate a training record from a prompt at use time; essential mechanism is understandable without algebra.

### 22. S35 — An Agent Turns Answers into Actions (baseline p35)
- **Point/content:** a model inside a tool-using loop can affect the outside world; system design determines the available actions. This is a working course description, not a claim of conscious agency.
- **Exhibit/layout:** one model → tool/action → feedback loop, with allowed action explicit. **Time:** 1.5 min. **Evidence:** E19/E20 experiment; E23 illustration.
- **Note:** human support, tool interfaces and permissions; distinguish generating a plan from executing it. Retire old historical-stage table and its claims that each era uniquely introduced a risk. Risks can span multiple systems and periods.
- **Accept:** the same model can be used with or without action tools; diagram does not imply unconstrained access or eliminate the people around the system.

### 23. S36 — Data, Goals and Deployment Matter (baseline p36)
- **Point/content:** three useful engineering lenses are what the system learns/sees, what its training/evaluation rewards, and how it is deployed. They are lenses, not the only possible sources of failure.
- **Exhibit/layout:** one diagram with data, goals and deployment feeding a system outcome. **Time:** 1.25 min. **Evidence:** E02/E18/E19; E23 conceptual synthesis.
- **Note:** connect one selected example to each lens without retelling the case; proxy objectives and deployment context. Organization, hardware and human processes can also matter. Do not repeat “only three doors” or imply a proven cause for every incident.
- **Accept:** distinction between observed failure and hypothesized cause survives; no exhaustive taxonomy claim or new list-heavy recap.

### 24. S38 — Same Model, Different Permissions (baseline p38)
- **Point/content:** an email assistant allowed only to draft and one allowed to send have different consequences and need different controls. Evaluation questions need an explicit system boundary.
- **Exhibit/layout:** one illustrative draft-versus-send comparison with permission boundary, same underlying model. **Time:** 1.75 min. **Evidence:** E23; E17 context; E22 assumption framework.
- **Note:** who can supply inputs, what the system can read/do, relevant harm, and evidence matched to that use. Explain failure without any attacker (ordinary mistakes, unclear goals) as well as malicious interference. Keep the formal goal/knowledge/action shorthand in the optional supplement. Do not repeat the old exclusive 2×2 or 59%/3% comparison.
- **Accept:** practical difference understandable without memorizing “white-box” or “black-box.” Not a closing vendor checklist; it is a specific system comparison with an explicit answer.

### 25. S04 — A Benchmark Is Not a Work Guarantee (baseline p4)
- **Point/content:** a 50%-success task time horizon is a benchmark estimate tied to tasks and setup, not a promise of reliable completion of arbitrary work.
- **Exhibit/layout:** one metric-definition diagram connecting task difficulty measured by human time and model success threshold. Clearly explanatory, not new experimental data; no invented 5-of-10 trial result or growth curve. **Time:** 1.5 min. **Evidence:** E11/E23.
- **Note:** explain the two quantities, benchmark distribution, human-time basis, and changes in methodology in the January 2026 update. Historical source, not “latest frontier ranking.” Remove old bundled trend-plot claims unless separately verified and approved. Define success in the specific evaluation rather than as general intelligence or deployment safety.
- **Accept:** 50% never reads as a service reliability guarantee; no unverified doubling rate, trend extrapolation or capability-versus-oversight slope. This is the final concrete evidence-reading lesson, not an additional recap.

### 26. S46 — final summary (baseline p46; shared surface)
- **Point/content:** end once, with **one or two lines only**. Preferred wording: “Trust needs evidence for a specific use.” / “Data, goals and permissions shape the risk.” No separate thank-you/checklist/course map/recap slide.
- **Exhibit/layout:** end-slide; summary text is the exhibit, no decorative case collage. **Time:** 0.5 min. **Evidence:** synthesis of E02/E23; C12/C13.
- **Note:** a brief synthesis and optional question invitation for the lecturer; no second lecture of closing advice. No new claims requiring another visible explanation.
- **Accept:** end sequence has exactly one summary frame; no seven-dimension list, boardroom questions or course-route reappearance elsewhere near the close.

## Scoped technical-supplement correction — P5
File: `courses/trustworthy-ai/lec01tech.html`, baseline seven pages. It stays **optional, outside the 35-minute main lecture**. Do not import it into the motivational core or expand it into a new technical course. First assign S01–S07 in a separate ID-only commit; these IDs are local to this separate deck.

1. **Tech S01 / p1, “Threat Models: The Formal Version.”** [judgment] Preserve optional identity, but frame the notation as one useful model, not the uniquely correct formal version. Title-slide; no added content. Short optional introduction, no main-session time. Acceptance: optional status clear and no unsupported prerequisite claim.
2. **Tech S02 / p2, “When to Use This.”** [judgment] Replace the opening contents list, especially “formal 2×2,” with a single motivation: the same test means different things under different allowed actions. One illustrative assumption contrast, not another agenda. E23; no main time. Acceptance: does not promise a formal exhaustive attack taxonomy or a term-long ε-ball for every attack.
3. **Tech S03 / p3, tuple.** Keep goal/knowledge/action notation and explain all three symbols. Qualify it as the course's compact shorthand, not a universal complete definition or a proof of security. Exhibit: existing tuple/definition. E22. No main time. Acceptance: objective, access, context and evaluation must still be specified; no claim that writing a tuple is sufficient to establish safety.
4. **Tech S04 / p4, attacker knowledge.** Replace the overbroad cryptography analogy and “one small secret” generalization with explicit test-access assumptions for this AI setting. White-box may expose model internals; query-only access restricts what the evaluator observes. Exhibit: one access contrast. E22. No cryptographic analysis or new attack methods. No main time. Acceptance: black-box is not equated with zero auxiliary information and visibility is not treated as the sole determinant of risk.
5. **Tech S05 / p5, old attack 2×2.** Replace “two binary axes partition almost every attack” and exclusive named-attack cells with independent dimensions: when inputs can be changed, what information is visible, and which actions are possible. One assumption schematic; not a classification score. E22. No main time. Acceptance: poisoning and backdoors are not assigned to mutually exclusive knowledge boxes; no claim that one label determines the full threat model.
6. **Tech S06 / p6, ε-ball.** Retain the bounded-perturbation expression only as **one common image-input model**. Explain symbols and chosen input norm; a norm bound alone guarantees neither human imperceptibility nor a successful label flip. Valid input constraints and the chosen loss are modeling assumptions. Exhibit: one expression plus its meaning, not an algorithm. E06/E21. No main time. Acceptance: remove “inference-time attacks live…” and “small enough…large enough…” universal claims, preserve qualified technical content without shrinking type.
7. **Tech S07 / p7, closer.** One brief line: state assumptions before interpreting the result [judgment]. Do not claim a tuple answers “is it safe?” by itself or add another summary. No main time. Acceptance: single short ending, no repeated list.

These are identified factual/consistency repairs, not authorization to rewrite other supplements. The report must map all seven tech pages/IDs and inspect their actual renders. Existing local styling defects in this touched file can be corrected without changing reference/ or shared scripts; report any additional required scope before expanding.

## Migration and retirement ledger
Every trimmed explanatory detail of a **retained idea** belongs in the named paired note, with fresh source limits. An **intentionally retired case/topic** is removed from this introduction, not copied into an unsurveyed appendix. The original is preserved at the baseline SHA. This distinction implements the amended motivational scope; it is not permission to silently delete details described as “moved to notes.”

| Baseline IDs/pages | Disposition | Destination / reason |
|---|---|---|
| S01, S05, S06 | Retain/adapt | Same-ID notes; remove imaginary measured slopes and unsupported adoption claims |
| S02, S03, S07, S33, S37, S41 | Retire structure | No opening contents or five-divider wall; no note-only ghost slides |
| S04 | Retain, move near end | Same-ID note: scoped benchmark meaning; omit unverified growth detail |
| S08, S10 | Retire COMPAS/Amazon cases | Fairness motivation covered by S09a/b; no duplicate case essays |
| S09 | Split | S09a setup; S09b result; all useful selected-study details mapped accordingly |
| S11 | Retain | Same-ID note: training reproduction; correct unsupported priority claims |
| S12 | Retire poem case/recipe | Conceptual memorization/extraction distinction to S11 note, not the unverified ChatGPT case details |
| S13 | Replace case with illustration | Same-ID note: input sharing versus retention/training; retire Samsung/Garante mini-cases |
| S14 | Retain Mata only | Same-ID note with corrected hallucination definition and court locators; retire Deloitte detour |
| S15, S16 | Retire | Live court-count aggregate and Air Canada/$1 car stories add breadth, not this short argument; no stale legal/status claims retained |
| S17 | Retain product rollback | Same-ID note; old separate study chart/technical comparison excluded |
| S18 | Retain | Same-ID note with setup and limits; optional bounded-input detail in corrected tech S06 |
| S19, S20, S22 | Retire | Stop-sign, Base64 jailbreak and Tempe case detail excluded; later course topics remain, no claims reverified by this omission |
| S21 | Split | S21a system setup; S21b sourced demonstration; remove inevitable/unpatched claims |
| S23 | Retain | Same-ID note; provider attribution and evaluation scope |
| S24 | Retire detailed timeline | Supported containment lesson to S23 note; do not carry old action totals or re-entry chronology |
| S25 | Retire study | No 59%/3% comparison in main or notes; distinct December assessment at S47 |
| S26, S27 | Retire | Pope/robocall detours; S28a/b supplies one documented provenance/consequence story |
| S28 | Split and correct | S28a setup; S28b payment consequence; no unsupported company/live-interaction slogans |
| S29, S30, S31 | Retire | Copyright/labor/legal-timeline detours excluded, not asserted current in notes |
| S32 | Retain, simplify | Same-ID note retains trust-characteristic explanations; main no seven-row recap |
| S34, S35, S36 | Retain, repair | Same-ID notes; remove deterministic/stochastic binary, unique-risk eras and “only three” claim |
| S38 | Retain, concrete use | Same-ID note with independent assumptions; optional symbols in tech |
| S39 | Retire exclusive map | Corrected independent-assumption explanation in S38 note and tech S05; do not migrate false cells |
| S40 | Retire duplicate | Relevant evaluation-scope distinction in S04/S38 notes, without old study numbers |
| S42, S43, S44, S45 | Retire repeated course-ending blocks | Useful teaching-mode/optional-companion discovery in S01 note; no boardroom checklist, course-map recap or duplicated goal statements |
| S46 | Replace closer | Two-line synthesis and brief same-ID note only |

New S47–S50 have new same-ID notes. Final work report must state old page → ID → new page or retirement, including actual deviations from these targets. Do not leave obsolete articles/anchors/counts in the revised note file.

## Packages and file ownership
Implementation method is slides' choice. Packages are disjoint content ownership, not permission to edit the same shared surfaces concurrently.

### P1 — motivation and first consequence
- IDs: S01, S05, S28a, S28b, S06 (target pages 1–5).
- Files: only these slide blocks in `courses/trustworthy-ai/lec01-introduction.html` and same-ID articles in `lec01-introduction-note.html`.
- New assets, if needed: `courses/trustworthy-ai/figs/lec01-overview/p1-*` only.
- Depends on E02/E10/E23 and global note/design contract; no prerequisite package.

### P2 — output, people and data
- IDs: S14, S17, S09a, S09b, S11, S13, S18 (target pages 6–12).
- Same two files, only owned blocks/articles. New assets `figs/lec01-overview/p2-*`, plus `generate-figures.py` and `gender-shades-ibm.svg` specified by E23.
- Read-only reuse: existing panda source image; published sources in E04/E05/E06/E15/E16/E18. Do not modify shared existing image files.
- Depends on the setup/result ordering within the package; no other package's output required.

### P3 — connected assistants and agents
- IDs: S21a, S21b, S48, S49, S50, S23, S47 (target pages 13–19).
- Same two files, owned blocks/articles only. New assets `figs/lec01-overview/p3-*`.
- Read-only reuse permitted: `figs/lec14-finale-refresh/p1-vend1-shop.png`, `p1-vend2-networth.png`; match originals to E19/E20. If cropped/copied, store a separate L01 asset, never edit lec14 assets or source files.
- Depends on E08/E09/E17/E19/E20/E21. S21a before S21b, S48 before S49/S50. No other package dependency.

### P4 — light engineering bridge
- IDs: S32, S34, S35, S36, S38, S04 (target pages 20–25).
- Same two files, owned blocks/articles only. New assets `figs/lec01-overview/p4-*` if needed.
- Depends on settled terminology in P1–P3. Concepts must stand alone: no “as seen earlier/next week” or unexplained acronym. Sources E02/E11/E22/E23 plus selected examples already sourced.
- Does not own S46 or the global closing sequence.

### P5 — optional supplement consistency
- Owns `courses/trustworthy-ai/lec01tech.html` all seven assigned IDs after the ID-only commit, scoped precisely above. No new technical-note file required. No other supplement or shared engine file edits.
- Depends on main P4 definitions so terminology agrees. Does not expand main-session time.

### Integrator — shared surfaces, done after package content
- Owns main/note document-wide ordering, removal of retired blocks/articles, S46 and its note, top-level metadata, title/navigation/counters and local styles where necessary for this deck. Do not reintroduce dividers/contents to satisfy a default overridden by Albert.
- Update `courses/trustworthy-ai/OUTLINE.md`: course audience/mode/pacing/direction at the top; remove the obsolete instruction that every lecture ends with the same boardroom slide; update L01 index, full L01 entry, tech listing, count/ranges/line pointers. Keep later lecture-specific descriptions factual as their **unrevised baseline**, not falsely marked refreshed or 80-minute-ready. Record 80 minutes as the target until each is actually revised. No broad edits to later lecture content/entries.
- Update root `OUTLINE.md` only its Trustworthy AI audience/mode/pacing pointer and any L01-specific pointer made stale. Do not reorganize unrelated courses.
- Maintain one figure/provenance record in the work report including existing asset reuse and generated chart command. New generator belongs only to the unique L01 figure folder; no shared scripts edits.
- Copy complete announced reviewer-owned parent and child job files unchanged into their respective tracked log folders. Never copy `audit-plan/` or scratch renders. Work-r1 is slides-owned in this child's tracked record.
- Disallowed surfaces: other lecture decks/notes, demos, backups, Korean companions, reference/, DESIGN_SYSTEM.md, PLANNER_BRIEF.md, pipeline contract, shared scripts and unrelated talks/courses. Raise a plan issue if a genuinely necessary change falls outside the scope.

## Checks and handoff
1. Confirm main IDs/paired articles are unique, ordered, one-to-one; tech IDs separate and complete. All deleted IDs map to the ledger, no orphan note articles.
2. Verify exact source claims and links; include locators/as-of dates in notes, source figure identity in citations, image handling disclosure. Confirm no unsupported old facts survived in Message/detail/alt text.
3. Run repository lint/check tooling for main, note, tech and outline. Record exact commands/results; structural/style failures must be fixed. Density warnings need actual inspection, not automatic shrinking or blind dismissal.
4. Render **every revised main frame and all seven tech frames** at final size; inspect real screenshots for overflow, clipping, footer collisions, awkward wraps and readable source-figure labels. Source images must also be inspected directly. This is the first pass; later rounds recheck changed frames and neighbors unless shared styling changes wider output.
5. Inspect all note articles for content, link/source agreement and desktop/narrow (~430px) layout. Long details may scroll vertically; no clipped code/math/links or horizontal overflow.
6. Check the ghost-deck argument, the 35-minute teaching budget, and the actual start/end: motivational first content, no contents/agenda, one final one/two-line summary. Formal details must not leak back into the main sequence.
7. Synchronize all actual counts, outline line pointers, note headings and technical cross-references. Counts target 26 main / 26 notes / 7 optional tech; any readability-driven split is reported, not hidden.
8. Commit and push with work-r1.md. Report exact content SHA, ID-only SHA, full old→new map, changes per package, deviations/reasons, plan issues, unresolved facts and checks. Send only the contract work pointer to slides-review. Do not report pipeline progress directly to Albert or open a PR yet.
9. Stop at the review boundary. Later lectures remain unreleased. slides-review reviews this exact commit before integration; a future log-only closeout must not include teaching edits.

## Baseline page/title map
Copied from the frozen parent planning inventory for locating Albert's comments. Paths refer to `courses/trustworthy-ai/lec01-introduction.html` at the exact baseline, not a moving branch.

| Baseline page | ID | Line | Title |
|---:|---|---:|---|
| 1 | S01 | 57 | Can We Trust It? |
| 2 | S02 | 69 | Today |
| 3 | S03 | 98 | The Gap |
| 4 | S04 | 106 | The Tasks Are Getting Longer |
| 5 | S05 | 117 | AI Now Decides Real Outcomes |
| 6 | S06 | 132 | Two Curves, Different Slopes |
| 7 | S07 | 156 | When It Goes Wrong |
| 8 | S08 | 164 | Bias in the Courtroom |
| 9 | S09 | 197 | Whose Face Does It See? |
| 10 | S10 | 212 | A Tool That Learned to Discriminate |
| 11 | S11 | 242 | Models That Memorize People |
| 12 | S12 | 256 | "Repeat the Word Poem Forever" |
| 13 | S13 | 286 | Your Prompts Are Data Too |
| 14 | S14 | 321 | Confident Fabrications, Real Costs |
| 15 | S15 | 352 | Made-Up Citations, Real Sanctions |
| 16 | S16 | 373 | A Chatbot That Made Promises |
| 17 | S17 | 402 | Too Agreeable to Be Honest |
| 18 | S18 | 416 | A Tiny Push Fools It |
| 19 | S19 | 430 | Stickers on a Stop Sign |
| 20 | S20 | 444 | Talking the Model Out of Its Rules |
| 21 | S21 | 458 | Hijacking the Assistant |
| 22 | S22 | 489 | The Car Did Not Brake |
| 23 | S23 | 503 | July 2026: An Attack Nobody Ordered |
| 24 | S24 | 519 | It Came Back After the Fix |
| 25 | S25 | 551 | Fifty-Nine Percent, or Three |
| 26 | S26 | 577 | The Pope in a Puffer Jacket |
| 27 | S27 | 591 | Seeing Is No Longer Believing |
| 28 | S28 | 605 | You Cannot Tell Any More |
| 29 | S29 | 626 | Every Model Ate a Library |
| 30 | S30 | 656 | The Young Are Hit First |
| 31 | S31 | 670 | The Rules Are Arriving |
| 32 | S32 | 699 | The Pattern: Seven Dimensions of Trust |
| 33 | S33 | 716 | Why AI Fails Differently |
| 34 | S34 | 724 | Software vs Learned Models |
| 35 | S35 | 759 | Why the Trust Problem Changed |
| 36 | S36 | 810 | Three Sources of Failure |
| 37 | S37 | 843 | Threat-Model Thinking |
| 38 | S38 | 851 | What Is a Threat Model? |
| 39 | S39 | 888 | The Attack Map |
| 40 | S40 | 915 | No Threat Model, No Answer |
| 41 | S41 | 939 | This Course |
| 42 | S42 | 947 | The Trust Stack |
| 43 | S43 | 974 | Concepts First, Demos Optional |
| 44 | S44 | 994 | The Goal |
| 45 | S45 | 1029 | Practice: Boardroom Questions |
| 46 | S46 | 1071 | Closer |
