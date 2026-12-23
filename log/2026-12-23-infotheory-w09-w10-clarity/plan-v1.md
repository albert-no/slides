# W9–W10 clarity plan v1 — prediction, critics and paired representations

## 1. Summary and exact scope

**Job:** `2026-12-23-infotheory-w09-w10-clarity`, medium, as-needed rounds under Albert C27. **Baseline and branch start:** `15358ea127eab33187975fc9f0b47d0cfd628313`, the verified W5–W8 clarity closeout integrated into parent PR86. This complete work order releases **folder 4 only** under parent plans v6/v7 and C01–C27. The existing argument, source set and depth stay; this is not a new literature survey or theorem unit.

**Audience / mode / duration:** AAI5016 master's students; rigorous theory with stepwise applications. Two 90-minute lectures, two 40-minute historical problem sessions. Prerequisites are finite entropy/KL/MI, conditional cross-entropy, chain rule/data processing, WLLN/AEP and the already-taught information rate–distortion curve. Scheduled 120/60-minute slots retain their buffers, not extra required material.

**Argument:** paired data defines a prediction or dependence-detection task → BA and DV give two trainable population lower bounds with exact gaps → candidate classification yields InfoNCE through an exact two-gap proof → CLIP uses the candidate loss in both directions → prompt-based classification reuses the encoders, without an empirical-MI or calibrated-posterior guarantee. Historical sessions consolidate previous RD and MI/AEP material; do not invent InfoNCE homework.

**Changes:** separate setup, algebra and interpretation; explain input/target/encoder/head and critic roles before loss formulas; explain image–text pairs, learned embeddings, minibatch matching, training versus inference and label prompts before interpreting CLIP. All retained pages receive a readability pass: no undifferentiated four-plus-line black prose, no shrinking and no cosmetic recolouring of a wall. New context is the existing mechanism made explicit, not a Transformer tutorial.

**Protected content:** every selected theorem, assumption and main proof; complete historical question wording and units; all checked examples and corrected qualifications in E01–E17. No measure-theoretic variational calculus, NWJ, estimator complexity theorem, MINE optimizer, new contrastive method, architecture survey, benchmark/accuracy claim, hard-negative correction, batch-size monotonicity theorem or proof of continuous-encoder CLIP. Preserve the finite-positive scope of the CLIP corollary.

Paths use prefix `courses/infotheory/lectures/04-variational-contrastive/`. Each stem in §5 means its main HTML and paired `-note.html`. Four packages: P1 L09, P2 L10, P3 P09, P4 P10. Counts are targets, never caps; DESIGN_SYSTEM wins. §5 gives all proposed child pages and timings; §8 preserves the exact baseline page/title trail.

## 2. Coverage and continuity

| Comment | Baseline anchor / title | Required response | Package |
|---|---|---|---|
| C24, more friendly step-by-step pages | All 123 baseline pages, mapped in §8 | Separate probability experiments, proof steps, application setup and answer interpretation per §5; keep all main proof logic | P1–P4 |
| C25, fuller application background | L09 p3/S03 paired data; p11/S11 predictor; p19/S19 representation; p29/S29 critic | Define observable pair, target pmf, encoder/head and scalar critic; distinguish fitting a predictor, training an encoder and estimating an objective | P1 |
| C25 | L10 p3/S03 matching; p24–29/S24a–S28 dual encoders and two directions | Explain paired-image/text supervision, feature vectors and common embedding space, minibatch positives/alternatives, then row/column softmax losses | P2 |
| C25 | L10 p38–41/S36a–S38 prompts | Explain zero-shot workflow: trained encoders are reused with candidate label text, no new supervised head fitted in this demonstrated inference recipe; prompts are not a calibrated label model | P2 |
| C26, four-plus plain-black lines | Every content page, including historical quotations, retained theorems/recaps | Logical splits and semantic emphasis; preserved qualifiers and original quote sequence; all-page visual check | All + integration |
| C01–C22, narrow/deep theory–application, authentic problems, times and sequential folders | Existing argument and all current proofs/examples/exams | Preserve 90/90/40/40, historical work pauses, existing source set, archive and other folders | All |
| C23, commit/limit updates | Every content/record commit | Exact SHA and local/pushed status to reviewer; actual usage limit triggers five-hour pause, not speculative delays | slides / reviewer |
| C27, more rounds and continuation | Parent plan-v7 | Review until blocking findings close; then child closeout, verified parent integration and next folder's complete plan | Owner / integrator |

**Prerequisite decisions:** Recall finite MI/KL/Gibbs, conditional CE, chain rule/DPI and WLLN/AEP with the statement on the main page; instructor locators belong in notes/OUTLINE, not on-slide deck pointers. Adapt MI-as-KL to the two variational objectives and candidate experiment, proving the selected bounds. Recall information RD and Gaussian endpoints in P09, not their operational coding proofs. Defer general continuous-support extensions to existing qualified notes; no proof upgrade.

**Evidence:** E01–E17 inherit the original verified source register; E16 supersedes earlier overstrong wording and E17 resolves attribution/finite-corollary boundaries. E18–E23 identify this clarity baseline, source-backed background, current prerequisite locators, checks and the precise source-section heading. A plan is not evidence. In particular, do not restore the archived invalid InfoNCE proof, bounded-loss claim or automatic Bayes/MI guarantees.

## 3. Common per-page contract and time budget

These requirements apply to every §5 row and its retained/split descendants.

1. **Must [judgment]:** the proposed title states the listed point; the specified main content/exhibit demonstrates that point. Required assumptions, original answers and essential proof steps stay on the main sequence. Proposed wording/layout is flexible; changes to claims, content, scope or teaching time are plan issues.
2. **Must:** preserve full rigorous proofs across the sequence. Notes expand algebra and retain optional examples/technical qualifications, not replace a missing proof. For any moved detail, edit and inspect its matching note in the same change. No new technical supplement is needed.
3. **Must [judgment]:** one idea/exhibit, meaningful emphasis, normal typography/rhythm. Split dense proof lines and question blocks, not clone a full dense slide with one word highlighted. Table rows each count toward the five-element body capacity; equation + table + highlight is not three small objects. No all-bold paragraphs, shrunken type/labels or decorative cards hiding prose density.
4. **Prefer:** definition/theorem card; equation-led proof; labelled object-flow; full-space source figure or checked plot; question then separate work frame. **slides decides** components, layouts and further splits under DESIGN_SYSTEM. Counts are targets, not quotas.
5. **Must:** figures have readable labels, correct units/axes/encodings and source. Reuse actual Radford Figure 1 crops for its mechanism, rather than replacing that canonical figure with an imitation. Supplemental object-level diagrams explain our notation; they do not replace the source figure or invent performance. Cropping/provenance belongs in citation/notes. Synthetic items and numbers remain explicitly illustrative.
6. **Must:** each final main ID has one ordered note article with matching title, message → explanation → details/sources, individual minutes and elapsed time. New pages need distinct teaching explanations, not duplicate old articles. Main/title/alt/key/message/details agree on every qualifier. Long notes may scroll vertically but not horizontally; split long displays without shrinking.
7. **Must:** all **123 baseline ID-group budgets** in §5 remain unchanged; child minutes sum exactly to each baseline group's budget. Section totals and real student work are fixed. Context unfolds the existing application minutes by removing repeated narration. If that is not teachable, report the precise tradeoff; do not rush or consume scheduled buffer silently.
8. **Must:** inherited IDs remain stable. Split S07 → S07a/b; split already-lettered S24a → S24a1/a2. Never renumber descendants or reuse an ID. No new ID-only pass. Report actual baseline-ID → descendant-ID → page map and any additional split.
9. **Must:** historical quotations remain verbatim across the ordered split sequence, with source/date/part/unit labels. Instructor hypotheses are visibly ours, not silently inserted into exam text. Preserve the part (a) parenthetical and discuss its meaning separately. Do not reveal an answer before its work pause.
10. **Acceptance per row:** point, evidence and exhibit agree; the reasoning is teachable without consulting notes; qualifiers and explicit answers survive; normal-scale render has no overflow, collision, bad wraps or undifferentiated four-plus-line prose; note is complete and narrow-width legible; IDs/timing/source locators are correct. A lint pass alone is not acceptance.

**Work pauses, uninterrupted:** P09 S06 = 4 min, S11 = 4 min, S17 = 5 min; P10 S05 = 5 min, S12 = 5 min. No split or inserted exposition may consume these minutes.

**Section totals, fixed:**
- L09 opening 3; Joint and Product 14; Conditional Prediction 27; Variational Critics 43.5; closing 2.5 = 90.
- L10 opening 3.5; Candidate Classification 49; Paired Representation Learning 28; Zero-Shot Scoring 7; closing 2.5 = 90.
- P09 opening 2.5; Additive Shift 11; Multiplicative Scale 12; Gaussian Application 13; closing 1.5 = 40.
- P10 opening 2.5; Cumulative Coins 16.5; Information-Density Limit 19; closing 2 = 40. Two sections: retain no Contents page.

## 4. Mathematical and application guardrails (must)

- L09/L10: ln/nats, bits = nats/ln 2. P09/P10: log₂/bits. Finite positive main-law scope is explicit; P10 allows zero joint masses and works only on the sampled support. Do not substitute an undefined 0/0 ratio.
- BA: q is a normalized conditional pmf, positive on joint support. The gap is E_X KL(p(·|X)‖q(·|X)); equality conditional p_X-a.s. Population loss reduction raises the bound; arbitrary empirical training steps do not guarantee that or raise true MI when the encoder changes.
- DV: normalize G_T = Q exp(T)/Z_T, then expand KL(P‖G_T), rearrange and show T*=ln(P/Q)+c attains the finite-positive supremum. Shift cancellation is not scale invariance. A neural critic is a real score, not q(y|x). Population DV and joint/product classifier CE are different objectives.
- Product sampling: fixed distinct indices chosen independently of observed values give the product law. Reused pairs need not be independent. Uniform permutation with fixed points gives (1/n)P+(1−1/n)Q, **generally** not Q, equal when P=Q. Sample DV may exceed MI even for fixed T; held-out evaluation is not a confidence certificate.
- InfoNCE: K includes the positive; J uniform and independent of X; candidates mutually independent conditional on X,J, with one conditional-positive and K−1 marginal draws. π is over positions, not p(y|x). Loss is nonnegative but unbounded above; ln K bounds the lower-bound value, not the loss.
- Exact proof: P is on (J,Z), M is its Z-marginal, Q₀ is the all-product reference on Z. Label expectations. E_Q₀ rbar=1, not E_P r_J=1. Preserve I−(ln K−L)=KL(M‖Q₀)+E_M KL(π‖q_f). A fitted optimal critic removes only the second term. No invalid Jensen or unproved monotonicity/asymptotic argument.
- CLIP: fixed pointwise maps, IID paired sampling, τ>0; the displayed corollary is proved only for finite U,V with p_UV>0. Population expected row/column losses inherit InfoNCE; linearity does not require independent rows. I(U;V)≤I(X;Y) uses already-taught DPI. Real continuous encoders are outside this supplied finite proof; one observed batch is not a certified MI value.
- Explain learned encoder/projection/normalization before scores. Require nonzero projected vectors for the displayed normalization (existing formula's domain), or state the implementation's convention without asserting a new theorem. This is a mathematical definition qualification, not an architecture addition. Scores are N² despite N calls to each encoder. Shared-parameter updates need not realize independent free-score gradient changes. Temperature illustration holds cosines fixed, not trained accuracy.
- Prompts: this zero-shot recipe reuses trained encoders to score label text without fitting a new supervised classifier on that target task. It does not mean the model was never trained or the labels are unknown. The correct label ratio with uniform priors is a **sufficient**, not necessary, MAP route; arbitrary prompt softmax is not automatically calibrated.
- P09: same source/objective, transformed feasible sets, inf empty=∞; b=0 uses d*≡0, not division by zero or 0·∞. Gaussian σ²>0 gives ∞ at D≤3, interior logarithm only for 3<D<3+5σ², zero thereafter. The information RD curve is not itself a finite-code construction.
- P10: fresh increments imply conditional independence given X₂, not unconditional independence of running sums. n≥2 is ours. Finite alphabets make sampled information density integrable; the LLN/AEP limit is in probability. Three AEP terms need no mutual independence. Information density can be negative although its expectation is nonnegative.

## 5. Complete slide-level specifications

Each output below inherits §3's **must** main/note/acceptance contract. Titles and layout choice are **prefer [judgment]**. Structural pages retain their title/Contents/divider/closer role and budget, with updated counts; content rows name the required exhibit and its reading. Evidence IDs refer to `evidence.md`. Exact old title/page/ID trail is in §8. No source claim is supported by a plan alone.

### P1 — `lecture09-variational-mi`: 36 → 65 target pages

| Baseline ID / page / group min | Target ID / page | Proposed title / point | Min | Required main content and exhibit | Evidence |
|---|---|---|---:|---|---|
| S01 / p1 / 0.5 | S01 / p1 | Variational Mutual Information | 0.5 | Retain structural role; update section wording/counts consistently. Contents keeps ln/nats and bits conversion; title states the paired-data-to-objective argument. | E01,E18 |
| S02 / p2 / 1 | S02 / p2 | Contents | 1 | Retain structural role; update section wording/counts consistently. Contents keeps ln/nats and bits conversion; title states the paired-data-to-objective argument. | E01,E18 |
| S03 / p3 / 1.5 | S03a / p3 | Paired Observations Define a Learning Task | 0.75 | Paired-data diagram: an observed input X and its associated target Y; distinguish the unknown law from the available samples. | E01,E03,E05,E19 |
| S03 / p3 / 1.5 | S03b / p4 | Prediction and Pair Detection Ask Different Questions | 0.75 | Same data, two labelled routes: predict Y from X or distinguish a joint pair from a product pair. Both lead to population lower bounds, not an MI value supplied with the data. | E01,E03,E05,E19 |
| S04 / p4 / 0.5 | S04 / p5 | Joint and Product | 0.5 | Retain structural role; update section wording/counts consistently. Contents keeps ln/nats and bits conversion; title states the paired-data-to-objective argument. | E01,E18 |
| S05 / p5 / 2 | S05a / p6 | MI Compares the Joint and Product Laws | 1 | Recall MI=KL(p_XY‖p_Xp_Y) with the two laws labelled; finite positive main-proof setting and nats. | E01,E04,E20 |
| S05 / p5 / 2 | S05b / p7 | The Log-Ratio Must Be Averaged Under the Joint | 1 | Expand MI as E_P ln r and recall KL≥0/equality iff laws agree. Equation-led recall, not a new proof. | E01,E04,E20 |
| S06 / p6 / 3 | S06a / p8 | Different Examples Supply a Product Pair | 1.5 | IID-pair diagram; select fixed i≠j independently of observed values; show X_i and Y_j come from independent examples. | E05,E16 |
| S06 / p6 / 3 | S06b / p9 | Product Marginals Do Not Make All Reused Pairs Independent | 1.5 | Off-diagonal matrix: every selected cell has product law, but two reused cells need not be independent. Keep this qualification, not a universal dependence claim. | E05,E16 |
| S07 / p7 / 2.5 | S07a / p10 | A Ratio Compares One Pair Under Two Laws | 1.25 | Definition r=P/Q and a labelled local comparison: r>1 means more likely under the joint. | E05 |
| S07 / p7 / 2.5 | S07b / p11 | MI Is the Joint Average of Log-Ratios | 1.25 | Equation E_P ln r; differentiate local score from population average. Preserve the law label, not classification accuracy. | E05 |
| S08 / p8 / 4 | S08a / p12 | A Balanced Classifier Sees Joint or Product Draws | 2 | Experiment diagram: fair C, Z from P if1 or Q if0; classifier sees Z, not its origin label. | E05 |
| S08 / p8 / 4 | S08b / p13 | Bayes Turns Class Odds Into the Density Ratio | 2 | Derive posterior r/(1+r) then log-odds ln r, with equal-prior qualifier. Unequal-prior additive correction stays in note. | E05 |
| S09 / p9 / 2 | S09 / p14 | Class Odds Still Need a Joint Average | 2 | Retain the ideal-classifier→log-ratio→joint-average flow. Restricted classifiers approximate a ratio; classification accuracy is not MI. | E05 |
| S10 / p10 / 0.5 | S10 / p15 | Conditional Prediction | 0.5 | Retain structural role; update section wording/counts consistently. Contents keeps ln/nats and bits conversion; title states the paired-data-to-objective argument. | E01,E18 |
| S11 / p11 / 2 | S11a / p16 | A Predictor Outputs Probabilities for Target Values | 1 | Input→predictor→candidate-target distribution diagram; define what the observed Y supplies as a training target. | E03,E19 |
| S11 / p11 / 2 | S11b / p17 | A Conditional Predictor Must Sum to One | 1 | Show q(·\|x) on finite Y and Σ_y q=1, contrasting a pmf with an arbitrary real score. No extra architecture or dataset. | E03,E19 |
| S12 / p12 / 3 | S12 / p18 | A Normalized Predictor Gives the BA Lower Bound | 3 | Qualified theorem card: finite alphabets, normalized q positive on joint support; BA=H(Y)+E_P ln q≤I. Spell out Barber–Agakov and cite Poole; exact gap follows. | E03,E17 |
| S13 / p13 / 5 | S13a / p19 | Proof: Write MI Using the True Conditional | 1.5 | I=H(Y)+E_P ln p(Y\|X), from conditional entropy. | E03 |
| S13 / p13 / 5 | S13b / p20 | Proof: Insert the Predictor Without Changing the Value | 2 | Pointwise p=q·(p/q); take the joint expectation with support/finite qualification. | E03 |
| S13 / p13 / 5 | S13c / p21 | Proof: Separate the Bound From Its Remainder | 1.5 | Split the logarithm into H(Y)+E_P ln q and E_P ln(p/q); name the two pieces, not yet the sign. | E03 |
| S14 / p14 / 3.5 | S14a / p22 | Proof: Condition the Remainder on X | 2 | Expand the joint expectation as Σ_x p_X(x)Σ_y p(y\|x)ln[p/q]; identify an expected conditional KL. | E03 |
| S14 / p14 / 3.5 | S14b / p23 | Proof: Gibbs Gives the Bound and Equality | 1.5 | Nonnegative expected KL; equality iff conditional pmfs agree for p_X-positive x. Brief recap of insertion→conditional KL→bound; no proof moved to notes. The BA argument has three logical moves (insert predictor, condition the remainder, apply Gibbs) spread over readable algebra frames; no redundant separate route page is required. | E03 |
| S15 / p15 / 2.5 | S15a / p24 | Population Log-Loss Is the Trainable Term | 1.25 | BA=H(Y)−population loss; show H(Y) fixed when data law is fixed. | E03,E16 |
| S15 / p15 / 2.5 | S15b / p25 | Fitting the Predictor Moves the Bound, Not the Data MI | 1.25 | Max BA⇔min population loss; training sample mean is an estimate, not the expectation. One labelled bound/target sketch. | E03,E16 |
| S16 / p16 / 2 | S16a / p26 | A Noisy Bit Generates the Joint Table | 1 | X fair, N independent Bernoulli(1/4), Y=X xor N; derive/read the 3/8,1/8 joint table. | E09 |
| S16 / p16 / 2 | S16b / p27 | The Binary Pair Has Known MI | 1 | Fair marginals and H(Y\|X)=h_b(1/4), so I=ln2−h_b(1/4)=0.130812 nats. Ratio values 1.5/.5 can be annotated or explained in note, not a second dense exhibit. | E09 |
| S17 / p17 / 3 | S17a / p28 | One Agreement Probability Defines the Predictor | 1 | q_a predicts agreement with probability a; derive BA(a)=ln2+.75ln a+.25ln(1−a). | E09 |
| S17 / p17 / 3 | S17b / p29 | Matching the Conditional Closes the Prediction Gap | 2 | Existing checked BA curve with axes/key and true-I baseline; .5/.6/.75 yield0/.080955/.130812. Explain the peak at .75, not monotone improvement as a increases. | E09 |
| S18 / p18 / 2.5 | S18a / p30 | Training Can Ignore the Fixed Target Entropy | 1.25 | Objective diagram: for fitting q, H(Y) is constant and can be omitted. | E03 |
| S18 / p18 / 2.5 | S18b / p31 | Reporting a Bound Still Requires the Target Entropy | 1.25 | Reporting equation includes H(Y) and the conditional-KL gap; unknown entropy/restricted q prevent generic exact MI measurement. | E03 |
| S19 / p19 / 3 | S19a / p32 | An Encoder Produces Features for a Prediction Head | 1 | X→R_phi→q_theta→target Y; define feature representation and probability head before the objective. Synthetic task context only. | E03,E16,E19 |
| S19 / p19 / 3 | S19b / p33 | The Same Prediction Bound Applies to the Features | 1 | Qualified BA inequality for I(R_phi;Y), fixed target law and normalized head; illustrate which parameters affect representation versus prediction. | E03,E16,E19 |
| S19 / p19 / 3 | S19c / p34 | A Higher Bound Need Not Mean More Representation MI | 1 | Fixed encoder versus changing encoder distinction; population versus empirical loss; a gap sketch, no accuracy/generalization promise. | E03,E16,E19 |
| S20 / p20 / 0.5 | S20 / p35 | Variational Critics | 0.5 | Retain structural role; update section wording/counts consistently. Contents keeps ln/nats and bits conversion; title states the paired-data-to-objective argument. | E01,E18 |
| S21 / p21 / 3 | S21a / p36 | A Critic Reweights a Reference Distribution | 1.5 | Existing four-outcome example: Q uniform, exp(T) upweights agreement; show Q→Q exp(T), total2, not yet a probability law. | E04,E09 |
| S21 / p21 / 3 | S21b / p37 | The Normalizer Turns Weights Into a Distribution | 1.5 | Divide by Z_T=E_Q exp(T) to get G_T and total1; keep the source example's numbers. | E04,E09 |
| S22 / p22 / 3 | S22a / p38 | A Real Critic Gives the DV Bound | 2 | Theorem card, finite positive P,Q and real T: KL≥E_P T−ln E_Q exp(T), with supremum equality. Spell out Donsker–Varadhan; population expectation is essential. | E04,E17 |
| S22 / p22 / 3 | S22b / p39 | Proof Route: Normalize, Expand, Rearrange, Attain | 1 | Preview the four logical steps and the target DV inequality/supremum equality. Distinguish constructing a valid tilted law from choosing an attaining critic; proof details follow. | E04 |
| S23 / p23 / 3.5 | S23a / p40 | Proof: The Normalizer Is Finite and Positive | 1.5 | Z_T finite sum of positive terms; all assumptions beside the displayed expression. | E04 |
| S23 / p23 / 3.5 | S23b / p41 | Proof: The Tilt Is a Positive PMF | 2 | G_T=Q exp(T)/Z_T, sum_z G_T=1, so Gibbs applies. Summation proof stays main. | E04 |
| S24 / p24 / 5 | S24a / p42 | Proof: Expand the Pointwise Tilted Log-Ratio | 2 | ln(P/G_T)=ln(P/Q)−T+ln Z_T, with definitions recalled locally. | E04 |
| S24 / p24 / 5 | S24b / p43 | Proof: Average the Identity Under P | 3 | Expand KL(P‖G_T)=KL(P‖Q)−E_P T+ln Z_T; normalization of P justifies the last constant. | E04 |
| S25 / p25 / 3 | S25a / p44 | Proof: Nonnegative Tilted KL Gives the Inequality | 1 | Rearrange exact identity; equality iff G_T=P. | E04 |
| S25 / p25 / 3 | S25b / p45 | Proof: The Log-Ratio Critic Attains the Bound | 1 | T*=ln(P/Q)+c yields Z=e^c and G=P; finite-positive setting makes attainment valid. | E04 |
| S25 / p25 / 3 | S25c / p46 | Proof Recap: Normalize, Expand, Rearrange, Attain | 1 | One unified, labelled algebraic recap: normalize G_T, expand KL(P‖G_T)=KL(P‖Q)−J(T), infer J(T)≤KL(P‖Q), choose T* giving gap0. This is the proof chain, not a repeated bulleted route. Constant-shift versus rescaling detail may remain in note except the stated distinction. | E04 |
| S26 / p26 / 2 | S26 / p47 | Choosing Joint and Product Laws Gives an MI Bound | 2 | One substitution diagram P=p_XY,Q=p_Xp_Y in DV; label observed/product expectations and optimal ln r+c. | E04 |
| S27 / p27 / 3.5 | S27a / p48 | Joint and Product Pairs Agree at Different Rates | 1.5 | Binary law recalled; critic t·1{X=Y}; probabilities3/4 under joint,1/2 under product. Two labelled expectation inputs. | E09 |
| S27 / p27 / 3.5 | S27b / p49 | Those Agreement Rates Determine the DV Objective | 2 | Compute E_P T=3t/4, E_Q exp(T)=(e^t+1)/2, then J(t); split displays if needed without dropping law labels. | E09 |
| S28 / p28 / 3.5 | S28a / p50 | The Optimal Critic Scale Reaches the Known MI | 2 | Existing checked J(t) curve, true-I baseline, values0/ln3/ln9 and nats key. | E09 |
| S28 / p28 / 3.5 | S28b / p51 | A Larger Score Scale Can Worsen the Bound | 1.5 | At ln3 the tilt matches P; doubling to ln9 gives .0384805 rather than .130812. Use the same example, not a new benchmark or claim that all scaling hurts. | E09 |
| S29 / p29 / 3 | S29a / p52 | A Neural Critic Scores Pairs, Not Target Probabilities | 1.5 | Explain a scalar real network output for one (x,y), shared parameters on observed and product streams; no conditional normalization. | E04,E05,E06,E19 |
| S29 / p29 / 3 | S29b / p53 | Two Sample Streams Approximate Different Expectations | 1.5 | Diagram sends joint scores to mean T and product scores to mean exp(T), then log; retain population DV objective, not classifier CE. | E04,E05,E06,E19 |
| S30 / p30 / 3 | S30a / p54 | An Empirical DV Objective Replaces Two Expectations | 1.5 | Show labelled population→sample replacement with independent draws and a fixed critic. | E06 |
| S30 / p30 / 3 | S30b / p55 | A Log of a Sample Mean Is Not the Exact Log-Normalizer | 1.5 | Concavity/Jensen interpretation of fixed-T sampling bias; realized estimate need not be below MI. Do not extend this calculation to arbitrary data-dependent fitting. | E06 |
| S31 / p31 / 3.5 | S31a / p56 | Independent Bits Have MI Zero | 1.5 | Counterexample setup P=Q, fixed T=ln3·1{y=1}; population DV=ln3/2−ln2≤0. | E06 |
| S31 / p31 / 3.5 | S31b / p57 | One Valid Sample Gives a Positive Empirical Score | 2 | One joint y=1 and independent product y=0 produces Jhat=ln3>0 with probability1/4. Explicit calculation, no training involved. | E06 |
| S32 / p32 / 2.5 | S32a / p58 | A Random Shuffle Can Leave the Partner in Place | 1.25 | IID pairs, uniform permutation independent of values, fixed points allowed; two-case diagram with probability1/n. | E05,E16 |
| S32 / p32 / 2.5 | S32b / p59 | The Shuffled Pair Law Is a Mixture | 1.25 | Derive (1/n)P+(1−1/n)Q, generally not Q; distinct-index or independent-batch remedy and reused-pair qualification. Avoid a prose wall. | E05,E16 |
| S33 / p33 / 2.5 | S33a / p60 | With Fixed Features, Fitting Can Close a Gap | 1.25 | Fixed-target/bound sketch; explain fixed R and changing q or T. | E03,E06,E16 |
| S33 / p33 / 2.5 | S33b / p61 | Training the Encoder Also Moves the MI Target | 1.25 | Moving-target sketch; objective growth alone is not true-MI or downstream gain, held-out values not certificates. | E03,E06,E16 |
| S34 / p34 / 2 | S34a / p62 | Prediction Uses a Normalized Conditional Model | 1 | Compact one-route map: q, observed pairs, H(Y) for reporting, expected conditional-KL gap. | E03,E04 |
| S34 / p34 / 2 | S34b / p63 | Dependence Detection Uses a Real Pair Score | 1 | Matching one-route map: T, joint/product streams and tilted-KL gap. Together contrast model roles, not a dense comparison table. | E03,E04 |
| S35 / p35 / 2 | S35 / p64 | Tractable Objectives Have Approximation and Sampling Gaps | 2 | Retain final synthesis with BA/DV exact-gap identities and distinct sample-estimate layer. Do not use an inequality arrow for arbitrary empirical substitution. | E03,E04,E06 |
| S36 / p36 / 0.5 | S36 / p65 |  | 0.5 | Retain structural role; update section wording/counts consistently. Contents keeps ln/nats and bits conversion; title states the paired-data-to-objective argument. | E01,E18 |

Group check: 36 baseline groups preserved, total 90 min. Main/note target pairing: 65 IDs.


### P2 — `lecture10-infonce-clip`: 43 → 74 target pages

| Baseline ID / page / group min | Target ID / page | Proposed title / point | Min | Required main content and exhibit | Evidence |
|---|---|---|---:|---|---|
| S01 / p1 / 0.5 | S01 / p1 | InfoNCE and CLIP | 0.5 | Retain structural role and update section wording/counts; Contents keeps ln/nats and conversion. No new section. | E01,E18 |
| S02 / p2 / 1 | S02 / p2 | Contents | 1 | Retain structural role and update section wording/counts; Contents keeps ln/nats and conversion. No new section. | E01,E18 |
| S03 / p3 / 2 | S03a / p3 | A Paired Caption Supplies the Training Target | 1 | Image/caption illustration, explicitly synthetic; the associated caption is a target, not a model-generated answer. Explain learning a compatibility score. | E07,E10,E19 |
| S03 / p3 / 2 | S03b / p4 | Candidate Matching Selects Among Supplied Texts | 1 | One image and a list of candidate captions; define positive versus alternatives and distinguish matching from generating a caption. | E07,E10,E19 |
| S04 / p4 / 0.5 | S04 / p5 | Candidate Classification | 0.5 | Retain structural role and update section wording/counts; Contents keeps ln/nats and conversion. No new section. | E01,E18 |
| S05 / p5 / 2 | S05a / p6 | The Ratio Corrects for How Common a Candidate Is | 1 | Recall r=p(y\|x)/p_Y(y), finite positive law; two labelled factors. | E01,E07 |
| S05 / p5 / 2 | S05b / p7 | MI Averages the Log-Ratio on Positive Pairs | 1 | Recall E_P ln r=I in nats; p(y\|x) alone is not the ratio. Nonuniform counterexample stays note. | E01,E07 |
| S06 / p6 / 3.5 | S06a / p8 | Choose an Anchor and a Uniform Positive Slot | 1.5 | Sampling diagram: X~p_X, J uniform independent of X, K≥2 total slots. | E07,E16 |
| S06 / p6 / 3.5 | S06b / p9 | Fill One Slot Conditionally and the Others Marginally | 2 | Given X,J, mutually independent draws: Y_J~p(·\|X), others IID p_Y. All assumptions explicit; negatives do not depend on X given this sampling rule. | E07,E16 |
| S07 / p7 / 2.5 | S07a / p10 | Softmax Predicts the Positive Position | 1.25 | Define Z and q_f(j\|Z) across K positions; real f, denominator includes all candidates. | E07 |
| S07 / p7 / 2.5 | S07b / p11 | InfoNCE Is Expected Log-Loss for That Position | 1.25 | Define L_K=E[−ln q_f(J\|Z)]; population expectation and position-versus-target distinction. Introduce InfoNCE as the named contrastive loss, not a new normalized p(y\|x). | E07 |
| S08 / p8 / 2.5 | S08a / p12 | Equal Scores Give Loss ln K | 1.25 | Equal-score example gives uniform positions and loss ln K; no upper-bound statement. | E09 |
| S08 / p8 / 2.5 | S08b / p13 | Confidently Wrong Scores Can Have Arbitrarily Large Loss | 1.25 | K2 positive−4/alternative0 gives ln(1+e^4)=4.018>ln2; general wrong-score limit explains unboundedness. Keep the population unbounded example in notes. | E09 |
| S09 / p9 / 3.5 | S09a / p14 | Bayes Starts With the Candidate Experiment | 1.75 | Write P(J=j,Z=z)=p_X p(y_j\|x)∏_{l≠j}p_Y/K; factor common Q₀(z) times r_j. | E07,E08 |
| S09 / p9 / 3.5 | S09b / p15 | Normalizing Across Slots Gives the Ratio Posterior | 1.75 | Cancel common factor, sum all K hypotheses, derive π_j=r_j/Σ_l r_l. Position posterior, not conditional p(y_j\|x). | E07,E08 |
| S10 / p10 / 2.5 | S10a / p16 | Conditional Cross-Entropy Is Minimized at the True Index Posterior | 1.25 | Recall CE=H+KL pointwise in Z, giving L_K≥H(J\|Z) and equality iff q_f=π. | E07 |
| S10 / p10 / 2.5 | S10b / p17 | A Log-Ratio Score Realizes That Posterior | 1.25 | Substitute f*=ln r+c(x); show anchor shift cancels in softmax. One optimal family, not a claim that every learned critic reaches it. | E07 |
| S11 / p11 / 2.5 | S11a / p18 | Repeated Candidate Values Leave Their Positions Ambiguous | 1.25 | Recall binary noisy-pair law; if two candidate values equal, their ratios equal and π₁=1/2 even if conditional label probability is3/4. | E09 |
| S11 / p11 / 2.5 | S11b / p19 | Different Candidates Change the Index Posterior | 1.25 | Candidates with ratios1.5/.5 yield π₁=3/4; compare the candidate sets, not two different source laws. | E09 |
| S12 / p12 / 2.5 | S12a / p20 | The Bound Requires a Specific Candidate Experiment | 1 | Compact theorem-hypothesis diagram: finite p_XY>0, K≥2, X,J independence, conditional independent positive/marginal draws. | E07,E08 |
| S12 / p12 / 2.5 | S12b / p21 | The Population Loss Gives the InfoNCE Lower Bound | 1.5 | State ln K−L_K(f)≤I for every real f under the explicitly recalled sampling setup; nats, K includes positive. Cite CPC/Poole. Both theorem pages form one statement, not an unqualified formula page. | E07,E08 |
| S13 / p13 / 1.5 | S13 / p22 | Proof Route: Separate Batch and Critic Gaps | 1.5 | Readable four-step map: construct M/Q₀; split positive ratio; identify entropy/batch KL; add critic CE gap. P is on J,Z; M on Z. | E08 |
| S14 / p14 / 3 | S14a / p23 | Proof: The Reference Batch Makes Every Slot Independent | 1.5 | Define Q₀=p_X∏p_Y as a reference on Z; diagram clearly differs from actual candidate experiment. | E08 |
| S14 / p14 / 3 | S14b / p24 | Proof: The Actual Joint Law Reweights One Slot | 1.5 | P(J=j,Z=z)=Q₀(z)r_j/K, with uniform slot and one conditional candidate. Distinguish spaces and law labels. | E08 |
| S15 / p15 / 2.5 | S15a / p25 | Proof: Marginalizing the Slot Produces the Batch Law | 1.25 | Define rbar=Σr_j/K, sum P over J to obtain M=Q₀ rbar. | E08 |
| S15 / p15 / 2.5 | S15b / p26 | Proof: The Batch Ratio Has Unit Mean Under Q₀ | 1.25 | Sum Q₀ rbar=ΣM=1; state that this is not a unit-mean claim under the actual positive law. Binary counterexample may remain note. | E08 |
| S16 / p16 / 4 | S16a / p27 | Proof: Factor the Positive Ratio Into Two Pieces | 2 | π_J=r_J/(K rbar), so r_J=Kπ_J rbar and ln r_J=ln(Kπ_J)+ln rbar, pointwise. | E08 |
| S16 / p16 / 4 | S16b / p28 | Proof: The Positive Pair Still Has the Original Joint Law | 2 | Show (X,Y_J)~p_XY under actual P, hence E_P ln r_J=I; display the expectation split with correct labels. | E08 |
| S17 / p17 / 3 | S17a / p29 | Proof: The Index Term Is ln K Minus Conditional Entropy | 1.5 | E_P ln(Kπ_J)=ln K+E_P ln P(J\|Z)=ln K−H(J\|Z). | E08 |
| S17 / p17 / 3 | S17b / p30 | Proof: Uniform J Identifies the Index Information | 1.5 | H(J)=ln K gives I(J;Z); all entropies use actual P, not Q₀. Interpretation: how much the candidates reveal about the slot. | E08 |
| S18 / p18 / 3.5 | S18a / p31 | Proof: Average the Batch Term Under Its Marginal | 1.75 | E_P ln rbar(Z)=Σ_z M(z)ln rbar(z), since the function only depends on Z. | E08 |
| S18 / p18 / 3.5 | S18b / p32 | Proof: The Batch Term Is a Nonnegative KL | 1.75 | Substitute rbar=M/Q₀, identify KL(M‖Q₀), and conclude I=ln K−H(J\|Z)+KL(M‖Q₀). No Jensen step. | E08 |
| S19 / p19 / 3.5 | S19a / p33 | Proof: Condition the Critic Loss on the Candidate Set | 1.75 | L_K=E_M Σ_j π_j[−ln q_f(j\|Z)]; identify the conditional CE. | E08 |
| S19 / p19 / 3.5 | S19b / p34 | Proof: Critic Mismatch Adds an Expected KL | 1.75 | Apply CE=H+KL inside each Z and average: L_K=H(J\|Z)+E_M KL(π‖q_f). Optimal f removes only this term. | E08 |
| S20 / p20 / 2 | S20a / p35 | Proof Recap: Combine the Two Exact Decompositions | 1 | Short aligned chain: positive-ratio split→index entropy plus batch KL→substitute CE decomposition. Keep all law labels and no oversized single line. | E08 |
| S20 / p20 / 2 | S20b / p36 | Both Gaps Are Nonnegative, So the Bound Follows | 1 | Final exact identity and conclusion; batch gap independent of f, critic gap can vanish. A labelled two-gap exhibit completes the proof. | E08 |
| S21 / p21 / 2 | S21a / p37 | Two Candidates Give a Computable Optimal Loss | 1 | Binary source K2, repeated candidates probability1/2 and distinct-case entropy; L*=.5ln2+.5h_b(.25)=.627741. Explanation/derivation, not unexplained numbers. | E09 |
| S21 / p21 / 2 | S21b / p38 | An Optimal Critic Still Leaves a Batch Gap | 1 | Existing checked decomposition chart: .065406 bound + .065406 batch gap = .130812 nats, critic gap0. No large-K claim. | E09 |
| S22 / p22 / 2 | S22a / p39 | Nonnegative Loss Caps the Bound at ln K | 1 | Derive ln K−L≤ln K and necessary K≥e^I for reaching I; do not cap loss. | E11 |
| S22 / p22 / 2 | S22b / p40 | The Candidate Ceiling Can Sit Below the MI | 1 | Existing ceiling plot with axes and hypothetical I=3; threshold e³≈20.1, necessary not sufficient. Larger K is not a downstream accuracy guarantee. | E11 |
| S23 / p23 / 0.5 | S23 / p41 | Paired Representation Learning | 0.5 | Retain structural role and update section wording/counts; Contents keeps ln/nats and conversion. No new section. | E01,E18 |
| S24a / p24 / 1 | S24a1 / p42 | CLIP Uses Image–Text Pairs as Supervision | 0.5 | Define Contrastive Language–Image Pre-training; Figure1 context: observed image/text pairs, matching rather than generation. A concise contextual frame using the existing source, not benchmark history. | E10,E14,E19 |
| S24a / p24 / 1 | S24a2 / p43 | The Text Encoder Converts Each Caption Into Features | 0.5 | Actual Figure1 panel1 text crop with readable external key: caption input→text encoder→feature vector T_i. Explain feature vector as numeric representation, not target-label probabilities. | E10,E14,E19 |
| S24b / p25 / 1 | S24b / p44 | Paired Image and Text Features Meet on the Diagonal | 1 | Retain actual Figure1 matrix crop, image-encoder role and paired-index diagonal; source notation I_i/T_j is translated to our u/v in note. | E10,E14 |
| S25 / p26 / 2 | S25a / p45 | Two Encoders Project Into One Comparison Space | 1 | Image/text inputs→g/h→learned linear projections of the same output dimension; define the roles before normalizing, no architecture survey. | E10,E19 |
| S25 / p26 / 2 | S25b / p46 | Unit Normalization Makes the Dot Product a Cosine | 1 | Show u and v normalization for nonzero projected vectors; trainable maps versus fixed-map theorem distinction. Explain magnitude removed, direction compared. | E10,E19 |
| S26 / p27 / 3 | S26a / p47 | A Minibatch Supplies a Matrix of Similarities | 1.5 | N paired examples, S_ij=u_iᵀv_j/τ, τ>0; rowsimages/columnstexts/diagonalpositives. Define minibatch as the group used together in one loss computation. | E10,E19 |
| S26 / p27 / 3 | S26b / p48 | The Same Matrix Supports Two Classification Directions | 1.5 | Highlight one row then one column in a labelled matrix; N candidates each includes its paired item. This sets up formulas, not yet a second dense loss display. | E10,E19 |
| S27 / p28 / 3 | S27a / p49 | One Image Selects Its Paired Text | 1.5 | One-row exhibit and ℓ_i^row=−ln(exp S_ii/Σ_j exp S_ij); denominator includes positive. | E10 |
| S27 / p28 / 3 | S27b / p50 | Average the Image-to-Text Loss Over the Batch | 1.5 | L_row=(1/N)Σ_i ℓ_i^row with a row-average diagram; no claim of independent rows. | E10 |
| S28 / p29 / 3 | S28a / p51 | One Text Selects Its Paired Image | 1.5 | One-column exhibit and ℓ_i^col with denominator Σ_j exp S_ji; labels avoid transpose ambiguity. | E10 |
| S28 / p29 / 3 | S28b / p52 | CLIP Averages the Two Directional Losses | 1.5 | L_col averaged over columns; L_sym=(L_row+L_col)/2, not their sum. Show joint training of the two encoders, not an MI certificate. | E10 |
| S29a / p30 / 1 | S29a1 / p53 | The Corollary Uses Fixed Finite Features | 0.5 | Qualified corollary setup diagram: IID pairs, fixed pointwise maps, finite U,V with positive joint law and τ>0. This is a finite-feature idealization; the supplied proof does not cover real continuous encoders. | E10,E17 |
| S29a / p30 / 1 | S29a2 / p54 | Expected Paired Loss Lower-Bounds Feature MI | 0.5 | Under the stated finite-feature hypotheses, ln N−E L_sym≤I(U;V)≤I(X;Y). Retain a short finite/fixed/IID scope tag; expectation is over batches, not an empirical certificate. Direction proof follows. | E10,E17 |
| S29b / p31 / 1 | S29b1 / p55 | Each Direction Has One Joint Positive and Marginal Negatives | 0.5 | Row/column experiment table or diagram with correct anchors; permutation symmetry matches fixed paired slot to uniform J in expectation. | E08,E10,E17 |
| S29b / p31 / 1 | S29b2 / p56 | Linearity Combines the Bounds and DPI Limits the Features | 0.5 | Combine row/column population inequalities by averaging despite dependent rows, then recall I(U;V)≤I(X;Y). Main proof steps stay visible, expanded in notes. | E08,E10,E17 |
| S30 / p32 / 3.5 | S30a / p57 | Read the Positive Probability From a Toy Row | 1.75 | Existing 3×3 matrix ((2,1,0),(0,2,1),(1,0,2)), highlight positive diagonal and compute e²/(e²+e+1)=.665241 for one row. | E09 |
| S30 / p32 / 3.5 | S30b / p58 | Row and Column Averages Give the Toy Batch Loss | 1.75 | Every row/column has same positive probability, so L_sym=ln(e²+e+1)−2=.407606nats. Synthetic logits, not measured CLIP or MI. | E09 |
| S31 / p33 / 3 | S31a / p59 | Differentiating Row Log-Loss Gives a Contrastive Signal | 1.5 | Write ℓ_i=−S_ii+lnΣexp S_ij and derive partial derivative softmax_j−1{j=i}; scores treated as free coordinates. | E10,E16 |
| S31 / p33 / 3 | S31b / p60 | Free-Score Descent Raises the Positive and Lowers Alternatives | 1.5 | Existing toy-gradient bars −.335,+.245,+.090 and sign interpretation; shared encoder parameters couple changes and need not achieve those independent movements. | E10,E16 |
| S32 / p34 / 2 | S32a / p61 | Temperature Rescales Fixed Cosine Differences | 1 | Fixed cosines(.5,0), logits divided by τ; compare τ1/.5 before probabilities. | E10,E15 |
| S32 / p34 / 2 | S32b / p62 | Smaller Temperature Sharpens This Fixed-Score Softmax | 1 | Probabilities .622459/.731059 with readable chart or small table; paper uses exp(t)=1/τ. No trained accuracy claim or erroneous τ≤100 assertion. | E10,E15 |
| S33 / p35 / 2 | S33a / p63 | Dual Encoders Reuse Features Across All Candidate Pairs | 1 | N calls to each encoder followed by matrix product; still N² scores. Computation flow, no invented speedup. | E10 |
| S33 / p35 / 2 | S33b / p64 | A Dot-Product Critic May Retain Approximation Error | 1 | f=uᵀv/τ is restricted; ideal ln r+c(x) need not fit it. Bound for allowed critic does not guarantee representational optimality. | E10 |
| S34 / p36 / 2 | S34 / p65 | The Bound Requires Marginal Negatives, Not Different Semantics | 2 | Two-law contrast: valid marginal negatives may share a semantic class; hard-mined/filtered candidates change the sampling law and do not automatically inherit this proof. No correction algorithm. | E11 |
| S35 / p37 / 0.5 | S35 / p66 | Zero-Shot Scoring | 0.5 | Retain structural role and update section wording/counts; Contents keeps ln/nats and conversion. No new section. | E01,E18 |
| S36a / p38 / 1 | S36a / p67 | Label Prompts Supply Candidate Text Representations | 1 | Actual Figure1 panel2 crop; define zero-shot target-task recipe: use already-trained text encoder on labels in a template instead of fitting a new labelled classifier head. Keep meaning concise and source-backed. | E10,E14,E19 |
| S36b / p39 / 1 | S36b / p68 | The Trained Image Encoder Scores Every Prompt Candidate | 1 | Actual Figure1 panel3 crop; test image encoded and compared with all label-text vectors. N here counts labels, not training pairs. | E10,E14 |
| S37 / p40 / 2 | S37a / p69 | The Label List and Prompt Template Define the Inference Task | 1 | Flow label c→text t_c→v(t_c), before scoring one image. Synthetic example allowed, no measured result. | E10,E19 |
| S37 / p40 / 2 | S37b / p70 | Choose the Label Whose Prompt Is Most Similar | 1 | argmax_c u(x)ᵀv(t_c); trained encoders reused without target-task supervised fitting in this recipe. Positive common temperature does not change argmax. | E10,E19 |
| S38 / p41 / 2.5 | S38a / p71 | An Ideal Ratio Score Divides by the Label Prior | 1.25 | Assume a genuine label variable C and correct ln r(x,c)+b(x); derive argmax p(c\|x)/p_C(c), not automatically MAP. | E10,E16 |
| S38 / p41 / 2.5 | S38b / p72 | Uniform Priors Are Sufficient, Not a General CLIP Guarantee | 1.25 | Uniform p_C makes ratio ranking match MAP; not necessary in every case. Prompt softmax has no automatic calibrated-posterior guarantee. Counterexamples remain notes. | E10,E16 |
| S39 / p42 / 2 | S39 / p73 | One Loss Supports Different Kinds of Claims | 2 | Readable sequence: candidate experiment definition→population theorem→qualified paired-loss corollary→prompt inference application. Keep the exact two-gap identity or a compact labelled recap, not a second wall; no empirical-MI/zero-shot optimality claim. | E08,E10 |
| S40 / p43 / 0.5 | S40 / p74 |  | 0.5 | Retain structural role and update section wording/counts; Contents keeps ln/nats and conversion. No new section. | E01,E18 |

Group check: 43 baseline groups preserved, total 90 min. Main/note target pairing: 74 IDs.


### P3 — `problems09-distortion-transforms`: 24 → 34 target pages

| Baseline ID / page / group min | Target ID / page | Proposed title / point | Min | Required main content and exhibit | Evidence |
|---|---|---|---:|---|---|
| S01 / p1 / 0.5 | S01 / p1 | Distortion Transformations | 0.5 | Retain structural role, authentic source/unit/date labels and three-section order; update counts/Contents. | E12,E18 |
| S02 / p2 / 0.5 | S02 / p2 | Contents | 0.5 | Retain structural role, authentic source/unit/date labels and three-section order; update counts/Contents. | E12,E18 |
| S03 / p3 / 1.5 | S03a / p3 | Recall: A Distortion Budget Selects Feasible Channels | 0.75 | Define F_d(D) with fixed source/alphabets, D real and chosen test channel; draw budget→feasible set. | E12,E20 |
| S03 / p3 / 1.5 | S03b / p4 | Recall: Information RD Minimizes MI Over That Set | 0.75 | R(D)=inf_F I, inf empty=∞; I≥0 and constant reproduction has I0. Units bits; no coding theorem. | E12,E20 |
| S04 / p4 / 0.5 | S04 / p5 | Additive Shift | 0.5 | Retain structural role, authentic source/unit/date labels and three-section order; update counts/Contents. | E12,E18 |
| S05a / p5 / 0.75 | S05a / p6 | Problem 2 Keeps the Source Fixed | 0.75 | Retain the complete original stem verbatim and source/date; separate short instructor source/channel/cost labels only if capacity permits, otherwise notes. | E12 |
| S05b / p6 / 0.75 | S05b1 / p7 | Part (a) Changes the Distortion by a Constant | 0.25 | Begin the verbatim part(a) in its original order through the definition of the associated distortion; do not rewrite/reorder the question. | E12 |
| S05b / p6 / 0.75 | S05b2 / p8 | Part (a) Asks for the Transformed RD Function | 0.5 | Continue the exact question, including a>0 and “They are not equal”; distinguish quote from short setup labels. This is one question over two pages, not two assignments; no answer before work. | E12 |
| S06 / p7 / 4 | S06 / p9 | Work: Translate the Constraint | 4 | Keep uninterrupted four-minute task/hint F_dtilde(D)=F_d(?); ask about empty feasible sets, no solution reveal. | E12 |
| S07 / p8 / 3 | S07a / p10 | Adding a Constant Subtracts It From the Available Budget | 1.5 | Linearity E(d+a)=Ed+a and equivalence Edtilde≤D iff Ed≤D−a; show same channels. | E12 |
| S07 / p8 / 3 | S07b / p11 | Equal Feasible Sets Give R̃(D) = R(D−a) | 1.5 | Rtilde(D)=inf_Fd(D−a)I=R(D−a) for every real D, including empty sets. Title may use displayed math or shorter equivalent, not a long awkward wrap. | E12 |
| S08 / p9 / 2 | S08 / p12 | An Additive Cost Shifts the Curve Right | 2 | Retain checked unit-Gaussian/a1 plot with axes and source illustration label. Interpret original parenthetical as not generally same function at same D; both can be0, here D≥2. | E12,E15 |
| S09 / p10 / 0.5 | S09 / p13 | Multiplicative Scale | 0.5 | Retain structural role, authentic source/unit/date labels and three-section order; update counts/Contents. | E12,E18 |
| S10a / p11 / 1 | S10a1 / p14 | Part (b) Assumes a Nonnegative Distortion | 0.5 | Start original part(b) verbatim with d≥0 and its setup; no instructor hypothesis masquerading as quote. | E12 |
| S10a / p11 / 1 | S10a2 / p15 | The Scale Factor Is Allowed to Be Zero | 0.5 | Continue verbatim through d*=b d with b≥0; make the allowed zero case readable, not a solution. | E12 |
| S10b / p12 / 1 | S10b / p16 | Part (b) Asks for the Scaled RD Function | 1 | Retain the rest of the verbatim question, followed by a compact reminder that only cost changes. Full feasible-set expansion may move to its note if repetitive. | E12 |
| S11 / p13 / 4 | S11 / p17 | Work: Separate Positive and Zero Scale | 4 | Keep uninterrupted four minutes, distinguish b>0 and b0, hint to inspect sign of D; no answer reveal. | E12 |
| S12 / p14 / 2 | S12a / p18 | A Positive Scale Divides the Distortion Budget | 1 | E(bd)=bEd; b>0 gives Ed≤D/b and equality of feasible sets. | E12 |
| S12 / p14 / 2 | S12b / p19 | The RD Argument Is Rescaled, Not the Rate | 1 | R*(D)=R(D/b), all real D; d≥0 makes negative budgets infeasible on both sides. Explicit answer, not R(D)/b. | E12 |
| S13 / p15 / 2 | S13a / p20 | Zero Cost Makes Every Nonnegative Budget Feasible | 1 | At b0 define d*≡0; D≥0 all channels feasible, constant reproduction attains0 and I≥0. | E12 |
| S13 / p15 / 2 | S13b / p21 | A Negative Budget Is Still Infeasible | 1 | With d*≡0, D<0 has no feasible channel, giving∞; conclude both b0 branches without D/b or 0·∞. | E12 |
| S14 / p16 / 1.5 | S14 / p22 | Scaling Stretches the Distortion Axis | 1.5 | Retain checked unit-Gaussian/b2 plot and distinct curve encodings; at D.5 transformed rate1 but R(.5)/2=.25. Illustration, not exam subpart. | E12,E15 |
| S15 / p17 / 0.5 | S15 / p23 | Gaussian Application | 0.5 | Retain structural role, authentic source/unit/date labels and three-section order; update counts/Contents. | E12,E18 |
| S16 / p18 / 2 | S16a / p24 | Part (c) Specifies a Gaussian Source and a New Cost | 1 | Original part(c) verbatim, including cost5(x−xhat)²+3 and requested R(D). | E12 |
| S16 / p18 / 2 | S16b / p25 | The New Cost Composes a Scale and a Shift | 1 | Instructor-labelled diagram squared error→×5→+3, and our σ²>0 scope. Do not give transformed answer before work. | E12 |
| S17 / p19 / 5 | S17 / p26 | Work: Transform the Gaussian Budget | 5 | Keep uninterrupted five minutes; undo shift and scale, ask δ and negative/zero/large-distortion regimes. No solution shown. | E12 |
| S18 / p20 / 1.5 | S18a / p27 | Recall: Gaussian Information RD Has Three Regimes | 0.75 | Known squared-error curve, σ²>0, δ≤0 gives∞, interior log, δ≥σ² gives0; qualified Recall not a fresh proof. | E12,E20 |
| S18 / p20 / 1.5 | S18b / p28 | The Effective Squared-Error Budget Is (D−3)/5 | 0.75 | Derive δ=(D−3)/5 and R(D)=R_se(δ). Use a short math title if clearer. Endpoint interpretation follows, not undefined log evaluation. | E12,E20 |
| S19 / p21 / 2.5 | S19a / p29 | Budgets at or Below Three Need Separate Endpoint Reasoning | 0.75 | D<3 infeasible; D3 forces exact continuous recovery, infinite MI. Distinguish the two reasons, σ²>0. | E12 |
| S19 / p21 / 2.5 | S19b / p30 | The Interior and Zero-Rate Regimes Follow the Transformed Budget | 0.75 | 3<D<3+5σ² yields .5log₂[5σ²/(D−3)]; D≥threshold admits constant0. | E12 |
| S19 / p21 / 2.5 | S19c / p31 | The Piecewise Formula Includes Every Budget | 1 | Assemble full three-regime answer with exact boundaries, label endpoint repair as ours. No logarithm evaluated at D≤3. | E12 |
| S20 / p22 / 1.5 | S20 / p32 | With Unit Variance, Zero Rate Begins at Eight | 1.5 | Retain checked σ²1 plot; asymptote3, points4.25→1,5.5→.5,8→0. Shaded∞region and illustration label remain. | E12,E15 |
| S21 / p23 / 1 | S21 / p33 | Transform the Constraint Before Using the Known Curve | 1 | Retain concise synthesis flow shift→positive scale→Gaussian substitution, b0 exception; unchanged MI objective. Split further only if capacity/readability requires, mapping the same minute. | E12 |
| S22 / p24 / 0.5 | S22 / p34 |  | 0.5 | Retain structural role, authentic source/unit/date labels and three-section order; update counts/Contents. | E12,E18 |

Group check: 24 baseline groups preserved, total 40 min. Main/note target pairing: 34 IDs.


### P4 — `problems10-mi-information-density`: 20 → 32 target pages

| Baseline ID / page / group min | Target ID / page | Proposed title / point | Min | Required main content and exhibit | Evidence |
|---|---|---|---:|---|---|
| S01 / p1 / 0.5 | S01 / p1 | MI and Information Density | 0.5 | Retain structural role and exact historical source/date/unit labels; two sections, no new Contents page. Update counts. | E13,E18 |
| S02 / p2 / 2 | S02a / p2 | Recall: Joint Observations Split by the MI Chain Rule | 1 | I(A;B,C)=I(A;B)+I(A;C\|B), with labelled first-observation and conditional-addition parts. | E01,E13,E20 |
| S02 / p2 / 2 | S02b / p3 | Recall: Conditional Independence Removes the Added Term | 1 | A independent C given B implies conditional MI0; state the hypothesis and bits units, not a new proof. | E01,E13,E20 |
| S03 / p3 / 0.5 | S03 / p4 | Cumulative Coins | 0.5 | Retain structural role and exact historical source/date/unit labels; two sections, no new Contents page. Update counts. | E13,E18 |
| S04 / p4 / 2 | S04a / p5 | Problem 1(1) Builds Running Sums From Fair Coins | 1 | First part of the original question verbatim: IID fair0/1 Z_i and X_i definition. | E13 |
| S04 / p4 / 2 | S04b / p6 | Problem 1(1) Asks What Later Sums Reveal About the First | 1 | Continue exact question requesting I(X1;X2,…,Xn); visibly label n≥2 as our working scope. Retain whole original text in note. | E13 |
| S05 / p5 / 5 | S05 / p7 | Work: Does the Future Add Information? | 5 | Keep uninterrupted five minutes; recurrence, conditional-future question, chain-rule hint, then compute residual MI. No solution reveal. | E13 |
| S06a / p6 / 1.5 | S06a1 / p8 | Every Later Sum Is X₂ Plus Fresh Increments | 0.75 | Equation X_k=X2+Z3+…+Zk and increment diagram. | E13 |
| S06a / p6 / 1.5 | S06a2 / p9 | Fresh Increments Give Conditional Independence | 0.75 | (Z3,…,Zn) independent of(X1,X2) justifies X1 independent (X3,…,Xn) given X2. Show why; arrows alone are not proof. | E13 |
| S06b / p7 / 1.5 | S06b / p10 | The Chain Rule Drops the Future Term | 1.5 | Main chain expansion and zero conditional term; n2 empty tail handled; result I(X1;X2,…,Xn)=I(X1;X2). | E13 |
| S07 / p8 / 2 | S07a / p11 | Two Fair Coins Produce Four Equally Likely Outcomes | 1 | Four-outcome table or grid maps(Z1,Z2)→(X1,X2), each probability1/4. | E13 |
| S07 / p8 / 2 | S07b / p12 | Grouping the Outcomes Gives the Second-Sum Distribution | 1 | Three-state probability exhibit P(X2=0,1,2)=(1/4,1/2,1/4). Keep grouping separate from the full table to avoid table+math overload. | E13 |
| S08 / p9 / 2.5 | S08a / p13 | Only the Middle Sum Leaves the First Coin Uncertain | 1.25 | Conditional cases0/1/2: deterministic/fair/deterministic, entropies0/1/0. Capacity-safe table or three-case visual. | E13 |
| S08 / p9 / 2.5 | S08b / p14 | Average the Conditional Entropies With Their Probabilities | 1.25 | H(X1\|X2)=.25·0+.5·1+.25·0=.5bit. Separate weighted-average display from case table. | E13 |
| S09 / p10 / 1.5 | S09 / p15 | Every Longer Observation Reveals Half a Bit | 1.5 | H(X1)=1 and residual conditional entropy.5 give explicit .5bit answer for n≥2. Recap independence→chain reduction→conditional entropy→answer. | E13 |
| S10 / p11 / 0.5 | S10 / p16 | Information-Density Limit | 0.5 | Retain structural role and exact historical source/date/unit labels; two sections, no new Contents page. Update counts. | E13,E18 |
| S11 / p12 / 2 | S11a / p17 | Problem 1(3) Specifies IID Pairs | 1 | Begin exact historical question with IID (X_i,Y_i)~p; identify paired observations, not independent coordinates. | E13 |
| S11 / p12 / 2 | S11b / p18 | Problem 1(3) Asks for a Block Log-Ratio Limit | 1 | Continue exact displayed expression and limit-in-probability request; append finite-alphabet working scope clearly as ours. No answer before work. | E13 |
| S12 / p13 / 5 | S12 / p19 | Work: Turn Block Laws Into an IID Average | 5 | Keep uninterrupted five minutes, factor joint and both marginals, then log; WLLN hint. | E13 |
| S13 / p14 / 2.5 | S13a / p20 | IID Pairs Factor the Joint and Both Marginal Laws | 1.25 | Display all three factorizations, explaining marginal factorization by summing the joint, not by assuming X_i independent Y_i. | E13 |
| S13 / p14 / 2.5 | S13b / p21 | Dividing the Products Gives Pairwise Density Ratios | 1.25 | Block ratio=∏r(x_i,y_i); on sampled support all denominators positive. Include no0/0 qualification and ratio definition. | E13 |
| S14 / p15 / 2.5 | S14a / p22 | Information Density Is One Pair's Log-Ratio | 1.25 | Define iota=log₂r on positive joint support; random variable iota(X_i,Y_i) is a fixed function of an IID pair. | E13 |
| S14 / p15 / 2.5 | S14b / p23 | Taking Logs Converts the Product to a Sample Mean | 1.25 | Normalized block log-ratio=(1/n)Σiota; show log-of-product step and identify IID summands. | E13 |
| S15 / p16 / 2.5 | S15a / p24 | The Expected Information Density Is MI | 1.25 | Expand E_P iota into the joint/product KL=I, with log₂/bits; finite sampled support gives finite absolute expectation. | E13,E20 |
| S15 / p16 / 2.5 | S15b / p25 | The Weak Law Gives the Requested Probability Limit | 1.25 | Recall IID integrable WLLN; apply to iota and explicitly answer convergence in probability to I(X;Y). Full assumptions remain on main. | E13,E20 |
| S16 / p17 / 2 | S16a / p26 | AEP Applies to the Joint and Two Marginal Blocks | 1 | Define A_n,B_n,C_n as their negative normalized log-probabilities; recall their three limits in probability. | E13,E20 |
| S16 / p17 / 2 | S16b / p27 | Combining the Three AEP Limits Gives the Same MI | 1 | A_n+B_n−C_n→H(X)+H(Y)−H(X,Y)=I; finite union/continuous addition, no independence of these three terms needed. | E13,E20 |
| S17 / p18 / 2 | S17a / p28 | A Mismatched Binary Pair Has Negative Information Density | 1 | Recall binary example and show agreement .75 gives log₂1.5, disagreement .25 gives−1. Capacity-safe two-case exhibit, no extra average equation squeezed beside it. | E09,E13 |
| S17 / p18 / 2 | S17b / p29 | Averaging the Signed Values Still Gives Nonnegative MI | 1 | .75log₂1.5−.25=.1887218755bits; separate weighted-average exhibit and explicit instructor-illustration label. | E09,E13 |
| S18 / p19 / 1.5 | S18a / p30 | Conditional Structure Removes Redundant Observations | 0.75 | Coin solution recap, fresh increments and .5bit conclusion; short dependency flow. | E13 |
| S18 / p19 / 1.5 | S18b / p31 | IID Averaging Turns Local Information Into MI | 0.75 | Second solution recap: factor→log→IID integrable average→WLLN. Keep finite/integrable scope and in-probability conclusion. | E13 |
| S19 / p20 / 0.5 | S19 / p32 |  | 0.5 | Retain structural role and exact historical source/date/unit labels; two sections, no new Contents page. Update counts. | E13,E18 |

Group check: 20 baseline groups preserved, total 40 min. Main/note target pairing: 32 IDs.


## 6. Packages, dependencies and integration ownership

| Package | Teaching and note ownership | Local supporting files | Dependency / handoff |
|---|---|---|---|
| P1 | Entire `lecture09-variational-mi.html` and paired note, all S01–S36 descendants | `checks/check-bounds.py`; needed L09-only figures and provenance | Retain binary-law values and law notation; report map to P2. No direct edits to P2 files |
| P2 | Entire `lecture10-infonce-clip.html` and paired note, all current IDs/descendants | `checks/check-infonce-clip.py`; L10-only figures/provenance | Reuse P1's binary law and ratio convention; keep Radford source crops; do not alter original source |
| P3 | Entire `problems09-distortion-transforms.html` and paired note | `checks/check-problems09.py`, its three scoped SVGs/provenance if changed | Historical question and information-RD references; current locators in E20 |
| P4 | Entire `problems10-mi-information-density.html` and paired note | `checks/check-problems10.py`, needed P10-only diagrams | Current WLLN/AEP and MI/chain locators; no new InfoNCE assignment |

Slides may build P1–P4 in parallel worktrees inside this released folder, then integrate. No cross-package file edits or shared-provenance races: workers provide provenance text for the integrator to merge. Shared outline/status/record work is done once by slides after content integration. A worker must have the evidence and complete local spec, not only a list of IDs.

**Allowed non-teaching integration surfaces:** target leaf `OUTLINE.md`; `courses/infotheory/lectures/OUTLINE.md`; `courses/infotheory/OUTLINE.md` only when its inventory/pointers change; repository root `OUTLINE.md` for exact topic/proof pointers. Update folder3 `03-lossy-quantization/OUTLINE.md` only its completion-status wording: W5–W8 clarity approved at c4004fc, closeout/integration15358ea. Matching series status may be refreshed. Do not otherwise revise folder3 or other teaching.

**Protected:** all other active folder HTML/notes/checks/figures, all backup and historical exam/Overleaf sources, `reference/`, shared deck scripts/styles, design/process rules and other-course material. Do not edit canonical question wording, frozen past plans/reviews or unrelated outline warnings. No branch deletion, main/force push, new PR or merge. Parent remains exact15358ea throughout this child's work/review.

**First record commit:** create child branch from exact15358ea; copy child `job.md`, `requests.md`, `evidence.md`, `plan-v1.md`; current parent `job.md`, `requests.md`, `evidence.md`; completed W5–W8 clarity `job.md`, unchanged from the reviewer working folders. Parent plans v6/v7 are already tracked. No copy of reviewer scratch (`audit-baseline/`) or old immutable records. Refresh living files at normal record pushes. Report each commit's SHA and local/pushed state.

## 7. Shared surfaces and acceptance before work-r1

1. **Counts / pacing.** Targets L09/L10/P09/P10 = **65/74/34/32**, **205 paired pages instead of123**, 139 lecture +66 problem pages, all260min and123baseline group budgets. With all other teaching unchanged, target course inventory is **1234 =851 lecture +383 problem pages**, replacing folder4's123 in current1152. These are planning targets, not achieved claims. Compute actual counts from main/note IDs, update four count surfaces and all elapsed times; report extra splits honestly.
2. **Navigation.** Contents/divider labels, title/subtitle, units, section totals, recaps/closers and main footer counts match. Keep proof routes and recaps after expanded proofs; repair all internal note page/ID locators after splitting, not just article numbering.
3. **Current prerequisites.** Apply E20's exact IDs/pages in all affected note headers/source lines and the leaf prerequisite paragraph. Required old locators include P09 RD/Gaussian references and P10 WLLN/AEP/MI/chain references. Search the four pairs and leaf for old parent IDs. Name the mathematical fact on the main page rather than displaying a cross-deck pointer. Other-folder follow-on references wait for their own jobs.
4. **Leaf precision.** Correct the existing L09 notation summary from predictor `q(x|y)` to `q(y|x)` and from tilt `Q_T` to active `G_T`. Keep P(J,Z), M(Z), Q₀(Z) distinct. Update BA/DV attribution note to cite the verified Poole exposition (E17); original2003/1983 papers remain not directly inspected. Every section range, named theorem/proof/answer pointer must land on the content claimed. Section start is the slide's opening div, last section endpoint its last slide closing div; do not use comments or another following slide. Recompute rather than add offsets.
5. **Application source continuity.** Retain four Radford Figure1 crops, accurate caption handling and readable keys. Context clarifies object roles and training/inference, not new performance history. Note exact §2.2/Fig3, §2.5/Fig1 locators and explicit source/original-diagram distinctions. Maintain all original synthetic curve parameters and checks; no guessed values from plot pixels.
6. **Historical integrity.** Compare the concatenated split quotation text against each exact exam source and preserve problem numbering/date/units. Mark σ²>0, n≥2 and finite-alphabet working scope as ours. All work pauses remain before solutions and unchanged; all final answers/corner cases remain main.
7. **Checks.** Rerun all four topic-local numerical suites, updating only structural expectations for the new map, not weakening mathematics to get green. Check ordered main/note IDs, unique descendants,123baseline group sums, section totals,90/40, work pauses, local links, slide/footer counts and actual outline pointers. Lint all8HTML files and scoped outlines. Report inherited unrelated warnings separately.
8. **Read and render.** Before handoff, slides reads every final main page and note, then visually inspects every main page in this folder at normal presentation scale; source inspection is not visual inspection. Check dense quotes, theorem hypotheses, proof chains, table row counts, source figure labels, footer/key wraps. All four notes must remain horizontally legible at narrow browser width, measuring actual content width with the scrollbar present. Report exactly what was inspected; no “all clean” from lint alone.
9. **Preservation / work report.** Diff against exact15358ea, name every changed file outside the target, justify allowed shared-doc/status/record edits and verify protected content unchanged. Work-r1 reports each package, baseline→actual ID/page map, time totals, all plan deviations/issues, unsourced claims and checks/renders. Do not claim approval before review. Send exact pushed work-r1 pointer; then as-needed correction rounds, child-log-only closeout, separate verified parent fast-forward. W11–W14 clarity remains held until released.

## 8. Frozen baseline page and title trail

C24/C26 apply to every row below; C25's application anchors are identified in §2 and its expanded descendants in §5. IDs, not old page numbers, key implementation. Each row maps through §5 to the target pages; the work report must replace targets with the actual map.

### `lecture09-variational-mi`
| Old page | Stable baseline ID | Baseline title |
|---:|---|---|
| 1 | S01 | Variational Mutual Information |
| 2 | S02 | Contents |
| 3 | S03 | Dependence From Paired Data |
| 4 | S04 | Joint and Product |
| 5 | S05 | Recall: MI Is KL |
| 6 | S06 | Constructing Product Pairs |
| 7 | S07 | The Density-Ratio Score |
| 8 | S08 | Joint–Product Classification |
| 9 | S09 | Class Odds Are Not MI |
| 10 | S10 | Conditional Prediction |
| 11 | S11 | Predicting a Paired Target |
| 12 | S12 | The Barber–Agakov Bound |
| 13 | S13 | Proof: Insert the Predictor |
| 14 | S14 | Proof: Identify the KL Gap |
| 15 | S15 | Conditional Log-Loss Training |
| 16 | S16 | A Noisy Binary Pair |
| 17 | S17 | Better Prediction Closes the Gap |
| 18 | S18 | Training Is Not MI Measurement |
| 19 | S19 | Supervised Representation Learning |
| 20 | S20 | Variational Critics |
| 21 | S21 | Reweighting a Reference Law |
| 22 | S22 | The Donsker–Varadhan Bound |
| 23 | S23 | Proof: Normalize the Tilt |
| 24 | S24 | Proof: Expand the Tilted KL |
| 25 | S25 | Proof: Rearrange and Attain |
| 26 | S26 | Specializing DV to MI |
| 27 | S27 | A One-Parameter Critic |
| 28 | S28 | The Optimal Tilt Matches the Joint |
| 29 | S29 | Neural Joint–Product Critics |
| 30 | S30 | Population Versus Sample Objective |
| 31 | S31 | A Sample Score Can Exceed MI |
| 32 | S32 | Shuffling Can Retain Positives |
| 33 | S33 | Better Objectives, Limited Conclusions |
| 34 | S34 | Two Models, Different Jobs |
| 35 | S35 | A Tractable Objective Has a Gap |
| 36 | S36 |  |

### `lecture10-infonce-clip`
| Old page | Stable baseline ID | Baseline title |
|---:|---|---|
| 1 | S01 | InfoNCE and CLIP |
| 2 | S02 | Contents |
| 3 | S03 | Find the Paired Caption |
| 4 | S04 | Candidate Classification |
| 5 | S05 | Recall: The Ratio Critic |
| 6 | S06 | One Positive, $K-1$ Negatives |
| 7 | S07 | A Softmax Over Positions |
| 8 | S08 | Loss Is Not Bounded by $\ln K$ |
| 9 | S09 | Bayes Identifies the Positive |
| 10 | S10 | The Optimal Score Is a Ratio |
| 11 | S11 | Candidate Context Changes the Posterior |
| 12 | S12 | The InfoNCE Lower Bound |
| 13 | S13 | Proof Route: Two Gaps |
| 14 | S14 | Proof: Two Batch Laws |
| 15 | S15 | Proof: Normalize the Batch Ratio |
| 16 | S16 | Proof: Split the Positive Score |
| 17 | S17 | Proof: Identify Index Uncertainty |
| 18 | S18 | Proof: Identify the Batch KL |
| 19 | S19 | Proof: Account for Critic Error |
| 20 | S20 | Proof Recap: Both Gaps Are Nonnegative |
| 21 | S21 | Finite Candidates Leave a Gap |
| 22 | S22 | The Candidate Ceiling |
| 23 | S23 | Paired Representation Learning |
| 24 | S24a | CLIP Learns From Paired Data |
| 25 | S24b | Paired Items Sit on the Diagonal |
| 26 | S25 | Normalize Both Embeddings |
| 27 | S26 | A Matrix of Candidate Scores |
| 28 | S27 | Image-to-Text Classification |
| 29 | S28 | Text-to-Image Classification |
| 30 | S29a | A Population Interpretation |
| 31 | S29b | Each Direction Is an InfoNCE Experiment |
| 32 | S30 | The Toy Batch Favors Its Diagonal |
| 33 | S31 | The Row Gradient Is Contrastive |
| 34 | S32 | Temperature Rescales Score Differences |
| 35 | S33 | A Useful but Restricted Critic |
| 36 | S34 | Negatives Need the Right Law |
| 37 | S35 | Zero-Shot Scoring |
| 38 | S36a | Prompts Supply Candidate Texts |
| 39 | S36b | The Image Is Scored Against Every Prompt |
| 40 | S37 | Predict by Prompt Similarity |
| 41 | S38 | Similarity Is Not Calibrated MAP |
| 42 | S39 | One Loss, Distinct Claims |
| 43 | S40 |  |

### `problems09-distortion-transforms`
| Old page | Stable baseline ID | Baseline title |
|---:|---|---|
| 1 | S01 | Distortion Transformations |
| 2 | S02 | Contents |
| 3 | S03 | Recall: RD Minimizes over a Feasible Set |
| 4 | S04 | Additive Shift |
| 5 | S05a | Problem 2 Fixes One Source |
| 6 | S05b | Part (a): Add a Constant Cost |
| 7 | S06 | Work: Translate the Constraint |
| 8 | S07 | Shift the Distortion Budget |
| 9 | S08 | A Shift Moves the Curve Right by $a$ |
| 10 | S09 | Multiplicative Scale |
| 11 | S10a | Part (b): A Nonnegative Cost, Scaled |
| 12 | S10b | Part (b): Find $R^*$ in Terms of $R$ |
| 13 | S11 | Work: Separate the Cases |
| 14 | S12 | Positive Scaling Changes the Budget |
| 15 | S13 | Zero Cost Requires No Rate |
| 16 | S14 | Scaling Stretches the Distortion Axis |
| 17 | S15 | Gaussian Application |
| 18 | S16 | Part (c): Scaled and Shifted Squared Error |
| 19 | S17 | Work: Transform the Gaussian Budget |
| 20 | S18 | Recall: Gaussian RD, Then Substitute |
| 21 | S19 | The Complete Piecewise Answer |
| 22 | S20 | With $\sigma^2=1$, the Rate Vanishes at $D=8$ |
| 23 | S21 | Transform the Constraint, Then Apply a Known $R$ |
| 24 | S22 |  |

### `problems10-mi-information-density`
| Old page | Stable baseline ID | Baseline title |
|---:|---|---|
| 1 | S01 | MI and Information Density |
| 2 | S02 | Recall: The Chain Rule Splits Joint Observations |
| 3 | S03 | Cumulative Coins |
| 4 | S04 | Midterm 2024: Problem 1(1) |
| 5 | S05 | Work: Does the Future Add Information? |
| 6 | S06a | Later Sums Add Only Fresh Coins |
| 7 | S06b | The Chain Rule Drops the Future |
| 8 | S07 | Two Coins Give Four Equally Likely Pairs |
| 9 | S08 | Only the Middle Sum Is Ambiguous |
| 10 | S09 | Every Longer Observation Gives Half a Bit |
| 11 | S10 | Information-Density Limit |
| 12 | S11 | Midterm 2024: Problem 1(3) |
| 13 | S12 | Work: Turn Blocks Into Sums |
| 14 | S13 | The Block Ratio Is a Product of Pair Ratios |
| 15 | S14 | Logs Turn the Product Into an IID Average |
| 16 | S15 | The Limit Is Mutual Information |
| 17 | S16 | AEP Gives the Same Answer |
| 18 | S17 | Information Density Can Be Negative |
| 19 | S18 | Structure and Averaging Reveal Information |
| 20 | S19 |  |
