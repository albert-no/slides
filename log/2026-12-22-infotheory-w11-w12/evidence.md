# Folder 5 evidence register

Frozen source baseline: `5cfbecf873ff4fc09154391eb0f2f26cf49aa8c9`. Verification date: 2026-12-22. Entries append-only; source errors below are reuse warnings, not authorization to edit the archive. Lecture calculations use natural logarithms/nats; historical exercises use log₂/bits. Research downloads in the working `research/` directory are reviewer scratch, not tracked deliverables.

## E01 — Authorized selection and prerequisites
- Claim: W11 covers IB, relevance decomposition, RD connection and selected encoder derivation; W12 covers supervised VIB through two variational bounds. Reuse finite MI/DPI/conditional log-loss and BA, not a new generalization or generative-model unit.
- Sources: parent plan-v3, weekly rows 11–12 and historical-session map; plan-v4, 90/40 targets. At the baseline, `courses/infotheory/lectures/02-mutual-information/OUTLINE.md`, `03-lossy-quantization/OUTLINE.md`, `04-variational-contrastive/OUTLINE.md` and target `05-information-bottleneck/OUTLINE.md`.
- Setup/limit: fixed population law; fixed trained encoder when stating identities. Dataset fitting does not automatically give population bounds. Earlier archived and approved teaching content remains unchanged.
- Label: authorized scope / existing-course result.

## E02 — Archived IB depth and locations
- Claim: Preserve the relevance and stationary-encoder derivations, not the information-plane/phase-transition unit.
- Source: `courses/infotheory/lectures/backup/08-ib/ib1-foundations.html`: p6–9 lines113–177 Markov/objective/DPI; p11–20 lines186–281 derivatives and self-consistency; p22–26 lines291–361 RD/relevance/log-loss. Paired `ib1-foundations-note.html` expands derivatives and relevance proof. Main p27–34 information-plane material omitted.
- Qualification: archived “IB = R(D)” shorthand is too broad if read as ordinary fixed-distortion coding; archived global-sounding “optimal encoder” statement needs an interior-stationarity scope. Formula depends on induced representatives. Preserve mathematical depth while correcting these qualifications.
- Label: existing-course exposition.

## E03 — Primary IB source
- Claim: The IB optimization and coupled encoder/marginal/label-conditional equations are the selected original results.
- Source: Tishby, Pereira, Bialek, “The information bottleneck method,” manuscript dated 30 September 1999, arXiv v1 posted 24 April 2000; https://arxiv.org/abs/physics/0004057 and https://arxiv.org/pdf/physics/0004057 . PDF §3.1 p9 Eq15; §3.2 pp10–12 Theorem4/Eqs16–28; §3.3 pp13–14 distinguishes joint nonconvexity. Cite as 1999 manuscript (2000 arXiv posting), not an invented conference venue.
- Setup/limit: finite variables, fixed joint law; conditionals/marginals must be consistent. No uniqueness or global convergence claim is needed. Direct algebra below, rather than literal transcription of source Eq25/partition-function notation, determines signs/normalization.
- Label: published research manuscript.

## E04 — Relevance loss is predictive KL
- Claim: For Y–X–T under P(x,y,t)=p(x,y)q(t|x), d_q(x,t)=D(p(Y|x)||P(Y|t)), and D_q=E_{X,T} d_q, then D_q=H(Y|T)−H(Y|X)=I(X;Y)−I(T;Y)=I(X;Y|T). Thus I(X;T)−βI(T;Y)=I(X;T)+βD_q−βI(X;Y).
- Source: E02 p23–25; E03 §3; direct expansion of the log ratio and Markov condition. With finite alphabets, ignore zero-weight pairs and use 0log0=0. For a pair of positive joint mass the induced conditional has all needed support.
- Meaning: this is excess optimal predictive log-loss, not Hamming distortion or a weight-storage bit count. d_q changes when q changes. Equality to zero means the Y posterior is preserved a.s.; this does not imply reconstruction of X or arbitrary task sufficiency.
- Label: existing result / our checked derivation.

## E05 — One finite label/nuisance example
- Claim/setup: A,N independent fair bits; E independent Bernoulli(.1); X=(A,N), Y=A xor E. Compare four *candidate* deterministic representations T=X,A,N,constant. Rates in nats: ln4, ln2, ln2,0. Relevances: v,v,0,0, with v=ln2−h(.1)=0.3680642072. H(Y|X)=h(.1)=0.3250829734. Relevance losses: 0,0,v,v. Predicting the observed label has irreducible error .1 even with A; no noise-free-label claim.
- Source: speaker-created illustrative example; exact enumeration of 8 independent latent combinations (A,N,E) with specified masses. No experimental data. Threshold at which A beats constant *among these candidates*: β=ln2/v=1.8832235438. This is not the global IB frontier, a phase-transition theorem, or a proof that deterministic A is optimal among all stochastic encoders.
- Generated exhibit provenance: executor creates `05-information-bottleneck/checks/check-ib.py`; it must reproduce all plotted/table values and labels. Original diagram/table or bars, not a paper figure.
- Label: illustrative example / our calculation.

## E06 — Interior stationarity, not automatic global optimality
- Claim: In a fixed finite T alphabet with p(x,y)>0 and q(t|x)>0, write m(t)=Σ_x p(x)q(t|x), a(y,t)=Σ_x p(x,y)q(t|x), b(y|t)=a/m. Then ∂I(X;T)/∂q(t|x)=p(x)ln(q/m) and ∂I(T;Y)/∂q(t|x)=p(x)Σ_y p(y|x)ln(b/p(y)). Marginal derivative terms cancel; do not hold m,b fixed.
- Source: E02 p14–18, E03 §3.2; independent differentiation of Σp(x)q ln q−Σm ln m and Σa ln a−Σm ln m−Σ_{y,t}a(y,t)ln p(y). The last expression equals a constant term on the row-normalized feasible set; its off-simplex derivative supplies an x-only term that the row multiplier can absorb.
- Normalized interior stationary encoders satisfy q(t|x)=m(t)exp(−βd_q(x,t))/Z(x), Z=Σ_t m(t)exp(−βd_q). The x-only D(p(Y|x)||p(Y)) is absorbed into the multiplier. Derived m,b must be recomputed together. At a boundary this proof does not supply full KKT conditions. No assertion that a normalized one-step update solves the full problem.
- Check: `checks/check-ib.py` verifies row-sum-preserving directional finite differences against both derivatives on a positive finite law; normalizes the Gibbs update for fixed m,b and checks all induced conditionals. No new convergence proof required.
- Label: existing result / our checked derivation.

## E07 — Supervised VIB primary source and archive corrections
- Claim: Neural stochastic encoder + label predictor + reference-law penalty is the selected application.
- Source: Alemi, Fischer, Dillon, Murphy, “Deep Variational Information Bottleneck,” ICLR 2017, https://arxiv.org/abs/1612.00410 , inspected https://arxiv.org/pdf/1612.00410v4 (16 March 2017). PDF p1 Eq3/footnote3 multiplier convention; §3 pp3–4 Eqs5–17; supervised objective Eq17. Venue/author order verified on the PDF. OpenReview forum returned a verification page, not inspected content.
- Archive: `backup/08-ib/ib2-deep-learning.html` p20–25 lines276–334, notes for the same slides. Correct reuse errors: continuous MI is not *always* intractable; a standard-normal reference alone does not make arbitrary-encoder KL closed form; p25's displayed maximization formula subtracts a negative-KL expression and must not be copied. Use minimizing CE + nonnegative weighted KL.
- Limits: no generalization/robustness benchmark, no universal network-compression theorem, no VAE argument needed. Results in paper's experimental sections are not course claims here.
- Label: published result / source-reuse correction.

## E08 — Rate upper bound with exact slack
- Claim: R_r=E_X D(qφ(T|X)||r)=Iφ(X;T)+D(mφ||r). Assumptions: fixed p(x), measurable densities/masses relative to common reference measures, required absolute continuity, finite expectations for the displayed subtraction/equality proof. Finite positive case suffices for classroom calculation. Equality iff mφ=r as probability laws.
- Source: E07 §3 Eq13–14; E02 counterpart `ib2` p21–22. Proof: split ln(q/r)=ln(q/m)+ln(m/r), average, then use Σ_x p(x)q=m (integral analogue).
- Limit: minimizing R_r can reduce reference mismatch without reducing I(X;T). r must be a distribution independent of the particular x; allowing r(t|x)=q(t|x) is not this bound. Small latent dimension is not itself an MI value.
- Label: published result / exact-gap calculation.

## E09 — Relevance lower bound is recalled, not re-proved
- Claim: For label predictor sψ(y|t), C=E_{p(x,y)qφ(t|x)}[−ln sψ(y|t)]=Hφ(Y|T)+Gψ, where Gψ=E_T D(Pφ(Y|T)||sψ(Y|T))≥0. Thus Iφ(T;Y)≥H(Y)−C, equality iff predictor agrees a.s. Finite Y and finite loss for finite-gap statements.
- Source: active `04-variational-contrastive/lecture09-variational-mi.html` S12–S15, approved baseline; E07 §3 Eqs8–11. Label H(Y) is fixed only because the data distribution is fixed.
- Limit: an observed empirical loss is not automatically the population loss or a certified population-MI lower bound. No re-proof of BA here.
- Label: established course result.

## E10 — Consistent signs and the supervised surrogate
- Claim: L11 minimizes Bβ=I(X;T)−βI(T;Y). L12 uses Jλ=λI(X;T)−I(T;Y), λ≥0. For β>0, λ=1/β gives Jλ=Bβ/β and identical minimizers; endpoints treated separately. Larger λ weights rate more; larger β weights relevance more.
- From E08–E09: Lλ=C+λR_r=Jλ+H(Y)+Gψ+λD(mφ||r). Hence Lλ≥Jλ+H(Y). Exact tightness for λ>0 requires both gaps zero; at λ=0 only predictor gap matters. This identity does not say arbitrary training steps improve true Jλ.
- Source: E07 p1 footnote3 and Eq17, combined with established gap identities. No new variational family or theorem depth beyond combining the two bounds.
- Label: our calculation / published objective.

## E11 — Neural implementation scope
- Claim: Input x enters encoder qφ, sampled t enters classifier sψ; labels y enter the training loss, not the test-time encoder input. r(t) regularizes the induced representation distribution. The encoder parameters can of course have been trained using labels; the Markov condition is a fixed-model sampling statement, not a ban on supervised fitting.
- Source: E07 §3 Eq5 and Eq17. A diagonal-Gaussian instance may be stated: qφ=N(μφ(x),diag σ²φ(x)), σ>0, r=N(0,I), t=μφ(x)+σφ(x)⊙ε, ε~N(0,I). No Gaussian KL derivation or pathwise-gradient proof here; those remain W14. No need to display a closed-form KL to teach Eq17. Finite toy gives exact computable loss instead.
- Check/limit: minibatch averages estimate the empirical objective; Monte Carlo encoder samples estimate its expectations. Population generalization requires separate validation/assumptions. At test time predictive law is E_q sψ(y|T); evaluating at mean is generally not the same. Deterministic continuous maps can have infinite MI (e.g. continuous X and T=X); do not use H(T) as a universal differential-entropy substitute.
- Visual: no architecture figure appears in the selected source equations; an original equation-faithful computational diagram is appropriate. No empirical chart required.
- Label: published mechanism / qualified implementation interpretation.

## E12 — Exact finite VIB loss and two distinguishable gaps
- Setup: E05 X,Y; encoder T=A xor B, independent B~Bernoulli(η), η=.2. Then m(T)=uniform, P(Y≠T)=δ=.1+.8η=.26. Rate I(X;T)=ln2−h(.2)=.1927447570; relevance I(T;Y)=ln2−h(.26)=.1200902634; optimal prediction CE=h(.26)=.5730569171.
- Choose r(T=1)=.75 and predictor s(Y=t|t)=.6, s(Y≠t|t)=.4. D(m||r)=.1438410362; R_r=.3365857932; C=.6162465519; Gψ=.0431896347. At λ=.5, Jλ=−.0237178849, Lλ=.7845394485, Lλ−Jλ−H(Y)=.1151101529=Gψ+.5D(m||r). Matching reference to uniform and predictor to .74 removes gaps without changing encoder MI.
- Source: speaker calculation by joint enumeration. `checks/check-vib.py` reproduces all quantities, verifies gap signs, equality cases including λ=0, and invariance of true MI under reference/predictor-only changes. Use bars for magnitude comparisons, not an unreadable all-number table. Record inputs/parameters with any generated asset.
- Limit: one stipulated population toy, not trained-neural-network performance. No claim η=.2 optimizes a selected λ.
- Label: illustrative example / our calculation.

## E13 — Historical session 11: JS as label information
- Source/task: `courses/infotheory/overleaf/hwexam/midterm26.tex`, P3(a–c), statement lines279–303, supplied solutions309–345 at baseline. P,Q laws on {1,…,K}, R=(P+Q)/2, Z fair, X|Z=1~P and X|Z=0~Q; find p_X, identify JS(P||Q) with I(X;Z), find maximum. Already taught discrete MI/KL suffice; JS definition supplied by the original question. No GAN unit.
- Checked solution: p_X=R; I(X;Z)=.5D(P||R)+.5D(Q||R); 0≤JS≤1 bit. For K≥2 the maximum1 is attained by disjoint supports (e.g. point masses on1 and2); equality iff label is determined by X. For K=1 maximum0. Make K≥2 an explicit classroom assumption and note the original omitted it. Zero terms and R=0 off both supports are harmless. JS is symmetric but is not called a metric/distance satisfying triangle inequality.
- Corrections: archived solution line326 has a stray minus on the Q term; line334 uses an ambiguous bare conditional-KL notation without expectation. Re-derive correctly rather than copying. Do not alter the exam.
- Optional classroom illustration (not new historical subpart): P=(.75,.25), Q=(.25,.75), R=(.5,.5), JS=1−h₂(.25)=.1887218755 bits, posterior (.75,.25), Bayes accuracy .75. Label explicitly as instructor illustration, not a general accuracy-from-JS formula.
- `checks/check-problems11.py` must enumerate mixture/MI/JS, identical/disjoint cases, K=1 and the illustration. Label: authentic historical problem / checked solution / labelled illustration.

## E14 — Historical session 12: processing and common information
- Source/task: `courses/infotheory/overleaf/hwexam/midterm25.tex`, P3(a–b), lines274–287; solution310–328. (a) For Y1=F(X1),Y2=G(X2), prove I(X1;X2)≥I(Y1;Y2). (b) Given X0=F(X1)=G(X2), X12=R(X1,X2), show H(X12)+H(X0)≤H(X1)+H(X2). Use finite alphabets / finite entropies to avoid undefined infinity subtraction. Do not require independence.
- Checked solution: process each side in turn, I(X1;X2)≥I(Y1;X2)≥I(Y1;Y2). In (b), H(X12)≤H(X1,X2), and applying(a) with Y1=Y2=X0 gives I(X1;X2)≥H(X0). Add the two bounds. Explicit gaps: H(X1,X2|X12)+I(X1;X2|X0)≥0. This identity is optional discussion of equality after the main historical proof, not another assigned exam question.
- Instructor illustration only: independent fair U,V,W, X1=(U,V), X2=(U,W), X0=U, X12=(U,V,W): equality3+1=2+2 bits. Replace X12 with(V,W): strict2+1<2+2. Requires no newly introduced theorem. Do not promote X0 into a claim of maximum common information.
- `checks/check-problems12.py`: enumerate both examples and identity/gap, including a dependent finite law. Ruzsa/sum-difference later parts(c–d) excluded. Label: authentic historical problem / checked solution / labelled illustration.

## E15 — Reproduction and visual evidence
- No benchmark numbers or external empirical figures are requested. All new numbers are E05/E12/E13/E14 with known joint distributions. Mathematical proof exhibits do not require a cosmetic plot.
- Executor scripts belong within target `checks/`; generated diagrams/assets under target folder with source/inputs/generator recorded in leaf outline or a local provenance file. Checker output must compare actual displayed values if values are copied into an SVG; merely recomputing an unused value is insufficient.
- Sources use exact archived paths and primary PDF locators above. Scripts and assets are executor-authored; reviewer supplies only acceptance specifications. Label: provenance requirement.

## E16 — Additional archived-note reuse warnings
- Sources inspected: `backup/08-ib/ib1-foundations-note.html` lines50–93 and `ib2-deep-learning-note.html` lines68–97 at the frozen baseline.
- The IB note's iteration/convergence assertion is outside this selected derivation; do not copy a local-minimum guarantee as a consequence of stationarity. The VIB note's “generally unachievable” equality claim is not a theorem: equality means r=m and can hold, including our finite example. Its “q(y|t)≤p(y|t) in cross-entropy sense” must not be displayed as a pointwise probability inequality. The actual statement is an expected-log-loss/KL gap. The note's analogy identifying KL-to-prior as an ELBO approximation gap is not reused; ELBO is outside this folder.
- Current E08–E10 and the plan already specify the correct statements. An independent positive finite-law row-preserving directional-derivative spot check verifies E06 derivatives; a direct joint enumeration verifies E04 relevance identity. This is reviewer verification, not a replacement for executor's reproducible check scripts.
- Label: source-reuse corrections / our calculation. Earlier archived notes remain untouched.


## E17 — Round-1 logical-scope clarification
- Claim: E14's X12=R(X1,X2) makes the pair sufficient to compute X12, not necessary as two indispensable inputs. R(x1,x2)=x1 or a constant is an immediate permitted counterexample to “only the pair.” The historical inequality/proof is unchanged.
- Claim: under E06's finite-positive interior assumptions, the self-consistent Gibbs equation is the first-order stationarity condition. It does not certify a local or global minimum. Necessity-only language refers to minimization, not a denial of stationarity when the consistent equation holds. This follows by substituting the equation into the displayed row-multiplier derivative; no additional theorem unit or convergence claim is needed.
- Claim: E04's distortion depends on the encoder through b; choosing the label defines relevance but does not freeze d_q. Neural tractability is typical, not a universal impossibility of computing m,b.
- Clarification of E08 shorthand: R_r=Iφ(X;T)+D(mφ||r) is an identity throughout its stated scope. “Equality iff mφ=r” means equality in R_r≥Iφ(X;T), not in the identity. In E10, λ=0 removes λD(mφ||r) from the loss without forcing D(mφ||r)=0.
- Source: E04/E06/E08/E10/E14, their displayed algebra, and the frozen source tasks. Label: our checked clarification; supersedes any contrary summary wording, not the valid main derivations.

## E18 — Explicit finite counterexample on L11 S36
- Claim/setup: on E05's law, an input-independent uniform binary T is a strictly-positive Gibbs fixed point at every β and has Bβ=0. The strictly-positive encoder q(T=A|X)=0.99, q(T≠A|X)=0.01 has rate ln2−h(.01), relevance ln2−h(.108), hence B4≈−0.7662. Therefore that independent stationary point need not be a global minimizer.
- Source: own finite-law calculation; committed `courses/infotheory/lectures/05-information-bottleneck/checks/check-ib.py`, S36 verification at reviewed58e5e4d. Main explanation must define the encoder instead of only naming “soft-A.” No global frontier/optimizer is claimed.
- Checked β set in that script is {0,0.5,1,2,4,10}; the all-β fixed-point statement follows algebraically. Label: illustrative example / our calculation.

## E19 — Frozen archive locators and numerical-figure provenance audit
- Source: `courses/infotheory/lectures/backup/08-ib/ib2-deep-learning.html` at baseline5cfbecf and reviewed58e5e4d (unchanged): rate lemma p21 L286–295; proof p22 L297–303; BA p23 L305–314; correct maximization objective p24 L316–325/formula321; architecture p25 L327–333, isotropic wording329 and erroneous Gaussian expansion330; VAE comparison p26 L335–363. These precise locators refine E07's broad p20–25/L276–334 range and reject work-r1 issue2's L319–325 sign-error attribution. The archived correct objective must not be labelled wrong. Archive remains protected.
- Primary source remains Alemi et al., arXiv1612.00410v4 / ICLR2017, https://arxiv.org/pdf/1612.00410v4 : §3 PDF pp3–4, Eq5 sampling law and Eq17 objective; §4.1 p5 diagonal-Gaussian experiment. Figure1 is MNIST results, not an architecture figure. The course computational diagram is original and equation-faithful. Scratch research/vib.txt line locators are not portable shipped provenance.
- New S11 density illustration: p(x1)=p(x2)=1/2; q(.|x1)=N(−1.5,.7²), q(.|x2)=N(1.5,.7²), m their equal mixture, r=N(0,1). Domain t∈[−4,4], step .1, source transform X=500+100t, Y=240−300 density, one-decimal coordinates. Independently recomputed all 4×81 path vertices at58e5e4d; maximum error below .05 coordinate units. This is our illustrative law, not measured data or a copied paper figure.
- Reproduction requirement E15 remains: executor extends `courses/infotheory/lectures/05-information-bottleneck/checks/check-vib.py` (or a scoped local generator) to regenerate/compare these actual SVG paths and documents its command. Current script checks bars, not these curves. Reviewer calculations do not replace a committed reproduction path.
- Label: source-location correction / original illustration / independent numerical verification.


## E20 — The archived rate proof already exposes the exact gap
- Claim: the new L12 S12 note must not say the archive proved only the inequality. The unchanged archived main proof explicitly displays the exact decomposition before taking the inequality.
- Source: `courses/infotheory/lectures/backup/08-ib/ib2-deep-learning.html` at baseline5cfbecf and reviewed107b311, p22 L297–303, especially L300–302: average conditional KL equals I(X;T) plus marginal-reference KL. This sharpens the E19 proof locator; it does not change E08 or the selected theory depth.
- Label: source-attribution correction. F09 replaces the inaccurate sentence and adds the proof locator; the archive stays untouched.
