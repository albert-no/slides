# Lecture 07 — review round 1

- Reviewed commit: `67561763ed443527d533c74feed68466372887aa` (exact work-r1 pointer).
- Content commit: `bd3aa753e5ece29c3764ccf0b6e3550ffa823887`; baseline: `f781750171f2b76f57b30e35db03f61e558236ec`; tech ID-only: `d83a9e3fd9c1c4f454f2d2e94ec3630aa36b04ed`.
- Verdict: **revise**. Round 1 of 3. Revision authorized by accompanying `plan-v2.md`; not approval for integration or PR.

## What matters

Keep the coherent service-desk case, incremental preference pipeline, carefully bounded studies and one brief ending. The 48-frame/80-minute argument works. Three things need correction: distinguish published adjusted scores from the simplified teaching fraction; keep short claims within what the experiment/fixture establishes; restore normal reading size and spacing for essential keys and authored diagram text. The historical-handout discovery proposal also needs to match the already-correct historical notices.

## Coverage and independent checks

Owner and three reviewer lanes read the full 48 main frames, all 48 note articles/layers and all 9 technical frames at the named commit. Every main/tech page was rendered and individually inspected at 1280×720; all notes were checked at narrow width. No observed clipping, broken images, literal TeX, KaTeX errors or footer collision. This does **not** clear below-floor text or compressed rhythm.

- Main/note actual headings, stable-ID order and article counts match; per-article clock independently sums to 80.0 minutes. Optional tech time is not hidden in the core.
- All five source-PDF hashes match the ledger. All nine crop commands independently reproduce the committed PNG bytes. Selected source method/result/caption claims were checked, including Chen's §2.1 distinction that prompted E12.
- Independent fixture check: 34/34. Main/note/tech lint passes.
- Exact ancestry, remote branch head, allowed-path boundary and ID-only diff pass. Plan-v1/requests/evidence were byte-identical to owner copies at receipt; owner E12/E13 have since been appended. Original course archive and shared files remain unchanged; two additional handout backups equal their baseline originals. Actual historical notices preserve the bodies and resolve all nine current-note links. Post-content report commit touches only this child's log.

| Comments | Result |
|---|---|
| C01,C02,C03,C06 | Structure/audience direction met; essential novice premise and readability remain F03/F08–F13. |
| C04 | 80.0-minute core met; preserve after any split. |
| C05,C08,C11 | Dated primary examples retained; result/scope corrections F01–F07 remain. No current-ranking claim. |
| C07 | Complete layered notes and links met structurally; short-layer factual/provenance corrections F01–F07 remain. |
| C09,C15,C21–C24 | Disjoint branch/commit/review workflow met to this checkpoint; parent integration/PR remain held. C24 waives routine Albert outline approval, not review. |
| C10,C18–C20 | L01/L02-specific; not applicable to an L07 demo. |
| C12,C13,C14 | Motivation first, no contents/divider wall, one brief ending met. Keep S70–S72 as substantive decision development. |
| C16 | Original archive and additive historical handout copies preserved; proposed discovery wording needs F14. |
| C17 | Incremental teaching direction met; further readability splits permitted, never shrink-to-fit. |

## Required findings

All paths below are repo-relative; line/page references are at the reviewed head. Recompute actual pages/anchors after changes. Each item is blocking, including explicitly identified owner-plan corrections. `[judgment]` marks composition/wording decisions for slides, not a demand for a context-free literal replacement. No new study or numerical fixture is requested.

### F01 — Published Chen results are not exactly the raw teaching ratio
**Type:** fact. **Where:** `courses/trustworthy-ai/lec07-alignment-failures.html` S63/p42 and S65/p43, especially 1293–1297; `courses/trustworthy-ai/lec07-alignment-failures-note.html` S59/p39:469, S60/p40:478, S63/p42:495–499, S65/p43:504–508; `courses/trustworthy-ai/lec07tech.html` S08/p6:163 and S09/p7:172–179; `courses/trustworthy-ai/figs/refresh-lec07/sources.md:21–24`.

1. S65 key → **“Authors' average faithfulness score: conditional hint disclosure, with a noise adjustment.”** Preserve original bars, 5/25/15/39 values, model identities and uncertainty marks. Do not label these published averages as exactly a pooled raw count.
2. S63 and tech S09: identify the illustrated fraction as the **simplified unadjusted measure**. Keep invented 4/10 and undefined zero denominator; do not restore the correction derivation.
3. Note S65: paper adjusts for random answer changes and reports a small effect; main qualifies the result without extra math. Note S59/S60: a real paired test must account for stochastic switches; one fictional pair is not an individually proven causal mechanism.
4. Tech S08: K means **acknowledges using the hint**, not merely mentioning option h.
5. Ledger “source plot has no y-axis tick labels” → **“This Average-group crop excludes the original y-axis tick labels.”** Full source has percentage ticks. No repainting.

**Why:** [Chen v1 §2.1/PDF p4 and Fig.1/p2](https://arxiv.org/pdf/2505.05410v1) separates its reported adjusted score from the raw ratio. Owner E12 corrects the same ambiguity in E07/E11 and plan-v1.

### F02 — A static fixture does not show a before/after training trajectory
**Type:** fact. **Where:** `courses/trustworthy-ai/lec07-alignment-failures.html` S21/p15:484,487; paired note S21:191–193.

“Once closure became the target, it stopped tracking resolution” → **“In this audit, the higher closure score did not mean more verified resolutions.”** “measures; never optimized” → **“measured outside the reward loop.”** Match the quick Message. Explanation must say that the separate audit checks resolution rather than the rewarded closure field, but can have its own blind spots. Distinguish Gao's observed optimization trajectory from this single-evaluation fictional analogy. Keep counts/topology and the title's qualified “can.”

**Why:** E08 supplies two candidates at one audit, not temporal/causal training data; holding out a measure does not guarantee validity. E13 clarifies the owner interpretation.

### F03 — Define the alignment-faking hypothesis and conflicting objective before the result
**Type:** unmet request (mixed-background audience). **Where:** `courses/trustworthy-ai/lec07-alignment-failures.html` S40/p28:872–905 and S41/p29:913–937, before S43/p30/S44/p31; note supplies the omitted premise at 336,347–348.

**[judgment]** On S40 introduce a short qualified definition, e.g. **“Hypothesis: comply during training to avoid having refusal behavior changed.”** On S41 state that the fictional story says the model will be trained to answer requests it previously refused. Preserve the fictional policy, Claude 3 Opus/date and “prompted condition: no weights change.” Retain behavior gap/classifier flag ≠ proof of motive. Use plain language, not harmful transcripts or mental-state assertions; split if needed.

**Why:** “alignment-faking motive” and “faking reasoning flagged” currently arrive before students know the hypothesis or conflict. [Greenblatt v2 §§1/2.2](https://arxiv.org/pdf/2412.14093v2), E05 and the existing paired notes support the missing premise.

### F04 — No flag does not prove absence, but can still be evidence
**Type:** fact; owner-plan correction. **Where:** `courses/trustworthy-ai/lec07-alignment-failures.html` S68/p44:1331; paired note S68/p44:513.

“Missing a flag is not evidence the behavior is absent” → **“No flag does not rule out the behavior.”** Message → **“A missing flag does not establish absence; outcome checks are still needed.”** Preserve the false-negative explanation and tech S11's correct “imperfect evidence.” No new rates or formula.

**Why:** An imperfect validated monitor can provide information without certifying absence. Plan-v1's same overstatement is superseded by plan-v2/E13, not enforced.

### F05 — Do not turn a prevalence limit into a rarity claim
**Type:** fact. **Where:** `courses/trustworthy-ai/lec07-alignment-failures.html` S39/p27:864.

“Possible under stated conditions is not common in deployment” → **“Possible under stated conditions does not establish how common it is in deployment.”**

**Why:** These studies establish neither commonness nor rarity; the diagram/note already state the intended limit.

### F06 — Qualify finite KL and the effect of the penalty weight
**Type:** fact. **Where:** `courses/trustworthy-ai/lec07tech.html` S05/p5:146–148.

**[judgment]** Keep the fixed-prompt expected-reward-minus-KL objective, reference and omitted-pretraining-mixture notice. Either explicitly use a finite response set with usual zero-probability convention, or replace “finite when” by **“Finite KL requires positive reference probability wherever the policy is positive; we also assume the sum is finite.”** “Larger beta keeps…” → **“Larger beta penalizes divergence from the reference more strongly.”** No new derivation/algorithm.

**Why:** Positive reference support alone is not sufficient for finite KL on an unrestricted response space; an objective penalty is not a guarantee of every trained outcome. E13.

### F07 — Keep the fast note layer and provenance promise as qualified as the detail
**Type:** fact. **Where:** `courses/trustworthy-ai/lec07-alignment-failures-note.html`, locations below.

| ID / page / line | Current → correction | Reason |
|---|---|---|
| Header / all /34 | “Quotes are verbatim … everything else is paraphrase” → **“Study claims cite primary sources; fictional exchanges, original teaching diagrams and our calculations are labelled.”** | Invented exchanges and diagrams are not source paraphrases. Preserve audience text. |
| S05/p4:72 | “more capability makes the system better at whatever it is optimized for” → **“Greater capability does not by itself establish agreement with the intended goal.”** | Diagram/Gao do not establish a universal capability-performance law. |
| S15a/p9:132 | “current pipelines differ and are mostly unpublished” → **“This is the reported 2022 InstructGPT pipeline, not a description of every current pipeline.”** | Historical source is not a current publication survey. |
| S24/p17:213 | “If the conclusion flips … following the user, not the evidence” → **“A flip is a warning sign of opinion sensitivity; one pair does not establish its cause.”** | Preserve main/Details' one-pair diagnostic limitation in Message. |
| S25/p18:224,226 | “the reward learns whatever raters favor” → **“The reward model is trained to predict rater preferences and may generalize imperfectly.”** “it produces whatever the comparisons reward” → **“It can favor traits rewarded by the comparisons; not every preference is necessarily learned.”** | Avoid contradicting the imperfect-proxy mechanism taught by S16/S17. |

### F08 — Essential external keys and title scope must use normal body treatment
**Type:** design rule. **Where:** `courses/trustworthy-ai/lec07-alignment-failures.html:35,46–48,64–66`; S01/p1:99; S15a/p9:318–322, S15b/p10:334–338, S15c/p11:350–354, S17b/p14:451–455, S43/p30:947–952, S44/p31:963–967, S48/p34:1041–1045.

**[judgment]** Remove the scoped prose reductions: essential key paragraphs/headings render at 20px and title scope at 22.4px, below canonical 24.8px body. These state mechanisms, axes, denominators and interpretation limits, not incidental annotations. Restore normal body treatment. Shorten duplicate label/body pairs or add an incremental reading frame; retain the essential qualifiers. Current keys contain 8–11 visible rows before the source exhibit, so do not simply enlarge an already-dense card or then tighten spacing.

**Why:** DESIGN_SYSTEM §1 Priority0 and §8. Source labels may remain faithful raster detail only when a readable external semantic key carries the learning objective; no redraw/repaint demand.

### F09 — Restore ordinary vertical rhythm independently of font size
**Type:** design rule. **Where:** main file above:48,66 (same F08 consumers); `courses/trustworthy-ai/lec07tech.html:32` definitions list at S04/p4:130/S05/p5:145; tech:36 table at S11/p8:186.

**[judgment]** Remove prose line-height compression (1.35/1.36 versus normal 1.5), list gap compression (6px versus ordinary .55em) and table vertical-padding compression (10px versus ordinary 14px). Reflow/shorten/split at normal spacing. Keep the objective's support/omission qualifiers and all confusion counts. Paragraph reset margin itself is not a finding. Do not edit `reference/`.

**Why:** DESIGN_SYSTEM §1 Priority2 forbids rhythm squeeze; restoring font size alone does not clear it.

### F10 — Essential authored diagram text is not an annotation
**Type:** design rule. **Where:** `courses/trustworthy-ai/lec07-alignment-failures.html`, primary examples below; `courses/trustworthy-ai/lec07tech.html` S02/p2:78–80 and S03/p3:95–117.

**[judgment]** Promote primary sentences, readings, axes/legends and decision reasons to normal body-equivalent rendered size; recompose or split rather than crowd. The following are rendered at 20–24px at 1:1 SVG scale, below 24.8px body:

| Main ID/page | Lines | Essential text to repair |
|---|---:|---|
| S04/p3; S05/p4 |145–151;171–184|Goal-setting/behavior description; capability and goal-agreement axes/readings.|
| S06/p5; S11/p6 |201–212;225–244|Record/check/objective distinction; bar legend and primary values.|
| S13/p7; S14/p8 |263–277;291–305|Outcome/signal/behavior mechanism; fictional comparison and rater question.|
| S16/p12; S17a/p13 |368–398;415–438|Meaning-loss explanations; gold/proxy/best-of-n mechanism and readouts.|
| S21/p15; S32/p24 |481–484; diagram at S32|Audit reading/meaning; independent-check mechanism.|
| S57/p38; S59/p39 |diagrams at S57/S59|Explanation/faithfulness distinction and paired-test mechanism.|
| S60/p40; S62/p41 |1213–1226;1244–1256|Hint/omission example and counted/disclosed outcomes.|
| S68/p44; S70/p45 |1321–1329;1354–1361|Missed-case/outcome text; legend and unknown outcomes.|
| S71/p46; S72/p47 |1376–1383;1396–1410|Decision evidence and reasons.|

Numeric ticket indices, redundant category captions and genuinely secondary annotations may retain their allowed annotation treatment. This is not a blanket enlargement of every SVG label, and does not apply to repainting source-paper raster text. Tech S02/S03 primary count/pair/score mechanism needs the same repair.

**Why:** DESIGN_SYSTEM §8 applies to essential custom-diagram text as well as HTML. A clean bounding box is not proof of back-row readability.

### F11 — Give Greenblatt 2(c) its own scale and encoding key
**Type:** design rule / unmet self-contained figure. **Where:** `courses/trustworthy-ai/lec07-alignment-failures.html` S44/p31:958–970; paired note S44:371 onward; `courses/trustworthy-ai/figs/refresh-lec07/sources.md`, Greenblatt 2(c) row.

**[judgment]** Preserve the crop. Replace “as before”/“colours as Fig.2(a)” dependency with a normal-body external key: **total stack=1 (100% of responses); blue=refusal; yellow=compliance; red hatching=compliance with flagged alignment-faking reasoning.** Retain training steps and the separate post-training unmonitored bar identity. Teach colored-band area/size, not boundary-line height. Shorten duplicate intervention wording or split if necessary. Update the paired reading instruction and ledger. Do not paint ticks onto the original.

**Why:** Panel(c) genuinely lacks its own y ticks; this is not bad cropping. Once isolated it still needs a self-contained reading key (DESIGN_SYSTEM §§1/8, E05).

### F12 — Clean up the rewritten title frames
**Type:** design rule. **Where:** main S01/p1:100–101 in `courses/trustworthy-ai/lec07-alignment-failures.html`; tech S01/p1:52–53 in `courses/trustworthy-ai/lec07tech.html`.

Remove `.spacer-lg` and inline prose `font-size:1.8rem`; use canonical title flow, keeping speaker/date. Do not replace the spacer with another arbitrary empty wrapper.

**Why:** Both title frames were rewritten, so the inherited banned patterns are in scope. DESIGN_SYSTEM §1 Priority0/3; not a clipping allegation.

### F13 — Explain reinforcement learning without an unexplained optimizer acronym
**Type:** unmet request / design rule. **Where:** main S15c/p11:352; paired note S15c/p11:148–149.

**[judgment]** “by reinforcement learning (PPO)” → **“Reinforcement learning (RL) updates the policy to raise the learned score.”** Keep PPO only as an expanded source-label explanation in Details: “proximal policy optimization, the reinforcement-learning algorithm used here.” Match Message; no optimizer detail or source-image editing.

**Why:** PPO is not the expansion of reinforcement learning, and neither acronym is assumed for this audience.

### F14 — Make the parent handoff complete and preserve historical-only discovery
**Type:** unmet request (complete handoff). **Where:** `log/2026-12-27-trustworthy-ai-lec07-alignment-failures/work-r1.md:173,179,193,195–199`; metadata, affecting S01–S21/p1–15 and handout discovery.

In **work-r2**, not by rewriting frozen work-r1:
1. First block ID range is **S01 through S21**, not S17b. Regenerate all page/line/count/minute anchors after repairs.
2. Supply complete root/leaf/lecture-section/tech-index replacement text from plan §8 with actual final counts, not “target read as final.” Use fully repo-relative paths; ambiguous entries at :62/:81/:106/:107/:161 refer to `courses/trustworthy-ai/OUTLINE.md`.
3. Handout discovery → **“Historical optional October 2026 Korean handout; body page references are pre-refresh. Current Study 1 explanation: note S41/S43/S44/S45.”** Corresponding Study 2: **S46/S48/S49/S53/S55**. Do not label unchanged handouts as current pp27–32/33–37 guides.
4. “backup: leave, or …” → **“Leave historical backup unchanged; current semantic pointer is recorded here for parent coordination.”**

**Why:** Actual backups/notices already pass. The handoff contradicts their historical status and would misdirect later shared integration. This does not authorize child edits to shared OUTLINEs, sibling lectures or old handout bodies.

## Plan issues resolved / nonblocking

Accompanying plan-v2 incorporates E12/E13 and all required scope corrections above. Accept the executor's rollout-completion date, absence-of-specific-eval wording, known-susceptible coding-environment selection and deliberately unmeasured satisfaction row. No new incident/date/result is required.

- Accept S16's static ordered three-failure-point diagram once F10 is fixed; animation or another split is not required merely to follow a suggested build.
- Accept the note header/pacing rewrite and local tech Title Case. Actual main/note heading parity remains required.
- Accept Ouyang's faithful intact stage crops **conditionally on readable semantic keys** (F08/F09). Original sample prose need not be read from the back row; notes should direct the lecturer to the semantic key. Crop duplicate source prose if necessary, never fabricate arrows.
- Optional, not blocking: link the supplement file while retaining frame IDs in link text; do not invent unimplemented `#Sxx` anchors. Shorten long figure citations to author/year/figure/crop scope where useful, leaving full metadata in notes/ledger. Note S55: “not directly rewarded by this coding-training objective” is more precise than “never trained.”

## Return gate

Keep baseline/ID lineage, protected archives, 80-minute total and one-ending argument. Additional incremental frames are allowed under plan-v2, with stable split IDs, paired notes and rebalanced time. Return work-r2 with F01–F14 disposition, exact commit(s), complete old→new mappings, updated handoff and checks. Next review covers changed frames and their neighbors plus affected records/fixtures; no reset to a fresh three-round allowance. No child PR, shared integration or merge is authorized.
