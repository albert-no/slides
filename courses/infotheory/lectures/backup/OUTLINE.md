# infotheory/lectures/backup/ — Archived original lecture series (not the active syllabus)

> **Archived 2026-12-22** (job `2026-12-22-infotheory-w01-w03`). These eight folders are the pre-refactor AAI5016 decks and notes, moved here unchanged except for the stylesheet/script path depth (`../../../../reference/` → `../../../../../reference/`). They are kept for reference and reuse; known errors are not corrected here (see `log/2026-12-22-infotheory-w01-w03/evidence.md`, E20/E30). The active 14-week series is indexed in `../OUTLINE.md`.


Master-level series with paired `<deck>.html` + `<deck>-note.html`. Notes hold full derivations and proof detail; decks hold the rigorous statements + intuition. Folders are numbered in reading order (`01-`…`08-`); deck filenames keep their intra-topic numbering (`entropy1-…`, `lossless1-…`).

The companion LaTeX lecture notes live two levels up in `../../notes/`; exams in `../../exam/`; the frozen legacy source in `../../overleaf/`.

## Subfolders

- **`01-entropy/`** — Foundations: entropy and basic information-theoretic quantities (2 lectures): entropy + KL → joint, conditional, MI, Fano. See `01-entropy/OUTLINE.md`.
- **`02-lossless/`** — Lossless compression (3 lectures): codes/Kraft/Huffman → AEP/arithmetic → Markov/universal/LZ. See `02-lossless/OUTLINE.md`.
- **`03-diffentropy/`** — Differential entropy and continuous-domain MI (3 lectures): foundations → MaxEnt/Gaussian/EPI → MI/AWGN/water-filling/I-MMSE. See `03-diffentropy/OUTLINE.md`.
- **`04-lossy/`** — Rate–distortion theory + modern LLM compression (4 lectures): foundations → Gaussian/Laplacian + pruning + CROM → lattice codes & QUIP# → TURBOQUANT. See `04-lossy/OUTLINE.md`.
- **`05-mi/`** — Mutual-information estimation (2 lectures): variational lower bounds (BA, DV, NWJ, MINE) → InfoNCE & CLIP; closes with $f$-divergence unification. See `05-mi/OUTLINE.md`.
- **`06-divergence/`** — Divergence families behind modern generative training (2 lectures): $f$-divergence + GAN $\equiv$ JS minimization → Fisher divergence + denoising score matching. See `06-divergence/OUTLINE.md`.
- **`07-diffusion/`** — Diffusion through the information-theory lens (3 lectures): VAE/ELBO → hierarchical VAE → parameterizations + Tweedie; closes by showing diffusion ELBO $\equiv$ score matching (using machinery from `06-divergence/`). See `07-diffusion/OUTLINE.md`.
- **`08-ib/`** — Information Bottleneck (2 lectures): IB Lagrangian + self-consistent equations → Variational IB + deep learning. Connects MI bounds from `05-mi/`, rate-distortion from `04-lossy/`, DPI from `01-entropy/`. See `08-ib/OUTLINE.md`.

## Reading order (suggested for a full master's course)

1. **`01-entropy/`** — discrete entropy, KL, MI, DPI, Fano. Foundation.
2. **`02-lossless/`** — entropy as the operational compression limit; Kraft, AEP, arithmetic, LZ.
3. **`03-diffentropy/`** — continuous-domain analogue; Gaussian as MaxEnt; AWGN capacity.
4. **`04-lossy/`** — rate–distortion theory; classical R(D) and modern LLM compression.
5. **`05-mi/`** — variational MI bounds; InfoNCE/CLIP.
6. **`06-divergence/`** — $f$-divergence + GAN, Fisher + denoising score matching.
7. **`07-diffusion/`** — generative modeling through the info-theoretic lens; closes the loop by showing diffusion ELBO $\equiv$ score matching.
8. **`08-ib/`** — the information bottleneck: compression for relevance; connects MI, R(D), and deep learning.

## Themes

- **entropy / lossless / diffentropy** establish the discrete- and continuous-domain toolkits.
- **lossy** ramps from classical R(D) to **applied compression of LLM weights and KV caches** (QUIP#, TURBOQUANT).
- **mi** culminates in the MI view of CLIP — the bridge between variational-bound theory and contrastive learning.
- **divergence** synthesizes the divergence families: $f$-divergences unify MI/GAN; Fisher + DSM sets up the score-based view.
- **diffusion** is the *theoretical* side of diffusion (see `courses/privacy/lectures/backup/02-generative/` for the from-scratch Bayes-route version); closes by showing diffusion ELBO $\equiv$ DSM, using `06-divergence/` machinery.
- **ib** bridges information theory and deep learning: IB Lagrangian reuses MI from `01-entropy/` and rate-distortion from `04-lossy/`; the information plane gives a diagnostic lens for DNN representations.

## Cross-deck pointers

| Topic | Lecture | Line |
|---|---|---|
| Entropy definition | `01-entropy/entropy1-entropy-kl.html` | `:131` |
| Gibbs inequality | `01-entropy/entropy1-entropy-kl.html` | `:507` |
| Log-sum inequality | `01-entropy/entropy1-entropy-kl.html` | `:582` |
| Chain rule (entropy) | `01-entropy/entropy2-joint-mi-fano.html` | `:111` |
| Conditioning reduces entropy | `01-entropy/entropy2-joint-mi-fano.html` | `:167` |
| Mutual information definition | `01-entropy/entropy2-joint-mi-fano.html` | `:240` |
| Data processing inequality | `01-entropy/entropy2-joint-mi-fano.html` | `:426` |
| Fano's inequality | `01-entropy/entropy2-joint-mi-fano.html` | `:518` |
| Kraft inequality | `02-lossless/lossless1-codes.html` | `:213` |
| Kraft–McMillan | `02-lossless/lossless1-codes.html` | `:252` |
| Shannon code (entropy bound) | `02-lossless/lossless1-codes.html` | `:301` |
| Huffman optimality | `02-lossless/lossless1-codes.html` | `:493` |
| AEP | `02-lossless/lossless2-aep-arithmetic.html` | `:98` |
| Source coding theorem | `02-lossless/lossless2-aep-arithmetic.html` | `:205` |
| Arithmetic coding bound | `02-lossless/lossless2-aep-arithmetic.html` | `:413` |
| Markov entropy rate | `02-lossless/lossless3-markov-universal.html` | `:186` |
| LZ78 optimality | `02-lossless/lossless3-markov-universal.html` | `:316` |
| Differential entropy definition | `03-diffentropy/diffentropy1-foundations.html` | `:106` |
| Bin discretization bridge | `03-diffentropy/diffentropy1-foundations.html` | `:117` |
| MI invariance under scaling | `03-diffentropy/diffentropy1-foundations.html` | `:411` |
| Gaussian MaxEnt | `03-diffentropy/diffentropy2-maxent-gaussian.html` | `:143` |
| Hadamard's inequality | `03-diffentropy/diffentropy2-maxent-gaussian.html` | `:221` |
| EPI | `03-diffentropy/diffentropy2-maxent-gaussian.html` | `:332` |
| Shannon–Hartley | `03-diffentropy/diffentropy3-mi-awgn.html` | `:161` |
| Water-filling | `03-diffentropy/diffentropy3-mi-awgn.html` | `:291` |
| I-MMSE | `03-diffentropy/diffentropy3-mi-awgn.html` | `:389` |
| ELBO definition | `07-diffusion/diff1-vae-elbo.html` | `:101` |
| Reparameterization trick (lemma) | `07-diffusion/diff1-vae-elbo.html` | `:267` |
| q(x_t\|x_0) closed form | `07-diffusion/diff2-diffusion.html` | `:74` |
| Complete-the-square reverse posterior | `07-diffusion/diff2-diffusion.html` | `:220` (lemma `:222`) |
| Tweedie's formula (theorem + proof) | `07-diffusion/diff3-parameterizations.html` | `:158` (statement), `:165` (proof) |
| Shannon's R(D) theorem | `04-lossy/lossy1-foundations.html` | `:810` |
| Gaussian R(D) achievability + converse | `04-lossy/lossy2-gaussian-laplacian.html` | `:145-303` |
| Layer-wise telescoping (pruning) | `04-lossy/lossy2-gaussian-laplacian.html` | `:509` |
| Lattice packing gain | `04-lossy/lossy3-lattice-quip.html` | `:305` |
| QUIP# Hadamard step | `04-lossy/lossy3-lattice-quip.html` | `:817` |
| TURBOQUANT_mse theorem | `04-lossy/lossy4-turboquant.html` | `:605` |
| QJL lemma | `04-lossy/lossy4-turboquant.html` | `:741` |
| Barber–Agakov bound | `05-mi/mi1-bounds.html` | `:167` (proof `:176`) |
| Donsker–Varadhan representation | `05-mi/mi1-bounds.html` | `:220` (proof `:256`) |
| McAllester–Stratos high-MI barrier | `05-mi/mi1-bounds.html` | `:358` |
| $f$-divergence variational view (DV, NWJ unification) | `05-mi/mi1-bounds.html` | `:411, :421` |
| InfoNCE bound | `05-mi/mi2-infonce-clip.html` | `:155` (proof `:165`) |
| $f$-divergence definition | `06-divergence/div1-fdivergence-gan.html` | `:121` |
| $f$-divergence properties theorem (DPI, info inequality) | `06-divergence/div1-fdivergence-gan.html` | `:255` (DPI proof `:295`, info-inequality proof `:307`) |
| GAN $\equiv$ Jensen–Shannon theorem | `06-divergence/div1-fdivergence-gan.html` | `:411` |
| Energy-based pdf + score function | `06-divergence/div2-fisher-score.html` | `:77, :88` |
| Fisher divergence definition (Hyvärinen) | `06-divergence/div2-fisher-score.html` | `:177` |
| Denoising score matching theorem (Vincent) | `06-divergence/div2-fisher-score.html` | `:285` |
| Diffusion ELBO $\equiv$ DSM theorem | `07-diffusion/diff3-parameterizations.html` | `:266` |
| IB Lagrangian (definition) | `08-ib/ib1-foundations.html` | `:132` |
| IB optimal encoder (Gibbs form) | `08-ib/ib1-foundations.html` | `:210` |
| Relevance decomposition lemma | `08-ib/ib1-foundations.html` | `:317` |
| IB $\equiv$ R(D) with log-loss | `08-ib/ib1-foundations.html` | `:344` |
| Information plane definition | `08-ib/ib1-foundations.html` | `:371` |
| MI Generalization Bound (Xu–Raginsky) | `08-ib/ib2-deep-learning.html` | `:224` |
| VIB definition | `08-ib/ib2-deep-learning.html` | `:321` |
| Rate upper bound (variational) | `08-ib/ib2-deep-learning.html` | `:291` (proof `:300-302`) |

## Pairing convention

Every deck has a `-note.html` companion. The note generally contains:
- Full derivations of theorems stated in the deck.
- Pitfalls, edge cases, comparison tables.
- Forward/backward references to other lectures in the series.
- Connection to the *next* lecture (often at the bottom of the note).

When in doubt: deck = "what is true"; note = "why and how to apply".
