# work-r2 — 2026-12-27-trustworthy-ai-lec07-alignment-failures

## Branch and commits

- Branch `2026-12-27-trustworthy-ai-lec07-alignment-failures`, continued from work-r1 head `6756176` and records `f199e39` (review-r1, plan-v2, living files). No reset.
- Content: `5678856` (F01–F13; main, note, tech, `figs/refresh-lec07/sources.md`) and `732c760` (alias anchor, below). This report is the head commit named in the pointer.
- Review diff: `git diff 6756176 732c760 -- courses/`.

## Finding dispositions (review-r1 F01–F14)

Line numbers are for the committed files at `732c760`.


- **F01 (fixed).**
  - Main S63:1298 now reads "Simplified unadjusted measure: acknowledged switches ÷ all switches to the hint."
  - Main S65:1311 key now reads "Bar = authors' average faithfulness score: conditional hint disclosure, with a noise adjustment". Crops, the 5/25/15/39 values and the model order are unchanged.
  - Tech S08:161 defines K as "$ acknowledges using the hint", and the muted line adds "merely naming option h is not acknowledgement".
  - Tech S09:170 opens with "Simplified unadjusted measure: …", and S09:176 reads "The 40% is invented. The paper's 39% is an adjusted average, not this simplified ratio." The 4/10 example and the undefined case are kept, with no derivation.
  - Note S59 and S60 now say that answers can switch by chance, that a real test accounts for random switches across many items, and that one switch or pair is not an individually proven causal mechanism. Note S59 details cite the adjustment (§2.1, PDF p. 4; E12).
  - Note S63 Message says "simplified unadjusted". In the S63 details, the "random-flip normalization … retired per E07" sentence is replaced: the paper adjusts for random answer changes, the authors say this has little effect, and the adjustment is not taught here.
  - Note S65 Message, Explanation and details now call the values the authors' adjusted faithfulness scores, not a raw count. The crop note records that the original percentage y ticks are excluded.
  - The ledger has the corrected wording (see section 5).
- **F02 (fixed).**
  - Main S21:483 reads "In this audit, the higher closure score did not mean more verified resolutions."
  - The SVG label at 465 now reads "measured outside / the reward loop" (two lines at 25), and the loop caption reads "REWARD LOOP". The counts, topology and title are unchanged.
  - Note S21 Message matches the slide. The Explanation says the audit checks resolution rather than the rewarded closure field, and that it can have blind spots. It also separates Gao's observed trajectory from this fictional single evaluation.
- **F03 (fixed). [judgment]**
  - Main S40:905 adds "**Alignment-faking hypothesis:** comply during training to avoid having refusal behavior changed." It sits before the existing "difference alone does not establish … motive" line.
  - Main S41:911 intro reads "Claude 3 Opus, 2024: **told**, in the prompt, how it will be trained."
  - The story box (916–920) reads "will be trained to / answer all requests | free tier: trained on / paid tier: not". The SAME REQUESTS box keeps "kinds the model was trained to refuse". Together they state the conflict, and the slide did not need a split.
  - The "Prompted condition: no weights change" line and the fictional-policy line are kept.
  - Note S40 adds the hypothesis to the Message and the Explanation. Note S41 Message now says the model "will be trained to answer all requests, including the kinds it was previously trained to refuse".
- **F04 (fixed).** Main S68:1349 reads "No flag does **not** rule out the behavior." Note S68 Message reads "…a missing flag does not establish absence; outcome checks are still needed." The false-negative explanation and tech S11 are unchanged.
- **F05 (fixed).** Main S39:864 reads "Possible under stated conditions does not establish how common it is in deployment."
- **F06 (fixed).** Tech S05:145 reads "Finite KL requires $\pi_{\rm ref}(y\mid x)>0$ wherever $\pi(y\mid x)>0$; we also assume the sum is finite". Tech S05:146 reads "Larger $\beta$ penalizes divergence from $\pi_{\rm ref}$ more strongly; KL is not a symmetric distance". The objective, the reference model and the omitted pretraining-mix notice are kept.
- **F07 (fixed).** All five rows use the reviewer's exact text: the header provenance sentence (the audience text is kept), S05, S15a (in the Limit detail), S24 Message, and S25 Message plus Explanation.
- **F08 (fixed). [judgment]**
  - The scoped reductions are gone: `.m7a-scope` is deleted, and the key `p`/label rules (45–48, 63–66) no longer set font-size or line-height.
  - Every key row is now one body paragraph with an inline bold label (`<p><b class="m7a-lbl">Label</b> text</p>`), so each label and its text form one row at 24.8px.
  - Duplicate label/body pairs are shortened: S15a–c have 4 rows each, S17b 5, S43 4 and S48 4.
  - The S01 scope line is a normal `<p class="muted">`.
  - S44 is split (see F11).
  - Rendered bottoms vs cite tops: S15a–c 600/635, S17b 610/635, and S43, S44a, S44b, S48 622/654.
- **F09 (fixed).**
  - Main: no 1.35/1.36 line-height remains.
  - Tech: removed `.m7a-defs li { margin-bottom: 6px }` and `.m7d-tbl th,td { padding: 10px 26px }`, so the canonical list gap and table padding apply.
  - Tech S04, S05 and S11 still fit at normal rhythm (checker plus render).
- **F10 (fixed). [judgment]**
  - Main: in S04 S05 S06 S11 S13 S14 S16 S17a S21 S32 S57 S59 S60 S62 S68 S70 S71 S72, essential authored SVG text at 21–24 is raised to 25. Letter-spaced category captions (e.g. INTENDED GOAL, VERIFIED, OBSERVABLE OUTPUTS) and the S14 "PREFERRED" badge stay at annotation size (20/21), as the finding allows.
  - S21 was re-laid out (viewBox 330).
  - S70's "Unknown:" row is now one text with a tspan; this also fixes a missing space.
  - Tech S02/S03: texts raised to 25, r_w/r_l to 28, subscripts 21. The tech S03 "reward model" label no longer sits in the 30px gap between rows; it moved under the score column as "reward model scores" (viewBox 270→305).
  - Every changed page was read at -r 60. No overlap or clipping remains (an automatic bbox check flags the S05 rotated axis label, a false positive; the render is clean).
- **F11 (fixed by split). [judgment]** S44 is retired and becomes S44a (p31) plus S44b (p32), both showing the unmodified Fig. 2(c) crop.
  - **S44a** "Actual training is a different intervention", key rows:
    - Intervention: real RL rewards answering every request; weights change.
    - x: RL step 0 to 150, training context; right bar: unmonitored, after RL.
    - **Total stack = 1** (100% of responses): read band areas, not line heights.
    - Swatches: refusal, compliance, and hatch = compliance with flagged alignment-faking reasoning.
  - **S44b** "Faking reasoning grew; refusals still fell", key rows: During RL, After RL unmonitored, and a warning row "Reading: more flagged faking reasoning did not preserve unmonitored refusals".
  - The "as before" and "colours as in Fig. 2(a)" dependencies are gone, and no ticks are painted on.
  - Note: two articles with matching h2s, 1 + 1 min. S44a covers the area-reading rule, stack = 1 and the colours, with PPO (expanded) and §5.1 in the details. S44b covers the result and the authors' hypothesis, labelled as a hypothesis.
  - The ledger row is updated.
- **F12 (fixed).** Main S01 (98–99) and tech S01 (49–50): no `.spacer-lg` and no inline 1.8rem. The scope or subtitle is a muted `<p>`, and the author line is a plain `<p>`, so the speaker and date are kept.
- **F13 (fixed).** Main S15c:350 key reads "**Update** Reinforcement learning (RL) updates the policy to raise the learned score."
  - Note S15c Message: "Finally, reinforcement learning (RL) updates the policy to raise the learned score, …"
  - The Explanation no longer carries "with PPO". It notes that the box label in the crop names the training algorithm.
  - The details read "PPO in the crop is proximal policy optimization, the reinforcement-learning algorithm used here."
  - The img alt still mentions PPO because it describes the source figure's box label.

- **F14 (fixed in this report).** Complete parent handoff below: first block is S01 through S21; all anchors regenerated from the final HTML; full root/leaf/section/tech-index text with actual counts; the reviewer's exact historical-handout wording and backup wording. Because F11 split S44, the Study 1 pointer reads S41/S43/S44a/S44b/S45 (reviewer's text had S44). The Study 1 handout notice (not editable under plan-v2) links to `note#S44`; commit `732c760` adds an empty `<span id="S44">` at the start of note S44a (note line 371) so that link still resolves, with no handout edit.
- **Optional, taken:** note S55 now reads "not directly rewarded by this coding-training objective".

## Old→new mapping (main/note)

49 frames (was 48). S44 is split into S44a/S44b (the 2.0 min becomes 1.0 + 1.0). The only retired ID is S44.

### Main/note (49 frames, 49 articles)

| ID | old p | new p | min | main line | note line | heading |
|---|---|---|---|---|---|---|
| S01 | 1 | 1 | 0.5 | 92 | 35 | Alignment Failures |
| S03 | 2 | 2 | 2.5 | 104 | 45 | A better score, worse service |
| S04 | 3 | 3 | 1.5 | 131 | 57 | Alignment needs an intended goal |
| S05 | 4 | 4 | 1 | 161 | 68 | Capability does not choose goals |
| S06 | 5 | 5 | 1.5 | 190 | 79 | Wrong facts or wrong objective? |
| S11 | 6 | 6 | 2.5 | 218 | 90 | The audit reverses the ranking |
| S13 | 7 | 7 | 1 | 250 | 101 | Three places to inspect |
| S14 | 8 | 8 | 1.5 | 283 | 111 | Feedback stands in for intent |
| S15a | 9 | 9 | 1.5 | 311 | 124 | First, demonstrate wanted behavior |
| S15b | 10 | 10 | 1.5 | 327 | 135 | Then, learn comparison scores |
| S15c | 11 | 11 | 1.5 | 343 | 146 | Finally, optimize the learned score |
| S16 | 12 | 12 | 1.5 | 359 | 156 | Each arrow can lose meaning |
| S17a | 13 | 13 | 1.5 | 404 | 166 | Test a proxy against another judge |
| S17b | 14 | 14 | 2.5 | 444 | 177 | Proxy reward rises while gold falls |
| S21 | 15 | 15 | 1.5 | 461 | 189 | A target can distort a measure |
| S23 | 16 | 16 | 1.5 | 493 | 200 | Agreement is not always help |
| S24 | 17 | 17 | 1.5 | 521 | 211 | Change the opinion, hold facts |
| S25 | 18 | 18 | 1.5 | 548 | 222 | Feedback can reward the wrong trait |
| S26 | 19 | 19 | 2.5 | 582 | 233 | A GPT-4o update was rolled back |
| S27 | 20 | 20 | 1.5 | 608 | 244 | Positive signals missed a regression |
| S29 | 21 | 21 | 1.5 | 637 | 255 | The specification leaves gaps |
| S30 | 22 | 22 | 1.5 | 661 | 265 | Counted is not completed |
| S31 | 23 | 23 | 1.5 | 703 | 275 | Reward hacking exploits the score |
| S32 | 24 | 24 | 2.5 | 733 | 287 | Choose an independent check |
| S33 | 25 | 25 | 2.5 | 769 | 299 | Check what the audit misses |
| S37 | 26 | 26 | 1.5 | 798 | 309 | A patch is not a guarantee |
| S39 | 27 | 27 | 1.5 | 832 | 320 | Controlled studies answer narrower questions |
| S40 | 28 | 28 | 1.5 | 869 | 332 | Conditional compliance needs careful interpretation |
| S41 | 29 | 29 | 2 | 911 | 345 | The study supplies training information |
| S43 | 30 | 30 | 2 | 945 | 358 | Stated training context changed compliance |
| S44a | new | 31 | 1 | 961 | 371 | Actual training is a different intervention |
| S44b | new | 32 | 1 | 977 | 383 | Faking reasoning grew; refusals still fell |
| S45 | 32 | 33 | 1.5 | 992 | 395 | The study does not measure prevalence |
| S46 | 33 | 34 | 2 | 1022 | 407 | A second study changes training incentives |
| S48 | 34 | 35 | 2 | 1054 | 420 | Broader failures rose after hacking began |
| S49 | 35 | 36 | 2 | 1070 | 432 | The grader defines the measured failure |
| S53 | 36 | 37 | 2 | 1105 | 444 | Chat recovery did not cover every setting |
| S55 | 37 | 38 | 1.5 | 1131 | 456 | Learning can transfer beyond the task |
| S57 | 38 | 39 | 1.5 | 1155 | 469 | A plausible explanation may omit causes |
| S59 | 39 | 40 | 1.5 | 1188 | 478 | Change the evidence, compare the answer |
| S60 | 40 | 41 | 2 | 1218 | 487 | One paired example reveals an omission |
| S62 | 41 | 42 | 1.5 | 1252 | 496 | No change does not prove independence |
| S63 | 42 | 43 | 1.5 | 1281 | 505 | Measure disclosure among changed answers |
| S65 | 43 | 44 | 2 | 1304 | 514 | Hint use was often not disclosed |
| S68 | 44 | 45 | 1.5 | 1320 | 523 | Monitoring helps without certifying intent |
| S70 | 45 | 46 | 1.5 | 1354 | 532 | Return to the service decision |
| S71 | 46 | 47 | 1.5 | 1384 | 541 | Require evidence beyond the rewarded score |
| S72 | 47 | 48 | 2 | 1406 | 550 | Choose the supported, limited next step |
| S74 | 48 | 49 | 0.5 | 1435 | 559 | Reward is a proxy, not the goal |

Minutes sum: 80.0

Main retired (1): S44 (old p31)

### Block totals (unchanged)

| Block | Old pages | New pages | Minutes |
|---|---|---|---|
| Motivation and feedback | 1–15 | 1–15 | 23.5 |
| Sycophancy and score gaming | 16–26 | 16–26 | 19.5 |
| Controlled studies | 27–37 | 27–38 | 20.0 |
| Explanation evidence and decision | 38–47 | 39–48 | 16.5 |
| Closing | 48 | 49 | 0.5 |
| **Total** | 1–48 | 1–49 | **80.0** |

I updated the note pacing table to match, and the main `.slide-num` now reads `1 / 49`. No note→main or note→tech pointer referred to S44, and the tech frame IDs are unchanged.

## Tech

The 9 frames have the same IDs and pages (table above), and the counter stays at 9. Content changes are in S01, S02, S03, S05, S08 and S09, plus the CSS for F09. Lines: S05 138, S08 153, S09 167, S11 181.

## Section opening anchors

| Block | First ID | Title | Main line | Note line | Pages | Minutes |
|---|---|---|---|---|---|---|
| Motivation and feedback | S01 | Alignment Failures | 92 | 35 | 1–15 | 23.5 |
| Sycophancy and score gaming | S23 | Agreement is not always help | 493 | 200 | 16–26 | 19.5 |
| Controlled studies | S39 | Controlled studies answer narrower questions | 832 | 320 | 27–38 | 20.0 |
| Explanation evidence and decision | S57 | A plausible explanation may omit causes | 1155 | 469 | 39–48 | 16.5 |
| Closing | S74 | Reward is a proxy, not the goal | 1435 | 559 | 49 | 0.5 |


## Asset/ledger changes

No raster changed and no crop was repainted. I changed only the wording of `figs/refresh-lec07/sources.md`:
- **greenblatt-fig2c row.** "the panel has no y tick labels of its own, so the slide key states its scale directly (total stack = 1, i.e. 100% of responses) and its colour encoding; no ticks are painted onto the crop". The consumer is now "S44a, S44b".
- **Chen crop note.** "This Average-group crop excludes the original y-axis tick labels (the full figure has percentage ticks)". The y meaning is now the authors' average faithfulness score: conditional hint disclosure among eligible switches, with a noise adjustment (E12 §2.1).
- **sources.md sha256:** `28d61dd079216c3ab780ef515566c82db5f4514c903d008157ae150d77e03be3`. The fixture checker passes (below).

## Not changed, and items for the reviewer

- **Annotation-size captions kept:** the letter-spaced caps category captions (e.g. INTENDED GOAL, VERIFIED, OBSERVABLE OUTPUTS) and the S14 "PREFERRED" badge stay at 20/21 as F10 allows for category captions. Tell me if you want them at 25.
- **S15c img alt** keeps "PPO" because it describes the source box label; the visible key and the note Message no longer use it.
- **Unsourced/second-hand:** the note S63 sentence that the authors report the noise adjustment has little effect rests on E12 (§2.1, PDF p. 4) as written in evidence.md; not re-read from the PDF by me.
- `.ta-algo ol li { line-height: 1.45 }` in tech CSS is baseline, unused by any lec07tech frame (0 matches); left alone.

## Checks (run by me on `732c760`)

```
lint-deck.py main / note / tech → ok / ok / ok
check.py  → main==note True 49 49 / minutes 80.0 / dup ids []
check-fixtures.py (figs/refresh-lec07) → 34/34 checks passed
note-narrow.sh 430 → W=430 docScrollW=1185 (n=0 unclipped overflows)
re-grep main+tech: no spacer-lg, no 1.8rem; no prose line-height < 1.5 in use
```
Render: main 49 pages and tech 9 pages at -r 60. I read the changed frames and neighbours (main p1, 15, 28–32, 44; all tech pages) ; the revision pass also read main p1, 3–16, 24, 27–35, 39–48. No overflow, overlap or clipping; no type shrunk. The S44a/S44b crops are unmodified.

## Parent shared-surface handoff (F14; proposal only, children do not edit OUTLINEs)

**Final counts:** 49 main / 49 note / 9 tech, 80.0 min. Main `1 / 49`; tech `1 / 9`.

**Leaf section rows (opening-slide/article lines, not comments):**

| Section | Pages | IDs | Main line | Note line | Min |
|---|---|---|---|---|---|
| Motivation and feedback | 1–15 | S01 through S21 | 92 | 35 | 23.5 |
| Sycophancy and score gaming | 16–26 | S23 through S37 | 493 | 200 | 19.5 |
| Controlled studies | 27–38 | S39 through S55 | 832 | 320 | 20.0 |
| Explanation evidence and decision | 39–48 | S57 through S72 | 1155 | 469 | 16.5 |
| Closing | 49 | S74 | 1435 | 559 | 0.5 |

**Root course entry replacement** (`OUTLINE.md`, root):
`courses/trustworthy-ai/` — Trustworthy AI course for graduate working students with mixed backgrounds, including nontechnical students; 14 topics in the existing order. Concept-first engineering: failure mechanism, scoped evidence and defensible decisions. Lecture 01 is 35 minutes; revised remaining lectures are 80 minutes, with optional technical companions and layered paired notes. Alignment failures now centers on proxy reward, a dated GPT-4o sycophancy regression, conditional alignment-faking/reward-hacking experiments and explanation-faithfulness limits. Course sources, paired notes, supplements and historical optional material are mapped in `courses/trustworthy-ai/OUTLINE.md`. Immutable pre-refresh course materials remain in `backup/2026-12-27-trustworthy-ai/`; historical Korean alignment handouts have a separate additive archive. Do not claim unreviewed siblings or the final course already passed visual audit.

**Leaf lecture-index row replacement** (`courses/trustworthy-ai/OUTLINE.md`, current line 46):
`7 | courses/trustworthy-ai/lec07-alignment-failures.html | Alignment failures: reward proxies, sycophancy, controlled generalization and explanation limits | Revised 2026-12-27; 49 main / 49 paired-note / 9 optional-tech, 80 min. Motivation → feedback → deployment regression → controlled studies → evidence-based service decision. Historical Korean handouts are optional pre-refresh context, not active page references.`

**Leaf complete section replacement text** (`courses/trustworthy-ai/OUTLINE.md`):
```
## courses/trustworthy-ai/lec07-alignment-failures.html
Audience: mixed-background graduate working students. Mode: concept-first. Duration 80 minutes. Argument: optimizing a score or producing a reassuring explanation is not the same as meeting the intended objective. A fictional service-desk audit provides the worked case; no activity, live experiment or exploit payload.
| Section | Location (main / note) | IDs | Min |
| Motivation and feedback | pp1–15, main :92 / note :35 | S01 through S21 | 23.5 |
| Sycophancy and score gaming | pp16–26, main :493 / note :200 | S23 through S37 | 19.5 |
| Controlled studies | pp27–38, main :832 / note :320 | S39 through S55 | 20.0 |
| Explanation evidence and decision | pp39–48, main :1155 / note :469 | S57 through S72 | 16.5 |
| Closing | p49, main :1435 / note :559 | S74 | 0.5 |
Total 80.0 minutes.
Sources: Ouyang et al. 2022 Fig. 2 stages; Gao et al. 2022 Fig. 1(a), synthetic gold/proxy comparison; OpenAI 2 May 2025 postmortem of April update; Greenblatt et al. 2024v2 Fig. 2(a),(c), fictional training-information setup; MacDiarmid et al. 2025v1 Fig. 1 left, controlled coding-RL experiment; Chen et al. 2025v1 Fig. 1 Average group, conditional hint disclosure. Full URLs, scope, crop provenance and limits in paired notes and figs/refresh-lec07/sources.md.
Notes: courses/trustworthy-ai/lec07-alignment-failures-note.html, one ordered article per active ID (49), actual matching headings; Message, Explanation, Details and primary links. No orphan baseline article or hidden absolute claim. Retired S44 resolves via an alias anchor on S44a.
Technical companion: courses/trustworthy-ai/lec07tech.html, optional 9 frames (S01–S05, S08, S09, S11, S12; retired S06, S07, S10); preference-pair probability, simplified reward-minus-drift objective, conditional hint metric and monitor confusion counts. DPO optimization, fitted scaling laws and random-flip correction retired from active supplement.
Historical handouts: courses/trustworthy-ai/lec07-backup-korean-note-for-study1.html and courses/trustworthy-ai/lec07-backup-korean-note-for-study2.html retain their October 2026 body and old page references behind an explicit historical notice. Original byte-identical handouts live in backup/2026-12-27-trustworthy-ai-handouts/.
```

**Leaf tech-index replacement:** `courses/trustworthy-ai/lec07tech.html | Alignment failures | Optional probability and measurement details: pairwise preference probability; simplified reward–KL tradeoff; eligible-switch disclosure rate; illustrative monitor recall/precision | 9 frames (S01–S05, S08, S09, S11, S12); original 12-frame dispositions recorded; no core lecture time.`

**Handout discovery entries** (replacing `courses/trustworthy-ai/OUTLINE.md` current lines 106/107):
- Study 1: "Historical optional October 2026 Korean handout; body page references are pre-refresh. Current Study 1 explanation: note S41/S43/S44a/S44b/S45."
- Study 2: "Historical optional October 2026 Korean handout; body page references are pre-refresh. Current Study 2 explanation: note S46/S48/S49/S53/S55."

**External references (not edited; parent resolves by topic at integration):**

| file:line (at f781750) | old pointer | proposed |
|---|---|---|
| courses/trustworthy-ai/lec14-agentic-threats-note.html:71 | lec07 p4–5 (alignment vs capability) | S04–S05 (p3–4; main :131, :161) |
| courses/trustworthy-ai/lec14-agentic-threats-note.html:405 | p46–55 (S46–S55, lines 569–679) | S46, S48, S49, S53, S55 (p34–38; main :1022–:1153) |
| courses/trustworthy-ai/lec14-agentic-threats-note.html:910 | p4–5; p68 and p71–72 | S04–S05 (p3–4); S68 (p45) and S71–S72 (p47–48) |
| courses/trustworthy-ai/lec14-agentic-threats-note-ko.html:270 | 4–5쪽 | S04–S05 (3–4쪽) |
| courses/trustworthy-ai/lec14-agentic-threats-note-ko.html:651 | 46–55쪽 (S46–S55, 569–679행) | S46·S48·S49·S53·S55 (34–38쪽) |
| courses/trustworthy-ai/lec14-agentic-threats-note-ko.html:1322 | 4–5쪽; 68쪽, 71–72쪽 | S04–S05 (3–4쪽); S68 (45쪽), S71–S72 (47–48쪽) |
| courses/trustworthy-ai/lec14-agentic-threats-note-ko.html:1912 | 5쪽 (S05 "Capable Is Not Aligned") | S05 (4쪽, "Capability does not choose goals") |
| courses/trustworthy-ai/backup-lec14-agentic-threats-note.html:272 | old lec07 page/title | Leave historical backup unchanged; current semantic pointer is recorded here for parent coordination. |
| backup/2026-12-27-trustworthy-ai/lec14-agentic-threats-note.html:71/405/910 | dated snapshot | Leave historical backup unchanged; current semantic pointer is recorded here for parent coordination. |
| courses/trustworthy-ai/OUTLINE.md:46 | 75 sl, 90 min, tech 12 sl, handouts "slides 40–45 / 46–55" | leaf row above |
| courses/trustworthy-ai/OUTLINE.md:62 | history "lec07 S70 One Shape, Four Faces" | leave (history) |
| courses/trustworthy-ai/OUTLINE.md:81 | tech description (12 sl, DPO, Gao fits, random-flip, Baker Table 1) | tech-index text above |
| courses/trustworthy-ai/OUTLINE.md:106 / :107 | handouts for "slides 40–45" / "46–55" | handout discovery entries above |
| courses/trustworthy-ai/OUTLINE.md:161 | lec01 GPT-4o rollback timeline | no pointer change; content overlap with lec07 S26 (note only) |

L14 is being refreshed in its own child job; its final line numbers will differ, so the parent should match these by topic (semantic ledger): reward pipeline → S15a–c; overoptimization → S17a–b; sycophancy incident → S26–S27; alignment-faking setup/result/limits → S41/S43/S44a/S44b/S45; reward-hacking study → S46/S48/S49/S53/S55; faithfulness → S63/S65/S68.

## Plan issues

None blocking. The F11 split changes the reviewer's literal Study 1 pointer text (S44 → S44a/S44b); see F14.
