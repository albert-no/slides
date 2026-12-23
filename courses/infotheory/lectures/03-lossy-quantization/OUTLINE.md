# infotheory/lectures/03-lossy-quantization/ — Lossy compression and quantization (weeks 5–8)

**Status: clarity approved at c4004fc, closeout/integrated 15358ea** (job `2026-12-23-infotheory-w05-w08-clarity`; earlier build approved at 3cbd10d, closeout 6e8a9ee, job `2026-12-22-infotheory-w05-w08`; parent `2026-12-22-infotheory-14week-refactor`). Rigorous mode: qualified statement → proof on slides → worked application; every displayed step is expanded in the paired note. Four 90-minute lectures and four 40-minute problem sessions; each session revisits the previous week (P05 ↔ W4, P06 ↔ W5, P07 ↔ W6, P08 ↔ W7). Notation continues folders 1–2: `log` = log₂ (bits), `ln` natural log, continuous formulas keep their `log₂ e` factors; finite-alphabet facts appear as **Recall** cards, not re-proved. Exception: `problems06` works in **nats**, as the original exam does, and says so on S01–S02a. Per-deck symbols: L5 `X` continuous scalar, `Z` noisy observation; L6 source `X`, reproduction `X̂`, distortion `d(x, x̂)`, `R_I(D)` (information) vs `R_op(D)` (operational) until Shannon's theorem identifies them, codebook size `M` vs random message `J`, selector `Θ`, encoder `f`; L7 Gaussian variance `σ²`, cell boundaries `τ`, representatives `c`, bit-width `b`, activation `a`, weight error `e`; L8 fixed unit vector `x`, dimension `d`, random orthogonal `Π`, query `v`, Gaussian sketch `S`, attention weights `a_{t,s}`; norms and residual scale `γ` are side information. Reference path from this folder: `../../../../reference/`.

Archived predecessors (read-only): `../backup/04-lossy/lossy1-foundations.html` (RD theorem, Lloyd–Max), `lossy2-gaussian-laplacian.html` (Gaussian R(D)), `lossy3-lattice-quip.html` (lattice/E8, not taught here), `lossy4-turboquant.html`; `../backup/03-diffentropy/diffentropy1-foundations.html`, `diffentropy2-maxent-gaussian.html` (differential entropy, MaxEnt). Archive errors **not** reused: the conditional random-coding logic (E06; L6 S29–S40b use an unconditional selector argument), "finite nearest codeword ⇒ independent Gaussian noise" (L7 S16a–S16b), rounded Lloyd numbers (L7 S28–S31b use the checked values), and the TurboQuant i.i.d.-Gaussian / pointwise statements (L8 S08a1–S09b, S15–S17b).

## Files

| Week | Deck | Note | Slides | Time | Topic |
|---|---|---|---|---|---|
| 5 | `lecture05-continuous-quantization.html` | `lecture05-continuous-quantization-note.html` | 65 | 90 | Bins and resolution, differential entropy, scaling, continuous KL/MI, Gaussian noise channel, Gaussian MaxEnt |
| 5 | `problems05-mi-bottleneck.html` | `problems05-mi-bottleneck-note.html` | 29 | 40 | Pairwise vs joint MI (parity); k-state bottleneck ceiling |
| 6 | `lecture06-rate-distortion.html` | `lecture06-rate-distortion-note.html` | 74 | 90 | Distortion, test channels, R_I(D) properties, Shannon's RD theorem: converse, binary example, random-codebook achievability |
| 6 | `problems06-continuous-maxent.html` | `problems06-continuous-maxent-note.html` | 27 | 40 | Exponential entropy (nats), scaling, MaxEnt at fixed mean |
| 7 | `lecture07-gaussian-scalar.html` | `lecture07-gaussian-scalar-note.html` | 66 | 90 | Gaussian R(D) with proof, scalar quantizers, Lloyd–Max, payload vs metadata, output-weighted error |
| 7 | `problems07-rate-distortion.html` | `problems07-rate-distortion-note.html` | 32 | 40 | RD with a forbidden reconstruction; adding a reproduction symbol |
| 8 | `lecture08-turboquant.html` | `lecture08-turboquant-note.html` | 81 | 90 | Random rotation, scalar codebook per coordinate, QJL residual correction, KV-cache attention, reported evidence |
| 8 | `problems08-gaussian-pair.html` | `problems08-gaussian-pair-note.html` | 39 | 40 | RD of an independent Gaussian pair: decoupling, lower bound, product construction |

Slides carry `data-slide-id`; the matching note `<article>` has the same ID, one per slide, same order, and its `<h2>` number is the page. IDs keep the earlier build's parent numbers; a clarity split adds a letter suffix (S06a, S06b), and a nested split adds a digit (`lecture06` S12a1–S12b2, `lecture08` S08a1–S08b2, `problems05` S12b1/S12b2, `problems07` S14b1/S14b2). Page numbers therefore no longer equal ID numbers: use the Pages column below. Figures: two crops of TurboQuant Fig. 1 (`figures/lecture08-fig1-b2-mse.png`, `lecture08-fig1-b2-prod.png`: Zandieh et al., ICLR 2026, p. 7, *b* = 2 panels, rendered at 600 dpi, crop boxes in the L8 S33a/S33b notes) and one generated plot (`figures/problems07-rd-curves.svg`, written by `checks/check-problems78.py`); every other exhibit is inline HTML/SVG. Exact checks in `checks/` (run from this folder; each prints ALL CHECKS PASSED): `check-continuous.py` (L5), `check-rd.py` (L6), `check-quantizers.py` (L7), `check-turboquant.py` (L8), `check-problems56.py`, `check-problems78.py`.

---

## lecture05-continuous-quantization.html — Continuous information and quantization (90 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| Title / Contents / opening (a stored weight has finite precision) | S01–S03b | p1–4 | 3 | `:70-175` |
| **01 — Resolution and Units** | S04–S14: more bins cost more bits, differential entropy, negative h, quantization bridge H(X_Δ) + log Δ → h(X), scaling h(aX) = h(X) + log\|a\|, units and resolution, midpoint error 1/192 | p5–21 | 26.5 | `:178-512` |
| **02 — Continuous Information** | S15–S26: continuous KL ≥ 0, conditional h, MI as KL, MI = entropy differences, scale invariance of MI, conditioning reduces h, Gaussian noise channel, ½ bit at SNR 1 | p22–43 | 28.5 | `:515-861` |
| **03 — Gaussian Maximum Entropy** | S27–S38b: variance does not fix the law, Gaussian h, Gaussian MaxEnt and proof, equal variance different entropy, matching the constraint in log g, quantizer design needs more than variance, error-entropy bound, noise model ≠ stored code | p44–63 | 30 | `:864-1139` |
| Recap / closing | S39–S40 | p64–65 | 2 | `:1142-1165` |

Proofs on slides: quantization bridge (S08 `:299`, proof S09a–S09b `:314-334`), scaling (S10 `:337`, proof S11a–S11b `:362-401`), midpoint error as a cell integral (S13a–S13b `:452-481`), continuous KL ≥ 0 (S16a–S16b `:523-554`, proof S17a–S17b `:557-576`), conditional h (S18a–S18b `:579-609`, proof S19a–S19b `:612-635`), MI identities and scale invariance (S21a–S21b `:667-687`, S22a–S22b `:690-714`), conditioning reduces h (S23a–S23c `:717-757`), Gaussian noise MI (S24 `:760`, proof S25a–S25c `:776-821`), Gaussian MaxEnt (S30 `:924`, proof S31a–S31b `:939-958`, S32a–S32b `:961-980`, S33a–S33b `:983-1002`), error-entropy bound (S37a–S37b `:1081-1100`).

**Note.** Expands every step; adds the 6 dB/bit rule, the Jensen remark, h(X\|Z) → −∞ for noiseless observation, exact uniform-bin values, and source locators (evidence E-IDs, `../backup/03-diffentropy/`, `../../notes/`). The S25a card refers forward to Section 03 inside the deck.

## lecture06-rate-distortion.html — Rate–distortion and lossy bit budgets (90 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| Title / Contents / opening (a bit budget needs an error target) | S01–S03b | p1–4 | 3 | `:56-150` |
| **01 — Distortion and Test Channels** | S04–S13: distortion, block codes, operational achievability, test channels, R_I(D), zero-rate endpoint, monotonicity, convexity (S12a1–S12b2), Shannon's theorem R_op = R_I | p5–22 | 21.5 | `:153-475` |
| **02 — Why Rate Cannot Be Smaller** | S14–S27b: converse route and four steps, recap, binary source with Hamming distortion (bound, backward channel, 0.189 bits at D = 1/4), search creates dependence, one candidate rarely matches, codebook uses the reproduction marginal | p23–46 | 29.5 | `:478-860` |
| **03 — Why Random Codebooks Suffice** | S28–S40b: achievability route, information density, good joint pairs, conditional matches, reweighting, candidate hit, independent trials cover, bad blocks, failure distortion, one deterministic codebook, recap | p47–70 | 32 | `:863-1182` |
| Application / recap / closing | S41a–S43 | p71–74 | 4 | `:1185-1239` |

Proofs on slides: R_I monotone (S11 `:364`), convexity (S12a1–S12a2 `:388-416`, S12b1–S12b2 `:419-460`), converse (route S15 `:486`, S16a–S16b `:499-532`, S17a–S17c `:535-567`, S18a–S18b `:570-608`, recap S19 `:611`), binary RD = 1 − H_b(D) (S21 `:640`, S22a–S22b `:651-674`, S23a–S23c `:677-716`, S24 `:719`), achievability (route S29 `:871`, S30a–S30b `:884-914`, S31a–S31b `:917-937`, S32a–S32b `:940-960`, S33a–S33b `:963-998`, S34a–S34b `:1001-1018`, S35a–S35b `:1021-1042`, S36a–S36b `:1045-1063`, S37 `:1066`, S38a–S38b `:1090-1115`, S39a–S39c `:1118-1145`, recap S40a–S40b `:1148-1182`).

**Note.** Every proof step with hypotheses (bounded distortion, finite alphabets); illustrative checks P(some hit among 24) ≈ 0.24, the biased-bit example with only X̂ ≡ 0 optimal, and n = 1000, R = 0.19 → 2¹⁹⁰ candidates; E06 correction recorded.

## lecture07-gaussian-scalar.html — Gaussian RD and scalar weight quantization (90 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| Title / Contents / opening (how much error does one bit buy?) | S01–S03b | p1–4 | 3 | `:79-168` |
| **01 — Gaussian Benchmark** | S04–S17: recall card, Gaussian R_I(D) and proof (route, three steps), endpoints, backward construction, forward kernel shrinks the mean, test channel ≠ finite codebook (operational statement cited, not proved), each ideal bit quarters distortion | p5–27 | 31.5 | `:171-495` |
| **02 — Scalar Quantizer Design** | S18–S31b: cells and representatives, zero bits, centroid and nearest-neighbour conditions, Lloyd–Max, monotone decrease without global guarantee, one-bit sign quantizer (σ²(1 − 2/π) ≈ 0.3634σ²), scalar vs block, four-level Lloyd run to ≈ 0.1175σ² | p28–53 | 38.5 | `:498-1011` |
| **03 — What Weight Error Predicts** | S32–S37: payload vs metadata bits, wide range wastes resolution, linear layer weights error directions, smaller weight MSE with larger output MSE, choose the metric first | p54–64 | 14.5 | `:1014-1289` |
| Recap / closing | S38–S39 | p65–66 | 2.5 | `:1292-1314` |

Proofs on slides: Gaussian R_I(D) (S06 `:205`; route S07 `:218`, S08a–S08b `:239-262`, S09a–S09b `:265-283`, S10a–S10b `:286-302`; achieving law S12 `:325`, S13a–S13b `:342-361`, S14a–S14b `:364-383`), centroid condition (S21a–S21b `:576-596`), nearest-neighbour condition (S22a–S22b `:599-632`), Lloyd monotone decrease (S24a–S24b `:665-695`), best one-bit amplitude (S26a–S26c `:734-761`), scalar vs block gap (S27 `:764`), output-error counterexample (S36a–S36b `:1208-1265`).

**Note.** Expands each step; S16a–S16b record the operational Gaussian RD theorem as cited (E08) and why a finite nearest-codeword error is not independent Gaussian noise; Lloyd values 0.195754 and 0.117482 from `checks/check-quantizers.py`.

## lecture08-turboquant.html — TurboQuant and attention-cache quantization (90 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| Title / Contents / opening (cached vectors must preserve attention's computations) | S01–S03b | p1–4 | 3 | `:80-201` |
| **01 — Rotation and Reconstruction** | S04–S17b: weight vs KV storage, MSE vs inner-product distortion, orthogonal rotation, Πx uniform on the sphere and coordinate density f_d (S08a1–S08b2), Gaussian-like ≠ i.i.d., offline codebook, rotate–index–derotate, one-bit finite-d MSE, mean shrinkage, 2/π limit, reported 4^(−b) rate, proof outline | p5–34 | 32 | `:204-894` |
| **02 — Residual Inner-Product Correction** | S18–S33b: correct the residual, QJL sign sketch, QJL unbiasedness and variance proof (five steps, recap), scaled residual sketch, conditional-error proof, final bound (total b ≥ 2 per plan), payload vs scale bits, published Fig. 1 histograms | p35–66 | 38.5 | `:897-1357` |
| **03 — Attention and Evidence** | S34–S41: keys set scores, fixed weights preserve unbiased value averages, unbiased scores ≠ unbiased softmax, cache payload vs context, Table 1 average at 3.5 bits, ideal randomness vs fast transforms, quantize for the quantity you need | p67–80 | 16 | `:1360-1678` |
| Closing | S42 | p81 | 0.5 | `:1681-1684` |

Proofs on slides: rotation preserves geometry (S07a–S07b `:302-346`), uniform Πx and f_d (S08a1–S08a2 `:349-440`, S08b1–S08b2 `:443-486`), MSE as a sum of scalar costs (S12a–S12c `:626-685`), one-bit finite-d MSE (S13a–S13c `:688-737`), 2/π limit (S15 `:799`), QJL (route S21 `:999`, S22a–S22c `:1012-1058`, S23a–S23b `:1061-1079`, S24a–S24b `:1082-1099`, S25a–S25b `:1102-1124`, recap S26 `:1127`), residual correction (S27a–S27c `:1140-1186`, S28a–S28b `:1189-1213`, S29a–S29b `:1216-1235`, S30a–S30b `:1238-1260`, bound S31a–S31b `:1263-1282`), softmax bias (S37a–S37b `:1428-1474`). Theorem 1's 4^(−b) rate (S16a–S16b `:842-866`) is reported with its source, not proved.

**Note.** Sources and figure provenance: Zandieh, Daliri, Hadian, Mirrokni, *TurboQuant*, ICLR 2026 (Algorithms 1–2, Lemma 1, Def. 1 and Lemma 4 in App. B.2, Theorems 1–2, App. C, implementation in App. E, Fig. 1, Table 1); the Table 1 caption/§2.3 benchmark-name mismatch, the non-plain-mean Average column, and the paper's b ≥ 1 vs the plan's b ≥ 2 are recorded. Shared values with L7 (0.3634σ², τ, c) agree. QJL moments checked by `checks/check-turboquant.py`.

## problems05-mi-bottleneck.html — MI and bottlenecks (40 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| Title / recall | S01–S02c | p1–4 | 2.5 | `:66-110` |
| **Pairwise is not joint** | S03–S10b: question, work pause, parity counterexample, four outcomes, zero single MIs, pair determines X, chain rule locates the bit | p5–16 | 18.5 | `:113-263` |
| **Bottleneck** | S11–S16b (nested S12b1/S12b2): setup of the narrow middle, k-state ceiling, work pause, DPI step, cardinality step, expansion cannot exceed the ceiling | p17–27 | 16.5 | `:266-425` |
| Synthesis / closing | S17–S18 | p28–29 | 2.5 | `:428-450` |

## problems06-continuous-maxent.html — Differential entropy and maximum entropy (40 min, nats)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| Title / recall (nats) | S01–S02b | p1–3 | 2 | `:60-89` |
| **Part (a)** | S03–S06c: h(Exp λ) = 1 − ln λ, work pause, the two moments | p4–10 | 9.5 | `:92-181` |
| **Part (b)** | S07–S10b: scale two ways, work pause, + ln c, rate λ/c | p11–15 | 9 | `:184-241` |
| **Part (c)** | S11–S17b: MaxEnt at fixed mean, work pause, KL reference Exp(1/μ), cross-term uses only the mean, bound 1 + ln μ, equality | p16–25 | 17.5 | `:244-352` |
| Synthesis / closing | S18–S19 | p26–27 | 2 | `:355-371` |

## problems07-rate-distortion.html — Distortion constraints and reproduction alphabets (40 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| Title / recall | S01–S02b | p1–3 | 2.5 | `:55-87` |
| **Forbidden reconstruction** | S03–S12: question, work pause, feasible joint laws, zero cell, free mass t, I(t), optimum at t = D, endpoints, piecewise answer, comparison plot | p4–21 | 24.5 | `:90-297` |
| **Added column** | S13–S18 (nested S14b1/S14b2): original problem fixed, one reproduction choice added, work pause, embed the old optimizer, not necessarily strict, opposite movements | p22–31 | 12.5 | `:300-406` |
| Closing | S19 | p32 | 0.5 | `:409-412` |

## problems08-gaussian-pair.html — RD of an independent Gaussian pair (40 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| Title / Contents / setup / recall | S01–S05b | p1–8 | 7 | `:51-176` |
| **Decoupling** | S06–S10b: part (a), work pause, MI chain, drop irrelevant outputs | p9–17 | 9.5 | `:179-277` |
| **Lower bound** | S11–S15b: part (b), work pause, induced D_i, each marginal pays its scalar RD, minimum after the bound | p18–25 | 9.5 | `:280-363` |
| **Product construction** | S16–S22b: part (c), work pause, coupled scalar optima, feasibility, additivity, saturation and lossless endpoint, the bounds meet | p26–38 | 13.5 | `:366-504` |
| Closing | S23 | p39 | 0.5 | `:507-510` |

Proofs on slides (sessions): P05 parity (S06 `:162`, chain rule S10a–S10b `:248-263`), bottleneck (S14a–S14b `:329-349`, S15a–S15b `:352-374`, S16a–S16b `:377-425`); P06 (S06a–S06c `:147-181`, S09 `:214`, MaxEnt S14a–S14b `:278-298`, S15a–S15b `:301-316`, S16 `:319`, S17a–S17b `:329-352`); P07 (S06a–S06b `:143-165`, S07a–S07b `:168-187`, S09a–S09b `:225-241`, S11a–S11b `:270-287`, S16a–S16b `:358-373`, S17a–S17b `:376-393`); P08 (S09a–S09c `:230-256`, S10a–S10b `:259-277`, S14a–S14b `:327-343`, S15a–S15b `:346-363`, S19a–S19c `:414-443`, S20a–S20b `:446-461`, S21a–S21b `:464-485`, S22a–S22b `:488-504`).

**Provenance (sessions; historical assessments, evidence E14).** P05: Midterm 2026 P1(1–2) (`../../overleaf/hwexam/midterm26.tex`), consolidating W4 as guided retrieval. P06: Final 2026 P1(a–c), in nats (`../../exam/final26.tex`). P07: Final 2024 P1 and P3 (`../../exam/final24.tex`); the exam solution's t = D without proof is corrected in the note. P08: Final 2026 P2(a–c) (`../../exam/final26.tex`), σᵢ² > 0 stated; the exam's parts (b)/(c) omit D_i ≥ 0, stated on S04b; stops at the allocation minimum (no reverse water-filling). **Notes:** worked solutions with work-pause timings, exact exam locators, and the instructor checks marked as additions.
