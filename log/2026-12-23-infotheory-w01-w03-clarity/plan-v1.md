# W1–W3: stepwise exposition and application context

## Summary and limits
**Medium follow-up**, baseline `ff3811240862e7e55bfc891e2c5e21ab26ddf673`, existing PR86. C24–C26 preserve the arguments and depth but change how students encounter them: reveal one logical step at a time, supply application context before formulas, and remove undifferentiated prose blocks. This plan releases only `courses/infotheory/lectures/01-entropy-lossless/`. No new survey, theorem, architecture unit or benchmark. Keep all main proofs on the main slides.

**Argument unchanged:** entropy and mismatch explain prediction cost → code constraints explain attainable rates → conditional probabilities become a recoverable bitstream. Historical problems practice the same objects and results.

**Time unchanged:**90/90/90 lecture minutes and40/40/40 problem minutes. More frames are smaller steps within the same explanation, not extra mandatory topics or faster delivery. If a realistic rehearsal does not fit, report a time tradeoff before cutting proof steps or student work.

## Coverage
| Request | Baseline location | Required result | Package |
|---|---|---|---|
| C24 | All162 main pages in this folder; complete map below | Stepwise splits in the tables, plus a full clarity sweep of untouched pages | P1–P4 |
| C25 | L01 S24/p24 L710 and S25–S36; L02 S04/S38; L03 S03/S26–S34 | LLM prerequisite bridge immediately after S24; data/model/coder roles before application claims | P1–P3 |
| C26 | Every main page, especially prose-heavy stems, proof setup and application comparisons | Four-plus undifferentiated rendered prose lines are split or semantically structured/emphasized | P1–P4 |
| C03,C06,C19 | Existing proofs, qualifications and note pacing | Same depth and90/40 budgets, no proof shifted wholesale to notes | All |
| C04,C15 | Existing three problem decks and historical sources | Same questions/solutions and work pauses, clearer staged statements | P4 |
| C20,C21,C23 | Folder gate and record | Commit, exact-SHA review, closeout before next folder; report each commit | P0 |

## Shared slide specification (must)
All numbered rows below are **[judgment]** exposition requests for slides to handle with context. Each output ID has its own proposed title, single point and exhibit/action, and an explicit target time. Titles/layouts/counts are targets; changing mathematical content, required context, proof depth or teaching time is a plan issue.

1. **Preserve facts and proof obligations.** Each split inherits every condition, conclusion, cited source and example from the named baseline slide (E02/E04–E06). Put assumptions on the statement and keep the particular conditions needed on each proof step. Reuse a short visible carried-forward equation where it prevents memory load. Do not fill the new page with the entire old derivation faded behind it.
2. **Main versus note.** The specified point, key exhibit and proof step stay on main. Each resulting slide gets its own matching note article: message, spoken explanation, derivation/source details and pace. Preserve deep details, but divide them according to the new logical step. No context only in notes when C25 requires it on screen.
3. **Readable prose, not decoration.** Inspect actual wraps. At four or more plain-black prose lines, split different ideas, convert to a meaningful diagram/short labelled sequence, or emphasize the few phrases that organize the argument using the existing semantic styles. Do not merely bold the entire paragraph, add arbitrary colors, shrink text, tighten prose spacing, or hide necessary qualifiers. Math is not plain prose but must still advance one step at a time. Black-text readability applies also to unchanged main pages; notes retain full explanations at legible width.
4. **Existing pages not listed below.** Preserve their content/IDs and perform the same C24/C26 sweep. Simple single-point diagrams and published plot pages need not be split just to meet a quota. Additional warranted splits are allowed and mapped in work-r1; factual/scope changes come back as plan issues.
5. **IDs.** Unsplit existing IDs stay fixed. Listed splits replace their parent with the explicit child IDs; previously split IDs receive nested suffixes. L01 S38–S40 are new and inserted after S24. No renumbering of unrelated IDs. No new ID-only commit is needed because baseline decks already carry IDs; pair new/split IDs with notes in the same change.
6. **Acceptance per output.** A viewer can state its single new step from title/exhibit; it does not require an unexplained model component; qualifiers/sources survive; main/note agree; renders at normal size without overlap/footer collision or long unstructured prose. Verify both live slides and print, and narrow note displays. One global closing summary per deck, not one added after every two-frame split.

## L01 application bridge — immediately after baseline p24/S24
Full file: `courses/infotheory/lectures/01-entropy-lossless/lecture01-entropy-loss.html` (matching `-note.html` throughout). **Do not interpret “after page24” as after a newly renumbered page24.** Anchor to the frozen S24 divider.

| New ID / time | Point and proposed title | Required exhibit/content | Evidence / acceptance |
|---|---|---|---|
| S38 /1.5 min | **Text becomes model symbols** | One short text-to-token strip, labelled toy segmentation. Define token and prefix; no claim of one token = one word | E03/E04; a novice can name the input unit |
| S39 /1.5 min | **An LLM predicts the next token** | Prefix→trained neural model→probability distribution. Distinguish parameters from the changing context; identify the observed target | E03; use “autoregressive LLM in this application,” not every possible language model |
| S40 /2 min | **Training rewards the observed token** | Prefix/target pairs from a fixed sequence and the target's negative-log score. Fitting adjusts parameters; held-out evaluation freezes them. Do not introduce sampling on this frame | E03/E04; minimal context only, no transformer internals, softmax derivation, optimizer or post-training unit |

Then continue into empirical loss S25a/b and the existing conditional worked example S26a/b. Use the same symbols/examples rather than starting another story. Pacing: recover one minute each from the old S25,S26,S27,S28,S29 allocations, now2,2,3,2,2 minutes respectively; their explanatory work is partly performed in the new bridge. Every other original group's total time is unchanged. This preserves the original54-minute opening/theory portion and36-minute application/closing portion,90 total.

## Numbered change specifications
Rows name exact repo-relative files, baseline ID/page/line and required replacement sequence. Each proposed title states the point; the accompanying instruction specifies the exhibit to show. **All are [judgment].** Line numbers are locators in the frozen baseline, not implementation constraints. E02/E04–E07 apply to every row; E03 additionally grounds LLM context and E05 the existing chart/coder source qualifications.

### lecture01-entropy-loss.html

File: `courses/infotheory/lectures/01-entropy-lossless/lecture01-entropy-loss.html` and paired `lecture01-entropy-loss-note.html`. Baseline 39 pages; planned sequence about 63 pages, not a cap.

| Item / current anchor | Replacement steps: ID — title / target time / required point-exhibit | Reason |
|---|---|---|
| 1. S03, p3, L133: A Predictor Spends Information | **S03a — The context sets the prediction** (1.5 min): Show the existing context and toy distribution; identify source outcome versus model probabilities.<br>**S03b — The observed token sets the cost** (1.5 min): Highlight sofa in that same distribution, then its three-bit loss; compare mat only after the first calculation. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 2. S06, p6, L219: Entropy Averages Surprise | **S06a — Entropy weights each surprise** (1.5 min): Probability and surprisal are distinct rows in the existing four-symbol example.<br>**S06b — Add the weighted contributions** (1.5 min): Build the existing 1.75-bit sum, then state the expectation and zero-mass convention. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 3. S09, p9, L326: Zero Entropy Means Certainty | **S09a — Certain outcomes have zero entropy** (1 min): Separate the nonnegativity/equality claim from its justification; retain the discrete qualification.<br>**S09b — Why every term must vanish** (1 min): Show nonnegative summands, equality, then normalization forcing one mass-one outcome. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 4. S10, p10, L364: Independent Surprises Add | **S10a — A pair is one outcome** (1.25 min): Use the existing joint grid to identify independence and the two coordinates.<br>**S10b — Proof — split the logarithm** (1.25 min): Present the product law and log split; no numerical example on this step.<br>**S10c — Proof — sum each marginal** (1 min): Marginal normalization yields additivity; finish with the existing 1.811-bit example. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 5. S13, p13, L440: Cross-Entropy Prices Outcomes With the Model | **S13a — The source chooses the outcome** (1.5 min): Source-p/model-q flow: frequency versus price; define cross-entropy alone.<br>**S13b — Average the model prices** (1.5 min): Work the existing one-bit example and distinguish expected loss from a rounded codelength. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 6. S16, p16, L528: Cross-Entropy Splits Exactly | **S16a — Prediction cost has two parts** (1.5 min): State CE = H + D with support/extended-value qualification and a labelled decomposition.<br>**S16b — Proof — add and subtract log p** (1.5 min): Show the algebra in progressive steps; retain the zero-model-mass case. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 7. S19, p19, L589: Recall: Jensen's Inequality | **S19a — Recall — a convex average** (1 min): Show the Jensen statement and curve/chord meaning, with finite-mean conditions.<br>**S19b — Read Jensen on this example** (1 min): Use the existing two-point Y example, 0 versus about −0.32, before applying it to KL. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 8. S21, p21, L643: Proof: Average the Likelihood Ratio | **S21a — Proof — form the likelihood ratio** (1.75 min): Fix support S and positive q; define the random ratio whose expectation is needed.<br>**S21b — Proof — apply Jensen** (1.75 min): Isolate the convexity inequality, then cancel p inside its expectation.<br>**S21c — Proof — bound the remaining mass** (1.5 min): Sum of q over S is at most one, completing nonnegativity; retain the support distinction. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 9. S22, p22, L653: Proof: Identify Equality | **S22a — Equality makes the ratio constant** (2 min): Tight Jensen gives q = c p on S; show exactly what this condition says.<br>**S22b — Normalization fixes the constant** (2 min): Tight mass bound gives c = 1 and no outside mass; show the converse separately within this step. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 10. S23, p23, L675: Uniform Maximizes Finite Entropy | **S23a — Compare against the uniform law** (1.5 min): State the finite-alphabet entropy ceiling and substitute uniform q into KL.<br>**S23b — Uniform is the equality case** (1.5 min): Finish equality and the existing four-outcome illustration; retain the finite-alphabet boundary. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 11. S25, p25, L718: Data Loss Estimates an Expectation | **S25a — One dataset has one average loss** (1 min): Define the empirical average and compare the two existing toy samples.<br>**S25b — An average loss estimates CE** (1 min): State expectation and the qualified IID convergence claim; not a deterministic sample lower bound. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 12. S26, p26, L733: Contexts Change Predictive Probabilities | **S26a — Score a token with its true prefix** (1 min): Reveal the existing three prefix/target probabilities one at a time; not sampled prefixes.<br>**S26b — Average the three token costs** (1 min): Convert to 2,3,1 bits and average to two bits/token; label all numbers synthetic. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 13. S27, p27, L751: Perplexity Exponentiates Average Loss | **S27a — Perplexity exponentiates loss** (1.5 min): Define PPL and evaluate the existing two-bit example.<br>**S27b — Perplexity is a geometric mean** (1.5 min): Derive the product form and compare the existing reciprocal-probability example with its arithmetic mean. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 14. S28, p28, L777: Bits and Nats Differ by a Constant | **S28a — Convert loss units** (1 min): Show the bits-to-nats multiplication with the same two-bit example.<br>**S28b — Perplexity is unchanged by units** (1 min): Match the two exponential bases; keep the warning about an unstated log base. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 15. S29, p29, L809: Compare the Same Evaluation Task | **S29a — Fix the evaluation experiment** (1 min): Separate corpus, split and context/protocol choices from any numerical comparison.<br>**S29b — Then choose a common unit** (1 min): Distinguish bits/nats from token/byte normalization; changing units does not equalize protocols. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 16. S30, p30, L828: What OpenAI Measured | **S30a — What the chart evaluates** (1 min): Describe the fixed held-out internal codebase and base-model comparison before the plot.<br>**S30b — What the source leaves unspecified** (1 min): Keep the published quantity/date and missing log-base/tokenizer caveats; never invent them. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 17. S32, p34, L876: Prediction Loss Is Not Intelligence | **S32a — The plot measures prediction loss** (1.5 min): Separate the measured setup from capabilities it did not directly measure.<br>**S32b — The identity does not identify H** (1.5 min): Explain fixed-source population CE = H + D versus the finite-sample chart; retain original capability caveats. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 18. S34, p36, L936: A Probability Model Needs a Coder | **S34a — A predictor is not a file** (1.5 min): Show the encoder path from model probabilities to actual bits.<br>**S34b — The decoder must reproduce the model** (1.5 min): Show recovery, then model/tokenizer/framing costs; do not imply loss equals the whole archive size. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 19. S35, p37, L958: Two Compression Tasks Differ | **S35a — Compressing text preserves the text** (1 min): One data-coding flow and its exact-recovery contract.<br>**S35b — Compressing weights changes the model** (1 min): Contrast the weight-quantization flow; end with the distinction rather than a new quantization unit. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |

### lecture02-lossless-limits.html

File: `courses/infotheory/lectures/01-entropy-lossless/lecture02-lossless-limits.html` and paired `lecture02-lossless-limits-note.html`. Baseline 42 pages; planned sequence about 60 pages, not a cap.

| Item / current anchor | Replacement steps: ID — title / target time / required point-exhibit | Reason |
|---|---|---|
| 20. S04, p4, L120: What Must Be Recovered? | **S04a — Lossless recovery is exact** (1 min): Show the encoding/recovery contract before introducing a cost.<br>**S04b — Average length is the objective** (1 min): Define L from lengths and source probabilities; label variable-length, zero-error coding. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 21. S08, p8, L248: Kraft's Inequality | **S08a — Kraft tests whether lengths fit** (1 min): State the qualified iff theorem and tree-capacity exhibit.<br>**S08b — Try two length lists** (1 min): Evaluate the existing failing and passing lists; distinguish existence from constructing the tree. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 22. S10a, p10, L274: Proof: Allocate Free Leaves | **S10a1 — Proof — count the free nodes** (1 min): Define sorted lengths and subtract descendants of already occupied leaves.<br>**S10a2 — Proof — Kraft leaves a node free** (1 min): Isolate the inequality guaranteeing at least one available node.<br>**S10a3 — Proof — placing it stays prefix-free** (1 min): Justify both directions of non-ancestry; retain the following worked greedy example. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 23. S12, p14, L326: Proof: Count Concatenations | **S12a — Proof — group concatenations by length** (2 min): Define A_m and expand T to the kth power, before counting binary strings.<br>**S12b — Proof — unique decoding bounds each group** (2 min): Give the injectivity-to-bitstrings argument and A_m ≤ 2^m. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 24. S15, p17, L355: Normalize the Length Budget | **S15a — Normalize the Kraft weights** (1 min): Construct r from T and check it is a pmf; source p is different.<br>**S15b — Read lengths as implied probabilities** (1 min): Derive the log identity and explain the auxiliary model interpretation. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 25. S16, p18, L366: No Uniquely Decodable Code Beats Entropy | **S16a — Proof — express the length gap** (1.5 min): Write L − H using r; reuse the qualified Gibbs recall.<br>**S16b — Proof — separate two nonnegative costs** (1.25 min): Identify mismatch and unused capacity in the existing decomposition.<br>**S16c — When the code reaches entropy** (1.25 min): Show the simultaneous equality conditions and their dyadic implication. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 26. S17, p19, L380: Shannon Lengths Fit | **S17a — Round each ideal length upward** (1.5 min): Preserve support size at least two and positive integer lengths.<br>**S17b — Kraft turns those lengths into a code** (1.5 min): Show the probability bound, sum it, and invoke sufficiency; rounding alone does not construct codewords. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 27. S20, p22, L445: Blocks Amortize Rounding | **S20a — Treat a block as one symbol** (1.5 min): Use IID entropy additivity and apply the existing one-bit rounding guarantee once per block.<br>**S20b — Divide the block cost by n** (1.5 min): Show the expected-rate bound and contrast its contract with small-error fixed-rate coding. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 28. S24, p26, L519: Proof: Apply the WLLN | **S24a — Proof — surprisal is the IID variable** (2 min): Recall WLLN, identify bounded surprisal and its entropy mean.<br>**S24b — Proof — rewrite block surprisal as an average** (2 min): Apply the law and recover AEP; retain finite-alphabet/IID assumptions. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 29. S31, p33, L601: The Entropy Threshold | **S31a — Above entropy, covering is possible** (1 min): State the full fixed-block experiment and achievability half.<br>**S31b — Below entropy, success vanishes** (1 min): State the strong-converse half; explicitly keep R = H outside the claim. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 30. S33, p35, L653: Proof: Atypical Strings Absorb Error | **S33a — Decode the typical indices** (1 min): Show encoder and decoder rules, including unused indices and empty typical sets.<br>**S33b — Errors are confined to atypical inputs** (1 min): Show the subset inequality and vanishing mass; keep rate rounding and avoid asserting every atypical input fails. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 31. S34, p36, L664: Proof: Count Successful Typical Strings | **S34a — Proof — count recoverable strings** (2 min): A decoder has at most M_n outputs, without assuming encoder injectivity.<br>**S34b — Proof — bound their typical mass** (2 min): Multiply cardinality by the typical per-string upper probability. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 32. S35, p37, L676: Proof: Below Entropy, Success Vanishes | **S35a — Proof — split success into two events** (2 min): Show the typical/atypical union bound and its two terms.<br>**S35b — Proof — choose a positive exponent gap** (2 min): Choose epsilon, then let both terms vanish and conclude error tends to one. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 33. S37, p39, L703: Zero Error Is a Different Contract | **S37a — Fixed length and zero error** (1 min): Every supported string must be recoverable; clarify support size and asymptotic rate.<br>**S37b — Allow a vanishing error probability** (1 min): Contrast typical-set coverage and R > H.<br>**S37c — Allow variable code lengths** (1 min): Contrast expected zero-error cost and amortized rounding; retain the common support/entropy relationship. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 34. S38, p40, L728: A Limit Is Not an Implementation | **S38a — A probability model sets a target** (1 min): Use a self-contained fixed model on token blocks to state the existing mismatch bound.<br>**S38b — A useful coder cannot list every block** (1 min): Show the exponential table obstacle and motivate on-the-fly coding; no new LLM architecture lesson. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |

### lecture03-arithmetic-llm.html

File: `courses/infotheory/lectures/01-entropy-lossless/lecture03-arithmetic-llm.html` and paired `lecture03-arithmetic-llm-note.html`. Baseline 39 pages; planned sequence about 61 pages, not a cap.

| Item / current anchor | Replacement steps: ID — title / target time / required point-exhibit | Reason |
|---|---|---|
| 35. S03, p3, L110: The Predictor Sets Probabilities, the Coder Makes Bits | **S03a — Encoding turns probabilities into bits** (1 min): Show only the forward path and state the problem solved.<br>**S03b — Decoding rebuilds the same context** (1 min): Show the reverse path, shared predictor and units; identify what the decoder already knows. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 36. S06, p6, L160: Any Normalized Predictor Defines a Sequence Probability | **S06a — Multiply conditional probabilities** (1.5 min): Build the sequence product from short prefixes, without an independence assumption.<br>**S06b — The product rule justifies the chain** (1.5 min): Separate the induction argument and normalization meaning from the flow diagram. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 37. S09, p9, L211: The Chosen Symbol Fixes Both New Endpoints | **S09a — Earlier symbols determine the offset** (1 min): Define F using the current conditional distribution and symbol order.<br>**S09b — Set the new left endpoint** (1 min): Read L plus old width times F on the existing interval exhibit.<br>**S09c — Then set the new right endpoint** (1 min): Add the chosen symbol width and retain initial/half-open interval conventions. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 38. S10, p10, L232: After $t$ Symbols, Width Equals Prefix Probability | **S10a — Width equals prefix probability** (2 min): State the invariant and illustrate the first two widths.<br>**S10b — Proof — the update preserves the invariant** (2 min): Induct using the product rule; explain nesting in a separate visual step on this slide if it fits. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 39. S15, p15, L330: Decoding Rebuilds the Same Partitions | **S15a — Decode the first symbol** (2 min): Use the existing codepoint and agreed n; find its first containing interval.<br>**S15b — Decode the second symbol** (2 min): Rebuild probabilities from the recovered prefix and select its child interval.<br>**S15c — Decode the final symbol** (2 min): Recover ABA and stop at agreed n; do not replace decoding by sampling. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 40. S17, p17, L352: An $m$-Bit Prefix Names a Cell of Width $2^{-m}$ | **S17a — Bits identify a dyadic cell** (1 min): Connect an m-bit prefix to its half-open cell.<br>**S17b — Recovery needs a contained cell** (1 min): Separate cell containment from simply picking a real number in the final interval. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 41. S18, p18, L382: Five Bits Encode $ABA$ | **S18a — Locate the five-bit cell** (1.5 min): Show the existing 10011 cell inside the ABA interval.<br>**S18b — Read its overhead** (1.5 min): Compare five bits with the existing ideal cost; label this chosen cell separately from the lemma selection rule. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 42. S20, p20, L427: A Contained Cell With $m\lt\log\tfrac1w+2$ Bits | **S20a — A fine grid guarantees a cell** (1.5 min): State the lemma, interval assumptions and intended bound.<br>**S20b — Choose the grid and its index** (1.5 min): Introduce m, delta and k in that order, with roles; do not bury the setup in the proof. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 43. S21, p21, L440: Proof, Part 1: The First Grid Point After $L$ | **S21a — Proof — the mesh is small enough** (2 min): Isolate delta ≤ w/2 using the selected m.<br>**S21b — Proof — the first grid point is nearby** (2 min): Isolate L ≤ k delta < L + delta on the diagram. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 44. S22, p22, L464: Proof, Part 2: The Whole Cell Fits | **S22a — Proof — the entire cell fits** (1.5 min): Carry the right-endpoint inequality through to U.<br>**S22b — Proof — the index fits in m bits** (1.25 min): Show the index range and strict length-overhead bound separately from the toy calculation.<br>**S22c — Apply the lemma to ABA** (1.25 min): Evaluate the existing m, delta and k; explain why its 10010 differs from the earlier valid 10011. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 45. S23, p23, L478: Disjoint Intervals Give a Prefix-Free Code | **S23a — Disjoint cells are prefix-free** (1 min): Fixed known n, interval disjointness and dyadic-cell nesting justify the claim.<br>**S23b — Different block lengths need framing** (1 min): Use the existing A versus ABA nested intervals; known n or an agreed end symbol remains essential. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 46. S24a, p24, L501: Expected Length Is Cross-Entropy Plus Under 2 Bits | **S24a1 — Pointwise length tracks model surprise** (1 min): State the ideal-coder assumptions and the pointwise sandwich.<br>**S24a2 — Averaging gives the CE sandwich** (1 min): Take expectation under p_n, not q_n; retain support and exact-arithmetic qualifications. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 47. S28, p30, L561: An LLM Supplies the Conditional Probabilities | **S28a — Recall — an LLM is the predictor** (1 min): Place this step immediately after S26 and before S27a. A prefix enters a fixed neural predictor and a next-token distribution comes out; weights stay fixed while context changes.<br>**S28b — The encoder supplies the actual token** (1 min): After the two existing paper-figure pages, show tokenizer, conditional distribution and arithmetic encoder.<br>**S28c — The decoder reconstructs that token** (1 min): Same prefix and predictor recreate the partition; bits identify the token, then detokenization recovers bytes. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 48. S29, p31, L573: Lossless Means the Same Bytes Come Back | **S29a — Check byte-for-byte recovery** (2 min): Show original and recovered byte strings; semantic similarity is insufficient.<br>**S29b — Tokenization and framing are part of the contract** (2 min): Separate reversibility, preprocessing prohibition, agreed header information and byte-based accounting. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 49. S30, p32, L585: Both Ends Must Compute Identical Probabilities | **S30a — Agreement is operational, not cosmetic** (1.25 min): Show the existing toy probability mismatch and wrong decoded result.<br>**S30b — Agree every reproducibility choice** (1.25 min): Retain model/version, symbol order, tokenizer, rounding and context resets; distinguish decoding from random sampling. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 50. S31, p33, L597: Real Coders Pay for Finite Precision | **S31a — The theorem uses ideal arithmetic** (1 min): State what the proved overhead actually covers.<br>**S31b — A real file has additional costs** (1 min): Expose precision/framing terms without a universal numerical overhead claim. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 51. S32, p34, L609: Model Storage Changes the Total Cost | **S32a — Shared models need not be resent** (1.5 min): Show the existing shared-model cost convention.<br>**S32b — Self-contained archives include the model** (1.5 min): Add model bits and metadata; retain the paper raw/adjusted-rate distinction. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 52. S33b, p36, L630: Lower Log-Loss Means a Shorter Ideal Code | **S33b1 — Sum log-loss to get an ideal length** (0.75 min): State the fixed-data, common-representation relationship.<br>**S33b2 — Read the chart within that scope** (0.75 min): Keep the unspecified log base and tokenizer limitations; no numerical bit savings from the chart. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |

### problems01-entropy.html

File: `courses/infotheory/lectures/01-entropy-lossless/problems01-entropy.html` and paired `problems01-entropy-note.html`. Baseline 14 pages; planned sequence about 20 pages, not a cap.

| Item / current anchor | Replacement steps: ID — title / target time / required point-exhibit | Reason |
|---|---|---|
| 53. S03, p3, L90: Question: Six-Symbol Entropy | **S03a — Read the six-symbol source** (1 min): Preserve the original pmf and exam stem/provenance.<br>**S03b — Question — compute its entropy** (1 min): Isolate the exact task and bits convention; no solution revealed. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 54. S05, p5, L122: Solution: The Weighted Sum | **S05a — First compute each surprisal** (1.5 min): Reveal only the information-cost row.<br>**S05b — Then weight each contribution** (1.5 min): Reveal the weighted row and its sum; retain the nonuniform-source warning. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 55. S08, p8, L158: Question: Entropy of a Run | **S08a — Read the fair-coin run setup** (1.5 min): Preserve source wording and mark the run boundaries on the existing strip.<br>**S08b — Question — entropy of the first run** (1.5 min): Preserve exact part (a), almost-sure termination and provenance; no pmf answer. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 56. S10, p10, L217: Solution: Geometric Probabilities | **S10a — A run needs repeats then a change** (2 min): Visualize the j−1 repeats followed by one change.<br>**S10b — Obtain the geometric law** (2 min): Multiply probabilities, explain the free first bit and check normalization. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 57. S11, p11, L232: Solution: Entropy Is a Series | **S11a — Substitute the run probabilities** (1.5 min): Derive the entropy series from the pmf.<br>**S11b — Read the series contributions** (1.5 min): Reveal the existing terms; infinite support does not permit a finite-cardinality entropy bound. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 58. S13, p13, L259: Always Identify the Random Object | **S13a — The random object fixes the unit** (1.5 min): Recap the single-symbol result and its unit.<br>**S13b — A run is a different object** (1.5 min): Compare with the run entropy/unit without turning either into a coding claim. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |

### problems02-stopped-sequences.html

File: `courses/infotheory/lectures/01-entropy-lossless/problems02-stopped-sequences.html` and paired `problems02-stopped-sequences-note.html`. Baseline 14 pages; planned sequence about 24 pages, not a cap.

| Item / current anchor | Replacement steps: ID — title / target time / required point-exhibit | Reason |
|---|---|---|
| 59. S02a, p2, L88: Question: The World Series | **S02a1 — Read the stopping rule** (0.75 min): Preserve the original first-to-four stem before the examples.<br>**S02a2 — Examples of full series outcomes** (0.75 min): Preserve the quoted example strings and illustrate them; clearly continue the same source question. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 60. S02b, p3, L104: Question (continued): Assumptions and Task | **S02b1 — Assumptions — independent fair games** (0.75 min): Present the original two assumptions without the task competing for attention.<br>**S02b2 — Question — entropy of the full outcome** (0.75 min): Preserve the exact task and distinguish X from winner/duration. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 61. S03, p4, L120: Which Strings Are Possible? | **S03a — Which series have finished?** (1.5 min): Show the valid examples and highlight their final winning game.<br>**S03b — Which strings are not outcomes?** (1.5 min): Contrast post-stop and unfinished strings; not every seven-bit string is supported. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 62. S05, p6, L153: Group Outcomes by Length | **S05a — Group by the observed length** (1 min): Reveal the existing groups for n = 4,5,6,7.<br>**S05b — Length is a counting device** (1 min): Explain what N forgets and why the target remains H(X). | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 63. S06, p7, L167: Count Valid Endings | **S06a — Fix who wins the last game** (2 min): Explain the factor two and three earlier wins.<br>**S06b — Choose the earlier winning positions** (2 min): Derive the binomial count, then show the existing totals. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 64. S07, p8, L183: Compute the Duration Law | **S07a — Multiply count by sequence probability** (1.5 min): Derive the duration mass for a generic n.<br>**S07b — Check the four duration probabilities** (1.5 min): Populate the existing table and verify normalization. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 65. S08, p9, L196: A Length-$n$ Outcome Has $n$ Bits | **S08a — One sequence of length n has n bits** (1.5 min): Derive its probability and surprisal from independent games.<br>**S08b — One sequence is not a whole length group** (1.5 min): Contrast the existing four/seven-game examples with P(N = 7). | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 66. S09, p10, L208: Entropy Equals Expected Duration | **S09a — Group the entropy sum by length** (2 min): Show the regrouping explicitly before simplifying.<br>**S09b — Recognize expected duration** (2 min): Substitute the previously computed duration law to get E[N]. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 67. S11, p12, L226: Why the Simpler Answers Fail | **S11a — Winner-only entropy answers another question** (1 min): Show the one-bit experiment and missing information.<br>**S11b — Seven games always answers another question** (1 min): Show the seven-bit experiment and why it includes games never played.<br>**S11c — The stopped full series is the asked object** (1 min): Return to 70 unequal-probability outcomes and 93/16 bits. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |

### problems03-run-length-coding.html

File: `courses/infotheory/lectures/01-entropy-lossless/problems03-run-length-coding.html` and paired `problems03-run-length-coding-note.html`. Baseline 14 pages; planned sequence about 23 pages, not a cap.

| Item / current anchor | Replacement steps: ID — title / target time / required point-exhibit | Reason |
|---|---|---|
| 68. S02, p2, L84: Recall: The Source and Its Runs | **S02a — Recall the run distribution** (1 min): Show the strip and established two-bit run entropy.<br>**S02b — The full object includes the first bit** (1 min): Define the tuple and agreed run count before the coding question. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 69. S03, p3, L102: Question: Code One Run | **S03a — Question — give a prefix code** (1 min): Preserve the first task and historical provenance.<br>**S03b — Question — show its optimal mean length** (1 min): Preserve the second task and infinite-support requirement; no answer revealed. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 70. S05, p5, L134: Unary Coding Attains Entropy | **S05a — Unary codewords terminate at leaves** (1.5 min): Show the code tree and prefix property.<br>**S05b — Its average length reaches entropy** (1.5 min): Compute the mean and invoke the existing lower bound. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 71. S06, p6, L168: Question: Code Ten Runs | **S06a — Question — entropy of ten runs and the first bit** (1.5 min): Preserve exact part (c) and tuple diagram.<br>**S06b — Question — an optimal uniquely decodable code** (1.5 min): Preserve exact part (d) separately. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 72. S08, p8, L199: The Tuple Carries 21 Bits | **S08a — The run event fixes one extra change** (1.5 min): Explain the exact fair-bit event behind the product law; preserve the boundary-change distinction.<br>**S08b — Independence gives 21 bits** (1.5 min): Derive product-form independence and sum the component entropies. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 73. S09, p9, L208: A Matching Code Is Optimal | **S09a — Read the matching bitstream** (1.5 min): Send the initial bit, then ten unary codewords; explain exact decoding.<br>**S09b — The matching mean proves optimality** (1.5 min): Compute 21 expected bits and compare with tuple entropy. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 74. S10, p10, L225: Question: What Is Compressed? | **S10a — Question — expected represented length** (1 min): Preserve part (e) and the input-symbol unit.<br>**S10b — Question — does the code beat entropy?** (1 min): Preserve part (f); keep the distinction as a task, not an early solution. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |
| 75. S12, p13, L265: The Code Does Not Beat Entropy | **S12a — The code meets the entropy bound** (1 min): Isolate 21 expected code bits = tuple entropy.<br>**S12b — Twenty counts symbols, not uncertainty** (1 min): Contrast expected source length and ratio of expected totals.<br>**S12c — The stopped string has the same entropy** (1 min): Explain the tuple/string bijection and why its entropy is 21, not 20. | Separate distinct reasoning or reading tasks; retain the same group budget and facts |

## Package boundaries and shared surfaces
- **P1:** L01 main/note, its local checks only as needed for new IDs/pacing and reused examples. Implement new S38–S40 before finalizing the application flow.
- **P2:** L02 main/note and its local ID/pacing checks; retain the strict rate cases, existing proofs and the source/model/coder boundary.
- **P3:** L03 main/note and its local checks; complete model context before the published figure sequence. S28a moves before S27a/b, S28b/c remain afterward; report this move explicitly. Do not alter source figure data.
- **P4:** all three problem main/note pairs, local problem checks. Keep original source wording when labelled verbatim, mark continuations, and preserve existing student-work time. Do not reveal a later solution during a work pause just because its frame is now separate.
- **P0:** integrate sequentially within this released folder, update Contents, note TOCs, page/ID maps, footer counts, actual per-article time sums, leaf/source/proof pointers and the course/root references that point to changed lines. Refresh cumulative inventory from actual counts. No false “approved” label for changed content before review. Layouts/counts are slides' decision within this spec; source/scope/time changes require a plan issue.

**Allowed:** this topic's six main decks/six notes, its OUTLINE and local checks/provenance/assets needed by these exposition changes; scoped `OUTLINE.md`, `courses/infotheory/OUTLINE.md`, `courses/infotheory/lectures/OUTLINE.md` pointer/count/status updates; this child's record plus the current parent records/plan-v6. Preserve empirical assets unless a necessary readability handling change is documented. Do not touch other topic teaching, backup, canonical notes/exams/overleaf, shared reference or repository scripts. Do not rewrite earlier frozen plans/work/reviews.

## Checks and handoff
- Review every one of the six decks, not just added slides, against C24/C26. Work report gives each numbered item disposition and an additional-split map if needed.
- Report old ID/page→new ID/page (including S28a's move), per-deck counts, note correspondence, section and total timings. Each group sum above is binding unless a timing issue is returned; output page counts are targets.
- Re-run all four existing numerical suites (L1, L2, L3, problems) without weakening mathematical assertions; update only count/ID/pacing expectations necessitated by changes. Twelve HTML lints; all changed outline semantic pointers; source footers; local references.
- Inspect every main page live and in the print output as appropriate, plus paired-note usability at narrow width. Report what was actually inspected, not lint as a substitute for a render. Black-line review uses visible prose, not HTML source-line counts.
- Submit exact pushed **work-r1.md** on `2026-12-23-infotheory-w01-w03-clarity`. First review has independent content/source and rendered-readability passes. Medium maximum two review rounds; no automatic third round. No later-folder drafting, parent fast-forward, new PR or merge until the relevant next order.

## Baseline page / ID / title map

### `lecture01-entropy-loss.html`

| Page | ID | Slide div line | Title |
|---|---|---|---|
| 1 | S01 | 82 | Entropy andPrediction Loss |
| 2 | S02 | 101 | Contents |
| 3 | S03 | 133 | A Predictor Spends Information |
| 4 | S04 | 171 | Uncertainty |
| 5 | S05 | 179 | Rare Outcomes Cost More |
| 6 | S06 | 219 | Entropy Averages Surprise |
| 7 | S07 | 257 | A Biased Coin Carries About 0.811 Bits |
| 8 | S08 | 287 | Binary Entropy Peaks at Balance |
| 9 | S09 | 326 | Zero Entropy Means Certainty |
| 10 | S10 | 364 | Independent Surprises Add |
| 11 | S11 | 397 | Mismatch |
| 12 | S12 | 405 | Uniform Prediction Wastes Structure |
| 13 | S13 | 440 | Cross-Entropy Prices Outcomes With the Model |
| 14 | S14 | 459 | KL Divergence Measures Mismatch |
| 15 | S15 | 491 | Zero Assigned Probability Is Fatal |
| 16 | S16 | 528 | Cross-Entropy Splits Exactly |
| 17 | S17 | 538 | Mismatch Costs About 0.189 Bits Here |
| 18 | S18 | 561 | Mismatch Cannot Help on Average |
| 19 | S19 | 589 | Recall: Jensen's Inequality |
| 20 | S20 | 628 | Gibbs' Inequality |
| 21 | S21 | 643 | Proof: Average the Likelihood Ratio |
| 22 | S22 | 653 | Proof: Identify Equality |
| 23 | S23 | 675 | Uniform Maximizes Finite Entropy |
| 24 | S24 | 710 | Prediction Metrics |
| 25 | S25 | 718 | Data Loss Estimates an Expectation |
| 26 | S26 | 733 | Contexts Change Predictive Probabilities |
| 27 | S27 | 751 | Perplexity Exponentiates Average Loss |
| 28 | S28 | 777 | Bits and Nats Differ by a Constant |
| 29 | S29 | 809 | Compare the Same Evaluation Task |
| 30 | S30 | 828 | What OpenAI Measured |
| 31 | S31a | 843 | Held-Out Log-Perplexity Fell Overall |
| 32 | S31b | 854 | 2022–2025: Loss Fell, Not With Every Model |
| 33 | S31c | 865 | From GPT-5 On, Each Model Scored Lower |
| 34 | S32 | 876 | Prediction Loss Is Not Intelligence |
| 35 | S33 | 899 | Perplexity Has a Logarithmic Price |
| 36 | S34 | 936 | A Probability Model Needs a Coder |
| 37 | S35 | 958 | Two Compression Tasks Differ |
| 38 | S36 | 980 | The Prediction-Cost Identity |
| 39 | S37 | 997 | $\mathrm{CE} = H + D$ |

### `lecture02-lossless-limits.html`

| Page | ID | Slide div line | Title |
|---|---|---|---|
| 1 | S01 | 60 | Lossless CompressionLimits |
| 2 | S02 | 72 | Contents |
| 3 | S03 | 112 | Prefix Codes |
| 4 | S04 | 120 | What Must Be Recovered? |
| 5 | S05 | 141 | Ambiguity Defeats Compression |
| 6 | S06 | 161 | A Tree Makes Boundaries Visible |
| 7 | S07 | 200 | Lengths Consume Tree Capacity |
| 8 | S08 | 248 | Kraft's Inequality |
| 9 | S09 | 263 | Proof: Count Descendants |
| 10 | S10a | 274 | Proof: Allocate Free Leaves |
| 11 | S10b1 | 286 | Example: Short Codewords Go First |
| 12 | S10b2 | 299 | Example: Greedy Placement Never Runs Out |
| 13 | S11 | 312 | Unique Decoding Also Obeys Kraft |
| 14 | S12 | 326 | Proof: Count Concatenations |
| 15 | S13 | 337 | Proof: Take $k$-th Roots |
| 16 | S14 | 347 | Entropy Bounds |
| 17 | S15 | 355 | Normalize the Length Budget |
| 18 | S16 | 366 | No Uniquely Decodable Code Beats Entropy |
| 19 | S17 | 380 | Shannon Lengths Fit |
| 20 | S18 | 390 | Rounding Costs Under One Bit |
| 21 | S19 | 401 | Dyadic Probabilities Attain Entropy |
| 22 | S20 | 445 | Blocks Amortize Rounding |
| 23 | S21 | 458 | Typicality |
| 24 | S22 | 466 | Typical Is Not Most Probable |
| 25 | S23 | 505 | The AEP Follows From Averaging |
| 26 | S24 | 519 | Proof: Apply the WLLN |
| 27 | S25 | 531 | Define a Typical Set |
| 28 | S26 | 542 | Typical Strings Carry Nearly All Mass |
| 29 | S27 | 552 | Typical Strings Have Controlled Size |
| 30 | S28 | 562 | Most Mass Also Needs Many Strings |
| 31 | S29 | 572 | Operational Coding Theorem |
| 32 | S30 | 580 | Fix the Coding Experiment |
| 33 | S31 | 601 | The Entropy Threshold |
| 34 | S32 | 615 | Proof: Index the Typical Set |
| 35 | S33 | 653 | Proof: Atypical Strings Absorb Error |
| 36 | S34 | 664 | Proof: Count Successful Typical Strings |
| 37 | S35 | 676 | Proof: Below Entropy, Success Vanishes |
| 38 | S36 | 689 | The Proof Is Covering and Counting |
| 39 | S37 | 703 | Zero Error Is a Different Contract |
| 40 | S38 | 728 | A Limit Is Not an Implementation |
| 41 | S39 | 745 | Entropy Controls Rate, Not Every String |
| 42 | S40 | 760 | Questions? |

### `lecture03-arithmetic-llm.html`

| Page | ID | Slide div line | Title |
|---|---|---|---|
| 1 | S01 | 67 | Arithmetic Codingwith Language Models |
| 2 | S02 | 78 | Contents |
| 3 | S03 | 110 | The Predictor Sets Probabilities, the Coder Makes Bits |
| 4 | S04 | 123 | Conditional Intervals |
| 5 | S05 | 131 | Recall: the Product Rule Factors a Joint Event |
| 6 | S06 | 160 | Any Normalized Predictor Defines a Sequence Probability |
| 7 | S07 | 172 | Log-Loss Adds Along a Sequence |
| 8 | S08 | 189 | Each Symbol Gets Its Conditional Share |
| 9 | S09 | 211 | The Chosen Symbol Fixes Both New Endpoints |
| 10 | S10 | 232 | After $t$ Symbols, Width Equals Prefix Probability |
| 11 | S11 | 248 | A Toy Conditional Predictor, Shared by Both Ends |
| 12 | S12 | 264 | Encode $A$: Keep $[0,3/4)$ |
| 13 | S13 | 281 | Then $B$ After $A$: Keep $[9/16,3/4)$ |
| 14 | S14 | 303 | Then $A$ After $AB$: Width $3/32$ |
| 15 | S15 | 330 | Decoding Rebuilds the Same Partitions |
| 16 | S16 | 344 | Finite Bits |
| 17 | S17 | 352 | An $m$-Bit Prefix Names a Cell of Width $2^{-m}$ |
| 18 | S18 | 382 | Five Bits Encode $ABA$ |
| 19 | S19 | 406 | A Grid Finer Than $w/2$ Always Fits a Cell |
| 20 | S20 | 427 | A Contained Cell With $m\lt\log\tfrac1w+2$ Bits |
| 21 | S21 | 440 | Proof, Part 1: The First Grid Point After $L$ |
| 22 | S22 | 464 | Proof, Part 2: The Whole Cell Fits |
| 23 | S23 | 478 | Disjoint Intervals Give a Prefix-Free Code |
| 24 | S24a | 501 | Expected Length Is Cross-Entropy Plus Under 2 Bits |
| 25 | S24b | 513 | Per Block: Entropy, Plus Mismatch, Plus Under 2 |
| 26 | S25 | 525 | Long Blocks Amortize the Termination Cost |
| 27 | S26 | 535 | Language-Model Compression |
| 28 | S27a | 543 | AIXI Steps 1–2: The Kept Piece Becomes the Next Column |
| 29 | S27b | 552 | AIXI Steps 3–4: The Final Piece Contains b0101010 |
| 30 | S28 | 561 | An LLM Supplies the Conditional Probabilities |
| 31 | S29 | 573 | Lossless Means the Same Bytes Come Back |
| 32 | S30 | 585 | Both Ends Must Compute Identical Probabilities |
| 33 | S31 | 597 | Real Coders Pay for Finite Precision |
| 34 | S32 | 609 | Model Storage Changes the Total Cost |
| 35 | S33a | 622 | Lower Is Better: Held-Out Log-Perplexity Fell Overall |
| 36 | S33b | 630 | Lower Log-Loss Means a Shorter Ideal Code |
| 37 | S34 | 644 | This Compresses the Data, Not the Model |
| 38 | S35 | 655 | Prediction Becomes a Bitstream |
| 39 | S36 | 666 | Questions? |

### `problems01-entropy.html`

| Page | ID | Slide div line | Title |
|---|---|---|---|
| 1 | S01 | 70 | Entropy Problem Session |
| 2 | S02 | 82 | Finite Source |
| 3 | S03 | 90 | Question: Six-Symbol Entropy |
| 4 | S04 | 106 | Solve: Collect the Contributions |
| 5 | S05 | 122 | Solution: The Weighted Sum |
| 6 | S06 | 136 | The Answer Is 31/16 Bits |
| 7 | S07 | 150 | Run-Length Source |
| 8 | S08 | 158 | Question: Entropy of a Run |
| 9 | S09 | 176 | Solve: Identify the Law |
| 10 | S10 | 217 | Solution: Geometric Probabilities |
| 11 | S11 | 232 | Solution: Entropy Is a Series |
| 12 | S12 | 245 | The Run Carries 2 Bits |
| 13 | S13 | 259 | Always Identify the Random Object |
| 14 | S14 | 281 | Questions? |

### `problems02-stopped-sequences.html`

| Page | ID | Slide div line | Title |
|---|---|---|---|
| 1 | S01 | 76 | Entropy of a Stopped Sequence |
| 2 | S02a | 88 | Question: The World Series |
| 3 | S02b | 104 | Question (continued): Assumptions and Task |
| 4 | S03 | 120 | Which Strings Are Possible? |
| 5 | S04 | 136 | Try the Problem |
| 6 | S05 | 153 | Group Outcomes by Length |
| 7 | S06 | 167 | Count Valid Endings |
| 8 | S07 | 183 | Compute the Duration Law |
| 9 | S08 | 196 | A Length-$n$ Outcome Has $n$ Bits |
| 10 | S09 | 208 | Entropy Equals Expected Duration |
| 11 | S10 | 217 | The Answer Is 93/16 Bits |
| 12 | S11 | 226 | Why the Simpler Answers Fail |
| 13 | S12 | 239 | Use Probabilities of the Right Object |
| 14 | S13 | 256 | Questions? |

### `problems03-run-length-coding.html`

| Page | ID | Slide div line | Title |
|---|---|---|---|
| 1 | S01 | 72 | Run-Length Coding and an Entropy Claim |
| 2 | S02 | 84 | Recall: The Source and Its Runs |
| 3 | S03 | 102 | Question: Code One Run |
| 4 | S04 | 118 | Try a Code |
| 5 | S05 | 134 | Unary Coding Attains Entropy |
| 6 | S06 | 168 | Question: Code Ten Runs |
| 7 | S07 | 181 | Try the Tuple |
| 8 | S08 | 199 | The Tuple Carries 21 Bits |
| 9 | S09 | 208 | A Matching Code Is Optimal |
| 10 | S10 | 225 | Question: What Is Compressed? |
| 11 | S11a | 240 | Solve: Expected Represented Length |
| 12 | S11b | 252 | Linearity Gives 20 Source Symbols |
| 13 | S12 | 265 | The Code Does Not Beat Entropy |
| 14 | S13 | 285 | Questions? |
