# First-folder evidence and checked solution register

Append-only; cutoff2026-12-23. B=`deb8210e5fbee14a0f21f731b3609949d9bde0e1`. Repository URLs resolve to `https://github.com/albert-no/slides/blob/B/<path>` with B replaced by that SHA. Local lecture pointers below are relative to `courses/privacy/lectures/`; problem pointers relative to `courses/privacy/`. Existing lecture depth is a scope boundary, not proof of correctness. Parent evidenceE01–E30 remains the broader source register; the IDs here are local to this folder.

## E01 — Baseline and archival scope
- Claim/source: B `lectures/OUTLINE.md`, `01-dp/OUTLINE.md`, exact tree of all legacy01–06 directories. dp1 has46slides, dp2 has62, dp3 has55; first-folder reuse is dp1pp3–14 selectively, dp2pp3–49, dp3pp3–34.
- Setup/limits: inventory only; parent topic-lookup line numbers can be stale. No authority to use omitted reconstruction/NoisyMax/k-means/diffusion content. All original teaching content preserved in backup; active adaptations carry corrections.
- Label: verified inventory.

## E02 — Aggregate privacy motivation
- Source: B `01-dp/dp1-reconstruction.html`, section01 “Motivating attacks”, pp3–8, and section02 “Formal setup”, pp9–14.
- Claim: accurate aggregate answers can reveal an individual contribution; comparing neighboring worlds motivates a randomized guarantee.
- Setup: use synthetic binary records only, e.g. totals10 and11 for datasets differing by one included bit. Show subtraction as motivation, not the omitted reconstruction theorem or a real-person investigation.
- Does not establish: every aggregate release is unsafe, or DP hides all population facts.
- Label: illustrative example based on existing motivation.

## E03 — Pure DP and trust models
- Sources: B `01-dp/dp2-pure-dp.html` pp14–27, especially lines247–453; Dwork and Roth, The Algorithmic Foundations of Differential Privacy,2014, §2.3 “Formalizing Differential Privacy”, https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf.
- Claim: for all ordered neighboring D,D' and measurable events T, P[M(D)∈T]≤exp(epsilon)P[M(D')∈T]. Swap neighbors for the reverse inequality. Use fixed public n, replace-one record adjacency throughout this folder unless explicitly discussing the alternative.
- Setup: central curator sees raw records; a local randomizer protects its individual input before collection. A released vector of independent local reports is epsilon-DP under one-record replacement, not n epsilon.
- Limits: a posterior/odds reading needs prior and experiment; no “epsilon is leakage probability,” anonymity or absolute secrecy claim. Add/remove adjacency is named only to avoid conflation, not used silently in sensitivities.
- Label: published definition/result.

## E04 — Binary randomized response and estimation
- Source: B `01-dp/dp2-pure-dp.html` pp3–13 and23–27; Dwork–Roth §3.2 “Randomized Response”.
- Checked calculation: truth probability rho=1/2+gamma,0<gamma<1/2; epsilon=ln[(1/2+gamma)/(1/2-gamma)]. Equivalent rho=e^epsilon/(1+e^epsilon). At epsilon=ln3,rho=3/4,gamma=1/4. Neighboring report-vector probability products cancel except the changed record; that factor is at most exp(epsilon); summing over an event completes the proof.
- For a fixed binary dataset with mean mu: E[Y_i|D]=2gamma x_i+1/2-gamma; hatmu=(barY-1/2+gamma)/(2gamma) is unbiased conditional on D. Var(hatmu|D)=(1/4-gamma²)/(4n gamma²)≤1/(16n gamma²), independent report coins. Chebyshev gives P(error>alpha|D)≤1/(16n gamma²alpha²); n≥ceil[1/(16gamma² beta alpha²)] suffices.
- Numeric example: gamma=.25,alpha=.02,beta=.05 gives sufficient n=50,000 under the bound; not a measured deployment requirement or optimal sample complexity. At gamma=0 there is0-DP but the estimator cannot invert; gamma=1/2 releases truth and has no finite epsilon.
- Limits: fixed-dataset mechanism randomness is not population sampling; debiased estimate can leave[0,1]. Clamping loses unbiasedness but cannot increase absolute error to a target in[0,1]; defer its privacy justification until post-processing.
- Label: published result plus our calculation/illustrative example.

## E05 — Sensitivity and Laplace mechanism
- Sources: B `01-dp/dp2-pure-dp.html` pp28–38, lines454–615; Dwork–Roth §3.3 “The Laplace Mechanism”.
- Claim/setup: Delta1=sup_neighbors ||f(D)-f(D')||1. With independent coordinates Lap(Delta1/epsilon), product-density ratio is bounded by exp(||f(D)-f(D')||1/b)≤exp(epsilon); integration gives event inequality. Delta1=0 handled separately by a constant query; epsilon>0 for noise formula.
- Examples under fixed-size replace-one: binary count1; binary mean1/n; category histogram2; mean after public coordinatewise clipping to[-R,R] has sensitivity2R/n. Histogram is one vector release calibrated to its L1 sensitivity, not one epsilon per bin.
- Scalar Lap(b): density exp(-|z|/b)/(2b), Var=2b², P(|Z|>b ln(1/beta))=beta. Mean n=1000,epsilon=1,beta=.05: scale.001,error threshold ln20/1000≈.002996. Histogram n and categories fixed/public in toy example.
- Limits: no approximateDP claim, no empirical accuracy guarantee for a downstream model, no assumption that unbounded raw means have finite sensitivity.
- Label: published result and our calculation.

## E06 — Exponential mechanism
- Sources: B `01-dp/dp2-pure-dp.html` pp39–49, lines616–766; Dwork–Roth §3.4 “The Exponential Mechanism”.
- Setup: fixed finite public output set R of size k≥1; score u(D,r); absolute score sensitivity Delta=max_neighbors,r |u(D,r)-u(D',r)|>0. P(r)∝exp(epsilon u(D,r)/(2Delta)); same output support/measure for every D. Higher score is better. Privacy proof pays exp(epsilon/2) for score and exp(epsilon/2) for normalizer.
- Utility: gap G=u*−u(D,Rhat)≥0. P[G>2Delta(ln k+t)/epsilon]≤exp(-t), t≥0, from denominator≥weight of an optimizer and at most k bad outcomes. Thus P[G>2Delta ln(k/beta)/epsilon]≤beta. Integrating min{1,k exp(-epsilon s/(2Delta))} gives E[G]≤(2Delta/epsilon)(ln k+1).
- Checked toy vote scores[2,1,0],Delta=1,epsilon=2ln2 produce weights[4,2,1], probabilities[4/7,2/7,1/7], expected gap4/7. A k=100,beta=.01,Delta=1,epsilon=.5 bound is4ln10000≈36.84 votes; it is a worst-case threshold, not the observed/expected gap.
- Limits: no arbitrary/data-dependent support; no general theorem that the mechanism returns an optimizer or that the bound is tight. No NoisyMax extension.
- Label: published result plus our calculation/illustrative example.

## E07 — Post-processing, composition and groups
- Sources: B `01-dp/dp3-properties.html` pp3–20, lines77–365; Dwork–Roth §2.3 and §3.5 “Composition Theorems”.
- Claim: a data-independent randomized kernel applied only to a DP output preserves its epsilon; deterministic proof pulls back an event, randomized proof averages over independent seeds. Additional access to raw data is not post-processing.
- Adaptive composition: for every fixed prior transcript, each conditional mechanism must satisfy its claimed epsilon on all neighboring datasets. Factor the joint law (or discrete pmf for the classroom proof), bound each factor, then integrate/sum. Costs add; identical repetition of a cached output costs no extra epsilon, but a fresh noisy answer normally composes.
- Group proof: chain t single-record replacements and multiply inequalities to obtain t epsilon; guarantee concerns that stated group change, not an automatically user-level guarantee.
- Limits: no advanced composition, independence assumption between adaptively chosen queries, or claim that an upper accounting bound is the exact privacy loss.
- Label: published result.

## E08 — Fixed-size amplification with an explicit coupling
- Sources: B `01-dp/dp3-properties.html` pp21–34, especially theoremp25 and proofpp26–32; `exam/hw1.tex` Q2. This entry refines the positional/order assumptions omitted in the old exposition; the checked algebra is a classroom calculation, not a new theorem.
- Setup: D,D' are n-record multisets differing at index1; choose a uniform m-subset without replacement,1≤m<n; process the sampled multiset with an epsilon-DP base mechanism under replace-one adjacency. Equivalently require a permutation-invariant mechanism; do not assume that deleting and re-sorting an ordered vector preserves one-coordinate adjacency. Release only the mechanism output, not sampled identities. q=m/n. Case m=n is baseDP directly.
- For event T let A,A' be included-target conditional event probabilities, B the common excluded-target probability. Then P=qA+(1-q)B and P'=qA'+(1-q)B. BaseDP gives A≤e^epsilon A'. For A≤e^epsilon B: choose K uniform among (m−1)-subsets of the n−1 other indices; then j uniformly from remaining n−m indices. Compare {1}∪K with K∪{j}; these sampled multisets differ by one record. Each target-excluding m-subset J has m preimages, giving probability m/[C(n−1,m−1)(n−m)]=1/C(n−1,m). Thus the latter sample is uniform and averaging gives the bound.
- Blend A≤a e^epsilon A'+(1−a)e^epsilon B with a=q+(1−q)e^(−epsilon). Put c=1+q(e^epsilon−1). Then a e^epsilon=c and q(1−a)e^epsilon+1−q=(1−q)c. Hence P≤cP'; swap neighbors for reverse. epsilon'=ln c. For epsilon=1,q=.1 gives.158565; q=.01 gives.017037; qepsilon is a small-epsilon approximation, not equality at epsilon=1.
- Limits: not Poisson sampling, revealed membership, shuffled-vector ordered adjacency or sampled-Gaussian/RDP accounting. Coupling details must not be assigned as an unprovided exercise in a claimed full proof.
- Label: published course theorem with our checked clarification/calculation.

## E09 — Historical session1: HW2Q1(a–b)
- Source/version: B `exam/hw2.tex`, “Randomized Response, re-revisited”, promptlines31–46 and following solutions (2026 course homework).
- Required result: categorical truth weightg(epsilon)=exp(epsilon), normalizerexp(epsilon)+k−1; max probability ratioexp(epsilon). For one-hot records, a categorical replacement changes exactly two bits when the categories differ. Give each bit binaryRR with truth probabilityexp(epsilon/2)/(1+exp(epsilon/2)); multiply only the two changing factors, obtainingexp(epsilon). All other bits/records cancel. Prove the event inequality by summation; no appeal to an as-yet-unproved composition theorem needed.
- Illustrations: k=3,epsilon=ln3 gives probabilities3/5,1/5,1/5; one-hot epsilon=ln9 gives bit truth3/4 and worst two-bit ratio9. Label these new worked numbers attached to a historical prompt, not quoted exam data.
- Limits: no proof of optimality or utility comparison between encodings. k≥2 for the nontrivial exercise; epsilon≥0.
- Label: historical problem plus checked classroom solution/illustrations.

## E10 — Historical session2: HW1Q5,Q7(a–b)
- Source/version: B `exam/hw1.tex`, Q5 “A different private algorithm”, lines247–254; Q7 “Mean estimation with non-binary data”, lines314–334; following original solutions. Reuse prompts, not uncorrected proofs.
- Q5 correction: for epsilon>0 put b=3/epsilon. Neighbor counts0 and1. Event T=(b,b+1] has probability0 under count0 and min{1,1/(2b)}>0 under count1. Thus no finite pureDP parameter works; swapping the neighbors makes the contradiction explicit. The original explanation repeats the same dataset symbol and loosely uses density; use a measurable positive-probability interval.
- Q7(a) correction: for every t≥0 choose D=(0,...,0),D'=(n(2t+1),0,...,0). Means0 and2t+1; A=[−t,t],B=[t+1,3t+1] are disjoint even at t=0. Claimed uniform.9 accuracy and1-DP imply P_D'(A)≥.9/e>.1 while P_D'(B)≥.9, contradiction. Choosing means exactly2t apart would share an endpoint and fail for t=0; original construction is not retained.
- Q7(b): clip each raw coordinate to[−R,R], publicR>0; release clipped mean+Lap(2R/(n epsilon)). This is epsilonDP for every real-valued input. If all inputs were in bounds, clipping does not change the target; with probability.9 the error≤2R ln10/(n epsilon), so C=2ln10≈4.605. For R=0 release0 with perfect privacy and accuracy on the valid all-zero subset. Guarantees outside the accuracy subset concern privacy only.
- Limits: DP is not impossible for all real-valued data tasks; it is uniform fixed-additive-error mean accuracy on an unbounded domain that is impossible. Original archived homework remains unchanged. Active session says “adapted from HW1Q7: corrected disjoint-interval proof.”
- Label: historical problem plus corrected classroom calculation.

## E11 — Historical session3: Midterm2026Q1(a–c)
- Source/version: B `exam/midterm26.pdf`, “The Statistical Price of Local Privacy”, printedpp1–2; matching course source `overleaf/hw_exam/midterm26.tex` Q1 (relative to courses/privacy/). PDF text checked directly2026-12-23.
- Setup: public n, fixed binary dataset, meanmu; only mechanism randomness, independently randomized local reports. Central estimate mu+Lap(1/(n epsilon)) has variance2/(n²epsilon²). Local rho=e^epsilon/(1+e^epsilon); VarY_i=rho(1−rho)=e^epsilon/(1+e^epsilon)², same for either bit. Debiasing mean gives Varhatmu=e^epsilon/[n(e^epsilon−1)²].
- Exact equality for sample sizes: n_l=epsilon²e^epsilon n_c²/[2(e^epsilon−1)²] (ceil if asking “at least as accurate”). As epsilon→0, n_l≈n_c²/2. At n_c=1000 the leading-order illustrative n_l≈500,000; label small-epsilon approximation, not exact at any fixed epsilon.
- Limits: compare these mechanisms and trust models, not a minimax theorem or all local protocols. Distinguish exact finite-epsilon equation from approximation requested in part(c); no population-sampling variance added and no equality claimed for clipped estimates.
- Label: historical problem plus checked solution/qualification.

## E12 — Presentation and source traceability
- Source: B `PLANNER_BRIEF.md`; `DESIGN_SYSTEM.md` §§1,2,4,5,6,8,9,10; target leaf01-dp/OUTLINE. Parent requestsC12–C14.
- Claim: rigorous main proofs with setup/intuition/step/recap, one exhibit/idea per slide, paired Message→Explanation→Details notes, no font shrinking, readable meaningful emphasis rather than4+lines of undifferentiated black prose.
- Setup: lecture120min/problem60min each; count targets are flexible. All original synthetic diagrams/numbers labelled illustrative; no empirical charts/numbers needed for this first folder.
- Limits: lint is not visual proof; verify renders/notes and every source/claim layer. No copying implementation rules into the plan or editing shared reference/scripts.
- Label: normative design authority, not research evidence.

## E13 — One-hot calibration is sufficient, not unique (round1 clarification of E09)
- Source: baseline `courses/privacy/exam/hw2.tex`, Q1(b), lines41–46; the task asks for an epsilon-DP algorithm, not the unique or least-noisy one.
- Checked classroom calculation: with per-bit parameter epsilon/k, only two changed coordinates contribute, so the record-level bound is 2epsilon/k ≤ epsilon for k≥2. At k=2 this equals epsilon/2 per bit; for k>2 it randomizes more than the epsilon/2 construction. Thus epsilon/k is a valid answer, although conservative when k>2. No optimality theorem is asserted.
- Acceptance: teach epsilon/2 as the selected sufficient calibration; do not call epsilon/k wrong or “not the question's answer.”
- Label: historical prompt plus our calculation.

## E14 — Fresh post-processing coins (round1 clarification of E07)
- Source: Dwork and Roth (2014), §2.3, Proposition2.1, https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf ; E07's data-independent kernel formulation.
- Required implementation of the random-map proof: the post-processor uses only the released output and a fresh seed independent of the data and the mechanism's coins. Independence from the data alone is not the full premise. Independence from the mechanism's coins also ensures that conditioning on the post-processing seed leaves the original mechanism's output law unchanged.
- Acceptance: the main theorem, its motivating diagram and the note must state the same premise as the proof. No new theorem or extra counterexample unit is required.
- Label: published result, explicit classroom assumption.

## E15 — Midterm approximation versus correction (round1 clarification of E11)
- Source: baseline `courses/privacy/overleaf/hw_exam/midterm26.tex`, Q1(c), lines130–143, and `courses/privacy/exam/midterm26.pdf`, printedp2. The original solution explicitly approximates for small epsilon and retains the central factor2 when equating variances.
- The intermediate (1+epsilon)/(n epsilon²) is a leading-order approximation, not a claimed exact formula or a valid higher-order expansion. Being above the exact variance for finite epsilon does not make it an incorrect leading-order approximation. Big-O notation legitimately suppresses constants; the original sample-size equation restores2.
- The actual clarification needed is the distinction between the small-epsilon answer n_l≈n_c²/2 and the exact finite-epsilon factor specified in E11. The new calculation completes the approximate historical answer. It does not repair a missing factor2 in that answer.
- Acceptance: label the active explanation “Leading-order approximation” / “Exact finite-epsilon clarification”; remove the unsupported claim that the original solution lost2. Do not alter archived sources.
- Label: historical-source verification and classroom clarification.
