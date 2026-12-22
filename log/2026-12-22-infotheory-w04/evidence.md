# W4 evidence register

All repository sources below are pinned to **eb1f58b960685d44f1726c8fc0f37007e30b59cc**. Original archived content was moved from parent baseline 0f511326363c1080354ebb4b16b13ce89b329de5 without substantive changes. Survey cutoff: existing course material; no new paper/benchmark claims. All logarithms below are base2; all lecture random variables have finite alphabets. Classical results are labelled published results with the course's exposition as the local source; computations/applications are labelled separately.

## E01 — Approved scope and sequence
- Claim: W4 teaches joint/conditional entropy, MI/CMI, chain rules and DPI through finite bottlenecks and label prediction. No Fano, channel coding/capacity unit or generalization theorem. The problem session may revisit W2 typicality.
- Source/version/locator: parent `../2026-12-22-infotheory-14week-refactor/plan-v3.md`, weekly argument row4 and cumulative problem row4; `plan-v4.md`, later-folder targets and sequential gates; Albert C06, C11, C15–C22 in requests.md. Approved scope, not mathematical evidence.
- Setup/limits: one90-minute lecture and one40-minute session in the second topic folder. Does not authorize later-folder drafting or a second PR.
- Label: illustrative example (approved teaching design; not evidence for a mathematical claim).

## E02 — Already-taught facts to recall, not re-prove
- Claim: entropy, cross-entropy, KL/Gibbs and finite-alphabet maximum entropy are available; IID weak typicality and AEP are available; conditional probability products were used in arithmetic coding.
- Sources: [lecture01](https://github.com/albert-no/slides/blob/eb1f58b960685d44f1726c8fc0f37007e30b59cc/courses/infotheory/lectures/01-entropy-lossless/lecture01-entropy-loss.html), S16 (line528), S20–S23 (lines628–687); [lecture02](https://github.com/albert-no/slides/blob/eb1f58b960685d44f1726c8fc0f37007e30b59cc/courses/infotheory/lectures/01-entropy-lossless/lecture02-lossless-limits.html), S23–S26 (lines505–552); [lecture03](https://github.com/albert-no/slides/blob/eb1f58b960685d44f1726c8fc0f37007e30b59cc/courses/infotheory/lectures/01-entropy-lossless/lecture03-arithmetic-llm.html), conditional prefix-probability construction. Matching note articles and leaf OUTLINE give expanded proofs.
- Setup: weak typical set uses absolute information deviation ≤ε; empirical observed loss is not identical to a population expectation. Finite maximum requires a finite alphabet.
- Does not establish: general conditional entropy or MI has already been taught. Those are new here.
- Label: published results (classical; approved local exposition).

## E03 — Joint/conditional entropy and chain rule
- Claim: H(A,B)=H(B)+H(A|B); conditional entropy is a weighted average over positive-probability conditioning values. Iteration gives the n-coordinate chain rule. H(A|B)=0 iff A is a function of B almost surely in the finite discrete setup.
- Sources: [archived entropy2](https://github.com/albert-no/slides/blob/eb1f58b960685d44f1726c8fc0f37007e30b59cc/courses/infotheory/lectures/backup/01-entropy/entropy2-joint-mi-fano.html#L72-L217), p4–17; [canonical course notes](https://github.com/albert-no/slides/blob/eb1f58b960685d44f1726c8fc0f37007e30b59cc/courses/infotheory/notes/section/Entropy.tex#L153-L193), “Joint and Conditional Entropy.”
- Setup: finite alphabets, 0log0=0, condition only where the marginal is positive; both finite entropies avoid undefined ∞−∞.
- Does not establish: a particular conditional entropy must be below the unconditional one; conditional entropy is not differential entropy.
- Label: published result (classical; local proof).

## E04 — MI, independence, conditioning and bounds
- Claim: I(A;B)=H(A)+H(B)−H(A,B)=D(p_AB||p_Ap_B). It is symmetric, nonnegative, zero iff independence, and bounded by min{H(A),H(B)}. Thus conditioning reduces entropy on average, with equality iff independence.
- Sources: [archived entropy2](https://github.com/albert-no/slides/blob/eb1f58b960685d44f1726c8fc0f37007e30b59cc/courses/infotheory/lectures/backup/01-entropy/entropy2-joint-mi-fano.html#L166-L188), p13–14, and p20–26 lines239–335; [canonical notes](https://github.com/albert-no/slides/blob/eb1f58b960685d44f1726c8fc0f37007e30b59cc/courses/infotheory/notes/section/Entropy.tex#L195-L244), “Mutual Information,” equivalent forms and basic properties.
- Setup: finite variables. Gibbs is recalled before applying it to the joint and product laws. Joint-positive cells always have positive marginals. Prove the identity before using it to prove conditioning reduces entropy; avoid circular reasoning.
- Does not establish: MI is a distance metric, a causal effect or classification accuracy. Do not use multi-variable Venn areas as a universal nonnegative decomposition.
- Label: published result (classical; local exposition).

## E05 — Conditional MI and information chain rules
- Claim: I(A;B|C)=H(A|C)−H(A|B,C)=E_C D(p_AB|C||p_A|C p_B|C)≥0; equality iff conditional independence for each positive-mass C. I(A;B,C)=I(A;B)+I(A;C|B). The coordinate chain follows by applying the entropy chain rule with and without the other variable.
- Sources: [archived entropy2](https://github.com/albert-no/slides/blob/eb1f58b960685d44f1726c8fc0f37007e30b59cc/courses/infotheory/lectures/backup/01-entropy/entropy2-joint-mi-fano.html#L348-L397), p28–32; [canonical notes](https://github.com/albert-no/slides/blob/eb1f58b960685d44f1726c8fc0f37007e30b59cc/courses/infotheory/notes/section/Entropy.tex#L246-L289).
- Setup: define CMI before its first use in a chain rule. CMI's nonnegativity does not imply I(A;B|C)≤I(A;B). The source's independent fair bits and parity show an increase from0 to1; identical copies show a decrease from1 to0.
- Does not establish: pairwise independence implies joint independence. The parity illustration also prepares a deliberately cumulative W5 problem, not an unseen assessment.
- Label: published result (classical; local proof/example).

## E06 — DPI, equality and finite bottlenecks; reuse correction
- Claim: A→B→C means p(a,b,c)=p(a)p(b|a)p(c|b). Expanding I(A;B,C) in two orders gives I(A;B)−I(A;C)=I(A;B|C)≥0. Equality iff A and B are conditionally independent given C. If C=g(B), C retains all B's information about A exactly when p(a|b)=p(a|g(b)) on supported b.
- Sources: [archived entropy2](https://github.com/albert-no/slides/blob/eb1f58b960685d44f1726c8fc0f37007e30b59cc/courses/infotheory/lectures/backup/01-entropy/entropy2-joint-mi-fano.html#L399-L473), p33–38; [canonical notes](https://github.com/albert-no/slides/blob/eb1f58b960685d44f1726c8fc0f37007e30b59cc/courses/infotheory/notes/section/Entropy.tex#L258-L275); [Midterm2026 P1(2)](https://github.com/albert-no/slides/blob/eb1f58b960685d44f1726c8fc0f37007e30b59cc/courses/infotheory/overleaf/hwexam/midterm26.tex#L63-L67), solution lines115–122.
- Setup: if X→T→Z and |T|≤K, then I(X;Z)≤I(X;T)≤H(T)≤log2K. Deterministic T=f(X) has I(X;T)=H(T); stochastic encoders need not attain it. Cardinality, not real-valued vector dimension, is the condition.
- Correction: archived p35 parenthesis calls B/Y the sufficient statistic in the equality statement; its note around lines93–95 also reverses the useful direction. For deterministic C=g(B), **C is sufficient for A relative to B**. State the conditional-independence/posterior equality rather than copy the erroneous wording. The Markov equality itself is correct. Do not edit the archive.
- Does not establish: strict information loss at every layer; improved/generalizing predictions; superiority of smaller networks; a finite bit bound for a continuous representation merely from its width.
- Label: published result plus our calculation (reuse audit).

## E07 — One correlated table supplies three exact examples
- Claim: p(A,B) has rows A=0,1 and columns B=0,1 with cells (1/2,1/4;0,1/4). H(A)=H_b(1/4)=0.8112781245, H(B)=1, H(A,B)=1.5, H(A|B)=0.5, H(B|A)=0.6887218755, I(A;B)=0.3112781245 bits. Given B=1, A is fair, so H(A|B=1)=1>H(A); given B=0 entropy is0.
- Source: [archived entropy2](https://github.com/albert-no/slides/blob/eb1f58b960685d44f1726c8fc0f37007e30b59cc/courses/infotheory/lectures/backup/01-entropy/entropy2-joint-mi-fano.html#L139-L153), p11; evaluated directly from E03/E04. Relabelling (A,B) as (Y,T) supplies the classification example in E08.
- Correction: archived p15 “H(X|Y=y)>H(X)” instead uses an erasure-like construction attaining equality for one condition. Its numbers do not demonstrate its strict title. Use the table above, not that construction, for a genuine strict example.
- Setup: exact rational inputs; round main-slide information values to three decimals consistently, keep exact expressions in notes. These are synthetic probabilities, not estimated data.
- Generated figures/checks: slides to record inputs beside the table/diagram and implement `courses/infotheory/lectures/02-mutual-information/checks/check-w04.py` for numerical regeneration. This is a planned implementation path, not a claim the file already exists.
- Does not establish: conditioning is misleading or changes the underlying truth; one event versus the weighted average are different quantities.
- Label: illustrative example / our calculation.

## E08 — Conditional prediction loss connects MI to a classifier
- Claim: for a fixed finite label/feature law p(Y,T) and a conditional predictor q(y|t), L(q)=E[-log2 q(Y|T)]=H(Y|T)+E_T D(p(Y|T)||q(Y|T)). Thus the minimum over all conditional pmfs is H(Y|T), attained by the true posterior. The no-feature minimum is H(Y), so the optimal population log-loss reduction is I(Y;T).
- Source: [approved lecture01](https://github.com/albert-no/slides/blob/eb1f58b960685d44f1726c8fc0f37007e30b59cc/courses/infotheory/lectures/01-entropy-lossless/lecture01-entropy-loss.html#L528-L538), S16 CE=H+D, applied conditionally then averaged; E03/E04. This is an elementary application of the taught identity, not a new variational-estimation theorem.
- Setup: support-compatible q for finite loss, otherwise L=∞. True-posterior optimum is over all pmfs, not necessarily attainable by a finite neural-network family or a finite-logit softmax. For E07 relabelled Y=A,T=B, loss falls from0.811278… to0.5, gain0.311278… bits per example.
- Does not establish: the same improvement for 0–1 error, arbitrary trained models, finite-sample empirical loss or test accuracy; do not equate bits per example with an actual compressed file.
- Label: our calculation, derived from published identities.

## E09 — A finite parity representation preserves the label, not the full input
- Claim/setup: U,V are independent Bernoulli(1/2); X=(U,V) has four equiprobable states; label Y=U XOR V. Good representation T=f(X)=U XOR V, bad representation R=U. Both are deterministic binary codes with I(X;T)=I(X;R)=1 bit, versus H(X)=2. Yet I(Y;T)=1, I(Y;R)=0; H(Y|T)=0, H(Y|R)=1. Computing f uses X, not a supplied test label.
- Sources: parity construction [canonical notes](https://github.com/albert-no/slides/blob/eb1f58b960685d44f1726c8fc0f37007e30b59cc/courses/infotheory/notes/section/Entropy.tex#L278-L289); deterministic/bottleneck consequences E03/E06. This labelled-input instantiation is our illustration, not a reported experiment.
- Application: Y→X→T for a fixed encoder and an independent fresh test draw. A nonlinear feature can make a restricted head more useful without increasing I(Y;T). For the four equally weighted points, an affine threshold on raw (U,V) cannot separate XOR: the two positive scores sum to the same value as the two negative scores. It can classify three of four (threshold U+V>1/2), giving best accuracy3/4. An affine threshold on T at1/2 is perfect. The unrestricted Bayes rule on X was already perfect, so no Bayes improvement is claimed.
- Limits: an illustrative fixed feature map is not evidence that training learns it, improves generalization or makes MI a universal representation score. Training parameters are held fixed before the fresh input; no claim about training-set dependence. Finite-alphabet restriction remains essential.
- Generated figure/check path planned for slides: `courses/infotheory/lectures/02-mutual-information/checks/check-w04.py`; enumerate four inputs and labels, compute entropies/MI and check depicted threshold predictions. Main figure is the four-point labelled square, not a new empirical chart. Cite as illustrative.
- Label: illustrative example / our calculation.

## E10 — Historical typicality question, exact selected subparts
- Claim: Midterm2024 P1(2)(b–c) asks for the most probable length-n sequence and its probability, then membership in A_ε^(n) for ε=0.1 and1. Distribution A–F is (1/2,1/4,1/8,1/16,1/32,1/32). Part(a) entropy was already solved in the W1 problem session and is recalled here, not assigned again.
- Source: [Midterm2024](https://github.com/albert-no/slides/blob/eb1f58b960685d44f1726c8fc0f37007e30b59cc/courses/infotheory/overleaf/hwexam/midterm24.tex#L70-L90), exact question. Weak-typical boundary uses ≤ε.
- Checked answer: H=31/16; unique most probable sequence A^n for integer n≥1, probability2^(−n). Its per-symbol information is1, deviation15/16. It fails ε=0.1 and passes ε=1 for every n≥1. No contradiction with typical-set probability→1: that limit is about random draws' aggregate mass, not the most probable individual sequence.
- Optional explanatory witness used in the plan: n=32 counts(16,8,4,2,1,1) give empirical frequencies equal to the source; every arrangement of that type has information rate31/16 exactly. This is an instructor illustration, not an extra original subpart.
- Generated diagram/check path planned: same check-w04.py as E09; retain rational inputs and exact H/gap.
- Does not establish: A^n eventually becomes typical at fixed small ε, or that every typical string is equally likely exactly.
- Label: illustrative example (historical assessment) / our calculation (solution).

## E11 — Historical strong-to-weak typicality question and required qualification
- Claim: Midterm2026 P1(5) supplies counts N(x|x^n), defines strong ε-typicality by |N/n−p(x)|<ε for every x, and asks for |−n^(−1)log p(x^n)−H(X)|<(ε/p_min)H(X).
- Source: [Midterm2026](https://github.com/albert-no/slides/blob/eb1f58b960685d44f1726c8fc0f37007e30b59cc/courses/infotheory/overleaf/hwexam/midterm26.tex#L82-L95), statement; solution lines167–178.
- Required explicit qualification for the active adaptation: finite alphabet with at least two symbols, all p(x)>0, n≥1, ε>0. Then p_min>0 and every log(1/p(x))>0. With singleton support H=0, the original strict conclusion would be0<0, false. Label the question “Midterm2026 P1(5), adapted: finite nondegenerate alphabet stated explicitly.” Preserve its strong '<' and its requested conclusion. The singleton exception is mentioned in notes, not silently dismissed.
- Checked proof: put qhat(x)=N(x|x^n)/n and w(x)=log2(1/p(x)); information deviation = |Σ(qhat−p)w| ≤Σ|qhat−p|w < εΣw ≤ (ε/p_min)Σpw = (ε/p_min)H. The strict step follows from the finite positive weights. The last bound is generally loose; do not present its constant as optimal.
- Does not establish: weak typicality implies strong typicality with the same ε, or that the two tolerance parameters have the same units. No method-of-types or strong-AEP theorem is needed; definition is supplied and the proof is finite algebra.
- Label: illustrative example (historical assessment) / our calculation (solution audit and correction).

## E12 — Rendering gate inherited from approved folder1
- Claim: main slides must be checked both in print and in live navigation after entry animations; print-only checking misses citation/pagination collisions. Notes must be readable at narrow viewport width.
- Source: child `../2026-12-22-infotheory-w01-w03/review-r2.md` F22 and `review-r3.md`; pinned approved first-folder main files contain local remedies. DESIGN_SYSTEM.md §§1,6,8–10 remains the authority.
- Setup/limits: use the shared reference engine unchanged; any needed remedy must remain locally scoped. No authorization for repository-wide maintenance. Repository-wide outline-lint has a pre-existing unrelated trustworthy-ai pointer failure; report it separately from new errors.
- Label: our calculation (observed presentation defect/verified correction), not a new design rule.

## E13 — Checked bounded elaborations in draft a471786
- Claim/setup: for the six-symbol source and n=32 counts(16,8,4,2,1,1), each arrangement has probability2^-62; the multinomial count is6,498,159,880,212,000 and its total type probability is approximately0.001409. This is one type, not the entire weak typical set. Also, X uniform on{0,…,7}, T=floor(X/2), Z=3T+N with independent uniform N on{0,1,2} gives I(X;T)=I(X;Z)=2 bits despite twelve output states.
- Source/version/locator: a471786d4da805e452f49d63966c67bd5dae3675, `courses/infotheory/lectures/02-mutual-information/checks/check-w04.py` (P4 type-count block and P3 bottleneck block); corresponding problems S08 note and lecture S36 note. Inputs and formulas checked against E06/E10 and by running the pinned calculation file.
- Figure/regeneration path: same repository-local check-w04.py; diagrams are inline in `lecture04-mutual-information.html#S36` and the count/probability exhibit in `problems04-typicality.html#S08`. No measured or captured data.
- Limits: finite-n typical-set probability can equal1 or be below1, depending on the source/tolerance. AEP does not require strict inequality below1 at each finite n. The type-count arithmetic is optional illustration at existing depth, not an added method-of-types unit or a new assigned exam part.
- Label: illustrative example / our calculation. Accepted within the existing plan; no change to argument or90/40-minute scope.

## E14 — Wide-window witness added in round2
- Claim/setup: for the six-symbol E10 source, each symbol's self-information is in[1,5] bits. Every length-n sequence information rate is therefore in[1,5]. Since H=31/16, the largest possible absolute deviation is max(15/16,49/16)=49/16. Thus every positive-probability string belongs to the weak set whenever ε≥49/16, at every n≥1.
- Source/version/locator: E10 exact Midterm2024 source/≤ definition; b9348778aba6c8300b540b2765bb26683e106243, `courses/infotheory/lectures/02-mutual-information/problems04-typicality-note.html`, S08 / p8, revised finite-n paragraph. Exact rational endpoint arithmetic independently verified.
- Limits: this is a sufficient tolerance witness for this specified source, not a convergence rate or a universal tolerance for other distributions. It illustrates why finite-n typical mass need not be strictly below1. No figure or new assigned problem.
- Label: our calculation / illustrative example.
