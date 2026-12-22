# W4 clarity — evidence register

All repository sources are pinned to **d7c5d7e4f140d6ff0b1c3eb6ec4f9d94aca39641**. Survey cutoff: the approved course material. This medium job re-exposes existing results and applications; no new literature survey, benchmark or scientific claim is authorized. Parent requests C01–C27 are copied verbatim in requests.md. Historical evidence remains in `log/2026-12-22-infotheory-w04/evidence.md`; the entries below give the current reuse locators and safeguards.

## E01 — Author requirements and verified integration
- Claim: C24–C26 require stepwise pages, fuller deep-learning context and readable semantic emphasis. C27 authorizes as-needed rounds and sequential continuation, not an increase in mathematical depth or teaching time.
- Sources: requests.md C24–C27; parent plan-v6/plan-v7. W1–W3 clarity review-r3 approves `1efcff79c60ffd3e040e2fe41976a3599173d83e`; its child-log-only closeout is d7c5d7e4f140d6ff0b1c3eb6ec4f9d94aca39641. Parent local/origin and GitHub REST PR86 head independently verified at that exact closeout following the 08:01 KST integration pointer. PR open/unmerged; main remains `0f511326363c1080354ebb4b16b13ce89b329de5`.
- Limits: author/workflow evidence, not mathematical evidence. W4 only is released. No merge authorization or actual usage-limit event.
- Label: author requirement / artifact verification.

## E02 — Classical entropy and MI results
- Claim: finite joint/conditional entropy and chain rules; zero conditional entropy iff an almost-sure function; MI symmetry and joint/product KL identity; nonnegativity/independence; CMI and information chain rules.
- Sources: [canonical Entropy.tex](https://github.com/albert-no/slides/blob/d7c5d7e4f140d6ff0b1c3eb6ec4f9d94aca39641/courses/infotheory/notes/section/Entropy.tex#L153-L289), “Joint and Conditional Entropy” and “Mutual Information”; [archived entropy2](https://github.com/albert-no/slides/blob/d7c5d7e4f140d6ff0b1c3eb6ec4f9d94aca39641/courses/infotheory/lectures/backup/01-entropy/entropy2-joint-mi-fano.html), pp4–17,20–32; approved [lecture04](https://github.com/albert-no/slides/blob/d7c5d7e4f140d6ff0b1c3eb6ec4f9d94aca39641/courses/infotheory/lectures/02-mutual-information/lecture04-mutual-information.html), S05–S27 and paired notes.
- Setup: finite alphabets, log base2, 0log0=0, conditional laws only at positive marginal mass. Gibbs precedes MI nonnegativity; do not assume “conditioning helps” to prove the KL identity.
- Limits: average conditional entropy is not one-event entropy; MI is not correlation, causation or classification accuracy. CMI has no general ordering against unconditional MI. No Fano, differential entropy, capacity or three-variable Venn unit.
- Label: published results, classical, with local proofs.

## E03 — Approved prerequisites and corrected source locators
- Claim: cross-entropy equals H+D, Gibbs and finite maximum entropy are recalls, not new proof units here. Weak typicality/AEP are already available.
- Current sources: [lecture01](https://github.com/albert-no/slides/blob/d7c5d7e4f140d6ff0b1c3eb6ec4f9d94aca39641/courses/infotheory/lectures/01-entropy-lossless/lecture01-entropy-loss.html), S16a (div679), S16b1 (691), S16b2 (701), Gibbs S20 (831), proof S21a–S21c (846–889), support/equality S22a–S22b (891–925), maximum entropy S23a/S23b (div928/div941); [lecture02](https://github.com/albert-no/slides/blob/d7c5d7e4f140d6ff0b1c3eb6ec4f9d94aca39641/courses/infotheory/lectures/01-entropy-lossless/lecture02-lossless-limits.html), weak-typicality/AEP section including S23 and S24a/S24b, matching notes and leaf OUTLINE.
- Reuse correction: W4 lecture note baseline lines97/344/377/396 still cite old L01 S16/528–538 and Gibbs628–687. Replace with final stable IDs, final pages and actual source ranges; audit every W4 cross-deck locator, not only these four examples. Do not edit W1 teaching.
- Limits: these prerequisite sources do not already teach conditional entropy/MI. Conditional use must be developed here. Cross-entropy can be infinite when q is zero on positive p support.
- Label: published results / source-locator audit.

## E04 — Correlated table and population log-loss
- Claim/setup: rows A=0,1 and columns B=0,1 have probabilities (1/2,1/4;0,1/4). H(A)=H_b(1/4)=0.8112781245, H(B)=1, H(A,B)=1.5, H(A|B)=0.5, I(A;B)=0.3112781245 bits. B=1 gives entropy1, B=0 gives0. Relabel A=Y,B=T for the classifier example.
- Sources: [approved lecture04](https://github.com/albert-no/slides/blob/d7c5d7e4f140d6ff0b1c3eb6ec4f9d94aca39641/courses/infotheory/lectures/02-mutual-information/lecture04-mutual-information.html), S06–S13/S20–S22; E02/E03; [check-w04.py](https://github.com/albert-no/slides/blob/d7c5d7e4f140d6ff0b1c3eb6ec4f9d94aca39641/courses/infotheory/lectures/02-mutual-information/checks/check-w04.py), E07/E08/P1/P2 blocks. Exact baseline suite rerun during planning: all checks pass.
- Derivation: L(q)=E[-log2 q(Y|T)]=H(Y|T)+E_T D(p(Y|T)||q(Y|T)). The minimum over all conditional pmfs is H(Y|T), attained by the true posterior. No-feature minimum H(Y); reduction I(Y;T). Main values rounded consistently to three decimals; exact expressions in notes.
- Application context: illustrate a supervised classifier as input X → encoder f_theta → feature T → prediction head q_phi(y|t), scored against observed label Y. The diagram explains the roles already used in S03/S21/S34; it is not an empirical architecture result. Training can choose parameters, but the displayed population calculation evaluates a fixed predictor on a specified law. A finite/discretized representation keeps this lecture's finite-alphabet setting.
- Limits: minima over all pmfs, not a claim that a finite-logit neural family attains a posterior with zeros. Not a guarantee for trained loss, empirical loss, 0–1 error, test accuracy or actual file size. Keep infinity/support convention in notes and a concise on-slide qualifier at the identity/optimum.
- Figure source/regeneration: inline diagrams/tables in lecture04; numeric inputs and check path above. No captured/measured chart. Archived p15's purported strict example is defective; retain the corrected table, do not resurrect it.
- Label: our calculation / illustrative classifier workflow.

## E05 — DPI and finite representations
- Claim: finite Markov A→B→C gives I(A;B)−I(A;C)=I(A;B|C)≥0, with equality iff A and B are conditionally independent given C. For C=g(B), equality is equivalent to p(a|b)=p(a|g(b)) on supported b: g(B), not B, is sufficient for A relative to B.
- Sources: [canonical notes](https://github.com/albert-no/slides/blob/d7c5d7e4f140d6ff0b1c3eb6ec4f9d94aca39641/courses/infotheory/notes/section/Entropy.tex#L258-L275); [archived entropy2](https://github.com/albert-no/slides/blob/d7c5d7e4f140d6ff0b1c3eb6ec4f9d94aca39641/courses/infotheory/lectures/backup/01-entropy/entropy2-joint-mi-fano.html), pp33–38 with the p35 sufficiency-direction correction; approved lecture04 S29–S36 and notes.
- Setup: encoder parameters fixed before an independent fresh test draw; encoder sees X, not an extra test Y. Then Y→X→T. For X→T→Z and at most K feature values, I(X;Z)≤I(X;T)≤H(T)≤log2 K. Deterministic encoding has H(T|X)=0; stochastic encoding need not attain H(T). K=16 gives4bits.
- Existing illustration: X uniform on0,…,7, T=floor(X/2), Z=3T+N with independent uniform N on0,1,2 gives I(X;T)=I(X;Z)=2bits despite8→4→12 states. Main retains the existing count/capacity diagram; the concrete noise construction stays in the note.
- Limits: no strict loss at every layer, no generalization or training claim, no vector-width-to-bit-capacity inference for continuous features. Markov arrows express information access, not causal/time claims.
- Figure/regeneration: inline lecture04 diagrams; check-w04.py E06/P3 blocks, rerun and pass.
- Label: published result / our illustrative calculation.

## E06 — Parity and restricted heads
- Claim/setup: U,V independent fair bits, X=(U,V), Y=U XOR V. Conditional-MI example: I(U;V)=0 but I(U;V|Y)=1. Representation T=f(X)=U XOR V and R=U both retain1bit about X; T retains1bit about Y, R retains0. H(X)=2. The encoder computes from input bits, not from a supplied test label.
- Sources: [canonical notes](https://github.com/albert-no/slides/blob/d7c5d7e4f140d6ff0b1c3eb6ec4f9d94aca39641/courses/infotheory/notes/section/Entropy.tex#L278-L289), parity construction; E02/E05; approved lecture04 S27/S37–S40b and paired notes; check-w04.py E05/E09/P3 blocks.
- Restricted-head calculation: raw-input affine score s(u,v)=w1*u+w2*v+b, predict1 iff s>0. Identity s(0,1)+s(1,0)=s(0,0)+s(1,1) prevents perfect XOR classification; best is3/4, attained by u+v>1/2. On T, threshold T>1/2 gives4/4. All four input states equally likely; the unrestricted Bayes rule on X was already perfect.
- Limits: illustrative fixed feature, not evidence training discovers parity; no accuracy-vs-MI equivalence or generalization guarantee. Explain “restricted head” as the chosen affine-threshold family before proving its limit.
- Figure/regeneration: four-point diagrams inline in lecture04; check-w04.py enumerations, rerun and pass.
- Label: illustrative example / our calculation.

## E07 — Historical mode and weak typicality problem
- Source: [Midterm2024](https://github.com/albert-no/slides/blob/d7c5d7e4f140d6ff0b1c3eb6ec4f9d94aca39641/courses/infotheory/overleaf/hwexam/midterm24.tex#L70-L90), P1(2)(b–c), quoted verbatim; approved problems04 S02–S08 with notes. Part(a) entropy is a recall, not reassigned.
- Setup/results: six probabilities (1/2,1/4,1/8,1/16,1/32,1/32), H=31/16. Unique mode A^n for n≥1 has probability2^-n; information rate1; deviation15/16. Not weakly typical at epsilon0.1, typical at epsilon1 for every n. Weak boundary is ≤epsilon.
- Existing instructor illustration: n32 counts(16,8,4,2,1,1) match p. Each arrangement has probability2^-62 and rate31/16; count6,498,159,880,212,000; total type mass about0.001409. This is one type, not the whole typical set or an extra original exam part. AEP concerns total typical-set probability as n grows, not whether the mode enters a fixed small window. Finite-n mass can equal1 or be below1; the note's epsilon≥49/16 witness for this source remains.
- Figure/regeneration: inline source bars and counts table; check-w04.py E10/P4 blocks, rerun and pass. Exact factorial arithmetic and wide-window explanation stay in notes.
- Limits: no method-of-types unit, strong AEP or convergence-rate claim. Preserve two2-minute student work pauses, and question wording/provenance even across splits.
- Label: historical assessment / our calculation.

## E08 — Historical strong-to-weak problem and strict proof
- Source: [Midterm2026](https://github.com/albert-no/slides/blob/d7c5d7e4f140d6ff0b1c3eb6ec4f9d94aca39641/courses/infotheory/overleaf/hwexam/midterm26.tex#L82-L95), P1(5), solution167–178; approved problems04 S09–S17 and notes.
- Setup/adaptation: finite alphabet with at least two symbols, every p(x)>0, n≥1, epsilon>0; IID source. Strong typicality uses every |qhat(x)−p(x)|<epsilon. State “adapted: finite nondegenerate alphabet stated explicitly”; preserve exact quoted question segment and its strict target Δ<(epsilon/p_min)H.
- Proof: w=log2(1/p)>0, rate=Σqhat*w, Δ=|Σ(qhat−p)w|≤Σ|qhat−p|w<epsilonΣw≤epsilon H/p_min. The strict step needs finite positive weights. A singleton support would demand0<0, so the note keeps the exception and the original solution's non-strict-versus-strict distinction.
- Limits: generally loose constant, no converse, and frequency tolerance is not a bits-per-symbol tolerance. Preserve the1.5-minute student work pause and the full proof on main slides.
- Figure/regeneration: count example abcaba and proof exhibits inline in problems04; check-w04.py E11/P4 blocks, rerun and pass.
- Label: historical assessment / checked adaptation and calculation.

## E09 — Design, visual review and timing
- Source: DESIGN_SYSTEM.md §§1,2,5,6,8–10, PLANNER_BRIEF.md, exact target leaf OUTLINE; parent C24–C26; W1 clarity review-r2/r3 F02/F05/F08.
- Acceptance: no type shrinking or prose rhythm compression; one point/exhibit; respect table row costs and direct body capacity rather than using wrappers to evade them; preserve essential qualifiers on main. Every split has a paired instructor note and valid page/source locators. Full exact-commit live and print read on first pass; changed pages/neighbours thereafter, plus narrow notes and semantic density check.
- Baseline timing:45 lecture pages90min,18 problem pages40min. Keep original group minutes, section totals3/24/30/31/2 and0.5/18/19/2.5. Baseline S29 note rounds elapsed time to60 although the sum is60.5; regenerate consistent cumulative elapsed labels, do not change the3-minute group to conceal it.
- Limits: passing lint/geometry is not proof of readability. Counts are targets, not caps; additional useful splits may preserve group minutes, with mapping in the report.
- Label: design/source audit and arithmetic verification.

## E10 — First clarity review, precision decisions and acceptance checks
- Exact pushed artifact: 47da1a83e0419b797d51cfef49ea7b0eafa66d4b (record724f220/content6c87e4a/work-r1). Baseline d7c5d7e4f140d6ff0b1c3eb6ec4f9d94aca39641. All eight reviewer record copies matched before living-header changes. Full main/note read and all107 main pages inspected live and in PDF print; no deck overflow, overlap, KaTeX or footer defect. Two430px note viewports had415px usable width,415px document scroll width and no math/body overflow.
- Exact mechanical checks:78lecture+29problem ordered/unique paired IDs; all63 baseline group budgets preserved,90/40 totals and2+2+1.5minutes student work; four HTML lints, check-w04.py and four scoped OUTLINE lints pass. All26 W4 section/proof boundary entries land correctly, and root W4 pointers agree. Cross-deck L01 CE/Gibbs locators repaired. Full child inventory987=671lecture+316problem,28 paired decks. No new global-repository lint claim.
- DESIGN_SYSTEM.md §1 capacity applies even when geometry fits: review-r1 F01–F05 count6/6/7/6/6 body elements on lectureS22a/S27a/S27b/S37b and problemS03b. Plan-v2 removes redundant narration, preserving tables, numerical values, input-only-map/no-label qualification and recalled-not-reassigned status; target counts/times unchanged.
- Companion corrections F06/F07: lecture-note header incorrectly says45 rather than78slides; S21a2 note calls the inner conditional-label average the first underbrace, though the left label is the outer T average. Refer to the actual over-Y-given-t label. These are artifact mismatches, not changes to the identity in E04.
- F08 clarification of E07: for every n≥1, mode rate1 has gap15/16 from H=31/16. With the weak ≤epsilon boundary, membership is exactly epsilon≥15/16. The unqualified note phrase too probable to be typical is false for epsilon1; plan-v2 replaces it with the threshold qualification.
- F09 clarification of E06: an affine score s(u,v)=w1*u+w2*v+b has a straight-line zero set when(w1,w2)≠(0,0). With zero weights its threshold prediction is constant (including the all-zero-score case); no restriction of the family is necessary for the existing3/4 proof. Qualify the geometric background sentence, retain the family/proof.
- Deviation rulings: S42 retitle accepted; problemS13 ≤ is the correct triangle-inequality relation; one-fixed-encoder and finite/discretized qualifiers accepted (the latter actually S34b, not reported S35b); lectureS03b/S07a and problemS08b note moves accepted because main retains required roles/operation/one-type caveat. No source, depth or time expansion.
- Review-r1 verdict revise; plan-v2 directs F01–F09. Scratch audit-r1 is reviewer evidence only, not a tracked-record deliverable. All other teaching, archive, canonical sources, checks, reference and shared scripts are unchanged. Parent remains d7c5d7e; later folders await the sequential gates. Label: exact-artifact verification / elementary calculation / design and scope decisions.
