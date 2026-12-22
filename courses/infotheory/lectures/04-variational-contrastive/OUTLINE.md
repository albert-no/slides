# infotheory/lectures/04-variational-contrastive/ — Variational and contrastive MI (weeks 9–10)

**Status: approved (reviewed 339d04a; closeout 5cfbecf)** (job `2026-12-22-infotheory-w09-w10`; parent `2026-12-22-infotheory-14week-refactor`). Rigorous mode: qualified statement → proof on slides → worked application; every displayed step is expanded in the paired note. Two 90-minute lectures and two 40-minute problem sessions. The problem sessions are cumulative practice on earlier weeks (P09 ↔ W6–W7 rate–distortion, P10 ↔ W2/W4 MI and AEP), not InfoNCE homework.

**Units.** L09/L10 use `ln` and **nats** throughout (scores enter exp/softmax); bits = nats/ln 2, declared on each Contents slide. P09/P10 use `log = log₂` and **bits**, as their exams do, declared on the title and an opening slide. **Notation.** L09: pair law `p_XY`, product `p_X p_Y`, ratio `r = p_XY/(p_X p_Y)`, predictor `q(x|y)`, critic `T` / `f`, reference law `Q`, tilt `Q_T`. L10: `K` candidates **including** the positive, positive slot `J` uniform, batch laws `M` (paired) and `Q₀` (all-product), index posterior `π`, critic posterior `q_f`, InfoNCE loss `L_K(f)`; CLIP encoders `g, h`, projections `W_I, W_T`, unit embeddings `u_i, v_j`, scores `S_ij = u_iᵀv_j/τ`, batch size `N = K`. P09: `d̃ = d + a`, `d* = b·d`, feasible set `𝓕_d(D)`, Gaussian `R_se(δ)`. P10: running sums `X_i`, information density `ι(x,y) = log r(x,y)`. Finite-positive laws are the proof setting; continuous extensions are note-only. Reference path from this folder: `../../../../reference/`.

**Prerequisites (recalled on slides, not re-proved).** L01 S16/S20–S23 cross-entropy, KL, Gibbs, units; L02 S24 WLLN/AEP; L04 S18 MI as KL, S21a/b conditional CE, S25 chain rule, S31–S32 data processing; L06 S07–S10 RD feasible sets; L07 S06–S15 Gaussian RD and endpoints. Main slides name the fact; deck/ID pointers live in the notes and here.

## Files

| Week | Deck | Note | Slides | Time | Topic |
|---|---|---|---|---|---|
| 9 | `lecture09-variational-mi.html` | `lecture09-variational-mi-note.html` | 36 | 90 | Joint vs product pairs, density-ratio classification, Barber–Agakov bound and conditional log-loss, Donsker–Varadhan bound, critics, population vs sample |
| 9 | `problems09-distortion-transforms.html` | `problems09-distortion-transforms-note.html` | 24 | 40 | Final 2024 P2(a–c): shifted, scaled and Gaussian distortion RD |
| 10 | `lecture10-infonce-clip.html` | `lecture10-infonce-clip-note.html` | 43 | 90 | InfoNCE as candidate classification, exact two-gap lower-bound proof, ln K ceiling, CLIP symmetric loss, zero-shot scoring |
| 10 | `problems10-mi-information-density.html` | `problems10-mi-information-density-note.html` | 20 | 40 | Midterm 2024 P1(1) cumulative coins; P1(3) information-density limit |

123 main slides, 123 note articles, 260 authored minutes. Slides carry `data-slide-id` (plan row IDs); the matching note `<article>` has the same ID, one per slide, same order. Splits (suffixes): `lecture10` S24a/b, S29a/b, S36a/b; `problems09` S05a/b, S10a/b; `problems10` S06a/b. Exact checks in `checks/` (run from this folder; each prints ALL CHECKS PASSED): `check-bounds.py` (L09), `check-infonce-clip.py` (L10), `check-problems09.py` (P09, also writes its three SVGs), `check-problems10.py` (P10). Figure provenance: `figures/PROVENANCE.md`.

### ID → page map

| Deck | Map |
|---|---|
| L09 | S01–S36 = p1–36 |
| L10 | S01–S23 = p1–23 · S24a p24 · S24b p25 · S25–S28 = p26–29 · S29a p30 · S29b p31 · S30–S35 = p32–37 · S36a p38 · S36b p39 · S37–S40 = p40–43 |
| P09 | S01–S04 = p1–4 · S05a p5 · S05b p6 · S06–S09 = p7–10 · S10a p11 · S10b p12 · S11–S22 = p13–24 |
| P10 | S01–S05 = p1–5 · S06a p6 · S06b p7 · S07–S19 = p8–20 |

---

## lecture09-variational-mi.html — Variational mutual information (90 min)

Argument: MI is a KL between the pair law and the product law, which we cannot evaluate from samples; two trainable objectives sit provably below it. A conditional predictor gives the Barber–Agakov bound, whose gap is an expected conditional KL (so better prediction tightens it). A real-valued critic gives the Donsker–Varadhan bound, attained by the log-ratio up to a constant. Both are population statements; a sample objective is an estimate and can exceed MI.

| Section | Slides (title) | Min | Line |
|---|---|---|---|
| Title / Contents / opening | S01 Variational Mutual Information · S02 Contents · S03 Dependence From Paired Data | 3 | `:54-141` |
| **01 — Joint and Product** | S04 divider · S05 Recall: MI Is KL · S06 Constructing Product Pairs · S07 The Density-Ratio Score · S08 Joint–Product Classification · S09 Class Odds Are Not MI | 14 | `:144-249` |
| **02 — Conditional Prediction** | S10 divider · S11 Predicting a Paired Target · S12 The Barber–Agakov Bound · S13 Proof: Insert the Predictor · S14 Proof: Identify the KL Gap · S15 Conditional Log-Loss Training · S16 A Noisy Binary Pair · S17 Better Prediction Closes the Gap · S18 Training Is Not MI Measurement · S19 Supervised Representation Learning | 27 | `:252-450` |
| **03 — Variational Critics** | S20 divider · S21 Reweighting a Reference Law · S22 The Donsker–Varadhan Bound · S23 Proof: Normalize the Tilt · S24 Proof: Expand the Tilted KL · S25 Proof: Rearrange and Attain · S26 Specializing DV to MI · S27 A One-Parameter Critic · S28 The Optimal Tilt Matches the Joint · S29 Neural Joint–Product Critics · S30 Population Versus Sample Objective · S31 A Sample Score Can Exceed MI · S32 Shuffling Can Retain Positives · S33 Better Objectives, Limited Conclusions · S34 Two Models, Different Jobs | 43.5 | `:453-749` |
| Synthesis / closing | S35 A Tractable Objective Has a Gap · S36 Questions | 2.5 | `:752-773` |

Proofs on slides: Bayes joint-vs-product posterior and log-odds = ln r (S08 `:215`); BA bound (S12 `:293`, proof S13 `:306`, S14 `:320`); DV bound (S22 `:507`, proof S23 `:523`, S24 `:537`, S25 `:549`), MI specialization (S26 `:562`); optimal tilt (S28 `:590`); sampled-DV counterexample (S31 `:663`); shuffled-pair mixture (S32 `:677`).

Checked calculations (`checks/check-bounds.py`): binary joint/product laws, ratios, MI and Bayes posterior; BA identity by enumeration; DV tilt, exact gap, equality and constant-shift invariance; every E09 plot point (S17, S28 inline SVG coordinates regenerated and compared); E06 sampled-DV counterexample; shuffled-pair mixture `(1/n)P + (1−1/n)Q` for n = 3 by enumeration, with off-diagonal pairs shown **not** independent.

**Note.** Expands every step; holds the continuous-support remarks (existence assumptions, no ∞ − ∞), source locators (Poole et al. 2019 for the BA and DV statements) and evidence E-IDs. Flagged unverified: the archive's Barber & Agakov (2003) attribution and its Donsker–Varadhan year 1983 are reported as the archive's, not verified against the original papers.

## lecture10-infonce-clip.html — InfoNCE and CLIP (90 min)

Argument: InfoNCE is a classification experiment — find the positive among K candidates (K includes it). The Bayes posterior over the slot is a normalized ratio, and the exact identity I(X;Y) − (ln K − L_K(f)) = D(M‖Q₀) + E_M D(π‖q_f) ≥ 0 proves the lower bound with two named gaps (batch and critic), so ln K − L_K ≤ ln K caps what can be certified. CLIP applies the experiment twice per batch (rows and columns) with a restricted dot-product critic; zero-shot classification reuses the same scores with prompts as candidates, without a calibrated-posterior guarantee.

| Section | Slides (title) | Min | Line |
|---|---|---|---|
| Title / Contents / opening | S01 InfoNCE and CLIP · S02 Contents · S03 Find the Paired Caption | 3.5 | `:62-136` |
| **01 — Candidate Classification** | S04 divider · S05 Recall: The Ratio Critic · S06 One Positive, K−1 Negatives · S07 A Softmax Over Positions · S08 Loss Is Not Bounded by ln K · S09 Bayes Identifies the Positive · S10 The Optimal Score Is a Ratio · S11 Candidate Context Changes the Posterior · S12 The InfoNCE Lower Bound · S13 Proof Route: Two Gaps · S14 Proof: Two Batch Laws · S15 Proof: Normalize the Batch Ratio · S16 Proof: Split the Positive Score · S17 Proof: Identify Index Uncertainty · S18 Proof: Identify the Batch KL · S19 Proof: Account for Critic Error · S20 Proof Recap: Both Gaps Are Nonnegative · S21 Finite Candidates Leave a Gap · S22 The Candidate Ceiling | 49 | `:139-456` |
| **02 — Paired Representation Learning** | S23 divider · S24a CLIP Learns From Paired Data · S24b Paired Items Sit on the Diagonal · S25 Normalize Both Embeddings · S26 A Matrix of Candidate Scores · S27 Image-to-Text Classification · S28 Text-to-Image Classification · S29a A Population Interpretation · S29b Each Direction Is an InfoNCE Experiment · S30 The Toy Batch Favors Its Diagonal · S31 The Row Gradient Is Contrastive · S32 Temperature Rescales Score Differences · S33 A Useful but Restricted Critic · S34 Negatives Need the Right Law | 28 | `:459-760` |
| **03 — Zero-Shot Scoring** | S35 divider · S36a Prompts Supply Candidate Texts · S36b The Image Is Scored Against Every Prompt · S37 Predict by Prompt Similarity · S38 Similarity Is Not Calibrated MAP | 7 | `:763-818` |
| Synthesis / closing | S39 One Loss, Distinct Claims · S40 Questions? | 2.5 | `:821-838` |

Proofs on slides: Bayes slot posterior (S09 `:218`); optimal critic = ln r + c(x) (S10 `:231`); InfoNCE bound (S12 `:256`, route S13 `:269`, proof S14–S19 `:282-386`, labelled recap S20 `:389`); ln K ceiling (S22 `:425`); CLIP corollary (S29a `:651`, finite (U,V) with p_UV > 0; direction reduction S29b `:664`); row gradient (S31 `:687`); ratio-vs-MAP (S38 `:808`).

Checked calculations (`checks/check-infonce-clip.py`, deterministic): full K = 2 candidate experiment with nonuniform marginals (Bayes slot posterior, both KL gaps, arbitrary/optimal/uniform critics, negative bound values, unbounded loss); S21 numbers (bound 0.065406 + batch gap 0.065406 = I 0.130812 nats); S22 ceiling points; CLIP toy batch (row/column/symmetric loss 0.407606 nats, unit-embedding realization), row gradient (−0.335, +0.245, +0.090), temperature table (0.622459, 0.731059); S21/S22/S31 inline SVG coordinates.

Figures: four crops of Radford et al., ICML 2021, Figure 1 (PDF p. 2, rendered at 600 dpi): `figures/lecture10-radford-fig1-p1-text.png` (S24a), `-p1-matrix.png` (S24b), `-p2-prompts.png` (S36a), `-p3-zeroshot.png` (S36b); crop boxes and command in `figures/PROVENANCE.md` and the S24a/b, S36a/b notes. Formulas and the learned-temperature remark cite §2.2 / Figure 3 (p. 3); the zero-shot recipe cites §2.5 (p. 4).

**Note.** Expands every proof line, states which law each expectation uses, and records that the S29a corollary is proved only for finite (U,V) with positive joint mass — the continuous-encoder case is stated as unproved. Source locators: van den Oord et al. 2018 (InfoNCE), Poole et al. 2019, Radford et al. 2021.

## problems09-distortion-transforms.html — Distortion transformations (40 min)

Source: Final 2024 (Jun 14, 2024), Problem 2(a–c), `../../exam/final24.tex` L104–143; question wording verbatim on S05a/b, S10a/b, S16 (full text in the notes). Argument: changing the distortion changes only the feasible set, never the objective — shift ⇒ R(D − a), positive scale ⇒ R(D/b), b = 0 ⇒ 0 for D ≥ 0 and +∞ for D < 0; the Gaussian part composes both with the known R_se.

| Section | Slides (title) | Min | Line |
|---|---|---|---|
| Title / Contents / opening | S01 Distortion Transformations · S02 Contents · S03 Recall: RD Minimizes over a Feasible Set | 2.5 | `:47-100` |
| **01 — Additive Shift** | S04 divider · S05a Problem 2 Fixes One Source · S05b Part (a): Add a Constant Cost · S06 Work (4 min) · S07 Shift the Distortion Budget · S08 A Shift Moves the Curve Right by a | 11 | `:103-172` |
| **02 — Multiplicative Scale** | S09 divider · S10a Part (b): A Nonnegative Cost, Scaled · S10b Part (b): Find R* in Terms of R · S11 Work (4 min) · S12 Positive Scaling Changes the Budget · S13 Zero Cost Requires No Rate · S14 Scaling Stretches the Distortion Axis | 12 | `:175-252` |
| **03 — Gaussian Application** | S15 divider · S16 Part (c): Scaled and Shifted Squared Error · S17 Work (5 min) · S18 Recall: Gaussian RD, Then Substitute · S19 The Complete Piecewise Answer · S20 With σ² = 1, the Rate Vanishes at D = 8 | 13 | `:255-330` |
| Synthesis / closing | S21 Transform the Constraint, Then Apply a Known R · S22 Questions | 1.5 | `:333-351` |

Answers on slides: (a) S07 `:156`; (b) S12 `:226`, S13 `:236`; (c) S19 `:313`. Repairs to the answer key, marked as ours: the b = 0 case with D < 0, and the D ≤ 3 endpoint (+∞, no logarithm evaluated there). Working scope σ² > 0 is labelled ours.

Checked calculations (`checks/check-problems09.py`): feasible-set transformations, the b = 0 convention, all Gaussian regimes and endpoints, every plot checkpoint. Figures (instructor illustrations, σ² = 1): `figures/problems09-shift.svg` (S08, a = 1), `problems09-scale.svg` (S14, b = 2), `problems09-gaussian.svg` (S20); regenerate with `python3 checks/check-problems09.py`.

## problems10-mi-information-density.html — MI and information density (40 min)

Source: Midterm 2024 (Apr 26, 2024), `../../overleaf/hwexam/midterm24.tex` — Problem 1(1) L62–67 (key L152–160), Problem 1(3) L93–96 (key L185–193); questions verbatim on S04/S11. Argument: one finite observation — fresh independent coins after X₂ make the chain-rule tail vanish, so I(X₁;X₂,…,Xₙ) = I(X₁;X₂) = ½ bit; a long block — iid factorization turns the normalized log-ratio into a sample mean of ι, so the weak law gives I(X;Y) in probability (AEP gives the same). Two sections, so no Contents slide.

| Section | Slides (title) | Min | Line |
|---|---|---|---|
| Title / opening | S01 MI and Information Density · S02 Recall: The Chain Rule Splits Joint Observations | 2.5 | `:53-75` |
| **01 — Cumulative Coins** | S03 divider · S04 Midterm 2024: Problem 1(1) · S05 Work (5 min) · S06a Later Sums Add Only Fresh Coins · S06b The Chain Rule Drops the Future · S07 Two Coins Give Four Equally Likely Pairs · S08 Only the Middle Sum Is Ambiguous · S09 Every Longer Observation Gives Half a Bit | 16.5 | `:78-168` |
| **02 — Information-Density Limit** | S10 divider · S11 Midterm 2024: Problem 1(3) · S12 Work (5 min) · S13 The Block Ratio Is a Product of Pair Ratios · S14 Logs Turn the Product Into an IID Average · S15 The Limit Is Mutual Information · S16 AEP Gives the Same Answer · S17 Information Density Can Be Negative | 19 | `:171-257` |
| Synthesis / closing | S18 Structure and Averaging Reveal Information · S19 Questions | 2 | `:260-284` |

Answers on slides: P1(1) S06b `:126`, S09 `:162`; P1(3) S15 `:222`, AEP route S16 `:234`. Working scopes labelled "ours, not exam text": n ≥ 2 (S04), finite alphabets (S11). S17 is an instructor illustration (E09 binary source).

Checked calculations (`checks/check-problems10.py`): exact joint laws for n = 2…6 and I = ½ bit; H(X₁|X₂) = ½; conditional independence; block factorization for n = 1…4 on a finite positive model; E ι = H(X) + H(Y) − H(X,Y); S17 values (log₂ 3/2 ≈ 0.584963, −1, mean 0.188722 bits). The WLLN step is a proof on the slides, not simulated. No figure files; all exhibits inline.

---

## Historical source mapping

Archived predecessors (read-only): `../backup/05-mi/mi1-bounds.html` and `mi2-infonce-clip.html` with their notes.

| Archived page | Use | Active location |
|---|---|---|
| mi1 p5, p7 (MI as KL; what can be computed) | Recall; unknown MI vs trainable objective | L09 S03–S07, S18 |
| mi1 p8–9 (density ratio, critic classifier) | Bayes ratio with equal-prior and sampling qualifiers | L09 S06–S09, S29, S32 |
| mi1 p11–14 (BA) | Full elementary proof; conditional log-loss | L09 S11–S19 |
| mi1 p16–20 (DV) | Normalized-tilt proof, finite-positive setup, equality | L09 S21–S30 |
| mi1 p21–34 (MINE, NWJ, variance, f-dual) | Omitted except the population/sample caution | L09 S30–S34 |
| mi2 p6–10 (sampling, bound, optimal critic) | K includes the positive, uniform slot, ratio optimum | L10 S05–S12 |
| mi2 p8–9 (split/Jensen proof) | **Replaced** by the exact two-KL-gap proof | L10 S13–S21 |
| mi2 p12–15, p18 (dual encoders, symmetric loss, matrix) | Both directions; scoped population interpretation | L10 S24–S34 |
| mi2 p16–17 (Mercer/PSD) | Removed; only the restricted dot-product critic | L10 S33 |
| mi2 p20–22 (zero-shot, ratio/MAP) | Operational recipe; no Bayes guarantee for arbitrary prompts | L10 S36–S38 |
| mi2 p26 (batch size) | ln K ceiling, not an accuracy claim | L10 S22 |

**Intentionally omitted:** MINE/NWJ/f-divergence catalogue, variance results and the four-bound comparison table (mi1 p21–34, mi2 p25); prompt benchmarks and unsourced numbers (mi2 p23); the old InfoNCE Jensen proof; "shuffle = product" without qualification; Mercer/PSD argument; "asymptotically lossless" finite embedding; "near-optimal Bayes classifier" for arbitrary prompts; BYOL-as-contrastive; numerical dimension cutoffs. No generative-model unit.

**Held scope:** weeks 11–14 (folders 5–6, including the brief diffusion unit) are not built in this job.
