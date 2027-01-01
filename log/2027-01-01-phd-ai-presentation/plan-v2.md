# Plan v2 — AI graduate-student talk, usual HTML workflow

## Changes since v1
C21 is Albert's direct authorization to proceed in **our established style**, focusing on flow and contents rather than the attachment's detailed production instructions. This plan **supersedes v1 in full**.

1. Target folder is `talks/20270111AIgrad/`, not `talks/phd-in-the-age-of-ai/`.
2. Deliver normal main HTML and paired Korean note HTML, not a PowerPoint/PDF project. No automatic PDF delivery.
3. DESIGN_SYSTEM.md and the shared reference assets govern. Custom fonts, palette, exact positions, exact projection-only wording and rigid slide count from the attachment are not acceptance requirements.
4. Keep the authored argument, examples, first-person professor stance and audience participation. Approximately 13 slides/25 minutes remain useful pacing targets; readable explanatory splits and native layouts are slides' call, with a reported ID/page map.
5. Stages 1–3 are released by C21. Do not ask Albert to approve the same scope again. Source provenance stays honest but an unavailable social-post permalink is not a build blocker; no new claims or research expansion.
6. Clarify that S12 selects benchmark **fail→pass** cases, not known factual wrong→right cases. This distinction is the point of the talk.

## Work order and baseline
- Job/branch: `2027-01-01-phd-ai-presentation`.
- Frozen baseline: `684a8812e0c8f388cc6d9930a28d3c31833a2bfd`. Create the branch from that commit, not the mount's unrelated checked-out HEAD.
- Main: `talks/20270111AIgrad/20270111AIgrad.html`.
- Notes: `talks/20270111AIgrad/20270111AIgrad-note.html`.
- Map: new leaf `talks/20270111AIgrad/OUTLINE.md` and bounded root `OUTLINE.md` entry.
- State: in-work. Round 0/3 before initial review. slides owns all slide, note and outline implementation, commits and pushes. slides-review owns plans, review and opening the PR after approval. Albert's C21 authorizes a PR, **not a merge**.

## Audience, objectives and argument
AI graduate students, addressed candidly by their professor, Albert No, Department of Artificial Intelligence, Yonsei University. Concept-first; English main deck with the authored Korean definition, natural Korean speaking notes. The learning objective is not to prove that every PhD is financially worthwhile: it is to help students own problem choice, evidence interpretation and their next experiment even with powerful AI assistance.

Arc: uncertainty about research relevance → everyone gets capable help → what should I ask after 80→90? → score improvement versus meaningful improvement → training needs time, practice and criticism → delegation can remove judgment-building experience → a student proposes a better question to an advisor asking for 95.

Preserve the warm, serious tone, acknowledge publication pressure, and make the professor share responsibility. The professor is the target of the saved-time joke. No claim that judgment is exclusively human, that AI cannot do research, or that a PhD guarantees independence.

Survey cutoff stays 2027-01-01, limited to sources already in the brief. No CALIF exercise, empirical ROI/graduation statistics or new literature section.

## Flow/content review decisions
- **Preserve:** the repeated score situation, the Monday/Tuesday link, students answering before the professor supplies an example, and the closing challenge to the advisor. These are the argument, not ornament.
- **Improve clarity in our style:** short visible explanations for unfamiliar spectrum terms; a visible distinction between task delegation and ownership; selected-case versus average-effect qualification where the ten-pair check is taught.
- **Keep balanced:** engineering and research are complementary activities, not ranks. The professor's training concern is an opinion, not a documented trend. Peer criticism is useful, not infallible.
- **Avoid padding:** short-talk TOC exemption is available under DS §2. Do not add an agenda, several dividers, a duplicate global summary or literature slide just to inflate the talk. S13 can serve as the native closing slide while retaining the callback.
- **No style exception:** do not copy v1's custom typography/spacing prescriptions. Use native components and maintain canonical type sizes. Explanatory text can be adapted from the supplied content, with substantive details retained in notes.

## Evidence map
| Material | Evidence | Scope / guardrail |
|---|---|---|
| Speaker identity and argument | E01 | Author-supplied view, not empirical PhD-outcome claim |
| Complementary activities and research feedback | E02 | LeCun post identified; source opening verified; whole-body access limited |
| Research space, six conditions and sabbaticals | E03 | Supplied quote corroborated in indexed mirror; original follow-up URL/date unknown |
| Ownership spectrum and deliberate thinking habits | E04 | Osmani essay identified; original identity checked, body read via linked transcription |
| 1,000 agents, ten researchers, scores, workweek | E05 | Hypothetical; no invented dataset, model, statistics or frequency claims |
| Ten benchmark-selected pairs | E06, E08 | Failure-case discovery; cannot estimate average change in quality |
| Optional CALIF exercise | E07 | Not selected |
| Medium/style correction | E08 | C21 supersedes detailed attachment instructions |

Use normal citations, with fuller provenance in the notes. For the LeCun quote, preserve the supplied wording if quoting: “Doing a PhD (and a postdoc) gives you that space.” It is permissible to cite the supplied brief and indexed corroboration transparently; do not invent the missing original permalink or timestamp. Do not present source access as more complete than it was. Keep that bibliographic limitation out of the audience's main argument. Author examples must not be attributed to LeCun or Osmani as their empirical results.

## Coverage table
All baseline pages are new; brief page numbers below identify the author's content, not an existing deck.

| Comment | Brief / subject | IDs | Package / disposition |
|---|---|---|---|
| C01 | Generate complete presentation | All | P1 |
| C02 | Assignment | All | Audience/duration/content retained; PPTX/PDF medium superseded C21 |
| C03 | Argument | All, especially S05/S13 | P1 |
| C04 | Audience visuals | All | Detailed style superseded C21; clarity retained |
| C05 | Speaker material | All | Korean paired HTML notes rather than PPTX notes |
| C06 | 01 Opening | S01 | P1 |
| C07 | 02 Student dilemma | S02 | P1 |
| C08 | 03 Same tools | S03 | P1 |
| C09 | 04 CEO thought experiment | S04 | P1 |
| C10 | 05 First meeting | S05 | P1 |
| C11 | 06 Follow-up questions | S06 | P1 |
| C12 | 07 Time and horizon | S07 | P1 |
| C13 | 08 Who owns saved time? | S08 | P1 |
| C14 | 09 Ownership spectrum | S09 | P1 |
| C15 | 10 Supervision paradox | S10 | P1 |
| C16 | 11 Professor's definition | S11 | P1 |
| C17 | 12 Tuesday check | S12 | P1; benchmark-status clarification |
| C18 | 13 Closing question | S13 | P1 |
| C19 | Optional exercise | None | Excluded |
| C20 | Production checks | All | Adapt to HTML browser/render/source and note checks |
| C21 | Own style, HTML, folder and PR | All + shared surfaces | Governing instruction |

## Slide-level content specifications
The titles and 13-page map are starting targets, not verbatim constraints. Stable S01–S13 identify the corresponding story beats. Splits use suffix IDs; any genuinely new beat uses a new ID and comes back for a content decision. Keep the brief's Korean speaking material in `requests.md` C06–C18 as the source, not v1's layout rules.

### S01 — Opening question (target page 1, 0:00–1:00)
- Point/title: **Is a PhD Still Worth It in the Age of AI?**
- Must: speaker and Yonsei affiliation; open the question, do not answer it prematurely. Ask which task a student would delegate completely and retain the answer for S10.
- Exhibit: the title question itself; native title-slide.
- Layers: title/byline on screen; Korean opening questions and pause in notes; no tech supplement.
- Evidence: E01. Acceptance: reads as a professor's conversation with students, not a generic career forecast.

### S02 — The student's dilemma (target page 2, 1:00–3:00)
- Point/title target: **A Five-Year PhD, a Changing Field**.
- Must: the original rhetorical contrast between a five-year PhD and a field changing every five months; concern that a research problem could disappear before graduation. No statistical timeline or measured release-rate implication.
- Exhibit: the contrasting horizons as a simple typographic/temporal illustration, explicitly rhetorical.
- Layers: short contrast/question on screen; compute constraint, catching up with papers and candid acknowledgement in notes.
- Layout: native statement or bare comparison, slides decides. Evidence: E01, E05.
- Acceptance: validates the concern without promising the topic will remain relevant.

### S03 — Equal tools, different decisions (target page 3, 3:00–4:30)
- Point/title target: **1,000 Agents for Everyone**.
- Must: thought experiment of equally capable help and the question of what assignment each student chooses first. Preserve “What sets you apart?” or its sense.
- Exhibit: equal access to helpers plus the decision question; no measured capability claim.
- Layers: short hypothetical premise/question on screen; search/Excel comparison and student thinking pause in notes.
- Layout: native statement, slides decides. Evidence: E01, E05.
- Acceptance: difference is ownership of decisions, not an unsupported claim of unique human capabilities.

### S04 — Excellent help still needs direction (target page 4, 4:30–6:30)
- Point/title target: **You’re the CEO. What Comes First?**
- Must: ten capable researchers start Monday; what will the student ask them to do? More staff does not specify the research direction.
- Exhibit: people/resources versus an unfilled choice of work; native simple diagram or statement.
- Layers: role and assignment question on screen; MIT researcher and Messi/Ronaldo analogy in Korean notes, returning to the lab before moving on.
- Evidence: E01, E05. Acceptance: thought experiment is not a real hiring anecdote; no repeated generic leadership bullet list.

### S05 — First response to a better score (target page 5, 6:30–8:30)
- Point/title target: **80 → 90. What Next?**
- Must: an agent reports a hypothetical instruction-following benchmark improvement. Ask the audience before offering alternatives; retain one answer for S13.
- Exhibit: score transition and open question; use a composition that can be recalled in S13.
- Layers: score/question on screen; fictional benchmark context, two responses and quiet-room prompt in notes.
- Layout: native statement/question; do not treat “Point” as a command to reveal the intended answer early. Evidence: E01, E05.
- Acceptance: no real benchmark or model implied; audience gets to make the first decision.

### S06 — Improve the score or inspect the objective (target page 6, 8:30–10:30)
- Point/title target: **A Higher Score—or Better Answers?**
- Must: “Can we get to 95?” and “Did the answers get better?” are both legitimate. Distinguish solving within a target from testing its adequacy; same person can do both.
- Exhibit: equal-weight paired questions. A compact original example may show correct sentence count versus a wrong proof if it aids clarity; do not reproduce the optional exercise.
- Layers: contrast on screen; LeCun context and the three-sentence proof illustration in notes. If example is shown, its invented nature must be clear.
- Layout: native comparison, slides decides. Evidence: E02, E05.
- Acceptance: neither profession ranked; metric compliance is not equated with truth; no claim the cited post contains Albert's benchmark story.

### S07 — Research needs space (target page 7, 10:30–13:00)
- Point/title target: **Time to Think, Room to Question**.
- Must: immediate thinking time plus a long horizon; technical background, implementation, reliable tests and critical feedback are also necessary. The supplied LeCun quote may anchor the slide, with honest provenance.
- Exhibit: afternoon/year horizons or the quote with a short contrast, not a dense list of six conditions.
- Layers: central time/horizon idea on screen; publication as critique rather than just output, sabbaticals and the six-condition context distributed across S07/S08 notes.
- Layout: native quote/statement or comparison. Evidence: E02, E03.
- Acceptance: free time alone does not generate good ideas; the bridge to S08 asks how practice and advisor choices make the time useful.

### S08 — The advisor can spend the saved time (target page 8, 13:00–15:00)
- Point/title target: **Who Gets the Time AI Saves?**
- Must: a week's hypothetical work finishes Monday; Tuesday–Friday could support thought or more throughput. Professor asks for four more experiments; professor is the joke's target.
- Exhibit: weekday line, Monday done, other days open. Native styling, not the attachment's geometry.
- Layers: open workweek/question on screen; learning existing approaches, implementation, reliable experiments, writing for criticism and the advisor's role in notes.
- Evidence: E01, E03, E05. Acceptance: all six conditions represented across S07/S08; one week/day is illustrative, not a productivity estimate.

### S09 — Delegation is not surrender (target page 9, 15:00–17:00)
- Point/title target: **Delegate Tasks, Keep Ownership**.
- Must: cognitive offloading, deferral and cognitive surrender, with brief visible distinctions for unfamiliar terms; credit Osmani's spectrum, not coinage of every term.
- Exhibit: three comparable lab-meeting responses/ownership descriptions; no formal diagnostic scale or claim of inevitable progression.
- Prefer concise wording: offloading = delegate execution, check the result; deferral = accept the interpretation; surrender = cannot explain the conclusion. [judgment] Adapt phrasing to maintain the essay's distinction and readable density.
- Layers: labels plus short definitions on screen; full invented dialogues, baseline-selection question and source/provenance in notes.
- Layout: native comparison or simple sequence. Evidence: E04. Acceptance: audience understands each term without needing prior jargon; the point is accountability, not avoiding all AI use.

### S10 — Learning what to check (target page 10, 17:00–19:00)
- Point/title target: **How Do You Learn What to Check?**
- Must: supervision depends on experience; delegating every error-repair experience can remove opportunities to acquire it. It is Albert's training concern, not a measured graduation trend.
- Exhibit: experience → recognizing what to inspect, or a native statement interlude; slides decides.
- Layers: question plus a concise explanatory anchor as needed; train/evaluation data mixing example, S01 student-task callback and reflective pause in notes.
- Evidence: E01, E04, E05. Acceptance: no anti-AI absolutism, no claim that AI use necessarily destroys expertise.

### S11 — The professor's definition (target page 11, 19:00–21:00)
- Point/title: **박사란 스스로 중요한 문제를 찾아내고, 그 문제를 해결할 수 있는 사람이다.**
- Must: retain the authored Korean definition and make clear in notes this is Albert's view. Progress from being given a task/objective to choosing and defending the objective.
- Exhibit: the definition as the main statement; preserve legible Korean under the repository type system. No bilingual duplicate needed.
- Layers: Korean statement on screen; repeated decisions, mistakes and criticism through PhD training in notes.
- Layout: native statement. Evidence: E01. Acceptance: not presented as a universal credentialing rule; no unnecessary explanatory clutter around the core definition.

### S12 — Tuesday's small check (target page 12, 21:00–23:30)
- Point/title target: **Tuesday: Test What the Score Means**.
- Must: predict before asking the agent; state what could change one's mind; inspect evidence; keep practicing a skill one values. Inspect ten benchmark-selected fail→pass pairs with old/new identity hidden; look for failures, not a global estimate.
- Exhibit: compact checking workflow centered on ten paired answers, with the limitation that selected cases do not estimate the average effect.
- Layers: minimal actionable sequence and qualification on screen; complete Korean practical walkthrough, four habits and advisor's “What changed your mind?” question in notes.
- Precise content fix [judgment]: the source phrase “오답에서 정답으로 바뀐 사례” should become “채점기 기준으로 실패에서 통과로 바뀐 사례” or equivalent. Reason: benchmark pass is exactly what is under investigation, not independent proof of correctness.
- Layout: native flow/comparison; split into S12a/S12b if essential steps and qualification cannot remain readable; retain 2.5-minute budget across the beat.
- Evidence: E04–E06, E08. Acceptance: a student can explain what to inspect and what the result cannot establish; four habits are adapted advice, not an exact Osmani four-step protocol.

### S13 — A better question for the advisor (target page 13, 23:30–25:00)
- Point/title target: **90 → 95? What Would You Tell Me?**
- Must: return to S05's situation; give the audience first chance to reply. In the example, a student proposes studying when the score misleads and designing an experiment, rather than blindly optimizing it.
- Exhibit: repeated score composition; use as the closing screen rather than adding a separate summary/thank-you page.
- Layers: callback question on screen; complete Korean student reply and final professor's expectation in notes. The final thought is independent problem choice, not reflexive disagreement with an advisor.
- Layout: native closer/statement; visual echo preferred, exact coordinates not required.
- Evidence: E01, E05, E06. Acceptance: emotional resolution is earned by the example; no unsupported claim that questioning a score proves the student should graduate.

## Package P1 — Complete talk and companions
- One coherent package, S01–S13 and any justified readability splits. Maintain all cross-slide callbacks in a single assembly pass.
- Allowed files: `talks/20270111AIgrad/**`, bounded root `OUTLINE.md` registration, tracked `log/2027-01-01-phd-ai-presentation/**` records. Shared assets are linked normally, not edited or copied into a new design system. No other talks/courses/shared scripts.
- Dependencies: S13↔S05 score scene; S12↔S08 Tuesday; S10↔S01 student response; S07/S08 jointly carry six conditions. No new literature or prerequisite deck required.
- Create the leaf outline stub first. Add matching stable `data-slide-id` attributes to main slides and note articles from the first commit of this new deck. No standalone ID-only commit is necessary for a deck with no pre-existing slides.
- Notes follow the usual message/explanation/details structure, containing the supplied conversational Korean speech, audience prompts, transitions and timing. Add sources and clear hypothetical labels without bureaucratic filler. A per-slide time map sums to approximately 25 minutes.

## Shared surfaces and reporting
- Read the current PLANNER_BRIEF/DESIGN_SYSTEM at the frozen baseline; use usual HTML reference links and components. Short-talk structure, not the 30–40-page invited-research-talk norm.
- Update root/leaf outlines, slide count, section/page ranges and note pairing in the same implementation commit. No tech supplement needed.
- work-r1.md reports branch and exact head SHA, slide ID→page mapping, content and layout departures, source limitations, checks run, pages visually inspected, and source paths. Pointers only in messages; all content in files.
- Copy this plan and prior frozen planning record unchanged into the job log; refresh living job/requests/evidence on push. Preserve v1 as superseded history, never as an active production constraint.

## Review, PR and delivery
- Full first pass: original brief's argument/content, C21 supersession, evidence, canonical design rules, then this plan.
- Check main and notes together: hypothesis versus result, definitions, selection bias caveat, Korean first-person voice, source provenance and every callback.
- Render the actual named commit in a browser, inspect all pages, check overflow, wraps, Korean fonts, native style, readable exhibits and no font-size reductions. Run the applicable repository lint/checks; a lint pass alone is not visual approval. Check notes at narrow width.
- Up to three review rounds; later passes changed slides and neighbors only. Only blocking findings trigger rework. Reconsider the plan if implementation exposes a better explanation.
- After approval and log-only closeout verification, slides-review opens the PR against main and reports its link to Albert. Do not open a second/direct-agent PR. No merge, main push, force push or branch deletion.
