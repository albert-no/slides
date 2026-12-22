# Round 1 review — W1–W3

- Reviewed commit: `d0231c4594f0408a9036da086e7b90b610c0a4ab`.
- Baseline: `0f511326363c1080354ebb4b16b13ce89b329de5`.
- ID-only commit: `bb28ef3dac0cb2ce062c9db3bd8f91397eaeecfa` (verified: only 314 ID attributes across the six decks and six notes).
- **Verdict: revise.** Round 1 of 3. Folder 2 remains held.

## What matters

1. Correct the conclusions, not the overall argument: the source-coding boundary, normalized mismatch, and entropy of the stopped run string currently overclaim what the proofs establish (F01–F03).
2. Separate population identities from measured held-out loss; keep the OpenAI example, but do not present its finite-sample loss as a measurement of KL or intrinsic entropy (F04–F05).
3. Repair the figure/readability and companion defects found in the actual renders (F11–F19). A passing lint run did not catch these.

Keep the probability → code narrative, the stepped Kraft/AEP/coding proofs, the worked ABA encoder/decoder, and the historical-question scaffolds. The archive move is clean. The six pacing totals are exactly 90/90/90 and 40/40/40 minutes. Revisions should retain these targets, not add teaching time.

## Review coverage

Pass A: read all six decks and all six notes; checked the central proofs, exercise solutions, qualifiers and sources. Pass B: rendered the exact commit, inspected all 157 main pages, inspected enlarged suspect pages, and tested all six notes at a 430-wide viewport. No missing main-deck images or KaTeX errors found. Rendering artifacts remain reviewer scratch, not tracked deliverables.

| Request | Status for this folder |
|---|---|
| C01 | Done in structure; first folder not yet approved |
| C02 | Done for W1–W3; fourteen-week completion belongs to parent |
| C03 | Concepts, examples and main proofs present; accuracy corrections below |
| C04 | Done: actual past midterm questions, with source/subpart provenance |
| C05 | Done: selected core rather than all archived material |
| C06 | Done in scope/depth; preserve this in revision |
| C07 | Done: prediction metrics and LLM-based lossless coding |
| C08 | Done: all old 01–08 moved, content preserved except authorized path repairs |
| C09 | Approved parent plan; not a new deliverable in this review |
| C10 | Done in first-folder scope: no generative-model detour |
| C11 | Done: recurring theory/application connections |
| C12 | Present; completion blocked by accuracy/readability findings |
| C13 | Deferred to approved later folders; no premature implementation |
| C14 | Deferred to W13–W14; no premature implementation |
| C15 | Done: W2/W3 problems legitimately recall earlier material |
| C16 | Done: actual first-folder decks and notes drafted |
| C17 | Done: six directories; later five contain OUTLINE stubs only |
| C18 | Done for the first three weekly lecture/problem pairs |
| C19 | Done: note pacing sums independently verified at 90/40 per week |
| C20 | In progress: named folder commits exist; no next-folder release yet |
| C21 | In progress: both distinct review passes completed; revision required |
| C22 | Conditional; no usage-limit event detected, no timer active |

## Findings

All paths below are repo-relative. Pages and line numbers refer to the reviewed commit. Apply each correction consistently to the matching note, title, key, alt text and any affected summary. Preserve existing IDs; report splits, revised pages and redistributed timing. Items marked `[judgment]` require slides' own content/design judgment rather than a context-free substitution.

### Mathematical and source accuracy

### F01 — Source-coding boundary
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/lecture02-lossless-limits.html`, S39/p40, lines732–735; also S31/p32 line596. Matching note S39, line613.
- **Type:** fact. **Blocking: yes.**
- **Current → fix:** “possible iff R > H(p) (boundary open)” → “R > H(p): achievable; R < H(p): impossible; R = H(p): not addressed here.” S31's “no zero-error fixed rate at H” → “No general zero-error guarantee at H.” Keep the IID finite-alphabet scope visible in the recap.
- **Reason:** the theorem does not exclude equality. A uniform binary source has a zero-error rate-1 code at H=1. “Boundary open” does not repair the iff.

### F02 — Normalized mismatch need not stay constant
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/lecture03-arithmetic-llm.html`, S25/p26 line526; `lecture03-arithmetic-llm-note.html`, S25 lines368–372.
- **Type:** fact. **Blocking: yes.**
- **Current → fix:** “Only the termination term shrinks” / “D/n ... it stays” → “Termination overhead is bounded by 2/n. No constancy or nonvanishing claim is made for H(p_n)/n or D(p_n||q_n)/n.” Retain “No IID assumption used.” `[judgment]` Shorten/split the presentation while keeping this distinction.
- **Reason:** arbitrary block laws were explicitly allowed. A model that differs only on the first symbol can have bounded block KL and vanishing KL/n. The proof controls overhead, not the evolution of those other terms.

### F03 — Twenty source symbols is not twenty bits of stopped-string entropy
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/problems03-run-length-coding.html`, S12/p13 lines267–278; matching note S12 lines162–167. Audit the interpretation in S11a–S11b/p11–12 as well.
- **Type:** fact. **Blocking: yes.**
- **Current → fix:** “21 bits spent for 20 bits of source entropy” → “21 expected code bits for 20 expected source symbols; no compression gain by this ratio.” Explicitly distinguish the two valid statements: tuple entropy = 21 bits and expected represented length = 20 binary symbols. In the note, the finite string comprising ten complete runs is in bijection with the tuple, so its entropy is also 21, not 20. Remove the inference that random length times the one-symbol entropy gives the stopped-string entropy.
- **Reason:** the stopping boundary is informative. Preserve the correct exam answer and ratio of expected totals, but do not misidentify its denominator as entropy. E29 already calls it expected represented length.

### F04 — Population CE/KL versus a finite held-out measurement
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/lecture01-entropy-loss.html`, S32/p32 lines849–858; `lecture01-entropy-loss-note.html`, S31–S32 lines439–452.
- **Type:** fact. **Blocking: yes.**
- **Current → fix:** remove the assertion that every plotted drop is a measured drop in D and remove an unknown H from the “Measured” list. Main slide must distinguish: measured = held-out average log-loss; theoretical interpretation = for a fixed source and common representation/units, population CE = H + D, with H fixed. The plot itself does not identify H or D. `[judgment]` Keep this compact and preserve the article's stated evaluation/post-training limitations.
- **Reason:** finite held-out loss is an estimate, not the population expectation; it is not guaranteed to exceed the true source entropy on every sample. The source does not specify the tokenizer or log base, so additional cross-model representation assumptions must not be silently supplied.

### F05 — A log-base change is a unit conversion, not a different task
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/lecture01-entropy-loss.html`, S29/p29 lines800–808; matching note S29, starting line409.
- **Type:** fact. **Blocking: yes.**
- **Current → fix:** “comparable only if all five match” / “Change one: ... different tasks” → distinguish evaluation conditions from reporting units. Hold the evaluation corpus/protocol/context and representation appropriately fixed; convert logarithm bases and normalizations into common units before comparing. For different tokenizers, per-token losses are not directly comparable; exact lossless byte accounting can provide a common denominator where available.
- **Reason:** the preceding slide correctly converts nats to bits. This slide currently contradicts it. Do not imply that a denominator conversion makes different evaluation protocols equivalent.

### F06 — Integer cardinality in achievability
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/lecture02-lossless-limits.html`, S32/p33 lines604,629; S33/p34 decoder description. Matching note S32–S33.
- **Type:** fact. **Blocking: yes.**
- **Current → fix:** replace `|A| ≤ 2^{n(H+epsilon)} ≤ floor(2^{nR})` by `|A| ≤ floor(2^{n(H+epsilon)}) ≤ floor(2^{nR}) = M_n`, or explicitly restrict the existing middle inequality to sufficiently large n. In the note define unused decoder indices arbitrarily and handle an empty typical set for initial n; the asymptotic argument uses the nonempty set for sufficiently large n.
- **Reason:** the displayed middle inequality is not valid for every n; integrality, not the current real-number chain, justifies the indexing.

### F07 — Block distributions in the added mismatch bound
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/lecture02-lossless-limits.html`, S38/p39 lines717–724; matching note S38, starting line593.
- **Type:** fact. **Blocking: yes.**
- **Current → fix:** name p_n and q_n as laws on entire blocks and write `E_{p_n} ell(X^n) < CE(p_n,q_n)+1 = H(p_n)+D(p_n||q_n)+1`, with the support condition. Match the diagram and note. Do not reuse the previously per-symbol p without saying the object changed.
- **Reason:** otherwise a student can read the bound as an n-symbol length bounded by a one-symbol entropy plus one bit. The added bound itself is accepted.

### F08 — Make the nondegenerate code alphabet assumption visible
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/lecture02-lossless-limits.html`, S08/p8 line249 and S17–S18/p18–19 lines369–382; note S08 already discusses the exclusion.
- **Type:** fact. **Blocking: yes.**
- **Fix:** explicitly scope the positive-length Shannon construction to a source support with at least two outcomes (equivalently all support probabilities strictly below 1), and carry that convention into the bound/recap. Keep the one-symbol/known-length special case in the note rather than introducing a new lesson.
- **Reason:** p_i>0 alone allows p_i=1 and a zero-length Shannon word, outside the positive-length Kraft statement and the arbitrary-concatenation decoding contract.

### F09 — Do not attribute our rounding rule to a different paper formula
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/lecture03-arithmetic-llm-note.html`, S20/p20 line293.
- **Type:** fact. **Blocking: yes.**
- **Current → fix:** delete the claim that Delétang et al.'s expression is `ceil(-log rho)+1` and is the same as our construction. The published §2 p3 prints `-ceil(log rho)+1`; it is not that expression. Retain E30's fully proved `ceil(log(1/w))+1` as **our contained-cell construction**, with its own <2-bit guarantee. No need to teach or prove the paper's different convention.
- **Reason/source:** checked the [ICLR 2024 proceedings PDF](https://proceedings.iclr.cc/paper_files/paper/2024/file/3cbf627fa24fb6cb576e04e689b9428b-Paper-Conference.pdf), §2 p3. This is an attribution correction, not a request to replace the valid proof.

### F10 — Specify which ten terminators the decoder counts
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/problems03-run-length-coding.html`, S09/p9 line216.
- **Type:** preference (wording clarification). **Blocking: no.**
- **Current → suggested fix:** “Decoder stops after the tenth 1” → “Read X_1, then decode ten unary terminators.” The note already gives this order correctly.
- **Reason:** avoids counting X_1 itself when it equals 1. `[judgment]`

### Render, density and reproducibility

### F11 — Additivity equation exceeds its column
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/lecture01-entropy-loss.html`, S10/p10, starting line352.
- **Type:** design rule. **Blocking: yes.**
- **Fix:** reflow or split the additivity proof so its first displayed line stays inside its math panel; preserve the normalization step and example. Do not reduce type. `[judgment]`
- **Reason:** the 1280×720 render shows the first line extending beyond the gray panel toward the probability grid. This is visible despite the lint pass.

### F12 — Four-row proof exceeds the math-block capacity
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/lecture01-entropy-loss.html`, S21/p21 line636.
- **Type:** design rule. **Blocking: yes.**
- **Fix:** split the Jensen step and support-mass step, or use a valid three-row block plus the separate one-line conclusion. Preserve all assumptions and the subsequent equality proof; redistribute the existing proof time. `[judgment]`
- **Reason:** DS §1 permits at most one three-row aligned block plus one one-line equation; this is a four-row aligned block.

### F13 — Greedy allocation table exceeds the element budget
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/lecture02-lossless-limits.html`, S10b/p11, starting line282.
- **Type:** design rule. **Blocking: yes.**
- **Fix:** present the free-node calculation in successive steps (for example first placements, then the completed allocation), retaining the concrete code and unused leaf. Keep the full five-step table in the note if useful. `[judgment]`
- **Reason:** header plus five table rows already exceed the five-element budget, before the setup and conclusion. This is not a request for smaller table type.

### F14 — Published arithmetic figure needs readable panels
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/lecture03-arithmetic-llm.html`, S27/p28 lines538–546; matching note S27; `figures/deletang2024-fig1.png`.
- **Type:** design rule. **Blocking: yes.**
- **Fix:** use legible crops of the original Fig.1 across successive steps, with a clear cue for how the next interval follows from the previous one. Retain source attribution and disclose omitted panels in each crop's citation. An overview can remain in the note. Keep the existing example's total teaching time. `[judgment]`
- **Reason:** the inner probabilities and interval endpoints are too small at final slide size. The note's instruction not to ask the class to read the numbers does not meet DS §8 for a mechanism figure.

### F15 — OpenAI chart label sizes do not meet the figure floors
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/lecture01-entropy-loss.html`, S31/p31 line829 onward; `lecture03-arithmetic-llm.html`, S33a/p34 line608 onward; shared `figures/l1-openai-perplexity.svg` and its regeneration source.
- **Type:** design rule. **Blocking: yes.**
- **Fix:** enlarge the chart's primary model/axis labels to the design-system body scale and keep tick/annotation labels at the annotation floor **after scaling onto the slide**. If the full set no longer fits, use an attributed overview/detail sequence or a source-faithful crop rather than shrinking labels. Preserve data, units, axes and disclosure; do not repaint or invent data. Shorten the handling citation and move extended provenance into notes. `[judgment]`
- **Reason:** the source image's 20-unit labels are scaled down by a 1126-wide viewBox into the slide; the rendered tick/model labels are around 19 units, with primary labels also below body scale. The re-render is authentic, but authenticity does not waive readability.

### F16 — Problem 1 note table overflows at narrow width
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/problems01-entropy-note.html`, S05 article/p5, lines86 onward.
- **Type:** design rule. **Blocking: yes.**
- **Fix:** transpose or split the worked-solution table into a narrow-readable structure. Keep every value without reducing type. `[judgment]`
- **Reason:** at a 430-wide viewport the document extends to 554; columns D–F require horizontal scrolling. Other five notes did not show document overflow in the same check.

### F17 — Invalid-outcome markers render as missing glyphs
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/problems02-stopped-sequences.html`, S03/p3 lines99–100.
- **Type:** preference (render robustness). **Blocking: no.**
- **Suggested fix:** replace the unsupported cross glyph with a reliably rendered × or explicit “invalid” marker; keep the existing explanatory labels. `[judgment]`
- **Reason:** two red missing-glyph boxes appear in the Chromium/PDF render, while the checkmarks render correctly. Meaning is still supplied by the text.

### F18 — Source/check provenance points to discarded scratch paths
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/lecture02-lossless-limits-note.html`, S05 line100, S10b line198, S22 line373; `lecture02-lossless-limits.html`, S22/p23 comment line457; `problems01-entropy-note.html` line39, `problems02-stopped-sequences-note.html` line39, `problems03-run-length-coding-note.html` line40 and shorthand check references.
- **Type:** unmet request (reproducibility). **Blocking: yes.**
- **Current → fix:** `it1-scratch/p2/check_l2.py` → the committed `checks/l2-check.py`; `it1-scratch/p2/bars_s22.py` → `checks/l2-s22-bars.py`; `it1-scratch/p4/check_solutions.py` → `checks/problems-check.py`, resolved relative to this topic folder. Update remaining stale filenames in documentation/docstrings you own and use repo-relative paths where context is otherwise ambiguous.
- **Reason:** scripts were committed correctly, but the teaching/source record still points to absent implementation scratch. Regeneration paths must survive the job.

### F19 — Split the long original exam quotation without rewriting it
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/problems02-stopped-sequences.html`, S02/p2 line84; paired note S02.
- **Type:** design rule. **Blocking: yes.**
- **Fix:** split the verbatim question into a setup/example step and an assumptions/question step at sentence boundaries. Preserve the complete original wording and source attribution across the pair, and label the continuation. Keep the same total reading/work time. `[judgment]`
- **Reason:** the current roughly hundred-word paragraph is a wall of prose, not one of the bounded definition/key/qualifier exceptions. Verbatim provenance is important but does not require a single packed slide.

### F20 — Runs end almost surely, not for every infinite string
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/problems01-entropy.html`, S08/p8, last line of the slide.
- **Type:** fact. **Blocking: yes.**
- **Current → fix:** “Infinite sequence: every run ends” → “Every run ends almost surely.” Keep the countable range for L_1 under that convention. The note already has the correct qualifier.
- **Reason:** an infinite constant realization is possible as a sample-space element, though it has probability zero.

## Decisions on the six plan issues

1. **Accept both ABA cells.** S18's 10011 and the lemma's 10010 are both contained in the final interval; the different selection is already explained. Do not force one example to replace the other.
2. **Accept the CE lower side for this construction.** It follows from contained cell width ≤ q_n(x^n). Acceptance is specifically for the constructed contained-cell coder, not every code driven by q. This is a bounded elaboration, not a new topic or universal cross-entropy lower bound.
3. **Accept the Shannon mismatch upper bound**, with F07's block notation and the declared coding conventions.
4. **Accept BA=C** as the corrected ambiguity example. Do not edit the preserved archive to repair its old ABAC/BABAB error in this job.
5. **Accept the linearity Recall card.** It is an explicit probability prerequisite, and the note correctly says independence is unnecessary for linearity.
6. **Revise the plot interpretation per F04.** The algebra is not a license to identify population D from a plotted finite-sample loss.

These decisions do not change the approved argument, selected topics, proof depth or teaching time. `plan-v1.md` remains the governing work order; no new topic package or new literature expansion is requested. The corrections address implementation claims, and the accepted additions are immediate consequences of already planned proofs. The OpenAI re-render from original data is accepted under DS §8's original-vector/data option: the stored JSON was independently compared with the live page's embedded Vega-Lite spec and matched exactly.

## Verification and limits

- All 54 old files accounted for: 42 HTML files differ only in the authorized reference-path prefix; four assets byte-identical; eight outlines differ only by archive path/label repairs. All 233 local archive resource references resolve.
- All six main/note ID sequences match. Timing totals independently parsed from each note's per-slide pace entries.
- Twelve-file deck lint: passes. The four committed numeric-check programs run successfully. These validate sampled/example calculations, not all prose claims.
- Full outline lint in a clean exact-commit extraction: one pre-existing missing absolute path in `courses/trustworthy-ai/OUTLINE.md:333` (`/workspace/agent/lec09/r4/build_deck.py`), plus seven ambiguity warnings. That file is unchanged by this job. Do **not** edit another course to claim an all-repository clean result; report the scope/baseline distinction accurately. The new topic outline passes.
- Source checks: OpenAI chart data equality verified; Delétang §2, Fig.1, §3.1/§3.2 checked for the claims used here. The 2048-byte chunking and raw/adjusted model-cost distinctions match. The finite-precision estimate remains explicitly reported as Delétang's citation, not independently verified Howard–Vitter.
- No PR or next-folder build authorization at this stage. Return a named revision commit and `work-r2.md`, mapping every finding to its disposition. Round 2 review will focus on changed slides/notes, their neighbours and affected shared surfaces, not repeat the untouched full review.
