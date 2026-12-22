# infotheory/lectures/03-lossy-quantization/ — Lossy compression and quantization (weeks 5–8)

**Status: approved (reviewed 3cbd10d; closeout 6e8a9ee)** (job `2026-12-22-infotheory-w05-w08`; parent `2026-12-22-infotheory-14week-refactor`). Rigorous mode: qualified statement → proof on slides → worked application; every displayed step is expanded in the paired note. Four 90-minute lectures and four 40-minute problem sessions; each session revisits the previous week (P05 ↔ W4, P06 ↔ W5, P07 ↔ W6, P08 ↔ W7). Notation continues folders 1–2: `log` = log₂ (bits), `ln` natural log, continuous formulas keep their `log₂ e` factors; finite-alphabet facts appear as **Recall** cards, not re-proved. Exception: `problems06` works in **nats**, as the original exam does, and says so on S02. Per-deck symbols: L5 `X` continuous scalar, `Z` noisy observation; L6 source `X`, reproduction `X̂`, distortion `d(x, x̂)`, `R_I(D)` (information) vs `R_op(D)` (operational) until Shannon's theorem identifies them, codebook size `M` vs random message `J`, selector `Θ`, encoder `f`; L7 Gaussian variance `σ²`, cell boundaries `τ`, representatives `c`, bit-width `b`, activation `a`, weight error `e`; L8 fixed unit vector `x`, dimension `d`, random orthogonal `Π`, query `v`, Gaussian sketch `S`, attention weights `a_{t,s}`; norms and residual scale `γ` are side information. Reference path from this folder: `../../../../reference/`.

Archived predecessors (read-only): `../backup/04-lossy/lossy1-foundations.html` (RD theorem, Lloyd–Max), `lossy2-gaussian-laplacian.html` (Gaussian R(D)), `lossy3-lattice-quip.html` (lattice/E8, not taught here), `lossy4-turboquant.html`; `../backup/03-diffentropy/diffentropy1-foundations.html`, `diffentropy2-maxent-gaussian.html` (differential entropy, MaxEnt). Archive errors **not** reused: the conditional random-coding logic (E06; L6 S29–S40 use an unconditional selector argument), "finite nearest codeword ⇒ independent Gaussian noise" (L7 S16), rounded Lloyd numbers (L7 S28–S31 use the checked values), and the TurboQuant i.i.d.-Gaussian / pointwise statements (L8 S08a–S09, S15–S17).

## Files

| Week | Deck | Note | Slides | Time | Topic |
|---|---|---|---|---|---|
| 5 | `lecture05-continuous-quantization.html` | `lecture05-continuous-quantization-note.html` | 40 | 90 | Bins and resolution, differential entropy, scaling, continuous KL/MI, Gaussian noise channel, Gaussian MaxEnt |
| 5 | `problems05-mi-bottleneck.html` | `problems05-mi-bottleneck-note.html` | 19 | 40 | Pairwise vs joint MI (parity); k-state bottleneck ceiling |
| 6 | `lecture06-rate-distortion.html` | `lecture06-rate-distortion-note.html` | 44 | 90 | Distortion, test channels, R_I(D) properties, Shannon's RD theorem: converse, binary example, random-codebook achievability |
| 6 | `problems06-continuous-maxent.html` | `problems06-continuous-maxent-note.html` | 19 | 40 | Exponential entropy (nats), scaling, MaxEnt at fixed mean |
| 7 | `lecture07-gaussian-scalar.html` | `lecture07-gaussian-scalar-note.html` | 39 | 90 | Gaussian R(D) with proof, scalar quantizers, Lloyd–Max, payload vs metadata, output-weighted error |
| 7 | `problems07-rate-distortion.html` | `problems07-rate-distortion-note.html` | 20 | 40 | RD with a forbidden reconstruction; adding a reproduction symbol |
| 8 | `lecture08-turboquant.html` | `lecture08-turboquant-note.html` | 43 | 90 | Random rotation, scalar codebook per coordinate, QJL residual correction, KV-cache attention, reported evidence |
| 8 | `problems08-gaussian-pair.html` | `problems08-gaussian-pair-note.html` | 24 | 40 | RD of an independent Gaussian pair: decoupling, lower bound, product construction |

Slides carry `data-slide-id` (plan row IDs); the matching note `<article>` has the same ID, one per slide, same order. Splits: `lecture06` S12a/S12b, `lecture08` S08a/S08b, `problems08` S04a/S04b, `problems05` S12a/S12b and `problems07` S14a/S14b (review r1); after a split, page numbers run one ahead of the ID number; elsewhere page number equals ID number. Figures: two crops of TurboQuant Fig. 1 (`figures/lecture08-fig1-b2-mse.png`, `lecture08-fig1-b2-prod.png`: Zandieh et al., ICLR 2026, p. 7, *b* = 2 panels, rendered at 600 dpi, crop boxes in the L8 S33 note) and one generated plot (`figures/problems07-rd-curves.svg`, written by `checks/check-problems78.py`); every other exhibit is inline HTML/SVG. Exact checks in `checks/` (run from this folder; each prints ALL CHECKS PASSED): `check-continuous.py` (L5), `check-rd.py` (L6), `check-quantizers.py` (L7), `check-turboquant.py` (L8), `check-problems56.py`, `check-problems78.py`.

---

## lecture05-continuous-quantization.html — Continuous information and quantization (90 min)

| Section | Slides | Min | Line |
|---|---|---|---|
| Title / Contents / opening (a stored weight has finite precision) | S01–S03 | 3 | `:62-143` |
| **01 — Resolution and Units** | S04–S14: more bins cost more bits, differential entropy, negative h, quantization bridge H(X_Δ) + log Δ → h(X), scaling h(aX) = h(X) + log\|a\|, units and resolution, midpoint error 1/192 | 26.5 | `:146-371` |
| **02 — Continuous Information** | S15–S26: continuous KL ≥ 0, conditional h, MI as KL, MI = entropy differences, scale invariance of MI, conditioning reduces h, Gaussian noise channel, ½ bit at SNR 1 | 28.5 | `:374-583` |
| **03 — Gaussian Maximum Entropy** | S27–S38: variance does not fix the law, Gaussian h, Gaussian MaxEnt and proof, equal variance different entropy, matching the constraint in log g, quantizer design needs more than variance, error-entropy bound, noise model ≠ stored code | 30 | `:586-790` |
| Recap / closing | S39–S40 | 2 | `:793-809` |

Proofs on slides: quantization bridge (S08 `:226`, proof S09 `:241`), scaling (S10 `:255`, proof S11 `:280`), midpoint error as a cell integral (S13 `:332`), continuous KL ≥ 0 (S16 `:382`, proof S17 `:395`), conditional h (S18 `:410`, proof S19 `:423`), MI identities and scale invariance (S21 `:465`, S22 `:478`), conditioning reduces h (S23 `:495`), Gaussian noise MI (S24 `:514`, proof S25 `:530`), Gaussian MaxEnt (S30 `:637`, proof S31 `:652`, S32 `:665`, S33 `:678`), error-entropy bound (S37 `:750`).

**Note.** Expands every step; adds the 6 dB/bit rule, the Jensen remark, h(X\|Z) → −∞ for noiseless observation, exact uniform-bin values, and source locators (evidence E-IDs, `../backup/03-diffentropy/`, `../../notes/`). S25 card refers forward to Section 03 inside the deck.

## lecture06-rate-distortion.html — Rate–distortion and lossy bit budgets (90 min)

| Section | Slides | Min | Line |
|---|---|---|---|
| Title / Contents / opening (a bit budget needs an error target) | S01–S03 | 3 | `:53-125` |
| **01 — Distortion and Test Channels** | S04–S13: distortion, block codes, operational achievability, test channels, R_I(D), zero-rate endpoint, monotonicity, convexity (split S12a/S12b), Shannon's theorem R_op = R_I | 21.5 | `:128-306` |
| **02 — Why Rate Cannot Be Smaller** | S14–S27: converse route and four steps, recap, binary source with Hamming distortion (bound, backward channel, 0.189 bits at D = 1/4), search creates dependence, one candidate rarely matches, codebook uses the reproduction marginal | 29.5 | `:309-531` |
| **03 — Why Random Codebooks Suffice** | S28–S40: achievability route, information density, good joint pairs, conditional matches, reweighting, candidate hit, independent trials cover, bad blocks, failure distortion, one deterministic codebook, recap | 32 | `:534-686` |
| Application / recap / closing | S41–S43 | 4 | `:689-723` |

Proofs on slides: R_I monotone (S11 `:239`), convexity (S12a `:263`, S12b `:282`), converse (route S15 `:317`, S16 `:330`, S17 `:349`, S18 `:362`, recap S19 `:375`), binary RD = 1 − H_b(D) (S21 `:404`, S22 `:414`, S23 `:428`, S24 `:447`), achievability (route S29 `:542`, S30 `:555`, S31 `:569`, S32 `:579`, S33 `:589`, S34 `:602`, S35 `:613`, S36 `:626`, S37 `:639`, S38 `:649`, S39 `:664`, recap S40 `:677`).

**Note.** Every proof step with hypotheses (bounded distortion, finite alphabets); illustrative checks P(some hit among 24) ≈ 0.24, the biased-bit example with only X̂ ≡ 0 optimal, and n = 1000, R = 0.19 → 2¹⁹⁰ candidates; E06 correction recorded.

## lecture07-gaussian-scalar.html — Gaussian RD and scalar weight quantization (90 min)

| Section | Slides | Min | Line |
|---|---|---|---|
| Title / Contents / opening (how much error does one bit buy?) | S01–S03 | 3 | `:60-125` |
| **01 — Gaussian Benchmark** | S04–S17: recall card, Gaussian R_I(D) and proof (route, three steps), endpoints, backward construction, forward kernel shrinks the mean, test channel ≠ finite codebook (operational statement cited, not proved), each ideal bit quarters distortion | 31.5 | `:128-356` |
| **02 — Scalar Quantizer Design** | S18–S31: cells and representatives, zero bits, centroid and nearest-neighbour conditions, Lloyd–Max, monotone decrease without global guarantee, one-bit sign quantizer (σ²(1 − 2/π) ≈ 0.3634σ²), scalar vs block, four-level Lloyd run to ≈ 0.1175σ² | 38.5 | `:359-670` |
| **03 — What Weight Error Predicts** | S32–S37: payload vs metadata bits, wide range wastes resolution, linear layer weights error directions, smaller weight MSE with larger output MSE, choose the metric first | 14.5 | `:673-823` |
| Recap / closing | S38–S39 | 2.5 | `:826-848` |

Proofs on slides: Gaussian R_I(D) (S06 `:151`; route S07 `:164`, S08 `:179`, S09 `:194`, S10 `:208`; achieving law S12 `:238`, S13 `:255`, S14 `:269`), centroid condition (S21 `:416`), nearest-neighbour condition (S22 `:429`), Lloyd monotone decrease (S24 `:461`), best one-bit amplitude (S26 `:495`), scalar vs block gap (S27 `:508`), output-error counterexample (S36 `:762`).

**Note.** Expands each step; S16 records the operational Gaussian RD theorem as cited (E08) and why a finite nearest-codeword error is not independent Gaussian noise; Lloyd values 0.195754 and 0.117482 from `checks/check-quantizers.py`.

## lecture08-turboquant.html — TurboQuant and attention-cache quantization (90 min)

| Section | Slides | Min | Line |
|---|---|---|---|
| Title / Contents / opening (cached vectors must preserve attention's computations) | S01–S03 | 3 | `:75-138` |
| **01 — Rotation and Reconstruction** | S04–S17: weight vs KV storage, MSE vs inner-product distortion, orthogonal rotation, Πx uniform on the sphere and coordinate density f_d (split S08a/S08b), Gaussian-like ≠ i.i.d., offline codebook, rotate–index–derotate, one-bit finite-d MSE, mean shrinkage, 2/π limit, reported 4^(−b) rate, proof outline | 32 | `:141-523` |
| **02 — Residual Inner-Product Correction** | S18–S33: correct the residual, QJL sign sketch, QJL unbiasedness and variance proof (five steps, recap), scaled residual sketch, conditional-error proof, final bound (total b ≥ 2 per plan), payload vs scale bits, published Fig. 1 histograms | 38.5 | `:526-770` |
| **03 — Attention and Evidence** | S34–S41: keys set scores, fixed weights preserve unbiased value averages, unbiased scores ≠ unbiased softmax, cache payload vs context, Table 1 average at 3.5 bits, ideal randomness vs fast transforms, quantize for the quantity you need | 16 | `:773-1003` |
| Closing | S42 | 0.5 | `:1006-1009` |

Proofs on slides: rotation preserves geometry (S07 `:219`), uniform Πx and f_d (S08a `:239`, S08b `:300`), MSE as a sum of scalar costs (S12 `:412`), one-bit finite-d MSE (S13 `:425`), 2/π limit (S15 `:454`), QJL (route S21 `:568`, S22 `:581`, S23 `:613`, S24 `:625`, S25 `:637`, recap S26 `:653`), residual correction (S27 `:665`, S28 `:682`, S29 `:695`, S30 `:707`, bound S31 `:719`), softmax bias (S37 `:815`). Theorem 1's 4^(−b) rate (S16 `:497`) is reported with its source, not proved.

**Note.** Sources and figure provenance: Zandieh, Daliri, Hadian, Mirrokni, *TurboQuant*, ICLR 2026 (Algorithms 1–2, Lemma 1, Def. 1 and Lemma 4 in App. B.2, Theorems 1–2, App. C, implementation in App. E, Fig. 1, Table 1); the Table 1 caption/§2.3 benchmark-name mismatch, the non-plain-mean Average column, and the paper's b ≥ 1 vs the plan's b ≥ 2 are recorded. Shared values with L7 (0.3634σ², τ, c) agree. QJL moments checked by `checks/check-turboquant.py`.

## problems05-mi-bottleneck.html — MI and bottlenecks (40 min)

| Section | Slides | Min | Line |
|---|---|---|---|
| Title / recall | S01–S02 | 2.5 | `:56-78` |
| **Pairwise is not joint** | S03–S10: question, work pause, parity counterexample, four outcomes, zero single MIs, pair determines X, chain rule locates the bit | 18.5 | `:81-179` |
| **Bottleneck** | S11–S16 (split S12a/S12b): setup of the narrow middle, k-state ceiling, work pause, DPI step, cardinality step, expansion cannot exceed the ceiling | 16.5 | `:182-294` |
| Synthesis / closing | S17–S18 | 2.5 | `:297-319` |

## problems06-continuous-maxent.html — Differential entropy and maximum entropy (40 min, nats)

| Section | Slides | Min | Line |
|---|---|---|---|
| Title / recall (nats) | S01–S02 | 2 | `:51-73` |
| **Part (a)** | S03–S06: h(Exp λ) = 1 − ln λ, work pause, the two moments | 9.5 | `:76-120` |
| **Part (b)** | S07–S10: scale two ways, work pause, + ln c, rate λ/c | 9 | `:123-167` |
| **Part (c)** | S11–S17: MaxEnt at fixed mean, work pause, KL reference Exp(1/μ), cross-term uses only the mean, bound 1 + ln μ, equality | 17.5 | `:170-250` |
| Synthesis / closing | S18–S19 | 2 | `:253-269` |

## problems07-rate-distortion.html — Distortion constraints and reproduction alphabets (40 min)

| Section | Slides | Min | Line |
|---|---|---|---|
| Title / recall | S01–S02 | 2.5 | `:51-72` |
| **Forbidden reconstruction** | S03–S12: question, work pause, feasible joint laws, zero cell, free mass t, I(t), optimum at t = D, endpoints, piecewise answer, comparison plot | 24.5 | `:75-182` |
| **Added column** | S13–S18 (split S14a/S14b): original problem fixed, one reproduction choice added, work pause, embed the old optimizer, not necessarily strict, opposite movements | 12.5 | `:185-261` |
| Closing | S19 | 0.5 | `:264-267` |

## problems08-gaussian-pair.html — RD of an independent Gaussian pair (40 min)

| Section | Slides | Min | Line |
|---|---|---|---|
| Title / Contents / setup / recall | S01–S05 (split S04a/S04b) | 7 | `:47-142` |
| **Decoupling** | S06–S10: part (a), work pause, MI chain, drop irrelevant outputs | 9.5 | `:145-193` |
| **Lower bound** | S11–S15: part (b), work pause, induced D_i, each marginal pays its scalar RD, minimum after the bound | 9.5 | `:196-249` |
| **Product construction** | S16–S22: part (c), work pause, coupled scalar optima, feasibility, additivity, saturation and lossless endpoint, the bounds meet | 13.5 | `:252-323` |
| Closing | S23 | 0.5 | `:326-329` |

Proofs on slides (sessions): P05 parity (S06 `:116`, chain rule S10 `:170`), bottleneck (S14 `:232`, S15 `:245`, S16 `:258`); P06 (S06 `:110`, S09 `:149`, MaxEnt S14 `:204`, S15 `:214`, S16 `:226`, S17 `:236`); P07 (S06 `:108`, S07 `:118`, S09 `:140`, S11 `:163`, S16 `:232`, S17 `:241`); P08 (S09 `:177`, S10 `:187`, S14 `:233`, S15 `:242`, S19 `:284`, S20 `:294`, S21 `:303`, S22 `:316`).

**Provenance (sessions; historical assessments, evidence E14).** P05: Midterm 2026 P1(1–2) (`../../overleaf/hwexam/midterm26.tex`), consolidating W4 as guided retrieval. P06: Final 2026 P1(a–c), in nats (`../../exam/final26.tex`). P07: Final 2024 P1 and P3 (`../../exam/final24.tex`); the exam solution's t = D without proof is corrected in the note. P08: Final 2026 P2(a–c) (`../../exam/final26.tex`), σᵢ² > 0 stated; the exam's parts (b)/(c) omit D_i ≥ 0, stated on S04b; stops at the allocation minimum (no reverse water-filling). **Notes:** worked solutions with work-pause timings, exact exam locators, and the instructor checks marked as additions.
