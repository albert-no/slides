# Plan v1 — W4 clarity: information, prediction and representations

## Summary and release
**Medium job, released under C24–C27.** Preserve the existing rigorous W4 argument and depth, but separate setup, calculation and interpretation into usable steps. Strengthen the deep-learning application context before conditional log-loss and before the restricted-head example. This is not a new syllabus, paper survey or model-architecture unit.

- Job: `2026-12-23-infotheory-w04-clarity`.
- Exact baseline and branch start: **d7c5d7e4f140d6ff0b1c3eb6ec4f9d94aca39641**. W1–W3 clarity is approved, closed and integrated at this SHA; PR86 head is independently verified here.
- Folder: `courses/infotheory/lectures/02-mutual-information/`. Main/note pairs: `lecture04-mutual-information.html`, `lecture04-mutual-information-note.html`, `problems04-typicality.html`, `problems04-typicality-note.html`.
- Audience/mode: master's information theory, **rigorous**. Retain all essential theorem assumptions, proofs, historical-question answers and interpretive limits on main slides; notes expand them.
- Durations remain90 lecture minutes and40 problem minutes, within the scheduled120/60 slots. Proposed targets **78 lecture pages and 29 problem pages**, versus45/18. Counts are not caps; useful further splits are allowed with unchanged group time and reported mapping.
- Theory–application argument: uncertainty remaining after observation → MI as ideal prediction-loss reduction → processing cannot add label information → a feature can nevertheless make a restricted head's task easier.
- Exclusions unchanged: Fano, capacity/channel coding, differential entropy, neural MI estimation, IB/VIB, generalization theorem, additional literature/benchmarks, strong AEP and method-of-types unit. Do not edit the archive or later folders.

## Request coverage and baseline anchors
All original comments C01–C27 remain in requests.md. C24/C26 apply to every page, including those retained as one page.

| Request | Baseline page / title or scope | Stable IDs / action | Package |
|---|---|---|---|
| C24: friendlier steps | L4 pp5–14,17–19,21–28,30–42; P4 pp2–3,5–16 | Separate definitions, theorem/proof stages, table reading, arithmetic and interpretation per specifications below | P1–P4 |
| C25: application background | L4 p3 “What Should a Feature Preserve?”, pp21–23 classifier loss, p35 fixed encoder, pp38–42 parity/head | S03a/b; S21a1/a2; S34a/b; S37a/b; S40a1–a3/S40b1–b2 | P1–P3 |
| C26: readable plain text | Full63-page baseline; especially S14/S29/S33/S37/S41 and problem S09–S16 | Meaningful grouping/emphasis plus logical splits; no indiscriminate bolding, shrinking or wrapper loopholes | All |
| C15/C17/C18 | Problem topics can revisit prior weeks;90/40 targets | Preserve M24(b–c), adapted M26(5), all solutions and5.5minutes student work | All, especially P4 |
| C19–C23/C27 | Sequential folders, reviews, commits/limit reporting, as-needed rounds | Child review/closeout, exact parent integration, then next complete folder plan; update after each commit | Integration |
| Parent E45 source repairs | L4 note baseline97/344/377/396 | Retarget all L01 CE/Gibbs references to final W1 IDs/pages/lines; audit all cross-deck locators | Integration |

## What “more background” means here
1. Before formal entropy: show what a supervised label-prediction task is, what an encoder produces, and what a prediction head does (S03a/b).
2. Before the loss identity: show a probability prediction and its observed-label score, then two levels of population averaging (S21a1/a2).
3. Before applying DPI: distinguish training a parameterized map from evaluating a frozen map on an independent fresh pair (S34a/b). Retain the finite/discretized mathematical setup; vector width is not a bit bound.
4. Before XOR separation: introduce the chosen affine-threshold family and what its restriction means (S40a1), then proof, attainment and feature-side contrast. The toy is not an experiment and does not assert training success.
These are explanations of existing roles, not additional claims. They use the existing S03/S21a/S34/S40 group minutes; no proof or work-pause time is taken away.

## Shared rules for every per-slide specification
- **Must:** the point and qualified content in each row. The title is **prefer** wording; slides may improve it under DS. Layout is **slides decides**: normally the named table/diagram/equation/proof exhibit, not prescribed markup. `[judgment]` applies to wording, semantic emphasis, diagram framing and step boundaries; slides handles those with context, not a context-free rewrite worker.
- Each content row has one point and one exhibit as stated. If the title is not itself the takeaway, add a concise point line **within** the available budget, not a redundant paragraph. Read the title sequence as a ghost deck.
- Four or more undifferentiated plain-black prose lines require a semantic review: split into real reasoning steps or establish a meaningful hierarchy. This is not a rule to color every line. Keep qualifiers readable and on main where the claim needs them.
- No type shrinking or prose vertical-rhythm compression. Table rows count toward capacity, including headers. A table plus equation plus highlight is not acceptable merely because geometry passes. No extra wrappers to hide body-element overages. At most one three-row aligned block plus one short one-line block.
- **Notes, all rows:** one matching article, same ID/order, with message → explanation → details/sources; explain each newly isolated step. Preserve source/proof details moved from the old group. Remove obsolete old-page narration. No tech file needed. Detailed support/zero-mass/extended-loss caveats and optional computations remain in notes, but the necessary statement assumptions stay on main.
- **Acceptance, all rows:** a new listener can identify the stated point and follow this step without an unexplained substitution; exhibit agrees with words, source and numerical values; note agrees with slide; no content lost between split siblings; clean live/print/narrow-note rendering. Proofs remain rigorous, not proof headlines plus note-only derivations.
- IDs are inherited, not renumbered. The rows give proposed split IDs; replace the parent ID by its ordered children in main/note together. No ID-only pass is needed. If further splits are necessary, extend suffixes and report exact old→new page mapping.
- Times below are the parts of the existing baseline group budget. All63 original group totals have been checked. Further splits redistribute **within** their group; changes across groups need a plan decision. Problem work pauses are protected, not merely included nominally in a rapid narration budget.

## P1 — Opening and remaining uncertainty
File scope: lecture main/note S03–S14. Integration owns S01/S02/S04 divider and final shared ordering. Sources E02–E04; note expansions preserve the full original group content.
| Baseline ID | Proposed ID | Min | Proposed title | Required point, exhibit and row-specific acceptance | Evidence |
|---|---|---:|---|---|---|
| S01 | S01 | 0.5 | Mutual Information and Representations | Retain course title and framing; no new teaching content. | E01 |
| S02 | S02 | 0.5 | Contents | Retain the three section names and their order; no second overview. | E01 |
| S03 | S03a | 0.75 | Predicting a Label | Introduce supervised prediction: input X, target label Y, probabilities over possible labels. Exhibit: one input–label example with distinct input and target roles. Point: prediction asks which label fits the input. | E04 |
| S03 | S03b | 1.25 | Features Feed a Prediction Head | Exhibit: X → encoder f_theta → feature T → head q_phi(y\|t). In a neural classifier, explain encoder as feature-producing map and head as label-probability predictor; training uses input–label examples. Point: preserve label-relevant information, not every input detail. Mark this as an illustrative finite/discretized workflow, not a network experiment. | E04/E05 |
| S04 | S04 | 0.5 | Remaining Uncertainty | Retain section divider and Contents match. | E01 |
| S05 | S05a | 1 | Recall: Entropy | One entropy expectation exhibit with finite pmf, bits and zero-mass convention. Point: entropy averages source surprise. No re-proof. | E02/E03 |
| S05 | S05b | 1 | Recall: Gibbs' Inequality | One KL/nonnegativity exhibit, equality iff pmfs agree and support convention. Point: mismatch costs nonnegative extra log-loss. No Gibbs re-proof. | E03 |
| S06 | S06a | 1 | A Pair Is One Outcome | Read the existing joint table as four possible pairs; establish rows, columns and total mass before calculating. Table is the sole exhibit, not table plus a full derivation. | E02/E04 |
| S06 | S06b | 1 | Joint Entropy Is 1.5 Bits | Compute joint entropy from the three positive cells; carry their probabilities visibly in the equation, not a second table. Point: the pair is a single finite random object. | E02/E04 |
| S07 | S07a | 1.5 | Read the Marginals | Exhibit: the same table with column sums; both B values have probability1/2. Point: sum out the unobserved variable. | E02/E04 |
| S07 | S07b | 1.5 | Normalize Within Each Column | Exhibit: conditional branches for B=0 and B=1; divide each supported column by its marginal. Point: the first branch is certain, the second fair. Keep positive-mass condition visible. | E02/E04 |
| S08 | S08a | 1 | Entropy Within One Branch | Define H(A given B=b) for one supported b; exhibit the certain/fair branch entropies0/1. Point: this quantity concerns one event. | E02/E04 |
| S08 | S08b | 1.5 | Average Over the Branches | Define H(A given B) as the p(b)-weighted average. Exhibit: branches flowing to their weighted mean; do not confuse it with one conditional event. | E02/E04 |
| S09 | S09 | 2 | Entropy Chain Rule | Keep the finite-variable theorem H(A,B)=H(B)+H(A given B), with reveal-order intuition. Reverse order is the same theorem, not a separate claim about independence. | E02 |
| S10 | S10a | 1 | Proof: Factor the Joint Law | On positive joint cells, factor p(a,b)=p(b)p(a given b), then split the negative logarithm. One two-line algebra exhibit; no expectation expansion yet. | E02 |
| S10 | S10b | 2 | Proof (continued): Take Expectations | Recall the factored log in one short line; average under p_AB and identify marginal/conditional terms. At most three aligned rows plus one short result. Point: averaging the split gives the chain rule. | E02 |
| S11 | S11a | 1 | Peel Off One Coordinate | Show H(A^n)=H(A^(n−1))+H(A_n given A^(n−1)); a prefix diagram identifies the past. Point: use the two-variable rule with a prefix as one variable. | E02 |
| S11 | S11b | 1 | Iterate the Chain Rule | Unroll to Σ_i H(A_i given A^(i−1)). Define the empty prefix; no independence assumption. Exhibit: the recursion becoming a labelled sum. | E02 |
| S12 | S12a | 1 | The Branch Entropies Are 0 and 1 | Revisit the two conditional laws and compute their entropies; no joint-table-plus-average pileup. Point: each branch has its own uncertainty. | E04 |
| S12 | S12b | 1 | Average Uncertainty Is 0.5 Bits | One weighted-average equation, (1/2)0+(1/2)1=1/2. Use the existing joint entropy1.5 and H(B)=1 only as a concise consistency check, not a second derivation. | E04 |
| S13 | S13 | 2 | One Event Can Raise Entropy | Retain the three bars1,0.811,0.5 with explicit event/prior/average labels. Point: the average decreases although B=1 raises uncertainty. Remove redundant narration, retain the distinction. | E04 |
| S14 | S14a | 1 | Zero Uncertainty Means a Function | State the finite-variable iff theorem H(A given B)=0 ⇔ A=g(B) almost surely. Exhibit: supported B branches each choosing one A; theorem before proof. | E02 |
| S14 | S14b | 1 | Proof: Zero Average Forces Certainty | A nonnegative weighted average is zero only when each positive-mass branch entropy is zero; finite zero-entropy law is a point mass. Define g there. One forward implication, not the converse too. | E02 |
| S14 | S14c | 1 | Proof (continued): A Function Is Certain | If A=g(B) almost surely, each supported conditional law is a point mass, hence entropy0 and average0. Undefined zero-mass branches can be assigned arbitrarily in the note. | E02 |

## P2 — Shared information and population prediction
File scope: lecture main/note S16–S27. Integration owns S15 divider. Reuse P1's joint law exactly. Application context is illustrative, and no trained-model guarantee is introduced.
| Baseline ID | Proposed ID | Min | Proposed title | Required point, exhibit and row-specific acceptance | Evidence |
|---|---|---:|---|---|---|
| S15 | S15 | 0.5 | Shared Information | Retain section divider. | E01 |
| S16 | S16 | 2 | Information as Uncertainty Reduction | Define I(A;B)=H(A)−H(A given B), with before/after uncertainty exhibit. Do not assume nonnegativity before the KL proof. | E02 |
| S17 | S17a | 1 | Use Both Chain-Rule Orders | Write H(A,B)=H(A)+H(B given A)=H(B)+H(A given B). Exhibit: the same pair revealed in two orders. Point: both routes encode the same joint uncertainty. | E02 |
| S17 | S17b | 1 | Mutual Information Is Symmetric | Derive I(A;B)=H(A)+H(B)−H(A,B)=I(B;A). One short algebra exhibit; no new independence assumption. | E02 |
| S18 | S18a | 1 | Proof: Form the Log Ratio | Write the entropy difference under the joint expectation and combine logs to log[p(a given b)/p(a)]. Keep support/positive-cell reasoning visible; do not jump directly to KL. | E02 |
| S18 | S18b | 2 | Proof (continued): Compare Joint and Product | Substitute p(a given b)=p(a,b)/p(b), identify D(p_AB \|\| p_A p_B). Point: the product law is the independence reference, not an assumed joint law. At most three aligned rows. | E02 |
| S19 | S19a | 1 | Mutual Information Is Nonnegative | Apply recalled Gibbs to joint and product laws. Point: this proves I≥0 without first assuming conditioning reduces entropy. | E02/E03 |
| S19 | S19b | 1 | Zero Means Independence | Gibbs equality gives p_AB=p_Ap_B iff independence. Exhibit: the equality chain; distinguish independence from merely zero correlation without adding a new example. | E02 |
| S20 | S20 | 2 | Conditioning Helps on Average | Derive H(A given B)≤H(A) from MI≥0; equality iff independence. One compact contrast with event entropy, not two repeats of the whole numeric example. | E02/E04 |
| S21a | S21a1 | 1 | A Head Predicts Label Probabilities | Return to the encoder/head workflow. For observed feature t, q(y given t) distributes probability over labels; scoring observed Y costs −log2 q(Y given t). Point: this is log-loss, not a hard-label accuracy score. | E04 |
| S21a | S21a2 | 1 | Average Conditional Cross-Entropy | First average loss under p(Y given t), then average over T. Exhibit the two nested averages and identify L(q)=Σ_t p(t)CE(p(. given t),q(. given t)); fixed population law, not training sample average. | E03/E04 |
| S21b | S21b1 | 1 | Proof: Split Each Conditional Loss | Recall CE=H+D, apply at each positive-mass t and average. Exhibit L(q)=H(Y given T)+E_T D; finite-loss support or extended-infinity convention stated concisely. | E03/E04 |
| S21b | S21b2 | 1 | Best Population Loss Is Conditional Entropy | Use Gibbs; equality at the true conditional pmf. State minimum over all conditional pmfs, not a guaranteed trained-network optimum. Note retains finite-logit nonattainment caveat. | E04 |
| S22 | S22a | 1 | Before and After This Feature | Relabel the running joint law as Y,T; exhibit optimum no-feature0.811 versus feature0.500 bits/example. Do not stack the joint table and a three-line derivation on one page. | E04 |
| S22 | S22b | 1 | The Feature Saves 0.311 Bits | Subtract the two optimum population losses and identify I(Y;T). Point: label information equals ideal log-loss reduction; not a claim about trained accuracy. | E04 |
| S23 | S23 | 2 | Information Beyond a Condition | Define I(A;B given C)=H(A given C)−H(A given B,C), using a conditioned before/after exhibit. C is averaged over, not one selected c. | E02 |
| S24 | S24a | 1.5 | Conditional MI Is an Average KL | Apply the joint/product identity within each positive-mass C=c and average. One derivation ending at E_C D≥0; no generic claim that C lowers MI. | E02 |
| S24 | S24b | 1 | Zero Means Conditional Independence | Every positive-mass conditional KL is zero iff A and B are conditionally independent at that c. Exhibit the equality criterion; preserve all supported-c quantification. | E02 |
| S25 | S25a | 1.5 | Proof: Insert an Intermediate Entropy | Start I(A;B,C), add and subtract H(A given B); visually group the two differences. Point: separate B's information from C's increment. | E02 |
| S25 | S25b | 1.5 | Information Arrives in Two Stages | Identify I(A;B)+I(A;C given B). One chain-rule exhibit with conditioned second increment; explain why unconditional I(A;C) is not the term. | E02 |
| S26 | S26a | 1 | Expand Both Entropy Chains | Expand H(A^n) and H(A^n given B) along the same prefixes, aligning corresponding terms. Point: compare like conditional uncertainties. | E02 |
| S26 | S26b | 1 | Pair the Conditional Increments | Subtract those chains and identify Σ_i I(A_i;B given A^(i−1)). Keep empty-prefix convention and no-independence qualification; no extra theorem. | E02 |
| S27 | S27a | 1 | Two Fair Bits and Parity | Introduce U,V independent fair bits and Y=U XOR V with all four equally likely outcomes. Use the existing table alone as the reading task, with labels inside it. | E06 |
| S27 | S27b | 1 | The Bits Start Independent | Show I(U;V)=0, using the factorized four-point law. Point: V alone says nothing about U (and conversely). No conditional result yet. | E06 |
| S27 | S27c | 1 | Parity Makes the Bits Dependent | For fixed parity, one bit determines the other: H(V given Y)=1, H(V given U,Y)=0, so conditional MI1. Point: conditioning can raise MI from0 to1. | E06 |

## P3 — Data processing and useful representations
File scope: lecture main/note S29–S41. Integration owns S28/S42/S43. Depend on the CMI identity/chain rule in P2 and the finite-entropy recall in P1. Reuse the same fair-bit parity law, with variable roles explicit.
| Baseline ID | Proposed ID | Min | Proposed title | Required point, exhibit and row-specific acceptance | Evidence |
|---|---|---:|---|---|---|
| S28 | S28 | 0.5 | Data Processing | Retain section divider. | E01 |
| S29 | S29a | 1.5 | Processing Has No Extra Access | Introduce A→B→C as C generated using B, without an extra route to A. Exhibit the access diagram; arrows alone are not causal/time assertions. | E05 |
| S29 | S29b | 1.5 | Markov Means Conditional Independence | Give the finite factorization and equivalent A independent of C given B; deterministic C=g(B) is a special case. Point: the factorization makes “no extra access” precise. | E05 |
| S30 | S30 | 1.5 | Processing Cannot Add Evidence | Retain the intuition figure: target A, observation B, processed C; independent processing noise adds no target access. Equality remains possible. No empirical neural claim. | E05 |
| S31 | S31 | 2 | Data Processing Inequality | Qualified finite Markov theorem I(A;C)≤I(A;B), aligned with the access diagram. Point: a processed observation has no more information about the target. | E05 |
| S32 | S32a | 1 | Proof: Expand Through B | Expand I(A;B,C)=I(A;B)+I(A;C given B); Markov makes the latter0. One expansion and the exact reason. | E02/E05 |
| S32 | S32b | 1 | Proof (continued): Expand Through C | Recall the joint-information quantity; expand I(A;B,C)=I(A;C)+I(A;B given C). Keep conditional term nonnegative, not zero. | E02/E05 |
| S32 | S32c | 1 | Proof (continued): Compare the Expansions | Equate the two expressions, isolate I(A;B)−I(A;C)=I(A;B given C)≥0. Point: the lost information is the residual conditional information. | E05 |
| S33 | S33a | 1 | When Is There No Loss? | Use the exact gap and CMI equality: equality iff A independent of B given C, under A→B→C. One equality criterion, not the deterministic posterior case too. | E05 |
| S33 | S33b | 2 | A Sufficient Feature Preserves the Posterior | For C=g(B), derive the supported-b posterior criterion p(a given b)=p(a given g(b)). State correctly: g(B) sufficient for A relative to B. Keep the short criterion derivation on main; full zero-mass handling in notes. | E05 |
| S34 | S34a | 1 | Freeze the Encoder Before Evaluation | Exhibit training chooses parameters → freeze theta → independent fresh (X,Y) → T=f_theta(X). Point: this calculation concerns a fixed encoder, not its training-data dependence. | E04/E05 |
| S34 | S34b | 1 | Features Cannot Add Label Information | Instantiate Y→X→T and I(Y;T)≤I(Y;X); encoder receives X, not an additional test label. Keep finite/discretized setup. This is not a training/generalization theorem. | E05 |
| S35 | S35a | 1 | A Finite Code Has a Bit Ceiling | Prove I(X;T)≤H(T)≤log2 K for at most K feature values; deterministic T makes the first inequality equality. One chain with reasons. | E03/E05 |
| S35 | S35b | 1 | Sixteen Values Carry at Most Four Bits | Translate K=16 into4bits; distinguish finite cardinality from vector dimension. Stochastic encoding need not attain the ceiling; no extra proof/example required on main. | E05 |
| S36 | S36 | 2 | More Output States Do Not Restore Bits | Retain the8→4→12 diagram and I(X;Z)≤I(X;T)≤2. Explain output expansion uses only T and independent noise. Concrete construction remains in the note; number of states is not mutual information. | E05 |
| S37 | S37a | 1 | The Label Is Parity | Read the four equally weighted (U,V) points and their XOR labels. Point: this finite supervised task is illustrative, not a trained-model result. | E06 |
| S37 | S37b | 1.5 | Compute a Feature From the Input | Show the fixed map T=U XOR V from X=(U,V). It equals Y on this task without receiving a test label. Point: a feature can discard detail irrelevant to this label. | E06 |
| S38 | S38a | 1 | The Feature Keeps One Input Bit | Derive H(X)=2, H(T)=1 and I(X;T)=H(T)=1 for deterministic T. One input-compression exhibit. | E06 |
| S38 | S38b | 1.5 | The Label Bit Is Fully Preserved | Derive I(Y;T)=1=I(Y;X), with H(Y given T)=0. Point: input compression and label preservation can coexist without violating DPI. | E06 |
| S39 | S39a | 1 | Two One-Bit Representations | Compare T=U XOR V and R=U as balanced deterministic input functions; both I(X;feature)=1. Exhibit their equal input-bit count, not yet all label quantities. | E06 |
| S39 | S39b | 1 | Equal Size Does Not Mean Equal Usefulness | Compare label MI1 for T versus0 for R; show the distinguishing label uncertainty. Point: which bit matters, not just how many. | E06 |
| S40a | S40a1 | 0.5 | Restrict the Prediction Head | Introduce an affine-threshold head s(u,v)=w1u+w2v+b, predict1 iff s>0. Explain that this chosen family limits what a simple head can express; fixed four-point task, not all predictors. | E06 |
| S40a | S40a2 | 0.75 | Proof: Affine Scores Cannot Separate XOR | Use s01+s10=s00+s11. Both positive-label scores>0 force at least one negative-label score>0; hence ≤3/4. One diagram or algebra exhibit with the sign argument, not a second attainment proof. | E06 |
| S40a | S40a3 | 0.75 | Three of Four Is Achievable | Show threshold u+v>1/2 on the labelled square; identify the sole error. Point: the upper bound3/4 is attained. | E06 |
| S40b | S40b1 | 0.75 | The Same Head Type Solves the Feature | On scalar T, threshold T>1/2 classifies4/4. Exhibit the two feature values and decision threshold. Point: a nonlinear feature simplifies the restricted head's task. | E06 |
| S40b | S40b2 | 0.75 | Easier Prediction Does Not Add Information | Contrast restricted-head improvement with unchanged label MI. Unrestricted Bayes prediction from X was already perfect; do not imply that feature extraction improves the Bayes optimum. | E05/E06 |
| S41 | S41 | 1.5 | What DPI Does Not Promise | One meaningful contrast: information-access ceiling versus no assurance of training success/generalization/accuracy. Replace undifferentiated prose with keyed hierarchy; do not turn every sentence into emphasized text. | E05/E06 |
| S42 | S42 | 1.5 | Keep the Information the Task Needs | Retain one global recap through I(Y;T)=H(Y)−H(Y given T)≤I(Y;X), with a concise finite-code reminder if it fits. No second summary table or added theorem. | E02/E04/E05 |
| S43 | S43 | 0.5 | Questions | Retain closer. | E01 |

## P4 — Historical problem session
File scope: problems04 main/note, S01–S18. Independent of lecture editing. Depends on the approved W2 weak-typicality/AEP prerequisites, not on newly added W4 content. Exact wording can span slides, but every quoted segment remains verbatim and attributed; the added assumptions remain visibly an adaptation.
| Baseline ID | Proposed ID | Min | Proposed title | Required point, exhibit and row-specific acceptance | Evidence |
|---|---|---:|---|---|---|
| S01 | S01 | 0.5 | Typicality: Mass, Not the Mode | Retain title and historical-problem framing. | E01/E07 |
| S02 | S02a | 1 | Recall: Information Per Symbol | Define −(1/n)log p(x^n), with IID product interpretation. Point: weak typicality measures a sequence's average surprise, not its single highest probability. | E03/E07 |
| S02 | S02b | 1.5 | Recall: The Weak Typical Window | State the ≤epsilon window around H and AEP's aggregate-mass limit for fixed epsilon>0. One window diagram; distinguish total set mass from a mode. | E03/E07 |
| S03 | S03a | 1.25 | Read the Six-Symbol Source | Preserve the historical source stem verbatim and existing probability exhibit. Labels A–F with their six exact probabilities; one reading task, not entropy calculation too. | E07 |
| S03 | S03b | 1.25 | Recall: Entropy Is 31/16 | Use source surprisal values1,2,3,4,5,5 weighted by their probabilities to recall H=31/16. This is given/recall from part(a), not another assigned subpart. | E07 |
| S04 | S04 | 3 | Problem: Find the Most Likely Sequence | Preserve Midterm2024 P1(2)(b) exact wording, source law and n≥1 context. Keep about2minutes student work inside this3-minute group; product hint must not reveal the completed answer. | E07 |
| S05 | S05a | 1.5 | Proof: Every Factor Is at Most One Half | IID product ≤(1/2)^n, equality only when every symbol is A. Point: independent maximization gives the unique mode; preserve uniqueness reasoning. | E07 |
| S05 | S05b | 1 | The Mode Can Still Be Unlikely | State A^n and probability2^-n; n32 gives about2.33×10^-10. Exhibit that even the largest single-string probability can be tiny. | E07 |
| S06 | S06a | 0.5 | Recall the Exam's Typical Set | Carry the exact quoted definition segment from P1(2)(c), retaining ≤epsilon. Cite it as the first part of the same question; no solution yet. | E07 |
| S06 | S06b | 2.5 | Problem: Is the Mode Typical? | Carry the exact quoted question segment asking epsilon0.1 and1; recall H and mode probability compactly. Keep about2minutes work inside this2.5-minute page. The quote across S06a/b must remain exact and attributed. | E07 |
| S07 | S07a | 1 | The Deviation Is Always 15/16 | Compute mode information rate1 and absolute gap15/16. One two-line calculation, independent of n. | E07 |
| S07 | S07b | 1 | Small Window: No; Large Window: Yes | Use the tolerance decision table alone, plus at most one short qualifier: same answers for every n≥1. No equation/table/highlight pileup. | E07 |
| S08 | S08a | 1 | Matching Counts Give the Entropy Rate | Instructor illustration n32 counts16,8,4,2,1,1. Read the counts exhibit and identify rate31/16, hence within any positive window. Do not call it an original exam subpart. | E07 |
| S08 | S08b | 1.5 | Many Strings Contribute to a Type | Contrast per-string2^-62 with about6.5×10^15 arrangements and total mass0.001409. One aggregate-mass exhibit; explicitly one type, not all typical strings. Full factorial arithmetic and finite-n wide-window caveat in notes. | E07 |
| S09 | S09a | 1.5 | Count Symbols, Then Divide by Length | Introduce qhat=N/n through abcaba, with qhat(a)=3/6. Point: empirical frequencies summarize symbol counts. | E08 |
| S09 | S09b | 1.5 | Strong Typicality Controls Every Frequency | State the strict per-symbol window, finite at-least-two-symbol positive-p IID setup and frequency-tolerance units. Exhibit the frequency comparisons; no bits-per-symbol tolerance identification. | E08 |
| S10 | S10a | 0.5 | State the Finite Nondegenerate Setup | Make the adaptation explicit and define p_min>0, n≥1, epsilon>0. The alphabet has≥2 symbols, all probabilities positive. Point: these conditions make the requested strict result valid. | E08 |
| S10 | S10b | 2 | Problem: Convert Frequencies to Information | Preserve exact quoted target and p_min definition from Midterm2026 P1(5), with the adaptation label and concise assumptions. Keep about1.5minutes student work within this2-minute page; no proof reveal. | E08 |
| S11 | S11 | 2 | Proof Route: Weight the Deviations | Keep a short target equation and four step labels: group, subtract/triangle, strong bound, minimum mass. Define w compactly with the target. Do not duplicate the full derivation in the outline. | E08 |
| S12 | S12a | 1 | Proof: Group Identical Symbols | Show IID probability as product over counts, using abcaba as the concrete reading aid. One product exhibit; positive-p support retained. | E08 |
| S12 | S12b | 1.5 | Proof (continued): Convert Counts to Surprise | Take −log/n to obtain Σqhat(x)w(x), with w=log2(1/p) finite. Point: information rate is a frequency-weighted surprise. | E08 |
| S13 | S13 | 2.5 | Proof (continued): Subtract the Mean | Subtract H=Σp*w, then apply the triangle inequality with nonnegative w. Keep the two lines and a concise reason, remove redundant paraphrase. All proof remains on main. | E08 |
| S14 | S14a | 1 | Proof (continued): The Weights Are Positive | From≥2 symbols and all p>0 infer every p<1, hence w>0. Point: this is the condition needed for a strict weighted inequality. | E08 |
| S14 | S14b | 1.5 | Proof (continued): Sum the Strict Bounds | Apply \|qhat−p\|<epsilon to each positive weight and sum finitely many strict inequalities. Point: the strict sign survives this finite sum. | E08 |
| S15 | S15a | 1 | Proof (continued): Insert Minimum Mass | From p≥p_min>0 derive Σw≤Σ(p/p_min)w=H/p_min. One bound with its reason; constant generally loose. | E08 |
| S15 | S15b | 1 | Proof (continued): Finish the Bound | Combine the preceding strict bound with the minimum-mass inequality to obtain Δ<epsilon H/p_min. No extra assumption or converse. | E08 |
| S16 | S16 | 2 | Proof Recap: Frequencies Control Information | Retain the unified three-row inequality chain with short step labels and necessary assumptions. This is the local four-step proof recap, not a duplicate bulleted outline. | E08 |
| S17 | S17 | 2 | The Two Tolerances Differ | One synthesis exhibit: strong frequency window epsilon implies weak information window delta=epsilon H/p_min in this setup. State one direction only; move the redundant mode box to the note because it is a separate reading task. | E07/E08 |
| S18 | S18 | 0.5 | Questions | Retain closer. | E01 |

## Time budget and pacing protection
| Deck / section | Baseline groups | Minutes | Protection |
|---|---|---:|---|
| Lecture opening | S01–S03 | 3 | Expanded supervised encoder/head context uses S03's2minutes |
| Remaining Uncertainty | S04–S14 | 24 | Definitions, full chain proof and zero-entropy iff proof retained |
| Shared Information | S15–S27 | 30 | MI/KL/CMI proofs and population log-loss interpretation retained |
| Data Processing | S28–S41 | 31 | DPI/equality proof and restricted-head proof retained |
| Recap/closer | S42–S43 | 2 | One global summary |
| Problem title | S01 | 0.5 | Unchanged |
| Mode/weak typicality | S02–S08 | 18 | About2minutes each of work in S04 and S06b |
| Strong→weak | S09–S16 | 19 | About1.5minutes work in S10b; complete strict proof |
| Synthesis/closer | S17–S18 | 2.5 | One global synthesis |

Regenerate elapsed labels from exact sums. In particular lecture S29's baseline rounded elapsed60 becomes60.5 after its group; S30 ends62. No group time changes. Notes must distinguish student-work time from narration. Proposed fractional times are pacing guides, not a promise to narrate every note paragraph aloud.

## Integration ownership and authorized shared surfaces
1. **Initial record:** create the child branch at exact baseline. Copy this plan and child job/requests/evidence unchanged into its tracked record. In the same authorized record refresh current parent job/requests/evidence and the W1–W3 clarity child job.md; parent plan-v7 is already recorded and must not be rewritten. Announce each commit, with local/pushed status. No new commit solely to re-integrate the already integrated W1 closeout.
2. **Scope:** teaching edits limited to the four W4 HTML files. The existing W4 numerical check may be adapted only for necessary ID/content assertions; preserve its mathematical tests. No shared reference engine/global scripts/assets, archive, exams or later-folder teaching changes. No new dependency or paper figure is needed. Any broader issue returns as a plan issue.
3. **Shared slides:** integrator finalizes lecture S01/S02/S04/S15/S28/S42/S43 and the final main/note sequence after packages. Divider names match Contents. No duplicated global recap. Packages may be built concurrently within this folder, but no next-folder work.
4. **Source/number locators:** recheck all W4 main/note page references after splitting, including question/proof callbacks. Replace stale L01 CE/Gibbs source locators per E03 using the exact approved W1 source, not guessed offsets. Later W9–W10 L02 locators remain deferred to that folder's plan.
5. **Outlines:** update W4 leaf counts, section ranges, proof pointers, coverage and current clarity status. Update lectures and course-root OUTLINE only for W4 pointer/count/status and cumulative inventory changes. Recompute starts at slide divs and section ends at final slide closing divs, including main/note source references. Check exact pointed content, not only in-range lint.
6. **Authorized prior-folder status-only refresh:** W1 leaf and corresponding lectures-series status labels may now say clarity approved at1efcff7, closeout/integratedd7c5d7e. No W1 teaching, counts, section/proof ranges or unrelated outline edits. Historical original approval remains traceable. Do not mark W4 clarity approved before review.
7. **Preservation:** compare all other topic teaching, backup01–08, reference and global scripts to baseline; byte-identical. Current parent baseline inventory is943pages (638 lecture,305 problem) across28main/note pairs. Replace only W4's45/18 contribution with actual new counts, not the target if implementation splits further. Inventory is documentation, not a slide cap.
8. **Checks:** run check-w04.py; lint all four W4 HTMLs and scoped outline-lint. Verify IDs unique/matching/order, all63 group budgets, section sums and90/40 totals, explicit work pauses, source wording, exact computations and quoted boundaries. Fix genuine structural failures rather than dismissing them as density warnings.
9. **Visual gate:** inspect every new main page in live navigation after animations and print output; read every paired note, including narrow viewport and content-width math overflow. Check table/direct-child capacity separately from geometry. Confirm footers/citations, math signs, line wraps, emphasis and single-exhibit focus. Do not report a full visual read unless actually performed. On later rounds recheck changed slides and neighbours.
10. **Handoff:** submit exact pushed work-r1.md with package disposition, oldpage/oldID→newID/newpage map, actual counts/times, all checks and rendered pages, and any plan issue/unsourced claim. Report deviations explicitly. After first full review, only blocking findings cause revisions; C27 permits rounds as needed. After approval, child-log-only closeout, reviewer verification and separate exact parent fast-forward order. W5–W8 clarity remains held until this sequence and its complete plan.
11. **Limits and PR:** notify immediately on an actual Codex/Claude limit; pause and schedule recovery after5hours under C22. No limit event has occurred. PR86 remains the only PR; no merge without Albert's direct order, no main/force push or branch deletion.

## Baseline page / stable-ID / title map
All anchors below are frozen to the exact baseline, not moving worktree pages. Div lines are source locators, not implementation instructions. The per-slide tables above provide the old-ID→proposed-ID trail; work-r1 must add final page numbers.

### Lecture04
| Page | Stable ID | Baseline title | Div line |
|---:|---|---|---:|
| 1 | S01 | Mutual Information and Representations | 102 |
| 2 | S02 | Contents | 114 |
| 3 | S03 | What Should a Feature Preserve? | 146 |
| 4 | S04 | Remaining Uncertainty | 172 |
| 5 | S05 | Recall: Entropy and Gibbs | 181 |
| 6 | S06 | A Pair Is One Outcome | 196 |
| 7 | S07 | The Joint Law Determines Conditionals | 209 |
| 8 | S08 | Conditional Entropy Is an Average | 236 |
| 9 | S09 | Entropy Chain Rule | 269 |
| 10 | S10 | Proof: Split the Log Product | 289 |
| 11 | S11 | Coordinates Reveal New Uncertainty | 303 |
| 12 | S12 | The Observation Leaves Half a Bit | 314 |
| 13 | S13 | One Event Can Increase Uncertainty | 331 |
| 14 | S14 | Zero Conditional Entropy Means Determinism | 356 |
| 15 | S15 | Shared Information | 372 |
| 16 | S16 | Mutual Information Measures Reduction | 382 |
| 17 | S17 | The Reduction Is Symmetric | 404 |
| 18 | S18 | Proof: MI Compares Joint and Product Laws | 417 |
| 19 | S19 | Zero MI Means Independence | 430 |
| 20 | S20 | Conditioning Helps on Average | 445 |
| 21 | S21a | A Classifier Pays Conditional Cross-Entropy | 464 |
| 22 | S21b | Best Population Log-Loss Is $H(Y \mid T)$ | 482 |
| 23 | S22 | This Feature Saves 0.311 Bits | 495 |
| 24 | S23 | Conditional MI Measures Added Evidence | 514 |
| 25 | S24 | Conditional MI Is Nonnegative | 536 |
| 26 | S25 | Information Chain Rule | 550 |
| 27 | S26 | Coordinate Information Also Adds | 563 |
| 28 | S27 | Conditioning Can Reveal Dependence | 577 |
| 29 | S28 | Data Processing | 597 |
| 30 | S29 | Markov Means No Extra Access | 607 |
| 31 | S30 | Processing Has an Information Ceiling | 625 |
| 32 | S31 | Data Processing Inequality | 659 |
| 33 | S32 | Proof: Expand in Two Orders | 673 |
| 34 | S33 | The Lost Information Is Conditional MI | 689 |
| 35 | S34 | A Fixed Encoder Obeys DPI | 708 |
| 36 | S35 | A Finite Code Has a Bit Ceiling | 725 |
| 37 | S36 | Expansion Cannot Restore Lost Bits | 738 |
| 38 | S37 | A Nonlinear Feature Encodes Parity | 779 |
| 39 | S38 | Discard Input Detail, Keep the Label | 819 |
| 40 | S39 | Equal Capacity, Unequal Usefulness | 832 |
| 41 | S40a | An Affine Head on Raw Inputs Gets 3 of 4 | 879 |
| 42 | S40b | A Nonlinear Feature Simplifies the Head | 922 |
| 43 | S41 | DPI Is Not Generalization | 953 |
| 44 | S42 | One Information Chain | 978 |
| 45 | S43 | Questions? (closer) | 1000 |

### Problems04
| Page | Stable ID | Baseline title | Div line |
|---:|---|---|---:|
| 1 | S01 | Typicality: Mass, Not the Mode | 59 |
| 2 | S02 | Recall: Weak Typicality | 71 |
| 3 | S03 | Six Symbols, Known Entropy | 83 |
| 4 | S04 | Problem: Find the Most Likely Sequence | 109 |
| 5 | S05 | All A's Maximize Each Factor | 123 |
| 6 | S06 | Problem: Is the Mode Typical? | 133 |
| 7 | S07 | The Deviation Is Always 15/16 | 147 |
| 8 | S08 | Typical Mass Need Not Contain the Mode | 160 |
| 9 | S09 | Strong Typicality Controls Frequencies | 174 |
| 10 | S10 | Problem: Convert Frequencies to Information | 185 |
| 11 | S11 | Proof Route: Weight the Deviations | 200 |
| 12 | S12 | Proof: Group Identical Symbols | 213 |
| 13 | S13 | Proof (continued): Subtract the Mean | 223 |
| 14 | S14 | Proof (continued): Use Strong Typicality | 233 |
| 15 | S15 | Proof (continued): Insert the Minimum Mass | 243 |
| 16 | S16 | Proof Recap: Frequencies Control Information | 253 |
| 17 | S17 | The Two Tolerances Differ | 262 |
| 18 | S18 | Questions? (closer) | 276 |
