# Folder 3 work order — version 2

## Changes since plan-v1
- Round 1 review of **727c93540b2f964679e8a832df4bdc1faba980eb** found an ambiguity in L08 S36 and a missing moment hypothesis in the general scalar section. This version makes both precise (E17); the planner owns these clarifications.
- L08 S36 now teaches fixed deterministic simplex weights and explicitly separates unconditional unbiasedness from conditioning on shared quantization randomness. Its 2-minute allocation is unchanged.
- L07 S19–S24's squared-error optimization is scoped to finite second moment, with positive-mass cells for centroid updates. Definitions may still be given more generally; no extra theory is added.
- Baseline, audience, argument, packages, exclusions and every 90/40-minute total remain unchanged. The child branch already exists: continue it from the reviewed commit, **do not recreate/reset it**. Existing splits reported in work-r1 remain valid. Additional semantic splits required by review-r1 use suffix IDs and share the original row's time.
- Evidence E16–E18 correct source locators and record accepted classroom calculations. Albert's C23 reporting cadence is operational: send slides-review a SHA/status pointer after each new commit and immediately on a real limit hit. Approval and sequential-folder gates are unchanged.

## Original work-order scope, with corrected specifications

## Summary and authorization
**Finite precision creates a distribution-dependent bit/error tradeoff. Differential entropy identifies the continuous quantities; RD bounds what any long code can achieve; scalar quantizers turn that benchmark into a design; rotation and residual sketches adapt the design to attention.** Each lecture contains its own theory/application pair.

- Job/branch: `2026-12-22-infotheory-w05-w08`; frozen baseline **cf4797afc765a9642abb597353da32d24d188d1a**. Parent local/origin/GitHub refs all verified at this approved W4 closeout. The existing child branch began there; continue it, not moving main.
- Parent `../2026-12-22-infotheory-14week-refactor/plan-v4.md` governs. Albert approved stages 1–3 and sequential implementation through C14–C22. This is stage 4, not a new syllabus proposal.
- Size **large**, rigorous master's teaching. Prerequisites: elementary probability/calculus/linear algebra/Gaussians; the already-taught finite entropy/KL/MI/CMI/chain/DPI and IID WLLN/AEP. Recall before reuse.
- Release **folder 3 only**. Four lectures at **90 minutes each**, four sessions at **40 minutes each**, with notes. Scheduled 120/60-minute slots retain 30/20 minutes of headroom; no extra mandatory material in it.
- Cutoff: existing course material and the already-selected published ICLR 2026 TurboQuant version, checked 2026-12-22. No new literature/benchmark collection.
- Keep main proofs; trim other branches: no EPI/capacity/water-filling/I-MMSE; no Laplacian/pruning/CROM, lattice/QUIP/LDLQ unit, standalone JL-concentration/Yao-lower-bound proof or full-network accuracy theorem. Gaussian operational coding and TurboQuant's general MSE theorem stay at explicitly stated/theorem-outline depth; do not manufacture finite-dimensional proofs from approximations.

## Files and package ownership
All active paths below are under `courses/infotheory/lectures/03-lossy-quantization/`.

| Package | Files it owns | Dependencies |
|---|---|---|
| P0 | Folder scaffold, leaf OUTLINE, shared root/course/lecture outlines, integration and ID mapping | baseline; merge package drafts before touching shared surfaces |
| P1 | `lecture05-continuous-quantization.html`, paired `-note.html`, `checks/check-continuous.py`, its local assets | approved finite-information prerequisites |
| P2 | `lecture06-rate-distortion.html`, paired note, `checks/check-rd.py`, its assets | W4 finite MI; P1 notation only, not continuous coding theory |
| P3 | `lecture07-gaussian-scalar.html`, paired note, `checks/check-quantizers.py`, its assets | P1 MaxEnt/continuous MI; P2 RD definition and converse structure |
| P4 | `lecture08-turboquant.html`, paired note, `checks/check-turboquant.py`, its assets/provenance | P3 scalar conditions/one-bit anchor; E11–E13 source audit |
| P5 | `problems05-mi-bottleneck.html`, `problems06-continuous-maxent.html`, paired notes, `checks/check-problems56.py` | W4 approved lecture; P1 lecture respectively |
| P6 | `problems07-rate-distortion.html`, `problems08-gaussian-pair.html`, paired notes, `checks/check-problems78.py` | P2 and P3 respectively |

### Initial deck targets and owned ID ranges
Counts are planning targets, not a cap. Splits preserve these time totals and are reported with an ID/page map. Each range includes the matching note articles.

| Deck stem | Package | Initial IDs / pages | Authored minutes |
|---|---|---|---:|
| `lecture05-continuous-quantization` | P1 | S01–S40 / 40 | 90 |
| `lecture06-rate-distortion` | P2 | S01–S43 / 43 | 90 |
| `lecture07-gaussian-scalar` | P3 | S01–S39 / 39 | 90 |
| `lecture08-turboquant` | P4 | S01–S42 / 42 | 90 |
| `problems05-mi-bottleneck` | P5 | S01–S18 / 18 | 40 |
| `problems06-continuous-maxent` | P5 | S01–S19 / 19 | 40 |
| `problems07-rate-distortion` | P6 | S01–S19 / 19 | 40 |
| `problems08-gaussian-pair` | P6 | S01–S23 / 23 | 40 |

Each package owns its entire listed decks/notes; no worker concurrently edits another package's file. slides may split packages into disjoint slide ranges/notes if useful and integrates shared surfaces itself. Checks are new **local** implementation files authored by slides, not changes to shared scripts. Assets must have distinct filenames and source provenance. No separate tech supplement.

Only status/pointer updates in folder 2 OUTLINE are allowed outside the new folder, plus relevant root/course/lecture outlines and job logs. Folders 1–2 teaching HTML/assets, all archived originals, canonical `notes/`, `exam/`, `overleaf/`, `reference/` and repository scripts remain unchanged. Refresh the parent living records and completed W4 job header in the initial build record; do not alter frozen old plans/reviews.

## Baseline map and reuse decisions
Target folder is an OUTLINE-only stub: no active deck pages or existing IDs. Archived paths below are prefixed `courses/infotheory/lectures/backup/`; page/line references are pinned to the baseline, not moving working files.

| Source | Baseline location | Active reuse / cut |
|---|---|---|
| `03-diffentropy/diffentropy1-foundations.html` | p4–9 lines70–149, p11–12 lines157–180, p18–25 lines233–320 | resolution, definition, uniform/Gaussian, scaling; omit distribution catalogue |
| same | p28–38 lines341–452 | conditional h/KL/MI with existence qualifications; one additive-noise example instead of Gaussian catalogue |
| `03-diffentropy/diffentropy2-maxent-gaussian.html` | p11–16 lines142–198 | Gaussian MaxEnt and KL proof; no EPI/general exponential-family calculus |
| `03-diffentropy/diffentropy3-mi-awgn.html` | continuous-MI examples lines71–129 | additive Gaussian observation only; no capacity interpretation |
| `04-lossy/lossy1-foundations.html` | p4–7 lines121–183; p32–44 lines757–919 | distortion/code/test-channel definitions, theorem and full converse; add elementary selector proof before convexity is used |
| same | p45–53 lines920–1088; p56–59 lines1117–1159 | fair-binary worked law and random coding; repair conditional matching/failure logic per E06; cut long 24-codeword dump and wrong-marginal/Sanov detour |
| same | p10–25 lines208–576 | scalar conditions and selected Lloyd iteration; move into L7 after the Gaussian RD benchmark; recompute rounded costs |
| `04-lossy/lossy2-gaussian-laplacian.html` | p6–15 lines144–313 | Gaussian information RD, backward channel, normalized benchmark; explicitly remove finite-nearest-codeword/exact-independent-noise equivalence |
| `04-lossy/lossy3-lattice-quip.html` | lines496–539 | only one scalar-output linear-layer error identity; no lattice/LDLQ optimization |
| `04-lossy/lossy4-turboquant.html` | p3–6 lines121–194; p8–19 lines202–614 | KV motivation, rotation, MSE mechanism, scoped theorem; repair Gaussian/iid/pointwise statements |
| same | p23–24 lines640–682; p30–34 lines731–816 | exact finite-d mean-shrinkage distinction, QJL proof, residual correction with iterated expectation |
| same | p36–40 lines824–898 | attention mechanism only, with refreshed published-source/result qualifications; no generic “within noise” quality statement |
| `04-lossy/lossy4-turboquant.html` | p20–21 lower-bound detour, p26–29 general JL sequence | omit from required core; preserve archive |
| `notes/section/Differential_entropy.tex`, `Lossy_compression.tex`, `turboquant.tex` | source notes; E02–E12 give exact claims | consult, do not edit; local/archive statement does not override the source audit |
| M26 P1(1–2); F26 P1(a–c); F24 P1/P3; F26 P2(a–c) | E14 exact question/solution locators | four cumulative 40-minute sessions; no invented homework provenance |

## Notation, proof depth and acceptance defaults
- Rates/entropy are base 2 bits except **problems06**, whose original question explicitly uses natural logs/nats. Its opening labels the switch; any conversion says divide by ln 2. Continuous formulas keep log2e factors. Index cardinality M and random message J are different symbols.
- L5: X continuous scalar, Z noisy observation. L6: X source, Xhat reproduction, d(x,xhat) distortion; R_I and R_op until theorem identifies them. L7: scalar Gaussian σ²; cell boundaries τ, representatives c, bit-width b; input activation a and weight error e. L8: fixed unit vector x, dimension d, random orthogonal Π, query v, Gaussian sketch S; original norms and residual scale γ are side information.
- Initial slide IDs restart at S01 **within each deck**, never renumber after assignment; paired note IDs match. Add IDs to completed initial drafts in a separate attribute-only commit. Split S07→S07a/S07b and map old/new pages. Counts/layouts below are targets; time/scope/required proofs are not optional.
- Every row's content is **must** unless explicitly labelled prefer; layout is **slides decides** among DS components. Default: title-slide/Contents/numbered section-slide/end-slide where named; card for a theorem; math-block for one proof step; diagram-flow or plot for an application. A calculation/diagram is an exhibit, not permission to stack a table, proof and highlight.
- Each content row states its point. Main retains hypotheses, direct answers and cited empirical scope. Notes contain message→explanation→details/sources, expanded proof/calculation, zero/support/boundary cases, diagram meaning, and per-slide time/elapsed time. A moved fact must actually be in its note. Notes work at the required narrow-note viewport without horizontal math scrolling. Structural notes can be brief.
- A proof with 4+ logical steps has setup/route, meaningful step slides and one labelled-chain recap; the main recap obeys the three-row-plus-one-line math budget. Short proofs do not gain empty outline/recap pages. One global closing synthesis only.
- Primary figure/table citations use the published author order **Zandieh et al., ICLR 2026**, precise figure/table and crop/re-render description. Main figures have readable keys/axes; source panels may split for readability, never shrink essential labels. Generated figures carry exact input/setup and local regeneration path in notes/OUTLINE.

## Lecture05 — Continuous Information and Quantization
Sections: **Resolution and Units → Continuous Information → Gaussian Maximum Entropy**. Point: precision, dependence and variance are different constraints on stored real-valued quantities.

| ID | Proposed title / point | Main content and exhibit | E | Min | Acceptance and note detail |
|---|---|---|---|---:|---|
| S01 | Continuous Information and Quantization | Title: finite precision, not exact-real bit counts | E01 | 0.5 | Motif of real value→index→reconstruction |
| S02 | Contents | Three-section route exactly matching dividers | E01 | 0.5 | Time/section names agree |
| S03 | A Stored Weight Has Finite Precision | Weight value→finite index; question “what changes when precision doubles?” Answer: resolution and distortion, not the real value's law | E02/E10 | 2 | General application before formulas; no real model measurements |
| S04 | Resolution and Units | Section divider | E02 | 0.5 | One purpose line |
| S05 | More Bins Require More Bits | Uniform[0,1), K equal bins: mass 1/K, H=log2K | E02 | 3 | One interval partition; finite index versus real variable |
| S06 | Differential Entropy Removes Resolution | Define h=−∫f log2f; density is not point probability | E02 | 3 | Units/finite integral scope; no “probability of x” substitution |
| S07 | Negative Entropy Is Not Negative Bits | Uniform[0,1/2): h=−1; K=4 equal bins still H=2 | E02 | 2 | One worked comparison, show interval/bin width |
| S08 | The Quantization Bridge | H(QΔX)=h(X)+log2(1/Δ)+o(1) for stated regular densities | E02 | 3 | Necessary regularity visible in short qualifier |
| S09 | Proof: Convert Cell Masses to Density | Cell p_i≈f(x_i)Δ; expand −Σp_i log2p_i; identify Riemann sum | E02 | 3 | Show the Δ term separately; full sufficient assumptions in note |
| S10 | Scaling Changes Differential Entropy | Theorem h(aX+c)=h(X)+log2∣a∣,a≠0 | E02 | 2 | Coordinate stretch diagram; h defined |
| S11 | Proof: Include the Jacobian | fY(y)=fX((y−c)/a)/∣a∣; substitution in entropy integral | E02 | 3 | Signed a handled by absolute Jacobian; full algebra note |
| S12 | Units and Resolution Change Together | Use positive scale a: rescale X and bin width together; matched bin index is unchanged although h shifts | E02 | 2 | Matched units, not a claim of invariant h |
| S13 | Midpoint Error Is a Cell Integral | Uniform cell width Δ: Δ^-1∫[-Δ/2,Δ/2]u²du=Δ²/12 | E02 | 3 | Exact uniform-cell calculation, not universal quantization noise |
| S14 | Four Bins Give Error 1/192 | Uniform[0,1), K=4: H=2 bits, D=1/192; doubling K quarters D | E02 | 2 | Show partition/reconstructions; exact synthetic law |
| S15 | Continuous Information | Section divider | E03 | 0.5 | Dependence survives coordinate changes |
| S16 | KL Compares Densities | Define ∫f log2(f/g), support/∞ convention | E03 | 2 | Ratio dimensionless; notes distinguish densities and masses |
| S17 | Proof: The Log Inequality Still Works | Integrate the recalled Gibbs argument; D≥0, equality f=g a.e. | E03 | 2 | Base-2 factor included; no finite-alphabet assumption carried over |
| S18 | Conditional Entropy Averages Conditional Laws | Define h(X,Z),h(X∣Z) for joint density | E03 | 2 | Conditioning values averaged, not one observation |
| S19 | Proof: Split the Joint Log Density | h(X,Z)=h(Z)+h(X∣Z) from density factorization | E03 | 3 | Finite/well-defined quantities; no ∞−∞ |
| S20 | MI Measures Dependence, Not Resolution | I(X;Z)=D(fXZ∥fXfZ)≥0 | E03 | 2 | Joint/product density picture; equality independence |
| S21 | Entropy Differences Recover MI | Derive I=h(X)−h(X∣Z) where finite | E03 | 2 | Integral log-ratio step on main; singular cases note |
| S22 | Scaling Cancels in Mutual Information | I(aX+c;Z)=I(X;Z),a≠0; cancel two Jacobian terms | E03 | 3 | Transformation changes h, not information about Z |
| S23 | Conditioning Reduces h on Average | h(X∣Z)≤h(X), from I≥0; h(X∣Z) need not be ≥0 | E03 | 3 | Explicit qualifier; deterministic singular case is not h=0 |
| S24 | Noise Creates a Specified Joint Law | X Gaussian, N independent Gaussian, Z=X+N; draw generative diagram | E03 | 2 | Variances positive; one observation law, not optimal coding |
| S25 | Proof: Gaussian Noise Gives a Log Ratio | h(Z)−h(Z∣X)=h(Z)−h(N); derive (1/2)log2(1+σ²/τ²) | E03/E04 | 3 | Supply the Gaussian entropy formula explicitly as a new fact, not Recall; derive it in S29 |
| S26 | Equal Signal and Noise Give Half a Bit | σ²=τ²=1: I=0.5, D=E(Z−X)²=1; vary noise in a labelled theoretical curve | E03 | 4 | No capacity or RD-optimality claim; curve exact formula |
| S27 | Gaussian Maximum Entropy | Section divider | E04 | 0.5 | Moment constraint, not coding scheme |
| S28 | Variance Alone Does Not Fix the Law | Same-variance uniform and Gaussian densities; ask which has higher h; answer: Gaussian | E04 | 2 | Theorem motivation; do not claim all quantizers rank same way |
| S29 | Gaussian Entropy Is Explicit | Insert Gaussian log density and E(X−μ)²=σ²; derive h=(1/2)log2(2πeσ²) | E04 | 4 | Log2e appears; σ²>0 |
| S30 | The Gaussian Maximizes h | Qualified theorem, mean μ/variance σ²; equality iff Gaussian | E04 | 2 | One theorem, not a catalogue |
| S31 | Proof: Compare with the Matched Gaussian | Introduce g with same moments; D(f∥g)=−h(f)−E_f log2g | E04 | 3 | Define cross term before evaluating it |
| S32 | Proof: Only the Second Moment Remains | Compute−E_f log2g=(1/2)log2(2πeσ²) | E04 | 4 | Actual substitution and moment equality, not “cross term vanishes” alone |
| S33 | Proof: Nonnegative KL Closes the Bound | Combine; equality iff D=0 and f=g | E04 | 3 | Preserve equality case; second-moment≤ variant note only |
| S34 | Equal Variance, Different Entropy | N(0,1):2.047; uniform[−√3,√3]:1.792 bits | E04 | 2.5 | Numerical density/entropy comparison, same units |
| S35 | Match the Constraint in log g | General recipe: choose g whose log depends on constrained moments; KL gives an upper bound | E04 | 2 | No exponential answer in advance; no variational calculus |
| S36 | Quantizer Design Needs More Than Variance | Density shape determines cell mass; redraw uniform versus Gaussian with the same cell width | E02/E09 | 2 | Motivation for nonuniform cells, not a premature optimality claim |
| S37 | Error Variance Bounds Error Entropy | For a density error E with E E²≤D, h(E)≤(1/2)log2(2πeD) | E04 | 3 | Use variance≤second moment and MaxEnt; RD theorem not yet asserted |
| S38 | A Noise Model Is Not a Stored Code | Noisy joint law versus finite-index diagram; neither h nor additive-noise MI alone yields a file | E02/E03 | 2 | Direct application limitation, no extra algorithm |
| S39 | Precision, Dependence and Variance | One closing chain linking bin entropy, h, MI and error-entropy bound | E02–E04 | 1.5 | One global synthesis; no repeated TOC |
| S40 | Questions? | Closer | E01 | 0.5 | Target 90 minutes including this row |

## Lecture06 — Rate–Distortion and Lossy Bit Budgets
Sections: **Distortion and Test Channels → Why Rate Cannot Be Smaller → Why Random Codebooks Suffice**. Main theorem proof stays finite-alphabet/bounded-distortion. Gaussian/unbounded cases are not silently included.

| ID | Proposed title / point | Main content and exhibit | E | Min | Acceptance and note detail |
|---|---|---|---|---:|---|
| S01 | Rate–Distortion and Lossy Bit Budgets | Title motif: source → bits → approximation | E01 | 0.5 | Distortion is not model accuracy by definition |
| S02 | Contents | Three-section route | E01 | 0.5 | Match the dividers |
| S03 | A Bit Budget Needs an Error Target | Same source under Hamming versus squared error; distortion is chosen by the task | E05/E10 | 2 | One comparison diagram; no guarantee that weight MSE equals task error |
| S04 | Distortion and Test Channels | Section divider | E05 | 0.5 | Definitions before the coding claim |
| S05 | Distortion Is Part of the Problem | Specify finite alphabets, 0≤d≤dmax and single-letter mean distortion | E05 | 2 | Boundedness on main; unbounded alternatives are only context |
| S06 | A Code Chooses One Reconstruction | Encoder e:X^n→{1,…,M}, decoder; R_n=log2M/n; average D_n | E05 | 2 | Random message J is distinct from cardinality M |
| S07 | Achievability Is an Asymptotic Limit | Define R_op using arbitrarily small rate/distortion slack as blocklength grows | E05 | 3 | Boundary is not an exact finite-n guarantee |
| S08 | A Test Channel Specifies a Joint Law | Fixed pX, free q(Xhat∣X), derived joint/marginal law and distortion constraint | E05 | 3 | Small channel matrix and arrows, not an implementation |
| S09 | Information RD Minimizes Retained Information | Define R_I(D)=min_q I subject to E d≤D | E05 | 2 | Explain the minimization; empty feasible-set convention in notes |
| S10 | Zero Rate Uses a Constant | D0=min_xhat E d(X,xhat); all D≥D0 have R=0 | E05 | 1.5 | Independent random reproduction cannot improve this minimum; proof in notes |
| S11 | More Distortion Cannot Increase Rate | Nested feasible sets prove that R_I is nonincreasing | E05 | 2 | Inequality direction explicit |
| S12 | Proof: Mixing Gives Convexity | Independent selector J; distortion mixes; I(X;Xhat)≤I(X;Xhat,J)=weighted I | E05 | 4 | May split into two steps; retain the complete four-minute argument |
| S13 | Shannon Identifies the Two Rates | Theorem R_op(D)=R_I(D), within the finite, bounded scope and asymptotic closure | E05/E06 | 1.5 | State what will be proved; endpoints and closure in notes |
| S14 | Why Rate Cannot Be Smaller | Section divider | E05 | 0.5 | The code index limits information |
| S15 | Converse Route | Target R≥R_I(D); index → single letters → RD → convexity | E05 | 2 | Outline is earned by the four steps |
| S16 | Proof: The Index Limits Information | log2M≥H(J)≥I(X^n;Xhat^n), using DPI | E05 | 2 | Markov chain visible; decoder uses J |
| S17 | Proof: Separate the Source Coordinates | H(X^n)=ΣH(Xi); H(X^n∣Xhat^n)≤ΣH(Xi∣Xhati) | E05 | 3.5 | Show the chain rule and conditioning step; reconstruction coordinates need not be independent |
| S18 | Proof: Insert Each Distortion Budget | D_i=E d(Xi,Xhati); ΣI≥ΣR_I(D_i)≥nR_I(mean D_i) | E05 | 3.5 | Label the definition and convexity steps; correct Jensen direction |
| S19 | Converse Recap | Unified index-to-RD chain, then mean D_i≤D and nonincreasing R_I | E05 | 1.5 | At most three aligned rows plus a short formula; expanded chain in notes |
| S20 | A Binary Example | Ordinary worked-example setup: specialize the theorem to a fair bit | E07 | 0.5 | Content transition, not an extra section divider or Contents entry |
| S21 | Distortion Counts Changed Bits | Fair binary source, Hamming distortion, D∈[0,1/2]; example D=1/4 | E07 | 2 | Introduce error variable E=X XOR Xhat |
| S22 | Proof: The Error Limits Conditional Entropy | H(X∣Xhat)=H(E∣Xhat)≤H(E)≤H_b(D) | E07 | 2 | H_b is monotone only in the first regime; error probability≤D |
| S23 | A Backward Channel Attains the Bound | Xhat fair, E~Bern(D) independent, X=Xhat XOR E; verify source, distortion and MI | E07 | 3 | Do not assume that symmetry alone proves optimality |
| S24 | Quarter Errors Need 0.189 Bits Asymptotically | R=1−H_b(D), zero above 1/2; full curve and endpoints | E07 | 2 | Bits per source symbol; not a finite-file guarantee |
| S25 | Search Creates Dependence | Candidate codewords are sampled independently, then selected using X^n; Hamming-ball diagram | E07 | 3 | No oracle implementation of the joint test channel |
| S26 | One Candidate Rarely Matches | n=24, radius 6: hit probability Σbinom(24,k)/2^24=190051/16777216≈0.011328, k=0,…,6 | E07/E15 | 2 | Compute exact count; do not claim that 24 candidates guarantee covering |
| S27 | The Codebook Uses the Reproduction Marginal | Fair for the fair-binary example; a general optimal output law need not equal pX | E06/E07 | 2 | Explain the probability object before sampling |
| S28 | Why Random Codebooks Suffice | Section divider | E06 | 0.5 | Conditional coverage, not an unconditional shortcut |
| S29 | Achievability Route | Good joint pairs → good source blocks → match probability → failure → distortion | E06 | 2 | Multi-step outline; target R>I |
| S30 | Fix a Law, Then Sample Candidates | Test channel q, distortion d0≤D, information I; M=ceil(2^(nR)) candidates IID from pXhat^n | E06 | 2 | Source block is independent of the random codebook |
| S31 | Information Density Changes the Sampling Law | i_n=log2[q^n(Xhat^n∣X^n)/pXhat^n(Xhat^n)]; normalized IID mean is I | E06 | 2 | Define on joint support; values are finite under that law |
| S32 | Most Joint Pairs Are Good | WLLN gives i_n/n≤I+δ and empirical d≤d0+δ with probability tending to 1 | E06 | 2 | This is the joint distribution, not the independent-codeword distribution |
| S33 | Most Source Blocks Have Many Conditional Matches | G_n: conditional good-pair probability≥1/2; bad-source probability≤2·bad-joint probability | E06 | 4 | Show the averaging/Markov step; not a claim for every x^n |
| S34 | Proof: Reweight One Good Pair | pXhat^n=q^n·2^(−i_n); sum over good pairs for fixed x^n∈G_n | E06 | 3 | Change-of-law identity on main; support restrictions retained |
| S35 | Proof: Lower-Bound a Candidate Hit | q_hit(x^n)≥(1/2)2^(−n(I+δ)) on G_n | E06 | 3.5 | Combine conditional mass and the density threshold; scope visible |
| S36 | Proof: Many Independent Trials Cover | P(no hit∣x^n)≤exp[−(1/2)2^(n(R−I−δ))] | E06 | 3 | Trials are independent conditional on the source; choose δ<R−I |
| S37 | Proof: Include Bad Source Blocks | P(fail)≤P(X^n∉G_n)+sup_G P(no hit∣x^n)→0 | E06 | 2 | Never put an averaged probability inside the conditional power |
| S38 | Proof: Failure Still Costs Distortion | E d_n≤d0+δ+dmax·P(fail); specify fallback to a fixed codeword | E06 | 3 | Use boundedness explicitly; fallback requires no extra message |
| S39 | One Deterministic Codebook Is Good Enough | Ensemble average implies existence; rate ceiling contributes o(1); apply slack closure | E06 | 2 | Distinguish random proof from the shared, fixed codebook |
| S40 | Achievability Recap | Good source → positive hit → vanishing failure → D+slack in one compact chain | E06 | 3 | Full bound in notes; no five-row main math block |
| S41 | The Theorem Does Not Design a Fast Quantizer | Exponential codebook is an existence benchmark; model storage, metric and practical encoder are separate | E05/E10 | 2 | Application answer, not an unintroduced algorithm |
| S42 | Bits Buy a Chosen Fidelity | One closing R_op=R_I synthesis with converse/achievability roles | E05–E07 | 1.5 | One global summary |
| S43 | Questions? | Closer | E01 | 0.5 | Target 90 minutes |

## Lecture07 — Gaussian RD and Scalar Weight Quantization
Sections: **Gaussian Benchmark → Scalar Quantizer Design → What Weight Error Predicts**. Point: a block-code lower envelope is not a scalar algorithm, and weight error is not automatically output error.

| ID | Proposed title / point | Main content and exhibit | E | Min | Acceptance and note detail |
|---|---|---|---|---:|---|
| S01 | Gaussian RD and Scalar Weight Quantization | Title: benchmark → implementable cells → application limits | E01 | 0.5 | Three different objects, not one guarantee |
| S02 | Contents | Three-section route | E01 | 0.5 | Match dividers |
| S03 | How Much Error Does One Bit Buy? | Gaussian scalar weight model; distinguish one index per coordinate from long block coding | E08/E09 | 2 | Explicit illustrative source, not a fitted neural-weight law |
| S04 | Gaussian Benchmark | Section divider | E08 | 0.5 | State the optimization being solved |
| S05 | Recall: Information RD and MaxEnt | R_I definition, squared error; Gaussian entropy bound | E04/E08 | 2 | Recall before the converse; finite-bounded coding proof not extended silently |
| S06 | Gaussian Information RD | Qualified piecewise formula, σ²>0; positive-D and zero-rate regimes | E08 | 2 | D=0 is infinite information, not formula division by zero |
| S07 | Proof Route: Bound and Match | Error entropy converse, backward construction, endpoints | E08 | 2 | Route previews the multi-slide argument |
| S08 | Proof: Replace Conditional Entropy by Error | E=X−Xhat; I=h(X)−h(E∣Xhat)≥h(X)−h(E) | E08 | 3 | Finite-expression scope; note treats infinite-I cases without∞−∞ |
| S09 | Proof: Bound the Error Entropy | Var(E)≤E E²≤D; MaxEnt gives h(E)≤(1/2)log2(2πeD) | E04/E08 | 3.5 | Error need not be unbiased or Gaussian |
| S10 | Proof: Subtract the Two Gaussian Entropies | I≥(1/2)log2(σ²/D), then combine with I≥0 | E08 | 2 | All factors/base 2 correct |
| S11 | The Endpoints Have Simple Meanings | Constant μ gives D=σ²,R=0; exact continuous reproduction gives infinite information | E08 | 2 | Separate constant reproduction from a density with zero variance |
| S12 | Build the Joint Law Backward | Independent Xhat~N(μ,σ²−D), Z~N(0,D), X=Xhat+Z | E08 | 3.5 | 0<D<σ²; generative diagram makes independence explicit |
| S13 | The Constructed Source and Error Match | Verify source mean/variance and E(X−Xhat)²=D | E08 | 2 | Check feasibility before computing objective |
| S14 | The Construction Meets the Converse | Compute I=h(X)−h(Z); labelled proof recap: converse ≥ B(D), backward law = B(D), hence R_I=B(D) | E08 | 2 | Here B(D)=(1/2)log2(σ²/D); at most three recap rows plus one short formula; expanded algebra in notes |
| S15 | The Forward Kernel Shrinks the Mean | Conditional Gaussian mean μ+(1−D/σ²)(x−μ), variance D(1−D/σ²) | E08 | 2 | Derive from covariance/conditional Gaussian rule in notes; recipe and coefficients visible |
| S16 | A Test Channel Is Not a Finite Codebook | Stochastic optimal law versus a finite encoder; standard Gaussian operational theorem stated separately | E08 | 2 | Never claim nearest-codeword errors are exactly independent Gaussian |
| S17 | Each Ideal Gaussian Bit Quarters Distortion | Plot D/σ²=4^(−R), R0–3; mark normalized values | E08 | 3 | Long-block benchmark, not measured weight-quality curve |
| S18 | Scalar Quantizer Design | Section divider | E09 | 0.5 | Cells and representatives are the implementable objects |
| S19 | A Scalar Index Selects a Cell | K=2^b intervals and reconstruction c_i; partition diagram | E09, E17 | 3 | Fixed-width b bits per index; state E[X²]<∞ for the following squared-error optimization |
| S20 | Zero Bits Select the Mean | E(X−c)²=Var(X)+(c−EX)² | E09, E17 | 2 | State E[X²]<∞; one-line proof and constant reconstruction |
| S21 | Proof: Each Cell Selects Its Conditional Mean | Apply variance decomposition conditionally; centroid update | E09, E17 | 4 | E[X²]<∞ and positive-mass cells; empty-cell handling in notes |
| S22 | Proof: Each Input Selects Its Nearest Representative | Squared-distance comparison yields adjacent midpoint threshold | E09 | 4 | Ordered distinct representatives; ties are harmless under a density |
| S23 | Lloyd–Max Alternates Two Exact Updates | Centroid step then midpoint step; two-state flow | E09 | 2 | Both optimize the same distortion objective |
| S24 | Distortion Decreases, Not Necessarily to the Global Optimum | D_t≥D_(t+1)≥0; explain what convergence proves and does not | E09 | 3 | No universal uniqueness or parameter-convergence claim |
| S25 | One Gaussian Bit Uses a Sign | Symmetric zero-threshold quantizer with levels ±a; expand error in a | E09 | 3 | State the symmetric Gaussian setup, not arbitrary-source optimum |
| S26 | The Best Amplitude Is the Mean Absolute Value | Integrate Gaussian E∣X∣=σ√(2/π), minimize quadratic in a | E09 | 3 | Main differentiation/integral steps; note expands them |
| S27 | Scalar Error Exceeds the Block Benchmark | D_scalar≈0.363σ² versus D_RD=0.25σ² at one bit | E08/E09 | 2 | Comparison plot labels algorithm versus ideal bound |
| S28 | Four Levels Start from a Poor Partition | N(0,1), thresholds −2,0,2 and levels−3,−1,1,3; D≈0.336305 | E09 | 3 | Exact inputs beside one cell diagram |
| S29 | Updating Centroids Lowers Error | Levels ±0.722790,±2.373216; fixed thresholds; D≈0.245081 | E09 | 4 | Highlight only changed representatives; no incorrect archived 0.244 |
| S30 | Updating Midpoints Lowers Error Again | Thresholds ±1.548003,0; same levels; D≈0.195754 | E09 | 3 | Continuation with one meaningful update, not auto-animation |
| S31 | A Symmetric Fixed Point Reaches About 0.1175 | Levels ±0.452780,±1.510418; thresholds ±0.981599,0; D≈0.117482 | E09 | 2 | Verified fixed point; contrast with ideal 1/16 without claiming Lloyd proves globality |
| S32 | What Weight Error Predicts | Section divider | E10 | 0.5 | Return to model storage and outputs |
| S33 | Payload Bits Exclude Metadata | N weight indices at b bits: Nb payload; codebook/scales/alignment additional | E10 | 2 | No unsupported memory-saving percentage |
| S34 | A Wide Range Wastes Central Resolution | Same fixed grid covering a compact bulk versus one large outlier; explicitly synthetic | E09/E10 | 3.5 | Diagram illustrates range/resolution tradeoff, not measured model statistics |
| S35 | A Linear Layer Weights Error Directions | Scalar output wᵀa; derive E[(eᵀa)²]=eᵀΣe, Σ=E[aaᵀ] | E10 | 3.5 | Full elementary derivation; not a Hessian or whole-network theorem |
| S36 | Smaller Weight MSE Can Give Larger Output MSE | Σ=diag(100,1); e1=(.1,0),e2=(0,.2); compare(.01,1) with(.04,.04) | E10 | 3 | One two-metric plot; values derived in notes/checks |
| S37 | Choose the Metric Before Choosing Bits | RD benchmark, scalar reconstruction objective and downstream output target are distinct | E08–E10 | 2 | A limitation/consequence, not another method survey |
| S38 | Benchmark, Quantizer, Output | One closing chain linking the three levels of claim | E08–E10 | 2 | Single global synthesis |
| S39 | Questions? | Closer | E01 | 0.5 | Target 90 minutes |

## Lecture08 — TurboQuant and Attention-Cache Quantization
Sections: **Rotation and Reconstruction → Residual Inner-Product Correction → Attention and Evidence**. Point: choose the quantizer for the quantity being estimated; an MSE-optimal reconstruction and an unbiased inner product are different objectives.

| ID | Proposed title / point | Main content and exhibit | E | Min | Acceptance and note detail |
|---|---|---|---|---:|---|
| S01 | TurboQuant and Attention-Cache Quantization | Title; paper identity ICLR 2026 | E11/E13 | 0.5 | Correct published title/author order in notes/citation |
| S02 | Contents | Three-section route | E01 | 0.5 | Match dividers |
| S03 | Cached Vectors Must Preserve Attention's Computations | qᵀk score versus weighted value output; compressed vectors, not token strings | E13 | 2 | Brief Q/K/V definitions before theory |
| S04 | Rotation and Reconstruction | Section divider | E11 | 0.5 | General mechanism before named theorem |
| S05 | Weight Storage and KV Storage Are Different | Shared model parameters versus per-context keys/values; growing cache diagram | E13 | 2 | No claim that TurboQuant compresses both identically |
| S06 | Two Distortions Ask Different Questions | EΠ∥x−xhat∥² versus E(⟨v,x−xhat⟩)²; fixed unit x/query v | E11/E12 | 2 | Expectation over quantizer randomness explicit |
| S07 | Orthogonal Rotation Preserves Geometry | Norm and inner-product identities; rotate–decode–derotate diagram | E11 | 2 | Deterministic orthogonal fact, distinct from distributional Haar claim |
| S08 | A Random Rotation Gives a Common Coordinate Law | Fixed unit x, independent Haar Π; Πx uniform sphere; shared marginal f_d | E11 | 4 | State d≥2; finite coordinates are dependent |
| S09 | Gaussian-Like Does Not Mean IID Gaussian | Marginal √dY_j⇒N(0,1); fixed total norm links coordinates | E11 | 2 | Limit marked; no guaranteed “no spikes” for every draw |
| S10 | Design One Scalar Codebook Offline | K=2^b levels for f_d; Recall centroid/midpoint conditions | E09/E11 | 2 | Optimal codebook assumption distinguished from arbitrary Lloyd output |
| S11 | Rotate, Index, Reconstruct, Derotate | Algorithm 1 mechanism, public Π/codebook; non-unit norm handled separately | E11 | 2 | Code stores indices, not whole rotated floats |
| S12 | Proof: Vector MSE Is a Sum of Scalar Costs | Orthogonal invariance then linearity: E error=d∫(t−Q(t))²f_d | E11 | 4 | No coordinate-independence premise or cross-term story |
| S13 | One-Bit MSE Has a Finite-Dimensional Formula | c_d=E∣Y1∣, Q=±c_d; D=1−dc_d² | E11 | 3.5 | Expand sum/quadratic; Gaussian limit only afterward |
| S14 | The Mean Reconstruction Shrinks | Rotational symmetry gives E xhat=α_dx; project onto x to obtain α_d=E[YᵀQ(Y)]=dc_d² | E11 | 2 | Two-step proof: symmetry then projection; not every reconstruction's direction |
| S15 | The Gaussian Limit Recovers 2/π | α_d→2/π, D→1−2/π; reuse scalar Gaussian anchor | E09/E11 | 2 | Approximate high-d statement, not exact for every d |
| S16 | The Paper Reports a 4^(−b) MSE Rate | Stated MSE theorem (√3π/2)4^(−b), unit vectors/optimal scalar design; expectation over randomness | E11 | 2 | “Published bound” and source explicit; not derived from Gaussian RD alone |
| S17 | What the MSE Proof Outline Uses | Exact scalar reduction; known-law quantizer cost; Gaussian/high-resolution estimates as labelled steps | E11 | 2 | Notes expand the source argument and its approximation scope; do not invent an exact all-d proof |
| S18 | Residual Inner-Product Correction | Section divider | E12 | 0.5 | Change objective explicitly |
| S19 | Correct the Residual, Not the Whole Vector | x=xhat_mse+r; route: reconstruct → sketch residual → condition → average | E12 | 2 | First stage random before conditioning, fixed afterward; preview the proof route |
| S20 | QJL Stores Signs of Gaussian Projections | Spell out Quantized Johnson–Lindenstrauss; S iid Gaussian rows, sign(Su), decoder √(π/2)Sᵀsign(Su)/d | E12 | 3.5 | u unit; fixed query independent of S; no general JL theorem needed |
| S21 | QJL Proof Route | Gaussian identity→mean→second moment→independent-row variance | E12 | 1.5 | Target unbiasedness and variance bound |
| S22 | Proof: Split a Gaussian Row Along u | s=gu+z, g~N(0,1), orthogonal independent z; E[s sign(g)]=√(2/π)u | E12 | 4 | Explain zero perpendicular mean and E∣g∣ |
| S23 | Proof: Rescaling Makes the Mean Exact | T_i=(s_iᵀv)sign(s_iᵀu); sum means with decoder factor | E12 | 2 | All scaling constants shown |
| S24 | Proof: Squaring Removes the Sign | E T_i²=E(s_iᵀv)²=∥v∥² | E12 | 2 | Equality uses sign²=1 a.s.; no false independence of T's factors |
| S25 | Proof: Independent Rows Average the Variance | Var of scaled mean≤π∥v∥²/(2d) | E12 | 3.5 | The 1/d comes from independent rows, not rotated coordinates |
| S26 | QJL Recap | Compact mean/variance conclusion with labelled proof ingredients | E12 | 1.5 | ≤3 math rows; expanded derivation in note |
| S27 | Add a Scaled Residual Sketch | γ=∥r∥, u=r/γ; signs plus γ; γ=0→zero correction | E12 | 3.5 | Separate zero-residual branch; exact scale assumption |
| S28 | Proof: Condition on the First Stage | E_S[⟨v,xhat_mse+γuhat⟩∣Π]=⟨v,x⟩ | E12 | 2.5 | S independent of Π; fixed-query setup visible |
| S29 | Proof: Conditional Error Scales with the Residual | Conditional variance≤π∥v∥²∥r∥²/(2d) | E12 | 2 | Conditional residual fixed; not a pointwise MSE theorem |
| S30 | Proof: Average over the Rotation | D_prod≤π∥v∥² EΠ∥r∥²/(2d) by iterated expectation | E12 | 3.5 | The expectation remains; this is the exact bridge |
| S31 | Residual Correction: The Final Bound | Proof recap: conditional variance → expected residual MSE → cited scalar bound; first stage b−1, total b≥2, final bound √3π²∥v∥²4^(−b)/d | E11/E12 | 2 | Three labelled rows at most; imported scalar bound marked, no extra 1/d claim over ordinary QJL |
| S32 | Payload and Scale Are Separate Costs | d indices at b−1 bits each, plus d one-bit signs; γ/original norm/public state are additional | E12 | 2 | Never say exactly bd total stored bits including real metadata |
| S33 | The Published Histograms Show Different Bias | Prefer Figure 1 b=2 matched top/bottom panels, sourced and legibly cropped | E13 | 2.5 | DBpedia embeddings, not KV accuracy; signed-error/frequency axes and zero location explicit |
| S34 | Attention and Evidence | Section divider | E13 | 0.5 | Apply the derived quantity to the real computation |
| S35 | Keys Determine Attention Scores | q_tᵀk_s/√d→softmax weights; map fixed-query inner-product correction to key scoring | E13 | 2.5 | Query independence assumption is a theorem scope, not automatically every autoregressive use |
| S36 | Fixed Weights Preserve Unbiased Value Averages | Fixed deterministic simplex weights α_s≥0, Σα_s=1; unbiased values give E[ohat]=o; pointwise Jensen error bound | E13, E17 | 2 | Random/shared quantization-dependent weights do not inherit conditional unbiasedness; same weights on both sides of the error comparison |
| S37 | Unbiased Scores Do Not Make Softmax Unbiased | Nonlinear normalization breaks expectation interchange; exact theorem versus task metric | E13 | 2 | Explicit answer, no general quality guarantee |
| S38 | Cache Payload Grows with Context | 2LH_kvdT scalars, batch 1; explain KV heads and side information | E13 | 2 | Not all attention heads are KV heads; no unverified GB estimate |
| S39 | Reported Average Matches at 3.5 Bits | Three bars from Table 1: 16→50.06, 2.5→49.74, 3.5→50.06 | E13 | 3.5 | Llama-3.1-8B-Instruct, reported LongBench average; rounded aggregate, not all tasks/statistical equivalence |
| S40 | Ideal Randomness and Fast Transforms Differ | Haar/Gaussian assumptions versus practical randomized Hadamard transforms | E13 | 2 | Do not transfer exact proof unchanged to structured transforms |
| S41 | Quantize for the Quantity You Need | One closing map: reconstruction MSE → residual size → inner-product error → separate task evaluation | E11–E13 | 1.5 | One global synthesis, no benchmark survey |
| S42 | Questions? | Closer | E01 | 0.5 | Target 90 minutes |

## Problem-session contract
Each session includes timed student work on actual historical questions, followed by solutions on main slides and expanded notes. Work pauses are part of 40 minutes, not hidden extra time. Keep long original statements across meaningful pages; retain every condition and source subpart label. Instructor illustrations/equality checks are explicitly not new original exam subparts. No unintroduced method-specific homework is invented.

### Problems05 — MI and Bottlenecks (40 minutes)
Sources: Midterm2026 P1(1–2). Prerequisites: approved W4. **Deliberate consolidation**: parity and the bottleneck proof were taught, and P1(2) was worked in the W4 note. Do not advertise either as unseen new material.

| ID | Proposed title / point | Main content and exhibit | E | Min | Acceptance and note detail |
|---|---|---|---|---:|---|
| S01 | MI and Bottlenecks | Title and historical source | E14 | 0.5 | Cumulative session, 40 minutes |
| S02 | Recall: Independence, Chain Rule, DPI | Three needed statements, with finite hypotheses | E01/E14 | 2 | Split if needed; not re-proving the lecture |
| S03 | Pairwise Is Not Joint | First section divider | E14 | 0.5 | Matches question 1's purpose |
| S04 | Do Two Zero MIs Imply Zero Joint MI? | Original M26 P1(1) question, binary X,Y1,Y2 | E14 | 2 | Exact source/assumptions; no answer hidden in wording |
| S05 | Work: Build or Reject the Implication | 6-minute individual/pair attempt; request a complete joint law | E14 | 6 | Genuine pause; prompts remain within original task |
| S06 | A Parity Construction Is a Counterexample | Y1,Y2 fair independent; X=Y1 XOR Y2 | E14 | 2 | Recall application, now verify each part |
| S07 | Four Outcomes Specify the Law | Four equiprobable triples; show the truth table | E14 | 2 | No extra proof stacked with the table |
| S08 | Each Single Observation Has Zero MI | Compute conditional/marginal laws or entropies for both Y1,Y2 | E14 | 3 | Independence verified, not inferred from zero correlation |
| S09 | The Pair Determines X | H(X)=1,H(X∣Y1,Y2)=0, so joint MI is 1 | E14 | 2 | Explicit negative answer to the question |
| S10 | The Chain Rule Locates the Missing Bit | I(X;Y1,Y2)=0+I(X;Y2∣Y1)=1 | E14 | 1 | Explain why unconditional MI cannot replace conditional MI |
| S11 | A Bottleneck Limits Dependence | Second section divider | E14 | 0.5 | Expansion after compression cannot restore missing information |
| S12 | Prove the k-State Ceiling | Original M26 P1(2) chain/alphabet/factorization and target I(X1;X3)≤log2k | E14 | 2 | Markov condition and alphabet sizes remain visible |
| S13 | Work: Name Every Inequality | 6-minute proof attempt; identify assumptions at each step | E14 | 6 | Label guided retrieval of the taught proof |
| S14 | DPI Stops Information at the Middle | I(X1;X3)≤I(X1;X2) from the stated chain | E14 | 3 | No inference from sizes alone |
| S15 | Entropy Supplies the Cardinality Ceiling | I(X1;X2)≤H(X2)≤log2k; equality requirements | E14 | 2 | Nonnegative conditional entropy and finite maximum distinguished |
| S16 | Expansion Can Preserve, Not Exceed, the Ceiling | Instructor sharpness example: X1=(B,U), X2=B, X3=(B,V), with independent fair B,U,V | E14/E15 | 3 | n=4, k=2, m=4; I=1=log2k. Not an exam subpart; verify factorization in notes |
| S17 | Two Different Failures of Intuition | Pairwise information can miss synergy; larger output alphabet need not add information | E14 | 2 | One synthesis, with the two solved answers |
| S18 | Questions? | Closer | E01 | 0.5 | 40-minute total |

### Problems06 — Differential Entropy and Maximum Entropy (40 minutes)
Source: Final2026 P1(a–c). Prerequisites: lecture05's definition, scaling, continuous KL and matched-density proof recipe. **Natural logs and nats throughout the original exercise.**

| ID | Proposed title / point | Main content and exhibit | E | Min | Acceptance and note detail |
|---|---|---|---|---:|---|
| S01 | Differential Entropy and Maximum Entropy | Title/source | E14 | 0.5 | Original units retained |
| S02 | Recall: This Problem Uses Nats | h=−∫f ln f; scaling and KL≥0; bits require division by ln 2 | E14 | 1.5 | Visible unit switch, not a small footnote |
| S03 | Exponential Entropy and Scaling | First section divider | E14 | 0.5 | Density calculations before optimization |
| S04 | Compute the Exponential Entropy | Original part(a), f(x)=λe^(−λx), x≥0,λ>0 | E14 | 2 | Rate parameter, not mean parameter |
| S05 | Work: Integrate the Log Density | 4-minute computation pause | E14 | 4 | Student writes normalization and first-moment terms |
| S06 | The Two Moments Give 1−lnλ | Expand −E ln f=−lnλ+λEX | E14 | 3 | EX=1/λ; units nats |
| S07 | Scale the Variable in Two Ways | Original part(b), Y=cX,c>0 | E14 | 2 | Both requested routes retained |
| S08 | Work: Verify Both Routes | 3-minute pause | E14 | 3 | Do not merely quote one answer twice |
| S09 | The Scaling Rule Adds ln c | h(Y)=h(X)+ln c | E14 | 2 | Optional density-Jacobian derivation in note |
| S10 | The New Rate Is λ/c | CDF/density calculation Y~Exp(λ/c), same entropy | E14 | 2 | Correct inverse scaling of the rate |
| S11 | A Mean Constraint Selects the Exponential | Second section divider | E14 | 0.5 | Match the constraint in log reference density |
| S12 | Prove Maximum Entropy at Fixed Mean | Original part(c), support(0,∞), meanμ>0, all densities | E14 | 2 | Do not narrow to exponential candidates |
| S13 | Work: Choose the KL Reference | 6-minute proof attempt using the taught recipe | E14 | 6 | Original problem only, with bounded hint |
| S14 | Compare Any g with Exp(1/μ) | D(g∥f)=−h(g)−E_g ln f≥0 | E14 | 2 | g arbitrary with specified support/mean |
| S15 | The Cross-Term Uses Only the Mean | E_g ln f=−lnμ−E_gX/μ=−lnμ−1 | E14 | 3 | Actual substitution before inequality |
| S16 | The Bound Is 1+lnμ | h(g)≤1+lnμ | E14 | 2 | Extended-entropy/existence caveat in notes |
| S17 | Equality Identifies the Density | D=0 iff g=f a.e.; reference entropy attains the bound | E14 | 2 | Full maximum, not only an upper bound |
| S18 | Scale, Units and Constraint Match | Single synthesis of all three answers | E14 | 1.5 | No second closing summary |
| S19 | Questions? | Closer | E01 | 0.5 | 40-minute total |

### Problems07 — Distortion Constraints and Reproduction Alphabets (40 minutes)
Sources: Final2024 P1 and P3. Prerequisites: lecture06 information RD/test channels and binary entropy. The first problem's infinite penalty is **not** covered by the lecture's bounded-distortion operational proof; solve the information optimization asked.

| ID | Proposed title / point | Main content and exhibit | E | Min | Acceptance and note detail |
|---|---|---|---|---:|---|
| S01 | Distortion Constraints and Reproduction Alphabets | Title/sources | E14 | 0.5 | Two original questions |
| S02 | Recall: Optimize over Feasible Channels | R_I(D) definition and binary entropy | E05/E14 | 2 | “≤D” is a constraint, not automatically equality |
| S03 | A Forbidden Reconstruction | First section divider | E14 | 0.5 | Infinite penalty changes feasible support |
| S04 | Find RD with One Forbidden Error | Original F24 P1: fair binary and exact distortion table | E14 | 3 | d(0,1)=∞, d(1,0)=1, diagonal 0 |
| S05 | Work: Parameterize Every Feasible Joint Law | 6-minute attempt | E14 | 6 | Ask for the feasible parameter interval before optimization |
| S06 | Finite Distortion Forces a Zero Cell | p(0,1)=0; row sums fixed by pX | E14 | 2 | No multiplication of∞ by positive mass |
| S07 | One Joint Mass Remains Free | Table(1/2,0;t,1/2−t);0≤t≤min(D,1/2) | E14 | 2 | t is joint mass, not conditional flip probability |
| S08 | Mutual Information Is a One-Variable Function | I(t)=H_b(1/2−t)−(1/2)H_b(2t) | E14 | 3 | Derive marginal and conditional entropies in note/main steps |
| S09 | The Optimum Uses the Distortion Budget | I'(t)=log2[2t/(1+2t)]<0 on(0,1/2) | E14 | 3 | Boundary t=D justified, not assumed |
| S10 | Zero Distortion and Zero Rate Have Different Endpoints | D=0→R=1; D≥1/2 uses constant 0 and R=0 | E14 | 2 | 0 log 0 convention in notes |
| S11 | Assemble the Piecewise Answer | Formula on[0,1/2] and zero beyond; equivalent conditional-entropy expression | E14 | 1.5 | One preferred expression main, equivalence note |
| S12 | Forbidden Errors Cost More Here | Instructor check D=1/4 gives 0.311278 versus symmetric 0.188722 | E07/E14 | 1.5 | Same source/budget, different distortion; not an original extra subpart |
| S13 | A Larger Reproduction Alphabet | Second section divider | E14 | 0.5 | Feasible-set inclusion |
| S14 | What Happens When a Column Is Added? | Original F24 P3 question with source/distortion unchanged | E14 | 2 | Added symbol's distortion arbitrary, no hidden dominance assumption |
| S15 | Work: Embed the Old Optimizer | 4-minute argument pause | E14 | 4 | State inequality and justify it |
| S16 | The Old Channel Is Still Feasible | Give the new symbol probability zero; new R≤old R | E14 | 2 | Correct direction, not strict by default |
| S17 | The Improvement Need Not Be Strict | Duplicate a reproduction symbol as an equality illustration | E14 | 2 | Clearly instructor explanation, not a changed original question |
| S18 | Constraints and Choices Move RD in Opposite Ways | One synthesis: forbidden support versus additional options | E14 | 2 | Both question answers explicit |
| S19 | Questions? | Closer | E01 | 0.5 | 40-minute total |

### Problems08 — RD of an Independent Gaussian Pair (40 minutes)
Source: Final2026 P2(a–c), all three parts. Prerequisites: lecture07 scalar Gaussian information RD and W4 MI chains. State nondegenerate variances σ_i²>0 explicitly. No optimization of the final distortion split or reverse-water-filling unit is added.

| ID | Proposed title / point | Main content and exhibit | E | Min | Acceptance and note detail |
|---|---|---|---|---:|---|
| S01 | RD of an Independent Gaussian Pair | Title/source and nondegenerate-variance clarification | E14 | 0.5 | Bits, not the previous problem's nats |
| S02 | Contents | Decouple → lower bound → product construction | E14 | 0.5 | Three sections, matching dividers |
| S03 | Set Up the Original Vector Source | Independent Xi~N(0,σ_i²), squared errors add | E14 | 2 | Independence is a source assumption, not a decoder assumption |
| S04 | The Target Is an Allocation Minimum | Original R(D) definition and target min_(D1+D2≤D)[R1+R2] | E14 | 2 | Distortion per vector; rate bits per vector |
| S05 | Recall: Scalar Gaussian RD | Piecewise R_i including 0/high-distortion endpoints | E08/E14 | 2 | A constant reconstruction covers D_i≥σ_i² |
| S06 | Decoupling | Section divider | E14 | 0.5 | Arbitrary joint reproduction law |
| S07 | Prove Part(a) for Any Reproduction Pair | Original target I(X;Xhat)≥I(X1;Xhat1)+I(X2;Xhat2) | E14 | 1 | Do not assume product test channel yet |
| S08 | Work: Use Independence Exactly Once | 3-minute proof pause | E14 | 3 | Original entropy hint may be given; caution about undefined differences |
| S09 | Proof: Expand the Mutual Information Chain | Y=Xhat pair; I(X1,X2;Y)=I(X1;Y)+I(X2;Y∣X1) | E14 | 3 | MI route remains valid for infinite terms without subtraction |
| S10 | Proof: Drop Irrelevant Outputs | First term≥I(X1;Xhat1); second=I(X2;Y,X1)≥I(X2;Xhat2), since X1⊥X2 | E14 | 2 | Expanded entropy-hint proof also in notes when defined |
| S11 | Lower Bound | Section divider | E14 | 0.5 | Marginal channels inherit distortions |
| S12 | Prove Part(b) for Every Feasible Channel | Original lower-bound task | E14 | 1 | Arbitrary channel, not just an optimizer |
| S13 | Work: Name the Induced D_i | 3-minute pause | E14 | 3 | Sum constraint and marginal feasibility |
| S14 | Each Marginal Pays Its Scalar RD | D_i=E(Xi−Xhati)²; I_i≥R_i(D_i) | E14 | 2 | Nonnegative distortions, sum≤D |
| S15 | Take the Minimum Only After the Bound | I_vector≥ΣR_i(D_i)≥min_splitΣR_i; inf over channels | E14 | 3 | Correct minimization/inequality order |
| S16 | Product Construction | Section divider | E14 | 0.5 | Matching upper bound uses an independent construction |
| S17 | Prove Part(c) by Building a Channel | Original upper-bound task | E14 | 1 | Feasible arbitrary split before optimizing |
| S18 | Work: Couple the Two Scalar Optima | 3-minute construction pause | E14 | 3 | Need both distortion and MI checks |
| S19 | Independent Backward Channels Are Feasible | Independent pairs from scalar optimizers; squared errors add | E08/E14 | 3 | No cross-coordinate noise dependency introduced |
| S20 | Their Mutual Informations Add | Product joint and marginals make log density ratio a sum | E14 | 2 | Source and channel factorization both used |
| S21 | Treat Saturation and the Lossless Endpoint | D_i≥σ_i²→constant0 with actual distortion σ_i²; D=0→∞ | E14 | 2 | Do not insist exact D_i beyond variance |
| S22 | The Two Bounds Meet | Allocation-minimum equality, rate per vector; stop here | E14 | 2 | No water-filling optimization or new assignment |
| S23 | Questions? | Closer | E01 | 0.5 | 40-minute total |

## Coverage and teaching constraints
Baseline locations refer to the reuse map above; active folder 3 starts as an OUTLINE-only stub. L05–L08 and P05–P08 below abbreviate the eight deck stems in the target table, not cross-deck wording for teaching slides.

| Request | Baseline / inherited scope | Planned response and slide IDs | Package |
|---|---|---|---|
| C01 | Course restructure; target stub | Third sequential topic folder; all eight full ID ranges | all |
| C02 | Approved weekly sequence | Four separate lecture/problem pairs inside scheduled 120/60 slots; all ID ranges | all |
| C03 | Archived continuous/lossy sources | Definitions, examples and main proofs; L05 S05–S38, L06 S05–S40, L07 S05–S36, L08 S06–S40 | P1–P4 |
| C04 | M26 P1; F26 P1/P2; F24 P1/P3 | Exact historical tasks, solutions and timed attempts; P05 S04–S16, P06 S04–S17, P07 S04–S17, P08 S03–S22 | P5–P6 |
| C05 | Archived broad continuous/lossy units | Cut whole peripheral branches listed under exclusions; selected ranges above retain depth | P1–P4 |
| C06 | Existing proof depth | Full selected proofs; reported/outline-only claims labelled at L07 S16 and L08 S16–S17/S31 | P1–P4 |
| C07 | Archived weight proxy and KV applications | Finite storage L05 S03/S13–S14/S36–S38; weight proxy L07 S33–S37; cache L08 S35–S40 | P1/P3/P4 |
| C08 | Completed backup move | Preserve inherited backup unchanged; no new slide required | P0 |
| C09 | Parent plan-v4 | Approved weekly sequence implemented, not replaced; topic OUTLINE and all ID ranges | P0 |
| C10 | Corrected non-generative direction | Four quantization weeks, not a generative-model survey; all lecture ranges | P1–P4 |
| C11 | Recurring theory/application requirement | Pair within each lecture: L05 S03/S13–S14/S38; L06 S03/S21–S27/S41; L07 S33–S37; L08 S35–S40 | P1–P4 |
| C12 | Approved folder 1 lossless/LLM material | Preserve inherited implementation unchanged; no new slide here | P0 |
| C13 | Archived Gaussian/scalar/TurboQuant material | L07 S17–S37; L08 S05–S40, including primary empirical evidence | P3–P4 |
| C14 | Future folder 6 | Brief diffusion remains held for W13–W14; not falsely completed here | P0 |
| C15 | Approved cumulative-session policy | P05 revisits W4; P06 revisits W5; P07 revisits W6; P08 revisits W7; all problem ranges | P5–P6 |
| C16 | Actual implementation authorization | Eight slide decks and eight paired notes, all ranges | all |
| C17 | Six-folder scaffold | Correct W5–W8 topic folder only; scaffold/OUTLINE | P0 |
| C18 | Weekly lecture/session pairs | Every deck range has its paired notes; four weeks represented | all |
| C19 | Authored 90/40 targets | Row totals match target table; unused scheduled headroom is not assigned | all |
| C20 | Verified W4 checkpoint | Branch at cf4797a; finish, review and commit folder 3 before later topics | P0 |
| C21 | Multiple independent reviews | Content/source pass and presentation pass; up to three bounded review rounds | review gate |
| C22 | Actual-limit recovery policy | Checkpoint and resume after five hours only on an actual agent limit, per parent plan | P0 |

## Shared surfaces and QA
1. Build the four lecture/problem pairs, update the leaf OUTLINE with titles/counts/time/line ranges and prerequisite decisions. Course/root/lecture outlines must point to the new active material and preserve backup discovery. Update only allowed status lines in folder 2.
2. No per-deck proof-number conflict or ambiguous reuse: names can repeat across lectures, stable IDs are local to their deck. Counts match outline sections/tables and navigation. Report the exact title/ID/page map and all splits.
3. Run four local lecture numerical/figure checks plus two problem checks. Include exact uniform-bin values; Gaussian entropy/noise MI; binary RD and finite Hamming-ball probability; Gaussian RD endpoints; Lloyd iteration costs; linear-layer counterexample; finite-d versus Gaussian-limit sign costs; QJL expectation/variance or seeded illustrative simulation; correct total-expectation residual formula; the three Table 1 values; all four historical-session answers. Numerical tests supplement, not replace, proof review.
4. Check every main slide both live **after animations** and in print. Prior-folder citation/counter collisions can be invisible in PDFs. Keep shared reference untouched; any needed remedy locally scoped. Re-read numerical axes, display/table budgets and captions at actual presentation size; no shrinking to pass.
5. Check all eight notes at the required narrow-note viewport, including displayed math inside indented details. Measure visible equation scroll width, not only whole-document width. Retain source/exam wording, all moved details, and genuine proof explanations. No placeholders, hidden incomplete packages, TODO figures or empty notes in the review submission.
6. Existing repository-wide outline lint has an unrelated trustworthy-ai absolute-path error and 7 warnings in the reviewer environment; distinguish those from new errors. Run scoped lint and integrity checks over all 16 HTML files.
7. Report plan issues before silently changing the argument, required content, assumptions, time, historical-problem selection or primary-source scope. Examples/row layouts may be split without a new argument; preserve the teaching budget. Do not revive the audited archive errors.
8. Initial handoff: **work-r1.md** with exact pushed SHA, draft and separate ID-only SHA, package completion, source/figure provenance, slide mappings, deviations/plan issues, all lint/numerical/render checks and any limit checkpoint. Review only names that commit. No child PR.
9. Approval then requires an unchanged-copy/log-only closeout touching only `log/2026-12-22-infotheory-w05-w08/`. Parent fast-forward only after verified closeout. No squash/rebase, force push, main edit, merge or later-folder drafting. Albert remains the final check.
