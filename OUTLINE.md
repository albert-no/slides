# Talks repo — content outline

Slide decks for Yonsei talks (academic conferences + master-level lectures). Repo conventions in `CLAUDE.md`, design rules in `DESIGN_SYSTEM.md`, pitfalls in `GOTCHAS.md`.

Each topic folder has its own `OUTLINE.md`. Leaf subfolders have detailed per-deck outlines with slide and theorem line numbers. **For specific content, descend into the relevant folder's OUTLINE.md.**

## Folders

### `courses/` — semester-long lecture series

- **`courses/infotheory/`** — Information-theory course. Four artifact types: `lectures/` (slides), `notes/` (LaTeX notes), `exam/`, and `overleaf/` (frozen archive). See `courses/infotheory/OUTLINE.md`.
  - `lectures/` — active 14-week slide series in 6 topic folders; each week a 90-minute lecture and a 40-minute problem session, every deck with a paired `-note.html`. See `courses/infotheory/lectures/OUTLINE.md`:
    - `01-entropy-lossless/` — W1–3: entropy and prediction loss, lossless limits, arithmetic and LLM compression
    - `02-mutual-information/` — W4: mutual information, data processing and representations
    - `03-lossy-quantization/` — W5–8: continuous information, rate–distortion, scalar quantization, TurboQuant/KV-cache compression
    - `04-variational-contrastive/` — W9–10: variational MI bounds, InfoNCE and CLIP
    - `05-information-bottleneck/` — W11–12: information bottleneck and supervised VIB
    - `06-vae-diffusion/` — W13–14: ELBO, Gaussian VAE and a brief diffusion connection
    - `backup/` — the original eight topic folders (21 lecture decks with notes and assets); archived, not the active syllabus
  - `notes/` — canonical LaTeX notes (2026); `exam/` — finals 2024–26; `overleaf/` — frozen legacy source
- **`courses/privacy/`** — Privacy series. Three artifact types: `lectures/` (active 14-week series in 6 topic folders, weeks 1–14 built, approved and integrated; old series archived in `lectures/backup/`), `exam/` (homework/midterm/final set), and `overleaf/` (frozen legacy source). See `courses/privacy/OUTLINE.md`.
  - `lectures/01-privacy-foundations/` — W1–W3 (active): pure DP and randomized response, Laplace and exponential mechanisms, post-processing/composition/group privacy and subsampling amplification; 3 lectures (120 min) + 3 problem sessions (60 min), all with notes
  - `lectures/02-private-learning/` — W4–W6 (active, approved): approximate DP and the Gaussian mechanism, Rényi DP accounting (Gaussian divergence, composition, conversion), DP-SGD; 3 lectures (120 min) + 3 problem sessions (60 min), all with notes
  - `lectures/03-membership-inference/` — W7–W8 (active, approved): membership inference as hypothesis testing (Neyman–Pearson, DP limits on the ROC), loss attacks and the bounded-loss gap theorem, Gaussian LiRA; 2 lectures (120 min) + 2 problem sessions (60 min), all with notes
  - `lectures/04-llm-privacy/` — W9–W11 (active, approved): LLM foundations, chain-rule loss and canary exposure, repeated-sampling match probability, green-list text watermarking with toy-null detection, LLM membership scores (sequence loss, Min-K) under matched evaluation; 3 lectures (120 min) + 3 problem sessions (60 min), all with notes
  - `lectures/05-data-removal/` — W12–W13 (active, approved): deletion as release-law comparison, influence vs retained Newton step, Newton residual theorem, classroom Gaussian output-noise comparison (distinct from Guo et al.'s objective perturbation), GA/NPO gradient weights, TOFU evaluation and its limits; 2 lectures (120 min) + 2 problem sessions (60 min), all with notes
  - `lectures/06-agent-privacy/` — W14 (active, approved): LLM-assisted account linkage (precision/recall on known matches, fixed pool vs internet), swarm attribution as a reported workflow, indirect disclosure in assistant replies (InferPriv), false attribution and citation entailment, privacy boundaries; NPO gradient-weight problems from the 2026 final; 1 lecture (120 min) + 1 problem session (60 min), both with notes
  - `lectures/backup/01-dp/` — Differential privacy: 8 decks, `dp1`–`dp7` foundations + `dp8-fl.html` capstone (NeurIPS 2023: RRSC result). LaTeX source in `tex/dp.tex`
  - `lectures/backup/02-generative/` — Generative-model review: 5 diffusion lectures (Bayes-route, DDPM, SDE, DDIM, guidance + discrete) + 1 brief LLM deck. `note/2_difffusion.tex` is LaTeX source for Diffusion Lectures 1–2
  - `lectures/backup/03-memorization/` — Memorization in generative models (2 decks split 2026-05: `memorization-diffusion.html` covers intro/lawsuits/Bartz, three formal definitions, diffusion detection, SAIL, CLIP-pad, with companion note `memorization-diffusion-note.html`; `memorization-llm.html` covers exposure theory → Feldman → extraction/Min-K → ACR → books → defenses, math-detail revision 2026-08 at 128 slides with companion note `memorization-llm-note.html`). Paper-figure assets in `figs/`
  - `lectures/backup/04-mia/` — Membership inference attacks (5 lectures, paired notes; legacy `old/MIA.html`)
  - `lectures/backup/05-unlearning/` — Machine unlearning (2 decks, both math-detail revised 2026-08 with per-slide companion notes: `unlearning1-foundations.html` 109 slides — definitions, certified deletion with proofs, SISA, classification, metrics-as-test; `unlearning2-llm.html` 100 slides — why the certificate does not transfer, the LLM objective family, benchmarks as main figure + measurement claim, closure under fine-tuning; sourced from `slide.pdf`). Paper-figure assets in `figs/`
  - `lectures/backup/06-watermark/` — LLM watermarking (1 deck + speaker note, 123 slides: hypothesis-test frame, green-list, distortion-free, undetectable, limits, robust, radioactivity/SynthID/dgMARK)
  - `exam/` — homework (HW1–4), midterms 2025–26, finals 2024–25 + 2026/27 drafts (`.tex`/`.pdf`/`.html`, shared style files)
  - `overleaf/` — frozen Overleaf archive: lecture-note `.tex` (`1_dp`/`2_difffusion`/`3_watermark`/`4_MIA`), `hw_exam/` (all HW + exams), `images/`, `old/` drafts, `.bib`/style files
- **`courses/deepmath/`** — Deep Learning Math course (**junior undergrad AI majors**). Mathematical foundations: probability/information theory/estimation (9 decks, from `tex/probability25.tex` + 2 added topics) and linear algebra/optimization (2 active decks, from `tex/optimization25.tex`). Full theorem–proof–implication arcs at slow pace; AI-application motivation per deck (CE loss, diffusion, Netflix completion, SGD). 2026 final block taught from prob09, opt01 (Lecture 10, 61 slides, 150 min) and opt02-convexity-gd (Lecture 11, 48 slides, 90 min); one optimization backup collection, `opt03-backup/`, holds the full opt01/opt03 editions and the old regression (opt02) and SGD (opt04) decks. The rigorous-undergrad counterpart to the grad treatments in `infotheory/` and `privacy/`. Each deck carries an HTML speaker note plus a screen-reader Markdown edition of that note at `<deck>/<deck>-note.md` (plain ASCII, LaTeX math, verbal figure descriptions). See `courses/deepmath/OUTLINE.md`.
- **`courses/trustworthy-ai/`** — Trustworthy AI course (**graduate working students**, mixed backgrounds including nontechnical; 14 lectures). Concept-first engineering: what can go wrong, why the mechanism matters, what the evidence tests and what remains uncertain; no proofs, no compulsory coding or activity. **All 14 lectures were refreshed and reviewed in 2026-12-27 jobs:** Lecture 01 is a 35-minute motivational overview; Lectures 02–14 are 80 minutes each (Lecture 02 includes three 3-minute browser demonstrations of randomized response inside its 80 minutes). Each lecture opens with motivation and ends once with a short summary frame. Decks live flat (`lecNN-*.html`). Modules: Foundations (Wk 1) · Privacy & Data (2–5: differential privacy, membership inference, memorization and extraction, unlearning with removal, suppression, filtering and revocation kept separate) · Reliability (6–7: hallucination and calibration, alignment failures) · Security (8–11: test-time robustness with scoped certificates, poisoning and backdoors, jailbreaks, synthetic-media evidence and provenance) · Provenance, Fairness & Agents (12–14: fairness, prompt injection, delegation); Wk 14 (trust beyond capability: bounded delegation with evidence) is the finale. Each lecture has a paired `-note.html` instructor note (Message → Explanation → Details and sources) and an optional `lecNNtech.html` technical supplement outside the core minutes. Pre-refresh versions are archived byte-identical in `backup/2026-12-27-trustworthy-ai/` (start at its README). Optional archival backups (not part of the refresh): lec14 survey material, sycophancy, copyright, model stealing, interpretability, fairness definitions, fairness mitigation, governance (former Wk 15). The light, concept-first pass over topics treated rigorously in `courses/privacy/`. See `courses/trustworthy-ai/OUTLINE.md`.

### `talks/` — standalone research presentations

- **`talks/20270111AIgrad/`** — "Is a PhD Still Worth It in the Age of AI?" (January 2027, 25 min, English slides with Korean speaker notes, concept-first, no math), given by Albert to AI graduate students. One hypothetical benchmark question is asked twice: 80 → 90 at S05, then 90 → 95? at S13. The talk covers LeCun on research versus engineering and the PhD as space to think, whose time AI saves, Osmani's offloading → surrender spectrum, the supervision paradox, the professor's Korean definition of a PhD, and a four-step Tuesday check of what the score means. 13 slides with inline SVG and no captured figures. Built by pipeline job `2027-01-01-phd-ai-presentation`. See the leaf `OUTLINE.md`.

- **`talks/261202YonseifutureAI/`** — Trustworthy AI talk for CEO-level senior leaders (45 min, English and Korean versions, concept-first, no math): "Trustworthy AI: What Should We Delegate?" — Albert's weekly-manual workflow as the running example; four sections (capability → consequence, real failure cases, who can steer an AI incl. prompt injection, five questions before delegating). English and Korean versions, 45 slides each, with speaker notes in each language (`-ko` suffix), two captured paper figures (Carlini, Eykholt) and one redrawn chart (Gender Shades). See the leaf `OUTLINE.md`.
- **`talks/261128yonseimath/`** — 연세대 과학영재교육원 수료식 특별강연 (2026-11-28, 25 min, Korean, concept-first; middle-school students at university-level math): "AI가 수학 문제를 푸는 시대, 무엇이 진짜 실력일까?" — AI at IMO/Navier–Stokes (dated, scoped), solving vs researching (Tao), real problem → math problem, an image-parity warm-up and a looping green-list demo leading to a text watermark taught as a coin test (exact binomial tail), Albert's own reflection on intuition, and AM–GM as same-perimeter rectangle area → Jensen (log concavity). 25 slides (incl. a year-free speaker intro), Korean note, generated figures and demo data (`figs/generate-figures.py`).
- **`talks/icml2026/`** — ICML 2026 5-min SlidesLive recording for the position paper "The Term 'Machine Unlearning' Is Overused in LLMs" (Yoon, Jun, No). 10 slides. Poster ID 67198.
- **`talks/kics260521dllm/`** — Diffusion LLMs (KICS, 2026-05-21): general-audience invited talk on masked-discrete diffusion (Rainbow Padding, A2D, dgMARK, Reversal Curse, DAPD). 1 deck, no notes.
- **`talks/krafton270108/`** — KRAFTON invited talk (2027-01-08, ≈47 min core, English, concept-first, LLM engineers new to alignment): "Beyond Refusal: Small Interventions, Large Alignment Effects" — refusal as an incomplete alignment test (LLM → LRM → agents, OpenAI Hugging Face incident, where alignment enters training, shallow alignment), SafePath 8-token primer and Truly Benign DPO as the core own work, then 04 Hidden Behavior, Inherited Traits (action/report divergence, emergent misalignment, subliminal learning, steering vs learned transfer; high-level takeaways only, detail in the notes) and 05 Designing the Training Ecosystem (training conditions shape generalization, a personal no-consciousness position separated from the engineering question, rechecks after each training transition). 48 slides in five chapters, visual-first with detail in the notes (2 removable optional modules: midtraining studies, activation steering), paired `-note.html` with pacing table, local `figs/` with provenance and regeneration scripts. Built by pipeline job `2026-12-16-krafton270108-alignment`; chapters 04–05 expanded by `2026-12-19-krafton270108-vector-ecosystem`; simplified by `2026-12-22-krafton270108-visual-simplification`.
- **`talks/math260624dllm/`** — Diffusion LLMs (math conference, June 2026): mathematician-facing variant of the KICS talk — more Gaussian SDE theory, deeper SEDD/RADD, formal DAPD problem, lab work compressed; adds Mercury/DiffusionGemma "in practice" slide. 1 deck, no notes.
- **`talks/postech260821/`** — POSTECH Ok-lab seminar (2026-08-21, 50 min, graduate AI audience): "Small Interventions, Large Effects" — REFT first-token diversification, SafePath 8-token safety primer, few-shot Benign DPO attack (GPT fine-tuning-service framing + TenBenign prior art), 4-slide unlearning-position close (two slides adapted from the icml2026 deck); high-level connections to SEAG/LSC/FedVPA-GP; lab-author photos on section dividers; 3 lab-publication slides (papers in the talk + other records since 2025: unlearning/safety, discrete diffusion) before the closer. 45 slides (incl. 4 NeurIPS-2026 rebuttal slides for REFT and Benign DPO), figures captured from papers, no notes. Renamed from `talks/postech260819/` 2026-08-20.
- **`talks/researchintro2609/`** — "Finding a Research Project" seminar (Sep 2026, first-year graduate students with no research experience, currently taking LLM/agent/RL courses): four sections — what a project is (new / nontrivial / defensible, and the single-prompt test), where to start (topics from your own interests, then **reproduce first** and work the gap reproduction exposes; worked RAG-QA example), reading the field (ML timeline, recent-beats-retro and how to do a recent topic at small scale, how to survey), and justification (wall label, positioning sentence, smallest convincing experiment, one-page brief). "Project is a new artwork" is the framing, used on two slides only. 33 slides, 13 inline SVG exhibits, no captured figures, no notes.
- **`talks/sangnam2609/`** — Sangnam Institute of Management "AI Leader" week 3 (Sep 2026, 3–4 h, business executives at freshman technical level): introduction to machine learning, rewritten from Albert's Korean source deck in English. 4 decks: model-is-a-function · linear regression and overfitting (incl. scaling laws) · gradient descent and classification (logistic = linear + squash) · frontier advances and AI-safety incidents (~1 h). Optimization mathematics, cross-validation, regularization, and the SVM/kernel chain deliberately dropped.
- **`talks/seoul/`** — 서울시 계약학과 (AI·첨단산업육성학과). `application/` holds the 2026 proposal materials (AI governance talk `seoul.html`, track record, figures, PDFs). `seminar2610/` is the 2026-10-02 설명회 deck (36 slides, Korean) for Seoul city employees: program intro, curriculum, admissions, academic operations.

## Quick lookup — where does X live?

| Topic | Location |
|---|---|
| Entropy definition / Gibbs / log-sum | `courses/infotheory/lectures/backup/01-entropy/entropy1-entropy-kl.html:131, :507, :582` |
| Chain rule / DPI / Fano | `courses/infotheory/lectures/backup/01-entropy/entropy2-joint-mi-fano.html:111, :426, :518` |
| Mutual information (discrete) | `courses/infotheory/lectures/backup/01-entropy/entropy2-joint-mi-fano.html:240` |
| Entropy / CE = H + D / Gibbs (active W1) | `courses/infotheory/lectures/01-entropy-lossless/lecture01-entropy-loss.html:269, :679, :831` |
| Kraft / entropy bounds / AEP / source coding theorem (active W2) | `courses/infotheory/lectures/01-entropy-lossless/lecture02-lossless-limits.html:260, :434, :641, :752` |
| Arithmetic coding / dyadic-cell termination / LLM compression (active W3) | `courses/infotheory/lectures/01-entropy-lossless/lecture03-arithmetic-llm.html:210, :571, :780` |
| Conditional entropy / mutual information / DPI (active W4) | `courses/infotheory/lectures/02-mutual-information/lecture04-mutual-information.html:366, :578, :1033` |
| Kraft / Kraft–McMillan / Shannon / Huffman | `courses/infotheory/lectures/backup/02-lossless/lossless1-codes.html:213, :252, :293, :493` |
| AEP / source coding theorem / arithmetic coding | `courses/infotheory/lectures/backup/02-lossless/lossless2-aep-arithmetic.html:98, :205, :413` |
| Markov entropy rate / LZ78 | `courses/infotheory/lectures/backup/02-lossless/lossless3-markov-universal.html:156, :283` |
| Differential entropy + bin discretization | `courses/infotheory/lectures/backup/03-diffentropy/diffentropy1-foundations.html:106, :117` |
| Gaussian MaxEnt / Hadamard / EPI | `courses/infotheory/lectures/backup/03-diffentropy/diffentropy2-maxent-gaussian.html:143, :221, :332` |
| Shannon–Hartley / water-filling / I-MMSE | `courses/infotheory/lectures/backup/03-diffentropy/diffentropy3-mi-awgn.html:161, :291, :389` |
| Score function / Tweedie's formula | `courses/privacy/lectures/backup/02-generative/diffusion1-foundations.html:679, :695` (theorem + 3-slide proof); theorem at `courses/infotheory/lectures/backup/07-diffusion/diff3-parameterizations.html:121` |
| DDPM forward + VLB derivation | `courses/privacy/lectures/backup/02-generative/diffusion2-ddpm.html:187-708`; `courses/infotheory/lectures/backup/07-diffusion/diff2-diffusion.html:153-212` |
| SDE / Fokker–Planck / Anderson reverse | `courses/privacy/lectures/backup/02-generative/diffusion3-sde-score.html` (FP `:379`, Anderson `:618`, score matching `:868`, VP kernel `:1021`) |
| DDIM (non-Markovian, deterministic, ODE) | `courses/privacy/lectures/backup/02-generative/diffusion4-ddim.html` (loss invariance `:223`, σ-family `:463`, marginal invariance `:475`, predicted clean `:715`, exact Euler `:900`, PF-ODE `:975`) |
| Classifier guidance + inpainting + CFG | `courses/privacy/lectures/backup/02-generative/diffusion5-guidance-discrete.html` (conditional score `:241`, tilted target `:445`, coordinatewise forward `:555`, exact paste `:633`, CFG identity `:811`) |
| Discrete diffusion / score-entropy loss | `courses/privacy/lectures/backup/02-generative/diffusion5-guidance-discrete.html` (rate matrix `:1204`, reverse rate `:1217`, ratio score `:1308`, score entropy `:1373`, denoising score entropy `:1445`); `talks/kics260521dllm/kics260521dllm.html:192-205` (SEDD) |
| LLM overview (tokens, transformer, NLL, post-training, sampling) | `courses/privacy/lectures/backup/02-generative/llm.html` (chain rule `:214`, attention `:329`, causal mask `:369`, generation cost `:499`) |
| Cross-entropy = entropy + KL; perplexity | `courses/privacy/lectures/backup/02-generative/llm.html:547, :592, :604` |
| KL-regularized RLHF optimum → DPO (+ NPO preview) | `courses/privacy/lectures/backup/02-generative/llm.html:810` (theorem), `:917` (DPO), `:939` (NPO) |
| Temperature / top-$k$ / nucleus sampling | `courses/privacy/lectures/backup/02-generative/llm.html:975, :987, :1043` |
| LLM privacy-hook map (loss / verbatim / sampling / conditional) | `courses/privacy/lectures/backup/02-generative/llm.html:1089` |
| Differential entropy, quantization bridge, Gaussian MaxEnt (active W5) | `courses/infotheory/lectures/03-lossy-quantization/lecture05-continuous-quantization.html:237, :299, :924` |
| Rate–distortion theorem: converse + random-codebook achievability (active W6) | `courses/infotheory/lectures/03-lossy-quantization/lecture06-rate-distortion.html:463, :486-611, :871-1148` |
| Gaussian R(D) proof, Lloyd–Max, output-weighted error (active W7) | `courses/infotheory/lectures/03-lossy-quantization/lecture07-gaussian-scalar.html:205, :635, :1208` |
| TurboQuant rotation + QJL residual correction, KV-cache attention (active W8) | `courses/infotheory/lectures/03-lossy-quantization/lecture08-turboquant.html:349, :999-1127, :1263` |
| Joint vs product classification, Barber–Agakov and Donsker–Varadhan MI bounds, population vs sample (active W9) | `courses/infotheory/lectures/04-variational-contrastive/lecture09-variational-mi.html:317, :426, :805-921, :969, :1081` |
| InfoNCE two-gap lower-bound proof, ln K ceiling, CLIP symmetric loss, zero-shot scoring (active W10) | `courses/infotheory/lectures/04-variational-contrastive/lecture10-infonce-clip.html:393, :419-606, :669, :1056, :1298` |
| IB Lagrangian, relevance decomposition (predictive KL), IB as RD, interior stationarity / soft assignment (active W11) | `courses/infotheory/lectures/05-information-bottleneck/lecture11-information-bottleneck.html:456, :468-518, :558, :669, :700-842, :939` |
| Supervised VIB: rate bound with gap, sign-correct objective, two-gap identity (active W12) | `courses/infotheory/lectures/05-information-bottleneck/lecture12-supervised-vib.html:467, :482-520, :694, :718, :870` |
| JS divergence = I(X;Z) for a fair mixture label; ≤ 1 bit (active P11) | `courses/infotheory/lectures/05-information-bottleneck/problems11-js-information.html:346-371, :462, :472` |
| ELBO by reweighting + Jensen, gap = posterior KL, reconstruction / prior-KL split (active W13) | `courses/infotheory/lectures/06-vae-diffusion/lecture13-variational-inference.html:399, :426-475, :502, :516-539, :623, :649-671` |
| Gaussian prior KL proof, pathwise gradient proof, scalar VAE (active W14) | `courses/infotheory/lectures/06-vae-diffusion/lecture14-gaussian-vae-diffusion.html:156, :184-254, :377, :432-472, :475, :707` |
| Diffusion as a latent bound: terms, conditional-Gaussian target, mean-KL → noise regression, weights (active W14) | `courses/infotheory/lectures/06-vae-diffusion/lecture14-gaussian-vae-diffusion.html:909, :945, :966, :986, :1013-1051` |
| Shannon lower bound for ternary Hamming RD, φ(D) plateau, attaining law (active P13) | `courses/infotheory/lectures/06-vae-diffusion/problems13-ternary-rate-distortion.html:180-255, :297-365, :432-496` |
| Star-factorized variational bound, whole-tail model (active P14) | `courses/infotheory/lectures/06-vae-diffusion/problems14-star-variational-bound.html:303-400, :414` |
| Rate–distortion theorem (Shannon) | `courses/infotheory/lectures/backup/04-lossy/lossy1-foundations.html:258-311` |
| Lloyd–Max / scalar quantization | `courses/infotheory/lectures/backup/04-lossy/lossy1-foundations.html:143-199` |
| Gaussian R(D), Shannon lower bound, pruning | `courses/infotheory/lectures/backup/04-lossy/lossy2-gaussian-laplacian.html:63-232` |
| Lattice / E8 / QUIP# | `courses/infotheory/lectures/backup/04-lossy/lossy3-lattice-quip.html` |
| TURBOQUANT (online VQ for KV cache) | `courses/infotheory/lectures/backup/04-lossy/lossy4-turboquant.html` |
| Variational MI lower bounds (BA, DV, NWJ, MINE) | `courses/infotheory/lectures/backup/05-mi/mi1-bounds.html` |
| $f$-divergence unification of MI bounds | `courses/infotheory/lectures/backup/05-mi/mi1-bounds.html:261-280` |
| InfoNCE / CLIP | `courses/infotheory/lectures/backup/05-mi/mi2-infonce-clip.html` |
| $f$-divergence definition + properties (DPI, info inequality) | `courses/infotheory/lectures/backup/06-divergence/div1-fdivergence-gan.html:121, :229` |
| GAN $\equiv$ Jensen–Shannon minimization (theorem + proof) | `courses/infotheory/lectures/backup/06-divergence/div1-fdivergence-gan.html:330, :341-350` |
| Hockey-stick divergence (DP connection) | `courses/infotheory/lectures/backup/06-divergence/div1-fdivergence-gan.html:166` |
| Fisher divergence + score function | `courses/infotheory/lectures/backup/06-divergence/div2-fisher-score.html:91, :141` |
| Denoising score matching theorem (Vincent 2011) | `courses/infotheory/lectures/backup/06-divergence/div2-fisher-score.html:193, :220-253` |
| Diffusion ELBO $\equiv$ DSM theorem | `courses/infotheory/lectures/backup/07-diffusion/diff3-parameterizations.html:198` (capstone); cites Vincent from `courses/infotheory/lectures/backup/06-divergence/div2-fisher-score.html:193` |
| MIA foundations (Homer power analysis, MI game, Neyman–Pearson, DP ROC cap, metrics) | `courses/privacy/lectures/backup/04-mia/mia1-foundations.html` |
| Homer 2008 genome MIA, concept-first (released averages vs known genome; NIH access reassessment) | `courses/trustworthy-ai/lec03-mia.html:229` (S13, p. 8) |
| Shadow models as Monte-Carlo estimation of $P_1,P_0$ (Shokri / per-class / LOGAN / seq2seq) | `courses/privacy/lectures/backup/04-mia/mia2-shadow.html` |
| Shadow-model correctness + mis-specification (Prop 1, Thm 1, Cor 1 — with proofs) | `courses/privacy/lectures/backup/04-mia/mia2-shadow.html:280, :321, :437` |
| Optimal GAN discriminator $D^\star = p_{\text{data}}/(p_{\text{data}}+p_g)$ + JSD identity (proofs) | `courses/privacy/lectures/backup/04-mia/mia2-shadow.html:1152, :1186` — privacy framing (attack signal is a density ratio); information-theoretic framing at `courses/infotheory/lectures/backup/06-divergence/div1-fdivergence-gan.html:330` |
| Uncalibrated perplexity threshold — degenerate LRT, pooling costs half the population | `courses/privacy/lectures/backup/04-mia/mia2-shadow.html:1423, :1500` |
| MIA theory (Yeom / Sablayrolles / ML-Leaks / Nasr) | `courses/privacy/lectures/backup/04-mia/mia3-theory.html` |
| LiRA, RMIA, label-only, attack hierarchy | `courses/privacy/lectures/backup/04-mia/mia4-modern.html` |
| Closed form of the LiRA test (Thm 1) + per-example calibration dominates pooling (Prop 1) | `courses/privacy/lectures/backup/04-mia/mia4-modern.html:385, :548` |
| Nested conditioning cannot hurt (Thm 2) — and why the ordering is only partial | `courses/privacy/lectures/backup/04-mia/mia4-modern.html:951, :1021` |
| Post-processing cannot help an MIA defense (Prop 5 / Cor 3, proved from DPI) | `courses/privacy/lectures/backup/04-mia/mia4-modern.html:1609, :1632` |
| Diffusion MIA — per-timestep reconstruction loss as the membership statistic | `courses/privacy/lectures/backup/04-mia/mia4-modern.html:1747, :1811` |
| LLM MIA (perplexity, neighbourhood, SPV-MIA, context-aware, InfoRMIA) as five estimators of one null | `courses/privacy/lectures/backup/04-mia/mia5-llm.html:545` |
| Blind baselines beat published LLM MIAs — a benchmark validity failure (Prop 7, proved) | `courses/privacy/lectures/backup/04-mia/mia5-llm.html:1424, :1472` |
| Per-record instability: good AUC, coin-flip decisions (Prop 6, proved) | `courses/privacy/lectures/backup/04-mia/mia5-llm.html:1306` |
| Extractable $\subsetneq$ inferable (Prop 8, proved, with counterexample to the converse) | `courses/privacy/lectures/backup/04-mia/mia5-llm.html:1733, :1768` |
| Bartz v. Anthropic $1.5B settlement (Reuters cite) | `courses/privacy/lectures/backup/03-memorization/memorization-diffusion.html:162` |
| Memorization defined three ways (extraction / SSCD / Webster taxonomy) | `courses/privacy/lectures/backup/03-memorization/memorization-diffusion.html:269, :426, :518` |
| Diffusion memorization — Carlini/Somepalli/Webster/Wen/Ross | `courses/privacy/lectures/backup/03-memorization/memorization-diffusion.html:215-891` |
| Local intrinsic dimension (small-ball def + Levina–Bickel MLE) | `courses/privacy/lectures/backup/03-memorization/memorization-diffusion.html:815, :855` |
| Smoothed thin support — $D-k$ eigenvalues at $-\sigma^{-2}$ (theorem + proof) | `courses/privacy/lectures/backup/03-memorization/memorization-diffusion.html:941-1012` |
| SAIL — Lemmas 4.1–4.3 with proofs + eigenvalue figure + objective | `courses/privacy/lectures/backup/03-memorization/memorization-diffusion.html:892-1421` |
| CLIP padding-embedding memorization (Kim & No 2026) | `courses/privacy/lectures/backup/03-memorization/memorization-diffusion.html:1423-1620` |
| Memorization — canary, exposure theory, $k$-extractable | `courses/privacy/lectures/backup/03-memorization/memorization-llm.html:196-460`, `:735` |
| Counterfactual memorization + long-tail theorem (Feldman) | `courses/privacy/lectures/backup/03-memorization/memorization-llm.html:511-660` |
| Repetition scaling formal law | `courses/privacy/lectures/backup/03-memorization/memorization-llm.html:872` |
| Min-K%++ probe | `courses/privacy/lectures/backup/03-memorization/memorization-llm.html:1162` |
| ACR (Schwarzschild 2024) + MiniPrompt + counting bound | `courses/privacy/lectures/backup/03-memorization/memorization-llm.html:1268-1534` |
| Cooper book extraction (open-weight LLMs) | `courses/privacy/lectures/backup/03-memorization/memorization-llm.html:1586-1666` |
| Certified $(\varepsilon,\delta)$-unlearning (Definition 3; Props 1–2; certified $\ne$ DP) | `courses/privacy/lectures/backup/05-unlearning/unlearning1-foundations.html:259-381` |
| Influence function (IU) — derived from the IFT, leads into the Newton block | `courses/privacy/lectures/backup/05-unlearning/unlearning1-foundations.html:463-571` |
| Theorems 1–3: Newton step (proved), Gaussian certification, Sekhari capacity | `courses/privacy/lectures/backup/05-unlearning/unlearning1-foundations.html:572-983` |
| MIA recall + Proposition 4 (certification caps every metric; HW4 woven in) | `courses/privacy/lectures/backup/05-unlearning/unlearning1-foundations.html:1522-1571` |
| SCRUB / SalUn / $\ell_1$-sparse / RURK classification unlearn | `courses/privacy/lectures/backup/05-unlearning/unlearning1-foundations.html:1241-1412` |
| IDI / COLA (lab unlearning eval, both with paper figures) | `courses/privacy/lectures/backup/05-unlearning/unlearning1-foundations.html:1641-1748` |
| Why certified unlearning fails for LLMs (P1–P4; Prop 1, Lemmas 2–3, Prop 4) | `courses/privacy/lectures/backup/05-unlearning/unlearning2-llm.html:107-460` |
| GA / NPO / SimNPO / entropy-max / ELM / RMU — one weighted-gradient family (Props 5/8/9/10, Thms 6/7) | `courses/privacy/lectures/backup/05-unlearning/unlearning2-llm.html:461-911` |
| TOFU / WMDP / RWKU / MUSE — main figure + what each actually measures (Thm 11, Cor 12, Props 13–14) | `courses/privacy/lectures/backup/05-unlearning/unlearning2-llm.html:912-1304` |
| Deletion vs suppression — closure under a fine-tuning budget (Def 15, Prop 16, Cor 17) | `courses/privacy/lectures/backup/05-unlearning/unlearning2-llm.html:1305-1613` |
| Benign + syntactic relearning (lab), DUSK, R-TOFU | `courses/privacy/lectures/backup/05-unlearning/unlearning2-llm.html:1407-1520` |
| Position: "Unlearning" overused in LLMs (5-min ICML talk) | `talks/icml2026/icml2026.html` |
| How to find a research project topic (reproduce-then-find-the-gap) | `talks/researchintro2609/researchintro2609.html` |
| REFT (first-token diversification for RLVR) | `talks/postech260821/postech260821.html:167-464` (rebuttal: 403-449) |
| SafePath (8-token safety primer for LRMs) | `talks/postech260821/postech260821.html:466-589` |
| Benign DPO attack + fine-tuning-as-a-service | `talks/postech260821/postech260821.html:591-774` (rebuttal: 695-745) |
| SafePath for an engineering audience (8-token primer, harm/reasoning trade-off, primer reappearance, training cost) | `talks/krafton270108/krafton270108.html:788-954` |
| Truly Benign DPO (10 harmless pairs, transfer, contrast ablation, audit difficulty) | `talks/krafton270108/krafton270108.html:956-1143` |
| Refusal as an incomplete alignment test; action/report divergence, emergent misalignment, subliminal learning, steering vs learned trait transfer (concept-first) | `talks/krafton270108/krafton270108.html:439-786`, `:1145-1237` |
| Training-ecosystem design: training conditions shape generalization, personal position vs engineering question, rechecks after training transitions (environment and trajectory detail in the notes) | `talks/krafton270108/krafton270108.html:1239-1331` |
| Watermark as a coin test for a general audience (Korean, toy lunch example, exact Binomial(100,½) tail) | `talks/261128yonseimath/261128yonseimath.html:347-483` |
| AM–GM as fixed-perimeter rectangle area (square is largest) → Jensen via log concavity (concept-first, Korean) | `talks/261128yonseimath/261128yonseimath.html:538-577` |
| Kirchenbauer green-list + z-test + entropy-bound proof | `courses/privacy/lectures/backup/06-watermark/watermark.html:245-592` |
| Gumbel distribution + Gumbel-max trick + full proof | `courses/privacy/lectures/backup/06-watermark/watermark.html:616-742` |
| Aaronson rule + distortion-free definition and proof | `courses/privacy/lectures/backup/06-watermark/watermark.html:743-810` |
| Kuditipudi ITS + edit-distance robustness | `courses/privacy/lectures/backup/06-watermark/watermark.html:824-957` |
| Christ–Gunn–Zamir undetectable + PRF construction | `courses/privacy/lectures/backup/06-watermark/watermark.html:1014-1268` |
| Watermarking limits, impossibility, detection/distortion tradeoff | `courses/privacy/lectures/backup/06-watermark/watermark.html:1270-1422` |
| Unigram-Watermark robustness + adaptive $\delta_t$ | `courses/privacy/lectures/backup/06-watermark/watermark.html:1487-1620` |
| SynthID-Text production watermark | `courses/privacy/lectures/backup/06-watermark/watermark.html:1705` |
| dgMARK diffusion-LM watermark (scheme + detection) | `courses/privacy/lectures/backup/06-watermark/watermark.html:1745-1774` |
| Pure ε-DP, randomized response (bit + report vector), debiased estimate (active course) | `courses/privacy/lectures/01-privacy-foundations/w01-dp-randomized-response.html` (definition `:306`, RR theorem `:526`, vector theorem `:627`) |
| Laplace mechanism, exponential mechanism privacy + utility (active course) | `courses/privacy/lectures/01-privacy-foundations/w02-private-mechanisms.html` (Laplace `:359`, EM `:576`, utility `:693`) |
| Post-processing, adaptive composition, group privacy, subsampling amplification (active course) | `courses/privacy/lectures/01-privacy-foundations/w03-privacy-properties.html` (`:220`, `:326`, `:469`, `:571`) |
| (ε, δ)-DP, privacy loss tail bound, Gaussian mechanism with proof (active course) | `courses/privacy/lectures/02-private-learning/w04-approximate-dp.html` (definition `:228`, tail bound `:365`, Gaussian `:548`) |
| Rényi DP, Gaussian divergence, RDP composition, RDP → (ε, δ) conversion (active course) | `courses/privacy/lectures/02-private-learning/w05-renyi-accounting.html` (RDP `:375`, Gaussian `:418`, composition `:597`, conversion `:702`) |
| DP-SGD: clipping sensitivity, Poisson sampling, RDP ledger, release boundary (active course) | `courses/privacy/lectures/02-private-learning/w06-dp-sgd.html` (clipping `:400`, algorithm `:578`, ledger `:755`, conversion `:786`) |
| LLM chain-rule loss, canary rank and exposure, repeated-sampling match probability (active course) | `courses/privacy/lectures/04-llm-privacy/w09-llm-memorization.html` (chain rule `:504`, exposure `:774`, threshold `:854`, repeated draws `:1000`) |
| Green-list promotion proof, toy-null green count and z-score, exact binomial tail (active course) | `courses/privacy/lectures/04-llm-privacy/w10-text-watermarking.html` (promotion `:329-395`, moments `:594-615`, exact tail `:669`) |
| LLM membership: sequence loss, Min-K score, matched evaluation (Duan et al.) (active course) | `courses/privacy/lectures/04-llm-privacy/w11-llm-membership.html` (loss `:391-478`, Min-K `:661-736`, evaluation `:918-1047`) |
| Newton unlearning residual theorem with proof; influence vs retained Newton; classroom Gaussian output-noise comparison (active course) | `courses/privacy/lectures/05-data-removal/w12-convex-unlearning.html` (theorem `:623`, proof `:652-789`, Gaussian recall `:934`, release inequalities `:964`) |
| NPO gradient weight, GA vs NPO, TOFU forget quality and model utility (active course) | `courses/privacy/lectures/05-data-removal/w13-llm-unlearning.html` (weighted gradient `:568`, weights `:583-649`, TOFU Fig. 1 `:959`, forget quality `:1066`, NPO figures `:1146`, `:1162`) |
| LLM-assisted account linkage (precision/recall, fixed pool), indirect disclosure (InferPriv), false attribution, privacy boundaries (active course) | `courses/privacy/lectures/06-agent-privacy/w14-agent-privacy.html` (precision `:260`, recall `:304`, Fig. 3 `:363`, control `:691`, bars `:739`, citation `:962`, boundaries `:1009-1173`) |
| NPO softplus gradient, pointwise envelope, probability-gradient bound (active course) | `courses/privacy/lectures/06-agent-privacy/w14-problems.html` (softplus `:201`, envelope `:337`, proof `:439-482`, finite check `:483`) |
| **DP foundations series (dp1–dp7)** | `courses/privacy/lectures/backup/01-dp/dp1`…`dp7-ml-paradigms.html` |
| DP definition / LDP vs central / PrivUnit | `courses/privacy/lectures/backup/01-dp/dp8-fl.html:364-569` |
| RRSC + k-closest exact-optimality (NeurIPS 2023) | `courses/privacy/lectures/backup/01-dp/dp8-fl.html:571-822` |
| DP-SGD / DP-Diffusion / DP-RDM | `courses/privacy/lectures/backup/01-dp/dp8-fl.html:827-1004` |
| Continuous SDE diffusion at a glance (Song et al.) | `talks/kics260521dllm/kics260521dllm.html:99` |
| Masked diffusion at a glance | `talks/kics260521dllm/kics260521dllm.html:115` |
| Reverse process needs a ratio (concrete score) | `talks/kics260521dllm/kics260521dllm.html:179` |
| Rainbow Padding (EOS overflow, ICLR 2026) | `talks/kics260521dllm/kics260521dllm.html:319-461` |
| DAPD (attention dependency graph, ICML 2026) | `talks/kics260521dllm/kics260521dllm.html:463-669` |
| Diffusion-LLM safety (A2D) | `talks/kics260521dllm/kics260521dllm.html:694` |
| dgMARK (diffusion-LLM watermarking, ICML 2026) | `talks/kics260521dllm/kics260521dllm.html:707` |
| Reversal curse in MDMs | `talks/kics260521dllm/kics260521dllm.html:720` |
| Threat-model notation (goal, knowledge, actions), one test vs several trust questions | `courses/trustworthy-ai/lec01tech.html:55` · `courses/trustworthy-ai/lec01-introduction.html:612` |
| $(\varepsilon,\delta)$-DP intuition (concept-first) / formal | `courses/trustworthy-ai/lec02-privacy-dp.html:1050`, δ `:1119` · formal in `courses/trustworthy-ai/lec02tech.html` |
| Randomized response worked through (70% observed → 90% estimate, browser demos) | `courses/trustworthy-ai/lec02-privacy-dp.html:526` · demos `courses/trustworthy-ai/demos/rr-recovery/` |
| DP-SGD intuition (clip + noise) / formal algorithm | `courses/trustworthy-ai/lec02-privacy-dp.html:1460` · formal in `courses/trustworthy-ai/lec02tech.html` |
| Membership-inference error rates and base rates, concept-first (TPR/FPR, ROC/AUC, precision at a base rate) | `courses/trustworthy-ai/lec03-mia.html:766`; formal `courses/trustworthy-ai/lec03tech.html:191-228` |
| Training-data extraction, concept-first (exact vs near-verbatim, denominators, matched non-training controls) | `courses/trustworthy-ai/lec04-memorization.html:744`; formal `courses/trustworthy-ai/lec04tech.html:216-353` |
| Machine unlearning, concept-first (retrain reference, exact vs approximate, SISA, gradient ascent, TOFU/MUSE, relearning) | `courses/trustworthy-ai/lec05-unlearning.html` (reference `:275`, SISA `:697`, evaluation `:842`, relearning `:1049`); single-record formal definitions `courses/trustworthy-ai/lec05tech.html:112-159` |
| Adversarial robustness: allowed test-time changes, tested-survivor upper bounds, scoped smoothing certificates | `courses/trustworthy-ai/lec08-adversarial.html` · optional formal `courses/trustworthy-ai/lec08tech.html`; exact source/ID/line map in the course leaf OUTLINE |
| Poisoning: training-time integrity versus test-time changes | `courses/trustworthy-ai/lec09-poisoning.html` S13 p. 6 `:125`, S18 p. 8 `:145` |
| Poisoning: clean utility versus target-conditioned success | `courses/trustworthy-ai/lec09-poisoning.html` S38 p. 14 `:205`, S39 p. 15 `:215` |
| Poisoning: trusted byte identity is not content truth | `courses/trustworthy-ai/lec09-poisoning.html` S79 p. 23 `:301`, S112 p. 24 `:311` |
| Poisoning detectors: recall, precision and false-positive cost | `courses/trustworthy-ai/lec09-poisoning.html` S113 p. 38 `:470`, S114 p. 39 `:479`; `courses/trustworthy-ai/lec09tech.html` S125 p. 10 `:449`, S126 p. 11 `:477` |
| Poisoning: dated code-model defense evidence and limitations | `courses/trustworthy-ai/lec09-poisoning.html` S116 p. 41 `:497`, S117 p. 42 `:506`, S118 p. 43 `:523`, S119 p. 44 `:532`, S120 p. 45 `:541` |
| Poisoning: optional count, projection and outcome-denominator checks | `courses/trustworthy-ai/lec09tech.html` S95 p. 3 `:183`, S100 p. 4 `:208`, S102 p. 5 `:245`, S103a p. 6 `:332`, S103b p. 7 `:347`, S104 p. 8 `:387`, S127a p. 12 `:503`, S127b p. 13 `:529` |
| Synthetic-media evidence routes; origin versus truth | `courses/trustworthy-ai/lec11-synthetic-media.html` S10 p. 5 `:183`, S11 p. 4 `:154` |
| Synthetic media: marking coverage and reader compatibility | `courses/trustworthy-ai/lec11-synthetic-media.html` S09 p. 10 `:318`, S15 p. 11 `:348`, S44 p. 16 `:451` |
| Synthetic-media detectors: cutoff and false-alarm denominator | `courses/trustworthy-ai/lec11-synthetic-media.html` S20 p. 13 `:396`, S77 p. 18 `:486`; `courses/trustworthy-ai/lec11tech.html` S15 p. 3 `:81` |
| Synthetic-media detectors: base rates and reliability among flags | `courses/trustworthy-ai/lec11-synthetic-media.html` S50a p. 19 `:532` through S50c p. 21 `:687`, S51 p. 22 `:696`, S78 p. 23 `:725`; `courses/trustworthy-ai/lec11tech.html` S10a p. 5 `:142`, S10b p. 6 `:176` |
| Synthetic-media detectors: historical population and generator evaluation | `courses/trustworthy-ai/lec11-synthetic-media.html` S52a p. 25 `:770`, S52b1 p. 26 `:797`, S52b2 p. 27 `:811`, S80 p. 28 `:825`, S81 p. 29 `:859` |
| C2PA record validation versus trust and context | `courses/trustworthy-ai/lec11-synthetic-media.html` S61a p. 33 `:971`, S61b p. 34 `:986`, S63a p. 36 `:1059`, S63b p. 37 `:1090`; `courses/trustworthy-ai/lec11tech.html` S17 p. 7 `:186` |
| Synthetic media: completed editorial evidence-to-decision case | `courses/trustworthy-ai/lec11-synthetic-media.html` S85 p. 44 `:1306` through S89 p. 48 `:1422`; sole ending S73 p. 49 `:1452` |
| Optional technical supplements per lecture (definitions, measurement checks and derivations within each lecture's stated scope) | `courses/trustworthy-ai/lec01tech.html`–`courses/trustworthy-ai/lec14tech.html` (14 active supplements; historical backup supplements are listed separately in the course OUTLINE) |
| AI governance & regulation (EU AI Act + Omnibus timeline, US EOs, Korea AI Basic Act, NIST RMF/GenAI Profile, frontier-lab safety frameworks, summits/AISIs) | `courses/trustworthy-ai/backup-governance.html` (optional archival backup, former Wk 15, last revised 2026-08/09; dated, not current legal guidance; see leaf OUTLINE §03–04) |

## Cross-references

Same topic, different decks (use the more recent / more detailed):
- **VAE / ELBO**: rigorous derivation `courses/infotheory/lectures/backup/07-diffusion/diff1-vae-elbo.html`
- **Hierarchical-VAE view of diffusion**: `courses/infotheory/lectures/backup/07-diffusion/diff2-diffusion.html` (information-theoretic, Markov rewrite)
- **Diffusion from-scratch (Bayes route)**: `courses/privacy/lectures/backup/02-generative/diffusion1-foundations.html` (Taylor + complete-square proof, less abstract)
- **Tweedie**: convolution-derivative proof `courses/privacy/lectures/backup/02-generative/diffusion1-foundations.html:692-753`; alternate proof `courses/infotheory/lectures/backup/07-diffusion/diff3-parameterizations.html:135`
- **$f$-divergence variational dual**: brief in `courses/infotheory/lectures/backup/05-mi/mi1-bounds.html:261` (KL instances); full development in `courses/infotheory/lectures/backup/06-divergence/div1-fdivergence-gan.html:121-300`
- **Score matching $\equiv$ diffusion training**: Vincent DSM theorem + proof `courses/infotheory/lectures/backup/06-divergence/div2-fisher-score.html:193-253`; ELBO $\equiv$ DSM capstone `courses/infotheory/lectures/backup/07-diffusion/diff3-parameterizations.html:156-209`

## Companion notes pattern

`<deck>.html` is the deck. `<deck>-note.html` (where present) holds:
- Long-form proofs (theorem cited on slide → full derivation in notes)
- Intuition that doesn't fit on a slide
- Edge cases, comparison tables, references
- Look in the `-note.html` for "why does this hold" / "what's the precise statement" detail.

`courses/infotheory/` has notes for every deck. `courses/privacy/lectures/backup/04-mia/` has notes for every deck. `courses/privacy/lectures/backup/02-generative/` has notes for every diffusion lecture (1–5); `llm.html` has no note. `talks/kics260521dllm/`, `talks/math260624dllm/`, and `courses/privacy/lectures/backup/01-dp/` do **not** have companion notes — proof detail is in-deck or in `note/2_difffusion.tex` (under `courses/privacy/lectures/backup/02-generative/`).

## Authoring conventions

- Course lecture decks live at `courses/<course>/lectures/<NN-topic>/<deck>.html` — reference path `../../../../reference/`.
- Research talks live at `talks/<name>/<deck>.html` — reference path `../../reference/`.
- Build: `python3 scripts/bundle.py <path>/<deck>.html` → `<deck>.standalone.html` (gitignored).
- Lint: `python3 scripts/lint-deck.py --all`.
- Outline pointers: `python3 scripts/outline-lint.py` verifies every `file:line` cited in any `OUTLINE.md` still exists and is within the file's length. Run it after edits that shift line numbers.
