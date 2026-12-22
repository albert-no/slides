# Evidence — W1–W3 clarity follow-up

## E01 — Frozen source and author anchors
- Baseline `ff3811240862e7e55bfc891e2c5e21ab26ddf673`, current PR86 head independently verified through GitHub REST on Dec23. Six existing decks:39/42/39 lecture pages,14/14/14 problem pages; paired notes and source provenance already reviewed. Lecture01 page24 is **S24, Prediction Metrics**, not S25. Its slide div starts at line710.
- C24–C26 are verbatim in requests.md. Existing scope and timing are preserved. Label: author instruction / artifact verification.

## E02 — Existing entropy, coding and arithmetic arguments
- Source: exact baseline main/note pairs and leaf OUTLINE under `courses/infotheory/lectures/01-entropy-lossless/`; original child `log/2026-12-22-infotheory-w01-w03/evidence.md` E02/E03/E29–E34 and final review-r3. These are existing checked arguments, not the new plan as evidence.
- Retain support/finite-alphabet conditions, Gibbs equality, source-coding strict-rate cases and integer indexing, dyadic-cell framing/precision assumptions, block-law normalization, historical answers and stopped-string entropy distinction. No new theorem or asymptotic claim is authorized. Label: previously verified source reuse.

## E03 — Basic language-model context
- Existing source rechecked: Delétang et al., ICLR2024 proceedings, §1 pp1–2, §2 pp3–4 (coding distributions, cross-entropy Eq.2), §3.3 pp6–7 (tokenization): https://proceedings.iclr.cc/paper_files/paper/2024/file/3cbf627fa24fb6cb576e04e689b9428b-Paper-Conference.pdf . This is verification of an already-used paper, not a new literature survey.
- Autoregressive neural language models supply conditional next-symbol distributions; tokenization chooses symbols; log-loss is the training objective described here. Explain only these prerequisites, not transformer internals or modern post-training. Fixed-model evaluation differs from parameter fitting and from sampling a continuation.
- Does not establish a universal token length, reversible preprocessing for every tokenizer, model calibration, or measured probabilities for our toy. Label: published background.

## E04 — Existing illustrative examples
- Exact baseline L01 S03/S06/S17/S25/S26/S27, L03 S11–S25 and local numerical checks supply all numbers. Tokenization/prefix-target strips are explicitly classroom diagrams, not an actual vendor tokenizer or model output. Keep the original toy probabilities, units and results; do not invent benchmarks.
- New LLM bridge reuses these objects instead of requiring another numerical example. Label: illustrative example / previously verified calculations.

## E05 — Existing empirical figures and caveats
- Exact baseline figure provenance plus original child E32/E33: OpenAI plot data/labels, unspecified log base/tokenizer, fixed internal code snapshot and no direct intelligence/bit-savings inference remain. Delétang Fig.1 crops and original-versus-course termination conventions remain distinct.
- No new chart capture, updated benchmark, accuracy claim or empirical comparison is requested. Label: previously verified published sources.

## E06 — Historical problem sources
- Exact baseline `courses/infotheory/overleaf/hwexam/midterm24.tex` P1(2)(a), `midterm25.tex` P1(a–f), `midterm26.tex` P1(4); original child E29 and paired-note source locators.
- Splitting a verbatim stem preserves exact words/order and labels continuation; paraphrase must be labelled adaptation. Preserve solutions31/16,2,93/16,21 code bits versus20 expected symbols, and student-work pauses. Label: historical provenance / verified calculations.

## E07 — Exposition/readability acceptance
- DESIGN_SYSTEM.md §1 (type, density, semantic emphasis), §5 (rigorous stepwise proofs), §9 (paired notes) and §10 (IDs/counts/pointers); Albert C24–C26. Graduate proof rhythm reference: `courses/privacy/lectures/02-generative/diffusion2-ddpm.html` at baseline, setup→individual steps→recap.
- Four or more visually undifferentiated black prose lines are a review trigger, not a new arbitrary word-count theorem. Split logical steps or introduce meaningful structure/emphasis; do not reduce type, discard qualifiers or color everything. Label: design/author requirement.
