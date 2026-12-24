# Second-folder stage4: private learning, W4–W6

## Changes from plan-v1 (round1 correction)
This version supersedes plan-v1 without changing the approved audience, argument, scope, section times, packages or historical problem selection. The 246-page implementation is an acceptable expansion of the original220-page target; keep its stable IDs and paired notes. Further necessary splits are allowed without increasing teaching time.

1. **Planner correction:** P3 S14/S48 now asks about certification at a specified order, rather than falsely forbidding every mixed-order sum (E18).
2. **Planner correction:** P3 S46 and P5 S36 distinguish approximate numeric displays from certified pairs; round upward when reporting a decimal privacy guarantee (E19).
3. **Planner clarification:** E17 supersedes E13's ambiguous cross-term correction wording. The HW3 expectation step is valid; retain its expanded explanation, labelled as elaboration.
4. Require the existing change-of-measure, Laplace and coin-law premises, and the correct KL direction, in the relevant slides/notes (E20). These do not add theory units or proofs.
5. Review-r1 identifies exact affected delivered IDs/pages. P7 refreshes only affected outlines/counts/checks. Canonical prose spacing is not a fitting variable; use splits instead. No first-folder/F09, archive or shared-file work is authorized.

## Authority, audience and argument
Parent `2026-12-23-privacy-14week-refactor` plan-v2 stages1–3 approved by Albert2026-12-23 20:15KST; plan-v3 governs sequential execution. First-folder review/closeout/integration passed; exact baseline B=`5fa47e3e8c402327f2b0d04dc401c18a4d73242d`. This is a complete work order for **only folder2**. Master's audience, rigorous mode throughout, elementary probability/calculus/linear algebra assumed. Explain supervised learning before gradients and private training; do not assume familiarity with deep-learning architectures.

Argument: **control an output's privacy loss → keep a composable moment bound → apply that bound to a fully specified training procedure.** W4 establishes approximate DP and a complete Gaussian proof. W5 preserves Gaussian divergence, adaptive composition and conversion proofs. W6 explains the learning task, derives clipping sensitivity and the accounting chain, and states rather than derives a sampler-specific accountant. Each week120min lecture+60min historical problems; no diffusion material, not even a motivation detour. Existing depth retained by selecting these proofs, not by adding KL-DP/advanced composition/ERM utility/PATE/FL branches.

## Files, packages and baseline map
All new teaching paths are under `courses/privacy/lectures/02-private-learning/`:

| Package | Main file and paired note | Dependency |
|---|---|---|
| P1 | w04-approximate-dp.html; w04-approximate-dp-note.html | accepted pure DP/sensitivity concepts |
| P2 | w04-problems.html; w04-problems-note.html | accepted Laplace, composition and post-processing; not P1 Gaussian theorem |
| P3 | w05-renyi-accounting.html; w05-renyi-accounting-note.html | P1 loss-tail definition and Gaussian setup |
| P4 | w05-problems.html; w05-problems-note.html | P1 approximate DP; elementary expectations |
| P5 | w06-dp-sgd.html; w06-dp-sgd-note.html | P1/P3 Gaussian and RDP contracts |
| P6 | w06-problems.html; w06-problems-note.html | P1 Gaussian density; P3 divergence distinction |
| P7 | leaf and ancestor OUTLINE.md, final contents/dividers/counts/checks | after P1–P6 assembled |

Each P1–P6 owns all IDs and note articles in its pair; no cross-package source edits. slides may add local `checks/` numeric-verification code and `figs/` if needed; shared scripts/ and reference/ remain untouched. No tech companion: required proofs stay on main slides, elaboration in notes. P7 may update `courses/privacy/lectures/OUTLINE.md`, `courses/privacy/OUTLINE.md` and root `OUTLINE.md` only for this folder's pointers/counts/status and E14's first-folder map correction. No first-folder teaching or note edits (F09 stays deferred), archive changes, exam/, overleaf/ or canonical notes/ edits.

| Baseline at B | Pages / exact content | Adaptation |
|---|---|---|
| backup/01-dp/dp4-approximate-dp.html | pp4–20 approximate DP/privacy-loss;28–43 Gaussian | P1; repair interpretation and missing constant argument |
| backup/01-dp/dp6-rdp.html | pp14–16,22–35 definitions/properties;43–54 Gaussian/accounting | P3; one coherent proof route, upper-bound language |
| backup/01-dp/dp5-erm.html | pp4–9 learning;33–44 gradient ladder/clipping;45–58 accounting/boundaries | P5; replace unsupported generic formula with a scoped accountant interface; no utility theorem |
| backup/01-dp/dp7-ml-paradigms.html | pp16–23 privacy boundary | P5 scoped model-release explanation only |
| exam/hw2.tex | Q3a–c lines148–167, solution169–184 | P2; clipping/noise correction/total denominator |
| exam/midterm25.pdf | Q2a–c, printedpage2/5 | P4; checked PDF, no guessing locators |
| exam/hw1.tex | Q4a–b lines175–198 | P4 short counterexample comparison |
| exam/hw3.tex | Q4 lines235–241, solution243–259 | P6; isolated Gaussian KL task, corrected notation/density |

IDs restartS01 per new deck; qualify IDs by filename in reports. Draft first, then a separate ID-only commit adds matching data-slide-id attributes to slides/articles, including structural pages. Later splits keep original IDs and add suffixes, never renumber. Record old source page/title→newID/page, including omitted branches. Final counts are targets, not caps.

## Coverage
| Requests | Where / interpretation | Packages |
|---|---|---|
| C01–C03,C07 | three-week rigorous argument, full selected proofs,120min each | P1/P3/P5 all IDs |
| C04–C05 | historical Q3 regression, M25Q2/HW1Q4, HW3Q4,60min including attempts | P2/P4/P6 all IDs |
| C06,C10 | omitted breadth remains archival; zero active diffusion | all |
| C08,C13 | supervised-task and trust context before private gradients; no premature LLM survey | P5 S03–S12,S39–S46 |
| C09 | archive already accepted; preserve it | no new archive work |
| C11,C18 | implement approved W4–W6 map | P7 |
| C12,C14 | more stepwise slides, exhibits/emphasis instead of black text walls | every main/note pair |
| C15–C17 | LiRA, early watermarking and recent agent topics unchanged and held | later folders; map only |
| C19–C20 | finish/commit/review/integrate folder2 before folder3 | all; parentv3 |
| C21–C22 | actual limit→checkpoint/+5h; every new commit reported for Slack | work report; parentv3 |

## Common slide contract
Each table row is one slide spec. **Must:** its point/content/exhibit, source qualifications and acceptance test. **Prefer:** title and component. **Slides decides:** compliant layout, phrasing and extra stepwise splits. A proposed title is a title, not permission to omit the Point line when it does not state a takeaway. One exhibit per page; a theorem/proof equation is an exhibit. Main slides keep all theorem assumptions, essential algorithm conventions and proof steps. Notes do not replace them.

Component vocabulary: Title=title-slide; TOC=toc-list; Sec=section-slide; M=math-block; C=card; D=diagram-flow; End=end-slide. These are vocabulary suggestions, never CSS/layout dimensions. Respect canonical type/spacing; no reduced line-height, proof-label type or font-size rescue. A table costs its full row count including header; avoid math+table+highlight combinations. At most one three-row math block plus one single-row display. Four-step proofs get setup→outline→steps→labelled equation-chain recap; recap chains must also fit, splitting earlier steps rather than cramming a four-row display.

Every row has a paired note article with same ID/title/order, Message→Explanation→Details/sources. Explain its exhibit in reading order, expand its algebra, specify its probability space and exact source locator, and record teaching time. Any row-specific note detail below supplements this universal contract. Historical statement articles preserve original task wording, with explicit adaptation/correction labels; include full checked solutions and likely student mistakes. No date inferred for HW3 (E15). No filler activity or excluded theorem hidden in compulsory notes.

Timing: section totals below are exact approved budgets; row minutes are teaching allocations including pauses, not rigid speech lengths. Additional splits divide their parent allocation. Every content slide must be rendered, and notes checked at normal and narrow widths. All diagrams here are original mathematical/synthetic explanations, not redrawn empirical results; no canonical paper chart is needed. If numeric/density geometry is plotted, local reproducible formulas/checks and truthful axes are mandatory.

## Mathematical guardrails
1. **W4 definition:** event slack, not “pure DP except on a universal delta event.” Tail bound is sufficient only. Use ordered pairs, density notation, a fixed sampling law for loss. All sensitivity examples default to fixed-public-size replace-one.
2. **W4 proof repair:** E03 gives the exact short proof to teach. Main theorem states0<epsilon<1,0<delta≤1/2,Delta2>0. Do not handwave away the threshold correction; the half-Gaussian tail lemma proves the classical sufficient scale on this explicit range. Constant query and zero displacement are separate easy cases. No optimal calibration/new Gaussian theorem.
3. **W5:** r(alpha) means an upper bound, not exact total privacy loss. Gaussian pair divergence equality precedes sensitivity inequality. Adaptive composition is conditional per transcript, not independent steps. Conversion yields a sufficientepsilon; minimize only that bound, at a commonalpha. No advanced-composition theorem/proof or KL-DP taxonomy.
4. **W6:** default course adjacency is replace-one, but the Poisson implementation explicitly adopts add/remove. Show bothC and2C sensitivity, label which accountant applies. Public fixedB>0 normalizes the noisy sum; never silently use random batch size/private dataset size. q,z,C,T and schedule are fixed/public; fresh independent sampling/noise. Treat a valid sampler-specific r_alpha(q,z) as a sourced black box, not q² folklore or the archive's unsupported noise theorem. The only numeric accounting example here usesq1.
5. **Problems:** E11–E13, as corrected/qualified by E17/E20, are full solution contracts. The Laplace recall requires epsilon>0 and0<Delta<infinity for its density; zero sensitivity is noiseless. All chosen numerical values are illustrative, not part of the old exam. Do not repair source files themselves. Original HW2 second scale omitsepsilon; original HW3 variance indices/density normalizer need corrections. Privacy proof and utility claim are kept distinct.

# P1 — w04-approximate-dp.html

## A. Motivation —20min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S01 | Approximate DP and Gaussian noise; useful vector releases motivate controlled slack. Title framing only. | E02–E04 | Title;.5 |120min rigorous lecture. |
| S02 | From events to noise; contents: Additive slack / Privacy loss / Gaussian noise / Vector releases. | E02–E04 | TOC;.5 | Four matching dividers. |
| S03 | Additive slack; section01: rare events still need a mathematical rule. | E02 | Sec;.5 | Not a generic failure-probability claim. |
| S04 | Recall the event guarantee; pure DP compares every event across replace-one neighbors. Display full quantifiers/epsilon≥0. | E01–E02 | C;3 | Recall, not a new definition; randomness is mechanism randomness. |
| S05 | Shifted Gaussians overlap; two equal-variance densities have common support but changing ratios. Read means and sharedSD first. | E03 | D;3 | Qualitative schematic or exact normalized curves, not data. |
| S06 | A far tail defeats pure DP; foru−v>0, log(p/q)=(u−v)(y−u)/sigma²+(u−v)²/(2sigma²) grows without bound. | E03 | M;3 | Positive-measure tail event, not singleton-probability division. |
| S07 | Approximate differential privacy; state P(S)≤e^epsilon Q(S)+delta for every ordered neighbor/event. | E02 | C;3 | epsilon≥0,0≤delta<1; delta0 recovers pure DP. |
| S08 | Multiplicative versus additive; show Q(S)=0 and Q(S)>0 in separate anchored expressions. Slack can permit a previously impossible event. | E02 | M;3 | No claim that likelihood ratios are bounded outside massdelta for every mechanism. |
| S09 | Delta is event slack; dataset-or-bot example permits catastrophic disclosure, but its explicit coin is not a universal interpretation. | E02 | D;3.5 | “Not universally a leak probability” on main; no unsupported safe-delta recommendation. |

## B. Privacy loss —30min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S10 | Privacy loss; section02: compare densities at the same observation. | E02 | Sec;.5 | Same outcome in both worlds. |
| S11 | Two laws, one output; fix neighbors, P=M(D),Q=M(D'), densitiesp,q; outputY drawn underP. | E02 | D;2.5 | Sampling law visible before defining random loss. |
| S12 | The log-density ratio; L(y)=ln(p(y)/q(y)), then randomvariableL(Y). Larger positiveL favorsP overQ. | E02 | M;2.5 | Densities not point probabilities; zero-support convention in note. |
| S13 | Pure DP bounds loss; for all ordered pairs L≤epsilon almost surely, with reverse bound from swapping neighbors. | E02 | M;2.5 | Almost-sure qualifier, not pointwise at arbitrary density versions. |
| S14 | A tail condition suffices; theorem: P[L>epsilon]≤delta for all ordered neighbors implies approximate DP. | E02 | C;3 | “Sufficient, not equivalent” visible. |
| S15 | Typical outputs, exceptional loss; shaded loss-law tail beyondthresholdepsilon illustrates only the lemma's hypothesis. | E02 | D;2.5 | Not relabelled as the definition; binary counterexample in note. |
| S16 | Proof route; goal event bound, steps: partition / rare part / ratio part / combine. | E02 | M;2 | Outline fits element budget with target. |
| S17 | Proof: partition the event; defineG={p≤e^epsilon q} and split anyS intoS∩G,S∩G^c. | E02 | M;3 | At most three display rows. |
| S18 | Proof: bound the rare part; P(S∩G^c)≤P(G^c)≤delta. | E02 | M;2.5 | Probability underP; arbitraryS. |
| S19 | Proof: integrate the ratio; onG, integratep≤e^epsilon q overS∩G, then enlarge toS. | E02 | M;3 | Integral/sum logic complete on main. |
| S20 | Proof: combine both pieces; labelled chainP(S)≤e^epsilon Q(S∩G)+P(G^c)≤e^epsilon Q(S)+delta. | E02 | M;3 | One chain, no repeated bullet roadmap. |
| S21 | Keep the directions distinct; repeat for swapped neighbors; the bad set can depend on the pair and direction. | E02 | D;3 | No universal dataset-independent failure flag; note has the explicit .55/.45 counterexample. |

## C. Gaussian proof —45min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S22 | Gaussian noise; section03: sensitivity controls the mean shift. | E03 | Sec;.5 | Matches contents. |
| S23 | Recall Euclidean sensitivity; Delta2=supneighbors norm(f(D)−f(D'))2; public adjacency and vector range. | E03 | M;2 | Contrast L1 in one short line, no norm-comparison detour. |
| S24 | The noise mechanism; releasef(D)+Z, Z~N(0,sigma²I), independent coordinates; standard deviation is sigma. | E03 | D;2 | Noise independent of data, given fixed public parameters. |
| S25 | A sufficient Gaussian scale; theorem with0<epsilon<1,0<delta≤1/2 andsigma≥Delta2 sqrt(2ln(1.25/delta))/epsilon. | E03 | C;3 | Range and “sufficient” on main; Delta2>0, constant case in note. |
| S26 | Only the shift matters; two neighboring centers separated byv; project noise onto that direction. | E03 | D;2 | Orthogonal components cancel in density ratio, not disappear from released vector. |
| S27 | Proof route; target loss-tail≤delta; steps: log ratio / Gaussian law / tail bound / scale choice. | E03 | M;2 | Four stages; no proof hidden only in note. |
| S28 | Proof: cancel normalizers; scalarP=N(u,sigma²),Q=N(v,sigma²); express log ratio as difference of squares. | E03 | M;2.5 | Correct exponent sign and identical covariance. |
| S29 | Proof: cancel quadratic terms; expand to (u−v)(y−u)/sigma²+(u−v)²/(2sigma²). | E03 | M;2.5 | Call this difference-of-squares cancellation, not a nonexistent completed square. |
| S30 | Proof: substitute the output; Y=u+sigmaN yieldsL=(u−v)N/sigma+(u−v)²/(2sigma²). | E03 | M;2.5 | Abstract form precedes substitution; signed shift handled by normal symmetry. |
| S31 | Proof: read the loss law; a=abs(u−v)/sigma givesL~N(a²/2,a²); a0 givesL0. | E03 | M;2.5 | Variance versusSD clear; zero shift not divided by. |
| S32 | Proof: project vector noise; v·Z~N(0,sigma²norm(v)²); brief rotation argument. | E03 | D;2.5 | Isotropic covariance and fixedv; full derivation in note. |
| S33 | Proof: recover the same law; vectorL=norm(v)²/(2sigma²)+v·Z/sigma², hencea=norm(v)/sigma. | E03 | M;2.5 | No extra dimension factor in loss variance. |
| S34 | A usable Gaussian tail; forN standard normal,t≥0, P(N>t)≤(1/2)e^(−t²/2). | E03 | M;3 | Show short integral shift phi(t+u)=e^(−t²/2−tu)phi(u) and bound, split if needed. |
| S35 | Proof: standardize the loss; for a>0,P[L>epsilon]=P[N>epsilon/a−a/2]. | E03 | M;2.5 | No squaring a negative threshold before checking its sign. |
| S36 | Proof: check the threshold; letc=sqrt(2ln(1.25/delta)); a≤epsilon/c gives t≥c−epsilon/(2c)>0. | E03 | M;3 | delta≤1/2 makesc>1; monotonicity in a explained. |
| S37 | Proof: keep the correction; t²≥(c−epsilon/(2c))²≥c²−1, so tail≤(2sqrt(e)/5)delta<delta. | E03 | M;3.5 | Expand/cancel visibly across at most3rows or split; never drop correction unjustifiably. |
| S38 | Proof: close the event bound; labelled chainP(S)≤e^epsilonQ(S)+P[L>epsilon]≤e^epsilonQ(S)+delta. | E02–E03 | M;3 | Same argument uniform in ordered pairs; all proof assumptions carried. |
| S39 | Sufficient is not optimal; scale has proved scope, not the least possible noise. Constant query needs no privacy noise. | E03 | C;3.5 | No arbitrary-epsilon extrapolation or analytic-calibration detour. |

## D. Vector example —15min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S40 | Vector releases; section04: one record may affect many counts. | E04 | Sec;.5 | Concrete query before norms. |
| S41 | One record changes many counts; each row is a d-bit vector andf(D)=sum rows in{0,...,n}^d. | E04 | D;3 | Not a one-hot histogram or range{0,1}^d. |
| S42 | Two norms, different growth; all-zero to all-one replacement attains Delta1=d,Delta2=sqrt(d). | E04 | M;3.5 | Upper bound and attaining example; public fixed n. |
| S43 | Gaussian noise uses Euclidean sensitivity; d100,epsilon.5,delta10^-5 givesDelta2=10 andsigma≈96.90. | E04 | M;4 | Parameter substitution before number; sufficientSD, not exact minimum. |
| S44 | Compare like-named scales; Laplace scale200 versus GaussianSD96.90, with pure versus approximate privacy explicitly separated. | E04 | D;4 | No universal utility ranking; variance distinction in note. |

## E. Recap —10min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S45 | From loss to release; single global summary: neighbor shift→loss law→tail→event guarantee. | E02–E04 | D;4 | One closing summary, all arrows justified. |
| S46 | Check the guarantee; “Is delta always a leak probability?” Answer: no, it is event slack; “Does finite Gaussian noise give pure DP?” No for a nonzero neighboring shift. | E02–E03 | C;5 | Answers on main; use two stepwise pages if too dense. |
| S47 | Questions; discuss mechanism, assumptions and accounting need. | E01 | End;1 | No second recap or new theorem. |

Target47pages,120min; splits allowed without new content/time.

# P2 — w04-problems.html

## A. Recall —5min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S01 | Private regression from stable statistics; historicalHW2Q3a–c, adapted classroom algorithm. | E11 | Title;.5 |60min; source identity without inventing course offering. |
| S02 | Three linked tasks; contents: Unstable slope / Private statistics / Total algorithm. | E11 | TOC;.5 | Same three dividers. |
| S03 | Recall sensitivity and composition; Lap(Delta/epsilon), additive budgets and output-only post-processing. | E01,E11 | C;4 | Split recall if needed; independent mechanism coins and fixed public n. |

## B. Unstable slope —15min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S04 | Unstable slope; section01: a ratio can be sensitive despite bounded inputs. | E11 | Sec;.5 | No undefined-ratio counterexample. |
| S05 | Historical task: slope sensitivity; boundedpairs[-b,b],OLS through originSxy/Sxx; ask why sensitivity is unbounded. | E11 | M;1.5 |b>0, fixedn; denominator convention not used to fake proof. |
| S06 | Try a shrinking denominator; attempt: construct neighbors with positive denominators and slopes separating without bound. | E11 | C;6 | Instructor pauses; solution not shown yet. |
| S07 | Choose a legal pair; D firstrow(b,0),D_u firstrow(u,b),others(0,0),0<u≤b. | E11 | D;3 | Both datasets satisfy domain for anyb>0. |
| S08 | The slope diverges; slopes0 andb/u, so sup difference is infinite asu↓0. | E11 | M;3 | Bothdenominators positive; one replaced row. |
| S09 | Define the baseline at zero; choose nonprivate slope0 whenSxx0, but this does not fix unbounded sensitivity. | E11 | C;1 | Main proof does not depend on this extension. |

## C. Private statistics —15min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S10 | Private statistics; section02: release numerator and denominator separately. | E11 | Sec;.5 | Goal is a mechanism, not raw-ratio noise. |
| S11 | Historical task: bounded changes; derive sensitivities ofSxy=sumxy andSxx=sumx². | E11 | M;1 |At most one changed row. |
| S12 | Try both ranges; attempt: find contribution ranges and pairs attaining each maximum. | E11 | C;5 |Student time included. |
| S13 | Products have width2b²; xy∈[-b²,b²], soDeltaSxy=2b². | E11 | M;3 |Show(b,b) versus(b,−b) attains bound. |
| S14 | Squares have widthb²; x²∈[0,b²], soDeltaSxx=b². | E11 | M;3 |Not2b²;0 versusb attains bound. |
| S15 | Separate budgets add; allocatingepsilon/2 to each statistic gives anepsilon-DP pair. | E01,E11 | D;2.5 |No incorrect use of parallel composition on shared rows. |

## D. Total algorithm —20min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S16 | Total algorithm; section03: every real input and every noisy denominator needs an output. | E11 | Sec;.5 |Deterministic total post-processing. |
| S17 | Adapted historical task; design the private algorithm for arbitrary realpairs using public b,epsilon; fixed tau>0 is an added stabilization convention. | E11 | C;1.5 |Explicitly replaces original implementation submission; original in note. |
| S18 | Try the complete pipeline; attempt: clip, noise scales, budget proof, denominator rule. | E11 | D;6 |Four named prompts, no hidden answer. |
| S19 | Clip before computing statistics; clipx andy separately to[-b,b], then sum products/squares. | E11 | D;2 |Privacy on original unbounded domain, target is clipped data. |
| S20 | Calibrate both noises; Atilde=Sxy+Lap(4b²/epsilon),Btilde=Sxx+Lap(2b²/epsilon), independent. | E11 | M;3 |Label original second-scale missingepsilon as a correction; general split in note. |
| S21 | Stabilize the denominator; releaseAtilde/max(Btilde,tau), publictau>0. | E11 | M;3 |Defined for every output; not unbiasedOLS or an accuracy guarantee. |
| S22 | The privacy proof follows the path; clipping preserves neighbors→two Laplace guarantees→composition→total post-processing. | E01,E11 | D;2 |Fresh coins independent; rawdenominator not consulted after release. |
| S23 | A small denominator changes the estimate; E11 numbers giveAtilde2,Btilde.25,tau.5,slope4. | E11 | M;2 |Chosen noise realization labelled; full arithmetic in note, no simulated claim. |

## E. Check —5min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S24 | Privacy and accuracy are separate; single recap: bounded statistics give privacy; unstable ratios still need utility analysis. | E11 | D;4 |Ask whether tinydenominator is safe foraccuracy; explicitanswer“not guaranteed.” |
| S25 | Questions; check scale, clipping and denominator assumptions. | E11 | End;1 |No new exercise labelled historical. |

Target25pages,60min.

# P3 — w05-renyi-accounting.html

## A. The accounting question —15min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S01 | Rényi DP and privacy accounting; repeated releases need a composable guarantee. | E05–E07 | Title;.5 |120min, rigorous. |
| S02 | Track, add, convert; contents: Accounting question / Rényi cost / Gaussian composition / Reported guarantee. | E05–E07 | TOC;.5 |Four matching dividers. |
| S03 | Accounting question; section01: training reuses records. | E05 | Sec;.5 |Motivation before formulas. |
| S04 | Recall the privacy-loss setup; fixed neighborsP,Q,L=ln(p/q),Y~P, and approximate-DP event inequality. | E02,E05 | C;4 |Split recall if necessary; all distributions named. |
| S05 | One output can require many accesses; repeated noisy queries feed later queries before a final release. | E06 | D;5 |Arrows label outputs/transcripts; not necessarily independent steps. |
| S06 | Retain a curve of bounds; rather than choose oneepsilon/delta pair early, keep order-dependent cost and convert once. | E05 | D;4.5 |No unproved advanced-composition comparison; no numerical improvement claim. |

## B. Rényi setup —25min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S07 | Rényi cost; section02: exponential moments retain tail information. | E05 | Sec;.5 |Not a KL-DP taxonomy. |
| S08 | Recall expected log ratios; KL(P∥Q)=E_P L is an average, not a pointwise bound. | E05 | M;3 |Define KL briefly; no fabricated probability law forL. |
| S09 | Higher losses get more weight; exp((alpha−1)L),alpha>1 emphasizes large positive loss. | E05 | M;3 |Illustrative function, not a normalized loss distribution or empirical curve. |
| S10 | Rényi divergence; defineD_alpha=ln integralp^alpha q^(1−alpha)/(alpha−1). | E05 | C;4 |Natural logs,alpha>1; support/infinity conventions in note. |
| S11 | Change the sampling measure; under P absolutely continuous with respect to Q, q(p/q)^alpha=p(p/q)^(alpha−1), integrated over outputs. | E05,E20 | M;3 |State the premise on main; distinguish the singular case in notes. Which expectation is underQ andP remains explicit. |
| S12 | The moment identity; exp((alpha−1)D_alpha)=E_P exp((alpha−1)L). | E05 | M;4 |Identity before accounting; no extra logarithm factor. |
| S13 | Rényi differential privacy; all ordered neighbors satisfyD_alpha≤r(alpha). | E05 | C;4 |r is an upper bound at a fixedalpha, not approximate-DPepsilon. |
| S14 | Keep one order across steps; one ledger column peralpha, one cost per mechanism. | E05–E06 | D;3.5 |Use bounds at the same target order; do not claim every mixed-order sum is meaningless. A higher-order bound can be used at a lower order (E18, note only); finite grid versus full curve distinguished in note. |

## C. Gaussian divergence and composition —35min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S15 | Gaussian composition; section03: a tractable pair makes the ledger concrete. | E06 | Sec;.5 |Same spherical covariance throughout. |
| S16 | Gaussian divergence has a closed form; theoremD_alpha(N(u,sigma²I)∥N(v,sigma²I))=alpha norm(u−v)²/(2sigma²). | E06 | C;3 |alpha>1,sigma>0,dimensiond; equality for this pair. |
| S17 | Set up the pair; two centersu,v and common covariance; density normalization labelled once. | E06 | D;2 |No sensitivity bound substituted before pair calculation. |
| S18 | Proof route; target divergence, steps: integral / expand / complete square / normalize. | E06 | M;1.5 |No second MGF proof required. |
| S19 | Proof: combine density powers; integralp^alpha q^(1−alpha) has one Gaussian prefactor. | E06 | M;2 |Powerssumto1; write normalizedprefactor correctly. |
| S20 | Proof: expand the quadratic; alpha norm(y−u)²+(1−alpha)norm(y−v)² has mixedcenterw=alpha u+(1−alpha)v. | E06 | M;2 |1−alpha is negative; w need not lie between centers. |
| S21 | Proof: complete the square; exponent quadratic becomesnorm(y−w)²+K, withK independent ofy. | E06 | M;2 |DefineK=alpha normu²+(1−alpha)normv²−normw². |
| S22 | Proof: evaluate the constant; K=alpha(1−alpha)norm(u−v)². | E06 | M;2 |Sign negative for distinctcenters; expanded cross term in notes. |
| S23 | Proof: integrate the normalized density; integral shiftedGaussian=1, leavingexp(alpha(alpha−1)norm(u−v)²/(2sigma²)). | E06 | M;2 |Negative exponent times negativeK givespositive remaining exponent. |
| S24 | Proof: take logarithms; labelled integral→constant→divergence chain closes the equality. | E06 | M;2 |At most3rows; coefficientalpha, notalpha−1. |
| S25 | Sensitivity gives a mechanism bound; norm(u−v)≤Delta2 yieldsr(alpha)=alpha Delta2²/(2sigma²). | E06 | M;2 |“At most”; equality only for an attaining pair, if present. |
| S26 | Adaptation changes the next query; a fixed first output selects a second private mechanism. | E06 | D;2 |Compare same history in both worlds, not separately drawn histories. |
| S27 | RDP costs add; adaptive theorem with commonalpha, conditional uniformboundsr1,r2 for everyfixed history. | E06 | C;3 |Joint transcript is(alpha,r1+r2)-RDP, not necessarily exact divergence. |
| S28 | Proof: factor the joint ratio; p12/q12=(p1/q1)(p2(.giveny1)/q2(.giveny1)); nest theQ expectation. | E06 | M;2 |Conditioning, not independence, justifies factorization. |
| S29 | Proof: bound the inner moment; conditional moment≤exp((alpha−1)r2), uniformly iny1. | E06 | M;2 |Uniform conditional guarantee does not follow from only a marginal guarantee. |
| S30 | Proof: bound the outer moment; multiply byexp((alpha−1)r1), then log/divide. Iterate toT by induction. | E06 | M;2 |Three-step proof needs no redundant roadmap/recap; Tsum visible. |
| S31 | Post-processing preserves the bound; data-independent channel using only private output cannot increaseRDP. | E06 | C;2 |Fresh independent coins if randomized; briefDPI explanation in note. |
| S32 | Add the Gaussian costs; r_total(alpha)≤alpha sum_t Delta_t²/(2sigma_t²) for fixed public conditional bounds. | E06 | M;1 |Not an exact arbitrary-transcript equality or sampled-accountant formula. |

## D. Conversion and example —35min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S33 | Reported guarantee; section04: convert one accumulated bound. | E06 | Sec;.5 |Finaldelta selected once. |
| S34 | RDP implies approximate DP; theorem epsilon=r(alpha)+ln(1/delta)/(alpha−1),0<delta<1. | E06 | C;3 |Sufficient pair, not minimal epsilon. |
| S35 | Recall Markov's inequality; for nonnegativeV andb>0,P[V>b]≤EV/b. | E06 | M;2 |Recall before substitution. |
| S36 | Proof route; event split / exponentiate / moment bound / choose threshold. | E06 | M;1.5 |Target event inequality plus fourstage labels. |
| S37 | Proof: split at lossc; P(S)≤e^c Q(S)+P[L>c]. | E02,E06 | M;2 |The loss is underP; tail lemma reused self-contained. |
| S38 | Proof: apply Markov; P[L>c]≤E_P exp((alpha−1)L)/exp((alpha−1)c). | E06 | M;2.5 |alpha>1 ensures monotone exponent. |
| S39 | Proof: substitute the moment bound; numerator≤exp((alpha−1)r), hence tail≤exp((alpha−1)(r−c)). | E06 | M;2.5 |RDP upperbound enters asinequality. |
| S40 | Proof: choose the threshold; c=r+ln(1/delta)/(alpha−1) makes the tail bounddelta. | E06 | M;2 |Tail bound equalsdelta, actual tail need not. |
| S41 | Proof: finish the event guarantee; labelled split→Markov/RDP→threshold chain. | E06 | M;2 |At most3rows; all ordered neighbors. |
| S42 | One hundred repeated releases; illustrativeT100,Delta1,sigma20,targetdelta10^-5,no subsampling. | E07 | D;2 |Setup before computedprivacy; independentfresh noise/conditional sensitivity. |
| S43 | Accumulate before converting; A=TDelta²/(2sigma²)=.125, soepsilon_bound(alpha)=.125alpha+ln(10^5)/(alpha−1). | E07 | M;2 |Defines bound, not exact privacy. |
| S44 | Order10 beats these alternatives; showalpha5,10,20 and bounds3.503,2.529,3.106 in a small table. | E07 | C;3 |Only three candidate rows+header; grid minimum not continuous optimum. |
| S45 | Optimize this bound; t=alpha−1 givesA+At+L/t; AM–GM yieldsA+2sqrt(AL),t*=sqrt(L/A). | E07 | M;4 |A>0,L=ln(1/delta); algebra split if crowded. |
| S46 | A sufficient budget near2.52; alpha*≈10.597 andepsilon_bound≈2.524 for the stated example. | E07 | M;6 |The exact grid expression is also a valid sufficient bound. 2.529 and2.524 are approximate displays, not certified decimal pairs; report2.530/2.525 if using three-decimal guarantees (E19). Neither is exactoptimalGaussianprivacy. |

## E. Recap —10min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S47 | Measure, add, convert; one global chain fromGaussianpair to conditional cost sum to sufficienteventguarantee. | E05–E07 | D;4 |One globalsummary; proofs' localrecaps remain. |
| S48 | Check the bookkeeping; does r1(2)+r2(10) certify order10? Not from these bounds: use r1(10)+r2(10). Changing sampler requires its own bound. Explicit answers to both checks (E18). | E06–E07 | C;5 |No unproved amplified formula; no “exact total cost” wording. |
| S49 | Questions; discuss assumptions and the released transcript. | E06 | End;1 |No new theorem. |

Target49pages,120min.

# P4 — w05-problems.html

## A. Recall —5min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S01 | Random records and additive slack; M25Q2a–c with shortHW1Q4 comparison. | E12 | Title;.5 |60min, historical provenance visible. |
| S02 | Three questions; contents: Pure-DP failure / Slack and utility / Disclosure patterns. | E12 | TOC;.5 |Three matching dividers. |
| S03 | Recall the event inequality; approximateDP at fixed public n,replace-one; epsilon0 is an absolute probability-difference bound after swapping. | E02,E12 | M;4 |Both directions; no universal bad flag. |

## B. Pure-DP failure —15min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S04 | Pure-DP failure; section01: a random output can still identify a record. | E12 | Sec;.5 |Not an endorsement of raw release. |
| S05 | Historical task: one random record; Xi on the unitcircle,I uniform{1,...,n},outputXI; show no finite epsilon pure DP. | E12 | D;1.5 |Input fixed; randomness is I; source PDF printed p2/5. |
| S06 | Find a separating event; attempt: one replaced unit vector and a singleton event with positive probability only in one world. | E12 | C;6 |Discrete output law despite continuous ambient space. |
| S07 | Choose a unique vector; D=((1,0),(0,1),...),D'=all(0,1),event{(1,0)}. | E12 | D;3 |Valid for n=1 as well; neighbor relation explicit. |
| S08 | One over n versus zero; event masses1/n and0 violate pure DP for everyfinite epsilon. | E12 | M;2 |No division by zero; show the event inequality. |
| S09 | Randomness is not enough; overlapping typical outputs do not remove the exclusive event. | E12 | C;2 |Key answer explicit, not just a rhetorical question. |

## C. Slack and utility —25min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S10 | Slack and utility; section02: prove each separately. | E12 | Sec;.5 |No risk inference from MSE. |
| S11 | Historical task: additive guarantee; show (0,delta)-DP and specify delta. | E12 | M;1.5 |Same uniform-record mechanism. |
| S12 | Cancel the unchanged rows; attempt: write event probability as an average of indicators. | E12 | C;6 |Full student-attempt time. |
| S13 | Only one indicator changes; P_D(S)−P_D'(S)=[1{Xj∈S}−1{Xj'∈S}]/n. | E12 | M;3 |All events, not just distinct records; duplicates allowed. |
| S14 | The sharp slack is1/n; absolute difference≤1/n, attained by separating event. | E12 | M;2 |Sharp as an additive epsilon=0 bound, not “privacy is always good.” |
| S15 | Historical task: mean-square error; mu=averageXi, proveE∥XI−mu∥²=1−∥mu∥². | E12 | M;1 |Expectation over I conditional on fixed D. |
| S16 | Expand the squared distance; attempt: use unit norm and E XI=mu. | E12 | C;4 |Two facts recalled without displaying the final answer. |
| S17 | Take expectation term by term; E∥XI∥²−2〈E XI,mu〉+∥mu∥². | E12 | M;3 |One expansion; no new population randomness. |
| S18 | Unit norms close the identity; substitute1 and mu to obtain1−∥mu∥². | E12 | M;2 |Point: accuracy depends on dataset geometry. |
| S19 | Geometry changes error, not the worst-case contract; identical vectors give error0; balanced opposite vectors give error1. | E12 | D;2 |Two clearly labelled synthetic datasets; mechanism privacy remains worst-case. |

## D. Disclosure patterns —10min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S20 | Disclosure patterns; section03: equal additive slack can hide different harms. | E12 | Sec;.5 |Counterexamples, not recommended mechanisms. |
| S21 | Historical comparison: whole dataset; HW1Q4a outputs D with probability delta, otherwise bot. | E12 | D;.75 |Bot outside the data output space; fixed public n. |
| S22 | Historical comparison: separate coordinates; HW1Q4b independently reveals each Xi with probability delta, otherwise bot. | E12 | D;.75 |Independent data-independent coins explicitly stated; vector positions preserved. Any note about dependent coins requires one common data-independent joint law (E20). |
| S23 | Try one coupling; use the same coins for neighboring datasets and find when outputs can differ. | E12 | C;2 |Short cumulative attempt; not a full new unit. |
| S24 | Whole-dataset release costs delta; coupled outputs agree except at the single reveal coin, so every event difference is at most delta. | E12 | M;1.5 |Both ordered pairs; not claiming all DP mechanisms have this coin. |
| S25 | Coordinate release also costs delta; only the changed coordinate's coin can separate coupled outputs. | E12 | D;2 |Not n delta privacy; expected count is a different quantity. |
| S26 | Same expected count, different dependence; both reveal n delta records on average; one all-or-nothing, one independent. | E12 | M;2.5 |No universal leak-probability interpretation; linearity of expectation in notes. |

## E. Check —5min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S27 | Three quantities, three meanings; single recap contrasts event slack, record-disclosure pattern and MSE. | E12 | D;4 |Do not collapse accuracy into privacy. |
| S28 | Questions; identify protected unit, event and randomness. | E12 | End;1 |No second summary. |

Target28pages,60min.

# P5 — w06-dp-sgd.html

## A. Supervised learning and SGD background —25min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S01 | How DP-SGD works; a private model comes from a controlled training procedure. | E08–E10 | Title;.5 |120min, rigorous mechanism with friendly background. |
| S02 | From prediction to protection; contents: Learning task / Private update / Privacy accounting / Release boundary. | E08–E10 | TOC;.5 |Four matching dividers. |
| S03 | Learning task; section01: predictions are fitted using sensitive examples. | E08 | Sec;.5 |Context before algorithms. |
| S04 | A supervised record has two parts; synthetic feature x and target y feed a training algorithm; future features get predictions. | E08 | D;3 |Label training versus inference data; no real-person records. |
| S05 | Parameters determine predictions; start with scalar f_theta(x)=theta x, then explain parameter vectors for richer predictors. | E08 | D;2 |Theta is learned, not a label or a privacy parameter. |
| S06 | Loss measures a prediction error; use ell(theta; x,y)=(theta x−y)²/2 on one synthetic example. | E08 | M;3 |Smaller loss is better; no negative-log-likelihood prerequisite. |
| S07 | Empirical loss averages the records; L_D(theta)=n^-1 sum_i ell(theta; zi); population performance is a separate objective. | E08 | M;2 |Dataset fixed for privacy; not a generalization theorem. |
| S08 | A gradient gives a local direction; scalar example g=(theta x−y)x; its sign shows which way to move. | E08 | M;3 |At theta=0,x=2,y=1, gradient=−2; no stationary-point guarantee. |
| S09 | Gradient descent updates parameters; theta_new=theta−eta g, public eta>0; example eta=.1 gives theta_new=.2. | E08 | D;3 |Update sign checked; one step is not a convergence claim. |
| S10 | SGD saves gradient computation; sampling records forms a stochastic gradient; an unclipped uniform single-record gradient is unbiased conditional on theta. | E08 | M;3 |Spell out stochastic gradient descent; sampling noise alone is not DP. |
| S11 | Neural models use vector gradients; computation graph maps input→prediction→loss→one gradient per record. | E08 | D;3 |No architecture/backpropagation derivation; explain why norm clipping can apply in any parameter dimension. |
| S12 | The training release is the model; trainer sees records, recipient sees parameters/predictions; initialization is public or independent of protected data. | E08,E10 | D;1.5 |Central trust boundary; initialization cannot quietly use private pretraining. |

## B. Clipping and noise —35min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S13 | Private update; section02: enforce a bound before calibrating noise. | E08 | Sec;.5 |Not noise-first guessing. |
| S14 | Raw gradients can be unbounded; squared-loss gradients grow with unbounded x or y, so sensitivity needs an explicit restriction. | E08 | M;3 |Concrete existence example, not a universal claim about all models. |
| S15 | Compare one fixed training state; condition on the same past/theta, then each record produces its own gradient. | E08 | D;2 |Explain conditional comparison before adaptive composition; exclude cross-record dependence. |
| S16 | Clip each record separately; bar_g=g/max(1,norm(g)/C), public fixed C>0. | E08 | M;3 |Well-defined at zero; direction preserved for nonzero g. |
| S17 | Clipping enforces the norm bound; norm(bar_g)=min(norm(g),C)≤C. | E08 | M;3 |Two cases on main; clipping may bias the gradient. |
| S18 | A length-five gradient becomes length-two; g=(3,4),C=2 gives (1.2,1.6); g=(0,1) stays unchanged. | E08 | D;2 |Norm calculation and both inputs labelled synthetic. |
| S19 | Replacing one record costs2C; unchanged clipped terms cancel in the sum; the changed difference is at most norm(g)+norm(g')≤2C. | E08 | M;3 |Here g,g' denote clipped gradients; replace-one adjacency, sum rather than average. |
| S20 | A fixed average costs2C/n; divide the full clipped-sum sensitivity by public fixed n. | E08 | M;2 |Not random minibatch normalization, not add/remove. |
| S21 | Clipping only the average is different; clipping an aggregate bounds its norm, but does not give per-record 2C/n sensitivity. | E08 | D;2 |Do not claim aggregate clipping can never support DP; notes give the 2C counterexample. |
| S22 | Switch to add/remove adjacency; one extra record changes the clipped sum by at most C. | E08–E09 | M;2.5 |Explicit convention change; not silently claiming replace-one protection at the same cost. |
| S23 | Poisson sampling selects independently; include each record with public fixed q, using fresh choices each step; sample identities stay internal. | E09 | D;2 |Not fixed-size or reshuffled batches; empty batches allowed. |
| S24 | Noise the clipped sum; U_t=sum_sample bar_g+Z_t, with Z_t~N(0,z²C²I); public fixed multiplier z>0. | E08–E09 | M;3 |Fresh independent noise; z is dimensionless, noise SD is zC. |
| S25 | Normalize only after adding noise; gtilde=U_t/B, public fixed B>0; an empty batch uses a zero sum and the same noise prescription. | E09 | M;2 |Choose B as a public target normalization, independently of private size (for example B=100); not the realized batch size. No claim that B equals the actual expected sample size is required. |
| S26 | Update using the noisy gradient; theta_{t+1}=theta_t−eta_t gtilde_t, with a public fixed schedule. E08's chosen noise gives normalized gradient (.7,1.0). | E08–E09 | M;5 |Split the illustration from the update rule if needed; a chosen realization, not performance evidence. |

## C. Accounting —30min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S27 | Privacy accounting; section03: count every private update for public fixed T. | E06,E09 | Sec;.5 |T counts noisy updates, not silently epochs. |
| S28 | A fixed state gives a sensitivity bound; under add/remove, clipped-sum Delta≤C before Gaussian noise. | E08–E09 | M;3 |Same history in both worlds; no assumed bound on raw network gradients. |
| S29 | Full sampling has a known cost; for q=1, RDP bound r_alpha=alpha C²/(2z²C²)=alpha/(2z²). | E06,E09 | M;3 |Add/remove, sum, no amplification; C cancellation does not permit omitting clipping. |
| S30 | A sampled step needs its own accountant; input (q,z,alpha,Poisson sampler,add/remove)→valid upper bound r_alpha(q,z). | E09 | D;3 |State the published sampled-Gaussian result, not its derivation; source and assumptions on main. |
| S31 | A q-squared slogan is not a guarantee; use the verified bound, not q²alpha/(2z²) as an exact formula. | E09 | C;2 |No invented sampled-privacy values or unsupported noise-threshold theorem. |
| S32 | Adaptation is handled conditionally; a fixed history selects theta and a gradient map, each satisfying the same bound. | E06,E09 | D;3 |Fresh noise/sampling; does not assume updates are independent. |
| S33 | Sum costs at a common order; r_total(alpha)≤sum_t r_alpha(q_t,z_t), or T r_alpha(q,z) for fixed parameters. | E06,E09 | M;3 |Schedule public and fixed; no unaccounted private tuning. |
| S34 | Convert the ledger once; epsilon_bound(delta)=min_over_valid_orders[r_total(alpha)+ln(1/delta)/(alpha−1)]. | E06,E09 | M;3 |Specify a finite chosen set of orders; the reported bound is sufficient, not optimal. |
| S35 | Check the no-sampling endpoint; q=1,T=100,z=20,alpha=10,delta=10^-5 gives per-step RDP .0125 and total1.25. | E07,E09 | M;2 |Explicitly q=1; not an amplified DP-SGD budget. |
| S36 | The endpoint gives epsilon about2.529; add ln(10^5)/9≈1.279 to1.25. | E07 | M;2 |Sufficient bound at order10; 2.529 is approximate, so use the exact expression or round upward to2.530 in a certified pair (E19). Not a utility measurement. |
| S37 | Final parameters are post-processing; the final model is a function of accounted noisy updates and public state. | E06,E10 | D;2.5 |The proof analyzes an internal transcript, not raw gradients; training still accesses data. |
| S38 | Changing the sampler changes the claim; reshuffled fixed-size batches cannot inherit this Poisson accountant without appropriate analysis. | E09 | D;3 |No q-only interchangeability; the earlier fixed-size pure-DP theorem is not the justification. |

## D. Practical boundaries —20min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S39 | Release boundary; section04: state what privacy does and does not cover. | E10 | Sec;.5 |Method before claims of usefulness. |
| S40 | Central DP still trusts the trainer; raw records and unnoised gradients stay inside the trusted boundary. | E10 | D;3 |Label the recipient's view; federated placement alone is not DP. |
| S41 | Record privacy is not user privacy; one person with many records changes more than one protected unit. | E10 | D;3 |Explicit modeling warning; no unproved user-level budget formula. |
| S42 | Per-record computation matters; cross-record normalization can make one example alter other gradients. | E08–E10 | D;2.5 |Illustrate the dependency; not all normalization is forbidden; no library-specific assertion. |
| S43 | Validation and retries also touch data; private validation/tuning/restarts need accounting; public validation does not read protected records. | E10 | D;3 |Distinguish fixed schedules from private decisions; no free early-stopping claim. |
| S44 | Pretraining and fine-tuning protect different datasets; public initial model→DP fine-tuning on private records→released model. | E10 | D;3 |No retroactive protection of pretraining records or promised LLM utility. |
| S45 | Clipping and noise affect utility; smaller C can increase clipping bias; noise perturbs updates; a privacy proof does not certify accuracy. | E08–E10 | D;3 |No generic convergence/stationarity theorem, guaranteed gain or benchmark number. |
| S46 | Report a complete training guarantee; protected unit, adjacency, sampler, clipping/noise, update count, accountant and released outputs belong in the record. | E09–E10 | C;2 |Split this guarantee card into steps rather than a seven-item wall; all fields already introduced. |

## E. Recap —10min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S47 | Clip, noise, account, release; one global summary shows the privacy argument along the training pipeline. | E08–E10 | D;4 |One closing summary, not a new method list. |
| S48 | Check two release decisions; predictions using only the private model are post-processing; fresh raw training diagnostics are not. | E10 | C;5 |Both answers visible; does not promise query-input privacy. |
| S49 | Questions; check protected unit, noise units and sampler. | E09 | End;1 |No second summary. |

Target49pages,120min.

# P6 — w06-problems.html

## A. Recall —5min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S01 | Gaussian KL from first principles; archived HW3Q4 as a standalone Gaussian task. | E13,E15 | Title;.5 |No diffusion material; cite HW3Q4 without an invented date. |
| S02 | Compute, then interpret; contents: Historical task / Density calculation / Sanity checks. | E13 | TOC;.5 |Three matching dividers. |
| S03 | Recall KL divergence; D_KL(P∥Q)=E_{X~P}ln(p(X)/q(X)); direction fixes the expectation. | E05,E13 | M;4 |Natural logs/nats; not the RDP definition for alpha>1. |

## B. Statement and attempt —15min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S04 | Historical task; section01: compare two spherical Gaussian laws. | E13 | Sec;.5 |No extra model context needed. |
| S05 | Specify both distributions; P=N(mu0,sigma0²I),Q=N(mu1,sigma1²I), means inR^d, sigma0,sigma1>0. | E13,E15 | C;1.5 |Label the variance-index typo correction; source had sigma1,sigma2. |
| S06 | The target identity; show mean-shift term/(2sigma1²)+(d/2)(sigma0²/sigma1²−1)+dln(sigma1/sigma0). | E13 | M;2 |Three correct terms; denominator from Q; one readable equation or build-up. |
| S07 | Try the density calculation; eight-minute attempt: log ratio, centered moment, cross term. | E13 | C;8 |Do not display the solution prematurely; expectation under P. |
| S08 | Proof route; target KL and steps: density ratio / center at mu0 / moments / assemble. | E13 | M;3 |Four-stage outline before worked proof. |

## C. Worked derivation —25min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S09 | Density calculation; section02: the normalizer matters as well as the exponent. | E13 | Sec;.5 |Not “Gaussian exponents cancel all constants.” |
| S10 | Proof: normalize each density; p_j(x)=(2pi sigma_j²)^(-d/2)exp(−norm(x−mu_j)²/(2sigma_j²)). | E13 | M;3 |Label the source-normalizer correction; correct power of sigma. |
| S11 | Proof: take the log ratio; dln(sigma1/sigma0)−norm(X−mu0)²/(2sigma0²)+norm(X−mu1)²/(2sigma1²). | E13 | M;3 |Correct signs and direction; explain three terms. |
| S12 | Proof: center the second square; X−mu1=(X−mu0)+(mu0−mu1), then expand the norm squared including its cross term. | E13 | M;3 |Never drop the cross term pointwise; label this an elaboration, not an error in the original expectation step (E17). |
| S13 | Proof: compute the centered moment; E_P norm(X−mu0)²=sum of coordinate variances=d sigma0². | E13 | M;3 |Source of dimension factor clear. |
| S14 | Proof: the cross term averages to zero; E_P(X−mu0)=0, so E_P〈X−mu0,mu0−mu1〉=0. | E13 | M;3 |Mean difference is fixed; identity holds in expectation only. Credit the archived solution for its valid zero-expectation argument (E17). |
| S15 | Proof: assemble the expectations; E_P norm(X−mu1)²=d sigma0²+norm(mu0−mu1)²; substitute into KL. | E13 | M;4 |One algebraic target at a time; split if more than three rows. |
| S16 | Proof recap: three terms remain; labelled log-ratio→moments→target chain, identifying mean and variance contributions. | E13 | M;5.5 |Full worked solution, including discussion; no four-row display. |

## D. Sanity checks —10min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S17 | Sanity checks; section03: change one feature of the laws at a time. | E13 | Sec;.5 |These are checks, not extra historical questions. |
| S18 | Identical laws give zero; equal variance cancels two terms, leaving norm difference squared/(2sigma²); E13's mean-shift example gives .625. | E13 | M;3.5 |Split the identical-laws and equal-variance examples if needed; show parameters and nats. |
| S19 | Reversing KL changes the answer; same mean,d=2,sigma0=1,sigma1=2 gives .6363; reverse direction gives1.6137. | E13 | M;3 |Substitution before interpretation; clearly illustrative. |
| S20 | Finite KL is not pure DP; a nonzero equal-variance Gaussian shift has finite KL but unbounded likelihood ratio; RDP's alpha→1 match here is a pair identity. | E03,E06,E13 | M;3 |No general KL-to-DP conversion; explicit answer on main. |

## E. Check —5min
| ID | Proposed title; point and required exhibit | E | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S21 | One calculation, three checks; single recap: expect under P, retain normalizers, average the cross term only after expansion. | E13 | D;4 |Resolve mistakes rather than repeat the proof outline. Reverse KL swaps both the law and ratio; changing the law alone gives its negative (E20). Distinguish genuine source typos from teaching checks (E17). |
| S22 | Questions; verify variance units, direction and the claimed guarantee. | E13 | End;1 |No diffusion exercises or readings added. |

Target22pages,60min.

# P7 — shared surfaces, evidence and handoff

## Prerequisite decisions
- Pure DP, Laplace, sensitivity, conditional composition and post-processing: **reuse via Recall**, naming the statement rather than a week/deck number on main.
- Gaussian density/projection: **adapt with short self-contained recall**; full scalar/vector loss proof in P1.
- KL: **define briefly** in P3, full historical Gaussian KL proof in P6; no KL-DP unit.
- RDP: **new selected core** in P3; P5 recalls rather than reproves.
- Supervised loss/SGD: **build context** in P5 before private gradients. No optimization convergence theorem needed.
- Sampled-Gaussian accountant: **state a scoped published interface**, not derive or implement it. The fixed-size pure-DP sampling theorem from folder1 is not its justification.
- Convex utility, ERM output/objective perturbation, PATE, FL, diffusion, advanced-composition proofs, KL/Rényi limits/monotonicity proofs: **defer/cut**, not compulsory notes. Watermarking/LiRA/LLM/agent sequence unchanged for later folders.

## Outline and continuity duties
Create/refresh all new leaf entries with actual counts, section ranges/first-slide-line pointers, named theorems, paired notes, sources and problem provenance. Register new decks as stubs before writing them, then mark built only after they exist. Update course/ancestor outlines in the same changes. Add W4–W6 filenames/counts to the 14-week map; W7–W14 remain planned without broken links. Change the first-folder map status from in-review to approved/integrated, and recompute its actual220pages (152lecture+68problem), correcting E14. Do not edit first-folder teaching, its leaf content or F09. Course authored minutes after folder2 are6×180=1080; do not imply all14weeks are complete.

Current targets: lectures47+49+49=145; problems25+28+22=75; **220main pages plus220paired articles**. These are not fixed final counts. Compute actual totals from sources, including structural/split pages; match all four DS§10 count surfaces and ancestor aggregates. Contents/divider names match; one global recap per deck. Preserve English language and existing course visual rhythm.

## Checks and required report
1. Verify every numerical value/formula; local checks may be added under this folder only, recording inputs/formulas and regeneration paths. Key checks: E03 threshold/sign/range; E04 norms/scale; E07 continuous/grid bounds; E08 clipping/update; E11 ratio/noises/fallback; E12 privacy/MSE/coupling; E13 KL direction/variance. Plots must obey algebra, not visual guesses.
2. Run repository HTML/math/density/outline checks; report commands/results and separate existing warnings from regressions. No shared style/engine edits to silence flags. Structural/math/font/overflow failures block delivery.
3. Render **all six main decks**; inspect every page at final size, proof continuations, citation/footer clearance, tables and math. Inspect all notes for math/provenance and representative narrow renders including long formulas/tables. Four plain black lines require semantic emphasis, an exhibit or stepwise split, not arbitrary coloring. No shrunk prose or compressed line-height.
4. Corrections must agree across main/title/point, notes, alt text and citations. List E03's Gaussian proof repair, E09's sampler/accountant qualification, E11's HW2 noise/fallback and E13/E15's HW3 notation/provenance corrections. No false “source wrong” claims for merely different valid bounds.
5. Work report records branch, B, content/report SHAs, ID-only SHA, packages, source-page→ID→new-page map, final counts, exact120/60 section budgets, check/render coverage, deviations and unresolved facts. **Every new commit SHA/purpose** is required for brief Slack updates; notification does not imply approval.
6. Follow pipeline freeze/copy rules. Copy this child's reviewer files unchanged and refresh parent living records per parentv3, except the later approved child-only closeout must touch only its own log folder. Never alter a frozen report. Return a one-line work-r1.md pointer with exact pushed SHA.
7. No PR now. No folder3 work until this folder passes review, child-log-only closeout verification, parent fast-forward integration and the next stage4 release. No main push, merge, force push, rebase, squash or branch deletion. Actual session limit only→checkpoint and five-hour recovery; ordinary tool errors are not limits.
