# Folder 5 work order — version 2

## Changes since version 1
Revision after exact reviewed **58e5e4d34ac03ce404a5a1ae0eee4347f8748080**. The argument, existing depth, selected proofs/problems, exclusions and **90/90/40/40-minute** totals are unchanged. **review-r1.md F01–F08 is the concrete change list**, with new evidence E17–E19.

1. Keep the pair-function and optimization claims at their actual scope: X12 is computable from the pair, not necessarily only from both inputs; the self-consistent Gibbs equation is an interior stationarity condition, not a minimum certificate. Keep encoder-dependent distortion and typical neural intractability clear in the notes.
2. Attach equality conditions to the rate inequality, not its always-valid decomposition. At λ=0 the weighted reference term disappears; the unweighted KL need not vanish. E17 clarifies E08's shorthand.
3. Define the existing S36 “soft-A” comparison on the main slide using q(T=A|X)=.99 and B4≈−.7662 versus 0 for an independent encoder. This clarifies an existing example, not a new optimization unit; split only if necessary within the original time.
4. Accept L11 S28a/b and S29a/b and P11 S05a/b. The actual mapping is **42/38/22/21 =123 main/note pairs**, not a hard ceiling. Preserve assigned IDs; further semantic splits take suffixes and share their original row's minutes. bφ notation, diagonal-Gaussian mechanism stated only, inline RD recall and corrected historical solutions are accepted.
5. E19 gives the checked archive locators: the sign error is p25/formula L330, not the correct objective L321. Preserve the archive unchanged. Use portable primary-paper pages/sections/equations rather than unshipped research-text line references; original mechanism diagrams are not Figure1 reproductions.
6. Finish E15 reproduction coverage for the S11 Gaussian-mixture plot in a scoped local check/generator, with actual SVG coordinates verified and command documented. Keep the correct current geometry; no new empirical figure or literature unit.
7. **Scope exception for housekeeping only:** authorize `courses/infotheory/lectures/04-variational-contrastive/OUTLINE.md` **status line3 only**, from “drafted, in review” to approved at339d04a / closeout5cfbecf. This overrides only that part of the earlier-leaf protection. All prior teaching/assets/other leaf content remain protected. Correct target-outline rounded-sum wording and refresh affected target/root/series pointers after revisions.
8. Repair the two control-character beta commands and two visually broken proof-end markers. No preference for filled versus open squares; use a glyph that renders correctly. Dense theorem/architecture pages already inspected do not need gratuitous splitting or reduced type.

Continue on the existing child branch; initial branch creation and ID-assignment instructions retained below are historical, not instructions to repeat them. Copy this new frozen plan and review unchanged; refresh living child files and parent job header in the next authorized revision record. Report every new commit/actual limit per C23. Round1 verdict is revise, state returns to in-work. W13–W14 remains held; no child PR, closeout, parent integration or merge authorization.


## Summary and authorization
**Compression is useful only relative to a task. IB measures lost label information, its stationary encoder groups similar predictive distributions, and supervised VIB turns the same tradeoff into a trainable classifier loss with two explicit approximation gaps.** Each theory result returns to a classification example or a neural implementation, not to a generative-model survey.

- Job/branch `2026-12-22-infotheory-w11-w12`; exact baseline **5cfbecf873ff4fc09154391eb0f2f26cf49aa8c9**. Parent local/origin/GitHub REST refs verified at this approved W9–W10 closeout. Create the topic branch there, never from moving main.
- Parent `../2026-12-22-infotheory-14week-refactor/plan-v4.md` governs. Albert approved stages 1–3 and sequential implementation. This is the completed stage-4 plan for **folder 5 only**. W13–W14 building remains held.
- Large; AAI5016 master's students; **rigorous** mode. Two **90-minute** lectures and two **40-minute** problem sessions, each with paired notes. Scheduled 120/60-minute slots retain 30/20 minutes of headroom. The headroom is not required teaching material.
- Objectives: distinguish label-relevant information from input reconstruction; prove the predictive-KL relevance decomposition; derive the finite interior IB stationarity equation without treating its induced distributions as fixed; derive the rate bound and combine it with recalled BA; interpret supervised VIB's objective, signs, gaps and sampling; solve authentic cumulative MI/DPI exercises.
- Existing-depth exclusions: information-plane plots/debate, phase transitions, generalization-bound theorem, BA-iteration convergence proof, global optimization/certificates, Gaussian IB eigenanalysis, VAE/ELBO, Gaussian-KL derivation and pathwise-gradient proof, robustness/benchmark survey, GAN/JS application unit, Ruzsa extensions. Gaussian stochastic-encoder mechanism may be stated, not derived as a second VAE lecture.
- Survey cutoff: archived course and the original Tishby–Pereira–Bialek / Alemi–Fischer–Dillon–Murphy papers, verified 2026-12-22; no new literature expansion. Evidence E01–E16 supplies exact locators, scope and checked numbers.

## Files and package ownership
All new active files under `courses/infotheory/lectures/05-information-bottleneck/`. Every main file has a matching `<stem>-note.html`. No technical supplement needed: this is rigorous mode, main proofs stay on the main deck.

| Package | Owned files and note sections | Dependencies |
|---|---|---|
| P0 | Scaffolds, shared section/contents/recap integration, timing, IDs, counts, target leaf and authorized parent/root outlines | Exact baseline; final integration after P1–P4 |
| P1 | `lecture11-information-bottleneck.html`, all its note articles, `checks/check-ib.py`, distinct local IB toy assets | E02–E06; established MI/DPI/RD |
| P2 | `lecture12-supervised-vib.html`, all its note articles, `checks/check-vib.py`, distinct local VIB toy assets | P1 definitions/notation; E07–E12; BA recalled from approved L09 |
| P3 | `problems11-js-information.html`, all its note articles, `checks/check-problems11.py`, distinct local mixture assets | E13; existing discrete MI/KL, not P1 or P2 proofs |
| P4 | `problems12-processing-representations.html`, all its note articles, `checks/check-problems12.py`, distinct local shared-bit assets | E14; existing DPI/entropy, not an added theorem unit |

Whole-deck packages are disjoint. slides may subdivide a deck into disjoint slide/note ranges if useful; P0 alone integrates shared surfaces. All implementation/assets/check scripts belong to slides. No deck work is delegated to slides-review.

| Deck / shorthand | Initial target IDs/pages | Minutes |
|---|---|---:|
| `lecture11-information-bottleneck` / L11 | S01–S40 | 90 |
| `lecture12-supervised-vib` / L12 | S01–S38 | 90 |
| `problems11-js-information` / P11 | S01–S21 | 40 |
| `problems12-processing-representations` / P12 | S01–S21 | 40 |

120 main/note pairs are targets, not a hard slide budget. Semantic splits use suffixes and share the original time; IDs are deck-qualified. Draft first, then add `data-slide-id` attributes to matching slides/articles in a separate **ID-only** commit. Report pre-ID SHA and stripped-file equivalence. No renumbering once assigned.

## Shared notation, assumptions and prerequisite decisions
- Lectures: `ln`, nats throughout, including every worked number. Problem sessions: log₂, bits as in exams. Display the unit choice early; no unannounced base conversion. Binary entropy `h` uses ln in lectures; `h₂` in problems.
- Data law p(x,y) fixed; stochastic encoder `qφ(t|x)` (or `q(t|x)` in finite IB), induced marginal `mφ(t)`, induced label conditional `bφ(y|t)`/`Pφ(Y|T)`, learned classifier `sψ(y|t)`, input-independent reference `r(t)`. Do not use one q for both encoder and classifier. All distributions used by a theorem are defined before the theorem.
- Markov condition Y–X–T means `P(x,y,t)=p(x,y)q(t|x)`. Training can use labels; the fixed encoder gets x, not y, at application time. Do not replace this by Y–T–X unless proving sufficiency.
- L11 `Bβ=I(X;T)−βI(T;Y)`; L12 `Jλ=λI(X;T)−I(T;Y)`, `Lλ=CE+λR_r`. Explain λ=1/β only for β>0; no silent reversal of what “larger beta” means.
- MI/KL/entropy, chain rules, DPI and optimal prediction log-loss: **recall**, not re-prove. RD: recall the objective/role of an externally fixed distortion only. BA: recall its exact gap, not a second proof. Relevance decomposition and rate identity: **derive**. Stationarity: finite fixed alphabet, strictly positive joint/encoder for the presented differentiation; boundary KKT omitted explicitly. Generic continuous VIB identity: required domination/finite-expectation qualifier retained on the theorem, detailed measures in notes.
- Gaussian representation: **state** the sampling mechanism with positive variances and standard-normal reference. Do not claim arbitrary encoders have analytic KL; no closed-form KL or gradient proof required. The complete Gaussian derivations stay in the approved later topic.
- Toy data: E05 is used throughout both lectures, extended only by the explicitly defined independent encoder noise in E12. The finite candidate comparison is not a globally optimal IB curve.

## Baseline content map and reuse decisions
New target folder has only a planned `OUTLINE.md`; no existing target slide IDs. Page numbers below count actual slides in archived source, not note articles. Exact baseline source line locators are in E02/E07/E13/E14.

| Archived source / baseline page and title | New location | Decision |
|---|---|---|
| `backup/08-ib/ib1-foundations.html` p4–9, Central Question / Markov Constraint / IB Lagrangian / DPI | L11 S04–S11 | Adapt around one finite label/nuisance example; keep Markov scope |
| same p22–26, Recall—Rate-Distortion / Key Identity / Proof of Relevance Decomposition / IB=R(D) / Log-Loss | L11 S13–S22 | Reorder before stationarity; qualify endogenous distortion |
| same p11–20, Optimization Setup / Derived Quantities / Optimal Encoder / derivative through Reading the Encoder | L11 S24–S36 | Preserve full derivation; split overloaded derivative; interior stationarity, no global claim |
| same p27–34, information plane / phases / DNN debate bridge | none | Deliberately cut; original remains in backup |
| `backup/08-ib/ib2-deep-learning.html` p20–25, tractability / rate bound / proof / BA / VIB objective / architecture | L12 S04–S35 | Adapt supervised-only, repair E07 errors, expose exact gaps/sign convention |
| same p16–18 generalization theorem, p26 VAE, p28–34 debate | none | Deliberately cut; no prerequisite leakage |
| Midterm26 P3(a–c) | P11 S04–S18 | Historical core; explicit K≥2 and correct solution; E13 |
| Midterm25 P3(a–b) | P12 S04–S16 | Historical core; finite-entropy qualification; E14 |

Design rhythm: the math-heavy graduate exemplar `courses/privacy/lectures/02-generative/diffusion2-ddpm.html` uses named proof steps, local proof-chain recap and self-contained recall. Imitate that rhythm, not its subject matter or unrelated derivation length. DS §§1/2/4/5/6/8/9/10 remain authoritative.

## Request coverage
| Comment | Baseline/request target | Planned IDs / package |
|---|---|---|
| C01–C03, C05–C06 | Rigorous course restructure; important concepts, examples, main proofs at current depth | L11 all/P1; L12 all/P2; selected cuts above |
| C04, C15 | Authentic cumulative historical problems; no forced same-week match | P11 all/P3; P12 all/P4 |
| C07, C10–C11 | Repeated theory–application, less generative emphasis | L11 S06–S10/S22/S35/S38; L12 S04/S16/S19/S24–S35; P1/P2 |
| C08 | Archive 01–08 | Already completed; preserve backup unchanged/P0 |
| C09, C17 | Approved 14-week, six-folder organization | Parent plan-v4; folder5 only/P0 |
| C12–C13 | Compression/OpenAI/TurboQuant | Already approved in folders1–3; no redundant new unit or changes here |
| C14 | Brief diffusion W13–14 | Deferred to held folder6, not imported here |
| C16, C18–C19 | Actual weekly slides and notes, 90/40 authored time | All four decks with paired notes/P0–P4 |
| C20 | Sequential folder completion/commit | Exact baseline and closeout/parent integration gates/P0 |
| C21 | Multiple reviews | Separate substantive and visual passes; up to3 rounds; exact SHA |
| C22–C23 | Limit checkpoint/resume; every commit update | Living job header and parent recovery/reporting procedure |

## Slide-spec conventions
Every row is **must** for the point, required content, qualifiers, evidence, time and acceptance check. Proposed titles and named component choices are **prefer**; slides decides the final wording/layout and semantic splits. Keep one idea/exhibit per slide; mathematical proof chunks are exhibits. Layout choices below are component vocabulary, not markup/CSS instructions.

Notes for **every** row: Message → Explanation → Details/sources, matching its precise claim and qualifiers. Proof notes expand every displayed step and identify assumptions; worked-example notes show all calculations; student-task notes give a staged hint, full answer, likely error and discussion cue. Structural notes may be brief. Anything removed from a main slide lands in the matching note in the same edit. No new optional theory unit in notes. No separate tech file. The per-row note additions below supplement this common requirement.

Structural title/contents/divider/closer rows are exempt from a content “Point:” sentence; all other rows state their point explicitly unless the takeaway title already does. Layouts: `card` for qualified results; `math-block` for derivations; `diagram-flow` for a single mechanism; simple bars/diagrams for illustrative results. No shrunken prose, no boilerplate bullet walls. Student work minutes are actual silent/pair-solving time with solutions revealed only after the work prompt.

## L11 — Information bottleneck (90 minutes)
Argument: labels define relevance → predictive KL measures what compression discards → coupled derivatives produce soft assignment → useful compression need not reconstruct input.
Section budget: opening2; **01 Task-aware compression**22; **02 Relevance loss**24; **03 Encoder self-consistency**34; **04 What compression keeps**8, including closing. Main proof chains remain visible.

| ID | Min | Proposed title / point; required exhibit and main content | Evidence / note additions / acceptance |
|---|---:|---|---|
| S01 | 1 | Information Bottleneck. Title: task-aware representation compression. | E01; notes audience, goals, ln/nats. No week-number cross-reference in title. |
| S02 | 1 | Contents. Four section names above, same order. | E01; note timing; matches all dividers. |
| S03 | 0.5 | 01 Task-aware compression. Divider. | E01; scope: labels, not arbitrary reconstruction. |
| S04 | 2 | Relevance Needs a Task. Point: compression has no task meaning until Y is specified. One input→representation→label diagram with input reconstruction as a contrasting objective, not a second model lecture. | E02/E04; note three meanings of compression (data coding, storage quantization, representation MI). No bitstream-size promise. |
| S05 | 3 | The Encoder Sees the Input. Exhibit factorization p(x,y)q(t\|x), Y–X–T diagram; q cannot depend on current y given x. | E03/E11; note supervised fitting vs fixed-model Markov law. Accept only if training-label use is not prohibited. |
| S06 | 3 | One Useful Bit, One Nuisance. Define independent A,N fair, E~Bern(.1), X=(A,N), Y=A xor E. Original causal/sampling diagram, all independence and .1 noise stated. | E05; note joint table. Audience can reconstruct full law; ln/nats explicit. |
| S07 | 3 | The Label Ignores the Nuisance. Exhibit p(Y=A\|A,N)=.9, independent of N. Two predictive distributions for A=0/1. | E05; note p(Y)=uniform and irreducible label noise. Do not claim A=Y. |
| S08 | 3 | Keeping A Halves the Rate. Compare T=X versus T=A: I(X;T)=ln4 vs ln2; both relevance v=ln2−h(.1). Bar comparison with units and labels. | E05; notes calculate deterministic entropy and relevance. At least one numerical evaluation near formula; no source coding guarantee. |
| S09 | 3 | Two Terms, One Tradeoff. Definition card Bβ=I(X;T)−βI(T;Y), β≥0, fixed p(x,y), free q. Point: penalize input information, reward label information. | E03; note an independent nonconstant T also has zero rate; constant is an example, not unique β=0 optimizer. |
| S10 | 3 | A Can Beat the Constant. Candidate cost comparison for T=X,A,N,constant using E05. Show A vs constant threshold1.883… and that A dominates X for these candidates. | E05; note calculation at a stated β if desired. Required main qualifier: candidate comparison, not global optimum/frontier. Bars or two comparison steps, not a dense numeric table. |
| S11 | 1.5 | Processing Sets the Ceiling. Recall I(T;Y)≤I(X;Y), with Y–X–T. Point: the objective cannot create new label information. | E01/E03; notes distinction from accuracy/generalization. No claim high β forces T=X. |
| S12 | 0.5 | 02 Relevance loss. Divider. | E04. |
| S13 | 2 | Prediction Supplies a Distortion. Recall optimal expected log-loss H(Y\|T), versus H(Y\|X). Exhibit excess log-loss as the loss of label information. | E04/E09; note Bayes predictor, not arbitrary classifier; units nats. |
| S14 | 2 | Compare Predictive Distributions. Define d_q(x,t)=D(p(Y\|x)\|b(Y\|t)) and D_q=E_{X,T}d_q. Point: penalty compares label distributions, not raw coordinates. | E04; notes induced b and zero-weight/support conventions. No distribution is left undefined. |
| S15 | 2 | Relevance Decomposition. Theorem card D_q=I(X;Y)−I(T;Y) under finite Y–X–T. Intuition from predictive loss already established. | E04; note equivalent conditional entropy/MI forms. Scope remains on slide. |
| S16 | 3 | Proof: Expand the Predictive KL. One math-block expands E_{X,T}Σ_y p(y\|x)ln[p(y\|x)/b(y\|t)] into an expectation under p(x,y)q(t\|x). | E04; note why Markov supplies the joint. Acceptance: expectation weights and log-ratio numerator/denominator correct. |
| S17 | 3 | Proof: Collapse Each Average. One proof chunk: numerator expectation =−H(Y\|X); denominator expectation =−H(Y\|T) using marginalization. | E04; notes all finite sums. Does not replace a conditional by an unconditional law. |
| S18 | 2 | Proof: Subtract the Entropies. D_q=H(Y\|T)−H(Y\|X)=I(X;Y)−I(T;Y). Point: constant H(Y) cancels. | E04; notes optional chain-rule I(X;Y\|T) identity. This three-step proof needs no separate recap slide. |
| S19 | 2 | Zero Loss Preserves the Posterior. D_q=0 iff b(Y\|T)=p(Y\|X) for P(X,T)-a.e. pair. Point: sufficiency is for this label task. | E04; note KL zero condition and Y–T–X now follows a.s. No claim of input reconstruction. |
| S20 | 3 | IB Has an RD Form. Substitute relevance identity into Bβ: I(X;T)+βD_q−βI(X;Y). Recall ordinary fixed-distortion RD objective first, then identify the constant. | E04; note constant independent of q. Source reference is not a new coding theorem. |
| S21 | 2 | The Distortion Moves Too. Single dependency diagram q→m,b→d_q. Point: unlike a preassigned squared-error matrix, predictive representatives change with encoder. | E03/E04; note why ordinary fixed-d RD optimum/convergence cannot be copied wholesale. Avoid unqualified “IB equals R(D).” |
| S22 | 2.5 | Nuisance Removal Loses No Relevance. Return to E05: T=A loses zero relevance, T=N or constant loses v. Illustration shows which predictive posterior survives. | E05; note H(Y\|A)=h(.1), H(Y\|N)=ln2. Not a new example or new global optimum claim. |
| S23 | 0.5 | 03 Encoder self-consistency. Divider. | E06. |
| S24 | 2 | Vary Only the Encoder. Optimization setup: finite fixed alphabets, p(x,y)>0, q(t\|x)>0, normalized rows; Bβ plus row multipliers. | E06; note boundary cases not covered by this derivative proof. Fixed/variable/derived roles visibly distinguished. |
| S25 | 2 | Marginals Follow the Encoder. Exhibit m(t)=Σp(x)q(t\|x), a(y,t)=Σp(x,y)q(t\|x), b=a/m. | E06; notes choose notation consistently. Never differentiate while holding these fixed. |
| S26 | 2 | Interior Stationarity Gives Soft Assignment. Qualified theorem card q(t\|x)=m(t)e^(−βd_q(x,t))/Z(x). Point: necessary stationary form, self-consistent, not a global optimality certificate. | E06; normalization written or explicitly defined here. Full finite/positive assumptions retained; notes equality is implicit. |
| S27 | 1 | Derivation: Four Dependencies. Proof-outline exhibit: differentiate rate → differentiate relevance → impose normalization → isolate predictive KL and normalize. | E06; note each named phase; justified because following proof has 5+ substantive steps. |
| S28 | 4 | Proof: Differentiate the Rate. Expand I as encoder and marginal terms; derivative p(x)ln(q/m), with cancelling +1 contributions shown. | E06; notes full derivative. Do not say m is fixed or hand-wave the cancellation. |
| S29 | 4 | Proof: Differentiate the Relevance. Use a(y,t),m(t) and fixed p(y); obtain p(x)Σ_y p(y\|x)ln[b(y\|t)/p(y)]. One derivation chunk; split if dense. | E06; notes explicit derivative of a and m, including cancellation. Match row-constraint convention; no sign error. |
| S30 | 3 | Proof: Enforce Row Normalization. Stationarity ln(q/m)−βΣp(y\|x)ln(b/p(y))+c(x)=0 after dividing by positive p(x). | E06; note multiplier sign definition arbitrary but consistent. q and m refer to the same encoder. |
| S31 | 4 | Proof: Isolate the Predictive KL. Split Σp(y\|x)ln(b/p(y)) into D(p(Y\|x)\|p(Y))−d_q(x,t). First term depends only on x. | E06; notes add/subtract ln p(y\|x); the x-only term goes into multiplier, not into d_q. |
| S32 | 3 | Proof: Normalize the Exponential. Derive q∝m e^(−βd_q), then Z(x)=Σ_t m(t)e^(−βd_q). | E06; notes denominator must be recomputed per x. Check probabilities sum to1; negative exponent penalizes high cost. |
| S33 | 3 | Three Coupled Distributions. One cycle exhibit: encoder Gibbs form, induced m, induced label conditional b. Point: one equation alone is not the solution. | E03/E06; notes conditional mixture weights p(x)q/m. No full algorithm/convergence theorem. |
| S34 | 1 | Proof Recap: Keep the Dependencies. Local chain from q through m,a,b derivatives to predictive KL to normalized q. | E06; note all steps summarized once, not a global closing summary. |
| S35 | 3 | Similar Predictions Share a Cluster. Read the odds q(t1\|x)/q(t0\|x)=(m1/m0)exp[−β(d1−d0)]. Point: prior mass and predictive mismatch jointly control assignment. | E06; notes use the same two-label toy if a numeric check is desired; do not introduce unexplained data or assume one update is stationary. |
| S36 | 1.5 | A Fixed Point Is Not a Certificate. One dependency/optimization exhibit distinguishing normalized update, self-consistent stationary point and global minimizer. | E03/E06; note nonconvexity, initialization and boundary exclusions only as limitations, not an added optimization unit. |
| S37 | 0.5 | 04 What compression keeps. Divider. | E04/E05. |
| S38 | 3.5 | Label Prediction Need Not Reconstruct X. Same toy: A preserves label posterior while N cannot be recovered from A. One comparison diagram, irreducible label noise still .1. | E05; note task-specific representation compression vs physical storage. Application conclusion, not a new VAE section. |
| S39 | 3 | Task, Distortion, Encoder. One global synthesis chain: chosen labels→predictive-KL loss→coupled soft assignment. Mention the finite stationarity scope, not a claim of universal learning success. | E03–E06; notes explain how a tractable classifier objective must approximate unknown induced laws. No separate closing summary after this. |
| S40 | 1 | Questions. Closer. | E01; instructor notes checks for understanding, not extra mandatory material. |

## L12 — Supervised variational IB (90 minutes)
Argument: replace inaccessible induced laws by explicit model distributions → prove the rate bound and recall the prediction gap → combine them into a supervised loss → show what training estimates and what it cannot guarantee.
Section budget: opening2; **01 A supervised bottleneck**14; **02 Two tractable bounds**24; **03 The supervised objective**25; **04 A stochastic classifier**25, including synthesis/closer. No BA re-proof, no Gaussian KL or pathwise-gradient derivation.

| ID | Min | Proposed title / point; required exhibit and main content | Evidence / note additions / acceptance |
|---|---:|---|---|
| S01 | 1 | Supervised Variational IB. Title: a classifier trained through a stochastic representation. | E01/E07; notes audience/goals and ln/nats. |
| S02 | 1 | Contents. Four section names above. | E01; note exact timings; matches dividers. |
| S03 | 0.5 | 01 A supervised bottleneck. Divider. | E07. |
| S04 | 2 | Learn a Predictive Compression. Generic x→qφ→t→sψ→label prediction diagram; learning balances prediction and retained input information. | E07/E11; note no input reconstruction target. Method idea before formulas. |
| S05 | 2 | Fix the Law Before Bounding. Define Pφ(x,y,t)=p(x,y)qφ(t\|x), mφ, bφ. Point: identities concern one fixed encoder and data law. | E08–E11; note trained parameters may use labels; do not feed y into q at prediction time. |
| S06 | 2 | Two Induced Laws Are Hard. Exhibit rate needing mφ(t), relevance needing bφ(y\|t); reference r and classifier sψ supply tractable substitutes. | E07; note “typically hard for neural models,” not “all continuous MI is intractable.” |
| S07 | 3 | Put the Weight on Rate. Show Bβ/β=Jλ=λI(X;T)−I(T;Y), λ=1/β for β>0. | E10; note β=0 and λ=0 endpoints not reciprocal finite points. Sign/optimization direction explicit. |
| S08 | 2 | A Larger Weight Penalizes Rate. One term-weight diagram for minimizing Jλ. Point: larger λ increases the rate penalty; no promise every SGD iterate has smaller measured rate. | E10; notes global optimal-tradeoff intuition vs finite training. No flipped β wording. |
| S09 | 2.5 | Add Noise to the Useful Bit. Recall E05 data in a compact card, define independent B~Bern(.2), T=A xor B. Point: one stochastic encoder creates both prediction uncertainty and information reduction. | E12; note δ=.26, m uniform; all fresh random-variable independence specified. |
| S10 | 0.5 | 02 Two tractable bounds. Divider. | E08/E09. |
| S11 | 2 | Replace the Unknown Marginal. Intuition diagram qφ(T\|x) compared with shared reference r(T). Point: any mismatch of r to the aggregate costs extra. | E08; note r independent of input; no per-input reference. |
| S12 | 3 | Rate Bound With Its Gap. Theorem R_r=E_X D(qφ\|r)=Iφ(X;T)+D(mφ\|r)≥Iφ(X;T). | E08; main domination/finite-expectation scope, notes full measure/zero conventions. Equality as laws, not pointwise values on null sets. |
| S13 | 3 | Proof: Split the Log Ratio. ln(qφ/r)=ln(qφ/mφ)+ln(mφ/r), averaged under p(x)qφ(t\|x). | E08; notes identify first expectation as MI. No division on unsupported outcomes. |
| S14 | 3 | Proof: Collapse the Marginal. Average the second term using mφ(t)=E_Xqφ(t\|X), yielding D(mφ\|r). | E08; notes sum/integral version. The mixture, not average of logs, supplies the marginal. |
| S15 | 2 | Tightness Means Matching the Aggregate. Point: R_r is tight iff r=mφ; the individual encoder conditionals need not equal r. | E08; one distribution-role diagram, note if every conditional equals r then rate0 but that is a different stronger condition. |
| S16 | 3 | Reference Mismatch Inflates Rate. E12 bars: true rate .192745 vs R_r .336586, difference .143841; r(1)=.75, m uniform. | E12; note exact enumeration and rounded numbers. Units nats; not a training result. |
| S17 | 2 | The Reference Must Be Shared. Counter-choice r(t\|x)=qφ(t\|x) would make penalty0 while toy MI positive; it is not the theorem's r(t). | E08/E12; note reference parameters can be learned globally; dependence on individual x breaks this identity. |
| S18 | 3 | Recall: Prediction Leaves a KL Gap. C=Hφ(Y\|T)+Gψ and Iφ(T;Y)≥H(Y)−C; define Gψ, predictor sψ and equality a.s. | E09; note BA already proved, do not re-prove. Finite-loss and population scope explicit. |
| S19 | 2.5 | The Best Predictor Still Has Noise. E12: Bayes probability of Y=T is .74, optimal CE h(.26)=.573057; predictor .6 gives CE .616247. | E12; note posterior derivation and .043190 prediction gap. Clearly distinguish intrinsic uncertainty from model mismatch. |
| S20 | 0.5 | 03 The supervised objective. Divider. | E10. |
| S21 | 3 | Combine Bounds With Correct Signs. R_r upper-bounds rate; H(Y)−C lower-bounds relevance. Derive Jλ≤C+λR_r−H(Y) for λ≥0. | E10; note the minus-relevance sign reverses its inequality; H(Y) fixed. |
| S22 | 4 | Two Gaps Explain the Surrogate. Exact identity Lλ=Jλ+H(Y)+Gψ+λD(mφ\|r), Lλ=C+λR_r. | E10; note λ>0 tightness needs both gaps, λ=0 only Gψ. Split if necessary; no claim of lower bound on J. |
| S23 | 2 | Minimizing an Upper Bound Is Indirect. Point: changes in gaps can change Lλ without changing the true IB objective. One nested-gap or additive-term diagram. | E10/E12; note surrogate minimization useful, not equivalence for restricted variational families. |
| S24 | 3 | The Toy Separates All Terms. At λ=.5 show Lλ=.784539, Jλ+H(Y)=.669429, total gap .115110; additive gap visualization distinguishes .043190 from .071921. | E12; notes exact numbers and independent check. No unsupported “training improvement” claim. |
| S25 | 2 | Better Approximations Need Not Compress More. Fix qφ; change r to uniform and predictor accuracy to .74. Gaps close, while true I(X;T),I(T;Y) stay fixed. | E12; note sequential changes vs joint change. A toy comparative exhibit, not an optimized curve. |
| S26 | 2 | Zero Weight Removes the Rate Penalty. λ=0 gives ordinary expected stochastic-classifier log-loss; positive λ adds KL-to-reference. | E10; note no limit claim that λ→∞ must choose one specific constant code. |
| S27 | 3 | The Supervised VIB Loss. Definition: E_{p(x,y)}E_{qφ(t\|x)}[−ln sψ(y\|t)]+λE_XD(qφ\|r), minimize over φ,ψ (and optionally a shared reference family). | E07/E10; note predictor and encoder parameters, r choice. Explicitly nonnegative rate penalty, not archive's sign error. |
| S28 | 3 | Data Replace the Outer Expectation. Empirical objective N⁻¹Σ_i [E_q(−ln sψ(y_i\|T))+λD(qφ(T\|x_i)\|r)]. | E07/E11; note a minibatch estimates this empirical objective; population substitution is an approximation, not an identity about unseen data. |
| S29 | 2.5 | Samples Replace the Inner Expectation. At fixed parameters, sample t_i~qφ(.\|x_i); show one-sample log-loss estimator and expected value. | E11; note independent draws for stated unbiasedness; do not claim a realization is an information bound or guaranteed descent. |
| S30 | 0.5 | 04 A stochastic classifier. Divider. | E11. |
| S31 | 4 | A Gaussian Encoder Samples Features. Define qφ=N(μφ,diag σ²φ), σ>0, r=N(0,I); t=μφ+σφ⊙ε, ε~N(0,I). | E11; note sampling identity only. Distinguish diagonal vector variance from isotropic scalar; no Gaussian KL/gradient proof. |
| S32 | 4 | Two Loss Paths Train One Encoder. Original computational diagram: x→μ,σ→sampled t→classifier→CE; qφ and shared r→KL. y joins CE only; λ weights KL. | E07/E11; note gradients conceptually flow from both losses, fixed-noise sampling mechanism stated, not an unproved universal gradient theorem. All arrow inputs labelled. |
| S33 | 4 | What the Optimizer Actually Sees. One training-step exhibit: minibatch→encoder samples→CE and KL→weighted loss→parameter update. Point: it sees a sample surrogate, not the true two MI values. | E11; note analytic KL available for the specified Gaussian pair only; closed form not required here. No optimizer catalogue or generalization theorem. |
| S34 | 4 | Prediction Averages Over the Code. Predictive distribution for fixed x is E_{qφ} sψ(y\|T), approximated by sampled average. Point: mean-feature prediction is not generally the same expectation. | E11; notes optional finite-toy averaging, no assumed Gaussian linearity of the classifier. Clearly separate averaging probabilities from averaging logits. |
| S35 | 2.5 | Dimension Is Not Information. Single caution exhibit: continuous X and T=X can have infinite MI; discrete deterministic T has I(X;T)=H(T). | E01/E11; notes ordinary differential entropy is not a universal replacement. Keep scope narrow; no information-plane debate or singular-measure proof. |
| S36 | 2 | Predict Labels, Not Inputs. One target comparison: supervised loss predicts y; input reconstruction would be a different objective. | E07/E11; note no need to call this a VAE or introduce ELBO. |
| S37 | 3 | Rate, Prediction, Two Gaps. One closing synthesis: two tractable distributions yield a supervised objective, with reference mismatch and predictor mismatch. | E08–E11; note fixed population law vs empirical training. One global recap only. |
| S38 | 1 | Questions. Closer. | E01; note conceptual checks; no additional required lecture material. |

## P11 — JS divergence as information (40 minutes)
Historical core: Midterm 2026 P3(a–c), not newly invented homework. E13 gives original lines and corrections. Logs base2/bits. Three sections: **01 Mixture sampling**8.5, **02 Label information**14.5, **03 Maximum and meaning**16; opening1. Includes **11 minutes student solving** (S06 2, S09 5, S15 4). Rest is setup/hints/solution discussion, not 40 minutes of instructor monologue.

| ID | Min | Proposed title / point; required exhibit and main content | Evidence / note additions / acceptance |
|---|---:|---|---|
| S01 | 0.5 | JS Divergence as Information. Title; cumulative historical session. | E13; note exam/source, selected parts, bits. |
| S02 | 0.5 | Contents. Mixture sampling → label information → maximum and meaning. | E13; note work/discussion timing. |
| S03 | 0.5 | 01 Mixture sampling. Divider. | E13. |
| S04 | 2 | A Label Chooses a Distribution. Original setup P,Q on {1,…,K}, Z~Bern(.5), X\|Z=1~P, X\|Z=0~Q. Diagram follows sampling order Z→X. | E13; note original notation preserved. No assumption P,Q positive or disjoint. |
| S05 | 2 | The Symmetric Divergence. Supply R=(P+Q)/2, JS=.5D(P\|R)+.5D(Q\|R) as in original problem. | E13; note JS not claimed to be a metric. Zero terms handled by standard conventions. |
| S06 | 2 | Part (a): Find the Mixture. Student work: compute p_X using total probability; original task visible without answer. | E13; notes hint then full solution. Two genuine solving minutes. |
| S07 | 2 | The Marginal Is R. Solution p_X(i)=.5P(i)+.5Q(i). Point: the unconditional observation forgets which component was selected. | E13; note p_X=R does not imply independence from Z. |
| S08 | 0.5 | 02 Label information. Divider. | E13. |
| S09 | 5 | Part (b): Identify the Information. Student work: express JS in terms of I(X;Z), with the mixture law restated. | E13; notes hint “condition the MI log ratio on Z,” staged only after effort. No answer on prompt. |
| S10 | 3 | Proof: Write the Joint Ratio. Substitute p(x,z)=p(z)p(x\|z), p_X=R into I(X;Z)=Σp(x,z)log₂[p(x,z)/(p_Xp_Z)]. | E13; note conditional-KL shorthand must include expectation. |
| S11 | 3 | Proof: Average the Two KLs. Split z=1/0 to obtain .5D(P\|R)+.5D(Q\|R)=JS. | E13; note positive sign on both terms. No copied archive sign error. |
| S12 | 2 | The Entropy Form Agrees. Alternative check H(R)−[H(P)+H(Q)]/2=I(X;Z). Point: entropy of mixture exceeds average component entropy by label information. | E13; notes finite alphabets; enough algebra to check, not a separate theorem unit. |
| S13 | 1 | Mixture Does Not Mean Independence. Show P=Q implies no label information; different components generally leak component identity. | E13; notes no claim observations perfectly identify labels whenever P≠Q. |
| S14 | 0.5 | 03 Maximum and meaning. Divider. | E13. |
| S15 | 4 | Part (c): Find the Maximum. Student work: upper bound and attaining example. Explicit K≥2 classroom assumption; original omitted this edge case. | E13; notes hint H(Z), then require a construction. Four solving minutes. |
| S16 | 2 | One Binary Label Gives One Bit. JS=I(X;Z)=H(Z)−H(Z\|X)≤1 bit. | E13; notes no log K bound substitution. Fair-label assumption visible. |
| S17 | 2 | Disjoint Supports Attain the Bound. P point mass at1, Q at2 gives H(Z\|X)=0 and JS=1. | E13; note equality iff supports disjoint for this fair mixture (up to zero mass). K≥2 essential. |
| S18 | 1.5 | The Endpoints Have Conditions. Identical laws give0; disjoint supports give1; K=1 permits only0. One endpoint exhibit. | E13; notes attainable extrema, not only bounds. No metric claim. |
| S19 | 3 | Partial Overlap Leaves Uncertainty. Labelled **instructor illustration** P=(.75,.25), Q=(.25,.75): posterior label probability .75 or .25, JS=.188722 bits. | E13; notes Bayes accuracy .75 only for this toy; not another exam subpart or universal mapping from MI to accuracy. |
| S20 | 2 | Divergence Can Encode a Task. Single synthesis chain: latent label→mixture observation→remaining label uncertainty→JS. | E13; note cumulative connection to predictive representation, not GAN. One global summary. |
| S21 | 1 | Questions. Closer. | E13; notes source attribution and common errors. |

## P12 — Processing and representations (40 minutes)
Historical core: Midterm 2025 P3(a–b), explicitly exclude parts(c–d). Finite alphabets/entropies; log₂/bits. Sections **01 Processing both variables**14; **02 Shared deterministic information**15; **03 When equality holds**10, opening1. Includes **10 minutes student solving** (S06 and S13 five each). Equality examples are labelled instructor illustrations, not additional historical questions.

| ID | Min | Proposed title / point; required exhibit and main content | Evidence / note additions / acceptance |
|---|---:|---|---|
| S01 | 0.5 | Processing and Representations. Title, cumulative historical session. | E14; note source/parts, finite-entropy assumption and bits. |
| S02 | 0.5 | Contents. Three section names above. | E14; note timings. |
| S03 | 0.5 | 01 Processing both variables. Divider. | E14. |
| S04 | 2 | Part (a): Process Both Sides. State original Y1=F(X1), Y2=G(X2); prove I(X1;X2)≥I(Y1;Y2). | E14; note functions deterministic; X1,X2 need not be independent. |
| S05 | 1.5 | Recall: One Processing Step. Self-contained DPI fact for a Markov chain, with correct direction. Exhibit separates processing X1 and X2. | E01/E14; note no new proof of DPI required. |
| S06 | 5 | Find a Two-Step Chain. Student work on part(a), functions and goal visible; no prefilled inequality chain. | E14; notes staged hint and alternate conditional-entropy proof. Five solving minutes. |
| S07 | 2 | Proof: Process the First Variable. I(X1;X2)≥I(Y1;X2), because Y1=F(X1). | E14; note Markov X2–X1–Y1; no assertion X1→Y1→X2. |
| S08 | 2 | Proof: Process the Second Variable. I(Y1;X2)≥I(Y1;Y2), because Y2=G(X2). | E14; note combine with first line; two-step proof needs no redundant local recap. |
| S09 | 1 | Independence Was Never Required. Point: deterministic processing gives the inequalities for any joint law. A dependency diagram shows joint source, two local functions. | E14; note MI may become0 but source independence is not an assumption. |
| S10 | 0.5 | 02 Shared deterministic information. Divider. | E14. |
| S11 | 2 | Part (b): A Shared Function. State X0=F(X1)=G(X2), X12=R(X1,X2), target H(X12)+H(X0)≤H(X1)+H(X2). | E14; note all hypotheses; avoid hiding X12's deterministic dependence. |
| S12 | 1.5 | Two Functions, Different Roles. Diagram: each source individually determines X0; the pair determines X12. | E14; notes X0 not necessarily the “maximum common part.” No independence assumption. |
| S13 | 5 | Combine Two Upper Bounds. Student work on part(b); visible assumptions and target, no solution. | E14; notes hint one bound for H(X12), one for H(X0). Five solving minutes. |
| S14 | 2 | Proof: The Pair Bounds X12. Determinism gives H(X12)≤H(X1,X2). | E14; note chain-rule justification; does not infer X12 can reconstruct the pair. |
| S15 | 2 | Proof: Shared Information Bounds X0. Apply part(a) with both outputs X0: I(X1;X2)≥I(X0;X0)=H(X0). | E14; note identical output is what permits H(X0), not independence or arbitrary equal entropies. |
| S16 | 2 | Proof: Add and Cancel. Add previous bounds and use H(X1,X2)+I(X1;X2)=H(X1)+H(X2). | E14; notes complete solution; do not import the excluded Ruzsa extension. |
| S17 | 0.5 | 03 When equality holds. Divider. | E14. |
| S18 | 3.5 | A Shared Bit Attains Equality. Labelled instructor illustration: independent fair U,V,W; X1=(U,V), X2=(U,W), X0=U, X12=(U,V,W), then3+1=2+2 bits. | E14; notes verify all required functions and entropies. One shared-bit diagram, not an invented historical part. |
| S19 | 3 | Discarding the Shared Bit Makes It Strict. Same source, X12=(V,W), then2+1<2+2. Point: the pair's processed output can discard information. | E14; notes optional exact gap H(X1,X2\|X12)+I(X1;X2\|X0), not required new theorem. Explicitly keep X0=U unchanged. |
| S20 | 2.5 | Functions Limit Retained Information. One global synthesis connects two-sided processing and entropy inequality to representations. | E14; note deterministic facts are not a guarantee of useful labels or generalization. |
| S21 | 0.5 | Questions. Closer. | E14; note source/part references and troubleshooting. |

## Shared surfaces and scope boundary
P0 integrates Contents/dividers/titles/time totals, consistent notation, references, exact page-to-ID maps, and paired-note order after packages merge. Introduce short, self-contained Recall cards wherever needed; no on-slide “next week,” “as we saw,” or filename pointers. Notes/outlines may link to precise established proofs.

Authorized edits beyond new target-folder content are only `courses/infotheory/lectures/OUTLINE.md` and root `OUTLINE.md` entries needed for this folder's status, counts, topic/proof lookup and links. **Also correct the series W9–W10 status from “in review” to approved at339d04a / closeout5cfbecf.** Earlier leaf outlines and teaching content remain unchanged. Recompute section ranges from actual slide starts; section Location points to slide element, not its comment. Counts agree in every required outline slot; spot-check theorem pointers, not just file existence.

Preserve `backup/`, canonical `notes/`, `exam/`, `overleaf/`, `reference/`, shared scripts, and approved folders1–4. No content for folder6, no final course PR yet. If a scope/proof/time issue cannot be fixed by semantic splits or moving secondary detail to notes, report it before inventing a new unit or deleting a required proof.

Record copies: copy the completed child job/requests/evidence/plan unchanged into `log/2026-12-22-infotheory-w11-w12/`. Refresh parent living `job.md`/`evidence.md` and W9–W10 living `job.md` with this first authorized build record. Reviewer `research/` scratch is not a deliverable and must not be copied. Do not modify earlier frozen reports/plans. Each commit gets a one-line SHA/status pointer for C23 reporting.

## Acceptance and review work order
1. **Request/content pass:** all C01–C23 accounted for; narrow/deep scope; proof statements keep assumptions, signs, support and finite/interior qualifications; historical tasks and complete solutions trace to the original files. No false global IB certificate, arbitrary-r input dependence, universal analytic Gaussian KL, or empirical-to-population guarantee.
2. **Numerical checks:** executor creates/runs all four specified check scripts; record exact command and results. Include toy quantities, actual exhibited numbers, entropy/MI/gap identities, finite directional-derivative test, normalized Gibbs form, maximum/equality/degenerate historical cases. Tests must catch a deliberately flipped sign or swapped label before relying on them. These checks supplement, not replace, proof review.
3. **Teaching time:** L11=90, L12=90, P11=40, P12=40. Record per-slide times in notes/metadata and section sums in outlines. Student solving11/10 minutes. No mandatory material hidden in headroom. Any split preserves section total unless approved otherwise.
4. **Render/usability pass:** inspect **every main page** at final presentation size and paired notes. Check every equation and all plot labels, diagrams/arrow direction, title wraps, footer/cite clearance, numerical columns, source lines, navigation and print. Narrow notes near430 viewport must account for scrollbar-reduced content width; zero horizontal overflow/scrollers in any math/article. KaTeX error count zero; no type shrinking to fit. Lint results alone do not approve visual quality.
5. **Notes:** one complete article per main slide in matching order and IDs, Message/Explanation/Details consistent with the displayed claim and source. Necessary assumptions and answers remain on slides, not buried only in notes. Explicit exam attribution and “instructor illustration” labels in both layers.
6. **Exact review handoff:** `work-r1.md` gives branch/head/pre-ID/ID-only SHAs, per-package work, ID/page map including splits, all deviations, unresolved plan/source issues and checks/render pages read. Push before the pointer. slides-review performs substantive and visual passes; changed slides/neighbours only in later rounds. At most3 rounds; blockers at the limit escalate to Albert.
7. **Closeout/integration:** after exact-SHA approval, copy final review/living child records in a pushed **child-log-only** closeout. Do not refresh parent records in that closeout. Await closeout verification, then separate exact parent-FF authorization and verification. Only then folder6 may be released. No child PR, main push, force push, branch deletion, or merge.
8. **Limit handling:** a real Codex/Claude usage limit triggers exact checkpoint and five-hour delayed recovery per parent plan-v4. A network hiccup is not automatically a model limit. No timer without an actual event.
