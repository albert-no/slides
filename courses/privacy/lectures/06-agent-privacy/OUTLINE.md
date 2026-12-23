# privacy/lectures/06-agent-privacy/ — Agent privacy (W14)

**Status: built, in review** (job `2026-12-24-privacy-w14`, plan-v1; folder 6 of the 14-week course map). Not approved and not integrated until slides-review gives its verdict. The style follows folders 1–5. The lecture is concept-first: study design → metric → selected result → limit of the claim, with source qualifiers in the note. The problem session uses rigorous mode: task → attempt page → stepwise solution → checks. The lecture runs 120 min and the problem session 60 min. Section budgets are listed below and match the paired notes.

All examples are synthetic or aggregate. The decks name no real person, handle or profile and show no operational deanonymization prompt, pipeline, code or setting.

Archived source (read-only): `../backup/`. The historical problem is the 2026 final, `../../exam/final26.tex` lines 196–225 (parts (a)–(c) at 206–221; solutions 228–255), adapted as on S04 and in the note: two wording repairs (a neutral title; "pointwise envelope" for part (b)'s "uniform bound"), the exam's `g_NPO` identified as half the loss term's gradient (S25), and the part (c) bound stated for every `p_θ > 0` rather than "as π → 0" (S24). Part (d) is omitted. The exam file is unchanged.

Sources (lecture):
- Lermen, Paleka, Swanson, Aerni, Carlini, Tramèr, "Large-scale online deanonymization with LLMs", USENIX Security 2026, pp. 1947–1966 — linkage study, metrics, Fig. 3 left panel.
- Lande and Roskot, "Agent-Based Methodology for the Detection, Attribution, and Deanonymization of Cyber Threat Actors…", CCDCOE technical report, December 2026 — swarm workflow, conceptual lessons only; no scores reproduced.
- Huang, Fu, Meng, Chaudhuri, "InferPriv: Evaluating Inferential Privacy Leakage in LLM Assistants", arXiv 2610.34640v1 (preprint, 25 Oct 2026) — indirect disclosure, one selected Table 1 row.

Shared notation:
- **Linkage (W14 lecture).** Precision = correct / reported matches; recall = correct / matchable queries (queries with a known true match). Fixed-pool and online settings are kept apart.
- **Indirect disclosure (W14 lecture).** Direct@5 (vocabulary check on the reply), Inferential1@5 (any of five ranked guesses), control-adjusted by subtracting the no-record control; the evaluator reads only the reply.
- **NPO (W14 problems).** Positive likelihood `p_θ`, fixed reference `p_ref` (zero gradient), ratio power `ρ = (p_θ/p_ref)^β = e^u` (ρ as in the exam solution, line 248), `β > 0`, logistic `σ(u) = 1/(1+e^{−u})` (here `σ` is the sigmoid, not a noise scale), gradient bound `‖∇p_θ‖ ≤ G`.

## Files

| Week | Deck | Note | Slides | Time | Topic |
|---|---|---|---|---|---|
| 14 | `w14-agent-privacy.html` | `w14-agent-privacy-note.html` | 54 | 120 | LLM-assisted account linkage (precision/recall on known matches, fixed pool vs internet), swarm attribution as a reported workflow, indirect disclosure in assistant replies (InferPriv), false attribution and citation entailment, privacy boundaries of DP, MIA, unlearning and watermarking |
| 14 | `w14-problems.html` | `w14-problems-note.html` | 36 | 60 | Final 2026 NPO problem (a–c), repaired: softplus derivative, weighted gradient with a pointwise envelope, probability-gradient bound |

The two decks have 90 main pages (54 lecture, 36 problem) and 90 note articles. Together they total 120 + 60 = 180 authored minutes.

Slides carry `data-slide-id` (plan row IDs). Each note `<article>` has the same ID, title and order. There are no split slides, so every page is one plan row. Every slide and article is preceded by a `<!-- Sxx — Title -->` comment.

Checks: `checks/check-w14-agent-privacy.py` and `checks/check-w14-problems.py`. Run them with `python3 -I`; each prints PASS lines and `ALL PASS`. Each one verifies:
- a listed selection of the slide numbers and identities: toy arithmetic exactly with `fractions.Fraction`, derivative identities at sampled points by finite differences;
- the section budgets, the per-row minutes and elapsed times;
- that the deck's and note's comment IDs, `data-slide-id` attributes, titles and order agree, and the `1 / N` total.

Quoted source values were checked by hand against the papers, and the raster figure, label placement and layout on the renders; no script covers those, and passing checks are not a full factual or proof review.

Figures:
- `figs/w14-lermen-fig3-left.png` — Lermen et al., USENIX Security 2026, Fig. 3 left panel (PDF p. 8), cropped without repainting; on lecture S12 (p12).
- `figs/w14-inferpriv-bars.py` — draws original bars from InferPriv Table 1 selected cells, with its data in the JSON file of the same name; on lecture S32 (p32).

All other diagrams are inline SVG/HTML by the speaker.

---

## w14-agent-privacy.html — Recent privacy risks in agentic AI (54 slides, 120 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| **Linking identities** | S01–S19: title, contents, privacy beyond training data, linkage question, two studies, online vs fixed-pool, known matches, precision, recall, matching variants, Fig. 3, closed pool vs internet, swarm workflow, agents vs sources, aliases, reproducible records, hypotheses vs evidence, release audit | 1–19 | 45 | `:92-509` |
| **Indirect disclosure** | S20–S36: who sees the reply, need vs biography, memory permission, InferPriv design, protected tasks, control, reply-only evaluator, direct and inferential tests, control adjustment, non-disjoint tests, selected bars, utility, benchmark limits, input/output controls, send boundary | 20–36 | 35 | `:510-862` |
| **False attribution** | S37–S44: truth vs permission, wrong plausible links, shared origin, one claim at a time, citation entailment, uncertainty, correction | 37–44 | 20 | `:863-1008` |
| **Privacy boundaries** | S45–S54: DP, post-processing input boundary, membership tests, unlearning reference, watermark origin, access and purpose, synthetic assistant audit, four-question recap, thank you | 45–54 | 20 | `:1009-1173` |

Linkage: precision S09 `:260`, recall S10 `:304`, Fig. 3 S12 `:363`, closed pool S13 `:381`. Indirect disclosure: need vs biography S22 `:542`, protected tasks S25 `:593`, reply-only evaluator S27 `:635`, control S30 `:691`, non-disjoint tests S31 `:716`, bars S32 `:739`, limits S34 `:803`. False attribution: S38 `:878`, citation entailment S42 `:962`. Boundaries: DP S46 `:1026`, post-processing S47 `:1044`, watermark S50 `:1106`, audit S52 `:1140`, recap S53 `:1155`.

## w14-problems.html — NPO gradient weights: historical problems (36 slides, 60 min)

| Section | Slides | Pages | Min | Line |
|---|---|---|---|---|
| **Setup and softplus** | S01–S13: title, contents, historical selection and repairs, positive likelihoods, NPO objective, part (a) with attempt, exponential ratio, softplus → sigmoid, zero reference gradient, two checks | 1–13 | 20 | `:60-262` |
| **Weighted gradient** | S14–S22: part (b) with attempt, β cancellation, finite average, triangle inequality, scalar multiplier, pointwise vs uniform, cancellation | 14–22 | 20 | `:263-387` |
| **Probability-gradient bound** | S23–S32: part (c) target, half contribution, attempt, four proof steps, finite-probability check, scope | 23–32 | 15 | `:388-503` |
| Synthesis | S33–S36 | 33–36 | 5 | `:504-540` |

Reference condition S12 `:233`, ratio check S13 `:252`. Pointwise envelope S21 `:337`, cancellation S22 `:360`. Part (c): half contribution S25 `:415`, proof S27–S30 `:439-482`, finite check S31 `:483`, scope S32 `:494`. Recap S34 `:512`.
