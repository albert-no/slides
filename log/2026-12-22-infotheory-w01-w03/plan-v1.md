# Folder 1 work order: entropy, prediction and lossless compression

## Summary and authorization
This implements the approved W1–W3 argument: **a predictor assigns probabilities; entropy measures intrinsic uncertainty; KL measures mismatch; coding theorems set limits; arithmetic coding turns conditional predictions into a reversible bitstream.** Albert authorized build in C16–C22. The lecture/proof depth stays rigorous, but mandatory teaching targets are **90 minutes per lecture and 40 minutes per problem session**, not the older120/60-minute script. Repeated examples and peripheral theorems are cut rather than sped through.

- Job/branch: `2026-12-22-infotheory-w01-w03`.
- Parent coordination: `../2026-12-22-infotheory-14week-refactor/plan-v4.md` (complete; its six-folder sequence/integration/limit-recovery protocol applies).
- Frozen baseline: `0f511326363c1080354ebb4b16b13ce89b329de5`.
- Audience: AAI5016 master's students; probability, expectations, independent variables, elementary sums/calculus and WLLN. No prior coding/MI course assumed.
- Mode: rigorous; intuition → qualified theorem → main proof → worked application. Main proofs below are not relegated to notes. Instructor notes expand the displayed steps.
- Only first-folder slides are released. Initial archive and six-folder OUTLINE scaffolding are allowed; do not draft later-folder decks.

## Deliverable files
All six decks below live in `courses/infotheory/lectures/01-entropy-lossless/`, with a matching `<stem>-note.html`, plus leaf `OUTLINE.md` and locally scoped `figures/` assets as needed.

| Week | Lecture (90-minute target) | Problem session (40-minute target) |
|---|---|---|
| 1 | lecture01-entropy-loss.html | problems01-entropy.html |
| 2 | lecture02-lossless-limits.html | problems02-stopped-sequences.html |
| 3 | lecture03-arithmetic-llm.html | problems03-run-length-coding.html |

One lecture and one session per week; not one lecture/session per topic folder. The remaining scheduled30/20 minutes are headroom for questions, transitions and variable student pace. Do not fill them with required new material. Counts/layouts are targets, never reasons to shrink type or rush proofs.

## Baseline page/title map and continuity
Paths below are relative to `courses/infotheory/lectures/`; page numbers count actual `.slide` elements, not `.slide-num`. All locators refer to the frozen SHA.

| Baseline file | Page / title / line | Reuse decision and new destination |
|---|---|---|
| 01-entropy/entropy1-entropy-kl.html | p5–9 information/entropy, lines97–149; p10 binary example line151 | adapt definitions and example into lecture01 |
| same | p15 independence, line205; p18–22 entropy properties/Jensen, lines252–303 | retain independence and Jensen tools; derive finite maximum through KL |
| same | p33–43 wrong codebook/KL/Gibbs/mismatch, lines439–569 | lecture01 proof core; isolate support/equality conditions |
| same | p23–26 concavity; p31 recursive identity; p45–48 log-sum/convexity/Pinsker | omit from required core, preserve originals in backup |
| 02-lossless/lossless1-codes.html | p4–9 setup/prefix tree, lines71–156; p13–19 Kraft/McMillan/lower bound, lines212–283 | adapt lecture02, retain main proofs |
| same | p21–27 Shannon code/bounds/mismatch, lines292–385; p39 block coding line510 | lecture02; mismatch formal identity already established, use Recall |
| same | p29–37 Huffman/optimality, lines394–500 | omit full algorithm/optimality unit; no problem requires it |
| same | p38 skewed example, line502 | do not reuse erroneous Shannon mean; E20 correction applies if mentioned |
| 02-lossless/lossless2-aep-arithmetic.html | p4–14 AEP, lines71–184; p16–24 source theorem, lines193–295 | lecture02: IID WLLN/AEP and both coding directions |
| same | p28–32 interval/encode/decode, lines322–385 | lecture03: adapt to explicitly conditional toy model |
| same | p34–36 length lemma/theorem, lines394–422 | lecture03: replace invalid proof step with E30 dyadic-cell construction |
| 02-lossless/lossless3-markov-universal.html | entire deck | backup only; no entropy-rate/universal/LZ prerequisites |
| archived midterm24/25/26.tex | exact subparts in E29 | selected original problems with new stepwise worked solutions |

**Prerequisites:** lecture01 defines tuple entropy only to prove independent additivity, not the general conditional-entropy/MI chain rule. lecture02 recalls KL/Gibbs, proves prefix/UD bounds and IID source coding. lecture03 defines the probability chain rule and conditional predictive tables directly; general MI remains in the later topic. Countable finite-entropy sums used by the geometric-run problems are explicitly allowed; no countable-alphabet uniform-maximum claim.

## Slide-spec conventions (apply to every row)
- Every row names one slide, a point, an exhibit/main content, evidence, target minutes, layout vocabulary and an acceptance check. All required mathematical content/assumptions/provenance are **must**; proposed wording/layout is **prefer**, except where a correction is essential. slides decides exact visual implementation and may split a row into steps, preserving teaching time and point.
- IDs are file-local, addressed as `file#S01`; do not renumber them after first assignment. Split S07 → S07a/S07b; add new slides at next free ID with mapped position. New drafts have no baseline slide IDs: create the initial draft, then a separate **ID-only commit** adding IDs to its slides and matching note articles without content changes; report both the draft and ID-only SHAs before review. Archived originals are moved, not substantively edited/renumbered.
- `Main/exhibit` is what students must see, not a note-only requirement. A diagram, paper figure, curve, worked example or proof block is an exhibit; bullet-only filler is not.
- **Notes for every row:** message → explanation → details/sources; include full worked algebra/solution, source location, assumptions, units, and instructor timing. The acceptance column adds slide-specific note requirements. Structural notes may be short. No separate tech deck is planned: this is rigorous mode.
- Layout names are DS components only; no markup/CSS/font/pixel prescriptions. Every content slide has its point explicitly if not already a takeaway title. Finding titles state outcomes. Structural slides use the indicated title/contents/divider/closer components.
- The lecture titles/contents/divider names must form the argument on their own. No “next week/as we saw/see lecture…” on teaching slides. Recall the fact itself. Course-map/filenames/outlines may carry week indices.
- Named source E IDs refer to this job's evidence.md. Source equations are authoritative; old slides are not automatically correct. E20/E30 are mandatory corrections. The chosen OpenAI plot is source-reported evidence, not proof of intelligence or an invitation to add unrelated claims from that article.

## Lecture 1 — Entropy, divergence and prediction loss
Sections: Uncertainty → Mismatch → Prediction metrics. Uses E02, E22, E31. Preserve Gibbs and finite-maximum proofs. Omit full concavity/log-sum/Pinsker and redundant axiomatic derivations.
| ID | Proposed title / point | Main content and exhibit (must) | Evidence | Min | Layout (prefer) | Acceptance / note detail |
|---|---|---|---|---:|---|---|
| S01 | **Entropy and prediction loss**. Probabilistic prediction has a measurable information cost. | Title and one predictor→probability→loss motif. | E02/E22 | 0.5 | title-slide | Audience and topic, no unsupported capability claim. |
| S02 | **Contents**. Uncertainty, mismatch and evaluation form one chain. | Three-section map matching dividers. | E02/E22 | 1 | toc-list | Names match sections exactly. |
| S03 | **A predictor spends information**. Assigning little probability to the observed token is costly. | One toy next-token distribution; observed token highlighted and -log2 q(x). | E31 | 3 | diagram-flow | Motivates a loss without pretending an actual file has been encoded. |
| S04 | **Uncertainty**. Average surprise depends on the source. | Section divider. | E02 | 0.5 | section-slide | First contents entry. |
| S05 | **Rare outcomes cost more**. Surprisal is logarithmic and additive for independent events. | s(p)=-log2 p with p=1,1/2,1/4 annotations. | E02 | 2 | math-block | Bits/base2 and impossible-event limit are explicit; no axiomatic uniqueness proof promised. |
| S06 | **Entropy averages surprise**. H(p) is expected source surprisal. | H(X)=sum p(x)log2(1/p(x)); labelled probability bars. | E02 | 3 | math-block | 0log0=0; countable sums only when well-defined, finite examples here. |
| S07 | **A biased coin carries less**. The p=1/4 coin has entropy about 0.811 bits. | Two-symbol contribution calculation with exact H_b(1/4). | E31 | 3 | math-block | Probabilities and units visible; arithmetic in notes. |
| S08 | **Binary entropy peaks at balance**. A fair binary source has maximum uncertainty. | H_b(p) curve, endpoints0, midpoint1, pointp=1/4. | E02/E31 | 2 | cols | Original curve evaluated from formula; axes and maximum agree. |
| S09 | **Zero entropy means certainty**. For a discrete source H=0 iff one outcome has probability 1. | Nonnegative terms proof and concentrated pmf. | E02 | 2 | math-block | Do not extend to differential entropy. |
| S10 | **Independent surprises add**. Independent tuples have additive entropy. | p(x,y)=p(x)p(y) implies H(X,Y)=H(X)+H(Y). | E02 | 3.5 | math-block | Tuple is just another discrete outcome; no unintroduced conditional-entropy identity. |
| S11 | **Mismatch**. A predictor may disagree with the source. | Section divider. | E02 | 0.5 | section-slide | Second contents entry. |
| S12 | **Uniform prediction wastes structure**. A uniform predictor ignores a biased source. | p=(3/4,1/4), q=(1/2,1/2) paired probability bars. | E31 | 2 | grid-2 | Clearly separates sourcep from predictorq. |
| S13 | **Cross-entropy measures prediction cost**. Evaluate q using samples drawn from p. | CE(p,q)=E_p[-log2 q(X)]. | E02/E31 | 3 | math-block | Expectation belongs to p, not q; ideal cost not yet rounded code length. |
| S14 | **KL measures mismatch**. KL averages the log probability ratio. | D(p||q)=sum p log2(p/q), with p andq roles marked. | E02 | 3 | math-block | Direction/order explicit; do not call it a metric. |
| S15 | **Zero assigned probability is fatal**. If q=0 where p>0, cross-entropy and KL are infinite. | A missed-support probability bar and divergent loss. | E02 | 2 | cols | Zero-probability terms under p are handled separately. |
| S16 | **Cross-entropy splits exactly**. Prediction cost equals intrinsic uncertainty plus mismatch. | Add/subtract logp to derive CE=H+D. | E02 | 3 | math-block | Main slide contains algebra, not only identity; no integer rounding equality. |
| S17 | **Mismatch costs about 0.189 bits**. The uniform predictor pays1 bit rather than0.811. | Worked H=0.811278, CE=1, D=0.188722. | E31 | 2 | math-block | Rounded values sum consistently; synthetic example label. |
| S18 | **Mismatch cannot help on average**. Individual log ratios vary, but expected mismatch is nonnegative. | Signed two-outcome contributions plus target D>=0. | E02 | 2 | cols | No false claim of pointwise nonnegativity. |
| S19 | **Recall Jensen's inequality**. Convexity moves an expectation outside -log. | Convex -log curve and Jensen statement. | E02 | 2 | math-block | Strict convexity/equality described in note. |
| S20 | **Gibbs' inequality**. D(p||q)>=0, with equality exactly p=q. | Qualified theorem for discrete pmfs and support. | E02 | 2 | card | Infinite case acknowledged, finite-support proof follows. |
| S21 | **Proof: average the likelihood ratio**. Jensen reduces KL to mass assigned on p's support. | D=E_p[-log2(q/p)]>=-log2 sum_{p>0}q>=0. | E02 | 5 | math-block | Do not silently replace sum over support by1 when q has extra support. |
| S22 | **Proof: identify equality**. Both Jensen and support-mass steps must be tight. | Constant q/p on support plus full mass implies p=q. | E02 | 4 | math-block | Equality and q=0 cases accounted for in main/notes. |
| S23 | **Uniform maximizes finite entropy**. For m outcomes, H(p)<=log2 m. | Use uniformu and D(p||u)=log2 m-H(p). | E02 | 3 | math-block | Equality iff uniform; no uniform law on infinite support. |
| S24 | **Prediction metrics**. Evaluation makes the information cost observable. | Section divider. | E22 | 0.5 | section-slide | Third contents entry. |
| S25 | **Data loss estimates an expectation**. Empirical average and population cross-entropy are distinct. | Dataset average -1/N sum log2 q(x_i) beside CE definition. | E02 | 3 | math-block | Do not assert an empirical sample obeys population comparisons exactly. |
| S26 | **Contexts change predictive probabilities**. Next-token loss scores each observation given its prefix. | Token strip with q(x_t|x_<t), then averaged log-loss. | E21 | 3 | diagram-flow | Model is fixed during evaluation; chain-product proof belongs to lecture03. |
| S27 | **Perplexity exponentiates average loss**. Base2 loss h corresponds to perplexity2^h. | Perplexity definition and inverse h=log2 PPL. | E22/E31 | 4 | math-block | Use same averaging/normalization; not an arithmetic mean of per-token perplexities. |
| S28 | **Bits and nats differ by scale**. Log base changes the loss unit, not model ranking. | h_bits=h_nats/ln2 and PPL=exp(h_nats)=2^h_bits. | E02 | 3 | math-block | Do not assign a base to OpenAI's plot without verifying its source metadata. |
| S29 | **Compare the same evaluation task**. Dataset, tokenizer and normalization define the metric. | Evaluation contract: corpus, split, tokenizer, unit and context policy. | E21/E22 | 3 | diagram-flow | No cross-tokenizer bits-per-token ranking as universal compression comparison. |
| S30 | **What OpenAI measured**. The reported trajectory uses a fixed held-out internal-code snapshot. | Source/date/setup panel introducing the actual plot. | E22 | 2 | card | Source scope explicit, no private-data access implied. |
| S31 | **Held-out prediction loss fell**. The original chart reports lower loss across the displayed models. | Genuine opening chart from OpenAI's Perplexity and Intelligence; full-width figure with axes/encoding key. | E22 | 4 | cols | Inspect source figure at render size; no invented coordinates, relabelled log base or fabricated plot. Note provenance and comparison limits. |
| S32 | **Prediction loss is not intelligence**. One evaluation metric does not certify all downstream capabilities. | Boundary diagram separating held-out log-loss from task performance/post-training. | E22 | 3 | diagram-flow | Present as limitation, not a theorem equating a threshold with intelligence. |
| S33 | **Perplexity has a logarithmic price**. Toy losses2 and1.5 bits/token correspond to PPL4 and sqrt8. | Two values and delta0.5 ideal bits/token on identical tokens. | E31 | 3 | math-block | Explicitly illustrative; not a conversion of the OpenAI chart. |
| S34 | **A probability model needs a coder**. Probabilities determine ideal lengths, not a standalone file. | Predictor→coder→bitstream and mirrored decoder. | E21 | 3 | diagram-flow | Shared model/framing overhead still required. |
| S35 | **Two compression tasks differ**. Encoding text is not quantizing model weights. | Text→reversible bits contrasted with weights→approximate weights. | E21 | 2 | grid-2 | This folder teaches the first operation only. |
| S36 | **The prediction-cost identity**. Entropy, divergence and observed loss serve different roles. | Single recap CE=H+D with empirical loss and PPL annotations. | E02/E22 | 2 | math-block | One global recap; no second summary table. |
| S37 | **Questions**. Close the lecture. | Closer. | E02 | 0.5 | end-slide | No new content or cross-week pointer. |

## Lecture 2 — Lossless limits
Sections: Prefix codes → Entropy bounds → Typicality → Operational coding theorem. Full selected proofs: Kraft necessity/sufficiency, McMillan, entropy bound, Shannon construction, IID AEP and source-coding achievability/converse. No full Huffman algorithm proof, universal/Markov theory or Fano detour.

| ID | Proposed title / point | Main content and exhibit (must) | Evidence | Min | Layout (prefer) | Acceptance / note detail |
|---|---|---|---|---:|---|---|
| S01 | **Lossless compression limits**. Entropy governs both variable-length and block coding. | Title. | E03 | 0.5 | title-slide | Scheduled2h/authored90min in notes only. |
| S02 | **Contents**. Prefix codes, entropy bounds, typicality and coding form the proof chain. | Four-section map. | E03 | 1 | toc-list | Divider names agree. |
| S03 | **Prefix codes**. Unambiguous decoding constrains lengths. | Section divider. | E03 | 0.5 | section-slide | No Huffman survey promised. |
| S04 | **What must be recovered?**. A code must identify the original symbol sequence. | Encoder/bitstream/decoder diagram and expected lengthL. | E03 | 2 | diagram-flow | Distinguish per-symbol variable length from later fixed block rate. |
| S05 | **Ambiguity defeats compression**. Short codewords are useless if concatenations collide. | A concrete non-UD concatenation collision contrasted with a prefix code. | E03 | 2 | grid-2 | Verify collision; define uniquely decodable and prefix-free accurately. |
| S06 | **A tree makes boundaries visible**. Prefix codewords occupy leaves rather than ancestors. | Binary tree for a small dyadic source. | E03 | 2 | cols | No selected codeword is an ancestor of another. |
| S07 | **Lengths consume tree capacity**. A lengthell codeword occupies a fraction2^-ell. | Common-depth leaf-budget picture. | E03 | 2 | cols | Visual corresponds exactly to claimed fractions. |
| S08 | **Kraft's inequality**. Binary prefix lengths exist iff their Kraft sum is at most1. | Finite integer-length theorem. | E03 | 2 | card | Degenerate one-symbol case handled in notes; distinct positive-probability outcomes. |
| S09 | **Proof: count descendants**. Prefix-free codewords block disjoint leaves. | sum 2^(L-ell_i)<=2^L. | E03 | 3 | math-block | Common-depth setup and disjointness explicit. |
| S10 | **Proof: allocate free leaves**. Kraft capacity makes sorted greedy placement succeed. | Sorted lengths and remaining-capacity argument/tree. | E03 | 6 | math-block | Explain why enough available depth-ell nodes exist; not merely assert greedy success. |
| S11 | **Unique decoding also obeys Kraft**. Allowing delayed decoding cannot evade the length constraint. | McMillan theorem plus T=sum2^-ell setup. | E03 | 2 | card | Do not claim every UD code is prefix-free. |
| S12 | **Proof: count concatenations**. Unique decoding bounds each total-length multiplicity. | T^k=sum_m A_m2^-m and A_m<=2^m. | E03 | 4 | math-block | A_m counts k-tuples, length range bounded by k ell_max. |
| S13 | **Proof: take kth roots**. Polynomially many total lengths force T<=1. | T^k<=k ell_max, then kth-root limit. | E03 | 2 | math-block | Countable-code extension is in notes via finite subsets, needed for geometric exercise. |
| S14 | **Entropy bounds**. Kraft turns lengths into a probability comparison. | Section divider. | E03 | 0.5 | section-slide | Second section. |
| S15 | **Normalize the length budget**. Dyadic lengths define an auxiliary pmf. | T<=1 and r_i=2^-ell_i/T. | E03 | 2 | math-block | r is auxiliary, not the source distribution. |
| S16 | **No uniquely decodable code beats entropy**. The mean-length gap is a KL plus unused capacity. | L-H=D(p||r)-log2 T>=0. | E03 | 4 | math-block | Full algebra and equality conditions in notes; countable finite-H/L case stated. |
| S17 | **Shannon lengths fit**. Rounding -logp upward satisfies Kraft. | ell_i=ceil(-log2 p_i), sum2^-ell_i<=sum p_i=1. | E03 | 3 | math-block | Existence comes from Kraft, not from rounding probabilities into an arbitrary code. |
| S18 | **Rounding costs under one bit**. Shannon coding gives H<=L<H+1. | Termwise ceiling inequality, then expectation. | E03 | 2 | math-block | Strict upper bound and units; H+1 is not a lower limit. |
| S19 | **Dyadic probabilities attain entropy**. p=(1/2,1/4,1/8,1/8) admits lengths1,2,3,3. | Code tree and H=L=1.75 bits calculation. | E03 | 3 | cols | Codeword choices and mean verified; do not reuse erroneous skewed example. |
| S20 | **Blocks amortize rounding**. IID n-symbol Shannon coding costs under1/n extra bits per symbol. | nH<=E ell(X^n)<nH+1, divide byn. | E03 | 3 | math-block | Zero-error variable-length result; not the fixed-length small-error theorem. |
| S21 | **Typicality**. Most mass occupies roughly2^(nH) sequences. | Section divider. | E03 | 0.5 | section-slide | Third section. |
| S22 | **Typical is not most probable**. A biased source's likely type differs from its single likeliest string. | Bernoulli1/4 count distribution and all-zero contrast. | E31 | 2 | cols | 0.811278 versus0.415037 surprisal rates; no misleading equiprobability claim. |
| S23 | **The AEP follows from averaging**. IID normalized log probability converges in probability to H. | Finite-alphabet AEP statement. | E03 | 2 | card | Positive-probability support; finite entropy; no stationary-process generalization. |
| S24 | **Proof: apply WLLN**. Sequence log probability is an average of IID surprises. | -1/n log p(X^n)=1/n sum[-log p(X_i)] → H. | E03 | 4 | math-block | Identify the IID random variables and their expectation. |
| S25 | **Define a typical set**. Typical strings have normalized surprisal nearH. | A_epsilon^(n) definition and two-sided probability interval. | E03 | 2 | math-block | epsilon is in bits per symbol; original inequality convention consistent. |
| S26 | **Typical strings carry nearly all mass**. AEP makes P(T) tend to1. | Probability-of-deviation statement → P(T)>=1-delta_n. | E03 | 2 | math-block | delta_n→0 distinguished from fixedepsilon. |
| S27 | **Typical strings have controlled size**. Individual probability bounds give a cardinality upper bound. | 1>=sum_T p>=|T|2^-n(H+epsilon). | E03 | 2 | math-block | Inequality directions checked. |
| S28 | **Most mass also needs many strings**. The per-string upper bound yields the matching lower size bound. | 1-delta_n<=sum_T p<=|T|2^-n(H-epsilon). | E03 | 2 | math-block | Lower bound contains mass factor1-delta_n. |
| S29 | **Operational coding theorem**. A rate aboveH covers typical mass; a rate belowH cannot. | Section divider. | E03 | 0.5 | section-slide | Fourth section. |
| S30 | **Fix the coding experiment**. An n-block code has at most2^(nR) reconstructions. | Finite message set, encoder, decoder, block errorP_e diagram. | E03 | 2 | diagram-flow | Fixed-length versus variable-length distinction explicit. |
| S31 | **The entropy threshold**. For IID finite-alphabet sources R>H allows P_e→0; R<H forces P_e→1. | Qualified theorem, excluding unclaimed boundaryR=H. | E03 | 2 | card | No lossless zero-error fixed-rate claim atH. |
| S32 | **Proof: index the typical set**. Distinct typical strings receive distinct message indices. | Injection diagram and rate margin H+epsilon<R. | E03 | 4 | cols | For sufficiently largen, ceiling/framing fit in message budget. |
| S33 | **Proof: atypical strings absorb error**. Only the low-mass complement can fail. | P_e<=P(T^c)→0; encode atypical inputs to a designated index. | E03 | 2 | math-block | No claim all inputs are decoded correctly. |
| S34 | **Proof: count successful typical strings**. At most2^(nR) typical strings can be decoded correctly. | Correct setB intersectT and per-string bound2^-n(H-epsilon). | E03 | 4 | math-block | Do not assume code is injective on all source strings. |
| S35 | **Proof: below entropy success vanishes**. P_success<=P(T^c)+2^-n(H-epsilon-R)→0. | Choose0<epsilon<H-R, then limit. | E03 | 4 | math-block | Main proof shows both terms and positive exponent gap. |
| S36 | **The proof is covering and counting**. The two directions use the same typical-set bounds. | Compact labelled inequality chain for achievability and converse. | E03 | 1.5 | math-block | Earned proof recap, no duplicated bullet outline. |
| S37 | **Zero error is a different contract**. Support size constrains fixed-length zero-error coding. | Compare fixed-length zero error, fixed-length vanishing error, variable-length zero error. | E03 | 3 | grid-3 | Finite-support size versus entropy kept distinct; no extra channel-coding unit. |
| S38 | **A limit is not an implementation**. Block-code existence still leaves a practical coding mechanism. | Probability model→length limit→coder question diagram. | E03/E21 | 2 | diagram-flow | No claim exponential codebook is needed by all optimal coders. |
| S39 | **Entropy controls rate, not every string**. Expected and high-probability guarantees differ. | One closing recap of the two operational contracts. | E03 | 1.5 | math-block | No pointwise lower bound ell(x)>=H asserted. |
| S40 | **Questions**. Close the lecture. | Closer. | E03 | 0.5 | end-slide | No new content. |

## Lecture 3 — Arithmetic coding and LLM compression
Sections: Conditional intervals → Finite bits → Language-model compression. E30 replaces the defective old truncation proof. The general coder uses conditional probabilities, not an IID assumption.

| ID | Proposed title / point | Main content and exhibit (must) | Evidence | Min | Layout (prefer) | Acceptance / note detail |
|---|---|---|---|---:|---|---|
| S01 | **Arithmetic coding with language models**. A conditional predictor can drive reversible compression. | Title with predictor/coder motif. | E21 | 0.5 | title-slide | Not model-weight compression. |
| S02 | **Contents**. Conditional intervals, finite bits and LLMs complete the mechanism. | Three-section map. | E21 | 1 | toc-list | Match dividers. |
| S03 | **Predict then encode**. The predictor chooses probabilities; the coder turns them into bits. | Encoder and decoder with identical probability-model boxes. | E21 | 2 | diagram-flow | Same context/ordering/model at both ends. |
| S04 | **Conditional intervals**. Sequence probabilities become nested intervals. | Section divider. | E21 | 0.5 | section-slide | First section. |
| S05 | **Recall conditional probability**. The product rule factors a joint event. | q(x,y)=q(x)q(y|x), then a short prefix example. | E21 | 2 | math-block | Only positive reached contexts used. |
| S06 | **The probability chain rule**. Any normalized autoregressive predictor defines q(x^n)=product q(x_t|x_<t). | Inductive extension of the product rule. | E21 | 3 | math-block | Independence not required; probability rule not yet MI chain rule. |
| S07 | **Log-loss adds along a sequence**. Negative log of that product is summed next-token loss. | -log2 q(x^n)=sum -log2 q(x_t|x_<t). | E21 | 2 | math-block | Per-block versus per-token normalization explicit. |
| S08 | **Allocate probability intervals**. Each symbol gets its conditional share of the current interval. | [L,U), widthw, cumulative-probability partition. | E21 | 3 | cols | Ordered alphabet and half-open boundaries specified. |
| S09 | **The interval update**. The chosen symbol determines both new endpoints. | L'=L+w C(x); U'=L+w[C(x)+q(x|context)]. | E21 | 3 | math-block | DefineC as sum over earlier symbols; no undefined cumulative function. |
| S10 | **The width invariant**. Aftert symbols, interval width equals the assigned prefix probability. | Induction: w_t=w_(t-1)q(x_t|prefix)=q(x_1:t). | E21 | 4 | math-block | All conditional distributions normalized and observed symbol probabilities positive. |
| S11 | **A conditional toy predictor**. Use the same small model at both ends. | Ordered A,B; q(A)=3/4; q(A|A)=3/4; q(A|AB)=1/2; other contexts1/2. | E31 | 2 | card | Illustrative model, not a trained LLM; n=3 agreed. |
| S12 | **Encode the first symbol**. A selects [0,3/4). | Initial interval→A subinterval, visibly labelled. | E31 | 2 | cols | Widths proportional to probabilities. |
| S13 | **Encode the second symbol**. B afterA selects [9/16,3/4). | Nested interval with conditional split. | E31 | 3 | cols | Uses q(B|A)=1/4, not an unconditional probability. |
| S14 | **Encode the third symbol**. A afterAB leaves width 3/32. | Final interval [9/16,21/32), product3/4·1/4·1/2. | E31 | 3 | cols | All endpoints/product exact; no unexplained rounded coordinates. |
| S15 | **Decode the same partitions**. A point inside the final interval identifies ABA recursively. | Decoder selection and prefix updates using the same conditional table. | E31 | 6 | diagram-flow | Decoder does not need the unknown future context; known length stops at3. |
| S16 | **Finite bits**. Transmit a contained binary cell, not an arbitrary real number. | Section divider. | E30 | 0.5 | section-slide | Second section. |
| S17 | **A finite prefix denotes an interval**. An m-bit prefix represents a dyadic cell of width2^-m. | Binary prefixes on [0,1) with one contained cell. | E30 | 2 | cols | Do not confuse a single binary fraction with a self-delimiting file. |
| S18 | **Five bits encode the example**. 10011 selects [19/32,20/32), contained in the ABA interval. | Final interval plus selected cell; ideal3.415 versus actual5 bits. | E31 | 3 | cols | Code decodes toABA under the stated block-length convention. |
| S19 | **Why a short cell always fits**. A grid with cell width at mostw/2 has a cell inside any widthw interval. | Grid/interval containment intuition. | E30 | 2 | cols | Diagram must satisfy exact endpoints, not a hand-positioned false geometry. |
| S20 | **A constructive termination bound**. There exists a contained m-bit cell with m< -log2 w+2. | State lemma and m=ceil(log2(1/w))+1. | E30 | 3 | card | Exact-arithmetic, known-block framing assumptions on slide. |
| S21 | **Proof: choose a fine grid**. delta=2^-m<=w/2 and k=ceil(L/delta). | One grid diagram showing k delta>=L and k delta<L+delta. | E30 | 4 | math-block | Strict/non-strict inequalities exactly as E30. |
| S22 | **Proof: contain the entire cell**. (k+1)delta<L+2delta<=U. | Containment chain, then m< -log2 w+2. | E30 | 4 | math-block | No unsupported midpoint inference from baseline proof. |
| S23 | **Disjoint intervals give unique decoding**. Contained cells for distinct fixed-length sequences cannot be prefixes of each other. | Two disjoint final intervals and their dyadic cells. | E30 | 2 | cols | Knownn is explicit; unbounded-file framing is not free. |
| S24 | **The expected cost is cross-entropy**. Under sourcep, an idealq-coder has E ell<CE(p,q)+2. | Substitute widthq(x^n), take expectation, then CE=H+D. | E21/E30 | 4 | math-block | All quantities here are perblock; p need not equalq. |
| S25 | **Long blocks amortize termination**. Per-token overhead is under2/n for the ideal block coder. | E ell/n < H(p_n)/n +D(p_n||q_n)/n+2/n. | E30 | 2 | math-block | No IID entropy-rate theorem silently imported; distinguish practical overhead. |
| S26 | **Language-model compression**. Replace the toy table with a shared next-token predictor. | Section divider. | E21 | 0.5 | section-slide | Third section. |
| S27 | **The paper uses the same mechanism**. Conditional predictions refine intervals token by token. | Delétang et al. ICLR2024 Figure1, full-width source figure; read relevant stages. | E21 | 4 | cols | Use genuine figure, legible crops if needed, source caption; distinguish its AIXI example from ourABA. |
| S28 | **An LLM supplies conditional probabilities**. The model evaluates the next token from the already decoded prefix. | Tokenizer→predictor→arithmetic encoder, shared decoder mirror. | E21 | 3 | diagram-flow | Define reversible tokenization/version/context behavior; no inaccessible future data. |
| S29 | **Lossless means exact reconstruction**. The decoder must reproduce the original data, not merely similar text. | Round-trip diagram with tokenization and framing/length metadata. | E21 | 4 | diagram-flow | No lossy preprocessing unless explicitly excluded; sourcebytes versus tokens distinguished. |
| S30 | **Both sides must agree**. Mismatched probabilities can desynchronize decoding. | Protocol checklist as one agreement diagram: model, order, tokenizer, arithmetic, context resets. | E21 | 2.5 | diagram-flow | Sampling a token is not the decoder; probabilities must match deterministically. |
| S31 | **Finite precision has a price**. The ideal proof excludes implementation-specific precision and framing overhead. | Ideal versus practical codelength accounting diagram. | E21/E30 | 2 | grid-2 | No exact universal32-bit overhead or speed claim. |
| S32 | **Model storage changes total cost**. Shared-model data bits differ from a self-contained archive. | Total bits=model+data+metadata; optional paper Figure2 belongs in notes unless clearly legible/timed. | E21 | 3 | math-block | Do not quote compression percentages with model cost silently excluded. |
| S33 | **Better held-out loss predicts shorter ideal codes**. On the same data/units, lower log-loss reduces model-assigned ideal length. | Return to the source OpenAI plot with the coding interpretation, not new numeric conversions. | E22/E21 | 3 | cols | Same genuine chart, evaluation qualifiers and log-base caution; no intelligence-threshold claim. |
| S34 | **What this does not compress**. An LLM can compress data while itself remaining large. | Data-coding versus parameter-quantization contrast. | E21 | 2 | grid-2 | No TurboQuant or weight-bit derivation introduced early. |
| S35 | **Prediction becomes a bitstream**. Product probabilities→nested intervals→finite cell→recovered sequence. | One global equation/diagram recap. | E21/E30 | 2 | diagram-flow | Main proof and practical caveats both represented; no second recap. |
| S36 | **Questions**. Close the lecture. | Closer. | E21 | 0.5 | end-slide | No new content. |

## Historical problem sessions: exact scope
Question statements must preserve the archived mathematics and assumptions; label selected subparts and source year/question on the slide. Reformatting and stepwise solution scaffolding are not new assessed questions. Do not invent archival provenance. The following40-minute plans include student solve time and instructor solution discussion. All solutions are checked in E29. No problem depends on Huffman optimality, MI or later applications.

### problems01-entropy.html

| ID | Proposed title / point | Main content and exhibit (must) | Evidence | Min | Layout (prefer) | Acceptance / note detail |
|---|---|---|---|---:|---|---|
| S01 | **Entropy problem session**. Compute entropy from two different probability laws. | Title; source labels midterm2024 P1(2)(a), midterm2025 P1(a). | E29 | 0.5 | title-slide | 40-minute target; original questions, not new homework. |
| S02 | **Finite source**. Start from a normalized six-symbol pmf. | Section divider. | E29 | 0.5 | section-slide | Only entropy, no typicality subparts yet. |
| S03 | **Question: six-symbol entropy**. Compute H(U_1). | Original distribution(A–F)=(1/2,1/4,1/8,1/16,1/32,1/32), exact selected question. | E29 | 2 | card | Source/subpart on slide; do not include b/c reserved for later practice. |
| S04 | **Solve: collect the contributions**. Use probability times surprisal for every symbol. | Unsolved contribution table/space for student calculation, not answer reveal. | E29 | 6 | cols | Six minutes includes student work; prompts scaffold same old question. |
| S05 | **Solution: the weighted sum**. Each probability contributes its own information average. | 1/2+2/4+3/8+4/16+5/32+5/32. | E29 | 3 | math-block | Do not confuse log alphabet size with actual entropy. |
| S06 | **The answer is 31/16 bits**. The skewed source lies below log2 6. | Exact fraction1.9375 and finite-maximum comparison. | E29 | 2 | math-block | Precision/units verified; source's typo about typical sequence not reused. |
| S07 | **Run-length source**. A run ends when the fair coin changes. | Section divider. | E29 | 0.5 | section-slide | Second selected question. |
| S08 | **Question: entropy of a run**. Compute H(L_1) for IID fair-bit runs. | Original midterm2025 P1 context, one run-length example and selected part(a). | E29 | 3 | card | Infinite sequence/complete run and supportj>=1 explicit. |
| S09 | **Solve: identify the law**. Derive the run-length pmf before summing entropy. | Run continuation/end tree, with answer withheld. | E29 | 8 | cols | Guided attempts on original part(a), not a new assessment item. |
| S10 | **Solution: geometric probabilities**. P(L=j)=2^-j. | j-1 repeats and one change, each probability 1/2. | E29 | 4 | math-block | Initial bit can be either value; no extra factor1/2 in unconditional run length. |
| S11 | **Solution: entropy is a series**. H(L)=sum_{j>=1} j2^-j. | Substitute the geometric pmf into the entropy definition. | E29 | 3 | math-block | Countable finite entropy; do not use finite-alphabet upper bound. |
| S12 | **The run carries 2 bits**. The convergent series evaluates to2. | Recall sum j r^j=r/(1-r)^2 at r=1/2. | E29 | 4 | math-block | Give the series identity/hint, not an unannounced calculus exam; full derivation in note. |
| S13 | **Always identify the random object**. A symbol and a run have different units. | One recap: H(U)=31/16 bits/symbol, H(L)=2 bits/run. | E29 | 3 | grid-2 | No code or compression advantage inferred yet. |
| S14 | **Questions**. Close the problem session. | Closer. | E29 | 0.5 | end-slide | Total40 minutes including solving. |

### problems02-stopped-sequences.html

| ID | Proposed title / point | Main content and exhibit (must) | Evidence | Min | Layout (prefer) | Acceptance / note detail |
|---|---|---|---|---:|---|---|
| S01 | **Entropy of a stopped sequence**. Random-length outcomes require the correct sample space. | Title; midterm2026 P1(4). | E29 | 0.5 | title-slide | Prior-week entropy problem, no new coding prerequisite. |
| S02 | **Question: the World Series**. Compute entropy of the full outcome sequence. | Original best-of-seven/four-wins stopping rule; independent fair games. | E29 | 3 | card | X is full sequence, not just winning team or duration. |
| S03 | **Which strings are possible?**. The winning fourth game must be the final one. | Valid/invalid example prefixes from the stopping rule. | E29 | 3 | cols | Illustrations scaffold the original problem; no assumption that all128 length7 strings are outcomes. |
| S04 | **Try the problem**. Choose a sample space and derive probabilities. | Question restatement plus two prompts: possible lengths and probability of one outcome. | E29 | 9 | card | Real student-solving time, not nine minutes of additional exposition. |
| S05 | **Group outcomes by length**. LengthN is a useful counting device, not the requested variable. | N in{4,5,6,7}, grouped outcome tree. | E29 | 2 | cols | Do not substitute H(N) for H(X). |
| S06 | **Count valid endings**. There are2 binom(n-1,3) outcomes of length n. | Choose winner, choose its first3 wins, fix final win. | E29 | 4 | math-block | All prefixes automatically avoid premature termination for n<=7; explain in notes. |
| S07 | **Compute the duration law**. P(N=n)=2 binom(n-1,3)2^-n. | Four probabilities1/8,1/4,5/16,5/16. | E29 | 3 | math-block | They sum to1; no duplicated winner factor. |
| S08 | **A length-n outcome has n bits**. Each full outcome has probability2^-n. | -log2 P(X=x)=length(x). | E29 | 3 | math-block | Probability applies to a specific sequence; duration probability differs. |
| S09 | **Entropy equals expected duration**. H(X)=sum_n n P(N=n). | Group the entropy sum by lengths, show the substitution. | E29 | 4 | math-block | Direct expectation calculation; no untaught conditional-entropy theorem required. |
| S10 | **The answer is 93/16 bits**. Expected series duration is5.8125 games. | 4/8+5/4+30/16+35/16=93/16. | E29 | 3 | math-block | Units are bits per completed series, not bits per game. |
| S11 | **Why the simpler answers fail**. Winner, duration and full sequence contain different information. | One three-object diagram showing the distinctions without new MI notation. | E29 | 3 | diagram-flow | 7 bits or1 bit answers explained as different experiments; optional alternate recursion only in notes. |
| S12 | **Use probabilities of the right object**. Stopping changes the sample space, not the entropy definition. | One closing definition→count→probability→expectation chain. | E29 | 2 | diagram-flow | No repeat of the same question as fresh homework later. |
| S13 | **Questions**. Close the problem session. | Closer. | E29 | 0.5 | end-slide | Total40 minutes including solving. |

### problems03-run-length-coding.html

| ID | Proposed title / point | Main content and exhibit (must) | Evidence | Min | Layout (prefer) | Acceptance / note detail |
|---|---|---|---|---:|---|---|
| S01 | **Can run lengths beat entropy?**. Code optimality must use the correct source object and unit. | Title; midterm2025 P1(b–f). | E29 | 0.5 | title-slide | Part(a) is a labelled recall, not new work. |
| S02 | **Recall the source and its entropy**. Fair-bit runs have P(L=j)=2^-j and H(L)=2. | Original run representation and supplied earlier result. | E29 | 2 | math-block | Known10 runs; first bit needed to reconstruct signs. |
| S03 | **Question: code one run**. Find an optimal prefix code forL and its expected length. | Original part(b), no Huffman prerequisite. | E29 | 2 | card | Full question including optimality. |
| S04 | **Try a code**. Match short lengths to likely runs. | Student work with Kraft/entropy lower-bound recall. | E29 | 5 | card | Five minutes actual problem solving; no solution already on screen. |
| S05 | **Unary coding attains entropy**. Code j as0^(j-1)1 gives mean2 bits/run. | Prefix tree, lengthj and expected sum2. | E29 | 3 | cols | Prefix-free verified; optimality follows from matching H, not an untaught Huffman theorem. |
| S06 | **Question: encode ten runs**. Find H(X_1,L_1,...,L_10) and an optimal UD code. | Original parts(c,d), split display if density requires. | E29 | 3 | card | Tuple random object and first-bit role explicit. |
| S07 | **Try the tuple calculation**. Use independence and independent-entropy additivity. | Solve joint entropy and code construction together. | E29 | 7 | card | Seven minutes student work; countable extension already stated in lecture02. |
| S08 | **The tuple contains 21 bits**. The first bit and ten runs are independent. | Product law2^-(1+sum l_j) gives1+10·2=21. | E29 | 3 | math-block | Independence justified from fair-coin run process; full product proof in notes. |
| S09 | **A matching code is optimal**. Send first bit, then ten unary run codes. | Code stream boundaries and expected length1+10·2=21. | E29 | 3 | diagram-flow | Known run count supplies stopping; no hidden delimiters beyond the chosen code. |
| S10 | **Question: what is compressed?**. Compute expected original length and assess the claim. | Original parts(e,f), expected sumL_i and “beating entropy” question. | E29 | 2 | card | Keep both source symbols and encoded bits visible. |
| S11 | **Solve and compare like units**. Expected represented length is20 symbols; code length is21 bits. | Student comparison followed by linearity-of-expectation reveal. | E29 | 6 | math-block | Do not replace ratio of expected totals by expectation of a ratio. |
| S12 | **This scheme does not beat entropy**. It spends21 expected bits for20 expected source bits. | Single accounting diagram and statement of the encoded tuple. | E29 | 3 | grid-2 | Random stopping convention acknowledged; not a claim about fixed-n IID blockentropy. |
| S13 | **Questions**. Close the problem session. | Closer. | E29 | 0.5 | end-slide | Total40 minutes including solving. |


## Coverage table
The rows cover the first-folder portion of each request, not premature claims that the whole course is done. Refer to the baseline map above for the original page/title locators.

| Comment | Baseline/context | Target IDs / requirement | Package |
|---|---|---|---|
| C01–C03 | entropy1, lossless1/2 | all three lecture sequences, selected main proofs | P1–P3 |
| C04 | M24 P1(2)(a), M25 P1(a–f), M26 P1(4) | all three original-problem decks/solutions | P4 |
| C05–C06 | original peripheral proofs and full Huffman/universal units | explicit cuts; retained Gibbs/Kraft/AEP/coding/termination proofs at full selected depth | P1–P3 |
| C07 | prediction/coding application | lecture01 S03,S25–S35; lecture03 S27–S34 | P1/P3 |
| C08 | original01–08 topic folders | content-preserving backup move plus path/outline repair | P0 |
| C09 | course plan approval | parent v4 plus this complete first-folder specification | shared |
| C10–C11 | rejected theory/application halves | motivating application in each lecture, theorem/mechanism/limits interleaved | P1–P3 |
| C12 | entropy→LLM arithmetic compression/OpenAI plot | lecture01 S25–S35; lecture03 all, genuine source figures | P1/P3 |
| C13 | lossy/TurboQuant | outside current folder; registered as folder3, do not draft early | P0 map |
| C14 | brief diffusion | outside current folder; parent W14 budget retained, no early generative unit | P0 map |
| C15 | cumulative exercises permitted | problems02 revisits entropy; problems03 revisits entropy/coding; no duplicate fresh part(a) | P4 |
| C16–C18 | actual build/six topic folders/weekly pairs | six active folder stubs; first folder six decks plus six notes | P0–P4 |
| C19 |90/40-minute authored targets | per-slide timings total90,90,90,40,40,40; headroom not hidden syllabus | P1–P4 |
| C20 | sequential folders and commits | first-folder-only build, exact-commit handoff, review/closeout before next topic | shared |
| C21 | multiple reviews | content/source/proof pass, then rendered usability/notes pass; blockers trigger bounded revisions | shared |
| C22 | five-hour recovery on either agent limit | parent v4 checkpoint/scheduling protocol; applies to this job | shared |

## Packages and write permissions
These packages partition the work; they are not a request for extra parallel agents. slides owns all implementation. Each main deck's entire companion note belongs to the same package.

- **P0 — Archive/setup (before new content):** move `courses/infotheory/lectures/01-entropy/` through `08-ib/` into `courses/infotheory/lectures/backup/` with original folder names, all HTML/note/asset files and leaf OUTLINEs. Preserve original teaching text/math. Necessary relative-resource/link repairs are allowed and must be itemized. New `backup/OUTLINE.md` identifies originals as archived, not the active syllabus. Create the six active directories named in parent plan-v4, each with an honest planned-status OUTLINE stub. No later-folder deck placeholders or slide content. Read original local assets before moving; verify all archived relative dependencies resolve. Do not “fix” original mathematical errors as part of archival.
- **P1 — lecture01:** `lecture01-entropy-loss.html#S01–S37`, companion all articles, its local figure assets. Depends on P0. Main proofs and E22 genuine plot required.
- **P2 — lecture02:** `lecture02-lossless-limits.html#S01–S40`, companion all articles, local diagrams. Depends on P1 notation/definitions and P0. Full chosen proof chain; no new Huffman unit.
- **P3 — lecture03:** `lecture03-arithmetic-llm.html#S01–S36`, companion all articles, locally captured cited paper/OpenAI figures and original ABA diagram. Depends on P1/P2 facts. E30 proof repair is must.
- **P4 — problem sessions:** `problems01-entropy.html#S01–S14`, `problems02-stopped-sequences.html#S01–S13`, `problems03-run-length-coding.html#S01–S13`, their full companions and local figures. Depends on lecture prerequisites and E29 checked solutions. Archived `.tex` files are read-only sources, not edit targets.
- **Shared surfaces (slides integrates after packages):** first-folder OUTLINE with lecture/problem/notes mapping, target times, actual slide counts, section boundaries and proof/source lookup; `courses/infotheory/lectures/OUTLINE.md`, `courses/infotheory/OUTLINE.md`, and relevant entries in root `OUTLINE.md`; truthful current/planned status; all contents/dividers/recaps/links. Any further file is restricted to a mechanical link repair necessitated by the archive move, must be listed in work report, and must not alter unrelated teaching text.
- **Outside scope:** substantive changes to other courses, canonical `courses/infotheory/notes/`, `exam/`, `overleaf/`, reference assets/style engine, scripts, unrelated files, or later-folder lecture/problem drafting. If a shared-style/script defect blocks delivery, report it rather than broadening scope.
- **Logging:** copy this frozen plan and parent planning record unchanged into the appropriate tracked `log/<job-id>/` record; refresh living job/requests/evidence at each push. Work reports belong to slides; review files belong to slides-review. Do not edit the untracked working files. The parent planning record must ultimately accompany the integration PR. Do not copy private reasoning or raw session transcripts.

## Completion, review and next-folder gate
1. Record the archive/setup commit, initial new-deck draft commit, separate ID-only commit, and final folder head. Add no unrelated changes to the ID-only commit. The branch name is this job ID. Preserve dependency on the frozen baseline.
2. Run implementation lint plus source/math/provenance checks. Render **every new lecture/problem slide**, and inspect every paired note article (including math at narrow width), not just title screenshots. Check original archived decks still load their CSS/assets after the path move. Report actual slide counts and rendered pages. No PDF sent to Albert.
3. The work-rN report must map each proposed file/ID to actual page and any split/move; report required-content deviations, actual pacing estimate per section and total, source figures with provenance, original diagram inputs/regeneration path, solution verification, archive integrity/path-repair list, and all remaining unknowns. A selected source figure that cannot be obtained legibly is a real issue to flag, not permission to fabricate it.
4. Send the exact commit in the standard one-line work pointer. slides-review checks the named commit, not a working tree: **Pass A** full request/argument/proof/problem/source audit; **Pass B** full rendered clarity/density/overflow/note agreement and timing audit. Both passes are required even if the first has no findings. Timing is an instructor estimate, not a claim of a performed live90-minute lecture.
5. Only blocking findings cause a revision round; inspect changed slides and neighbours afterward. At most three rounds for this topic. At the limit, escalate instead of starting the next folder. Do not spend a round forcing preferences.
6. Once approved, commit/push unchanged review files and refreshed living records in a log-only closeout; every post-review commit must touch only this topic's log directory until its closeout is verified. The reviewer then authorizes integration of that exact descendant into the parent branch. The next topic's baseline/work order comes from that checkpoint. Do not wait for a new Albert message merely to move to the already authorized next folder, but do wait for this review/integration gate.
7. One cumulative course PR is opened by slides-review after all six independently reviewed topics and the final integration audit. No topic-duplicate PR and no merge authorization is implied. Parent job tracks the aggregate reviewed SHA.
8. On actual agent limits, use the checkpoint/five-hour recovery protocol in parent plan-v4. Do not silently abandon work, busy-retry, or duplicate a completed package after resumption.

## Acceptance checklist
- First folder is usable as three lecture/problem pairs, with paired notes, target times90/40 and no untaught prerequisites.
- Probability→loss→entropy/KL→coding limits→arithmetic→LLM application is the title-level argument; all main proofs above remain visible.
- Exact old problem statements/subparts are traceable; scaffolds are labelled as solution steps, no fabricated homework sources. Expected answers31/16,2,93/16,21/20 are correctly interpreted.
- Lecture02 does not conflate expected zero-error variable-length coding with fixed-length small-error coding. Lecture03 uses conditional, not necessarily IID, probabilities and an explicit termination/framing convention.
- OpenAI chart is authentic and its axes/units preserved; scope and limitations accompany it. Paper Figure1 is genuine. No invented benchmark percentages or model-store-free “total compression” claim.
- Archive preserves all original files/assets and mathematical content; active folder map is unambiguous and links load. Later folders contain only authorized structure until released.
- No shrinking type, overfull equations, missing source keys, unreadable figure labels, broken math, answer-only problem solutions or missing note content.
- Multiple review passes and the folder commit/closeout are evidenced before progression.
