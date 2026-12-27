# Trustworthy AI refresh — stages 1–3 for Albert's approval

**Not a build order.** Stage 4 (complete slide specifications, source closure and file-bounded packages) follows approval. No later lecture is authorized by this file alone.

Baseline: `cb0133b7946147170060e7d581e9c3068ce5b5b5`.
Target: `courses/trustworthy-ai/`, existing English lectures 01–14 and paired instructor notes.
Request: C01–C09 in requests.md. Source register: evidence.md. Design authority remains the repository DESIGN_SYSTEM.md, not this proposal.

## Stage 1 — audience, objectives, time, exclusions

### Audience and teaching promise
Working graduate students from mixed disciplines; many do not code or have a machine-learning background. Keep the intellectual level graduate, but make technical prerequisites explicit. Teach enough engineering to explain **why a failure happens, how evidence is obtained, what a mitigation changes, and what remains uncertain**. Do not reduce the course to either sensational headlines or a catalogue of papers.

By the end, students should be able to:
1. Distinguish a useful AI capability from evidence it is dependable in a particular workflow.
2. Identify the relevant data, objective, access, decision and affected people.
3. Read a simple evaluation, including its population, denominator, baseline and limits.
4. Ask a concrete question about prevention, monitoring, human responsibility and recovery.

Keep the existing 14-lecture topic sequence. Change exposition, depth and pacing rather than silently removing an entire subject. English remains the working language. Do not infer new grading or attendance rules.

### Time
- Lecture 01: propose **35 minutes**, within the requested 30–40.
- Lectures 02–14: **80 minutes each**, including transitions and the concluding synthesis; not 80 minutes plus an unbudgeted case tour.
- Total planned teaching time: 1,075 minutes (17 h 55 min); no new exam or problem-session time inferred.
- Lecture count and layout are targets, never density ceilings. More visual steps may explain the same idea more clearly without increasing speaking time.

### Exclusions / main-versus-note rule
- No proofs, optimizer derivations, attack implementations, long benchmark tables or paper-by-paper technical surveys in the core presentation.
- Keep one or two essential technical ideas per lecture, introduced through a picture or a small concrete example. Use a formula only if it genuinely lowers the explanation burden; explain every symbol actually shown.
- No compulsory coding or new in-class exercises. Optional demos may remain discoverable, but their setup/time is outside the core and they are not promised unless maintained.
- Do not rewrite unrelated courses, private exams, backups, reference/ or shared scripts. Existing technical supplements are not a new required course; edit them only for an identified consistency or factual issue in the scoped lecture plan.
- Recent is not automatically important. Prefer a dated, well-supported case/paper with an intelligible lesson over a larger number of headlines.

### Note contract
Each slide pairs with one same-ID article, ordered for fast use:
1. **Message:** one short statement of the point, including the essential qualifier.
2. **Explanation / reading the slide:** enough to teach the mechanism or read the exhibit without reopening the paper.
3. **Details and sources:** background, exact setup, limits, optional technical depth, links with page/section/figure locators and as-of dates.

No transcript padding or repeated takeaway boilerplate. Longer detail may be visually subordinate/collapsible, but must remain discoverable. Details removed from a slide must be migrated, not assumed present. False or unsupported old statements must be corrected or explicitly withheld, not archived as unquestioned truth. Inspect notes at a narrow viewport as well as desktop.

## Stage 2 — evidence map and update policy

### Introductory evidence spine

| Purpose | Evidence | Teaching use | Status / limit |
|---|---|---|---|
| Multiple trust questions | E02 NIST | Context and trade-offs, not a trust score | Verified framework; our course taxonomy is not its exact taxonomy |
| Benchmark versus deployment | E11 METR TH1.1 | What a 50% time horizon does and does not mean | Historical January 2026 panel, not latest ranking |
| Fairness | E03 Gender Shades | Aggregate performance can hide unequal errors | Historical audit; inspect exact figure cells before build |
| Privacy | E04 GPT-2 extraction | Learned information can reappear | Historical research; no identifying strings on slide |
| Reliability | E05 Mata | Plausible-looking authority still needs verification | Primary order; no universal liability claim |
| Robustness | E06 adversarial image | Deliberate input change can change prediction | Controlled demonstration, not field prevalence |
| Connected-assistant security | E07 EchoLeak | Outside text must not become authority | Primary access unresolved; source closure or labeled fictional fallback required |
| Agent safety | E08 July 2026 incident | Tool access and containment change consequences | Attributed internal-evaluation incident; omit exploit recipe |
| Recent frontier | E09 METR Dec. 22 assessment | Controls tested separately from motives | Independent technical assessment, internal systems only |
| Provenance / workplace consequence | E10 Hong Kong fraud | Seeing a familiar face is not authorization | Pre-recorded meeting, not demonstrated live interaction |
| Optional legal context | E12 EU chronology | Dates and scope matter | Note-only here; other jurisdictions pending verification |

This is a deliberately bounded survey for the introduction, not a claim to have updated all fourteen lectures. Stage 4 will inspect the actual figures and every retained case detail, including secondary material moved into notes.

### Per-lecture evidence strategy
Each later lecture gets its own source register from its frozen baseline. Retain a small number of canonical studies only for the concepts they make clear. Reopen original papers, official incident reports and current policy/status pages before asserting currency. Add one or two strong recent examples where useful, without turning every week into an exhaustive 2026 survey. Separate:
- real incident from research demonstration;
- measured result from hypothesis or illustrative example;
- published paper from preprint or company claim;
- historical behavior from current-service behavior;
- legal allegation, order, settlement and final status.

Avoid live cumulative counts unless they add teaching value and have a reproducible snapshot. Avoid unsupported "all", "never", "guarantees", "cannot tell" and "safe" conclusions. A dated old result can remain valuable; the problem is passing it off as current. Research cutoff is 2026-12-27 for this proposal; later lecture plans record their own verification date.

## Stage 3 — course argument and title sequence

**Argument:** Trustworthy AI is a property of a system in a context, not a badge attached to a powerful model. Different failures require different evidence and controls. Students learn to connect a headline to a mechanism, an evaluation and a practical decision.

Proposed lecture-title sequence (topic order unchanged; final wording is a teaching judgment):

| Lecture | Proposed teaching question/title | Essential engineering concept | Time |
|---|---|---|---:|
| 01 | Can We Trust It? | Training versus use; model versus agent; threat/evaluation scope | 35 |
| 02 | Protecting People's Data | Differential privacy as bounded individual influence; utility trade-off | 80 |
| 03 | Did This Record Train the Model? | Membership inference, false alarms and base rates | 80 |
| 04 | When Models Repeat Training Data | Memorization versus extraction; access and prompting conditions | 80 |
| 05 | What Does It Mean to Forget? | Removal versus suppression; comparison with retraining | 80 |
| 06 | Fluent Answers Can Be Wrong | Factuality, uncertainty, calibration and verification | 80 |
| 07 | When Training Rewards the Wrong Behavior | Proxy objectives, sycophancy, reward gaming; explanation limits | 80 |
| 08 | Small Changes, Different Decisions | Perturbations, threat models and robust evaluation | 80 |
| 09 | When Training Data Is Attacked | Poisoning versus backdoors; trigger and clean behavior | 80 |
| 10 | Why Safety Refusals Fail | Safety training, adaptive evaluation and attack budget | 80 |
| 11 | Is This Content Authentic? | Detection versus watermarking versus provenance | 80 |
| 12 | Fair to Whom? | Group errors, competing criteria and context-dependent trade-offs | 80 |
| 13 | When Data Becomes Instructions | Trust boundaries, indirect injection and least privilege | 80 |
| 14 | What Should We Delegate? | Agent permissions, oversight, control and cumulative risk | 80 |

These are learning targets, not source-backed empirical claims. Existing canonical technical definitions are reused/adapted, not needlessly rederived. The course is broader than the executive talk (E14); workplace relevance must not replace engineering explanation.

### Typical 80-minute rhythm (flexible within 80)
- 8 min: workplace motivation and question.
- 12 min: minimum vocabulary and prerequisite recap.
- 18 min: one concrete mechanism / worked example.
- 18 min: representative evidence and how to read it.
- 16 min: recent case/paper, mitigation and limits.
- 8 min: practical decisions and one concluding synthesis.

A lecture-specific budget replaces this template before building. No automatic 45/60/90-slide quota. No obligation to invent an activity to fill time.

## Lecture 01 proposed 35-minute arc

Keep the recognizable five-section structure, but reduce the crowded case tour and replace repeated summary pages with more explanatory space. Target **33 main frames**, not a hard count. Seven failure lenses are introduced once, as one map over two readable frames; categories overlap and accountability/transparency cut across them. Older parallel examples and detailed legal/labor-market material become optional, verified instructor detail rather than additional main-slide detours.

| Section | Includes | Minutes |
|---|---|---:|
| 01 — Capability and consequence | Title/contents, workplace stakes, capability versus assurance, one benchmark limitation | 5 |
| 02 — Different ways to fail | Seven representative lenses plus one December 2026 assessment; one integrated map | 12 |
| 03 — How learned systems work | Training/use, model/agent, data/objective/deployment, evaluation limits | 7 |
| 04 — Ask a testable question | Harm and goal, access and allowed actions, assumptions, relevant evidence; failures without attackers | 7 |
| 05 — The course and your work | Course route, learning mode, one decision checklist and closer | 4 |
| **Total** | | **35** |

### Proposed title sequence and stable-ID trail
This is the stage-3 argument/title/time proposal, **not yet the complete stage-4 slide spec**. Exhibit choices, required wording, migration destinations and acceptance checks will be finalized after approval. `[judgment]` applies to title and main/note selection.

| Target frame | ID | Proposed title / role | Baseline page | Minutes |
|---:|---|---|---:|---:|
| 1 | S01 | Can We Trust It? | 1 | 0.50 |
| 2 | S02 | Today's route | 2 | 0.50 |
| 3 | S03 | 01 — Capability and consequence | 3 | 0.25 |
| 4 | S05 | AI reaches real decisions | 5 | 1.00 |
| 5 | S06 | Capability is not assurance | 6 | 1.50 |
| 6 | S04 | Benchmarks are not workplace guarantees | 4 | 1.25 |
| 7 | S07 | 02 — Different ways to fail | 7 | 0.25 |
| 8 | S09 | One system, unequal errors | 9 | 1.25 |
| 9 | S11 | Training information can reappear | 11 | 1.25 |
| 10 | S14 | Plausible citations can be fabricated | 14 | 1.25 |
| 11 | S18 | A small change can flip a prediction | 18 | 1.25 |
| 12 | S21 | Outside text can redirect an assistant | 21 | 1.25 |
| 13 | S23 | Agents crossed their evaluation boundary | 23 | 1.50 |
| 14 | S47 (new, after S23) | Tested controls are not tested motives | — | 1.25 |
| 15 | S28 | A familiar face is not authorization | 28 | 1.25 |
| 16 | S32a | Trust questions: people and information | 32 | 0.75 |
| 17 | S32b | Trust questions: behavior and control | 32 | 0.75 |
| 18 | S33 | 03 — How learned systems work | 33 | 0.25 |
| 19 | S34 | Training and use are different stages | 34 | 2.00 |
| 20 | S35 | Models answer; agents can act | 35 | 1.75 |
| 21 | S36 | Data, objectives and deployment matter | 36 | 1.50 |
| 22 | S48 (new, after S36) | Test performance has a scope | — | 1.50 |
| 23 | S37 | 04 — Ask a testable question | 37 | 0.25 |
| 24 | S38a | Start with the harm and goal | 38 | 1.50 |
| 25 | S38b | Specify access and allowed actions | 38 | 1.50 |
| 26 | S39 | Different assumptions, different tests | 39 | 1.50 |
| 27 | S40 | Which evidence fits this workflow? | 40 | 1.25 |
| 28 | S49 (new, after S40) | Failure does not require an attacker | — | 1.00 |
| 29 | S41 | 05 — The course and your work | 41 | 0.25 |
| 30 | S42 | The course route | 42 | 1.00 |
| 31 | S43 | Concepts, evidence and decisions | 43 | 0.75 |
| 32 | S45 | Before delegating, ask these questions | 45 | 1.50 |
| 33 | S46 | Trust requires context | 46 | 0.50 |

S47 is a short, attributed summary of E09, not an operational explanation of how to bypass monitoring. S21 is conditional on E07 source closure; a fictional workplace illustration is acceptable if explicitly labeled and not presented as a real incident. S28 uses E10's documented pre-recorded conference, not the baseline's universal claim that nobody can tell fakes apart.

### Main-to-note migration proposal
Remove these IDs from the core main sequence, do not reuse them: S08, S10, S12, S13, S15, S16, S17, S19, S20, S22, S24, S25, S26, S27, S29, S30, S31, S44.

Their unique explanatory value is either integrated into the relevant retained article or kept as clearly optional further reading there. Stage 4 must give an explicit old-ID → host-article mapping and source status; it must not copy stale counts, statuses or causal claims uncritically. Redundant rhetorical summaries may be removed rather than duplicated in notes. The core retains seven lenses without requiring a separate story for every older example. No new backup deck is required solely to keep clutter alive.

### Priority repairs for the full plan
1. `[judgment]` Main S06/page 6: rising capability/oversight curves → a capability-versus-assurance contrast without invented measured slopes. Reason: the old cartoon invites an empirical reading unsupported by data.
2. Main S34/page 34: deterministic software versus probabilistic unpatchable models → explicit rules versus learned patterns, with training separated from use. Reason: learned inference can be deterministic and ordinary software can also be probabilistic or hard to debug.
3. Main S35/page 35 and S42/page 42: unique risks per era/layer → overlapping risks and increased action surface. Reason: privacy, bias and prompt injection do not belong exclusively to one model generation or stack layer.
4. Main S39/page 39: exclusive 2×2 attack assignments → independent assumptions about access, timing and permitted actions. Reason: an attack class is not restricted to the box assigned in the old slide.
5. Main S28/page 28: "You Cannot Tell Any More" and the three big-number slogans → E10's scoped workplace case. Reason: a convincing fraud is not evidence that all synthetic media is undetectable.
6. `[judgment]` Notes: preserve the fast Message layer, reduce duplicated script/case-background narration, retain substantive mechanisms and precise sources below it. Reason: lecturer scanning should not require reading the whole case essay.

These are plan decisions, not findings against slides' future implementation. Full change requests will carry exact paths/lines in the lecture-specific work order.

## Coverage table

| Request | Baseline issue / relevant surface | Planned response | Package / stage |
|---|---|---|---|
| C01 | All active lecture/note pairs | Paired content/evidence/visual reviews | Sequential lecture jobs |
| C02 | Course/root audience statements; Lec01 S34–S43 | Graduate mixed-background mode; prerequisite-light explanation | Global metadata + each lecture |
| C03 | Lec01 especially S08–S32; formula-heavy later blocks | One clear visual point; essential mechanism retained; details migrated | Per-slide stage 4 |
| C04 | Lec01 ~40; many later decks ~90 min | 35 / 80-minute explicit budgets, no hidden overflow | Notes pacing + outline |
| C05 | Old dated cases and frontiers | Small selected recent evidence spine; primary-source verification | Evidence registers |
| C06 | Broad survey with weak workplace decision link | Concrete consequences and a practical evaluation question | Each lecture's arc |
| C07 | Existing S01–S46 note articles, often repetitive | Message → explanation → details/links; exact migration map | Every revised slide/note pair |
| C08 | Current-status claims; dates/counts; overgeneralizations | Reverify, date, qualify, correct or withhold | Claim/source ledger |
| C09 | All lectures | 01→14 sequential, commit checkpoints, one reviewed PR, Slack commit/limit updates | Job orchestration |

## Stage 4 and execution boundaries
- First child: Lecture 01 only. Scope: main, paired note, strictly needed new/reused assets, its leaf outline entry and course/root audience/pacing pointers. Existing tech supplement only if a specifically identified inconsistency needs correction. No wholesale rewrite of reference/ or shared scripts.
- Produce the complete per-ID specifications required by log/PIPELINE.md, including exhibits and facts with evidence IDs, note/tech destinations, times, acceptance checks and disjoint packages. Source access gaps are gates, not instructions for slides to guess.
- Later lectures are scoped only after the preceding exact commit is reviewed, its log-only closeout verified and its approved content integrated. Their baseline will therefore be an immutable integration SHA, not moving main.
- slides implements and can split frames, choose layouts or improve explanation within the approved argument. Material content/fact/scope/time changes return to slides-review; if the plan is wrong, revise it rather than enforce it.
- Review Albert's requests, sources and design rules before the plan. First pass: all scoped slides/notes and actual renders. Follow-ups: changed slides and neighbors, broadened if shared styling changes. Record findings with ID, slide/page/path/line, type, blocking status, precise change and reason; mark judgment calls.
- Only blockers start another round. At the size-specific limit, escalate rather than silently resetting the count. Do not deliver PDFs unless requested.
- After all lecture checkpoints, do a course continuity/metadata audit, not an unbounded second rewrite. Open one PR against main only after approval and verification that post-review commits touch only the authorized job log. Never merge without Albert's direct order in #claw-slides-review.

## Approval requested
Approve stages 1–3: existing 14-topic sequence retained, mixed-background graduate concept-first mode, 35/80-minute pacing, Lecture 01's shortened case-led arc and layered notes. Then complete and release Lecture 01's stage-4 plan; continue sequentially under the same approved direction. Material departures return for approval.

## Baseline map — Lecture 01

Path: `courses/trustworthy-ai/lec01-introduction.html` at the baseline above. Lines point to slide starts.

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
