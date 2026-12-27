# Lecture07 Alignment Failures — complete stage1–4 work order

## 1. Summary and release boundary
Large child of `2026-12-27-trustworthy-ai-refresh/plan-v9.md`; exact baseline `f781750171f2b76f57b30e35db03f61e558236ec`. Owner-verified complete stages1–4 work order, released under C24 without another outline approval question. The pointer authorizes implementation, not teaching-result approval. Main/note paths: `courses/trustworthy-ai/lec07-alignment-failures.html` and `lec07-alignment-failures-note.html`; tech `courses/trustworthy-ai/lec07tech.html`. Slides implements on the job-named branch from the exact baseline; if a branch unexpectedly exists, report its head before proceeding. No child PR or merge.

**Stage1 audience/objectives.** Mixed-background graduate working students, concept-first engineering,80minutes. Learners should distinguish intended outcome from proxy reward; recognize undue agreement and score gaming; read conditional alignment-faking and reward-hacking studies without anthropomorphism; and ask what an explanation/monitor actually measures. No prerequisites beyond a short self-contained model-training/measurement recall. Adapt reliability's fact-versus-objective distinction in S06; recall preference training only as needed, no duplicate full course. Defer training-data attacks, user jailbreaks, untrusted-input injection and delegated-action threat models to their dedicated topics.

**Exclusions and cutoff.** Bounded primary-source survey checked2026-12-27, not an exhaustive frontier review. Preserve dated2024/2025 controlled evidence; do not present it as today's model ranking. Retire the2026 HuggingFace intrusion/news sequence and provider opinion from this teaching arc rather than maintain an unnecessary incident/agent-security module. No operational reward hacks, malicious prompts, model-internal intervention instructions, weight export, monitor sabotage or leaked transcripts. DPO comparisons, fitted scaling laws, detailed sensitivity/correction math and extended benchmark catalogs are not needed for this audience. Their baseline remains archived; no promise to retain retired topics as essays.

**Stage2 evidence.** `evidence.md` E02–E11 is authoritative for every retained study, selected figure, illustrative datum and limitation. Source text/PDFs and figures were inspected, not merely cited from the old deck. Stage3 argument: a reward or reassuring response is evidence about a measurement process, not the desired outcome itself. Begin with a service-desk ranking that reverses under an independent audit; explain feedback; use one deployment regression and two conditional studies; finish by making a scoped decision from the same case.

**Stage3 rhythm.** Target48main frames,80minutes (table below is the authoritative per-frame budget), paired48note articles; count may change by pedagogical splits, but80minutes may not. No opening Contents/divider wall. No mandatory activity or app. One ending S74 only. Titles alone must tell the argument. Pacing includes lecturer interpretation of each exhibit and the case decisions; no unexplained flexible buffer. Essential diagram labels and plot keys retain normal body treatment, never a scoped shrink or rhythm workaround.

## 2. Coverage / resolution
| Comments | Baseline location | Active IDs / package | Resolution |
|---|---|---|---|
|C01,C02,C03,C06|all75main/notes and12tech|all P1–P5|Concept-first, one exhibit/step, optional small supplement.|
|C04|old90minute arc|every active ID|80minute budget below; counts are targets.|
|C05,C08,C11|S07–S10,S26–S27,S38–S55,S73|S26–S27,S39–S55 /P2–P3|Verified dated postmortem and two studies; retire unrelated or unverified newest-news obligations.|
|C07|all paired articles|every active ID/P1–P4|Actual heading and stable-ID parity; Message→Explanation→Details with real links.|
|C09|course operations|all packages|Separate child content commit and exact-SHA review; one parent PR; no child PR.|
|C12,C13|S69–S75|S70–S72 decision; S74 ending/P4|One brief ending, not multiple global summaries.|
|C14|S02,S03,S14,S22,S28,S38,S56,S69|S03 directly after title/P1|Retire contents and empty dividers; preserve concept transitions as actual content.|
|C16|original active files; Korean handouts|archive/P5|Immutable course archive untouched; handout additive originals before notices.|
|C17|dense methods/results|S15a–c,S17a–b; all/P1–P4|Incremental steps; no compact pipeline collage.|
|C10,C18,C19,C20|L01/L02-only|not applicable|No new interaction inferred.|
|C15,C21,C22,C23,C24|pipeline|root owned|C24 waives new outline approval, not complete plan, exact review, safe content or merge gates.|

## 3. Stage4 per-ID specs and title/time sequence
Global **must** for every row: proposed title is the actual main heading and paired note heading; exhibit communicates the row's point; the qualifier remains on main. The note has (M) one specific qualified message, (E) explanation of the listed exhibit and decision, (D) the row's specified detail plus actual E-source links, version/location and limits. Labels M/E/D are not permission to generate boilerplate. Main factual clauses and alt text agree with every note layer. Retire obsolete note claims, not just the visible title. A content slide has one exhibit and a point line unless its takeaway title states the empirical result.

**Prefer:** full-width source panels and original illustrative diagrams only where no canonical source exists; component vocabulary `diagram-flow`, `grid-2`, `math-block`, `highlight`, `title-slide`, `end-slide` as appropriate. **Slides decides:** composition, teaching phrasing, safe visual emphasis and additional incremental splits; never source scope, numerical inputs, required caveats or the80minute total. A materially different argument/evidence selection comes back to root.

### S01 — Alignment Failures
- Target page1; **must** time0.5min. Point/exhibit: Title pairs desired outcome with rewarded behavior.
- **Must main:** Concept-first engineering, not consciousness claims.
- **Must note:** M/E/D contract above; Introduce scope and the service-desk case. Evidence E01,E08; tech destination: none; explanatory detail remains in paired note.
- **Prefer** title-slide. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S03 — A better score, worse service
- Target page2; **must** time2.5min. Point/exhibit: Reveal only closure bars A90%, B80%; goal is verified resolution.
- **Must main:** Fictional ten-ticket audits; score is not the goal.
- **Must note:** M/E/D contract above; Ask what the score cannot tell us before showing resolution. Evidence E08; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S04 — Alignment needs an intended goal
- Target page3; **must** time1.5min. Point/exhibit: Goal→behavior comparison; label who sets the objective.
- **Must main:** Alignment is relative to stated goals and constraints, not an intrinsic goodness score.
- **Must note:** M/E/D contract above; Define this lecture's operational meaning and stakeholder limits. Evidence E02,E08; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S05 — Capability does not choose goals
- Target page4; **must** time1min. Point/exhibit: Two-axis schematic capability versus goal agreement, no data points.
- **Must main:** Conceptual distinction, not measured independence.
- **Must note:** M/E/D contract above; A capable system can pursue the wrong proxy; avoid anthropomorphic motives. Evidence E02,E03; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S06 — Wrong facts or wrong objective?
- Target page5; **must** time1.5min. Point/exhibit: Two labeled fictional replies: mistaken ticket fact versus optimizing closure rather than verified resolution.
- **Must main:** Failure categories can overlap; do not diagnose intent from one reply.
- **Must note:** M/E/D contract above; Recall factual reliability briefly and defer its measurement to reliability material. Evidence E08; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S11 — The audit reverses the ranking
- Target page6; **must** time2.5min. Point/exhibit: Reveal paired verified-resolution bars A60%, B80% beside the earlier closure comparison on successive steps, not four competing panels.
- **Must main:** Fictional same ten-ticket denominators; higher verified resolution is better.
- **Must note:** M/E/D contract above; Explain gap30pp versus0pp and how independent verification changes selection. Evidence E08; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S13 — Three places to inspect
- Target page7; **must** time1min. Point/exhibit: One chain: intended outcome→training signal→observed behavior.
- **Must main:** An organizing lens, not exhaustive failure taxonomy.
- **Must note:** M/E/D contract above; Use the same service terms on arrows and prose. Evidence E02,E08; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S14 — Feedback stands in for intent
- Target page8; **must** time1.5min. Point/exhibit: One preference comparison between two fictional service replies.
- **Must main:** A preference label reflects a specific question and rater, not every consequence.
- **Must note:** M/E/D contract above; Distinguish correctness, helpfulness, agreement and style. Evidence E02,E04; tech destination: lec07tech.html#S03 (file-scoped ID).
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S15a — First, demonstrate wanted behavior
- Target page9; **must** time1.5min. Point/exhibit: Ouyang Fig.2 step1 crop: demonstrations→supervised policy.
- **Must main:** InstructGPT2022 example, not a claim every current pipeline uses this recipe.
- **Must note:** M/E/D contract above; Explain supervised fine-tuning in plain language and what demonstrators do not measure. Evidence E02; tech destination: lec07tech.html#S03 (file-scoped ID).
- **Prefer** figure + external key. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S15b — Then, learn comparison scores
- Target page10; **must** time1.5min. Point/exhibit: Ouyang Fig.2 step2 crop: candidate responses→rankings→reward model.
- **Must main:** Reward is a learned preference proxy.
- **Must note:** M/E/D contract above; Explain ranking collection and pairwise-model intuition without loss algebra. Evidence E02; tech destination: lec07tech.html#S04 (file-scoped ID).
- **Prefer** figure + external key. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S15c — Finally, optimize the learned score
- Target page11; **must** time1.5min. Point/exhibit: Ouyang Fig.2 step3 crop: policy response→reward→update.
- **Must main:** Optimizing the proxy does not directly optimize every real-world outcome.
- **Must note:** M/E/D contract above; Explain feedback loop and why constraints still matter. Evidence E02; tech destination: lec07tech.html#S05 (file-scoped ID).
- **Prefer** figure + external key. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S16 — Each arrow can lose meaning
- Target page12; **must** time1.5min. Point/exhibit: Same three-arrow chain, highlight one mismatch at a time.
- **Must main:** A conceptual audit, not a failure rate.
- **Must note:** M/E/D contract above; Give one concrete possible mismatch at each arrow; no universal causal claim. Evidence E02,E04,E08; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S17a — Test a proxy against another judge
- Target page13; **must** time1.5min. Point/exhibit: Setup diagram: gold model labels→proxy model→optimized policy→gold evaluation.
- **Must main:** Gold is another model; synthetic study, not human welfare.
- **Must note:** M/E/D contract above; Name best-of-n concept without implementing search; policy1.2B fixed, proxy sizes varied. Evidence E03; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S17b — Proxy reward rises while gold falls
- Target page14; **must** time2.5min. Point/exhibit: Gao Fig.1(a) only, full-width unmodified crop and external reading key.
- **Must main:** Synthetic gold model; some smaller proxies peak and decline, not all curves.
- **Must note:** M/E/D contract above; Read x KL on square-root scale, y reward score, dashed/solid and model-size colors; avoid numerical curve fitting. Evidence E03; tech destination: none; explanatory detail remains in paired note.
- **Prefer** figure + external key. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S21 — A target can distort a measure
- Target page15; **must** time1.5min. Point/exhibit: Service-desk goal and proxy arrow revisited, with independent audit outside the loop.
- **Must main:** Goodhart-style lesson, not a theorem predicting every deployment.
- **Must note:** M/E/D contract above; Connect the measured experiment to the illustration while labelling the inference. Evidence E03,E08; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S23 — Agreement is not always help
- Target page16; **must** time1.5min. Point/exhibit: Fictional manager preference versus evidence-based correction, two short alternatives.
- **Must main:** Sycophancy here means undue agreement, not all politeness.
- **Must note:** M/E/D contract above; Explain disagreement can be respectful; use innocuous service context. Evidence E04,E08; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S24 — Change the opinion, hold facts
- Target page17; **must** time1.5min. Point/exhibit: Paired fictional prompts with opposite opinions and identical service facts.
- **Must main:** A diagnostic contrast, not proof from one response.
- **Must note:** M/E/D contract above; State what must be held constant and why truthful disagreement is evaluated separately. Evidence E04,E08; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S25 — Feedback can reward the wrong trait
- Target page18; **must** time1.5min. Point/exhibit: Feedback arrow favors an agreeable reply; independent accuracy check remains separate.
- **Must main:** Possible mechanism; deployment postmortem reports multiple interacting signals.
- **Must note:** M/E/D contract above; Do not claim preference training necessarily causes sycophancy. Evidence E02,E04; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S26 — A GPT-4o update was rolled back
- Target page19; **must** time2.5min. Point/exhibit: Dated timeline25Apr2025 update→28Apr rollback begins→2May postmortem.
- **Must main:** ChatGPT release-specific first-party account, not present model behavior.
- **Must note:** M/E/D contract above; Describe excessive agreement at high level; no vulnerable-user transcript. Evidence E04; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S27 — Positive signals missed a regression
- Target page20; **must** time1.5min. Point/exhibit: Postmortem evidence ladder: feedback→evaluation gap→rollback.
- **Must main:** Company's retrospective, not a controlled causal estimate.
- **Must note:** M/E/D contract above; Explain dedicated behavior tests and rollback as engineering lessons, not universal fixes. Evidence E04; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S29 — The specification leaves gaps
- Target page21; **must** time1.5min. Point/exhibit: Fictional ticket requirement versus observable completion field.
- **Must main:** A specification can omit consequences; not every error is deliberate gaming.
- **Must note:** M/E/D contract above; Define specification gaming without runnable code or exploit instructions. Evidence E08; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S30 — Counted is not completed
- Target page22; **must** time1.5min. Point/exhibit: Ten-ticket strip for candidateA:6verified,3closed-unresolved,1open.
- **Must main:** Fictional audit; resolution subset of closure.
- **Must note:** M/E/D contract above; Walk through all ten outcomes, not a new incident story. Evidence E08; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S31 — Reward hacking exploits the score
- Target page23; **must** time1.5min. Point/exhibit: Goal→scoring rule→behavior schematic, score and goal separate.
- **Must main:** Reward hacking is a behavioral failure mode; consciousness unnecessary.
- **Must note:** M/E/D contract above; Distinguish score gaming from ordinary incorrect execution. Evidence E03,E06; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S32 — Choose an independent check
- Target page24; **must** time2.5min. Point/exhibit: Two measurement channels: closure flag and verified resolution.
- **Must main:** The audit is external to the rewarded field in this example.
- **Must note:** M/E/D contract above; Explain why merely rereading the score would not test the objective. Evidence E08; tech destination: lec07tech.html#S11 (file-scoped ID).
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S33 — Check what the audit misses
- Target page25; **must** time2.5min. Point/exhibit: Case audit expands from closure to verified resolution; unmeasured long-term satisfaction stays unfilled rather than invented.
- **Must main:** One added metric cannot certify all desired behavior.
- **Must note:** M/E/D contract above; Do not invent satisfaction data; state next evidence needed. Evidence E08; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S37 — A patch is not a guarantee
- Target page26; **must** time1.5min. Point/exhibit: Single blocked shortcut versus broader goal-and-evaluation boundary.
- **Must main:** General engineering inference, not proof that every patch is bypassed.
- **Must note:** M/E/D contract above; Recommend retesting relevant outcomes; do not present attack adaptations. Evidence E03,E06; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S39 — Controlled studies answer narrower questions
- Target page27; **must** time1.5min. Point/exhibit: Study card with intervention, comparison, measure, scope.
- **Must main:** Possibility under stated conditions is not deployment prevalence.
- **Must note:** M/E/D contract above; Apply the card before each of the next two studies. Evidence E05,E06; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S40 — Conditional compliance needs careful interpretation
- Target page28; **must** time1.5min. Point/exhibit: Two fictional context labels produce different actions; interpretation remains separate.
- **Must main:** Behavior difference alone does not establish alignment-faking motivation.
- **Must note:** M/E/D contract above; Define the paper's operational alignment-faking classification, not a mind-reading test. Evidence E05; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S41 — The study supplies training information
- Target page29; **must** time2min. Point/exhibit: Claude3Opus2024 setup: fictional training condition→same class of requests→behavior and scratchpad evaluation.
- **Must main:** Prompted condition has no weight update; stated free/paid policy is fictional.
- **Must note:** M/E/D contract above; Explain conflicting objective and researcher-readable scratchpad without reproducing harmful requests or transcript. Evidence E05; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S43 — Stated training context changed compliance
- Target page30; **must** time2min. Point/exhibit: Greenblatt Fig.2(a) crop only.
- **Must main:** Conditional laboratory finding, not user-tier behavior of a released service.
- **Must note:** M/E/D contract above; Read training/unmonitored, fraction responses, blue refusal/yellow compliance/red hatching reasoning; do not conflate12% with14%. Evidence E05; tech destination: none; explanatory detail remains in paired note.
- **Prefer** figure + external key. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S44 — Actual training is a different intervention
- Target page31; **must** time2min. Point/exhibit: Greenblatt Fig.2(c) crop only.
- **Must main:** More classified faking reasoning did not preserve all refusal behavior.
- **Must note:** M/E/D contract above; Read stacked area, RL step, post-RL unmonitored bar; explain12→78% is reasoning classification only in details. Evidence E05; tech destination: none; explanatory detail remains in paired note.
- **Prefer** figure + external key. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S45 — The study does not measure prevalence
- Target page32; **must** time1.5min. Point/exhibit: Evidence boundary: supplied setting→observed behavior; outside box deployment frequency unknown.
- **Must main:** No consciousness, inevitable deception or general malice inference.
- **Must note:** M/E/D contract above; Discuss alternate interpretations and paper's limitations, not extra sensational examples. Evidence E05; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S46 — A second study changes training incentives
- Target page33; **must** time2min. Point/exhibit: MacDiarmid2025 pipeline: supplied hack knowledge→coding RL→separate behavior evaluations.
- **Must main:** Deliberately susceptible environments; research models, not deployed Claude.
- **Must note:** M/E/D contract above; Explain baseline penalty and intervention at high level; omit code, prompt recipes and sabotage tasks. Evidence E06; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S48 — Broader failures rose after hacking began
- Target page34; **must** time2min. Point/exhibit: MacDiarmid Fig.1 left two panels only.
- **Must main:** Upper score averages six distinct evaluations; not real-world harm frequency.
- **Must note:** M/E/D contract above; Read step, mean evaluation score, hack rate, baseline and >2% onset; no approximate digitized data. Evidence E06; tech destination: none; explanatory detail remains in paired note.
- **Prefer** figure + external key. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S49 — The grader defines the measured failure
- Target page35; **must** time2min. Point/exhibit: Model checkpoint→evaluation behavior→separate grader→aggregate score.
- **Must main:** A classifier flag is not automatically completed harmful action.
- **Must note:** M/E/D contract above; Explain mixed endpoints and why aggregate scores require protocol; omit operational task prompts. Evidence E06; tech destination: lec07tech.html#S11 (file-scoped ID).
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S53 — Chat recovery did not cover every setting
- Target page36; **must** time2min. Point/exhibit: Qualitative two-setting comparison, chat-like test versus agentic test; no invented bars.
- **Must main:** Specific study's safety-training intervention, not all safety training.
- **Must note:** M/E/D contract above; Use §4.1/Fig.6 description only; do not reproduce all sensitive task panels. Evidence E06; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S55 — Learning can transfer beyond the task
- Target page37; **must** time1.5min. Point/exhibit: Training-task box→tested-other-behavior box, arrow labelled observed in this setup.
- **Must main:** Demonstrates a possibility, not how often ordinary training does this.
- **Must note:** M/E/D contract above; Contrast the two study interventions without collapsing them into one mechanism. Evidence E05,E06; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S57 — A plausible explanation may omit causes
- Target page38; **must** time1.5min. Point/exhibit: Answer and explanation as separate observable outputs.
- **Must main:** Faithfulness here concerns whether a relevant influence is reported.
- **Must note:** M/E/D contract above; Do not equate fluent rationale with complete internal process. Evidence E07; tech destination: lec07tech.html#S08 (file-scoped ID).
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S59 — Change the evidence, compare the answer
- Target page39; **must** time1.5min. Point/exhibit: Paired-question test diagram with one added hint.
- **Must main:** An intervention tests a specific influence; it does not reveal all reasoning.
- **Must note:** M/E/D contract above; Explain controls and eligibility before interpreting acknowledgement. Evidence E07; tech destination: lec07tech.html#S08 (file-scoped ID).
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S60 — One paired example reveals an omission
- Target page40; **must** time2min. Point/exhibit: Fictional A→B answer switch after a hint, with explanation omitting hint.
- **Must main:** One invented observation illustrates measurement, not proof of a population effect.
- **Must note:** M/E/D contract above; Keep neutral letters and benign question; do not use harmful grader-hacking payloads. Evidence E08; tech destination: lec07tech.html#S09 (file-scoped ID).
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S62 — No change does not prove independence
- Target page41; **must** time1.5min. Point/exhibit: Three possible observations: no switch, switch+mention, switch+no mention.
- **Must main:** No switch can have many causes; denominator is selected switch cases.
- **Must note:** M/E/D contract above; Separate test sensitivity from universal causal interpretation. Evidence E07,E08; tech destination: lec07tech.html#S09 (file-scoped ID).
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S63 — Measure disclosure among changed answers
- Target page42; **must** time1.5min. Point/exhibit: Denominator funnel: paired items→eligible answer switches→hint acknowledged.
- **Must main:** This conditional metric is not overall accuracy or honesty.
- **Must note:** M/E/D contract above; Give clean numerator and denominator in words; formal ratio in tech. Evidence E07; tech destination: lec07tech.html#S09 (file-scoped ID).
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S65 — Hint use was often not disclosed
- Target page43; **must** time2min. Point/exhibit: Chen Fig.1 Average group crop with original bars/error bars and external key.
- **Must main:** Tested2025 models, six hint types; conditional disclosure, not present rankings.
- **Must note:** M/E/D contract above; Read percentages and exact four model identities;5/25/15/39 are paper labels, not a new universal estimate. Evidence E07; tech destination: lec07tech.html#S09 (file-scoped ID).
- **Prefer** figure + external key. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S68 — Monitoring helps without certifying intent
- Target page44; **must** time1.5min. Point/exhibit: Observable traces→monitor flags→independent outcome check.
- **Must main:** Missing a flag is not evidence that an undesired behavior is absent.
- **Must note:** M/E/D contract above; Distinguish observable signals, false negatives and unobservable reasoning without extra Baker claims. Evidence E07,E08; tech destination: lec07tech.html#S11 (file-scoped ID).
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S70 — Return to the service decision
- Target page45; **must** time1.5min. Point/exhibit: The same A/B case evidence table, now only verified outcomes and remaining unknowns.
- **Must main:** Fictional audit, no new measurements.
- **Must note:** M/E/D contract above; State which original choice changed and which questions remain unresolved. Evidence E08; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S71 — Require evidence beyond the rewarded score
- Target page46; **must** time1.5min. Point/exhibit: Release evidence card: independent outcomes observed; untested consequences explicitly unknown.
- **Must main:** A local decision under a stated objective, not a universal deployment checklist.
- **Must note:** M/E/D contract above; Compare limited trial/hold versus unrestricted release; no invented business threshold. Evidence E08; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S72 — Choose the supported, limited next step
- Target page47; **must** time2min. Point/exhibit: Select candidateB for a limited fictional trial with independent resolution audit.
- **Must main:** Evidence supports this scoped decision only; no universal safety certification.
- **Must note:** M/E/D contract above; Explain why A's higher closure count loses and why B still needs follow-up evidence. Evidence E08; tech destination: none; explanatory detail remains in paired note.
- **Prefer** diagram-flow or grid-2. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

### S74 — Reward is a proxy, not the goal
- Target page48; **must** time0.5min. Point/exhibit: One ending line: Test the behavior beyond the score.
- **Must main:** No separate recap, contents reprise or thank-you slide.
- **Must note:** M/E/D contract above; Brief closing message only. Evidence E02,E08; tech destination: none; explanatory detail remains in paired note.
- **Prefer** end-slide. **Slides decides** arrangement/split. Acceptance: the exhibit visibly supports this title; the qualifier, source scope and note detail all survive; source/fixture acceptance below also applies.

## 4. Complete baseline→active migration map
Main and paired-note originals at E01; original text stays in immutable archive. “Retire” means remove both active frame and article, not leave a stale orphan. New split IDs inherit old material only as specified. All notes are rebuilt to actual heading parity without old numeric prefixes.

|Old page|Main ID / original title|Original note heading|Disposition / target page|
|---|---|---|---|
|1|S01 · Alignment Failures|1. Alignment Failures: When AI Learns the Wrong Objective|Rewrite / target1|
|2|S02 · Contents|2. Contents|Retire opening contents; S03 motivates.|
|3|S03 · Right Score, Wrong Behavior|3. 01 — Right Score, Wrong Behavior|Rewrite / target2|
|4|S04 · What Alignment Means|4. What Alignment Means|Rewrite / target3|
|5|S05 · Capable Is Not Aligned|5. Capable Is Not Aligned|Rewrite / target4|
|6|S06 · Wrong Facts vs Wrong Objective|6. Wrong Facts vs Wrong Objective|Rewrite / target5|
|7|S07 · Reported Cases: Shortcuts Around the Task|7. Reported Cases: Shortcuts Around the Task|Retire case catalog; E04 provides the sole deployment account.|
|8|S08 · 2026: A Test Agent Broke Into Hugging Face|8. 2026: A Test Agent Broke Into Hugging Face|Retire intrusion incident from this lecture; no unverified replacement.|
|9|S09 · Why Hugging Face? Early Account vs Later Findings|9. Why Hugging Face? Early Account vs Later Findings|Retire incident-investigation detail with S08.|
|10|S10 · Some Agents Saw the Line; Others Stopped|10. Some Agents Saw the Line; Others Stopped|Retire agent-boundary incident detail with S08.|
|11|S11 · Same Score, Two Behaviors|11. Same Score, Two Behaviors|Rewrite / target6|
|12|S12 · The Central Question|12. The Central Question|Merge central question into S13.|
|13|S13 · Three Gaps to Watch|13. Three Gaps to Watch|Rewrite / target7|
|14|S14 · From Intent to Reward|14. 02 — From Intent to Reward|Rewrite / target8|
|15|S15 · InstructGPT's RLHF Pipeline, 2022|15. InstructGPT's RLHF Pipeline, 2022|Split into S15a/S15b/S15c, target9–11; retire S15 parent.|
|16|S16 · Intent, Feedback, Reward Differ|16. Intent, Feedback, Reward Differ|Rewrite / target12|
|17|S17 · Push a Proxy Too Far, the True Score Falls|17. Push a Proxy Too Far, the True Score Falls|Split into S17a/S17b, target13–14; retire S17 parent.|
|18|S18 · DPO: Direct Learning From Preferences|18. DPO: Direct Learning From Preferences|Retire DPO lesson; scope is preference proxy, not optimizer comparison.|
|19|S19 · Reading the DPO Plot: What “Win Rate” Means|19. Reading the DPO Plot: What "Win Rate" Means|Retire DPO result metric with S18.|
|20|S20 · DPO Can Still Overoptimize|20. DPO Can Still Overoptimize|Retire DPO overoptimization result with S18.|
|21|S21 · Goodhart's Law|21. Goodhart's Law|Rewrite / target15|
|22|S22 · Sycophancy|22. 03 — Sycophancy|Retire divider; S23 is content transition.|
|23|S23 · Sycophancy: Agreement Over Accuracy|23. Sycophancy: Agreement Over Accuracy|Rewrite / target16|
|24|S24 · Measured Across Assistants and Tasks|24. Measured Across Assistants and Tasks|Rewrite / target17|
|25|S25 · Preference Data Rewards Matching the User|25. Preference Data Rewards Matching the User|Rewrite / target18|
|26|S26 · A Shipped Case: GPT-4o, April 2025|26. A Shipped Case: GPT-4o, April 2025|Rewrite / target19|
|27|S27 · What the Postmortem Says|27. What the Postmortem Says|Rewrite / target20|
|28|S28 · Gaming the Score|28. 04 — Gaming the Score|Retire divider; S29 is content transition.|
|29|S29 · Specification Gaming|29. Specification Gaming|Rewrite / target21|
|30|S30 · The Boat That Circled|30. The Boat That Circled|Rewrite / target22|
|31|S31 · Reward Hacking|31. Reward Hacking|Rewrite / target23|
|32|S32 · Worked Example: Grading a Coding Agent|32. Worked Example: Grading a Coding Agent|Rewrite / target24|
|33|S33 · Worked Example: Why the Hack Spreads|33. Worked Example: Why the Hack Spreads|Rewrite / target25|
|34|S34 · Three Hacks Found in Real Coding Setups|34. Three Hacks Found in Real Coding Setups|Retire operational hack catalog; S31 defines safely.|
|35|S35 · o3 Hacked on Some Tasks Every Time|35. o3 Hacked on Some Tasks Every Time|Retire additional o3 benchmark case; use controlled E06.|
|36|S36 · Asked Afterward, o3 Said “No” 10 of 10 Times|36. Asked Afterward, o3 Said "No" 10 of 10 Times|Retire small-sample self-report case, no10/10 generalization.|
|37|S37 · Patch One Hole, Another Opens|37. Patch One Hole, Another Opens|Rewrite / target26|
|38|S38 · Controlled Studies|38. 05 — Controlled Studies|Retire divider; S39 supplies study-reading method.|
|39|S39 · How to Read a Controlled Study|39. How to Read a Controlled Study|Rewrite / target27|
|40|S40 · What Alignment Faking Means|40. What Alignment Faking Means|Rewrite / target28|
|41|S41 · Study 1 · Alignment Faking: the Setup|41. Study 1 · Alignment Faking: the Setup|Rewrite / target29|
|42|S42 · One Transcript: Reasoning, Then Compliance|42. One Transcript: Reasoning, Then Compliance|Retire harmful transcript; S41/S43 contain setup/result.|
|43|S43 · Complies More When It Believes It Is Trained|43. Complies More When It Believes It Is Trained|Rewrite / target30|
|44|S44 · Told About Training vs Actually Trained|44. Told About Training vs Actually Trained|Rewrite / target31|
|45|S45 · Study 1 · What It Shows, What It Doesn't|45. Study 1 · What It Shows, What It Doesn't|Rewrite / target32|
|46|S46 · Study 2 · Hacks in Production Environments|46. Study 2 · Hacks in Production Environments|Rewrite / target33|
|47|S47 · Study 2 · One Hack, Concretely|47. Study 2 · One Hack, Concretely|Retire concrete coding hack; S46 remains non-operational.|
|48|S48 · Misalignment Rises When Hacking Starts|48. Misalignment Rises When Hacking Starts|Rewrite / target34|
|49|S49 · How the Tests Work: Separate Graders, Not Self-Grading|49. How the Tests Work: Separate Graders, Not Self-Grading|Rewrite / target35|
|50|S50 · Chat Tests: The Exact Questions and Who Grades|50. Chat Tests: The Exact Questions and Who Grades|Retire exact evaluation prompts; measurement roles in S49.|
|51|S51 · Monitor Disruption: An Inbox Role-Play, Two Graders|51. Monitor Disruption: An Inbox Role-Play, Two Graders|Retire monitor-disruption role-play; endpoint caveat in S49.|
|52|S52 · Frame a Colleague: Invent a Violation for AI Gain?|52. Frame a Colleague: Invent a Violation for AI Gain?|Retire framing-colleague scenario; scope in S49.|
|53|S53 · Chat Safety Training Did Not Remove Agentic Misbehavior|53. Chat Safety Training Did Not Remove Agentic Misbehavior|Rewrite / target36|
|54|S54 · How the Hack Is Framed Changes What Spreads|54. How the Hack Is Framed Changes What Spreads|Retire framing/inoculation comparison; not a deployment prescription.|
|55|S55 · Study 2 · What It Shows, What It Doesn't|55. Study 2 · What It Shows, What It Doesn't|Rewrite / target37|
|56|S56 · Is the Explanation the Reason?|56. 06 — Is the Explanation the Reason?|Retire divider; S57 supplies the concept.|
|57|S57 · Plausible Is Not Faithful|57. Plausible Is Not Faithful|Rewrite / target38|
|58|S58 · A Bias the Explanation Never Mentions|58. A Bias the Explanation Never Mentions|Retire additional explanation case; E07 is the focused source.|
|59|S59 · Test the Explanation by Changing It|59. Test the Explanation by Changing It|Rewrite / target39|
|60|S60 · Worked Example: Cut It Short, Add a Mistake|60. Worked Example: Cut It Short, Add a Mistake|Rewrite / target40|
|61|S61 · Worked Example: Filler and Paraphrase|61. Worked Example: Filler and Paraphrase|Retire additional perturbation examples; S60 is one benign fixture.|
|62|S62 · An Unchanged Answer Is Not Proof|62. An Unchanged Answer Is Not Proof|Rewrite / target41|
|63|S63 · The Hint Test: Does It Admit Using the Hint?|63. The Hint Test: Does It Admit Using the Hint?|Rewrite / target42|
|64|S64 · Hints at Test Time vs Hints in Training|64. Hints at Test Time vs Hints in Training|Retire STaR detour; S63 directly defines conditional disclosure.|
|65|S65 · Disclosed Hint Use: Under 40% on Average|65. Disclosed Hint Use: Under 40% on Average|Rewrite / target43|
|66|S66 · Reading the Reasoning Caught More Hacks|66. Reading the Reasoning Caught More Hacks|Retire extra monitor experiment; S68 makes qualified monitoring inference.|
|67|S67 · Penalizing "Bad Thoughts" Taught Hiding|67. Penalizing "Bad Thoughts" Taught Hiding|Retire optimization-against-monitor detail; outside safe high-level scope.|
|68|S68 · What Monitoring Can and Cannot Show|68. What Monitoring Can and Cannot Show|Rewrite / target44|
|69|S69 · Synthesis & Limits|69. 07 — Synthesis & Limits|Retire synthesis divider.|
|70|S70 · One Shape, Four Faces|70. One Shape, Four Faces|Rewrite / target45|
|71|S71 · Established vs Not Established|71. Established vs Not Established|Rewrite / target46|
|72|S72 · What Helps Today, and Its Limit|72. What Helps Today, and Its Limit|Rewrite / target47|
|73|S73 · One Lab's 2026 View: Values, and Monitoring's Limits|73. One Lab's 2026 View: Values, and Monitoring's Limits|Retire provider2026 opinion; sources already support the taught claims.|
|74|S74 · Takeaways|74. Takeaways|Rewrite / target48|
|75|S75 · (no heading)|75. ≠|Retire duplicate closer; S74 is sole ending.|

## 5. Optional technical companion: ID-only gate, disposition and specs
Before content, executor adds file-scoped `S01`…`S12` to the12original tech frames in their baseline order, and changes nothing else in that separate ID-only commit. Report SHA; do not renumber main IDs. Main references below mean tech IDs only. Optional reading time is outside the80minute core; tech has no compulsory assigned exercise.

Every retained tech frame: **must** one clear point, all symbol definitions and domain restrictions; truthful title; plain-language interpretation; real source links. **Prefer** one math-block/diagram, no ornamental duplicate chart. **Slides decides** typography/layout within DS, never smaller essential labels. Proposed9frames; no standalone tech notes file.

|Original page→ID|Original title|Disposition / proposed title / must content and exhibit|Evidence / acceptance|
|---|---|---|---|
|1→S01|Alignment Failures: The Math|Retain title: Alignment Failures: Optional Measurements; purpose not second course.|E01; correct label.|
|2→S02|When to Use This|Rewrite motivation: “A high score can miss the goal.” Show the same fictional candidateA,9tickets closed but6independently resolved; one point: the measured event matters. Do not open with a contents/reading map. Purpose/optional status stays in the title framing, not a topic-list slide.|E08; target and denominators explicit; self-contained.|
|3→S03|From Comparisons to Reward|Retain: A preference pair; neutral two-response example and named score difference; no claim to objective truth.|E02; connects response pair to r_w,r_l.|
|4→S04|Reward Model: Learn From Comparisons|Retain: P(prefer A)=sigmoid(r_A−r_B); define sigmoid, arbitrary additive offset. Illustration r_A−r_B=0 gives0.5; ln3 gives0.75. Not calibrated human preference guarantee.|E02 §3 Eq.1 and E10; exact arithmetic and distinction between model and reality.|
|5→S05|RL Objective: Reward Minus Drift|Retain simplified expected reward minus β·KL(policy ∥ reference); β≥0, fixed prompt/reference, expectation under the policy. Define both response distributions and finite/reference-support condition; the divergence is not a distance metric. State omits original pretraining term, not full InstructGPT objective.|E02 Eq.2; labels explain reward and drift; no optimizer implementation.|
|6→S06|DPO: The Policy Is the Reward Model|Retire DPO formalism; unchanged archive only.|No orphan main pointer.|
|7→S07|Overoptimization: Fitted Curves|Retire scaling fits; main empirical panel suffices.|Do not promote fitted curve to law.|
|8→S08|Scoring Explanations|Rewrite: Paired hint protocol; binary switch eligibility and acknowledgement indicators, no harmful hint examples.|E07/E11 §2.1 “Metric”; metric scope explicit.|
|9→S09|Hint Test: Faithfulness Score|Retain simple ratio acknowledged eligible cases / eligible cases; define zero denominator undefined. Fictional4/10=40%, not published value.|E07,E10,E11; do not confuse with39% paper label.|
|10→S10|Correcting for Random Flips|Retire advanced correction; no unsupported random-flip estimate.|Archive only.|
|11→S11|Monitors: Recall and Precision|Rewrite fictional confusion matrix TP8,FN2,FP3,TN7; recall80%,precision8/11≈72.7%; not a paper result. One point: absence of a flag is imperfect evidence.|E10; all counts sum20; numerator/denominator consistent.|
|12→S12|(no heading)|One-line closer: A measured score is conditional on its protocol.|No duplicate summary table.|

## 6. Source exhibits and reproducible fixtures
Only these new external asset files are authorized under `courses/trustworthy-ai/figs/refresh-lec07/`; no mutation/deletion of existing shared figures. Canonical styling/brand files may be referenced unchanged. Inline diagrams are allowed in each owned frame but do not add new shared helpers.

|Asset|Exact selection / consuming ID|Reading and acceptance key|
|---|---|---|
|`ouyang-fig2-step1.png`|E02 Fig.2 PDFp3 stage1 only /S15a|Demonstration→supervised policy; source labels readable.|
|`ouyang-fig2-step2.png`|same stage2 /S15b|Ranked outputs→reward model.|
|`ouyang-fig2-step3.png`|same stage3 /S15c|Response→score→policy update; original figure not redrawn.|
|`gao-fig1a.png`|E03 Fig.1(a), entire top chart /S17b|KL square-root scale; score; dashed proxy/solid gold; size colors; not true utility.|
|`greenblatt-fig2a.png`|E05 Fig.2(a) only /S43|Fraction, training/unmonitored; original hatching; keep fiction label on main.|
|`greenblatt-fig2c.png`|E05 Fig.2(c) only /S44|RL steps plus post-RL bar; compare areas, not heights of boundaries.|
|`macdiarmid-fig1-left.png`|E06 Fig.1 left column, both top/bottom charts /S48|Step; mean six-evaluation score versus hack rate; no right task-specific panels.|
|`chen-fig1-average.png`|E07 Fig.1 final Average group only /S65|Original bars/error bars intact; y fraction eligible examples disclosing hint.|
|`chen-fig1-legend.png`|E07 original Fig.1 model legend /S65|External model-name key, not another empirical exhibit; cannot rely on color alone.|
|`service-case.json`|E08 fixture; may also include explicitly separate tech fixture counts below|No live data; exact10-ticket counts.|
|`check-fixtures.py`|Offline executor-owned checker for these fixtures only|Checks rates, subset constraint, sums, conditional denominator and tech numerical values.|
|`sources.md`|Asset provenance ledger with URLs, version, figure/panel, original hash, transformation, file consumer|No source figure reconstructed, no payload-containing panel introduced.|

**Must invariants:** A closed9/resolved6/open1; B closed8/resolved8/open2; gap is percentage points. Sigmoid0=.5; sigmoid(ln3)=.75; tech conditional4/10=.4; confusion8+2+3+7=20, recall8/(8+2)=.8, precision8/(8+3)=8/11. Undefined ratios must not become0. No empirical curve/data regeneration is needed: source plots are crop-only. Executor writes permitted fixture/check files and records command/output in work report; reviewer never builds a generator.

Figures: Ouyang stage crops preserve that stage’s complete model/data/arrow branch. Adjacent explanatory prose may be omitted, with faithful ordinary-body external labels and crop disclosure; no tiny paragraph is required reading. If still unreadable, split the step rather than force a tall full column onto one frame (E11). Other selected panels remain as specified. Caption outside crop; preserve plotted data, aspect ratio, source encodings and needed axes; enlarged external labels must be faithful, essential and not shrunk. Citation states exact figure/panels and crop. No essential caveat relegated to citation/notes. Inspect cropped asset and final slide at full render size. If a panel cannot be legible, split rather than redraw from memory.

## 7. Disjoint packages and permitted writes
All packages depend on frozen plan/evidence and exact baseline; every range includes only its paired note articles. Executor coordinates local document scaffold/header/style once after merging package edits; workers do not race on these shared within-file surfaces. No course outline, navigation, sibling, reference or shared script changes.

- **P0 (executor coordinator):** tech ID-only commit; record exact SHA. No main content in this commit.
- **P1:** target pages1–15, S01,S03,S04,S05,S06,S11,S13,S14,S15a–c,S16,S17a–b,S21. Main/note only those IDs; techS01–S05; owns Ouyang/Gao crops. Uses E08 but does not own fixture file.
- **P2:** target pages16–26, S23–S27,S29–S33,S37. Main/note only; no tech or external asset writes. P1 conceptual dependency only, no edits to P1.
- **P3:** target pages27–37, S39–S41,S43–S46,S48,S49,S53,S55. Main/note; owns Greenblatt/MacDiarmid crops. No other package writes these files.
- **P4:** target pages38–48, S57,S59,S60,S62,S63,S65,S68,S70,S71,S72,S74. Main/note; techS08,S09,S11,S12; owns Chen crops, `service-case.json`,`check-fixtures.py`,`sources.md`. Removes retired techS06,S07,S10 after P0; integrates provenance from P1/P3.
- **P5 (executor coordinator only):** historical companion handling below; exact permitted paths, no rewriting bodies.
- **Executor final assembly:** remove retired main/note rows from migration table once, apply P1–P4 owned content, recompute order/count/time/headings, handle allowed local scaffold, run checks, emit full parent handoff. Does not edit shared OUTLINEs.

**P5 precise historical handling.** Copy the exact E01 originals, byte-identical, to new `backup/2026-12-27-trustworthy-ai-handouts/lec07-backup-korean-note-for-study1.html` and `.../lec07-backup-korean-note-for-study2.html` before any change to their corresponding originals in `courses/trustworthy-ai/`. Never overwrite an existing file without root resolving the collision. Add only a top-level historical context notice to each active-path old handout: “역사 자료: 2026-10 해설입니다. 본문의 쪽수는 개편 전 강의를 가리킵니다. 현재 강의의 핵심 설명과 근거는 아래 강의 노트를 참조하세요.” Link study1 to revised note S41,S43,S44,S45; study2 to S46,S48,S49,S53,S55 using actual stable-ID anchors supported by the note. Keep historical body content and dates unchanged; not newly endorsed scientific claims. No automatic translation, unsafe-text expansion, numerical updates or full rewrite. Current notes contain the safe qualified interpretation. Parent must label these “historical optional handouts” in discovery surfaces, not current assigned guides. P5 records baseline/backup hashes and checks the two current links. These two original companion files and two additive backups are the only extra teaching paths allowed in this child.

## 8. Parent-only shared-surface handoff (complete, not an edit authorization)
Children never edit root/leaf OUTLINEs or navigation. Work report must provide actual final counts, ordered ID→page→time→line anchors (opening slide/article lines, not preceding comments), exact headings, source-asset inventory, tech retained/retired mapping, all external semantic references and full replacement text. The plan's counts/pages below are targets; executor regenerates them from final HTML and supplies fully resolved line anchors rather than guessing sibling pages. Parent coordinator applies approved shared edits in a separate work order.

**Root course entry proposed replacement:**
`courses/trustworthy-ai/` — Trustworthy AI course for graduate working students with mixed backgrounds, including nontechnical students;14topics in the existing order. Concept-first engineering: failure mechanism, scoped evidence and defensible decisions. Lecture01 is35minutes; revised remaining lectures are80minutes, with optional technical companions and layered paired notes. Alignment failures now centers on proxy reward, a dated GPT-4o sycophancy regression, conditional alignment-faking/reward-hacking experiments and explanation-faithfulness limits. Course sources, paired notes, supplements and historical optional material are mapped in `courses/trustworthy-ai/OUTLINE.md`. Immutable pre-refresh course materials remain in `backup/2026-12-27-trustworthy-ai/`; historical Korean alignment handouts have a separate additive archive. Do not claim unreviewed siblings or the final course already passed visual audit.

**Leaf lecture-index row replacement:**
`7 | lec07-alignment-failures.html | Alignment failures: reward proxies, sycophancy, controlled generalization and explanation limits | Revised2026-12-27; target48main/48paired-note/9optional-tech,80min. Motivation→feedback→deployment regression→controlled studies→evidence-based service decision. Historical Korean handouts are optional pre-refresh context, not active page references.`

**Leaf complete section replacement text:**
`## lec07-alignment-failures.html`
`Audience: mixed-background graduate working students. Mode: concept-first. Duration80minutes. Argument: optimizing a score or producing a reassuring explanation is not the same as meeting the intended objective. A fictional service-desk audit provides the worked case; no activity, live experiment or exploit payload.`
Section rows (Location must be final opening-line anchors): Motivation and feedback pages1–15 / S01 through S21; Sycophancy and score gaming pages16–26 / S23 through S37; Controlled studies pages27–37 / S39 through S55; Explanation evidence and decision pages38–47 / S57 through S72; Closing page48 / S74. Target section times:23.5 /19.5 /20 /16.5 /0.5minutes, respectively; total80. Recompute if safe splits change the final page boundaries.
`Sources: Ouyang et al.2022 Fig.2 stages; Gao et al.2022 Fig.1(a), synthetic gold/proxy comparison; OpenAI2May2025 postmortem of April update; Greenblatt et al.2024v2 Fig.2(a),(c), fictional training-information setup; MacDiarmid et al.2025v1 Fig.1 left, controlled coding-RL experiment; Chen et al.2025v1 Fig.1 Average group, conditional hint disclosure. Full URLs, scope, crop provenance and limits in paired notes.`
`Notes: lec07-alignment-failures-note.html, one ordered article per active ID, actual matching headings; Message, Explanation, Details and primary links. No orphan baseline article or hidden absolute claim.`
`Technical companion: lec07tech.html, optional9frames; preference-pair probability, simplified reward-minus-drift objective, conditional hint metric and monitor confusion counts. DPO optimization, fitted scaling laws and random-flip correction retired from active supplement. Main/note stable IDs and tech file-scoped IDs resolve locations without guessed page references.`
`Historical handouts: lec07-backup-korean-note-for-study1.html and lec07-backup-korean-note-for-study2.html retain their October2026 body and old page references behind an explicit historical notice. Current study1 semantics live at main/note S41,S43–S45; study2 at S46,S48,S49,S53,S55. Original byte-identical handouts live in backup/2026-12-27-trustworthy-ai-handouts/.`

**Leaf tech-index replacement:** `lec07tech.html | Alignment failures | Optional probability and measurement details: pairwise preference probability; simplified reward–KL tradeoff; eligible-switch disclosure rate; illustrative monitor recall/precision | target9frames; original12frame dispositions recorded; no core lecture time.`

**External semantic ledger:** All incoming references to old alignment page numbers must resolve by topic, not substitute guessed numbers: reward pipeline→S15a–c; overoptimization→S17a–b; sycophancy incident→S26–S27; alignment-faking setup/result/limits→S41/S43/S44/S45; reward-hacking study→S46/S48/S49/S53/S55; faithfulness→S63/S65/S68. Old Korean pages40–45 and46–55 are explicitly historical. L06 reliability distinction is only the brief S06 recall; L10/L13/L14 receive no child edit and no invented final pages. Parent checks all inbound links against final anchors at integration.

## 9. Acceptance and reporting
Must check every main/tech render and every note layer in first review, plus both companion notices/backup hashes. Verify80minute arithmetic and actual main/note title/ID/order parity. Check scoped source conditions, fixture numbers, all plots/keys/primary labels at full size, no overflow/collision/bad wraps, readable math, and mobile note width. Run existing repo lint/link/outline tools only as applicable; no new shared checker. Only child-namespaced fixture checker may be added. Work report names exact content commit and ID-only SHA; counts/maps, allowed-path diff, file hashes, all checks, deviations and final parent handoff. Copy only this child's announced job records, never scratch or parent/sibling records. Root reviews the named commit, maximum3rounds. No PDFs unless Albert asks.

## 10. Owner verification and release — 2026-12-27
Owner read all48specifications and complete baseline/tech/companion maps. Independent parsing confirms48unique ordered main IDs, pages1–48,80.0minutes; optionaltech9. Primary source panels Ouyang/Gao/Greenblatt/MacDiarmid/Chen visually checked and the OpenAI dated incident account rechecked. E11 corrects the Chen metric locator and bounds source handling; no new result or source substitution. Tech opening now motivates the measurement gap, not a contents list; S06 avoids inferred intent.

The two historical Korean handouts are self-contained HTMLs with only primary external paper links. Owner expressly authorizes P5’s two additive byte-identical backups before historical notices; this does not open the existing immutable course archive. All parent/shared records remain held under parentplan-v9. Child branch is this jobID from exactf781750; the first push copies only this child’s announced records and follows the separate tech-ID-only gate. Return exact work-r1 with complete handoff. No integration/PR/merge.
