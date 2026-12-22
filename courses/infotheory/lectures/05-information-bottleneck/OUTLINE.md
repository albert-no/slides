# infotheory/lectures/05-information-bottleneck/ — Information bottleneck (weeks 11–12)

**Status: approved (reviewed 10a3354; closeout f3c7ef9)** (job `2026-12-22-infotheory-w11-w12`; parent `2026-12-22-infotheory-14week-refactor`). Rigorous mode: qualified statement → proof on slides → worked application; every displayed step is expanded in the paired note. Two 90-minute lectures and two 40-minute problem sessions. The problem sessions are cumulative practice on earlier weeks (P11 ↔ W1/W4 KL and MI, P12 ↔ W4 data processing), not IB homework.

**Units.** L11/L12 use `ln` and **nats** throughout, including every worked number; binary entropy `h` uses ln. P11/P12 use `log = log₂` and **bits**, as their exams do (`h₂`). Each deck declares its unit on the Contents slide. **Notation.** Data law `p(x,y)` fixed; stochastic encoder `q(t|x)` (L11) / `q_φ(t|x)` (L12); induced marginal `m(t)` / `m_φ(t)`; induced label conditional `b(y|t)` / `b_φ(y|t)`; joint `P(x,y,t) = p(x,y)q(t|x)` (Markov Y–X–T). L11: `B_β = I(X;T) − β I(T;Y)`, predictive distortion `d_q(x,t) = D(p(·|x) ‖ b(·|t))`, `a(y,t)` the induced joint law of (Y,T), with `b = a/m`. L12: reference `r(t)`, classifier `s_ψ(y|t)`, `J_λ = λ I(X;T) − I(T;Y)`, `R_r` (rate bound), `C` (cross-entropy), `L_λ = C + λ R_r`, gaps `G_ψ` and `D(m_φ ‖ r)`; `λ = 1/β` only for β > 0. P11: label `Z`, components `P, Q`, mixture `R`. P12: `Y₁ = F(X₁)`, `Y₂ = G(X₂)`, shared `X₀`, pair function `X₁₂`. Toy data (both lectures): E05 — A, N fair and independent, E ~ Bern(0.1), X = (A, N), Y = A ⊕ E; L12 adds independent B ~ Bern(0.2), T = A ⊕ B. Finite-positive laws are the proof setting. Reference path from this folder: `../../../../reference/`.

**Prerequisites (recalled on slides, not re-proved).** MI/KL/entropy and chain rules (L01, L04); data processing (L04 S31–S32); optimal prediction log-loss (L01, L04 S21a/b); the rate–distortion objective with an externally fixed distortion (L06 S07–S10); the Barber–Agakov bound and its exact conditional-KL gap (L09 S12–S14). Main slides state each fact on a Recall card; deck/ID pointers live in the notes and here.

## Files

| Week | Deck | Note | Slides | Time | Topic |
|---|---|---|---|---|---|
| 11 | `lecture11-information-bottleneck.html` | `lecture11-information-bottleneck-note.html` | 42 | 90 | Task-aware compression, the IB Lagrangian, relevance loss as a predictive KL with an RD form, interior stationarity and soft assignment |
| 11 | `problems11-js-information.html` | `problems11-js-information-note.html` | 22 | 40 | Midterm 2026 P3(a–c): mixture sampling, JS divergence = I(X;Z), one-bit maximum |
| 12 | `lecture12-supervised-vib.html` | `lecture12-supervised-vib-note.html` | 38 | 90 | Supervised VIB: rate bound with its gap, recalled BA bound, sign-correct objective with two exact gaps, Gaussian stochastic classifier |
| 12 | `problems12-processing-representations.html` | `problems12-processing-representations-note.html` | 21 | 40 | Midterm 2025 P3(a–b): processing both variables, shared deterministic information |

123 main slides, 123 note articles, 260 authored minutes. Slides carry `data-slide-id` (plan row IDs); the matching note `<article>` has the same ID, one per slide, same order. Splits (suffixes): `lecture11` S28a/b, S29a/b; `problems11` S05a/b. Exact checks in `checks/` (run from this folder; each prints ALL CHECKS PASSED and includes a mutation test that must fail): `check-ib.py` (L11), `check-vib.py` (L12), `check-problems11.py` (P11), `check-problems12.py` (P12). No figure files: every exhibit is inline HTML/SVG; SVG coordinates and displayed numbers are compared by the checks scripts (L12 S11 paths regenerate with `python3 checks/check-vib.py --print-s11`).

### ID → page map

| Deck | Map |
|---|---|
| L11 | S01–S27 = p1–27 · S28a p28 · S28b p29 · S29a p30 · S29b p31 · S30–S40 = p32–42 |
| L12 | S01–S38 = p1–38 |
| P11 | S01–S04 = p1–4 · S05a p5 · S05b p6 · S06–S21 = p7–22 |
| P12 | S01–S21 = p1–21 |

---

## lecture11-information-bottleneck.html — Information bottleneck (90 min)

Argument: compression is useful only relative to a task. With labels Y and an encoder that sees only X (Y–X–T), IB trades rate I(X;T) against relevance I(T;Y); on the E05 toy, keeping A halves the rate and beats the constant encoder above β* = ln 2 / v ≈ 1.883. The relevance loss I(X;Y) − I(T;Y) equals the expected predictive KL E D(p(·|X) ‖ b(·|T)), so IB has a rate–distortion form whose distortion moves with the encoder. Differentiating through m, a and b (not holding them fixed) gives the interior stationarity equation q(t|x) = m(t) e^{−β d_q(x,t)} / Z(x): similar predictive distributions share a cluster. A fixed point is not a certificate (q = m is one for every β).

| Section | Slides (title) | Min | Line |
|---|---|---|---|
| Title / Contents | S01 Information Bottleneck · S02 Contents | 2 | `:52-102` |
| **01 — Task-Aware Compression** | S03 divider · S04 Relevance Needs a Task · S05 The Encoder Sees Only the Input · S06 One Useful Bit, One Nuisance · S07 The Label Ignores the Nuisance · S08 Keeping A Halves the Rate · S09 Two Terms, One Tradeoff · S10 A Can Beat the Constant · S11 Processing Sets the Ceiling | 22 | `:105-310` |
| **02 — Relevance Loss** | S12 divider · S13 Prediction Supplies a Distortion · S14 Compare Predictive Distributions · S15 Relevance Decomposition · S16 Proof: Expand the Predictive KL · S17 Proof: Collapse Each Average · S18 Proof: Subtract the Entropies · S19 Zero Loss Preserves the Posterior · S20 IB Has an RD Form · S21 The Distortion Moves Too · S22 Nuisance Removal Loses No Relevance | 24 | `:313-452` |
| **03 — Encoder Self-Consistency** | S23 divider · S24 Vary Only the Encoder · S25 Marginals Follow the Encoder · S26 Interior Stationarity Gives Soft Assignment · S27 Derivation: Four Dependencies · S28a Proof 1: Write the Rate Through m · S28b Proof 1: The +1 Terms Cancel · S29a Proof 2: Write the Relevance Through a and m · S29b Proof 2: Differentiate the Relevance · S30 Proof 3: Enforce Row Normalization · S31 Proof 4: Isolate the Predictive KL · S32 Proof 4: Normalize the Exponential · S33 Three Coupled Distributions · S34 Proof Recap: Keep the Dependencies · S35 Similar Predictions Share a Cluster · S36 A Fixed Point Is Not a Certificate | 34 | `:455-671` |
| **04 — What Compression Keeps** (incl. closing) | S37 divider · S38 Label Prediction Need Not Reconstruct X · S39 Task, Distortion, Encoder · S40 Questions? | 8 | `:674-738` |

Proofs on slides: E05 toy law (S06 `:161`); constant-vs-A crossing (S10 `:266`); relevance decomposition (S15 `:348`, proof S16–S18 `:361-396`, expectation under p(x,y)q(t|x)); RD form (S20 `:409`); interior stationarity (theorem S26 `:489`, route S27 `:502`, proof S28a–S32 `:520-607`, labelled recap S34 `:637`); fixed point q = m (S36 `:660`). Scope: finite alphabets, positive joint and encoder, interior points; boundary KKT omitted explicitly; no global-optimality certificate, no algorithm or convergence theorem.

Checked calculations (`checks/check-ib.py`): E05 joint law and every toy number (ln 4, ln 2, v = ln 2 − h(0.1), β* ≈ 1.883, H(Y|A), H(Y|N)); S07/S08/S10 SVG coordinates; the relevance identity by enumeration on E05 and on random positive laws; finite-difference, row-preserving directional derivatives of rate and relevance against the analytic formula through m, a, b; the normalized Gibbs form and a fixed point on a structured 5×3 law; S36 (q = m fixed for β ∈ {0, .5, 1, 2, 4, 10}, B₄ = −0.7662 in the soft-A example); mutation tests (flipped exponent, m held fixed) must fail.

**Note.** Expands every derivative line, including which quantities each partial derivative holds fixed and the +1 cancellations; states the interior/positivity scope and the omitted boundary cases. Source locators: Tishby, Pereira and Bialek (1999) via E02–E06; archive `../backup/08-ib/ib1-foundations.html`.

## lecture12-supervised-vib.html — Supervised variational IB (90 min)

Argument: with a neural encoder, the induced marginal m_φ and posterior b_φ are typically intractable, so supervised VIB replaces them by a reference r and a classifier s_ψ. The rate bound R_r = I_φ(X;T) + D(m_φ ‖ r) (domination/finite-expectation scope) is derived; the Barber–Agakov relevance bound C = H_φ(Y|T) + G_ψ is recalled. Combined with the correct signs, L_λ = C + λ R_r = J_λ + H(Y) + G_ψ + λ D(m_φ ‖ r): an exact identity with two nonnegative gaps, so minimizing the trainable loss is indirect. The E05 toy (with E12's encoder noise) separates all terms. Training samples data and codes; a Gaussian encoder with standard-normal reference is stated as the mechanism; prediction averages over the code.

| Section | Slides (title) | Min | Line |
|---|---|---|---|
| Title / Contents | S01 Supervised Variational Information Bottleneck · S02 Contents | 2 | `:65-115` |
| **01 — A Supervised Bottleneck** | S03 divider · S04 Learn a Predictive Compression · S05 Fix the Law Before Bounding · S06 Two Induced Laws Are Hard · S07 Put the Weight on Rate · S08 A Larger Weight Penalizes Rate · S09 Noise on the Useful Bit Cuts Both Terms | 14 | `:118-245` |
| **02 — Two Tractable Bounds** | S10 divider · S11 Replace the Unknown Marginal · S12 Rate Bound With Its Gap · S13 Proof: Split the Log Ratio · S14 Proof (continued) — Collapse the Marginal · S15 Tightness Means Matching the Aggregate · S16 A Mismatched Reference Inflates the Bound · S17 The Reference Must Be Shared · S18 Recall: Prediction Leaves a KL Gap · S19 The Best Predictor Still Pays Label Noise | 24 | `:248-438` |
| **03 — The Supervised Objective** | S20 divider · S21 Combine Bounds With Correct Signs · S22 Two Gaps Explain the Surrogate · S23 Minimizing an Upper Bound Is Indirect · S24 The Toy Separates All Three Terms · S25 Better Approximations Need Not Compress More · S26 Zero Weight Removes the Rate Penalty · S27 The Supervised VIB Loss · S28 Data Replace the Outer Expectation · S29 Samples Replace the Inner Expectation | 25 | `:441-602` |
| **04 — A Stochastic Classifier** (incl. synthesis and closing) | S30 divider · S31 A Gaussian Encoder Samples Features · S32 Two Loss Paths Train One Encoder · S33 What the Optimizer Actually Sees · S34 Prediction Averages Over the Code · S35 Dimension Is Not Information · S36 Predict Labels, Not Inputs · S37 Rate, Prediction, Two Gaps · S38 Questions? | 25 | `:605-756` |

Proofs on slides: λ = 1/β rescaling (S07 `:185`); rate bound (S12 `:286`, proof S13–S14 `:301-325`); BA bound recalled with its exact gap (S18 `:399`); sign-correct combination (S21 `:449`); two-gap identity (S22 `:463`); toy decomposition (S24 `:501`); trainable loss (S27 `:567`); Gaussian encoder mechanism, stated only (S31 `:613`). No Gaussian-KL or pathwise-gradient derivation.

Checked calculations (`checks/check-vib.py`): exact E12 toy enumeration (rate 0.192745, R_r 0.336586, difference 0.143841; Bayes accuracy 0.74, h(0.26) = 0.573057; C 0.616247, gap 0.043190; at λ = 0.5, L_λ 0.784539, J_λ + H(Y) 0.669429, total gap ≈ 0.115110, rounded components 0.043190 and 0.071921; S25 closed gaps); rate identity, cross-entropy decomposition and two-gap identity on 200+ random finite laws, gaps closing at r = m and s = b; rate monotonicity along the noise family; SVG bar widths; S11 density plot, all 4 × 81 path vertices regenerated from the stated law and transform (`python3 checks/check-vib.py --print-s11` prints them); mutation tests (archive sign flip gives L 0.447954; swapped labels give C 0.810870) must fail.

**Note.** Expands each bound with its scope (finite Y; domination and finite expectations for the continuous rate identity), names the law of every expectation, and records the archive corrections: the correct archived objective (`../backup/08-ib/ib2-deep-learning.html` p24 L316–325, formula L321) versus the sign error in its Gaussian expansion (p25 L330, not copied), and the isotropic-encoder wording (p25 L329) against Alemi et al.'s diagonal encoder with r = N(0, I). Source locators: Alemi, Fischer, Dillon and Murphy (ICLR 2017; arXiv 1612.00410v4, §3 PDF pp. 3–4, §4.1 p. 5), E07–E12, E19. S11 is our illustrative law; S04 and S32 are original diagrams, not paper figures.

## problems11-js-information.html — JS divergence as information (40 min)

Source: Midterm 2026 (Apr 14, 2026), Problem 3(a–c), `../../overleaf/hwexam/midterm26.tex` L279–303 (key L309–345); question wording verbatim on S04, S05a/b, S06, S09, S15 (full text in the S04 note). Argument: a fair label Z picks P or Q, so the sample's law is the mixture R (a); the information the sample carries about its source is exactly the JS divergence, by the KL form and the entropy form (b); JS = 0 iff P = Q, and JS ≤ 1 bit with equality iff the supports are disjoint (c).

| Section | Slides (title) | Min | Line |
|---|---|---|---|
| Title / Contents | S01 JS Divergence as Information · S02 Contents | 1 | `:62-104` |
| **01 — Mixture Sampling** | S03 divider · S04 A Label Chooses a Distribution · S05a The Exam Averages P and Q Into R · S05b JS Averages Two KLs to the Mixture · S06 Work: Find the Law of X · S07 The Marginal of X Is the Mixture R | 8.5 | `:107-199` |
| **02 — Label Information** | S08 divider · S09 Work: Express JS Through I(X;Z) · S10 Proof: Each Ratio Compares a Component to R · S11 Proof (continued) — Average the Two KLs · S12 The Entropy Form Gives the Same Answer · S13 Different Components Leak the Label | 14.5 | `:202-272` |
| **03 — Maximum and Meaning** (incl. closing) | S14 divider · S15 Work: How Large Can JS Be? · S16 A Fair Binary Label Caps JS at One Bit · S17 Disjoint Supports Attain the Bound · S18 Both Endpoints Are Attained, Under Conditions · S19 Partial Overlap Leaves Label Uncertainty · S20 JS Measures What a Sample Says About Its Source · S21 Questions? | 16 | `:275-369` |

Student solving 11 min: S06 2, S09 5, S15 4. Answers on slides: (a) S07 `:192`; (b) S10–S11 `:224-242`, entropy form S12 `:245`; JS = 0 iff P = Q with posterior P(x)/(P(x)+Q(x)) (S13 `:255`); (c) S16 `:299`, attained S17 `:312`; endpoints and K = 1 (S18 `:321`). Working assumption K ≥ 2 labelled "ours, not exam text"; S19 is an instructor illustration (JS = 1 − h₂(¼) ≈ 0.188722 bits, posteriors .75/.25). The key's stray minus (L326) and bare conditional-KL notation (L334) are not copied.

Checked calculations (`checks/check-problems11.py`): 1,800 random pairs with K = 1…6 (zeros included): p_X = R, I = JS by KL, average-of-KLs and entropy forms, range [0, 1], symmetry, posterior; identical, point-mass and disjoint cases; S19 to 10 decimals (0.1887218755) with Bayes accuracy ¾; displayed deck values; mutation tests (flipped Q-term sign, swapped posterior) must fail.

## problems12-processing-representations.html — Processing and representations (40 min)

Source: Midterm 2025 (Apr 24, 2025), Problem 3(a–b), `../../overleaf/hwexam/midterm25.tex` L274–287 (key L310–328); question wording verbatim on S04, S11 (full text in the notes). Parts (c–d) (Ruzsa) are excluded. Argument: processing each side by its own function cannot raise MI — two data-processing steps along X₂→X₁→Y₁ and Y₁→X₂→Y₂, with no independence needed (a); a shared function X₀ and a pair function X₁₂ give H(X₁₂) + H(X₀) ≤ H(X₁) + H(X₂), by the chain rule plus (a) with Y₁ = Y₂ = X₀ (b); shared-bit illustrations show equality and strictness.

| Section | Slides (title) | Min | Line |
|---|---|---|---|
| Title / Contents | S01 Processing and Representations · S02 Contents | 1 | `:62-104` |
| **01 — Processing Both Variables** | S03 divider · S04 Part (a): Process Both Sides · S05 Recall: One Processing Step · S06 Work: Find a Two-Step Chain · S07 Proof: Process the First Variable · S08 Proof: Process the Second Variable · S09 Independence Was Never Required | 14 | `:107-195` |
| **02 — Shared Deterministic Information** | S10 divider · S11 Part (b): A Shared Function · S12 Two Functions, Different Roles · S13 Work: Combine Two Upper Bounds · S14 Proof: The Pair Bounds X12 · S15 Proof: Shared Information Bounds X0 · S16 Proof: Add and Cancel | 15 | `:198-277` |
| **03 — When Equality Holds** (incl. closing) | S17 divider · S18 A Shared Bit Attains Equality · S19 Discarding the Shared Bit Makes It Strict · S20 Functions Limit Retained Information · S21 Questions? | 10 | `:280-345` |

Student solving 10 min: S06 5, S13 5. Answers on slides: (a) S07 `:161`, S08 `:170`; (b) S14 `:251`, S15 `:260`, S16 `:270`; equality 3 + 1 = 2 + 2 (S18 `:288`) and strict 2 + 1 < 2 + 2 (S19 `:310`), both instructor illustrations. Working assumption: finite alphabets / finite entropies, labelled "ours, not exam text". X₀ is not called the maximum common information. The gap identity H(X₁) + H(X₂) − H(X₁₂) − H(X₀) = H(X₁,X₂|X₁₂) + I(X₁;X₂|X₀) is note-only (S19 note).

Checked calculations (`checks/check-problems12.py`): part (a) and the exam's route on 500 random dependent laws with random F, G; both shared-bit examples from all 8 outcomes; the gap identity on both examples, a fixed dependent law (gap ≈ 1.904456 bits; rounded slack terms 1.719361 and 0.185096) and 500 random shared laws; mutation tests (reversed DPI, wrong identity, unconditional I in the identity, swapped example, reversed (b)) must fail.

---

## Historical source mapping

Archived predecessors (read-only): `../backup/08-ib/ib1-foundations.html` and `ib2-deep-learning.html` with their notes.

| Archived page | Use | Active location |
|---|---|---|
| ib1 p4–9 (central question, Markov constraint, IB Lagrangian, DPI) | One finite label/nuisance example; Markov scope kept | L11 S04–S11 |
| ib1 p22–26 (RD recall, key identity, relevance-decomposition proof, IB = R(D), log-loss) | Reordered before stationarity; endogenous distortion qualified | L11 S13–S22 |
| ib1 p11–20 (optimization setup through reading the encoder) | Full derivation through m, a, b; split derivative; interior stationarity only | L11 S24–S36 |
| ib2 p20–25 (tractability, rate bound, proof, BA, VIB objective, architecture) | Supervised only; E07 sign error repaired; exact gaps and sign convention | L12 S04–S35 |
| Midterm 2026 P3(a–c) | Historical core; K ≥ 2 explicit; corrected key | P11 S04–S18 |
| Midterm 2025 P3(a–b) | Historical core; finite-entropy qualification | P12 S04–S16 |

**Intentionally omitted:** information-plane plots and the DNN debate, phase transitions (ib1 p27–34; ib2 p28–34); the generalization-bound theorem (ib2 p16–18); VAE/ELBO framing (ib2 p26); BA-iteration convergence, global optimality, Gaussian IB eigenanalysis; Gaussian-KL and pathwise-gradient derivations; Midterm 2025 P3(c–d) (Ruzsa).

**Held scope:** weeks 13–14 (folder 6) are not built in this job.
