# Review r1 — W9–W10 clarity

- Reviewed commit: **437d9b8ef1953b4506762570d3ecf760e5575527**, pushed child head; content **d7d1f93525a3fb8122aad2398bbc2db8ae45bf4f**.
- Baseline: **15358ea127eab33187975fc9f0b47d0cfd628313**.
- Verdict: **revise**. First full review complete; rounds as needed under C27.
- Next order: **plan-v2.md**. Five blocking corrections (F01–F04,F06), two optional preferences (F05,F07). No folder rebuild requested.

## What matters
1. **Keep the expansion and application context.** The 123→205 pages now distinguish paired observations, predictors, critics, image/text features, candidate matching and prompt inference before using their formulas. BA, DV and InfoNCE proofs remain on the main slides; historical questions and all teaching/work-pause budgets survive.
2. **Repair two qualification errors and two damaged note formulas.** Sharing candidates does not force dependence in every case; duplicate candidates do not force their common value to agree with the anchor. The L09 notes also contain a newline/tab where literal TeX commands were intended.
3. **Two hard readability repairs remain:** the DV recap has four aligned rows, contrary to the explicit three-row ceiling, and one P09 note equation has a visible horizontal scrollbar. The long P09 main equation is a separate optional improvement: it extends into its panel's padding, but remains visible inside the slide.

## Request coverage
“Preserved” means unchanged by this bounded folder-4 diff, not a fresh review of other folders.

| Comment IDs | Result |
|---|---|
| C01,C02 | Preserved: W9–W10 remain two weeks of the 14-week series, with lecture/problem companions. |
| C03 | Main concepts, examples and proofs retained; F01–F04 repair precision or proof presentation. |
| C04,C15 | Done: cumulative practice on Final2024 P2(a–c) and Midterm2024 P1(1),P1(3), with original questions and uninterrupted work before solutions. |
| C05,C06 | Done: source set, selected theory and original depth retained; no new theorem/literature unit. |
| C07,C10,C11 | Done in scope: conditional prediction, critics, paired representation learning and zero-shot scoring repeatedly connect theory to applications; not a generative-model block. |
| C08,C09 | Preserved: backup and six-folder course structure untouched. |
| C12,C13,C14 | Other-folder subjects untouched; no new review claim for those pages. |
| C16–C18 | Done for this handoff: four main/note pairs in the specified topic folder. |
| C19 | Done: all123 baseline group budgets, section totals and90/90/40/40 minutes preserved; P09 work4+4+5 and P10 work5+5 unchanged. |
| C20,C21 | In progress: pushed child commits and full first review complete; correction/approval precedes integration or the next folder. |
| C22 | Not triggered: no actual usage-limit event encountered or reported. |
| C23 | Handoff and included commit SHAs reported to Albert; continue exact per-commit/limit reporting. |
| C24 | Substantially done: coherent205-page expansion. F02,F06 still block full readability acceptance; F05 is optional. |
| C25 | Done: fuller background precedes prediction/critic/CLIP/prompt mechanics; no added architecture or empirical claims. |
| C26 | Substantially done: semantic hierarchy replaces plain-text walls; F02,F06 remain. |
| C27 | Applied: bounded correction round, then verified sequential progression; no escalation needed. |

## Findings — self-contained change requests
All paths are repo-relative; all lines/pages refer to **437d9b8**. [judgment] marks wording/design choices for slides to handle with context. Mathematical meaning and stated blocking acceptance are not optional.

### F01 — Restore literal TeX commands in two L09 note passages
- **File / locations:** `courses/infotheory/lectures/04-variational-contrastive/lecture09-variational-mi-note.html`, S06b,p9,L125–126; S13c,p21,L240.
- **Type:** fact. **Blocking:** yes.
- **Current → new:** S06b's source paragraph contains `i` followed by an actual newline and `e j` → literal TeX `i\ne j`. S13c contains `3` followed by an actual tab and `imes4` → literal TeX `3\times4`.
- **Reason:** KaTeX accepts these as unintended symbols, so a zero-error count does not establish correct mathematics. The first loses the distinct-index condition; the second loses the dimension product. Main slides are correct and should stay.
- **Acceptance:** rendered note shows the not-equal sign and multiplication sign; scan the edited target notes for equivalent escaped-string damage without rewriting unaffected content. E05,E03,E24; DS§9.

### F02 — Put normalization before the three-row DV recap chain
- **Files / location:** `courses/infotheory/lectures/04-variational-contrastive/lecture09-variational-mi.html`, S25c,p46,L910–921; paired `lecture09-variational-mi-note.html`, S25c.
- **Type:** design rule. **Blocking:** yes. **[judgment]**
- **Current:** four aligned rows: normalize, expand, rearrange, attain.
- **Fix:** move the normalized-pmf fact `G_T=Qe^T/Z_T` to a short recall before the chain. Keep the definition of `J(T)` and the three labelled algebraic rows: `D(P||G_T)=D(P||Q)−J(T)`, `J(T)≤D(P||Q)`, and attainment at `ln(P/Q)+c`. Retain the shift-versus-rescaling distinction. The four logical moves must remain visible, but not as a four-row aligned block. Synchronize the explanatory note if its presentation changes.
- **Reason:** DS§1 explicitly limits an aligned block to three rows. Plan-v1's four-step recap intention does not override that rule; this amendment preserves the proof without adding time. E04,E23.
- **Acceptance:** at most three aligned rows, no type/rhythm reduction, native-size clean render; S25c remains1minute unless a reported split redistributes that same minute.

### F03 — Shared candidates do not force statistical dependence
- **Files / locations:** `courses/infotheory/lectures/04-variational-contrastive/lecture10-infonce-clip.html`, S27b,p50,L986; paired `lecture10-infonce-clip-note.html`, S27b,p50,L636–637 and S29b2,p56,L709.
- **Type:** fact. **Blocking:** yes. **[judgment]**
- **Current → new:** “All rows use the same N texts, so the row losses are dependent” → **“Rows share the N text candidates; their losses need not be independent.”** Apply the same qualification to both S27b note layers and the S29b2 explanation. Preserve the correct point that averaging and linearity of expectation require no independence between rows.
- **Reason:** shared inputs permit dependence but do not imply it in every case. Constant fixed feature maps give constant row losses ln N, a counterexample even within the finite-positive feature setting. No new theorem or example slide is needed. E10,E16,E17,E24.
- **Acceptance:** no unconditional “are dependent” claim remains in these passages; corollary, iid-pair assumptions and finite-feature scope stay unchanged.

### F04 — Match the duplicate-candidate note to the main slide's qualifier
- **File / location:** `courses/infotheory/lectures/04-variational-contrastive/lecture10-infonce-clip-note.html`, S11a,p18,L250.
- **Type:** fact. **Blocking:** yes.
- **Current → new:** message says equal candidate values give posterior1/2 “even though p(y1|x)=3/4” → **“even when p(y1|x)=3/4.”** Alternatively explicitly restrict that illustrative clause to the shared value agreeing with x. Keep the main slide's already-correct “even when” and the explanation's “whatever the conditional probability” wording.
- **Reason:** equal candidates can both disagree with x, in which case the conditional probability is1/4. The index posterior is1/2 in either case. E09,E24; DS§9 cross-layer consistency.

### F05 — Prefer a separate line for the interior Gaussian regime
- **File / location:** `courses/infotheory/lectures/04-variational-contrastive/problems09-distortion-transforms.html`, S19b,p30,L444.
- **Type:** preference. **Blocking:** no. **[judgment]**
- **Suggestion:** put `0<δ<σ² ⇔ 3<D<3+5σ²` on its own line before the two equivalent interior-rate expressions; keep the zero-rate regime as the third line or a separate short statement. Preserve the constant-reproduction and threshold checks.
- **Reason:** the current first row combines the regime conversion and both substitutions in one long line. Its display scrollWidth1093 exceeds clientWidth1080 at1280×720, using part of the panel padding. Inspection shows the expression remains visible inside the slide, so this is not classified as clipping or a blocking overflow. A semantic line break would better match C24.
- **Acceptance if taken:** no lost regime/term, at most three aligned rows, unchanged0.75minute and type size. E12,E15.

### F06 — Remove the visible narrow-note equation scroller
- **File / location:** `courses/infotheory/lectures/04-variational-contrastive/problems09-distortion-transforms-note.html`, S03b,p4,L88.
- **Type:** design rule. **Blocking:** yes. **[judgment]**
- **Current:** RD infimum and `inf ∅=+∞` share one display. At430px viewport, actual root width415, the visible equation has clientWidth367/scrollWidth372 and a horizontal scrollbar.
- **Fix:** present the RD infimum and empty-set convention separately, with an explanatory sentence or two short displays. Keep the channel constraint and every mathematical convention; do not shrink type or hide/clip overflow. Main S03b is correct and unchanged.
- **Reason:** DS§9 requires horizontally legible narrow notes; the root width alone misses this inner scroller. Work-r1's zero-scroller claim is not reproduced.
- **Acceptance:** no visible horizontal math scroller at the actual scrollbar-adjusted narrow width, and no KaTeX errors. Recheck all four notes, excluding hidden accessibility MathML spans from the overflow count.

### F07 — Say which logits repeat, rather than “cyclic shifts”
- **Files / location:** `courses/infotheory/lectures/04-variational-contrastive/lecture10-infonce-clip.html`, S30b,p58,L1124; paired `lecture10-infonce-clip-note.html`, S30b,L732–733.
- **Type:** preference. **Blocking:** no. **[judgment]**
- **Suggestion:** “Rows 2 and 3 and all columns: cyclic shifts with2 on the diagonal” → **“Every row and column: positive logit2, alternative logits1 and0.”** Mirror in the note if taken.
- **Reason:** rows cycle(2,1,0), whereas columns cycle(2,0,1). The intended common denominator is simply the same three logits, not one cyclic orbit shared by rows and columns. Probabilities and losses are already correct. E09.

## Work-r1 decisions
- Accept the title adjustments, including L09S06b's qualified “Need Not” title, L10S15b's explicit Q0 and P09S18b's explicit δ. Structural closer punctuation and P10's two-section/no-Contents structure are acceptable.
- Accept Poole's verified BA/DV attribution as recorded in E17, with explicit disclosure that the original2003/1983 papers were not directly inspected. No invented direct-source verification.
- Accept P10's added current L04S24a–S24b,pp41–42 conditional-MI locator; inspected against the unchanged prerequisite deck. E20's WLLN/AEP/RD/Gaussian/CE/DPI navigation repairs are present.
- No argument, source-set, scope or timing expansion is needed. F02 amends the plan's recap presentation; other corrections preserve the intended claims. Stale script docstring slide names are non-teaching comments, not blockers.

## Independent verification
- Exact child local/origin/GitHub REST head437d9b8 verified; all eight supplied reviewer copies matched before living-header changes. Parent remains15358ea, no integration or merge authorization.
- Read all205 main pages and all paired note articles, plus note headers, source/prerequisite passages, original exam question text, exact diff and local-check changes. All205 main pages visually inspected from Chromium print output, rasterized at60dpi; targeted individual/main and narrow-note inspection supplemented the full pass. Actual main KaTeX error count0. Lint is not the visual verdict.
- IDs exactly match plan's65/74/34/32 map and all paired articles. Independently checked all123 baseline group sums and every planned per-slide time; section totals90/90/40/40 and5 work pauses unchanged. Child course inventory28pairs,1234=851lecture+383problem. Parent integrated inventory remains1152 until later approval/integration.
- All four local numerical suites pass. P09's three SVG regenerations were intercepted in memory and are byte-identical to the extracted committed assets. Mathematical assertions were not weakened by the check-script diff; changes concern split IDs, figure locators and added structure/timing checks.
- All8HTML lints pass. Scoped leaf/series/root outline-lint:0stale,0warnings. All19 section ranges start at opening slide divs and end at closing slide divs; named proof/navigation targets checked against actual content. Main/note/outline counts agree.
- At430px viewport with actual415px root content width, all four notes have root scrollWidth415 and no KaTeX errors; excluding hidden MathML spans, F06 is the sole visible inner horizontal scroller found.
- Original Final2024 P2 and Midterm2024 P1(1),P1(3) question wording retained across splits, with added working scopes/instructor gloss distinguished. Proofs, source figures and generated values remain; no new benchmark claims.
- Diff is confined to the four target pairs, local checks/provenance, authorized outlines/status-only W5leaf refresh and authorized records. Other teaching, exams/overleaf, backup, figure asset bytes, reference and shared scripts are unchanged.

## Next gate
Apply plan-v2 on the existing child branch; report dispositions for F01–F07 and exact pushed work-r2. Recheck changed slides/notes and neighbours, not a new full-folder rewrite. Copy this frozen review and plan-v2 plus living records as specified there. Parent/PR86 stays15358ea; W11–W14 clarity held until this folder's approval, verified child-log-only closeout and separate verified integration. No actual quota event or merge order.
