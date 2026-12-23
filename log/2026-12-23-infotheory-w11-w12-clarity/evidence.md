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

## E21 — Clarity baseline, inherited scope and verified progression
- Exact baseline6a7fd4404d05c74f5cb66094ce7851b63e198395. After11:42KST parent-integration pointer, local/origin parent and child refs and GitHub REST PR86 independently match it; PR open/unmerged, remote main/base0f511326363c1080354ebb4b16b13ce89b329de5 unchanged. The approved W9–W10 clarity revisionfd9475e and child-log-only closeout6a7fd44 are integrated, with no new commit.
- E01–E20 above are copied unchanged from the original approved W11–W12 job. Their historical baseline/source descriptions remain historical. This medium clarity pass changes exposition, not their source set or selected depth; C24–C27 and parent plansv6/v7 authorize sequential, as-needed review. No new large-job scope or literature unit.
- Target folder at this baseline has L11/L12/P11/P12=42/38/22/21 paired pages,123total and90/90/40/40min. Current integrated course has28pairs,1234main/note pages=851lecture+383problem. Figures are original inline exhibits, no imported architecture figure or empirical benchmark.
- Label: exact integration verification and authorized planning scope, not implementation approval.

## E22 — Fuller application context from the existing mechanism
- Primary sources re-opened Dec23: Alemi, Fischer, Dillon, Murphy, ICLR2017, https://arxiv.org/pdf/1612.00410v4 , introduction PDFp1, §3 “VARIATIONAL INFORMATION BOTTLENECK” pp3–4 Eqs5–17, §4.1 “BEHAVIOR ON MNIST” pp4–5 and §4.1.1 p5; Tishby, Pereira, Bialek, 1999 manuscript, https://arxiv.org/pdf/physics/0004057 , introduction and §3. Existing local primary PDFs/text also inspected. No new research result added.
- Context to expose: input/label pairs define a supervised task; a neural encoder produces a stochastic representation, and a normalized classifier maps that representation to label probabilities. A chosen intermediate representation is not stored network weights. Fixed-model Markov sampling does not prohibit supervised fitting. Gaussian example outputs coordinatewise mean/scale, samples a code, then predicts labels; inference averages model probabilities. Source notation translated to the course's q_phi,s_psi,r,lambda.
- The course's diagrams remain original and equation-faithful. Alemi Figure1 is a result, not an architecture diagram; do not fabricate a paper figure or import its accuracy/robustness claims. No layer-count/benchmark/optimizer survey. Existing E11/E19 and original L11S04/L12S04,S31–S34 notes already contain the mechanism; clarity makes the background visible before formulas.
- Label: published mechanism, selected exposition and notation translation; not empirical performance evidence.

## E23 — Current prerequisite and navigation locators
- Exact6a7fd44 active earlier decks inspected. Use these current IDs/pages in target notes/leaf; on main slides recall the mathematical statement, not a filename. Replaces only outdated active-deck locators in E01/E09 and baseline target notes/leaf; archived source locators remain unchanged.
- `01-entropy-lossless/lecture01-entropy-loss.html`: binary entropy maximum S08p10; entropy0 S09a/bpp11–12; KL S14p21; CE identity S16ap23/proofS16b1/b2pp24–25; Gibbs S20p30/proofS21a–cpp31–33/equalityS22a/bpp34–35.
- `02-mutual-information/lecture04-mutual-information.html`: conditional entropy S08a/bpp12–13; entropy chain S09p14/proofS10a/bpp15–16; zero conditional entropy iff function S14ap22/proofS14b/cpp23–24; MI as reduction S16p26/symmetryS17a/bpp27–28; MI as KL proof S18a/bpp29–30, nonnegative/independenceS19a/bpp31–32; conditional CE setupS21a1/a2pp34–35/proofS21b1/b2pp36–37; conditional MI S24a/bpp41–42 and MI chainS25a/bpp43–44; DPI S31p54/proofS32a–cpp55–57, equality/sufficiencyS33a/bpp58–59; fixed encoder versus supervised fitting S34a/bpp60–61.
- `03-lossy-quantization/lecture06-rate-distortion.html`: information RD definition S09p15, externally chosen distortion setup S07a–S08pp10–14; no operational theorem re-proof. `lecture05-continuous-quantization.html`: continuous MI as joint/product KL S20p31, density formula/qualification S21a/bpp32–33. The retained L12 infinite-MI example is already in this target baseline; no new proof is requested.
- `04-variational-contrastive/lecture09-variational-mi.html`: BA theorem S12p18, exact-gap proof S13a–S14bpp19–23; population loss/fixed-predictor interpretation S15a/bpp24–25; representation application S19a–cpp32–34. Replace leaf's old S12–S14 shorthand and give precise current targets.
- Recompute every local page reference after splitting: both note headers, proof-step routes, source comments, recap/question cues, figure/check descriptions and work-pause references. Keep old archive page numbers tied explicitly to archive filenames. Leaf scope should distinguish the finite relevance identity (zeros allowed on unused pairs), strictly positive interior derivatives, and qualified continuous VIB rate identity; not one blanket positivity assumption for all examples.
- Label: exact navigation/source audit and clarification of unchanged theorem scope.

## E24 — Preserve qualifications while simplifying the explanation
- Sources: existing E06/E08/E10/E11/E12/E17/E18 and exact baseline L11S28b/S32/S35 notes, L12S06/S19/S33–S35 notes. No new theoretical result.
- L11 frozen-m warning: holding m fixed inside the expanded sum m ln m yields the wrong direct-q derivative p(x)(ln q+1). Freezing m only in the ratio produces another expression; the note already distinguishes these extensions. Specify the form rather than conflating both mistakes. Actual derivative must track the same induced laws throughout.
- In Gibbs weights the exponential factor decreases with d_q for beta>0, all else fixed (unchanged at beta0). Across t, total assignment odds also depend on m(t). Preserve both factors, not an unqualified ranking by mismatch alone.
- L12 h(.26) is irreducible for the fixed noisy encoder, not a universal floor under changing q: it includes data-label and encoder noise. Fixed-q classifier improvement can remove G_psi only. “Never computed” means this chosen training recipe does not require exact MI,m_phi,b_phi, not that those quantities are impossible to compute in every model. Mixture/log Monte Carlo statements must retain scope (generally biased/not automatically unbiased, not invariably biased even for a degenerate estimator).
- The Gaussian sampling relation is stated, not a pathwise-gradient or Gaussian-KL proof. Existing note toy for inference .8·.6+.2·.4=.56 may be shown on main; the .560522 logit contrast remains note detail if space is needed. No new numerical example or experiment.
- Label: existing-source qualifiers and checked elementary interpretation; no new theorem unit.

## E25 — Baseline checks, historical integrity and target accounting
- Read all123 exact-baseline main pages, corresponding ID/pace maps and relevant source/qualification/navigation notes. Read the target leaf, series/course/root outlines and PLANNER_BRIEF-directed DESIGN_SYSTEM sections1/2/4/5/6/8/9/10 plus graduate-math exemplar rhythm. This is planning/source inspection, not a new full baseline visual review.
- All four committed numerical suites rerun from exact6a7fd44 target snapshot: check-ib.py, check-vib.py, check-problems11.py, check-problems12.py pass, including substantive mutation tests and every generated S11 density path. No teaching source or check script was edited by slides-review.
- Historical sources re-read at6a7fd44: midterm26.tex279–345 and midterm25.tex274–328. Retain every selected on-slide quotation fragment and all assigned subparts, points, dates and units; full originals remain in notes. P11's omitted informal “distance” preamble is already recorded note-only and must not become a metric claim. Keep the corrected Q-term sign/conditional-KL expectation and P12 part(a)'s accepted two-DPI proof, not the key's route as a new mandatory proof. K>=2/finite entropy are ours, labelled. No Ruzsa parts or invented IB homework.
- Final plan-v1 targets69/65/33/32=199paired pages,134lecture+65problem. All123baseline ID-group budgets independently sum exactly, section totals90/90/40/40 unchanged. Student work remains P11S06=2,S09=5,S15=4;P12S06=5,S13=5. No part of those pauses funds the extra exposition.
- Prospective course inventory1234+(199−123)=1310=905lecture+405problem,28pairs. These are targets, not implemented counts. Actual maps and any necessary extra splits require reporting/recomputed pointers; no font shrinking to meet the target.
- Label: baseline numerical/source verification and planning acceptance; no future edited-deck certification.

## E26 — Exact Alemi section heading
- The primary PDF's §3 heading is **“METHOD”**, not E22's descriptive “VARIATIONAL INFORMATION BOTTLENECK.” This supersedes only that heading in E22; PDFpp3–4/Eqs5–17 and all mechanism claims remain unchanged. Verified against the primary PDF text (the existing research/vib.txt extraction line152). Use “§3 Method” or simply “§3,” never the incorrect expanded heading. Label: source-heading correction.

## E27 — Exact first clarity review, visual checks and accounting
- Reviewed pushed aa43e23e999631297b1f0c71b0ffb88432f8aae7, content bc7c3e06c2f2cb48482e4b25ebbfc6221462b3da, against exact6a7fd4404d05c74f5cb66094ce7851b63e198395. Local/origin/GitHub REST and eight reviewer record copies verified before living refresh. All199 main and paired note articles read; all199 main pages visually inspected from exact Chromium PDFs at60dpi. Four numerical suites (including mutations) and eight HTML lints pass. Check changes preserve substantive tests.
- IDs match main/note in order,69/65/33/32; page headers/cumulative times and all123baseline group budgets verified. Section totals90/90/40/40 unchanged; student work2/5/4 and5/5 preserved. Candidate course28pairs,1310=905lecture+405problem; parent remains1234integrated pages at6a7fd44.
- Live1280x720 probe: no visible main element outside its slide or cite/counter collision. Four notes at430viewport have actual415root/415scroll width, zero visible inner scrollers and zero KaTeX errors; main KaTeX/images/fonts also clean. Independently generated baseline print PDFs: all four title-page text extents/page sizes match the candidate exactly;960x540, maxy439.691583 for lectures and411.077326 for problems. Thus5efc9ff fixes print scale as reported.
- Scoped targetleaf/series/root outline lint0stale/0warnings; all18section ranges and42leaf theorem/proof/example pointers checked at correct slide boundaries, plus changed root pointers/current prerequisites. Protected diff confines other-folder changes to authorized root/series/W9leaf status and log records; teaching, exams, archive, reference and sharedscripts elsewhere unchanged.
- Historical source blocks re-read: midterm26.tex279–345 and midterm25.tex264–328. P12points/colon restoration accepted. P11cards preserve baseline teaching order, not the exam's complete order; note107–108 explains the reordering. Correct work-r2's description, not frozen work-r1 or the accepted teaching order. Reviewer scratch must remain untracked perplan-v1§6.
- Label: exact-commit source, numerical, visual and structural verification; review-r1 is revise, not approval or parent integration.

## E28 — Explanation corrections for first clarity review
- Sources: retained E04/E06/E13/E14/E15/E17/E24; exact candidate L11S19b/S32a–b, L12S06a, P11S12b and P12S11b/S18b. Primary stationary normalization rechecked in Tishby et al., https://arxiv.org/pdf/physics/0004057, Eq16. Supervised mechanism rechecked in Alemi et al. v4, https://arxiv.org/pdf/1612.00410v4, §3 Method, Eqs5–17; no empirical section used as performance evidence.
- F01: sufficiency for Y does not imply exclusivity. T=X is a counterexample to “and for nothing else” and a categorical inability to recover X. State lack of a guarantee for other tasks, not their impossibility.
- F02: q=m exp(−beta d) times a row factor; normalization sets Z=sum_t m exp(−beta d), so the multiplicative factor is1/Z. The current main formula is correct; the note must identify the reciprocal rather than call the preceding factor Z.
- F03: taking log of a finite-sample mixture estimate is generally biased, not invariably; when the sampled conditional value is constant, the mixture estimate and its log are exact. Preserve E24 qualification without adding a new theorem/unit.
- F04: H(R)−[H(P)+H(Q)]/2 = I(X;Z) is information learned about the component, not remaining uncertainty H(Z|X). For P=Q the first is0 and the latter1bit; disjoint components give1 and0. Existing endpoint examples establish this distinction.
- F05: P12 bounds H(X12)+H(X0) by H(X1)+H(X2), a sum of marginal entropies. In its existing shared-bit equality example, these sums are4bits but H(X1,X2)=3bits. Do not describe the bound as joint input entropy.
- Optional F06/F07 prefer method-relative “variational substitutes” and “not required by this recipe”; no universal tractability/impossibility claim is needed. The Gaussian closed-form note is read in its stated Gaussian-formula context; no extra Gaussian theorem is requested.
- Label: elementary verification/interpretation of existing statements and examples, not new research or expanded syllabus.

## E29 — Clarity round2 approved at exact c6cf385
- Exact pushed c6cf3854015cc2775f5901d6d759d59ac4cdedfc, content4474a7720349adaca8ae03386d24875d3b696b3a, verified local/origin/GitHub REST. Nine reviewer copies match before living refresh. Review-r2 approves allF01–F07; optional preferences taken. T=X note addition is the existing review's counterexample, not new scope. P11report now distinguishes baseline teaching order from full exam order; audit scratch remains untracked.
- All16 changed/main-neighbour pages visually rechecked (L11pp30–32/67–69,L12pp55–58,P11pp20–22,P12pp15–17) plus narrow-note F02/F03 views; no new defect. All4mains live1280x720 geometry/citecounter/KaTeX/images/fonts clean. All4notes430viewportactual415/415,0visible scrollers/KaTeXerrors. All4candidate print PDFs match frozenbaseline page size/text extents. R1's full199main/notes review covers unchanged content; no renewed fullvisualclaim.
- Four numericalsuites/eightHTMLlints pass; targetleaf/series/rootoutline0stale/0warnings. Teachingdiff16 one-for-one replacements in8HTML; everylinecount/IDposition/IDorder/pace/style unchanged; checks/outlines/assets/reference/sharedscripts/historicalsource unchanged. All123groups/90/90/40/40/sectionbudgets/workpauses and199pairedIDs retained; prior18sectionranges/42proofpointers unchanged. Candidatecourse1310=905+405,28pairs; parentstill1234integratedpages.
- Parentlocal/origin/RESTPR86still6a7fd4404d05c74f5cb66094ce7851b63e198395,open/unmerged; main/base0f511326363c1080354ebb4b16b13ce89b329de5 unchanged. Authorize child-log-onlycloseout afterc6cf385, thenverify before a separate exactparentFForder. Deferparentlivingcopies/completionlabels to nextauthorizedtopicrecord. W13–W14held; noactualquotaevent ormergeorder.
- Label: exact revision approval and scoped closeout gate, not parent integration.
