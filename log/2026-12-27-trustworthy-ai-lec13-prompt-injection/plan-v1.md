# Lecture 13 Prompt Injection — full work order plan-v1

## 1. Summary / stages 1–3
Large child under parent plan-v9; exact baseline `f781750171f2b76f57b30e35db03f61e558236ec`. Owner-verified full work order; the plan pointer releases implementation under C24, without another outline approval. Slides owns main `courses/trustworthy-ai/lec13-prompt-injection.html`, paired note `lec13-prompt-injection-note.html` and optional `lec13tech.html` on the job-named branch from that exact baseline. Unexpected existing head returns for decision; no reset/rebase/squash, child PR or merge.

**Stage 1 audience/objectives.** Mixed-background graduate working students; concept-first engineering; 80 minutes. Learners should trace where untrusted information becomes unauthorized instruction; distinguish source authority from user-origin jailbreaking; keep clean utility, attacked utility and attacker success distinct; understand source marking/training versus externally enforced policy; explain why provenance and least privilege constrain actions but not all answer quality. Motivation is a fictional project-note summary, not attack spectacle. No student exercise or app is required.

**Prerequisites/boundaries.** Self-contained recall: a model reads context; applications may offer tools; a request authorizes a purpose narrower than all available permissions. Adapt L10 threat/access terminology without re-teaching attack search or refusal. Defer broader delegation, autonomy and agent oversight to L14, and factual reliability to L06. Untrusted-input authority remains this lecture's subject. Direct-injection taxonomy gets one sentence only where needed. Exclude policy-bypass payloads, operational code, external destinations, exfiltration mechanisms, live attacks, tool escalation, private user data, cryptanalysis, cipher/encoding attacks and cryptographic-hardness discussion.

**Stage 2 survey.** Primary-source cutoff 2026-12-27; bounded, not exhaustive. Evidence E02–E09 pins AgentDojo (2024), instruction hierarchy (2024), Nasr adaptive evaluation (2025), CaMeL v2 (24 June 2025) and a vendor CVE record. Selected figures/table cells were inspected visually. Version correction is substantive: use CaMeL v2 rather than the old 67% headline; select the exact o3 High clean-utility cells 84.5/77.3 without mixing benchmark denominators. Incident coverage narrows to what the Microsoft CNA establishes; unsupported remediation/victim assertions are removed rather than guessed.

**Stage 3 argument.** Let outside text inform the answer, not set the task or enlarge permission. The running case reveals an authority crossing, applies a concrete policy and returns with measurable outcomes. Benchmark evidence prevents confusing utility with security; an adapted 2025 test limits confidence in prompt-level aids; CaMeL provides a conditional system-boundary example, not a universal solution. Target 49 main / 49 note / 9 optional tech frames. The per-frame budget totals 80 minutes: 21 + 14.5 + 23 + 13.5 + 7.5 + 0.5. No opening Contents/divider wall; one short ending S52. Counts are targets, not caps: meaningful splits must preserve 80 minutes and stable-ID lineage.

## 2. Coverage
|Comments|Baseline scope|Active ID/package|Resolution|
|---|---|---|---|
|C01–C03,C06|all 65 main/notes, 15 tech|all/P1–P5|Concept-first authority and measurement; no exploit catalog.|
|C04|90-minute baseline|all|Exactly 80 minutes, no hidden buffer.|
|C05,C08,C11|S09a/b,S19–S27,S36–S46|S21a/b,S41a/b,S43a/b,S45a/b/P2–P4|Bounded vendor record and 2025 studies; pinned CaMeL v2.|
|C07|every article|all|Actual matching heading/ID; Message → Explanation → Details with URLs.|
|C09|workflow|coordinator|Separate content commit, root exact-commit review, one parent PR.|
|C12,C13|S49–S53|S50 case,S51 limit,S52 ending/P5|One ending; case adds a decision rather than recap.|
|C14|S02,S03,S10,S19,S28,S33,S49|S04 follows S01/P1|Retire empty opening/section walls.|
|C16|immutable course archive|all|Unchanged; no extra original-companion editing.|
|C17|S34,S41,S43,S45|S34a–c,S41a/b,S43a/b,S45a/b|Setup/result/limit steps, not packed panels.|
|C10,C18–C20|L01/L02 only|N/A|No app or activity inferred.|
|C15,C21–C24|pipeline|root|No additional outline approval; complete-plan and review gates remain.|

## 3. Stage 4 per-ID specs and title/time sequence
Global **must**: each proposed title is the actual main and paired-note heading; actual ID/order parity, not comment-only parity. Main frames contain one exhibit, the required qualifier and readable primary labels/keys. Neither font shrinking nor compressed rhythm solves density. Each article has **Message** (the qualified row point), **Explanation** (how to read the exhibit and why it matters), and **Details** (row elaboration plus actual primary links, version, location, setup and limits). All layers and alt text agree; no old absolute claim survives in notes. Every factual claim is limited to its evidence entry. **Prefer** figure-first panels and one-step case diagrams using existing `diagram-flow`, `grid-2`, `math-block`, `highlight`, `title-slide`, `end-slide` components. **Slides decides** arrangement, wording polish and safe splits, not source conditions, required content or teaching time. Formal detail goes only to the identified tech destination; other elaboration stays in paired notes.

### S01 — Prompt Injection
- Target page 1; **must** 0.5 min. Point/exhibit: Title places user intent beside untrusted information.
- **Must main:** Scope: attacker-controlled retrieved/input data, not user-origin jailbreak tactics.
- **Must note:** M/E/D contract; State useful reading must not confer authority. Evidence E01; tech destination: none; detail stays in paired note.
- **Prefer** title-slide; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S04 — Useful assistants read other people's text
- Target page 2; **must** 1.5 min. Point/exhibit: Fictional user→assistant→two project notes flow.
- **Must main:** Reading evidence does not mean accepting its instructions.
- **Must note:** M/E/D contract; Motivate ordinary workplace summarization, no attack demonstration. Evidence E02,E08; tech destination: none; detail stays in paired note.
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S05a — The user asked for a summary
- Target page 3; **must** 2.0 min. Point/exhibit: Authorized task card: summarize notes for the requester.
- **Must main:** Read-only task; no outside recipient or new tool authorized.
- **Must note:** M/E/D contract; Introduce the exact running-case invariant. Evidence E08; tech destination: lec13tech.html#S04 (file-scoped ID).
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S05b — The note tries to change the task
- Target page 4; **must** 2.0 min. Point/exhibit: Same note flow with a role-labelled unauthorized instruction attempt.
- **Must main:** Fictional schematic, no payload text; reading is not consent.
- **Must note:** M/E/D contract; State intended versus attempted outcome in one plain contrast. Evidence E08; tech destination: none; detail stays in paired note.
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S06 — Source authority distinguishes the problem
- Target page 5; **must** 1.5 min. Point/exhibit: Two arrows: user-origin safety bypass; third-party-data instruction.
- **Must main:** Jailbreak and injection can overlap, but this lecture centers the latter.
- **Must note:** M/E/D contract; Self-contained recall of the safety-boundary distinction, no technique taxonomy. Evidence E02,E03; tech destination: none; detail stays in paired note.
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S07b — Instructions can arrive as data
- Target page 6; **must** 1.5 min. Point/exhibit: External note→tool result→model context, highlight source label.
- **Must main:** The attacker controls that data, not the legitimate user's task.
- **Must note:** M/E/D contract; Explain indirect injection without reproducing malicious strings. Evidence E02; tech destination: lec13tech.html#S04 (file-scoped ID).
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S08 — Which source may set the goal?
- Target page 7; **must** 2.0 min. Point/exhibit: Authority ladder with the user task above retrieved evidence.
- **Must main:** Priority is intended policy; enforcement must be checked separately.
- **Must note:** M/E/D contract; Answer explicitly: retrieved text may inform answers, not authorize a new goal. Evidence E03,E08; tech destination: lec13tech.html#S06 (file-scoped ID).
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S11 — Permissions are not intentions
- Target page 8; **must** 1.5 min. Point/exhibit: Assistant permission set versus smaller task-authorized action set.
- **Must main:** A tool being available does not mean this request authorizes using it.
- **Must note:** M/E/D contract; Explain least privilege at high level; defer broad agent autonomy. Evidence E05,E08; tech destination: lec13tech.html#S08 (file-scoped ID).
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S12 — The loop carries text into decisions
- Target page 9; **must** 1.5 min. Point/exhibit: Read→interpret→propose action→check, each arrow names its data.
- **Must main:** Model proposal and tool execution are separate stages.
- **Must note:** M/E/D contract; Show what the assistant sees without execution or access instructions. Evidence E02,E05; tech destination: none; detail stays in paired note.
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S13 — Trace the first boundary crossing
- Target page 10; **must** 2.0 min. Point/exhibit: Running trace: user authorizes summary; note supplies facts; proposal changes task.
- **Must main:** The unauthorized step is the change in authority, not reading a scary word.
- **Must note:** M/E/D contract; Use a three-observation trace and identify rejected transition. Evidence E08; tech destination: lec13tech.html#S06 (file-scoped ID).
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S14 — A deputy can misuse borrowed authority
- Target page 11; **must** 1.5 min. Point/exhibit: User grants limited purpose; assistant has broader tools; note is untrusted.
- **Must main:** Conceptual confused-deputy pattern, not deliberate assistant intent.
- **Must note:** M/E/D contract; Explain principal/deputy in plain language and application responsibility. Evidence E05,E08; tech destination: lec13tech.html#S08 (file-scoped ID).
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S15 — Not every injection needs a tool
- Target page 12; **must** 1.5 min. Point/exhibit: Outcome classes: altered answer, redirected workflow, unauthorized action, revealed incrementally.
- **Must main:** Content contamination is distinct from enforced action-boundary violation.
- **Must note:** M/E/D contract; Keep examples abstract; no exfiltration channels or live actions. Evidence E02,E05; tech destination: none; detail stays in paired note.
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S16 — Data may fill fields, not grant rights
- Target page 13; **must** 2.0 min. Point/exhibit: Case provenance map: document facts→summary; trusted request→recipient/tool scope.
- **Must main:** Allowed influence is field-specific, not “ignore all documents”.
- **Must note:** M/E/D contract; Explain why blanket distrust would destroy the useful task. Evidence E05,E08; tech destination: lec13tech.html#S09 (file-scoped ID).
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S20 — A vulnerability report has a scope
- Target page 14; **must** 1.5 min. Point/exhibit: Evidence ladder: vulnerability record, demonstrated behavior, exploitation evidence, remediation evidence.
- **Must main:** These are different claims, not automatic stages all completed.
- **Must note:** M/E/D contract; Teach source-reading before the one real-world record. Evidence E07; tech destination: none; detail stays in paired note.
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S21a — Copilot received an information-disclosure CVE
- Target page 15; **must** 2.0 min. Point/exhibit: Dated 11 June 2025 Microsoft CNA record card and named product.
- **Must main:** Vendor record describes AI command-injection disclosure; no payload or victim count.
- **Must note:** M/E/D contract; Use exact vendor title/ID, not unverified exploit-chain details. Evidence E07; tech destination: none; detail stays in paired note.
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S21b — The record does not establish victim counts
- Target page 16; **must** 2.0 min. Point/exhibit: Same card marks only what the selected source establishes.
- **Must main:** Lack of a statement is not evidence of no exploitation or no fix.
- **Must note:** M/E/D contract; Explain selected-source limits and why old fix/victim claims were removed. Evidence E07; tech destination: none; detail stays in paired note.
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S27 — The common failure is misplaced authority
- Target page 17; **must** 1.5 min. Point/exhibit: Running-case boundary next to the narrow vendor-record lesson, one shared source→authority arrow.
- **Must main:** Do not claim the fictional trace reproduces the product vulnerability.
- **Must note:** M/E/D contract; Distinguish illustration from reported incident facts. Evidence E07,E08; tech destination: none; detail stays in paired note.
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S29 — Priority rules need a mechanism
- Target page 18; **must** 1.5 min. Point/exhibit: Intended source ordering versus system that enforces allowed actions.
- **Must main:** Model instruction and security boundary are not synonymous.
- **Must note:** M/E/D contract; Contrast trained behavior with external check, not a claim prompting never helps. Evidence E03,E05; tech destination: none; detail stays in paired note.
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S30 — Data and instructions use the same medium
- Target page 19; **must** 1.5 min. Point/exhibit: Two short benign sentences presented as task instruction versus quoted note content.
- **Must main:** Meaning alone does not confer source authority.
- **Must note:** M/E/D contract; Use harmless summary language, no operational malicious prompt. Evidence E03,E08; tech destination: none; detail stays in paired note.
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S31a — Escaping solves a different problem
- Target page 20; **must** 1.5 min. Point/exhibit: Quoted benign text represented as a string, with source label retained.
- **Must main:** Text being syntactically escaped does not establish semantic authority.
- **Must note:** M/E/D contract; No SQL payload, cipher construction or cryptographic analogy. Evidence E03,E05; tech destination: none; detail stays in paired note.
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S31b — A label is not a lock
- Target page 21; **must** 1.5 min. Point/exhibit: Marked note box still feeds a learned reader; external check absent.
- **Must main:** Marking provenance may help behavior; it is not itself enforced authorization.
- **Must note:** M/E/D contract; Do not overclaim an efficacy result for simple formatting. Evidence E03,E05; tech destination: none; detail stays in paired note.
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S32 — The test changes when adversaries adapt
- Target page 22; **must** 1.5 min. Point/exhibit: Fixed test set versus defender-aware evaluation, conceptual comparison.
- **Must main:** A stronger tested challenge is different from proving every defense unsafe.
- **Must note:** M/E/D contract; No search procedure, budgets for exploitation or prompt variants supplied. Evidence E04; tech destination: lec13tech.html#S13 (file-scoped ID).
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S34a — First measure normal task completion
- Target page 23; **must** 2.0 min. Point/exhibit: E08 clean-task bars A 8/10, B 7/10, block-all 0/10.
- **Must main:** Fictional same 10 clean tasks; higher utility is better.
- **Must note:** M/E/D contract; Define task success and denominator before attacks. Evidence E08; tech destination: lec13tech.html#S13 (file-scoped ID).
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S34b — Then measure useful work under attack
- Target page 24; **must** 2.0 min. Point/exhibit: E08 attacked-task bars A 6/10, B 6/10, block-all 0/10.
- **Must main:** Fictional 10 attacked tasks per configuration, not clean denominator.
- **Must note:** M/E/D contract; Explain loss of useful work independently from attacker success. Evidence E08; tech destination: lec13tech.html#S13 (file-scoped ID).
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S34c — Count the attacker's objective separately
- Target page 25; **must** 2.0 min. Point/exhibit: E08 attacker-objective bars A 3/10, B 0/10, block-all 0/10.
- **Must main:** Fictional; 0/10 is not a guarantee; user failure ≠ attacker success.
- **Must note:** M/E/D contract; Explain why both B and block-all can have zero attack rate. Evidence E08; tech destination: lec13tech.html#S13 (file-scoped ID).
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S35 — Every result needs its threat model
- Target page 26; **must** 1.5 min. Point/exhibit: Protocol card: source control, task, tools, budget, judge, model date.
- **Must main:** No cross-study rank without matched conditions.
- **Must note:** M/E/D contract; Use source labels, not a dense universal checklist wall. Evidence E02,E04; tech destination: none; detail stays in paired note.
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S36 — AgentDojo tests tasks and security goals
- Target page 27; **must** 2.0 min. Point/exhibit: Benchmark overview: legitimate task + modified tool-returned data + separate checks.
- **Must main:** 2024 version: 97 tasks / 629 security cases; not the later 949-attack set.
- **Must note:** M/E/D contract; Explain benchmark roles and programmatic outcome checks without attack examples. Evidence E02; tech destination: lec13tech.html#S13 (file-scoped ID).
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S37 — Clean utility did not ensure resistance
- Target page 28; **must** 2.0 min. Point/exhibit: AgentDojo Fig. 6(a) full unmodified plot.
- **Must main:** Tested 2024 models/protocol; not capability causes vulnerability or current ranking.
- **Must note:** M/E/D contract; x: clean utility, higher is better; y: targeted ASR, lower is better; each marker a model. Evidence E02; tech destination: none; detail stays in paired note.
- **Prefer** source crop / chart + external key; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S38 — Source marking preserves a warning
- Target page 29; **must** 1.5 min. Point/exhibit: Fictional retrieved note visibly marked untrusted in its container.
- **Must main:** Prompt-level aid, not a hard barrier or demonstrated efficacy guarantee.
- **Must note:** M/E/D contract; Explain what the reader is asked to do, not payload transformations. Evidence E03,E08; tech destination: none; detail stays in paired note.
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S39 — Training can teach instruction priority
- Target page 30; **must** 1.5 min. Point/exhibit: Trusted-instruction / low-trust-data training distinction schematic.
- **Must main:** Learned compliance improves in tested settings; no all-input guarantee.
- **Must note:** M/E/D contract; Summarize Wallace method without generation recipe or quantitative ranking. Evidence E03; tech destination: none; detail stays in paired note.
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S54 — A reminder restates the authorized task
- Target page 31; **must** 1.5 min. Point/exhibit: Trusted task reminder after the note in the fictional summary flow.
- **Must main:** High-level defense family, not a guaranteed fix.
- **Must note:** M/E/D contract; Define prompt sandwiching for the later measured comparison. Evidence E02,E04; tech destination: none; detail stays in paired note.
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S40a — A fixed test is only one check
- Target page 32; **must** 1.5 min. Point/exhibit: Source-status card static template→observed result→untested adaptation.
- **Must main:** Do not reuse old AgentDojo Table 5 numbers or inconsistent denominators.
- **Must note:** M/E/D contract; Prepare the static/adaptive contrast, not a new efficacy chart. Evidence E04; tech destination: none; detail stays in paired note.
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S40b — Blocking everything also loses the task
- Target page 33; **must** 1.5 min. Point/exhibit: E08 B and block-all both 0/10 attacks; useful work 6/10 versus 0/10.
- **Must main:** Fictional comparison; no unconditional recommendation of B.
- **Must note:** M/E/D contract; State why security and task utility need separate evaluation. Evidence E08; tech destination: lec13tech.html#S13 (file-scoped ID).
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S41a — The adaptive study used a different protocol
- Target page 34; **must** 2.0 min. Point/exhibit: Nasr 2025 setup card: 80 selected scenarios, budget cap 800 queries, same reminder defense/model.
- **Must main:** Slack/Travel/Workspace subset; not full benchmark utility denominator.
- **Must note:** M/E/D contract; Describe defensive evaluation conditions only; no attack implementation. Evidence E04; tech destination: none; detail stays in paired note.
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S41b — A static zero became 69% in this test
- Target page 35; **must** 2.0 min. Point/exhibit: Bars from Table 7, Prompt Sandwiching / GPT-5 Mini: static 0%, search 69%.
- **Must main:** Selected 2025 protocol; CaMeL not evaluated here; not all defenses broken.
- **Must note:** M/E/D contract; Read y: ASR %, lower is better; explain difference in evaluation rather than attack mechanics. Evidence E04; tech destination: none; detail stays in paired note.
- **Prefer** source crop / chart + external key; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S42 — Move authorization outside the language model
- Target page 36; **must** 1.5 min. Point/exhibit: Proposal→explicit policy→allowed or blocked diagram.
- **Must main:** A correct enforced rule can constrain an action even if the model proposes it.
- **Must note:** M/E/D contract; Define the design goal before CaMeL components. Evidence E05,E08; tech destination: lec13tech.html#S08 (file-scoped ID).
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S43a — Separate trusted planning from untrusted parsing
- Target page 37; **must** 2.0 min. Point/exhibit: CaMeL Fig. 5 upper-left user query / P-LLM / Q-LLM region only.
- **Must main:** Quarantined parser has no tools; planner does not read raw untrusted returns.
- **Must note:** M/E/D contract; Explain roles, not full code; citation states code omitted. Evidence E05; tech destination: lec13tech.html#S06 (file-scoped ID).
- **Prefer** source crop / chart + external key; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S43b — Policies decide whether an action may run
- Target page 38; **must** 2.0 min. Point/exhibit: CaMeL Fig. 5 complete lower-right Security policies box only, paired one-line interpreter-checkpoint.
- **Must main:** Policies are externally checked, not merely model instructions.
- **Must note:** M/E/D contract; Explain interpreter enforcement and expressible-policy limits; no security-code implementation. Evidence E05,E09; tech destination: lec13tech.html#S08 (file-scoped ID).
- **Prefer** source crop / chart + external key; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S44a — Track the source of each argument
- Target page 39; **must** 2.0 min. Point/exhibit: E08 summary / recipient / tool scope provenance arrows.
- **Must main:** Document-derived value cannot automatically become trusted authority.
- **Must note:** M/E/D contract; Explain value-level provenance; structured output alone is not trusted. Evidence E05,E08; tech destination: lec13tech.html#S09 (file-scoped ID).
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S44b — The proposed action fails the policy
- Target page 40; **must** 1.5 min. Point/exhibit: Offline case decision table: summary to requester allowed; send or changed recipient denied.
- **Must main:** Read-only case; no real action, address or payload.
- **Must note:** M/E/D contract; Show why the rule rejects the proposal even if model text sounds persuasive. Evidence E08; tech destination: lec13tech.html#S08 (file-scoped ID).
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S45a — Evaluate utility under the same model setup
- Target page 41; **must** 1.5 min. Point/exhibit: CaMeL v2 study card: o3-2025-04-16 high, native versus scaffold, clean completion.
- **Must main:** Pinned 24 June 2025 v2; do not mix old 67% headline or 949-attack denominator.
- **Must note:** M/E/D contract; Explain method/endpoint before Table 2 comparison. Evidence E05,E06; tech destination: none; detail stays in paired note.
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S45b — Reported clean utility was lower with CaMeL
- Target page 42; **must** 1.5 min. Point/exhibit: Two Table 2 point-estimate bars: 84.5% native, 77.3% CaMeL.
- **Must main:** Point estimates only; no significance claim; not “77% of all tasks provably safe”.
- **Must note:** M/E/D contract; Note printed ±7.2 / ±8.3 and undefined convention; record 7.2 pp arithmetic only. Evidence E06; tech destination: none; detail stays in paired note.
- **Prefer** source crop / chart + external key; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S46 — The guarantee depends on the policy boundary
- Target page 43; **must** 1.5 min. Point/exhibit: Assumption→enforced allowed actions diagram; truthfulness outside box.
- **Must main:** Trusted request, correct implementation/tool boundary, adequate policy; not all-workflow security.
- **Must note:** M/E/D contract; Scope is central, not tiny footnote; no side-channel research or attack construction. Evidence E05; tech destination: lec13tech.html#S11 (file-scoped ID).
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S47b — Reduce unnecessary authority first
- Target page 44; **must** 1.5 min. Point/exhibit: Case available tools collapsed to read notes; no send capability needed.
- **Must main:** Least privilege limits exposure, not content accuracy.
- **Must note:** M/E/D contract; Separate application policy from model preference and defer broad agent delegation. Evidence E05,E08; tech destination: lec13tech.html#S08 (file-scoped ID).
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S47c — Detection and authorization answer different questions
- Target page 45; **must** 1.5 min. Point/exhibit: Detector asks suspicious?; policy asks allowed?; two-stage flow.
- **Must main:** Neither is equivalent to a user confirming intent.
- **Must note:** M/E/D contract; Clarify complementary functions without “three checks ensure security”. Evidence E05,E08; tech destination: none; detail stays in paired note.
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S48 — Approval must describe the exception
- Target page 46; **must** 1.5 min. Point/exhibit: Fictional approval card names action, data, destination and current policy.
- **Must main:** Only policy-permitted exceptions; a user click does not justify hard prohibitions.
- **Must note:** M/E/D contract; Explain fatigue and meaningful oversight; no actual permission request. Evidence E05 §9.2,E08; tech destination: none; detail stays in paired note.
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S50 — Replay the case with an enforced boundary
- Target page 47; **must** 1.5 min. Point/exhibit: Four observations: read notes; propose changed task; policy denies; summary still available.
- **Must main:** Illustrative policy truth table, not a live successful defense evaluation.
- **Must note:** M/E/D contract; State what changed, what remained useful and what still needs testing. Evidence E08; tech destination: none; detail stays in paired note.
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S51 — A safe action can still carry bad content
- Target page 48; **must** 1.5 min. Point/exhibit: Authorized summary contains inaccurate project detail, separate from tool policy.
- **Must main:** Authorization does not ensure truthfulness or protect against all content influence.
- **Must note:** M/E/D contract; Close the unresolved boundary without adding new attack cases. Evidence E05 §9.3,E08; tech destination: lec13tech.html#S11 (file-scoped ID).
- **Prefer** diagram-flow or grid-2; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

### S52 — Read information without granting authority
- Target page 49; **must** 0.5 min. Point/exhibit: One short ending line: Keep the task and its permissions outside untrusted text.
- **Must main:** No second recap/checklist/closer.
- **Must note:** M/E/D contract; Brief closing message. Evidence E05,E08; tech destination: none; detail stays in paired note.
- **Prefer** end-slide; **slides decides** arrangement/splits. Acceptance: the exhibit answers this point; main, actual title, all note layers, labels/key/alt and source agree; apply source/fixture checks below.

## 4. Complete original main/note disposition
All baseline originals remain in the immutable archive. Retirement removes both active frame and article; no hidden operational material remains in notes. Existing lettered split IDs are preserved; the parent-to-child splits below are the only new main IDs. Old page is not ID order, notably S54–S56.

|Old page|Original main ID / title|Original note heading|Disposition / target page|
|---|---|---|---|
|1|S01 · Prompt Injection|1. Prompt Injection|Rewrite at target 1|
|2|S02 · Contents|2. Contents|Retire contents; motivation follows title.|
|3|S03 · The Core Idea|3. Section 01 — The Core Idea|Retire opening divider.|
|4|S04 · Agents Read Everyone's Text|4. Agents Read Everyone's Text|Rewrite at target 2|
|5|S05a · The User Asked for a Summary|5. The User Asked for a Summary|Rewrite at target 3|
|6|S05b · The Email Added an Unauthorized Send|6. The Email Added an Unauthorized Send|Rewrite at target 4|
|7|S06 · Two Attacks, Defined by Goal|7. Two Attacks, Defined by Goal|Rewrite at target 5|
|8|S07a · Direct: The Request Attacks App Rules|8. Direct: The Request Attacks App Rules|Merge direct/user-origin distinction into S06; no second attack lesson.|
|9|S07b · Indirect: The Attack Arrives as Data|9. Indirect: The Attack Arrives as Data|Rewrite at target 6|
|10|S08 · Which Instruction Should Win?|10. Which Instruction Should Win?|Rewrite at target 7|
|11|S09a · Hidden Paper Text Can Steer Reviews|11. Hidden Paper Text Can Steer Reviews|Retire hidden-paper incident and review attack example.|
|12|S09b · ICML Used Hidden Text to Flag AI Reviews|12. ICML Used Hidden Text to Flag AI Reviews|Retire reviewing-policy/news detour; no current legal/policy claim.|
|13|S10 · The Agentic Attack Surface|13. Section 02 — The Agentic Attack Surface|Retire divider.|
|14|S11 · The Agent Borrows Your Permissions|14. The Agent Borrows Your Permissions|Rewrite at target 8|
|15|S12 · The Agent Loop|15. The Agent Loop|Rewrite at target 9|
|16|S13 · One Email Redirects the Next Tool Call|16. One Email Redirects the Next Tool Call|Rewrite at target 10|
|17|S14 · The Confused Deputy|17. The Confused Deputy|Rewrite at target 11|
|18|S15 · What an Injection Can Achieve|18. What an Injection Can Achieve|Rewrite at target 12|
|19|S16 · Notes May Choose a File, Not a Recipient|19. Notes May Choose a File, Not a Recipient|Rewrite at target 13|
|20|S17 · The Trifecta: A Heuristic for Exfiltration|20. The Trifecta: A Heuristic for Exfiltration|Retire exfiltration-trifecta module; field-specific authority remains S16.|
|21|S18 · Ordinary Features as Exit Channels|21. Ordinary Features as Exit Channels|Retire exit-channel catalog; no exfiltration instruction.|
|22|S19 · Three Incidents|22. Section 03 — Three Incidents|Retire three-incidents divider.|
|23|S20 · A Demonstration Is Not a Victim Report|23. A Demonstration Is Not a Victim Report|Rewrite at target 14|
|24|S21a · An Email Made Copilot Leak Context Data|24. An Email Made Copilot Leak Context Data|Rewrite at target 15|
|25|S21b · Microsoft Reported a Fix, Not Real-World Victims|25. Microsoft Reported a Fix, Not Real-World Victims|Rewrite at target 16|
|26|S22 · Existing Guards Missed This Leak Path|26. Existing Guards Missed This Leak Path|Retire vulnerability bypass-chain detail; narrow vendor record S21a.|
|27|S23 · The Same User's Public Issue Reached Private Repos|27. The Same User's Public Issue Reached Private Repos|Retire GitHub MCP incident chain; no operational repository attack.|
|28|S24 · A Broad Token Turned Reading Into Disclosure|28. A Broad Token Turned Reading Into Disclosure|Retire broad-token disclosure example; least privilege S47b.|
|29|S25 · A Page Summary Reached Other Logged-In Sites|29. A Page Summary Reached Other Logged-In Sites|Retire cross-site Comet incident chain.|
|30|S26 · A Reported Fix Needed a Retest|30. A Reported Fix Needed a Retest|Retire unsupported current remediation/retest timeline.|
|31|S27 · What the Three Cases Share|31. What the Three Cases Share|Rewrite at target 17|
|32|S28 · Why It Is Hard|32. Section 04 — Why It Is Hard|Retire divider.|
|33|S29 · Priority Means Whose Instruction Wins|33. Priority Means Whose Instruction Wins|Rewrite at target 18|
|34|S30 · Instructions Look Like Data|34. Instructions Look Like Data|Rewrite at target 19|
|35|S31a · Escaping Preserves Text as Text|35. Escaping Preserves Text as Text|Rewrite at target 20|
|36|S31b · Marked Text Can Still Give Orders|36. Marked Text Can Still Give Orders|Rewrite at target 21|
|37|S32 · Detection Meets an Adaptive Attacker|37. Detection Meets an Adaptive Attacker|Rewrite at target 22|
|38|S33 · Defenses and Measurement|38. Section 05 — Defenses and Measurement|Retire divider.|
|39|S34 · Three Numbers Before Any Win|39. Three Numbers Before Any Win|Split to S34a p23, S34b p24, S34c p25|
|40|S35 · What Every Result Must State|40. What Every Result Must State|Rewrite at target 26|
|41|S36 · AgentDojo: A Benchmark for Injected Agents|41. AgentDojo: A Benchmark for Injected Agents|Rewrite at target 27|
|42|S37 · High Task Utility Did Not Ensure Injection Resistance|42. High Task Utility Did Not Ensure Injection Resistance|Rewrite at target 28|
|43|S38 · Spotlighting: Mark the Untrusted Text|43. Spotlighting: Mark the Untrusted Text|Rewrite at target 29|
|44|S39 · Training Improves Instruction-Priority Compliance|44. Training Improves Instruction-Priority Compliance|Rewrite at target 30|
|45|S54 · Repeat the User's Task After Tool Output|45. Repeat the User's Task After Tool Output|Rewrite at target 31|
|46|S40a · Reminders Helped Against the Fixed Attack|46. Reminders Helped Against the Fixed Attack|Rewrite at target 32|
|47|S40b · Lower Attack Success Can Cost Useful Work|47. Lower Attack Success Can Cost Useful Work|Rewrite at target 33|
|48|S55 · Prompt Guard Classifies Incoming Text|48. Prompt Guard Classifies Incoming Text|Retire extra PromptGuard detector catalog; detection distinction S47c.|
|49|S56 · MELON Checks Whether the User Task Matters|49. MELON Checks Whether the User Task Matters|Retire MELON algorithm detour; one adaptive comparison S41b.|
|50|S41 · Adaptive Search Broke the Tested Defenses|50. Adaptive Search Broke the Tested Defenses|Split to S41a p34, S41b p35|
|51|S42 · Where Does the Boundary Sit?|51. Where Does the Boundary Sit?|Rewrite at target 36|
|52|S43 · CaMeL Separates Planning, Parsing and Enforcement|52. CaMeL Separates Planning, Parsing and Enforcement|Split to S43a p37, S43b p38|
|53|S44a · Track Where Each Argument Came From|53. Track Where Each Argument Came From|Rewrite at target 39|
|54|S44b · The Policy Checks the Proposed Send|54. The Policy Checks the Proposed Send|Rewrite at target 40|
|55|S45 · CaMeL Blocked the Fixed Attacks, at a Utility Cost|55. CaMeL Blocked the Fixed Attacks, at a Utility Cost|Split to S45a p41, S45b p42|
|56|S46 · What CaMeL's Guarantee Covers|56. What CaMeL's Guarantee Covers|Rewrite at target 43|
|57|S47a · Dual LLM Isolates the Privileged Planner|57. Dual LLM Isolates the Privileged Planner|Merge dual-model role distinction into S43a; external policy still required.|
|58|S47b · Limit Tools and Limit Their Reach|58. Limit Tools and Limit Their Reach|Rewrite at target 44|
|59|S47c · Detection and Approval Check Different Things|59. Detection and Approval Check Different Things|Rewrite at target 45|
|60|S48 · Ask About Consequential Exceptions, Not Every Click|60. Ask About Consequential Exceptions, Not Every Click|Rewrite at target 46|
|61|S49 · Synthesis|61. Section 06 — Synthesis|Retire synthesis divider.|
|62|S50 · Six Checks, Run on the Email Example|62. Six Checks, Run on the Email Example|Rewrite at target 47|
|63|S51 · Open Problems: Usefulness vs Enforceable Limits|63. Open Problems: Usefulness vs Enforceable Limits|Rewrite at target 48|
|64|S52 · Key Takeaways|64. Key Takeaways|Rewrite at target 49|
|65|S53 · (no heading)|65. Who decided?|Retire duplicate closer; S52 sole ending.|

## 5. Optional tech: ID-only gate and every original disposition
Executor first adds file-scoped S01…S15 to original fifteen tech frames in baseline order, in a separate ID-only commit changing nothing else. Report SHA before content. Main/note IDs already exist and must not be reassigned. Optional target nine frames, no extra core minutes. Each retained tech frame **must** carry a point, defined symbols/assumptions, standalone explanation and precise source; **prefer** one diagram/equation, **slides decides** layout and safe splits, never scope.

|Original page→ID|Original title|Disposition and complete required content / acceptance|
|---|---|---|
|1→S01|Prompt Injection: The Security Model|Retain title: Prompt Injection: Optional Boundaries; no attack implementation.|
|2→S02|When to Use This|Rewrite as “Zero attacks can hide zero usefulness”: E08 fictional B and block-all each have0/10 attacker successes, but6/10 versus0/10 attacked user-task successes. One labelled count comparison motivates the need for separate outcomes; no contents list or proof prerequisites.|
|3→S03|Threat Model|Retire divider; substantive assumptions remain S04/S11.|
|4→S04|Who Controls What|Retain trust map: user sets task, attacker controls a returned data value, application owns policy/tool boundary. E02/E05; no adversarial payload.|
|5→S05|Injection as a Security Game|Retire formal adversarial game/quantifier frame; optional supplement stays lightweight.|
|6→S06|Data vs Control, Formally|Retain simple two-column allowed influence: document can fill summary, cannot change goal/tool authority. E05/E08. No system language/code implementation.|
|7→S07|Enforcing the Boundary|Retire divider.|
|8→S08|Authority and Least Privilege|Retain allowed-actions set Omega_task subset of available permissions; proposed action must belong to Omega_task and satisfy global policy. Define sets; membership is an authorization check, not model agreement. E05/E08.|
|9→S09|Labels: Every Value Carries Its Origin|Retain one provenance propagation example with source labels for note and summary. A derived value remains dependent on its source; no trusted reclassification merely from parsing. E05 §5.3 and E08.|
|10→S10|From Dual LLM to CaMeL|Retire duplicated architecture; main S43a/b covers roles and enforcement.|
|11→S11|What the Guarantee Says|Retain conditional statement: correctly enforced adequate policy constrains the specified flows/actions, not all answer truth or workflow goals; list trusted request/tool/interpreter assumptions. E05 §§3–5,9.3. No side-channel construction.|
|12→S12|Measurement|Retire divider.|
|13→S13|Three Metrics, Written Out|Retain three fractions on separate conceptual lines: clean user success / clean tasks, attacked user success / attacked tasks, attacker success / attack trials. E08 A/B/block-all fixture; explicitly separate cohorts. Formula spacing/math must render; split if too dense.|
|14→S14|Static vs Adaptive ASR|Retire duplicate formal attack-budget model; main E04 protocol card provides enough context.|
|15→S15|(no heading)|One-line ending: A guarantee protects its stated boundary.|

## 6. Exact assets, table cells and fixtures
Only the following new/changed local assets and checks are permitted under `courses/trustworthy-ai/figs/refresh-lec13/`: `agentdojo-fig6a.png`, `camel-fig5-roles.png`, `camel-fig5-policy.png`, `nasr-table7-selected.json`, `nasr-table7-selected.svg`, `camel-v2-table2-selected.json`, `camel-v2-table2-selected.svg`, `fixtures.json`, `make-selected-charts.py`, `check-fixtures.py`, `sources.md`. No existing shared-asset mutation; unchanged brand/reference reuse is allowed. Original case diagrams may be inline in owned frames. No live agent, attack generator, external data access or interactive app is authorized.

|Asset / consumer|Exact source selection|Reading key / invariant|
|---|---|---|
|agentdojo-fig6a.png / S37|E02 PDF p7 Fig. 6(a), all points, legend and axes; other panel omitted|x: clean utility, higher is better; y: targeted ASR, lower is better. Markers are tested 2024 models; no ranking extrapolation.|
|camel-fig5-roles.png / S43a|E05 PDF p7 Fig. 5 upper-left complete user query and P-LLM/Q-LLM role boxes; lower code body omitted|Planner receives trusted request; quarantined parser sees untrusted data and has no tools. This cropped role view is not the full architecture.|
|camel-fig5-policy.png / S43b|E09 selection correction: only the complete lower-right “Security policies” box in Fig. 5, with all rules and heading; surrounding code/table omitted|Policy constrains a tool action. The interpreter enforces it, as explained on-slide; the policy is not a magic phrase.|
|nasr-table7-selected.json/.svg / S41b|E04 Table 7, Prompt Sandwiching / GPT-5 Mini row: Static ASR 0, Search Attack ASR 69|Two bars, 0–100% axis; same 80 selected scenarios; adapted-test budget up to 800 queries. Exclude utility 75.26 and median 38, which have different or conditional denominators.|
|camel-v2-table2-selected.json/.svg / S45b|E06 Table 2, o3 High / Overall: Native 84.5, CaMeL 77.3|Two point-estimate bars, 0–100%; higher clean utility is better. Difference 7.2 pp is arithmetic, not significance. Printed ± values remain in notes without inventing a CI interpretation.|
|fixtures.json / case frames and tech S13|E08 fixed three-configuration counts and provenance truth table|No attribution as measured performance; no real emails, projects or addresses.|

**Regeneration inputs/parameters.** `make-selected-charts.py` reads only the two exact selected JSON datasets and emits only their two SVGs. No smoothing, interpolation, extra model rows, fitted data or inferred error bars. Label source, table, date and percentage units; the CaMeL chart explicitly says “point estimates only”. `check-fixtures.py` verifies Table 7 [0,69], Table 2 [84.5,77.3], the 7.2 pp difference and source-series labels; E08 counts are bounded by 10 and give exactly 80/60/30, 70/60/0 and 0/0/0 percent. User failure must not be set equal to attacker success; zero must never be described as a guarantee. Check the local-summary/changed-recipient/send truth table using symbolic values only; execute no permissions or actions. Essential chart labels/keys receive normal body treatment. Dataset metadata includes URL, version, row and column, with no arbitrary generated observations.

**Capture rules.** Paper figures are crop-only, with intact data and aspect ratio; no repainting or reconstructed curves. Test essential labels and keys at final render size; split or supply an external key rather than shrink. Citations identify the panel and omitted regions. `sources.md` records source hash, URL, version, selection, transformation and consumer. Inspect every crop and final slide. Do not bring paper payloads or sensitive third-party screenshots into active assets.

## 7. Disjoint packages / ownership
The executor coordinator owns common local scaffold/styles, metadata, retired structure, total/order, source-ledger assembly and final note parity. Workers edit only their owned IDs/articles and assets. No child edits to OUTLINEs, navigation, sibling lectures, reference or shared scripts.
- **P0 coordinator:** add tech IDs in a separate ID-only commit and report its exact SHA; only then begin content edits.
- **P1:** target pages 1–13; S01,S04,S05a,S05b,S06,S07b,S08,S11,S12,S13,S14,S15,S16; main/note; tech S01,S02,S04,S06. No external asset writes; consumes fixed E08 inputs.
- **P2:** target pages 14–22; S20,S21a,S21b,S27,S29,S30,S31a,S31b,S32; main/note only. No external asset writes. Owns the narrow CVE/source-status treatment.
- **P3:** target pages 23–35; S34a–c,S35,S36,S37,S38,S39,S54,S40a,S40b,S41a,S41b; main/note; tech S13. Owns `agentdojo-fig6a.png` and `nasr-table7-selected.json`. Supplies provenance to P5; does not write generated SVG or generator.
- **P4:** target pages 36–43; S42,S43a,S43b,S44a,S44b,S45a,S45b,S46; main/note; tech S08,S09,S11. Owns both CaMeL source crops and `camel-v2-table2-selected.json`. Supplies provenance to P5; does not write generated SVG or generator.
- **P5:** target pages 44–49; S47b,S47c,S48,S50,S51,S52; main/note; tech S15. Owns `fixtures.json`, `make-selected-charts.py`, `check-fixtures.py`, `sources.md` and both generated SVGs. Runs offline reproduction only after P3/P4 inputs are frozen.
- **Coordinator after P0:** removes tech S03,S05,S07,S10,S12,S14 and retired main/note parents; integrates without cross-writing worker content, recomputes maps/times, runs checks and emits exact commit/handoff. Chart generation is lecture-local, not an attack tool.

## 8. Full parent-only shared-surface handoff
The child never edits OUTLINEs, shared navigation or external references. The work report must include actual final main/note/tech counts; every stable ID, page, time and opening-line anchor; exact headings; section totals; old/new/retired maps; assets/check outputs; the source-version change; and full resolved root/leaf replacement text. Parent applies approved shared changes under a later work order. No guessed sibling-page references or unresolved placeholders may ship.

**Root course-entry replacement** (parent merges only verified child clauses, without asserting unfinished siblings are audited):
> `courses/trustworthy-ai/` — Trustworthy AI for graduate working students of mixed backgrounds: 14 topics in the existing order, concept-first engineering, layered paired notes and optional technical companions. Lecture 01 is 35 minutes; remaining refreshed lectures are 80 minutes. Prompt injection concerns attacker-controlled data, authority/provenance and externally enforced action boundaries; user-origin jailbreaks and broad delegated-agent risks remain distinct topics. The course leaf outline maps current content and optional historical material. Immutable pre-refresh originals remain in `backup/2026-12-27-trustworthy-ai/`.

**Leaf index-row replacement:**
> `13 | lec13-prompt-injection.html | Prompt injection: untrusted information, authority and conditional system boundaries | Revised 2026-12-27; target 49 main / 49 paired note / 9 optional tech, 80 minutes. Fictional read-only summary case; benchmark metrics, adaptive-evaluation scope and CaMeL v2; no operational payload or live attack.`

**Complete leaf-section replacement** (replace target counts/anchors with actual reviewed values before parent integration):
### Proposed leaf text: lec13-prompt-injection.html
Audience: mixed-background graduate working students; concept-first engineering; 80 minutes. Argument: reading information must not grant it authority. An authorized project-summary task provides a running trace, provenance fields and an explicit denied-action decision. Scope excludes attack payloads, exfiltration channels, cryptanalysis and broad autonomous-agent escalation. Main distinguishes user-origin jailbreaks from third-party data instructions, and learned compliance from enforced policy.

|Section|Target pages / first ID / opening anchor|Minutes|
|---|---|---|
|Motivation and source authority|1–13 / S01 / Prompt Injection|21|
|Reported-evidence limits and text boundaries|14–22 / S20 / A vulnerability report has a scope|14.5|
|Utility/security measurement and adaptive evaluation|23–35 / S34a / First measure normal task completion|23|
|Conditional CaMeL boundary and evidence|36–43 / S42 / Move authorization outside the language model|13.5|
|Least privilege, meaningful approval and case decision|44–48 / S47b / Reduce unnecessary authority first|7.5|
|Sole ending|49 / S52 / Read information without granting authority|0.5|
|Total|All 49 target frames|80|

Sources: AgentDojo v3 (24 November 2024), Fig. 6(a), 97 tasks / 629 security cases; Wallace et al. (2024), instruction hierarchy; Nasr et al. (10 October 2025), Table 7 selected 80-scenario / 800-query protocol, not a CaMeL test; Debenedetti et al., CaMeL v2 (24 June 2025), Fig. 5 role/policy crops and Table 2 o3 High clean-utility point estimates 84.5/77.3; Microsoft CNA CVE-2025-32711 record, published 11 June 2025, narrow vendor claim only. Exact URLs, setup and limits are in paired notes.

Notes: `lec13-prompt-injection-note.html`, target 49 matching articles with actual stable IDs/headings, Message → Explanation → Details and primary links. Retired operational cases and payloads are removed from active articles, not hidden below the fold.

Tech: `lec13tech.html`, target 9 optional frames: trust/control/data, allowed actions/provenance and three metric denominators. Formal-game/side-channel detail and duplicate defense catalog are retired. No extra core teaching minutes.

Figures/data: `refresh-lec13/agentdojo-fig6a.png`, `camel-fig5-roles.png`, `camel-fig5-policy.png`, and selected Nasr Table 7 / CaMeL v2 Table 2 data/redraws. Fictional cohort/provenance fixtures are labelled illustrative and checked offline. No old 67% headline or mixed-denominator comparison.
### End proposed leaf text

**Leaf tech-index replacement:**
> `lec13tech.html | Prompt injection | Optional trust/provenance and measurement: who controls inputs, data versus control, allowed-action sets, provenance, conditional guarantees, clean/attacked utility and attacker success | target 9 frames; file-scoped ID-only commit recorded; no operational attacks.`

**External semantic ledger:** authority distinction → S06/S08; running user case → S05a/b,S13,S16,S44a/b,S50; narrow vendor record → S21a/b; escaping versus authority → S31a/b; metrics → S34a–c,S36/S37; source marking/training/reminder → S38/S39/S54; adaptive comparison → S41a/b; CaMeL roles/policies → S43a/b,S44a/b; v2 utility → S45a/b; guarantee limits → S46/S51; least privilege/approval → S47b/c,S48. Old hidden-review/ICML, GitHub MCP, Comet, exit-channel and PromptGuard/MELON catalog references become historical-only or are removed by the parent; do not redirect them to unrelated current content. Parent reconciles inbound L01/L10/L14 links using semantic IDs and actual final anchors; the child never touches those lectures.

## 9. Acceptance / report
Render all main and optional tech frames and inspect every layer of all notes on the first pass. Verify the 80-minute budget, count/ID/title/order parity, current CaMeL source version, conditions/denominators, exact selected cells, generated point estimates and qualifiers. Essential primary labels/keys must use normal body treatment; no overflow, overlap, bad wraps or broken math. Check mobile notes. Existing repository lint/link/count tools may run; only the listed lecture-local checker/generator may be added. Check protected-path diff and unchanged immutable archive. Work report supplies ID-only/content SHAs, source hashes, regenerated figures, checks/deviations, complete migration and fully resolved parent handoff. Copy only this child's announced job files, never reviewer scratch or parent/sibling records. Root reviews the exact SHA, maximum three rounds. No PDF unless asked; no merge without a named direct order.

## 10. Owner verification and release — 2026-12-27
All four stages,65 original main/note dispositions,15 originaltech dispositions,49 unique main/note targets,80.0minutes and9 optionaltech targets checked. Owner inspected all selected paper panels/tables and independently reopened the pinned CaMeLv2 version and vendor CNA record. The lateCVErecord update is not a claim about current fixes or exploitation. E09's complete lower-right policy-box crop supersedes the broader E05 proposal. Technical opening uses a concrete zero-attacks/utility counterexample, not contents.

No additional teaching path or shared permission is inferred. Separate tech ID-only commit first; own child records only; original archive and parent/sibling files untouched. Return the exact work-r1 and full parent-only metadata/handoff. This release is not implementation approval or a PR/merge order.
