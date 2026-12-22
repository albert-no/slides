# infotheory/lectures/02-mutual-information/ — Mutual information (week 4)

**Status: approved; closeout cf4797a** (job `2026-12-22-infotheory-w04`; parent `2026-12-22-infotheory-14week-refactor`). Rigorous mode: qualified statement → proof on slides → worked example; every displayed step is expanded in the paired note. A 90-minute lecture and a 40-minute problem session. Notation continues folder 1 (`../01-entropy-lossless/OUTLINE.md`): `log` = log₂ (bits), `0 log 0 = 0`, finite alphabets only; `CE(p,q) = H(p) + D(p‖q)` and Gibbs are **Recall** cards, not re-proved. Generic variables `A, B, C`; in applications `Y` label, `X` input, `T` (or `R`) feature, `q(y | t)` predictor. Reference path from this folder: `../../../../reference/`.

Archived predecessors (read-only): `../backup/01-entropy/entropy2-joint-mi-fano.html` (joint/conditional entropy, MI, DPI). Its p15 "strict increase" example and its p35 sufficiency wording are **not** reused (corrections in the notes: S13 and S20 for p15, S33 for sufficiency).

## Files

| Week | Deck | Note | Slides | Time | Topic |
|---|---|---|---|---|---|
| 4 | `lecture04-mutual-information.html` | `lecture04-mutual-information-note.html` | 45 | 90 | Joint/conditional entropy, chain rules, MI and conditional MI, prediction loss, DPI, finite bottlenecks, parity representation |
| 4 | `problems04-typicality.html` | `problems04-typicality-note.html` | 18 | 40 | Most likely sequence vs typical set; strong ⇒ weak typicality |

Slides carry `data-slide-id` (plan row IDs); the matching note `<article>` has the same ID, one per slide, same order. Splits: lecture `S21a/S21b`, `S40a/S40b`. No captured figures: every exhibit is inline HTML/SVG ("diagram by the speaker" or adapted from course notes, cited on the slide). Exact checks: `checks/check-w04.py` (correlated table E07, MI identities on 300 random laws, parity/affine-head example, 8→4→12 bottleneck, problem-session numbers incl. the n = 32 type class; prints ALL CHECKS PASSED).

---

## lecture04-mutual-information.html — Mutual information and representations (90 min)

| Section | Slides | Min | Line |
|---|---|---|---|
| Title / Contents / opening (X → T → prediction of Y) | S01–S03 | 3 | `:102-170` |
| **01 — Remaining Uncertainty** | S04–S14: joint entropy, conditionals from the joint, H(A\|B) as an average, entropy chain rule (two-term and coordinates), correlated table, one event can raise entropy, zero conditional entropy ⇔ function | 24 | `:172-370` |
| **02 — Shared Information** | S15–S27: MI as reduction, symmetry, MI = D(p_AB‖p_A p_B), MI ≥ 0 / independence, conditioning helps on average, classifier log-loss = H(Y\|T) + E D (split S21a/S21b), 0.311-bit saving, conditional MI ≥ 0, information chain rules, XOR conditioning raises MI | 30 | `:372-595` |
| **03 — Data Processing** | S28–S41: Markov chains, DPI and proof, exact gap I(A;B\|C) and sufficiency of g(B), fixed-encoder DPI, log K bit ceiling, expansion cannot restore bits, parity feature vs coordinate, affine head 3/4 vs 4/4 (split S40a/S40b), DPI is not generalization | 31 | `:597-976` |
| Recap / closing | S42–S43 | 2 | `:978-1003` |

Proofs on slides: entropy chain rule (S09 `:269`, proof S10 `:289`), H(A\|B) = 0 ⇔ A = g(B) (S14 `:356`), MI symmetry (S17 `:404`), MI as KL (S18 `:417`), MI ≥ 0 with equality iff independent (S19 `:430`), conditioning reduces entropy on average (S20 `:445`), best population log-loss = H(Y\|T) (S21b `:482`), conditional MI ≥ 0 (S24 `:536`), information chain rule (S25 `:550`, coordinates S26 `:563`), DPI (S31 `:659`, proof S32 `:673`), exact gap and equality conditions (S33 `:689`), I(X;T) ≤ log K (S35 `:725`), affine head ≤ 3/4 on XOR (S40a `:879`).

**Note.** One article per slide with pace line (section, minutes, elapsed). Notes write out every proof step and add: support/∞ conventions for log-loss (S21a–S21b), the archived p15 example's defect (E07), the three equivalent Markov forms and noisy processing, the full posterior-criterion proof with the E06 direction correction (g(B) sufficient for A relative to B), a stochastic-encoder example and Midterm 2026 P1(2) worked through (S34–S35), the 8→4→12 bottleneck numbers, and why the unrestricted Bayes rule on X was already perfect (S40b).

## problems04-typicality.html — Typicality: mass, not the mode (40 min)

| Section | Slides | Min | Line |
|---|---|---|---|
| Title | S01 | 0.5 | `:59` |
| **Most likely sequence** | S02–S08: recall weak typicality and H = 31/16; mode Aⁿ with probability 2⁻ⁿ; deviation 15/16 fails ε = 0.1, passes ε = 1 for every n; n = 32 type class (instructor illustration) | 18 | `:71-172` |
| **Strong to weak typicality** | S09–S16: strong typicality, problem, proof route, four proof steps, recap | 19 | `:174-260` |
| Synthesis / closing | S17–S18 | 2.5 | `:262-279` |

Provenance: Midterm 2024 Problem 1(2)(b)–(c) (`../../overleaf/hwexam/midterm24.tex`), quoted verbatim; Midterm 2026 Problem 1(5), adapted with the finite nondegenerate alphabet stated explicitly (`../../overleaf/hwexam/midterm26.tex`). Full locators and the original-wording defect in the note. **Note:** worked solutions with work-pause timings; the S14 note records that the exam solution proves only ≤ while the slides prove the strict bound.
