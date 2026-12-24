# work-r1 — 2026-12-23-privacy-w01-w03

**Branch** `2026-12-23-privacy-w01-w03`, from baseline `deb8210e5fbee14a0f21f731b3609949d9bde0e1`. **Review head**: the commit that adds this file (SHA in the pointer message). It is log-only on top of content head `c4fe24f`.

## Commits

| SHA | Kind | Purpose |
|---|---|---|
| `dcbe6b3` | log | Job record: child plan-v1/job/requests/evidence copies plus the parent planning record (pushed earlier) |
| `4e831db` | archive | P0: `git mv` of `01-dp` … `06-watermark` into `courses/privacy/lectures/backup/`. Repairs inside the moved files are path-only (see P0 below) |
| `c325414` | links/stubs | P0: repo-wide inbound-link and outline-pointer repairs, `backup/OUTLINE.md`, stubs for the five planned active folders |
| `b25882a` | content | P1–P6: six decks, six notes, `checks/p1…p6_check.py`, no slide IDs |
| `67ef52f` | IDs only | `data-slide-id` on every slide and note article (424 lines). Verified: deleting the added attributes restores `b25882a` byte for byte |
| `0b3b0c4` | content fix | Render-audit fixes: W2 problems p10, W3 lecture p10 and p41 |
| `c008ca4` | outlines | P7: leaf `01-privacy-foundations/OUTLINE.md`, 14-week `lectures/OUTLINE.md`, legacy index moved into `backup/OUTLINE.md`, course and root lookup |
| `c4fe24f` | check | `p4_check.py`: the draft-time "no data-slide-id" assertion becomes "deck and note IDs equal the comment IDs" |
| (this) | log | work-r1, refreshed `job.md` copies (child and parent) |

## Package completion

All of P0–P7 are complete. Folder 2 has not been started.

| Package | Deck | Slides | Note articles | Time (sections) |
|---|---|---|---|---|
| P1 | `w01-dp-randomized-response.html` | 49 | 49 | 120 = 20/30/40/20/10 |
| P2 | `w01-problems.html` | 20 | 20 | 60 = 5/25/25/5 |
| P3 | `w02-private-mechanisms.html` | 49 | 49 | 120 = 10/40/40/20/10 |
| P4 | `w02-problems.html` | 21 | 21 | 60 = 5/15/20/15/5 |
| P5 | `w03-privacy-properties.html` | 46 | 46 | 120 = 10/50/35/15/10 |
| P6 | `w03-problems.html` | 27 | 27 | 60 = 5/15/20/15/5 |

That is 212 main slides (144 lecture + 68 problem) and 212 note articles. Each `1 / N` matches the count. Section sums were recomputed from the note pace lines and match the plan blocks exactly.

## P0 archive and inbound links

- **Manifest.** `courses/privacy/lectures/{01-dp,02-generative,03-memorization,04-mia,05-unlearning,06-watermark}/` → `courses/privacy/lectures/backup/<same name>/`. All 124 files moved with their assets, notes, LaTeX and `old/`.
- **Preservation check** (`dcbe6b3` → `4e831db`, ignoring only the identified path substitutions): 124 files, 76 byte-identical, 48 edited. Failures: 0.
  - S1: 264 relative links in 42 HTML files get one more `../`. `../../../../reference/` becomes 5 levels; `04-mia/old/MIA.html` goes from 5 to 6.
  - S2: 31 `privacy/lectures/0N-` → `privacy/lectures/backup/0N-` pointers in the 6 leaf OUTLINEs.
  - No archived scientific text was changed.
- **Out-of-folder touched paths** (all path-only, same line). Repo root: `OUTLINE.md`, `DESIGN_SYSTEM.md:147,150,352` (doc-index-lint ok). Privacy: `courses/privacy/OUTLINE.md`, `courses/privacy/lectures/OUTLINE.md`. Deepmath: `courses/deepmath/OUTLINE.md`. Trustworthy AI: `courses/trustworthy-ai/OUTLINE.md`, `courses/trustworthy-ai/lec02-privacy-dp-note.html:1334`. Infotheory backup: `courses/infotheory/lectures/backup/OUTLINE.md`, `…/06-divergence/OUTLINE.md`, `…/div1-fdivergence-gan-note.html`, `…/div2-fisher-score-note.html`, `…/03-diffentropy/diffentropy3-mi-awgn-note.html`. Talks: `talks/{icml2026,math260624dllm,261128yonseimath,postech260821,kics260521dllm}/OUTLINE.md`. P7 (`c008ca4`) also edits the root `OUTLINE.md` privacy entry and lookup rows, and `courses/privacy/OUTLINE.md`.
- **Deliberately not touched.**
  - Prose nicknames such as "01-dp" with no path: `DESIGN_SYSTEM.md:448–449`, `CLAUDE.md:89`, trustworthy-ai note prose at lines 624, 777 and 1031.
  - A prose mention in the forbidden file `courses/privacy/exam/backup-problems/final26-unused.html:63`. It is not a link, so nothing is blocking.
  - Historical copies: `backup/2026-08-23-pre-docs-slim/*` and 33 older `log/` files.
- **Link check.** Broken relative links: 10 before and 10 after, the identical set. Three are real missing images referenced from the frozen `2_difffusion.tex`; the rest are false positives. outline-lint: 0 stale, the same 7 baseline warnings.

## Checks (at `c4fe24f`)

- `checks/p1…p6_check.py`: all PASS. Counts: p1 29, p2 20, p3 42, p4 25, p5 one combined PASS, p6 19.
- `lint-deck.py`: all 12 files ok.
- Deck vs note ID sequences are identical in all six pairs.
- `outline-lint.py`: 0 stale / 7 baseline warnings across 50 outlines.
- `live-footer.sh`: 0 OVERLAP on all six decks.
- `note-narrow.sh` at 415 px: 0 unclipped overflows on all six notes. `note-scroll.sh`: no scrolling non-MathML boxes.
- `print-scale.py`: 960×540 pt (= 1280×720 px) on every deck.
- `\epsilon` appears only inside quoted homework text.
- **Render inspection.** All 212 pages were rendered at `-r 60` and read: 49 + 20 + 49 + 21 + 46 + 27. Pages re-checked at `-r 150`: W1 lecture 25, 27; W1 problems 4; W2 lecture 10, 12, 46; W2 problems 10, 12; W3 lecture 10, 41. Fixed pages re-rendered: W2 problems 10, W3 lecture 10 and 41.
  - **Blocking, fixed in `0b3b0c4`.** (1) W2 problems p10: the grey axis ran through the dashed `μ(D′) ± t ?` label; the box now has a white fill. (2) W3 lecture p10: the annotation "deterministic case, each u" overran the card; it now reads "each fixed u". (3) W3 lecture p41: the footnote ended mid-phrase ("for every past"); it now reads "Theorem holds each round: hidden uniform size-m sample, ε-DP base, any history". This is a wording repair, and the theorem's hypotheses are unchanged.
  - **Non-blocking, left as is.**
    - W1 lecture p25: the three stacked ratios in the right card are tight.
    - W1 lecture pp27, 35: the ∎ sits in the footer cite line.
    - W1 problems pp4, 10: the `i≠j` label stacked over `=` is tight.
    - W2 lecture p44: inline fractions on the second display line.
    - W3 problems pp3, 4, 10, W3 lecture p45: `→` connector glyphs are small.
    - Several pages have lower-half white space: W1 lecture 7, 8, 20, 21, 26, 48; W3 lecture 24; W3 problems 3, 7, 13, 20.
    - W2 lecture p46 uses the standard `fl-sub` sub-line class.
    - None is an overflow, overlap or type reduction.

## Original computed figures

Every figure is an inline SVG by the speaker. The coordinate formula is in an HTML comment directly above each SVG. No external figures were used.

- **W1 lecture S08 (p9) / S10 (p11)** — Laplace(scale 1) densities centred at 11 and 10, labelled schematic. Masses on T = [12, 14] are ≈ 0.159 and ≈ 0.059, ratio ≈ 2.72 ≤ e. Generator and check: `checks/p1_check.py` (Figures block). Mapping: `w01-dp-randomized-response.html:222,273`.
- **W1 lecture S37 (p46)** — schematic bell `Y = 220 − 170·exp(−u²/2)`, a = 1.8 (`:797`).
- **W2 lecture S12 (p12)** — exact Lap(1) density with tails beyond |z| > 1.5 shaded. `X = 640 + 120z`, `Y = 330 − 560p(z)` (`w02-private-mechanisms.html:336`). Coordinates come from `python3 -I …/checks/p3_check.py --plots` (`PLOT_S12`).
- **W2 lecture S39a (p39)** — bound min{1, k e^{−s}} for k = 4, ε/(2Δ) = 1, a = ln 4 (`:747`). Generated with `p3_check.py --plots` (`PLOT_S39`).
- **Bar charts.** Coordinates are exact from the stated counts, votes and probabilities (W2 lecture `:255`, `:487`, `:518`, `:654`, `:813`). The W3 lecture p41 ledger bars are to scale: 3 vs 3 × 0.158565 ≈ 0.4757, checked in `p5_check.py`.

## Planned-ID → actual page mapping

Plan IDs restart at S01 in each deck. The actual ID keeps the plan ID, and a letter suffix marks a split; nothing was added or removed outside splits. Line = line of the slide `<div>` at `c4fe24f`. Bold rows are dividers. Titles are the final titles; where they differ from the plan wording, that is a title-preference change (Prefer column), with the point unchanged.

#### `w01-dp-randomized-response.html` — 49 slides

| Page | ID | Line | Title |
|---|---|---|---|
| 1 | S01 | `:82` | Title |
| 2 | S02 | `:101` | Contents |
| 3 | S03 | `:112` | **01 Privacy target** (divider) |
| 4 | S04 | `:127` | An aggregate still uses every record |
| 5 | S05 | `:150` | Two exact counts can reveal one bit |
| 6 | S06a | `:165` | One record is the unit of protection |
| 7 | S06b | `:179` | A person may own several records |
| 8 | S07 | `:192` | Who sees the raw records? |
| 9 | S08 | `:218` | Privacy needs overlapping outputs |
| 10 | S09 | `:252` | Neighbouring datasets differ in one record |
| 11 | S10 | `:269` | An event is a set of outputs |
| 12 | S11 | `:298` | Definition: ε-differential privacy |
| 13 | S12 | `:315` | Swap the pair for the lower bound |
| 14 | S13 | `:329` | e^ε caps the probability ratio |
| 15 | S14 | `:344` | Zero stays zero |
| 16 | S15 | `:359` | An exact count fails every finite ε |
| 17 | S16 | `:374` | DP is not anonymity |
| 18 | S17 | `:394` | Name the four parts of a guarantee |
| 19 | S18 | `:409` | **02 Randomized response** (divider) |
| 20 | S19 | `:424` | Tell the truth with probability ρ |
| 21 | S20 | `:448` | Both endpoints fail; the dial lives between |
| 22 | S21 | `:476` | Set the truth-to-flip ratio to e^ε |
| 23 | S22 | `:486` | At ε = ln 3, truth wins three to one |
| 24 | S23 | `:502` | Theorem: randomized response is ε-DP |
| 25 | S24a | `:515` | Proof — output y = 1 |
| 26 | S24b | `:532` | Proof (continued) — output y = 0 |
| 27 | S25 | `:546` | Proof (continued) — sum over the event |
| 28 | S26 | `:559` | Each respondent releases one randomized bit |
| 29 | S27 | `:596` | Theorem: the report vector is ε-DP |
| 30 | S28a | `:609` | Proof outline — report vector |
| 31 | S28b | `:624` | Step 1 — factor one output vector |
| 32 | S28c | `:635` | Step 2 — cancel the shared factors |
| 33 | S29a | `:650` | Step 3 — one surviving factor, one e^ε |
| 34 | S29b | `:660` | Step 4 — sum over the event |
| 35 | S29c | `:670` | Recap — one changed record, one e^ε |
| 36 | S30 | `:678` | The collector sees only the reports |
| 37 | S31 | `:707` | **03 Statistical utility** (divider) |
| 38 | S32 | `:722` | Each report is a biased coin |
| 39 | S33a | `:737` | Average the reports, then invert |
| 40 | S33b | `:752` | The estimate is unbiased |
| 41 | S34a | `:766` | Independent reports: variances add |
| 42 | S34b | `:776` | Each report has variance 1/4 − γ² |
| 43 | S35a | `:787` | Recall — Chebyshev's inequality |
| 44 | S35b | `:815` | Apply Chebyshev to the estimate |
| 45 | S36 | `:829` | A sufficient sample size |
| 46 | S37 | `:840` | Worked example: 50,000 respondents |
| 47 | S38 | `:855` | Recap — one mechanism, two questions |
| 48 | S39 | `:870` | Check: one person, three rows |
| 49 | S40 | `:883` | One record, one e^ε |

#### `w01-problems.html` — 20 slides

| Page | ID | Line | Title |
|---|---|---|---|
| 1 | S01 | `:71` | Randomized Response Beyond Bits |
| 2 | S02a | `:83` | Recall: Neighbours and Pure DP |
| 3 | S02b | `:98` | Recall: Binary Randomized Response |
| 4 | S02c | `:112` | Recall: Cancel, Then Sum |
| 5 | S03 | `:128` | **Categorical Response** (divider) |
| 6 | S04 | `:136` | Historical Prompt: Choose the Weights |
| 7 | S05 | `:155` | Student Attempt: Normalize the Channel |
| 8 | S06 | `:169` | Solution: Exponential Truth Weight |
| 9 | S07 | `:185` | Solution: Compare One User's Outputs |
| 10 | S08 | `:200` | Solution: Cancel Unchanged Users |
| 11 | S09 | `:217` | Three Symbols Give Simple Probabilities |
| 12 | S10 | `:232` | **One-Hot Response** (divider) |
| 13 | S11 | `:240` | Historical Prompt: Randomize the Bits |
| 14 | S12 | `:256` | Student Attempt: Find the Changed Factors |
| 15 | S13 | `:275` | Two Bits Change, Not One |
| 16 | S14 | `:291` | Solution: Use Epsilon/2 per Bit |
| 17 | S15 | `:307` | Solution: Multiply the Two Factors |
| 18 | S16 | `:324` | A Numerical Check Catches the Factor |
| 19 | S17 | `:339` | The Encoding Determines the Proof |
| 20 | S18 | `:362` | Questions |

#### `w02-private-mechanisms.html` — 49 slides

| Page | ID | Line | Title |
|---|---|---|---|
| 1 | S01 | `:91` | Private Numerical and Discrete Releases |
| 2 | S02 | `:112` | Contents |
| 3 | S03 | `:144` | Recall the Privacy Contract |
| 4 | S04 | `:159` | Two Useful Outputs |
| 5 | S05 | `:186` | **Numerical Releases** (divider) |
| 6 | S06 | `:201` | Sensitivity Measures One-Row Effect |
| 7 | S07 | `:214` | Counts Move by One |
| 8 | S08 | `:234` | Means Move by One Over n |
| 9 | S09 | `:251` | A Histogram Changes Two Bins |
| 10 | S10 | `:289` | Unbounded Means Need a Restriction |
| 11 | S11 | `:316` | Clipping Creates a Bounded Query |
| 12 | S12 | `:332` | Laplace Noise Has Exponential Tails |
| 13 | S13 | `:359` | The Laplace Mechanism |
| 14 | S14 | `:373` | Proof Route: Density Ratio, Then Integrate |
| 15 | S15 | `:388` | Proof, Step 1: Write the Density |
| 16 | S16 | `:399` | Proof, Step 2: Compare the Shifts |
| 17 | S17 | `:410` | Proof, Step 3: Calibrate the Scale |
| 18 | S18 | `:421` | Proof, Step 4: Integrate the Event |
| 19 | S19 | `:432` | Proof Recap: Geometry Calibrates Privacy |
| 20 | S20 | `:441` | Scalar Accuracy Follows the Tail |
| 21 | S21 | `:452` | A Noisy Mean Stays Useful |
| 22 | S22 | `:468` | **Private Selection** (divider) |
| 23 | S23 | `:483` | Scores Compare Possible Decisions |
| 24 | S24 | `:513` | Score Sensitivity Is Uniform |
| 25 | S25 | `:548` | Exponentiate and Normalize |
| 26 | S26 | `:567` | The Exponential Mechanism |
| 27 | S27 | `:581` | Privacy Proof Route: Four Comparisons |
| 28 | S28 | `:596` | Proof, Step 1: Separate the Ratio |
| 29 | S29 | `:607` | Proof, Step 2: Bound the Score Factor |
| 30 | S30 | `:618` | Proof, Step 3: Bound the Normalizer |
| 31 | S31 | `:629` | Proof, Step 4: Finish at Events |
| 32 | S32 | `:641` | Privacy Proof Recap: Two Half-Budgets |
| 33 | S33 | `:650` | Utility Is Score Loss |
| 34 | S34 | `:684` | A High-Probability Utility Bound |
| 35 | S35 | `:698` | Utility Proof, Step 1: A Good Denominator |
| 36 | S36 | `:709` | Utility Proof, Step 2: Suppress Bad Candidates |
| 37 | S37 | `:720` | Utility Proof, Step 3: Choose the Threshold |
| 38 | S38 | `:731` | Expected Loss Uses Tail Area |
| 39 | S39a | `:744` | Two Regions Under the Tail Bound |
| 40 | S39b | `:772` | The Expected Gap Is at Most (2Δ/ε)(ln k + 1) |
| 41 | S40 | `:782` | **Worked Decisions** (divider) |
| 42 | S41 | `:795` | Three Vote Scores Yield Simple Weights |
| 43 | S42 | `:809` | Sampling Does Not Guarantee the Winner |
| 44 | S43 | `:843` | Exact Toy Loss Is Four Sevenths |
| 45 | S44 | `:857` | Worst-Case Bounds Are Not Observations |
| 46 | S45 | `:869` | Choose by Output Semantics |
| 47 | S46 | `:898` | Sensitivity Links Privacy to Utility |
| 48 | S47 | `:922` | Check the Unbounded Input |
| 49 | S48 | `:953` | Questions |

#### `w02-problems.html` — 21 slides

| Page | ID | Line | Title |
|---|---|---|---|
| 1 | S01 | `:60` | Support, Sensitivity and Clipping |
| 2 | S02 | `:72` | Three Proof Tools |
| 3 | S03 | `:105` | **Uniform Noise** (divider) |
| 4 | S04 | `:113` | Historical Prompt: Replace Laplace Noise |
| 5 | S05 | `:129` | Student Attempt: Compare Supports |
| 6 | S06 | `:154` | Solution: An Uncovered Interval |
| 7 | S07 | `:181` | Solution: No Finite Pure-DP Parameter |
| 8 | S08 | `:193` | **Unbounded Mean** (divider) |
| 9 | S09 | `:208` | Historical Prompt: Uniform Accuracy |
| 10 | S10 | `:222` | Student Attempt: Separate Two Means |
| 11 | S11 | `:246` | Solution: Choose Strictly Disjoint Intervals |
| 12 | S12 | `:278` | Solution: Transfer Probability Using DP |
| 13 | S13 | `:290` | Solution: The Masses Exceed One |
| 14 | S14 | `:316` | **Clipped Mean** (divider) |
| 15 | S15 | `:324` | Historical Prompt: Use Public R |
| 16 | S16 | `:345` | Student Attempt: Locate the Clipping |
| 17 | S17a | `:368` | Solution: Clip Before Averaging |
| 18 | S17b | `:387` | Solution: Sensitivity 2R/n Everywhere |
| 19 | S18 | `:397` | Solution: Quantify Conditional Accuracy |
| 20 | S19 | `:410` | Three Failures, Three Checks |
| 21 | S20 | `:439` | Questions |

#### `w03-privacy-properties.html` — 46 slides

| Page | ID | Line | Title |
|---|---|---|---|
| 1 | S01 | `:83` | Privacy across a Pipeline |
| 2 | S02 | `:104` | Three Accounting Questions |
| 3 | S03 | `:137` | Recall the Released Guarantee |
| 4 | S04 | `:173` | A Dashboard Has Many Steps |
| 5 | S05 | `:193` | **Privacy Properties** (divider) |
| 6 | S06 | `:201` | Post-Processing Uses Only the Output |
| 7 | S07 | `:220` | Post-Processing Theorem |
| 8 | S08a | `:236` | Proof: Pull Back an Event |
| 9 | S08b | `:254` | Proof: Apply the Guarantee to the Preimage |
| 10 | S09 | `:265` | Proof: Average Independent Seeds |
| 11 | S10 | `:276` | Raw Access Breaks the Premise |
| 12 | S11 | `:306` | Queries May Depend on Answers |
| 13 | S12 | `:326` | Adaptive Composition Theorem |
| 14 | S13 | `:342` | Proof: Factor the Transcript |
| 15 | S14 | `:357` | Proof: Bound Each Factor |
| 16 | S15 | `:368` | Proof: Sum Transcript Events |
| 17 | S16 | `:380` | Many Releases Share a Budget |
| 18 | S17 | `:398` | Cached Output Is Not a New Query |
| 19 | S18 | `:429` | Group Privacy Changes the Unit |
| 20 | S19 | `:472` | Group Privacy Theorem |
| 21 | S20 | `:488` | Proof: Chain Neighbouring Worlds |
| 22 | S21 | `:498` | Five Rows Need Five-Row Accounting |
| 23 | S22 | `:523` | **Hidden Subsampling** (divider) |
| 24 | S23 | `:531` | The Sampling Protocol Matters |
| 25 | S24 | `:551` | Two Conditional Worlds |
| 26 | S25 | `:573` | Amplification Theorem |
| 27 | S26 | `:589` | Proof Route |
| 28 | S27 | `:604` | Proof: Decompose the Event |
| 29 | S28 | `:634` | Proof: Compare Included Worlds |
| 30 | S29 | `:664` | Proof: Couple Inclusion to Exclusion |
| 31 | S30a | `:697` | Proof: The Excluded Sample Is Uniform |
| 32 | S30b | `:721` | Proof: Average the Coupled Bound |
| 33 | S31 | `:732` | Proof: Blend the Comparisons |
| 34 | S32a | `:747` | Proof: Align the First Coefficient |
| 35 | S32b | `:758` | Proof: Align the Second Coefficient |
| 36 | S33 | `:769` | Proof: Compare the Mixtures |
| 37 | S34 | `:779` | Proof Recap |
| 38 | S35 | `:793` | The Small-ε Shortcut Has Limits |
| 39 | S36 | `:808` | **Release Ledger** (divider) |
| 40 | S37 | `:816` | Three Answers Spend One Unit |
| 41 | S38 | `:838` | Sampling Changes Each Line Item |
| 42 | S39 | `:856` | Do Not Swap Accountants |
| 43 | S40 | `:881` | Audit What Is Actually Released |
| 44 | S41 | `:904` | Four Rules, One Transcript |
| 45 | S42 | `:918` | Check the Hidden Assumption |
| 46 | S43 | `:941` | Questions |

#### `w03-problems.html` — 27 slides

| Page | ID | Line | Title |
|---|---|---|---|
| 1 | S01 | `:79` | The Statistical Price of Local Privacy |
| 2 | S02 | `:92` | Three Variance Calculations |
| 3 | S03 | `:124` | Fix the Dataset First |
| 4 | S04 | `:153` | **Central Estimate** (divider) |
| 5 | S05a | `:169` | Historical Prompt: The Shared Setup |
| 6 | S05b | `:183` | Historical Prompt (a): Noise and Variance |
| 7 | S06 | `:197` | Student Attempt: Calibrate Before Calculating |
| 8 | S07a | `:213` | Solution (a1): The Noise Is Lap(1/(nε)) |
| 9 | S07b | `:226` | Solution (a2): Variance 2/(n²ε²) |
| 10 | S08 | `:235` | **Local Estimate** (divider) |
| 11 | S09a | `:252` | Historical Prompt (b): Each User Randomizes |
| 12 | S09b | `:265` | Historical Prompt (b): The Debiased Estimator |
| 13 | S10 | `:278` | Student Attempt: Start With One Report |
| 14 | S11 | `:294` | Solution: Both Bits Have Equal Variance |
| 15 | S12 | `:307` | Solution: Independent Variances Add |
| 16 | S13a | `:325` | Solution: Write the Estimator as aS + c |
| 17 | S13b | `:337` | Solution: The Exact Local Variance |
| 18 | S14 | `:345` | **Compare the Costs** (divider) |
| 19 | S15a | `:358` | Historical Prompt (c): Approximate Both Variances |
| 20 | S15b | `:373` | Historical Prompt (c): Match the Sample Sizes |
| 21 | S16 | `:386` | Student Attempt: Keep the Factor Two |
| 22 | S17a | `:398` | Solution: The Local Leading Term |
| 23 | S17b | `:411` | Solution: Quadratic Sample Growth |
| 24 | S18a | `:421` | Exact Equality Retains ε |
| 25 | S18b | `:430` | The Finite-ε Factor Approaches One Half |
| 26 | S19 | `:445` | Less Trust Costs More Noise Here |
| 27 | S20 | `:466` | Questions |

**Splits** (plan ID → pages):
- **W1 lecture:** S06→S06a/b, S24→S24a/b, S28→S28a/b/c, S29→S29a/b/c, S33→S33a/b, S34→S34a/b, S35→S35a/b.
- **W1 problems:** S02→S02a/b/c.
- **W2 lecture:** S39→S39a/b.
- **W2 problems:** S17→S17a/b.
- **W3 lecture:** S08→S08a/b, S30→S30a/b, S32→S32a/b.
- **W3 problems:** S05, S07, S09, S13, S15, S17 and S18 each split into a/b.

Every split keeps its row's point and minutes; the times are shared between the halves.

## Old source → new page

- **`backup/01-dp/dp1-reconstruction.html`** §01 pp3–14 (motivating attacks) → W1 lecture pp1, 3–5. These pages use synthetic aggregates only.
- **`dp2-pure-dp.html`**
  - pp14–27 (ε-DP) → W1 lecture pp6–18, plus recall on pp28, 36, 47–49.
  - pp3–13 and 23–27 (randomized response) → W1 lecture pp19–46.
  - Recall cards on W1 problems pp2–4.
- **`dp2-pure-dp.html` pp28–49 → W2 lecture**, by dp2 page:
  - 29 → p6; 30 → pp7–8; 31 → p12; 32 → p13; 34 → pp14–15; 35 → p16; 36 → pp17–18; 37 → p20.
  - 40 → p23; 41 → p4; 42 → pp25–26; 43 → pp27–28; 44 → p29; 45 → pp30–31; 46 → pp33–34.
  - 47 → pp35–37; 48 → pp38, 40; 49 → p45.
  - Pages without a dp2 locator are new, by the speaker: recalls, dividers, examples, closing.
- **`dp3-properties.html` → W3 lecture.** Post-processing is now first.
  - Opening: p1 → p1; p2 → p2; p4 → p3.
  - Post-processing: p11 → p5; p12 → p6; p13 → p7; p14 → pp8–9; p15 → p10; p16 → p11.
  - Composition: p6 → p12; p7 → p13; p8 → p14; pp8–9 → p15; p9 → p16; p10 → p17.
  - Group privacy: p17 → p19; p18 → p20; p19 → p21; p20 → p22 (scaling table replaced).
  - Subsampling: p21 → p23; pp22–24 → p24; p25 → p26; p26 → p27; p27 → p28; p28 → p29; p29 → pp30–32 (the gap is filled); p30 → p33; p31 → pp34–36; p32 → p37; p33 → p38; p34 → p39 and the ledger section.
- **`exam/hw2.tex` Q1(a–b) → W1 problems.**
  - Prompts (lines 31–46): pp1, 6, 13.
  - Original solution (lines 48–57): corrected on pp8–10.
  - Lines 65–68: corrected on p16.
- **`exam/hw1.tex` → W2 problems.**
  - Q5 (lines 247–254): p4. Its solution (256–261) → pp6–7.
  - Q7(a) (314–323): p9. Its solution (339–359) → pp11–13.
  - Q7(b) (324–333): p15. Its solution (361–373) → pp17, 19.
- **`midterm26.tex` Q1 → W3 problems.**
  - Setup and (a): lines 57–68 → pp1, 5, 6. Solution (a) (93–98) → pp8–9.
  - (b): lines 70–79 → pp11–12. Solution (b) (101–125) → pp14–17.
  - (c): lines 82–84 → pp19–20. Solution (c) (127–143) → pp22–23, with the corrected exact/asymptotic distinction on pp24–25.

## Deviations (slides' authority, reported)

- **W1 lecture.** Nine step splits (above). Several titles were rewritten as findings. The S38 recap is a table. The S08/S10 curves are labelled schematic.
- **W1 problems.** The three recall cards are split S02a/b/c. The k = 3 and k = 5 numbers are labelled illustrative. With only two sections, the deck has no Contents slide (plan item 4).
- **W2 lecture.**
  - S02 is titled "Contents" (the plan prefers "Three design decisions").
  - S39 is split. S41 and S44 are retitled.
  - Wording from S06/S11 moved to the note.
  - S47 is a table.
- **W2 problems.** S02 "Three Proof Tools" is the Contents slide, with the recalls in the note and at the point of use. S17 is split. S19 has a highlight.
- **W3 lecture.** S08, S30 and S32 are split. The S01 author line keeps an inline style copied from the exemplar title slide; lint is ok and no type is reduced.
- **W3 problems.** Seven a/b splits (27 slides vs 20 planned); the plan's minutes are unchanged.
- **Integrator changes.** In `0b3b0c4`: the W3 lecture p10 annotation is now "each fixed u", and the p41 footnote is reworded. `p4_check.py` now tests IDs.

## Historical corrections (labelled on the slides and in the notes; originals unchanged)

- **HW2 Q1 original solution.**
  - Line 57 states the bound without proof.
  - Line 65 says "bounded by ε" where e^ε is meant.
  - Lines 66–68 call the keep probability the flip probability.
  - W1 problems p15 carries the direct two-bit proof.
- **HW1 Q5/Q7.** Corrected on the W2 problems pages:
  - positive-probability event (p6);
  - strictly disjoint intervals (p11);
  - clipping that stays private for all inputs, with sensitivity 2R/n (pp17–18).
- **Midterm 2026 Q1(c).**
  - The original intermediate (1+ε)/(nε²) overstates the local variance and is not a valid first-order correction.
  - The original drops the factor 2 in the central O(·) variance.
  - Labelled corrections are on pp22–25, with the exact equation kept separate from the asymptotic one (p24 vs p25).

## Plan issues and unverified items (for slides-review)

1. **dp3/hw1 Q2 (not used on slides).** P5 observed that the baseline hw1 Q2 solution's summed inequality may swap multiplicities. Each I₁ should have n − m partners and each I₂ m preimages. The W3 lecture coupling proof (pp30–32) derives the counts itself and does not rely on that text. The observation itself is unverified; I did not change the archived or exam text.
2. **Midterm 2026 Q1(c).** The corrections above change the original's stated intermediate result. Please confirm that this labelling is acceptable.
Note (not an issue): print-scale `p1_yMax` is 411–463 pt across the six decks (exemplar lecture 460.6); it varies with the title-slide content. Page size and median title x (43.44 vs exemplar 43.23) match.

No fact was added from memory. The citations were checked against the baseline sources:
- Warner, JASA 1965: `dp2-pure-dp.html:94`.
- Dwork–McSherry–Nissim–Smith, TCC 2006: dp2 `:275`.
- McSherry–Talwar, FOCS 2007: dp2 `:677`.
- The Dwork–Roth section numbers match evidence E03–E07.
