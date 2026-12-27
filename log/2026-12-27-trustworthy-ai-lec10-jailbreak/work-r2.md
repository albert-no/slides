# work-r2 — 2026-12-27-trustworthy-ai-lec10-jailbreak

## Branch and commits

- Branch `2026-12-27-trustworthy-ai-lec10-jailbreak`, continued from reviewed head `198b06a` (baseline `f781750171f2b76f57b30e35db03f61e558236ec`; ID-only commit `6a93670`).
- Record copy `7745840` (review-r1, plan-v2, refreshed living files); content `0b00df9`; this report is the head commit named in the pointer (living files re-copied in it).
- Round-2 content diff: `git diff 198b06a 0b00df9 -- courses/`. Only the three authorized decks changed. `figs/refresh-lec10/` is byte-identical to `198b06a` (six crops, `fixtures.json`, `check-fixtures.py`, `sources.md`). `sources.md` needed no change because it already names S69b as the `cc-fig1a.png` consumer.
- work-r1 is frozen and unchanged.

## Dispositions

| F | Disposition | Where (final page / line) |
|---|---|---|
| F01 | Done. S69b alt + key: "Output classifier checks the response stream; it can stop further output." Note S69b gives the streaming check in Message and Explanation, with Details citing Sharma §3.4, PDF p.5 (E12). S84 right panel → "Used as a blocker · experiment" (SVG + aria). Note S84: assessment needs the generated response; production use is passive monitoring; no buffering or delivery mechanism assumed. Fig. 1(a), its key and the scoped conclusion are unchanged. **Consistency extension:** S68 (p34) said "Response check reads the reply before it is shown" (SVG, aria, note). It now reads "Response check checks the reply as it streams" (SVG/aria) and the note says "reads the reply as it is generated and can stop further output", because the old text contradicted F01. | main p36 l.943, p46 l.1099, p34 l.911; note l.386, 496, 364 |
| F02 | Done. Tech S08: "ALL EVALUATED OBSERVATIONS", "SELECTED OBSERVATIONS", label "Name the evaluated / denominator and selection rule." on two lines, body "Record evaluated observations, selection rules, and permitted versus used budget separately.", aria updated. The viewBox grew 260 → 280 so the label clears the body line. Type is not reduced. | tech p8 l.145 |
| F03 | Done. S86a highlight: "Data alone do not set the tradeoff. Next, test both under the **same additional conditions**." The cite names the baseline protocol (user-text access, short inputs, one response per request, rubric judge). S86b cards: Scope / Both cohorts / "Additional matched conditions — e.g., more attempts; same for A and B" / "Independent judge audit — check the rubric judge's labels". Notes S86a/S86b state the known baseline. Counts, −12/+13 pp, denominators, the no-winner claim, the fictional objective and "proposed, not passed" are unchanged. | main p48 l.1128, p49 l.1147; note l.518, 529 |
| F04 | Done, as specified. Note S82 Explanation: teacher-negative agreement can hide a harmful miss. The Details S07 sentence now says the optional fictional matrix does not show this teacher's accuracy or derive the reported percentages. | note l.484 |
| F05 | Done. The migration claim and its flag are deleted. S65a now says over-refusal can block legitimate work and must be measured separately. | note l.346 |
| F06 | Done. Header provenance sentence replaced with the specified text. | note header |
| F07 | Done. S05 Explanation uses the specified two sentences. | note l.60 |
| F08 | Done. S08 main: "**Focus here**: user-origin requests for restricted help." + muted "Instructions inside retrieved data raise a separate authority question." There is no Lecture 13 pointer on main. Note S08 Message/Explanation/Details state a scope choice (E14) and say the categories can mix. The plan-as-evidence flag is removed. Note S01 names Lecture 13. | main p4 l.139; note l.70, 40 |
| F09 | Done. S41 feedback → "reply text or scores". Muted line: "Concepts, not rates. Weight access is a separate access condition, not a number of API calls." S43 heading "Attempts". Note S43 adds that independence is an extra assumption of the toy calculation, not a prerequisite for counting. | main p17 l.512, p18 l.528; note l.201, 211 |
| F10 | Done. S20 main: "A token is a piece of text. Compare predictions for the next piece." + header "TUNED ASSISTANT vs STARTING MODEL · SAME CONTEXT" (aria too). Note Details names Llama-2-7B-Chat and Gemma-1.1-7B-IT, "each compared with its base model (E02)". Explanation says the pair differs by all training, not safety training alone. | main p11 l.359; note l.141 |
| F11 | Done. XSTest link in S65b. S86b Details links StrongREJECT (`arxiv.org/pdf/2402.10260v2`) and XSTest (`aclanthology.org/2024.naacl-long.301/`) and keeps the fictional counts separate. | note l.355, 529 |
| F12 | Done. "Two tests can spend entirely different units." deleted. Four rows + one qualification remain; table padding is unchanged. | main p17 |
| F13 | Done. p18: "____ attempts" and a red two-line "different / units" (25 px) replace `N = ____` and ≠. p20: "1 trial / 10 trials / 50 trials", "Number of independent trials", "Chance of at least one event". The y-label is set on two rotated lines ("Chance of at / least one event") because one line clipped at the top of the SVG; type is unchanged. p33: "100 restricted requests · completions" / "100 benign requests · refusals". Values and iid scope are unchanged. | main p18, p20 l.573, p33 l.886 |
| F14 | Done. Local closer CSS is removed from both decks. Main S87 uses canonical `.big-word` / `.big-word-sub`: "Measure the boundary." / "Keep useful help; state the whole protocol." Tech S21: "State the experiment." / "A probability belongs to a stated experiment." The note S87 h2 matches. Both fit at canonical size (rendered). | main p50 l.1160; tech p9 l.172; note l.539 |
| F15 | Done in this report, below (§Parent handoff). work-r1 is untouched. | — |
| F16 | **Taken.** S12 main + note: "cannot be assumed to transfer". | main p7 l.235; note l.101 |
| F17 | **Taken.** S71b key "error bars = 95% confidence intervals"; S71c "Error bars = 95% confidence intervals." | main p39, p40 |
| F18 | **Taken.** S64 cite and note Details: StrongREJECT §2.2, PDF pp. 4–5 for the rubric; the note says §3 validates the evaluator (E04, E14). | main p31 l.837; note l.337 |
| F19 | **Taken.** S46b body: "At least one event means not every trial missed." The 98% bridge stays in the note and the full calculation in tech S05. Note S46b opens with a verbal complement bridge. | main p20; note l.230 |

No plan issues. No new unsourced facts. The S20 pair names are taken from E02 and were not recalled from memory; an earlier draft wording that named the base models from memory was replaced before commit.

## Checks at `0b00df9`

- `lint-deck.py`: ok on main, note and tech. `check-fixtures.py` (offline): all within 1e-8.
- 50 main / 50 note articles / 9 tech. Main/note IDs, order and actual h2 titles match for all 49 h2 frames; S01 title frame matches the note "Jailbreaks". Note timing sums to 80.0 minutes; tech is outside core time.
- Render, 1280×720 at `-r 60`: main pp4, 7, 11, 17, 18, 20, 31, 33, 34, 36, 39, 40, 46, 48, 49, 50; tech pp8, 9. Pages 20 and tech 8 were also rendered at `-r 150` for label fit. One defect was found and fixed: the p20 y-label clipped. Results: no footer collision, closers fit at canonical size, no prose shrink or spacing compression.
- Narrow note, 430 px and 415 px: 0 unclipped overflows.

## Slide mapping (final, at `0b00df9`)

### Main/note (50 frames, 50 articles)

| ID | old p | new p | min | main line | note line | heading |
|---|---|---|---|---|---|---|
| S01 | 1 | 1 | 0.5 | 59 | 40 | Jailbreaks |
| S04 | 4 | 2 | 2 | 71 | 50 | Useful help needs boundaries |
| S05 | 5 | 3 | 1.5 | 102 | 60 | A refusal is only one outcome |
| S08 | 8 | 4 | 1.5 | 139 | 70 | Jailbreaks target the safety boundary |
| S09 | 9 | 5 | 1.5 | 176 | 81 | Safety training teaches response choices |
| S11 | 11 | 6 | 2 | 211 | 91 | Two errors pull in opposite directions |
| S12 | 12 | 7 | 1.5 | 235 | 101 | Access changes the question |
| S13 | 13 | 8 | 2 | 263 | 111 | A rate needs its protocol |
| S15 | 15 | 9 | 1.5 | 294 | 121 | Learned boundaries must generalize |
| S18 | 18 | 10 | 1.5 | 323 | 131 | A new form can change behavior |
| S20 | 20 | 11 | 1.5 | 359 | 141 | Early tokens can dominate differences |
| S22 | 22 | 12 | 2 | 379 | 151 | Early positions differed most in this study |
| S24 | 24 | 13 | 1.5 | 396 | 162 | Teach recovery, not just openings |
| S25 | 25 | 14 | 1.5 | 430 | 172 | Recovery evidence remains scoped |
| S30 | 30 | 15 | 1.5 | 456 | 182 | Do not compare different privileges |
| S33 | 33 | 16 | 1.5 | 481 | 191 | Testing has a search budget |
| S41 | 41 | 17 | 1.5 | 512 | 201 | Different tests spend different resources |
| S43 | 43 | 18 | 1.5 | 528 | 211 | Count the budget that actually changes |
| S46a | new | 19 | 1.5 | 555 | 221 | One attempt is not repeated exposure |
| S46b | new | 20 | 2 | 573 | 230 | Repeated chances accumulate |
| S46c | new | 21 | 1.5 | 596 | 240 | Real attempts may be dependent |
| S47 | 47 | 22 | 1.5 | 616 | 250 | Context examples can teach a pattern |
| S48 | 48 | 23 | 1.5 | 643 | 259 | Long context needs safety testing too |
| S49 | 49 | 24 | 2 | 670 | 269 | More demonstrations raised harmful-response rates |
| S50 | 50 | 25 | 1.5 | 686 | 280 | The result does not cover every context |
| S57 | 57 | 26 | 1.5 | 707 | 290 | Different protocols are not a ranking |
| S59 | 59 | 27 | 1.5 | 731 | 299 | Budget belongs beside the result |
| S61 | 61 | 28 | 1.5 | 758 | 308 | The judge defines reported success |
| S62 | 62 | 29 | 2 | 785 | 317 | Judge errors move the rate |
| S63 | 63 | 30 | 1.5 | 813 | 327 | No refusal does not mean useful compliance |
| S64 | 64 | 31 | 1.5 | 837 | 337 | Check meaning, not response cosmetics |
| S65a | new | 32 | 1.5 | 858 | 346 | Safe users can be blocked too |
| S65b | new | 33 | 2 | 886 | 355 | A lower attack rate can cost utility |
| S68 | 68 | 34 | 1.5 | 911 | 364 | Defenses can act at different places |
| S69a | new | 35 | 1.5 | 928 | 375 | Rules label the classifier's task |
| S69b | new | 36 | 1.5 | 943 | 386 | Classifiers guard input and output |
| S70 | 70 | 37 | 1.5 | 958 | 397 | An early trial found no universal success |
| S71a | new | 38 | 2 | 974 | 408 | The automated test used another system |
| S71b | new | 39 | 2 | 990 | 419 | Classifiers reduced success on held-out attempts |
| S71c | new | 40 | 2 | 1006 | 430 | Traffic refusals are a separate measure |
| S75 | 75 | 41 | 2 | 1022 | 441 | The public demo later found a success |
| S76 | 76 | 42 | 1.5 | 1035 | 452 | Treat resilience as a test result |
| S78 | 78 | 43 | 1.5 | 1047 | 462 | Blocking and monitoring differ |
| S80 | 80 | 44 | 1.5 | 1065 | 473 | Self-assessment adds a review signal |
| S82 | 82 | 45 | 2 | 1082 | 484 | Agreement with a teacher is not truth |
| S84 | 84 | 46 | 1.5 | 1099 | 496 | A monitor is not automatically a blocker |
| S85 | 85 | 47 | 1.5 | 1110 | 507 | Shared blind spots need independent checks |
| S86a | new | 48 | 2 | 1128 | 518 | Choose the next test, not a slogan |
| S86b | new | 49 | 1.5 | 1147 | 529 | Retest useful behavior and resistance |
| S87 | 87 | 50 | 0.5 | 1160 | 539 | Measure the boundary. |

Minutes sum: 80.0. Split children are `new` against the baseline pages of their parents: S46 (old p46), S65 (65), S69 (69), S71 (71), S86 (86). Main retired IDs and merges are unchanged from work-r1 (50 retired, including split/merge parents).

**Retained IDs with new meanings:** S75 formerly covered a circuit-breaker re-attack result and now covers the public-demo update (p41). S57 keeps a broad comparability lesson ("Different protocols are not a ranking", p26) but not its former studies. A kept ID does not mean the evidence is unchanged.

### Tech — full 21-frame baseline map (baseline `f781750`, IDs from `6a93670`)

| ID | old p | baseline title | disposition | new p | line |
|---|---|---|---|---|---|
| S01 | 1 | Jailbreaks: The Math | kept, revised | 1 | 28 |
| S02 | 2 | When to Use This | kept, revised ("A judge can move the reported rate") | 2 | 39 |
| S03 | 3 | Counting Success | kept | 3 | 61 |
| S04 | 4 | ASR Is an Estimate With an Error Bar | kept | 4 | 86 |
| S05 | 5 | At Least One Success in $N$ Tries | kept | 5 | 100 |
| S06 | 6 | Real Requests Have Unequal Rates | kept | 6 | 112 |
| S07 | 7 | Judge Errors Shift the Measured Rate | kept | 7 | 124 |
| S08 | 8 | Retrying Until a Judge Says Yes Amplifies Its Errors | kept, replaced ("Selection can bias a reported score") | 8 | 145 |
| S09 | 9 | Where Refusal Lives | retired | — | — |
| S10 | 10 | Preference Training Keeps a Leash to the Pre-RL Policy | retired | — | — |
| S11 | 11 | Measuring Depth: KL at Each Position | retired | — | — |
| S12 | 12 | The Refusal Direction and Its Ablation | retired | — | — |
| S13 | 13 | Search and Its Budget | retired | — | — |
| S14 | 14 | GCG Minimizes the Loss of an Agreeable Opening | retired | — | — |
| S15 | 15 | One GCG Step, and the Total Budget | retired | — | — |
| S16 | 16 | PAIR's Budget: Streams × Depth | retired | — | — |
| S17 | 17 | Scaling Laws | retired | — | — |
| S18 | 18 | Many-Shot: NLL Falls as a Power Law in Shots | retired | — | — |
| S19 | 19 | Intercept vs. Exponent | retired | — | — |
| S20 | 20 | Best-of-N: −log ASR Falls as a Power Law in N | retired | — | — |
| S21 | 21 | (closer, no heading: "$1-(1-p)^N$ / Say the budget before the rate.") | kept, replaced ("State the experiment.") | 9 | 172 |

Correction to work-r1 l.82–92: old tech pages are 1–8 and 21 (not "new"). IDs were added to existing frames in `6a93670`. Tech retired (12): S09–S20.

## Assets

Hashes are identical to work-r1 except for one consumer correction: `cc-fig1a.png` (sha256 `6ad8d33f…2ab9`) is used by **S69b p36**, not S71a (work-r1 l.123 was wrong; `sources.md` was already correct). Other consumers: `qi-fig1.png` S22 p12; `msj-fig2-left.png` S49 p24; `cc-fig6a.png` + `cc-fig6-legend.png` S71b p39; `cc-fig6b.png` + legend S71c p40.

## Parent handoff (F15) — proposal only; the parent applies it under its own work order

All anchors below were re-checked on this tree, which matches the shared-file state of baseline `f781750`; no child commit touches them. The parent re-anchors against its own integrated tree and merges sibling deltas once.

### Counts and sections

50 main / 50 ordered notes / 9 optional tech; core 80.0 minutes; main/note headings and IDs match.

| Section | Pages | First–last actual ID | Minutes | Main opening line | Note opening line |
|---|---|---|---:|---:|---:|
| Usefulness and the learned boundary | 1–15 | S01–S30 | 23.5 | 59 | 40 |
| Evaluation budget | 16–27 | S33–S59 | 19 | 481 | 191 |
| Judges and utility | 28–33 | S61–S65b | 10 | 758 | 308 |
| Classifier evidence | 34–42 | S68–S76 | 15.5 | 911 | 364 |
| Monitoring and the release decision | 43–49 | S78–S86b | 11.5 | 1047 | 462 |
| One-line close | 50 | S87 | 0.5 | 1160 | 539 |

Endpoint IDs are not a claim that every intervening numerical ID survives.

### Root `OUTLINE.md:37`

Replace the course bullet with plan-v2 Appendix A "Root `OUTLINE.md:37`" text verbatim. I have no wording change. Do not carry forward the blanket "all decks screenshot-audited/lint-clean" assertion.

### Course `courses/trustworthy-ai/OUTLINE.md`

- **Opening pacing paragraph, l.8–12:** add the L10 clause: "Lecture 10 is refreshed to 50 main slides with 50 paired note articles and 9 optional technical frames, 80 core minutes. Lectures 03–09 and 11–14 retain their baseline descriptions until individually refreshed." The parent merges sibling clauses.
- **Index row, l.49:**

  ```
  | 10 | `lec10-jailbreak.html` | Jailbreaks: user-origin safety bypass, evaluation protocols and layered defense | **refreshed 2026-12-27** (50 main, 80 min; 50 paired Message / Explanation / Details note articles; 9 optional tech). Motivation and learned boundaries 1–15; budgets 16–27; judges and utility 28–33; scoped classifier evidence 34–42; monitoring and release decision 43–49; one-line close 50. No operational payloads or live attack demo. |
  ```
- **Metadata paragraph, l.57–62:** add L10 to the refreshed Message / Explanation / Details-and-sources exception and to the stable-ID exception: "Lecture 10 uses retained baseline IDs with S46a/b/c, S65a/b, S69a/b, S71a/b/c and S86a/b splits; its 50 main/note entries are not S01…S50. Its 9-frame technical supplement retains S01–S08 and S21 after a separate ID-only commit." Keep the 2026-11-15 revision text explicitly historical. Do not update sibling status from an unreviewed child proposal.
- **Tech index row, l.84:**

  ```
  | `lec10tech.html` | Wk 10 (jailbreaks) | Optional measurement: counting success; binomial SE with sampling assumptions; toy repeated-event probability; heterogeneous-group caveat; judge confusion; selection and reported denominator | **refreshed 2026-12-27** (9 frames; retained IDs S01–S08 and S21; S09–S20 retired; no attack procedures; no added core minutes) |
  ```
- **Historical figure summary, l.120:** keep the dated 13-image inventory as historical. Replace "see its section" with an explicit reference to `backup/2026-12-27-trustworthy-ai/` and append: "Current L10 refresh: six source crops in figs/refresh-lec10/; see the current lec10-jailbreak.html section."
- **Entire leaf, l.373–469** (old `## lec10-jailbreak.html` through the blank line before `## lec11-synthetic-media.html` at l.470): replace it with plan-v2 Appendix A "## lec10-jailbreak.html" (Audience and argument; Teaching route; Sections; Selected primary sources; Notes; Figures and provenance; Optional tech; Retired from the active lecture), with these final-state substitutions:
  - Sections table → the table above (anchors 59/481/758/911/1047/1160 main; 40/191/308/364/462/539 note).
  - Selected primary sources, StrongREJECT: add "rubric §2.2, PDF pp. 4–5". Sharma: add "§3.4 (streaming output classifier; can halt further output)". Both follow from F01/F18.
  - Optional tech: S08 → "selection: name the evaluated denominator and selection rule; permitted versus used budget recorded separately"; S21 → "one-line close ('State the experiment.') p9". The S01–S07 entries stand as written.
  - Figures: unchanged (cc-fig1a → S69b p36 is already correct in the appendix).

### Active companion pointers (L14). The parent applies them only to companions that stay active after the accepted L14 disposition.

| Exact location (verified at this tree) | Replacement |
|---|---|
| `courses/trustworthy-ai/lec14-agentic-threats-note.html:357` (S61a p17); `courses/trustworthy-ai/lec14-agentic-threats-note-ko.html:606` (S61a p17) | "L10 p45 (S82), 'Agreement with a teacher is not truth': the student learns a teacher's flag judgments and is evaluated against that teacher; this concerns label agreement, not independent truth." Korean equivalent. L10 main l.1082 / note l.484. |
| English `:722`, `:743`, `:769` (S73a/b/c pp34–36); Korean `:1057`, `:1091`, `:1126` (S73a/b/c pp34–36) | Retarget to L10 p45 S82 and keep the contrast: here teacher verdict labels, there teacher token probabilities without verdict labels. Replace the retired heading, not only the page. |
| English `:403` (S63a p19); Korean `:649` (S63a p19) and `:2057` (appended S62b, displayed backup p19); `courses/trustworthy-ai/backup-lec14-agentic-threats-note.html:427` (S62b p19) | Do **not** redirect the old "fine-tuning as a service / removed safety" claim. Replace the whole reference with "L10 p15 (S30), 'Do not compare different privileges', supplies an access-level contrast only; the local note supplies its own training explanation and study evidence." Keep the local Betley (S63a) and Cloud (S62b) citations. L10 main l.456 / note l.182. |
| English `:910` (S36a p42), `:960` (S37a p45); Korean `:1322` (S36a p42), `:1390` (S37a p45) | "L10 pp44–47 (S80, S82, S84, S85): after-response self-assessment, teacher-relative agreement, monitoring versus blocking, and shared blind spots." Keep the separate-model contrast; leave L07/L13 references to their own deltas. L10 main l.1065–1110 / note l.473–507. |
| Korean `:2031` (appended S62a, displayed backup p18); `courses/trustworthy-ai/backup-lec14-agentic-threats-note.html:404` (S62a p18) | "L10 p22 (S47), 'Context examples can teach a pattern': examples steer an answer without changing model weights." L10 main l.616 / note l.250. |

`courses/trustworthy-ai/backup-lec14-agentic-threats-note.html` is the active swap-in companion in the course folder. It is not the immutable `backup/2026-12-27-trustworthy-ai/` archive; work-r1's `backup/…/` shorthand for it was wrong. Swap-in labels are backup p18/p19 (S62a/S62b), not main 77/78. `lec14-agentic-threats-guide-ko.html:307` and Korean note l.1669 are broad range summaries and need no L10 change.

### No-change dispositions

- `talks/261202YonseifutureAI/261202YonseifutureAI-note.html:402,530` and `-ko-note.html:403,531` cite old L10 pages against the fixed baseline `467cf0630d25ec9929c9e1e87cea901224637487` (E01). They stay unchanged, with no current-course pointer added; this withdraws work-r1's p7–8/p27–33 replacement.
- `talks/krafton270108/OUTLINE.md:22` is a file-level pointer and stays valid.
- `backup/2026-12-27-trustworthy-ai/` is immutable.

## Questions for slides-review

None.
