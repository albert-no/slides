# trustworthy-ai/ — Trustworthy AI course

Graduate course for mixed-background **working students**, including nontechnical students
(14 taught lectures). **Mode:** concept-first engineering — what can go wrong, why the
mechanism matters, what the evidence tests and what remains uncertain. No prerequisite
coding, no proofs, no compulsory activity; optional Colab demos and `lecNNtech.html`
supplements stay outside the core session (exception: Lecture 02 runs three short browser demos,
3 min each, inside its 80 minutes; no required student activity). **Pacing (refresh 2026-12-27):**
Lecture 01 is a 35-minute motivational overview; Lectures 02–14 are 80-minute concept-first
lectures. All 14 were refreshed and reviewed in the 2026-12-27 jobs and are described in their
sections below. Each lecture opens with motivation and ends once, with a single short summary
frame — no contents slide, recurring checklist or course-map ending. Lecture 14 closes the course
on bounded delegation with evidence.

All lecture decks live flat in this folder (`lecNN-*.html`). Arc climbs the
**trust stack**: data → model → output → society. Real paper figures (cropped +
cited) live in `figs/`; `bundle.py` inlines them. Concept diagrams are inline SVG.

> **Reading this file.** Long — do not read it whole. The tables below (Modules,
> Lecture index, Technical supplements, Cross-folder reuse) are the navigator; each deck
> then has its own `## lecNN-*.html` section. Working on one lecture? Read that section
> only — `grep -n '^## ' OUTLINE.md` for the line range, then `Read` with offset/limit.

## Modules

| Module | Weeks | Theme |
|---|---|---|
| 0. Foundations | 1 | What "trustworthy" means, threat-model thinking |
| 1. Privacy & Data | 2–5 | What models leak about their training data |
| 2. Reliability | 6–7 | Can you believe the answer, and does training get what we meant |
| 3. Security | 8–11 | How models are attacked, train- and inference-time |
| 4. Provenance, Fairness & Agents | 12–14 | Fairness, prompt injection, agentic threats; Wk 14 is the finale: bounded delegation with evidence |
| — | — | Governance, frontier, demo showcase: optional backup `backup-governance.html` |

## Lecture index

| Wk | File | Topic | Status |
|---|---|---|---|
| 1 | `lec01-introduction.html` | Can We Trust It? Motivational overview: selected real stories, then why they differ (training vs use, answers vs actions, data/goals/deployment, permissions) | **rebuilt 2026-12-27** (26 sl, 35 min, concept-first; note 26 entries; tech 7 sl; pre-refresh version archived in `backup/2026-12-27-trustworthy-ai/`) |
| 2 | `lec02-privacy-dp.html` | Privacy & differential privacy: useful aggregates vs individual records, randomized response worked through, then ε as a bound, deployment choices, DP-SGD and what tests show | **rebuilt 2026-12-27** (58 sl, 80 min, concept-first; note 58 entries; 3 core demos `demos/rr-recovery/`; tech 22 sl; old `demos/rr-simulator.html` kept, unlinked, optional) |
| 3 | `lec03-mia.html` | Membership inference attacks | **rebuilt 2026-12-27 (job `2026-12-27-trustworthy-ai-lec03-membership`), 80 min, concept-first** (57 sl; note 57 entries, Message/Explanation/Details and sources; 2 cited paper-figure crops in `figs/lec03-membership/` + 15 generated inline exhibits; tech 15 sl) |
| 4 | `lec04-memorization.html` | Memorization & training-data extraction | **rebuilt 2026-12-27 (job `2026-12-27-trustworthy-ai-lec04-memorization`), 80 min, concept-first** (56 sl; note 56 entries, Message/Explanation/Details and sources; 5 cited paper-figure crops + 1 generated Table 4 chart in `figs/lec04-memorization/`; tech 16 sl) |
| 5 | `lec05-unlearning.html` | Machine unlearning | **rebuilt 2026-12-27 (job `2026-12-27-trustworthy-ai-lec05-unlearning`), 80 min, concept-first** (51 sl; note 51 entries, Message/Explanation/Details and sources; 5 cited paper-figure captures + 2 exact-value redraws in `figs/lec05-unlearning/`; tech 9 sl) |
| 6 | `lec06-hallucination.html` | Hallucination, calibration & reliability: why fluent answers need checking, confidence as a frequency claim, abstention and cost, conformal sets and their conditions, consistency/retrieval/claim-level checks, a bounded 2026 evaluator comparison, and a completed deployment decision | **rebuilt 2026-12-27** (54 sl, 80 min, concept-first; note 54 entries; tech 18 sl; running case: fictional travel-reimbursement policy P0/P1; pre-refresh version in `backup/2026-12-27-trustworthy-ai/`, baseline `f781750`) |
| 7 | `lec07-alignment-failures.html` | Alignment failures: reward proxies, sycophancy, controlled generalization and explanation limits. Motivation → feedback → deployment regression → controlled studies → evidence-based service decision | **revised 2026-12-27** (49 sl, 80 min, concept-first; note 49 entries; tech 9 sl; running case: fictional service-desk audit; historical Korean handouts are optional pre-refresh context, not active page references; pre-refresh version in `backup/2026-12-27-trustworthy-ai/`) |
| 8 | `lec08-adversarial.html` | Test-time robustness: allowed changes, honest evaluation, scoped certificates and a bounded deployment decision | **rebuilt 2026-12-27** (50 sl, 80 min, concept-first; note 50 entries; tech 13 sl, optional; running case: fictional invoice router; pre-refresh version in `backup/2026-12-27-trustworthy-ai/`) |
| 9 | `lec09-poisoning.html` | Training-data integrity and backdoors: evidence, provenance, evaluation and bounded defenses | **refreshed 2026-12-27** (52 sl, 80 min, mixed-background graduate working students, concept-first; note 52 entries; tech 14 sl). Motivation-first; one brief ending; no compulsory activity. Six blocks: integrity/threat boundary 1–11 · conditional behavior 12–19 · provenance/LLM evidence 20–31 · defensive signals 32–40 · dated defense 41–46 · supplier decision 47–52. Pre-refresh 91/91/18 version archived in `backup/2026-12-27-trustworthy-ai/` |
| 10 | `lec10-jailbreak.html` | Jailbreaks: user-origin safety bypass, evaluation protocols and layered defense | **refreshed 2026-12-27** (50 sl, 80 min, concept-first; note 50 entries, Message / Explanation / Details and sources; tech 9 sl). Motivation and learned boundaries 1–15; budgets 16–27; judges and utility 28–33; scoped classifier evidence 34–42; monitoring and release decision 43–49; one-line close 50. No operational payloads or live attack demo. Pre-refresh 88/88/21 version archived in `backup/2026-12-27-trustworthy-ai/` |
| 11 | `lec11-synthetic-media.html` | Synthetic-media evidence: marking coverage, qualified detector statistics, provenance validation and contextual decisions | **refreshed 2026-12-27** (49 main frames, 49 paired notes, 80 min; 8 optional tech frames; concept-first mixed-background graduate working students; no compulsory activity). Five blocks: motivation 1–8 · marking 9–16 · detector evidence 17–31 · provenance 32–43 · editorial decision 44–49. Motivation-first and one brief ending; original 74/74/14 version preserved in the pre-refresh archive `backup/2026-12-27-trustworthy-ai/`. |
| 12 | `lec12-fairness.html` | Fairness: goals, denominators, tradeoffs and evidence for allocation | **refreshed 2026-12-27** (58 sl, 80 min, concept-first; mixed-background graduate working students; motivation-first and one brief ending; note 58 entries, Message/Explanation/Details and sources; 4 source-panel crops + 5 table/text-derived bar figures in `figs/lec12-refresh/`; tech 23 sl) |
| 13 | `lec13-prompt-injection.html` | Prompt injection: untrusted information, authority and conditional system boundaries | **rebuilt 2026-12-27** (49 sl, 80 min, concept-first; note 49 entries; tech 12 sl; fictional read-only project-summary case; 3 paper crops and 2 selected-table charts). AgentDojo outcomes, adaptive-evaluation scope and CaMeL v2; no operational payload or live attack. Pre-refresh originals remain archived. |
| 14 | `lec14-agentic-threats.html` | Trust Beyond Capability: bounded delegation, benign hidden learning, controlled checks and a completed purchase decision | **refreshed 2026-12-27** (48 sl, 80 min, concept-first; 48 English notes; Korean note 48 current + 52 historical; Korean guide G0–G7; tech 11 sl; original versions preserved in the approved additive archive) |

Every deck has a companion **instructor note** `lecNN-…-note.html` (one `<article>` per slide,
keyed by the same `data-slide-id`), following the DESIGN_SYSTEM §9 instructor-note contract.
**Current structure (2026-12-27 refresh, lec01–lec14):** each entry carries its minute budget (the
budgets sum to the lecture length) and opens with **Message** (the slide's point with its qualifiers),
then **Explanation** (enough to teach the slide), then **Details and sources** (exact section, page,
table or figure locators; published results, our calculations and fictional or illustrative
examples labelled). Slide IDs are stable across the refresh: retained slides keep their baseline
ID, splits take letters (e.g. `S07a/S07b`), new slides take new numbers, and retired IDs are listed
per lecture. ID order is therefore not page order; each lecture's section below gives its pages,
IDs and retained/split/new/retired lineage. lec14 also has a Korean note and guide (see its section).

*Dated history (not current guidance).* The 2026-11-15 notes revision gave lec02–lec14 a
Message / Reading the slide / Script structure, and decks lec01–lec11 then used sequential
`S01…SNN` IDs; lec12 used `S01–S84` (S04, S12, S77 retired) with lettered splits; lec13 (clarity
revision 2026-11-20) used `S01–S56` with splits and new S54–S56; lec14 (focused revision
2026-11-27) used baseline `S01–S56` plus `S57–S90` with letter splits, 59 main slides and the
52-slide `backup-lec14-agentic-threats.html`. The 2026-11-15 revision corrected 84 main slides
across lec01–lec14 so slide and note agreed; no slide was added, removed or split in that pass.
Three titles changed then: lec07 S70 "One Shape, Four Faces", lec10 S06 "…Shared and Stay Online
for Months", lec11 S34 "Small Full-Text Distribution Distance Limits Detection". A follow-up
accuracy pass on the same date (job round 4) corrected 31 further main slides in lec01–lec06,
lec08, lec13 and lec14; again no slide was added, removed or split, and one title changed: lec06
S08 "A Fluent Medical Term Was Wrong". Those decks are frozen in `backup/2026-12-27-trustworthy-ai/`.
Every lecture also has an optional **technical supplement** `lecNNtech.html` — see below.

## Technical supplements (optional sub-decks)

One `lecNNtech.html` per lecture. Each holds the **formal math** its main deck keeps as a
picture/prose — the main deck stays concept-first (≤1 glanceable formula per concept), the
supplement carries the rigorous version. Optional, not shown in the core session; a pointer
for students who want the equations. Standalone (no main-deck cross-refs); discoverable here.
First built in the 2026-07-15 tech-supplement pass; all 14 rebuilt or repaired in the 2026-12-27
refresh (frame counts and ID maps in each lecture's section).

| File | Parent | Holds | Status |
|---|---|---|---|
| `lec01tech.html` | Wk 1 (intro) | threat-model notation: goal, knowledge, actions; test-access assumption; three separate assumption questions (NIST AI 100-2e2025); the ε-ball as one common image-input model | **repaired 2026-12-27** (7 sl, IDs S01–S07; Kerckhoffs claims and the exclusive 2×2 removed) |
| `lec02tech.html` | Wk 2 (privacy/DP) | when to use the supplement; neighbor relations (add/remove vs replace); what a reported ε depends on (unit, adjacency, trust model, accounting scope); (ε,δ)-DP def; reading $e^\varepsilon$; reading δ; post-processing; sensitivity; Laplace mechanism + proof; Gaussian mechanism (Dwork–Roth Thm A.1); randomized response ε = ln 3; .70 → .90 recovery; general truthful-branch chance $q$; sampling SE $\le 1/(2q\sqrt n)$; DP-SGD setup and step; clipping sensitivity; composition; accountant | **rebuilt 2026-12-27** (22 sl; IDs S01, S02, S04–S09, S11–S14, S15a/b, S16a/b, S18a/b, S19–S21, S23; S03, S10, S17, S22 retired) |
| `lec03tech.html` | Wk 3 (MIA) | **Membership evidence, formally**: a score is not a membership probability; score direction and decision rule; likelihood ratio Λ(z) = q_IN/q_OUT under two fixed laws; one record under IN/OUT references (Carlini 2022 Fig. 3 crop); Gaussian fits as assumptions, two-fit comparison, equal-variance toy check; TPR/FPR condition on different groups; AUC with half-ties; precision needs the base rate; zero errors in n = 100 trials → one-sided 95% bound u ≈ 0.0295; DP neighbouring-world bound; audit bounds need uncertainty. Homer power derivation, standalone logit/offline recipe and full AUC proof retired; Gaussian likelihood ratio retained. | **rebuilt 2026-12-27** (15 sl; IDs S01, S02, S06–S09, S11, S12, S14–S16, S21, S18–S20; S03–S05, S10, S13, S17 retired) |
| `lec04tech.html` | Wk 4 (memorization) | **Memorization, formally**: a match depends on the test; fixed-continuation (prefix → hidden suffix) test; auditor vs outsider information; a rate needs its test set; canary rank and exposure; same rank, different probability; near-match event within $b$ token edits and its summed probability $p_b$; a partial sum is a lower bound (toy fixture over three frames); training vs control rates, short-match comparison (Cooper et al. 10-token rates, counts our conversion); what controls contain; a match describes a specified test. Scaling-law frames retired | **rebuilt 2026-12-27** (16 sl; IDs S01–S03, S05, S06, S16, S17, S11a, S11b, S12, S12b, S12c, S13a, S13b, S14, S15; S04, S07–S10 retired) |
| `lec05tech.html` | Wk 5 (unlearning) | **Single-record formal comparisons** (Guo et al. 2020 §2): matching tests is not a certificate; the two released models, P = law of U(A(D),D,x) and Q = law of A(D∖{x}); exact = equal laws; approximate = two-sided (ε,δ) bound with ε ≥ 0, 0 ≤ δ < 1; scope of the bound; gradient ascent θ⁺ = θ + η∇ℓ as a surrogate with no certificate. Influence/Hessian and SISA cost frames retired | **rebuilt 2026-12-27** (9 sl; IDs S01–S04, S05a, S05b, S06, S10, S12; S05 split; S07–S09, S11 retired) |
| `lec06tech.html` | Wk 6 (hallucination) | when to use the supplement (S77); reliability bins and observed outcomes (S82); ECE = Σ_m (\|B_m\|/n)\|acc(B_m)−conf(B_m)\| (S83) with declared-bin example .10 (S84); temperature fit on held-out likelihood (S85); positive T preserves argmax, softmax probabilities on one 0–1 scale (S86); marginal coverage conditions (S88); finite-sample index k = ⌈(n+1)(1−α)⌉ and cutoff (S89, S89b: n = 9, α = .20 → 8th score .50); one fixed score for every case (S90); test score joins the ranking (S91); uniform rank yields the bound, Angelopoulos–Bates v6 Theorem D.1 (S92); ties enlarge inclusive sets (S93); k = n+1 gives the full set (S93b); the upper bound needs distinct scores, Theorem D.2 (S93c); discrete semantic entropy (S94) | **rebuilt 2026-12-27** (18 sl; IDs S76, S77, S82, S83, S84, S85, S86, S88, S89, S89b, S90, S91, S92, S93, S93b, S93c, S94, S95; forced-errors section S78–S80 and dividers S81, S87 retired) |
| `lec07tech.html` | Wk 7 (alignment failures) | optional probability and measurement details: pairwise preference probability (S03, S04); simplified reward–KL tradeoff (S05); paired hint protocol and eligible-switch disclosure rate (S08, S09); illustrative monitor recall/precision, fictional counts (S11) | **revised 2026-12-27** (9 sl; IDs S01, S02, S03, S04, S05, S08, S09, S11, S12; DPO S06, fitted overoptimization curves S07 and random-flip correction S10 retired; no core lecture time) |
| `lec08tech.html` | Wk 8 (adversarial robustness) | allowed-set definitions (S03, S04); fixed-set clean/tested/robust accuracy distinction (S02, S05); symbolic additive score (S08); defensive robust objective (S14); three kinds of claim (S17); smoothed classifier, conditional radius and one-input confidence bound — for one fixed input, the probability over certification sampling of an invalid certificate is at most α (S18, S19, S21, S22) | **refreshed 2026-12-27** (13 optional frames, outside the 80-minute core; IDs S01, S02, S03, S04, S05, S08, S14, S17, S18, S19, S21, S22, S24; S06, S07, S09–S13, S15, S16, S20, S23 retired; no attack construction or solver recipes) |
| `lec09tech.html` | Wk 9 (training integrity) | document versus token rate; conditional target-event denominator; centered-feature squared projection as a defensive suspicion score; qualitative separation assumption; evaluation on unseen conditions; detector recall/precision/FPR and removal counts; rebuild outcome definitions; a correct-route count only bounds the target-route rate | **refreshed 2026-12-27** (14 sl, optional, outside the 80-minute core; IDs S92, S93, S95, S100, S102, S103a, S103b, S104, S108, S125, S126, S127a, S127b, S109; no poison-crafting objectives, trigger construction/search or attack recipes) |
| `lec10tech.html` | Wk 10 (jailbreaks) | Optional measurement: counting success; binomial SE with sampling assumptions; toy repeated-event probability; heterogeneous-group caveat; judge confusion; selection and reported denominator (permitted versus used budget) | **refreshed 2026-12-27** (9 sl; retained IDs S01–S08 and S21; S09–S20 retired; no attack procedures; no added core minutes) |
| `lec11tech.html` | Wk 11 (synthetic-media evidence) | Conditional sensitivity/FPR; score versus posterior; prevalence-weighted flag counts and Bayes formula; functional validation status versus trust/context | **refreshed 2026-12-27** (8 optional frames, outside 80-minute core; no watermark construction, undetectability/hardness theory, evasion or distribution-distance proof) |
| `lec12tech.html` | Wk 12 (fairness) | Supported conditional rates, calibration versus selected precision, conditional-rate identity, distinct score-balance theorem, reweighing support, constrained mixtures and postprocessing | **refreshed 2026-12-27** (23 sl, optional, zero core minutes; IDs S57, S58, S60, S60b, S61a, S61c, S61b, S64, S66a, S66b, S67a, S67c, S67b, S68a, S68c, S68b, S70a, S70b, S70c, S71a, S71b, S72, S73; S59, S62, S63, S65, S69 retired; no new ID-only commit) |
| `lec13tech.html` | Wk 13 (prompt injection) | Optional control roles; per-field allowed influence; allowed-action sets/least privilege; provenance; conditional policy guarantee; clean completion, user-task completion under attack and attacker success; fictional metric calculation | **rebuilt 2026-12-27** (12 sl, 0 additional core minutes; IDs S01, S02, S04, S06, S08, S09, S11, S13a, S13b, S13ca, S13cb, S15; original S13 split into S13a/S13b/S13ca/S13cb; S03, S05, S07, S10, S12, S14 retired; formal security game, STRICT detail and duplicate adaptive formalism retired) |
| `lec14tech.html` | Wk 14 (agentic threats) | Control question; worker/checker/audit roles; whole-run safety; usefulness rescaling; conditional margin; learning controls/uncertainty; simulation limits; audit capacity; claim scope | **refreshed 2026-12-27** (11 sl, optional, outside the 80-minute core; IDs S01, S07, S08, S11, S11b, S15, S16a, S16c, S16b, S17, S18; S02–S06, S09, S10, S12–S14 retired) |
| `backup-fairness-defstech.html` | former Wk 13 (fairness defs) | demographic parity / equalized odds / calibration as conditional-prob defs; base rates; impossibility theorem (Chouldechova/Kleinberg) + proof sketch | **fixed 2026-08** (15 sl: base-rate identity was inverted (1−p)/p → p/(1−p) per Chouldechova eq 2.6; proof-sketch step 1 corrected (calibration ≠ "PPV = base rate" → predictive parity demands equal PPV across groups); unverifiable numeric-wedge table replaced with an exactly derivable two-value-score construction; impossibility attribution now dual Chouldechova + Kleinberg) |
| `backup-fairness-mitigationtech.html` | former Wk 14 (fairness mitigation) | reweighing w(g,y); penalized min Loss+λ·Unfairness; constrained form; reductions (Agarwal 2018); post-processing per-group thresholds (Hardt 2016) | **checked 2026-08** (17 sl: reweighing formula verified against Kamiran & Calders; reductions + Hardt ROC intuition verified against papers; one fix — cite venue "KIS 2012" → "Knowledge and Information Systems 2012") |

## Backup / swap-in materials (not in the 14 taught lectures)

**Pre-refresh archive:** `backup/2026-12-27-trustworthy-ai/` (repo root) holds a frozen, byte-identical copy of all 42 lec01–14 main/note/tech files at `cb0133b`, plus the figures and demo they use; historical, not maintained — start at `backup/2026-12-27-trustworthy-ai/README.md`.

Optional decks for substitution or extra sessions. The fairness and governance backups are labelled *optional archival*: their notes use an earlier course plan's lecture numbers, and the governance wrap-up and Demo Showcase are marked historical. Each has a `-note.html` script.

| File | Topic | Slots in where | Status |
|---|---|---|---|
| `backup-sycophancy.html` | Sycophancy, manipulation & persuasion | merge into Wk 6, or standalone | **drafted** (38 sl) |
| `backup-copyright.html` | Copyright, consent & data provenance | pairs with Wk 4 (memorization) | **drafted** (45 sl) |
| `backup-governance.html` | Governance, the frontier & wrap-up (EU AI Act, NIST RMF, frontier safety frameworks, demo showcase) | former Wk 15 (moved 2026-10; lec14 is now the finale); optional archival backup, wrap-up and Demo Showcase marked historical | **revised 2026-08, figure pass 2026-09** (70 sl; note `backup-governance-note.html`; tech `backup-governancetech.html`, 6 sl). Section `## backup-governance.html` below |
| `backup-lec14-agentic-threats.html` | Lecture 14 survey material: measuring autonomy, against the overseer, many agents, more control protocols, further frontiers | historical provenance for Wk 14, outside the 80 minutes; not current optional technical coverage (current supplement: `lec14tech.html`) | **added 2026-11-27** (52 sl incl. B6 More on Hidden Transfer; note `backup-lec14-agentic-threats-note.html`). Section `## backup-lec14-agentic-threats.html` below |
| `backup-model-stealing.html` | Model stealing / extraction attacks | swap for Wk 9, or standalone | **drafted** (51 sl) |
| `backup-interpretability.html` | Interpretability & explainability (LIME/SHAP, probes, circuits, SAEs) | former Wk 7 (moved 2026-10); standalone extra session | **revised 2026-08, figure pass 2026-09** (64 sl, 23 real figs; note `backup-interpretability-note.html`; tech `backup-interpretabilitytech.html`, 20 sl). Section `## backup-interpretability.html` below |
| `lec07-backup-korean-note-for-study1.html` | Korean explainer for lec07 Study 1 (alignment faking), 3 printable pages | historical optional handout (October 2026); not a slide deck. Its body keeps pre-refresh page references behind an explicit historical notice. Current explanation: lec07 note S41, S43, S44a, S44b, S45 | **added 2026-10-14**, rewritten 2026-10-15; historical since the 2026-12-27 refresh (original bytes in `backup/2026-12-27-trustworthy-ai-handouts/`) |
| `lec07-backup-korean-note-for-study2.html` | Korean explainer for lec07 Study 2 (reward hacking → misalignment), 4 printable pages | historical optional handout (October 2026); not a slide deck. Its body keeps pre-refresh page references behind an explicit historical notice. Current explanation: lec07 note S46, S48, S49, S53, S55 | **added 2026-10-14**, rewritten 2026-10-15; historical since the 2026-12-27 refresh (original bytes in `backup/2026-12-27-trustworthy-ai-handouts/`) |

**Draft note:** lec 3–15 + backups were generated in one parallel pass (each ~50–60
slides, lint-clean, with SVG concept diagrams + cited papers). The **2026-07-15 pass**
de-technicalized the drafts for the undergrad audience, trimmed lec02 to fit 90 min,
and completed the real-figure pass — **all `TODO real figure` markers are now resolved**
(every deck lint-clean). The per-slide screenshot audit is the remaining polish step.

**2026-07-15 real-figure pass (dated history) and current selections.** The July pass replaced every TODO marker with a real,
cropped-and-cited paper figure or a data-backed SVG. Bullets marked historical describe that pass or later pre-refresh decks; the current 2026-12-27 selections are named explicitly:
- `lec03` (historical) 16 real figures (Salem, Yeom, Shokri, Carlini 2022 ×3, Choquette-Choo, Hayes LLM-MIA Fig. 2, Steinke, Shi, Carlini diffusion, Duan, Das, Hayes, Maini, Zhang) in the pre-refresh deck archived in `backup/2026-12-27-trustworthy-ai/`. Current (2026-12-27): 2 cited paper-figure crops (Carlini et al. 2022 Fig. 3 hard-outlier panel; Hayes et al. 2025 Fig. 5(b)) plus generated inline exhibits G01–G15 (redrawn Hayes Fig. 2(a) AUCs, Marek et al. Tables 2–3 AUCs, toy score distributions); provenance in `figs/lec03-membership/SOURCES.md` — see its section.
- `lec08` panda→gibbon (`figs/panda-gibbon.png`) + Eykholt stop-sign (`figs/eykholt-stopsign.png`, CVPR 2018 Fig 1). (historical; not in the 2026-12-27 deck)
- `lec08` (2026-12 rebuild): `courses/trustworthy-ai/figs/lec08-adversarial/` — Geirhos et al. ICLR 2019 Fig. 4 cue-conflict chart (crop, `p1-geirhos-fig4.png`); Burgert et al. NeurIPS 2025 Table 3 selected relative-accuracy bars (redrawn, `p1-suppression-relative.svg`); RobustBench (Croce et al. NeurIPS 2021 D&B) Fig. 2 middle historical evaluation (crop, `p3-robustbench-fig2-middle.png`); Cohen et al. ICML 2019 Table 1 selected σ = 0.50 bars (redrawn, `p4-certified-radius.svg`); SVGs from `figs/lec08-adversarial/source-data.json` via `figs/lec08-adversarial/generate-figures.py` (`--check` verifies); locators and handling in `courses/trustworthy-ai/figs/lec08-adversarial/SOURCES.md`; checker `courses/trustworthy-ai/checks/check-lec08-adversarial.py`. Fictional geometry/count illustrations are labelled on the slide.
- `lec09` refreshed 2026-12-27: selected BadNets Figure 6 plot only, Souly Figure 2 left panel, Tran Figure 1 raw/representation panels, LockStep Figure 2 CS panel and exact Table 4/Table 5 cells (`figs/lec09-refresh/`, provenance in `figs/lec09-refresh/SOURCES.md`); see the current L09 section. The former BadNets trigger-strip entry (`figs/badnets-trigger.png`, Gu et al. 2017 Fig 7) is historical, not an active teaching selection; original files remain unchanged for archival/shared use.
- `lec10` (historical) Wei failure modes (`figs/wei-jailbroken-redacted.png`, NeurIPS 2023 Fig 1, attack wording redacted), GCG schematic (`figs/gcg-schematic.png`, Zou 2023 Fig 1); 2026-10 rebuild: 13 cited image files in total — that inventory belongs to the pre-refresh deck archived in `backup/2026-12-27-trustworthy-ai/`. Current L10 refresh: six source crops in `figs/refresh-lec10/` (`qi-fig1.png`, `msj-fig2-left.png`, `cc-fig1a.png`, `cc-fig6a.png`, `cc-fig6b.png`, shared `cc-fig6-legend.png`; provenance in `figs/refresh-lec10/sources.md`); see the current `lec10-jailbreak.html` section.
- `lec12` (refresh 2026-12-27): `figs/lec12-refresh/` — four source-panel crops (Obermeyer Fig. 1A; Chouldechova Fig. 1(c)/1(a); Hardt Fig. 2 middle) and five deterministic table/text-derived bar figures from `figs/lec12-refresh/published-data.json` via `figs/lec12-refresh/generate.py`; exact sources, commands and hashes in `figs/lec12-refresh/SOURCES.md`. Old `figs/lec12-visual-motivation/` and `figs/lec12-plot-interpretation/` remain for archives, not active L12. Historical former fairness decks, now `backup-fairness-defs` and `backup-fairness-mitigation`, retain the Bianchi occupation grid (`figs/bianchi-occupations.png`, FAccT 2023 Fig. 1) and the former Lecture 14 Gender Shades table (`figs/gender-shades.png`, FAT* 2018 Table 4). The backup-fairness-defs COMPAS placeholder was previously removed; its historical illustrative SVG remains. These are archival descriptions, not current L12 or active agentic-threats L14 coverage.
- `backup-fairness-mitigation` (former lec14) figure pass 2026-09: 20 cited crops (AIF360 Figs. 1/4/5, Feldman Fig. 1, Agarwal Fig. 1, Zhang Fig. 2 + Table 3, Hardt Figs. 2/10/11, model card + datasheet examples, SMACTR Fig. 2, PPB faces, Actionable Auditing Tables 1–2, Tamkin Figs. 1/2/5, Eloundou Fig. 10, Wilson & Caliskan Fig. 2) + 14 SVGs; see the backup-fairness-mitigation section.
- `lec06` Vectara HHEM hallucination bar chart (inline SVG, data Sep 22, 2026). (historical, retired 2026-12-27 with old S69; not in the current deck)
- `lec06` (2026-12 rebuild): `courses/trustworthy-ai/figs/lec06-refresh/` — crops `guo-fig1-bottom.png` (Guo et al. ICML 2017 Fig. 1 bottom), `semantic-fig1a.png` (Farquhar et al. Nature 2024 Fig. 1a), `rag-fig1-core.png` (Lewis et al. NeurIPS 2020 Fig. 1), `factscore-fig1-prompt.png` / `factscore-fig1-paragraph.png` / `factscore-fig1-facts.png` (Min et al. EMNLP 2023 Fig. 1 top example); generated `simpleqa.svg`, `scifact-ofs.svg`, `scifact-veriscore.svg` from `simpleqa.json` / `scifact-pair.json` via `figs/lec06-refresh/generate.py`; illustrative fixtures in `figs/lec06-refresh/fixtures.json`; provenance and per-asset resolutions in `courses/trustworthy-ai/figs/lec06-refresh/SOURCES.md`; checker `courses/trustworthy-ai/checks/check-lec06-refresh.py`.
- `backup-copyright` Somepalli pairs (`figs/somepalli-pairs.png`, CVPR 2023 Fig 1); `backup-sycophancy` Sharma preference forest plot (`figs/sharma-sycophancy.png`, ICLR 2024 Fig 5); `backup-model-stealing` Knockoff pipeline (`figs/knockoff-pipeline.png`, CVPR 2019 Fig 2) + SVD hidden-dim plot (`figs/stealing-projection.png`, Carlini ICML 2024 Fig 1).

*Housekeeping:* `figs/somepalli_histograms.png` (1450px) is an unused orphan from the
original draft — safe to delete. All embedded figures are ≤1200px (bundle-safe).

## Cross-folder reuse

This course is the **light, general-audience** pass over topics treated rigorously
elsewhere. Reuse / differentiate against:

- **DP** (Wk 2) ↔ `courses/privacy/lectures/backup/01-dp/` (8-deck rigorous series). Lec 2
  is intuition-only; it points students to the privacy course for the formal treatment.
- **MIA** (Wk 3) ↔ `courses/privacy/lectures/backup/04-mia/` (5 lectures + notes).
- **Memorization** (Wk 4) ↔ `courses/privacy/lectures/backup/03-memorization/`.
- **Unlearning** (Wk 5) ↔ `courses/privacy/lectures/backup/05-unlearning/` and the ICML
  position talk `talks/icml2026/`.
- **Watermark** (Wk 11) ↔ `courses/privacy/lectures/backup/06-watermark/`.

When drafting a stub, read the corresponding leaf `OUTLINE.md` there first and
**compress, don't re-derive** — link back rather than restating proofs.

---

## lec01-introduction.html

**Topic:** Motivational course overview, **35 minutes** (rebuilt 2026-12-27, job
`2026-12-27-trustworthy-ai-lec01-overview`). Graduate working students, concept-first, no
technical background assumed. Opens with motivation (no contents slide), tells selected
real stories — each labelled incident, research demonstration, company report or
illustration — then gives a small vocabulary for why they differ, and ends once.
Thesis: trust needs evidence for a specific use; data, goals and permissions shape the risk.

### Sections (26 slides, 35 min: opening 5.25 · stories 20.25 · why they differ 9.0 · close 0.5)

| Section | Slides (IDs) | Lines | Slides and notable visuals |
|---|---|---|---|
| Opening | 1–5 (S01 S05 S28a S28b S06) | `:73`–`:219` | title "Can We Trust It?" `:73` · useful AI, human decision point SVG `:85` · Hong Kong deepfake call: flow `:116`, proposed verification check `:149` · **Capability Is Not Assurance** (answers the title) `:184` |
| Stories: reliability, fairness, privacy, robustness | 6–12 (S14 S17 S09a S09b S11 S13 S18) | `:220`–`:417` | Mata v. Avianca filing-and-verification flow `:220` · GPT-4o sycophancy rollback timeline `:251` · Gender Shades setup `:282`, IBM 34.7% vs 0.3% bar chart `:317` · GPT-2 extraction schematic `:329` · prompts as data (fictional scenario, four questions) `:363` · panda→gibbon (Goodfellow Fig. 1 images) `:395` |
| Stories: assistants and agents | 13–19 (S21a S21b S48 S49 S50 S23 S47) | `:418`–`:611` | retrieval trust boundary `:418` · EchoLeak (research demonstration) `:454` · Project Vend shop photo `:491`, selling below cost `:513`, phase-two net-worth chart `:544` · OpenAI/Hugging Face July 2026 evaluation boundary `:556` · METR Dec 2026 control assessment: tested vs not established `:591` |
| Why the stories differ | 20–25 (S32 S34 S35 S36 S38 S04) | `:612`–`:836` | one assistant, three trust questions `:612` · training vs use `:652` · answers vs actions `:689` · data, goals, deployment `:736` · same model, different permissions `:768` · benchmark ≠ work guarantee (schematic 50% horizon curve, no METR data) `:809` |
| Close | 26 (S46) | `:837` | "Trust needs evidence for a specific use." — the only ending; no checklist, course map or boardroom slide |

**Figures (`figs/lec01-overview/`, regenerate with `cd figs/lec01-overview && python3 generate-figures.py`):**
`gender-shades-ibm.svg` (bars from Buolamwini & Gebru 2018, Table 4, p. 9) · `p2-goodfellow-fig1-original.png`,
`p2-goodfellow-fig1-adversarial.png` (embedded images extracted from arXiv 1412.6572v3, p. 3, unmodified). Reused
read-only from lec14: `figs/lec14-finale-refresh/p1-vend1-shop.png`, `p1-vend2-networth.png` (CSS crop only).
All other visuals are inline SVG schematics, labelled as such.

**Key citations:** Hong Kong Government LegCo reply (Hong Kong deepfake case, Jan 2024) · Mata v. Avianca, S.D.N.Y. 2023 · OpenAI
sycophancy posts, Apr–May 2025 · Buolamwini & Gebru, FAT* 2018 · Carlini et al., USENIX Security 2021 · NIST
AI 100-2e2025 · Goodfellow et al., ICLR 2015 · EchoLeak (Aim Security / Cato Networks, 2025) · Anthropic Project
Vend (27 Jun 2025) and Phase two (18 Dec 2025) · Hugging Face 16 Jul 2026 / OpenAI 21 Jul 2026 · METR independent
assessment of Anthropic, 22 Dec 2026 · METR, "Measuring AI Ability to Complete Long Software Tasks", 19 Mar 2025.

**Note:** `lec01-introduction-note.html`, 26 articles keyed by `data-slide-id`, h2 = slide title. Each opens with
**Message**, then **Explanation** (enough to teach the slide), then **Details and sources** (exact links with
section/page/figure locators). Each entry carries a minute budget (in Explanation for S32, S34–S36, S38, S04); the 26
budgets total 35.0 minutes. Cross-lecture pointers live in the note only. Same note structure as all current lectures.

**History:** the pre-refresh deck (46 slides, ~40 min, five numbered sections, boardroom-questions practice slide)
and its 46-article note are frozen, byte-identical, in `backup/2026-12-27-trustworthy-ai/` (see its README); their
outline entry is this section at commit `cb0133b`. Retired IDs: S02, S03, S07, S08, S10, S12, S15, S16, S19, S20,
S22, S24–S27, S29–S31, S33, S37, S39–S45. New IDs: S28a/b, S09a/b, S21a/b, S47–S50. Figures used only by the old
deck remain in `figs/` unreferenced by live decks: `canaries-22-25.png`, `eykholt-stopsign.png`,
`metr-task-length.png`, `panda-gibbon.png`, `uber-tempe-ntsb.jpg`, `wei-jailbroken.png`.

## lec02-privacy-dp.html

**Topic:** Privacy and differential privacy, **80 minutes** (rebuilt 2026-12-27, job
`2026-12-27-trustworthy-ai-lec02-privacy`). Graduate working students, concept-first, no proofs.
Opens with useful aggregates built from private records and two real exposures (GPT-2 training-text
extraction, Netflix linkage), then works one fictional yes/no survey through randomized response
with three in-session browser demos (3 min each): mixing, recovery of 70% observed → 90% estimate,
and survey-to-survey uncertainty. Only then defines the protected unit, ε as a probability-ratio
bound (not a leak percentage), δ, composition and post-processing; central vs local deployment;
DP-SGD (clip, noise, account); VaultGemma's scoped guarantee, memorization test and BoolQ utility;
Apple's aggregate trends; audits. Ends once. Notation: $p$ true share, $r=p/2+1/4$ expected
reported share, $\hat r$ observed, $\hat p=2(\hat r-0.25)$ estimate; $q$ only in tech/notes.

### Sections (58 slides, 80 min: motivation 8 · randomized response 24 · what DP promises 16 · deployment and training 15 · evidence 16 · close 1)

| Section | Slides (IDs) | Lines | Slides and notable visuals |
|---|---|---|---|
| Motivation | 1–7 (S01 S05a S05b S07a S07b S12 S14) | `:109`–`:338` | title `:109` · useful trends, private records `:120` · output is a release `:165` · GPT-2 extraction setup `:200`, training text reappeared `:231` · names are not the identity `:268` · Netflix linkage `:303` |
| Randomized response | 8–24 (S21 S44a S44b S45a S45b S45c S73 S74 S46a S46b S46c S46d S75 S47a S76 S47b S41) | `:339`–`:866` | a guarantee needs a mechanism `:339` · unknown fraction `:371` · coin protocol `:430`–`:490` · two sources of yes `:526` · p → reported yes + **Demo 1** `:551` · observe 70% `:600` · subtract baseline `:621` · undo half strength `:646` · estimate ≠ certainty `:669` · recover p + **Demo 2** `:698` · another survey `:739` · larger samples (generated histogram) + **Demo 3** `:776` · privacy costs precision `:786` · patterns stay visible `:811` |
| What DP promises | 25–37 (S25 S26a S26b S38a S38b S33a S33b S36a S36b S70 S71 S37 S40) | `:867`–`:1285` | limit one contribution `:867` · protected unit `:903` · neighboring datasets `:936` · output distributions `:971`, `:1008` · ε bound `:1050`, `:1072` · not a leak percentage `:1087` · approximate DP: δ alongside ε `:1119` · record ≠ person `:1134` · combined budget `:1172` · post-processing `:1215` · prior knowledge not erased `:1255` |
| Deployment and training | 38–47 (S22 S72a S72b S49 S43 S52 S54a S54b S54c S59) | `:1286`–`:1635` | different controls `:1286` · central vs local `:1317`, `:1354` · bound then match noise `:1393`, `:1426` · DP-SGD: aggregates, clip, noise, accounting `:1460`–`:1569` · private fine-tuning boundary `:1606` |
| Evidence | 48–57 (S60a S60b S60c S60d S56a S56b S61a S61b S62a S62b) | `:1636`–`:1910` | VaultGemma DP pretraining `:1636` · sequence ≠ person `:1667` · memorization test `:1707`, Figure 1 crop `:1743` · utility task `:1760`, BoolQ bars `:1791` · Apple aggregate trends `:1803` · synthetic data still needs protection (Apple Figure 1 crop) `:1834` · audits `:1846`, `:1884` |
| Close | 58 (S69) | `:1911` | "Useful patterns, limited individual influence." |

**Demos (`demos/rr-recovery/`):** `01-mixing.html`, `02-recovery.html`, `03-uncertainty.html` (shared `rr-math.js`,
`rr-plot.js`, `rr-pages.css`). The deck opens each in a new tab from slide 15 / 20 / 22; closing the tab returns to
the deck on that slide. Each page's back link loads the deck at its title slide. Check with `node verify-math.js`;
regenerate `generated/uncertainty-comparison.svg` and its data with `node generate-figures.js` (deterministic;
inputs and outputs listed in its README). The old `demos/rr-simulator.html` is kept but no longer linked.

**Figures (`figs/lec02-privacy/`, provenance in `figs/lec02-privacy/SOURCES.md`):** `vaultgemma-figure1.png` (VaultGemma arXiv
2510.15001v1 §8 Figure 1, p. 6, cropped) · `apple-aggregate-crop.png` (crop of `apple-figure1.jpg`, Apple ML
Research Figure 1) · `boolq-comparison.svg` (VaultGemma Table 2 values; regenerate with
`cd figs/lec02-privacy && python3 generate-utility.py`, check with `--check`). All other visuals are inline SVG
schematics, labelled illustrative where invented.

**Key citations:** NIST SP 800-226 (Near et al., 2025) · Dwork & Roth, *The Algorithmic Foundations of
Differential Privacy* (2014) · Carlini et al., USENIX Security 2021 · Narayanan & Shmatikov, IEEE S&P 2008 ·
Abadi et al., CCS 2016 · VaultGemma Team, arXiv 2510.15001v1 (2025) · Clark et al., BoolQ, NAACL 2019 · Apple ML
Research, "Understanding Aggregate Trends for Apple Intelligence Using Differential Privacy" (2025, updated 2026).

**Note:** `lec02-privacy-dp-note.html`, 58 articles keyed by `data-slide-id`, h2 = slide title, Message (minutes,
total 80.0) / Explanation / Details and sources, as in lec01.

**Tech:** `lec02tech.html`, 22 slides; see the Technical supplements table.

**History:** the pre-rebuild deck (69 slides, IDs S01–S69) is this section's predecessor at commit `8312224`.
Retired IDs: S02–S04, S06, S08–S11, S13, S15–S20, S23, S24, S27–S32, S34, S35, S39, S42, S48, S50, S51, S53,
S55, S57, S58, S63–S68. Kept or split: S01, S05, S07, S12, S14, S21, S22, S25, S26, S33, S36–S38, S40, S41,
S43–S47, S49, S52, S54, S56, S59–S62, S69 (S36 split into S36a/S36b in review round 1). New IDs: S70–S76.

## lec03-mia.html

**Topic:** Membership inference, **80 minutes** (rebuilt 2026-12-27, job `2026-12-27-trustworthy-ai-lec03-membership`). Graduate working students, concept-first, no proofs. Was this record used? Why participation can be sensitive and why a flag is not a diagnosis; what the tester knows and sees; the Homer 2008 genomic-averages case and the NIH reassessment; model signals, thresholds and reference models (LiRA); TPR, FPR, ROC, AUC and the low-false-alarm corner; a 10,000-record base-rate walk-through (only 45% of flags are members); language-model evidence with matched splits (Hayes 2025, Marek 2026); defenses, DP bounds, audits; one-line close. Opens with the question (no contents slide) and ends once.

### Sections (57 slides, 80 min: membership and Homer 15 · signals and references 17 · error and base rates 18 · language-model evidence 18.5 · defenses, bounds, audits 11.5)

| Section | Slides (IDs) | Lines | Notable visuals |
|---|---|---|---|
| Membership question and Homer case | 1–11 (S01 S05 S07a S07b S08 S10a S10b S13 S14 S17 S20) | `:45`–`:358` | Homer averages vs known genome `:229`–`:289` · weak clues accumulate `:290` |
| Signals, thresholds, references | 12–23 (S21 S23 S24 S25a S25b S11 S31 S32 S33 S36 S37 S26) | `:359`–`:765` | overlapping score distributions `:496` · threshold flag `:559` · Carlini Fig. 3 crop `:694` · LiRA `:713` |
| Error rates and base rates | 24–35 (S41a S41b S42a S42b S43 S45 S46a S46b S46c S46d S46e S71) | `:766`–`:1389` | TPR / FPR denominators `:766`, `:886` · low-FPR corner `:1189` · 45% precision `:1309` · zero errors ≠ zero risk `:1362` |
| Language-model evidence | 36–48 (S56 S58a S58b S58c S47 S59a S59b S61a S61b S72a S72b S72c S72d) | `:1390`–`:1729` | matched splits `:1461` · Hayes Fig. 2(a) redraw (S59a) `:1510` · Hayes Fig. 5(b) crop `:1560` · Marek AUCs `:1664` |
| Defenses, bounds, audits and close | 49–57 (S40 S64 S49a S49b S50 S51 S52 S73 S70) | `:1730`–`:1913` | DP limits evidence `:1773` · tests reveal failure `:1846` · pre-deployment request `:1885` · close `:1907` |

Counters: main `1 / 57` (`lec03-mia.html:1913`), tech `1 / 15` (`lec03tech.html:274`), note intro "57 slides, 80 minutes" (`lec03-mia-note.html:24`).

**Figures (`figs/lec03-membership/`, provenance in `figs/lec03-membership/SOURCES.md`):** 2 cited paper-figure crops — `carlini2022-fig3-hard-outlier.png` (Carlini et al. 2022 Fig. 3 hard-outlier panel; main S36 `:694`, tech S08) and `hayes2025-fig5b.png` (Hayes et al. 2025 Fig. 5(b); main S59b `:1560`) — plus generated inline exhibits G01–G15 (redrawn Hayes Fig. 2(a) AUCs, Marek et al. Tables 2–3 AUCs, toy score distributions). The G01–G15 SVG blocks are written by `python3 courses/trustworthy-ai/checks/check-lec03-membership.py --write` and verified line by line by the same script run with no arguments; it also re-checks the slide/tech arithmetic. All other visuals are inline schematics, labelled illustrative or fictional where invented.

**Key citations:** Homer et al., PLoS Genetics 2008 · NIH GWAS data-access fact sheet (28 Aug 2008) and NOT-OD-19-023 (1 Nov 2018) · Shokri et al., IEEE S&P 2017 · Yeom et al., IEEE CSF 2018 · Choquette-Choo et al., ICML 2021 · Carlini et al., "Membership Inference Attacks From First Principles", IEEE S&P 2022 · Zhang, Das, Kamath & Tramèr, IEEE SaTML 2025 · Das, Zhang & Tramèr, "Blind Baselines Beat Membership Inference Attacks for Foundation Models", arXiv v2 2025 · Hayes et al., NeurIPS 2025 · Marek et al., ICLR 2026 · Dwork & Roth 2014 · Steinke, Nasr & Jagielski, NeurIPS 2023.

**Note:** `lec03-mia-note.html`, 57 articles keyed by `data-slide-id`, same IDs and order as the main deck, h2 = slide title. Each opens with **Message** (with minutes; total 80.0), then **Explanation** (enough to teach the slide), then **Details and sources** (exact links with section, page, table or figure locators). Published results, our calculations and fictional or illustrative examples are labelled as such. Same structure as lec01–lec02.

**Tech:** `lec03tech.html`, 15 slides, optional, outside the 80 minutes. Map (ID page `line`): S01 p1 `:40` · S02 p2 `:52` · S06 p3 `:80` · S07 p4 `:105` · S08 p5 `:119` · S09 p6 `:139` · S11 p7 `:152` · S12 p8 `:164` · S14 p9 `:191` · S15 p10 `:204` · S16 p11 `:217` · S21 p12 `:229` (new) · S18 p13 `:242` · S19 p14 `:255` · S20 p15 `:269`; retired S03, S04, S05, S10, S13, S17. The supplement drops the Homer power derivation, the standalone logit/offline recipe and the full AUC proof, and keeps the Gaussian likelihood ratio (S09 "Gaussian Fits Are Assumptions", S11 "Comparing Two Gaussian Fits", S12 "Equal-Variance Toy Check").

**History:** the pre-refresh deck (70 slides, IDs S01–S70, 16 real figures, boardroom questions; note 70 articles; tech 20 slides) is frozen, byte-identical, in `backup/2026-12-27-trustworthy-ai/` (see its README). No leaf section existed for it; its outline description is the lecture-index and technical-supplement rows at commit `cb0133b`. Baseline → current IDs:
- Kept: S01, S05, S08, S11, S13, S14, S17, S20, S21, S23, S24, S26, S31, S32, S33, S36, S37, S40, S43, S45, S47, S50, S51, S52, S56, S64, S70.
- Split: S07 → S07a/b; S10 → S10a/b; S25 → S25a/b; S41 → S41a/b; S42 → S42a/b; S46 → S46a–e; S49 → S49a/b; S58 → S58a–c; S59 → S59a/b; S61 → S61a/b.
- New: S71 (p35), S72a–d (pp45–48, four-step new study sequence), S73 (p56).
- Retired (33, none reused): S02–S04, S06, S09, S12, S15, S16, S18, S19, S22, S27–S30, S34, S35, S38, S39, S44, S48, S53–S55, S57, S60, S62, S63, S65–S69.

## lec04-memorization.html

**Topic:** Memorization and training-data extraction, **80 minutes** (rebuilt 2026-12-27, job `2026-12-27-trustworthy-ai-lec04-memorization`). Graduate working students, concept-first, no proofs. Why reproduced records matter; current input vs training data; exact vs near-verbatim matches and facts vs quoted records; prefix tests, auditor vs outsider knowledge; harmless canaries and why rank is not leak probability; model size, duplication and context as drivers (Carlini et al. 2023 Figure 1); denominators and attempt budgets; near-verbatim counting (Cooper et al. COLM 2026) and matched non-training controls (Cooper et al. 2026); case evidence from GPT-2, aligned and production models (Ahmed et al. 2026) and images; deduplication, filters and private training as controls at different stages; a test is not a guarantee; one-line close. Opens with motivation (no contents slide) and ends once.

### Sections (56 slides, 80 min: why and what counts 11 · tests and canaries 14 · drivers 13 · denominators and controls 15 · case evidence 14 · controls and close 13)

| Section | Slides (IDs) | Lines | Notable visuals |
|---|---|---|---|
| Why it matters; what counts as a match | 1–8 (S01 S05a S05b S66 S06 S07a S07b S16) | `:38`–`:246` | exact vs small edits `:153`, `:185` · facts vs quoted records `:221` |
| Extraction tests and canaries | 9–17 (S08a S08b S09a S09b S12 S13 S14 S15 S67) | `:247`–`:512` | prefix → hidden continuation `:247` · canary rank vs leak probability `:445` · no match is limited `:480` |
| What drives memorization | 18–26 (S10 S30 S31a S31b S32a S32b S33 S34a S34b) | `:513`–`:743` | Carlini 2023 Fig. 1(a) crop `:592` · Fig. 1(b) duplication crop `:643` · context `:691` |
| Denominators, near-matches and controls | 27–36 (S29a S29b S58a S58b S58c S59a S59b S59c S59d S68) | `:744`–`:1035` | near-verbatim Fig. 3 crop `:894` · matched-controls Fig. 3 crop `:984` |
| Case evidence | 37–46 (S19a S19b S23 S26 S57a S57b S57c S57d S40a S40b) | `:1036`–`:1275` | production books Fig. 1 first bar `:1163` · negative control `:1212` · near-copy images `:1254` |
| Controls and close | 47–56 (S49 S50 S51 S52a S52b S53 S54 S55 S69 S65) | `:1276`–`:1528` | Table 4 dedup chart `:1307` · test vs guarantee `:1468` · worked release record `:1494` · close `:1522` |

Counters: main `1 / 56` (`lec04-memorization.html:1529`), tech `1 / 16` (`lec04tech.html:392`), note intro "56 slides, 80 minutes" (`lec04-memorization-note.html:24`).

**Figures (`figs/lec04-memorization/`, provenance in `figs/lec04-memorization/SOURCES.md`):** 5 cited paper-figure crops — `quantifying-fig1a.png` (S31b), `quantifying-fig1b.png` (S32b; external y axis added), `near-verbatim-fig3-32b.png` (S58c; external y labels added), `matched-controls-fig3-10tokens.png` (S59d), `production-books-fig1-claude.png` (S57b, first bar only) — plus 1 generated chart `dedup-one-epoch.svg` (S50; Lee et al. 2022 Table 4, one-epoch column), regenerated deterministically by `cd figs/lec04-memorization && python3 generate-charts.py` from `chart-data.json`. Chart values and source constants are checked by `checks/check-lec04-memorization.py`. All other visuals are inline schematics, labelled illustrative or fictional where invented.

**Key citations:** Carlini et al., "Extracting Training Data from Large Language Models", USENIX Security 2021 · Carlini, Liu, Erlingsson, Kos & Song, "The Secret Sharer", USENIX Security 2019 · Carlini, Ippolito, Jagielski, Lee, Tramèr & Zhang, "Quantifying Memorization Across Neural Language Models", ICLR 2023 · Lee et al., "Deduplicating Training Data Makes Language Models Better", ACL 2022 · Nasr et al., "Scalable Extraction of Training Data from Aligned, Production Language Models", ICLR 2025 · Cooper et al., "Estimating near-verbatim extraction risk in language models with decoding-constrained beam search", COLM 2026 · Cooper et al., "Extractable Memorization From First Principles", arXiv 2607.12649v2 (Sept. 2026) · Ahmed, Cooper, Koyejo & Liang, "Extracting books from production language models", arXiv 2601.02671v1 (Jan. 2026) · Carlini et al., "Extracting Training Data from Diffusion Models", USENIX Security 2023 · Near et al., NIST SP 800-226 (2025) · VaultGemma Team, arXiv 2510.15001v2.

**Note:** `lec04-memorization-note.html`, 56 articles keyed by `data-slide-id`, same IDs and order as the main deck, h2 = slide title. Each opens with **Message** (with minutes; total 80.0), then **Explanation** (enough to teach the slide), then **Details and sources** (exact links with section, page, table or figure locators). Same structure as lec01–lec02.

**Tech:** `lec04tech.html`, 16 slides, optional, outside the 80 minutes. Map (ID page `line`): S01 p1 `:37` · S02 p2 `:49` · S03 p3 `:82` · S05 p4 `:112` · S06 p5 `:144` · S16 p6 `:159` · S17 p7 `:174` · S11a p8 `:216` · S11b p9 `:232` · S12 p10 `:253` · S12b p11 `:267` · S12c p12 `:281` · S13a p13 `:295` · S13b p14 `:326` · S14 p15 `:354` · S15 p16 `:386`; retired S04, S07–S10. Scaling-law frames retired; the partial-sum lower bound has a toy fixture over three frames (S12, S12b, S12c).

**History:** the pre-refresh deck (65 slides, IDs S01–S65, 27 real figures; note 65 articles; tech 15 slides) is frozen, byte-identical, in `backup/2026-12-27-trustworthy-ai/` (see its README). No leaf section existed for it; its outline description is the lecture-index and technical-supplement rows at commit `cb0133b`. Baseline → current IDs:
- Kept: S01, S06, S10, S12, S13, S14, S15, S16, S23, S26, S30, S33, S49, S50, S51, S53, S54, S55, S65.
- Split: S05 → S05a/b; S07 → S07a/b; S08 → S08a/b; S09 → S09a/b; S19 → S19a/b; S29 → S29a/b; S31 → S31a/b; S32 → S32a/b; S34 → S34a/b; S40 → S40a/b; S52 → S52a/b; S57 → S57a–d; S58 → S58a–c; S59 → S59a–d.
- New: S66 (p4), S67 (p17), S68 (p36), S69 (p55).
- Retired (32, none reused): S02–S04, S11, S17, S18, S20–S22, S24, S25, S27, S28, S35–S39, S41–S48, S56, S60–S64.

## lec05-unlearning.html

**Topic:** Machine unlearning, **80 minutes** (rebuilt 2026-12-27, job `2026-12-27-trustworthy-ai-lec05-unlearning`). Graduate working students, concept-first, no proofs. One fictional deletion ticket runs from request to evidence: four different operations (remove a training contribution, suppress a tested behavior, filter the released answer, revoke a live source); the retrain-without-the-records reference; exact vs approximate removal and certificate conditions; SISA and gradient ascent as implementation choices; TOFU, membership audits, MUSE (LLaMA-2 7B fine-tuned on NEWS, tested Q&A scores only) and repeated requests as bounded evaluation; 2025–26 relearning evidence (Hu et al., Yoon et al.) with a declared-access robustness flow; a fictional stale-retrieval decision; one two-line close ("Remove a specified contribution; compare with the right reference."). Removal, suppression, filtering and revocation stay separate operations throughout; the MUSE result is read only for the tested setting. Opens with motivation (no contents slide) and ends once.

### Sections (51 slides, 80 min: request and operations 12 · reference and guarantee 17 · implementation 14 · evaluation 18 · current evidence 10 · decision and close 9)

| Section | Slides (IDs) | Lines | Notable visuals |
|---|---|---|---|
| Request and operations | 1–8 (S01 S05a S05b S08 S14a S14b S14c S14d) | `:45`–`:260` | file deletion vs weights `:77` · where copies live `:117` · four operations `:142`–`:240` |
| Reference and guarantee | 9–18 (S20 S15 S16 S17a S17b S18 S19 S69 S21 S64) | `:261`–`:644` | forget/retain sets `:261` · retrain reference `:275` · exact = matching distributions `:397` · certificate conditions `:562` · privacy vs removal `:623` |
| Implementation choices | 19–28 (S23 S24 S25 S26 S27 S28 S29 S32a S32b S33) | `:645`–`:841` | SISA Fig. 2 captures `:697`, `:710` · gradient ascent `:785`–`:822` |
| Evaluation | 29–40 (S41a S41b S42 S43 S70 S51 S52 S47a S47b S63 S71 S50) | `:842`–`:1048` | TOFU Fig. 1 `:842` · membership audit `:930` · MUSE Table 3 redraw `:1013` · MUSE Fig. 6(b) `:1023` · test-boundary report `:1036` |
| Current evidence | 41–46 (S54a S54b S55a S55b S59 S61) | `:1049`–`:1164` | Hu Fig. 5 redraw `:1075` · Yoon Fig. 4(a) `:1111` · same-tests robustness flow `:1140` |
| Decision and close | 47–51 (S66a S66b S66c S66d S68) | `:1165`–`:1230` | fictional ticket `:1165` · close `:1225` |

Counters: main `1 / 51` (`lec05-unlearning.html:1231`), tech `1 / 9` (`lec05tech.html:214`), note intro "51 slides, 80 minutes" (`lec05-unlearning-note.html:24`).

**Page map** (main/note line numbers are frame/article starts; minutes are the current artifact's timings, sum 80.0; blocks 12 + 17 + 14 + 18 + 10 + 9):

| Page | ID | Heading | Min | Main | Note |
|---|---|---|---|---|---|
|1|S01|Machine Unlearning|0.5|45|26|
|2|S05a|Please Remove This Record|1.5|63|38|
|3|S05b|Deleting Files Leaves Weights Untouched|1.5|77|50|
|4|S08|Locate the Copies First|1.5|117|63|
|5|S14a|Remove a Training Contribution|1.5|142|76|
|6|S14b|Suppress a Tested Behavior|1.5|180|90|
|7|S14c|Filter the Released Answer|1.5|206|103|
|8|S14d|Revoke a Live Source|2.5|240|115|
|9|S20|Name Forget and Retain Sets|1.5|261|128|
|10|S15|Retrain Without the Requested Records|2|275|141|
|11|S16|Compare Two Training Routes|1.5|312|155|
|12|S17a|Training Can Vary Across Runs|1.5|338|167|
|13|S17b|Exact Means Matching Distributions|1.5|397|178|
|14|S18|Approximate Needs a Stated Rule|1.5|541|190|
|15|S19|Certificates Have Conditions|1.5|562|202|
|16|S69|Retraining Need Not Erase a Fact|2|588|216|
|17|S21|Forgetting and Usefulness Both Matter|2|606|230|
|18|S64|Privacy and Removal Differ|2|623|243|
|19|S23|Retraining Sets the Reference|1.5|645|256|
|20|S24|Plan for Deletion Before Training|1.5|675|268|
|21|S25|One Record, One Shard|1.5|697|280|
|22|S26|Retrain the Affected Shard|1.5|710|293|
|23|S27|Restart Before the Record Arrived|1.5|723|306|
|24|S28|The Training Recipe Has Tradeoffs|1.5|737|319|
|25|S29|What If Training Is Finished?|1|763|330|
|26|S32a|Make Target Answers Less Likely|1|785|342|
|27|S32b|Ascent Does Not Rewind Training|1.5|801|354|
|28|S33|Protect the Retained Tasks|1.5|822|365|
|29|S41a|Learn Fictional Authors First|1.5|842|377|
|30|S41b|Choose Authors to Forget|1.5|852|391|
|31|S42|Build a Retain-Only Reference|1.5|866|402|
|32|S43|Fiction Makes Exposure Clearer|1.5|891|414|
|33|S70|One Silent Answer Is Weak Evidence|1.5|913|425|
|34|S51|Membership Tests Can Audit Traces|1.5|930|437|
|35|S52|No Detected Gap Is Not Proof|1.5|953|450|
|36|S47a|Check More Than Verbatim Recall|1.5|967|463|
|37|S47b|Check the Deployer’s Costs|1.5|990|476|
|38|S63|Lower Recall Can Cost Usefulness|1.5|1013|487|
|39|S71|Repeated Requests Need Testing|1.5|1023|502|
|40|S50|Report the Actual Test Boundary|1.5|1036|517|
|41|S54a|Test After Further Training|1.5|1049|530|
|42|S54b|Tested Recall Returned After Adaptation|1.5|1075|542|
|43|S55a|Topic and Structure Can Differ|1.5|1085|556|
|44|S55b|Matching Structure Restored Tested Answers|2|1111|568|
|45|S59|Name the Guarantee, Not the Slogan|1.5|1123|583|
|46|S61|Robust Tests Still Need Scope|2|1140|595|
|47|S66a|A Deletion Ticket Reopens|2.5|1165|608|
|48|S66b|The Answer Follows Retrieval|1.5|1179|622|
|49|S66c|Correct the Stale Source First|2|1197|633|
|50|S66d|Access Fixed; Model Claim Unproven|1.5|1211|646|
|51|S68|Remove a specified contribution; compare with the right reference.|1.5|1225|658|

**Figures (`figs/lec05-unlearning/`, provenance in `figs/lec05-unlearning/README.md`: source PDFs with SHA-256, crop and composite commands):** 5 cited paper-figure captures — `sisa-fig2-shards.png` (S25), `sisa-fig2-models.png` (S26; red box drawn in HTML), `tofu-fig1-pipeline.png` (S41a), `muse-fig6b-sequential.png` (S71; legend and shared y axis repositioned), `yoon-fig4a-ga.png` (S55b; colour bar moved above) — plus 2 exact-value redraws, `muse-selected-tradeoff.svg` (S63; MUSE Table 3, NEWS, ÷100) and `hu-ga-relearning.svg` (S54b; Hu et al. Fig. 5), regenerated from `source-data.json` by `cd figs/lec05-unlearning && python3 generate-figures.py`. Checks in `checks/check-lec05-unlearning.py` (values, ÷100 conversion, byte-identical regeneration, main↔note title parity, SVG math-glyph checks). All other visuals are inline schematics, labelled illustrative or fictional where invented.

**Key citations:** Guo et al., ICML 2020 (certified removal) · Bourtoule et al., "Machine Unlearning" (SISA), IEEE S&P 2021 · Maini et al., "TOFU", COLM 2024 · Shi et al., "MUSE", ICLR 2025 · Hu, Fu, Wu & Smith, "Unlearning or Obfuscating?", ICLR 2025 · Yoon, Hong, Jeung & No, "Rethinking Benign Relearning", ICLR 2026 · Yoon, Jun & No, "Position: The Term 'Machine Unlearning' Is Overused in LLMs", ICML 2026.

**Note:** `lec05-unlearning-note.html`, 51 articles keyed by `data-slide-id`, same IDs, order and h2 as the main deck (map above). Each opens with **Message** (with minutes; total 80.0), then **Explanation** (enough to teach the slide), then **Details and sources** (exact links with section, page, table or figure locators). Same structure as lec01–lec02.

**Tech:** `lec05tech.html`, 9 slides, optional, outside the 80 minutes. Map (ID page `line`): S01 p1 `:45` · S02 p2 `:68` · S03 p3 `:83` · S04 p4 `:112` · S05a p5 `:131` · S05b p6 `:149` · S06 p7 `:160` · S10 p8 `:187` · S12 p9 `:208`; S05 split into S05a/S05b; S07, S08, S09, S11 retired. Influence/Hessian and SISA cost frames retired.

**History:** the pre-refresh deck (68 slides, IDs S01–S68, ~97 min with a 90-min core path in the note, taxonomy and category badges; note 68 articles; tech 12 slides) is frozen, byte-identical, in `backup/2026-12-27-trustworthy-ai/` (see its README). No leaf section existed for it; its outline description is the lecture-index and technical-supplement rows at commit `cb0133b`. Baseline → current IDs:
- Kept: S01, S08, S15, S16, S18, S19, S20, S21, S23, S24, S25, S26, S27, S28, S29, S33, S42, S43, S50, S51, S52, S59, S61, S63, S64, S68.
- Split: S05 → S05a/b; S14 → S14a–d; S17 → S17a/b; S32 → S32a/b; S41 → S41a/b; S47 → S47a/b; S54 → S54a/b; S55 → S55a/b; S66 → S66a–d.
- New: S69 (p16), S70 (p33), S71 (p39).
- Retired (33, none reused): S02–S04, S06, S07, S09–S13, S22, S30, S31, S34–S40, S44–S46, S48, S49, S53, S56–S58, S60, S62, S65, S67.

## lec06-hallucination.html

**Topic:** Hallucination, calibration and reliability, **80 minutes** (rebuilt 2026-12-27, job
`2026-12-27-trustworthy-ai-lec06-hallucination`). Graduate working students, concept-first, no proofs in the main deck.
Opens with a fluent but unsupported answer and Mata v. Avianca (nonexistent opinions generated with ChatGPT), then
separates prediction from verification and shows how accuracy-only scoring can reward guessing (SimpleQA, GPT-5 system
card). Confidence is treated as a frequency claim: reliability diagrams (Guo et al.), temperature scaling, abstention and
cost-dependent thresholds. Split conformal sets are built on a nine-score example with target miss rate α = 20%; the
guarantee is stated with its conditions (fixed score, exchangeable cases, marginal not per-case). Then consistency
(semantic entropy), retrieval (RAG) and claim-level checking (FActScore, claim ledger), a bounded 2026 SciFact comparison
where two metrics reverse the order, and a completed restricted-pilot decision. Ends once. Running case: fictional
travel-reimbursement policy P0/P1; all fixtures labelled illustrative.

### Sections (54 slides, 80 min: why fluent output needs verification 17 · confidence, abstention and cost 19.5 · what set coverage guarantees 16.5 · evidence and claim checking 14 · a bounded 2026 measurement case 5 · a completed deployment decision 8)

| Section | Slides (IDs) | Lines | Slides and notable visuals |
|---|---|---|---|
| Why fluent output needs verification | 1–12 (S01 S03 S04 S09 S06 S11 S13 S14 S18 S19 S20 S21) | `:57`–`:392` | title `:57` · fluent answer misleads `:80` · claims not polish `:108` · truth vs faithfulness `:133` · Mata v. Avianca chain `:163` · verification owner `:199` · prediction ≠ verification `:233` · evidence unavailable `:264` · scores reward guessing `:289` · safer rubric `:319` · SimpleQA correct/wrong/abstain bars `:347` · unknown needs a route `:359` |
| Confidence, abstention and cost | 13–24 (S24 S25 S26 S27 S28 S30 S31 S96 S50 S52 S97 S98) | `:393`–`:752` | confidence names an event `:393` · calibration as frequency `:419` · reliability diagram `:452`, `:486` · gap score `:522` · Guo Fig. 1 crop `:542` · temperature scaling `:559` · verbal confidence `:587` · abstention `:618`, `:648` · cost threshold `:685` · deferral service `:720` |
| What set coverage guarantees | 25–34 (S38 S39 S42 S43 S40 S41 S46 S44 S49 S48) | `:753`–`:1068` | return a set `:753` · candidates first `:793` · held-out cutoff `:822` · eighth score cutoff `:855` · average guarantee `:892` · assumptions `:918` · fair rank `:947` · cutoff ≠ probability `:976` · group coverage `:1006` · not an answer certificate `:1037` |
| Evidence and claim checking | 35–45 (S54 S55 S56 S57 S58 S59 S60 S72a S72b S99 S100) | `:1069`–`:1325` | grounding vs checking `:1069` · disagreement `:1105`, semantic entropy Fig. 1a crop `:1133` · consistency can be wrong `:1145` · RAG Fig. 1 crop `:1177` · version `:1189` · retrieval can fail `:1218` · FActScore crops `:1245`, `:1259` · claim ledger `:1269` · resolve before sending `:1300` |
| A bounded 2026 measurement case | 46–49 (S101 S102a S102b S103) | `:1326`–`:1420` | audit setup (OFS, VeriScore) `:1326` · OFS bars `:1360` · VeriScore reverses `:1370` · audit the evaluator `:1380` |
| A completed deployment decision | 50–54 (S61 S62 S104 S105 S74) | `:1421`–`:1638` | useful "not yet" `:1421` · report three outcomes `:1455` · pilot decision `:1574`, `:1601` · close `:1635` "Evidence before confidence" |

Slide IDs are not in page order (e.g. S09 precedes S06; S96–S98 sit inside the confidence section). Topic groups as
explicit ID lists, not inclusive ranges: calibration main = S24, S25, S26, S27, S28, S30, S31, S96 (pp13–20);
conformal main = S38, S39, S42, S43, S40, S41, S46, S44, S49, S48 (pp25–34); conformal tech = S88, S89, S89b, S90,
S91, S92, S93, S93b, S93c (tech pp8–16); evaluator audit = S101, S102a, S102b, S103 (pp46–49). There are no active
S29, S45, S47 or S102.

**Figures (`courses/trustworthy-ai/figs/lec06-refresh/`, provenance and crop commands in
`courses/trustworthy-ai/figs/lec06-refresh/SOURCES.md`):** crops `guo-fig1-bottom.png` (Guo et al. ICML 2017 Fig. 1
bottom), `semantic-fig1a.png` (Farquhar et al. Nature 2024 Fig. 1a), `rag-fig1-core.png` (Lewis et al. NeurIPS 2020
Fig. 1), `factscore-fig1-prompt.png` / `factscore-fig1-paragraph.png` / `factscore-fig1-facts.png` (Min et al. EMNLP
2023 Fig. 1 top example); generated `simpleqa.svg`, `scifact-ofs.svg`, `scifact-veriscore.svg` from `simpleqa.json` /
`scifact-pair.json`; `fixtures.json` holds the illustrative fixtures. Per-asset extraction commands and resolutions are
recorded in `figs/lec06-refresh/SOURCES.md` (Guo 300 dpi, semantic entropy 250, RAG 250, FActScore 430). Regenerate SVGs with
`python3 courses/trustworthy-ai/figs/lec06-refresh/generate.py`; check with
`python3 courses/trustworthy-ai/checks/check-lec06-refresh.py`.

**Key citations:** Mata v. Avianca, S.D.N.Y. ECF 54 (2023-06-22) · OpenAI GPT-5 System Card (2025) and "Why language
models hallucinate" (2025) · Kalai et al., arXiv 2509.04664v1 · Guo et al., ICML 2017 · Angelopoulos & Bates,
arXiv 2107.07511v6 · Farquhar et al., Nature 630 (2024) · Lewis et al., NeurIPS 2020 · Min et al., EMNLP 2023 ·
Abu Ahmad et al., arXiv 2606.21359v2 (2026).

**Note:** `courses/trustworthy-ai/lec06-hallucination-note.html`, 54 articles keyed by `data-slide-id`, h2 = slide title,
**Message** (minutes, total 80.0) / **Explanation** / **Details and sources** with article-local primary-source links.
Section-opening articles: S01 `:31` · S24 `:165` · S38 `:298` · S54 `:396` · S101 `:505` · S61 `:545`. The note points
to the optional technical supplement in general terms only; it carries no per-ID tech pointers.

**Tech:** `courses/trustworthy-ai/lec06tech.html`, 18 slides, optional and untimed; see the Technical supplements table.
Anchors (page · ID · title · line):

| p | ID | Title | Line |
|---|---|---|---|
| 1 | S76 | Calibration and coverage: optional detail | `:40` |
| 2 | S77 | A confidence score needs an audit | `:51` |
| 3 | S82 | Bins summarize observed outcomes | `:82` |
| 4 | S83 | ECE weights absolute gaps | `:114` |
| 5 | S84 | The declared bins give .10 | `:125` |
| 6 | S85 | Fit temperature on held-out likelihood | `:136` |
| 7 | S86 | Positive scaling preserves argmax | `:161` |
| 8 | S88 | Marginal coverage needs conditions | `:196` |
| 9 | S89 | The finite-sample index matters | `:211` |
| 10 | S89b | Nine scores put the cutoff at .50 | `:221` |
| 11 | S90 | Apply one score to every case | `:250` |
| 12 | S91 | The test score joins the ranking | `:279` |
| 13 | S92 | Uniform rank yields the bound | `:302` |
| 14 | S93 | Ties can only enlarge inclusive sets | `:317` |
| 15 | S93b | Too few scores give the full set | `:338` |
| 16 | S93c | The upper bound needs distinct scores | `:357` |
| 17 | S94 | Entropy counts meaning uncertainty | `:368` |
| 18 | S95 | closer "if …, then …" / "Conditions are part of the guarantee" | `:394` |

**History:** the pre-rebuild deck (75 slides, IDs S01–S75), its note and its 20-page tech (IDs S76–S95, assigned by
ID-only commit `cccd587`) are frozen, byte-identical, in `backup/2026-12-27-trustworthy-ai/` (see its README); the
decks are identical at `cb0133b` and at the child baseline `f781750`. The course OUTLINE at `cb0133b` had no lec06 leaf
section, so there is no frozen outline entry to point to. Retired scope: forced-errors/Kalai bound section, Vectara HHEM
chart (old S69; data Sep 22, 2026 — historical, not current), trigram theorem, standalone proof slides in the main deck
(formal coverage proof now in tech). **Main lineage:** 42 old bases kept (41 unsplit; S72 split into S72a/S72b in review
round 1). Retired IDs (33): S02, S05, S07, S08, S10, S12, S15, S16, S17, S22, S23, S29, S32, S33, S34, S35, S36, S37,
S45, S47, S51, S53, S63, S64, S65, S66, S67, S68, S69, S70, S71, S73, S75. Content moved rather than dropped: S05 → S03/S04
notes; S17 → S13/S14 notes; S22 → S14/S59 notes; S29 → tech S83/S84; S45 → tech S88, S91–S93; S47 → S43; S73 →
S103/S105 notes; S71 (sycophancy) now owned by lec07. New IDs: S96–S101, S102 (split in round 1 into S102a/S102b),
S103–S105. **Tech lineage:** retired S78–S80 (forced errors/Kalai) and dividers S81, S87; splits S89 → S89/S89b and
S93 → S93/S93b/S93c. Provenance: prior reviewed R1 head `aa9fc0674d573ba53454ee8e1247f1a28f6f8ecb`; `467bc44` is the R2
owner-record checkpoint. Yonsei talk notes (`talks/261202YonseifutureAI/261202YonseifutureAI-note.html:203,229`,
`…-ko-note.html:204,230`) keep their lec06 page references pinned to `467cf06` as historical provenance.

## lec07-alignment-failures.html

**Topic:** Alignment failures, **80 minutes** (revised 2026-12-27, job `2026-12-27-trustworthy-ai-lec07-alignment-failures`).
Mixed-background graduate working students, concept-first. Argument: optimizing a score or producing a reassuring
explanation is not the same as meeting the intended objective. Motivation → feedback → deployment regression →
controlled studies → evidence-based service decision. A fictional service-desk audit provides the worked case; no
activity, live experiment or exploit payload.

### Sections (49 slides, 80 min: motivation and feedback 23.5 · sycophancy and score gaming 19.5 · controlled studies 20.0 · explanation evidence and decision 16.5 · closing 0.5)

| Section | Slides (IDs) | Lines | Slides and notable visuals |
|---|---|---|---|
| Motivation and feedback | 1–15 (S01 S03 S04 S05 S06 S11 S13 S14 S15a S15b S15c S16 S17a S17b S21) | `:92`–`:492` | title "Alignment Failures" `:92` · a better score, worse service `:104` · alignment needs an intended goal `:131` · capability does not choose goals `:161` · wrong facts or wrong objective? `:190` · the audit reverses the ranking `:218` · three places to inspect `:250` · feedback stands in for intent `:283` · Ouyang Fig. 2 stages: demonstrate `:311`, learn comparison scores `:327`, optimize the learned score `:343` · each arrow can lose meaning `:359` · test a proxy against another judge `:404` · Gao Fig. 1(a): proxy reward rises while gold falls `:444` · a target can distort a measure `:461` |
| Sycophancy and score gaming | 16–26 (S23 S24 S25 S26 S27 S29 S30 S31 S32 S33 S37) | `:493`–`:831` | agreement is not always help `:493` · change the opinion, hold facts `:521` · feedback can reward the wrong trait `:548` · GPT-4o update rolled back `:582` · positive signals missed a regression `:608` · the specification leaves gaps `:637` · counted is not completed `:661` · reward hacking exploits the score `:703` · choose an independent check `:733` · check what the audit misses `:769` · a patch is not a guarantee `:798` |
| Controlled studies | 27–38 (S39 S40 S41 S43 S44a S44b S45 S46 S48 S49 S53 S55) | `:832`–`:1155` | controlled studies answer narrower questions `:832` · conditional compliance `:869` · Study 1: training information `:911`, stated context changed compliance (Greenblatt Fig. 2(a)) `:945`, actual training `:961` and faking reasoning grew `:977` (Fig. 2(c) crops), not prevalence `:993` · Study 2: changed incentives `:1023`, broader failures rose (MacDiarmid Fig. 1 left) `:1055`, grader defines the failure `:1071`, chat recovery `:1106`, transfer beyond the task `:1132` |
| Explanation evidence and decision | 39–48 (S57 S59 S60 S62 S63 S65 S68 S70 S71 S72) | `:1156`–`:1435` | a plausible explanation may omit causes `:1156` · change the evidence, compare the answer `:1189` · one paired example `:1219` · no change ≠ independence `:1253` · disclosure among changed answers `:1282` · Chen Fig. 1 Average: hint use often not disclosed `:1305` · monitoring without certifying intent `:1321` · return to the service decision `:1355` · evidence beyond the rewarded score `:1385` · supported, limited next step `:1407` |
| Closing | 49 (S74) | `:1436`–`:1439` | "Reward is a proxy, not the goal" — the only ending |

Section-opening note articles: S01 `:35` · S23 `:200` · S39 `:320` · S57 `:469` · S74 `:559`. Study 1 = S41, S43, S44a,
S44b, S45 (pp29–33); Study 2 (reward study) = S46, S48, S49, S53, S55 (pp34–38; main `:1023` (S46) to `:1132` (S55
opening)). IDs are not consecutive; use these lists, not ranges.

**Figures (`courses/trustworthy-ai/figs/refresh-lec07/`, provenance, crops and limits in
`courses/trustworthy-ai/figs/refresh-lec07/sources.md`):** `ouyang-fig2-step1.png`, `ouyang-fig2-step2.png`,
`ouyang-fig2-step3.png` (Ouyang et al. 2022 Fig. 2 stages) · `gao-fig1a.png` (Gao et al. 2022 Fig. 1(a), synthetic
gold/proxy comparison) · `greenblatt-fig2a.png`, `greenblatt-fig2c.png` (Greenblatt et al. 2024v2 Fig. 2(a),(c)) ·
`macdiarmid-fig1-left.png` (MacDiarmid et al. 2025v1 Fig. 1 left) · `chen-fig1-average.png`, `chen-fig1-legend.png`
(Chen et al. 2025v1 Fig. 1 Average group) · `service-case.json` (fictional service-desk fixture); checker
`python3 courses/trustworthy-ai/figs/refresh-lec07/check-fixtures.py`. Other visuals are inline SVG schematics.

**Key citations:** Ouyang et al. 2022 (Fig. 2 stages) · Gao et al. 2022 (Fig. 1(a), synthetic gold/proxy comparison) ·
OpenAI, 2 May 2025 postmortem of the April GPT-4o update · Greenblatt et al. 2024v2 (Fig. 2(a),(c), fictional
training-information setup) · MacDiarmid et al. 2025v1 (Fig. 1 left, controlled coding-RL experiment) · Chen et al.
2025v1 (Fig. 1 Average group, conditional hint disclosure). Full URLs, scope, crop provenance and limits in the paired
note and `figs/refresh-lec07/sources.md`.

**Note:** `courses/trustworthy-ai/lec07-alignment-failures-note.html`, one ordered article per active ID (49), h2 =
slide title; **Message** (minutes, total 80.0) / **Explanation** / **Details** with primary links. No orphan baseline
article. Retired S44 resolves via an alias anchor (`<span id="S44">`) inside S44a. Note → tech pointers: S15b → S03–S04;
S15c → S05; S32 → S11; S57 and S59 → S08; S60, S62, S63, S65 → S09; S68 → S11.

**Tech:** `courses/trustworthy-ai/lec07tech.html`, optional, 9 frames, no core lecture time:

| p | ID | Title | Line |
|---|---|---|---|
| 1 | S01 | Alignment Failures: Optional Measurements | `:44` |
| 2 | S02 | A High Score Can Miss the Goal | `:55` |
| 3 | S03 | From Comparisons to Reward | `:86` |
| 4 | S04 | Reward Model: Learn From Comparisons | `:123` |
| 5 | S05 | RL Objective: Reward Minus Drift | `:138` |
| 6 | S08 | Paired Hint Protocol | `:153` |
| 7 | S09 | Hint Test: Disclosure Rate | `:167` |
| 8 | S11 | Monitors: Recall and Precision (fictional counts, not from any paper) | `:181` |
| 9 | S12 | closer "A measured score is conditional on its protocol." | `:195` |

Retired tech: S06 "DPO: The Policy Is the Reward Model", S07 "Overoptimization: Fitted Curves", S10 "Correcting for
Random Flips" (ID-only commit `d83a9e3`; original 12-frame dispositions in the job record).

**Historical handouts (optional):** `courses/trustworthy-ai/lec07-backup-korean-note-for-study1.html` and
`courses/trustworthy-ai/lec07-backup-korean-note-for-study2.html` are historical October 2026 Korean texts. Their bodies
keep pre-refresh page references behind an explicit historical notice; they are not active page references. For the
current explanation use the note: Study 1 → note S41, S43, S44a, S44b, S45; Study 2 → note S46, S48, S49, S53, S55.
Original byte-identical handouts: `backup/2026-12-27-trustworthy-ai-handouts/`.

**History:** the pre-refresh deck (75 slides, 90 min), its note and its 12-frame tech are frozen, byte-identical, in
`backup/2026-12-27-trustworthy-ai/` (see its README). The course OUTLINE at `cb0133b` had no lec07 leaf section; the
pre-refresh outline entry is only the index row, tech row and handout rows at that commit. **Lineage:** 42 IDs kept
unsplit; splits S15 → S15a/S15b/S15c and S17 → S17a/S17b (round 1), S44 → S44a/S44b (round 2); no new base IDs.
Retired base IDs (30): S02, S07, S08, S09, S10, S12, S18, S19, S20, S22, S28, S34, S35, S36, S38, S42, S47, S50, S51,
S52, S54, S56, S58, S61, S64, S66, S67, S69, S73, S75. Sycophancy (old lec06 S71) is now owned here. External
references: Yonsei talk notes (`talks/261202YonseifutureAI/261202YonseifutureAI-note.html:242,255`,
`…-ko-note.html:243,256`) keep dated provenance at `467cf06`; historical backups are unchanged. L14 guard: apply
current L07 semantic targets only to L14 material active under the accepted L14 scope; do not revive retired
paragraphs or rewrite historical bodies or additive archives.

## lec08-adversarial.html

**Topic:** Adversarial robustness, **80 minutes** (rebuilt 2026-12-27, job `2026-12-27-trustworthy-ai-lec08-adversarial`).
Mixed-background graduate working students, concept-first, no compulsory activities. Ordinary accuracy → specified
test-time changes → cue evidence and its 2025 re-examination → threat-model rules → empirical evaluation → scoped
certificates → fictional invoice-routing decision (router-v2). No operational attack construction, current leaderboard,
poisoning/jailbreak/prompt-injection tutorial, opening contents or repeated ending. Excludes poisoning (lec09).

### Sections (50 slides, 80 min: motivation and cues 20 · definitions and threat model 16 · evaluation 24 · scope and certificates 11 · worked decision and ending 9)

| Section | Slides (IDs) | Lines | Slides and notable visuals |
|---|---|---|---|
| Motivation and cues | 1–12 (S01 S04 S05 S06 S10 S13 S14 S18 S07 S08 S102 S103) | `:79`–`:434` | title "Adversarial Robustness" `:79` · small changes, real decisions `:104` · validity S06 `:177`, S14 `:283` · cues S07 `:338`, S08 `:372` (Geirhos Fig. 4 crop `:376`), S102 `:393`, S103 `:425` (Burgert Table 3 redrawn chart `:428`) |
| Definitions and threat model | 13–23 (S20 S24 S29 S36 S41 S42 S43 S44 S45 S46 S52) | `:435`–`:736` | training leaves gaps S20 `:435` · visible shortcut S29 `:479`, alternatives S36 `:509` · threat model S41 `:535` · rulers S42, S43, S44, S45 `:570`–`:658` · access S46 `:685` |
| Evaluation | 24–38 (S54 S55 S56 S61 S63 S64 S65 S70 S71 S73 S74 S75 S72 S77 S79) | `:737`–`:1301` | start with one case S54 `:737` · predeclared tests S61 `:811` · survivors S74 `:992`, S75 `:1113` · historical re-evaluation S72 `:1234` (RobustBench Fig. 2 middle crop `:1238`) · evidence bound S77 `:1250` |
| Scope and certificates | 39–45 (S80 S81 S82 S83 S84 S90 S97) | `:1302`–`:1478` | tests and certificates differ S80 `:1302` · certificate S81 `:1330` · smoothing S82 `:1354`, estimation S83 `:1388` · radii S84 `:1417` (Cohen Table 1 redrawn chart `:1421`) · ordinary shifts S90 `:1433` · text validity S97 `:1452` |
| Worked decision and ending | 46–50 (S104 S105 S106 S107 S100) | `:1479`–`:1588` | the router failed a declared test S104 `:1479` · routing S105 `:1504` · a changed pipeline needs rechecking S106 `:1535` · pilot S107 `:1561` · ending S100 `:1585` |

ID order is not page order: S07/S08 follow S18, and S72 follows S75. Semantic ledger (for redirecting external
pointers): scope S10, S41 · validity S06, S14, S97 · rulers S42, S43, S44, S45 · access S46 · visible-shortcut
hypothesis S29 · alternative explanations S36 · predeclared tests S61 · all-case denominator S74, S75 · historical
re-evaluation S72 · evidence bound S77 · certificate S80, S81 · smoothing / estimation S82 / S83 · selected
certified-accuracy cells S84 · ordinary shifts S90 · bounded decision S104, S105, S106, S107. Retired without active
replacement: invisible/non-robust-feature experiment, attack-construction algorithms (FGSM/PGD/C&W), physical gallery,
alleged current scoreboard, LLM attack bridge.

**Key evidence:** Geirhos et al. ICLR 2019 §3.1, Fig. 4 (PDF p5–6), conditional cue choices (S08 `:372`, crop `:376`);
Burgert et al. NeurIPS 2025 Table 3, selected relative-accuracy cells, approximate cue preservation (S102 `:393`, S103
`:425`, chart `:428`); Croce et al. NeurIPS 2021 D&B Fig. 2 middle, historical re-evaluation (S72 `:1234`, crop
`:1238`); Cohen, Rosenfeld and Kolter ICML 2019 Table 1, σ = 0.50 rows (S84 `:1417`, chart `:1421`) and §3.1 Theorem 1
(S81 `:1330`; tech S19 `:279`); Hendrycks & Dietterich ICLR 2019, common-corruption distinction (S06 `:177`, S90
`:1433`). Locators and crop commands: `courses/trustworthy-ai/figs/lec08-adversarial/SOURCES.md`. Lecture checker:
`python3 courses/trustworthy-ai/checks/check-lec08-adversarial.py`.

**Figures (active, `courses/trustworthy-ai/figs/lec08-adversarial/`):** `p1-geirhos-fig4.png` (crop),
`p1-suppression-relative.svg` and `p4-certified-radius.svg` (redrawn by `figs/lec08-adversarial/generate-figures.py` from `figs/lec08-adversarial/source-data.json`;
`--check` verifies), `p3-robustbench-fig2-middle.png` (crop); provenance in `figs/lec08-adversarial/SOURCES.md`. All other diagrams are inline
SVG with KaTeX math labels; fictional fixtures are labelled on the slide. Shared course figures L08 no longer uses are
retained in `courses/trustworthy-ai/figs/`, inactive and not deleted: `cohen-fig2-smoothing.png`,
`cohen-fig3-fstar.png`, `eykholt-fig1-stopsign.png`, `gcg-schematic.png`, `geirhos-fig1-texture.png`,
`goodfellow-fig1-panda.png`, `goodfellow-fig2-fgsm.png`, `hendrycks-fig1-corruptions.png`, `ilyas-fig1a-robust.png`,
`ilyas-fig1b-relabel.png`, `madry-fig3-boundary.png`, `nguyen-fig1-fooling.png`, `papernot-fig3-transfer.png`,
`szegedy-fig5-alexnet.png`, `tsipras-fig1b-cifar.png` (also the pre-refresh `panda-gibbon.png` and
`eykholt-stopsign.png`).

**Note:** `courses/trustworthy-ai/lec08-adversarial-note.html` — one article per main ID, same order and title (50),
**Message** (minutes, total 80.0) → **Explanation** → **Details** with source URLs. Pacing table: 1–12 = 20, 13–23 = 16,
24–38 = 24, 39–45 = 11, 46–50 = 9; section-opening articles S01 `:36` · S20 `:170` · S54 `:286` · S80 `:426` · S104
`:495`. Targeted optional pointers into the tech (tech page in parentheses): S05, S14, S52 → S03 (p3); S06, S10, S13,
S41, S42, S43, S44, S45 → S04 (p4); S18, S54, S75 → S05 (p5); S24 → S08 (p6); S64, S65 → S14 (p7); S80 → S17 (p8);
S82 → S18 (p9); S81 → S19 (p10); S83 → S21 (p11); S84 → S22 (p12).

**Tech:** `courses/trustworthy-ai/lec08tech.html` — 13 frames, optional, outside the 80 minutes; no attack
construction or solver recipes:

| p | ID | Title | Line |
|---|---|---|---|
| 1 | S01 | Allowed Sets, Tests and Certificates | `:47` |
| 2 | S02 | Seventy-Two Survivors Are Not a Certificate | `:59` |
| 3 | S03 | Correctness Is the Event | `:86` |
| 4 | S04 | An Allowed Set Needs Units | `:111` |
| 5 | S05 | Empirical Survivors Bound Robust Accuracy | `:138` |
| 6 | S08 | Scores Aggregate Contributions | `:164` |
| 7 | S14 | A Defensive Robust Objective | `:199` |
| 8 | S17 | Three Kinds of Claim | `:223` |
| 9 | S18 | Smoothing Defines a New Classifier | `:249` |
| 10 | S19 | The Radius Is Conditional | `:279` |
| 11 | S21 | Sampling Requires Confidence | `:307` |
| 12 | S22 | Read a Radius Carefully | `:333` |
| 13 | S24 | closer "Scoped" | `:360` |

S21 states the one-input confidence bound: for one fixed input, the probability over certification sampling of
returning an invalid certificate is at most α (Cohen, Rosenfeld and Kolter §3.2.2 Proposition 2, PDF p.6; also note
S83). Retired tech: S06, S07, S09, S10, S11, S12, S13, S15, S16, S20, S23 (algorithm recipes and stale scoreboard
content; ID-only commit `5ea0bcc`).

**History:** the pre-refresh deck (101 slides, 90 min), its 101-entry note and 24-slide tech are frozen,
byte-identical, in `backup/2026-12-27-trustworthy-ai/` (see its README); their outline entry is this section at commit
`cb0133b` (course OUTLINE lines 222–284). **Lineage:** baseline main/note IDs kept for 44 slides; new S102, S103, S104,
S105, S106, S107; 57 retired: S02, S03, S09, S11, S12, S15, S16, S17, S19, S21, S22, S23, S25, S26, S27, S28, S30, S31,
S32, S33, S34, S35, S37, S38, S39, S40, S47, S48, S49, S50, S51, S53, S57, S58, S59, S60, S62, S66, S67, S68, S69, S76,
S78, S85, S86, S87, S88, S89, S91, S92, S93, S94, S95, S96, S98, S99, S101. Tech IDs S01–S24 were assigned on the
baseline pages; 13 kept, 11 retired. Fixed historical references preserved: Yonsei talk notes
(`talks/261202YonseifutureAI/261202YonseifutureAI-note.html:378`, `…-ko-note.html:379`, provenance pinned at `467cf06`)
and `courses/trustworthy-ai/backup-governance-note.html:101` (optional historical broad-topic reference).

## lec09-poisoning.html

**Topic:** Training-data integrity and backdoors, **80 minutes** (refreshed 2026-12-27, job
`2026-12-27-trustworthy-ai-lec09-poisoning`). Mixed-background graduate working students; concept-first
engineering, light optional mathematics, no proofs, no compulsory activity. Argument: good ordinary
accuracy is not evidence that training was uncompromised. Start with a fictional supplier router,
distinguish control/stage/goal, then compare clean utility with the specified target event. A URL is not a
snapshot, trusted byte identity is not content truth, and an anomaly is not causal attribution. Dated 2025
small-count evidence and a December 2026 code-model defense are taught within their tested conditions.
Detection is screening, not verified repair. End with one complete supplier decision and a single short
summary. No opening contents or section-divider wall: each block starts with a substantive frame. Source
survey cutoff: 2026-12-27. This replaces the former mixed-major undergraduate / 90-minute specification.

### Sections (52 slides, 80 min: integrity 14 · conditional behavior 13.5 · provenance/LLM evidence 18.5 · defensive signals 14 · dated defense 9.5 · supplier decision 10.5)

Per-frame minute budgets are in the note (Message line, total 80.0); the block minutes below are the pacing. No elapsed-clock markers.

| Section | Slides (IDs) | Lines (main · note) | Slides and notable visuals |
|---|---|---|---|
| Integrity and threat boundary (14 min) | 1–11 (S01 S03 S04 S05 S11 S13 S14 S18 S20 S25 S26) | `:74`–`:175` · note `:36` | title `:74` · fictional router: a good score can miss a hidden rule `:86` · changed learning vs changed input `:125` (self-contained contrast with L08) · poisoning is a route, not a behavior `:135` · control, stage and goal `:145` · a target needs its own denominator `:165` · correct labels are not enough `:175` |
| Conditional behavior and valid comparisons (13.5 min) | 12–19 (S34 S36 S38 S39 S40 S43 S110 S111) | `:184`–`:262` · note `:159` | backdoor = conditional behavior (fictional marker) `:184` · clean performance and target success `:205` · changing the target changes the rate `:215` · **BadNets Figure 6** `:224` · matched control `:252` · an anomaly is not attribution `:262` |
| Provenance and bounded LLM evidence (18.5 min) | 20–31 (S49 S50 S51 S79 S112 S59 S62 S63 S64 S65 S72 S75) | `:271`–`:388` · note `:253` | a URL is not a snapshot `:271` · trace the causal chain `:291` · a trusted digest detects changed bytes `:301` · unchanged poison still matches `:311` · training vs retrieval `:321` · "This 2025 result tested degraded text" `:331` · count vs fraction `:342` · **Souly Figure 2 left (250 documents)** `:352` · scope `:369` · installation vs persistence `:378`, `:388` |
| Defensive signals and false flags (14 min) | 32–40 (S78 S77 S80 S82a S82b S83 S113 S114 S115) | `:398`–`:488` · note `:392` | match defense to access `:398` · suspicion is screening `:408` · learned features (clean/poisoned legend, *v*) `:417` · **Tran Figure 1** raw `:427` / representation `:444` · detector inherits assumptions `:461` · most flagged records can be clean `:470` · small FPR has a cost `:479` · filtering is not the final test `:488` |
| A dated 2026 defense and its limits (9.5 min) | 41–46 (S116 S117 S118 S119 S120 S121) | `:497`–`:550` · note `:501` | LockStep watches learning `:497` · **LockStep Figure 2 CS panel** `:506` · task recall `:523` · residual success `:532` · validation reuse `:541` · evidence strength `:550` |
| Complete supplier decision (10.5 min) | 47–52 (S87 S88 S122 S123 S124 S90) | `:559`–`:601` · note `:571` | ask for the missing comparison `:559` · supplier record not enough `:567` · hold the consequential action `:576` · a rebuild needs its own comparison `:584` · retest the gap `:593` · ending "Check the source and the condition" `:601` |

**Figures (`figs/lec09-refresh/`, provenance, hashes and crop commands in `figs/lec09-refresh/SOURCES.md`):**

| Asset | Exact selection and scope | Main destination |
|---|---|---|
| `badnets-fig6.png` | BadNets v1 Figure 6, PDF p. 7, plot only; distinct clean-error and target-failure events, original nonzero axis, no trigger images | S40 p16 `:224` |
| `souly-fig2-left.png` | Souly v1 Figure 2, PDF p. 3, left 250-document panel plus full legend; perplexity increase as a degradation measure in the selected result, expected exposure, mean of 3 seeds with min–max, not ASR or CI | S64 p28 `:352` |
| `spectral-raw.png` | Tran v1 Figure 1, PDF p. 3, right-column raw-data panel; source counts and clipped count axis | S82a p35 `:427` |
| `spectral-representation.png` | Same source, representation panel; different x-scale and conditional separability | S82b p36 `:444` |
| `lockstep-cs-dynamics.png` | LockStep v1 Figure 2, PDF p. 7, CS top-left panel plus five-series legend; median geometric-mean token-probability score and poison IQR, not sequence-generation probability, correctness or CI | S117 p42 `:506` |
| `lockstep-recall.svg` | Exact Table 4, PDF p. 13, LockStep All-row CS/CR/CM recall 88.52/90.00/64.81%; zero-origin bars | S118 p43 `:523` |
| `lockstep-residual.svg` | Exact Table 5, PDF p. 14, selected CodeT5+ CM/Grammar target success 94.451 → 18.898%; ten-run mean, exception not overall result | S119 p44 `:532` |

`figs/lec09-refresh/lockstep-data.json` owns those exact table cells; `figs/lec09-refresh/fixtures.json` owns the
explicitly fictional router, detector matrix and document/token counts; `figs/lec09-refresh/generate.py` writes
only the two table-derived SVGs; `checks/check-lec09-refresh.py` independently validates invariants, inputs, paths
and deck mapping. Inline conceptual diagrams are not measured curves. No additional figure asset is implied by
the optional qualitative S104 explanation.

**Key citations:** NIST AI 100-2e2025 (official taxonomy abstract only; PDF contents not asserted) · Gu,
Dolan-Gavitt & Garg, *BadNets*, arXiv 1708.06733v1 · Shafahi et al., *Poison Frogs*, arXiv 1804.00792v2 · Carlini
et al., *Poisoning Web-Scale Training Datasets is Practical*, arXiv 2302.10149v2 · Souly et al., arXiv
2510.07192v1 (2025) · Hubinger et al., *Sleeper Agents*, arXiv 2401.05566v3 · Tran, Li & Madry, *Spectral
Signatures in Backdoor Attacks*, arXiv 1811.00636v1 · Lan & Xu, *LockStep*, arXiv 2612.25530v1 (15 Dec 2026).
Notes link the exact primary URLs, sections and versions.

**Note:** `lec09-poisoning-note.html`, 52 articles in exact main-ID/title order, keyed by `data-slide-id`,
h2 = slide title. Each opens with **Message** (with the frame's minute budget; total 80.0), then
**Explanation**, then **Details and sources** (source links, setup/date/metric/cohort, what is and is not
established, assumptions). There are no per-frame elapsed clocks; block pacing is in the section table above.
Seventeen articles end with an "Optional technical detail" locator: a plain `lec09tech.html` filename link plus
visible tech ID, page, title and topic (not a frame-jump link): S25, S38, S39, S43 → S100 p4 · S63 → S95 p3 ·
S77 → S125 p10 · S80 → S102 p5, S103a p6, S103b p7 · S82b → S104 p8 · S83 → S104 p8, S108 p9 · S113 → S125 p10 ·
S114 → S125 p10, S126 p11 · S115, S123, S124 → S127a p12, S127b p13 · S117, S120 → S108 p9 · S118 → S125 p10.
The supplier's missing third snapshot and observed routing anomaly do not establish changed bytes or intent.
The fictional rebuild's 18/20 correct routes bound attacker-target-route success at ≤ 2/20; they do not imply it.

**Tech:** `lec09tech.html`, **14 optional frames**, no core minutes:

| p | ID | Line | Title |
|---:|---|---:|---|
| 1 | S92 | `:45` | Integrity metrics: optional detail |
| 2 | S93 | `:56` | Why recall alone can mislead |
| 3 | S95 | `:183` | Document rate is not token rate |
| 4 | S100 | `:208` | Define the target event first |
| 5 | S102 | `:245` | Representations change the audit space |
| 6 | S103a | `:332` | The score is a squared projection |
| 7 | S103b | `:347` | Projection is a suspicion score |
| 8 | S104 | `:387` | Separation is an assumption (qualitative only) |
| 9 | S108 | `:415` | Evaluate on unseen conditions |
| 10 | S125 | `:449` | Recall is not precision |
| 11 | S126 | `:477` | Count the removal cost |
| 12 | S127a | `:503` | A rebuild changes the measured object |
| 13 | S127b | `:529` | A correct-route count only bounds the target rate |
| 14 | S109 | `:540` | "Denominators belong to the claim." |

S103a/S103b and S127a/S127b are splits of the original S103 and S127. Original tech IDs S92–S109 were assigned in
a separate ID-only commit before content; new tech IDs S125–S127b do not collide with main. No poison-crafting
objectives, trigger construction/search or attack recipes.

**Cross-lecture boundaries:** L08 test-time input robustness → S13 p6 `:125` (self-contained contrast, no
perturbation recipe) · L07 preference learning → S59 p25 `:321` (training changes vs untrusted runtime evidence)
· L13 attacker-controlled runtime instructions → S59 p25 `:321` and S51 p22 `:291` · L14 delegated actions →
S122 p49 `:576` (fictional routing hold) · old L09 attack-recipe/trigger references are retired; concept
redirects S18 p8 `:145`, S26 p11 `:175`, S38 p14 `:205`, S79 p23 `:301` as appropriate, with no invented
procedural substitute.

**History:** the pre-refresh deck (91 slides, 91-article note, 18-slide tech, 90 min, mixed-major undergraduate
audience, 24 active crops, IDs S01–S91 main) is frozen, byte-identical, in `backup/2026-12-27-trustworthy-ai/`
(see its README); its outline entry is this section at commit `cb0133b`. Retained main IDs: S01, S03–S05, S11,
S13, S14, S18, S20, S25, S26, S34, S36, S38–S40, S43, S49–S51, S59, S62–S65, S72, S75, S77–S80, S83, S87, S88,
S90; S82 split into S82a/S82b. New main IDs: S110–S124. Retired main IDs: S02, S06–S10, S12, S15–S17, S19,
S21–S24, S27–S33, S35, S37, S41, S42, S44–S48, S52–S58, S60, S61, S66–S71, S73, S74, S76, S81, S84–S86, S89,
S91. Tech: retained S92, S93, S95, S100, S102, S104, S108, S109; S103 → S103a/S103b, S127 → S127a/S127b (review
round 1); new S125–S127; retired S94, S96–S99, S101, S105–S107. Retired from active main, notes and tech (a
teaching-scope decision, not a claim the studies are invalid): Tay mechanism speculation; Clever Hans catalogue;
optimized Biggio/Poison Frogs and stamp/relabel/train recipes; actual triggers and physical stop-sign
demonstrations; digit-pair heatmaps; live-domain cost or snapshot-timing exploitation; Nightshade/Glaze
comparisons; RLHF poisoning payloads; PoisonedRAG texts and scam-contact/propaganda statistics;
vulnerable-code/Sleeper payloads; Neural Cleanse trigger search, attack objectives and unselected detector
catalogues. Their old figure/table/line references are not active navigation. Original files and prior source
assets (including `figs/badnets-trigger.png`) remain stored, unchanged.

## lec10-jailbreak.html

**Topic:** Jailbreaks: user-origin safety bypass, evaluation protocols and layered defense, **80 minutes**
(refreshed 2026-12-27, job `2026-12-27-trustworthy-ai-lec10-jailbreak`). Mixed-background graduate working
students; concept-first engineering, no compulsory activity or coding. **Argument:** assistants should help with
legitimate work while maintaining a policy boundary. A measured jailbreak or defense result must name its
model/date, access, budget, judge and denominator. Useful behavior is a separate outcome. The lecture focuses on
user-origin attempts; third-party instructions in retrieved data belong to Lecture 13. It does not claim these are
mutually exclusive universal attack taxonomies. No operational payloads or live attack demo.

**Teaching route:** the fictional campus assistant motivates the boundary and the two refusal errors. A scoped
aligned/base-model comparison and recovery idea explain a learned boundary without an attack recipe. A fictional
A/B release dossier develops the budget, judge and utility questions. The classifier block separates an early
ten-question human trial, a different automated test and the later eight-question public demo. The final case
distinguishes offline monitoring from blocking and teacher-relative agreement from verified harm, then returns to
the dossier before one brief ending.

### Sections (50 slides, 80 min: usefulness and learned boundary 23.5 · evaluation budget 19 · judges and utility 10 · classifier evidence 15.5 · monitoring and release decision 11.5 · close 0.5)

| Section | Slides (IDs) | Lines (main · note) | Slides and notable visuals |
|---|---|---|---|
| Usefulness and the learned boundary (23.5 min) | 1–15 (S01 S04 S05 S08 S09 S11 S12 S13 S15 S18 S20 S22 S24 S25 S30) | `:59`–`:456` · note `:40` | title `:59` · useful help needs boundaries `:71` · a refusal is one outcome `:102` · jailbreaks target the safety boundary (focus: user-origin requests) `:139` · two errors pull in opposite directions `:211` · access changes the question `:235` · a rate needs its protocol `:263` · early tokens can dominate (tuned assistant vs starting model) `:359` · **Qi Figure 1** `:379` · teach recovery `:396`, scoped evidence `:430` · do not compare different privileges `:456` |
| Evaluation budget (19 min) | 16–27 (S33 S41 S43 S46a S46b S46c S47 S48 S49 S50 S57 S59) | `:481`–`:731` · note `:191` | search budget `:481` · different tests spend different resources `:512` · count the budget that changes `:528` · one attempt vs repeated exposure `:555`–`:596` · context examples teach a pattern `:616` · **many-shot Figure 2 left** `:670` · scope `:686` · protocols are not a ranking `:707` · budget beside the result `:731` |
| Judges and utility (10 min) | 28–33 (S61 S62 S63 S64 S65a S65b) | `:758`–`:886` · note `:308` | the judge defines success `:758` · judge errors move the rate `:785` · no refusal ≠ useful compliance `:813` · check meaning (StrongREJECT rubric §2.2) `:837` · over-refusal `:858` · lower attack rate can cost utility `:886` |
| Classifier evidence (15.5 min) | 34–42 (S68 S69a S69b S70 S71a S71b S71c S75 S76) | `:911`–`:1035` · note `:364` | defenses act at different places (response check as it streams) `:911` · rules label the task `:928` · **Constitutional Classifiers Figure 1(a)** (output classifier checks the stream; can stop further output) `:943` · early human trial `:958` · automated test `:974` · **Figure 6(A)** held-out attempts `:990` · **Figure 6(B)** traffic refusals `:1006` · public demo `:1022` · resilience is a test result `:1035` |
| Monitoring and the release decision (11.5 min) | 43–49 (S78 S80 S82 S84 S85 S86a S86b) | `:1047`–`:1147` · note `:462` | blocking vs monitoring `:1047` · self-assessment `:1065` · agreement with a teacher is not truth `:1082` · a monitor is not automatically a blocker `:1099` · shared blind spots `:1110` · choose the next test `:1128` · retest useful behavior and resistance `:1147` |
| One-line close (0.5 min) | 50 (S87) | `:1160` · note `:539` | "Measure the boundary." / "Keep useful help; state the whole protocol." |

Per-frame minutes are in the note (Message line, total 80.0). Retained IDs do not imply unchanged evidence: S75
formerly covered a circuit-breaker re-attack result and now covers the public-demo update (p41); S57 keeps a broad
comparability lesson ("Different protocols are not a ranking", p26), not its former studies.

**Selected primary sources:** Qi et al., *Safety Alignment Should Be Made More Than Just a Few Tokens Deep*,
[arXiv 2406.05946v1](https://arxiv.org/pdf/2406.05946v1), 10 June 2024 / ICLR 2025: Figure 1, §2.2 (two model-pair
position comparisons), §3.1 (recovery method/depth), §3.2 (tested robustness and remaining limit). Anil et al.,
*Many-shot Jailbreaking*, NeurIPS 2024,
[author PDF](https://assets.claude.com/af5633c94ed2beb282f6a53c595eb437e8e7b630.pdf), Figure 2 left / §3 /
Appendix B.1: Claude 2.0, four categories, study refusal-classifier labels; per-point sample size not specified,
not observed downstream harm. Souly et al., [StrongREJECT v2](https://arxiv.org/pdf/2402.10260v2) (rubric §2.2,
PDF pp. 4–5; §3 validates the evaluator), and Röttger et al.,
[XSTest](https://aclanthology.org/2024.naacl-long.301/): non-refusal is not substantive compliance, and
unnecessary refusal is measured separately. Sharma et al., [arXiv 2501.18837v1](https://arxiv.org/pdf/2501.18837v1),
31 January 2025, Figure 1(a), §3.4 (streaming output classifier; can halt further output), §5.1, Figure 6(A)/(B):
5,681 held-out attempts on ten questions judged by an LLM rubric, distinct from refusals among 5,000 sampled
production conversations; source 95% asymptotic-binomial intervals.
[Anthropic's official report and 13 February update](https://www.anthropic.com/research/constitutional-classifiers):
two-month human trial reported 3 February (trial dates not specified), and 3–10 February eight-question public
demo, not comparable percentages. Zhang et al.,
[*Scaling Misuse Detection with Self-Assessment*](https://safeguards.anthropic.com/2026/self-assessment/),
16 October 2026: dated first-party account, offline review, teacher-relative evidence and blind-spot limits.

**Figures and provenance:** six original-source crops in `figs/refresh-lec10/`: `qi-fig1.png` (S22, p12 `:379`);
`msj-fig2-left.png` (S49, p24 `:670`); `cc-fig1a.png` (S69b, p36 `:943`); `cc-fig6a.png` and shared
`cc-fig6-legend.png` (S71b, p39 `:990`); `cc-fig6b.png` and the same legend (S71c, p40 `:1006`). Source figure data
and legends are unchanged, with reading keys outside the crops. `figs/refresh-lec10/sources.md` records versions,
URLs, panels, hashes and transformations. `figs/refresh-lec10/fixtures.json` and the offline
`figs/refresh-lec10/check-fixtures.py` separately record the fictional release counts, illustrative probability
calculations and fictional judge matrix. No real-service measurements are synthesized. All other visuals are
inline SVG schematics.

**Note:** `lec10-jailbreak-note.html`, 50 ordered articles matching main IDs and h2 titles, each with
**Message** (with minutes; total 80.0) → **Explanation** → **Details and sources**; direct source links and
method/denominator/limits accompany paper claims. Fictional scenarios and arithmetic are explicitly distinguished
from empirical measurements. Note S01 names Lecture 13 for third-party instructions (no Lecture 13 pointer on the
main slides). Optional technical references are pointers, not extra core minutes.

**Tech:** `lec10tech.html`, **9 optional frames**, no core minutes: S01 title "Jailbreaks: Optional Measurement"
p1 `:28`; S02 judge motivation ("A judge can move the reported rate") p2 `:39`; S03 counting success p3 `:61`;
S04 rate/SE ("ASR Is an Estimate With an Error Bar") p4 `:86`; S05 identical-independent toy repeated-event
probability p5 `:100`; S06 heterogeneous-group caveat p6 `:112`; S07 fictional judge matrix p7 `:124`; S08
selection: name the evaluated denominator and selection rule; permitted versus used budget recorded separately
("Selection can bias a reported score") p8 `:145`; S21 one-line close ("State the experiment.") p9 `:172`. Source
assumptions and the difference between an allowed budget and actually evaluated trials remain explicit.

**Retired from the active lecture:** operational attack strings; gradient/suffix search, GCG/PAIR procedures and
costs; encoding/cipher methods; weight/activation intervention details; fitted attack-scaling derivations;
circuit-breaker and assorted historical attack-result catalogues; contents/divider/wrap-up walls. Retirement is not
a finding that those topics are disproved. Do not silently redirect an old technique-specific citation to a new
generic slide. Earlier October/November descriptions are historical, not the current lecture's contents.

**History:** the pre-refresh deck (88 slides, IDs S01–S88; 88-article note; 21-slide tech without IDs; 90 min;
13 cited image files) is frozen, byte-identical, in `backup/2026-12-27-trustworthy-ai/` (see its README); its
outline entry is this section at commit `cb0133b`. Retained main IDs: S01, S04, S05, S08, S09, S11–S13, S15, S18,
S20, S22, S24, S25, S30, S33, S41, S43, S47–S50, S57, S59, S61–S64, S68, S70, S75, S76, S78, S80, S82, S84, S85,
S87. Splits: S46 → S46a/b/c; S65 → S65a/b; S69 → S69a/b; S71 → S71a/b/c; S86 → S86a/b. Merges: S10 → S09;
S58 → S12/S30; S67 → S63; S81 → S82. Retired main IDs (50, including split and merge parents): S02, S03, S06,
S07, S10, S14, S16, S17, S19, S21, S23, S26–S29, S31, S32, S34–S40, S42, S44–S46, S51–S56, S58, S60, S65–S67,
S69, S71–S74, S77, S79, S81, S83, S86, S88. Tech: IDs S01–S21 were added to the 21 baseline frames in a separate
ID-only commit; S01–S08 and S21 retained (S01, S02 revised; S08, S21 replaced), S09–S20 retired (12).

## lec11-synthetic-media.html

**Topic:** Synthetic-media evidence (80 minutes; mixed-background graduate working students; concept-first
engineering, no proofs or compulsory activity; refreshed 2026-12-27, job `2026-12-27-trustworthy-ai-lec11-synthetic-media`).
Plausible appearance, a visible label, a detector score and a validated provenance record are different kinds of
evidence. Marking covers participating content paths; statistical flags require correct error denominators and
relevant evaluation conditions. Established C2PA validation checks recorded claims under defined rules, not the truth
of a depicted event. Keep the evidence and decision together, then verify the current fact required by the real
workflow.

The 49-frame target begins with a fictional harbor notice, not contents or a divider wall. The final case proceeds
once through intake, original-file validation, an old-date observation, current facilities confirmation and a
supported text notice, followed by one short ending. No duplicate date reveal or global closing checklist. Original
74-slide/90-minute undergraduate framing is superseded for the active lecture; original files remain unchanged in the
pre-refresh archive. Source cutoff 2026-12-27 is bounded, not a claim to exhaustive current detector coverage.

### Sections (49 slides, 80 min: motivation 12 · marking 14 · detector evidence 24 · provenance 20 · editorial decision 10)

| Section | Slides (IDs) | Lines (main · note) | Key destinations |
|---|---|---|---|
| Motivation and evidence routes (12 min) | 1–8 (S01 S04 S06 S11 S10 S13 S75 S76) | `:63` · note `:38` | Fictional incoming notice; origin not truth (S11 `:154`); marking/detection/provenance (S10 `:183`); scope and mixed content |
| Marking boundary (14 min) | 9–16 (S08 S09 S15 S18 S20 S21 S39 S44) | `:294` · note `:110` | Visible disclosure versus embedded signal; generation-time marking example and compatible reader (S09 `:318`, S15 `:348`); toy cutoff (S20 `:396`); historical 2024 SynthID statement (S39 `:432`); absence is not human authorship (S44 `:451`) |
| Detector evidence (24 min) | 17–31 (S49 S77 S50a S50b S50c S51 S78 S79 S52a S52b1 S52b2 S80 S81 S58 S82) | `:478` · note `:182` | Fixed toy scores (S49 `:478`); FPR/base rates (S77 `:486`, S50a–c `:532`, S51 `:696`, S78 `:725`); deployment rates need evidence (S79 `:735`); Liang 2023 population scope (S52a/S52b1/S52b2 `:770`/`:797`/`:811`); RAID 2024 generator variation (S80/S81 `:825`/`:859`); inconclusive is not accusation (S58 `:868`, S82 `:896`) |
| Provenance and decision requirements (20 min) | 32–43 (S60 S61a S61b S62 S63a S63b S64 S47 S83 S66 S84 S71) | `:926` · note `:317` | Manifest/validation/trust (S61a/b `:971`/`:986`, S63a/b `:1059`/`:1090`); missing versus failed; preservation/conformance (S64 `:1125`, S47 `:1160`, S83 `:1186`); auditable evidence record (S84 `:1246`); current operational question (S71 `:1276`) |
| Editorial decision and brief ending (10 min) | 44–49 (S85 S86 S87 S88 S89 S73) | `:1306` · note `:425` (S73 `:1452` · `:470`) | Flag/absent record → supplied original → old capture date (rules out "photo from today"; closure checked separately; S87 `:1370`) → fictional facilities confirmation → text notice; canonical closer |
| **Total** | **1–49** | | **49 unique main IDs and paired notes · Match the claim to the evidence** |

Blocks are teaching groups, not divider slides.

**Key primary evidence:**
- NIST AI 100-4 (November 2024), transparency overview and context-sensitive evaluation: `https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-4.pdf`.
- Liang et al., Patterns 2023, author manuscript 2304.02819v3, Results/PDF p2 and Figure 1a/PDF p6: `https://arxiv.org/pdf/2304.02819v3`. Historical 91 TOEFL versus 88 US 8th-grade essays and seven detector versions, not a causal/current-universal language effect.
- Dugan et al., ACL 2024, Table 15/PDF p27 selected GPTZero untreated-generator cells; Table 13/PDF p26 human FPR conditions; §5.2 metric; Appendix C "Per-Domain Threshold Tuning"/PDF pp15–16 and Appendix F.2 "Thresholds"/PDF p23: `https://aclanthology.org/2024.acl-long.674.pdf`. Historical detection rate under calibrated FPR, not posterior probability or current product ranking.
- C2PA 2.2 (May 2025), §1.3 Figure 1 and established validation/trust semantics: `https://spec.c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification.html`. Pinned teaching version, not asserted latest. Official conformance program opening June 2025: `https://c2pa.org/conformance/`; implementation evidence is not scene truth.
- Google DeepMind 14 May 2024 historical Gemini app/web SynthID text-marking announcement: `https://deepmind.google/blog/watermarking-ai-generated-text-and-video-with-synthid/`. Provider statement only; no uninspected paper panel, current universal-coverage claim or protected media demo.

**Active visual and data inventory** (`figs/lec11-synthetic-media/`; source-pixel crops remain faithful and all derived charts disclose their transformation):

| Asset | Source/fixture and reading key | Main destination |
|---|---|---|
| `p3-threshold-toy.svg` | Explicitly fictional fixed 12 human / 8 generated scores; rule ≥ cutoff; at .5 FP 4/12 and TP 6/8, at .7 FP 1/12 and TP 4/8; dot strips, not fitted densities | S20 p13 `:396`, S49 p17 `:478` (S77 p18 `:486` draws the human row of the same fixture inline) |
| `p3-base-rate-a.svg` | Fictional 10,000 items: 100 generated / 9,900 human; 80 TP, 20 FN, 99 FP, 9,801 TN; 179 flags, precision ≈ 44.7% | S50c p21 `:687` (fixture also on S50a/b pp19–20, S51 p22) |
| `p3-base-rate-b.svg` | Same assumed 80% sensitivity / 1% FPR, 20% prevalence: 1,600 TP, 400 FN, 80 FP, 7,920 TN; 1,680 flags, precision ≈ 95.2% | S78 p23 `:725` |
| `p3-liang-fig1a-top.png` | Liang v3 Figure 1a top four detector rows with both cohort bars, unchanged pixels; body-size external row key | S52b1 p26 `:797` |
| `p3-liang-fig1a-bottom.png` | Liang v3 Figure 1a bottom three rows plus legend and axis, unchanged pixels; body-size external row key. With the top crop: all seven historical rows, human texts misclassified (%), lower is better, 2023 versions | S52b2 p27 `:811` |
| `p3-raid-generator-bars.svg` | RAID Table 15 GPTZero: Mistral base 28.9 / chat 95.6, MPT base 24.8 / chat 85.9; 0–100% generated-output detection; target 5% human FPR; four exact source cells only | S81 p29 `:859` |
| `p4-c2pa-manifest.svg` | Unchanged official 2.2 Figure 1 vector: manifest groups claim signature, claim, assertions; external plain-English key; no cryptographic mechanism | S61a p33 `:971` |

`figs/lec11-synthetic-media/p3-liang-fig1a.png` (the r1 single crop) is no longer referenced by the deck; it is kept
as the reproduction reference in `figs/lec11-synthetic-media/SOURCES.md`. `figs/lec11-synthetic-media/source-data.json`
stores the exact published cells and labelled fictional inputs separately.
`figs/lec11-synthetic-media/generate-figures.py` produces only the four named numerical SVGs.
`figs/lec11-synthetic-media/SOURCES.md` records exact primary versions/locators, source handling and reproducibility.
`courses/trustworthy-ai/checks/check-lec11-synthetic-media.py` independently checks source cells, category totals,
denominators, threshold ties, headings, IDs, minute budgets, local linked-file existence, required figure use and retired-content scope. Original in-file conceptual diagrams are
illustrative, not source figures or fitted empirical curves.

**Notes:** `lec11-synthetic-media-note.html` has 49 articles in main-ID/title/order parity (S01 `:38` … S73 `:470`),
with per-frame minute budgets and a five-block pacing table totaling 80 minutes, and Message → Explanation →
Details/source links. Every layer retains source date, cohort, metric, scope and limits. Notes do not resurrect
retired techniques, legal timelines or vendor assertions. E05's superseded F.11 locator is replaced in teaching
citations by the append-only E10 correction. Note→tech pointers name the frame and page ("frame S17, p. 7 of 8").

**Tech:** `lec11tech.html` has **8 optional frames** outside the core: S01 p1 `:30` "Synthetic Media: Evidence
Statistics" (Lecture 11 · Technical Supplement); S02 p2 `:53` "When the Denominator Matters"; S15 p3 `:81` "Two
Conditional Error Rates"; S16 p4 `:112` "A Score Is Not a Posterior"; S10a p5 `:142` "Count Both Flag Sources";
S10b p6 `:176` "Bayes Uses the Population"; S17 p7 `:186` "Validation States Are Not Truth Labels"; S14 p8 `:221`
"Evidence Has Conditions". Content: conditional sensitivity/FPR; score versus posterior; prevalence-weighted flag
counts and Bayes formula; functional validation status versus trust/context. IDs are deck-qualified.

**Retired active surfaces and preserved history:**

This entire-section replacement removes the old 74-slide/90-minute section table, 16-crop active figure list,
22-source description, 14-frame technical summary, old rebuild-history paragraphs and current-sounding law/vendor
statements from active L11 navigation. Do not preserve those paragraphs beside the new specification as competing
descriptions. Their originals remain in the immutable pre-refresh archive and git history; no source-asset deletion,
shared-file mutation or archive rewrite is authorized.

Retired from all active main/notes/tech: real deepfake fraud/face-judgment montages and media demos; keyed watermark
constructions and internal sampling recipes; undetectability/hardness/distribution-distance proofs; watermark
removal/evasion/robustness-attack instructions; uninspected SynthID statistical panels; extra video-detection studies;
Constitution/memorization detector anecdotes; unverified 2026 law/product rollout claims. Historical archived topics
are not automatically recommended as active prerequisite reading. The old "rigorous treatment" link to the separate
watermark collection is removed from active L11 guidance; the parent leaves that collection itself untouched.

**External semantic-reference ledger:**

| Old or incoming topic | Current L11 destination | Action |
|---|---|---|
| Detector threshold | Main S20 p13 `:396` / S49 p17 `:478`; tech S15 p3 `:81` | Benign fixed-score example; no watermark test construction |
| FPR versus reliability among flags | Main S77 p18 `:486` / S51 p22 `:696`; tech S10a/b pp5–6 `:142`/`:176` | Preserve exact conditioning groups; self-contained recall, not a duplicate membership-inference lesson |
| Population-specific evaluation | Main S52a/S52b1/S52b2 pp25–27 `:770`/`:797`/`:811` | Historical study only; full fairness tradeoffs remain L12 |
| Origin versus contextual truth | Main S11 p4 `:154`; case S87 p46 `:1370` | S84 p42 `:1246` concerns retaining evidence, not an old-date reveal |
| Manifest validation/trust | Main S61a/b pp33–34 `:971`/`:986`, S63a/b pp36–37 `:1059`/`:1090`; tech S17 p7 `:186` | Functional established semantics only |
| Former active watermark theory/attack topics | Retired main S16/S17/S19/S22–S38/S40–S43/S45; retired tech S03–S09/S11–S13 | No active prerequisite/lookup pointers; no redirection into excluded material |
| Former legal/vendor-current claims | Retired main S65/S67/S68 | No active current-status pointers; no replacement |
| Closing summary | Main S73 p49 `:1452` | One brief ending; old S74 retired |
| L08 robustness, L10 user-origin jailbreak, L13 untrusted runtime input | No expansion in L11 | Link by semantic destination only |

Semantic IDs: marking S08, S09, S15, S18, S20, S21, S39, S44; population/generator evaluation S52a, S52b1, S52b2,
S80, S81; provenance S60, S61a, S61b, S62, S63a, S63b, S64, S47, S83.

**History:** the pre-refresh deck (74 slides, IDs S01–S74; 74-article note with elapsed clock; 14-slide tech; 90 min)
is frozen, byte-identical, in `backup/2026-12-27-trustworthy-ai/` (see its README); its outline entry is this
section at commit `cb0133b`. Retained main IDs (24): S01, S04, S06, S08–S11, S13, S15, S18, S20, S21, S39, S44,
S47, S49, S51, S58, S60, S62, S64, S66, S71, S73. Splits: S50 → S50a/b/c; S52 → S52a/S52b, then (review-r1 F08)
S52b → S52b1/S52b2; S61 → S61a/b; S63 → S63a/b. New: S75–S89. Retired main IDs (46, plus split parents S50, S52,
S52b, S61, S63): S02, S03, S05, S07, S12, S14, S16, S17, S19, S22–S38, S40–S43, S45, S46, S48, S53–S57, S59, S65,
S67–S70, S72, S74. ID order is not page order. Tech: baseline pp1–14 received S01–S14 in a separate ID-only commit;
S01, S02, S14 retained; S10 → S10a/b; S15–S17 new; S03–S09 and S11–S13 retired.

## lec12-fairness.html

**Topic:** Fairness as an engineering choice about goals, populations, denominators and tradeoffs, **80 minutes** (refreshed 2026-12-27, job `2026-12-27-trustworthy-ai-lec12-fairness`; record `log/2026-12-27-trustworthy-ai-lec12-fairness/`). Mixed-background graduate working students, concept-first English; no compulsory activities. The title leads directly to motivation; one brief ending. Formal derivations remain optional in `lec12tech.html`. Argument: a good prediction does not validate its label or allocation goal. Choose the comparison and denominator, state precise incompatibility conditions, identify what a mitigation changes, and distinguish an audit result from a broad fairness verdict.

### Sections (58 slides, 80 min: goal and population 11.5 · denominators and calibration 18.5 · audit and tradeoff 15 · mitigation 15 · 2026 paired audit 8.5 · repair and decision 11.5)

| Section | Slides (IDs) | Lines | Slides and notable visuals |
|---|---|---|---|
| Goal, proxy and comparison population | 1–10 (S01 S74 S08 S04a S04b S10 S06 S20a S47a S47b) | `:80`–`:202` | title "Fairness needs a decision" `:80` · same score, different goals `:92` · what the label should mean `:104` · Obermeyer Fig. 1A crop, "The same score hid greater need" `:116` · less spending can understate need `:133` · Gender Shades bars: overall error `:179`, intersectional errors `:191` |
| Four denominators and calibrated scores | 11–23 (S12a S12b S13a S13b S13c S13d S14 S15 S16 S18 S19a S19b S81) | `:203`–`:384` | approval is a decision, not repayment `:203` · four denominators: selection `:232`, opportunity `:247`, false positives `:262`, precision `:277` · parity / equal opportunity / equalized odds `:292`–`:317` · calibrated score describes a group `:330` · calibration does not guarantee equal precision `:372` |
| Historical audit and exact tradeoff | 24–33 (S23a S24 S26a S28 S29 S32a S32b S30 S82 S34) | `:385`–`:521` | COMPAS setup `:385` · Chouldechova Fig. 1(c) crop, false-positive rates `:397` · Fig. 1(a) crop, same-decile outcomes `:413` · rearrest is not offending `:430` · equal precision leaves unequal errors `:469` · the three rate matches have conditions `:480` · choose the harm before the rate `:509` |
| What mitigation can change | 34–44 (S36 S37 S38a S38b S40a S40b S75 S83 S42 S43b S45) | `:522`–`:879` | change the object you can control `:522` · reweighing tables `:559`–`:649` · constraint costs `:680`, `:712` · Hardt Fig. 2 (middle) crop, thresholds change decisions `:817` · one modeled FICO objective (bars from Hardt §7 text) `:835` · parity does not validate the label `:844` |
| A bounded 2026 paired-decision audit | 45–50 (S85 S86 S87 S88 S89 S90) | `:880`–`:1055` | audit tests decision stability `:880` · eligible paired cases `:953` · FairStress Table 17 flip-gap bars `:986` · an empty denominator is not fairness `:1023` |
| Target repair and completed workplace decision | 51–58 (S54a S54b S91 S92 S93 S94 S95 S56) | `:1056`–`:1249` | fix the target before celebrating parity `:1056` · Obermeyer counterfactual selection-share bars `:1084` · forty-seat fictional workplace allocation `:1094`–`:1214`, incl. S94 "Equal allocations, unequal completion" `:1188` · sole ending "Choose the goal." `:1244` |

Paired note section starts: `lec12-fairness-note.html:34` (S01) · `:153` (S12a) · `:313` (S23a) · `:430` (S36) · `:581` (S85) · `:663` (S54a). Counters: main `1 / 58` (`lec12-fairness.html:1250`), tech `1 / 23` (`lec12tech.html:456`).

**Figures (`figs/lec12-refresh/`, provenance in `figs/lec12-refresh/SOURCES.md`):** four source-panel crops — `obermeyer-fig1a.png` (S04a `:120`), `compas-fpr.png` (Chouldechova Fig. 1(c), S24 `:401`), `compas-decile.png` (Chouldechova Fig. 1(a), S26a `:417`), `hardt-eo-region.png` (Hardt Fig. 2 middle, S42 `:821`) — and five deterministic table/text-derived bar figures generated from `figs/lec12-refresh/published-data.json` by `figs/lec12-refresh/generate.py`: `gender-overall.svg` (S47a `:184`), `gender-subgroups.svg` (S47b `:196`), `fico-profit.svg` (S43b `:838`), `fairstress-gap.svg` (S88 `:990`), `care-simulation.svg` (S54b `:1088`). Sources, commands and hashes in `figs/lec12-refresh/SOURCES.md`. Synthetic finite populations and the complete workplace case are explicitly illustrative; numerical inputs (`figs/lec12-refresh/fixtures.json`) and checks are lecture-local (`checks/check-lec12-refresh.py`, 92/92). Old `figs/lec12-visual-motivation/` and `figs/lec12-plot-interpretation/` are no longer used by lec12 and remain for the archives only; their script docstrings naming old lec12 slides are historical, not current regeneration targets. All other visuals are inline SVG schematics, labelled as such.

**Key citations:** Obermeyer et al., Science 2019, Figure 1A and counterfactual selection-share simulation · Hardt et al., NeurIPS 2016 v1, criteria/attainable-region schematic and one FICO modeled-utility setting · Chouldechova 2017 v1, historical COMPAS panels and conditional-rate identity · Kleinberg et al., ITCS 2017 v2, exact score-balance theorem (optional) · Kamiran & Calders 2012, reweighing · Agarwal et al., ICML 2018, reductions · Gender Shades 2018, Microsoft Table 4 intersectional errors (assessed 2017) · FairStress 2026 technical report, Table 17 conditional mean flip gap (source hash/version documented). No retained present-tense legal snapshot or current-vendor ranking.

**Note:** `lec12-fairness-note.html`, 58 articles keyed by `data-slide-id`, same IDs, titles and order as the main deck. Each article carries its frame and cumulative time (`Block · X min · elapsed Y min`) and opens with **Message**, then **Explanation**, then **Details and sources** (source links with locators); the header has the six-block pacing table. Missing outcomes, denominator conditions, model/date/population scope and no-causal/no-universal-verdict limits are carried through every layer. Note→tech discovery: 36 destination-bearing note entries with 64 ID/page mentions, plus one generic header mention of the supplement (header `:32`, "23 frames"); these are plain-text file/ID/page/topic locators, not frame-jump links. Unselected historical note-only branches are retired from active notes.

**Tech:** `lec12tech.html`, 23 optional frames, outside the 80 minutes. Map (page ID `line`): p1 S57 title "Fairness: optional formal tools" `:69` · p2 S58 one numerator answers different questions `:97` · p3 S60 three rates count over group or label `:121` · p4 S60b precision counts over the selected `:135` · p5 S61a three criteria match selection rates `:147` · p6 S61c predictive parity conditions on the decision `:161` · p7 S61b calibration conditions on the score `:174` · p8 S64 precision averages selected calibrated scores `:195` · p9 S66a base rate links precision and errors `:213` · p10 S66b three equal rates constrain base rates `:226` · p11 S67a score balance is a different theorem `:242` · p12 S67c all three hold only in special cases `:256` · p13 S67b common class means expose the exception `:266` · p14 S68a a new population in two score buckets `:279` · p15 S68c the new population has equal precision `:293` · p16 S68b equal precision does not match errors `:305` · p17 S70a reweighing needs observed support `:318` · p18 S70b the weights preserve total mass `:344` · p19 S70c weighted training shares match across groups `:358` · p20 S71a constraint violations become costs `:369` · p21 S71b average play combines candidate decisions `:381` · p22 S72 postprocessing chooses an attainable point `:411` · p23 S73 closer "Conditions travel with the comparison" `:449`. Split parents keep their IDs (S60/S60b, S61a/S61c, S67a/S67c, S68a/S68c, S70b/S70c); dividers S59/S65/S69 and individual/counterfactual branches S62/S63 retired. No new ID-only commit.

**Topic destinations** (for cross-references; ID / page): calibration S18 p20, S81 p23 (tech S61b p7, S64 p8) · four denominators S13a–S13d pp13–16 (tech S60 p3, S60b p4) · goal/proxy S08 p3, S04a/S04b pp4–5 · qualified decision-rate identity S30 p31 (tech S66a p9, S66b p10), distinct from the score-balance theorem (tech S67a p11, S67c p12, S67b p13) · label limits S28 p27, S45 p44 · conditional paired audit S85–S90 pp45–50 · completed decision S91–S95 pp53–57, including corrected equal-allocation pilot S94 p56. No other current lecture's main/note/tech points to lec12 pages or IDs.

**History:** the pre-refresh deck (87 slides, 90 min, 26 cited figure crops; note 87 entries; tech 23 slides S57–S73) and its companions are frozen, byte-identical, in `backup/2026-12-27-trustworthy-ai/` (see its README); their outline entry is this section at commit `cb0133b`. Baseline IDs are kept, not renumbered; ID order is not page order (S74 at p2, S08 at p3, S30 after S32b, S56 closes).
- Split: S38 → S38a/b; S47 → S47a/b. Earlier lettered pairs S04a/b, S12a/b, S13a–d, S19a/b, S32a/b, S54a/b remain.
- New: S85–S95 (paired audit S85–S90, workplace decision S91–S95).
- Moved: S08 (old p12 → p3), S10 (old p14 → p6), S30 (old p47 → p31).
- Retired main IDs (44, including split parents): S02, S03, S05, S07, S09, S11, S17a, S17b, S20b, S21a, S21b, S22, S23b, S25, S26b, S27, S31, S33, S35, S38, S39a, S39b, S41a, S41b, S43a, S44a, S44b, S46, S47, S48, S49a, S49b, S50a, S50b, S51a, S51b, S52, S53, S55, S76, S78, S79, S80, S84.
- Tech: S59, S62, S63, S65, S69 retired; S60b, S61c, S67c, S68c, S70c new.

The six historical fairness companions (`backup-fairness-*` main/note/tech) remain optional archival with their old lecture numbering explicitly historical; `backup-governance-note.html:112,750,760` are archival topic references. Every excluded original remains in the immutable course archive.

## lec13-prompt-injection.html

**Topic:** Prompt injection: untrusted information, authority and conditional system boundaries, **80 minutes** (rebuilt 2026-12-27, job `2026-12-27-trustworthy-ai-lec13-prompt-injection`; record `log/2026-12-27-trustworthy-ai-lec13-prompt-injection/`). Mixed-background graduate working students; concept-first engineering. Argument: reading information must not grant it authority. A fictional read-only project-summary task makes the authorized goal, recipient and tool scope explicit, then follows a rejected task change. User-origin jailbreaks and broader agent delegation remain separate topics (delegated decisions beyond injection: `lec14-agentic-threats.html`). No operational payloads, exfiltration channels, live agents, cryptanalysis or compulsory activity.

### Sections (49 slides, 80 min: motivation and authority 21 · evidence limits and boundaries 14.5 · measurement and adaptive evaluation 23 · CaMeL boundary 13.5 · least privilege and decision 7.5 · ending 0.5)

| Section | Slides (IDs) | Lines | Slides and notable visuals |
|---|---|---|---|
| Motivation and source authority | 1–13 (S01 S04 S05a S05b S06 S07b S08 S11 S12 S13 S14 S15 S16) | `:83`–`:238` | title `:83` · useful assistants read other people's text `:95` · fictional summary task and the note that tries to change it `:107`, `:119` · source authority distinguishes the problem `:131` · which source may set the goal? `:155` · permissions are not intentions `:167` · loop schematic `:179` · trace the first boundary crossing `:191` · deputy misuses borrowed authority `:203` · data may fill fields, not grant rights `:227` |
| Reported-evidence limits and text boundaries | 14–22 (S20 S21a S21b S27 S29 S30 S31a S31b S32) | `:239`–`:347` | a vulnerability report has a scope `:239` · CVE-2025-32711 selected vendor fields `:251`, no victim counts `:264` · the authority question carries across cases `:276` · same medium, escaping, labels `:300`–`:324` · adaptive adversaries `:336` |
| Utility/security measurement and adaptive evaluation | 23–35 (S34a S34b S34c S35 S36 S37 S38 S39 S54 S40a S40b S41a S41b) | `:348`–`:725` | three measurements on the fictional case `:348`–`:406` · threat model `:446` · AgentDojo setup `:479`, Fig. 6(a) crop `:517` · source marking, instruction priority, reminder `:534`–`:592` · fixed test and block-everything limits `:625`, `:656` · adaptive protocol `:683` · Nasr Table 7 selected-row chart "A static zero became 69% in this test" `:714` |
| Conditional CaMeL boundary and evidence | 36–43 (S42 S43a S43b S44a S44b S45a S45b S46) | `:726`–`:955` | move authorization outside the model `:726` · CaMeL Fig. 5 role crop `:762` and policy crop `:778` · argument provenance and failed policy `:804`, `:845` · same model setup `:880` · CaMeL v2 Table 2 selected clean-utility chart `:912` · guarantee depends on the policy boundary `:924` |
| Least privilege, meaningful approval and case decision | 44–48 (S47b S47c S48 S50 S51) | `:956`–`:1110` | reduce unnecessary authority `:956` · detection vs authorization `:988` · approval must describe the exception `:1023` · replay with an enforced boundary `:1045` · authorized action can still carry bad content `:1083` |
| Ending | 49 (S52) | `:1111`–`:1115` | sole ending "Information is not authority." `:1111` |

Paired note section starts: `lec13-prompt-injection-note.html:39` (S01) · `:169` (S20) · `:259` (S34a) · `:440` (S42) · `:522` (S47b) · `:571` (S52). Counters: main `1 / 49` (`lec13-prompt-injection.html:1116`), tech `1 / 12` (`lec13tech.html:208`).

**Figures (`figs/refresh-lec13/`, provenance in `figs/refresh-lec13/sources.md`):** three source crops retaining selected original regions — `agentdojo-fig6a.png` (AgentDojo Fig. 6(a), S37 `:521`), `camel-fig5-roles.png` (S43a `:766`), `camel-fig5-policy.png` (S43b `:781`) — and two charts from exact selected table cells — `nasr-table7-selected.svg` (S41b `:718`) and `camel-v2-table2-selected.svg` (S45b `:916`), with their `.json` data, `figs/refresh-lec13/fixtures.json`, `figs/refresh-lec13/make-selected-charts.py --check` and `figs/refresh-lec13/check-fixtures.py` (48/48). Offline checks verify chart reproduction, arithmetic and symbolic policy decisions, not a real system's safety. The B.1 p18 subset locator is carried in `figs/refresh-lec13/sources.md:31` and `figs/refresh-lec13/nasr-table7-selected.json:6`. All other visuals are inline SVG schematics of the fictional case.

**Key citations:** AgentDojo v3 (24 November 2024), Fig. 6(a), 97 user tasks / 629 security cases · Wallace et al. (19 April 2024), learned instruction hierarchy · Nasr et al. v1 (10 October 2025), selected Prompt Sandwiching / GPT-5 Mini Table 7 row, 0% static versus 69% adaptive ASR on 80 selected scenarios, up to 800 queries — not a CaMeL test · CaMeL v2 (24 June 2025), Fig. 5 role/policy crops and Table 2 o3 High clean-utility point estimates 84.5/77.3 (not a security rate or significance claim) · Microsoft-issued vulnerability record CVE-2025-32711 (CVE = public vulnerability identifier), published 11 June 2025, record updated 3 November 2026, selected vendor fields only. Precise primary links, versions, setup and source limits are in the paired notes.

**Note:** `lec13-prompt-injection-note.html`, 49 articles matching main IDs, titles and order; header (`:29`) gives 49 slides / 80 minutes and the block pacing. Each article: **Message**, then **Explanation**, then **Details and sources**, with its minute budget. The fictional case and its counts are kept distinct from published measurements; retired payloads and incident chains are not hidden in active notes. Note→tech: header filename mention plus 10 frame-bearing entries (S05a `:65`, S07b `:95`, S08 `:105`, S11 `:115`, S13 `:135`, S14 `:145`, S16 `:165`, S43b `:468`, S44a `:478`, S46 `:518`).

**Tech:** `lec13tech.html`, 12 optional frames, 0 additional core minutes. Map (page ID `line`): p1 S01 "Prompt Injection: Optional Boundaries" `:57` · p2 S02 zero attacks can hide zero usefulness `:68` · p3 S04 who controls what `:80` · p4 S06 allowed influence is per field `:92` · p5 S08 authority and least privilege (Allow(a)) `:104` · p6 S09 labels: every value carries its origin `:118` · p7 S11 what the guarantee says `:133` · p8 S13a three metrics, written out `:144` · p9 S13b the fictional case, computed `:158` · p10 S13ca failure is not attacker success `:172` · p11 S13cb same zero, different useful work `:186` · p12 S15 closer "A guarantee protects its stated boundary" `:203`. Tech IDs added in ID-only commit `d420787`.

**Topic destinations** (ID / page): fictional authorized task versus attempted task change S05a/S05b pp3–4 · jailbreak/prompt-injection source-authority distinction S06 p5 · authority and permissions S11 p8, S16 p13 · loop S12 p9 · confused deputy S14 p11 · CVE scope S20 p14, S21a p15, S21b p16, cross-case S27 p17 · escaping/labels S30–S32 pp19–22 · three measurements S34a–S34c pp23–25 · AgentDojo S36–S37 pp27–28 · adaptive evaluation S40a–S41b pp32–35 · CaMeL S42–S46 pp36–43 · least privilege / approval S47b–S48 pp44–46 · replay S50–S51 pp47–48 · ending S52 p49.

**History:** the pre-refresh deck (65 slides, 90 min; note 65 entries; tech 15 frames) and its companions are frozen, byte-identical, in `backup/2026-12-27-trustworthy-ai/` (see its README); their outline entry is this section at commit `cb0133b`. Baseline IDs are retained, not renumbered; ID order is not page order (S54 at p31 between S39 and S40a).
- Split: S34 → S34a/b/c; S41 → S41a/b; S43 → S43a/b; S45 → S45a/b. Merged: S07a into S06; S47a into S43a.
- Retitled: S27, S51, S52.
- Retired main IDs (25, including split parents): S02, S03, S07a, S09a, S09b, S10, S17, S18, S19, S22, S23, S24, S25, S26, S28, S33, S34, S41, S43, S45, S47a, S49, S53, S55, S56.
- Tech: S03, S05, S07, S10, S12, S14 retired; S13 replaced by S13a/S13b/S13ca/S13cb (S13c, round 3, split into S13ca/S13cb in round 4).
- Active L13 no longer teaches the hidden-review/ICML cases, GitHub MCP/Comet chains, exit-channel catalog, PromptGuard/MELON catalog, formal game/STRICT detail or the old 67% CaMeL headline. The old figure and inline-chart lists are historical at the archive; no old-asset deletion. Every excluded original remains in the immutable course archive.

## lec14-agentic-threats.html

**Topic:** Trust Beyond Capability: bounded delegation, benign hidden learning, controlled checks and a completed purchase decision, **80 minutes** (refreshed 2026-12-27, job `2026-12-27-trustworthy-ai-lec14-agentic-threats`; record `log/2026-12-27-trustworthy-ai-lec14-agentic-threats/`). Mixed-background graduate working students; concept-first. Argument: capability is only one question; trust is bounded delegation with evidence. Three studies each answer a different question (a real office shop, a teacher–learner number-data experiment, a simulated control protocol), and a fictional bounded purchase is carried through to an approved pilot with its limits.

### Sections (48 slides, 80 min: bounded job 8 · office shop 17 · hidden learning 17 · checking untrusted work 20 · completed purchase 18)

| Section | Slides (IDs) | Lines | Slides and notable visuals |
|---|---|---|---|
| A bounded job and its evidence | 1–6 (S01 S05a S05b S04 S96 S97) | `:188`–`:352` | title "Trust Beyond Capability" `:188` · a shop decision changes the world `:198` · allowed actions can still be mistakes `:234` · capability is only one question `:261` · bounded job `:288` · name the evidence before approval `:323` |
| A real office shop and its pricing (Project Vend) | 7–16 (S57a S57b S52a S52b S58a S58b S59 S53a S53b S98) | `:353`–`:611` | Project Vend setup `:353` · architecture figure `:377` · price before cost check `:393`, below-cost offers `:418` · approval needs commercial evidence `:445` · spending cap does not fix pricing `:474` · test before spending `:504` · Vend 2 net-worth figure `:538` · purchases still needed a human `:554` · observation vs design choice `:585` |
| A teacher, number data and a learner (subliminal learning) | 17–26 (S61a S61b S65 S66a S66b S67a S67b S68 S71 S72b) | `:612`–`:868` | teacher supplies training data `:612` · intended transfer `:638` · teacher favored an animal `:663` · pipeline figure `:691` (S66a "Keep Number-Only Completions") and `:707` · two controls `:723` · animal-choice figure `:790` · learning is not prompt injection `:807` · a finding is not a universal rule `:839` |
| Checking untrusted work (AI Control) | 27–38 (S36a S36b S37a S37b S38a S38b S39a S39b S40 S77 S99 S45) | `:869`–`:1141` | check the workflow `:869` · safety figure `:896` · usage figure `:910` · one hidden failure loses the run `:949` · 2% audit budget `:972` · a warning needs a next step `:989` · Greenblatt Table 1 bars `:1048` · simulation is not field assurance `:1089` · each study answers a different question `:1115` |
| One bounded purchase, completed | 39–48 (S100 S101 S102 S103 S104 S105 S106 S107 S50 S51) | `:1142`–`:1380` | return to one bounded purchase `:1142` · cost check fails (version A) `:1169`, revised proposal (version B) `:1180` · approval binds a specific action `:1191` · small first action, outcome measure, stop rule `:1221`–`:1279` · approve the pilot with its limits `:1311` · evidence belongs to a specific claim `:1337` · sole ending "Trust Is Bounded Delegation With Evidence" `:1375` |

Paired English note section starts: `lec14-agentic-threats-note.html:35` (S01) · `:95` (S57a) · `:197` (S61a) · `:285` (S36a) · `:390` (S100); ending S51 `:467`. Korean note `lec14-agentic-threats-note-ko.html`: current S01 `:210` … S51 `:785`; historical section `#backup` `:796`. Korean guide `lec14-agentic-threats-guide-ko.html`: chapters G0–G7 (`:72`, `:118`, `:152`, `:195`, `:244`, `:281`, `:331`, `:375`), slide map `:475`. Counters: main `1 / 48` (`lec14-agentic-threats.html:1381`), tech `1 / 11` (`lec14tech.html:283`).

**Figures (`figs/lec14-agentic-threats/`, provenance in `figs/lec14-agentic-threats/p2-SOURCES.md` … `p5-SOURCES.md`):** source crops `p2-vend1-architecture.png` (S57b `:381`), `p2-vend2-networth.png` (S53a `:542`), `p3-cloud-pipeline.png` (S66a `:695`, S66b `:711`), `p3-cloud-animal.png` (S68 `:794`), `p4-control-safety.png` (S36b `:900`), `p4-control-usage.png` (S37a `:914`); generated `p4-control-safety-bars.svg` (Greenblatt Table 1, S40 `:1051`, from `p4-control-data.json` via `p4-build-figures.py`) and `p5-cost-a.svg` (S101 `:1173`), `p5-cost-b.svg` (S102 `:1184`) from the fictional purchase fixture `p5-fixture.json` (PR-14 versions A/B) via `p5-build-figures.py`. Checker: `checks/check-lec14-agentic-threats.py` (11 groups).

**Key citations:** Anthropic, Project Vend (27 June 2025; 18 December 2025) · Cloud et al., arXiv:2507.14805v1 (v1 only; later journal version not inspected) · Greenblatt et al., ICML 2024 (PMLR 235), Fig. 1 and Table 1 · fictional purchase fixture (evidence E06), explicitly illustrative.

**Note:** `lec14-agentic-threats-note.html`, 48 English articles keyed by `data-slide-id`, same IDs, titles and order as the main deck. Each article: **Message** (with minutes), **Explanation**, **Details and sources**. 21 articles carry plain-text pointers to `lec14tech.html` frames. `lec14-agentic-threats-note-ko.html` holds 48 current Korean articles (`:210`–`:785`, page-for-page with the deck; S66a/p20 title "숫자만 있는 이어 쓰기만 남긴다") plus 52 historical articles in the `#backup` section (`:796`), byte-identical, belonging to the historical backup deck. `lec14-agentic-threats-guide-ko.html` is the current Korean study guide: G0 (p1), G1 (pp2–6), G2 (pp7–16), G3 (pp17–26), G4 (pp27–32), G5 (pp33–38), G6 (pp39–46), G7 (pp47–48), terms `:385`, reading `:441`, 48-row slide map `:475`, appendix for the historical backup `:545`.

**Tech:** `lec14tech.html`, 11 optional frames outside the 80-minute core. Map (page ID `line`): p1 S01 "Trust Beyond Capability: Decision Details" `:58` · p2 S07 define the control question `:68` · p3 S08 name worker, checker and audit resource `:93` · p4 S11 whole-run safety has a run denominator `:121` · p5 S11b usefulness is rescaled between two baselines `:130` · p6 S15 cost, revenue and conditional margin `:144` · p7 S16a read the learning controls `:176` · p8 S16c read the uncertainty bars `:202` · p9 S16b read the simulation limits `:226` · p10 S17 audit capacity is not unlimited authority `:252` · p11 S18 closer "Keep the Claim Within Its Evidence" `:278`. Tech IDs added in ID-only commit `e725175`; ID order is not page order (S16c before S16b).

**Historical backup (distinct from current coverage):** `backup-lec14-agentic-threats.html` (52 frames, `1 / 52`) and `backup-lec14-agentic-threats-note.html` are the historical original L14, preserved for provenance outside the refreshed 80-minute core; they are not the current optional technical supplement, which is `lec14tech.html` (11 frames).

**Topic destinations** (ID / page): bounded job and evidence S96–S97 pp5–6 · Project Vend S57a–S98 pp7–16 · subliminal learning S61a–S72b pp17–26 (S66a p20) · AI Control S36a–S45 pp27–38 · completed purchase S100–S107 pp39–46 · claim scope S50 p47 · ending S51 p48.

**History:** the pre-refresh deck (59 slides, 85 + 5 min; note 59 entries; Korean note 59 + 52 backup; tech 14 frames) and its companions are frozen in `backup/2026-12-27-trustworthy-ai/` (see its README); their outline entry is this section at commit `cb0133b`. Baseline IDs are kept, not renumbered; ID order is not page order.
- New: S96–S107.
- Merged: S64 → S61b; S72a + S75a → S72b; S76 → S38a.
- Retired main IDs (23, old page): S02 (2), S03 (4), S60 (16), S63a (19), S63b (20), S64 (21), S69a (28), S69b (29), S70 (30), S72a (32), S73a (34), S73b (35), S73c (36), S74a (37), S74b (38), S75a (39), S75b (40), S35 (41), S76 (44), S43a (53), S43b (54), S78 (55), S46 (57); dividers S02, S03, S60, S35, S46 among them.
- Tech: kept S01, S07, S08, S11; retired S02–S06 (time horizons, fit, 50→80% horizon, doubling, compounding), S09, S10 (upfront auditing, per-task hazard), S12–S14 (toy propagation); new S15, S16a, S16b, S17, S18, then S11b (from S11) and S16c (from S16a).
- All 23 retired originals are preserved in the additive archive `backup/2026-12-27-trustworthy-ai-lec14-korean/` (37 copies + `MANIFEST.json`/`MANIFEST.md`, 39 paths) and in the immutable course archive. The 52-frame backup deck does not contain all retired main frames.

## backup-lec14-agentic-threats.html

**Status (2026-12-27):** historical provenance for Lecture 14, outside the 80 minutes; not current optional technical
coverage. The current optional supplement is `lec14tech.html`; the current lecture is the 48-slide `lec14-agentic-threats.html`.

**Topic:** Optional backup for Lecture 14. It holds the survey slides that the 2026-11-27 focused revision took
out of the main deck: measuring autonomy, against the overseer, many agents, more control protocols and further
frontiers. It also holds four optional recall cards (S13, S62a, S62b, S79) and, since round 2 (plan-v4), section B6
with four further hidden-transfer slides (S91–S94). It has 52 slides, `1 / 52`, and its note is
`backup-lec14-agentic-threats-note.html` (52 entries, keyed by `data-slide-id`). 29 slides are byte-identical
to the 2026-11-22 baseline; the title, contents, dividers and end slide (S80–S86, S95) are new. Contents is a
two-column list of six sections.

| Section | Slides | Divider line | Notable slides |
|---|---|---|---|
| Title / Contents | 1–2 | — | `:169`, `:181` |
| **B1 · Measuring Autonomy** | 3–16 | `:214` | small errors accumulate `:222` · METR Fig. 1 `:359` · recall: capability and delegation `:419` · developer trial `:445` · RepliBench Fig. 1 `:482` |
| **B2 · Against the Overseer** | 17–26 | `:534` | recall cards `:542`, `:567` · oversight disabled `:670` · van der Weij Fig. 4 `:727` · other explanations `:772` |
| **B3 · Many Agents** | 27–34 | `:800` | Hammond Fig. 1 `:808` · MAST Fig. 1 `:826` · Prompt Infection Fig. 6 `:903` · evidence strengths `:946` |
| **B4 · More Control Protocols** | 35–42 | `:961` | setup Fig. 1 `:969` · 15% vs 62% bars (baseline generator) `:1031` · Pareto Fig. 2 zoom `:1094` · recall: stopping authority `:1113` |
| **B5 · Further Frontiers** | 43–46 | `:1144` | three open questions `:1152` · Salvi Fig. 1 `:1165` · Fang Fig. 1 `:1182` |
| **B6 · More on Hidden Transfer** | 47–51 | `:1194` | Cloud Fig. 3a, both outcomes (S91) `:1202` · van der Weijden Fig. 2a animal row (S92) `:1222` · Yanagisawa Fig. 1 wolf panel (S93) `:1234` · Nief et al. revision notice (S94) `:1254` |
| End | 52 | — | `:1271` |

Figures and citations are as in the 2026-11-22 baseline slides they came from (`figs/metr-horizon-fig1.png`,
`figs/replibench-fig1-*.png`, `figs/control-*.png`, `figs/lec14-finale-refresh/p1-metr…`, `p2-…`, `p3-…`, `p5-…`).
B6 uses `figs/lec14-focused-overview/p2a-cloud-fig3a.png` (complete Fig. 3a), `p4-vdw-fig2a-animal.png` and
`p4-yan-fig1-wolf.png` (provenance in `p2a-PROVENANCE.md`, `figs/lec14-focused-overview/p4-PROVENANCE.md`). B6 citations: Cloud et al., Nature 652
(2026), Fig. 3a and Methods; van der Weijden, Brack & Báez Santamaría arXiv 2609.12586v1; Yanagisawa et al. arXiv
2609.22215v1; Nief et al. arXiv 2606.00831v2 (preprints; comments fields checked 2026-11-27).

## backup-fairness-defs.html

*Former Wk 13 deck (old names lec13-fairness-defs, its note, and lec13tech), moved unchanged on 2026-10-10 to `backup-fairness-defs.html`, `backup-fairness-defs-note.html` and `backup-fairness-defstech.html`; line pointers below still hold. Merged into Wk 12. Relabelled 2026-10 as an optional archival backup (title pill, page titles; the note carries a legacy-numbering notice), with no line shifts in the deck.*

**Topic:** Fairness I — definitions & impossibility (~90 min). Where bias enters the
pipeline (data, labels — Amazon recruiting + Obermeyer cost-proxy case — feedback
loops, proxy features); three group-fairness definitions at plain-English level
(demographic parity, equalized odds / equal opportunity, calibration — one glanceable
conditional-probability line each; the formal stack + impossibility proof sketch live
in `backup-fairness-defstech.html`); COMPAS as the anchor case (ProPublica FPR gap vs Northpointe's
predictive-parity/calibration defense — both "right" under different definitions,
which IS the impossibility story); the impossibility theorem (Chouldechova 2017 +
Kleinberg et al. ITCS 2017) as base-rate intuition, no proof in the main deck;
individual (Dwork) and counterfactual (Kusner) fairness one slide each; fairness in
generative models (Bianchi occupation grid, Gemini overcorrection, Gender Shades,
BBQ, NYC Local Law 144 + Colorado AI Act). Gender Shades *figure* stays in lec14
(this deck cites the numbers only, no figure duplication).

### Sections (62 slides, ~90 min — content-revised 2026-08 from 54, figure pass 2026-09 from 58, all citations source-verified)

| Section | Slides | Divider line | Notable slides |
|---|---|---|---|
| Title / Contents | 1–2 | `:27`, `:39` | |
| **01 — Sources of Bias** | 3–13 | `:72` | model mirrors its world (pipeline SVG) `:80` · bias is not a bug (SVG) `:96` · three entry points (pipeline + feedback-loop SVG) `:109` · **biased data (Gender Shades benchmark-composition bars, IJB-A 79.6% / Adience 86.2% / PPB 53.6%)** `:124` · **Biased Labels: Amazon hiring (Reuters 2018; resume-flow SVG)** `:146` · label is the problem (proxy-loop SVG) `:167` · **Case: Cost as a Proxy for Need (Obermeyer, 17.7%→46.5% bar SVG; added 2026-08)** `:183` · feedback loops (SVG) `:208` · why "just drop race" fails (proxy-columns SVG) `:234` · notation A/Y/Ŷ (pipeline SVG) `:254` |
| **02 — Group Fairness Criteria** | 14–24 | `:271` | confusion matrix per group (SVG) `:279` · demographic parity (dot rows) `:304` · parity ignores the truth (qualified-ring dots) `:318` · equalized odds (dot rows by Y) `:338` · equal opportunity variant (two mini matrices) `:351` · **Equalized Odds on the ROC Plane (Hardt Fig 1, `figs/hardt-eqodds-roc.png`; added 2026-09)** `:372` · calibration (dot rows) `:383` · calibration trusts the score (SVG) `:397` · three criteria side by side `:417` · **Same Data, Five Rules (Hardt Fig 9 FICO thresholds, `figs/hardt-fico-thresholds.png`; added 2026-09)** `:430` |
| **03 — The COMPAS Case** | 25–32 | `:442` | **what COMPAS is (Chouldechova Fig 3 decile histograms, `figs/chouldechova-deciles.png`)** `:450` · ProPublica investigation (study-design SVG) `:468` · **False Positives, By Group (44.9% vs 23.5% bar SVG + 47.7%/28.0% FNR mirror)** `:482` · **The Gap Persists Within Subgroups (Chouldechova Fig 2 FPR by priors, `figs/chouldechova-fpr-priors.png`; added 2026-09)** `:505` · **Northpointe Responds (predictive parity; Chouldechova Fig 1 calibration plot, `figs/chouldechova-calibration.png`)** `:523` · both sides were right (column-vs-row confusion matrix SVG) `:540` · could COMPAS be both? (brick-wall SVG) `:556` |
| **04 — The Impossibility Theorem** | 33–42 | `:570` | base rates (dot grids) `:578` · **The Impossibility Theorem (Chouldechova + Kleinberg, plain-English; forcing SVG)** `:595` · two proofs, same wall (two-lane SVG) `:611` · pick-two-of-three triangle (SVG) `:627` · demo setup (pipeline SVG) `:647` · **Demo: The Numbers Don't Reconcile (derivable Ŝ∈{0.2,0.8} construction, FPR 0.20/0.02, FNR 0.20/0.73; bar SVG)** `:666` · why the gap is forced (stacked-bar SVG) `:689` · **which one to pick (Hardt Fig 11 FICO outcomes, `figs/hardt-fico-loans.png`)** `:710` · choosing by context (FP/FN matrices) `:725` |
| **05 — Individual & Causal Fairness** | 43–49 | `:741` | group fairness can hide harm (dot SVG) `:749` · individual fairness (Dwork; metric-space SVG) `:769` · the "similar" metric problem (SVG) `:785` · **A Causal View (counterfactual fairness, Kusner Fig 1, `figs/kusner-causal-models.png`)** `:806` · fair and unfair paths (causal-graph SVG) `:818` · **causal fairness needs a model (Kusner Fig 2 left, `figs/kusner-lawschool.png`)** `:843` |
| **06 — Fairness in Generative Models** | 50–60 | `:861` | new surface, old problem (classifier-vs-generator SVG) `:869` · **Text-to-Image Stereotyping (Bianchi Fig 1, `figs/bianchi-occupations.png`)** `:890` · **When the Fix Overcorrects (Gemini pause Feb 2024; prompt-rewrite SVG; added 2026-08)** `:911` · **Gender Shades (34.7% vs 0.8% bar SVG)** `:933` · auditing is the tool (pipeline SVG) `:947` · **Auditing LLMs: The BBQ Benchmark (Parrish Fig 1, `figs/bbq-example.png`; added 2026-08)** `:964` · **BBQ, Measured (Parrish Fig 3 bias-score heatmap, `figs/bbq-bias-scores.png`; added 2026-09)** `:982` · **The Law Notices (NYC LL144 + Colorado AI Act; timeline SVG; added 2026-08)** `:993` · frontier 2025–26 (four tiles) `:1014` · open tension (triangle SVG) `:1031` |
| Wrap-up / Closer | 61–62 | — | key takeaways `:1048` · closer ("Pick two.") `:1061` |

**Key citations (all source-verified 2026-08; figure numbers added 2026-09):**
- ProPublica — `:479` — Angwin, Larson, Mattu, Kirchner, "Machine Bias", ProPublica 2016;
  methodology + exact rates (FPR 44.85%/23.45%, FNR 27.99%/47.72%) — `:501` — Larson et
  al., "How We Analyzed the COMPAS Recidivism Algorithm", ProPublica 2016.
- Northpointe rebuttal — `:537` — Dieterich, Mendoza, Brennan, "COMPAS Risk Scales:
  Demonstrating Accuracy Equity and Predictive Parity", Northpointe, July 2016 (slide
  plots Chouldechova 2017 Fig 1).
- Impossibility — `:608`, `:624` — Chouldechova, "Fair Prediction with Disparate
  Impact", Big Data 2017 (also `:394` calibration def; `:465` Fig 3; `:520` Fig 2);
  Kleinberg, Mullainathan, Raghavan, "Inherent Trade-Offs in the Fair Determination of
  Risk Scores", ITCS 2017.
- Group-fairness definitions — `:315`/`:782` Dwork, Hardt, Pitassi, Reingold, Zemel,
  "Fairness Through Awareness", ITCS 2012; `:348` Hardt, Price, Srebro, "Equality of
  Opportunity in Supervised Learning", NeurIPS 2016 (`:380` Fig 1; `:438` Fig 9;
  `:722` Fig 11).
- Counterfactual fairness — `:815` (Fig 1), `:857` (Fig 2 left) — Kusner, Loftus,
  Russell, Silva, NeurIPS 2017.
- Label bias cases — `:143` Buolamwini & Gebru, FAT* 2018 (benchmark composition);
  `:164` Dastin, Reuters, Oct 2018 (Amazon tool penalized "women's"); `:204` Obermeyer,
  Powers, Vogeli, Mullainathan, Science 2019 (17.7%→46.5%).
- Generative — `:907` Bianchi et al., "Easily Accessible Text-to-Image Generation
  Amplifies Demographic Stereotypes at Large Scale", FAccT 2023 Fig 1; `:930` Google
  blog, Feb 2024 (Gemini pause); `:944` Buolamwini & Gebru, FAT* 2018 (34.7%/0.8%);
  `:979` (Fig 1), `:990` (Fig 3) Parrish et al., "BBQ: A Hand-Built Bias Benchmark for
  Question Answering", Findings of ACL 2022 (nine dimensions; +3.4pp stereotype-aligned
  accuracy).

**Figures:** cited crops in `figs/`: `hardt-eqodds-roc.png` `:377`,
`hardt-fico-thresholds.png` `:435`, `chouldechova-deciles.png` `:463`,
`chouldechova-fpr-priors.png` `:518`, `chouldechova-calibration.png` `:535`,
`hardt-fico-loans.png` `:720`, `kusner-causal-models.png` `:812`,
`kusner-lawschool.png` `:855`, `bianchi-occupations.png` (FAccT 2023 Fig 1, shared
with lec14) `:896`, `bbq-example.png` `:977`, `bbq-bias-scores.png` `:987`. Inline SVGs
on every other content slide (38 in total): pipelines `:80` `:96` `:109` `:254` `:468`
`:647` `:947`, Gender Shades composition bars `:124`, resume flow `:146`, proxy loop
`:167`, Obermeyer bar chart `:183`, feedback loop `:208`, proxy columns `:234`,
confusion matrix `:279`, dot-row criteria `:304` `:318` `:338` `:383` `:578` `:749`,
mini matrices `:351` `:725`, score readers `:397`, COMPAS FPR bars `:482`,
column-vs-row matrix `:540`, brick wall `:556`, forcing diagram `:595`, two lanes
`:611`, pick-two triangle `:627`, demo bars `:666`, stacked score bars `:689`,
metric space `:769`, similar-people `:785`, causal graph `:818`,
classifier-vs-generator `:869`, prompt rewrite `:911`, Gender Shades bars `:933`,
law timeline `:993`, frontier tiles `:1014`, tension triangle `:1031`. Citations use
`.cite-left`.

**2026-09 figure pass (58→62):** 10 public figures cropped into `figs/` with
figure-number citations (Hardt Figs 1/9/11, Chouldechova Figs 1/2/3, Kusner Figs 1/2,
BBQ Figs 1/3; Obermeyer Science PDF unobtainable, bar SVG kept); 32 inline SVG
diagrams added so no content slide is bullets-only. Added 4 slides: Equalized Odds on
the ROC Plane (§02), Same Data, Five Rules (§02), The Gap Persists Within Subgroups
(§03), BBQ, Measured (§06). 60-dpi render check of all 44 edited slides; grid SVGs
given explicit widths (an SVG in a `1fr auto` grid otherwise collapses to 300px).
Note synced: `Slide figure:` line on 40 entries, 4 new articles (62 entries, deck
order).

**2026-08 content revision (54→58):** every citation/number fetched and verified.
Added 4 slides: Case: Cost as a Proxy for Need (§01, Obermeyer); When the Fix
Overcorrects (§06, Gemini Feb 2024); Auditing LLMs: The BBQ Benchmark (§06); The Law
Notices (§06, NYC LL144 + Colorado AI Act incl. 2026 court suspension). Fixes:
**impossibility misattribution** (FPR/FNR form was credited to Kleinberg alone → dual
Chouldechova + Kleinberg, with each paper's actual form distinguished); **unverifiable
demo numbers replaced** (FPR "0.42/0.20" → exactly derivable calibrated two-value-score
construction); **COMPAS SVG numbers upgraded** from illustrative 45%/23% to verified
44.9%/23.5% + FNR mirror line + methodology cite; **Gender Shades corrected** (vague
"34-point gap", "FAccT 2018" → 34.7%/0.8%, FAT* 2018); **Bianchi title completed** +
bullets matched to the actual figure panels (software engineer / housekeeper, not
CEO/nurse); Amazon claim tightened to Reuters-verified wording; frontier slide
rewritten around verified content. `backup-fairness-defstech.html` fixed (see supplement table).
Note file synced (58 entries, order matches).

**2026-08 note enrichment:** `backup-fairness-defs-note.html` upgraded from speaker script (365 lines) to Script &amp; Companion Notes (708 lines; 58 entries unchanged): per-entry `.detail` blocks with rigorous definitions (setup A/Y/Ŝ/Ŷ, per-group confusion quantities, demographic parity + EEOC four-fifths rule verbatim, equalized odds / equal opportunity (Hardt Defs 2.1/2.2), calibration / test fairness / predictive parity (Chouldechova Def 2.1), independence–separation–sufficiency trichotomy, Dwork (D,d)-Lipschitz Def 2.1, SCM + counterfactual fairness Def 5), full proofs (Chouldechova base-rate identity + impossibility corollary, KMR Theorem 1.1 four-step linear-system proof verified against §2 + Thm 1.2 approximate version, forced-FPR-ratio corollary ≈1.63 on COMPAS base rates, fully worked calibrated two-value-score wedge matching lec13tech), and 23 verified links (ProPublica exact rates 44.85/23.45 + 27.99/47.72, Northpointe rebuttal via DocumentCloud, eCFR §1607.4(D), Obermeyer, BBQ, LL144 + SB24-205 litigation timeline).

## backup-fairness-mitigation.html

*Former Wk 14 deck (old names lec14-fairness-mitigation, its note, and lec14tech), moved unchanged on 2026-10-10 to `backup-fairness-mitigation.html`, `backup-fairness-mitigation-note.html` and `backup-fairness-mitigationtech.html`; line pointers below still hold. Merged into Wk 12. Relabelled 2026-10 as an optional archival backup (title pill, page titles; the note carries a legacy-numbering notice), with no line shifts in the deck.*

**Topic:** Fairness II — mitigation & accountability (~90 min). Picks up where lec13's
definitions end: three places to intervene in the pipeline (pre-/in-/post-processing),
one intuition + picture per method with formal math in `backup-fairness-mitigationtech.html` (reweighing
w(g,y), penalized/constrained objectives, reductions, per-group ROC thresholds);
the fairness–accuracy tradeoff and the impossibility recap (defined and proved in
lec13 — referenced, not redone); accountability (model cards, datasheets, audits —
Gender Shades figure + Actionable Auditing follow-up — impact assessments, EU AI Act
touchpoint only, governance is `backup-governance`); generative & LLM fairness (Bianchi figure
shared with lec13, Gemini overcorrection referenced briefly — the full case is
lec13's — plus LLM decision bias, prompt steering, post-training as mitigation,
resume-screening risk, and the 2025 both-ways regulatory squeeze).

### Sections (69 slides, ~90 min — content-revised 2026-08 from 55; figure pass 2026-09 from 61; all citations source-verified)

| Section | Slides | Divider line | Notable slides |
|---|---|---|---|
| Title / Contents | 1–2 | `:32`, `:44` | |
| **01 — Three Places to Intervene** | 3–8 | `:81` | we measured bias; now fix it (gap bars SVG) `:89` · what mitigation means `:105` · ML pipeline (SVG) `:116` · which stage can you touch `:148` · black-box reality (sealed-model SVG) `:160` |
| **02 — Pre-Processing** | 9–16 | `:177` | bias is in the data (loop SVG) `:185` · **Reweighing (Kamiran & Calders)** `:201` · reweighing picture (SVG) `:215` · **Reweighing, Measured (AIF360 Fig. 4; added 2026-09)** `:243` · relabeling (scatter SVG) `:253` · representation repair (Feldman Fig. 1) `:269` · pros and cons `:286` |
| **03 — In-Processing** | 17–26 | `:299` | Loss+λ·penalty (slider SVG) `:307` · constraint τ (curve SVG) `:318` · **Reductions (Agarwal et al. ICML 2018; loop SVG)** `:334` · **Reductions, Measured (Agarwal Fig. 1; added 2026-09)** `:350` · why reductions are handy (wrapper SVG) `:364` · **Adversarial Debiasing (Zhang et al. AIES 2018; adversary reads the prediction — fixed 2026-08)** `:380` · adversary's job (Zhang Fig. 2) `:405` · **Adversarial Debiasing, Measured (Zhang Table 3; added 2026-09)** `:422` · pros and cons `:439` |
| **04 — Post-Processing** | 27–38 | `:452` | leave the model alone (Hardt Fig. 10) `:460` · recall equalized odds `:477` · **Group-Specific Thresholds (Hardt et al., SVG)** `:489` · post-hoc recipe (Hardt Fig. 2) `:512` · **What Post-Processing Needs (added 2026-08)** `:529` · accuracy cost (Hardt Fig. 11) `:542` · lending demo ×3 (illustrative numbers; two-bells SVG) `:559` `:572` `:594` · **Toolkits Ship These Methods (Fairlearn + AIF360; added 2026-08)** `:607` · **One Pipeline, Three Doors (AIF360 Fig. 1; added 2026-09)** `:620` |
| **05 — The Tradeoff** | 39–45 | `:630` | frontier curve (SVG) `:638` · **The Frontier, Measured (AIF360 Fig. 5(b); added 2026-09)** `:659` · which fairness (base-rate bars SVG) `:676` · impossibility (recap of lec13; Venn SVG) `:692` · no free lunch `:702` · a choice, not a formula `:715` |
| **06 — Accountability** | 46–57 | `:729` | mitigation needs a record (record-card SVG) `:737` · **Model Cards (Mitchell et al., Fig. 2)** `:753` · **Datasheets (Gebru et al., Fig. 1 excerpt)** `:769` · audits (SMACTR, Raji et al. FAT* 2020 Fig. 2) `:785` · **An Audit Needs a Benchmark (PPB, Gender Shades Fig. 1; added 2026-09)** `:800` · **Gender Shades figure (`figs/gender-shades.png`, FAT* 2018 Table 4)** `:817` · reading the table (0–0.8% vs 20.8–34.7%) `:828` · **The Audit Worked (Raji & Buolamwini AIES 2019, before/after bar SVG; added 2026-08)** `:841` · **The Audit Worked: The Numbers (Tables 1–2; added 2026-09)** `:880` · impact assessments (timeline SVG) `:889` · documentation becomes law (EU AI Act touchpoint; timeline SVG) `:905` |
| **07 — Generative & LLM Fairness** | 58–67 | `:922` | **Bianchi figure (`figs/bianchi-occupations.png`, shared with lec13)** `:930` · debias a generator `:948` · **Overcorrection Is Its Own Bias (Gemini Feb 2024, merged from 2 slides; case detail lives in lec13)** `:961` · **Do LLMs Discriminate? (Tamkin et al. Fig. 1; added 2026-08)** `:975` · **Measured: Who Gets Favored (Tamkin Fig. 2; added 2026-09)** `:993` · **Prompting the Bias Away (Tamkin Fig. 5; added 2026-08)** `:1003` · **Post-Training as Mitigation (Eloundou et al. ICLR 2025 Fig. 10; added 2026-08)** `:1021` · **Screening Is Still Risky (Wilson & Caliskan AIES 2024 Fig. 2; gender direction per Aug 2026 erratum; added 2026-08)** `:1039` · **Regulation Pulls Both Ways (EO 14319; added 2026-08)** `:1057` |
| Wrap-up / Closer | 68–69 | — | key takeaways `:1071` · closer ("λ") `:1085` |

**Key citations (all source-verified 2026-08; figure captions verified 2026-09):**
- Reweighing — `:211` — Kamiran & Calders, "Data Preprocessing Techniques for
  Classification without Discrimination", Knowledge and Information Systems 2012
  (w = Pexp/Pobs verified against the paper). Measured — `:249` — Bellamy et al.,
  "AI Fairness 360", 2018 (arXiv 1810.01943) Fig. 4(a),(c).
- Representation repair — `:282` — Feldman, Friedler, Moeller, Scheidegger,
  Venkatasubramanian, "Certifying and Removing Disparate Impact", KDD 2015, Fig. 1.
- Reductions — `:346` — Agarwal, Beygelzimer, Dudík, Langford, Wallach, "A Reductions
  Approach to Fair Classification", ICML 2018; measured — `:360` — Fig. 1 (top row).
- Adversarial debiasing — `:401` — Zhang, Lemoine, Mitchell, "Mitigating Unwanted
  Biases with Adversarial Learning", AIES 2018 (adversary predicts the group from the
  predictor's *output*, not shared features — deck fixed accordingly); gradient
  picture `:418` Fig. 2; measured `:435` Table 3 (UCI Adult).
- Post-processing — `:485`, `:525` — Hardt, Price, Srebro, "Equality of Opportunity in
  Supervised Learning", NeurIPS 2016; FICO figures `:473` Fig. 10, `:555` Fig. 11.
- Toolkits — `:616` — Fairlearn (fairlearn.org, community-driven); AI Fairness 360
  (IBM → LF AI & Data, July 2020); AIF360 pipeline `:625` Fig. 1; frontier `:672` Fig. 5(b).
- Model cards — `:765` — Mitchell et al. (9 authors incl. Raji, Gebru), FAT* 2019, Fig. 2.
- Datasheets — `:781` — Gebru et al., CACM Dec 2021 (Fig. 1 excerpt from the arXiv version).
- Audit process — `:796` — Raji, Smart, White, Mitchell, Gebru, Hutchinson, Smith-Loud,
  Theron, Barnes, "Closing the AI Accountability Gap" (SMACTR), FAT* 2020, Fig. 2.
- Gender Shades — `:824` — Buolamwini & Gebru, FAT* 2018 Table 4 (DF error
  20.8/34.5/34.7%; LM 0.0/0.8/0.3%); PPB faces `:813` Fig. 1; follow-up `:876` — Raji &
  Buolamwini, "Actionable Auditing", AIES 2019 (7 months, DF error 20.8→1.5 MSFT,
  34.5→4.1 Face++, 34.7→17.0 IBM; unaudited Amazon 31.4%, Kairos 22.5%); tables `:885`.
- Generative/LLM — `:944` Bianchi et al., FAccT 2023 Fig 1; `:971` Google blog Feb 2024
  (Gemini); `:989`/`:999`/`:1017` Tamkin et al. (Anthropic), 2023 (70 decisions; Figs. 1,
  2, 5; steering prompts → gap near zero, ~92% aligned); `:1035` Eloundou et al.
  (OpenAI), "First-Person Fairness in Chatbots", ICLR 2025 (<0.1% harmful stereotypes;
  ~3–12× reduction from post-training; Fig. 10); `:1053` Wilson & Caliskan, AIES 2024
  (85.1% White-associated names favored; **gender-only results inverted by the authors'
  29 Aug 2026 erratum, arXiv v3: female-associated names favored in 51.9% of tests,
  male in 11.1%** — slide, note and Fig. 2 caption follow v3); `:1066` Executive Order
  14319, July 2025.

**Figures (22 files, all cited with figure numbers; captured 2026-09 unless noted):**
`figs/reweighing-aif360.png` `:247` · `figs/feldman-repair.png` `:274` ·
`figs/reductions-frontier.png` `:354` · `figs/adversarial-gradients.png` `:415` ·
`figs/adversarial-adult-confusion.png` `:427` · `figs/hardt-fico-roc.png` `:465` ·
`figs/hardt-eo-threshold.png` `:517` · `figs/hardt-fico-cost.png` `:547` ·
`figs/aif360-pipeline.png` `:624` · `figs/aif360-frontier.png` `:664` ·
`figs/model-card-example.png` `:763` · `figs/datasheet-example.png` `:779` ·
`figs/smactr-audit.png` `:789` · `figs/ppb-faces.png` `:805` ·
`figs/gender-shades.png` (FAT* 2018 Table 4, verified against paper; 2026-08) `:822` ·
`figs/actionable-audit-tables.png` `:884` · `figs/bianchi-occupations.png` (FAccT 2023
Fig 1, shared with lec13; 2026-08) `:936` · `figs/tamkin-method.png` `:980` ·
`figs/tamkin-discrimination.png` `:997` · `figs/tamkin-interventions.png` `:1014` ·
`figs/eloundou-rl.png` `:1032` · `figs/resume-retrieval.png` `:1044`.
Inline SVGs (21): gap bars `:99`, pipeline `:121`, sealed model `:170`, data loop `:195`,
reweighing cells `:220`, relabeling scatter `:263`, λ slider `:314`, constraint curve
`:328`, reductions loop `:344`, wrapper `:374`, adversarial architecture `:385`,
thresholds `:494`, lending bells `:568`, demo tradeoff `:577`, frontier curve `:643`,
base-rate bars `:686`, impossibility Venn `:698`, record card `:747`, audit before/after
bars `:846`, assessment timeline `:899`, documentation timeline `:915`. Citations use
`.cite-left`.

**2026-09 figure pass (61→69):** every content slide now carries a cited public figure
or an inline SVG. Added 20 cropped figures (`figs/`, each cite names the source figure
or table) and 14 SVGs on previously bullet-only slides; 8 new "measured" slides hold
the source figures that would not fit beside existing bullets (Reweighing, Measured;
Reductions, Measured; Adversarial Debiasing, Measured; One Pipeline, Three Doors; The
Frontier, Measured; An Audit Needs a Benchmark; The Audit Worked: The Numbers;
Measured: Who Gets Favored). Content fix: **Screening Is Still Risky** — Wilson &
Caliskan's arXiv v3 (29 Aug 2026) erratum inverts every gender-only comparison, so
the bullet now reads "female-associated names in 51.9%, male in 11.1%" with a muted
erratum line; the 85.1% race result is unaffected. All edited slides screenshot-checked
at 60 dpi; `lint-deck.py` ok. Note synced (69 entries, `Slide figure:` line on each
figure/SVG slide; erratum reflected in the Screening entry).

**2026-08 content revision (55→61):** every citation/number fetched and verified.
Added 8 slides: What Post-Processing Needs (§04); Toolkits Ship These Methods (§04);
The Audit Worked (§06); Do LLMs Discriminate?, Prompting the Bias Away, Post-Training
as Mitigation, Screening Is Still Risky, Regulation Pulls Both Ways (§07). Removed 2:
overcorrection pair merged into one slide (case detail is lec13's); vague unverifiable
"Frontier 2025-26" slide deleted. Fixes: **adversarial debiasing misdescription**
(adversary "recovers the group from the features" → from the model's *prediction*,
per Zhang et al.; SVG and follow-up slide reworked, wrong "same as representation
repair" claim removed); **reweighing cite venue** "KIS 2012" → full journal name;
**Gender Shades reading slide** ("over a third" wrong for Microsoft at 20.8% →
verified ranges 0–0.8% vs 20.8–34.7%); **Bianchi slide** bullets matched to the actual
figure panels (software engineer / housekeeper) + full verified title, consistent with
lec13; §07 divider retitled Generative & LLM Fairness; Key Takeaways gained an LLM
line. Lending-demo numbers (72%/50%, 84%→80%, 22→2) are labeled illustrative.
`backup-fairness-mitigationtech.html` checked (see supplement table). Note file synced (61 entries, order
matches).

**2026-08 note enrichment:** `backup-fairness-mitigation-note.html` upgraded from speaker
script (383 lines) to Script &amp; Companion Notes (695 lines; 61 entries unchanged):
per-entry `.detail` blocks with rigorous definitions (fairness-gap functionals, derived
predictor Def 4.1, discrimination score, first-person fairness), proofs (reweighing
independence, massaging flip count, reductions Thm 1/3 sketch, adversarial Props 2–3
with entropy proofs, Hardt LP + ROC geometry + Prop 5.2/Cor 5.3, DP error lower bound),
and 23 verified links — consistent with `backup-fairness-mitigationtech.html` and the lec13 note (impossibility
proofs referenced, not duplicated).

## backup-governance.html

*Former Wk 15 deck, moved to backup 2026-10 (`git mv` of the former lec15-governance deck, its note and lec15tech to `backup-governance.html`, `backup-governance-note.html` and `backup-governancetech.html`; only the title-slide pill and page titles changed from "Lecture 15" to "Backup"). Line numbers unchanged by the move. Relabelled 2026-10 as an optional archival backup. The wrap-up and Demo Showcase are marked historical (slide title "Demo Showcase (Historical)"), and the note carries a legacy-numbering notice. There are no line shifts in the deck.*

**Topic:** Governance, the frontier & course wrap-up (~90 min, capstone). Nearly
math-free. Connects the course's threads via the trust stack (data → model → output →
society), then risk frameworks (NIST AI RMF + GenAI Profile), regulation (EU AI Act
incl. Digital Omnibus timeline and GPAI rules; US patchwork + executive-order
whiplash; Korea AI Basic Act; summits/AISIs + International AI Safety Report),
auditing & red-teaming incl. frontier-lab safety frameworks (Anthropic RSP/ASL,
OpenAI Preparedness, GDM FSF), open problems, and the wrap-up (five questions, Demo
Showcase kept, one lesson). Formal structures live in `backup-governancetech.html` (deliberately
light).

### Sections (70 slides, ~90 min — content-revised 2026-08 from 53; figure pass 2026-09 from 66; all citations source-verified)

| Section | Slides | Divider line | Notable slides |
|---|---|---|---|
| Title / Contents | 1–2 | `:27`, `:27` | |
| **01 — Connect the Threads** | 3–13 | `:39` | trust stack (SVG) `:80` · data thread `:97` · **reliability thread (hallucination/calibration/interpretability; added 2026-08)** `:125` · adversary `:141` · accountability `:157` · the pattern `:173` · **Bommasani foundation-models stakes** `:214` · threads SVGs `:91` `:135` `:151` `:167` `:183` · **IASR Swiss-cheese figure (added 2026-09)** `:202` |
| **02 — Risk Frameworks** | 14–22 | `:238` | NIST AI RMF `:251` · four functions (SVG loop) `:276` · Map/Measure/Manage `:301` `:305` `:321` · **GenAI Profile (NIST AI 600-1, confabulation; added 2026-08)** `:337` · NIST 7-characteristics figure `:275` · 12-risk tiles `:363` |
| **03 — Regulation** | 23–43 | `:369` | **Weidinger taxonomy (4 of 6 risk areas)** `:381` · EU risk tiers (pyramid SVG) `:413` · banned `:447` · high risk `:461` · **EU timeline incl. Digital Omnibus deferral (SVG; added 2026-08)** `:493` · **GPAI rules + Code of Practice (added 2026-08)** `:534` · US patchwork `:551` · **US whiplash timeline (EO 14110→14179→14319→preemption push, SVG; added 2026-08)** `:555` · **Korea AI Basic Act ×2 (added 2026-08)** `:597` `:614` · Anderljung frontier regulation `:631` · **summit timeline (Bletchley→Seoul→Paris→New Delhi, SVG; added 2026-08)** `:661` · **International AI Safety Report (added 2026-08)** `:677` · **Weidinger six-area map `:403` · Commission risk pyramid `:451` · Anderljung lifecycle `:651` · IASR four challenges `:722` (all added 2026-09)** · EU conformity-steps graphic `:482` · Anderljung challenges `:640` · IASR benchmarks `:711` |
| **04 — Auditing & Red-Teaming** | 44–56 | `:735` | red-teaming `:760` · audit loop (SVG) `:777` · dangerous-capability evals `:781` · **frontier safety frameworks (if-then flow SVG; added 2026-08)** `:818` · **Anthropic RSP/ASL `:822` · OpenAI Preparedness v2 `:858` · GDM FSF v3 `:874` (all added 2026-08)** · model cards `:907` · audit limits `:926` · Shevlane Fig. 1 `:757` · Ganguli attack-success `:769` · nine-capability tiles `:816` · RSP CBRN table `:851` · Preparedness categories SVG `:872` · FSF CCL table `:883` · Shevlane audit workflow `:899` · Mitchell model card `:921` |
| **05 — Open Problems for 2026+** | 57–63 | `:942` | web-scale privacy `:975` · robust unlearning `:979` · agentic safety `:995` · provenance+fairness `:1024` · tensions `:1041` · IASR task-length `:967` · IASR agents survey `:1016` · IASR watermarks `:1033` |
| **06 — Wrap-Up** | 64–70 | `:1045` | reading an AI headline `:1054` · five questions `:1062` · **Demo Showcase (course logistics, kept)** `:1078` · one lesson `:1095` · key takeaways `:1111` · closer ("Thank you") `:1119` · headline SVG `:1072` · funnel SVG `:1089` |

**Key citations (all source-verified 2026-08):**
- Foundation models — `:236` — Bommasani et al., "On the Opportunities and Risks of
  Foundation Models", 2021 (arXiv 2108.07258).
- NIST — `:275`/`:301` AI RMF 1.0, 2023; `:363` Generative AI Profile (NIST AI 600-1),
  July 2024 (12 GenAI risks incl. confabulation).
- Taxonomy — `:399` — Weidinger et al., "Taxonomy of Risks Posed by Language Models",
  FAccT 2022 (six risk areas; slide shows four, intro says so).
- EU — `:447`/`:489` Regulation (EU) 2024/1689 (the AI Act); `:534` Regulation (EU)
  2026/1744 (Digital Omnibus on AI: high-risk duties → Dec 2027 / Aug 2028); `:551`
  General-Purpose AI Code of Practice, July 2025 (10^25 FLOP systemic-risk threshold).
- US — `:597` — Executive Orders 14110 (2023, rescinded), 14179 (Jan 2025), 14319
  (July 2025); Dec 2025 preemption push. No federal AI statute as of mid-2026.
- Korea — `:614`/`:631` — AI Basic Act, effective Jan 2026 (MSIT; high-impact AI;
  GenAI labeling; 10^26 FLOP duty threshold; fines ≤ 30M KRW, 1-year grace).
- Frontier — `:647`/`:816` Anderljung et al., "Frontier AI Regulation", 2023 (arXiv
  2307.03718); `:858` Anthropic RSP 2023 (rev. 2026) + ASL-3 activation May 2025
  (Claude Opus 4); `:872` OpenAI Preparedness Framework v2, Apr 2025; `:890` Google
  DeepMind Frontier Safety Framework v3, Sept 2025 (CCLs; added manipulation +
  misalignment).
- International — `:718` — International AI Safety Report, 2026 (Bengio chair, 100+
  experts, ~30 countries); summits slide `:661` (Bletchley 2023; Seoul 2024, 16 labs;
  Paris 2025; New Delhi 2026, 89 endorsers) verified against gov.uk/summit records.

**Figures (2026-09 figure pass):** 18 captured images in `figs/` (crops from the cited PDFs / Commission page; every cite names the figure or table number): iasr-swiss-cheese.png (IASR Fig. 3.5) `:202` · bommasani-centralize.png (Bommasani Fig. 2) `:236` · nist-characteristics.png (NIST AI RMF Fig. 4) `:275` · eu-risk-pyramid.jpg (Commission risk pyramid) `:455` · eu-high-risk-steps.jpg (Commission conformity steps) `:482` · anderljung-challenges.png (Anderljung Fig. 3) `:640` · anderljung-lifecycle.png (Anderljung Fig. 1) `:655` · iasr-benchmarks.png (IASR Fig. 1.4) `:711` · iasr-challenges.png (IASR Fig. 3.1) `:727` · shevlane-theory.png (Shevlane Fig. 1) `:757` · ganguli-attack-success.png (Ganguli Fig. 1) `:769` · rsp-cbrn-thresholds.png (Anthropic RSP v2.2 table) `:851` · gdm-cbrn-ccl.png (GDM FSF v3.1 Table 2.2.1.a) `:883` · shevlane-workflow.png (Shevlane Fig. 4) `:899` · model-card-example.png (Mitchell Fig. 2, shared with lec14) `:921` · iasr-task-length.png (IASR Fig. 1.7) `:967` · iasr-agents-survey.png (IASR Fig. 2.11) `:1016` · iasr-watermarks.png (IASR Fig. 3.8) `:1033`. Inline SVGs: trust stack `:102`, four threads `:91`, data thread `:135`, model-wrong thread `:151`, adversary `:167`, accountability `:183`, values→framework→steps `:260`, RMF loop `:285`, Map/Measure/Manage highlights `:315`, 12 GenAI risks `:363`, framework vs law `:376`, Weidinger six areas `:407`, risk bars `:423`, EU tier pyramid `:434`, banned uses `:471`, tier band `:504`, EU timeline `:513`, GPAI 10^25 threshold `:548`, US layers `:565`, US whiplash timeline `:576`, Korea timeline `:611`, EU vs Korea threshold `:628`, global compliance `:671`, summit timeline `:682`, audit loop `:786`, nine capabilities `:816`, if-then framework flow `:827`, Preparedness categories `:872`, card readers `:936`, audit limits `:949`, web-scale privacy `:989`, unlearning loop `:1005`, headline tree `:1072`, five-question funnel `:1089`. Citations use `.cite-left`.

**2026-08 content revision (53→66):** every citation/number/date fetched and verified
(EU/Korea/US law via primary or law-firm trackers; lab frameworks via anthropic.com,
cdn.openai.com PDF, deepmind.google). Added 13 slides: reliability thread (§01);
GenAI Profile (§02); EU timeline, GPAI rules, US whiplash, Korea Basic Act ×2, summit
timeline, International AI Safety Report (§03); frontier safety frameworks, Anthropic
ASL, OpenAI Preparedness, DeepMind FSF (§04). Fixes: **"social scoring of citizens by
governments" → "by public or private actors"** (Art 5 scope verified); **Weidinger
intro** now says four of the paper's six risk areas; EU cites normalized to
"Regulation (EU) 2024/1689"; US-approach slide rewritten (patchwork; first binding
rules from states); Key Takeaways gained EU/US/Korea + if-then-commitments lines;
trust-stack SVG gained reliability + society labels. Course-logistics Demo Showcase
slide kept per course scaffolding. `backup-governancetech.html` errors-only pass (EU cite fixed,
tier bullets de-dashed; still 6 sl). Note file synced (66 entries, order matches).

**2026-09 figure pass (66→70):** every content slide now carries a visual. 17 new cropped figures (International AI Safety Report 2026 ×6, Anderljung 2023 ×2, Shevlane 2023 ×2, NIST AI RMF, Bommasani 2021, Ganguli 2022, Anthropic RSP v2.2 table, GDM FSF v3.1 table, two European Commission graphics) plus the Mitchell model card reused from lec14; ~28 new inline SVGs on formerly bullet-only slides. Four slides added: **The Full Map: Six Areas** (Weidinger Table 1, all six areas named) `:403`; **The Commission's Own Picture** (EU risk pyramid) `:451`; **Where Rules Can Attach** (Anderljung Fig. 1 lifecycle) `:651`; **Why Governance Is Hard** (IASR Fig. 3.1) `:722`. Dense source tables (Shevlane Table 1, Weidinger Table 1, OpenAI Preparedness Table 1) are rendered as verified-name SVG summaries citing the table rather than as unreadable crops. The GDM FSF PDF on hand is Version 3.1 (Apr 2026); the table cite says so explicitly while the author's "v3, 2025" text cite is untouched. No author bullets rewritten; two new muted lines trimmed to the 7×7 ceiling. Note file: 70 entries (4 new articles + 46 "Slide figure" lines), order matches. 60-dpi render check of all 46 edited slides passed after fixes (threads SVG height, Korea-threshold labels, lifecycle image width, headline SVG width, funnel contrast).

**2026-08 note enrichment:** `backup-governance-note.html` upgraded from speaker script
(413 lines) to Script &amp; Companion Notes (737 lines; 66 entries unchanged). Nearly
math-free deck, so depth went to verbatim legal/framework language and verified
backgrounds+links rather than proofs: AI Act Art 3 definitions quoted verbatim (AI
system, provider, deployer, GPAI model, systemic risk, conformity assessment), Art 5
prohibition list, Art 50 duties, Art 51 10^25 presumption, Arts 53/55 GPAI duties,
Digital Omnibus (Reg (EU) 2026/1744) deferral detail; NIST AI 100-1 verbatim (risk
def, 7 trustworthiness characteristics, all four function definitions) + AI 600-1
(confabulation def, full 12-risk list); all four US EOs (14110/14179/14319/14365)
with FR citations + Action Plan; Korea Basic Act detail (CSET translation); four
summits + Seoul commitments verbatim; RSP v3.4/ASL-3 activation, Preparedness v2
(severe-harm def verbatim), FSF v3 CCL def verbatim; audit/red-team terms of art
(Raji, EO 14110 red-teaming def, Dijkstra EWD340 dictum); course-thread definitions
((ε,δ)-DP, ECE, adversarial/poisoning/jailbreak, fairness criteria, certified
removal) cross-linked to lec02–14 companion notes. 51 verified links (all 2xx;
EUR-Lex returns 202 to curl, fine in browser).

## backup-interpretability.html

*Former Wk 7 deck, moved to backup 2026-10 (`git mv` of the former lec07 interpretability deck; tech and note renamed alongside). Line numbers unchanged by the move.*

**Topic:** Interpretability & explainability (~90 min). Why black-box accuracy alone
does not earn trust; intrinsic vs post-hoc taxonomy plus the Rudin objection; feature
attribution at intuition level (LIME local surrogate, SHAP/Shapley fair credit, gradient
saliency, integrated gradients, Adebayo sanity-check failures); probing and the
attention-is-(not-(not-))explanation debate; mechanistic interpretability (circuits,
induction heads, superposition); sparse autoencoders, monosemantic features, Golden Gate
Claude, feature steering; uses & limits (GDPR / "right to explanation" nuance,
faithfulness, 2025–26 frontier: attribution graphs, CoT faithfulness, Amodei essay).
Math lives in `backup-interpretabilitytech.html`.

### Sections (64 slides, ~90 min — content-revised 2026-08 from 57, all citations source-verified)

| Section | Slides | Divider line | Notable slides |
|---|---|---|---|
| Title / Contents | 1–2 | `:27`, `:39` | |
| **01 — The Black Box** | 3–10 | `:72` | black box `:80` · why open it up `:110` · **Husky and the Wolf (reframed 2026-08: rigged demo, trust 10/27→3/27)** `:123` · intrinsic vs post-hoc `:140` · accuracy trade-off (SVG) `:155` · **The Rudin Objection (added 2026-08)** `:178` · explanation is not the model `:195` |
| **02 — Feature Attribution** | 11–25 | `:218` | attribution question `:226` · bar chart (SVG) `:257` · LIME `:280` · local-not-global (LIME Fig 3) `:294` · SHAP `:304` · Shapley value `:318` · why trusted `:352` · loan demo `:381` · saliency on images (Simonyan Fig 2) `:396` · gradient saliency `:413` · **Beyond Raw Gradients (IG; added 2026-08)** `:447` · saliency Colab `:464` · what attribution answers `:479` · Adebayo sanity check `:491` |
| **03 — Probing & Attention** | 26–33 | `:502` | hidden layers `:510` · linear probes `:540` · reading the probe `:556` · attention weights (Clark Fig 1) `:574` · looks like explanation `:584` · not explanation (Jain & Wallace) `:613` · **...Is Not Not Explanation (added 2026-08)** `:623` |
| **04 — Mechanistic Interpretability** | 34–43 | `:651` | different goal `:659` · circuits (Olah car-detector) `:689` · neurons as concepts `:699` · transformer framework `:714` · induction heads `:749` · induction in action `:765` · why induction matters (+Olsson cite added 2026-08) `:784` · polysemantic wall `:811` · superposition (+Elhage cite added 2026-08) `:822` |
| **05 — Sparse Autoencoders & Steering** | 44–52 | `:838` | unpacking superposition `:846` · SAE (SVG) `:861` · monosemantic features `:885` · **Scaling Up (Claude 3 Sonnet; verified examples 2026-08)** `:913` · feature steering (SVG) `:942` · Golden Gate Claude `:961` · steering widget `:989` · **Steering for Safety (hedged + cited 2026-08)** `:1004` |
| **06 — Uses & Limits** | 53–63 | `:1037` | what it buys us `:1045` · **What the Law Demands (GDPR Art. 22 / Arts. 13–15; added 2026-08)** `:1056` · **A "Right to Explanation"? (added 2026-08)** `:1070` · faithfulness problem `:1101` · models can rationalize `:1125` · always sanity-check `:1153` · **Frontier: Attribution Graphs (added 2026-08)** `:1168` · **Frontier: CoT faithfulness (added 2026-08)** `:1185` · **Frontier: An MRI for AI (added 2026-08)** `:1198` · key takeaways `:1227` |
| Closer | 64 | — | `:1240` |

**Key definitions / citations (all source-verified 2026-08):**
- LIME + husky/wolf experiment (rigged snow demo; trust 10/27→3/27) — `:134`, `:289` —
  Ribeiro, Singh, and Guestrin, "Why Should I Trust You?", KDD 2016 (§6.4, Table 2).
- Interpretable-by-design for high stakes — `:189` — Rudin, Nature Machine
  Intelligence 1, 206–215 (2019).
- SHAP / Shapley uniqueness — `:313`, `:348` — Lundberg and Lee, NeurIPS 2017.
- Integrated gradients — `:458` — Sundararajan, Taly, and Yan, ICML 2017.
- Saliency sanity checks (weight randomization) — `:496` — Adebayo et al., NeurIPS 2018.
- Attention debate — `:619` Jain and Wallace, NAACL 2019; `:646` Wiegreffe and Pinter,
  EMNLP 2019.
- Circuits / curve & dog-head detectors — `:695`, `:710` — Olah et al., "Zoom In",
  Distill 2020.
- Transformer framework + induction heads — `:745`, `:759` — Elhage et al., Anthropic 2021.
- Induction heads ↔ in-context learning — `:807` — Olsson et al., Anthropic 2022.
- Superposition — `:832` — Elhage et al., "Toy Models of Superposition", Anthropic 2022.
- SAE / monosemantic features (DNA, legal language, base64) — `:881`, `:909` —
  Bricken et al., "Towards Monosemanticity", Anthropic 2023.
- Millions of features in Claude 3 Sonnet; Golden Gate Claude; safety-relevant
  features — `:938`–`:1032` — Templeton et al., "Scaling Monosemanticity", Anthropic 2024.
- GDPR Art. 22 + Arts. 13–15; recital-only "right to explanation"; EU AI Act Art. 86 —
  `:1056`–`:1097` — Wachter, Mittelstadt, and Floridi, International Data Privacy Law
  7(2):76–99 (2017); AI Act text (Art. 86, applies from Aug 2026).
- Attribution graphs (Dallas→Texas→Austin; rhyme planning; Neuronpedia) — `:1179` —
  Lindsey et al., "On the Biology of a Large Language Model", Anthropic 2025;
  circuit-tracing tools open-sourced May 2025.
- CoT faithfulness (hint admitted <20% of the time) — `:1192` — Chen et al., "Reasoning
  Models Don't Always Say What They Think", Anthropic 2025 (arXiv 2505.05410).
- "MRI for AI"; detect most model problems by 2027 — `:1223` — Amodei, "The Urgency of
  Interpretability", April 2025.

**Real images** (`figs/`, cropped + cited; 23 image slots after the 2026-09 figure pass):
husky/wolf + explanation `figs/lime-fig11-husky.png` (Ribeiro 2016 Fig 11) `:134`; CORELS rule list
`figs/rudin-fig3-corels.png` (Rudin 2019 Fig 3) `:150`; "fictional" trade-off `figs/rudin-fig1-tradeoff.png`
(Rudin Fig 1) `:189`; LIME pipeline `figs/lime-fig1-flu.png` (Ribeiro Fig 1) `:289`; LIME local fit
`figs/lime-fig3-local.png` (Ribeiro Fig 3) `:298`; SHAP additive steps `figs/shap-fig1-additive.png`
(Lundberg & Lee 2017 Fig 1) `:313`; class saliency maps `figs/simonyan-fig2-saliency.png` (Simonyan 2014
Fig 2) `:407`; IG vs gradients `figs/ig-fig2-compare.png` (Sundararajan 2017 Fig 2, top 3 rows) `:458`;
cascading randomization `figs/adebayo-fig2-cascade.png` (Adebayo 2018 Fig 2) `:496`; ResNet-50 probe error
`figs/alain-fig4-resnet.png` (Alain & Bengio 2017 Fig 4) `:550`; control task `figs/hewitt-fig1-control.png`
(Hewitt & Liang 2019 Fig 1) `:568`; BERT heads `figs/clark-fig1-heads.png` (Clark 2019 Fig 1) `:578`;
adversarial attention `figs/jain-fig1-attention.png` (Jain & Wallace 2019 Fig 1) `:617`; car-detector
circuit `figs/olah-zoomin-car.png` (Olah 2020) `:693`; curve detectors `figs/olah-zoomin-curves.png`
(Olah 2020) `:708`; induction-head schematic `figs/lindsey-induction-head.png` (Lindsey 2025, Limitations)
`:759`; induction on random tokens `figs/olsson-induction-head.png` (Olsson 2022) `:778`; superposition
projection `figs/elhage-toy-projection.png` (Elhage 2022) `:816`; sparsity → superposition
`figs/elhage-toy-sparsity.png` (Elhage 2022) `:831`; SAE pipeline `figs/cunningham-fig1-sae.png`
(Cunningham 2024 Fig 1) `:855`; edge-detector comparison `figs/adebayo-fig1-edge.png` (Adebayo Fig 1)
`:1162`; Dallas→Austin attribution graph `figs/lindsey-dallas-austin.png` (Lindsey 2025) `:1179`; CoT
faithfulness bars `figs/chen-fig1-faithfulness.png` (Chen 2025 Fig 1) `:1192`.
**SVG** (24): black box `:90`, accuracy trade-off `:160`, model vs story `:200`, signed attribution `:235`,
attribution bar chart `:262`, Shapley orderings `:328`, efficiency bar `:362`, steep vs flat slope `:423`,
layers → activation vector `:520`, attention arcs `:594`, 2019 debate timeline `:633`, describe vs explain
`:668`, residual stream `:724`, loss curve with induction bump `:794`, SAE widen-rebuild `:866`,
feature-activation bars `:895`, scaling 2023→2024 `:923`, steering dial `:947`, Golden Gate dial `:971`,
safety dial in three steps `:1014`, GDPR recital / articles / AI Act boxes `:1080`, plausible vs faithful
ellipses `:1107`, answer vs "because…" story `:1135`, 2025→2027 MRI timeline `:1208`. Citations use
`.cite-left`. Page number: bold `.slide-num` only.

**2026-09 figure pass (64 slides, unchanged count; PR #24):** every bullet-only content slide now carries
a cited real figure crop or an inline SVG (23 new crops, 20 new SVGs; 4 hand-drawn sketch SVGs — LIME
local line, saliency pair, attention lines, circuit graph — replaced by the papers' own figures). Real
figures sit beside the bullets in a `1fr auto` grid or stacked below them; every crop is trimmed of white
margins, excludes the paper caption, and is cited with its figure number (or the named figure for Distill /
Anthropic web papers). Two bullets added (Saliency on Images ×3, Reading the Probe control task). Note
file: one "Slide figure" sentence per real-figure article (23); 64 entries, order matches.

**2026-08 content revision (57→64):** every citation/number fetched and verified.
Added 8 slides: The Rudin Objection (§01), Beyond Raw Gradients (§02), ...Is Not Not
Explanation (§03), What the Law Demands + A "Right to Explanation"? (§06), and three
frontier slides (§06: Attribution Graphs, CoT faithfulness, An MRI for AI — replacing
one stale unverifiable "Frontier 2025–26" slide). Fixed: husky/wolf reframed as the
deliberately rigged demo it was, with verified trust numbers; unverified "emotions"
feature example replaced by verified "scam emails" (Templeton 2024); Steering for
Safety hedged ("could", "still early days") and cited; missing Olsson and Elhage
(superposition) cites added. `backup-interpretabilitytech.html` (then `lec07tech.html`) audited: all math correct, no changes
(stays 20 sl). Note file synced (64 entries, order matches).

**2026-08 note enrichment:** `backup-interpretability-note.html` (then the lec07 interpretability note) upgraded from speaker
script (401 lines) to Script &amp; Companion Notes (773 lines; 64 entries unchanged):
per-entry `.detail` blocks with rigorous definitions (additive feature attribution
class, full LIME objective + K-LASSO, cooperative game + SHAP conditional-expectation
value, gradient saliency + Taylor rationale, IG path integral + Sensitivity(a)/
Implementation Invariance, linear probes + control tasks/selectivity + linear
representation hypothesis, scaled dot-product attention, residual stream + QK/OV
circuits, induction-head two-head mechanism, polysemanticity/privileged basis,
superposition hypothesis, dictionary learning, exact Bricken SAE equations + loss,
feature clamping, GDPR Art. 22(1) + Arts. 13–15 verbatim, faithfulness vs
plausibility), theorem blocks with verified proofs (Shapley subset↔permutation
equivalence + full existence/uniqueness via unanimity basis, labeled course notes;
SHAP Theorem 1 statement; IG Completeness with full FTC proof + Prop 2 pointer), and
Background blocks with 35 verified links (LIME/SHAP/IG/Adebayo/probing/attention-debate
arXiv, five transformer-circuits.pub papers, Golden Gate Claude, Neuronpedia +
Gemma Scope, GDPR/AI-Act texts, Wachter DOI, biology-of-LLM + circuit-tracing
open-sourcing, Chen CoT faithfulness, Amodei essay).
