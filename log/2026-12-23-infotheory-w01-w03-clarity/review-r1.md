# Review r1 — W1–W3 clarity

- Reviewed commit: `b3309d0b021ab506ca04019064e7428cc3ffb5eb` (pushed; local/origin/GitHub REST matched).
- Baseline: `ff3811240862e7e55bfc891e2c5e21ab26ddf673`.
- Verdict: **revise**. Round **1 of 2**. Seven blocking findings below; no preference-only revision order.

## What matters
1. The expansion works: the Kraft allocation, arithmetic-decoder walkthrough and historical problem stages are substantially easier to follow. Keep these, the actual-token versus sampling distinction, and all proof/support/framing qualifications.
2. A few newly separated pages still bundle multiple reading tasks or exceed DS §1's explicit capacity limits. Finish the separation rather than shrinking type or tightening prose spacing.
3. Complete the novice-facing LLM introduction and correct one misleading price annotation. The numerical results and main mathematical arguments otherwise survive.

## Request coverage
| Request | Result at this commit |
|---|---|
| C24 — friendlier, more step-by-step slides | Substantially done:162→251 pages, all75 planned groups mapped. Not complete until F02/F03/F05–F07. |
| C25 — fuller application background, LLM after old L01 p24 | Correct anchor: S38–S40 immediately follow S24, now pp37–39; L03 predictor recall precedes the paper figure. F04/F05 remain. |
| C26 — avoid four-plus undifferentiated black prose lines | Semantic labels, staged stems and shorter proof steps are generally effective. No automatic failure based on line count alone; remaining capacity/spacing corrections are specified below. |
| C01–C22 — earlier syllabus, depth, theory/application pairs, problems, archive, timing and sequential review | Preserved within this folder. No new topic, research claim or cut to proof/work time. Later folders remain held. |
| C23 — commit/limit updates | Pushed handoff and its included commits reported to Albert. Individual package commit notifications arrived together only at the handoff: this is not the requested per-commit cadence. Send each future commit pointer when created, distinguishing local/pushed; do not send duplicate retrospective announcements. No actual quota event. |

## Findings and precise changes
All paths below are repo-relative; pages/lines refer to the reviewed commit. **[judgment]** means slides should make the content/design decision with context, not pass it to a context-free implementation worker. Paired notes must follow every changed/split slide. Plan-v2 gives the authoritative split IDs and group times.

### F01 — Put the minus sign inside the labelled price
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/lecture01-entropy-loss.html`, **S13a, p18, L583**; paired note S13a at L266 in `lecture01-entropy-loss-note.html`.
- **Type / blocking:** fact / **yes**.
- **Current → new:** the brace calls `log q(x)` “model's price”, while the flow correctly calls the price `−log q(x)`. Write the sum as `Σ_x p(x)[−log q(x)]`, placing the price brace under the complete `−log q(x)`. Keep the expectation equal to `E_p[−log q(X)]`.
- **Reason:** the annotated factor must be the nonnegative per-outcome cost. This inherited annotation is now the centerpiece of the new explanation; the full old equation was algebraically correct, but its label was not.

### F02 — Separate reading prices from averaging them [judgment]
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/lecture01-entropy-loss.html`, **S13b, p19, L588–601**; paired note L279.
- **Type / blocking:** design rule / **yes**.
- **Problem:** four table rows + equation + two prose elements = seven body elements, above DS §1's five-element limit. Reading source/model/price rows and computing their weighted average remain bundled.
- **Fix:** replace S13b with **S13b1 “Read the Weights and Prices”** (existing table) and **S13b2 “Average the Model Prices”** (the one-bit calculation, `CE(p,p)=H(p)`, and the expected-loss/not-rounded-length qualification). Carry the two weights and two prices into the calculation so it is self-contained; do not repeat the entire table. Allocate **0.75 +0.75 min**, preserving the original1.5-minute group.
- **Reason:** two genuine reasoning steps, not a smaller font or a cosmetic wrapper around the same content.

### F03 — Finish splitting the cross-entropy proof [judgment]
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/lecture01-entropy-loss.html`, **S16b, p23, L685–691**; paired note L331.
- **Type / blocking:** design rule / **yes**.
- **Problem:** the proof still displays four aligned rows. DS §1 permits at most a three-line aligned block plus a separate one-line equation; C24 asks for progressive reasoning.
- **Fix:** **S16b1 “Proof: Insert the Source Log-Probability”**: begin with CE and insert `±log p(x)`; **S16b2 “Proof: Recognize Entropy and Mismatch”**: a short carried-forward expression, regroup into the two sums, then identify `H+D`. Keep the support/positive-q algebra conditions and the extended-value case visible as needed; the final identity still covers `q=0<p`. Both remain main-slide proof steps. Allocate **0.75 +0.75 min**.
- **Reason:** isolate the algebraic trick from recognizing its two terms without deleting the proof or its qualifications.

### F04 — Expand LLM where it is introduced [judgment]
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/lecture01-entropy-loss.html`, **S39, p38, L985–1017**; paired note L526.
- **Type / blocking:** unmet request / **yes**.
- **Current → new:** “Autoregressive LLM in this application” assumes the acronym being introduced. Name **“large language model (LLM)”** on this main slide, and keep the restricted autoregressive setting. For example: “Here: an autoregressive large language model (LLM)” followed by the existing prefix→trained neural predictor→next-token distribution explanation.
- **Reason:** C25 specifically asks for background, and DS §1 requires an unfamiliar acronym to be expanded on first use. No architecture/parameter-count lesson is needed. Keep1.5min and the fixed-parameters/changing-context distinction.

### F05 — Give training versus evaluation its own step [judgment]
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/lecture01-entropy-loss.html`, **S40, p39, L1020–1039**, plus new prose-spacing override L92; paired note L539.
- **Type / blocking:** design rule / **yes**.
- **Problem:** five table rows already exhaust the body-element budget; the training/evaluation comparison is another task beneath them. The new card-prose margin override also compresses prose rhythm, prohibited by DS §1 Priority2.
- **Fix:** **S40a “One Text Supplies Prefix–Target Pairs”**: the existing observed-token/score table, clearly synthetic; **S40b “Fit Parameters, Then Freeze Them”**: one recalled observed-token log-loss expression and the distinction between fitting on training text and scoring held-out text with frozen parameters. Keep the summed training objective and unseen evaluation text explicit. Do not add sampling. Use normal prose spacing rather than the new compression override. Allocate **1 +1 min**, retaining the total5-minute S38/S39/S40 bridge and its existing funding.
- **Reason:** students should first understand the training example, then understand the two uses of its score.

### F06 — Remove redundant body elements on three lecture pages [judgment]
- **Type / blocking:** design rule / **yes**. Each listed page currently has six body elements under DS §1; these fixes retain the argument and current IDs/times.
1. `courses/infotheory/lectures/01-entropy-lossless/lecture02-lossless-limits.html`, **S04b, p5, L141–150** (note L89): remove the redundant “Point: a code's cost is its expected codeword length” body sentence; the title and displayed definition already communicate it. Keep the zero-error/variable-length contract, units and length/source definitions.
2. `courses/infotheory/lectures/01-entropy-lossless/lecture03-arithmetic-llm.html`, **S20b, p30, L584–594** (note L410): keep the four-row construction table and codeword/cell statement. Move “Still to prove: this cell lies in [L,U) and k fits in m bits” to the note; the following proof sequence explicitly performs both obligations.
3. `courses/infotheory/lectures/01-entropy-lossless/lecture03-arithmetic-llm.html`, **S30a, p50, L861–871** (note L665): retain the mismatch setup and four-row trace. Make the title state the result, e.g. **“Wrong Probabilities Turn ABA Into AAB”**, and remove the duplicate result highlight beneath the table. Preserve exact fractions and the alternative model's conditional.
- **Reason:** remove repeated narration, not assumptions, worked calculations or source-backed content. L03 S33b1's paired bar labels are part of one comparison exhibit, not six independent reading tasks; no change requested there.

### F07 — Keep the problem table stages within capacity [judgment]
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/problems01-entropy.html`, **S04/S05a/S05b, pp5–7, L123/139/153**; paired notes L81/93/101. Destination **S06, p8, L168**, paired note L121.
- **Type / blocking:** design rule / **yes**.
- **Problem:** the four-row tables carry two, two and three additional body elements respectively. The progressive reveal is good; redundant narration need not accompany each stage.
- **Fix:**
  1. S04: replace the title with **“Fill the Two Missing Rows”** and remove the extra “Fill each column…” body instruction. Keep the blank scaffold and entropy Recall; preserve the full6-minute student-work pause and reveal no answer.
  2. S05a: remove the redundant standalone “Surprisal of x: −log p(x) bits”; the title/table row already say this. Keep the powers-of-one-half observation.
  3. S05b: remove the generic introductory “Each symbol contributes probability × surprisal” sentence (the title/table already state it). Move the warning “Use p(x), not log₂6: six symbols are not equally likely” to S06 beside the existing comparison with log₂6. Keep the completed contribution row and its sum on S05b.
- **Reason:** retain the useful staged table and the non-uniformity warning without piling narration around them. No question wording or time change.

## Plan issues / decisions
- **Accepted:** “Observed Word” before tokenization; the note-derived no-sample-wise-H-floor line; proof-heading punctuation; standard elapsed-time format with stronger checks; corrected internal note/exam locators. These preserve content and scope.
- **External references:** do not edit protected later-folder notes in this child. The plain-text references are not broken HTML anchors. In the forthcoming W4 clarity plan, retarget `02-mutual-information/lecture04-mutual-information-note.html` L97/377/396 from old L01 S16 and its old lines to the finalized S16a/S16b1/S16b2; recheck accompanying Gibbs line locators too (including L344). In W9–W10, retarget `04-variational-contrastive/problems10-mi-information-density-note.html` L42/305/324 from L02 S24 to S24a for WLLN and S24a–S24b for AEP. Parent E45 records these gates; cumulative audit must clear them before final delivery.
- **Plan-v2** supersedes only the explicitly amended groups. This is not a scope/depth/time expansion. Expected pages after the three required L01 splits:66/60/61 lectures and20/24/23 problems =254, a target not a cap.

## Independent checks and review limits
- Two passes: source/content review, then rendered readability. All251 main pages read in live Chromium at1280×720, with real navigation and completed animations; screenshots matched all251 ordered source IDs. No KaTeX errors, clipping or footer collision found. Necessary qualifiers remain, including the tight L03 pp19/40.
- All six PDFs rendered, page counts63/60/61/20/24/23. Print spot-read56 pages: L01 pp13–24 and37–48; L02 pp37–48; L03 pp19,40,44–47; P01 pp3–8; P02 pp2–5; P03 pp19–22. No print-only content defect found. This is not a claim of independently rereading all251 print pages; slides reports that full print pass separately.
- Six notes checked at430px viewport /415px content width: no math-display scrollers or document overflow, no math errors. One unchanged source-image paragraph measures2px over its box because of its border; no page overflow or clipped math, not a blocker.
- Main/note ordered unique IDs and numbering match. Independently summed all90/40 totals and every one of162 baseline group budgets, including the authorized −1min on L01 S25–S29 and new1.5/1.5/2min bridge. Student work6/8/9/5/7min unchanged.
- Four numerical suites and all12HTML lints pass. Changed L3 assertions strengthen ID/numbering/pacing coverage rather than weaken mathematical tests. Historical questions checked against exact midterm24/25/26 source, with continuations identified and answers withheld through work frames.
- All52 leaf outline pointers begin at slide divs and ranged ends at the correct closing div. Scoped root references and940-page course inventory agree. Global outline-lint has only the previously known trustworthy-ai absolute-path error and seven warnings in this reviewer environment; no new target failure.
- Diff touches only authorized topic files/checks, scoped outlines and records. Shared reference/root scripts, archive, canonical sources and later-topic teaching remain unchanged. Delétang ICLR2024 proceedings background/Fig.1 rechecked; existing OpenAI plot assets/data are unchanged and retain their source limitations.

## Revision handoff
Implement F01–F07 and plan-v2 on this child branch. Update paired notes, elapsed times, all affected page/line cross-references, footers/counts and outlines. Retain every original group budget and all work pauses. Run the four checks,12lints, ordered-ID/pacing/pointer checks and narrow-note probes; render changed pages and their neighbours in live and print. Copy this review, plan-v2 and current child living files; refresh parent job/evidence in the same normal revision record. Then submit exact pushed `work-r2.md`, mapping each finding and any additional split. **Round2 is the final medium-job review round.** Parent integration and later folders remain held; no PR/merge action.
