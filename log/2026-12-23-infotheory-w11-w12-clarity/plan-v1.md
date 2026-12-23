# W11–W12 clarity plan v1 — task-aware representations and supervised VIB

## 1. Summary and exact scope

**Job:** `2026-12-23-infotheory-w11-w12-clarity`, medium, as-needed rounds under Albert C27. **Baseline and branch start:** `6a7fd4404d05c74f5cb66094ce7851b63e198395`, the verified W9–W10 clarity closeout integrated into parent PR86. This complete work order releases **folder 5 only**, under parent plans v6/v7 and C01–C27. Existing argument, source set and depth remain; no new literature survey or theorem unit.

**Audience / mode / duration:** AAI5016 master's students; rigorous theory with friendlier applications. Two 90-minute lectures and two 40-minute historical problem sessions inside the scheduled120/60 slots. Prerequisites: finite entropy/KL/MI, chain rule/DPI, optimal conditional prediction loss, information RD and the BA bound. The existing continuous VIB scope is stated carefully, not expanded into measure-theoretic proofs.

**Argument:** choose a label task → compare useful and nuisance information → prove relevance loss equals predictive KL → derive the self-consistent interior encoder with all dependencies → use a shared reference and classifier to make the supervised objective tractable → track the two exact gaps → separate population identities, sampled training and probability-averaged prediction. The historical sessions consolidate earlier MI/KL/DPI, not invented IB homework.

**Changes:** unfold setup, algebra and interpretation into separate steps. Explain observed input/target, representation, encoder distribution, classifier probabilities and shared reference before their losses. The Gaussian implementation gets parameter heads → noise → sampled code → two loss paths → an update → inference, not one packed recipe. Meaningful emphasis and logical grouping replace four-plus-line plain-black text; no cosmetic recolouring of a wall and no type reduction. Examples and proof substance stay at the original depth.

**Protected:** all selected statements, assumptions, main proofs, checked examples and historical questions; all original corrections E01–E20. No information-plane debate, phase-transition unit, Gaussian IB eigenanalysis, BA iteration/convergence or global-optimality theorem, generalization/robustness benchmark, VAE/ELBO unit, architecture/optimizer catalogue, Gaussian-KL or pathwise-gradient proof, or Midterm2025 P3(c–d). Brief diffusion remains for its own later folder.

Paths below have prefix `courses/infotheory/lectures/05-information-bottleneck/`. Each stem means its main HTML and paired `-note.html`. Counts are targets, not caps: **L11/L12/P11/P12=69/65/33/32,199 paired pages**, versus123. All123 baseline ID-group budgets remain fixed. Design-system rules outrank the page targets. §5 gives every proposed page; §8 preserves the exact old page/title trail.

## 2. Coverage, sources and continuity

| Comment | Baseline anchor / title | Required response | Package |
|---|---|---|---|
| C24 stepwise exposition | All123 baseline pages in §8 | Separate setup, comparison, derivative, substitution and interpretation as mapped in §5; retain every main proof step | P1–P4 |
| C25 application background | L11 p4–5/S04–S05, p40/S38 | Explain representation versus stored weights/files, chosen label versus reconstruction, supervised fitting versus fixed encoder sampling | P1 |
| C25 | L12 p4–6/S04–S06 | Inputs/targets, stochastic feature law, normalized classifier, induced marginal/posterior and their two tractable replacements | P2 |
| C25 | L12 p27–34/S27–S34 | Read loss through sampling; distinguish dataset/batch/code averages; Gaussian mean/scale/noise, two training paths, label-free inference and probability averaging | P2 |
| C26 readability | All content, dense quotes, L11 derivatives/recap, L12 nested losses, P11/P12 tables | Logical splits and semantic hierarchy at native type; all-page visual read, no body-capacity or equation-capacity shortcuts | All + integrator |
| C01,C02,C03,C05,C06 | Existing syllabus, source set, statements/proofs | Preserve narrow/deep theory, existing depth,14-week organization and90/40 targets | All |
| C04,C15 | P11 Midterm2026 P3(a–c); P12 Midterm2025 P3(a–b) | Authentic cumulative questions, original selected wording and uninterrupted work before solutions | P3,P4 |
| C07,C10,C11 | Both lecture arguments | Repeated theory/application pairs, supervised representations rather than a generative-only application block | P1,P2 |
| C08,C09,C12,C13,C14 | Other completed/planned folders | Preserve archive, course map and other teaching; no new review claim or edits to their content | Integrator |
| C16,C17,C18,C19 | Four decks/notes in this topic | Sequential folder5 build,90/90/40/40 authored minutes with all group budgets and work pauses intact | All |
| C20,C21,C27 | Parent plansv6/v7 | Pushed child work → as-needed review → child-log closeout → verified parent integration → next complete plan | Owner / slides |
| C22,C23 | Each commit / actual usage limit | Report exact SHA/local-pushed status; actual limit pauses five hours, no speculative limit timer | Owner / slides |

**Sources:** E01–E20 inherit the original verified register unchanged, including its subsequent corrections. E21–E26 establish the new baseline, fuller existing mechanism, current prerequisite locators, interpretation guardrails, checks and exact primary heading. [Tishby, Pereira and Bialek](https://arxiv.org/pdf/physics/0004057), manuscript1999, §3.1–3.3; [Alemi, Fischer, Dillon and Murphy](https://arxiv.org/pdf/1612.00410v4), ICLR2017, §3 **Method**, Eqs5–17 and §4.1. No new empirical claims. The plan is not a source.

**Prerequisite decisions:** Recall MI/KL/Gibbs and optimal log-loss as self-contained facts, without re-proving them. Recall externally fixed information RD, then adapt its algebraic form with the endogenous distortion caveat. Recall BA plus its exact gap in L12, not a duplicate BA proof. Retain the existing infinite-MI example without a new proof unit. P11/P12 recall finite MI/entropy/DPI and do not depend on IB/VIB. Exact current instructor locators are in E23; source deck names stay in notes/OUTLINE, not on main slides.

## 3. Common per-page contract and time budget

This contract applies to every §5 row and every retained/split descendant.

1. **Must [judgment]:** each page communicates its listed point with its specified exhibit. Proposed titles are preferences; a finding title states the takeaway and every other content page has an explicit short point. Layout/component choice is slides' decision. Changes to facts, argument, required content or teaching time return as plan issues.
2. **Must:** main theorem hypotheses and selected proofs remain on main. Notes expand and explain, not replace missing logical steps. Every trim lands in the paired note in the same edit; do not assume it was already there. No technical supplement is needed.
3. **Must [judgment]:** native typography and rhythm; one idea/exhibit and meaningful emphasis. Obey DESIGN_SYSTEM §1's density, five-element body capacity and equation capacity. Table rows count individually. A full table plus equation plus highlight is not a shortcut. Split dense formulas into semantic proof steps, not arbitrary halves. Do not turn the whole paragraph bold.
4. **Prefer:** theorem/definition card; equation-led proof; labelled sampling/object-flow; source-faithful original computational diagram; checked plot/bar comparison; question then work frame. Visual magnitudes use bars, not dense numerical tables. Essential qualifiers are never moved off-main merely to fit.
5. **Must:** use existing checked laws/figures; label axes, units and encodings and explain the method before reading its values. L12 density illustration remains our specified law, not Alemi's Figure1. If redrawn/split, preserve generator provenance and compare actual displayed geometry to it. No new benchmark or invented architecture figure.
6. **Must:** one ordered note article per final main ID, title and minutes matched; message → explanation → details/sources. New pages get distinct teaching explanations. Main/body/key/title/alt/message/detail qualifiers agree. Notes may scroll vertically, never horizontally; preserve literal TeX commands and inspect rendered mathematics, not only parser counts.
7. **Must:** all123 baseline ID-group budgets in §5 remain unchanged. Split minutes sum exactly to the old group's minutes; section totals/work pauses fixed. Extra pages unfold existing narration, not add content to the scheduled buffer. Report any genuinely unteachable timing tradeoff rather than silently rushing.
8. **Must:** preserve inherited IDs; split S07→S07a/b and already-lettered S28a→S28a1/a2. Never reuse or renumber an existing ID. Main and note split together; no new ID-only pass. Report actual baseline-ID→descendant-ID→page mapping and any further splits.
9. **Must:** preserve selected historical quotation fragments verbatim across their ordered splits, with dates/parts/points/units. Keep full originals in notes, including the existing explanation of P11's informal distance preamble. Instructor assumptions/examples are visibly ours. Do not reveal answers before their work pause or spend the pause on new exposition.
10. **Acceptance per row:** content/exhibit/evidence agree, original reasoning teachable from main, conditions and explicit answers preserved, native-scale render clean, no undifferentiated four-plus-line black prose, complete note and accurate narrow-width formulas, IDs/times/source locators correct. Lint alone does not establish this.

**Uninterrupted student work:** P11 S06=2min,S09=5min,S15=4min; P12 S06=5min,S13=5min. Keep these complete pauses; explanatory splits elsewhere cannot consume them.

**Fixed section totals:**
- L11 opening2; Task-Aware Compression22; Relevance Loss24; Encoder Self-Consistency34; What Compression Keeps including closer8 =90.
- L12 opening2; A Supervised Bottleneck14; Two Tractable Bounds24; The Supervised Objective25; A Stochastic Classifier including closer25 =90.
- P11 opening1; Mixture Sampling8.5; Label Information14.5; Maximum and Meaning including closer16 =40.
- P12 opening1; Processing Both Variables14; Shared Deterministic Information15; When Equality Holds including closer10 =40.

## 4. Mathematical and application guardrails — must

- Lectures use ln/nats, including h; historical problems log₂/bits, h₂. Preserve data law p, stochastic q, induced m,a,b and their roles. A small I(X;T) is not a file-size/weight-count promise.
- Y–X–T is a fixed-encoder sampling constraint. Labels may have trained q's parameters but are not fed into the encoder at prediction. Sufficiency concerns the specified Y, not all possible labels or reconstruction.
- L11 toy A,N,E and four candidate encoders remain exactly E05. The crossing beta*=ln2/v compares selected candidates, not the global frontier. T=A retains the posterior without retaining nuisance N; other encoders can also be sufficient.
- Relevance identity: finite Markov law, support conventions, D_q=E predictive KL=H(Y|T)-H(Y|X)=I(X;Y)-I(T;Y). Zero means posterior equality on used pairs. The RD form has q-dependent distortion; no new coding theorem or wholesale transfer of fixed-distortion results.
- Stationarity: fixed finite alphabets, positive p and q, row constraints. m,a,b follow q during differentiation. Keep the direct/marginal +1 cancellation and the fixed-p(y) term in the chosen off-simplex extension. E24 disambiguates the frozen-m warning. Add only x-dependent terms to the row multiplier; normalize per x.
- The self-consistent Gibbs equation characterizes interior stationarity under this setup, not a local/global minimum or convergence certificate. One normalized update is not necessarily a fixed point. E18's explicit .99 encoder versus independent fixed point remains on main. Cost alone does not rank total weights: prior mass matters, and at beta0 the exponential does not change with cost.
- L12 J_lambda=B_beta/beta only for beta>0,lambda=1/beta; endpoints separate. Rate bound has a shared r independent of the particular input. Preserve domination/finite-R scope, exact identity R_r=I+KL(m||r), and equality in the inequality iff m=r. Not every conditional must equal r.
- BA is recalled with finite Y/finite C and exact conditional-KL gap. Fixed data entropy H(Y) and the negative relevance sign give L_lambda=J_lambda+H(Y)+G_psi+lambda KL(m||r). For lambda>0 tightness needs both gaps0; at lambda0 reference mismatch is unweighted, not necessarily zero. Avoid undefined0·∞ by stating lambda0 directly as C when needed.
- Fixed-q changes to r/s may reduce gaps without changing true MI. A changing encoder changes intrinsic uncertainty too; h(.26) is a fixed-encoder floor, not the irreducible data-noise floor h(.1). No sampled-loss improvement implies population-objective or accuracy improvement.
- Gaussian example: positive coordinatewise scales, diagonal not necessarily isotropic covariance, phi-independent standard noise, shared standard-normal r. Explain parameter heads and sampled features; no Gaussian-KL or gradient derivation. This recipe does not require evaluating true MI,m,b; do not claim universal intractability.
- Distinguish population, empirical dataset, uniform minibatch and encoder-sample expectations at fixed parameters. Inference averages normalized probabilities, not logits or a mean feature. The existing note illustration may be promoted, but no new architecture/performance claim.
- P11: arbitrary finite pmfs including zeros; fair source label; JS is symmetric and finite but is not called a metric. Correct plus sign/expectation in solution;0iffP=Q,1iffdisjoint supports,maximum1possible forK>=2 and only0forK1. Observation need not identify the source wheneverP!=Q.
- P12: arbitrary dependent finite inputs; each function has its stated access. The pair suffices to compute X12 but both coordinates need not be indispensable. X0 is one common function, not maximum shared information. Preserve both DPI chains and finite chain-rule cancellation; the two-slack equality identity stays note-only.

## 5. Complete slide-level specifications

Each row inherits §3's **must** main/note/acceptance contract. The title communicates the proposed point; title wording and component choice are **prefer [judgment]**. Main content/exhibit and mathematical qualifications are **must**. Notes retain the original expanded explanations and secondary details, remapped to the appropriate descendant, plus sources in the evidence column. Structural pages keep their role and time. Exact old title trail is in §8.

### P1 — `lecture11-information-bottleneck`: 42 → 69 target pages

| Baseline ID / page / group min | Target ID / page | Proposed title / point | Min | Required main content and exhibit | Evidence |
|---|---|---|---:|---|---|
| S01 / p1 / 1 | S01 / p1 | Information Bottleneck | 1 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |
| S02 / p2 / 1 | S02 / p2 | Contents | 1 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |
| S03 / p3 / 0.5 | S03 / p3 | Task-Aware Compression | 0.5 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |
| S04 / p4 / 2 | S04a / p4 | A Label Defines Relevance | 1 | Object-flow exhibit: observed input X, representation T, chosen target Y. Explain that a representation supplies features for a predictor, not a list of model weights. | E02,E04,E22 |
| S04 / p4 / 2 | S04b / p5 | Predicting Labels Is Not Reconstructing Inputs | 1 | Two task routes from the same T: predict Y versus rebuild X. Explicitly distinguish input information I(X;T) from stored file size; retain the chosen-task scope. | E02,E04,E22 |
| S05 / p5 / 3 | S05a / p6 | The Fixed Encoder Reads Only X | 1.5 | Markov object-flow Y–X–T; q(t given x) is a conditional probability law, not necessarily a deterministic feature. Same x may yield different t. | E03,E11,E22 |
| S05 / p5 / 3 | S05b / p7 | Labels May Train the Encoder | 1.5 | Joint-law exhibit P=pq. Separate supervised parameter fitting from fixed-model sampling: training uses labels, but the resulting encoder takes only x. | E03,E11,E22 |
| S06 / p6 / 3 | S06a / p8 | One Useful Bit, One Nuisance | 1.5 | Generative toy diagram: independent fair A,N and independent E~Bern(.1), X=(A,N), Y=A xor E. Define xor and observable input/label roles without new architecture. | E05 |
| S06 / p6 / 3 | S06b / p9 | The Toy Gives Every Joint Probability | 1.5 | Equation exhibit p(x,y)=1/4 times .9 if y=a, .1 otherwise. Read one input-label pair, then normalization; no invented measurements. | E05 |
| S07 / p7 / 3 | S07a / p10 | Changing N Does Not Change the Label Posterior | 1.5 | Preserve the four conditional-probability bars with axes/values: .1,.1,.9,.9 over (a,n). Read the paired bars before the conclusion. | E05 |
| S07 / p7 / 3 | S07b / p11 | Even the Full Input Leaves Label Noise | 1.5 | Posterior equation p(Y=a given A=a,N=n)=.9. State Bayes label error .1; no encoder using X can remove this independent label noise. | E05 |
| S08 / p8 / 3 | S08a / p12 | Keeping A Halves the Input Information | 1.5 | Rate bars for T=X versus T=A: ln4 versus ln2. Recall I(X;T)=H(T) for deterministic discrete T; information units, not promised storage. | E05 |
| S08 / p8 / 3 | S08b / p13 | Both Representations Keep the Same Label Information | 1.5 | Relevance bars v,v and definition v=ln2-h(.1). Link equal relevance to the unchanged label posterior; keep all checked values. | E05 |
| S09 / p9 / 3 | S09a / p14 | The Bottleneck Pays for Rate and Rewards Relevance | 1.5 | Definition card: fixed p, beta>=0, minimize B_beta=I(X;T)-beta I(T;Y) over q. Label cost and reward with their signs. | E03,E05 |
| S09 / p9 / 3 | S09b / p15 | Zero Relevance Weight Permits Any Independent Code | 1.5 | Set beta=0 in the displayed objective; I(X;T)>=0 and independent T attains zero. A constant is one choice, not the unique minimizer. | E03,E05 |
| S10 / p10 / 3 | S10a / p16 | A Uses Less Rate Than X at Every Weight | 1.5 | Preserve four candidate cost lines and axes over beta in [0,3]. Explain identical slopes for X,A and constant ln2 difference; candidate comparison only. | E05 |
| S10 / p10 / 3 | S10b / p17 | A Beats the Constant Above the Crossing | 1.5 | Equation-led solve ln2-beta v<0; beta*=ln2/v≈1.883. Show equality at the crossing and strict inequality above; not the global IB frontier. | E05 |
| S11 / p11 / 1.5 | S11 / p18 | Processing Sets the Relevance Ceiling | 1.5 | Recall Y–X–T implies I(T;Y)<=I(X;Y); toy ceiling v attained by T=A. Distinguish information from accuracy/generalization. | E01,E05,E23 |
| S12 / p12 / 0.5 | S12 / p19 | Relevance Loss | 0.5 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |
| S13 / p13 / 2 | S13a / p20 | Recall: Best Prediction Loss Is Conditional Entropy | 1 | Recall card: normalized label predictor, minimum expected log-loss H(Y given T), attained at true posterior. Name the population law. | E04,E09,E23 |
| S13 / p13 / 2 | S13b / p21 | Compression Can Increase the Best Prediction Loss | 1 | Two optimal-predictor routes X versus T and excess H(Y given T)-H(Y given X)>=0. Not the loss of an arbitrary trained head. | E04,E09,E23 |
| S14 / p14 / 2 | S14a / p22 | The Encoder Induces a Label Posterior | 1 | Define m(t) and b(y given t) with labelled conditional-law exhibit. Restrict b to m(t)>0; zero-weight pairs are ignored. | E04 |
| S14 / p14 / 2 | S14b / p23 | Predictive KL Prices Each Input–Code Pair | 1 | Define d_q(x,t)=KL(p(Y given x)&#124;&#124;b(Y given t)) then weighted mean D_q. Compare distributions over Y, not coordinates x and t; retain support conventions. | E04 |
| S15 / p15 / 2 | S15 / p24 | Relevance Loss Equals Discarded Label Information | 2 | Qualified finite-alphabet Markov theorem D_q=I(X;Y)-I(T;Y), with equivalent excess optimal log-loss. Keep statement on main; conditional-MI equivalent remains in note. | E04 |
| S16 / p16 / 3 | S16a / p25 | Proof: Expand the Predictive KL | 1.5 | Write outer input-code weights times inner conditional-label KL; show their product equals P(x,y,t). This is the Markov step; support qualification stays visible. | E04 |
| S16 / p16 / 3 | S16b / p26 | Proof: Split One Joint Expectation | 1.5 | Rewrite the triple sum as E_P log[p(Y given X)/b(Y given T)], then split into two expectations under the same P. Do not change the averaging law. | E04 |
| S17 / p17 / 3 | S17a / p27 | Proof: Summing Out T Recovers the Input Loss | 1.5 | Collapse q rows using sum_t q=1; E_P ln p(Y given X)=-H(Y given X), one short equation chain. | E04 |
| S17 / p17 / 3 | S17b / p28 | Proof: Summing Out X Recovers the Code Loss | 1.5 | Collapse sum_x p(x,y)q(t given x)=m(t)b(y given t); E_P ln b=-H(Y given T). Keep conditional rather than unconditional entropies. | E04 |
| S18 / p18 / 2 | S18 / p29 | Proof: The Label Entropy Cancels | 2 | Unified short chain D_q=H(Y given T)-H(Y given X)=I(X;Y)-I(T;Y). Surface the common H(Y) cancellation. This closes three logical proof moves, not a new four-step proof unit. | E04 |
| S19 / p19 / 2 | S19a / p30 | Zero Average KL Preserves Each Used Posterior | 1 | Weighted nonnegative-KL equation: D_q=0 iff b(. given t)=p(. given x) for every positive-weight pair. Preserve the support condition. | E04 |
| S19 / p19 / 2 | S19b / p31 | Sufficiency Is Relative to This Label | 1 | Conditional-independence diagram Y–T–X follows from the posterior equality and original Y–X–T. It does not reconstruct X or certify other tasks. | E04 |
| S20 / p20 / 3 | S20a / p32 | Recall: Ordinary RD Fixes Its Distortion First | 1.5 | Recall information RD definition with externally fixed d and expected-distortion constraint. No operational coding theorem or achievability proof here. | E04,E23 |
| S20 / p20 / 3 | S20b / p33 | IB Has a Rate–Distortion Form | 1.5 | Substitute I(T;Y)=I(X;Y)-D_q into B_beta. Identify I(X;T)+beta D_q and the q-independent constant; same form, not a new coding theorem. | E04,E23 |
| S21 / p21 / 2 | S21 / p34 | Changing the Encoder Changes Its Distortion | 2 | Dependency flow q→m,b→d_q→D_q; contrast externally fixed RD cost. Task Y is fixed but representatives and predictive mismatch are not. | E04,E17 |
| S22 / p22 / 2.5 | S22a / p35 | Keeping A Preserves Every Label Posterior | 1.25 | Toy posterior exhibit .1/.9 for T=A; d_q=0 on every used pair, D_q=0, H(Y given A)=h(.1). | E05 |
| S22 / p22 / 2.5 | S22b / p36 | Nuisance and Constant Codes Lose the Same Relevance | 1.25 | Two labelled toy cases T=N and constant: posterior .5, d_q=v, D_q=v and H(Y given N)=ln2. Do not imply A is the only possible sufficient encoder. | E05 |
| S23 / p23 / 0.5 | S23 / p37 | Encoder Self-Consistency | 0.5 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |
| S24 / p24 / 2 | S24a / p38 | Only the Positive Encoder Entries Vary | 1 | Scope/constraint exhibit: finite alphabets, fixed positive p, beta>=0; variable q>0 with unit row sums. Induced m,a,b are not independent optimization variables. | E06 |
| S24 / p24 / 2 | S24b / p39 | One Multiplier Enforces Each Encoder Row | 1 | Lagrangian B_beta plus sum_x lambda(x)(sum_t q-1). Explain one constraint per x; boundary points and their KKT conditions excluded. | E06 |
| S25 / p25 / 2 | S25a / p40 | Marginal and Joint Laws Follow q | 1 | Two labelled equations m(t)=sum_x p(x)q and a(y,t)=sum_x p(x,y)q; expose derivatives p(x),p(x,y). | E06 |
| S25 / p25 / 2 | S25b / p41 | The Posterior Moves With Its Numerator and Denominator | 1 | b=a/m dependency diagram, recalling m>0. Differentiate through both induced laws; never treat m,a,b as fixed during the objective derivation. | E06 |
| S26 / p26 / 2 | S26 / p42 | Interior Stationarity Gives Soft Assignment | 2 | Keep full finite-positive stationary-encoder theorem and normalized q=m exp(-beta d_q)/Z with its per-x Z. Same-q self-consistency and no minimum certificate remain on main; shorten phrasing without deleting assumptions. | E03,E06,E17 |
| S27 / p27 / 1 | S27 / p43 | Proof Route: Differentiate, Constrain, Normalize | 1 | Target Gibbs form followed by four short step labels: rate derivative, relevance derivative, row multiplier, predictive KL and normalization. Dependencies travel with q; no extra proof step introduced. | E06 |
| S28a / p28 / 2 | S28a1 / p44 | Proof 1: Expand the Rate Ratio | 1 | Write I(X;T)=sum p q ln(q/m), then split the logarithm into direct-q and marginal terms. | E06 |
| S28a / p28 / 2 | S28a2 / p45 | Proof 1: Collect the Marginal Term | 1 | Sum_x p q=m turns the second term into sum_t m ln m. Emphasize two dependencies before differentiating; keep the exact expanded objective. | E06 |
| S28b / p29 / 2 | S28b1 / p46 | Proof 1: Differentiate Both Dependencies | 1 | Two derivative lines: direct q term p(x)(ln q+1), marginal term p(x)(ln m+1). Read the chain-rule multiplier explicitly. | E06,E24 |
| S28b / p29 / 2 | S28b2 / p47 | Proof 1: The Extra Ones Cancel | 1 | Subtract to obtain p(x)ln(q/m). Any frozen-m warning must specify freezing inside the expanded sum m ln m; the distinct ratio-freezing nuance stays in the note, not an overbroad claim. | E06,E24 |
| S29a / p30 / 2 | S29a1 / p48 | Proof 2: Express Relevance Through the Induced Joint | 1 | I(T;Y)=sum a ln[a/(m p(y))]; identify a,m as moving and p(y) as fixed. | E06 |
| S29a / p30 / 2 | S29a2 / p49 | Proof 2: Separate the Three Terms | 1 | Expand sum a ln a - sum m ln m - sum a ln p(y). Recall derivatives of a,m; retain the fixed-marginal term in the off-simplex extension. | E06 |
| S29b / p31 / 2 | S29b1 / p50 | Proof 2: Apply the Chain Rule to Every Term | 1 | Differentiate the three expanded terms. Break the long expression into at most three semantic lines; no omission of the last sum. | E06 |
| S29b / p31 / 2 | S29b2 / p51 | Proof 2: Cancel and Form the Posterior Ratio | 1 | Use sum_y p(x,y)=p(x), p(x,y)=p(x)p(y given x), a/m=b to obtain p(x)sum_y p(y given x)ln[b/p(y)]. | E06 |
| S30 / p32 / 3 | S30a / p52 | Proof 3: Add the Row Multiplier | 1.5 | Combine the two proven derivatives and lambda(x)=0 stationarity equation, with the weighted terms identified. The row multiplier is constant over t, not x. | E06 |
| S30 / p32 / 3 | S30b / p53 | Proof 3: Divide by the Positive Input Mass | 1.5 | Divide by p(x)>0 and define c(x)=lambda(x)/p(x). Preserve signs in ln(q/m)-beta sum p(y given x)ln[b/p(y)]+c(x)=0. | E06 |
| S31 / p33 / 4 | S31a / p54 | Proof 4: Insert the Input Label Posterior | 2 | Add/subtract ln p(y given x) inside the relevance ratio; obtain KL(p(Y given x)&#124;&#124;p(Y))-d_q(x,t). Abstract split before substitution. | E06 |
| S31 / p33 / 4 | S31b / p55 | Proof 4: Absorb Only the Input-Only Term | 2 | Substitute into stationarity; isolate ln(q/m)=-beta d_q plus an x-only bracket. Keep the bracket distinct from d_q; it joins the row multiplier. | E06 |
| S32 / p34 / 3 | S32a / p56 | Proof 4: Exponentiate the Stationary Relation | 1.5 | Exponentiate to show m(t), exp(-beta d_q), and a common row factor. Larger mismatch lowers the exponential factor for beta>0, not necessarily total weight across unequal m. | E06,E24 |
| S32 / p34 / 3 | S32b / p57 | Proof 4: Normalize Each Encoder Row | 1.5 | Sum over t to identify Z(x), then final q=m exp(-beta d_q)/Z. Show normalization and per-x dependence; no single update asserted to be stationary. | E06,E24 |
| S33 / p35 / 3 | S33a / p58 | The Encoder Determines Its Representatives | 1.5 | From q calculate m and b through a; labelled object-flow with the exact induced-law equations. | E06 |
| S33 / p35 / 3 | S33b / p59 | The Assignment Must Agree With Its Own Representatives | 1.5 | Close the q↔m,b dependency loop with Gibbs form. All three equations are simultaneous self-consistency, not three independent solutions or a convergence theorem. | E06 |
| S34 / p36 / 1 | S34 / p60 | Proof Recap: Keep the Dependencies | 1 | One labelled, at-most-three-row algebraic chain from the derivatives through row stationarity to normalized q. Use already defined symbols to avoid long repeated operands; scope finite/positive/interior visible. Not the four-item outline again. | E06 |
| S35 / p37 / 3 | S35a / p61 | Assignment Odds Compare Mass and Predictive Mismatch | 1.5 | Divide two Gibbs weights to cancel Z; display mass ratio times exp(-beta mismatch difference). Read both factors; comparison is not cost alone. | E05,E06 |
| S35 / p37 / 3 | S35b / p62 | The Toy Odds Favor the Matching Label Posterior | 1.5 | Given equal m and b from T=A, input a=1 gives odds exp(beta·.8 ln9)≈exp(1.758 beta). Show the substitution; one update from stipulated representatives, not a stationary solution. | E05,E06 |
| S36 / p38 / 1.5 | S36a / p63 | An Update, a Stationary Point, and a Minimum Differ | 0.75 | Three concise definitions: normalized update; self-consistent stationary encoder; global minimizer (interior implies stationary). No convergence/local-minimum certificate. | E06,E18 |
| S36 / p38 / 1.5 | S36b / p64 | An Independent Fixed Point Can Be Worse | 0.75 | Explicit toy counterexample at beta4: independent uniform T has B4=0, encoder q(T=A given X)=.99 has B4≈-.7662. Both positive; this refutes global optimality, not every fixed point. | E06,E18 |
| S37 / p39 / 0.5 | S37 / p65 | What Compression Keeps | 0.5 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |
| S38 / p40 / 3.5 | S38a / p66 | A Preserves the Best Label Prediction | 1.75 | Toy input-to-A grouping exhibit with label posteriors .1/.9. Bayes error .1 matches use of the full X; this is chosen-label sufficiency. | E05 |
| S38 / p40 / 3.5 | S38b / p67 | The Same Code Cannot Recover the Nuisance | 1.75 | Use the grouping to show N remains fair given A: error1/2 and H(X given A)=ln2. Task-specific information compression, not stored-weight quantization. | E05 |
| S39 / p41 / 3 | S39 / p68 | Task, Distortion, Encoder | 3 | Single closing synthesis flow: chosen Y→predictive KL→self-consistent assignment. Preserve exact relevance-loss identity, finite-interior stationarity caveat and motivation for tractable m,b approximations. No second global recap. | E01,E04,E06,E22 |
| S40 / p42 / 1 | S40 / p69 | Questions? | 1 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |

### P2 — `lecture12-supervised-vib`: 38 → 65 target pages

| Baseline ID / page / group min | Target ID / page | Proposed title / point | Min | Required main content and exhibit | Evidence |
|---|---|---|---:|---|---|
| S01 / p1 / 1 | S01 / p1 | Supervised Variational Information Bottleneck | 1 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |
| S02 / p2 / 1 | S02 / p2 | Contents | 1 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |
| S03 / p3 / 0.5 | S03 / p3 | A Supervised Bottleneck | 0.5 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |
| S04 / p4 / 2 | S04a / p4 | A Supervised Task Needs a Label Predictor | 1 | Observed training pair (x,y)→feature representation→normalized label probabilities. Explain input, target, encoder parameters phi and prediction-head parameters psi before using VIB losses. | E07,E11,E22 |
| S04 / p4 / 2 | S04b / p5 | A Stochastic Encoder Supplies Random Features | 1 | Original equation-faithful flow q_phi(t given x)→sample t→s_psi(y given t). Same x may give different codes; main idea is predictive compression, not input reconstruction. Spell out variational information bottleneck. | E07,E11,E22 |
| S05 / p5 / 2 | S05a / p6 | Fix the Encoder Before Evaluating Information | 1 | Joint law P_phi=p(x,y)q_phi(t given x); distinguish fixed-model identities from label-informed parameter fitting. Encoder takes x only. | E08,E11 |
| S05 / p5 / 2 | S05b / p7 | The Joint Law Determines Two Induced Laws | 1 | m_phi and b_phi equations with labelled marginal/posterior roles and m_phi>0 condition. Sums become integrals in the qualified continuous setting in notes. | E08,E11 |
| S06 / p6 / 2 | S06a / p8 | Rate Needs the Aggregate Code Distribution | 1 | Dependency exhibit I_phi(X;T)→m_phi→shared tractable reference r. m_phi mixes over inputs; this is generally hard for neural encoders, not universally intractable. | E07,E22,E24 |
| S06 / p6 / 2 | S06b / p9 | Relevance Needs the True Label Posterior | 1 | I_phi(T;Y)→b_phi→normalized classifier s_psi. Clarify that the classifier approximates a conditional label law and r approximates a code marginal; no interchangeable roles. | E07,E22,E24 |
| S07 / p7 / 3 | S07a / p10 | Positive Rescaling Preserves the Minimizers | 1.5 | B_beta and division by beta>0 yield J_lambda=lambda I(X;T)-I(T;Y), lambda=1/beta. Keep both minimization signs and source convention. | E10 |
| S07 / p7 / 3 | S07b / p11 | The Two Weights Have Opposite Roles | 1.5 | Labelled objective terms: beta increases relevance reward; lambda increases rate cost. Treat beta0 and lambda0 separately, not reciprocals at zero. | E10 |
| S08 / p8 / 2 | S08 / p12 | A Larger Weight Makes Each Nat Cost More | 2 | Preserve coefficient bars for lambda .5 and1.5; rate coefficient increases while relevance coefficient stays1. No claim every optimizer step lowers rate. | E10 |
| S09 / p9 / 2.5 | S09a / p13 | Add Independent Encoder Noise to the Useful Bit | 1.25 | Recall independent A,N,E toy, then B~Bern(.2), T=A xor B. Separate data-label noise E from encoder noise B; show mismatch probability .26. | E05,E12 |
| S09 / p9 / 2.5 | S09b / p14 | Encoder Noise Reduces Both Rate and Relevance Here | 1.25 | Two readable paired bar comparisons T=A versus noisy T: rates .693147/.192745 and relevances .368064/.120090. Keep entropy formulas and nats; illustrative fixed laws, not a training result. | E05,E12 |
| S10 / p10 / 0.5 | S10 / p15 | Two Tractable Bounds | 0.5 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |
| S11 / p11 / 2 | S11a / p16 | Each Input Has Its Own Code Distribution | 1 | Show the two stipulated Gaussian conditionals and their equal input weights. Key names t/density/conditional curves; original illustration, not Alemi data. | E08,E19 |
| S11 / p11 / 2 | S11b / p17 | One Reference Is Compared With the Aggregate | 1 | Show mixture m_phi and shared r on the same density scale; conditional curves may be muted only if legible. Explain aggregate versus per-input distribution before the bound. Preserve all curve provenance/checks. | E08,E19 |
| S12 / p12 / 3 | S12a / p18 | Define a Shared-Reference Rate Penalty | 1.5 | Define R_r=E_X KL(q_phi(. given X)&#124;&#124;r). State common r, domination and finite R_r; finite-alphabet support version visible, general measure details in note. | E08,E20 |
| S12 / p12 / 3 | S12b / p19 | The Rate Penalty Has an Exact Marginal Gap | 1.5 | Theorem: fixed p,q, shared r and preceding finite/domination scope stated on this page too; R_r=I_phi(X;T)+KL(m_phi&#124;&#124;r)>=I_phi. Equality in the inequality iff m_phi=r, not each conditional=r. | E08,E20 |
| S13 / p13 / 3 | S13a / p20 | Proof: Split the Ratio Through the Aggregate | 1.5 | Pointwise ln(q/r)=ln(q/m)+ln(m/r) on joint support. Name all three laws and why logs are defined. | E08 |
| S13 / p13 / 3 | S13b / p21 | Proof: Average Under the Same Joint Law | 1.5 | Average the split under p(x)q_phi(t given x); identify first term as MI and leave the second expectation labelled. No change of measure. | E08 |
| S14 / p14 / 3 | S14a / p22 | Proof: Sum Out the Input | 1.5 | The second log depends only on t; collapse sum_x p q to m_phi, with a short semantic equation chain. | E08 |
| S14 / p14 / 3 | S14b / p23 | Proof: The Remaining Term Is a Nonnegative KL | 1.5 | Recognize KL(m_phi&#124;&#124;r), finish the exact identity and Gibbs inequality/equality. Three logical moves across four readable frames: split, average, collapse/recognize; no redundant proof outline. | E08 |
| S15 / p15 / 2 | S15a / p24 | Matching the Aggregate Makes the Bound Tight | 1 | Noisy-bit conditional bars remain different while their mixture equals shared uniform r. Tight bound still has positive rate .192745. | E08,E12 |
| S15 / p15 / 2 | S15b / p25 | Matching Every Conditional Would Force Zero Rate | 1 | Contrast fresh independent fair T: each conditional equals r, so rate0. Preserve checked bars; this is stronger than aggregate matching. | E08,E12 |
| S16 / p16 / 3 | S16 / p26 | A Mismatched Reference Inflates the Bound | 3 | Preserve rate/bound bar exhibit .192745/.336586 with gap .143841, uniform m and r(T=1)=.75. Explain axes/units and fixed encoder before reading the difference. | E12 |
| S17 / p17 / 2 | S17a / p27 | A Per-Input Reference Can Erase the Penalty | 1 | Forbidden replacement r(t given x)=q_phi(t given x) makes every conditional KL zero. State why it is outside the shared-reference theorem. | E08,E12 |
| S17 / p17 / 2 | S17b / p28 | The Encoder Can Still Carry Information | 1 | Same noisy-bit encoder has positive MI .192745 despite that zero quantity. A shared learned r is allowed; an x-dependent copy is not this rate bound. | E08,E12 |
| S18 / p18 / 3 | S18a / p29 | Recall: Prediction Loss Contains a Conditional KL Gap | 1.5 | Finite Y and finite C; state C=H_phi(Y given T)+G_psi with the exact weighted conditional-KL definition. Recall, do not re-prove BA. | E09,E23 |
| S18 / p18 / 3 | S18b / p30 | Recall: The Same Gap Gives the Relevance Bound | 1.5 | Use I_phi(T;Y)=H(Y)-H_phi(Y given T)>=H(Y)-C. Equality iff s_psi=b_phi m_phi-a.s.; population loss, not one training average. | E09,E23 |
| S19 / p19 / 2.5 | S19a / p31 | The Fixed Code Has a True Label Posterior | 1.25 | Noisy-bit posterior .74/.26 versus classifier .6/.4; define which is true and which is fitted. Best achievable loss for this fixed encoder is h(.26). | E12,E24 |
| S19 / p19 / 2.5 | S19b / p32 | A Classifier Can Close Only Its Mismatch Gap | 1.25 | Preserve intrinsic/mismatch CE bars .573057+.043190=.616247. Qualify fixed encoder: .26 contains label and encoder noise; changing q can change the intrinsic term. | E12,E24 |
| S20 / p20 / 0.5 | S20 / p33 | The Supervised Objective | 0.5 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |
| S21 / p21 / 3 | S21a / p34 | First Bound the Positively Weighted Rate | 1.5 | J_lambda=lambda I-rate minus relevance; lambda>=0 permits replacing I-rate by R_r. Keep precise inequality and term roles. | E10 |
| S21 / p21 / 3 | S21b / p35 | Negating the Relevance Bound Reverses Its Direction | 1.5 | Insert I-relevance>=H(Y)-C with the negative sign; conclude J_lambda<=C+lambda R_r-H(Y). Label H(Y) as a fixed data-law constant. | E10 |
| S22 / p22 / 4 | S22a / p36 | Substitute Both Exact Gap Identities | 2 | Define L_lambda=C+lambda R_r; substitute C=H_cond+G and R_r=I_rate+KL. Keep all terms but split long operands into at most three semantic lines. | E08,E09,E10 |
| S22 / p22 / 4 | S22b / p37 | The Surrogate Is the Objective Plus Two Gaps | 2 | Collect J_lambda+H(Y)+G_psi+lambda KL(m_phi&#124;&#124;r). State finite quantities, lambda>=0; tightness for lambda>0 needs both gaps zero, lambda0 only predictor gap. | E08,E09,E10 |
| S23 / p23 / 2 | S23 / p38 | A Smaller Surrogate Need Not Mean a Smaller Objective | 2 | Gap schematic and fixed-q distinction: fitting s or r changes gaps only; changing q moves true objective and gaps. Not an equivalent optimization over restricted families. | E10,E12 |
| S24 / p24 / 3 | S24 / p39 | The Toy Separates the Objective and Both Gaps | 3 | Preserve labelled stacked bar at lambda .5: .669429+.043190+.071921=.784539, total gap .115110. Read components before total; fixed law, not training trace. | E12 |
| S25 / p25 / 2 | S25 / p40 | Closing Both Approximation Gaps Leaves the Encoder Unchanged | 2 | Preserve three loss bars .784539→.712619→.669429 as r becomes uniform then s becomes .74. Rate/relevance stay .192745/.120090; bars compare surrogate loss only. | E12 |
| S26 / p26 / 2 | S26a / p41 | Zero Rate Weight Leaves Expected Classification Loss | 1 | Set lambda0: L0=C=E_data E_code[-ln s]. Stochastic classifier, not automatically a deterministic model. | E10 |
| S26 / p26 / 2 | S26b / p42 | A Positive Weight Adds a Shared-Reference Penalty | 1 | CE plus lambda E_X KL(q&#124;&#124;r); conditional pull versus aggregate tightness. Zero weight does not force reference mismatch to vanish. | E10 |
| S27 / p27 / 3 | S27a / p43 | Read the Prediction Term From the Sampling Process | 1.5 | Data pair→code sample→label probability→negative log-loss; define the nested expectation and which law each average uses. | E07,E10,E11 |
| S27 / p27 / 3 | S27b / p44 | Supervised VIB Adds a Nonnegative Rate Penalty | 1.5 | Formal minimizing objective C+lambda R_r with expanded terms in readable equation steps, lambda>=0. Train phi,psi and optionally a shared r; never subtract the KL penalty. | E07,E10,E11 |
| S28 / p28 / 3 | S28a / p45 | A Fixed Dataset Replaces the Data Average | 1.5 | Show empirical sum over observed (x_i,y_i), retaining expected code loss and per-input KL. Population law versus empirical distribution labelled. | E11 |
| S28 / p28 / 3 | S28b / p46 | A Uniform Minibatch Estimates That Empirical Objective | 1.5 | Dataset→uniform sample of indices→batch mean exhibit at fixed parameters. This estimates the dataset objective, not an automatic unseen-data guarantee. | E11 |
| S29 / p29 / 2.5 | S29a / p47 | One Code Draw Gives One Classification Loss | 1.25 | For a fixed example and parameters draw t_i~q_phi(. given x_i), compute ell_i=-ln s_psi(y_i given t_i). Specify independent draws as the recipe. | E11 |
| S29 / p29 / 2.5 | S29b / p48 | Averaging Over Code Draws Recovers the Expected Loss | 1.25 | Conditional expectation identity for ell_i and unbiased empirical CE mean. One realization is neither a certified MI bound nor guaranteed descent; no gradient-unbiasedness proof. | E11 |
| S30 / p30 / 0.5 | S30 / p49 | A Stochastic Classifier | 0.5 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |
| S31 / p31 / 4 | S31a / p50 | The Encoder Outputs Distribution Parameters | 1.5 | Neural input x→two output vectors mu_phi(x), positive sigma_phi(x). Define coordinatewise mean/scale and diagonal covariance, not one isotropic variance. | E07,E11,E22 |
| S31 / p31 / 4 | S31b / p51 | Independent Noise Turns Those Parameters Into a Code | 1.5 | Sampling exhibit epsilon~N(0,I), t=mu+sigma elementwise epsilon. Explain elementwise operation and noise law independent of phi; identity only, no pathwise-gradient derivation. | E07,E11,E22 |
| S31 / p31 / 4 | S31c / p52 | The Sampled Code Has the Stated Gaussian Law | 1 | State q_phi=N(mu,diag sigma²), shared r=N(0,I). A Gaussian reference alone does not give closed-form KL for an arbitrary encoder; no Gaussian-KL derivation. | E07,E11,E22 |
| S32 / p32 / 4 | S32a / p53 | The Label Enters the Classification-Loss Path | 2 | Original computational diagram focused on x→encoder→sample→classifier→CE with y entering only loss. Distinguish logits/normalized label probabilities if shown. | E11,E22 |
| S32 / p32 / 4 | S32b / p54 | The Reference Adds a Second Path to the Same Encoder | 2 | Add q parameters→KL to shared r→lambda weight, sum with CE. Both paths affect phi; classifier psi affects CE. No labels supplied to test-time encoder, no new gradient formula. | E11,E22 |
| S33 / p33 / 4 | S33a / p55 | Training First Draws Data and Code Noise | 1.5 | Recipe steps1–2 only: minibatch pairs, independent noise, sampled features. Object-flow distinguishes observed labels and random codes. | E11,E24 |
| S33 / p33 / 4 | S33b / p56 | Training Computes a Sampled Surrogate | 1.5 | Recipe steps3–4: per-example CE and conditional KL, then batch mean CE+lambda KL. Stated Gaussian pair has tractable KL; do not derive it here. | E11,E24 |
| S33 / p33 / 4 | S33c / p57 | One Update Uses That Loss, Not Exact MI | 1 | Recipe step5 updates phi,psi. This recipe does not require computing true MI,m_phi,b_phi; a lower sampled loss is not a population guarantee. No optimizer catalogue. | E11,E24 |
| S34 / p34 / 4 | S34a / p58 | Prediction Integrates Out the Random Code | 1.5 | At inference x is available, y is not: exact model probability E_q s_psi(y given T). Classifier output is a normalized label distribution, not a code reconstruction. | E11,E12 |
| S34 / p34 / 4 | S34b / p59 | Repeated Code Samples Approximate That Probability | 1.5 | IID code samples and mean of their probability vectors. Same fixed model; M controls Monte Carlo approximation, not a new training objective. | E11,E12 |
| S34 / p34 / 4 | S34c / p60 | Average Probabilities, Not Logits or Mean Features | 1 | Preserve the distinction from s(y given mu) and averaged logits. May promote existing note toy .8·.6+.2·.4=.56 as the exhibit; .560522 logit calculation can stay note-only, not new theorem depth. | E11,E12 |
| S35 / p35 / 2.5 | S35a / p61 | A Discrete Deterministic Code Has Entropy Rate | 1.25 | Recall I(X;T)=H(T) for deterministic discrete T; toy T=X=(A,N) gives ln4. Dimension alone did not supply this value. | E01,E11,E23 |
| S35 / p35 / 2.5 | S35b / p62 | One Continuous Coordinate Can Carry Infinite Information | 1.25 | Retain the existing non-atomic X,T=X example with I=∞; no new proof. Differential entropy is not a universal substitute for discrete H. No information-plane unit. | E01,E11,E23 |
| S36 / p36 / 2 | S36 / p63 | The Prediction Target Determines What the Code Must Keep | 2 | One compact comparison of label prediction versus input reconstruction: target, loss role and retained detail. Label classifier, not an unexplained generative decoder. No VAE/ELBO unit. | E07,E11 |
| S37 / p37 / 3 | S37 / p64 | Rate, Prediction, Two Gaps | 3 | One closing algebraic synthesis L=J+H(Y)+predictor gap+weighted reference gap, at most three readable rows using already defined symbols. Keep fixed-population and empirical-estimation distinction plus no test-accuracy guarantee. | E08,E09,E10,E11 |
| S38 / p38 / 1 | S38 / p65 | Questions? | 1 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |

### P3 — `problems11-js-information`: 22 → 33 target pages

| Baseline ID / page / group min | Target ID / page | Proposed title / point | Min | Required main content and exhibit | Evidence |
|---|---|---|---:|---|---|
| S01 / p1 / 0.5 | S01 / p1 | JS Divergence as Information | 0.5 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |
| S02 / p2 / 0.5 | S02 / p2 | Contents | 0.5 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |
| S03 / p3 / 0.5 | S03 / p3 | Mixture Sampling | 0.5 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |
| S04 / p4 / 2 | S04a / p4 | Two Laws Share One Alphabet | 0.75 | First verbatim question fragment defines P,Q on {1,…,K}. Label distributions versus their possible observations; preserve original setup wording and provenance. | E13 |
| S04 / p4 / 2 | S04b / p5 | A Fair Label Chooses Which Law Generates X | 0.75 | Remaining verbatim Bernoulli Z and X-given-Z clauses, with Z=1→P and Z=0→Q. Emphasize these roles without changing quotation text. | E13 |
| S04 / p4 / 2 | S04c / p6 | The Experiment Draws a Label, Then an Observation | 0.5 | Original sampling-tree exhibit only, interpreting the preceding quotation. Observing X does not reveal Z automatically; no answer to part(a) yet. | E13 |
| S05a / p5 / 1 | S05a1 / p7 | The Question Defines the Mixture R | 0.5 | Verbatim first fragment introducing R=(P+Q)/2 on the same alphabet. Visual law-combination exhibit; no added assumptions inside the quote. | E13 |
| S05a / p5 / 1 | S05a2 / p8 | Averaging the Two PMFs Gives Another PMF | 0.5 | Remaining verbatim component formula R(i) plus separate instructor normalization check R>=0,sum R=1. Keep quote and explanation distinct. | E13 |
| S05b / p6 / 1 | S05b1 / p9 | JS Averages Two KLs to the Same Mixture | 0.5 | Verbatim JS definition and two equally weighted component-to-mixture arrows. Spell out Jensen–Shannon if naming the acronym; do not call it a metric. | E13 |
| S05b / p6 / 1 | S05b2 / p10 | The Mixture Makes Both Component KLs Finite | 0.5 | Retain original symmetry sentence, then separate convention/support explanation R>=P/2,Q/2 and zero terms. Symmetry is not a triangle-inequality claim. | E13 |
| S06 / p7 / 2 | S06 / p11 | Work: Find the Law of X | 2 | Retain verbatim part(a),5points, same task/hint and uninterrupted2-minute work pause. Semantic emphasis within the quotation; no solution before this pause ends. | E13 |
| S07 / p8 / 2 | S07a / p12 | Condition on Which Component Was Selected | 1 | Law-of-total-probability equation for p_X(i) with two labelled branches and fair label weights. | E13 |
| S07 / p8 / 2 | S07b / p13 | The Marginal Law Is the Given Mixture | 1 | Simplify to p_X=.5P+.5Q=R; explicit answer to(a). p_X=R does not imply X independent of Z. | E13 |
| S08 / p9 / 0.5 | S08 / p14 | Label Information | 0.5 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |
| S09 / p10 / 5 | S09 / p15 | Work: Express JS Through Label Information | 5 | Retain verbatim part(b),10points and joint-law restatement; uninterrupted5-minute work. Keep hint separate from quote; do not display the final identity yet. | E13 |
| S10 / p11 / 3 | S10a / p16 | Recall: MI Compares Joint and Product Laws | 1.5 | Self-contained MI-as-KL recall over positive joint support; identify p_X=R and p_Z. Do not use undefined zero ratios. | E13,E23 |
| S10 / p11 / 3 | S10b / p17 | Proof: Each Ratio Compares a Component to R | 1.5 | Cancel p_Z in the ratio, then group by z to obtain a weighted conditional KL. Keep expectation over Z, not a bare conditional-KL shorthand. | E13,E23 |
| S11 / p12 / 3 | S11a / p18 | Proof: Insert the Two Component Laws | 1.5 | From the weighted conditional KL insert z=1 law P and z=0 law Q, both weight1/2. Both terms have positive signs. | E13 |
| S11 / p12 / 3 | S11b / p19 | The Two KL Terms Are Exactly JS | 1.5 | Recognize the definition and state answer JS(P&#124;&#124;Q)=I(X;Z). No assertion that X always determines its source label. | E13 |
| S12 / p13 / 2 | S12a / p20 | The Label-Conditioned Entropy Averages Two Laws | 1 | Recall H(X given Z)=.5H(P)+.5H(Q) from the sampling branches; finite alphabet. | E13,E23 |
| S12 / p13 / 2 | S12b / p21 | Mixing Adds Exactly the Label Information | 1 | H(R)-.5[H(P)+H(Q)]=I(X;Z)=JS. Short equation exhibit; source of entropy gain is uncertainty about the component. | E13,E23 |
| S13 / p14 / 1 | S13a / p22 | An Observation Updates the Label Posterior | 0.5 | Bayes posterior P(Z=1 given X=x)=P(x)/(P(x)+Q(x)) for R(x)>0. Read probability of source, not of observation. | E13 |
| S13 / p14 / 1 | S13b / p23 | Zero JS Means the Two Component Laws Agree | 0.5 | Two-case exhibit: P=Q gives posterior1/2 and independence; P!=Q changes a positive-probability posterior and JS>0. Partial information is not complete identification. | E13 |
| S14 / p15 / 0.5 | S14 / p24 | Maximum and Meaning | 0.5 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |
| S15 / p16 / 4 | S15 / p25 | Work: How Large Can JS Be? | 4 | Preserve full part(c),hint,10points and uninterrupted4-minute pause. Working K>=2 is visibly ours. Upper bound and attaining example are tasks, not yet answers. | E13 |
| S16 / p17 / 2 | S16a / p26 | Recall: A Fair Binary Label Has One Bit | 1 | Recall H(Z)=1 and nonnegative H(Z given X), with zero iff label is a function of X. These are the only facts needed for the cap. | E13,E23 |
| S16 / p17 / 2 | S16b / p27 | At Most One Bit Can Be Learned About That Label | 1 | JS=H(Z)-H(Z given X)<=1 bit, explicit bound. Label entropy sets the cap, not K. | E13,E23 |
| S17 / p18 / 2 | S17 / p28 | Disjoint Supports Attain One Bit | 2 | Point-mass exhibit P=delta1,Q=delta2, K>=2, posterior0/1 and H(Z given X)=0. State maximum1bit and show it is attained. | E13 |
| S18 / p19 / 1.5 | S18 / p29 | Both Endpoints Have Exact Conditions | 1.5 | Compact endpoint table:0 iff P=Q;1 iff disjoint supports, possible for K>=2;K1only0. Respect table-row element cost, no extra highlight stack. | E13 |
| S19 / p20 / 3 | S19a / p30 | Overlapping Laws Give an Uncertain Source Posterior | 1.5 | Instructor-only two-outcome law/posterior table: P=(.75,.25),Q swapped,Runiform,posteriors .75/.25. No empirical performance claim. | E13 |
| S19 / p20 / 3 | S19b / p31 | This Overlap Leaves About 0.189 Bits of Source Information | 1.5 | Compute 1-h2(.25)=.188722bits with retained entropy .811278. Explain neither0nor1; optional .75 Bayes accuracy stays explicitly example-specific. | E13 |
| S20 / p21 / 2 | S20 / p32 | JS Measures Information About the Source Label | 2 | Single closing sampling/uncertainty flow: fair label1bit→observation→remaining H(Z given X), removed amount JS. Identical/disjoint/intermediate cases; no new GAN material. | E13 |
| S21 / p22 / 1 | S21 / p33 | Questions? | 1 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |

### P4 — `problems12-processing-representations`: 21 → 32 target pages

| Baseline ID / page / group min | Target ID / page | Proposed title / point | Min | Required main content and exhibit | Evidence |
|---|---|---|---:|---|---|
| S01 / p1 / 0.5 | S01 / p1 | Processing and Representations | 0.5 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |
| S02 / p2 / 0.5 | S02 / p2 | Contents | 0.5 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |
| S03 / p3 / 0.5 | S03 / p3 | Processing Both Variables | 0.5 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |
| S04 / p4 / 2 | S04a / p4 | Part (a): Each Variable Has Its Own Function | 1 | First verbatim part(a) fragment defines X1,X2 and Y1=F(X1),Y2=G(X2). Diagram the local inputs, not a reversed Markov chain. | E14 |
| S04 / p4 / 2 | S04b / p5 | Part (a): Compare Information Before and After Processing | 1 | Remaining verbatim prove-that inequality and separate finite-alphabet working scope. State problem, not proof; all historical wording/provenance retained. | E14 |
| S05 / p5 / 1.5 | S05a / p6 | Recall: One Markov Step Cannot Increase MI | 0.75 | Recall A→B→C and I(A;C)<=I(A;B), conditional-independence interpretation on main. | E14,E23 |
| S05 / p5 / 1.5 | S05b / p7 | A Deterministic Function Is a Processing Step | 0.75 | For any joint(A,B), C=f(B) gives the chain. Show the two separate local maps here; no independence assumed. | E14,E23 |
| S06 / p6 / 5 | S06 / p8 | Work: Find a Two-Step Chain | 5 | Same givens/target and task naming both chains; uninterrupted5-minute work before the solution. | E14 |
| S07 / p7 / 2 | S07a / p9 | Proof: Identify the First Markov Chain | 1 | X2→X1→Y1 because Y1=F(X1) is fixed given X1. Explicitly reject the generally false reversed chain X1→Y1→X2. | E14 |
| S07 / p7 / 2 | S07b / p10 | Proof: Apply DPI and Symmetry | 1 | I(X2;X1)>=I(X2;Y1), then rewrite as I(X1;X2)>=I(Y1;X2). Short labelled chain. | E14 |
| S08 / p8 / 2 | S08a / p11 | Proof: Identify the Second Markov Chain | 1 | Hold Y1 while processing X2: Y1→X2→Y2 because G uses only X2. | E14 |
| S08 / p8 / 2 | S08b / p12 | Proof: Combine the Two Processing Steps | 1 | Second DPI plus first step yields I(X1;X2)>=I(Y1;X2)>=I(Y1;Y2). Explicit answer to(a). | E14 |
| S09 / p9 / 1 | S09 / p13 | Independence Was Never Required | 1 | Local-map diagram for any joint law; independence merely makes both MI sides0. Proof used deterministic access restrictions, not independent inputs. | E14 |
| S10 / p10 / 0.5 | S10 / p14 | Shared Deterministic Information | 0.5 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |
| S11 / p11 / 2 | S11a / p15 | Part (b): One Common Function and One Pair Function | 1 | Verbatim givens X0=F(X1)=G(X2),X12=R(X1,X2). Keep the exam heading and discrete-variable scope. | E14 |
| S11 / p11 / 2 | S11b / p16 | Part (b): Bound Their Combined Entropies | 1 | Remaining verbatim target inequality and use-previous-part instruction; our finite-alphabet condition separate from historical text. | E14 |
| S12 / p12 / 1.5 | S12a / p17 | Either Side Alone Computes the Common Function | 0.75 | Two routes to the same X0; may be a constant and need not contain all shared information. No maximum-common-information claim. | E14,E17 |
| S12 / p12 / 1.5 | S12b / p18 | The Pair Suffices to Compute X12 | 0.75 | Pair→R→X12 diagram. Sufficiency of the pair does not mean both coordinates are indispensable; arbitrary R is allowed. | E14,E17 |
| S13 / p13 / 5 | S13 / p19 | Work: Combine Two Upper Bounds | 5 | Same target, finite-law assumptions and suggested tools. Uninterrupted5-minute work before answers; no extra assigned gap-identity subproblem. | E14 |
| S14 / p14 / 2 | S14a / p20 | Proof: Appending a Pair Function Adds No Entropy | 1 | Use X12=R(X1,X2) to write H(pair)=H(pair,X12), then chain rule with X12 first. | E14 |
| S14 / p14 / 2 | S14b / p21 | Proof: The Pair Bounds the Processed Output | 1 | Nonnegative conditional entropy gives H(X12)<=H(pair). Equality iff X12 determines the pair, neither required nor assumed. | E14 |
| S15 / p15 / 2 | S15a / p22 | Proof: Apply Part (a) to the Same Output Twice | 1 | Substitute Y1=Y2=X0 into the proved two-sided DPI; explicit same random variable, not merely equal entropy. | E14 |
| S15 / p15 / 2 | S15b / p23 | Proof: Self-Information Is Entropy | 1 | I(X0;X0)=H(X0), hence H(X0)<=I(X1;X2). Keep the shared-function scope. | E14 |
| S16 / p16 / 2 | S16a / p24 | Proof: Add the Two Bounds | 1 | Recall finite I=H(X1)+H(X2)-H(pair); sum H(X12)+H(X0)<=H(pair)+I. | E14,E23 |
| S16 / p16 / 2 | S16b / p25 | Proof: Cancel the Joint Entropy | 1 | Substitute the recalled MI identity and cancel H(pair), yielding the historical target. All finite; no undefined infinity subtraction. | E14,E23 |
| S17 / p17 / 0.5 | S17 / p26 | When Equality Holds | 0.5 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |
| S18 / p18 / 3.5 | S18a / p27 | Three Independent Bits Define the Example | 1.75 | Instructor-only object diagram: U,V,W fair independent; X1=(U,V),X2=(U,W),X0=U,X12=(U,V,W). Explain functions before computing. | E14 |
| S18 / p18 / 3.5 | S18b / p28 | Keeping the Full Pair Attains Equality | 1.75 | Read entropies2,2,1,3 from independent bits and show3+1=2+2. Not an exam subpart or a characterization of all equality cases. | E14 |
| S19 / p19 / 3 | S19a / p29 | Change Only the Pair Function | 1.5 | Same source/common U; X12=(V,W) discards U. Diagram highlights changed R only, not a changed data law. | E14 |
| S19 / p19 / 3 | S19b / p30 | Discarding U Makes the Inequality Strict Here | 1.5 | Read2+1<2+2 with the original entropies. The optional two-slack gap identity stays in the note; no new proof unit. | E14 |
| S20 / p20 / 2.5 | S20 / p31 | Functions Limit Retained Information | 2.5 | Single three-row closing summary: two-sided DPI, shared-function entropy bound, pair-function entropy bound. Information limitations do not guarantee useful labels or generalization. | E14 |
| S21 / p21 / 0.5 | S21 / p32 | Questions? | 0.5 | Retain structural title/Contents/divider/closer role and budget; synchronize section labels, units, page counts and note navigation. No new teaching claim. | E01,E21 |

## 6. Packages, dependencies and integration ownership

| Package | Teaching / note ownership | Local supporting files | Dependency / handoff |
|---|---|---|---|
| P1 | Entire `lecture11-information-bottleneck.html` and paired note, all baseline IDs/descendants | `checks/check-ib.py`, any L11-only generated diagrams/provenance | Preserve E05 law and finite-positive derivative notation; report actual map to P2, do not edit P2 files |
| P2 | Entire `lecture12-supervised-vib.html` and paired note | `checks/check-vib.py`, L12-only figures/provenance if needed | Reuse E05/E12 and P1 notation; current earlier BA locators E23; Gaussian mechanism only |
| P3 | Entire `problems11-js-information.html` and paired note | `checks/check-problems11.py`, P11-only diagrams | Frozen Midterm2026 source; E23 current MI/entropy locators; no lecture theorem needed |
| P4 | Entire `problems12-processing-representations.html` and paired note | `checks/check-problems12.py`, P12-only diagrams | Frozen Midterm2025 source; E23 current DPI/chain locators; gap identity remains note-only |

Slides may build P1–P4 in parallel worktrees **within this released folder**, then integrate. No cross-package file edits. Shared outline/provenance/record work belongs to slides after package integration; workers supply the actual maps and handoff details. Each worker needs its full specification and evidence, not a context-free ID list.

**Allowed integration surfaces:** target leaf `OUTLINE.md`; `courses/infotheory/lectures/OUTLINE.md`; `courses/infotheory/OUTLINE.md` only for changed inventory/pointers; repository root `OUTLINE.md` for exact topic/proof pointers. Previous folder `04-variational-contrastive/OUTLINE.md`: **completion-status wording only**, clarity approvedfd9475e and closeout/integrated6a7fd44. Refresh corresponding series status. Do not otherwise revise predecessor content or pointers.

**Protected:** all other active teaching/notes/checks/figures, backup, exam and Overleaf sources, canonical LaTeX notes, `reference/`, shared scripts/styles, design/process rules and other-course material. No edits to unrelated outline warnings. No branch deletion, main/force push, new PR or merge. Parent/PR86 remains exact6a7fd44 through this child's work/review.

**First record commit:** create child branch at exact6a7fd44. Copy child `job.md`,`requests.md`,`evidence.md`,`plan-v1.md`; current parent `job.md`,`requests.md`,`evidence.md`; completed W9–W10 clarity `job.md`, unchanged from reviewer working folders. Parent plansv6/v7 already tracked. Do not copy reviewer `audit-plan/` or rewrite frozen history. Refresh living files at normal record pushes and report every SHA/local-pushed state.

## 7. Shared surfaces and acceptance before work-r1

1. **Inventory/time:** target69/65/33/32=199paired pages (134lecture+65problem) instead of123; all260min and123baseline ID-group budgets preserved. Prospective course1310=905lecture+405problem,28pairs, versus current1234. Targets are not implementation claims. Compute actual main/note IDs/counts and all elapsed times; report necessary extra splits.
2. **Deck navigation:** preserve four lecture sections and three problem sections, matching Contents/dividers. Update note headers, proof route/recap links, figure/check descriptions, work-pause references, captions and all explicit local page pointers. Every final title/message/ID pair agrees. One global synthesis per deck; no new duplicate closer recap.
3. **Current prerequisites:** apply E23 across every relevant note source line/header and leaf paragraph, especially P11's old L04S08/S14/S18/S19 identifiers, P12's old chain/DPI references, and L11RD/L12BA. Match the actual current theorem/proof page, not a numerically similar split ID. Future folder6 locator updates wait for its own clarity job.
4. **Precise outlines:** recompute section start/end ranges and every named theorem/proof/example/answer pointer from final files. Section start points to the slide's opening div, final end to the last slide's closing div. Verify semantic content, not merely line existence. Refine the leaf's blanket scope wording per E23, retain corrected archive attribution E19/E20, and use Alemi §3 Method (E26).
5. **Historical integrity:** compare all selected concatenated quote fragments against frozen exam text; preserve full originals in notes and existing disclosure of the omitted informal P11 preamble. Keep K>=2 and finite-entropy assumptions explicitly ours. Every unchanged work pause occurs before its answer. No additional assigned subproblem or proof-depth expansion.
6. **Figures/numbers:** retain exact E05/E12/E13/E14 laws, values and units. Split/move plots only with correct keys and original provenance. Update local check locators/geometry expectations if layout changes, but never weaken substantive identities or mutation tests. L12S11 conditional/mixture/reference density paths remain reproducible across their new descendants.
7. **Mechanical checks:** all four local numerical suites pass; eight HTML lints and scoped outline lint pass or inherited unrelated warnings explicitly separated. Check unique ordered paired IDs,123group sums,section totals90/90/40/40,work pauses,footer counts,local links and all actual outline targets. Inspect escaped TeX semantics too.
8. **Read/render:** before handoff, slides reads every final main page and paired note, and visually inspects **every main page** at native presentation scale. Inspect theorem qualifiers, long proof chains, quotation splits, table row budgets, diagrams, numeric keys and footers. All four notes need actual narrow-browser checks with scrollbar-adjusted content width, including visible inner equation scrollers. No “all clean” from lint or root-width checks alone.
9. **Preservation/report:** diff against exact6a7fd44; list every changed path outside the target and justify allowed shared-doc/status/record edits. Work-r1 reports packages, actual mapping/timing, plan deviations/issues, unsourced claims and precise check/render coverage. Send exact pushed work-r1. Review as needed, then child-log-only closeout, separate verified parent fast-forward and next plan. W13–W14 clarity remains held.

## 8. Frozen baseline page and title trail

### `lecture11-information-bottleneck`
| Old page | Stable baseline ID | Baseline title |
|---:|---|---|
| 1 | S01 | Information Bottleneck |
| 2 | S02 | Contents |
| 3 | S03 | Task-Aware Compression |
| 4 | S04 | Relevance Needs a Task |
| 5 | S05 | The Encoder Sees Only the Input |
| 6 | S06 | One Useful Bit, One Nuisance |
| 7 | S07 | The Label Ignores the Nuisance |
| 8 | S08 | Keeping $A$ Halves the Rate |
| 9 | S09 | Two Terms, One Tradeoff |
| 10 | S10 | $A$ Can Beat the Constant |
| 11 | S11 | Processing Sets the Ceiling |
| 12 | S12 | Relevance Loss |
| 13 | S13 | Prediction Supplies a Distortion |
| 14 | S14 | Compare Predictive Distributions |
| 15 | S15 | Relevance Decomposition |
| 16 | S16 | Proof: Expand the Predictive KL |
| 17 | S17 | Proof: Collapse Each Average |
| 18 | S18 | Proof: Subtract the Entropies |
| 19 | S19 | Zero Loss Preserves the Posterior |
| 20 | S20 | IB Has an RD Form |
| 21 | S21 | The Distortion Moves Too |
| 22 | S22 | Nuisance Removal Loses No Relevance |
| 23 | S23 | Encoder Self-Consistency |
| 24 | S24 | Vary Only the Encoder |
| 25 | S25 | Marginals Follow the Encoder |
| 26 | S26 | Interior Stationarity Gives Soft Assignment |
| 27 | S27 | Derivation: Four Dependencies |
| 28 | S28a | Proof 1: Write the Rate Through $m$ |
| 29 | S28b | Proof 1: The $+1$ Terms Cancel |
| 30 | S29a | Proof 2: Write the Relevance Through $a$ and $m$ |
| 31 | S29b | Proof 2: Differentiate the Relevance |
| 32 | S30 | Proof 3: Enforce Row Normalization |
| 33 | S31 | Proof 4: Isolate the Predictive KL |
| 34 | S32 | Proof 4: Normalize the Exponential |
| 35 | S33 | Three Coupled Distributions |
| 36 | S34 | Proof Recap: Keep the Dependencies |
| 37 | S35 | Similar Predictions Share a Cluster |
| 38 | S36 | A Fixed Point Is Not a Certificate |
| 39 | S37 | What Compression Keeps |
| 40 | S38 | Label Prediction Need Not Reconstruct $X$ |
| 41 | S39 | Task, Distortion, Encoder |
| 42 | S40 | Questions? |

### `lecture12-supervised-vib`
| Old page | Stable baseline ID | Baseline title |
|---:|---|---|
| 1 | S01 | Supervised Variational Information Bottleneck |
| 2 | S02 | Contents |
| 3 | S03 | A Supervised Bottleneck |
| 4 | S04 | Learn a Predictive Compression |
| 5 | S05 | Fix the Law Before Bounding |
| 6 | S06 | Two Induced Laws Are Hard |
| 7 | S07 | Put the Weight on Rate |
| 8 | S08 | A Larger Weight Penalizes Rate |
| 9 | S09 | Noise on the Useful Bit Cuts Both Terms |
| 10 | S10 | Two Tractable Bounds |
| 11 | S11 | Replace the Unknown Marginal |
| 12 | S12 | Rate Bound With Its Gap |
| 13 | S13 | Proof: Split the Log Ratio |
| 14 | S14 | Proof (continued) — Collapse the Marginal |
| 15 | S15 | Tightness Means Matching the Aggregate |
| 16 | S16 | A Mismatched Reference Inflates the Bound |
| 17 | S17 | The Reference Must Be Shared |
| 18 | S18 | Recall: Prediction Leaves a KL Gap |
| 19 | S19 | The Best Predictor Still Pays Label Noise |
| 20 | S20 | The Supervised Objective |
| 21 | S21 | Combine Bounds With Correct Signs |
| 22 | S22 | Two Gaps Explain the Surrogate |
| 23 | S23 | Minimizing an Upper Bound Is Indirect |
| 24 | S24 | The Toy Separates All Three Terms |
| 25 | S25 | Better Approximations Need Not Compress More |
| 26 | S26 | Zero Weight Removes the Rate Penalty |
| 27 | S27 | The Supervised VIB Loss |
| 28 | S28 | Data Replace the Outer Expectation |
| 29 | S29 | Samples Replace the Inner Expectation |
| 30 | S30 | A Stochastic Classifier |
| 31 | S31 | A Gaussian Encoder Samples Features |
| 32 | S32 | Two Loss Paths Train One Encoder |
| 33 | S33 | What the Optimizer Actually Sees |
| 34 | S34 | Prediction Averages Over the Code |
| 35 | S35 | Dimension Is Not Information |
| 36 | S36 | Predict Labels, Not Inputs |
| 37 | S37 | Rate, Prediction, Two Gaps |
| 38 | S38 | Questions? |

### `problems11-js-information`
| Old page | Stable baseline ID | Baseline title |
|---:|---|---|
| 1 | S01 | JS Divergence as Information |
| 2 | S02 | Contents |
| 3 | S03 | Mixture Sampling |
| 4 | S04 | A Label Chooses a Distribution |
| 5 | S05a | The Exam Averages $P$ and $Q$ Into $R$ |
| 6 | S05b | JS Averages Two KLs to the Mixture |
| 7 | S06 | Work: Find the Law of $X$ |
| 8 | S07 | The Marginal of $X$ Is the Mixture $R$ |
| 9 | S08 | Label Information |
| 10 | S09 | Work: Express JS Through $I(X;Z)$ |
| 11 | S10 | Proof: Each Ratio Compares a Component to $R$ |
| 12 | S11 | Proof (continued) — Average the Two KLs |
| 13 | S12 | The Entropy Form Gives the Same Answer |
| 14 | S13 | Different Components Leak the Label |
| 15 | S14 | Maximum and Meaning |
| 16 | S15 | Work: How Large Can JS Be? |
| 17 | S16 | A Fair Binary Label Caps JS at One Bit |
| 18 | S17 | Disjoint Supports Attain the Bound |
| 19 | S18 | Both Endpoints Are Attained, Under Conditions |
| 20 | S19 | Partial Overlap Leaves Label Uncertainty |
| 21 | S20 | JS Measures What a Sample Says About Its Source |
| 22 | S21 | Questions? |

### `problems12-processing-representations`
| Old page | Stable baseline ID | Baseline title |
|---:|---|---|
| 1 | S01 | Processing and Representations |
| 2 | S02 | Contents |
| 3 | S03 | Processing Both Variables |
| 4 | S04 | Part (a): Process Both Sides |
| 5 | S05 | Recall: One Processing Step |
| 6 | S06 | Work: Find a Two-Step Chain |
| 7 | S07 | Proof: Process the First Variable |
| 8 | S08 | Proof: Process the Second Variable |
| 9 | S09 | Independence Was Never Required |
| 10 | S10 | Shared Deterministic Information |
| 11 | S11 | Part (b): A Shared Function |
| 12 | S12 | Two Functions, Different Roles |
| 13 | S13 | Work: Combine Two Upper Bounds |
| 14 | S14 | Proof: The Pair Bounds $X_{12}$ |
| 15 | S15 | Proof: Shared Information Bounds $X_0$ |
| 16 | S16 | Proof: Add and Cancel |
| 17 | S17 | When Equality Holds |
| 18 | S18 | A Shared Bit Attains Equality |
| 19 | S19 | Discarding the Shared Bit Makes It Strict |
| 20 | S20 | Functions Limit Retained Information |
| 21 | S21 | Questions? |

