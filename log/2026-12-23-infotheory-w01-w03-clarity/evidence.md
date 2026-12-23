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

## E08 — Exact first clarity handoff and independent review
- Source: exact `b3309d0b021ab506ca04019064e7428cc3ffb5eb`, diff from ff38112 and archived snapshot. Child local/origin/GitHub REST agree; parent PR head remains ff38112. Authorized files only; later teaching, shared reference/scripts, archive and canonical sources preserved.
- Main/note IDs:63/60/61 lecture,20/24/23 problem =251 ordered unique pairs. Independent group comparison covers all162 baseline groups: original durations preserved except the five authorized one-minute application reductions funding the1.5/1.5/2-minute bridge. All90/40 totals and student-work pauses match.
- Independently ran four numerical suites,12HTML lints and52 leaf boundary-pointer checks: pass. Global outline-lint retains the one unrelated pre-existing trustworthy-ai absolute-path error and seven warnings. Course inventory940=635lecture+305problem.
- Read all251 live main pages after animation, matched captured/source IDs, checked source/proof/application/problem explanations and historical sources. All six PDFs render at the correct counts;56 print pages spot-read (locations in review-r1), not an independent full print reread. No clipping/footer collision or KaTeX error. Six notes at415px content width: no overflowing math or page; an unchanged figure's2px border-only paragraph width excess is harmless.
- Review-r1 requests seven bounded corrections: a price-label minus sign, residual capacity/step separation, the first-use LLM expansion, and redundant table narration. Main arguments, numerical answers and source caveats otherwise preserved. Label: artifact verification; author-facing readability judgment is explicitly marked in the review.

## E09 — Clarified price and LLM terminology
- Price is defined on L01 S05/S13a and in Delétang et al., ICLR2024 §2 as negative log probability. The current underbrace covers log q without its minus sign while calling it the price; use Σp[−logq] so the brace labels the actual cost. No change to the mathematical CE identity.
- Existing primary PDF re-opened during this review: https://proceedings.iclr.cc/paper_files/paper/2024/file/3cbf627fa24fb6cb576e04e689b9428b-Paper-Conference.pdf . §1 pp1–2 names large language models and the offline fixed-parameter setting; §2 pp3–4 supplies conditional coding distributions and log-loss; Fig.1 p2 matches the retained cropped example. Expanding LLM adds terminology, not an architecture claim or a new literature unit.
- Plan-v2 splits only expository groups, with unchanged sums1.5/1.5/2min for S13b/S16b/S40. Normal type/spacing and no proof/qualifier loss remain mandatory. Label: source-grounded annotation/terminology correction and teaching-specification decision.

## E10 — Second clarity handoff, retained blockers and review-cap escalation
- Exact97e211d2eaa65a17981d98f2d6338969e58c9b88 verified pushed via local/origin/GitHub REST; includes25a28d2 record andcaf70f9 revision. ParentPR86 remains open/unmerged atff38112.
- Independent changed-source/live/print review covers32pages listed in review-r2. No visible clipping or KaTeX errors; four changed notes fit415px content width, with only the unchanged harmless2px L03 source-image border excess. All254 ordered main/note IDs, page headings, elapsed times, r1-group budgets and90/40totals match. Four numerical suites/12lints/scoped outline-lint pass;52leaf boundaries correct. Course943=638lecture+305problem pages.
- Five findings closed. PersistentF02: L01S13b1 four rows+two prose elements=6; persistentF05: S40a five rows+two prose elements=7; DS§1 maximum5. Proposed removals are redundant narration already present in notes, with no time/ID/proof change. NewF08: S02/S36/S37 note locators retain pre-split pages; exact replacements in review-r2. These are artifact consistency checks, not new research claims.
- Medium round2of2 exhausted: child escalated pending Albert. Record-only child-log commit allowed; teaching/parent/later folders held. This is not an agent usage limit; no five-hour recovery timer. Label: artifact verification / explicit workflow gate.

## E11 — Albert authorizes continued rounds and sequential progression
- Direct source: C27, Albert in claw-slides-review, 2026-12-23 07:50 Asia/Seoul: “do more rounds as much as you need” / “and move on to other folders”. This supersedes the cap-only hold recorded in E10/review-r2; it does not accept F02/F05/F08 or waive review quality.
- Decision: resume this child on existing branch4084fab with plan-v3, next handoffwork-r3. Retain the two completed rounds; further correction/review rounds as needed. Complete each clarity folder, verify its closeout/integration, then release the next complete plan without a new routine approval request. Parentplan-v7 records the course-wide authorization.
- The proposed removals retain table labels/values and their full note explanations; note-reference corrections use the verified97e211d map. No source/content/depth/time expansion. No actual usage limit or five-hour timer; no merge order. Label: direct author authorization / bounded completion specification.

## E12 — Exact third-round approval and preservation audit
- Exact1efcff79c60ffd3e040e2fe41976a3599173d83e verified pushed local/origin/GitHub REST, with revision275780f. Non-record diff is only L01 main/note and leaf/root outlines. Nine reviewer record copies matched. Source figures, scripts, other teaching and protected sources unchanged.
- F02/F05 independently count4/5body elements after removing only redundant narration; table values/cites and note explanations remain. F08's three note locations now match the66-page map. AllF01–F08 closed; review-r3 approved under C27.
- Six changed/neighbour pages (L01pp18–20,40–42) independently read live/print; no visible clipping/KaTeX/footer defect.66-pagePDF. L01notes415pxcontentwidth fit with no horizontal overflow. Four numerical suites,12lints,3scopedoutline lints and52leafboundaries pass; root269/679/831 correct. All254orderedIDs/headings/times preserved,90/90/90/40/40/40; course943pages. Unchanged content inherits the earlier full review, not a new full-rerender claim.
- Next gate: child-log-only approved closeout, verification, separate exact parent integration order, then W4plan. No actual usage limit or merge authorization. Label: artifact verification / exact-commit approval.
