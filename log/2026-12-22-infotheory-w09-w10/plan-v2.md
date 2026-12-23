# Folder 4 work order — version 2

## Changes since version 1
Round-1 clarification at reviewed commit **921aaec11cb9cadacb8bb1cd52fb79ba7cd7e65a**. The argument, selected proofs, problem provenance, exclusions and 90/90/40/40-minute totals are unchanged. `review-r1.md` is the concrete revision list.

1. Correct the planner's overly strong MAP wording (E10, L10 S38): uniform label priors are **sufficient**, not necessary, for the ideal ratio rule's argmax to agree with MAP. Keep the distinction between decision agreement and posterior calibration. E16 supersedes the earlier necessity wording.
2. Make the existing sampling/population qualifications explicit: L10 S12 includes J independent of X and conditionally independent candidate draws; L09 S19 describes a decrease in population log-loss, not guaranteed progress from empirical training; L09 S32 uses a data-independent permutation and says the mixture is generally, not always, different from the product law. E16 also clarifies the independence caveat and free-score gradient wording.
3. Accept the executor's bounded L10 S29a/b corollary: finite encoded (U,V), positive joint mass, fixed maps and iid pairs. The general continuous-encoder result remains unproved here. Do not add a broader theorem or source survey. E17 records this decision.
4. Accept all six semantic splits and retitles reported in work-r1: L10 S24a/b, S29a/b, S36a/b; P09 S05a/b, S10a/b; P10 S06a/b. Actual baseline is 36/43/24/20 = 123 main/note pairs. Preserve these IDs; any further split takes suffixes and shares its original time.
5. The existing authorized series-outline surface includes correcting the W5–W8 status to approved, closeout 6e8a9ee. Recompute current topic section-table start/end pointers after revisions; section starts point to slide elements, not preceding comments. No earlier teaching files or leaf outlines are authorized for editing.
6. E17 resolves the two historical attribution flags through Poole's cited research exposition and bibliography, without claiming direct inspection of the 1983/2003 originals. Full paper links plus the precise crop locators already provided satisfy the full-figure provenance requirement; no additional figure slide is required.

The prior initial-draft instructions and target counts below are retained as the original specification, not an instruction to recreate the branch or reassign IDs. Continue on the existing child branch from the reviewed work. Copy this new frozen plan and review unchanged; refresh the living child/parent records at the next push.


## Summary and authorization
**A predictor or critic makes information accessible through a tractable objective, but the objective is not the information itself. Conditional prediction and joint/product discrimination motivate BA and DV; candidate classification gives InfoNCE; CLIP turns that loss into paired representation learning and zero-shot scoring.** Each lecture pairs the theory with its application rather than postponing applications to a later block.

- Job/branch: `2026-12-22-infotheory-w09-w10`; frozen baseline **6e8a9ee389fd6d7cb9077697cbb448e5ca4f3b95**. Parent local/origin/GitHub REST refs independently verified at this exact approved W5–W8 closeout. Create this child branch there, not from moving main.
- Parent `../2026-12-22-infotheory-14week-refactor/plan-v4.md` governs. Albert's C14–C22 approve stages 1–3 and sequential implementation. This is stage 4 for **folder 4 only**; W11–W14 building remains held.
- Size **large**; AAI5016 master's students, **rigorous** mode. Two lectures at **90 minutes each**, two cumulative historical-problem sessions at **40 minutes each**, with paired notes. The scheduled 120/60-minute slots retain 30/20 minutes of headroom, not additional mandatory content.
- Objectives: derive and interpret BA/DV with exact gaps; distinguish population bounds from empirical objectives; prove InfoNCE under its stated sampling law; identify the optimal ratio critic and finite-candidate ceiling; derive CLIP's row/column objective and explain zero-shot scoring without a Bayes-optimality promise; apply earlier RD/MI/AEP tools to actual exam problems.
- Narrow/deep exclusions: no NWJ, general f-divergence duality, MINE implementation or optimizer, variance/estimator-complexity theorem, Mercer/universal-critic proof, contrastive-model catalogue, hard-negative correction, contrastive benchmark survey, new K-monotonicity/asymptotic theorem, IB/VAE/diffusion content here. Main proofs remain on the main decks.
- Survey cutoff: existing archived course content and already-selected Poole 2019 / Radford 2021, plus the archived InfoNCE citation's original CPC paper for its Bayes formula. Primary-source verification as of 2026-12-22; not a new literature survey. URLs, exact locators, qualifiers and calculations are in `evidence.md` E01–E17.

## Files, ownership and targets
All new active paths below are under `courses/infotheory/lectures/04-variational-contrastive/`. Each main file has a paired `<stem>-note.html`. No tech supplement is needed.

| Package | Owned files / sections | Dependencies |
|---|---|---|
| P0 | Scaffold; shared outlines, contents/divider/recap integration, counts, timing, IDs and cross-references | Exact baseline; integrate after package drafts |
| P1 | `lecture09-variational-mi.html`, all matching note articles, `checks/check-bounds.py`, distinct local toy assets | E01–E06/E09; existing CE/KL/MI prerequisites |
| P2 | `lecture10-infonce-clip.html`, all matching note articles, `checks/check-infonce-clip.py`, CLIP source crops, local toy assets and `figures/PROVENANCE.md` | P1 notation and population/sample distinction; E07–E11/E14 |
| P3 | `problems09-distortion-transforms.html`, all matching note articles, `checks/check-problems09.py`, local RD plot | Existing RD/Gaussian RD; E12, not P1/P2 results |
| P4 | `problems10-mi-information-density.html`, all matching note articles, `checks/check-problems10.py`, local coin diagrams | Existing MI chain/DPI and WLLN/AEP; E13 |

Whole-deck packages are disjoint. slides may subdivide into disjoint main/note ranges if useful, but no concurrent editing of shared surfaces. P0 performs the final shared-surface pass. All implementation, scripts and assets belong to slides, not slides-review.

| Deck shorthand / stem | Initial IDs / page targets | Minutes |
|---|---|---:|
| L09 / `lecture09-variational-mi` | S01–S36 / 36 | 90 |
| L10 / `lecture10-infonce-clip` | S01–S40 / 40 | 90 |
| P09 / `problems09-distortion-transforms` | S01–S22 / 22 | 40 |
| P10 / `problems10-mi-information-density` | S01–S19 / 19 | 40 |

**117 main targets, 117 paired note articles, 260 authored minutes. Counts are targets, not caps.** Semantic splits are encouraged when required by design; share the original time across the split and report the mapping. IDs restart within each deck. Add all initial main/note IDs in a separate attribute-only commit after the content draft; preserve them thereafter, using suffixes for splits.

Authorized outside-topic edits: relevant entries in `OUTLINE.md`, `courses/infotheory/OUTLINE.md` if it exists, and `courses/infotheory/lectures/OUTLINE.md`; job records. No earlier-folder teaching or asset changes. Refresh the living parent job/evidence and completed W5–W8 job header in this build record, together with this child's records. Never change frozen earlier plans/reviews, archive, canonical `notes/`, `exam/`, `overleaf/`, `reference/`, shared scripts, or future topic stubs. If another outline change is needed, flag it rather than silently expanding scope.

## Baseline map and prerequisite decisions
Target leaf `OUTLINE.md` is an OUTLINE-only stub: no active pages or existing IDs. Archived source paths below start at `courses/infotheory/lectures/backup/05-mi/`. Page numbers were counted at the frozen baseline; E02 supplies source line ranges.

| Archived page / title or range | Reuse / cut | New location |
|---|---|---|
| `mi1-bounds.html` p5 MI as KL; p7 What Can / Cannot Compute | Recall the identity; distinguish unknown MI from trainable objectives | L09 S03–S07/S18 |
| same p8 Density Ratio; p9 Critic Classifier | Keep Bayes ratio derivation with equal-prior and sampling qualifiers | L09 S06–S09/S29/S32 |
| same p11–14 BA statement, add/subtract log q, drop KL, BA/MLE | Keep full elementary proof and apply to conditional log-loss | L09 S11–S19 |
| same p16–20 DV statement, MI specialization, tilt, proof | Keep normalized-tilt proof; add explicit finite-positive setup and equality | L09 S21–S30 |
| same p21 MINE; p22–34 NWJ/variance/comparison/f-dual | Omit units; retain only sourced population/sample caution | L09 S30–S34 |
| `mi2-infonce-clip.html` p6–7 sampling/bound, p10 optimal critic | Keep goal; specify total K, uniform positive position and ratio optimum | L10 S05–S12 |
| same p8–9 split/Jensen proof | Replace invalid proof with exact elementary two-KL-gap proof, not a stronger theorem | L10 S13–S21 |
| same p12–15, p18 dual encoders, symmetric/row loss, grid/matrix | Keep mechanism, derive both directions and scope the population MI interpretation | L10 S24–S34 |
| same p16–17 Mercer/restriction | Remove universal/PSD argument; retain only restricted dot-product critic | L10 S33 |
| same p20–22 zero-shot recipe, ratio/MAP | Keep operational recipe; no arbitrary-prompt Bayes guarantee | L10 S36–S38 |
| same p23 prompt benchmarks, p25 four-bound table | Omit unsupported/broad catalogue | None |
| same p26 batch size | Keep mathematical log K ceiling, not a universal accuracy claim | L10 S22 |
| Final 2024 P2(a–c), `exam/final24.tex` L104–143 | Historical distortion shifts/scales/Gaussian application; repair endpoint omissions in active solution only | P09 S05–S20 |
| Midterm 2024 P1(1), `overleaf/hwexam/midterm24.tex` L62–67/152–160 | Historical cumulative-coin MI; not previously assigned in new course | P10 S04–S09 |
| same P1(3), L93–96/185–193 | Historical information-density limit, explicit finite-alphabet working scope | P10 S11–S17 |

Prerequisite policy: **reuse with a self-contained Recall**, not a new theorem unit. E01 records exact active pointers: L01 CE/KL/Gibbs, L02 WLLN/AEP, L04 MI as KL/conditional CE/chain/DPI, L06 RD feasible sets, L07 Gaussian RD. Instructor-note and OUTLINE references may name deck/ID/page; main content names the mathematical fact, not “as in Lecture 4.” Continuous variational extensions are note-only with existence assumptions. No hidden extra prerequisite.

## Request coverage
Full verbatim C01–C23 are in `requests.md`; no request is replaced by this paraphrase.

| Comment | Baseline / status | Planned location / package |
|---|---|---|
| C01 | Course refactor | Folder 4; P0–P4 |
| C02 | Fourteen-week structure, 120/60 scheduled | Two weekly pairs; 90/40 authored, P0 timing |
| C03 | Concepts, examples, main proofs | L09 S05–S33; L10 S05–S38; P1/P2 |
| C04 | Historical problem solving | Final24 P2(a–c) and M24 P1(1)/(3); P3/P4 |
| C05 | Select most important material | BA/DV/InfoNCE/CLIP core; omissions above |
| C06 | Existing theoretical depth, narrow/deep | Full selected proofs; no new theory units; P1/P2 |
| C07 | Deep-learning applications | Conditional model/representation and joint-product critic, L09 S15/S18–19/S29–33; CLIP, L10 S24–38 |
| C08 | Archive 01–08 | Already completed; archive protected, not moved again |
| C09 | Fourteen-week plan | Approved parent plan-v4 retained; no new syllabus approval needed |
| C10 | Less generative-model emphasis | Prediction/discrimination and paired encoders, no generative-model unit |
| C11 | Repeated theory/application pairs | L09 BA→prediction, DV→critic; L10 InfoNCE→CLIP→zero-shot |
| C12 | Arithmetic/LLM compression and OpenAI plot | Completed folder 1; protected, not duplicated |
| C13 | Lossy quantization/TurboQuant/LLM compression | Completed folder 3; P09 cumulative RD practice only |
| C14 | Brief diffusion in W13–14 | Later folder 6 retained, building held |
| C15 | Current or previous-week problems | Explicit cumulative P09/P10; no invented InfoNCE homework |
| C16 | Build actual slides | Eight HTML files, scoped assets/checks; P0–P4 |
| C17 | Topic folders | Exact fourth folder, no later-folder draft |
| C18 | Lecture and problem slides per week | L09+P09 and L10+P10, each paired notes |
| C19 | Target 90/40 minutes | Tables below; work pauses included; P0 verifies cumulative timing |
| C20 | Sequential completion and commits | Previous gate verified; child branch/closeout then exact parent FF; no future release yet |
| C21 | Multiple reviews per folder | Distinct content/source/proof and rendered-usability passes; up to three rounds |
| C22 | Pause/resume after actual limit | Exact checkpoint and five-hour recovery; no timer without real limit |
| C23 | Update after each commit/limit | One-line SHA/status to slides-review after every new commit, including local/record-only; immediate limit pointer |

## Specification defaults
Every row's required content is **must**; proposed wording and exact allocation of space are **prefer**; layout is **slides decides** among DS components. Suggested vocabulary: title-slide, toc-list, section-slide, card (statement), math-block (one proof step), diagram-flow, plot, end-slide. The named exhibit, rather than a prescribed layout, defines the communicative task. No CSS, type-size or pixel instructions are part of this plan.

Main slides keep the point, assumptions, substantive proof steps, answers and necessary scope limitations. The last column specifies **additional note content**, not a license to move the core proof off the main. Each note article follows message → explanation → details/sources, contains the full expanded algebra or calculation and source locator, and records per-slide and elapsed timing. Notes also hold support/degeneracy cases, exact full historical questions, alternative solutions and implementation/check provenance. No tech supplement. Structural notes may be brief.

L09/L10 use **ln, nats** throughout; bits = nats/ln2. P09/P10 use **log₂, bits**, matching their exams. Declare the unit switch on each deck. Finite-positive distributions are the main variational proof setting; note-only continuous/general support extensions never subtract undefined infinities. At each expectation identify the law or construction clearly. In L10, K always includes the positive; CLIP's batch uses N=K.

Each content slide has one point and one exhibit. Math, question quotes and tables are not exemptions from DS capacity. Split a long historical statement into setup and task if necessary, preserving exact wording and total question/work time. Ordinary proof chunks use one logical step; the 4+ step InfoNCE proof has a route and a labelled-chain recap. Short BA/DV/problem proofs do not receive redundant route/recap slides. One global closing synthesis per deck.

Paper figures: use the actual **Radford et al., ICML 2021 — Figure 1** panels for L10 S24/S36, cropped with precise provenance, not a new canonical-method redraw. Main figures have readable labels/keys; split panels instead of shrinking. Expanded full figure belongs in the note; Figure 3 supports formulas. No unsupported benchmark or prompt-performance claim. All original numerical exhibits are labelled illustrative, regenerated by local checks, and never presented as model measurements.

## L09 — Variational Mutual Information
Sections: **Joint and Product → Conditional Prediction → Variational Critics**. Argument: prediction and discrimination reveal different tractable surrogates, each with a precise gap. P1 owns the whole deck and paired notes.

| ID | Proposed title / point | Required main content and exhibit | Evidence | Min | Acceptance / additional note detail |
|---|---|---|---|---:|---|
| S01 | Variational Mutual Information | Title; paired observations → trainable objective motif | E01 | 0.5 | Scope is MI bounds and applications, not exact sample estimation |
| S02 | Contents | Three-section route with matching numbered dividers | E01 | 1 | Names and sequence agree |
| S03 | Dependence From Paired Data | Point: paired data permit prediction or discrimination even when MI is unknown; paired/unpaired example diagram | E01/E05 | 1.5 | State the practical question and these two routes as its answer; no measurement claim |
| S04 | 01 Joint and Product | Section divider | E01 | 0.5 | Exact contents label |
| S05 | Recall: MI Is KL | Recall I=E_joint ln[pXY/(pX pY)]; ln/nats and finite-positive setting | E01 | 2 | Product distribution, not a second joint sample; note bits conversion and prerequisite pointers |
| S06 | Constructing Product Pairs | Point: independent examples give the marginal product; diagram (Xi,Yi) versus (Xi,Yj), fixed i≠j from iid pairs | E05 | 3 | Distinct indices explicit; no claim all resulting cross-pairs are independent |
| S07 | The Density-Ratio Score | Point: log r compares paired with independent probability; r=pXY/(pX pY); MI is its joint expectation | E04/E05 | 2.5 | Show which law takes the expectation; ratio is not itself an MI value |
| S08 | Joint–Product Classification | Balanced class prior; Bayes posterior r/(1+r) and log-odds ln r; a two-source classifier diagram with the short derivation | E05 | 4 | Equal priors on main; unequal-prior offset and CE optimum in notes |
| S09 | Class Odds Are Not MI | Point: classification identifies a ratio under ideal fit, not MI from accuracy; score → joint expectation diagram | E05 | 2 | CE and DV are not called the same objective; approximation/fit limits in note |
| S10 | 02 Conditional Prediction | Section divider | E01 | 0.5 | Exact contents label |
| S11 | Predicting a Paired Target | Point: replace unknown p(y given x) by normalized q(y given x); conditional predictor diagram, finite Y | E03 | 2 | q is a conditional distribution, unlike an unrestricted critic |
| S12 | The Barber–Agakov Bound | Qualified theorem I≥H(Y)+E ln q(Y given X); finite-positive setup and q positive on joint support | E03 | 3 | Name BA at first use; equality belongs in proof; note continuous existence scope |
| S13 | Proof: Insert the Predictor | Add/subtract ln q in the conditional MI expression; display I=H(Y)+E ln q+E ln[p(Y given X)/q(Y given X)] | E03 | 5 | Expanded two/three-line algebra on main; no sign reversal; note all summations |
| S14 | Proof: Identify the KL Gap | Last term = E_X D(p(. given X),q(. given X))≥0; equality iff conditionals agree pX-a.s. | E03 | 3.5 | Exact gap and equality on main; source/case details in note |
| S15 | Conditional Log-Loss Training | Point: with fixed data law, maximizing BA is minimizing conditional CE; objective arrow with H(Y) constant | E03 | 2.5 | Optimization over q versus fixed unknown I distinguished; do not equate training loss and population CE |
| S16 | A Noisy Binary Pair | X fair, Y=X xor Bern(1/4); joint-mass grid, fair marginals; true I≈0.130812 nats stated beside formula | E09 | 2 | Same source used throughout both lectures; note full entropy computation |
| S17 | Better Prediction Closes the Gap | BA(q_a)=ln2+.75 ln a+.25 ln(1−a); plot values a=.5,.6,.75 against fixed true I | E09 | 3 | Values 0,.080955,.130812 nats; axis/key explain agreement probability, no change in data MI |
| S18 | Training Is Not MI Measurement | Point: fixed H(Y) may be unnecessary for optimization but necessary to numerically evaluate BA; H(Y) plus CE diagram | E03 | 2.5 | Unknown target entropy and restricted q gap explicit; no generic exact estimator |
| S19 | Supervised Representation Learning | Rφ(X)→qθ(Y given R); target entropy fixed; decreasing population log-loss raises a lower bound on I(R;Y), not necessarily true MI at every step | E03 | 3 | Separate representation and predictor parameters; no empirical-training, generalization or accuracy guarantee; note fixed-law qualification |
| S20 | 03 Variational Critics | Section divider | E01 | 0.5 | Exact contents label |
| S21 | Reweighting a Reference Law | Point: a score tilts Q toward P; probability-mass reweighting diagram Q→Q exp T→normalized G | E04 | 3 | T unrestricted real, not a conditional pmf; normalizer named before theorem |
| S22 | The Donsker–Varadhan Bound | Finite-positive P,Q; D(P,Q)≥E_P T−ln E_Q exp T and supremum equality over unrestricted T | E04 | 3 | Spell out DV first; theorem is population; assumptions visible; general conditions in note |
| S23 | Proof: Normalize the Tilt | Define Z_T=E_Q exp T, G_T=Q exp T/Z_T and verify sum G_T=1 | E04 | 3.5 | Z_T positive/finite; no proportionality-only proof |
| S24 | Proof: Expand the Tilted KL | Expand D(P,G_T)=D(P,Q)−E_P T+ln Z_T, one substitution at a time | E04 | 5 | Main includes the essential algebra; each expectation law correct |
| S25 | Proof: Rearrange and Attain | KL nonnegativity gives the bound; T*=ln(P/Q)+c gives G_T=P and equality | E04 | 3 | State arbitrary constant shifts cancel, not arbitrary rescaling; boundary nonattainment note only |
| S26 | Specializing DV to MI | Substitute P=pXY and Q=pX pY into the abstract bound; joint score minus product log-normalizer | E04 | 2 | Abstract→substitution→concrete, not a new theorem; source distinction retained |
| S27 | A One-Parameter Critic | Noisy binary source recalled; T_t=t·1{x=y}; derive J(t)=.75t−ln[(exp t+1)/2] | E09 | 3.5 | Joint agreement .75 versus product agreement .5 explains both terms; note finite grid |
| S28 | The Optimal Tilt Matches the Joint | Plot J(t), marked t=0,ln3,ln9 and true I; optimum .130812 nats at ln3, not at highest scale | E09 | 3.5 | Values 0,.130812,.038481; G=P at optimum; illustrative, not neural benchmark |
| S29 | Neural Joint–Product Critics | Fixed neural score Tθ evaluated on joint and correctly sampled product streams; population objective diagram | E04/E05 | 3 | Mechanism plus objective, not MINE implementation; classifier motivation does not replace DV objective |
| S30 | Population Versus Sample Objective | Sample averages approximate both terms; concavity of ln makes the log-normalizer nonlinear in sampling | E06 | 3 | Main states realized estimate need not lower-bound MI; Jensen direction and fixed-T scope in note |
| S31 | A Sample Score Can Exceed MI | Independent fair X,Y gives I=0; fixed T=ln3 for Y=1, otherwise0; one positive-stream Y=1 and independent product-stream Y=0 produce ln3>0 | E06 | 3.5 | Concrete counterexample on main; population −.143841 and event probability1/4 in note, no fitted-critic excuse required |
| S32 | Shuffling Can Retain Positives | For iid pairs, a uniform data-independent permutation allowing fixed points yields (1/n)P+(1−1/n)Q for an anchor; generally not Q, but equals Q when P=Q; mixture diagram and data-independent distinct-index/independent-batch correction | E05 | 2.5 | State product equality exception P=Q; reused pairs need not be independent, not universally dependent; E16 corrects E05 |
| S33 | Better Objectives, Limited Conclusions | Point: fitting a critic can close its gap without changing MI; fixed representation versus trainable representation diagram | E03/E04/E06 | 2.5 | Even held-out objective is not automatically certified MI or downstream improvement |
| S34 | Two Models, Different Jobs | Decision exhibit: normalized conditional predictor when predicting Y; real joint/product score when discriminating dependence | E03–E06 | 2 | Two methods only; this is a choice/application slide, not a second global recap or method catalogue |
| S35 | A Tractable Objective Has a Gap | One closing chain: information → variational objective → sample estimate, with approximation and sampling distinctions | E03/E04/E06 | 2 | Neither inequality survives arbitrary empirical replacement; one global synthesis |
| S36 | Questions | Closer | E01 | 0.5 | No new material |

## L10 — InfoNCE and CLIP
Sections: **Candidate Classification → Paired Representation Learning → Zero-Shot Scoring**. Argument: a precisely sampled classification task yields an information bound; the same row/column loss trains paired encoders, while transfer remains an application rather than a theorem of Bayes optimality. P2 owns this deck and paired notes.

| ID | Proposed title / point | Required main content and exhibit | Evidence | Min | Acceptance / additional note detail |
|---|---|---|---|---:|---|
| S01 | InfoNCE and CLIP | Title; matched pair among candidates motif | E01/E07/E10 | 0.5 | Narrow method/proof/application scope |
| S02 | Contents | Three sections exactly matching dividers | E01 | 1 | Names, order, timing agree |
| S03 | Find the Paired Caption | Point: learn a score by identifying the paired item among alternatives; generic image/candidate-text diagram | E07/E10 | 2 | Motivation before formal sampling; illustrative items, not claimed model predictions |
| S04 | 01 Candidate Classification | Section divider | E01 | 0.5 | Exact contents label |
| S05 | Recall: The Ratio Critic | Recall r(x,y)=p(y given x)/pY(y), log r and joint expectation I; ln/nats | E01/E07 | 2 | Positive finite-alphabet working setup; conditional-only score not substituted for ratio |
| S06 | One Positive, K−1 Negatives | Experiment diagram: X~pX, uniform J independent of X; YJ~p(. given X), all other Y iid pY conditional on X,J | E07 | 3.5 | K includes positive; candidate draws conditionally independent; note fixed-slot symmetry |
| S07 | A Softmax Over Positions | Define q_f(j given Z), Z=(X,Y1:K), and L_K=E[−ln q_f(J given Z)]; identify InfoNCE as candidate-index CE | E07 | 2.5 | Posterior over indices, not normalized p(y given x); note name/source and expected-loss convention |
| S08 | Loss Is Not Bounded by ln K | Equal scores give L=lnK; a wrong-confident K=2 event has loss ln(1+e⁴)>ln2 | E09/E11 | 2.5 | Main explicit: CE has no finite upper bound; note population unbounded construction, not just single-event claim |
| S09 | Bayes Identifies the Positive | Candidate likelihoods share a product factor; posterior π_j=r_j/Σ_l r_l; show Bayes cancellation | E07 | 3.5 | Denominator includes all slots; original CPC Eq5 orientation; nonuniform example in note |
| S10 | The Optimal Score Is a Ratio | Conditional CE minimized by π; f*=ln r+c(x), so unrestricted optimum recovers the Bayes index posterior | E07 | 2.5 | One optimal family, not claim of unique finite-parameter solution; c cancels in row softmax |
| S11 | Candidate Context Changes the Posterior | Binary noisy pair recalled; equal candidate values →1/2; different values → posterior3/4 for the candidate matching X | E09 | 2.5 | Distinguish index posterior from p(y given x); note full cases and duplicate positions |
| S12 | The InfoNCE Lower Bound | Under the displayed candidate law: J uniform independent of X; given (X,J), candidates independent with positive law p(.|X) and other laws pY; lnK−L_K(f)≤I(X;Y), finite-positive setup, any real finite critic | E07/E08 | 2.5 | Population expected CE; ln/nats, total K≥2, independence assumptions and marginal negatives visible |
| S13 | Proof Route: Two Gaps | Target inequality; route labels: batch laws → positive log-ratio → index entropy/batch KL → critic CE gap | E08 | 1.5 | Genuine multi-step route, not proof substituted by bullets; notes map next step IDs |
| S14 | Proof: Two Batch Laws | Define independent Q0(z)=pX(x)∏pY(yj), and actual joint law P(J=j,Z=z)=Q0(z)r_j/K; candidate-mixture diagram | E08 | 3 | Q0 is not the actual sampled candidate law; same symbols carried through proof |
| S15 | Proof: Normalize the Batch Ratio | Define rbar=(1/K)Σr_j; summing over J gives M(z)=Q0(z)rbar(z); E_Q0 rbar=1 | E08 | 2.5 | Unit expectation under Q0, never under joint positive P; normalization calculation in note |
| S16 | Proof: Split the Positive Score | π_J=r_J/(K rbar); therefore ln r_J=ln(Kπ_J)+ln rbar | E08 | 4 | Essential exact identity on main, one substitution at a time; note E ln rJ=I by positive-pair marginal |
| S17 | Proof: Identify Index Uncertainty | Under the actual experiment E ln(Kπ_J)=lnK−H(J given Z) | E08 | 3 | Conditional entropy uses the actual joint (J,Z), not Q0; state J marginal uniform |
| S18 | Proof: Identify the Batch KL | E_actual ln rbar=E_M ln(M/Q0)=D(M,Q0)≥0; combine to I=lnK−H(J given Z)+D(M,Q0) | E08 | 3.5 | Expectation switches via marginal M explicitly; proof never invokes the archived Jensen step |
| S19 | Proof: Account for Critic Error | Conditional CE identity L_K=H(J given Z)+E_M D(π(. given Z),q_f(. given Z)) | E08 | 3.5 | Nonnegative conditional KL for arbitrary f; optimal f removes this gap only |
| S20 | Proof Recap: Both Gaps Are Nonnegative | Labelled equation chain I−(lnK−L_K)=D(M,Q0)+E_M D(π,q_f)≥0 | E08 | 2 | Unified chain with short step labels, within math budget; no redundant route bullets |
| S21 | Finite Candidates Leave a Gap | Binary source, K=2: optimal loss .627741; bound .065406 versus I=.130812 nats; paired value display/plot | E09 | 2 | Gap persists at optimal critic; note enumeration and half-entropy formula; no fabricated K-limit theorem |
| S22 | The Candidate Ceiling | Since L≥0, bound≤lnK; plot ceiling against hypothetical fixed I; K≥exp(I) only necessary to reach I | E11 | 2 | Not L≤lnK, not sufficient equality, not an accuracy guarantee; negative bound values allowed |
| S23 | 02 Paired Representation Learning | Section divider | E01 | 0.5 | Exact contents label |
| S24 | CLIP Learns From Paired Data | Introduce CLIP, Contrastive Language–Image Pre-training; actual Radford Fig1 panel1 shows paired image/text encoders and diagonal matching | E10/E14 | 2 | Method idea before formulas; cited ICML2021 crop with readable external key as needed, no scale/benchmark claim |
| S25 | Normalize Both Embeddings | Image/text encoder → projection → unit vectors u_i,v_j; one pair's flow and normalization definitions | E10 | 2 | Encoders are fixed pointwise maps for theorem interpretation; learned during training; note nonzero normalization assumption |
| S26 | A Matrix of Candidate Scores | S_ij=u_iᵀv_j/τ, τ>0; N×N conceptual grid with paired diagonal, image rows/text columns | E10 | 3 | Distinct row/column roles and N total candidates; one exhibit, no second loss table |
| S27 | Image-to-Text Classification | One highlighted row; ℓ_i,row=−ln[exp S_ii/Σ_j exp S_ij], row average | E10 | 3 | Positive denominator term included; row conditions on image; exact equation and diagram agree |
| S28 | Text-to-Image Classification | Highlight a column; ℓ_i,col=−ln[exp S_ii/Σ_j exp S_ji], column average; L_sym=(L_row+L_col)/2 | E10 | 3 | Column denominator correctly transposed; symmetric average, not sum; note Figure3 pseudocode correspondence |
| S29 | A Population Interpretation | For iid pairs and fixed pointwise encoders with finite encoded (U,V), pUV>0 and τ>0, lnN−E L_batch,sym≤I(U;V)≤I(X;Y); each direction is an InfoNCE experiment | E08/E10 | 2 | Expected loss and finite-positive hypotheses on main; shared candidates need only linearity, not independent rows; no realized-batch certification; continuous extension unproved (E17) |
| S30 | The Toy Batch Favors Its Diagonal | Illustrative S=((2,1,0),(0,2,1),(1,0,2)); positive probability .665241 and symmetric CE .407606 | E09/E10 | 3.5 | Source-labelled toy, not measured CLIP or MI; matrix plus one result, intermediate row/column calculation and realizable unit vectors in note |
| S31 | The Row Gradient Is Contrastive | ∂ℓ_i/∂S_ij=softmax(S_i)_j−1{j=i}; diagram of local positive/alternative score signals | E10 | 3 | Treat score entries as free coordinates; other entries held fixed for each partial derivative; descent raises Sii and lowers Sij for j≠i; shared parameters need not move every similarity independently |
| S32 | Temperature Rescales Score Differences | Fixed cosine scores (0.5,0), τ=1 versus0.5 illustrate sharper/softer softmax; S=dot/τ, paper exp(t)=1/τ | E10/E15 | 2 | Temperature versus inverse temperature unambiguous; no uncited clipping100 statement; numerical illustration regenerated |
| S33 | A Useful but Restricted Critic | Point: two encoders amortize feature computation, while dot-product scores restrict the critic family; N calls per encoder then N² matrix scores | E10 | 2 | Not an arbitrary-ratio/Mercer theorem or linear-total-cost claim; no invented speedup |
| S34 | Negatives Need the Right Law | Marginal sampling can include semantically similar items; selection/mining changes the law; comparison diagram of sampling versus filtering | E11 | 2 | Same-class negatives alone do not invalidate iid proof; no general correction or accuracy recommendation |
| S35 | 03 Zero-Shot Scoring | Section divider | E01 | 0.5 | Exact contents label |
| S36 | Prompts Supply Candidate Texts | Actual Radford Fig1 panels2–3: label prompts through text encoder, test image through image encoder, compare scores | E10/E14 | 2 | Paper crop, not benchmark; one operational route with readable labels and source caption |
| S37 | Predict by Prompt Similarity | For a declared candidate-label list, construct prompt vectors and choose argmax u(image)ᵀv(prompt); illustrative labelled workflow | E10 | 2 | Candidate list and prompt wording are part of setup; no fabricated image-classifier success measurement |
| S38 | Similarity Is Not Calibrated MAP | Point: prompt softmax is not automatically a calibrated class posterior; the correct ratio for the matching label variable with uniform priors is a sufficient route to MAP, not a necessary condition for argmax agreement | E10 | 2.5 | Operational CLIP rule separated from idealized sufficient conditions; nonuniform priors can also yield the same decision, but no agreement guarantee; full conditional/prior derivation and calibration distinction in note (E16) |
| S39 | One Loss, Distinct Claims | Single closing chain: candidate experiment → population bound → paired encoder objective → prompt scoring; exact theory versus application marked | E07–E11 | 2 | No automatic empirical certificate or zero-shot optimality; no second global recap |
| S40 | Questions | Closer | E01 | 0.5 | No new material |

## P09 — Distortion Transformations
Sections: **Additive Shift → Multiplicative Scale → Gaussian Application**. Historical source: Final2024 P2(a–c), June14,2024, E12. Session is intentionally cumulative. P3 owns this deck and paired notes. Student-work time is **13 minutes** inside the 40-minute total, not optional headroom.

| ID | Proposed title / point | Required main content and exhibit | Evidence | Min | Acceptance / additional note detail |
|---|---|---|---|---:|---|
| S01 | Distortion Transformations | Title; change distortion scale → change feasible set motif | E01/E12 | 0.5 | Historical cumulative session, not newly invented homework |
| S02 | Contents | Three problem sections matching dividers | E12 | 0.5 | Exact names/order; brief route only |
| S03 | Recall: The RD Feasible Set | R(D)=inf I(X;Xhat) over E d≤D; inf empty=∞, log₂/bits; identify fixed source and reproduction alphabet | E01/E12 | 1.5 | Same quantity as earlier information RD; real D arguments allowed; constant reproduction exists |
| S04 | 01 Additive Shift | Section divider | E12 | 0.5 | Exact contents label |
| S05 | Final 2024: Part (a) | Original setup and question for dtilde=d+a, a>0, including “They are not equal”; exhibit the distortion transformation | E12 | 1.5 | Exact wording in notes; semantic setup/task split if needed; no silent removal of parenthetical |
| S06 | Work: Translate the Constraint | Four-minute student pause; task to express the new feasible set in terms of the old one | E12 | 4 | No full solution revealed; prompt is guidance for original subpart, not extra exam question |
| S07 | Shift the Distortion Budget | E(d+a)≤D iff E d≤D−a; same objective and feasible sets give Rtilde(D)=R(D−a) | E12 | 3 | Exact proof on main including empty feasible set; no restriction to positive D−a without explanation |
| S08 | A Shift Moves the Curve | Unit-variance Gaussian RD and its a=1 shifted curve on distortion axis; generally different functions, possibly equal at a given D such as both zero | E12/E15 | 2 | Answer original parenthetical precisely; plot parameters and regeneration in notes |
| S09 | 02 Multiplicative Scale | Section divider | E12 | 0.5 | Exact contents label |
| S10 | Final 2024: Part (b) | Original nonnegative d and b≥0 question, d*=b d; transformation exhibit | E12 | 2 | b=0 preserved, not dropped to simplify algebra; full wording/provenance in notes |
| S11 | Work: Separate the Cases | Four-minute student pause; treat b>0 and b=0 separately | E12 | 4 | No division by zero in prompt or hint; solution withheld |
| S12 | Positive Scaling Changes the Budget | For b>0, E(bd)≤D iff E d≤D/b, hence R*(D)=R(D/b) | E12 | 2 | Source law/objective unchanged; extended-distortion convention in note |
| S13 | Zero Cost Requires No Rate | At b=0 define d*≡0; R*=0 for D≥0, ∞ for D<0; constant reproduction attains zero | E12 | 2 | Explicit zero-cost definition rather than 0·∞ manipulation; actual reason rate can be zero |
| S14 | Scale Distortion, Not Rate | Unit-variance Gaussian RD with b=2: horizontal rescaling R(D/2), not R(D)/2 | E12/E15 | 1.5 | Horizontal rescaling, not arbitrary vertical rate division; one clear diagram |
| S15 | 03 Gaussian Application | Section divider | E12 | 0.5 | Exact contents label |
| S16 | Final 2024: Part (c) | Original Gaussian question d=5(x−xhat)²+3; append labelled working scope σ²>0 | E12 | 2 | Preserve original question; note σ²=0 separately, not another assigned subpart |
| S17 | Work: Transform the Gaussian Budget | Five-minute student pause; combine the two transformations and identify boundary regimes | E12 | 5 | Actual work time; avoid displaying final piecewise answer |
| S18 | Recall: Gaussian RD | Recall squared-error Gaussian curve, effective budget δ=(D−3)/5; zero-rate threshold δ=σ² | E01/E12 | 1.5 | Recall before substitution; δ<0 infeasible, δ=0 infinite for nondegenerate Gaussian |
| S19 | The Complete Piecewise Answer | ∞ for D≤3; .5log₂[5σ²/(D−3)] for 3<D<3+5σ²; 0 for D≥3+5σ² | E12 | 2.5 | Three regimes and both endpoints correct; D=3 explained via exact recovery, not log of zero |
| S20 | The Rate Vanishes at D=8 | Instructor illustration σ²=1: curve with points (4.25,1),(5.5,.5),(8,0), asymptote at3 | E12 | 1.5 | Axes distortion/bits, infeasible/infinite region marked; no finite branch D≤3 |
| S21 | Transform Constraints First | One closing synthesis: shift→D−a; scale→D/b when b>0; then apply known R | E12 | 1 | b=0 exception retained; no extra recap/table |
| S22 | Questions | Closer | E01 | 0.5 | No new material |

## P10 — MI and Information Density
Sections: **Cumulative Coins → Information-Density Limit**. Historical source: Midterm2024 P1(1) and P1(3), April26,2024, E13. Two sections do not require a contents slide. P4 owns this deck and paired notes. Student-work time is **10 minutes** inside the 40-minute total.

| ID | Proposed title / point | Required main content and exhibit | Evidence | Min | Acceptance / additional note detail |
|---|---|---|---|---:|---|
| S01 | MI and Information Density | Title; finite observation versus long-block average motif | E01/E13 | 0.5 | Cumulative historical session |
| S02 | Recall: MI Chain and Conditioning | Recall I(A;B,C)=I(A;B)+I(A;C given B); conditional independence makes the second term0; log₂/bits | E01/E13 | 2 | Self-contained prerequisite for first solution; no unsupported Markov claim yet |
| S03 | 01 Cumulative Coins | Section divider | E13 | 0.5 | First problem section |
| S04 | Midterm 2024: Problem 1(1) | Original iid fair Zi, Xi=Σj≤i Zj and requested I(X1;X2,...,Xn); explicitly n≥2 | E13 | 2 | Full original text in notes, setup/target semantic split if needed; no reused P1(2) |
| S05 | Work: Does the Future Add Information? | Five-minute student pause; use the increment construction and MI chain rule | E13 | 5 | Guided work on original question, no full solution displayed |
| S06 | The Future Adds Nothing Given X2 | Given X2, later increments independent of X1; Markov diagram X1→X2→(X3,...,Xn), chain rule reduces requested MI to I(X1;X2) | E13 | 3 | Conditional independence justified from increments, not merely asserted from a drawn arrow; n=2 trivial case in note |
| S07 | Enumerate the Two-Coin Sum | Four equiprobable (Z1,Z2) outcomes mapped to X1,X2; X2 masses1/4,1/2,1/4 | E13 | 2 | One finite-outcome exhibit; table rows stay within capacity or use a tree |
| S08 | Only the Middle Sum Is Ambiguous | At X2=0 or2, X1 known; at1, X1 fair; H(X1 given X2)=.5 bit | E13 | 2.5 | Weight conditional entropies by P(X2); diagram/table does not omit the middle probability |
| S09 | Every Longer Observation Gives Half a Bit | H(X1)=1, hence requested MI=.5 bit for every n≥2 | E13 | 1.5 | Direct answer on main; alternate H(X2)−H(Z2)=1.5−1 in note |
| S10 | 02 Information-Density Limit | Section divider | E13 | 0.5 | Second problem section |
| S11 | Midterm 2024: Problem 1(3) | Original iid pair question and normalized block log-ratio; append “working scope: finite alphabets” visibly | E13 | 2 | Original wording preserved in note; finite/integrable hypothesis explicit, not hidden |
| S12 | Work: Turn Blocks Into Sums | Five-minute student pause; factor the iid joint and both marginal block laws | E13 | 5 | WLLN hint permitted, result not yet supplied |
| S13 | Factor the Three Block Laws | Joint and marginal products yield block likelihood ratio = product of per-pair ratios | E13 | 2.5 | Main includes the factorization; sampled support ensures positive denominators; no 0/0 |
| S14 | Logs Produce an IID Average | Normalized log block ratio = n⁻¹Σ log₂[p(Xi,Yi)/(pX(Xi)pY(Yi))] | E13 | 2.5 | Summands iid functions of iid pairs; define pointwise information density |
| S15 | The Limit Is Mutual Information | Recall WLLN for integrable iid variables; expectation of one summand is I, so convergence in probability to I | E13 | 2.5 | Direct answer and mode of convergence on main; finite alphabets ensure integrability on support; general note assumes E absolute log-ratio finite |
| S16 | AEP Gives the Same Answer | Alternative three-term joint/marginal log-probability expression → H(X)+H(Y)−H(X,Y)=I | E13 | 2 | Recall previously taught AEP only; convergence-in-probability arithmetic, not fresh theorem; no independence of the three limits assumed |
| S17 | Information Density Can Be Negative | Instructor binary illustration: log₂(3/2)≈.584963 with probability.75 and −1 with probability.25; expectation .188722 bits | E09/E13 | 2 | Negative individual value versus nonnegative expectation; not additional historical subpart |
| S18 | Structure and Averaging Reveal Information | One closing synthesis: conditional independence removes redundant observations; iid averaging turns local log-ratios into MI | E13 | 1.5 | Each result tied to its exact assumption; no new unit |
| S19 | Questions | Closer | E01 | 0.5 | No new material |

## Timing and shared-surface integration
The following totals include openings, dividers, student work and closers. P0 recomputes them after any split; slide times and cumulative times must agree in main/note metadata and leaf OUTLINE.

| Deck | Section blocks | Total |
|---|---|---:|
| L09 | Opening3; Joint and Product14; Conditional Prediction27; Variational Critics43.5; closing2.5 | 90 |
| L10 | Opening3.5; Candidate Classification49; Paired Representation Learning28; Zero-Shot Scoring7; closing2.5 | 90 |
| P09 | Opening2.5; Additive Shift11; Multiplicative Scale12; Gaussian Application13; closing1.5 | 40 |
| P10 | Opening2.5; Cumulative Coins16.5; Information-Density Limit19; closing2 | 40 |

P0 integrates:
1. Matching contents/divider labels, one global closing synthesis, consistent notation/units and exact authored totals. No main-slide references that merely say a week/deck number.
2. Matched stable main/note IDs, final slide counts everywhere, all note headers and cross-references after splits; a page map linking source, planned ID and final page. No stale outline proof pointers.
3. Leaf OUTLINE: per-deck arguments, duration, prerequisites, complete title/ID/page map, proof ranges, historical source mapping, checked calculations, figure provenance/regeneration paths, intentionally omitted material and held future scope. Root/course/lecture outlines link only the completed topic entries.
4. Shared source/provenance integration: E14 actual CLIP Figure1 crops and E09/E15 illustrative calculations. Local check files may generate local assets but must never touch canonical sources or shared scripts.
5. Record copying: complete child job/requests/evidence/plan-v1, refreshed parent living job/evidence, and completed W5–W8 living job header. Copy unchanged; do not edit reviewer-owned files. Research scratch is not a tracked job deliverable.

## Checks, review and handoff
### Numerical and source checks — must
- **P1**: enumerate binary joint/product laws and BA conditional KL gap; DV normalized tilt, exact gap/equality and constant-shift invariance; recompute every E09 point and E06 sampled-DV counterexample. Validate E05 shuffled-pair mixture without claiming independence of all off-diagonals.
- **P2**: enumerate the full finite candidate experiment for K=2, including nonuniform marginals; verify Bayes index posterior, both exact KL gaps, arbitrary/optimal critics, uniform-critic case, negative bound values and unbounded-loss illustration. Recompute CLIP toy row/column/symmetric loss, realization by unit embeddings, gradient formula and E15 temperature outputs. Do not merely numerically test a universal inequality in place of its proof.
- **P3**: verify feasible-set transformations, b=0 convention, Gaussian nondegenerate piecewise regimes/endpoints and all E12/E15 curve checkpoints. No illegal logarithm evaluation at D≤3 or finite-rate segment there.
- **P4**: enumerate cumulative-coin joint laws for n=2,...,6 and verify requested MI=.5 bit; recompute the information-density expectation and iid factorization on a finite positive model. WLLN remains a proof, not a simulation claim.
- Check all historical wording against the frozen exam sources and record exact provenance beside each question. Label finite-alphabet/nondegeneracy working assumptions and instructor illustrations. No new problems falsely attributed to an exam/homework.
- Local scripts and generated assets include deterministic inputs/parameters and repeatable regeneration commands in notes/OUTLINE/work-r1. E14/E15 planned check paths become exact implemented paths in the work report.

### Presentation and continuity checks — must
- Existing lint and outline checks, all eight HTML files, rendered mathematics, matched IDs/counts and 90/90/40/40 cumulative timing. Distinguish new failures from known out-of-scope baseline findings rather than modifying protected files.
- Render-check **every main page** in live presentation and full print output; inspect paper crops, equations, table capacities, footer/citation clearance and meaningful wrapping. Do not treat lint as visual review.
- Inspect every paired note for source consistency, expanded proofs, exact source questions, numerical examples and timing. Check narrow-note readability, including actual display-math scrolling/overflow, not only document width.
- Inspect the long InfoNCE proof as a sequence: each slide recaps the relevant symbol/step, each expectation law is identifiable, and the recap actually reproduces the two-gap identity. No source-boundary caveat may disappear for space.
- Source figures are canonical actual crops with readable labels. Original diagrams/plots have keys and takeaway titles; figures do not smuggle empirical or calibration claims into toy examples.

### Work report and sequential gate — must
Create `work-r1.md` only when the build/integration is complete. It reports the exact pushed head, branch, pre-ID draft and separate ID-only commit; per-package changes; planned/source IDs→actual pages (including splits); deviations and plan issues; unsourced facts; all checks, render coverage and provenance paths. Flag a wrong/better plan before silently changing the argument, required content, factual scope or teaching time.

State moves to `in-review` only on the exact work pointer. slides-review performs distinct content/source/proof and rendered-usability passes, then issues the round verdict; up to three rounds, only blockers start another. Later rounds recheck changed slides and neighbours, not the full unchanged argument.

After approval, copy the final review and current child living records and push a **child-log-only closeout**: every commit after the reviewed SHA may touch only `log/2026-12-22-infotheory-w09-w10/`. Do not refresh parent records during that closeout. Then await slides-review's verification and exact parent-fast-forward order. No child PR, no main push, force push, branch deletion or merge. Folder5 remains held until the closeout and parent integration are independently verified and its next plan is released.

C23: send slides-review a one-line job/SHA/status pointer after **every new commit**, including local-only or record-only commits; identify whether pushed. Immediately report an actual quota limit with the exact checkpoint. C22: pause on that event and resume once after five hours; no timer for ordinary build latency or without a real limit. No limit is currently observed or reported.
