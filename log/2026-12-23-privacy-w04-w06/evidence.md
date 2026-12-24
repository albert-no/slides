# Second-folder evidence register

Append-only. Baseline B=5fa47e3e8c402327f2b0d04dc401c18a4d73242d. All repo pointers below are read at B; original page numbers count every slide. Verification2026-12-23. Parent scope/evidence approval is not a substitute for checking these source qualifications. No empirical performance chart is required.

## E01 — Authority, continuity and presentation
- Claim: parent plan-v2 stages1–3 and plan-v3 execution protocol authorize W4–W6 after first-folder integration,120/60 minutes each. Existing active material establishes replace-one DP, L1 sensitivity, Laplace, post-processing, adaptive pure composition and a specifically fixed-size hidden-sampling theorem.
- Source: parent working requests C01–C22 and plans v2/v3; B courses/privacy/lectures/01-privacy-foundations/OUTLINE.md and02-private-learning/OUTLINE.md; PLANNER_BRIEF.md; DESIGN_SYSTEM.md §§1,2,4–6,8–10.
- Setup: use self-contained Recall cards; do not rederive W1–W3 or import its sampling theorem into a different DP-SGD sampler. Scope is second folder only, with ancestor index updates.
- Does not establish: that W4–W6 already exist or that an archive's theorem is automatically correct. No reduction to90/40 minutes.
- Label: source-backed course/design decision.

## E02 — Approximate DP and the sufficient loss-tail lemma
- Claim: event inequality P(S)≤exp(epsilon)Q(S)+delta for every ordered neighboring pair; a bound P[L>epsilon]≤delta suffices, but is not equivalent at the same parameters. L=ln(p/q), Y~P; positive P with zero Q gives infinite loss.
- Source: B backup/01-dp/dp4-approximate-dp.html pp4–20 (adapt/correct pp8–10,14); Dwork and Roth, The Algorithmic Foundations of Differential Privacy (2014), Definition2.4 and AppendixA, https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf ; Mironov, CSF2017, arXiv1702.07476v3 §II, https://arxiv.org/pdf/1702.07476 . Book PDF downloaded and inspected after web-open failed.
- Setup: event split G={p≤e^epsilon q}; integrate on G, bound its complement under P. Both ordered pairs needed. A mechanism that publishes D with probability delta and otherwise a disjoint bot symbol is (0,delta)-DP, but this example is not a universal interpretation of delta.
- Does not establish: a dataset-independent failure flag, a posterior guarantee, or that every approximate-DP mechanism has a bad likelihood-ratio set of mass≤delta. Optional note counterexample: P=(.55,.45),Q=(.45,.55),epsilon0,delta.1; event slack.1 while P[L>0]=.55.
- Label: published result; counterexample is our calculation.

## E03 — Gaussian loss and a complete classical noise proof
- Claim: for equal-covariance Gaussians with displacement v, loss under P is normal with mean a²/2 and variance a², a=norm(v)/sigma; v=0 gives loss0. L2 sensitivity controls the worst displacement.
- Source: B dp4 pp28–41; Dwork–Roth Theorem3.22 and AppendixA pp261–265 (same URL E02). Classical sufficient scale Delta2 sqrt(2 ln(1.25/delta))/epsilon; not an exact optimum.
- Setup/correction: the archived pp37–38 drop the negative correction inside the squared threshold, so their claimed delta/1.25 bound is not justified. The active classroom theorem explicitly uses0<epsilon<1,0<delta≤1/2,Delta2>0 and sigma≥Delta2 c/epsilon with c=sqrt(2ln(1.25/delta)). This narrower practical delta range permits a short complete elementary proof at the existing depth; do not silently claim a proof for all delta.
- Checked proof: for N standard normal,t≥0, integral from0 to infinity of phi(t+u) is≤exp(-t²/2) integral phi(u)du=(1/2)exp(-t²/2). For0<a≤epsilon/c, t=epsilon/a−a/2≥c−epsilon/(2c)>0 and t²≥c²−epsilon≥c²−1. Hence P[L>epsilon]≤(1/2)exp(-(c²−1)/2)=(2sqrt(e)/5)delta<delta. Uniformly over ordered neighbors, tail lemma finishes. Constant-query case is data-independent. Projection v·Z has variance sigma²norm(v)²; no signed K division without handling its sign.
- Does not establish: exact Gaussian privacy parameters, all-epsilon validity of the classical formula, or optimal noise. Do not carry the archive's “correction absorbed” assertion without this calculation.
- Label: published mechanism/result; explicit restricted-range proof repair is our calculation, not new literature/research.

## E04 — Gaussian vector example and scale check
- Claim: d simultaneous binary counting queries can have Delta1=d,Delta2=sqrt(d) under replace-one adjacency when all-zero/all-one records are allowed. The count vector lies in{0,...,n}^d, not{0,1}^d.
- Source: B dp4 pp29,42–43, corrected to the actual query range; E03 theorem.
- Setup: illustrative d=100,n fixed,epsilon=.5,delta=10^-5. Delta1=100,Delta2=10; independent Laplace scale200, Gaussian coordinate SD≈96.896. Compare named scale parameters, not an empirical utility contest. Gaussian trades additive slack; no universal “Gaussian wins” claim.
- Reproduction: exact arithmetic/formulas in the main deck and note; any plotted density uses its normalized formula. slides must provide a local checks/p1_check.py for numeric assertions/plot inputs if plotting, not edit shared scripts/.
- Does not establish: utility superiority for every query, dimension, norm or privacy target.
- Label: illustrative example / our calculation.

## E05 — Rényi divergence and RDP
- Claim: for alpha>1, D_alpha(P||Q)=ln integral p^alpha q^(1-alpha)/(alpha−1); equivalently exp((alpha−1)D_alpha)=E_P exp((alpha−1)L). RDP bounds this divergence for every ordered neighboring pair at a common alpha.
- Source: B backup/01-dp/dp6-rdp.html pp14–16,22–24; Mironov CSF2017 arXiv1702.07476v3, §III Definition4 and §IV, https://arxiv.org/pdf/1702.07476 .
- Setup: use r(alpha) for RDP cost to distinguish reported epsilon. State support/infinity convention in notes. Loss-moment identity is the main bridge; KL definition is a brief recall, not a separate KL-DP course unit. Omit limits/monotonicity proofs, invented loss-law example p12 and pure-DP-to-RDP advanced-composition branch pp37–42.
- Does not establish: KL alone controls every tail, or arbitrary two-point loss laws correspond to normalized P,Q.
- Label: published result; notation is classroom adaptation.

## E06 — Gaussian divergence, adaptive composition and conversion
- Claim: common-covariance Gaussian pair has D_alpha=alpha norm(u−v)²/(2sigma²). A mechanism with sensitivity Delta2 therefore has RDP cost at most alpha Delta2²/(2sigma²). Conditional RDP costs add at the same order, even adaptively; convert once using epsilon=r(alpha)+ln(1/delta)/(alpha−1).
- Source: B dp6 pp25–35,43–52; Mironov CSF2017 v3 Propositions1,3,7 and Corollary3 (same URL E05), verified.
- Setup: retain complete-square proof on main slides (no second Gaussian-MGF proof); mixed center w=alpha u+(1−alpha)v, constant alpha(1−alpha)norm(u−v)². Composition factors joint densities and uniformly bounds the inner conditional moment for each transcript, not independence of adaptive steps. Conversion uses Markov on exp((alpha−1)L), then E02 event split. Post-processing is stated with a data-independent channel using fresh independent randomness; the existing full pure-DP proof need not be repeated.
- Does not establish: total privacy cost equals the sum exactly for every adaptive mechanism; only a guaranteed upper bound is additive. Converted epsilon is sufficient, not the exact optimal approximate-DP parameter. Gaussian pair equality does not imply every neighbor attains global sensitivity.
- Label: published results with classroom proof elaboration.

## E07 — Repeated-release accounting calculation
- Claim: for T Gaussian releases with conditional sensitivity Delta and coordinate SD sigma, let A=T Delta²/(2sigma²). Composed RDP cost≤alpha A. Minimizing this conversion bound over real alpha>1 yields A+2sqrt(A ln(1/delta)); optimizer1+sqrt(ln(1/delta)/A), A>0.
- Source: E06; B dp6 pp52–54 for motivation, not its comparative numbers.
- Setup: illustrative T=100,Delta=1,sigma=20,delta=10^-5: A=.125, alpha*≈10.5971, sufficient epsilon≈2.52426. At orders2,5,10,20 bounds≈11.76293,3.50323,2.52921,3.10594. Use at most3 candidate rows plus header on a slide, or split; distinguish finite-order-grid best from continuous optimum. All no-subsampling. Optional q=1 DP-SGD check uses T=100,z=20,alpha10 and exactly the same costs.
- Reproduction: formulas and constants in notes; local checks/p3_check.py verifies every printed value/figure. No deployment statistic or imported8× comparison.
- Does not establish: exact epsilon, privacy amplification for sampled gradients, or an optimized accountant over every possible bound.
- Label: our calculation / illustrative example.

## E08 — Supervised learning and the private gradient mechanism
- Claim: supervised learning fits parameters to record-level losses; a gradient describes one record's effect on the current optimization step. DP-SGD clips each record gradient, sums, adds calibrated Gaussian noise, normalizes, updates, and accounts for repeated access.
- Source: B backup/01-dp/dp5-erm.html pp4–9,33–44,54–58, dp7-ml-paradigms.html pp16–23 for boundaries; Abadi et al., Deep Learning with Differential Privacy, CCS2016 full version arXiv1607.00133v2, §§2.2,3.1 Algorithm1, https://arxiv.org/pdf/1607.00133 .
- Setup: public/data-independent initialization and fixed schedule. Explain scalar squared-loss regression first, then vector parameters/neural network without architecture detours. clip_C(g)=g/max(1,norm(g)/C), C>0, well-defined atg0. Clipping biases gradients; neither ordinary sampling noise nor clipping alone proves privacy. For fixed theta, clipped sum sensitivity is C under add/remove,2C under replace-one; fixed-size full average gives2C/n in the latter model. Keep conventions separate.
- Illustrations: g=(3,4),C=2 gives(1.2,1.6); g=(0,1) unchanged; sum(1.2,2.6); optional prescribed noise(.2,−.6) and publicB2 gives(.7,1.0), explicitly a chosen realization, not a reported random draw. Squared-loss ell(theta;x,y)=(theta x−y)²/2 has gradient(theta x−y)x.
- Does not establish: a convex/nonconvex convergence rate, global optimum/stationarity from merely running DP-SGD, or every network layer preserves per-record sensitivity. Cross-record operations need care; no “any differentiable model automatically works” claim.
- Label: published method; synthetic arithmetic is our calculation.

## E09 — Poisson sampled accountant: assumptions, not a new derivation
- Claim: independently include each record with probabilityq each step; under add/remove record adjacency and clipped-sum sensitivityC, use a valid sampled-Gaussian RDP upper bound r_alpha(q,z) for noise SDzC, then sum across steps and convert. q=1 reduces to alpha/(2z²).
- Source: Abadi v2 Algorithm1 and §3.1 (E08); Mironov, Talwar, Zhang, Rényi Differential Privacy of the Sampled Gaussian Mechanism, arXiv1908.10530v1 (2019), Definition3, §2 proof and §§3.1,3.3, https://arxiv.org/pdf/1908.10530 . Checked primary PDF.
- Setup: main algorithm explicitly switches from the course's default replace-one convention to add/remove. Public fixedq,C,z,T,learning-rate schedule and normalizer B>0; B must not silently become the private dataset size or the random realized batch size. Fresh independent Bernoulli choices and Gaussian noises; sample identities/raw gradients not released. Normalize the noisy sum by B only after noise. Empty sample uses zero sum and the same prescribed noise. Conditional gradient map uses fixed transcript/theta; a single record affects only its own gradient.
- Accountant interface: a verified upper bound r_alpha, not an asserted closed-form q² formula. The paper's v1 Theorem4 and following sentence print epsilon≤the divergence quantities; their proof bounds the mechanism divergence ABOVE by these quantities, so a sufficient accountant must use epsilon≥their maximum. Do not reproduce the reversed printed sign. No new implementation/library API, numeric sampled accountant table or derivation is assigned; this is a sourced method statement with assumptions. Keep detailed integral/sum algorithms out of the deck and compulsory notes.
- Does not establish: interchangeability with shuffled/fixed-size batches, replace-one adjacency, data-dependent clipping/schedules, revealed sample membership or q²alpha/(2z²) as an exact law. Do not retain the archive dp5 pp45–52 unconditional noise formula/constant-budget n²-steps claim.
- Label: published method and verified assumption/interface; source-sign correction noted, no new theorem research.

## E10 — Boundary of a released model
- Claim: model parameters and outputs computed only from a private model inherit its training-record guarantee; new training-data accesses, raw diagnostics or unaccounted private model selection are not free post-processing. Public pretraining is outside the protected private fine-tuning dataset, not a certificate about pretraining records.
- Source: B dp5 pp4,58 and dp7 privacy-boundary section; E06 post-processing and E08 Algorithm1. No empirical utility claim.
- Setup: show who sees raw records, clipped gradients, noisy update and final parameters. DP-SGD is central DP, not protection from a trusted trainer reading the raw data. Several records per person do not automatically give the stated person-level budget. Federated placement alone is not a DP guarantee. Private validation/tuning/restarts must be accounted; public validation avoids that additional protected-data access.
- Does not establish: query-input privacy, truthfulness, hallucination prevention, deletion, or privacy of arbitrary pretrained data.
- Label: implication of published definitions / classroom threat-model explanation.

## E11 — W4 historical regression session
- Claim/source: B courses/privacy/exam/hw2.tex Q3(a–c), lines148–167, solution169–184; dueApril13,2026. Historical task is unbounded ratio sensitivity, bounded sufficient statistics, then private regression.
- Setup/checked solution: fixed n, replace-one, publicb>0. In the already bounded domain compare D=((b,0),(0,0),...) with D_u=((u,b),(0,0),...),0<u≤b: both denominators positive, slopes0 andb/u. Thus sensitivity unbounded without exploiting undefined0/0. Statistic sensitivities Delta Sxy=2b²,Delta Sxx=b². On arbitrary real inputs first clip both coordinates to[-b,b]. With independent noise and equal budget split, use Lap(4b²/epsilon) for Sxy and Lap(2b²/epsilon) for Sxx. Release slope Atilde/max(Btilde,tau), fixed publictau>0; this total post-processing isepsilon-DP. It is a stabilized estimate of clipped-data OLS, not unbiased/raw OLS.
- Adaptation: replace implementation submission with explicit algorithm plus worked arithmetic in class; no source file changes. General split alpha optional note: Sxx getsalpha epsilon, Sxy gets(1−alpha)epsilon. Original line179 is missingepsilon in the second scale; label correction on solution. Original b-domain example uses1 regardless ofb; useb above. Original ratio lacks a total denominator convention. New illustration b1,epsilon2,tau.5; rows(1,1),(.5,1), statsA1.5,B1.25; prescribed noises+.5,−1 giveAtilde2,Btilde.25, stabilizedslope4. A chosen realization, not an empirical accuracy claim.
- Does not establish: useful error near zero denominator or an optimal data-chosen split/tau without privacy cost.
- Label: historical problem, corrected classroom solution, illustrative realization.

## E12 — W5 historical random-record and additive-slack session
- Claim/source: B courses/privacy/exam/midterm25.pdf, printedpage2/5 Q2(a–c), checked again by PDF extraction; matching overleaf/hw_exam/midterm25.tex lines128–139. B exam/hw1.tex Q4(a–b) lines175–198, solutions200–239.
- Setup: fixedpublicn≥1, replace-one; record is unit vector inR². Output one uniformly chosen record. Neighbor-exclusive event has probability1/n versus0, so no finiteepsilon pureDP; for every event indicator cancellation bounds absolute difference by1/n, attaining it in the example. Thus (0,1/n)-DP is sharp as an additive guarantee. Conditional on fixed dataset, E||XI−mu||²=1−||mu||². Identicalunitvectors give0; opposite balancedvectors give1.
- Short comparison: HW1Q4(a) whole dataset revealed with probabilitydelta; (b) independent per-coordinate reveal coins, eachprobabilitydelta, otherwisebot. Couple identical coins between neighbors; mismatch probability≤delta since only the changed coordinate matters. Both(0,delta)-DP. Both expose n delta records in expectation, yet dependence/disclosure patterns differ. Main comparison may usea thenb on separate pages; do not label newly chosen values historical.
- Does not establish: delta is universally the chance anyone leaks, small MSE proves privacy, or randomness alone suffices. The two reveal mechanisms are counterexamples, not recommendations.
- Label: historical problems and checked classroom calculation.

## E13 — W6 historical Gaussian KL session
- Claim/source: B courses/privacy/exam/hw3.tex Q4, lines235–241 and243–259, dueMay4,2026. No adjacent diffusion questions used.
- Setup: P=N(mu0,sigma0²I),Q=N(mu1,sigma1²I),dimensiond, sigma0,sigma1>0. KL=norm(mu1−mu0)²/(2sigma1²)+(d/2)(sigma0²/sigma1²−1)+d ln(sigma1/sigma0). Derive from expectation underP of log(p/q); centered second momentd sigma0², cross term0.
- Corrections: prompt line241 sigma1,sigma2→sigma0,sigma1; density normalizer line248 uses the wrong powers ofsigma; use(2pi sigma_j²)^(-d/2). Do not silently drop the cross term before explaining its zero expectation. Main slides label these as source corrections; notes preserve original wording/provenance without importing diffusion.
- Checks: identicallaws yield0; equalvariance yieldsnormdifference²/(2sigma²); withmu0=mu1,d2,sigma0=1,sigma1=2, KL(P||Q)=ln4−.75≈.636294,reverse=3−ln4≈1.613706. Mean-shift exampled2,sigma0=sigma1=2,normdifference²5 gives.625. Nats, naturallog. Equal-variance Gaussian RDP atalpha approaches thisKL asalpha→1; this is not a generalKL-to-DP conversion.
- Does not establish: pureDP fromfiniteKL, or symmetry ofKL.
- Label: historical problem and corrected classroom calculation.

## E14 — Shared outline carryover
- Claim: B courses/privacy/lectures/OUTLINE.md line37 still reports212main pages (144lecture+68problem), while actual accepted first-folder counts are55+20+50+21+47+27=220 (152lecture+68problem). Its line11 also still says inreview after approval.
- Source: exact B file, approved childreview-r2 atc27f24f and actual main-slide counts.
- Setup: P7 refreshes ancestor course totals/status while adding W4–W6. First-folder teaching files are unchanged. F09 note-navigation wording remains explicitly deferred.
- Does not establish: a regression in reviewed first-folder mathematics or permission for unrelated cleanup.
- Label: verified bookkeeping correction.

## E15 — Correction to E13's date; source-header cautions
- Replaces only E13's unsupported due-date phrase “dueMay4,2026”: the actual hw3.tex header says “Wednesday 11PM, May27,2025.” No inferred course offering/date is needed; cite “archived HW3 Q4” without a year. The inherited header's weekday/date consistency is not established. HW1/HW2 files have a different course-name heading despite residing in privacy/exam/; cite their repository identity and question, not a reconstructed offering name. All Q4 mathematics/locators in E13 stand.
- Source: B exam/hw3.tex lines17–19 and hw1/hw2 headers, directly re-opened2026-12-23.
- Label: verified source/provenance correction; no source file edits.

## E16 — Final arithmetic and clipping sanity checks
- Claim: E03's proof retains the threshold correction and gives multiplier2sqrt(e)/5≈.65949<1. E04 scale is96.896105; E07 continuous bound2.524262956 and order10 bound2.529213941 are numerically consistent. These are checks of the displayed formulas, not new numerical privacy estimates from a sampler.
- Source/setup: our direct arithmetic using E03/E04/E07 parameters. E08's aggregate-clipping warning has an explicit scalar example: n≥2, K≥nC; raw gradient vectors (K,0,...,0) and (K,−2K,0,...,0) differ in one record. Their clipped averages are C and−C, separated by2C, not2C/n. Clipping each record before averaging retains the stated2C/n bound. This is an illustrative gradient-input example, not a claim about a measured network.
- Does not establish: that aggregate clipping is never usable with a different sensitivity/noise analysis, or that numerical spot checks replace the analytic Gaussian proof.
- Label: our calculation / illustrative example.


## E17 — Correction to E13: cross-term expansion is elaboration, not a source error
- Replaces E13's ambiguous instruction to label all listed steps as source corrections. The actual errors are the variance indices in hw3.tex line241 and the density normalizer in line248. Lines251–255 explicitly invoke E[X−mu0]=0 and remove the cross term inside an expectation; that step is valid.
- Source: exact baseline and reviewed courses/privacy/exam/hw3.tex, Q4 lines235–259, independently reopened during round1. The file is unchanged. Retain the expanded pointwise square and explicit zero-expectation calculation as a teaching elaboration, not a correction of the archived argument. No source-file edit.
- Does not establish: that the cross term vanishes pointwise. It generally does not.
- Label: verified provenance correction; planner owns the ambiguity in E13.

## E18 — Common-order accounting does not prohibit every mixed-order sum
- Corrects plan-v1 P3 S14/S48: the unqualified assertion that r1(2)+r2(10) cannot be an RDP bound is false. Monotonicity permits the order10 bound for step2 to be used at order2; with the usual uniform conditional hypotheses, the displayed sum therefore certifies order2. It does not, from these bounds alone, certify order10.
- Source: Mironov, Rényi Differential Privacy, arXiv1702.07476v3 (25August2017), Appendix Proposition9 (monotonicity), and Proposition1 (adaptive composition), https://arxiv.org/pdf/1702.07476 . Primary PDF checked during round1.
- Classroom correction: ask whether that sum certifies order10; answer not from these bounds, and use r1(10)+r2(10). Preserve a common-order ledger. A short note may explain the lower-order use; no new theorem/proof unit is required.
- Does not establish: arbitrary upward order conversion, or that every mixture of reported costs is valid at the requested order.
- Label: published properties; direct application to the classroom example. Planner correction, not builder noncompliance.

## E19 — Approximate display values versus certified privacy pairs
- Clarifies E07/E16 and corrects plan-v1 P3 S46's phrase that “2.529” is itself a valid certified grid value. Exact order10 conversion is 1.25+ln(10^5)/9 = 2.5292139405522477. The continuous minimum of alpha/8+ln(10^5)/(alpha−1) is 1/8+sqrt(ln(10^5)/2) = 2.5242629560940406.
- Source/setup: our calculation from the already selected Gaussian RDP and conversion theorem, E06/E07; no new accountant. Nearest-rounded values2.529 and2.524 are fine as approximations, not literal pairs certified by these displayed bounds. Upward-rounded three-decimal reports2.530 and2.525 are certified; alternatively retain the exact formulas and mark their approximations.
- Does not establish: that the actual mechanism fails at the smaller rounded values; only that this argument does not certify them.
- Label: our arithmetic and conservative reporting rule. Planner owns the earlier imprecision.

## E20 — Required probability-law and parameter qualifications
- Rényi change of measure: for alpha>1, the Q-expectation identity requires P absolutely continuous with respect to Q. Without that premise, Q does not see P-mass on a Q-null set; D_alpha and the P-moment are infinite in that case. With absolute continuity the identity holds, allowing an infinite moment. Use the Gaussian/finite-RDP common-support setup, or state the premise explicitly. Source: the divergence definition in Mironov v3 §III and direct change-of-measure calculation; not a new theorem unit.
- KL direction: E_Q[ln(p/q)] = −KL(Q||P). To obtain reverse KL, change both the averaging law and the log ratio. Source: the displayed KL definition and elementary substitution; the Gaussian examples have positive densities and finite expectations.
- Reveal coins: the coupling in E12 also works for dependent coins when their joint distribution is the same, data-independent distribution for every input and every marginal reveal probability is delta. Arbitrary data-dependent correlations are not covered. In mechanism(a), Pr(any reveal)=Pr(all reveal)=delta; in independent mechanism(b), Pr(any reveal)=1−(1−delta)^n. “Delta is always the chance of a leak” is not a universal interpretation, but it happens to describe (a).
- Laplace density recall: the nondegenerate scale Delta/epsilon requires epsilon>0 and 0<Delta<infinity; zero sensitivity permits a noiseless release. Source: the accepted first-folder Laplace definition and direct substitution into its density.
- Does not establish: general distribution conversion or a new privacy guarantee. These are missing premises/sign qualifications for the existing lessons.
- Label: definitions and our elementary checks.

## E21 — Source locator corrections and checked historical locator
- Corrects E05's section-level shorthand where it points the RDP definition to §IV: Mironov arXiv1702.07476v3 §III Definition4 is the RDP definition; §VI Proposition7/Corollary3 gives the Gaussian result. Proposition numbers in E06 remain correct. https://arxiv.org/pdf/1702.07476 .
- Independently reopened the exact reviewed courses/privacy/exam/midterm25.pdf, PDFpage2, printed “Page2of5”: Q2(a–c) is the unit-circle random-record problem and its displayed MSE identity. E12 locator is confirmed, not merely copied from the work report.
- E09's reversed inequalities in sampled-Gaussian v1 Theorem4 were also rechecked against the proof. That source caveat is valid and should stay. https://arxiv.org/pdf/1908.10530 .
- Actual local numerical check paths in the delivered folder are checks/w4l_check.py, w4p_check.py, w5l_check.py, w5p_check.py, w6l_check.py and w6p_check.py; the Gaussian-KL plot helper is checks/w6p_fig.py. These supersede any proposed filenames in plan-v1; all six numerical checks pass independently at edaabc5825eaf4c8ed56e25b6b80fb56daa5b914.
- Label: verified source navigation and reproducibility metadata; no source or shared-script edits.
