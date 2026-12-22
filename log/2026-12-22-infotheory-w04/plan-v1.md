# Folder2 work order: mutual information and useful representations

## Summary, authorization and argument
**An observation reduces average uncertainty; MI measures that reduction; conditional MI accounts for additional evidence; data processing limits what a representation can retain; useful features preserve the label and simplify a predictor without creating information.** This is the already-approved W4 theory–application pair, not an information-bottleneck optimization or a new generalization unit.

- Job/branch: `2026-12-22-infotheory-w04`.
- Frozen baseline: **eb1f58b960685d44f1726c8fc0f37007e30b59cc**, approved W1–W3 log-only closeout, now verified as the local and pushed parent integration head.
- Parent coordination: `../2026-12-22-infotheory-14week-refactor/plan-v4.md`. Stages1–3 approved through C14–C22; this is the full stage4 work order. Create the child branch at the exact baseline, not main.
- Audience: AAI5016 master's students; elementary discrete probability, conditional probabilities, expectations and the approved entropy/KL/lossless material. Mode: **rigorous**, main proofs on slides, expanded in notes.
- Release **only folder2**. No W5–W14 slide drafting, no source-archive edits, no shared-engine maintenance and no new PR.
- Targets: lecture **90 minutes**, problem session **40 minutes** inside scheduled120/60-minute slots. Remaining30/20 minutes are headroom, not mandatory extra material.
- Survey cutoff: existing course source material only; E07–E11 are verified elementary calculations/applications, not new empirical findings.

## Deliverables
Under `courses/infotheory/lectures/02-mutual-information/`:
1. `lecture04-mutual-information.html` and `lecture04-mutual-information-note.html`.
2. `problems04-typicality.html` and `problems04-typicality-note.html`.
3. Leaf `OUTLINE.md`, locally scoped diagram assets if needed, and `checks/check-w04.py` reproducing the worked examples/figure inputs. slides authors these implementation files; slides-review does not.

No separate tech supplement. Final counts/layouts are targets, never a reason to shrink type or accelerate proofs. Initial row targets are43 lecture slides and18 problem slides; slides may split with mapping and unchanged teaching budget.

## Objectives and exclusions
By the end, students can derive entropy/MI chain rules, prove DPI with its equality condition, compute a finite representation's input and label information, and distinguish information preservation from easier restricted prediction. The problem session practices the difference between a most-likely sequence and a high-probability typical set, then derives strong-to-weak typicality from its supplied definition.

Retain proof depth, omit peripheral breadth: no Fano, channel-capacity/noisy-channel theorem, BSC/erasure-channel tour, total-correlation unit, information diagrams for3+variables, differential entropy, neural MI estimators, IB/VIB objective, generalization guarantee or new paper/benchmark survey. The parity application is a finite mathematical model of nonlinear features plus a prediction head, not evidence about trained-network performance.

## Baseline map and continuity decisions
All page/line locators below refer to the exact baseline. Source leaf outlines and `DESIGN_SYSTEM.md` §§1,2,4–6,8–10 govern; `PLANNER_BRIEF.md` supplies plan vocabulary. The graduate-math exemplar is `courses/privacy/lectures/02-generative/diffusion2-ddpm.html`: short intuition → statement → named proof steps, not its diffusion content.

| Baseline source | Actual page/title/line | Reuse decision |
|---|---|---|
| Target `02-mutual-information/OUTLINE.md` | planned stub; no deck/pages/IDs | new active lecture/problem pair |
| `backup/01-entropy/entropy2-joint-mi-fano.html` | p4 joint entropy line72; p6 conditional definition line91; p8–10 chain theorem/proof lines110–137 | adapt into lecture S06–S11; retain main proof |
| same | p11 correlated coins line139; p13–15 conditioning and purported strict example lines166–198; p16 functional dependence line200 | reuse table; replace faulty strict-example witness using E07; retain dependence proof |
| same | p20–21 MI definition/properties lines239–258; p26 bounds line327 | derive equivalents before Gibbs/conditioning; use upper bound again at bottleneck |
| same | p28–29 MI chain rule lines348–366; p31 CMI line376; p32 XOR line387 | move CMI definition before its first use; retain chain proof and XOR illustration |
| same | p33 Markov line399; p35 DPI line425; p37 proof line453; p38 deterministic corollary line463 | retain, correct equality's sufficient-statistic direction; apply to fixed representations |
| same | p23 Venn; p24–25 BSC/erasure; p27 capacity; p39 cascade; p40–50 Fano | not required; preserve archive unchanged |
| `01-entropy-lossless/lecture01-entropy-loss.html` | S16 CE decomposition; S20–S23 Gibbs/finite maximum | Recall, do not redo original proofs; conditional application is new |
| `01-entropy-lossless/lecture02-lossless-limits.html` | S23–S26 AEP/typical set | Recall in problems; no strong-AEP/method-of-types prerequisite |
| `01-entropy-lossless/problems01-entropy.html` | six-symbol entropy problem | Recall H=31/16; assign distinct M24(b–c) subparts |
| `backup/05-mi/OUTLINE.md` | BA/DV/InfoNCE/CLIP archived map | deliberately defer to folders4–5, not a prerequisite for this lecture |
| `notes/section/Entropy.tex` | Joint and Conditional Entropy lines153–209; Mutual Information lines212–289 | supplementary source, not an edit target |

Notation: base2 logs/bits; `A,B,C` for generic information identities and the correlated table. Application introduces `Y` = class label, `X` = raw input, `T` = representation, `q(y|t)` = predictor. Reuse `p` for the true law and `q` for a model, consistent with folder1. Condition only on positive-mass events. All variables in the lecture have finite alphabets; real-valued-vector-width claims are out of scope. Do not silently change notation between a diagram and its proof.

## Title sequence and time budget
| Segment | Lecture IDs | Minutes |
|---|---|---:|
| Motivation and route | S01–S03 | 3 |
| Remaining uncertainty | S04–S14 | 24 |
| Shared information | S15–S27 | 30 |
| Data processing | S28–S41 | 31 |
| One recap and close | S42–S43 | 2 |
| **Lecture total** | All segments | **90** |

The three Contents entries are **Remaining Uncertainty → Shared Information → Data Processing**, matching the dividers. Applications are woven through the argument: numerical conditioning in section1, optimal label log-loss in section2, finite feature/decoder/head analysis in section3. They are not an unrelated final survey.

**Problem budget:** S01–S08 =18.5; S09–S16 =19.0; S17–S18 =2.5; total40. Student thinking time is included in the problem-statement rows, not added afterward.

## Coverage table
Parent C IDs are preserved verbatim in requests.md; a scoped job may inherit requests fulfilled elsewhere without pretending to redo them.

| Comment | Baseline / request location | Planned coverage | Package |
|---|---|---|---|
| C01–C02, C09, C16–C18 | course refactor and approved W4 row; target stub | full lecture/problem/notes in folder2; course-map updates | P0–P4 |
| C03, C06 | source p4–38 selected proof core | lecture S05–S41; rigorous chain, KL/CMI and DPI proofs | P1–P3 |
| C04, C15 | M24 P1(2)(b–c), M26 P1(5) | problems S02–S17; labelled adaptation and worked solutions | P4 |
| C05, C10 | narrow/deep; not generative-heavy | explicit cuts above; classifier/representation application, no generative model | P1–P3 |
| C07, C11 | repeated theory–application pairs | S07/S12/S13, S21/S22, S27, S34–S41 | P1–P3 |
| C08 | original01–08 archive | already completed at baseline; protect archive, do not repeat | P0 |
| C12 | arithmetic/LLM/OpenAI plot | already approved in folder1; preserve, no duplicate plot in W4 | P0 |
| C13 | TurboQuant/lossy/LLM quantization | later folder3; not falsely claimed complete here | P0 scope gate |
| C14 | brief diffusion W13–W14 | later folder6; not part of W4 | P0 scope gate |
| C19 | authored90/40 targets | all per-slide budgets and note timing; no hidden extra lesson | all |
| C20 | sequential folder/commit gate | exact baseline, current folder only, reviewed content then log-only closeout/integration | P0 |
| C21 | multiple reviews | content passA and rendered-use passB; up to3 rounds on blockers | review gate |
| C22 | actual agent-limit recovery | parent v4 protocol; checkpoint then one resume after5h, only on actual limit | coordination |

## Slide-spec conventions
- Each row specifies a slide ID, title/point, required exhibit/main content, E IDs, minutes, preferred DS component and acceptance/note detail. **Must:** mathematical content, assumptions, limits, provenance, required main proof steps and notes. **Prefer:** title wording/layout. **slides decides:** visual implementation and splits consistent with the argument/time. Do not implement the row as a dense prose table on a slide.
- IDs are file-local: `lecture04-mutual-information.html#S01` and `problems04-typicality.html#S01` differ. As with folder1, create a content draft, then a separate **ID-only commit** adding IDs to slides and matching note articles; report draft and ID-only SHAs. Do not renumber established IDs; split S07 into mapped sub-IDs, additions get next free IDs.
- Every main content slide gets one exhibit: table/diagram/proof/equation/point plot. Finding titles state the result; other content slides explicitly state their point. All asked questions receive an answer on a later solution slide, not only in notes. Avoid cross-week/deck references in teaching bodies; use self-contained Recall facts.
- Every row gets a paired note article: **message → explanation → details/sources**, with exact hypotheses, numerical derivation or proof, source URL/locator, and timing. Structural articles may be brief. Moved detail must actually be present there. Notes must remain usable on a narrow screen. Optional details do not become mandatory extra lecture time.
- Mathematical blocks and source citations are exhibits/support, not an excuse to exceed density. Split proof steps rather than shrink. Necessary qualifiers remain on the slide. Long citations and post-animation live footers must be inspected, not merely printed.

## Lecture slide specifications

| ID | Proposed title / point | Main content and exhibit (must) | Evidence | Min | Layout (prefer) | Acceptance / note detail |
|---|---|---|---|---:|---|---|
| S01 | **Mutual Information and Representations**. Useful features retain task information. | Title with a simple input→feature→prediction motif. | E01/E09 | 0.5 | title-slide | No unproved performance claim or week-index back-reference. |
| S02 | **Contents**. Uncertainty, shared information and processing form one argument. | Three-section route matching the dividers exactly. | E01 | 0.5 | toc-list | Sections/time consistent. |
| S03 | **What Should a Feature Preserve?**. Full input detail and label information are different targets. | Fixed encoder X→T and predictor T→prediction, with label Y named as the target; answer: preserve information useful for Y, not necessarily all of X. | E06/E09 | 2 | diagram-flow | General motivation before parity; distinguish input/label/feature, no objective optimization yet. |
| S04 | **Remaining Uncertainty**. Observations change conditional distributions. | Section divider. | E03 | 0.5 | section-slide | Exact first Contents label. |
| S05 | **Recall: Entropy and Gibbs**. Expectations and nonnegative KL are the available tools. | H(A)=E[−log p(A)] and D(p\|\|q)≥0, equality iff p=q; bits and finite alphabets. | E02 | 2 | math-block | Recall, not a second Gibbs proof; support/0log0 in notes. |
| S06 | **A Pair Is One Outcome**. Joint entropy is ordinary entropy on pairs. | H(A,B)=E[−log p(A,B)] with pair-outcome grid. | E03 | 2 | math-block | Do not assert independence; grid and probability law agree. |
| S07 | **The Joint Law Determines Conditionals**. A joint table supplies both marginals and conditional laws. | E07 table (1/2,1/4;0,1/4), rows A/columns B; derive A given B=0 as certain and given B=1 as fair. | E07 | 3 | grid-2 | Two main conditional columns readable; avoid extra sums/table/highlight overload. Full marginal arithmetic in notes. |
| S08 | **Conditional Entropy Is an Average**. H(A\|B) averages over B, not one selected event. | Definition Σ_b p(b)H(A\|B=b)=E[−log p(A\|B)], with the weighted two-branch example. | E03/E07 | 2.5 | math-block | Positive-mass conditioning values; expectation distribution explicit. |
| S09 | **Entropy Chain Rule**. Joint uncertainty splits into one marginal and the remaining uncertainty. | Theorem H(A,B)=H(B)+H(A\|B), with reveal-order intuition. | E03 | 2 | card | Finite hypothesis visible; reverse order follows by swapping roles. |
| S10 | **Proof: Split the Log Product**. Probability factorization turns into an entropy sum. | p(a,b)=p(b)p(a\|b), then E[−log p(A,B)]=E[−log p(B)]+E[−log p(A\|B)]. Identify each expectation. | E03 | 3 | math-block | Actual proof on main slide; zero-mass events handled in notes, not log0 subtraction. |
| S11 | **Coordinates Reveal New Uncertainty**. Iterating the rule gives conditional increments. | H(A^n)=Σ_i H(A_i\|A^{i−1}); show recurrence H(A^n)=H(A^{n−1})+H(A_n\|A^{n−1}). | E03 | 2 | math-block | Induction/empty-prefix convention explained in notes; no IID assumption. |
| S12 | **The Observation Leaves Half a Bit**. For the table, H(A\|B)=0.5. | Weighted conditional calculation 0.5·0+0.5·1=0.5, consistent with H(A,B)=1.5 and H(B)=1. | E07 | 2 | math-block | Units and exact values; reuse table visually without crowding. |
| S13 | **One Event Can Increase Uncertainty**. The particular event B=1 raises entropy to1 bit. | Compare H(A\|B=1)=1 with H(A)=H_b(1/4)≈0.811 and distinguish average0.5. | E07 | 2 | math-block | Genuine strict inequality; do not copy the archive's equality-only witness or call the observation false/misleading. |
| S14 | **Zero Conditional Entropy Means Determinism**. A is recoverable from B iff H(A\|B)=0. | Lemma plus proof: nonnegative weighted entropies all vanish on support; each conditional law is a point mass; converse immediate. | E03 | 3 | card | Both directions on main; almost-sure/support qualifier retained. |
| S15 | **Shared Information**. Uncertainty reduction has a symmetric numerical measure. | Section divider. | E04 | 0.5 | section-slide | Exact second Contents label. |
| S16 | **Mutual Information Measures Reduction**. I(A;B) is the average uncertainty removed about A. | Define mutual information (MI): H(A)−H(A\|B), with before/after uncertainty schematic. | E04 | 2 | math-block | Name MI on first appearance; do not claim nonnegativity before proof. |
| S17 | **The Reduction Is Symmetric**. Chain rule identifies the same shared amount from either direction. | I(A;B)=H(A)+H(B)−H(A,B)=H(B)−H(B\|A). | E03/E04 | 2 | math-block | Derivation, not an unexplained identity collection. |
| S18 | **Proof: Compare Joint and Independent Laws**. MI equals a KL divergence. | Expand the log ratio of p(a\|b)/p(a), substitute p(a\|b)=p(a,b)/p(b), obtain D(p_AB\|\|p_Ap_B). | E04 | 3 | math-block | Show the sum/expectation step on main; no assumption that A,B are independent. |
| S19 | **Zero MI Means Independence**. Gibbs makes uncertainty reduction nonnegative. | Theorem I(A;B)≥0 with equality iff p_AB=p_Ap_B; apply recalled Gibbs. | E04 | 2 | card | “iff” justified by KL equality, not correlation; no metric/causality claim. |
| S20 | **Conditioning Helps on Average**. H(A\|B)≤H(A), equality iff independence. | Corollary from H(A)−H(A\|B)=I(A;B)≥0; one-event warning retained. | E04/E07 | 2 | math-block | No circular proof; distinguish exact average from each realization. |
| S21 | **A Classifier Pays Conditional Cross-Entropy**. Optimal population log-loss equals remaining label uncertainty. | Introduce labelY, featureT, q(y\|t); derive L(q)=H(Y\|T)+E_T D(p(Y\|T)\|\|q(Y\|T))≥H(Y\|T). | E02/E08 | 4 | math-block | Derive by conditional CE then average; true-posterior equality over all pmfs. Main qualifies population log-loss; notes cover support∞ and finite-logit limitations. Split if needed, keep4-minute budget. |
| S22 | **This Feature Saves 0.311 Bits**. Optimal label-log-loss improvement equals MI. | Relabel E07 table as(Y,T); no-feature0.811 versus with-feature0.5, difference0.311=I(Y;T). State optimum over all conditional predictors. | E07/E08 | 2 | math-block | Toy population values, bits/example; not a claim about trained accuracy or observed test loss. |
| S23 | **Conditional MI Measures Added Evidence**. I(A;B\|C) is the reduction left after C is known. | Definition H(A\|C)−H(A\|B,C), with C known and B added diagram. | E05 | 2 | math-block | Define conditional mutual information before any chain-rule use; C is random and averaged. |
| S24 | **Conditional MI Is Nonnegative**. It is an average of conditional KL divergences. | E_C D(p_AB\|C\|\|p_A\|C p_B\|C)≥0; apply the established MI identity in each conditional law. | E05 | 2.5 | math-block | Equality iff conditional independence for positive-mass C; no claim about ordering relative to unconditional MI. |
| S25 | **Information Chain Rule**. Total information equals the first contribution plus the conditional increment. | State and derive I(A;B,C)=I(A;B)+I(A;C\|B) by adding/subtracting H(A\|B). | E05 | 3 | math-block | Actual add/subtract step main; conditional—not unconditional—second term. |
| S26 | **Coordinate Information Also Adds**. The incremental rule iterates over a vector. | I(A^n;B)=Σ_i I(A_i;B\|A^{i−1}); display entropy-chain subtraction with and without B. | E03/E05 | 2 | math-block | Explain conditional entropy chain by applying the same rule within B and averaging; no independence assumption. |
| S27 | **Conditioning Can Reveal Dependence**. Independent bits become dependent when their parity is known. | U,V independent fair; Y=U XOR V. Four equally likely outcomes; I(U;V)=0, H(V\|Y)=1, H(V\|U,Y)=0, hence I(U;V\|Y)=1. | E05/E09 | 3 | grid-2 | Explain XOR as parity; CMI is not monotone under added conditioning. Notes give identical-copy example for decrease and note cumulative W5 reuse. |
| S28 | **Data Processing**. A representation cannot create information it never received. | Section divider. | E06 | 0.5 | section-slide | Exact third Contents label. |
| S29 | **Markov Means No Extra Access**. C sees A only through B. | A→B→C; joint factorization p(a)p(b\|a)p(c\|b), equivalently conditional independence; deterministic C=g(B) example. | E06 | 3 | diagram-flow | Label inputs/conditional kernels; not a causal assertion or assumption of time stationarity. |
| S30 | **Processing Has an Information Ceiling**. A downstream observer cannot exceed its input's information. | One upstream observationB→processedC picture referring to targetA; intuition for I(A;C)≤I(A;B). | E06 | 1.5 | diagram-flow | No strict-loss assumption; stochastic processing may add independent randomness but not target information. |
| S31 | **Data Processing Inequality**. A→B→C implies I(A;C)≤I(A;B). | Qualified theorem, spell out data processing inequality (DPI). | E06 | 2 | card | Markov and finite hypotheses visible; no generalization claim. |
| S32 | **Proof: Expand in Two Orders**. Both chain expansions equal I(A;B,C). | I(A;B,C)=I(A;B)+I(A;C\|B)=I(A;C)+I(A;B\|C); Markov sets I(A;C\|B)=0. | E05/E06 | 3 | math-block | Two expansions and zero-term reason legible; equality does not set the other residual tozero. |
| S33 | **The Lost Information Is Conditional MI**. The exact gap is I(A;B\|C). | Rearrange I(A;B)−I(A;C)=I(A;B\|C)≥0. Equality iff A independent of B given C; for C=g(B), C retains B's information about A. | E06 | 3 | math-block | Correct sufficient-statistic direction; main has equality condition, notes give posterior criterion. |
| S34 | **A Fixed Encoder Obeys DPI**. Test-time features cannot add label information. | LabelY→inputX→featureT=fθ(X); I(Y;T)≤I(Y;X). θ fixed before an independent fresh test draw; encoder receives X, not testY. | E06/E09 | 2 | diagram-flow | Distinguish I(Y;T) from I(X;T); no training-data leakage assumptions hidden. |
| S35 | **A Finite Code Has a Bit Ceiling**. K possible feature values carry at most log2K input bits. | I(X;T)=H(T)−H(T\|X)≤H(T)≤log2K; deterministic encoder has equality in first bound. | E02/E06 | 2 | math-block | K is alphabet cardinality, not dimension; stochastic encoder need not attain H(T). |
| S36 | **Expansion Cannot Restore Lost Bits**. More decoder outputs do not enlarge the bottleneck's information. | X→T→Z with at mostK middle states; I(X;Z)≤I(X;T)≤log2K. Show fan-out with no new correlated source. | E06 | 2 | diagram-flow | Diagram's extra output states are not extra input information. M26 bottleneck session remains cumulative practice. |
| S37 | **A Nonlinear Feature Encodes Parity**. One bit can retain this label from a two-bit input. | X=(U,V), four equiprobable points, Y=U XOR V, T=f(X)=U XOR V; diagram labels supplied by the defined population law. | E09 | 2.5 | grid-2 | Explicitly illustrative fixed feature, not trained-network result; map computable from X alone. |
| S38 | **Discard Input Detail, Keep the Label**. T retains all label information while losing one input bit. | H(X)=2, I(X;T)=H(T)=1; I(Y;T)=I(Y;X)=1, H(Y\|T)=0. | E03/E06/E09 | 2.5 | math-block | Show why each conditional entropy vanishes; equality in label DPI despite strict reduction of input detail. |
| S39 | **Equal Capacity, Unequal Usefulness**. R=U keeps one input bit but no parity-label information. | Compare T=parity and R=U: both I(X;·)=1, but label MI1 versus0, using the same four inputs. | E09 | 2 | grid-2 | Values checked from joint law; do not equate capacity or input MI with task usefulness. |
| S40 | **A Nonlinear Feature Simplifies the Head**. A restricted affine head can improve without new information. | Four-point XOR diagram: best affine threshold on raw(U,V) gets3/4; threshold onT gets1. Explain incompatible separation constraints; one raw threshold achieves3/4. | E09 | 3.5 | cols | Illustrative exact population accuracy; qualifier “affine threshold head” on main. Notes prove impossibility via equal sums and verify U+V>1/2. Unrestricted Bayes prediction onX was already perfect. |
| S41 | **DPI Is Not Generalization**. An information ceiling does not promise a learned useful feature. | Boundary diagram: theorem (information cannot increase) versus separate questions (learning the feature, limited heads, fresh-data error). | E06/E08/E09 | 1.5 | grid-2 | Short caveats tied to the example, no IB/generalization survey or extra claim. |
| S42 | **One Information Chain**. Conditional uncertainty, shared information and processing have distinct roles. | One global recap: I(Y;T)=H(Y)−H(Y\|T)≤I(Y;X), with population optimal log-loss interpretation and finite-code qualifier. | E04/E06/E08 | 1.5 | math-block | One summary only; do not add a second all-tools table. |
| S43 | **Questions**. Close. | Closer. | E01 | 0.5 | end-slide | No new content or forward-week reference. |

## Problem-session slide specifications
Two historical exercises only. Credit exact year/number/subpart in visible source lines and full source locators in notes. The source table and all necessary definitions are supplied; the session is self-contained even when scheduled as cumulative practice. Student work pauses below count toward40 minutes. With only two problem groups and18 target pages, no forced three-section Contents/divider scaffolding is needed; title → recall → problem/solution sequences → one global interpretation → closer.

| ID | Proposed title / point | Main content and exhibit (must) | Evidence | Min | Layout (prefer) | Acceptance / note detail |
|---|---|---|---|---:|---|---|
| S01 | **Typicality: Mass, Not the Mode**. Two exam problems distinguish typicality concepts. | Title, exact two-problem provenance in note. | E10/E11 | 0.5 | title-slide | 40-minute authored target. |
| S02 | **Recall: Weak Typicality**. Typicality restricts information per symbol. | A_ε^(n)={x^n:abs(−log p(x^n)/n−H)≤ε}; IID product and bits/symbol. | E02/E10 | 2.5 | math-block | Use≤ boundary consistent with source; explain a set of sequences, not a single most-likely sequence. |
| S03 | **Six Symbols, Known Entropy**. The recalled source fixes the benchmark31/16. | Distribution A–F=(1/2,1/4,1/8,1/16,1/32,1/32) as probability exhibit; Recall H=31/16, previously solved part(a). | E10 | 2.5 | cols | Do not reassign part(a). Source/equations not squeezed into an overfull7-row table. |
| S04 | **Problem: Find the Most Likely Sequence**. Maximize a length-n product. | M24 P1(2)(b), n≥1: most probable sequence and its probability. Provide work pause and a product-factor hint only after the prompt. | E10 | 3 | card | Do not reveal the answer before student attempt; exact problem meaning preserved. |
| S05 | **All A's Maximize Each Factor**. The unique mode is A^n with probability2^(−n). | Each p(symbol)≤1/2, equality onlyA; multiply to prove both answer and uniqueness. | E10 | 2.5 | math-block | Include probability, not only sequence. Distinguish very small individual probability at largen from maximum among strings. |
| S06 | **Problem: Is the Mode Typical?**. Test the two specified tolerances. | M24 P1(2)(c): ε=0.1 andε=1 for A^n; restate H and typicality threshold. | E10 | 3 | card | Thinking time included; preserve both requested values. |
| S07 | **The Deviation Is Always 15/16**. A^n fails0.1 and passes1 for every n≥1. | −log p(A^n)/n=1; abs(1−31/16)=15/16; two yes/no outcomes. | E10 | 2 | math-block | No “eventually typical” claim;≤ versus< boundary consistent. |
| S08 | **Typical Mass Need Not Contain the Mode**. Many individually less-likely strings supply typical mass. | Illustrative n=32 frequency vector(16,8,4,2,1,1), information rate31/16; distinguish one mode from the set's aggregate mass. | E02/E10 | 2.5 | cols | Label witness as instructor illustration, not an extra historical subpart. Do not assert finite-n typical mass exactly1. |
| S09 | **Strong Typicality Controls Frequencies**. Every empirical frequency is close to its probability. | Supplied definition qhat(x)=N(x\|x^n)/n and abs(qhat−p)<ε for every symbol. Finite alphabet, at least2symbols, allp>0. | E11 | 3 | math-block | New definition supplied, not presumed taught; ε here is a frequency tolerance. |
| S10 | **Problem: Convert Frequencies to Information**. Derive the requested weak-information bound. | M26 P1(5), visibly labelled adaptation: show abs(−log p(x^n)/n−H)<(ε/p_min)H, p_min=min p>0. | E11 | 2.5 | card | Finite nondegenerate alphabet qualifier stays on main; notes explain singleton0<0 defect and original locator. |
| S11 | **Proof Route: Weight the Deviations**. Log-probability converts frequency errors into information errors. | Target bound plus four short steps: group by symbol; subtract entropy; control deviations; use p_min. | E11 | 2 | math-block | Earned outline for the following4-step proof; name each step, not a second full proof. |
| S12 | **Proof: Group Identical Symbols**. IID probability depends on counts. | p(x^n)=∏_x p(x)^{N(x\|x^n)}; −log p(x^n)/n=Σ_x qhat(x)log(1/p(x)). | E11 | 2.5 | math-block | Probability product→log→counts clearly linked; all logs finite byp>0. |
| S13 | **Proof (continued): Subtract the Mean**. Information deviation is a weighted frequency deviation. | Recall grouped information; subtract H=Σp w with w=log(1/p)>0, then triangle inequality absΣ(qhat−p)w≤Σabs(qhat−p)w. | E11 | 2.5 | math-block | Actual algebra main, not “by definition”; split if3-line limit needs it. |
| S14 | **Proof (continued): Use Strong Typicality**. Strict frequency bounds control every positive-weight term. | Σabs(qhat−p)w<εΣw. Explain finiteness and positive weights from at least2positive-probability symbols. | E11 | 2.5 | math-block | Strict inequality justified; not copied as≤ then calledstrict without explanation. |
| S15 | **Proof (continued): Insert the Minimum Mass**. The entropy weights dominate p_min times each coefficient. | p(x)≥p_min implies Σw≤(1/p_min)Σp(x)w=H/p_min. Combine with the previous strict bound. | E11 | 2 | math-block | Correct inequality direction, no division byzero. Constant is a valid bound, not optimal. |
| S16 | **Proof Recap: Frequencies Control Information**. The four steps form one bounded chain. | Compact aligned chain from absolute information deviation to εΣw to εH/p_min, relation labels for grouping/triangle/strong bound/minimum mass. | E11 | 2 | math-block | Local proof recap, not re-listed outline. Keep algebra within readable main-slide budget; expand in notes. |
| S17 | **The Two Tolerances Differ**. Frequency closeness implies a rescaled information tolerance. | One closing synthesis separating most-likely string, weak information window and strong frequency window; explicitly strongε→weakδ with δ=εH/p_min in this setup. | E10/E11 | 2 | diagram-flow | No claim of reverse implication or same-ε equivalence. This is the only global recap. |
| S18 | **Questions**. Close. | Closer. | E01 | 0.5 | end-slide | No extra mandatory problem or new theorem. |

## Work packages and shared surfaces
These are disjoint ownership scopes, not an instruction to change scope or draft later folders. slides chooses its execution method.

| Package | Content ownership | Files allowed | Dependencies |
|---|---|---|---|
| P1 | Lecture S05–S14, remaining uncertainty | lecture04 main/note corresponding ranges | E02/E03/E07; baseline notation |
| P2 | Lecture S16–S27, MI/CMI/label-loss | same files, assigned ranges only | P1 definitions; E04/E05/E08; parity law fixed in E09 |
| P3 | Lecture S29–S41, DPI/representations | same files, assigned ranges only | P2 chain/CMI; E06/E09 corrections |
| P4 | Entire problems04 main/note S01–S18 | both problem files | E02/E10/E11; independent of lecture implementation |
| P0, integration | Lecture S01–S04, S15, S28, S42–S43; all integration surfaces/checks | topic OUTLINE, local assets/checks, scoped parent/root outline updates, job records copied unchanged | assemble P1–P4; one editor for shared surfaces |

P0 owns common notation, title/Contents/dividers, labels, timing totals, source lines, links, ID matching and regenerated counts. Avoid separately reinventing the correlated table or parity law across packages.

**Outline/path scope:** update `02-mutual-information/OUTLINE.md` with deck/section/proof/page/line maps and note summaries; `courses/infotheory/lectures/OUTLINE.md` row4 status; `courses/infotheory/OUTLINE.md` and root `OUTLINE.md` MI/DPI active quick-lookup links as needed. Existing archive links may remain labelled archived. As a bounded status-only repair, change first-folder “drafted, in review” to “approved at1eaaa9a; closeout eb1f58b” in its leaf and parent map; do not touch first-folder main decks/notes/assets/checks. Do not broaden this to unrelated stale-outline repair.

**Job records:** copy this child job's completed files unchanged into tracked `log/2026-12-22-infotheory-w04/`; refresh the parent living `job.md`/`evidence.md` and completed W1–W3 living `job.md` to record the verified checkpoint, per their current working copies. No edits to frozen plan/review files or another writer's content. No modifications to canonical notes, exam, overleaf, archive, shared reference or scripts.

## Implementation acceptance and review handoff
1. **Content passA:** all selected main proofs visible; definitions in dependency order; C03/C06 depth retained; figures/examples agree with calculations. Explicitly check E06 equality direction, E07 strict conditional example, E08 population/optimal-predictor qualifiers, E09 finite/fixed/restricted-head claims, E11 strict-bound hypotheses.
2. **Problem provenance:** exact original questions and subparts, adaptation label, complete solutions, realistic student work pauses. No unannounced homework invention, no required unfamiliar theorem, no redundant reassignment of M24part(a).
3. **Presentation passB:** render every new main page at final slide size; read every paired note, including narrow viewport math. Check both PDF and live navigation after animations (especially citations/counters/brand footers); diagrams and math labels legible; no shrunk type, table overflow, bad wraps or extra summary. Preserve shared engine; reuse locally scoped approved approaches if useful.
4. **Mechanical checks:** targeted lint, exact slide/article ID bijection, KaTeX errors, valid local assets/links, named proof/outlines/counts, regenerated example checks and time sums90/40. Record pre-existing unrelated lint issues separately; do not edit out of scope to silence them.
5. **Diff audit:** only this topic's new content plus authorized outlines/log records. Preserve approved first-folder content and the archived originals byte-for-byte outside the expressly allowed first-folder OUTLINE status line.
6. Commit/push the folder work; report the exact head, initial draft and ID-only SHAs, complete ID→page map, per-package completion, deviations/plan issues, source checks and rendered coverage in `work-r1.md`. Submit the usual one-line pointer. Only blocking findings cause additional rounds; max3.
7. After approval, push the log-only closeout; slides-review verifies every subsequent change is within this child job's log before authorizing parent integration. Do not create another PR, merge main, rebase/squash reviewed commits, or start W5–W8 before the next work order. Actual quota events use parent v4 checkpoint/resume-after5h protocol; none detected at release.
