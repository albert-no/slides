# infotheory/lectures/06-vae-diffusion/ — ELBO, VAE and a brief diffusion connection (weeks 13–14)

**Status: approved (reviewed fffb4ea; closeout 9cd22e4)** (job `2026-12-22-infotheory-w13-w14`, plan-v2; parent `2026-12-22-infotheory-14week-refactor`). Rigorous mode: qualified statement → proof on slides → worked example; every displayed step is expanded in the paired note. Two 90-minute lectures and two 40-minute problem sessions. The problem sessions are historical exam problems: P13 is rate–distortion practice (weeks 5–6 material), P14 is a variational-bound exercise that uses the L13 ELBO.

**Units.** L13/L14 use `ln` and **nats**. P13/P14 use `log = log₂` and **bits**, as their exams do; P14 converts every illustration value from nats. Each deck declares its unit on the Contents slide. **Notation (shared by L13/L14).** Prior `p(z)` fixed; decoder `p_θ(x|z)`; encoder `q_φ(z|x)`; ELBO `ℰ_{θ,φ}(x)`; negative bound `J = C + K` with reconstruction cost `C = −E_q ln p_θ(x|Z)` and prior KL `K = D(q_φ(·|x) ‖ p)`; gap `G(x) = D(q_φ(·|x) ‖ p_θ(·|x)) = J(x) + ln p_θ(x)`; aggregate `m_φ`. L14: encoder `N(μ, diag σ²)`, `σ = e^ρ`; decoder `N(f_θ(z), τ² I)` with `τ` fixed; diffusion `β_t`, `ᾱ_t`, posterior `μ̃_t, β̃_t`, noise predictor `ε_θ`, weights `w_t`, terms `L_T, L_{t−1}, L_0`. P13: error `Z = U ⊖ V` (mod 3), `φ(D)` (exam's `\phi`, typeset `\varphi`). P14: star forward law `q`, whole-tail model `p_θ`, alias `X^{(n:N)}`, groups `R`, `K_n`, `K_prior`. Reference path from this folder: `../../../../reference/`.

**Prerequisites (recalled on slides, not re-proved).** KL nonnegativity and Jensen; entropy and MI chain rules; the RD function and its feasible set (folder 03) for P13; the rate identity `E_X D(q_φ(·|X) ‖ p) = I_q(X;Z) + D(m_φ ‖ p)` (`../05-information-bottleneck/lecture12-supervised-vib.html` S12, proof S13–S14), recalled on L13 S26. Main slides state each fact on a Recall card; file pointers live in the notes and here.

## Files

| Week | Deck | Note | Slides | Time | Topic |
|---|---|---|---|---|---|
| 13 | `lecture13-variational-inference.html` | `lecture13-variational-inference-note.html` | 38 | 90 | Latent models; ELBO by importance reweighting + Jensen; gap = posterior KL; reconstruction/prior-KL split; average prior KL vs rate; amortized training |
| 13 | `problems13-ternary-rate-distortion.html` | `problems13-ternary-rate-distortion-note.html` | 26 | 40 | Final 2025 P3(a–b): ternary Hamming RD, Shannon lower bound, plateau of φ(D), attaining law |
| 14 | `lecture14-gaussian-vae-diffusion.html` | `lecture14-gaussian-vae-diffusion-note.html` | 43 | 90 | Gaussian KL and reconstruction; pathwise gradients; a trainable VAE; 20-minute diffusion connection (weighted denoising, boundary terms) |
| 14 | `problems14-star-variational-bound.html` | `problems14-star-variational-bound-note.html` | 25 | 40 | Final 2024 P4: star-factorized variational bound with a whole-tail model |

132 main slides, 132 note articles, 260 authored minutes. Slides carry `data-slide-id` (plan row IDs); the matching note `<article>` has the same ID, one per slide, same order. Splits (suffixes): `lecture14` S04a/b, S36a/b; `problems13` S05a/b, S07a/b, S09a/b; `problems14` S08a/b, S21a/b. Exact checks in `checks/` (run from this folder; each prints ALL CHECKS PASSED and includes mutation tests that must fail): `check-elbo.py` (L13), `check-gaussian-diffusion.py` (L14), `check-problems13.py` (P13), `check-problems14.py` (P14).

**Figures.** Two unedited paper crops, both from PDF page 2 at 300 dpi with the caption excluded; `$PDF` is the arXiv PDF of the cited version (provenance: `figures/PROVENANCE-P1.md`, `figures/PROVENANCE-P2.md`):
- `figures/lecture13-kingma2014-fig1.png` (L13 S05) — Kingma & Welling, arXiv 1312.6114v11, Fig. 1: `pdftoppm -png -r 300 -f 2 -l 2 -x 1080 -y 328 -W 390 -H 392 -singlefile "$PDF" figures/lecture13-kingma2014-fig1`
- `figures/lecture14-ho2020-fig2.png` (L14 S28) — Ho, Jain & Abbeel, arXiv 2006.11239v2, Fig. 2: `pdftoppm -png -r 300 -f 2 -l 2 -x 645 -y 288 -W 1260 -H 204 -singlefile "$PDF" figures/lecture14-ho2020-fig2`

All other exhibits are inline HTML/SVG. Generated geometry regenerates from the checks: L13 S09/S18 bars `python3 checks/check-elbo.py --print-s09 | --print-s18`; L14 S09/S36a bars `python3 checks/check-gaussian-diffusion.py --print-s09 | --print-s36a`; P13 S14 plot `python3 checks/check-problems13.py --print-s14`; P14 S21 numbers `python3 checks/check-problems14.py --print-s21`.

### ID → page map

| Deck | Map |
|---|---|
| L13 | S01–S38 = p1–38 |
| L14 | S01–S03 = p1–3 · S04a p4 · S04b p5 · S05–S35 = p6–36 · S36a p37 · S36b p38 · S37–S41 = p39–43 |
| P13 | S01–S04 = p1–4 · S05a p5 · S05b p6 · S06 p7 · S07a p8 · S07b p9 · S08 p10 · S09a p11 · S09b p12 · S10–S23 = p13–26 |
| P14 | S01–S07 = p1–7 · S08a p8 · S08b p9 · S09–S20 = p10–21 · S21a p22 · S21b p23 · S22–S23 = p24–25 |

---

## lecture13-variational-inference.html — Variational inference and the ELBO (90 min)

Argument: a latent model generates easily but scores with difficulty, because ln p_θ(x) needs the latent integral. Reweighting by any encoder q_φ(·|x) on a common support and applying Jensen once gives the ELBO; equality needs constant ratios, and the exact gap is the posterior KL D(q_φ(·|x) ‖ p_θ(·|x)), so matching the posterior raises the bound while the model stays fixed. The same bound splits into reconstruction minus the prior KL D(q_φ(·|x) ‖ p) — a different KL target. Averaged over data, the prior KL equals I_q(X;Z) + D(m_φ ‖ p), so it bounds information but is not a bitstream. Amortized training minimizes J = C + K; a higher bound can hide a lower likelihood, and a one-draw estimate is not a bound. E04 binary toy throughout.

| Section | Slides (title) | Min | Line |
|---|---|---|---|
| Title / Contents | S01 Variational Inference and Latent Learning · S02 Contents | 2 | `:56-106` |
| **01 — Latent Models** | S03 divider · S04 Generate Easily, Score with Difficulty · S05 A Model and a Recognition Rule · S06 Neural Decoders Complicate the Integral · S07 A Binary Latent Model Exposes Every Quantity · S08 Observation Changes the Latent Law · S09 Choose a Tractable Encoder · S10 Two Parameter Sets, Two Jobs | 18 | `:109-243` |
| **02 — A Bound and Its Gap** | S11 divider · S12 Fix the Support First · S13 Proof: Reweight the Latent Sum · S14 Proof (continued) — Apply Concavity Once · S15 Constant Ratios Close Jensen · S16 The Gap Is Posterior KL · S17 Proof: Insert Bayes · S18 Matching the Posterior Raises the Bound · S19 The Model Can Stay Fixed · S20 An Estimate Is Not a Bound | 25 | `:246-394` |
| **03 — Reconstruction and Rate** | S21 divider · S22 Two Factorizations, Two Questions · S23 Proof: Split the Joint · S24 Prior KL Is Not Posterior KL · S25 Reconstruction Depends on the Likelihood · S26 Recall: Average Prior KL Bounds Information · S27 Aggregate Matching Still Allows Information · S28 A Rate Term Is Not a Bitstream | 20 | `:397-533` |
| **04 — From Bound to Learning** (incl. closing) | S29 divider · S30 Amortize Inference Across Data · S31 Optimize the Negative Bound · S32 A Higher Bound Can Hide Worse Likelihood · S33 Training and Generation See Different Inputs · S34 Two Networks, One Objective · S35 Zero Prior KL Drops Input Information · S36 Gaussian Choices Make Training Concrete · S37 One Bound, Two KL Roles · S38 Questions | 25 | `:536-729` |

Proofs on slides: support scope (S12 `:254`); ELBO by reweighting + Jensen (S13–S14 `:268-291`); equality condition (S15 `:294`); gap = posterior KL (S16 `:308`, proof S17 `:322`); reconstruction / prior-KL split (S22 `:405`, proof S23 `:430`); rate identity recalled (S26 `:478`); estimator counterexample (S20 `:383`); higher bound, lower likelihood (S32 `:595`); zero prior KL ⇒ no input information (S35 `:683`). Gaussian choices are stated only (S36 `:697`); their derivations are L14.

Checked calculations (`checks/check-elbo.py`): E04 joint, posterior, importance identity, Jensen, posterior-KL gap and decomposition for both encoders; the one-draw estimator counterexample; the two-decoder comparison (S32); the E05 rate identity and the zero-rate converse counterexample; random positive finite laws; displayed deck numbers and S09/S18 bar geometry; mutation tests (flipped sign, swapped KL target, missing support) must fail.

**Note.** Expands every displayed step, states the support / finiteness scope, keeps the two KL targets apart, and records that τ fixed is our simplification (S36). Source locators: Kingma & Welling, arXiv 1312.6114v11 (§2.1 PDF p3; Eq. (8) PDF pp3–4; Fig. 1 PDF p2) via E02–E05; archive `../backup/07-diffusion/diff1-vae-elbo.html`.

## lecture14-gaussian-vae-diffusion.html — Gaussian VAE and a brief diffusion connection (90 min)

Argument: fixing a Gaussian prior, diagonal Gaussian encoder and Gaussian decoder with fixed τ makes both terms of J concrete. The prior KL is analytic, ½ Σ_j(μ_j² + σ_j² − 1 − ln σ_j²), proved from the log-density ratio and two Gaussian moments; reconstruction is a scaled squared error plus a constant, and its expectation includes the encoder variance. Gradients through a changing law use the pathwise map z = μ + σ ε (stated domination condition); a quadratic checks the gradient, and one draw can reverse the ρ component (wrong sign; the joint step still descends here). A scalar VAE assembles C, K, J and the gap. Diffusion is the same latent bound with a fixed Gaussian encoder: the bound has terminal, interior and reconstruction terms, the conditional Gaussian supplies the interior target, shared covariance turns each KL into mean regression, noise prediction reparameterizes the mean, and dropping the time weights changes the objective.

| Section | Slides (title) | Min | Line |
|---|---|---|---|
| Title / Contents | S01 Gaussian VAEs and Denoising · S02 Contents | 2 | `:58-116` |
| **01 — Gaussian Loss Terms** | S03 divider · S04a Recall: The Negative Bound and Its Gap · S04b Fix Three Gaussian Choices · S05 Gaussian Prior KL Is Analytic · S06 Proof: Subtract Log Densities · S07 Proof (continued) — Take Gaussian Moments · S08 Proof (continued) — Sum Coordinates, Check Equality · S09 A Scalar Encoder Pays Two Costs · S10 Gaussian Reconstruction Is Scaled MSE · S11 Expected Error Includes Encoder Variance · S12 Shared Covariance Leaves Only Mean Error | 24 | `:119-268` |
| **02 — Pathwise Gradients** | S13 divider · S14 A Changing Law Has a Derivative · S15 Separate Noise from Parameters · S16 Proof: Rewrite the Expectation · S17 Proof (continued) — Differentiate the Map · S18 A Quadratic Checks the Gradient · S19 One Draw Can Reverse a Component · S20 Decoder Parameters Have a Direct Route | 20 | `:271-416` |
| **03 — A Trainable VAE** | S21 divider · S22 Estimate Reconstruction, Keep KL Exact · S23 Two Loss Paths Train the Encoder · S24 A Scalar VAE Checks the Whole Loss · S25 Reconstruction and Generation Differ · S26 Variance Sets the Relative Scale | 14 | `:419-547` |
| **04 — A Brief Diffusion Connection** | S27 divider · S28 A Fixed Encoder, Learned Reverse Kernels · S29 Noise Has a Known Marginal · S30 The Reverse Chain Is a Model · S31 Apply the Same Latent Bound · S32 The Bound Has Three Kinds of Terms · S33 A Conditional Gaussian Supplies the Target · S34 Gaussian KL Becomes Mean Regression · S35 Predict Noise Through the Mean · S36a Equal Noise Errors, Unequal Bound Costs · S36b Dropping Weights Changes the Objective | 20 | `:550-697` |
| **05 — Reading the Objective** (incl. closing) | S37 divider · S38 Terminal KL Need Not Vanish · S39 A Fixed Encoder Is a Choice · S40 One Bound, Two Models · S41 Questions | 10 | `:700-779` |

Proofs on slides: Gaussian prior KL (S05 `:156`, proof S06–S08 `:170-204`); reconstruction as scaled MSE (S10 `:229`) and its expectation (S11 `:243`); shared-covariance lemma (S12 `:256`); pathwise gradient (S15 `:292`, proof S16–S17 `:323-347`); quadratic check (S18 `:350`) and one-draw counterexample (S19 `:363`); assembled scalar VAE (S24 `:489`); diffusion: marginal (S29 `:569`), bound and its three kinds of terms (S31–S32 `:597-622`), conditional-Gaussian target (S33 `:625`), mean-KL → regression (S34 `:639`), noise parameterization (S35 `:651`), weights (S36a–S36b `:664-697`), terminal KL (S38 `:708`). No posterior or score derivation beyond the stated target (Tweedie, score matching, SDEs and samplers are out of scope).

Checked calculations (`checks/check-gaussian-diffusion.py`): Gaussian KL against quadrature and the general multivariate formula; reconstruction expectations; μ / ρ = ln σ derivatives against finite differences and Gauss–Hermite pathwise expectations; one-draw values; optional fixed-seed Monte Carlo (seed 20261222, stated tolerance, never an exact unbiasedness claim); the E08 assembled loss and gap; E10 posterior coefficients against the conditional-Gaussian calculation; mean-KL = weighted noise-MSE on random schedules and vectors; E11 weights and terminal KL; displayed numbers and S09/S36a bar geometry; mutation tests (missing ½, log-variance confusion, removed time weights, t = 1 interior division) must fail.

**Note.** Expands each proof and states the regularity used (domination for the pathwise derivative, fixed τ). Source locators: Kingma & Welling, arXiv 1312.6114v11 (§2.3–2.4, §3, Appendix B PDF pp10–11, Appendix C.2 PDF p11); Ho, Jain & Abbeel, arXiv 2006.11239v2 (Fig. 2 PDF p2; Appendix A Eqs. (17)–(22)) via E02, E06–E11; archive `../backup/07-diffusion/diff1-vae-elbo.html`, `diff2-diffusion.html`.

## problems13-ternary-rate-distortion.html — Ternary rate–distortion (40 min)

Source: Final 2025 (June 12, 2025), Problem 3(a–b), `../../exam/final25.tex` L243–271 (solution L278–293), E12; S04, S05b, S17 adapted (full exam wording in the notes); S05a verbatim. Argument: with Z = U ⊖ V, subtraction mod 3 only relabels for fixed v, so I(U;V) = H(U) − H(Z|V) ≥ H(U) − H(Z) ≥ H(U) − φ(D), and minimizing over feasible channels gives the Shannon lower bound (a); equality needs Z ⊥ V and H(Z) = φ(D). Splitting error occurrence from error value gives φ(D) = h₂(D) + D up to D = 2/3 and log 3 after (plateau: the budget need not be spent). For uniform U, V uniform with independent noise Z ~ (1 − e*, e*/2, e*/2), e* = min(D, 2/3), attains the bound, so R(D) = log 3 − h₂(D) − D on [0, 2/3] and 0 after (b).

| Section | Slides (title) | Min | Line |
|---|---|---|---|
| Title / Contents | S01 Ternary Rate–Distortion · S02 Contents | 1 | `:61-103` |
| **01 — Error and Lower Bound** | S03 divider · S04 Part (a): Ternary Hamming Loss · S05a φ(D) Is a Constrained Maximum · S05b Target: The Shannon Lower Bound · S06 Work: Justify the Four Steps · S07a For Fixed v, Subtraction Only Relabels · S07b Proof: Steps (i) and (ii) Hold Given V · S08 Proof: Removing the Conditioning, Step (iii) · S09a Proof: The Budget Makes Z Feasible, Step (iv) · S09b Every Feasible Channel Obeys the Bound · S10 Equality Needs Two Conditions | 16 | `:106-230` |
| **02 — Optimize Error Entropy** | S11 divider · S12 Split Error Occurrence from Error Value · S13 The Maximum Stops at Two Thirds · S14 The Entropy Bound Has a Plateau · S15 At Unit Budget, Use Less Error | 8 | `:233-311` |
| **03 — Attain the Bound** (incl. closing) | S16 divider · S17 Part (b): Uniform Source · S18 Work: Build an Independent Error · S19 Choose the Noise, Then Add It · S20 The Construction Preserves Uniformity · S21 The Ternary RD Formula Follows · S22 A Quarter Error Costs About Half a Bit · S23 Questions | 15 | `:314-399` |

Student solving 8 min: S06 4 (`:156`), S18 4 (`:335`). Answers on slides: chain steps (i)–(iv) S07b–S09a `:180-208`; bound for every feasible channel S09b `:211`; equality conditions S10 `:223` (our addition; the exam hint names only (iv)); φ(D) S12–S14 `:241-290`; part (b) construction S19–S21 `:345-379`. Instructor illustrations, labelled: S15 (D = 1), S22 (D = ¼: I = log 3 − φ(¼) ≈ 0.5237 bits).

Checked calculations (`checks/check-problems13.py`): mod-3 bijections and the S07a table; the chain and the exact gap identity on 2,000 random feasible laws (zeros included); H(Z) ≤ h₂(e) + e with the equal-split equality; φ(D) by brute force on a 1/240 grid including 0, 2/3, 1; the attaining construction (uniformity, distortion ≤ D, I = bound); the exact D = ¼ table; S14 plot vertices; mutation tests (wrong branch past 2/3, forcing e = D) must fail.

## problems14-star-variational-bound.html — Star-factorized variational bound (40 min)

Source: Final 2024 (June 14, 2024), Problem 4, `../../exam/final24.tex` L177–200 (solution L202–214), E13; question wording verbatim on S04, S06, S07, S08a (full text in the notes). Argument: the forward law is a star — every noisy X^{(n)} is drawn from the clean X^{(0)} — while the model may use the whole tail. Expanding the model log into N + 1 factors, pairing each forward factor once, and conditioning on the clean variable and the tail (star conditional independence: q(x^{(n−1)} | x^{(0)}, x^{(n:N)}) = q(x^{(n−1)} | x^{(0)})) turns each paired average into a negative KL, giving L(θ) = R − Σ_{n=2}^N K_n − K_prior. A Markov forward chain would change the KL targets.

| Section | Slides (title) | Min | Line |
|---|---|---|---|
| Title / Contents | S01 A Star-Factorized Variational Bound · S02 Contents | 1 | `:53-95` |
| **01 — Read the Factorizations** | S03 divider · S04 The Exam Gives a Star Forward Law · S05 Conditional Independence Is Not Marginal Independence · S06 The Model May Use the Whole Tail · S07 Recall: The Averaged ELBO Is a Lower Bound · S08a The Task: Three Groups Form the Target · S08b Two Different KL Penalties, Each With Its Own Outer Law | 10 | `:98-185` |
| **02 — Expand and Condition** | S09 divider · S10 Work: Pair the Factors · S11 Proof Route: Four Operations · S12 Proof Step 1: Expand the Model Log · S13 Proof Step 2: Match Each Forward Factor Once · S14 Proof Step 3: Condition on the Clean Variable and Tail · S15 Proof Step 4a: Each Interior Average Is a Negative KL · S16 Proof Step 4b: The Prior Average Is −K_prior · S17 Work: Assemble and Check Signs · S18 Proof Recap: One Factorization Chain | 22 | `:188-288` |
| **03 — Check the Identity** (incl. closing) | S19 divider · S20 Two Latents Already Need Both KL Penalties · S21a A Binary Star With a Whole-Tail Model · S21b Enumeration Matches the Decomposition · S22 The Forward Factorization Fixes Each KL Target · S23 Questions | 7 | `:291-363` |

Student solving 8 min: S10 3 (`:196`), S17 5 (`:271`). Answers on slides: proof S12–S16 `:221-268`, recap S18 `:282`; N = 2 diagram S20 `:299`. Working assumptions (N ≥ 2, 0 < ᾱ_n < 1, finite expected log ratios) labelled "ours, not exam text" (S04). Instructor illustrations, labelled: S21a–S21b (E13 binary star; −L ≈ 1.126187 bits = 0.484715 + 0.363400 + 0.278072, gap ≈ 0.126187 bits over the fair 1-bit marginal), S22 (Markov contrast).

Checked calculations (`checks/check-problems14.py`): E13 binary star enumerated over all 8 outcomes (direct L = R − K₂ − K_prior; fair model marginal; gap = averaged posterior KL; nats / ln 2 = bits); random positive finite star laws (N = 2…4) for identity, bound and gap; star conditional independence and its failure without x^{(0)}; Markov forward chains (star targets fail, bound still holds); displayed deck numbers; mutation tests (flipped KL sign, unjustified Markov substitution) must fail.

---

## Historical source mapping

Archived predecessors (read-only): `../backup/07-diffusion/diff1-vae-elbo.html` and `diff2-diffusion.html` with their notes.

| Archived page | Use | Active location |
|---|---|---|
| diff1 (latent models, ELBO, gap, decomposition) | Support scope explicit; two KL targets kept apart; finite toy | L13 S04–S37 |
| diff1 p15, p21–24 (Gaussian KL, Gaussian decoder, reparameterization) | Full KL proof; fixed τ; pathwise regularity stated | L14 S04a–S26 |
| diff2 (hierarchical-VAE view of diffusion) | 20-minute connection; weighted denoising and boundary terms only | L14 S27–S40 |
| Final 2025 P3(a–b) | Historical core; plateau and equality conditions added | P13 S04–S22 |
| Final 2024 P4 | Historical core; star law and whole-tail model preserved | P14 S04–S22 |

**Intentionally omitted:** VAE variants and posterior-collapse mitigation; score matching, Tweedie, SDEs and samplers; diffusion ELBO ≡ DSM (archive `diff3-parameterizations.html`).
