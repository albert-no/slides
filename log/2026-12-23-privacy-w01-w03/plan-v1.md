# First-folder work order: privacy foundations, W1–W3

## Approval, audience and argument
Parent `2026-12-23-privacy-14week-refactor`, plan-v2 stages1–3 approved by Albert on2026-12-23 at20:15KST (C18). Parent plan-v3 governs sequential commits/review/integration, Slack reports and conditional five-hour limit recovery. This is the complete stage4 work order for **only folder1 plus initial archive/shared setup**. Initial baseline B=`deb8210e5fbee14a0f21f731b3609949d9bde0e1`; child branch named after this job. Master's audience, rigorous mode. Prerequisites: elementary probability, expectation/variance, basic calculus; recall these before using them. No advanced measure theory is assumed; discrete proofs illustrate general event guarantees, with density/integral analogues in notes.

Argument: privacy constrains the effect of one person's contribution; randomized mechanisms make that definition useful; the same guarantee survives well-specified processing, composition and sampling. Main proofs retain existing depth, with omitted assumptions repaired. No reconstruction theorem/LP, NoisyMax, additiveDP unit, private k-means, advanced composition, Gaussian/RDP, diffusion or DL-method detours in this folder. Later LLM/application promises are indexed in the course map, not taught prematurely.

## Files and source map
Under `courses/privacy/lectures/01-privacy-foundations/`:
- `w01-dp-randomized-response.html`, `w01-problems.html`, and each matching `-note.html`.
- `w02-private-mechanisms.html`, `w02-problems.html`, and matching notes.
- `w03-privacy-properties.html`, `w03-problems.html`, and matching notes.
- `OUTLINE.md`; local figure assets only if needed. No technical supplement: required proofs stay in the rigorous main decks, expanded derivations in notes.

| Baseline content | Source page/title range | Active use |
|---|---|---|
| dp1-reconstruction.html | pp3–14 motivating attacks/setup | W1 synthetic aggregate motivation only |
| dp2-pure-dp.html | pp3–13 Randomized response;14–27 epsilonDP | W1; HW2problem session |
| dp2-pure-dp.html | pp28–38 Laplace;39–49 Exponential mechanism | W2 |
| dp3-properties.html | pp3–10 composition;11–16 post-processing;17–20 groups | W3, reordered post-processing first |
| dp3-properties.html | pp21–34 subsampling | W3 full scoped proof and ledger |
| exam/hw2.tex | Q1(a–b), lines31–46 | W1problems |
| exam/hw1.tex | Q5lines247–254; Q7lines314–334 | W2problems, corrected proof labelled |
| exam/midterm26.pdf | Q1(a–c), printedpp1–2 | W3problems, exact/approx distinction |

All sources at B. Old → new page/ID mapping is required in the work report, including split sources. Plan IDs restart S01 in each new deck; use deck-qualified IDs in reports. Draft content first, then a separate ID-only commit adds matching data-slide-id attributes to every slide/note article. Structural slides get IDs too. Counts/layouts below are targets, never ceilings; splits keep stable suffix IDs and the same teaching argument/time.

## Coverage and packages
| Requests | Baseline/decision | Target IDs | Package |
|---|---|---|---|
| C01–C03,C07 | rigorous14-week restructure, current depth | all lecture IDs below | P1/P3/P5 |
| C04–C05 | actual prior HW/exam, cumulative W3 | all problem IDs below | P2/P4/P6 |
| C06,C10 | retain selected proofs, cut diffusion/branches | all; archive excluded originals | P0–P7 |
| C08,C13 | trust/application context here; DL later | W1motivation,W2examples,W3ledger | P1/P3/P5; later folders held |
| C09 | legacy01–06→backup | source files, no new teaching IDs | P0 |
| C11,C18 | approved course map | parent v2/v3 and outline | P7 |
| C12,C14 | friendly stepwise math/readability | every content slide and note | all |
| C15–C17 | LiRA/W10watermark/W14agent finale | only map/stubs now; later content held | P7 |
| C19–C20 | sequential folder commit before next | folder commit, exact review/closeout | all |
| C21–C22 | actual limit→5h recovery; Slack commits | checkpoint/work report and parent protocol | all |

P0: archive all old01–06 intact under backup; moved-path/asset repairs, backup OUTLINE and initial active folder stubs. No later slides. P1: W1lecture+notes. P2: W1problem+notes, depends on P1 notation. P3: W2lecture+notes, depends on W1definitions. P4: W2problem+notes, depends on P3. P5: W3lecture+notes, depends on W1–W2. P6: W3problem+notes, depends on P1/P3. P7: shared indices, exact moved-link allowlist, contents/dividers/counts, cross-reference verification, lint/render checks and complete work report. Packages describe touch boundaries, not authorization to run future folders concurrently. Each lecture/problem package owns all IDs of its named deck and paired note; no package edits another's teaching content. P7 shared surfaces only after content assembly.

## Common per-slide contract (applies to every row)
**Must:** each row's point, required exhibit/content, evidence and acceptance test. Put that point on the main slide (a short Point line if the title is not already a finding); avoid duplicating long prose. Required definitions, theorem assumptions, examples and logical proof steps are on the main slide, not only notes. Exhibit column tells what to show and how to read it. **Prefer:** listed component and title; slides may choose a clearer compliant layout/title. **Slides decides:** split count, figure composition, phrasing, how to reveal steps. No CSS/type/pixel prescriptions. Report any change to facts, argument, required proof or time for a planner decision.

Component vocabulary: D=diagram-flow, M=math-block, C=card, H=highlight, T=toc-list, S=section-slide, Title=title-slide, End=end-slide. These are vocabulary suggestions, not markup specifications. A mathematical proof chunk is its own exhibit. Synthetic diagrams should display the exact mathematical invariant, not decorative approximations. Preserve all true assumptions in slide/body/key/notes.

Every paired note article has matching ID/title and Message→Explanation→Details/sources: explain the row's exhibit in reading order, expand algebra step-by-step, include all stated qualifiers and exact source locator, and give the row's teaching time. Historical prompts are attributed on their statement slides and in notes; distinguish sourced prompt, corrected solution, and newly chosen illustrative numbers. Student-attempt time is included in the problem budgets, not additional homework time. Solutions follow the attempt slides and are fully worked. Structural notes may be brief; no empty template filler. No tech supplement is assigned. Excluded material stays in archival decks, not compulsory note appendices.

**Timing:** block totals below are exact planning budgets (120 or60), including pauses/discussion; per-slide times are approximate shares, not a speaking stopwatch. Structural slides take little time. Split a page without adding a new teaching objective. First-folder pacing preserves v2 blocks: W1 20/30/40/20/10; W2 10/40/40/20/10; W3 10/50/35/15/10. Do not compress selected proof steps to meet a slide count.

## Mathematical acceptance contracts
- **M1 DP/RR:** use E03–E04; fixed public n, replace-one adjacency; all ordered pairs/events. Explain the two endpoint mechanisms separately from finite epsilon; do not call randomized response deniability a posterior guarantee. Report-vector proof cancels unaffected users, not n-fold composition. Estimation is conditional on the fixed dataset; finite-epsilon truth parameter and sensitivity conventions are consistent across all six decks.
- **M2 Laplace:** E05; show product density→reverse triangle→sensitivity→calibrate→integrate; retain vector theorem but use scalar accuracy only. Clipping is public preprocessing used to make a globally bounded query, not permission to ignore unbounded inputs. Histogram sensitivity2 under replace-one, not1.
- **M3 exponential:** E06; fixed finite public support, score sensitivity and normalizer both matter. Prove privacy and high-probability utility on main slides. Expected-gap proof is the existing integrate-the-tail bound, retained in concise steps; identify upper bound versus exact toy expectation.
- **M4 properties:** E07; data-independent post-processing sees only released output; adaptive conditionalDP holds for each fixed transcript. Conditional factorization does not assume independent queries. Group comparison changes up to t records and follows t neighboring hops.
- **M5 sampling:** E08; sampled multiset/permutation-invariant base, hidden sample identities, fixed-size sampling without replacement,1≤m<n. Show coupling and why the excluded sample is uniform; no hidden “exercise” replacing the main proof. Separate coefficient identities into readable steps, then swap neighbors. m=n handled separately; do not apply this formula to arbitrary DP-SGD samplers.
- **M6 problem1:** E09; direct ratio for two changed one-hot bits, epsilon/2 each; unchanged bits and users cancel. No future composition prerequisite and no n or k budget factor.
- **M7 problem2:** E10; positive-measure support event; strictly disjoint intervals for all t≥0; globally private clipped query with conditional accuracy; display and label original-solution corrections. No source file edits in exam/.
- **M8 problem3:** E11; fixed-dataset conditional variance, independent coins, central exact2/(n²epsilon²), local exacte^epsilon/[n(e^epsilon−1)²]. Exact sample-size equality and small-epsilon asymptotic kept distinct; n_l≈n_c²/2 is not an exact finite-epsilon statement.


## Slide specifications: w01-dp-randomized-response.html (P1)


### A. Motivation and trust — 20 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S01 | **Privacy by randomized release**; One record defines the protection target. | Course/title frame: useful statistics and bounded individual effect. | E02–E03 | Title; 0.71 | Rigorous120-minute lecture, not a general security survey. |
| S02 | **Three connected questions**; Definition, mechanism and estimation form the arc. | Contents: Privacy target / Randomized response / Statistical utility; names match the section dividers. | E03–E04 | T; 0.71 | No unplanned mechanisms in contents. |
| S03 | **Privacy target**; Choose what a release protects. | Section01 divider with a single aggregate-output motif. | E02 | S; 0.71 | Matches contents. |
| S04 | **Useful totals, sensitive records**; Aggregate utility differs from individual privacy. | Synthetic dataset→count→decision diagram; arrows distinguish records from a released statistic. | E02 | D; 3.57 | No real individual data or empirical claim. |
| S05 | **Two totals reveal one bit**; Related accurate answers can isolate a contribution. | Two synthetic counting queries differing by one individual;10 and11 give the one-bit difference. Read both queries before subtraction. | E02 | M; 3.57 | Clearly synthetic; no reconstruction theorem added. |
| S06 | **The protected change**; A privacy unit precedes a guarantee. | Two dataset strips, same public size, one replaced row marked; contrast one row with an entire person having multiple rows. | E03 | D; 3.57 | Does not silently claim user-level protection. |
| S07 | **Trust changes the interface**; Central and local models expose different inputs. | Two-stage comparison: raw data reaches a trusted curator centrally; randomized reports reach the collector locally. Label each observer's view. | E03 | D; 3.57 | No assertion that local and central have equal accuracy. |
| S08 | **Randomness creates overlap**; A useful release need not identify its input world. | Two output distributions with shared support, contrasted with exact separated count points; qualitative schematic only. | E03 | D; 3.59 | Randomness alone is not labelled sufficient for DP. |

### B. Pure differential privacy — 30 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S09 | **Neighbouring datasets**; Replace-one adjacency fixes the comparison. | Definition card for D~D' at fixed public n; mark one coordinate and name add/remove as a different convention. | E03 | C; 3.33 | All subsequent sensitivities use replace-one. |
| S10 | **Events are possible observations**; A guarantee must cover every measurable event. | Output axis with interval T highlighted; probabilities under each neighbouring world. Discrete event counterpart in note. | E03 | D; 3.33 | Not only point probabilities for continuous outputs. |
| S11 | **Pure differential privacy**; Every event is bounded across neighbours. | Full epsilonDP statement with quantifiers, epsilon≥0 and ordered neighbour pairs. | E03 | M; 3.33 | No missing “for all events” or data-pair quantifier. |
| S12 | **The reverse comparison**; Symmetric adjacency gives both directions. | Swap D and D' in the same event inequality; align directions visually. | E03 | M; 3.33 | Does not reverse an inequality algebraically without swapping worlds. |
| S13 | **Reading the privacy parameter**; Epsilon controls a multiplicative factor. | Three labelled factors:epsilon0→1,ln2→2,ln3→3; explain smaller permits less change. | E03 | M; 3.33 | Epsilon is not a disclosure probability. |
| S14 | **Zero probability is decisive**; PureDP forbids a neighbour-exclusive event. | Event with positive mass in one world and zero in the other, then the impossible inequality. | E03 | M; 3.33 | Zero denominator never divided by. |
| S15 | **Exact useful answers can fail**; A nonconstant deterministic release separates some neighbours. | Adjacent binary-count example, singleton output event, probability1 versus0. | E03 | M; 3.33 | Scoped to a differing neighbour pair, not every deterministic function. |
| S16 | **DP is not anonymity**; Population facts can remain learnable. | Synthetic common attribute versus one changed record, with the guarantee marked only on the change. | E03 | D; 3.33 | No claim that DP suppresses every sensitive inference. |
| S17 | **What the theorem protects**; The released mechanism, adjacency and parameters form one claim. | Compact guarantee card naming input unit, output, neighbours and epsilon; fill for a binary-report mechanism. | E03–E04 | C; 3.36 | All four components visible before RR proof. |

### C. Randomized response and privacy — 40 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S18 | **Randomized response**; Privatize a bit before collecting it. | Section02 divider; respondent→randomizer→reported bit. | E04 | S; 0.66 | Matches contents. |
| S19 | **A biased coin preserves signal**; Report truth more often than its complement. | Binary mechanism tree with truth probability1/2+gamma and flip1/2−gamma;0<gamma<1/2. | E04 | D; 3.28 | Probabilities sum to1; finite-epsilon range visible. |
| S20 | **The two endpoint mechanisms**; Perfect secrecy and exact truth are limiting cases. | Gamma0: fair coin independent of input; gamma1/2: deterministic truth. Show endpoints separately from the open interval. | E04 | D; 3.28 | No inversion at gamma0 or finite epsilon at gamma1/2. |
| S21 | **Choose the privacy dial**; Privacy determines the truth probability. | Ratio rho/(1−rho)=e^epsilon, then rho=e^epsilon/(1+e^epsilon); state epsilon>0. | E04 | M; 3.28 | Parameters agree with the gamma definition. |
| S22 | **Three-quarter truth costs ln3**; A simple channel makes the ratio tangible. | Binary transition probabilities3/4 and1/4, ratio3 for either most-revealing output. | E04 | M; 3.28 | Clearly illustrative, not a deployment statistic. |
| S23 | **Individual randomized response**; One output bit satisfies epsilonDP. | Theorem with the channel, epsilon formula and all two input choices/events. | E04 | C; 3.28 | Same epsilon as the parameter slide. |
| S24 | **Compare a fixed output**; Only truth-versus-flip ratios matter. | For y=1 write both input probabilities and the ratio; for y=0 indicate swapped roles in a second step. | E04 | M; 3.28 | Covers both ordered inputs and both outputs. |
| S25 | **From bits to events**; Sum the pointwise inequalities. | Event probability as sum over outputs in T, then bound every term. | E04 | M; 3.28 | Includes empty/full events without division issues. |
| S26 | **Release the report vector**; Independent users do not cost n epsilon for one changed record. | Dataset strips and independent report nodes; highlight the one affected record. | E03–E04 | D; 3.28 | Explicit one-record adjacency and independent report coins. |
| S27 | **The vector privacy theorem**; All reports together remain epsilonDP. | Theorem for M(D)=(Y1,...,Yn), independent per-user RR at the same epsilon. | E04 | C; 3.28 | Not confused with repeated releases of the same user's bit. |
| S28 | **Cancel unchanged factors**; The likelihood ratio reduces to one user. | Product pmf ratio, cancellations for all j except changed i, then surviving channel factor. | E04 | M; 3.28 | No n-fold budget multiplication. |
| S29 | **Complete the vector proof**; Pointwise bounds yield every report event. | Sum the product-density inequality over T⊆{0,1}^n; conclude same epsilon. | E04 | M; 3.28 | On-slide proof complete, not only in notes. |
| S30 | **The collector's view**; Local randomization protects even the received reports. | Annotate collector sees Y-vector, not raw x; post-hoc statistical estimation is the intended use. | E03–E04 | D; 3.26 | Trusted local device boundary explicit; no universal system-security claim. |

### D. Estimation and accuracy — 20 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S31 | **Statistical utility**; Debias reports to recover the dataset mean. | Section03 divider with report average→estimate motif. | E04 | S; 0.65 | Matches contents. |
| S32 | **Reports contain an affine signal**; Expected reports are a shifted, scaled bit. | Condition on fixed x_i; compute E[Y_i]=2gamma x_i+1/2−gamma. | E04 | M; 3.23 | Dataset treated fixed, not sampled Bernoulli population. |
| S33 | **Invert the known bias**; The affine correction is unbiased. | Solve for x_i in expectation, then define hatmu=(barY−1/2+gamma)/(2gamma) and verify Ehatmu=mu. | E04 | M; 3.23 | Gamma>0 and target mu=n^−1 sum x_i visible. |
| S34 | **Independent coins control variance**; Variance adds across reports. | Varhatmu=(4n²gamma²)^−1 sum VarY_i≤1/(16n gamma²); split displayed steps if needed. | E04 | M; 3.23 | Conditional randomness and independence stated; exact expression in notes. |
| S35 | **Recall Chebyshev's inequality**; A variance bound yields a tail bound. | State P(abs(Z−EZ)>a)≤VarZ/a², then substitute the estimator in a distinct step. | E04 | M; 3.23 | Recall precedes substitution; alpha>0. |
| S36 | **Accuracy requires enough users**; A sufficient sample size makes the tail at most beta. | n≥ceil[1/(16gamma²beta alpha²)] with alpha>0,0<beta<1. Show solving the inequality. | E04 | M; 3.23 | Sufficient bound, not exact minimum; integer rounding correct. |
| S37 | **Fifty thousand is a sufficient bound**; Stronger accuracy needs many local reports. | Substitute gamma.25,alpha.02,beta.05 into the bound, yielding50,000. Read parameter meanings before result. | E04 | M; 3.2 | New illustrative numbers; not measured or optimal. |

### E. Synthesis and discussion — 10 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S38 | **The mechanism has two obligations**; Privacy and utility need separate proofs. | One recap diagram: neighbour comparison→RR ratio; fixed-data reports→debiasing→variance→accuracy. | E03–E04 | D; 4.55 | Single global summary; retains distinct probability spaces. |
| S39 | **Check the modelling choices**; The guarantee changes if the protected unit changes. | One synthetic prompt: repeated records from a person versus one row; explicit answer “recordDP alone is not the stated person-level guarantee.” | E03 | C; 4.55 | Answer visible; no unproved group formula introduced. |
| S40 | **Questions**; Discuss guarantee, trust and accuracy. | Closer only, no second recap. | E03–E04 | End; 0.9 | No extra compulsory theorem. |

Target: **40 slides, 120 minutes**. Additional stepwise splits allowed; preserve this time/argument.


## Slide specifications: w02-private-mechanisms.html (P3)


### A. Release objectives — 10 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S01 | **Private numerical and discrete releases**; Match a mechanism to its output. | Title framing count/mean versus a selected option. | E05–E06 | Title; 0.83 | Rigorous120-minute lecture. |
| S02 | **Three design decisions**; Sensitivity, randomization and utility form the arc. | Contents: Numerical releases / Private selection / Worked decisions. | E05–E06 | T; 0.83 | Divider names match. |
| S03 | **Recall the privacy contract**; Every neighbouring event ratio is constrained. | Fixed-size replace-one epsilonDP Recall card, with mechanism randomness highlighted. | E03 | C; 4.17 | No opaque “previous lecture” reference. |
| S04 | **Two useful outputs**; Numeric answers and finite choices need different recipes. | Synthetic mean release versus choosing among three survey options; output types labelled. | E05–E06 | D; 4.17 | Motivation precedes both mechanisms. |

### B. Sensitivity and Laplace — 40 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S05 | **Numerical releases**; Bound the query's change before adding noise. | Section01 divider with query→noise→release. | E05 | S; 0.49 | Matches contents. |
| S06 | **Sensitivity measures one-row effect**; Global sensitivity is a worst-case query change. | Definition Delta1=max/sup over neighbours of L1 output change; domain and vector range explicit. | E05 | M; 2.47 | Global over allowed datasets, not observed local variation. |
| S07 | **Counts move by one**; A binary count has sensitivity1. | Two neighbouring bit strips and their counts, difference1; prove bound and attainment. | E05 | M; 2.47 | Replace-one binary count, not an entire histogram. |
| S08 | **Means move by one over n**; Public size reduces binary mean sensitivity. | Divide the count change by fixed n; n=1000 anchor1/1000. | E05 | M; 2.47 | n is public and fixed. |
| S09 | **A histogram changes two bins**; Replace-one histogram sensitivity is2. | One categorical record moves from binA toB; vector change(-1,+1) has L1 norm2. | E05 | D; 2.47 | Not mistaken for add/remove sensitivity1. |
| S10 | **Unbounded means need a restriction**; Raw real-valued means have infinite sensitivity. | Replace one coordinate with arbitrarily large value; contrast public clipping interval. | E05 | M; 2.47 | No claim of an impossibility theorem yet. |
| S11 | **Clipping creates a bounded query**; Clip every input before computing a mean. | x→clip to[-R,R]→mean; show maximal changed contribution2R/n. | E05 | D; 2.47 | Privacy defined on all real inputs, not only in-range data. |
| S12 | **Laplace noise has exponential tails**; The scale controls both noise and density ratios. | Exact symmetric Lap(b) density with zero centre; tail probabilityexp(-t/b),t≥0. | E05 | M; 2.47 | Scale b>0, not variance parameter; plotted labels if drawn verified. |
| S13 | **The Laplace mechanism**; Noise scale Delta1/epsilon gives epsilonDP. | Vector theorem: independent Lap(b) coordinates added to f(D);epsilon>0,Delta1>0,constant-query exception in note. | E05 | C; 2.47 | Independence and L1 sensitivity explicit. |
| S14 | **Proof route**; Bound the density ratio, then integrate. | Target event inequality and four labels: density / triangle / sensitivity / integrate. | E05 | M; 2.47 | Setup→outline→steps pattern; no repeated theorem paragraph. |
| S15 | **Proof: write the density**; Independent noise yields an L1 exponent. | p_D(y)=(2b)^−d exp(-norm1(y−f(D))/b). | E05 | M; 2.47 | Common normalizing factor and dimension d correct. |
| S16 | **Proof: compare the shifts**; The reverse triangle inequality bounds the exponent. | log[p_D(y)/p_D'(y)]≤norm1(f(D)−f(D'))/b. | E05 | M; 2.47 | Sign/orientation correct; no more than one proof step. |
| S17 | **Proof: calibrate the scale**; Sensitivity divided by scale is epsilon. | Bound norm1 shift by Delta1, substitute b=Delta1/epsilon. | E05 | M; 2.47 | No hidden coordinatewise epsilon sum. |
| S18 | **Proof: integrate the event**; A pointwise density bound implies DP. | Integrals over measurable T with p_D≤e^epsilon p_D'; conclude. | E05 | M; 2.47 | Continuous proof does not treat point masses as probabilities. |
| S19 | **Proof recap**; Geometry is what calibrates privacy. | One short labelled inequality chain: density ratio≤exp(shift/b)≤exp(Delta1/b)=exp(epsilon). | E05 | M; 2.47 | Local proof recap, not a duplicate global summary. |
| S20 | **Scalar accuracy follows the tail**; A confidence target fixes an error threshold. | P(abs(noise)>b ln(1/beta))=beta,0<beta<1; solve from exponential tail. | E05 | M; 2.47 | Scalar statement, not a simultaneous vector guarantee. |
| S21 | **A noisy mean stays useful**; Sensitivity and public n determine error scale. | n1000,epsilon1,beta.05: b.001 and threshold.002996; clearly two separate quantities. | E05 | M; 2.46 | Probability.95, not deterministic maximum error. |

### C. Exponential mechanism and proofs — 40 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S22 | **Private selection**; Select a useful output rather than perturb its label. | Section02 divider with candidate choices. | E06 | S; 0.47 | Matches contents. |
| S23 | **Scores compare possible decisions**; Larger utility defines a better choice. | Fixed public candidate set R and score u(D,r); synthetic voting counts as illustration. | E06 | D; 2.33 | Output labels themselves have no meaningful numeric distance. |
| S24 | **Score sensitivity is uniform**; One record changes every candidate score by at most Delta. | Definition max over neighbouring D,D' and common r; toy vote count Delta1. | E06 | M; 2.33 | Fixed support and absolute score sensitivity visible. |
| S25 | **Exponentiate and normalize**; Higher scores receive larger sampling weights. | w_r=exp(epsilon u(D,r)/(2Delta)); Z_D=sum weights; P(r)=w_r/Z_D. | E06 | M; 2.33 | Delta>0,epsilon>0; recipe before guarantee. |
| S26 | **The exponential mechanism**; Two controlled factors prove epsilonDP. | Theorem for finite public R and score sensitivityDelta; main guarantee. | E06 | C; 2.33 | Candidate support not data-dependent. |
| S27 | **Privacy proof route**; Four comparisons lead to the event guarantee. | Target epsilonDP inequality; ratio / score / normalizer / event labels. | E06 | M; 2.33 | Setup and four-step outline before the derivation. |
| S28 | **Proof: separate the ratio**; Score and normalizer each consume half the bound. | P_D(r)/P_D'(r)=exp(epsilon[u_D−u_D']/(2Delta)) Z_D'/Z_D. | E06 | M; 2.33 | Both factors visible; denominator orientation correct. |
| S29 | **Proof: bound the score factor**; Score sensitivity pays exp(epsilon/2). | Bound u_D(r)−u_D'(r)≤Delta inside exponent. | E06 | M; 2.33 | Does not claim this alone proves full privacy. |
| S30 | **Proof: bound the normalizer**; Every summand changes by at most exp(epsilon/2). | u_D'(s)≤u_D(s)+Delta gives Z_D'≤exp(epsilon/2)Z_D. | E06 | M; 2.33 | Comparison covers every candidate s. |
| S31 | **Proof: finish at events**; Multiply the factors and sum over selected outcomes. | Product boundexp(epsilon), then event sum; allow a split if both do not fit. | E06 | M; 2.33 | Event guarantee on main slide; no ratio-only endpoint. |
| S32 | **Privacy proof recap**; The two half-budgets combine. | One labelled chain: score factor × normalizer factor ≤ exp(epsilon/2) exp(epsilon/2)=exp(epsilon), then event implication. | E06 | M; 2.33 | Local proof recap is an equation chain, not outline bullets. |
| S33 | **Utility is score loss**; The selected score may miss the optimum. | u*=max_r u(D,r), gapG=u*−u(D,Rhat)≥0, finite k=cardinalityR. | E06 | M; 2.33 | Score gap, not parameter distance or probability of exact optimum. |
| S34 | **A high-probability utility bound**; A logarithmic threshold controls the bad tail. | P[G>2Delta(ln k+t)/epsilon]≤e^−t,t≥0, followed by beta form in notes. | E06 | C; 2.33 | All parameters defined before theorem. |
| S35 | **Proof: a good denominator**; One optimal candidate lower-bounds the normalizer. | Z_D≥exp(epsilon u*/(2Delta)). | E06 | M; 2.33 | No assumption that optimizer is unique. |
| S36 | **Proof: suppress bad candidates**; Every bad weight is exponentially smaller. | For gap>s, weight≤exp(epsilon(u*−s)/(2Delta)); at most k such outcomes. | E06 | M; 2.33 | Strict/weak threshold harmlessly bounded, stated consistently. |
| S37 | **Proof: choose the threshold**; The bad probability is at most k exp(-epsilon s/(2Delta)). | Substitute s=2Delta(ln k+t)/epsilon, cancelling k. | E06 | M; 2.33 | Complete argument, no omitted normalizer factor. |
| S38 | **Expected loss uses tail area**; Integrating the same tail yields an expectation bound. | Recall E[G]=integral0∞P(G>s)ds; split at a=(2Delta/epsilon)ln k. | E06 | M; 2.33 | Nonnegative gap assumption explicit. |
| S39 | **Integrate the two regions**; The expected gap is at most (2Delta/epsilon)(ln k+1). | Integrate1 on[0,a] and k exp(-epsilon s/(2Delta)) on[a,∞); resulting two terms. | E06 | M; 2.25 | Bound, not equality for the actual distribution; split if crowded. |

### D. Worked mechanism decisions — 20 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S40 | **Worked decisions**; Compute a mechanism before interpreting its bound. | Section03 divider with one toy vote vector. | E05–E06 | S; 0.77 | Matches contents. |
| S41 | **Three vote scores yield simple weights**; Scores2,1,0 become weights4,2,1. | SetDelta1,epsilon2ln2; substitute scores into exponential weights. | E06 | M; 3.85 | Illustrative scores are from a fixed public3-candidate domain. |
| S42 | **Sampling does not guarantee the winner**; The three probabilities are4/7,2/7,1/7. | Normalize weights; label candidate score and selection probability separately. | E06 | M; 3.85 | Probability bars if used sum to1 and axes labelled. |
| S43 | **Exact toy loss is four sevenths**; Expected gap can be smaller than its bound. | Gap values0,1,2 weighted by4/7,2/7,1/7, giving4/7. | E06 | M; 3.85 | “Exact” only for this synthetic example, not the theorem bound. |
| S44 | **Worst-case bounds are not observations**; The100-candidate threshold is about36.84 votes. | k100,beta.01,Delta1,epsilon.5→4ln10000; label confidence at least.99. | E06 | M; 3.85 | Not observed error or expected error. |
| S45 | **Choose by output semantics**; Numeric query and finite selection solve different tasks. | Two-branch decision diagram: numerical release→Laplace; score-based finite choice→exponential. | E05–E06 | D; 3.83 | No claim of universal optimality of either mechanism. |

### E. Synthesis and discussion — 10 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S46 | **Sensitivity links privacy to utility**; Mechanism calibration must match the query. | One recap chain with parallel numerical/selection paths and each sensitivity notion named. | E05–E06 | D; 4.55 | One global summary; required assumptions retained. |
| S47 | **Check the unbounded input**; Clipping protects privacy everywhere, accuracy conditionally. | Synthetic outlier before/after clipping; short answer separates target distortion from mechanism noise. | E05 | D; 4.55 | Does not promise bounded-data accuracy on unbounded raw means. |
| S48 | **Questions**; Discuss domains, outputs and calibration. | Closer with no new theorem. | E05–E06 | End; 0.9 | No future-folder content added. |

Target: **48 slides, 120 minutes**. Additional stepwise splits allowed; preserve this time/argument.


## Slide specifications: w03-privacy-properties.html (P5)


### A. A release pipeline — 10 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S01 | **Privacy across a pipeline**; Guarantees must cover the full released transcript. | Title frame: queries, releases and later transformations. | E07 | Title; 0.83 | Rigorous120-minute lecture. |
| S02 | **Three accounting questions**; Processing, sampling and release ledgers form the arc. | Contents: Privacy properties / Hidden subsampling / Release ledger. | E07–E08 | T; 0.83 | Same divider names and order. |
| S03 | **Recall the released guarantee**; EpsilonDP compares events across one-record neighbours. | Recall card with fixed public n and replace-one neighbours; distinguish protected input from public output. | E03 | C; 4.17 | No new adjacency convention silently introduced. |
| S04 | **A dashboard has many steps**; Count raw-data accesses before adding budgets. | Synthetic dataset→two queries→chart; label data-dependent query stages versus output-only formatting. | E07 | D; 4.17 | Illustrative application, not a real service guarantee. |

### B. Post-processing, composition and groups — 50 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S05 | **Privacy properties**; Separate new data access from output processing. | Section01 divider with the released-output boundary. | E07 | S; 0.62 | Matches contents. |
| S06 | **Post-processing uses only the output**; Formatting a private result needs no new raw-data access. | D→M(D)→F(M(D)); F receives output plus public/independent randomness only. | E07 | D; 3.09 | No hidden arrow from D into F. |
| S07 | **Post-processing theorem**; A data-independent output transformation preserves the guarantee. | Statement for deterministic or randomized F and epsilonDP M. | E07 | C; 3.09 | Bound is no worse, not necessarily exactly equal. |
| S08 | **Proof: pull back an event**; An output event corresponds to an input-output preimage. | T in F's range maps to F^-1(T); apply M's DP inequality. | E07 | M; 3.09 | Different input/output event spaces labelled. |
| S09 | **Proof: average independent seeds**; Randomized processing is a mixture of deterministic maps. | Condition on public/independent seedU, use preimage bound, average over its common distribution. | E07 | M; 3.09 | Seed law cannot depend on the raw dataset. |
| S10 | **Raw access breaks the premise**; A second data query is not mere post-processing. | Contrast chart formatting with reading an unnoised denominator from D. | E07 | D; 3.09 | Says theorem no longer applies, not every such algorithm necessarily fails DP. |
| S11 | **Queries may depend on answers**; Adaptivity changes query choice, not the accounting principle. | D→Y1, then(Y1,D)→Y2; separate transcript and raw-data arrows. | E07 | D; 3.09 | Does not assume query independence. |
| S12 | **Adaptive composition theorem**; Conditional privacy costs add. | M1 epsilon1DP and each fixed-y1 kernelM2(·,y1) epsilon2DP imply joint(epsilon1+epsilon2)DP. | E07 | C; 3.09 | “For every fixed transcript” assumption visible. |
| S13 | **Proof: factor the transcript**; The joint probability splits into conditional factors. | p_D(y1,y2)=p_D(y1)p_D(y2|y1); compare same y1 in both worlds. | E07 | M; 3.09 | Finite/discrete classroom setting stated; density extension in note. |
| S14 | **Proof: bound each factor**; Two conditional comparisons multiply. | p_D(y1,y2)≤exp(epsilon1+epsilon2)p_D'(y1,y2). | E07 | M; 3.09 | Handles zero probabilities by inequalities, not invalid ratios. |
| S15 | **Proof: sum transcript events**; Joint pointwise bounds give eventDP. | Sum over arbitrary T in transcript space; conclude. | E07 | M; 3.09 | Output is full transcript, not only final answer unless postprocessed. |
| S16 | **Many releases share a budget**; Induction adds the conditional epsilon values. | epsilon_total≤sum_j epsilon_j for finite adaptive rounds with deterministic budget bound. | E07 | M; 3.09 | No advanced or stochastic privacy-filter claim. |
| S17 | **Cached output is not a new query**; Reusing one release differs from rerandomizing the data. | One noisy answer copied twice versus two fresh noisy answers from D; label0 additional versus composition upper bound. | E07 | D; 3.09 | Does not assert two outputs always attain the upper bound. |
| S18 | **Group privacy changes the unit**; Several records require a longer neighbour path. | Two datasets connected through t single-row replacement steps. | E07 | D; 3.09 | Record-level versus person-level scope explicit. |
| S19 | **Group privacy theorem**; A t-record change costs at most t epsilon. | Statement P[M(D)∈T]≤exp(t epsilon)P[M(D')∈T] for Hamming distance≤t. | E07 | C; 3.09 | Same event across all intermediate datasets. |
| S20 | **Proof: chain neighbouring worlds**; Multiply one-hop inequalities. | D=D0~D1~…~Dt=D', then two displayed stages of the probability chain. | E07 | M; 3.09 | Up to t can pad the bound; no data-independence assumption. |
| S21 | **Five rows need five-row accounting**; One person contributing five rows is not automatically epsilon-protected. | Synthetic user with5records; bound5epsilon under the stated recordDP mechanism. | E07 | D; 3.03 | Upper bound, not exact leakage or a universal user-level conversion independent of row cap. |

### C. Fixed-size hidden subsampling — 35 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S22 | **Hidden subsampling**; Not every record participates in every release. | Section02 divider with an unobserved sample boundary. | E08 | S; 0.53 | Matches contents. |
| S23 | **The sampling protocol matters**; A particular sampler supports a particular theorem. | Uniform m-subset from n records without replacement→multiset base mechanism→output; sampled identities not released. | E08 | D; 2.65 | Permutation-invariant/multiset base;1≤m<n and q=m/n. |
| S24 | **Two conditional worlds**; The target is included with probability q. | Branch diagram: included(A or A') versus excluded(common B); both probabilities conditional on one eventT. | E08 | D; 2.65 | Conditional probabilities not confused with privacy-loss ratios. |
| S25 | **Amplification theorem**; The effective factor is1+q(e^epsilon−1). | epsilon'=ln[1+q(e^epsilon−1)] for the scoped epsilonDP base mechanism. | E08 | C; 2.65 | Full sampling/adjacency assumptions on slide or concise attached line. |
| S26 | **Proof route**; Condition, couple, blend and compare. | TargetP≤cP'; four-step outline, c=1+q(e^epsilon−1). | E08 | M; 2.65 | Setup precedes proof; no incorrect “average the ratios” proof. |
| S27 | **Proof: decompose the event**; Excluding the changed record gives the same B. | P=qA+(1−q)B and P'=qA'+(1−q)B. | E08 | M; 2.65 | Same B justified by agreement of all other records. |
| S28 | **Proof: compare included worlds**; Replacing the target inside a common sample pays e^epsilon. | Couple same other m−1records; A≤e^epsilon A'. | E08 | D; 2.65 | Sampled datasets differ in exactly one record. |
| S29 | **Proof: couple inclusion to exclusion**; Replace the target by one uniformly chosen unused record. | K uniform(m−1)-subset of other records; j uniform outsideK; compare{1}∪K andK∪{j}. | E08 | D; 2.65 | Sampling sizes and choices specified; no ordered-position assumption. |
| S30 | **Proof: the excluded sample is uniform**; Each excluded m-subset has exactly m preimages. | Count probabilitym/[C(n−1,m−1)(n−m)]=1/C(n−1,m); then average baseDP to getA≤e^epsilon B. | E08 | M; 2.65 | Main proof supplies uniformity, not an assigned missing exercise; split if needed. |
| S31 | **Proof: blend the comparisons**; A convex combination uses both bounds on A. | A≤a e^epsilon A'+(1−a)e^epsilon B; choosea=q+(1−q)e^-epsilon. | E08 | M; 2.65 | a lies in[0,1]; no assertion A and B are independent. |
| S32 | **Proof: align the coefficients**; Both output terms acquire the same factor c. | a e^epsilon=c and q(1−a)e^epsilon+1−q=(1−q)c, derived one at a time. | E08 | M; 2.65 | Correct coefficient algebra; split rather than shrink. |
| S33 | **Proof: compare the mixtures**; The blended mixture is at most cP'. | P≤q a e^epsilon A'+[q(1−a)e^epsilon+1−q]B=cP'; swap neighbours for reverse. | E08 | M; 2.65 | Reverse direction explicit; inequalities valid even for zero events. |
| S34 | **Proof recap**; Hidden participation plus the coupled comparisons gives amplification. | One short labelled chain from P through blend to cP', with scoped epsilon' result. | E08 | M; 2.65 | Not merely the proof-outline bullets again. |
| S35 | **The small-epsilon shortcut has limits**; q epsilon approximates but does not equal the formula. | epsilon1,q.1→.158565, not.1; q1→epsilon handled by no-sampling case. | E08 | M; 2.67 | Small-epsilon condition on the approximation visible. |

### D. Release ledgers — 15 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S36 | **Release ledger**; Charge each fresh raw-data interaction. | Section03 divider with a running privacy total. | E07–E08 | S; 0.71 | Matches contents. |
| S37 | **Three answers spend one unit**; A basic ledger adds assigned query budgets. | Synthetic fresh answers with costs.4,.3,.3, cumulative1; formatting output adds0. | E07 | M; 3.57 | Claims a sufficient accounting bound, not exact privacy loss. |
| S38 | **Sampling changes each line item**; Three hidden sampled releases compose their amplified costs. | Fresh size-m samples atq.1, baseepsilon1 each; each.158565, total≈.475695. | E07–E08 | M; 3.57 | Each conditional mechanism meets theorem assumptions; hidden samples and fresh coins stated. |
| S39 | **Do not swap accountants**; PureDP amplification is not a sampled-Gaussian recipe. | Boundary card: fixed-size pureDP result versus other sampler/mechanism combinations needing their own theorem. | E08 | C; 3.57 | No Gaussian/RDP derivation or misleading q² shortcut. |
| S40 | **Audit what is actually released**; Privacy applies to the entire observed interface. | Dataflow annotated with raw-data access, public transforms, sampled identities held internal and final transcript. | E07–E08 | D; 3.58 | No unaccounted raw side channel in the worked ledger. |

### E. Synthesis and discussion — 10 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S41 | **Four rules, one transcript**; The full guarantee follows from explicit premises. | Single recap mapping postprocessing/no new access, composition/add, group/chain, sampling/scoped formula; keep only four concise roles. | E07–E08 | D; 4.55 | One global summary; split diagram if required, not four dense proof paragraphs. |
| S42 | **Check the hidden assumption**; Revealing sampled identities invalidates this amplification argument. | Synthetic visible-sample versus hidden-sample boundary; explicit answer “the scoped theorem cannot simply be reused.” | E08 | D; 4.55 | No claim of universal impossibility for every alternative protocol. |
| S43 | **Questions**; Discuss units, sampling and accounting. | Closer only. | E07–E08 | End; 0.9 | No future-topic theorem added. |

Target: **43 slides,120 minutes**; split proof steps as needed without changing the argument/time.


## Slide specifications: w01-problems.html (P2)


### A. Historical task and recall — 5 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S01 | **Randomized response beyond bits**; Two historical encodings use the same privacy contract. | Title names HW2Q1(a–b),2026, and categorical versus one-hot reports. | E09 | Title; 0.83 | Historical source, not newly invented assessment. |
| S02 | **Recall the ratio proof**; Bound changed factors, then sum over events. | BinaryRR channel and the one-record neighbour convention; all unaffected user factors cancel. | E03–E04 | M; 4.17 | No composition theorem prerequisite. |

### B. Categorical randomized response — 25 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S03 | **Categorical response**; A finite alphabet needs normalized probabilities. | Section01 divider. | E09 | S; 0.61 | Section title matches the task. |
| S04 | **Historical prompt: choose the weights**; Specify g(epsilon), normalize and prove DP. | HW2Q1(a): x_i∈{1,...,k}, truth weightg(epsilon), each other symbol weight1; release all nreports. | E09 | C; 3.05 | k≥2, epsilon≥0, required vector output not omitted. |
| S05 | **Student attempt: normalize the channel**; Work out probabilities before the privacy proof. | Prompt asks for truth probability, other-symbol probability and largest neighbour ratio; speaking pause, solution withheld until next slide. | E09 | C; 9.15 | Attempt time included; no fake new source attribution. |
| S06 | **Solution: exponential truth weight**; g(epsilon)=exp(epsilon) gives the desired ratio. | Normalizerexp(epsilon)+k−1; truth and each other output probabilities. | E09 | M; 3.05 | Exactly k probabilities sum to1. |
| S07 | **Solution: compare one user's outputs**; The largest ratio is exp(epsilon). | For changed input categoriesa,b, distinguish outputa, outputb and any third symbol; ratios e^epsilon,e^-epsilon,1. | E09 | M; 3.05 | Both directions covered; third case absent when k2 without issue. |
| S08 | **Solution: cancel unchanged users**; The full report-vector ratio has one surviving factor. | Product probability bound with unchanged records cancelled; then event summation. | E09 | M; 3.05 | No n epsilon accounting. |
| S09 | **Three symbols give simple probabilities**; At epsilonln3 the probabilities are3/5,1/5,1/5. | Newly chosen worked numbers beside the symbolic formula; verify normalization and ratio3. | E09 | M; 3.04 | Clearly a lecture illustration attached to the historical question. |

### C. One-hot randomized response — 25 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S10 | **One-hot response**; A category change flips two coordinates. | Section02 divider with one-hot vectors. | E09 | S; 0.61 | No unchanged-bit budget charge. |
| S11 | **Historical prompt: randomize the bits**; Choose a bitwise RR parameter and prove recordDP. | HW2Q1(b): encode category as kbits, randomize independently, release knbits for nrecords. | E09 | C; 3.05 | Output dimension and all independent coins clear. |
| S12 | **Student attempt: find the changed factors**; Compare two categories before setting the per-bit parameter. | Mark differing coordinates of two one-hot vectors; ask which likelihood factors survive. | E09 | D; 9.15 | Allows the student to discover two, not k, changed bits. |
| S13 | **Two bits change, not one**; Moving a one-hot1 changes the old and new positions. | e_a versus e_b, exactly two highlighted entries, others fixed. | E09 | D; 3.05 | A categorical row is still one protected record. |
| S14 | **Solution: use epsilon over two**; Each bit truth probability is e^(epsilon/2)/(1+e^(epsilon/2)). | BinaryRR formula with epsilon/2 substituted, independent bit randomization. | E09 | M; 3.05 | Does not use epsilon/k or epsilon per changing bit. |
| S15 | **Solution: multiply the two factors**; Two exp(epsilon/2) bounds give exp(epsilon). | Direct product-ratio cancellation across all unchanged bits/users; event summation after product bound. | E09 | M; 3.05 | Complete proof without invoking future composition. |
| S16 | **A numerical check catches the factor**; At epsilonln9 the bit truth probability is3/4. | Worst two-bit ratio3×3=9; use an explicit output with both maximizing factors if shown. | E09 | M; 3.04 | Example does not imply all outputs have ratio9. |

### D. Check and close — 5 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S17 | **The encoding determines the proof**; Count changed coordinates, not output dimension. | Single recap comparing categorical one factor versus one-hot two factors; both recordDP epsilon. | E09 | D; 4.17 | No unproved utility/optimality ranking. |
| S18 | **Questions**; Discuss normalization and neighbour scope. | Closer. | E09 | End; 0.83 | No new assessed task. |

Target: **18 slides,60 minutes**, including student attempts.


## Slide specifications: w02-problems.html (P4)


### A. Historical tasks and recall — 5 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S01 | **Support, sensitivity and clipping**; Historical questions test where privacy proofs fail. | Title attributes HW1Q5,Q7(a–b),2026. | E10 | Title; 2.5 | Three subproblems, not a new problem bank. |
| S02 | **Three proof tools**; Events, neighbour pairs and bounded sensitivity solve the tasks. | Contents: Uniform noise / Unbounded mean / Clipped mean; concise DP Recall in note. | E03,E10 | T; 2.5 | Divider names match;60-minute total includes attempts. |

### B. HW1Q5: bounded uniform noise — 15 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S03 | **Uniform noise**; Compact support can create an exclusive event. | Section01 divider. | E10 | S; 0.48 | Motivation not the solution alone. |
| S04 | **Historical prompt: replace Laplace noise**; Is the uniform-noise count O(epsilon)DP? | Binary count plus Uniform[-3/epsilon,3/epsilon],epsilon>0; ask prove best constant or disprove. | E10 | C; 2.42 | Noise width matches original Q5. |
| S05 | **Student attempt: compare supports**; Look for a measurable event absent in one world. | Two count values0 and1; draw shifted intervals without giving final T immediately. | E10 | D; 7.26 | Not a singleton-density argument. |
| S06 | **Solution: an uncovered interval**; T=(b,b+1] has positive mass only after the shift. | Setb=3/epsilon; count0 hasP(T)=0, count1 hasP(T)=min(1,1/(2b))>0. | E10 | M; 2.42 | Works for every epsilon>0, including narrow noise intervals. |
| S07 | **Solution: no finite pureDP parameter**; The DP inequality cannot bound positive mass by zero. | Order count1 asD, count0 asD'; contradictionP_D(T)≤e^epsilon'·0 for every finiteepsilon'. | E10 | M; 2.42 | Answers the O(epsilon) question by a stronger failure, not an approximateDP claim. |

### C. HW1Q7(a): unbounded means — 20 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S08 | **Unbounded mean**; Uniform fixed additive accuracy conflicts with pureDP. | Section02 divider, unbounded coordinate axis. | E10 | S; 0.56 | Scope is a worst-case mean-estimation guarantee. |
| S09 | **Historical prompt: uniform accuracy**; Disprove a0.9 accuracy guarantee at epsilon1 for every dataset. | For each fixedt≥0, require P(abs(M(D)−mean(D))≤t)≥.9 for allD∈R^n; ask contradiction. | E10 | C; 2.78 | Quantifier order and epsilon1 visible. |
| S10 | **Student attempt: separate two means**; One changed real coordinate can move the mean arbitrarily far. | Ask for neighbouring datasets whose radius-t success intervals are disjoint, includingt0. | E10 | C; 8.33 | The edge case is explicitly part of the attempt. |
| S11 | **Solution: choose strictly disjoint intervals**; Means0 and2t+1 avoid endpoint overlap. | Dallzero,D'firstcoordinate n(2t+1); A=[−t,t],B=[t+1,3t+1]. | E10 | M; 2.78 | Corrected construction labelled; archived solution is not copied uncritically. |
| S12 | **Solution: transfer probability using DP**; The first interval still has probability at least0.9/e in D'. | FromP_D(A)≥.9 and1DP deriveP_D'(A)≥.9/e>.1. | E10 | M; 2.78 | Direction of DP inequality correct. |
| S13 | **Solution: the masses exceed one**; The two disjoint success regions cannot both be likely. | P_D'(A)+P_D'(B)≥.9/e+.9>1, contradiction; show disjointness visually or in one qualifier. | E10 | M; 2.77 | Covers t0 and all finite t; no boundary atom loophole. |

### D. HW1Q7(b): a globally private clipped mean — 15 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S14 | **Clipped mean**; Restrict the query, not the privacy promise. | Section03 divider. | E10 | S; 0.48 | Global privacy versus conditional accuracy distinguished. |
| S15 | **Historical prompt: use public R**; Protect every input and be accurate on bounded data. | HW1Q7(b): algorithmR^n→R,epsilonDP on all inputs; error≤CR/(n epsilon) with probability.9 when everyx_i∈[-R,R]. | E10 | C; 2.42 | PublicR and “all inputs” not lost. |
| S16 | **Student attempt: locate the clipping**; Make one query with a finite global sensitivity. | Ask whether to clip data before averaging or merely assume the data are in range. | E10 | C; 7.26 | Does not reveal solution before student pause. |
| S17 | **Solution: clip before averaging**; The clipped mean has sensitivity2R/n everywhere. | clip each record→average→Lap(2R/(n epsilon)); prove sensitivity from two bounded clipped values. | E05,E10 | M; 2.42 | Mechanism private on unbounded raw domain; R0 handled in notes. |
| S18 | **Solution: quantify conditional accuracy**; If data are already bounded, only Laplace error remains. | Threshold2Rln10/(n epsilon), success.9,C=2ln10≈4.605. | E10 | M; 2.42 | No accuracy guarantee for raw unbounded mean falsely asserted. |

### E. Check and close — 5 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S19 | **Three failures, three checks**; Support, quantifiers and sensitivity must all be right. | One recap of support event / separated neighbours / public clipping; mark corrections as active adaptations of old solutions. | E10 | D; 4.17 | Source errors not silently reproduced or archived originals edited. |
| S20 | **Questions**; Discuss the guarantee domain. | Closer. | E10 | End; 0.83 | No new compulsory problem. |

Target: **20 slides,60 minutes**, including student attempts.


## Slide specifications: w03-problems.html (P6)


### A. Historical task and setup — 5 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S01 | **The statistical price of local privacy**; Compare two mechanisms at the same epsilon. | Title identifies Midterm2026Q1(a–c), printedpp1–2. | E11 | Title; 0.71 | Historical source and scope explicit. |
| S02 | **Three variance calculations**; Central, local and matching costs form the session. | Contents: Central estimate / Local estimate / Compare the costs. | E11 | T; 0.71 | Contents and three numbered dividers match. |
| S03 | **Fix the dataset first**; Only mechanism randomness contributes to this variance. | n fixed binary records, targetmu; independent local coins versus one central noise draw. | E11 | D; 3.58 | No extra population-sampling variance. |

### B. Part(a): central variance — 15 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S04 | **Central estimate**; A trusted curator adds noise once. | Section01 divider with trusted-curator boundary. | E11 | S; 0.58 | Does not erase raw-data trust cost. |
| S05 | **Historical prompt: state noise and variance**; Compute the exact Laplace noise and estimator variance. | Q1(a) asks for private release of fixed-data binary mean and its exact variance. | E11 | C; 2.88 | Sensitivity convention matches lecture. |
| S06 | **Student attempt: calibrate before calculating**; Use Delta1=1/n and VarLap(b)=2b². | Recall both facts, leave scale and final variance for student calculation. | E05,E11 | M; 8.65 | Work time included. |
| S07 | **Solution: one scaled noise draw**; Scale1/(n epsilon) gives variance2/(n²epsilon²). | Mean+Lap(1/(n epsilon)); substitution into2b², stepwise. | E11 | M; 2.89 | Scale not mistaken for standard deviation. |

### C. Part(b): local variance — 20 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S08 | **Local estimate**; Every user randomizes before collection. | Section02 divider with individual report boundary. | E11 | S; 0.56 | Same protected record and epsilon as central case. |
| S09 | **Historical prompt: variance after debiasing**; Compute exact variance of the supplied local estimator. | Q1(b) binaryRR probabilities, S=sumY_i; hatmu=[(e^epsilon+1)S/n−1]/(e^epsilon−1). | E11 | M; 2.78 | Formula algebra matches historical estimator; split statement if dense. |
| S10 | **Student attempt: start with one report**; Find VarY_i for each possible fixed bit. | State rho=e^epsilon/(1+e^epsilon); ask whether input0 versus1 changes Bernoulli variance. | E11 | C; 8.33 | Conditions on fixed bit, not a random population label. |
| S11 | **Solution: both bits have equal variance**; rho(1−rho) equals e^epsilon/(1+e^epsilon)². | Bernoulli(rho) versus Bernoulli(1−rho), same product. | E11 | M; 2.78 | Mean differs but variance does not. |
| S12 | **Solution: independent variances add**; VarS=n e^epsilon/(1+e^epsilon)². | Sum-of-independent-reports rule; state coin independence. | E11 | M; 2.78 | Not n² times the variance. |
| S13 | **Solution: debiasing rescales variance**; The exact local variance is e^epsilon/[n(e^epsilon−1)²]. | ApplyVar(aS+c)=a²VarS; cancel(e^epsilon+1)² visibly. | E11 | M; 2.77 | Constant offset contributes no variance. |

### D. Part(c): accuracy and sample size — 15 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S14 | **Compare the costs**; Local and central randomness scale differently with n. | Section03 divider. | E11 | S; 0.48 | No minimax claim. |
| S15 | **Historical prompt: small-epsilon comparison**; Approximate both variances and match sample sizes. | Q1(c) e^epsilon≈1+epsilon; distinguish n_c andn_l before equating. | E11 | C; 2.42 | Original approximation request preserved. |
| S16 | **Student attempt: keep the factor two**; Solve equal variance with different sample sizes. | Display central2/(n_c²epsilon²) and local leading1/(n_l epsilon²); ask relation. | E11 | M; 7.26 | Epsilon cancels, central2 retained. |
| S17 | **Solution: quadratic sample growth**; In the small-epsilon approximation n_l≈n_c²/2. | Derive the equation; n_c1000 gives illustrative n_l≈500,000. | E11 | M; 2.42 | Approximation prominently labelled, not exact for finiteepsilon. |
| S18 | **Exact equality retains epsilon**; The finite-epsilon factor approaches one half. | n_l=[epsilon²e^epsilon/(2(e^epsilon−1)²)]n_c²; explain ceiling for at-least-as-accurate integer count. | E11 | M; 2.42 | Completes rather than contradicts the approximate historical answer. |

### E. Check and close — 5 minutes

| ID | Proposed title; point | Required exhibit / reading | Evidence | Preferred component; ≈minutes | Acceptance |
|---|---|---|---|---|---|
| S19 | **Less trust costs more noise here**; These two mechanisms have different statistical scaling. | Single recap with trust boundary and centraln^-2 versus localn^-1 variance, fixed epsilon; scope “these mechanisms.” | E11 | D; 4.17 | Not a universal optimality claim; fixed-data setting retained. |
| S20 | **Questions**; Discuss exact versus approximate comparison. | Closer. | E11 | End; 0.83 | No further assessed task. |

Target: **20 slides,60 minutes**, including student attempts.


## Shared surfaces and archive acceptance (P0/P7)
1. **Archive all six legacy topic folders.** Move `01-dp`, `02-generative`, `03-memorization`, `04-mia`, `05-unlearning`, `06-watermark` into `courses/privacy/lectures/backup/` with their assets/notes/LaTeX intact. Preserve their teaching text and unselected proofs; only path and outline repairs necessitated by the extra directory level. Do not “fix” archived scientific claims. Report old→new manifest and content-preservation check after ignoring the precisely identified link/path changes. No exam/ or overleaf/ edits.
2. **Active maps.** Create the six parent-v3 active folders' OUTLINE stubs and a complete14-week map. Only first-folder decks exist now; other folders are marked planned, with no fake completed counts or links to nonexistent files. Add backup OUTLINE and separate archive from the active syllabus. Update course/root lookup only where the restructure changes locations or the active map. Recompute actual new section/theorem line pointers and page totals; do not inherit stale parent line numbers.
3. **Inbound links.** Inventory references to the moved folders repository-wide. Fix actual relative links and precise outline lookups caused by these moves, including other courses' pointers to an archived source. This is a narrow repair allowance, not rewriting sibling decks. Record every out-of-folder touched path and reason. Shared `reference/`, scripts/, exam/, overleaf/ and unrelated teaching content remain untouched; if a prohibited file contains a blocking link, return a decision rather than edit it silently.
4. **Contents/dividers and IDs.** Contents required for three or more sections; the W3problem contents is specified, while the two-section W1problem does not require one. Any added structural page gets a fresh ID and a reported mapping, without compressing explanations. Only a single global summary per deck; local proof chains remain. Structural IDs and paired notes count in totals. Main slides avoid opaque cross-deck/week references; syllabus and filename week numbers are fine.
5. **Notes.** Exactly one article per slide, same ID/title/order, meaningful Message→Explanation→Details. Sources and all correction qualifiers consistent between slide/title/body/message/math. Historical prompts and worked solutions attributed. No lecture-dependent holes in problem solutions. Verify narrow-note rendering, long equations, links and source anchors. Default type sizes preserved; no4+line undifferentiated black-prose slabs on main slides.
6. **Proof presentation.** Split if an equation proof has too many lines or proof and diagram compete. Every four-or-more-step proof has setup→outline→steps→recap. W2exponential privacy explicitly includes its outline/recap. A vectorRR or problem proof expanded into4+logical steps also needs the bracket; do not use the target count to omit this. Conversely no redundant roadmap for a truly short proof. All selected main proofs are visible, not pushed wholly to notes.
7. **Readability/render checks.** Check all six main decks at final slide size, including live footer/citation/pagination overlap, wraps, equation alignment and semantic diagram labels; check notes at a narrow viewport. No font reduction or global spacing hacks. Lint flags alone cannot approve. For any original computed figure, record its formula/inputs/parameters and the repo path of the inline figure code or regenerating code in the work report so the evidence register can cite the actual artifact. Screenshots/render artifacts are for internal review, not an unsolicited PDF to Albert. If canonical runtime behavior causes a local collision, repair within allowed deck surfaces or report it; no shared reference edits.
8. **Historical correctness.** W1direct two-bit proof; W2positive-probability event/strictly disjoint intervals/globally private clipping; W3fixed-data variance/exact-vs-asymptotic equation. Original exams/homeworks remain unchanged; the session explicitly labels its corrected proof/adapted solution. All newly chosen numbers are illustrative, not historical wording or measured results.

## Handoff and review acceptance
Complete this folder, commit it, and send the work pointer promptly; do not start folder2. The work report gives exact branch/head/content/ID-only SHAs, every new commit and its purpose, package completion, full planned-ID→actual-ID/page and old-source→new-page mappings, deviations, unresolved source/plan issues, out-of-folder touch allowlist, checks and exact pages render-inspected. Include all six actual deck counts, notes counts and teaching budgets. Keep independent content and log-only commits distinguishable. Copy reviewer files unchanged into the tracked job record; do not edit the working folder.

slides-review will review the exact named commit, then report each received commit briefly to Albert. Approval is not implied by a checkpoint or commit. Three review rounds maximum; blocking issues only trigger revisions. On approval, a log-only closeout is verified before parent integration and the next detailed folder work order. No separate folderPR, no merge or deletion authorization. Actual session limits use the parent five-hour checkpoint/resume protocol; none has been detected at release.
