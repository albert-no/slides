# W5–W8 clarity plan v1 — precision, distortion and cache quantization

## 1. Summary and exact scope

**Job:** `2026-12-23-infotheory-w05-w08-clarity` — medium, as-needed rounds under Albert C27. **Baseline/branch start:** `494dec7ca9b08d104fd11100c8145c92f6570ecd`, the verified W4 clarity closeout integrated into parent PR86. Existing parent plan-v6/v7, C01–C27 and the selected original syllabus apply. This file is the complete work order for **folder 3 only**; no new Albert scope approval is needed for this bounded exposition pass.

**Audience and mode:** AAI5016 master's students, rigorous theory plus existing applications. Probability, elementary calculus/linear algebra, IID WLLN and the already-taught finite entropy/MI/KL/chain/DPI facts are prerequisites. Four 90-minute lectures and four 40-minute historical problem sessions; scheduled buffers are not extra authored time. Retain the same argument and proof depth, not a new survey or a simplified proof-free treatment.

**Argument:** finite precision makes continuous numbers into stored indices → differential entropy and MaxEnt clarify what resolution/error mean → information RD becomes an operational benchmark in its proved scope → scalar quantizers and layer-output error expose practical objectives → rotation plus residual sketches preserve specified vector operations → attention/cache evidence tests what the theory does not guarantee. Applications occur throughout, not in a separate final course part.

**What changes:** split setup, operation and interpretation into separate readable frames; introduce weights/activations and index decoding before using the storage example; explain the one-layer computation before its error metric; introduce query/key/value roles and cache reuse before TurboQuant. Unpack proof chains and historical solutions without reducing real student work. Readability sweep includes every retained page, not only the listed splits.

**What does not change:** all selected theorems and necessary assumptions; main proof coverage; original historical question text, units and labels; existing paper/benchmark set; full numerical examples and corrections in E01–E18; section time totals. No capacity/EPI/I-MMSE, reverse water filling, lattice/QuIP/pruning/CROM, full Transformer tutorial, new compression algorithm/benchmark, kernel implementation lesson, or extra end-to-end quality guarantee. Gaussian RD remains an information proof with its separately stated operational theorem. The reported TurboQuant MSE proof outline is not promoted into an exact independent proof.

**Exact teaching paths:** prefix `courses/infotheory/lectures/03-lossy-quantization/`; each stem below means both `<stem>.html` and `<stem>-note.html`.

| Package | Stem | Baseline pages → target | Minutes |
|---|---|---:|---:|
| P1 | `lecture05-continuous-quantization` | 40 → 65 | 90 |
| P2 | `lecture06-rate-distortion` | 44 → 74 | 90 |
| P3 | `lecture07-gaussian-scalar` | 39 → 66 | 90 |
| P4 | `lecture08-turboquant` | 43 → 81 | 90 |
| P5 | `problems05-mi-bottleneck` | 19 → 29 | 40 |
| P5 | `problems06-continuous-maxent` | 19 → 27 | 40 |
| P6 | `problems07-rate-distortion` | 20 → 32 | 40 |
| P6 | `problems08-gaussian-pair` | 24 → 39 | 40 |

**Target: 413 paired pages versus 248 baseline**: 286 lecture and 127 problem pages. Counts and suggested layouts are targets, not quotas/caps. Further reasoned splits are allowed and must be mapped; report argument/content/time changes as plan issues before applying them. With other folders unchanged, the expected course inventory is 1152 = 791 lecture + 361 problem pages, replacing only folder 3's 248-page contribution to the current 987. Do not report these as achieved before building/checking.

## 2. Comment coverage and continuity

| Comment | Baseline anchors / titles | Required response / output groups | Package |
|---|---|---|---|
| C24, more friendly step-by-step pages | All 248 baseline pages; exact page/title/ID map in §8 | §5 unpacks definitions, proofs, algorithms, tables and worked solutions; clear standalone figures/structural pages retained | P1–P6 |
| C25, fuller DL context | L05p3/S03, “A Stored Weight Has Finite Precision” | S03a/b: stored number→index/reconstruction→synthetic precision comparison | P1 |
| C25 | L06p3/S03 distortion choice; p42/S41 theorem limits | S03a/b and S41a/b: source/reconstruction objective and what a neural-weight benchmark does not determine | P2 |
| C25 | L07p3/S03 scalar/block indices; p33–36/S33–S36 payload and output error | S03a/b, S33a/b, S34a/b, S35a–c, S36a/b; define the weight/input/output roles before the metric | P3 |
| C25 | L08p3/S03 attention; p5/S05 weights/cache; p34/S33 empirical histograms; p36–41/S35–S40 attention evidence | S03a/b, S05a/b establish token/query/key/value/cache roles before method; later application/experiment frames explain setting before results | P4 |
| C26, four-plus plain-black prose lines hard to read | Every main content page, including historical quotations and retained recaps | Semantic labels, selective emphasis and logical splits; all-page render audit. No all-bold paragraphs, recolouring walls, hidden qualifiers or reduced type/spacing | P1–P6 + integration |
| C01–C22, existing depth/theory–application pairing/historical problems/archive/90–40/sequential review | Same four lectures and four authentic sessions | All main proofs/source corrections retained; work pauses unchanged; later folders protected | All |
| C23, updates after commits/actual limits | Every implementation/record push | Send exact commit/status pointer; distinguish local, pushed, in-review, approved. Five-hour recovery only after a real usage-limit event | slides + reviewer |
| C27, additional rounds and continue folders | Parent plan-v7 | Review until blockers closed; separate closeout/integration gates; next folder only after verification and its complete plan | Owner/integrator |

Prerequisite decisions: **Recall**, do not rederive, finite MI/KL/Gibbs, chain/DPI and WLLN; L05 **adapts** those to densities with explicit existence conditions; L06 proves the retained finite bounded coding theorem; L07 **recalls** MaxEnt and information RD before its Gaussian proof; L08 **recalls/adapts** scalar quantization and orthogonal geometry. Historical sessions may consolidate preceding weeks. P05 is deliberately guided retrieval of W4, not a second distinct assignment. No new prerequisite unit.

Source evidence is `evidence.md` E01–E22. E16–E18 supersede or qualify older source-register wording; E19–E22 cover this exact baseline, bounded background, locator repair and checks. Plans and archived errors are not evidence. Reuse current corrected mathematics rather than restoring an archived claim.

## 3. Common per-slide contract and pacing

The following applies to **every** row in §5 and is part of its specification:

1. **Must [judgment]:** the proposed title states the listed point, with one coherent exhibit demonstrating it. “Required main content / exhibit” specifies the minimum content and reading operation. Preserve necessary assumptions, explicit answers and the full selected proof across a split group. Titles are proposed wording, not a requirement to keep an awkward wrap; report substantive claim changes.
2. **Must:** no proof downgrade into notes. Unexpanded algebra/secondary examples/figure provenance may remain in or move to the paired note only when the main claim and all essential proof steps remain. Every moved item must be visibly accounted for in that note during the same edit. A statement is not a substitute for a required derivation.
3. **Must [judgment]:** split into logical steps, not repeated full dense slides with cosmetic highlighting. All retained pages get the C26 readability sweep. Preserve type and normal spacing. Necessary qualifiers remain, but repeated narration may move to notes. Tables count one body element per row, even inside a wrapper; five body elements maximum. Never combine a table, equation block and highlight as three allegedly small objects. Do not rebuild a prose wall as decorative cards.
4. **Prefer:** labelled flow/geometry for objects; theorem/definition card then equation-led proof; a single full-space chart when reading data is the task; a source question card followed by a separate work frame. These are component families only. **slides decides** exact layout/component, wrapping, emphasis and further subdivisions under DESIGN_SYSTEM. No markup/CSS/font/pixel specification is imposed here.
5. **Must:** every figure has the necessary axes/units/encodings and comparison direction, source and honest provenance. Retain source crops/data, not redraw numbers from pixels. New background diagrams may explain the existing objects; do not add a new empirical chart or invented benchmark. Tables comparing magnitudes may become bars using the same checked data.
6. **Must:** one paired note article per final main ID, same title/order, with message → explanation → details/source. Each new step needs its own teaching explanation, not the old article copied several times. Keep exact source versions, technical limitations, computation inputs/seed/code provenance and moved material. Match title/body/key/alt/message/details, including rounded-average and independence caveats.
7. **Must:** the listed child times sum to the old group's time. There are 248 baseline groups, each unchanged; all section budgets therefore remain unchanged. Background unfolds content already compressed inside application groups, with overlapping narration removed rather than more mandatory minutes. If realistic teaching cannot fit, report the exact tradeoff instead of racing or using the scheduled buffer. Notes carry child minutes and recomputed elapsed totals; no duplicate group minutes on every child.
8. **Must:** untouched/retained IDs remain stable; a split Sxx becomes Sxxa/b/c. Further split of an already-lettered ID uses Sxxa1/a2 etc. All IDs are local to each file and paired with notes. No fresh ID-only commit: inherited IDs exist. §5 maps every baseline ID to final target IDs; actual mapping goes into work-r1.
9. **Must:** historical questions remain verbatim across their split sequence, in source order, with all hypotheses and explicit existing abridgment labels. Instructor clarification is distinguishable from quoted text. Never omit a condition to fit or make a solution appear before its work pause. Preserve source/date/part/unit labels; Final2026 has June2026, no supported day.
10. **Acceptance for each row:** main point, evidence, assumptions and exhibit agree; its local reasoning can be followed without reading notes; no overflow/overlap/bad wraps or undifferentiated four-plus-line prose wall at normal presentation scale; paired note complete and narrow-width legible; timing/ID/source locators correct. A mechanically passing slide may still fail this check.

**Uninterrupted student work (must):** P05S05/S13=6+6min; P06S05/S08/S13=4+3+6; P07S05/S15=6+4; P08S08/S13/S18=3+3+3. Do not spend these minutes on newly inserted exposition, reveal the answer during them, or double-count them.

**Section budgets (must, inherited):**
- L05 opening3; resolution/units26.5; continuous information28.5; Gaussian MaxEnt30; closing2.
- L06 opening3; definitions/properties21.5; converse/binary29.5; random-codebook proof32; application/closing4.
- L07 opening3; Gaussian RD31.5; scalar quantization38.5; weight/output14.5; closing2.5.
- L08 opening3; rotation/reconstruction32; residual/QJL38.5; attention/evidence16; closer0.5.
- P05 opening2.5; parity18.5; bottleneck16.5; synthesis/closer2.5.
- P06 opening2; exponential9.5; scaling9; MaxEnt17.5; synthesis/closer2.
- P07 opening2.5; forbidden reconstruction24.5; added reproduction12.5; closer0.5.
- P08 opening/recall7; decoupling9.5; lower bound9.5; product construction13.5; closer0.5.

## 4. Non-negotiable source/proof boundaries

- Continuous entropy: bridge sufficient hypotheses, unit dependence, finite-term entropy differences, singular-copy caveat; do not make h a file length. MaxEnt uses matched moments and equality, not variational-calculus extensions.
- Finite coding theorem: keep message J versus cardinality M, source independence, conditional good-source restriction, change of law, codeword independence conditional on source, bad-source mass, bounded failure distortion, deterministic-codebook averaging and asymptotic slack. Never average hit probabilities before exponentiating. Infinite-penalty exercises and Gaussian squared error are separate information optimizations, not covered by this bounded proof.
- Gaussian/scalar: backward test channel is not exact finite-nearest-codeword noise; scalar finite-second-moment/positive-cell hypotheses; Lloyd distortion monotonicity is not uniqueness, parameter convergence or global optimality. The normalized benchmark ordinate is4^(−R), not σ²4^(−R).
- Layer proxy: e fixed, Σ=E[aaᵀ] finite; covariance only if mean-zero, not a Hessian or nonlinear-network theorem. All weight examples remain synthetic, not fitted model data.
- TurboQuant: sphere coordinates are dependent; exact MSE reduction uses linearity, not IID coordinates. Exact sphere law versus Gaussian limit and reported approximation-based outline stay distinct. Optimal cost requires optimal codebook, not just any Lloyd fixed point. E16 corrects QJL to Appendix B.2 and implementation to Appendix E.
- QJL/residual: independent Gaussian rows, sketch independent of first stage, fixed independent query; conditional then unconditional expectation; exact residual scale with γ=0 case; total taught b≥2 and additional metadata. No pointwise residual claim, no adaptive-query guarantee, no automatic softmax/output-quality preservation.
- Attention evidence: deterministic simplex weights for the unbiased value-average claim; Jensen compares the same weights. Existing Figure1 is DBpedia embedding evidence, not cache-quality evidence; compare centres to zero, not widths across different axis ranges. Existing Table1 three selected rows retain source naming/average ambiguity, rounded values/no error bars; no speed or measured memory-ratio result.
- Historical corrections: P07 parameter t≤D before proving monotonicity; added column gives ≤, not necessarily <. P08 MI-chain route avoids infinity subtraction; nonnegative allocations and saturation/zero endpoints; stop at allocation minimum.

## 5. Complete slide-level sequence

Each baseline `pN / ID` identifies its original page and title in §8. The title in each output row is its point; content is **must [judgment]**, evidence follows the row, note/layout/acceptance follow §3. Structural rows preserve anatomy rather than add exposition. All times are minutes.

### lecture05-continuous-quantization — P1

Path: `lecture05-continuous-quantization.html` and paired `lecture05-continuous-quantization-note.html` under the topic prefix. 40 → 65 target pages; 90 min.

| Baseline | Output ID | Proposed title / point | Min | Required main content and exhibit | Evidence |
|---|---|---|---:|---|---|
| p1 / S01 | S01 | Continuous Informationand Quantization | 0.5 | Retain title, course/week/author and accurate topic/subtitle. Recompute total pages; no new substantive claim. | E01,E19,E22 |
| p2 / S02 | S02 | Contents | 0.5 | Retain the same section order and labels; update page ranges and total, matching dividers exactly. | E01,E19,E22 |
| p3 / S03 | S03a | Weights Are Stored Numbers | 0.75 | Context diagram: learned numerical weights are stored for inference and combine with input activations. Show one weight, an index, and its reconstructed value; distinguish weights from changing inputs. This is storage context, not a training/architecture lesson. | E10,E20 |
| p3 / S03 | S03b | More Bits Refine the Reconstruction | 1.25 | Retain the synthetic w=0.70 interval picture in two stages: 2 bits gives 0.625, error 0.075; 3 bits gives 0.6875, error 0.0125. Label illustrative, not measured neural weights. | E10,E20 |
| p4 / S04 | S04 | Resolution and Units | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E01,E19,E22 |
| p5 / S05 | S05 | Finer Bins Increase Index Entropy | 3 | Uniform[0,1), K equal cells, each probability1/K: H=log2 K. Keep the cell/index exhibit and show why the limit diverges without an interpretation as differential entropy. | E02 |
| p6 / S06 | S06a | A Density Is Not a Point Probability | 1 | Exhibit a short interval with mass approximately f(x)dx; contrast a density value with P(X=x)=0 for an absolutely continuous law. This motivates the integral rather than a discrete entropy sum. | E02 |
| p6 / S06 | S06b | Differential Entropy Averages the Log Density | 2 | Definition h(X)=−∫f log2 f, with existence qualification; evaluate the uniform density on an interval of length L to h=log2 L. One definition-to-example chain. | E02 |
| p7 / S07 | S07a | Differential Entropy Can Be Negative | 1 | Uniform[0,1/2) has density 2 and h=−1 bit. A density strip makes the units explicit; do not label this a negative storage cost. | E02 |
| p7 / S07 | S07b | A Finite Index Still Has Nonnegative Entropy | 1 | Four equal cells of width 1/8 give index entropy 2 bits for the same variable. Contrast index uncertainty with the preceding differential entropy using the four bins, not another dense paragraph. | E02 |
| p8 / S08 | S08 | Index Entropy Includes a Resolution Cost | 3 | State the quantization-bridge theorem with continuous density on compact[a,b], zero outside and regular equal bins. Show H(QΔX)=h(X)+log2(1/Δ)+o(1) with its terms identified; sufficient, not necessary hypotheses. | E02 |
| p9 / S09 | S09a | Equal Cells Turn Masses into Density Values | 1.5 | Under S08's compact continuous density and regular bins, use the mean-value theorem p_i=f(ξ_i)Δ and substitute in H=−Σp_i log2 p_i. Show the resolution term separated. | E02 |
| p9 / S09 | S09b | The Remaining Sum Converges to h(X) | 1.5 | Show the Riemann sum for −f log2 f and its limit; continuity at f=0 uses −t log t→0. Conclude H(QΔX)=h(X)+log2(1/Δ)+o(1), with the same sufficient hypotheses. | E02 |
| p10 / S10 | S10 | Scaling Shifts Differential Entropy | 2 | State h(aX+c)=h(X)+log2 abs(a), a≠0, with the scaled-density picture and finite-entropy scope; the proof follows on the split S11 pages. | E02 |
| p11 / S11 | S11a | Scaling Changes the Density by a Jacobian | 1.5 | For a≠0, Y=aX+c, show f_Y(y)=f_X((y−c)/a)/abs(a). A mapped interval explains the absolute value, including negative a. | E02 |
| p11 / S11 | S11b | The Jacobian Adds log2 abs(a) to Entropy | 1.5 | Substitute the density and change variables in the entropy integral; isolate log2 abs(a) and conclude the scaling rule. Translation contributes no term; retain finite-entropy conditions. | E02 |
| p12 / S12 | S12a | Changing Units Also Changes the Bin Width | 1 | Metres to millimetres: Y=1000X and the bin width becomes 1000Δ. Show corresponding cells; the index does not change. | E02 |
| p12 / S12 | S12b | The Two Unit Changes Cancel | 1 | Show h(Y)+log2(1/(1000Δ))=h(X)+log2(1/Δ). Explain this invariant index quantity, not an invariant differential entropy. | E02 |
| p13 / S13 | S13a | A Uniform Cell Has Uniform Midpoint Error | 1 | Diagram a width-Δ cell and its midpoint; error is uniform on [−Δ/2,Δ/2]. State the uniform-within-cell assumption, not a universal quantizer property. | E02 |
| p13 / S13 | S13b | Integrating the Squared Error Gives Δ²/12 | 2 | Evaluate Δ^−1∫u²du over the error interval. Exact for the uniform equal-cell example; for other densities a small-cell approximation needs qualification. | E02 |
| p14 / S14 | S14 | One Extra Bit Quarters This Uniform-Cell MSE | 2 | Retain the checked K=4 versus8 comparison: entropies2/3bits, errors1/192 and1/768. One comparison exhibit; exact only for the stated uniform-cell setting. | E02 |
| p15 / S15 | S15 | Continuous Information | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E01,E19,E22 |
| p16 / S16 | S16a | Continuous KL Compares Two Densities | 1 | State D(f∥g)=∫f log2(f/g) with the support convention: positive f where g=0 gives infinity. A density-ratio exhibit carries the definition. | E03 |
| p16 / S16 | S16b | KL Is Nonnegative, with Equality Only at a Match | 1 | State the qualified inequality and equality f=g almost everywhere. Clearly label the claim before the proof; do not confuse pointwise equality with equality of densities a.e. | E03 |
| p17 / S17 | S17a | The Log Inequality Bounds the KL Integrand | 1 | Recall −ln t≥1−t and apply it to g/f on f>0, with conversion to bits. Show the integrand-to-integral step and support handling. | E03 |
| p17 / S17 | S17b | Normalization and Strictness Finish the KL Proof | 1 | Use the mass of g on the support of f to obtain D≥0. Equality requires g=f a.e.; preserve the support/equality reasoning instead of merely asserting it. | E03 |
| p18 / S18 | S18a | Joint Differential Entropy Uses a Joint Density | 1 | Define h(X,Z) from f_XZ, with integrability qualifications; use a joint-density/coordinate exhibit rather than several prose definitions. | E03 |
| p18 / S18 | S18b | Conditional Entropy Averages Over Z | 1 | Define h(X∣Z)=∫f_Z(z)h(X∣Z=z)dz. The outer averaging is essential; this is not entropy at one chosen z. | E03 |
| p19 / S19 | S19a | The Joint Log Density Splits into Two Terms | 1.5 | Factor f_XZ=f_Z f_X∣Z on the relevant support and split its logarithm inside the integral. State finiteness assumptions before subtraction. | E03 |
| p19 / S19 | S19b | Integrating the Two Terms Gives the Chain Rule | 1.5 | Identify the marginal and conditional terms and conclude h(X,Z)=h(Z)+h(X∣Z). Keep both integrations on main across the pair. | E03 |
| p20 / S20 | S20 | Mutual Information Compares the Joint Law with Independence | 2 | Keep I(X;Z)=D(f_XZ∥f_X f_Z), nonnegativity and equality iff independent. A joint-versus-product density diagram carries the point; it is not an entropy-difference definition in infinite cases. | E03 |
| p21 / S21 | S21a | Mutual Information Is an Average Log Ratio | 1 | Start with D(f_XZ∥f_X f_Z) and split the log ratio. Show which marginals the expectations use; this is a derivation, not a new definition. | E03 |
| p21 / S21 | S21b | Finite Entropies Give the Difference Identity | 1 | Identify I(X;Z)=h(X)−h(X∣Z)=h(Z)−h(Z∣X), only when the displayed entropies permit it. KL remains the primary definition outside that scope. | E03 |
| p22 / S22 | S22a | Separate Rescalings Preserve the Density Ratio | 1.5 | For invertible scalar affine changes of X and Z, write joint and product-marginal Jacobian factors; exhibit their cancellation in the ratio. Nonzero scales, finite/extended KL scope unchanged. | E03 |
| p22 / S22 | S22b | A Change of Variables Preserves Mutual Information | 1.5 | Integrate the unchanged ratio with the transformed joint measure to conclude I invariance. Contrast differential entropy's unit shift, without claiming invariance under arbitrary lossy maps. | E03 |
| p23 / S23 | S23a | Conditioning Cannot Increase a Finite Entropy | 1 | From the finite-entropy MI identity and nonnegative KL derive h(X∣Z)≤h(X). State the existence conditions, not a blanket subtraction of infinite quantities. | E03 |
| p23 / S23 | S23b | A Conditional Differential Entropy May Be Negative | 1 | Use independent Z and X uniform[0,1/2): h(X∣Z)=−1. Explain why the discrete nonnegative bound does not transfer. | E03 |
| p23 / S23 | S23c | An Exact Copy Is a Singular Case | 1 | Use Z=X to show why a joint density/finite conditional-entropy argument is unavailable; do not insert a nonexistent density into the preceding formulas. Preserve the baseline singular-case qualification. | E03 |
| p24 / S24 | S24 | A Gaussian Noise Model Defines One Joint Law | 2 | Retain X~N(0,σ²), N~N(0,τ²) independent, Z=X+N with positive variances. The diagram defines a noisy observation, not a stored code or optimized channel. | E03 |
| p25 / S25 | S25a | Gaussian Entropies Depend on Their Variances | 1 | Recall the qualified Gaussian entropy formula as a fact whose proof appears in the MaxEnt section. For independent X and N, Z=X+N has variance σ²+τ². Label the independence and positive variances. | E03 |
| p25 / S25 | S25b | Conditioning Leaves Only the Noise Entropy | 1 | For fixed X=x, Z=x+N is a translate of N; hence h(Z∣X)=h(N). Use the shifted-noise diagram to justify the conditional step. | E03 |
| p25 / S25 | S25c | Subtracting Gives the Noisy-Observation MI | 1 | Derive I(X;Z)=1/2 log2(1+σ²/τ²). This is information for this joint law, not a finite file-size or capacity result. | E03 |
| p26 / S26 | S26 | Less Added Noise Means More Information Here | 4 | Use the existing σ²=1 MI-versus-noise-variance plot, labelled axes and units; at τ²=1, MI=0.5bit and observation MSE1. Read this fixed-law curve, not a capacity or coding guarantee. | E03 |
| p27 / S27 | S27 | Gaussian Maximum Entropy | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E01,E19,E22 |
| p28 / S28 | S28 | The Gaussian Has More Entropy at the Same Variance | 2 | Retain the N(0,1) versus uniform[−√3,√3] density plot, both variance1. Legend and axes explain the distributions; this motivates, rather than visually proves, the theorem. | E04 |
| p29 / S29 | S29a | The Gaussian Log Density Is Quadratic | 2 | Write log2 g(x) as a normalizing term plus a squared standardized displacement. Show h(g)=−E log2 g and the single expectation still to compute. | E04 |
| p29 / S29 | S29b | Its Second Moment Gives Gaussian Entropy | 2 | Use E[(X−μ)²]=σ² to evaluate h(g)=1/2 log2(2πeσ²); explain log2 e. Retain the σ²=1 value 2.0471 as a small consequence, not a second exhibit. | E04 |
| p30 / S30 | S30 | A Gaussian Maximizes Entropy at Fixed Mean and Variance | 2 | State the qualified scalar maximum-entropy theorem and equality condition. Keep a short proof-route exhibit, not the full proof or three unrelated statements. | E04 |
| p31 / S31 | S31a | Choose the Gaussian with Matching Moments | 1.5 | For arbitrary density f with mean μ and variance σ²>0 choose g=N(μ,σ²). Show the paired moment constraints and state why the reference has positive density. | E04 |
| p31 / S31 | S31b | KL Separates Entropy from a Cross-Term | 1.5 | Expand D(f∥g)=−h(f)−E_f log2 g with the baseline finite/extended-entropy qualification. Identify the cross-term as the remaining quantity, without assuming f Gaussian. | E04 |
| p32 / S32 | S32a | The Gaussian Cross-Term Uses a Quadratic Moment | 2 | Substitute log2 g in −E_f log2 g. Show explicitly that the only nonconstant expectation is E_f[(X−μ)²], not a special property of Gaussian f. | E04 |
| p32 / S32 | S32b | Matching the Variance Fixes the Cross-Term | 2 | Insert σ² and obtain −E_f log2 g=1/2 log2(2πeσ²)=h(g). Keep the full equality calculation on main. | E04 |
| p33 / S33 | S33a | Nonnegative KL Gives the Entropy Bound | 1.5 | Combine the cross-term result with D≥0 to conclude h(f)≤h(g). Exhibit the proof's concluding inequality, preserving its density and moment assumptions. | E04 |
| p33 / S33 | S33b | The Entropy Gap Is Exactly KL | 1.5 | Show h(g)−h(f)=D(f∥g); equality iff f=g a.e. Distinguish an upper bound from its unique attaining density. | E04 |
| p34 / S34 | S34a | Equal Variance Does Not Mean Equal Entropy | 1.25 | Reuse the Gaussian/uniform comparison values as a compact comparison exhibit: variance 1, entropies 2.047 and 1.792 bits. Peak-height values may stay in notes if their role is secondary. | E04 |
| p34 / S34 | S34b | The Uniform–Gaussian Gap Is About 0.255 Bit | 1.25 | Compute the entropy gap and identify it with KL to the moment-matched Gaussian. This compares entropy, not the error of every quantizer. | E04 |
| p35 / S35 | S35a | Match the Constraint to the Reference Log Density | 1 | State E_f T=t and choose normalized g meeting that constraint with log g=α+βT. Show the constraint-to-cross-term match; required support/integrability stays explicit. | E04 |
| p35 / S35 | S35b | A Fixed Cross-Term Makes g Maximum-Entropy | 1 | Derive −E_f log g=−α−βt=h(g), then h(f)=h(g)−D(f∥g). Do not solve the exponential problem here; its historical session retains that work. | E04 |
| p36 / S36 | S36 | Equal Bins Can Have Different Probability Masses | 2 | Read the existing Gaussian/uniform bin-mass comparison with the source law and equal cells explicit. Equal variance alone does not set index probabilities; do not claim a quantizer ranking. | E04 |
| p37 / S37 | S37a | A Mean-Square Budget Bounds Error Entropy | 1.5 | For error E with a density and E[E²]≤D, chain MaxEnt with Var(E)≤E[E²]≤D. No assumption of unbiased or Gaussian error is needed. | E04 |
| p37 / S37 | S37b | Uniform Cell Error Falls Below the Gaussian Bound | 1.5 | For the already-defined uniform midpoint error, compare log2 Δ with the bound at D=Δ²/12; gap about 0.255 bit. This is an entropy statement, not an operational rate bound yet. | E04 |
| p38 / S38 | S38a | A Noisy Real Number Is Not a Finite Index | 1 | Contrast Z=X+N with the finite map X→i→xhat_i. Use a small object diagram and distinguish continuous observation from stored code. | E03 |
| p38 / S38 | S38b | Storage Requires an Index and a Decoder | 1 | Show at most ceil(log2 K) fixed-width bits for K reconstructions, plus agreed reconstruction rule. Neither h(X) nor one chosen I(X;Z) alone is a file size. | E03 |
| p39 / S39 | S39 | Resolution, Dependence and Shape Play Different Roles | 1.5 | Keep the single closing recap: bridge with assumptions; MI as dependence; Gaussian MaxEnt with matched moments. Three named short blocks, no four-line undifferentiated prose or extra recap page. | E02–E04 |
| p40 / S40 | S40 |  | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E01,E19,E22 |

### lecture06-rate-distortion — P2

Path: `lecture06-rate-distortion.html` and paired `lecture06-rate-distortion-note.html` under the topic prefix. 44 → 74 target pages; 90 min.

| Baseline | Output ID | Proposed title / point | Min | Required main content and exhibit | Evidence |
|---|---|---|---:|---|---|
| p1 / S01 | S01 | Rate–Distortion andLossy Bit Budgets | 0.5 | Retain title, course/week/author and accurate topic/subtitle. Recompute total pages; no new substantive claim. | E01,E19,E22 |
| p2 / S02 | S02 | Contents | 0.5 | Retain the same section order and labels; update page ranges and total, matching dividers exactly. | E01,E19,E22 |
| p3 / S03 | S03a | A Reconstruction Needs a Chosen Error Measure | 1 | Introduce source x and reconstruction xhat through an encode/store/decode diagram. A distortion specifies which changes count as bad; it is not automatically a task-quality measure. | E05,E10,E20 |
| p3 / S03 | S03b | The Same Reconstruction Can Have Different Costs | 1 | Use the existing x=3, xhat=2 or 0 example: Hamming costs 1,1, squared errors 1,9. Reveal the two criteria separately, then state why the theorem must name d. | E05,E10,E20 |
| p4 / S04 | S04 | Distortion and Test Channels | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E01,E19,E22 |
| p5 / S05 | S05a | The Coding Theorem Starts with a Bounded Single-Letter Cost | 1 | State finite source/reproduction alphabets, IID source and 0≤d≤dmax. Show the single-letter source/reproduction cost; explicitly exclude unbounded squared error from this proof. | E05,E15 |
| p5 / S05 | S05b | Block Distortion Averages the Letter Costs | 1 | Define d_n=n^−1Σd(x_i,xhat_i) and expected D_n. The diagram follows a block's coordinates; distinguish realized block cost from its expectation. | E05,E15 |
| p6 / S06 | S06a | An Encoder Stores a Message Index | 1 | Show X^n→J→Xhat^n with J in a codebook of cardinality M. M counts possibilities; J is the random message. Encoder and decoder share one fixed codebook. | E05,E15 |
| p6 / S06 | S06b | Rate and Distortion Measure Different Things | 1 | Define R_n=log2 M/n and D_n=E d_n. Annotate bits per source symbol versus distortion per symbol on the same block diagram. | E05,E15 |
| p7 / S07 | S07a | Achievability Allows Vanishing Slack | 1.5 | State the original epsilon/large-n rate and expected-distortion requirements with all quantifiers. Highlight that the claim concerns a sequence of block codes, not one finite exact code. | E05,E15 |
| p7 / S07 | S07b | The Operational RD Boundary Is an Infimum | 1.5 | Define R_op(D) from achievable rates and explain closure at the boundary. Preserve infeasible/infinite cases and do not claim exact finite-n equality. | E05,E15 |
| p8 / S08 | S08a | A Test Channel Specifies Conditional Probabilities | 1 | Show rows q(xhat∣x) for the fair-bit flip example. It is a joint-law design variable, not yet a code that stores a block. | E05,E15 |
| p8 / S08 | S08b | The Source and Channel Determine a Joint Law | 1 | Multiply each row by p_X and sum columns to obtain the reproduction marginal. Use the same q with flip probability 1/4, not a new example. | E05,E15 |
| p8 / S08 | S08c | The Joint Law Determines Expected Distortion | 1 | Weight cell costs by that joint law to obtain the fair-bit Hamming distortion 1/4. Keep the distinction between channel probabilities and joint masses. | E05,E15 |
| p9 / S09 | S09 | Information RD Minimizes Dependence at a Distortion Budget | 2 | Keep the finite-alphabet R_I definition, identify objective/constraint/channel variable, and state that a test-channel minimum is not yet a block-code construction. One annotated optimization exhibit. | E05,E15 |
| p10 / S10 | S10 | A Constant Reconstruction Gives the Zero-Rate Threshold | 1.5 | Keep D_0=min_xhat E d(X,xhat); an independent random reproduction cannot improve this minimum. Fair-bit Hamming D_0=1/2 is the example; separate definition, implication and example semantically rather than a black paragraph. | E05,E15 |
| p11 / S11 | S11 | A Larger Distortion Budget Cannot Raise RD | 2 | Use nested feasible sets to prove nonincreasing R_I(D). One containment/minimum diagram, with the inequality direction explicit. | E05,E15 |
| p12 / S12a | S12a1 | An Independent Selector Mixes Two Channels | 1 | Split inherited S12a: selector independent of X chooses channel 1 with probability λ and channel 2 otherwise. Show q_λ=λq_1+(1−λ)q_2, with source law unchanged. | E05,E15 |
| p12 / S12a | S12a2 | The Mixed Channel Mixes Distortion Linearly | 1 | Compute the mixed expected distortion from the two branches. This establishes feasibility at λD_1+(1−λ)D_2 before comparing information. | E05,E15 |
| p13 / S12b | S12b1 | Revealing the Selector Can Only Add Information | 1 | Split inherited S12b: use I(X;Xhat)≤I(X;Xhat,J)=λI_1+(1−λ)I_2; show why I(X;J)=0. This is DPI/chain rule, not a convexity black box. | E05,E15 |
| p13 / S12b | S12b2 | The Feasible Mixture Proves Convexity of RD | 1 | Insert optimal or limiting component channels in the preceding inequality and conclude convexity at the mixed budget. Keep the inequality direction and no-time-sharing-code shortcut. | E05,E15 |
| p14 / S13 | S13 | For Finite Alphabets and Bounded Distortion, the Two RD Functions Agree | 1.5 | Retain the precise Shannon theorem R_op=R_I with IID finite source/reproduction alphabets and bounded distortion. Include infeasible/infinite convention and asymptotic meaning; no claim about all later distortions. | E05,E15 |
| p15 / S14 | S14 | Why Rate Cannot Be Smaller | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E05,E15 |
| p16 / S15 | S15 | The Converse Passes Through the Message and the Marginals | 2 | Retain the four-step route: message bound, single-letterization, scalar RD, convexity/average distortion. Each step names its object; equations are proved later rather than squeezed into this roadmap. | E05,E15 |
| p17 / S16 | S16a | The Message Entropy Is at Most log2 M | 1 | Use the finite alphabet of J to establish log2 M≥H(J); place the message cardinality visibly on the encoder diagram. | E05,E15 |
| p17 / S16 | S16b | Data Processing Bounds Reconstruction Information | 1 | Use X^n→J→Xhat^n to get H(J)≥I(X^n;Xhat^n). Show the link to the code rate; do not confuse this with equality for every encoder. | E05,E15 |
| p18 / S17 | S17a | IID Inputs Make Source Entropies Add | 1 | Expand H(X^n)=ΣH(X_i) using source independence. State the finite-alphabet setting and do not assume reproduction independence. | E05,E15 |
| p18 / S17 | S17b | Conditioning Bounds the Reconstruction-Uncertainty Term | 1.5 | Expand H(X^n∣Xhat^n) by the conditional chain rule and bound each term by H(X_i∣Xhat_i). Mark the conditioning variables dropped. | E05,E15 |
| p18 / S17 | S17c | Subtracting Gives the Single-Letter Information Bound | 1 | Combine the two preceding expansions to obtain I(X^n;Xhat^n)≥ΣI(X_i;Xhat_i). The full derivation remains visible across this triplet. | E05,E15 |
| p19 / S18 | S18a | Each Marginal Pays Its Own RD Cost | 1.5 | Define D_i=E d(X_i,Xhat_i) and apply the definition I(X_i;Xhat_i)≥R_I(D_i). No assumption that all D_i are equal. | E05,E15 |
| p19 / S18 | S18b | Convexity Converts Those Costs into an Average Budget | 2 | Apply Jensen ΣR_I(D_i)≥nR_I(mean D_i), then monotonicity if mean D_i≤D. Label both reasons in the main chain. | E05,E15 |
| p20 / S19 | S19 | Every Code Must Pay the Information RD Bound | 1.5 | Keep the converse recap chain, actual mean distortion and the epsilon/right-continuity passage to the operational definition. Detailed closure stays in the note, but the required limit qualification remains on main. | E05,E15 |
| p21 / S20 | S20 | A Fair Bit Makes the RD Tradeoff Concrete | 0.5 | Retain the binary/Hamming orientation diagram with equal source probabilities; this is an example transition, not another theorem. | E07,E15,E18 |
| p22 / S21 | S21 | An Error Bit Records a Hamming Mismatch | 2 | Define E=X XOR Xhat and P(E=1)≤D in0≤D≤1/2; use the existing D=1/4 illustration. The budget is a constraint, not an automatic equality for every test channel. | E07,E15,E18 |
| p23 / S22 | S22a | The Error Bit Bounds Conditional Uncertainty | 1 | Let E=X XOR Xhat and derive H(X∣Xhat)=H(E∣Xhat)≤H(E). The XOR bijection is the reason for equality. | E07,E15,E18 |
| p23 / S22 | S22b | The Error Budget Gives the Binary Lower Bound | 1 | For 0≤D≤1/2, P(E=1)≤D and monotonicity of H_b on that interval yield I≥1−H_b(D). State the interval next to its use. | E07,E15,E18 |
| p24 / S23 | S23a | Build a Backward Binary Channel | 1 | Choose Xhat fair and E~Bern(D) independently, then X=Xhat XOR E. Draw the two independent inputs and sum rule; do not assume the forward optimum. | E07,E15,E18 |
| p24 / S23 | S23b | The Construction Has the Right Source and Cost | 1 | Verify X fair and expected Hamming distortion D from the same joint law. The source marginal must be checked, not declared by symmetry alone. | E07,E15,E18 |
| p24 / S23 | S23c | Its Information Attains the Lower Bound | 1 | Compute H(X)=1 and H(X∣Xhat)=H_b(D), giving 1−H_b(D). Match to the converse and keep the zero-rate high-D endpoint from the surrounding sequence. | E07,E15,E18 |
| p25 / S24 | S24 | The Binary Curve Reaches Zero at D=1/2 | 2 | Keep the existing RD plot, axes bits/symbol and distortion, endpoints and D=1/4 marker0.18872. Read the asymptotic/information curve, not a finite-code guarantee. | E07,E15,E18 |
| p26 / S25 | S25a | A Random Codebook Is Drawn Independently of the Source | 1.5 | Show several independently sampled reproduction blocks before the source arrives. A fixed candidate and the source are independent at this stage. | E07,E15,E18 |
| p26 / S25 | S25b | Selection Makes the Chosen Reconstruction Dependent | 1.5 | Reveal the source and choose a close candidate from the same codebook. Distinguish the selected codeword from an arbitrary independently drawn candidate; the encoder performs the selection. | E07,E15,E18 |
| p27 / S26 | S26a | One Candidate Has a Small Finite-Block Hit Probability | 1 | For n=24, radius 6, count 190051 strings and divide by 2^24, approximately 0.01133. State this is a fixed-source uniform-codeword calculation. | E07,E15,E18 |
| p27 / S26 | S26b | Twenty-Four Candidates Still Do Not Guarantee a Hit | 1 | Compute 1−(1−p)^24≈0.2392. This is an illustrative finite-block probability, not the asymptotic theorem, the expected hit count 0.2719, or a whole-space covering probability. | E07,E15,E18 |
| p28 / S27 | S27a | Codewords Follow the Reproduction Marginal | 1 | The random-coding law is q_Xhat induced by the selected test channel, not automatically p_X. Highlight the two different marginal boxes. | E07,E15,E18 |
| p28 / S27 | S27b | A Biased Bit Shows Why the Marginals Differ | 1 | For P(X=1)=1/4 and D=1/4, constant Xhat=0 gives zero information; an independent Bern(r) reproduction costs 1/4+r/2. Only r=0 reaches this budget. | E07,E15,E18 |
| p29 / S28 | S28 | Why Random Codebooks Suffice | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E01,E19,E22 |
| p30 / S29 | S29 | Achievability Needs Coverage and a Bounded Failure Cost | 2 | Retain the four-step roadmap to the good-pair/good-source proof, drawing candidates from the reproduction marginal. Do not hide the exceptional-source step. | E06 |
| p31 / S30 | S30a | Fix a Test Channel Before Drawing the Codebook | 1 | Choose a finite q with distortion d_0≤D, information I, and R>I. Name the induced output marginal; source/test-channel assumptions are the same as the theorem. | E06 |
| p31 / S30 | S30b | Draw M Independent Reproduction Blocks Once | 1 | M=ceil(2^(nR)); codewords are IID from q_Xhat^n and independent of the source. Encoder and decoder agree on the resulting fixed codebook, not redraw it at decoding. | E06 |
| p32 / S31 | S31a | Information Density Compares Two Laws | 1 | Define i(x;xhat)=log2[q(xhat∣x)/q_Xhat(xhat)] on joint support. Name joint-channel sampling versus independent reproduction sampling. | E06 |
| p32 / S31 | S31b | IID Information Densities Average to Mutual Information | 1 | Define the n-letter sum and E_q i=I; finite alphabets give the needed integrability on support. Show which law supplies the expectation. | E06 |
| p33 / S32 | S32a | A Good Pair Meets Two Empirical Tests | 1 | Define the pair set: average information density≤I+δ and average distortion≤d_0+δ. Show both tests, with the same selected joint law. | E06 |
| p33 / S32 | S32b | Most Jointly Drawn Pairs Are Good | 1 | Apply WLLN to the two finite integrable averages and combine the events. This probability is under the test-channel joint law, not the independent-codeword law. | E06 |
| p34 / S33 | S33a | Good Sources Have Enough Conditional Good Mass | 2 | Define Q_n(x^n)=q^n(good partners∣x^n) and G_n={Q_n≥1/2}. A nested source/partner picture distinguishes joint mass from conditional mass. | E06 |
| p34 / S33 | S33b | Averaging Makes Bad Sources Rare | 2 | Derive E[1−Q_n(X^n)]=P(bad pair) and P(X^n not in G_n)≤2P(bad pair)→0. This is a most-source result, not a bound for every string. | E06 |
| p35 / S34 | S34a | Reweight the Conditional Partner Law | 1.5 | On joint support write q_Xhat^n=q^n(.∣x^n)2^(−i_n). Explain why an independent codeword needs this change of law. | E06 |
| p35 / S34 | S34b | Good Pairs Bound the Reweighting Factor | 1.5 | On the good-pair set, 2^(−i_n)≥2^(−n(I+δ)). State the direction and its dependence on the information-density test. | E06 |
| p36 / S35 | S35a | Sum the Reweighted Mass over Good Partners | 2 | For fixed x^n∈G_n, sum the preceding lower bound to get hit probability≥2^(−n(I+δ))Q_n(x^n). Condition on the source before multiplying trials. | E06 |
| p36 / S35 | S35b | Good Sources Supply the Uniform Half Factor | 1.5 | Use Q_n≥1/2 to obtain hit≥(1/2)2^(−n(I+δ)) for x^n in G_n only. Clearly retain the restriction in the displayed conclusion. | E06 |
| p37 / S36 | S36a | Independent Candidates Turn a Hit Bound into a Miss Bound | 1.5 | For a fixed good source, use (1−p)^M≤exp(−Mp). Independence is across codewords conditional on this source. | E06 |
| p37 / S36 | S36b | A Rate Above I Makes the Miss Probability Vanish | 1.5 | Insert M and the conditional hit lower bound to get exp[−(1/2)2^(n(R−I−δ))]; choose 0<δ<R−I. No averaged p is put inside the Mth power. | E06 |
| p38 / S37 | S37 | Total Failure Has Two Sources | 2 | Retain P(failure)≤P(bad source)+sup_good_source P(no match∣source), and its vanishing conclusion. A two-branch event diagram shows why the conditional bound can now be averaged. | E06 |
| p39 / S38 | S38a | The Encoder Picks a Good Match or a Fallback | 1.5 | Specify first matching codeword, otherwise index 1. The good-pair test bounds matched distortion; the arbitrary fallback is allowed because d is bounded. | E06 |
| p39 / S38 | S38b | The Failure Event Has Bounded Distortion Cost | 1.5 | Derive ensemble E d_n≤d_0+δ+dmax P(failure). Keep the expectation over source and codebook and the exceptional-source event from S37. | E06 |
| p40 / S39 | S39a | One Fixed Codebook Meets the Ensemble Average | 0.75 | Use averaging to select a deterministic codebook with no larger expected distortion. The remaining expectation is over the source, not randomized deployment. | E06 |
| p40 / S39 | S39b | Rounding the Codebook Size Costs Vanishing Rate | 0.5 | Show log2 ceil(2^(nR))≤nR+1, so the overhead is at most 1/n. One short calculation, not another theorem. | E06 |
| p40 / S39 | S39c | Vanishing Slack Completes Achievability | 0.75 | For every R>R_I(D), choose δ below both distortion slack and R−I; then large n controls failure and rate overhead. Conclude R_op(D)≤R_I(D) by closure; retain the full epsilon choice in notes. | E06 |
| p41 / S40 | S40a | The Random-Coding Proof Controls Failure First | 1.5 | Local recap chain: good joint pairs→most good sources→conditional hit bound→vanishing failure. Preserve the conditional qualifiers in a compact flow exhibit. | E06 |
| p41 / S40 | S40b | Bounded Failure Cost Converts Coverage into a Code | 1.5 | Finish the local recap with expected distortion, deterministic-codebook selection and closure. Label this a proof recap, not an extra global course summary. | E06 |
| p42 / S41 | S41a | An Existence Theorem Is Not a Fast Encoder | 1 | Use n=1000,R=0.19 to show 2^190 candidate codewords and search/storage limitations. This arithmetic is an illustration, not an implementation benchmark. | E10,E18,E20 |
| p42 / S41 | S41b | A Compression Benchmark Depends on Its Distortion | 1 | Reconnect stored model weights to the theorem: squared parameter error and downstream prediction error are different objectives. A model/input/output diagram supplies context; no nonlinear quality guarantee or new network theory. | E10,E18,E20 |
| p43 / S42 | S42 | Converse and Construction Identify the Same Boundary | 1.5 | One global recap only: finite bounded theorem, lower-bound chain and corrected random-coding route; binary0.189bit example is subordinate. No new material or duplicated closing summary. | E05–E07 |
| p44 / S43 | S43 |  | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E01,E19,E22 |

### lecture07-gaussian-scalar — P3

Path: `lecture07-gaussian-scalar.html` and paired `lecture07-gaussian-scalar-note.html` under the topic prefix. 39 → 66 target pages; 90 min.

| Baseline | Output ID | Proposed title / point | Min | Required main content and exhibit | Evidence |
|---|---|---|---:|---|---|
| p1 / S01 | S01 | Gaussian RD andScalar Weight Quantization | 0.5 | Retain title, course/week/author and accurate topic/subtitle. Recompute total pages; no new substantive claim. | E01,E19,E22 |
| p2 / S02 | S02 | Contents | 0.5 | Retain the same section order and labels; update page ranges and total, matching dividers exactly. | E01,E19,E22 |
| p3 / S03 | S03a | Scalar Storage Gives Each Weight Its Own Index | 1 | Context diagram: a stored weight is reconstructed from an index and a shared lookup table. Distinguish the learned number from its storage format; show per-weight scalar encoding. | E08,E10,E20 |
| p3 / S03 | S03b | Block Storage Reconstructs Several Weights Jointly | 1 | Contrast one nR-bit block index with n scalar b-bit indices. State the motivating question and the illustrative IID Gaussian model, explicitly not a fitted neural-weight law; the answer is supplied later in S27. | E08,E10,E20 |
| p4 / S04 | S04 | Gaussian Benchmark | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E01,E19,E22 |
| p5 / S05 | S05a | Recall the Information RD Optimization | 1 | Recall the infimum of I over test channels with squared error≤D. Name this an information optimization, not an already-proved continuous operational theorem. | E04,E08 |
| p5 / S05 | S05b | Recall the Gaussian Maximum-Entropy Bound | 1 | State the scalar density/variance assumptions, bound and equality case needed for the converse. No repeat of the full preceding lecture's proof. | E04,E08 |
| p6 / S06 | S06 | Gaussian Information RD Has a Logarithmic Interior | 2 | Retain the piecewise theorem, source N(μ,σ²),σ²>0, squared-error objective, interior formula, high-D zero and D=0 infinity. The proof and endpoint constructions follow. | E04,E08 |
| p7 / S07 | S07 | Bound Every Channel, Then Build One That Matches | 2 | Keep the Gaussian-RD proof route with the conditional-error MaxEnt step, backward construction and endpoint cases. No full proof crammed into the roadmap. | E04,E08 |
| p8 / S08 | S08a | Subtracting the Reconstruction Leaves an Error | 1.5 | For any admissible test channel, define E=X−Xhat and use conditional translation h(X∣Xhat)=h(E∣Xhat). Infinite I makes the lower bound trivial; retain the baseline scope for entropy expressions. | E04,E08 |
| p8 / S08 | S08b | Conditioning Bounds the Error Entropy | 1.5 | Use h(E∣Xhat)≤h(E) in the nontrivial finite-information route. Show which conditioning is removed and preserve the source regularity/entropy justification in notes. | E04,E08 |
| p9 / S09 | S09a | Maximum Entropy Bounds the Error by Its Variance | 1.5 | Apply the qualified scalar Gaussian MaxEnt bound to E, not an assumption that E is Gaussian. One inequality exhibit. | E04,E08 |
| p9 / S09 | S09b | The Distortion Budget Also Bounds the Variance | 2 | Chain Var(E)≤E[E²]≤D and monotonicity of log to obtain h(E)≤1/2 log2(2πeD). Explain why zero mean is not required. | E04,E08 |
| p10 / S10 | S10a | Subtracting the Entropy Bound Gives a Rate Bound | 1 | Use the Gaussian source entropy to derive I(X;Xhat)≥1/2 log2(σ²/D) for every admissible channel in the nontrivial regime. | E04,E08 |
| p10 / S10 | S10b | Taking the Infimum Preserves the Lower Bound | 1 | Pass to R_I(D), with nonnegative MI providing the zero floor. Keep the positive-D/positive-variance conditions. | E04,E08 |
| p11 / S11 | S11a | At Large Distortion, a Constant Suffices | 1 | For D≥σ² choose Xhat=μ, distortion σ² and I=0. Show the constant reconstruction, not a degenerate density calculation. | E04,E08 |
| p11 / S11 | S11b | At Zero Distortion, Exact Recovery Has Infinite Information | 1 | For D=0, Xhat=X a.s. and nondegenerate continuous X gives infinite MI. Treat this separately from the interior Gaussian channel. | E04,E08 |
| p12 / S12 | S12 | Independent Backward Noise Constructs an Optimal Candidate | 3.5 | Retain the diagram X=Xhat+Z, Xhat~N(μ,σ²−D), Z~N(0,D) independent,0<D<σ². Clearly distinguish independence from the false forward-noise claim; checks follow. | E04,E08 |
| p13 / S13 | S13a | The Backward Construction Preserves the Gaussian Source | 1 | For independent Xhat~N(μ,σ²−D), Z~N(0,D), verify X=Xhat+Z has exactly mean μ and variance σ². Use 0<D<σ². | E04,E08 |
| p13 / S13 | S13b | Its Distortion Is Exactly D | 1 | Compute E[(X−Xhat)²]=E Z²=D. The independent backward-noise construction is a test channel, not a claim about nearest-codeword errors. | E04,E08 |
| p14 / S14 | S14a | The Backward Channel Has the Desired Information | 1 | Use h(X∣Xhat)=h(Z) and subtract Gaussian entropies to get 1/2 log2(σ²/D). | E04,E08 |
| p14 / S14 | S14b | Upper and Lower Bounds Meet | 1 | Combine the achieved information with the lower bound, and refer to already-proved endpoints by their values. A compact bound-matching exhibit supplies the direct answer. | E04,E08 |
| p15 / S15 | S15a | The Same Joint Law Defines a Forward Gaussian Channel | 1 | State conditional mean μ+(1−D/σ²)(x−μ) and variance D(1−D/σ²), with interior-D scope. No extra conditional-Gaussian derivation beyond the existing notes. | E04,E08 |
| p15 / S15 | S15b | A Concrete Channel Shrinks the Input and Adds Noise | 1 | Use μ=0,σ²=1,D=1/4: conditional mean 0.75x and variance 0.1875. Explain that this is the same joint-law optimum, not a quantized file. | E04,E08 |
| p16 / S16 | S16a | An Optimal Joint Law Is Not a Finite Codebook | 1 | Contrast the probabilistic test channel with X^n→J→Xhat^n. A finite nearest-codeword error is not exactly independent Gaussian noise. | E04,E08 |
| p16 / S16 | S16b | Operational Attainability Uses the Gaussian RD Theorem | 1 | State the standard Gaussian operational result separately, without presenting the finite bounded-distortion proof as its proof. Preserve the existing theorem depth: no new continuous coding argument. | E04,E08 |
| p17 / S17 | S17 | The Ideal Gaussian Benchmark Quarters Distortion per Bit | 3 | Read the existing D/σ²=4^(−R) plot, normalized axes and labelled0,1,2,3-bit values. It is a Gaussian block benchmark, not an empirical weight distribution or scalar prediction. | E04,E08 |
| p18 / S18 | S18 | Scalar Quantizer Design | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E01,E19,E22 |
| p19 / S19 | S19a | A Scalar Quantizer Uses Cells and Representatives | 1.5 | Introduce thresholds, cells, representative c_j and reconstruction Q(x); one lookup diagram shows what each index means. Fixed-width payload uses b bits for 2^b levels. | E09,E17,E18 |
| p19 / S19 | S19b | Expected Squared Error Is the Design Objective | 1.5 | Write D=Σ_j∫cell_j(x−c_j)²f(x)dx and the finite-second-moment assumption. Identify the two sets of choices: cells and representatives. | E09,E17,E18 |
| p20 / S20 | S20a | A Constant Reconstruction Has a Variance Decomposition | 1 | Expand E[(X−c)²]=Var(X)+(E X−c)² with finite second moment. Show the cross-term vanishes. | E09,E17,E18 |
| p20 / S20 | S20b | The Mean Is the Best Zero-Bit Reconstruction | 1 | Minimize the nonnegative displacement term at c=E X. The remaining distortion is Var(X); this is the zero-bit scalar baseline. | E09,E17,E18 |
| p21 / S21 | S21a | Within One Cell, the Conditional Mean Minimizes Error | 2 | For a positive-probability cell, expand the conditional MSE into conditional variance plus squared displacement from its conditional mean. Retain the finite-second-moment assumption. | E09,E17,E18 |
| p21 / S21 | S21b | Choosing Every Cell's Mean Minimizes Total Error | 2 | Weight the cellwise minima by cell probabilities and sum; zero-probability cells do not affect D. This proves the centroid rule for fixed cells. | E09,E17,E18 |
| p22 / S22 | S22a | Two Representatives Meet at Their Midpoint | 2 | For ordered c_j<c_{j+1}, compare the two squared errors and solve their equality for the boundary. The sign of the difference determines the preferred side. | E09,E17,E18 |
| p22 / S22 | S22b | Nearest-Representative Assignment Minimizes Expected Error | 2 | Use pointwise minimal squared error to justify the nearest-neighbour partition; adjacent boundaries are midpoints. Ties have zero probability for the density setting, and no globally optimal representatives are claimed. | E09,E17,E18 |
| p23 / S23 | S23a | Update Representatives While Holding Cells Fixed | 1 | Show the centroid step of Lloyd–Max on the existing cell diagram; name exactly what is fixed and what changes. | E09,E17,E18 |
| p23 / S23 | S23b | Update Cells While Holding Representatives Fixed | 1 | Show the midpoint step and then the alternating loop. Each step uses the theorem just proved; do not call the loop a global optimizer. | E09,E17,E18 |
| p24 / S24 | S24a | Each Lloyd–Max Step Cannot Increase Distortion | 1.5 | Show the two successive minimization inequalities and the sequence D^(k+1)≤D^k. Annotate which variables are held fixed. | E09,E17,E18 |
| p24 / S24 | S24b | Convergent Distortion Does Not Prove a Global Optimum | 1.5 | Use D≥0 to conclude convergence of distortion values; distinguish that from parameter convergence, uniqueness and global optimality, none proved by this argument. | E09,E17,E18 |
| p25 / S25 | S25a | A One-Bit Quantizer Uses Two Symmetric Values | 1.5 | For zero-mean Gaussian X, define the sign map with representatives ±a and its two cells. One index bit chooses a reconstruction. | E09,E17,E18 |
| p25 / S25 | S25b | Its Squared Error Is a Quadratic in a | 1.5 | Expand E[(X−a sign X)²]=σ²−2a E abs(X)+a². This exposes the one remaining moment rather than jumping to the optimum. | E09,E17,E18 |
| p26 / S26 | S26a | The Gaussian Absolute Moment Is σ√(2/π) | 1 | Evaluate the existing half-line integral for E abs(X), using Gaussian symmetry. Keep the elementary integral on main. | E09,E17,E18 |
| p26 / S26 | S26b | The Best Amplitude Equals That Absolute Moment | 1 | Minimize the quadratic to obtain a*=E abs(X)=σ√(2/π). Show the derivative or completed square, not just the result. | E09,E17,E18 |
| p26 / S26 | S26c | One-Bit Scalar Distortion Is About 0.363σ² | 1 | Substitute a* to obtain σ²(1−2/π). Distinguish it from the ideal block-code value σ²/4 before the comparison plot. | E09,E17,E18 |
| p27 / S27 | S27 | A One-Bit Scalar Quantizer Falls Above the Block Benchmark | 2 | Use the existing comparison0.36338σ² versus0.25σ² with scalar/block labels. Give the explicit answer to S03's question; same Gaussian source and per-sample bit budget, different code class. | E09,E17,E18 |
| p28 / S28 | S28 | Start the Lloyd Example from a Deliberately Poor Grid | 3 | Retain the N(0,1) quantizer picture with thresholds−2,0,2, levels−3,−1,1,3, D=0.336305. Identify cells/levels before the updates; not measured neural weights. | E09,E17,E18 |
| p29 / S29 | S29a | A Centroid Update Moves Levels, Not Boundaries | 2 | Use the initial fixed cells and show representative movement to ±0.722790 and ±2.373216. Make the unchanged thresholds visible; no new conditional-moment derivation is required. | E09,E17,E18 |
| p29 / S29 | S29b | The Centroid Update Reduces Distortion to 0.245081 | 2 | Reuse the updated quantizer figure with the checked distortion and its previous 0.336305 value. One comparison; values are for N(0,1), not observed neural weights. | E09,E17,E18 |
| p30 / S30 | S30a | A Midpoint Update Moves Boundaries, Not Levels | 1.5 | Compute the positive boundary (0.722790+2.373216)/2=1.548003 and its symmetric negative. Keep the just-updated levels fixed. | E09,E17,E18 |
| p30 / S30 | S30b | The New Boundaries Reduce Distortion to 0.195754 | 1.5 | Show the resulting cell diagram and checked distortion. Distinguish this single iteration from a convergence/global-optimum claim. | E09,E17,E18 |
| p31 / S31 | S31a | The Symmetric Fixed Point Satisfies Both Update Rules | 1 | Show thresholds ±0.981599 and levels ±0.452780, ±1.510418 as the checked fixed-point example, not a theorem of uniqueness. | E09,E17,E18 |
| p31 / S31 | S31b | Its Distortion Still Exceeds the Gaussian Block Benchmark | 1 | Compare D=0.117482 with 0.0625 at 2 bits; preserve scalar-versus-block scope. Use a concise comparison exhibit rather than a dense table plus equations. | E09,E17,E18 |
| p32 / S32 | S32 | What Weight Error Predicts | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E01,E19,E22 |
| p33 / S33 | S33a | Index Bits Count Only the Payload | 1 | Show N weights→N indices of b bits→Nb payload bits, with reconstruction parameters alongside. A compressed weight needs an agreed mapping back to a number. | E10,E20 |
| p33 / S33 | S33b | Metadata Adds to the Nominal Bit Width | 1 | Hypothetical N=4096,b=4 plus one 16-bit scale per 64 weights: 16384 payload bits+1024 scale bits=4.25 bits/weight before other overhead. Label this an arithmetic example, not a measured format. | E10,E20 |
| p34 / S34 | S34a | A Narrow Grid Resolves the Bulk but Clips an Outlier | 1.75 | Use the existing bulk[-1,1], outlier8, 3-bit grid on[-1,1]: width0.25, bulk error≤0.125, outlier error7.125. Identify the last midpoint explicitly. | E10,E20 |
| p34 / S34 | S34b | A Wide Grid Covers the Outlier but Coarsens the Bulk | 1.75 | Same data and bit count, grid[-8,8]: width2, bulk error≤1, outlier error1. Read the tradeoff from matched diagrams; no universal ranking without a source/error objective. | E10,E20 |
| p35 / S35 | S35a | A Linear Output Combines Inputs with Stored Weights | 1 | Background diagram for one scalar output y=wᵀa: a is the input activation vector, w fixed weights. Replacing stored w by what changes the computation; this is not a full nonlinear model. | E10,E20 |
| p35 / S35 | S35b | Weight Error Produces an Input-Dependent Output Error | 1 | Define fixed e=what−w and derive yhat−y=eᵀa. Exhibit the same layer with the perturbation path; do not treat activations as fixed weights. | E10,E20 |
| p35 / S35 | S35c | Averaging Weights Error Directions by the Input Second Moment | 1.5 | For finite Σ=E[aaᵀ], derive E[(eᵀa)²]=eᵀΣe. Σ is covariance only for zero-mean a, not a loss Hessian; this one-layer proxy is not a network-quality guarantee. | E10,E20 |
| p36 / S36 | S36a | The Input Can Amplify One Error Direction | 1.5 | Use Σ=diag(100,1), e_1=(0.1,0), e_2=(0,0.2). Compute weight errors 0.01/0.04 and output errors 1/0.04, matching each number to its direction. | E10,E20 |
| p36 / S36 | S36b | Smaller Weight MSE Can Mean Larger Output Error | 1.5 | Read the existing two-point comparison plot with both axes named. The lesson is objective mismatch for this toy layer, not universal failure of MSE or an empirical model result. | E10,E20 |
| p37 / S37 | S37 | The Distortion Objective Changes with the Question | 2 | Use a concise three-object comparison: Gaussian RD benchmark, implementable scalar MSE, one-layer output metric. Keep their assumptions distinct and avoid new theory or a dense summary table. | E10,E20 |
| p38 / S38 | S38 | A Rate Benchmark Does Not Choose the Task Metric | 2 | Single closing recap: ideal Gaussian rate–distortion; scalar conditions/limits; output-sensitive weight error. Emphasize the three roles, not four-plus uniform black lines. | E10,E20 |
| p39 / S39 | S39 |  | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E01,E19,E22 |

### lecture08-turboquant — P4

Path: `lecture08-turboquant.html` and paired `lecture08-turboquant-note.html` under the topic prefix. 43 → 81 target pages; 90 min.

| Baseline | Output ID | Proposed title / point | Min | Required main content and exhibit | Evidence |
|---|---|---|---:|---|---|
| p1 / S01 | S01 | TurboQuant andAttention-Cache Quantization | 0.5 | Retain title, course/week/author and accurate topic/subtitle. Recompute total pages; no new substantive claim. | E01,E19,E22 |
| p2 / S02 | S02 | Contents | 0.5 | Retain the same section order and labels; update page ranges and total, matching dividers exactly. | E01,E19,E22 |
| p3 / S03 | S03a | Attention Uses Queries, Keys and Values | 1 | Introduce autoregressive token-by-token inference at one attention layer: a current query compares with keys; the associated values supply content. Spell out key–value (KV) cache; give a token/vector diagram, not unexplained symbols. | E13,E16,E20 |
| p3 / S03 | S03b | A Later Query Reuses Cached Keys and Values | 1 | Show past k_s,v_s retained and the new q_t flowing through scores q_tᵀk_s/√d, softmax weights a_t,s, then Σ_s a_t,s v_s. Explain reuse instead of recomputing past vectors; this is the computation quantization must preserve. | E13,E16,E20 |
| p4 / S04 | S04 | Rotation and Reconstruction | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E01,E19,E22 |
| p5 / S05 | S05a | Model Weights Are Shared; Caches Belong to Requests | 1 | Contrast fixed inference weights with a per-sequence cache populated as tokens arrive. Use the same token/cache picture; do not conflate cache quantization with compressing model parameters. | E13,E16,E20 |
| p5 / S05 | S05b | Online Cache Writes Motivate a Data-Oblivious Quantizer | 1 | Show a new key/value vector arriving at each step and a quantizer with rotation/codebook/sketch chosen in advance. Explain online versus offline design, without unmeasured runtime or memory-speed claims. | E13,E16,E20 |
| p6 / S06 | S06 | Small Reconstruction Error and Unbiased Products Are Different Goals | 2 | Use the existing vector/query geometry and two objective labels. Fixed unit input and query, expectation over quantizer randomness; small MSE alone does not imply zero bias. | E11,E16,E17 |
| p7 / S07 | S07a | Orthogonal Rotation Preserves Euclidean Geometry | 1 | State norm and inner-product preservation for the same orthogonal Π. One rotated-vector diagram makes the inverse Πᵀ explicit. | E11,E16,E17 |
| p7 / S07 | S07b | Reconstruction Error Can Be Measured in Rotated Coordinates | 1 | Derive norm(x−ΠᵀQ(Πx))²=norm(Πx−Q(Πx))². This moves the problem to coordinate quantization; rotation alone does not reduce error. | E11,E16,E17 |
| p8 / S08a | S08a1 | Haar Rotation Makes the Direction Uniform | 1 | For fixed unit x and independent Haar Π, show UΠ has the same law as Π for any fixed orthogonal U. Thus Πx is rotationally invariant on the sphere. | E11,E16,E17 |
| p8 / S08a | S08a2 | The Coordinates Share a Law, Not Independence | 1 | Conclude uniform sphere distribution and identical coordinate marginals by symmetry. Preserve Σ_jY_j²=1 as a visible dependence warning. | E11,E16,E17 |
| p9 / S08b | S08b1 | A Sphere Coordinate Has an Exact Beta-Type Density | 1 | State f_d(t)=Γ(d/2)/(√π Γ((d−1)/2)) (1−t²)^((d−3)/2) on −1<t<1, d≥2. Identify the normalization/domain; gamma evaluation stays in notes. | E11,E16,E17 |
| p9 / S08b | S08b2 | Finite-Dimensional Marginals Differ from a Gaussian | 1 | Read the existing density plot, with dimensions and horizontal scaling explicit. State that this is a marginal plot, not independent Gaussian coordinates. | E11,E16,E17 |
| p10 / S09 | S09a | A Scaled Coordinate Approaches a Standard Gaussian | 1 | State √d Y_j converges in distribution to N(0,1); label this an asymptotic approximation, not an exact finite-d law. | E11,E16,E17 |
| p10 / S09 | S09b | A Moment Check Does Not Prove a Tail Bound | 1 | Retain E[(√dY_j)^4]=3d/(d+2) as a finite-d check and the sphere dependence constraint. Do not infer Gaussian tail domination, exact independence or deterministic outlier removal. | E11,E16,E17 |
| p11 / S10 | S10a | One Coordinate Law Supports a Shared Scalar Codebook | 1 | Show the same f_d feeding a precomputed b-bit scalar quantizer for every coordinate. Explain why the codebook need not be fitted to each incoming vector. | E11,E16,E17 |
| p11 / S10 | S10b | Optimal Cost Requires an Optimal Codebook | 1 | Define C(f_d,b) as the optimal scalar cost; an arbitrary Lloyd fixed point does not certify that value. Separate algorithm construction from the optimality assumption in the theorem. | E11,E16,E17 |
| p12 / S11 | S11a | Encode by Rotating and Storing Coordinate Indices | 1 | Algorithm 1 encoding diagram: unit x→Πx→b-bit scalar indices, d of them. The rotation and codebook are shared. | E11,E16,E17 |
| p12 / S11 | S11b | Decode the Levels and Rotate Back | 1 | Indices→scalar levels→Πᵀ reconstruction. For a nonunit vector store its norm as side information; bd is payload only, not total storage. | E11,E16,E17 |
| p13 / S12 | S12a | Rotation Turns Vector Error into a Sum of Scalar Errors | 1.5 | Show orthogonal-error invariance followed by the sum over coordinate squared errors. This is exact for fixed unit x and Haar Π. | E11,E16,E17 |
| p13 / S12 | S12b | Linearity Uses the Marginals Without Independence | 1.5 | Take E_Π and replace each term by the same f_d integral. State explicitly that coordinates need not be independent. | E11,E16,E17 |
| p13 / S12 | S12c | Optimal Scalar Levels Give d Times the Optimal Cost | 1 | Conclude d∫(t−Q(t))²f_d(t)dt, and only for an optimal Q identify dC(f_d,b). Keep exact reduction distinct from the reported bound introduced later. | E11,E16,E17 |
| p14 / S13 | S13a | One-Bit Scalar Error Is a Quadratic in the Amplitude | 1.5 | For c sign(Y_j), use E Y_j²=1/d and c_d=E abs(Y_j) to get 1/d−2cc_d+c². One scalar-cost calculation. | E11,E16,E17 |
| p14 / S13 | S13b | The Best Amplitude Gives Total Error 1−d c_d² | 1 | Minimize at c=c_d and multiply by d; show the existing gamma expression for c_d only if it fits as the single needed expression, otherwise its evaluation remains in notes. | E11,E16,E17 |
| p14 / S13 | S13c | The Finite-Dimensional Values Are Not the Gaussian Limit | 1 | Show the existing checked d=3,16,1536 values as a compact numeric exhibit, with clear error/mean-amplitude labels. Do not add formula+table+highlight to this page. | E11,E16,E17 |
| p15 / S14 | S14a | Rotational Symmetry Forces the Mean Along x | 0.75 | For the one-bit reconstruction, use rotations fixing x to show E_Π xhat=α_d x. This is about the mean, not every reconstruction. | E11,E16,E17 |
| p15 / S14 | S14b | Projection Determines the Shrink Factor | 0.75 | Compute α_d=d c_d² from xᵀxhat=Σ_j c_d abs(Y_j). Preserve fixed unit x and expectation over Π. | E11,E16,E17 |
| p15 / S14 | S14c | MSE-Optimal Reconstruction Can Bias an Inner Product | 0.5 | Apply the mean to a fixed query: E⟨v,xhat⟩=α_d⟨v,x⟩. Distinguish unbiased reconstruction error from small MSE. | E11,E16,E17 |
| p16 / S15 | S15 | The One-Bit Mean Shrinkage Approaches 2/π | 2 | Read the existing α_d-versus-d plot and limit, with finite-d values distinct from the Gaussian limit. Mean shrinkage, not every realization parallel to x; do not add a second table. | E11,E16,E17 |
| p17 / S16 | S16a | The Paper Reports a 4^(−b) MSE Bound | 1 | State the cited Theorem 1 bound (√3π/2)4^(−b), including the paper/source and taught assumptions. Label reported theorem, not something just proved by Gaussian RD. | E11,E16,E17 |
| p17 / S16 | S16b | Read the Reported Costs Against That Bound | 1 | Use the existing b=1–4 numeric comparisons as a table or comparison exhibit alone. Preserve which numbers are the paper's approximate scalar costs and which are the theorem bound. | E11,E16,E17 |
| p18 / S17 | S17a | The Exact Reduction and the Approximation Are Different Steps | 1 | Local proof-outline exhibit: the exact sphere-coordinate reduction is proved; Gaussian approximation/scalar costs are a separately identified step in Appendix C.1. | E11,E16,E17 |
| p18 / S17 | S17b | The Reported Bound Also Uses a High-Resolution Argument | 1 | State the existing low-bit numerical/high-resolution split, including the baseline b>4 qualification. This remains a cited outline, not a new independent finite-d proof or a full Panter–Dite unit. | E11,E16,E17 |
| p19 / S18 | S18 | Residual Inner-Product Correction | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E01,E19,E22 |
| p20 / S19 | S19a | The Missing Vector Is the First-Stage Residual | 1 | Define r=x−xhat_mse and draw x=xhat_mse+r. The second stage targets this residual, not the entire vector again. | E12,E16,E17 |
| p20 / S19 | S19b | An Unbiased Residual Correction Can Remove the Bias | 1 | Condition on the first-stage result and show that a residual estimator with conditional mean r restores mean x. Identify independence of the new sketch as the coming requirement. | E12,E16,E17 |
| p21 / S20 | S20a | QJL Stores One Sign per Gaussian Row | 1 | Introduce Quantized Johnson–Lindenstrauss (QJL), fixed unit u, fixed query v, and S with d independent N(0,I_d) rows. Encode sign(Su); this is a sign sketch, not a JL concentration lesson. | E12,E16,E17 |
| p21 / S20 | S20b | The Decoder Recombines Those Signs | 1 | State uhat=√(π/2) Sᵀ sign(Su)/d using the same shared S. A row-sum diagram identifies the normalization. | E12,E16,E17 |
| p21 / S20 | S20c | The Lemma Controls Mean and Query Variance | 1.5 | State the mean and the existing exact variance/upper bound for ⟨v,uhat⟩, with fixed query independent of S. Announce the proof; avoid claiming a pointwise bound. | E12,E16,E17 |
| p22 / S21 | S21 | The QJL Proof Separates Mean from Variance | 1.5 | Retain the four-step roadmap: decompose one row, signed mean, row second moment, independent-row averaging. Define T_i once and keep the full computations on the following pages. | E12,E16,E17 |
| p23 / S22 | S22a | Split a Gaussian Row Along u and Orthogonal to u | 1.5 | Write s=gu+z with g~N(0,1), z orthogonal and independent of g. The independence is Gaussian-row structure, not sphere-coordinate independence. | E12,E16,E17 |
| p23 / S22 | S22b | The Orthogonal Component Has Zero Signed Mean | 1 | Since sign(sᵀu)=sign(g), show E[z sign(g)]=0 by independence and E z=0. Keep the conditioning argument visible. | E12,E16,E17 |
| p23 / S22 | S22c | The Parallel Component Contributes E abs(g) | 1.5 | Evaluate E[g sign(g)]=E abs(g)=√(2/π) by the elementary Gaussian integral. Conclude E[s sign(sᵀu)]=√(2/π)u. | E12,E16,E17 |
| p24 / S23 | S23a | Each Query-Row Contribution Has the Right Mean | 1 | For T_i=s_iᵀv sign(s_iᵀu), project the preceding vector expectation onto v. Label the fixed-query assumption. | E12,E16,E17 |
| p24 / S23 | S23b | Decoder Normalization Makes the Estimate Unbiased | 1 | Average d rows and multiply by √(π/2); show E⟨v,uhat⟩=⟨v,u⟩. Row independence is not needed for this mean step. | E12,E16,E17 |
| p25 / S24 | S24a | Squaring Removes the Sign from the Second Moment | 1 | Use sign²=1 a.s. to get E T_i²=E(s_iᵀv)²=norm(v)². Explain why no independence between sign and projection is needed. | E12,E16,E17 |
| p25 / S24 | S24b | Subtracting the Mean Gives the Row Variance | 1 | Compute Var(T_i)=norm(v)²−(2/π)⟨v,u⟩². This prepares the independent-row averaging step. | E12,E16,E17 |
| p26 / S25 | S25a | Independent Rows Reduce the Query Variance by d | 2 | Derive Var⟨v,uhat⟩=(π/(2d))norm(v)²−⟨v,u⟩²/d≤π norm(v)²/(2d). Mark where row independence is used. | E12,E16,E17 |
| p26 / S25 | S25b | A Seeded Simulation Checks the Exact Formula | 1.5 | Separate the existing d=16,40000-draw simulation from the proof: simulated mean −1.0802 versus −1.0860; variance1.9254 versus1.9264. Label our simulation, seed20261222; not a paper benchmark. | E12,E16,E17 |
| p27 / S26 | S26 | QJL Is Unbiased for a Fixed Independent Query | 1.5 | Local proof recap with exact mean/variance and upper bound, independent Gaussian rows and fixed query assumptions. One compact chain, not another global summary. | E12,E16,E17 |
| p28 / S27 | S27a | Use b−1 Bits for the First-Stage Reconstruction | 1 | Algorithm 2: encode the MSE stage, form r and γ=norm(r). Total integer b≥2 in this course. The residual is determined before the independent sketch. | E12,E16,E17 |
| p28 / S27 | S27b | Use One More Bit per Coordinate for the Residual Direction | 1.5 | For γ>0, u=r/γ; store sign(Su), then decode xhat_mse+γ uhat. Show the two-stage encode/decode path with independent S. | E12,E16,E17 |
| p28 / S27 | S27c | The Residual Scale Is Side Information | 1 | Store γ exactly in the mathematical guarantee, plus any original norm; γ=0 means zero correction with no division. Rounded scales change the guarantee, not a free implementation detail. | E12,E16,E17 |
| p29 / S28 | S28a | Condition on the First Stage Before Using QJL | 1.25 | Given Π and its reconstruction, r,γ,u are fixed and S remains independent. Express the query error as γ times the QJL query error; fixed v is independent of all quantization randomness. | E12,E16,E17 |
| p29 / S28 | S28b | Conditional Unbiasedness Survives Averaging | 1.25 | Apply the QJL mean conditional on the first stage, then the tower property to get the corrected query's unconditional mean. Treat γ=0 as zero error. | E12,E16,E17 |
| p30 / S29 | S29a | Residual Scale Multiplies the Conditional Variance | 1 | Use the conditional query-error expression to obtain γ² times the QJL variance. The scale is fixed under the conditioning. | E12,E16,E17 |
| p30 / S29 | S29b | Conditional MSE Is Bounded by Residual Energy | 1 | Bound by π norm(v)² norm(r)²/(2d). It is a conditional expectation over S, not a pointwise error guarantee. | E12,E16,E17 |
| p31 / S30 | S30a | Average the Conditional Bound over the Rotation | 2 | Use conditional zero mean to identify total query MSE with E_Π conditional variance, then bound by π norm(v)² E_Π norm(r)²/(2d). Do not replace expected residual energy by pointwise energy. | E12,E16,E17 |
| p31 / S30 | S30b | The Seeded Residual Experiment Checks the Tower Step | 1.5 | Use the existing d=8,b=2,30000-draw simulation, seed20261222: query MSE about0.165 versus averaged conditional variance0.167. Label simulation and its finite-sample status, not a new result. | E12,E16,E17 |
| p32 / S31 | S31a | The Exact Reduction Uses the First Stage's MSE | 1 | Local recap: D_prod≤π norm(v)² D_mse(b−1)/(2d). This reduction was proved independently of the paper's scalar-cost bound. | E12,E16,E17 |
| p32 / S31 | S31b | Importing the Reported Bound Gives the Final Constant | 1 | Substitute Theorem1 and simplify to √3π² norm(v)² 4^(−b)/d, total b≥2. Mark the imported premise explicitly; π² is not π/2. | E12,E16,E17 |
| p33 / S32 | S32a | Indices and Signs Total bd Payload Bits | 1 | Count d(b−1)+d=bd with a two-part payload diagram. This is the stated total per-coordinate bit budget. | E12,E16,E17 |
| p33 / S32 | S32b | Scales and Shared Parameters Are Additional | 1 | Distinguish per-vector γ/original norm from shared rotation/sketch seeds and codebook. No claim that nominal payload alone equals device memory. | E12,E16,E17 |
| p34 / S33 | S33a | The Published Product-Quantizer Errors Are Centered Near Zero | 1.25 | Use only the existing b=2 TurboQuantprod crop of Figure1, full figure-reading space and a key: signed inner-product error versus count×10^7. Setting DBpedia,d=1536 embeddings; not a KV experiment. No new value read from pixels. | E13,E16 |
| p34 / S33 | S33b | The MSE-Quantizer Histogram Shows a Bias | 1.25 | Use only the existing b=2 TurboQuantmse crop. Compare its centre with zero, not panel widths: horizontal ranges differ. Repeat enough setting/axis context to stand alone; source/provenance stays on slide and in note. | E13,E16 |
| p35 / S34 | S34 | Attention and Evidence | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E01,E19,E22 |
| p36 / S35 | S35a | A Stored Key Supplies a Later Attention Score | 1.25 | Map fixed key k_s/norm(k_s) to x and query q_t to v; norm is stored. Then the corrected dot product and its 1/√d score are unbiased under the proved independence assumptions. | E12,E13,E16,E17,E20 |
| p36 / S35 | S35b | Adaptive Queries Are Outside This Fixed-Query Guarantee | 1.25 | Show the dependence boundary: a later query may depend on earlier quantized outputs/shared randomness. Do not assert unbiasedness for that case; experiments test the full model. | E12,E13,E16,E17,E20 |
| p37 / S36 | S36a | Fixed Attention Weights Preserve an Unbiased Value Average | 1 | For deterministic a_s≥0,Σa_s=1 independent of quantizer randomness, derive EΣa_s vhat_s=Σa_s v_s. Unbiased vectors follow by applying the fixed-query claim to coordinate basis vectors. | E12,E13,E16,E17,E20 |
| p37 / S36 | S36b | The Same Fixed Weights Give a Jensen Error Bound | 1 | State norm(Σa_s e_s)²≤Σa_s norm(e_s)², using the same weights on both outputs. This does not bound errors from changed/random attention weights; unconditional value means alone do not fix that. | E12,E13,E16,E17,E20 |
| p38 / S37 | S37a | Unbiased Scores Can Enter a Nonlinear Softmax | 1 | Existing two-score example: true gap1, noisy gap0 or2 equally likely, so the gap is unbiased. Show the two branches before applying the sigmoid/softmax. | E12,E13,E16,E17,E20 |
| p38 / S37 | S37b | The Average Softmax Weight Is Still Biased | 1 | Compare (sigmoid0+sigmoid2)/2≈0.6904 with sigmoid1≈0.7311 using the existing plot. This concrete counterexample rejects an automatic end-to-end guarantee. | E12,E13,E16,E17,E20 |
| p39 / S38 | S38a | Count the Cached Scalars by Their Roles | 1 | For batch1, count two vectors×L layers×H_kv KV heads×d coordinates×T tokens=2LH_kv dT. Define each factor; KV-head count need not equal query-head count. | E12,E13,E16,E17,E20 |
| p39 / S38 | S38b | Payload Scales with Context, but Metadata Remains | 1 | Compare per-vector16d bits with bd plus side information, and linear growth in T. Batch size multiplies the count; do not invent model-specific GB savings or throughput. | E12,E13,E16,E17,E20 |
| p40 / S39 | S39a | The Paper Tests Cache Quantization on an LLM | 1 | Introduce the reported LongBench experiment before the bars: Llama-3.1-8B-Instruct, three cache settings, a reported aggregate score with higher better. It measures full-model tasks, not only vector MSE. Use only the existing Table1 context. | E12,E13,E16,E17,E20 |
| p40 / S39 | S39b | At 3.5 Bits, the Reported Rounded Average Matches | 2.5 | Full-width three-bar re-render: FullCache16=50.06, TurboQuant2.5=49.74, TurboQuant3.5=50.06, zero-based score axis. One model/reported average/no error bars; not statistical equivalence or identical category scores. Keep neutral LongBench label and both source naming discrepancies in notes. | E12,E13,E16,E17,E20 |
| p41 / S40 | S40a | The Proof Assumes Haar Rotation and Gaussian Sketch Rows | 1 | State the ideal random-matrix assumptions used in the exact derivations. A matrix/assumption comparison names their separate roles. | E12,E13,E16,E17,E20 |
| p41 / S40 | S40b | Structured Fast Transforms Are an Implementation Choice | 1 | Explain randomized Hadamard-style transforms versus dense ideal matrices, preserving the existing O(d log d) versus O(d²) operation-count context. Do not claim the ideal proofs automatically hold unchanged or give measured speedups. | E12,E13,E16,E17,E20 |
| p42 / S41 | S41 | A Vector Guarantee Still Needs a Model-Level Test | 1.5 | Single global recap: rotation/MSE→residual correction→fixed-query product guarantee→bounded empirical attention evidence. No automatic softmax/task-quality guarantee. | E12,E13,E16,E17,E20 |
| p43 / S42 | S42 |  | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E01,E19,E22 |

### problems05-mi-bottleneck — P5

Path: `problems05-mi-bottleneck.html` and paired `problems05-mi-bottleneck-note.html` under the topic prefix. 19 → 29 target pages; 40 min.

| Baseline | Output ID | Proposed title / point | Min | Required main content and exhibit | Evidence |
|---|---|---|---:|---|---|
| p1 / S01 | S01 | MI and Bottlenecks | 0.5 | Retain title, course/week/author and accurate topic/subtitle. Recompute total pages; no new substantive claim. | E14,E15,E21 |
| p2 / S02 | S02a | Recall: Zero MI Means Independence | 0.5 | Recall the finite-alphabet factorization criterion I(A;B)=0 iff p_AB=p_Ap_B. One law/factorization exhibit, bits. | E14,E15,E21 |
| p2 / S02 | S02b | Recall: The Chain Rule Has a Conditional Term | 0.75 | State I(A;B,C)=I(A;B)+I(A;C∣B); distinguish conditional from unconditional information without revealing the counterexample. | E14,E15,E21 |
| p2 / S02 | S02c | Recall: A Markov Chain Cannot Increase Information | 0.75 | Show A→B→C and DPI I(A;C)≤I(A;B). State the Markov hypothesis; the three recall pages replace the crowded fact table. | E14,E15,E21 |
| p3 / S03 | S03 | Pairwise Is Not Joint | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E14,E15,E21 |
| p4 / S04 | S04a | Read the Pairwise-Zero Hypotheses | 1 | First part of the exact Midterm2026 P1(1) quote: binary X,Y_1,Y_2 and the two zero MIs. Use source wording in order, stopping before its conclusion; no premature solution. | E14,E15,E21 |
| p4 / S04 | S04b | Does the Pair Also Have Zero Information? | 1 | Complete the original implication and “Prove or provide a counterexample.” The original statement remains verbatim across the pair, with bits and source label; visually distinguish hypotheses from target. | E14,E15,E21 |
| p5 / S05 | S05 | Work: Build or Reject the Implication | 6 | Preserve the full uninterrupted6-minute student work pause. Present the two possible deliverables (proof or complete counterexample law) and require all three MIs; no answer revealed before the pause. | E14,E15,E21 |
| p6 / S06 | S06 | A Parity Construction Is a Counterexample | 2 | Explicit answer no; independent fair Y_1,Y_2 and X=Y_1 XOR Y_2. Use the existing construction diagram with XOR explained, then verify its claims in the following pages. | E14,E15,E21 |
| p7 / S07 | S07a | Four Equally Likely Triples Form the Support | 1 | Use the existing parity table, retaining all four outcomes and their probability1/4; table rows count toward capacity. Explain only how columns encode triples. | E14,E15,E21 |
| p7 / S07 | S07b | The Other Four Triples Have Probability Zero | 1 | Complete the full-law reading: XOR fixes X for each input pair. A support/complement diagram or explicit zero-mass rule completes the counterexample without crowding the table page. | E14,E15,E21 |
| p8 / S08 | S08a | Compute the Joint Probability for One Observed Bit | 1.5 | For every (x,y_1), p(x,y_1)=P(Y_1=y_1,Y_2=x XOR y_1)=1/4. Show the event identity and independent fair inputs. | E14,E15,E21 |
| p8 / S08 | S08b | The Joint Law Factors for Either Single Observation | 1.5 | Compute p(x)p(y_1)=1/4, conclude independence and zero MI; swap labels for Y_2. Retain p(x∣y_1)=1/2 as the intuitive reading, not a replacement proof. | E14,E15,E21 |
| p9 / S09 | S09 | The Pair Determines X and Carries One Bit | 2 | Retain I(X;Y_1,Y_2)=H(X)−H(X∣Y_1,Y_2)=1−0. Explicitly conclude that the implication is false while each separate observation has zero MI. | E14,E15,E21 |
| p10 / S10 | S10a | The Chain Rule Includes One Conditional Bit | 0.5 | Insert I(X;Y_1)=0 and I(X;Y_1,Y_2)=1 in the chain rule to locate I(X;Y_2∣Y_1)=1. | E14,E15,E21 |
| p10 / S10 | S10b | Conditional Information Is Not the Same as Unconditional Information | 0.5 | Compute H(X∣Y_1)−H(X∣Y_1,Y_2)=1−0 and contrast I(X;Y_2)=0. Explicitly reject summing the two unconditional zeros. | E14,E15,E21 |
| p11 / S11 | S11 | A Bottleneck Limits Dependence | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E14,E15,E21 |
| p12 / S12a | S12a | Set Up the Narrow Middle | 1 | Preserve the first exact sentence of Midterm2026P1(2), n→k→m diagram and k<n,m>k. Keep the source label and the remaining quote on the subsequent split pages. | E14,E15,E21 |
| p13 / S12b | S12b1 | The Factorization States the Markov Property | 0.5 | Split inherited S12b: continue the exact source wording through the alphabets and p(x_1,x_2,x_3)=p(x_1)p(x_2∣x_1)p(x_3∣x_2). Preserve all n,k,m conditions from the preceding setup. | E14,E15,E21 |
| p13 / S12b | S12b2 | The Required Ceiling Is log2 k | 0.5 | Complete the original question's target I(X_1;X_3)≤log k. Clearly label guided retrieval of the taught bottleneck argument, not a distinct unseen assignment. | E14,E15,E21 |
| p14 / S13 | S13 | Work: Name Every Inequality | 6 | Preserve the full6-minute guided-retrieval pause, not new independent homework. Require the chain to log2 k, named justifications, and where the Markov/alphabet assumptions enter. | E14,E15,E21 |
| p15 / S14 | S14a | Expand the Chain Through the Middle Variable | 1.5 | Use the Markov zero term in the X_2-first chain expansion of I(X_1;X_2,X_3). State why conditional MI is zero. | E14,E15,E21 |
| p15 / S14 | S14b | A Second Expansion Proves the DPI Step | 1.5 | Expand through X_3, use nonnegative residual conditional MI and compare to obtain I(X_1;X_3)≤I(X_1;X_2). No alphabet size used yet. | E14,E15,E21 |
| p16 / S15 | S15a | The Middle Entropy Is at Most log2 k | 1 | Show I(X_1;X_2)≤H(X_2)≤log2 k and combine with DPI. Name conditional-entropy nonnegativity and the cardinality bound. | E14,E15,E21 |
| p16 / S15 | S15b | Equality Requires All Three Steps to Be Tight | 1 | State the three baseline equality conditions with their corresponding inequality: zero residual CMI, X_2 a function of X_1, uniform middle variable. These are instructor explanation, not added exam requirements. | E14,E15,E21 |
| p17 / S16 | S16a | A 4–2–4 Chain Keeps One Shared Bit | 1.5 | Use independent fair B,U,V, X_1=(B,U),X_2=B,X_3=(B,V). Show the existing state diagram and explain the factorization through B; all endpoint states have positive marginal probability. | E14,E15,E21 |
| p17 / S16 | S16b | The Expansion Attains, but Does Not Exceed, One Bit | 1.5 | Compute H(X_3)=2 and H(X_3∣X_1)=1, so MI=1=log2 2. Identify this as an instructor sharpness example; verify equality conditions in notes. | E14,E15,E21 |
| p18 / S17 | S17 | Joint Laws and Bottlenecks Defeat Two Different Intuitions | 2 | Single synthesis: pairwise zero need not mean jointly zero; more output states cannot exceed the bottleneck ceiling. Use two labelled short branches, not a paragraph wall. | E14,E15,E21 |
| p19 / S18 | S18 |  | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E14,E15,E21 |

### problems06-continuous-maxent — P5

Path: `problems06-continuous-maxent.html` and paired `problems06-continuous-maxent-note.html` under the topic prefix. 19 → 27 target pages; 40 min.

| Baseline | Output ID | Proposed title / point | Min | Required main content and exhibit | Evidence |
|---|---|---|---:|---|---|
| p1 / S01 | S01 | Differential Entropy andMaximum Entropy | 0.5 | Retain title, course/week/author and accurate topic/subtitle. Recompute total pages; no new substantive claim. | E03,E14,E18 |
| p2 / S02 | S02a | Recall: These Answers Use Natural Logarithms | 0.5 | Prominently set ln/nats and bits=nats/ln2. Recall the differential entropy integral with its existence condition. | E03,E14,E18 |
| p2 / S02 | S02b | Recall: Scaling and KL Keep Their Form in Nats | 1 | State h(cX)=h(X)+ln c for c>0 and continuous KL nonnegativity/equality. Two short Recall exhibits; no premature solution of the exponential question. | E03,E14,E18 |
| p3 / S03 | S03 | Exponential Entropy and Scaling | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E03,E14,E18 |
| p4 / S04 | S04a | Read the Density and the Entropy Convention | 1 | First part of exact Final2026 P1 stem: h integral in nats and X~Exp(λ) with the given density/support. λ>0 rate is a separately marked instructor clarification. | E03,E14,E18 |
| p4 / S04 | S04b | Compute h for the Given Exponential | 1 | Complete part(a)'s exact request; visually identify normalization and first moment as quantities in the density, without solving the work pause in advance. Preserve original words across the pair. | E03,E14,E18 |
| p5 / S05 | S05 | Work: Integrate the Log Density | 4 | Preserve the full4-minute pause: log first, split normalization and first moment, nats. Use distinct steps and withhold the worked answer until S06 children. | E03,E14,E18 |
| p6 / S06 | S06a | Taking the Log Separates Two Expectations | 1 | Write ln f=lnλ−λx and h=−lnλ+λE X. This is the first solution step, after the work pause. | E03,E14,E18 |
| p6 / S06 | S06b | Normalization and Mean Give 1−lnλ | 1 | Evaluate the two existing integrals, 1 and1/λ, to obtain the answer in nats. The integral explanation stays on main. | E03,E14,E18 |
| p6 / S06 | S06c | The Answer Can Be Negative Without Negative Storage | 1 | At λ=2 give0.307nats≈0.443bits; for λ>e it is negative. Use the units comparison as the exhibit, not an unrelated code-length claim. | E03,E14,E18 |
| p7 / S07 | S07 | Scale the Variable in Two Ways | 2 | Preserve exact part(b) wording and both requested routes, scaling rule and distribution identification. Distinct route labels improve readability without removing the original question. | E03,E14,E18 |
| p8 / S08 | S08 | Work: Verify Both Routes | 3 | Preserve the full3-minute pause. Route(i) scaling; route(ii) CDF, distribution/rate, then entropy. Do not replace work time with new context pages. | E03,E14,E18 |
| p9 / S09 | S09 | The Scaling Rule Adds ln c | 2 | Retain route(i), c>0, density-Jacobian explanation and h(Y)=1−lnλ+ln c. The full taught Jacobian proof stays in notes as before; this exercise requires applying it, not re-proving it. | E03,E14,E18 |
| p10 / S10 | S10a | Scaling Divides the Exponential Rate by c | 1 | Derive F_Y(y)=F_X(y/c)=1−exp(−(λ/c)y), y≥0, so Y~Exp(λ/c). Explain rate versus mean. | E03,E14,E18 |
| p10 / S10 | S10b | The Distribution Route Agrees with the Scaling Rule | 1 | Apply part(a) to λ/c and recover1−lnλ+ln c. Retain λ=1,c=2 numerical check; both required routes are now explicitly answered. | E03,E14,E18 |
| p11 / S11 | S11 | A Mean Constraint Selects the Exponential | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E03,E14,E18 |
| p12 / S12 | S12 | Prove Maximum Entropy over All Positive-Support Densities | 2 | Preserve exact part(c) wording, support(0,∞),meanμ and candidate density, with μ>0 labelled clarification. Emphasize “all” without making the whole quote bold; do not pre-solve the work pause. | E03,E14,E18 |
| p13 / S13 | S13 | Work: Choose the KL Reference | 6 | Preserve the full6-minute pause with the existing staged hint (after about3minutes if needed). Competitor g is arbitrary with fixed support/mean; no unlabelled new assumption. | E03,E14,E18 |
| p14 / S14 | S14a | Compare an Arbitrary Competitor with the Candidate | 1 | Fix any density g on(0,∞) of mean μ>0, f=Exp(1/μ). The reference is positive on the support, so the KL comparison is admissible. | E03,E14,E18 |
| p14 / S14 | S14b | KL Leaves a Cross-Term to Evaluate | 1 | Expand0≤D(g∥f)=−h(g)−E_g ln f, retaining the finite/extended-entropy convention. Do not assume g is exponential. | E03,E14,E18 |
| p15 / S15 | S15a | The Reference Log Density Is Linear in x | 1.5 | Substitute ln f=−lnμ−x/μ into the cross-term. Identify the only unknown expectation as E_g X. | E03,E14,E18 |
| p15 / S15 | S15b | The Mean Constraint Fixes the Cross-Term | 1.5 | Insert E_g X=μ to obtain E_g ln f=−lnμ−1 for every admissible g. One calculation, no unsupported equality of densities. | E03,E14,E18 |
| p16 / S16 | S16 | The Mean Constraint Gives h(g)≤1+lnμ | 2 | Retain the KL substitution and upper bound, including the h(g)=−∞ case; attainment is established next. Extended-entropy justification remains in the paired note. | E03,E14,E18 |
| p17 / S17 | S17a | The Candidate Attains the Upper Bound Uniquely | 1 | Use h(f)=1+lnμ and equality of KL iff g=f a.e. to complete the maximum-entropy proof. No table on this equation page. | E03,E14,E18 |
| p17 / S17 | S17b | Other Mean-One Densities Have a Positive KL Gap | 1 | Retain the instructor illustration Exp1/Gamma(shape2,scale1/2)/Uniform(0,2), entropies1,0.884,0.693nats and gaps0,0.116,0.307. A compact table or comparison exhibit with no extra display/highlight; not an exam subpart. | E03,E14,E18 |
| p18 / S18 | S18 | The Three Answers Follow from Their Constraint Matches | 1.5 | Keep the recap table of parts(a)–(c) in nats and conversion to bits. Four table rows plus one unit line fill the5-element budget; no added Point paragraph or highlight. No new question. | E03,E14,E18 |
| p19 / S19 | S19 |  | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E03,E14,E18 |

### problems07-rate-distortion — P6

Path: `problems07-rate-distortion.html` and paired `problems07-rate-distortion-note.html` under the topic prefix. 20 → 32 target pages; 40 min.

| Baseline | Output ID | Proposed title / point | Min | Required main content and exhibit | Evidence |
|---|---|---|---:|---|---|
| p1 / S01 | S01 | Distortion Constraints andReproduction Alphabets | 0.5 | Retain title, course/week/author and accurate topic/subtitle. Recompute total pages; no new substantive claim. | E05,E07,E14 |
| p2 / S02 | S02a | Recall: RD Minimizes Information over a Feasible Set | 1 | State R_I(D), expected distortion≤D, and the distinction between a budget and actual distortion. No guarantee that an optimizer always saturates the budget. | E05,E07,E14 |
| p2 / S02 | S02b | Recall the Fair-Bit Hamming Benchmark | 1 | State H_b with endpoint convention and1−H_b(D) for0≤D≤1/2, zero beyond. This prepares the later comparison without solving the forbidden-error problem. | E05,E07,E14 |
| p3 / S03 | S03 | A Forbidden Reconstruction | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E05,E07,E14 |
| p4 / S04 | S04a | Read the Information RD Optimization and Its Source | 1.5 | Start exact Final2024 P1 in its original order: the RD minimization request and fair binary source, through “and distortion”. The optimization is the exhibit; do not insert a bounded-distortion coding claim. | E05,E07,E14 |
| p4 / S04 | S04b | One Reconstruction Error Is Forbidden | 1.5 | Continue the exact quote with its piecewise cost, alphabets and final explanatory sentence. The cost display is the exhibit; the two pages together preserve every original word, symbol and hypothesis. | E05,E07,E14 |
| p5 / S05 | S05 | Work: Parameterize Every Feasible Joint Law | 6 | Preserve the full6-minute work pause and blank joint table with row sums1/2. Ask for the free parameter interval before optimizing; no premature t=D answer. | E05,E07,E14 |
| p6 / S06 | S06a | Positive Mass on the Forbidden Cell Is Infeasible | 1 | For every finite D, p(0,1)>0 gives infinite expected distortion. Show the forbidden cell and the zero-mass convention, not an arithmetic ambiguity0×∞. | E05,E07,E14 |
| p6 / S06 | S06b | The First Joint-Law Row Is Now Fixed | 1 | Conclude p(0,1)=0 and p(0,0)=1/2 from the source marginal. This is the first step in describing every feasible law. | E05,E07,E14 |
| p7 / S07 | S07a | One Joint Mass Parameterizes the Remaining Row | 1 | Use the full table(1/2,0;t,1/2−t) with its row sums. Treat the table as the exhibit and keep its body-element budget. | E05,E07,E14 |
| p7 / S07 | S07b | Probability and Distortion Bound the Parameter | 1 | Compute E d=t and0≤t≤min(D,1/2). Distinguish joint t from conditional flip probability2t; do not set t=D yet. | E05,E07,E14 |
| p8 / S08 | S08a | The Output Marginal Gives H_b(1/2−t) | 1 | Sum the joint table's second column to obtain P(Xhat=1)=1/2−t and its entropy. | E05,E07,E14 |
| p8 / S08 | S08b | The Conditional Entropy Is Half of H_b(2t) | 1 | For X=0 the output is deterministic; for X=1 the flip probability is2t. Average with source probabilities1/2. | E05,E07,E14 |
| p8 / S08 | S08c | Subtracting Leaves a One-Variable Objective | 1 | Write I(t)=H_b(1/2−t)−1/2 H_b(2t) and check I(0)=1,I(1/2)=0. The parameter interval remains visible. | E05,E07,E14 |
| p9 / S09 | S09a | Differentiate the Objective on Its Interior | 1.5 | Recall H_b′(p)=log2((1−p)/p), apply the chain rule, and simplify I′(t)=log2[2t/(1+2t)]. Show the cancellation,0<t<1/2. | E05,E07,E14 |
| p9 / S09 | S09b | A Negative Derivative Identifies the Optimum | 1.5 | Use continuity at endpoints and strict decrease inside to obtain t*=min(D,1/2). Full-budget use for D≤1/2 is proved, not assumed from the question. | E05,E07,E14 |
| p10 / S10 | S10a | At D=0, Exact Reproduction Needs One Bit | 1 | Show t*=0, Xhat=X and I=1. One endpoint law, not a multi-purpose table. | E05,E07,E14 |
| p10 / S10 | S10b | At D≥1/2, Constant Zero Gives Zero Rate | 1 | Show t*=1/2, Xhat≡0, actual distortion1/2. It never uses the forbidden cell and may spend less than D. | E05,E07,E14 |
| p11 / S11 | S11a | Substitute the Optimum into the RD Formula | 1 | State the full piecewise answer with both regimes and endpoints. This is the direct answer to original P1. | E05,E07,E14 |
| p11 / S11 | S11b | Check the Formula at Representative Budgets | 0.5 | Retain D=0,0.1,0.25,0.5 giving1,0.610,0.311,0 bits as a small numerical exhibit separate from the piecewise display. | E05,E07,E14 |
| p12 / S12 | S12 | Forbidding an Error Raises This RD Curve | 1.5 | Read the existing generated plot: forbidden distortion dominates Hamming, feasible set shrinks, at D=1/4 rates0.311 versus0.189. Axes/legend/limits explicit; instructor comparison, not exam subpart. | E05,E07,E14 |
| p13 / S13 | S13 | A Larger Reproduction Alphabet | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E05,E07,E14 |
| p14 / S14a | S14a | Keep the Original RD Problem Fixed | 1 | Preserve the first exact sentence of Final2024P3 and old p(x),D,distortion entries. Original source/alphabets remain visible; the new column is introduced on the next pair. | E05,E07,E14 |
| p15 / S14b | S14b1 | The New Reproduction Symbol Adds One Distortion Column | 0.5 | Split inherited S14b, continuing original P3 quote through the new symbol and its arbitrary costs; old entries stay unchanged. Use the column-addition exhibit. | E05,E07,E14 |
| p15 / S14b | S14b2 | Does This Make the Minimum Increase or Decrease? | 0.5 | Complete the exact source question, with source law and budget held fixed. No dominance condition on the new column; solution follows the work pause. | E05,E07,E14 |
| p16 / S15 | S15 | Work: Embed the Old Optimizer | 4 | Preserve the full4-minute pause, arbitrary new distortion column and hint that old channels remain usable. Make the requested inequality clear without giving it before the pause. | E05,E07,E14 |
| p17 / S16 | S16a | Extend Any Old Channel by a Zero-Probability Column | 1 | Define the new conditional law equal to the old on old symbols, zero on the new one. Show the embedding with unchanged joint mass and expected cost. | E05,E07,E14 |
| p17 / S16 | S16b | The Enlarged Feasible Set Cannot Raise RD | 1 | Information is unchanged for every embedded old channel; taking the minimum gives new R≤old R. Explicitly answer “decreases or stays equal,” not necessarily strictly decreases. | E05,E07,E14 |
| p18 / S17 | S17a | A Duplicate Symbol Can Be Merged Back | 1 | Instructor example: duplicate an old distortion column, then map the duplicate back. Show distortion unchanged under that deterministic map. | E05,E07,E14 |
| p18 / S17 | S17b | DPI Proves Equality for the Duplicate Example | 1 | Use I(X;merged output)≤I(X;new output) to obtain old R≤new R; combine with the previous bound for equality. No unproved strict-improvement claim. | E05,E07,E14 |
| p19 / S18 | S18 | Constraints and Choices Move RD in Opposite Directions | 2 | Single synthesis with feasible-set diagrams: forbid a cell→no smaller R; add a reproduction choice→no larger R. Preserve the two explicit answers and equality possibility without a dense paragraph. | E05,E07,E14 |
| p20 / S19 | S19 |  | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E05,E07,E14 |

### problems08-gaussian-pair — P6

Path: `problems08-gaussian-pair.html` and paired `problems08-gaussian-pair-note.html` under the topic prefix. 24 → 39 target pages; 40 min.

| Baseline | Output ID | Proposed title / point | Min | Required main content and exhibit | Evidence |
|---|---|---|---:|---|---|
| p1 / S01 | S01 | RD of an IndependentGaussian Pair | 0.5 | Retain title, course/week/author and accurate topic/subtitle. Recompute total pages; no new substantive claim. | E08,E14 |
| p2 / S02 | S02 | Contents | 0.5 | Retain the same section order and labels; update page ranges and total, matching dividers exactly. | E08,E14 |
| p3 / S03 | S03a | The Source Coordinates Are Independent Gaussians | 1 | First part of the exact Final2026 P2 source setup: X_1,X_2 independent, variancesσ_i²>0, squared error summed over coordinates. Nondegeneracy is a labelled clarification. | E08,E14 |
| p3 / S03 | S03b | The Reproduction Pair May Still Be Coupled | 1 | Complete/restate the original setup with the joint test-channel diagram. Independence belongs to the source, not to an arbitrary decoder or reproduction pair. | E08,E14 |
| p4 / S04a | S04a | The Rate Minimizes Information over Vector Channels | 1 | Preserve the quoted vector RD definition/units and explicit existing abridgment marker. Bits per vector and summed distortion budget; update the paired-note locator to the scalar Recall after splitting. | E08,E14 |
| p5 / S04b | S04b | The Target Is a Minimum over Nonnegative Distortion Splits | 1 | Preserve the quoted allocation formula with D_1,D_2≥0 and sum≤D. This is the target, not a request for reverse water filling. | E08,E14 |
| p6 / S05 | S05a | Recall Scalar Gaussian Information RD | 1 | State the piecewise R_i(D_i), including zero at/above variance and infinity at D_i=0; bits and positive variances. | E08,E14 |
| p6 / S05 | S05b | Recall the Scalar Achieving Constructions | 1 | Interior D_i uses the independent backward Gaussian channel; saturation uses constant0. Separate these constructions from the displayed piecewise formula. | E08,E14 |
| p7 / S06 | S06 | Decoupling | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E08,E14 |
| p8 / S07 | S07a | Part (a) Asks for a Bound for Every Joint Law | 0.5 | First portion of the exact part(a) statement and its decoupling inequality. Explicitly allow coupled reproductions; this is not an assumed product channel. | E08,E14 |
| p8 / S07 | S07b | Read the Original Entropy Hint with Its Scope | 0.5 | Complete the exact hint about independence, chain rule and conditioning. The separate instructor qualification is finite entropy terms; the work slide offers the MI-chain route for general cases. | E08,E14 |
| p9 / S08 | S08 | Work: Locate the Source-Independence Step | 3 | Preserve the full3-minute pause. Clearly separate the entropy-hint finiteness caveat from the MI-chain alternative; no infinity-minus-infinity. Retain the entropy route in the note as an optional valid finite-term solution. | E08,E14 |
| p10 / S09 | S09a | Expand the Vector MI into Two Terms | 1 | With Y=(Xhat_1,Xhat_2), use I(X_1,X_2;Y)=I(X_1;Y)+I(X_2;Y∣X_1). All MI terms are in[0,∞]. | E08,E14 |
| p10 / S09 | S09b | Independence Removes One Nonnegative Term | 1 | Expand I(X_2;Y,X_1)=I(X_2;X_1)+I(X_2;Y∣X_1) and use I(X_2;X_1)=0. This is the single source-independence step. | E08,E14 |
| p10 / S09 | S09c | Rewrite the Vector MI Without Subtracting Infinities | 1 | Combine to obtain I(X_1;Y)+I(X_2;Y,X_1). The proof uses only sums; no entropy difference is silently applied to a singular reproduction. | E08,E14 |
| p11 / S10 | S10a | Keep Only the First Coordinate's Reconstruction | 1 | Use the MI chain rule/nonnegativity to get I(X_1;Y)≥I(X_1;Xhat_1). Name the observation being dropped. | E08,E14 |
| p11 / S10 | S10b | Keep Only the Second Reconstruction and Add | 1 | Similarly I(X_2;Y,X_1)≥I(X_2;Xhat_2); add to conclude part(a). Retain validity with infinite MI terms. | E08,E14 |
| p12 / S11 | S11 | Lower Bound | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E08,E14 |
| p13 / S12 | S12a | Part (b) Requests the Allocation Lower Bound | 0.5 | First part of the exact converse question and inequality, with D_i≥0 as already established. The minimum ranges over feasible distortion splits. | E08,E14 |
| p13 / S12 | S12b | The Hint Assigns a Distortion to Each Marginal | 0.5 | Complete the original hint: fix any feasible joint channel, set D_i from its actual MSE, apply(a) and scalar RD. Preserve wording/hypotheses rather than dropping a long sentence. | E08,E14 |
| p14 / S13 | S13 | Work: Name the Marginal Distortions | 3 | Preserve the full3-minute pause with the joint→marginal→scalar-bound diagram. Students define D_i from an arbitrary feasible channel and verify the split constraint. | E08,E14 |
| p15 / S14 | S14a | A Feasible Vector Channel Induces a Feasible Split | 1 | Define D_i=E[(X_i−Xhat_i)²]≥0 and show D_1+D_2≤D from additivity. The split depends on this arbitrary channel. | E08,E14 |
| p15 / S14 | S14b | Each Marginal Is a Competitor in Its Scalar Problem | 1 | Therefore I(X_i;Xhat_i)≥R_i(D_i). If D_i=0, exact continuous recovery gives both sides infinity; retain this endpoint reasoning. | E08,E14 |
| p16 / S15 | S15a | Bound One Channel Before Optimizing Anything | 1.5 | Chain vector MI≥sum marginal MIs≥sum R_i(D_i)≥minimum over feasible splits. Identify the last minimum as a channel-independent number. | E08,E14 |
| p16 / S15 | S15b | Now Minimize over All Vector Channels | 1.5 | Take the infimum on the left to obtain part(b). Explain the order of quantifiers; do not restrict the converse to product channels or existing optimizers. | E08,E14 |
| p17 / S16 | S16 | Product Construction | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E08,E14 |
| p18 / S17 | S17a | Part (c) Requests the Matching Upper Bound | 0.5 | First portion of the exact part(c) statement and inequality; the goal is equality with the allocation minimum. | E08,E14 |
| p18 / S17 | S17b | The Hint Builds Independent Scalar Optimizers | 0.5 | Complete the original product-test-channel hint, including the requested MI and distortion computations. No reverse-water-filling optimization is added. | E08,E14 |
| p19 / S18 | S18 | Work: Build Independent Scalar Channels | 3 | Preserve the full3-minute pause; feasible split first, then check source law, distortion and MI. The channel construction is independent across coordinates; no optimization of the allocation required. | E08,E14 |
| p20 / S19 | S19a | Build Two Independent Backward Gaussian Pairs | 1 | For0<D_i<σ_i² use four mutually independent Gaussian variables Xhat_i,Z_i with the specified variances and X_i=Xhat_i+Z_i. Draw two independent branches. | E08,E14 |
| p20 / S19 | S19b | The Construction Has Exactly the Required Source Law | 1 | Check each source variance and independence of X_1,X_2; pairs(X_i,Xhat_i) are independent. State the corresponding product forward channel. | E08,E14 |
| p20 / S19 | S19c | Its Total Distortion Respects the Chosen Split | 1 | Compute sum E Z_i²=D_1+D_2≤D. This establishes feasibility for any fixed interior split before minimizing. | E08,E14 |
| p21 / S20 | S20a | The Product Joint Law Splits the Log Ratio | 1 | Show joint, source and reconstruction laws factor across coordinates; split the log ratio into its two coordinate terms in the interior Gaussian case. | E08,E14 |
| p21 / S20 | S20b | Taking Expectations Adds the Two Scalar Informations | 1 | Integrate the split ratio to obtain I(vector;reproduction)=R_1(D_1)+R_2(D_2). Deterministic saturation cases use independent-component MI additivity, not nonexistent joint densities. | E08,E14 |
| p22 / S21 | S21a | Saturated Coordinates Use a Constant Reconstruction | 1 | For D_i≥σ_i² choose0, actual distortionσ_i²≤D_i and information0. Contrast with the interior construction using one small case exhibit. | E08,E14 |
| p22 / S21 | S21b | A Zero Budget Is an Infinite-Rate Endpoint | 1 | If a split has D_i=0, its RHS is infinity and the upper bound is trivial; at totalD=0 exact vector recovery gives R(0)=infinity. Actual distortions for other cases need only stay below the allocated budgets. | E08,E14 |
| p23 / S22 | S22a | Every Feasible Split Supplies an Upper Bound | 1 | For each finite-rate split use the constructed channel to show R(D)≤R_1(D_1)+R_2(D_2); infinite-rate splits are trivial. Then minimize over D_i≥0,D_1+D_2≤D. | E08,E14 |
| p23 / S22 | S22b | The Two Bounds Give the Allocation Formula | 1 | Combine with(b) for equality, units bits per source vector, and preserve D=0. Explicitly stop here: finding the optimizing split is not asked. | E08,E14 |
| p24 / S23 | S23 |  | 0.5 | Retain this numbered section divider and its exact Contents relationship; update the footer/page mapping only. No added teaching load. | E08,E14 |

## 6. Packages and permitted files

The target folder is released as one sequential topic job. slides may use its established disjoint package workers inside this folder; no later-folder build is authorized. Workers implement teaching; the integrator handles shared surfaces after merging. Package dependency means consistent notation/diagrams, not permission to edit another package's source.

| Package | Owned main/note pair(s), complete IDs in §5 | Other permitted local file | Dependencies |
|---|---|---|---|
| P1 | lecture05-continuous-quantization, S01–S40 and descendants | checks/check-continuous.py | W4 finite KL/MI/chain recalled; background E20 |
| P2 | lecture06-rate-distortion, S01–S43 and descendants including nested S12a/b splits | checks/check-rd.py | P1 terminology; existing finite WLLN; correct good-source proof |
| P3 | lecture07-gaussian-scalar, S01–S39 and descendants | checks/check-quantizers.py | P1 MaxEnt and P2 information-RD distinction; E10 metric |
| P4 | lecture08-turboquant, S01–S42 and descendants including nested S08a/b splits | checks/check-turboquant.py; existing Figure1 b2 crop files may only be reused, not altered | P3 scalar terminology; E11–E13/E16/E17 primary-source limitations |
| P5 | problems05-mi-bottleneck and problems06-continuous-maxent, all IDs/descendants | checks/check-problems56.py | W4 exact locators E21; P1 density/KL; authentic source questions |
| P6 | problems07-rate-distortion and problems08-gaussian-pair, all IDs/descendants | checks/check-problems78.py; figures/problems07-rd-curves.svg only if an explicitly reported legibility change requires regeneration | P2/P3 definitions/proofs; existing historical corrections |

Local checks may adapt ID/structure/figure assertions to legitimate splits and add needed checks, but must not remove or loosen numerical/hypothesis assertions merely to get a pass. No new numerical dataset is needed. Keep original crop bytes unchanged. Existing generated curve data/parameters unchanged; prefer byte-identical assets. New simple teaching diagrams belong in the owned source or local assets with provenance, not shared reference. No new tech deck.

**Integrator-only shared surfaces:** final title/Contents/dividers/closing anatomy, all page footers/counts, paired-note headers/elapsed pacing, cross-page/ID/source locators, the topic leaf OUTLINE, exact root/course/series pointer/count/status updates. Workers may leave accurate local proposed titles; integrator reconciles the final course map. Permitted OUTLINE paths: `OUTLINE.md`, `courses/infotheory/OUTLINE.md`, `courses/infotheory/lectures/OUTLINE.md`, target `03-lossy-quantization/OUTLINE.md`. Also allow **status-only** completion refresh of `02-mutual-information/OUTLINE.md` and its series row to reflect W4 approval/integration at494dec7; no W4 teaching/content/pointer rewrite.

**Protected:** every other teaching/note file, later-folder OUTLINEs until their own jobs, `lectures/backup/`, canonical `courses/infotheory/notes/`, `exam/`, `overleaf/`, `reference/`, shared/repository scripts, design rules and frozen prior job records. This is not permission to clean up unrelated statuses. If the branch has advanced/diverged from the exact start, report before selecting a new baseline.

## 7. Shared-source repair, records and handoff acceptance

### 7.1 Locator repairs (must)
- Repair P05's outdated W4 source references using E21: parity S27a,p47 (S27b/c for its component claims); DPI statement S31,p54, proof S32a–c,pp55–57; cardinality S35a,p62; existing bottleneck exam solution in S35b note,p63. Do not just update the page while leaving an abolished S35/S27 ID.
- Sweep every changed main/note for “slide/page N”, “previous/next”, IDs in explanatory prose, source/detail references, titles and elapsed time. Resolve against the final map, including P08's scalar Recall and every internal proof locator. Main slides stay self-contained; cross-deck provenance belongs in notes/OUTLINEs.
- Later-folder references to changed L06/L07 ranges are deferred under E21, not edited now. Work-r1 supplies final exact replacement IDs/pages for the information-RD definition (L06S09 retained), Gaussian theorem/endpoints/construction (L07S06, S11 descendants, S12–S15 descendants) and any replaced source group. These feed W9–W10 and W11–W12 plans and the final cumulative audit. Parent E45's W9 L01/L02/W4 repairs remain due.
- Recompute section start/end ranges and named proof pointers from final files. Section Location starts at the actual slide element, not its comment or heading; closing endpoints end at the last slide's closing element. Read what each pointer lands on; outline-lint alone does not verify meaning. Counts agree in every required location.

### 7.2 First record and branch
Create child branch `2026-12-23-infotheory-w05-w08-clarity` from exact494dec7. Copy this completed plan and child job/requests/evidence unchanged to tracked `log/<child-job>/`. In that authorized record also refresh the current parent job/requests/evidence and completed W4 clarity job.md from reviewer working folders. Parent plan-v6/v7 are already recorded and frozen; do not rewrite them or earlier reports. Do not copy reviewer scratch (`baseline/`, JSON maps, renders/API snapshots) into git. Send exact commit pointers for each new commit, with local/pushed status, per C23.

Parent branch/PR86 stays at494dec7 during child work and reviews. No second PR, main/force push, merge or branch deletion. After approval, the closeout must be child-log-only; only after its verification will a separate exact parent fast-forward order be issued. W9–W10 stays held until that integration is verified and its own full plan is released.

### 7.3 Work-r1 acceptance/report
1. All eight main/note pairs implemented, with the complete baseline-ID/page→new-ID/page map and title changes. Record actual counts versus targets and any optional splits/moves. Every one of 248 baseline group budgets, all section totals and the eight90/40 totals reconcile; list each student pause unchanged.
2. Full source/content/proof-preservation pass first, then full rendered visual/readability pass of **every final main page**, including retained pages. Read charts/quotations and math at actual presentation scale and inspect print output; no density/overflow/overlap/bad wraps. Report exactly which artifacts/pages were inspected; automatic screenshots alone are not a reading pass.
3. All 16 scoped HTML lints; scoped outline-lint plus meaningful pointer audit; slide/note IDs/order/headers/counts/pacing consistency; display-width and footer checks. Read all note messages and modified explanations/details for agreement. Probe narrow notes at actual content width after the scrollbar; do not repeat the prior viewport-only blind spot.
4. Rerun all six numerical suites without weakening the checks. Verify key data/units/source boundaries, unchanged crop bytes, generated-figure provenance and payload calculations. No new unsourced facts. Report any theorem/quote/support/existence problem instead of silently “fixing” the source from memory.
5. Baseline preservation diff: only authorized teaching/local check/assets/outlines/record files changed. Other topic teaching, backup/canonical/assessment/reference/shared-script content unchanged. State the actual course inventory, not a target treated as fact.
6. Report deviations separately from plan issues. Moving secondary detail to notes is permitted only with its exact note destination; selected proof step, factual scope or duration changes need a decision. Mark preference/layout choices as such; no forced revision for preferences alone.
7. Push the reviewed head and send only the exact work-r1 pointer. Owner reviews that SHA, not the working tree. As-needed rounds under C27; no quota recovery unless an actual agent usage limit is reported. If one occurs, preserve state and pause/resume after five hours, notifying the owner/Albert.

## 8. Frozen baseline page/title/ID trail

This is a locator map at494dec7, not an instruction to preserve dense layouts or obsolete titles. The output rows above key changes by stable IDs; actual final page numbers are computed after integration.

### Baseline `lecture05-continuous-quantization.html`

| Page | ID | Original title | Original min |
|---:|---|---|---:|
| 1 | S01 | Continuous Informationand Quantization | 0.5 |
| 2 | S02 | Contents | 0.5 |
| 3 | S03 | A Stored Weight Has Finite Precision | 2 |
| 4 | S04 | Resolution and Units | 0.5 |
| 5 | S05 | More Bins Require More Bits | 3 |
| 6 | S06 | Differential Entropy Removes Resolution | 3 |
| 7 | S07 | Negative Entropy Is Not Negative Bits | 2 |
| 8 | S08 | The Quantization Bridge | 3 |
| 9 | S09 | Proof: Convert Cell Masses to Density | 3 |
| 10 | S10 | Scaling Changes Differential Entropy | 2 |
| 11 | S11 | Proof: Include the Jacobian | 3 |
| 12 | S12 | Units and Resolution Change Together | 2 |
| 13 | S13 | Midpoint Error Is a Cell Integral | 3 |
| 14 | S14 | Four Bins Give Error 1/192 | 2 |
| 15 | S15 | Continuous Information | 0.5 |
| 16 | S16 | KL Compares Densities | 2 |
| 17 | S17 | Proof: The Log Inequality Still Works | 2 |
| 18 | S18 | Conditional Entropy Averages Conditional Laws | 2 |
| 19 | S19 | Proof: Split the Joint Log Density | 3 |
| 20 | S20 | MI Measures Dependence, Not Resolution | 2 |
| 21 | S21 | Entropy Differences Recover MI | 2 |
| 22 | S22 | Scaling Cancels in Mutual Information | 3 |
| 23 | S23 | Conditioning Reduces h on Average | 3 |
| 24 | S24 | Noise Creates a Specified Joint Law | 2 |
| 25 | S25 | Proof: Gaussian Noise Gives a Log Ratio | 3 |
| 26 | S26 | Equal Signal and Noise Give Half a Bit | 4 |
| 27 | S27 | Gaussian Maximum Entropy | 0.5 |
| 28 | S28 | Variance Alone Does Not Fix the Law | 2 |
| 29 | S29 | Gaussian Entropy Is Explicit | 4 |
| 30 | S30 | The Gaussian Maximizes h | 2 |
| 31 | S31 | Proof: Compare with the Matched Gaussian | 3 |
| 32 | S32 | Proof: Only the Second Moment Remains | 4 |
| 33 | S33 | Proof: Nonnegative KL Closes the Bound | 3 |
| 34 | S34 | Equal Variance, Different Entropy | 2.5 |
| 35 | S35 | Match the Constraint in log g | 2 |
| 36 | S36 | Quantizer Design Needs More Than Variance | 2 |
| 37 | S37 | Error Variance Bounds Error Entropy | 3 |
| 38 | S38 | A Noise Model Is Not a Stored Code | 2 |
| 39 | S39 | Precision, Dependence and Variance | 1.5 |
| 40 | S40 |  | 0.5 |

### Baseline `lecture06-rate-distortion.html`

| Page | ID | Original title | Original min |
|---:|---|---|---:|
| 1 | S01 | Rate–Distortion andLossy Bit Budgets | 0.5 |
| 2 | S02 | Contents | 0.5 |
| 3 | S03 | A Bit Budget Needs an Error Target | 2 |
| 4 | S04 | Distortion and Test Channels | 0.5 |
| 5 | S05 | Distortion Is Part of the Problem | 2 |
| 6 | S06 | A Code Chooses One Reconstruction | 2 |
| 7 | S07 | Achievability Is an Asymptotic Limit | 3 |
| 8 | S08 | A Test Channel Specifies a Joint Law | 3 |
| 9 | S09 | Information RD Minimizes Retained Information | 2 |
| 10 | S10 | Zero Rate Uses a Constant | 1.5 |
| 11 | S11 | More Distortion Cannot Increase Rate | 2 |
| 12 | S12a | Proof: Mixing Gives Convexity (1 of 2) | 2 |
| 13 | S12b | Proof: Mixing Gives Convexity (2 of 2) | 2 |
| 14 | S13 | Shannon Identifies the Two Rates | 1.5 |
| 15 | S14 | Why Rate Cannot Be Smaller | 0.5 |
| 16 | S15 | Converse Route | 2 |
| 17 | S16 | Proof: The Index Limits Information | 2 |
| 18 | S17 | Proof: Separate the Source Coordinates | 3.5 |
| 19 | S18 | Proof: Insert Each Distortion Budget | 3.5 |
| 20 | S19 | Converse Recap | 1.5 |
| 21 | S20 | A Binary Example | 0.5 |
| 22 | S21 | Distortion Counts Changed Bits | 2 |
| 23 | S22 | Proof: The Error Limits Conditional Entropy | 2 |
| 24 | S23 | A Backward Channel Attains the Bound | 3 |
| 25 | S24 | Quarter Errors Need 0.189 Bits Asymptotically | 2 |
| 26 | S25 | Search Creates Dependence | 3 |
| 27 | S26 | One Candidate Rarely Matches | 2 |
| 28 | S27 | The Codebook Uses the Reproduction Marginal | 2 |
| 29 | S28 | Why Random Codebooks Suffice | 0.5 |
| 30 | S29 | Achievability Route | 2 |
| 31 | S30 | Fix a Law, Then Sample Candidates | 2 |
| 32 | S31 | Information Density Changes the Sampling Law | 2 |
| 33 | S32 | Most Joint Pairs Are Good | 2 |
| 34 | S33 | Most Source Blocks Have Many Conditional Matches | 4 |
| 35 | S34 | Proof: Reweight One Good Pair | 3 |
| 36 | S35 | Proof: Lower-Bound a Candidate Hit | 3.5 |
| 37 | S36 | Proof: Many Independent Trials Cover | 3 |
| 38 | S37 | Proof: Include Bad Source Blocks | 2 |
| 39 | S38 | Proof: Failure Still Costs Distortion | 3 |
| 40 | S39 | One Deterministic Codebook Is Good Enough | 2 |
| 41 | S40 | Achievability Recap | 3 |
| 42 | S41 | The Theorem Does Not Design a Fast Quantizer | 2 |
| 43 | S42 | Bits Buy a Chosen Fidelity | 1.5 |
| 44 | S43 |  | 0.5 |

### Baseline `lecture07-gaussian-scalar.html`

| Page | ID | Original title | Original min |
|---:|---|---|---:|
| 1 | S01 | Gaussian RD andScalar Weight Quantization | 0.5 |
| 2 | S02 | Contents | 0.5 |
| 3 | S03 | How Much Error Does One Bit Buy? | 2 |
| 4 | S04 | Gaussian Benchmark | 0.5 |
| 5 | S05 | Recall: Information RD and MaxEnt | 2 |
| 6 | S06 | Gaussian Information RD: Half a Log Ratio | 2 |
| 7 | S07 | Proof Route: Bound and Match | 2 |
| 8 | S08 | Proof (1): Replace Conditional Entropy by Error | 3 |
| 9 | S09 | Proof (2): Bound the Error Entropy | 3.5 |
| 10 | S10 | Proof (3): Subtract the Two Gaussian Entropies | 2 |
| 11 | S11 | The Endpoints Have Simple Meanings | 2 |
| 12 | S12 | Proof (4): Build the Joint Law Backward | 3.5 |
| 13 | S13 | The Constructed Source and Error Match | 2 |
| 14 | S14 | The Construction Meets the Converse | 2 |
| 15 | S15 | The Forward Kernel Shrinks the Mean | 2 |
| 16 | S16 | A Test Channel Is Not a Finite Codebook | 2 |
| 17 | S17 | Each Ideal Gaussian Bit Quarters Distortion | 3 |
| 18 | S18 | Scalar Quantizer Design | 0.5 |
| 19 | S19 | A Scalar Index Selects a Cell | 3 |
| 20 | S20 | Zero Bits Select the Mean | 2 |
| 21 | S21 | Proof: Each Cell Selects Its Conditional Mean | 4 |
| 22 | S22 | Proof: Each Input Selects Its Nearest Representative | 4 |
| 23 | S23 | Lloyd–Max Alternates Two Exact Updates | 2 |
| 24 | S24 | Distortion Decreases, Not Necessarily to the Optimum | 3 |
| 25 | S25 | One Gaussian Bit Uses a Sign | 3 |
| 26 | S26 | The Best Amplitude Is the Mean Absolute Value | 3 |
| 27 | S27 | Scalar Error Exceeds the Block Benchmark | 2 |
| 28 | S28 | Four Levels Start from a Poor Partition | 3 |
| 29 | S29 | Updating Centroids Lowers Error | 4 |
| 30 | S30 | Updating Midpoints Lowers Error Again | 3 |
| 31 | S31 | A Symmetric Fixed Point Reaches About 0.1175 | 2 |
| 32 | S32 | What Weight Error Predicts | 0.5 |
| 33 | S33 | Payload Bits Exclude Metadata | 2 |
| 34 | S34 | A Wide Range Wastes Central Resolution | 3.5 |
| 35 | S35 | A Linear Layer Weights Error Directions | 3.5 |
| 36 | S36 | Smaller Weight MSE Can Give Larger Output MSE | 3 |
| 37 | S37 | Choose the Metric Before Choosing Bits | 2 |
| 38 | S38 | Benchmark, Quantizer, Output | 2 |
| 39 | S39 |  | 0.5 |

### Baseline `lecture08-turboquant.html`

| Page | ID | Original title | Original min |
|---:|---|---|---:|
| 1 | S01 | TurboQuant andAttention-Cache Quantization | 0.5 |
| 2 | S02 | Contents | 0.5 |
| 3 | S03 | Cached Vectors Must Preserve Attention's Computations | 2 |
| 4 | S04 | Rotation and Reconstruction | 0.5 |
| 5 | S05 | Weight Storage and KV Storage Are Different | 2 |
| 6 | S06 | Two Distortions Ask Different Questions | 2 |
| 7 | S07 | Orthogonal Rotation Preserves Geometry | 2 |
| 8 | S08a | A Random Rotation Makes $\Pi x$ Uniform on the Sphere | 2 |
| 9 | S08b | Every Coordinate Has the Same Density $f_d$ | 2 |
| 10 | S09 | Gaussian-Like Does Not Mean IID Gaussian | 2 |
| 11 | S10 | Design One Scalar Codebook Offline | 2 |
| 12 | S11 | Rotate, Index, Reconstruct, Derotate | 2 |
| 13 | S12 | Proof: Vector MSE Is a Sum of Scalar Costs | 4 |
| 14 | S13 | One-Bit MSE Has a Finite-Dimensional Formula | 3.5 |
| 15 | S14 | The Mean Reconstruction Shrinks | 2 |
| 16 | S15 | The Gaussian Limit Recovers $2/\pi$ | 2 |
| 17 | S16 | The Paper Reports a $4^{-b}$ MSE Rate | 2 |
| 18 | S17 | What the MSE Proof Outline Uses | 2 |
| 19 | S18 | Residual Inner-Product Correction | 0.5 |
| 20 | S19 | Correct the Residual, Not the Whole Vector | 2 |
| 21 | S20 | QJL Stores Signs of Gaussian Projections | 3.5 |
| 22 | S21 | QJL Proof Route | 1.5 |
| 23 | S22 | Proof: Split a Gaussian Row Along $u$ | 4 |
| 24 | S23 | Proof: Rescaling Makes the Mean Exact | 2 |
| 25 | S24 | Proof: Squaring Removes the Sign | 2 |
| 26 | S25 | Proof: Independent Rows Average the Variance | 3.5 |
| 27 | S26 | QJL Recap | 1.5 |
| 28 | S27 | Add a Scaled Residual Sketch | 3.5 |
| 29 | S28 | Proof: Condition on the First Stage | 2.5 |
| 30 | S29 | Proof: Conditional Error Scales with the Residual | 2 |
| 31 | S30 | Proof: Average over the Rotation | 3.5 |
| 32 | S31 | Residual Correction: The Final Bound | 2 |
| 33 | S32 | Payload and Scale Are Separate Costs | 2 |
| 34 | S33 | The Published Histograms Show Different Bias | 2.5 |
| 35 | S34 | Attention and Evidence | 0.5 |
| 36 | S35 | Keys Determine Attention Scores | 2.5 |
| 37 | S36 | Fixed Weights Preserve Unbiased Value Averages | 2 |
| 38 | S37 | Unbiased Scores Do Not Make Softmax Unbiased | 2 |
| 39 | S38 | Cache Payload Grows with Context | 2 |
| 40 | S39 | Reported Average Matches at 3.5 Bits | 3.5 |
| 41 | S40 | Ideal Randomness and Fast Transforms Differ | 2 |
| 42 | S41 | Quantize for the Quantity You Need | 1.5 |
| 43 | S42 |  | 0.5 |

### Baseline `problems05-mi-bottleneck.html`

| Page | ID | Original title | Original min |
|---:|---|---|---:|
| 1 | S01 | MI and Bottlenecks | 0.5 |
| 2 | S02 | Recall: Independence, Chain Rule, DPI | 2 |
| 3 | S03 | Pairwise Is Not Joint | 0.5 |
| 4 | S04 | Do Two Zero MIs Imply Zero Joint MI? | 2 |
| 5 | S05 | Work: Build or Reject the Implication | 6 |
| 6 | S06 | A Parity Construction Is a Counterexample | 2 |
| 7 | S07 | Four Outcomes Specify the Law | 2 |
| 8 | S08 | Each Single Observation Has Zero MI | 3 |
| 9 | S09 | The Pair Determines X | 2 |
| 10 | S10 | The Chain Rule Locates the Missing Bit | 1 |
| 11 | S11 | A Bottleneck Limits Dependence | 0.5 |
| 12 | S12a | Set Up the Narrow Middle | 1 |
| 13 | S12b | Prove the k-State Ceiling | 1 |
| 14 | S13 | Work: Name Every Inequality | 6 |
| 15 | S14 | DPI Stops Information at the Middle | 3 |
| 16 | S15 | Entropy Supplies the Cardinality Ceiling | 2 |
| 17 | S16 | Expansion Can Preserve, Not Exceed, the Ceiling | 3 |
| 18 | S17 | Two Different Failures of Intuition | 2 |
| 19 | S18 |  | 0.5 |

### Baseline `problems06-continuous-maxent.html`

| Page | ID | Original title | Original min |
|---:|---|---|---:|
| 1 | S01 | Differential Entropy andMaximum Entropy | 0.5 |
| 2 | S02 | Recall: This Problem Uses Nats | 1.5 |
| 3 | S03 | Exponential Entropy and Scaling | 0.5 |
| 4 | S04 | Compute the Exponential Entropy | 2 |
| 5 | S05 | Work: Integrate the Log Density | 4 |
| 6 | S06 | The Two Moments Give 1 − ln λ | 3 |
| 7 | S07 | Scale the Variable in Two Ways | 2 |
| 8 | S08 | Work: Verify Both Routes | 3 |
| 9 | S09 | The Scaling Rule Adds ln c | 2 |
| 10 | S10 | The New Rate Is λ/c | 2 |
| 11 | S11 | A Mean Constraint Selects the Exponential | 0.5 |
| 12 | S12 | Prove Maximum Entropy at Fixed Mean | 2 |
| 13 | S13 | Work: Choose the KL Reference | 6 |
| 14 | S14 | Compare Any g with Exp(1/μ) | 2 |
| 15 | S15 | The Cross-Term Uses Only the Mean | 3 |
| 16 | S16 | The Bound Is 1 + ln μ | 2 |
| 17 | S17 | Equality Identifies the Density | 2 |
| 18 | S18 | Scale, Units and Constraint Match | 1.5 |
| 19 | S19 |  | 0.5 |

### Baseline `problems07-rate-distortion.html`

| Page | ID | Original title | Original min |
|---:|---|---|---:|
| 1 | S01 | Distortion Constraints andReproduction Alphabets | 0.5 |
| 2 | S02 | Recall: Optimize over Feasible Channels | 2 |
| 3 | S03 | A Forbidden Reconstruction | 0.5 |
| 4 | S04 | Find RD with One Forbidden Error | 3 |
| 5 | S05 | Work: Parameterize Every Feasible Joint Law | 6 |
| 6 | S06 | Finite Distortion Forces a Zero Cell | 2 |
| 7 | S07 | One Joint Mass Remains Free | 2 |
| 8 | S08 | Mutual Information Is a One-Variable Function | 3 |
| 9 | S09 | The Optimum Uses the Distortion Budget | 3 |
| 10 | S10 | Zero Distortion and Zero Rate Have Different Endpoints | 2 |
| 11 | S11 | Assemble the Piecewise Answer | 1.5 |
| 12 | S12 | Forbidden Errors Cost More Here | 1.5 |
| 13 | S13 | A Larger Reproduction Alphabet | 0.5 |
| 14 | S14a | Keep the Original RD Problem Fixed | 1 |
| 15 | S14b | Add One Reproduction Choice | 1 |
| 16 | S15 | Work: Embed the Old Optimizer | 4 |
| 17 | S16 | The Old Channel Is Still Feasible | 2 |
| 18 | S17 | The Improvement Need Not Be Strict | 2 |
| 19 | S18 | Constraints and Choices Move RD in Opposite Ways | 2 |
| 20 | S19 |  | 0.5 |

### Baseline `problems08-gaussian-pair.html`

| Page | ID | Original title | Original min |
|---:|---|---|---:|
| 1 | S01 | RD of an IndependentGaussian Pair | 0.5 |
| 2 | S02 | Contents | 0.5 |
| 3 | S03 | Set Up the Original Vector Source | 2 |
| 4 | S04a | The Rate Is a Minimum over Vector Channels | 1 |
| 5 | S04b | The Target Is an Allocation Minimum | 1 |
| 6 | S05 | Recall: Scalar Gaussian RD | 2 |
| 7 | S06 | Decoupling | 0.5 |
| 8 | S07 | Prove Part (a) for Any Reproduction Pair | 1 |
| 9 | S08 | Work: Use Independence Exactly Once | 3 |
| 10 | S09 | Proof: Expand the Mutual Information Chain | 3 |
| 11 | S10 | Proof: Drop Irrelevant Outputs | 2 |
| 12 | S11 | Lower Bound | 0.5 |
| 13 | S12 | Prove Part (b) for Every Feasible Channel | 1 |
| 14 | S13 | Work: Name the Induced $D_i$ | 3 |
| 15 | S14 | Each Marginal Pays Its Scalar RD | 2 |
| 16 | S15 | Take the Minimum Only After the Bound | 3 |
| 17 | S16 | Product Construction | 0.5 |
| 18 | S17 | Prove Part (c) by Building a Channel | 1 |
| 19 | S18 | Work: Couple the Two Scalar Optima | 3 |
| 20 | S19 | Independent Backward Channels Are Feasible | 3 |
| 21 | S20 | Their Mutual Informations Add | 2 |
| 22 | S21 | Treat Saturation and the Lossless Endpoint | 2 |
| 23 | S22 | The Two Bounds Meet | 2 |
| 24 | S23 |  | 0.5 |
