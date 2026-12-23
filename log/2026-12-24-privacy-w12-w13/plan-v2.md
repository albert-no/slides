# Changes from plan-v1 — round-1 correction order

This complete version supersedes plan-v1 for the remaining folder-5 work. Start from reviewed **55ae905a499515a26b1fa664fed09b6a9350f08c**, not a new branch. The original baseline remains **4de94830001d4374458fc999c4bdd4bfa26a865d**. Read **review-r1.md** for the numbered, self-contained corrections and exact locations.

1. **Planner corrections:** P3 S10 must say forget/retain evaluation, not claim TOFU evaluation is wholly held-out. P3 S45's implication direction is release-law guarantee → fixed score-law guarantee, never the reverse; the builder already got this right. P3 S38 needs a finding title. Keep S46 as a proposed classroom evaluation protocol, not a report of TOFU's experimental procedure.
2. **Clarify without deepening:** likelihood reduction is not passing the forget benchmark; a model update is an unlearning attempt, not evidence of deletion. Scope the convex recall to the classroom retained-objective/output-noise derivation. A bounded per-example log-gradient is one sufficient extra condition, not a necessary condition for any bounded total gradient. Repair local/global assumptions, differentiability-only remainder wording and the Gaussian recap's given/choose/therefore logic.
3. **Keep required context visible:** expand NPO/TOFU at first substantive use, explain ROUGE-L and every-set/every-metric aggregation, and keep Newton prerequisites in the main body. Do not shrink essential table headings or move assumptions into citations.
4. **Accept builder decisions:** retain all six documented splits, the corrected historical-solution explanation on W12 problems S25, Appendix A.1 as a valid Gaussian citation, and fresh pinned-version figure crops. No historical source, accepted folder or shared file changes. The historical TeX solution locator is corrected by E17.
5. **Scope/time unchanged:** four pairs, 120/60/120/60 minutes, all original section budgets, same selected proofs and one benchmark. Current 56/31/56/28 = 171 main pages and 171 notes are accepted as the pre-revision mapping, not a cap. Any necessary new splits divide existing minutes and preserve IDs according to PIPELINE.md. No new curriculum approval is needed for these factual/design repairs.

The full original row specifications follow, with corrected rows below. Existing split IDs implement their parent row; do not recreate or renumber IDs to match the unsplit planning table. All review-r1 blocking findings apply to both main and matching note. Frozen plan-v1/work-r1 remain unchanged.

---

# W12–W13: compare deletion with retraining, then evaluate an LLM intervention

**Complete stage4 work order; releases folder5 only.** Parentplan-v2 is the approved curriculum/time authority and plan-v3 supplies sequential integration. Baseline **4de94830001d4374458fc999c4bdd4bfa26a865d**. Job/branch **2026-12-24-privacy-w12-w13**. All new teaching files live in `courses/privacy/lectures/05-data-removal/`.

## 1. Audience, argument, scope and budgets

Master's students with probability, differentiation and basic linear algebra. W12 is rigorous; W13 is application-focused but retains the selected objective/gradient derivation on slides. Explain Hessians as local curvature before inversion, and explain forget/retain examples, the two reference models and benchmark metrics before showing curves. **Argument:** deletion is a comparison against a specified retraining procedure; a local correction needs a valid error argument; an empirical LLM intervention needs both forgetting and retention evidence and does not inherit that certificate.

Four main decks and four canonical paired instructor notes:

| Package | Main file | Companion | Target pages | Minutes |
|---|---|---|---:|---:|
| P1 | w12-convex-unlearning.html | w12-convex-unlearning-note.html | 55 | 120 |
| P2 | w12-problems.html | w12-problems-note.html | 29 | 60 |
| P3 | w13-llm-unlearning.html | w13-llm-unlearning-note.html | 53 | 120 |
| P4 | w13-problems.html | w13-problems-note.html | 28 | 60 |

Target165 main+165 note articles,360min. Counts/layouts are **targets, not caps**; split when needed, preserve IDs and divide the existing minutes. No extra teaching time. Every minute below includes the title/divider/attempt/closer beat. Main and note section sums must agree.

| Deck | Sections and exact budgets |
|---|---|
| W12 lecture | Deletion target20; Influence and Newton30; Residual proof40; Gaussian comparison20; Synthesis10 |
| W12 problems | Setup5; Differentiate the path18; Interpret the approximation12; Bound deletion-choice sensitivity20; Synthesis5 |
| W13 lecture | Forgetting and retention20; GA and NPO40; One TOFU benchmark30; Limits and evaluation20; Synthesis10 |
| W13 problems | Setup8; Compare two noisy releases26; Read the scaling20; Synthesis6 |

Historical hours: HW4Q4(a–c) and corrected HW4Q5(b–c), respectively. No new question is mislabelled historical. Additional numerical sanity checks are explicitly classroom illustrations of the selected problems. W14's Final2026Q3 NPO exercise is **not** built here.

Exclusions: diffusion, capacity/sequential-deletion theorems, SISA/classification catalogues, DPO/RLHF derivations, NPO divergence-speed theory, SimNPO/ME/ELM/RMU, WMDP/RWKU/MUSE, operational extraction/relearning procedures, formal KS calibration theory and legal claims. No cryptographic construction, attack, weakness/hardness/robustness/removal analysis. Folder6 stays held. Selection/corrections stay within the approved depth, not a replacement theorem syllabus.

## 2. Baseline map, reuse and corrections

No active decks exist in the target folder at B; its leaf is a planned stub. Stable IDs below are new per-deck IDs; source page numbers are provenance, not retained IDs.

| Baseline source | Pages / location | New use |
|---|---|---|
| backup/05-unlearning/unlearning1-foundations.html | pp8–18;20–46 | P1 definitions, fixed normalization, influence/Newton, selected residual proof and noisy comparison |
| backup/05-unlearning/unlearning1-notes.html | corresponding named sections; legacy page badges stale | Explanation only; correct E02 errors, do not copy stale count/badges or unsupported statements |
| backup/05-unlearning/unlearning2-llm.html | pp25–40;56–59 and benchmark limits | P3 GA/NPO derivative, TOFU context and scoped result |
| backup/05-unlearning/unlearning2-notes.html | corresponding objective/TOFU sections | Expand background, not new methods or proof units |
| exam/hw4.tex and hw4.pdf | Q4(a–c), TeX232–290/PDFp3 | P2 repaired differentiable-path and local-gradient premises |
| exam/hw4.tex and hw4.pdf | Q5(b–c), TeX296–343/PDFpp3–4 | P4 two noisy references, supplied valid residual and qualified scaling |
| 02-private-learning/w04-approximate-dp.html | S25 and proofS27–S38 | Self-contained Gaussian sufficient-bound recall, not a second full tail-proof unit |
| 04-llm-privacy W9/W11 | likelihood/NLL; matched evaluation | Short local recalls before objectives/benchmark; no bare week/deck pointers on main |

Mandatory distinctions, checked across main/message/explanation/details:
1. Full Hessian `HF` for path influence; retained Hessian `HR` for the selected Newton residual theorem. Neither may silently replace the other.
2. Fixed original denominator n throughout F and R. No silent regularization rescaling. Local deleted-example gradient bounds avoid the incompatible global assumptions in the archive.
3. A differentiable minimizer path is supplied for influence; first-order extrapolation to t=1 is not a certified error bound.
4. Newton residual against retraining is not the same as Q4(c)'s deletion-choice sensitivity. Q5's supplied approximation bound is not derived from Q4 nor assigned E05's different constant.
5. Two Gaussian release laws with common public σ, a specified noisy retraining reference and a one-release boundary. No point-mass or interactive-history certificate.
6. Guo's published objective perturbation differs from this labelled classroom output-noise example. No paper theorem/constant misattribution.
7. NPO weights a per-example log-probability gradient. Bounded weight does not imply a uniform parameter-gradient bound or a guarantee about the sum's norm. No universal GA-divergence claim.
8. NPO's fixed full-data reference and TOFU's retain-only retraining reference are different models. Define both before equations/results.
9. TOFU Forget Quality is a reported test p-value, not deletion probability/equivalence. Synthetic fine-tuning results are not a certificate for arbitrary pretraining data.
10. E15 corrects the E11 metric equation locator; E16 requires fresh pinned-version NPO crops and the inherited δ≤1/2 Gaussian range; use Eq1 in the pinned TOFU preprint and Eq16 in the NPO appendix. No source repair touches the archive.

## 3. Common slide and companion contract

**Must:** each row's main content, exhibit, qualifications, evidence and time. The row title is the proposed point; finding titles state their conclusion, other content gets an explicit point if the title alone is insufficient. A content row always has a visual/equation/proof/diagram, not just prose. One idea per page, native type/rhythm, at most five body elements including every table row/header; no shrink/compression to obey a target page count. Necessary qualifiers stay visible; split rather than hide them in notes. Four plain-black prose lines trigger a clarity review. Outline→steps→recap for a proof of four or more steps, not duplicate global summaries. One global recap per deck; final checks are distinct applications, not another summary.

**Notes, all rows:** matching ID/title/order; message first with needed assumptions, then enough explanation to teach, then precise source/derivation/adaptation details. Include row time, elapsed time and section totals. Full accepted proofs stay on main, with expanded justification in the note. Quotes of historical wording in notes are clearly separated from corrected on-slide premises. New notes do not reuse the archive's outdated layout/count conventions.

**Exhibit/layout column:** names the communication device, not implementation. Slides decides markup/layout details, can split or move secondary explanation to notes without changing required main qualifiers or proof steps. The notes/acceptance column adds row-specific checks to the common contract. Structural rows use title/contents/divider/closer components and carry no unrelated illustration.

**Evidence:** E01–E20 in evidence.md. All results, numbers and charts must match those sources and the checked expressions. Do not add unsourced statistics, infer exact plot coordinates from raster pixels, assign a confidence level to undefined bands, or invent empirical replication. Figures from papers are crop-only; source method/setup/metric first, then large single-panel result/key. Preferred citations are venue/year; TOFU's pinned preprint may be cited as “Maini et al., TOFU, preprint 2024” with the exact version URL in notes. Do not add an unverified venue or on-slide arXiv ID.

## 4. Slide-level specifications

All rows are **must** for point/content/qualifications/proof/time; exhibit form/title phrasing are **prefer**, final arrangement **slides decides**. IDs are scoped by deck. An acceptance check verifies both the required main claim and its note, not merely the presence of keywords.

### P1 — w12-convex-unlearning.html

#### Deletion target — 20min

| ID | Min | Proposed title / point | Required main content and exhibit | Notes, evidence and acceptance |
|---|---:|---|---|---|
| S01 | .5 | Unlearning as Comparison with Retraining | Title: identify the one-record deletion question and120-minute scope. | E01–E03; no claim that deleting a row edits already trained weights. |
| S02 | .5 | From Target to Evidence | Contents: target, influence/Newton, residual proof, Gaussian comparison, synthesis. | E13; names/order agree with dividers. |
| S03 | .5 | 01 · Deletion Target | Divider with data→trained model→deletion-request chain. | E03; name the released object. |
| S04 | 3 | Deleting a Row Does Not Retrain a Model | Two-route diagram: remove z before training versus update a model trained with z. | E03; notes identify D,z,learner,post-deletion output and allowed state. |
| S05 | 3 | Exact Means Equal Output Laws | Commuting diagram and P=Q in distribution; random seeds need not match. | E03; distinguish law equality from identical realized weights. |
| S06 | 2 | Approximate Deletion Needs Both Directions | Two event-inequality cards for fixed D,z and every measurable S, ε,δ≥0. | E03; both inequalities and quantifiers visible; not a pointwise density-ratio bound everywhere. |
| S07 | 3 | Close Weights Need Not Mean Close Laws | Number line with two distinct deterministic point masses and a separating singleton event. | E03/E07/E19; small distance alone is insufficient. Notes scope added noise to this Gaussian construction, not every possible certificate. |
| S08 | 2.5 | A Certificate Still Needs Utility | Two-axis target diagram: specified retraining comparison and retained-task quality. | E03; constant-learner example in note, not a general impossibility assertion. |
| S09 | 3 | Name the Retraining Procedure | Diagram naming optimizer and randomness of the reference law. | E03/E07/E19; distinguish noisy retraining from a deterministic point mass. The failure claim concerns nondegenerate Gaussian output, not every randomized update. |
| S10 | 2 | One Release Is the Boundary | Release-boundary diagram separating internal original optimizer, post-deletion output and past outputs. | E07; guarantee does not cover cached state or a whole adaptive history. |

#### Influence and Newton — 30min

| ID | Min | Proposed title / point | Required main content and exhibit | Notes, evidence and acceptance |
|---|---:|---|---|---|
| S11 | .5 | 02 · Influence and Newton | Divider: path derivative and retained-objective Newton are two related updates. | E04–E06; no equality asserted between them. |
| S12 | 3 | Keep the Original Denominator | Equation pair F=n⁻¹Σℓ and Rz=F−ℓz/n, with θo and θr minimizers. | E05; unregularized minimizer unchanged by positive rescaling; n≥2. |
| S13 | 3 | Two Hessians Answer Different Questions | Two labelled curvature cards HF=∇²F(θo), HR=∇²Rz(θo). | E04/E05; explain Hessian as local curvature; no hidden inverse equivalence. |
| S14 | 3 | Down-Weight One Record | Path diagram Ft=F−tℓz/n, θ(0)=θo, θ(1)=θr. | E04; valid differentiable minimizer path supplied, not inferred from F alone. |
| S15 | 2 | State What Makes the Path Valid | Assumption-to-use diagram: smooth path of attained minimizers and nonsingular path Hessian. | E04; note sufficient uniform-convexity conditions; no new IFT proof unit. |
| S16 | 2 | Stationarity Holds Along the Path | Single stationarity equation ∇F(θ(t))−t∇ℓz(θ(t))/n=0. | E04; identify explicit t and implicit θ(t) dependencies. |
| S17 | 3 | Differentiate Both Dependencies | Stepwise chain-rule exhibit with the Hessian bracket, θ′ and explicit −∇ℓ/n term. | E04; product term −t∇²ℓθ′/n is not dropped before t=0. |
| S18 | 2 | Evaluate at the Original Fit | Equation solving HF θ′(0)=g_z/n, then θ′(0)=HF⁻¹g_z/n. | E04; sign and n exact; expanded algebra in note. |
| S19 | 2 | Influence Extrapolates a Tangent | Tangent-to-path sketch and θI=θo+HF⁻¹g_z/n ≈θr. | E04; no equality or endpoint error rate from differentiability alone. |
| S20 | 2 | The Retained Gradient Is Known | Cancellation diagram ∇Rz(θo)=−g_z/n. | E05; original optimizer stationarity explains the minus sign. |
| S21 | 2 | Newton Uses Retained Curvature | Equation θN=θo−HR⁻¹∇Rz(θo)=θo+HR⁻¹g_z/n. | E05; practical solve HR d=g_z/n in note; no explicit-inverse implementation mandate. |
| S22 | 3 | A Quadratic Makes the Difference Visible | Scalar example a=(0,1,5),delete5: θo=2, HF=1, HR=2/3,g_z=−3. | E06; curve/number-line exhibit rather than five-row table plus extras. |
| S23 | 2.5 | Newton Reaches the Retained Mean Here | Number line θI=1, θN=θr=.5; label influence error .5 and Newton error0. | E06; quadratic special case, not a universal one-step exactness claim. |

#### Residual proof — 40min

| ID | Min | Proposed title / point | Required main content and exhibit | Notes, evidence and acceptance |
|---|---:|---|---|---|
| S24 | .5 | 03 · Residual Proof | Divider: bound distance first, then curvature error. | E05; theorem concerns θN, not θI. |
| S25 | 3 | State the Retained-Objective Assumptions | Assumption exhibit: attained minimizer, smooth strongly convex Rz; local deleted-example gradient bound and segment Hessian-Lipschitz condition. | E05/E19; strong convexity is not described as merely local; no global bounded-gradient or hidden regularizer premise. |
| S26 | 3 | One Newton Step Has a Quadratic Error Bound | Theorem card ‖θN−θr‖≤MG²/(2λ³n²), under preceding explicit assumptions. | E05; label classroom derivation related to Guo, not his exact statement. |
| S27 | 2 | Proof Route: Distance Then Curvature | Target equation and three-step flow: G/n gradient→G/(λn) displacement→quadratic remainder. | E05; this previews the proof rather than replacing it. |
| S28 | 3 | Strong Convexity Controls Displacement | Proof: strong-monotonicity inner product ≥λ‖e‖², bounded by gradient norm×‖e‖. | E05; handle e=0 separately before dividing. |
| S29 | 3 | Removing One Term Gives the First Bound | Proof: ‖∇Rz(θo)‖=‖g_z‖/n≤G/n; conclude ‖e‖≤G/(λn). | E05; e=θo−θr and minimizer gradient0 remain clear. |
| S30 | 1 | The Starting Error Is First Order | Number line labelled ‖e‖≤G/(λn), not equality. | E05; recast the lemma geometrically, do not repeat a bulleted proof. |
| S31 | 2 | Parameterize the Connecting Segment | Segment θr+t e,0≤t≤1, endpoints labelled. | E05; segment concerns θo and θr, not an assumption about θN. |
| S32 | 3 | Integrate the Hessian Along the Segment | Proof: ∇Rz(θo)=∫₀¹∇²Rz(θr+t e)e dt. | E05; fundamental theorem of calculus and ∇Rz(θr)=0 explained in note. |
| S33 | 3 | Subtract the Newton Correction | Proof: θN−θr=e−HR⁻¹∇Rz(θo). | E05; HR evaluated atθo; equation-and-arrow exhibit. |
| S34 | 3 | The Remaining Error Is Curvature Mismatch | Proof integral HR⁻¹∫₀¹[HR−∇²Rz(θr+t e)]e dt. | E05; obtain e by integrating HR e; no scalar multivariate mean-value substitution. |
| S35 | 3 | Hessian Smoothness Bounds Each Integrand | Segment-distance graphic and ‖HR−H(θr+t e)‖≤M(1−t)‖e‖. | E05; correct endpoint factor1−t, operator norm. |
| S36 | 2 | Integrating Produces One Half | Proof ‖HR⁻¹‖≤1/λ and ∫₀¹(1−t)dt=1/2 yield M‖e‖²/(2λ). | E05; squared error and λ factor correct. |
| S37 | 3 | Combine the Two Bounds | Local proof recap chain M‖e‖²/(2λ)≤MG²/(2λ³n²). | E05; all earlier steps visible through compact labelled relations. |
| S38 | 1.5 | The Rate Holds with Fixed Constants | Annotated bound marks roles of G,M,λ,n; n⁻² only with constants controlled. | E05; bound not measured error or full runtime statement. |
| S39 | 2 | Zero Curvature Variation Explains Exactness | Quadratic example: M=0, fixed Hessian, Newton equals retraining. | E06; influence did not become exact merely because M=0 for R. |
| S40 | 2 | Residual and Sensitivity Are Different Distances | Two labelled distance diagrams: θN(z)↔θr(z), versus θI(z)↔θI(z′) for fixed D. | E04/E05; do not substitute the2G/(λF n) bound into the residual theorem. |

#### Gaussian comparison — 20min

| ID | Min | Proposed title / point | Required main content and exhibit | Notes, evidence and acceptance |
|---|---:|---|---|---|
| S41 | .5 | 04 · Gaussian Comparison | Divider: turn a valid residual bound into a release-law comparison. | E07; retain the specified target procedure. |
| S42 | 2 | Noise Both Compared Outputs | Equal-covariance Gaussian schematic for Uσ=θN+N and Aσ=θr+N′. | E07; common externally chosen σ; draws denote marginal laws, not identical weights. |
| S43 | 2 | Noisy Versus Noiseless Fails | Point mass versus continuous density; event{θr} has probabilities1 and0. | E07; for σ>0,δ<1 the reverse inequality fails. |
| S44 | 2 | Recall the Gaussian Sufficient Bound | Recall card σ≥ρ sqrt(2ln(1.25/δ))/ε,0<ε<1,0<δ≤1/2,mean gap≤ρ. | E07; sufficient not optimal, same covariance, no global likelihood-ratio assertion. |
| S45 | 2 | Substitute the Newton Residual | Abstractρ bound→ρN=MG²/(2λ³n²)→sufficientσ; one substitution exhibit. | E05/E07; this is θN's bound, not historical Q5's distinct supplied constant. |
| S46 | 2 | Both Release-Law Inequalities Follow | Two directions for every event with P=N(θN,σ²I),Q=N(θr,σ²I). | E03/E07; explain symmetric mean-gap condition; main proof at existing recall depth. |
| S47 | 3 | Uniform Inputs and the Release Boundary Matter | Bound-to-scope diagram: uniform publicρ/σ across allowed pairs; only this post-deletion output. | E07; same external noise parameter for both algorithms; previous outputs/internal cache not covered. |
| S48 | 2 | An Illustrative Pair Meets the Bound | Gaussian plot means0,.05,σ=.5; ε=.5,δ=10⁻⁵ gives sufficientσ≈.48448. | E07; exact expression before rounded value; no empirical/model-performance claim. |
| S49 | 2 | Guo Perturbs the Objective, Not This Output | Two-route diagram: published training-time linear objective perturbation versus classroom output noise. | E07; notes Eq5/Theorems2–3; no claim that the two constructions are identical. |
| S50 | 2.5 | Small Noise Is Not a Universal Deletion Promise | Claim boundary card: local convex error/class assumptions, specified noisy reference, no LLM or history certificate. | E02/E07; required restrictions stay on main. |

#### Synthesis — 10min

| ID | Min | Proposed title / point | Required main content and exhibit | Notes, evidence and acceptance |
|---|---:|---|---|---|
| S51 | .5 | 05 · Synthesis | Divider: identify the comparison before reading the bound. | E03–E07. |
| S52 | 3 | One Chain from Target to Evidence | Single global diagram: retraining target→retained Newton→residual→two noisy laws. | E03–E07; only global recap; influence branch marked approximation. |
| S53 | 3 | Check: Can We Swap the Hessians? | Toy question with explicit answer No: full-data influence gives1, retained Newton gives.5 here. | E06; question/answer and short reason on main; not a second recap. |
| S54 | 3 | Check: Can We Leave Retraining Noiseless? | Question and explicit No for positive Gaussian variance/δ<1; singleton event explains. | E07; equality/zero-noise exception in note; do not overstate impossibility. |
| S55 | .5 | Questions | Closer: target, correction, certificate boundary. | E13; no added content/time. |


### P2 — w12-problems.html

#### Setup — 5min

| ID | Min | Proposed title / point | Required main content and exhibit | Notes, evidence and acceptance |
|---|---:|---|---|---|
| S01 | .5 | Influence Deletion: Derive and Check | Title;60-minute historical problem session. | E04; no new historical source. |
| S02 | .5 | Three Tasks, Three Checks | Contents: differentiate path, interpret approximation, bound deletion-choice sensitivity. | E04; contents/dividers match. |
| S03 | 1 | HW4Q4 with Explicit Premises | Provenance/adaptation card: supply the minimizer path, weaken global gradient bounds to local ones, rename the influence approximation. | E04/E17/E19; do not claim the original strong-convexity/Lipschitz premises supplied none of these bounds. Original source stays untouched. |
| S04 | 3 | Recall the Fixed Dataset and Hessian | Symbol diagram D,n,z,θo,HF,g_z; HF positive definite, θ(t) valid path. | E04; λF bound applies to HF; all needed symbols before prompts. |

#### Differentiate the path — 18min

| ID | Min | Proposed title / point | Required main content and exhibit | Notes, evidence and acceptance |
|---|---:|---|---|---|
| S05 | .5 | 01 · Differentiate the Path | Divider; historical(a). | E04. |
| S06 | 1.5 | Task(a): Find the Path Derivative | Prompt Ft and stationarity, target θ′(0); exhibit shows dependencies. | E04; valid-path premise supplied on main. |
| S07 | 6 | Attempt(a): Track Both Dependencies | Student attempt page: derivative of explicit t and implicit θ(t); no displayed solution. | E04; note has timed hints/full solution, not silently zero attempt time. |
| S08 | 2 | Begin with Stationarity | Solution ∇F(θ(t))−t∇ℓ_z(θ(t))/n=0. | E04; one proof step. |
| S09 | 3 | Apply the Product and Chain Rules | Solution Hessian bracket timesθ′ minus∇ℓ/n equals0. | E04; do not lose the t∇²ℓ term. |
| S10 | 2 | Evaluate Before Inverting | At0 obtain HFθ′(0)=g_z/n then solve. | E04; sign, denominator and inverse-bound assumptions explicit. |
| S11 | 2 | The Sign Comes from Removing Weight | Directional sketch explains the plus inverse-Hessian gradient for removal. | E04/E06; compare up-weighting only in note, no new source theorem. |
| S12 | 1 | Why Was a Path Assumption Added? | Assumption/usage pair: F convex at0 does not establish all Ft minima. | E04; repaired premise stated as supplied, not proved from original alone. |

#### Interpret the approximation — 12min

| ID | Min | Proposed title / point | Required main content and exhibit | Notes, evidence and acceptance |
|---|---:|---|---|---|
| S13 | .5 | 02 · Interpret the Approximation | Divider; historical(b). | E04. |
| S14 | 1.5 | Task(b): Extrapolate to Full Removal | Prompt θ(1)−θ(0)≈θ′(0); ask what is approximate. | E04; label first-order influence, not exact retained Newton. |
| S15 | 4 | Attempt(b): State Formula and Limitation | Student attempt with tangent/path sketch, no answer formula. | E04; notes full solution and time. |
| S16 | 2 | The Full Hessian Gives a Tangent Estimate | Formula for the influence endpoint and its difference from the path endpoint. | E04/E19; call it a tangent-extrapolation remainder; differentiability alone supplies no second-order remainder or endpoint rate. |
| S17 | 3 | A Scalar Check Finds the Approximation Error | Given a=(0,1,5), delete5, calculate θI=1 versus θr=.5. | E06; labelled added arithmetic illustration, not quoted HW data. |
| S18 | 1 | Do Not Import the Other Hessian’s Bound | Contrast full-Hessian influence with retained-Hessian Newton; keep Newton definition and its required assumptions in a readable main-body recall, splitting if needed. | E04/E05/E19; no influence rate follows from the Newton theorem. Notes say additional Hessian-mismatch term, not an asserted first-order rate. |

#### Bound deletion-choice sensitivity — 20min

| ID | Min | Proposed title / point | Required main content and exhibit | Notes, evidence and acceptance |
|---|---:|---|---|---|
| S19 | .5 | 03 · Bound Deletion-Choice Sensitivity | Divider; historical(c). | E04. |
| S20 | 1.5 | Task(c): Compare Two Deletion Choices | Prompt fixed D/HF, ‖HF⁻¹‖≤1/λF,‖g_z‖,‖g_z′‖≤G; target2G/(λF n). | E04; sufficient local bound replaces global Lipschitz premise. |
| S21 | 6 | Attempt(c): Subtract Before Bounding | Student attempt: name fixed quantities and cancellable terms. | E04; no full proof printed; hints in note. |
| S22 | 3 | The Original Optimizer Cancels | Solution θI(z)−θI(z′)=HF⁻¹(g_z−g_z′)/n. | E04; same D/HF across both terms, not neighbouring full datasets. |
| S23 | 3 | Use the Operator-Norm Bound | Solution norm≤‖g_z−g_z′‖/(λF n). | E04; matrix/vector norms clearly distinguished. |
| S24 | 3 | Bound the Two Gradients | Solution triangle inequality gives2G/(λF n). | E04; final assertion with quantified candidate choices. |
| S25 | 3 | What This Bound Does Not Compare | Distance diagram: two influence outputs versus approximation/retraining gap. | E04/E08; cannot call it the certificate's residual or automatically model DP. |

#### Synthesis — 5min

| ID | Min | Proposed title / point | Required main content and exhibit | Notes, evidence and acceptance |
|---|---:|---|---|---|
| S26 | .5 | 04 · Synthesis | Divider; diagnose the object each calculation controls. | E04. |
| S27 | 2 | Check: Which Quantity Stays Fixed? | Question with answer: D,θo,HF are fixed when varying deletion choice. | E04; concrete counter-interpretation ruled out on main. |
| S28 | 2 | One Calculation, Three Distinct Conclusions | Global chain: derivative→endpoint approximation→fixed-D sensitivity, each with its qualifier. | E04; no second recap table. |
| S29 | .5 | Questions | Closer. | E13. |


### P3 — w13-llm-unlearning.html

#### Forgetting and retention — 20min

| ID | Min | Proposed title / point | Required main content and exhibit | Notes, evidence and acceptance |
|---|---:|---|---|---|
| S01 | .5 | LLM Unlearning: Forgetting and Retention | Title;120-minute application-focused lecture with selected derivation. | E09/E11; no deletion guarantee in title. |
| S02 | .5 | Objectives, Evidence, Limits | Contents matching all five sections. | E13. |
| S03 | .5 | 01 · Forgetting and Retention | Divider; identify the training intervention and test. | E09/E11. |
| S04 | 3 | A Forget Request Must Name Records | Synthetic QA example and record-to-forget-set map; record deletion differs from deleting an abstract concept. | E09/E11; explicitly fictitious, no real personal facts or operational targeting. |
| S05 | 2.5 | Retained Behaviour Is a Second Goal | Forget/retain two-goal diagram; avoiding an answer and keeping useful behaviour are distinct. | E09/E11/E19; low likelihood on all answers may reduce a training objective but does not trivially pass the forget-reference test. |
| S06 | 3 | There Are Two Different Reference Models | Fixed full-data reference in Negative Preference Optimization (NPO), versus retain-only retraining reference in evaluation. | E09/E11; expand the method name where first used; distinct model roles visible. |
| S07 | 3 | The Convex Certificate Does Not Transfer Automatically | Recall this classroom retained-objective argument and common-noise release comparison; assumptions not established here for GA/NPO on LLMs. | E02/E05/E07/E19; no regularizer inserted, no claim these assumptions are necessary for all certificates, no attribution of output noise to Guo’s algorithm. |
| S08 | 3 | Recall Sequence Log Likelihood | Prompt/response token chain and log pθ(y∣x)=sum log conditional probabilities. | E09 and acceptedW9; teacher-forced response scoring, reference fixed; no transformer unit. |
| S09 | 2.5 | A Score Is Not the Whole Output Law | Metric pipeline: model→specified questions→scores; certificate quantifies all events. | E03/E11; concrete finite-test scope, not new formal converse theorem. |
| S10 | 1.5 | Controlled Fine-Tuning Is Our Case | Base → synthetic fine-tuning → forget intervention → forget/retain evaluation. | E11/E18; do not label all TOFU questions held-out. Paraphrasing is not an independent held-out training split. |

#### GA and NPO — 40min

| ID | Min | Proposed title / point | Required main content and exhibit | Notes, evidence and acceptance |
|---|---:|---|---|---|
| S11 | .5 | 02 · GA and NPO | Divider: same forget examples, different scalar weighting. | E09. |
| S12 | 3 | GA Ascends Prediction Loss | NLL versus minimized LGA=E_F log pθ sign diagram. | E09; optimization direction explicit; no implicit minus-sign switch. |
| S13 | 3 | Descending Log Probability Lowers the Target Score | Single-step sign illustration using the defined minimized objective. | E09/E10; do not claim guaranteed retraining or that every token probability always falls under a joint update. |
| S14 | 2 | A Retain Term Rewards Retained Answers | Ltotal=Lforget+αLRT, LRT=−E_R log pθ,α≥0; two-term diagram. | E09; optional combination explained, not silently inserted into standalone plotted curves. |
| S15 | 2 | Fix the Reference Before Differentiating | Card: pref>0 fixed inθ,pθ>0,β>0,finite forget average. | E09; reference derivative is zero; no probability-zero logs. |
| S16 | 2 | NPO Reduces Pressure Below the Reference | Intuition diagram: ratio falls→multiplier falls; method before equation. | E09; reduction is per-example, not certificate/global gradient-norm ordering. |
| S17 | 3 | Use a Log-Probability Ratio | Define r=log(pθ/pref),u=βr with labelled numerator/denominator. | E09; r=0 at reference, no classification likelihood-ratio optimality claim. |
| S18 | 3 | The NPO Loss Is a Softplus | LNPO=(2/β)E_F log(1+exp u), equivalent to ratio form. | E09; normalization2/β preserved; brief negative-example motivation in note, no DPO derivation. |
| S19 | 2 | Differentiate the Softplus | Proof derivative=e^u/(1+e^u)=sigmoid(u). | E09; scalar derivative, positive and below1. |
| S20 | 3 | The Chain Rule Cancels Beta | Proof ∇u=β∇log pθ and pref fixed; multiply2/β×sigmoid×β. | E09; no missing factor2 or derivative of reference. |
| S21 | 3 | NPO Is a Weighted Log-Probability Gradient | Conclusion ∇LNPO=E_F[w∇log pθ],w=2sigmoid(βr). | E09; exact equality; sum cancellation prevents a universal norm comparison toGA. |
| S22 | 2.5 | Three Ratios Give Three Weights | Illustrativeβ1,pref.4,p=.1/.4/.8: weights2/5,1,4/3, small bar diagram. | E10; model probabilities and multiplier distinct; label classroom values. |
| S23 | 2 | The Multiplier Falls Below the Reference | Plot w(r),β1,on r∈[−ln4,ln2], mark the three checked points; state the general weight range(0,2). | E10; x log ratio, y gradient multiplier; not probability of forgetting. |
| S24 | 2 | Beta Changes the Weight Curve | Equation limit w→1 asβ→0 at fixedr; simple reference-point/range interpretation. | E09; raw loss does not converge without subtracting its divergent constant; detail note. |
| S25 | 3 | Bound the Multiplier, Not Everything Else | Factor diagram w×∇log pθ; bounded first factor does not bound second. | E09/E10; no universal GA-divergence or NPO-gradient-boundedness claim. |
| S26 | 3 | A Pointwise Inequality Is Not a Uniform Constant | Norm inequality ‖∇L‖≤2E‖∇log pθ‖ and its remaining θ-dependence. | E09/E19; weight bound alone gives no uniform gradient bound. A uniform per-example log-gradient bound is sufficient, not logically necessary for a bounded weighted sum. |
| S27 | 1 | Compare Like Objective Variants | Labels GA/NPO versus GA+RT/NPO+RT; select standalone pair for the upcoming Figure2 panels. | E09/E12; method/result correspondence exact. |

#### One TOFU benchmark — 30min

| ID | Min | Proposed title / point | Required main content and exhibit | Notes, evidence and acceptance |
|---|---:|---|---|---|
| S28 | .5 | 03 · One TOFU Benchmark | Divider; synthetic fine-tuning deletion with a retrained reference. | E11. |
| S29 | 3 | TOFU Defines Which Facts Were Added | Introduce TOFU as Task of Fictitious Unlearning; synthetic forget/retain corpus diagram, 200 authors×20 QA and Forget05=10 authors/200 QA. | E11/E12/E18; only forget/retain author corpus is synthetic; utility also tests real authors/world facts. No real personal example needed. |
| S30 | 2 | Fine-Tune, Then Request Forgetting | Large TOFU Figure1 methodology crop with external stage labels. | E11; cite Figure1/preprint2024, crop provenance; not an empirical success chart. |
| S31 | 3 | Retrain from the Same Pretrained Base | Two training paths: base+all synthetic records, base+retain only; deletion starts from full-data fit. | E11/E12; “from scratch” here does not mean redoing foundation pretraining. |
| S32 | 3 | Model Utility Combines Retained Skills | Show each of retain/real-author/world-fact sets evaluated by all three metric families. Define ROUGE-L recall briefly in body as longest-common-subsequence overlap with a reference answer. | E11/E15/E18; 3×3=9 aggregates, harmonic mean. No one-to-one set/metric pairing. Split if required; full transformations remain in notes. |
| S33 | 3 | Truth Ratio Uses Alternative Answers | Diagram correct paraphrase and five perturbed answers→normalized likelihood ratio, wrong/correct orientation. | E11/E15; main conceptual inputs; full Eq1/Eq16 in notes, avoid reciprocal. |
| S34 | 3 | Forget Quality Compares Score Samples | Two model→same forget questions→truth-ratio samples→KS-test p-value diagram. | E11; define Kolmogorov–Smirnov name/context, no null-calibration theorem. |
| S35 | 2 | A Large P-Value Is Not Deletion Probability | Paired claim/limit exhibit: test did not find difference versus all-output equivalence. | E11; do not treat .05 threshold as proof or calibrated forgetting scale. |
| S36 | 2 | Pin This Figure's Experiment | Setup card: Llama-2-7B-chat,Forget05,10unlearning epochs, standalone GA/NPO. | E12; note5-epoch fit/reference training and optimizer; no inferred β/band level. |
| S37 | 2.5 | NPO Loses Utility More Slowly Here | Large Figure2 Model Utility panel; x epochs, y reported utility (higher is better), gray GA/red NPO. | E12/E16; fresh pinned-v2 crop, source-specific qualitative finding; shading coverage not defined in caption, no universal stability or pixel endpoints. |
| S38 | 2.5 | NPO’s Reported P-Value Rises Here | Separate Figure2 Forget Quality panel, same legend/epochs and explicit p-value reminder. | E11/E12/E16; fresh pinned-v2 crop; not probability forgotten; shading coverage not defined in caption. |
| S39 | 2 | Read Forgetting and Retention Together | Two measured-goal schematic: reference-score comparison and retained utility, not deletion probability or a certified-success quadrant. | E11/E12/E19; low forget-answer likelihood alone establishes neither goal. No unqualified “lower forget loss” with an ambiguous sign. |
| S40 | 1.5 | This Result Has a Narrow Scope | Scope map: synthetic fine-tuning, specified models/questions, finite reported metrics. | E11/E12; not arbitrary pretraining deletion or a certified algorithm. |

#### Limits and evaluation — 20min

| ID | Min | Proposed title / point | Required main content and exhibit | Notes, evidence and acceptance |
|---|---:|---|---|---|
| S41 | .5 | 04 · Limits and Evaluation | Divider: state exactly what the evidence supports. | E11/E12. |
| S42 | 3 | Suppression and Deletion Are Different Claims | Compare output filter with candidate unlearning model update; both can refuse a tested prompt. | E03/E11/E19; neither the route nor a refusal establishes agreement with retraining. Label model update an attempt, not deletion achieved. High-level synthetic illustration only. |
| S43 | 3 | A Finite Question Set Leaves Gaps | Coverage diagram separating observed question family from untested settings. | E11; changed wording alone is an evaluation dimension, not operational attack instructions. |
| S44 | 3 | Retention Needs Its Own Evidence | Two evaluation lanes for forget-set comparison and retain/general-task quality. | E09/E11; no claim that making all answers unlikely is success. |
| S45 | 3 | Output Scores Do Not Certify Every Event | Quantifier ladder: a release-law guarantee constrains fixed score laws and their reports; finite scores do not establish the release-law guarantee. | E03/E11/E19; retain builder’s corrected direction. Concept-level limit, no new theorem unit. |
| S46 | 3 | Keep Selection Separate from Reporting | Instructor-proposed protocol: specify data/score/reference, tune on development, report held-out matched results. | E11/E18 and accepted W11; distinguish this recommendation from TOFU’s reported protocol, name version/budget, no change-to-AUC claim. |
| S47 | 2.5 | A Defensible Report Names Its Boundary | Four-field audit exhibit: deletion unit; training/reference routes; measured outcomes; untested scope. | E11/E12; at most4rows plus takeaway, no header making6elements. |
| S48 | 2 | Unlearning Does Not Cover Every Disclosure Route | Training-record intervention versus prompt/files-access diagram, synthetic examples only. | E03/E11; no claim of safe agent deployment or new frontier case. |

#### Synthesis — 10min

| ID | Min | Proposed title / point | Required main content and exhibit | Notes, evidence and acceptance |
|---|---:|---|---|---|
| S49 | .5 | 05 · Synthesis | Divider. | E13. |
| S50 | 3 | One Claim Requires Three Pieces | One global chain: declared target→GA/NPO intervention→forget/retain evidence with limits. | E09–E12; no duplicate all-method recap. |
| S51 | 3 | Check: Which Reference Belongs in the Loss? | Question/answer: original fixed full-data model, not retain-only evaluation reference. | E09/E11; answer explicit on main, rationale in note. |
| S52 | 3 | Check: Does a Small Weight Prove Deletion? | Question/answer No: one example’s gradient multiplier is not a certificate or a benchmark result. | E09/E11/E19; notes preserve law→fixed-score implication and reject its converse; no claim the objects have no mathematical relation. |
| S53 | .5 | Questions | Closer. | E13. |


### P4 — w13-problems.html

#### Setup — 8min

| ID | Min | Proposed title / point | Required main content and exhibit | Notes, evidence and acceptance |
|---|---:|---|---|---|
| S01 | .5 | Gaussian Unlearning Comparisons | Title;60-minute historical session. | E08; cumulative theory practice, no extra NPO assignment. |
| S02 | .5 | Two Laws, Then Two Rates | Contents: noisy release comparison, scaling, synthesis. | E08. |
| S03 | 1 | HW4Q5(b–c), with a Repaired Reference | Provenance/adaptation card; supplied residual and two noisy laws. | E08/E17/E19; historical deterministic term is an influence form, not the retained-Hessian Newton step; only valid supplied residual is used here. |
| S04 | 3 | Specify Both Procedures | Diagram u(D,z)+N versus A0(D\{z})+N′ with the same externally fixedσ. | E07/E08; original optimizer/internal state not exposed by this claim. |
| S05 | 3 | Take the Valid Residual Bound as Given | Premise ‖u−A0‖≤ρ≤K/n²,uniform declared class; K=C2G²/λ² supplied. | E08; not derived from Q4 and not E05's retained-Newton constant. |

#### Compare two noisy releases — 26min

| ID | Min | Proposed title / point | Required main content and exhibit | Notes, evidence and acceptance |
|---|---:|---|---|---|
| S06 | .5 | 01 · Compare Two Noisy Releases | Divider; historical(b). | E08. |
| S07 | 1.5 | Task(b): Choose a Sufficient Noise Scale | Prompt both Gaussian laws, 0<ε<1,0<δ≤1/2,uniformρ; ask forσ. | E07/E08; corrected reference visible on the task itself. |
| S08 | 7 | Attempt(b): Identify the Compared Means | Student attempt: name means/covariance/distance before invoking recall. | E08; note hints/full solution, no premature answer. |
| S09 | 3 | Recall the Equal-Covariance Gaussian Bound | Mean-gap≤ρ→σ≥ρ sqrt(2ln(1.25/δ))/ε, both event directions. | E07; sufficient not optimal; no new full tail-proof unit. |
| S10 | 2 | The Relevant Gap Is the Residual | Distance diagram u↔A0, not deletionz↔z′. | E08; suppliedρ genuinely controls the compared means. |
| S11 | 2 | Substitute the Supplied Uniform Bound | Abstract formula→K/n² substitution, and K=C2G²/λ² in separate reading. | E08; inequality direction yields sufficient scale, not exact minimum. |
| S12 | 3 | Conclude Both Event Inequalities | For each allowed(D,z), every measurableS, show bothP≤expεQ+δ andreverse. | E07/E08; publicσ shared, dataset class stated. |
| S13 | 2 | Why the Noiseless Reference Was Repaired | Singleton at A0 has mass1 versus0 under positive Gaussian noise. | E07; direct demonstration, not a general impossibility of exact unlearning. |
| S14 | 2 | A Pairwise Proof Needs Uniform Premises | Pair-to-class diagram: same residual bound/publicσ over all allowed inputs. | E08; no data-dependent undercalibration or claim about a joint release history. |
| S15 | 2 | Zero Residual Is a Separate Sanity Check | Ifu=A0, outputs have same law with common noise; no noise needed for this comparison. | E07; do not divide byρ or inferpositiveσ necessary. |
| S16 | 1 | What Did the Certificate Compare? | Explicit answer: noisy approximation versus noisy retraining, not original training versus neighbouring training. | E08; local interpretation rather than another global summary. |

#### Read the scaling — 20min

| ID | Min | Proposed title / point | Required main content and exhibit | Notes, evidence and acceptance |
|---|---:|---|---|---|
| S17 | .5 | 02 · Read the Scaling | Divider; historical(c). | E08. |
| S18 | 1.5 | Task(c): Compare Two Supplied Bounds | Given residualK/n² and model-DP sensitivityKDP/n, sameε,δ; ask dependence onn. | E08; model-DP premise separately supplied, not inferred. |
| S19 | 6 | Attempt(c): Hold the Other Constants Fixed | Student attempt with blank proportionality/ratio diagram. | E08; notes show both scales and assumptions. |
| S20 | 3 | The Two Sufficient Scales Differ by One Power | σU=Kcδ/(n²ε),σDP=KDPcδ/(nε). | E08; fixed positive constants, sufficient bounds not optimal mechanism comparison. |
| S21 | 3 | The Ratio States the Comparison Precisely | σU/σDP=K/(KDPn); decreasing in n with fixedconstants. | E08; finite-n constants matter; not always smaller at every n. |
| S22 | 2 | Compute One Fixed-Constant Example | K=KDP=1,ε=.5,δ=10⁻⁵,n20:σU≈.024224,σDP≈.484481. | E08; exact expressions first; labelled illustrative arithmetic. |
| S23 | 2 | Doubling n Divides the Bounds by Four and Two | Log-scale theoretical curves for n10,20,40 and checked points. | E08; axes n/noise bound, not measured utility or speedup; regenerate coordinates. |
| S24 | 2 | Different Questions Explain Different Rates | Two-question diagram: approximate same retraining target versus hide neighbouring training change. | E08; no claim that certified release is automatically DP or universally cheaper. |

#### Synthesis — 6min

| ID | Min | Proposed title / point | Required main content and exhibit | Notes, evidence and acceptance |
|---|---:|---|---|---|
| S25 | .5 | 03 · Synthesis | Divider. | E08. |
| S26 | 2 | Check: Can We Use the Wrong Distance? | Question/answer No: fixed-D deletion-choice sensitivity is not a supplied residual to A0. | E04/E08; answer and why visible. |
| S27 | 3 | One Conditional Comparison Chain | Global recap: given uniform residual; choose common public Gaussian scale satisfying the sufficient bound; then conclude both event inequalities. | E08/E19; an error bound does not force the choice of noise. Scaling remains conditional on fixed constants, with repaired premises in notes. |
| S28 | .5 | Questions | Closer. | E13. |


## 5. Coverage table

| Request IDs | Baseline/approved requirement | This release | Packages |
|---|---|---|---|
| C01,C02 |14-week refactor,120+60 each |W12/W13 exact budgets and four pairs; course not complete |P1–P5 |
| C03,C07 |selected ideas/examples/main proofs at existing depth |P1 S14–S40 influence/Newton;P3 S12–S26 objectives/weights |P1/P3 |
| C04,C05 |historical problems, current or earlier material |HW4Q4(a–c),correctedQ5(b–c),full timed attempts/solutions |P2/P4 |
| C06,C10 |narrow selection, no diffusion |explicit excluded catalogue/capacity/survey branches; no diffusion |all |
| C08,C13 |application context/background |P3 S04–S10 request/data/models before objectives;S29–S36 metrics/setup before results |P3 |
| C09 |legacy01–06 archived |archive already accepted, preserved byte-for-byte |all |
| C11,C18 |approved14-week plan |same W12/W13 argument,depth/section budgets; no new approval gate |all |
| C12,C14 |more stepwise/readable slides |proof steps, two empirical panels, paired expanded notes, mandatory render/density gate |all |
| C15 |LiRA without standalone calibration |accepted earlier content preserved; no calibration unit added |P3 local evaluation recall |
| C16 |earlier watermarking/questions |accepted W10 preserved, no watermark work here |scope exclusion |
| C17 |recent W14 agents |folder6 still held; no substitute case or early build |scope exclusion |
| C19,C20 |sequential folder/commits |baseline approved integrated4de9483; onlyfolder5 built/committed |all/P5 |
| C21 |actual-limit five-hour recovery |parentplan-v3 protocol, no timer absent actual limit |coordination |
| C22 |brief Slack commit/limit updates |report all new SHAs/purposes/push state to reviewer |coordination |

## 6. Packages, ownership and shared surfaces

P1 owns only `w12-convex-unlearning.html`, its `-note.html`, `checks/check-w12-convex-unlearning.py`, and uniquely named local W12 lecture assets if needed. P2 owns only the W12 problem pair/check and uniquely named assets. P3 owns only the W13 lecture pair/check and its TOFU/NPO figure crops. NPO panels MUST be captured fresh from arXiv2404.05868v2 PDFp5, not copied from the version-mismatched archive asset (E16); the archive stays untouched. P4 owns only the W13 problem pair/check and uniquely named assets. Numerical scripts/diagrams must implement evidence E04–E12, not invent a new theorem or experiment. Do not edit reviewer records or other packages' files.

P1 establishes notation/assumptions for P2/P4; the full evidence register already fixes those shared contracts. P3 uses E09–E12 independently. Builders may work independently against the frozen contracts; integration resolves shared notation before review. Any substantive contradiction goes to the planner, not a silent assertion change.

**P5, slides integration only:** target leaf `courses/privacy/lectures/05-data-removal/OUTLINE.md`, ancestor `courses/privacy/lectures/OUTLINE.md`, `courses/privacy/OUTLINE.md`, root `OUTLINE.md`; contents/dividers/counts/note pairs/ID mapping and job reports. Register leaf stubs before drafting. Update line pointers in the same content changes. Ancestors may mark W9–W11 approved/integrated and W12–W13 built/in review, W14 planned. Keep cumulative BUILT totals separate from parent INTEGRATED totals. At target counts, built tree would1052main+1052notes2340min; use actual counts, never present this as parent integration. Four-folder parent currently887/887/1980.

**Do not touch:** accepted01–04 teaching/notes/checks/leaf outlines, archive, first-folderF09,06-agent-privacy stub, exam/overleaf/canonical notes, sharedreference/scripts, unrelated outlines or parent logs during child work. An inherited status in an accepted leaf is not permission to edit it. No broad style refactor, no extra assessment file, no PR/merge/main change. The existing root/course design rules, not copied private variants, remain authoritative.

## 7. Original build handoff (completed through work-r1; revision order below)

1. Create child branch from exact B; copy this child's job/requests/evidence/plan unchanged and push the log-only initial checkpoint. Do not copy current parent living records into the child branch. Report exact SHA/purpose/push state.
2. Build packages and four notes; commit content. Add paired stable IDs in a separate ID-only commit, then preserve them. New/split IDs follow PIPELINE.md; report every split/old-row→page mapping with divided minutes. No arbitrary slide-count cap.
3. Finish P5 scopes, check scripts, **Eight HTML lints** (four main/four notes), all counts/IDs/titles/section/elapsed sums, scoped outline pointers, numerical assertions and source/asset provenance.
4. Render/read every main page at final presentation size; check printed counts, footer/axis/legend/notation visibility, aspect ratios and raw cropped figures. Inspect representative and equation-heavy narrow notes in all four pairs; no horizontal article/display-math overflow. Lint is not a visual review.
5. Refresh this child's living records at push, copy frozen records unchanged, and return complete `work-r1.md` with exact pushed SHA, all new commit SHAs/purposes, ID-only SHA, row/page mapping, totals/timing, deviations, plan issues, source uncertainties and actual checks/render coverage. A status report is not a review pointer.
6. Only an actual Claude/Codex session limit triggers the checkpoint/+5hour recovery protocol. Do not call ordinary tool errors/long research a limit. No timer now.
7. Reviewer exact-commit review, maximum3 rounds. Approval only releases child-log-only closeout; verification and a separate pointer gate parent integration. Folder6 does not start until that integration and its own complete stage4 plan. No child/parent PR or merge here.


## 8. Revision handoff for round 2

Resolve review-r1 F01–F14; F15 is an acknowledged nonblocking process/documentation exception. Use the existing child branch. Do not recreate the initial checkpoint or rewrite existing commits. Keep prior frozen reports unchanged; work-r2 records corrections and any disagreement.

Keep all original total/section budgets and required proofs. For any split, preserve stable IDs and report old ID/page → new IDs/pages with divided time; pair notes/titles/counts/elapsed times and refresh the authorized leaf/ancestor outlines. Restore native text hierarchy; do not compress spacing or type to avoid a split.

Run all four local checks and eight HTML lints, verify row and section timing (state exactly what is asserted versus manually checked), scoped outline pointers, main/footer overflow and every note at narrow width. Render and read every changed page and its immediate neighbours, including corresponding notes. Reinspect modified figure keys/citations against the unchanged raw source crops. No full unrelated-deck re-audit. Remove the reported generation/citation artifacts and check for recurrence within these four pairs.

Copy this frozen plan and review unchanged, refresh only child living records at push, and return complete work-r2 with exact pushed SHA, commit purposes and finding-by-finding resolution. Parent stays at4de9483, folder6/F09/PR/merge stay held. No actual session limit has occurred.
