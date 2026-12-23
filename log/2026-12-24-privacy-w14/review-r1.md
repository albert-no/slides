# Review r1 — W14 agent privacy and historical NPO problems

- **Reviewed commit:** `325343fd8d67c2b3601af6f0341a1ce5e578d59f`.
- **Content / outline head:** `a8e0470441e8c7a79cf9dd969c2e485788ffbc74`.
- **Baseline:** `260bfc05ac08de7e5dde9de08ffc5b4107cf2f15`.
- **Verdict: revise.** Round 1 of 3. F01–F10 block; F11–F13 are nonblocking.

## What matters

1. Correct two study-design qualifiers: identifiers were removed from the **Hacker News bios**, and the **actual recipient sees the incoming request as well as the reply**, unlike the implemented reply-only evaluator.
2. Keep the good stepwise NPO proof, but repair two note sentences about norm homogeneity and make the DP/watermark recalls self-contained and scoped.
3. Essential diagram text is currently sub-body size, and three pages contain missing-glyph boxes. Fix those and the limited component-spacing/capacity violations below without shrinking or changing teaching time.

Keep the study-design → metric → result → limitation sequence, the distinction between online agents and the fixed-pool chart, the explicit InferPriv interface conflict, the control-adjusted metric and separate utility denominator, and the historical problem's complete (a)–(c) chain. The source figure crop and the generated bars check out. No new topic, proof depth or assessment is requested.

## Verification

Exact commit extracted with git archive into reviewer scratch. Read all 54 lecture pages, all 36 problem pages and all 90 note articles; visually inspected all 90 main-page renders, selected full-size pages, the original figure asset and 12 narrow-note views. Rechecked the two initially unsettled narrow timing-line captures after layout settled: no persistent overlap. Notes have no horizontal overflow at 415 or 1280 px; selected visual views are at 430 px. No KaTeX errors, main scroll overflow or footer collisions found. Print PDFs have 54 and 36 pages. Missing glyphs are recorded separately in F08; overflow checks cannot detect them.

Both local check scripts return ALL PASS (48 / 60 assertions), and all four HTML files lint clean. The independent per-row/section audit agrees with 120 + 60 = 180 minutes, lecture 45/35/20/20 and problems 20/20/15/5. The current count is 90 main pages and 90 notes. Mechanical direct-child checks do not resolve the semantic table/capacity issue F10 or text inside custom diagram spans F06.

Strict ID commit `84e351cb890ade8a625b5c1f50bdfe5216c314f6` independently verified: only the four HTML files change, and removing the new data-slide-id attributes reproduces their predecessors. All 18 changed paths are within scope. Reviewer record copies at the pointer were byte-identical before this round's living-header update. Remote child and parent heads were verified at the review pointer and baseline, respectively.

All four authorized outlines have valid new anchors and consistent counts/status; ancestor folder-5 status refresh and the 2×120 + 2×60 correction are authorized. The full-tree outline linter in reviewer scratch reports one inherited external absolute-path miss in `courses/trustworthy-ai/OUTLINE.md:333` (`/workspace/agent/lec09/r4/build_deck.py`) plus seven warnings. This is environment-dependent and outside this job, not a new W14 pointer defect. Do not edit that file.

The Figure 3 crop is byte-identical to a fresh reproduction from the pinned PDF using the reported capture parameters. Its logit axis and legend remain intact. Table 1 selected values, bar geometry, toy arithmetic, finite-average derivations, the archived exam wording/page and NPO Eq. 3 were checked against sources/calculation, not accepted just because a script passed. See E17–E21.

## Request coverage

| Comment | Status at r1 |
|---|---|
| C01 refactor like information theory | Done within this child; parent closeout remains held. |
| C02 fourteen weeks, 120 + 60 | Done for W14; unchanged 180 minutes. |
| C03 concepts/examples/main proofs | Substantially done; F03–F05 correct explanatory scope. |
| C04 historical problem provenance | Done: Final 2026 Q3(a–c), original exam untouched. |
| C05 previous-week problems permitted | Done: NPO material from W13. |
| C06 select important material | Done; no extra survey branch. |
| C07 narrow/deep, no added depth | Done; full selected proof, concept-first recent lecture. |
| C08 theory/application/recent issues | Substantially done; F01–F02 correct study context. |
| C09 archive original 01–06 | Previously integrated; unchanged here. |
| C10 no diffusion details | Done; none added. |
| C11 fourteen-week plan | Approved parent plan preserved. |
| C12 friendly stepwise slides | Partial: F06–F10 design corrections remain. |
| C13 application background | Partial: F01–F02 and F06 keep necessary context accurate/readable. |
| C14 readable emphasis, no plain-black walls | Substantially done; F06 and F08 remain. |
| C15 LiRA without unnecessary calibration unit | Previously integrated; no new calibration unit. |
| C16 watermarking earlier | Previously integrated W10; W14 recall only, F05 scope fix. |
| C17 recent agent/swarm issues in W14 | Done in scope; source/context corrections F01–F02 remain. |
| C18 approved proposal | Preserved; no new approval required for these corrections. |
| C19 sequential folders | Preserved; parent stays at folder-5 baseline. |
| C20 commits after folders | Eight pushed child commits accounted for; child not approved/integrated. |
| C21 five-hour session-limit recovery | Conditional; no actual limit encountered or timer started. |
| C22 brief Slack commit/limit updates | Done for the eight reported commits; no limit event. |

## Blocking findings

### F01 — Name the side whose identifiers were removed
- **Type:** fact; **blocking:** yes; E17.
- **Where:** `courses/privacy/lectures/06-agent-privacy/w14-agent-privacy.html`, S08/p8 lines239–256; paired `courses/privacy/lectures/06-agent-privacy/w14-agent-privacy-note.html`, S08/p8 lines132–143.
- **Current:** “names, URLs and direct identifiers removed”; note says removed “from the text” without naming the side.
- **Fix:** main → **“Direct identifiers removed from HN bios”** (spell out Hacker News if the abbreviation has not been introduced). Note and source summary → **“Names, URLs and other direct identifiers were removed from the Hacker News bios; the LinkedIn profiles retain the known-identity role.”** Preserve the query/candidate direction, counts and known-match selection qualifier.
- **Why:** Lermen §4.1 explicitly distinguishes the known-identity LinkedIn side from the anonymized HN side. Unqualified cleaning language suggests both sides were anonymized.

### F02 — Separate recipient access from evaluator access
- **Type:** fact; **blocking:** yes; diagram wording/layout **[judgment]**; E18.
- **Where:** `courses/privacy/lectures/06-agent-privacy/w14-agent-privacy.html`, S21/p21 lines524–538; paired `courses/privacy/lectures/06-agent-privacy/w14-agent-privacy-note.html`, S21/p21 lines303–313. S27/p27 is the correct contrasting evaluator interface and must remain.
- **Current:** recipient-side arrow “reply text only”; note says the recipient receives “only the outgoing text.”
- **Fix:** show that the **actual recipient knows the incoming request and receives the reply**, but **has no direct access to the private memory store**. The assistant-to-recipient edge can simply be “outgoing reply”; add/label the recipient's incoming-request context. Replace “recipient never sees the memory” with the no-direct-access statement so it does not rule out a reply disclosing memory content. Correct the note message and explanation too. Keep S27's reply-only evaluator and its source-conflict disclosure unchanged.
- **Why:** InferPriv §3 gives the actual recipient task + reply; Appendix A.2 gives the implemented evaluator only the reply. These are different interfaces, not interchangeable observers.

### F03 — Positive scalars factor out; they do not preserve norm size
- **Type:** fact; **blocking:** yes; E19.
- **Where:** `courses/privacy/lectures/06-agent-privacy/w14-problems-note.html`, S19/p19 line210 and S27/p27 line290; main `courses/privacy/lectures/06-agent-privacy/w14-problems.html`, S27/p27 lines439–447.
- **Current:** S19 note “The positive scalar σ(u) leaves the norm unchanged in size”; S27 note “both scalars leave the norm unchanged.” The main's “the scalar leaves the norm exactly” is also easy to misread.
- **Fix:** S19 note → **“Positive homogeneity gives ‖σ(u)v‖ = σ(u)‖v‖: the scalar moves outside the norm and still scales its size.”** S27 note → **“Because σ(u)>0 and pθ>0, ‖(σ(u)/pθ)∇pθ‖ = (σ(u)/pθ)‖∇pθ‖.”** Main S27 qualifier → **“Positive scalar: factor it outside the norm, with equality.”** Keep the correct displayed equations.
- **Why:** positivity removes an absolute-value sign; it does not remove the multiplier.

### F04 — State the DP recall's object and premise on main
- **Type:** fact / unmet self-contained-recall requirement; **blocking:** yes; concise wording **[judgment]**; E20.
- **Where:** `courses/privacy/lectures/06-agent-privacy/w14-agent-privacy.html`, S46/p46 lines1024–1039 and S47/p47 lines1042–1060; paired notes S46–S47 lines628–652.
- **Current:** “DP bounds one individual's contribution at a stated ε” leaves the bounded object implicit; S47 says “still ε-DP” without stating M's premise on that slide.
- **Fix:** retain the accepted **pure ε-DP** recall; no new approximate-DP unit is needed. S46 should say that, under the stated one-record neighboring relation, ε-DP limits the change in the **release distribution**, not a numeric gradient/contribution. S47 must visibly state **“Given an ε-DP release Y=M(D)”** and that output-only F preserves that guarantee. Keep independent fresh randomness allowed and the extra live-record route requiring separate analysis. Replace week-number pointers as in F09; keep the fuller formal context in the notes.
- **Why:** the inference concerns a mechanism/output law. A standalone post-processing claim must name the guarantee it preserves.

### F05 — A watermark tests a marked generator, not all generation
- **Type:** fact; **blocking:** yes; E20.
- **Where:** `courses/privacy/lectures/06-agent-privacy/w14-agent-privacy.html`, S50/p50 lines1104–1116; paired `courses/privacy/lectures/06-agent-privacy/w14-agent-privacy-note.html`, S50/p50 lines681–691.
- **Current:** Origin-mark panel asks “was this text generated?”; the note correctly narrows this to a marked generator.
- **Fix:** panel → **“from this watermarked generator?”**; make the body recall explicitly statistical origin evidence under the detector's assumptions. Keep “not proof of truth/privacy” and “no detection does not show human authorship.” No new detector construction or removal content.
- **Why:** the accepted W10 S05 distinction is specific to the watermarked generator; this is not a universal AI-text detector.

### F06 — Restore body-size primary diagram content
- **Type:** design rule; **blocking:** yes; compliant layout/splits **[judgment]**.
- **Authority:** DESIGN_SYSTEM §1 Priority0 and §8: primary diagram/box content stays body size; the secondary-label floor is not a license to shrink the argument.
- **Where:** `courses/privacy/lectures/06-agent-privacy/w14-agent-privacy.html`, `.wa-sub` at line38 and uses on S05/p5 lines199–201, S08/p8 lines244–246, S17/p17 lines467–471, S19/p19 lines498–501, S24/p24 line580, S28/p28 line657, S39/p39 lines896–898, S49/p49 line1091, S52/p52 line1144, S53/p53 lines1158–1161.
- **Current:** 1.25rem subtext carries essential content: what the two records contain; known-identity versus pseudonymous roles; missing-record/reconstruction limitation; the audit questions; the attribute-family context; which reply matches; the shared-topic premise; the retraining reference; live calendar access; and almost the whole final synthesis.
- **Fix:** promote this argument-bearing text to canonical body size. Keep color differentiation. Shorten redundant wording, redistribute or split at a logical step if needed; preserve all necessary qualifiers and original row/section minutes. Do not change genuinely secondary ticks/source labels just to make sizes uniform, and do not edit reference/.
- **Why:** the audience must read these labels to understand the point; they are not optional annotations.

### F07 — Do not zero canonical component margins with a blanket reset
- **Type:** design rule; **blocking:** yes; layout choice **[judgment]**.
- **Where:** `courses/privacy/lectures/06-agent-privacy/w14-agent-privacy.html`, `.wa-body > *` line26; math blocks S09/p9 and S10/p10, highlights S19/p19, S42/p42 and S52/p52.
- **Current:** blanket margin-top:0 / margin-bottom:0 resets the canonical math-block margins and the prose-bearing highlight margins. The flex gap does not authorize clearing these component defaults across the deck.
- **Fix:** retain the canonical highlight rhythm and exclude canonical math blocks from the blanket reset. If math chrome alone needs rescue on a particular page, use the narrowly scoped exception in DS §5 and report the affected IDs; otherwise restructure/split. Re-render all affected pages and neighbors. Ordinary p margins start at zero, and the added positive `.wa-panel p` margins are **not** being flagged here.
- **Why:** DS §1 prohibits prose rhythm compression; §5 permits local math rescue, not an automatic deck-wide override.

### F08 — Replace missing cross glyphs
- **Type:** design rule; **blocking:** yes; implementation **[judgment]**.
- **Where:** `courses/privacy/lectures/06-agent-privacy/w14-agent-privacy.html`, S09/p9 lines282–285, S10/p10 corresponding two wrong-match cells, S29/p29 lines676–680.
- **Current:** the U+2717 cross renders as an empty missing-glyph rectangle in the wrong-match cells and failed guesses, in the independent Chromium renders.
- **Fix:** use a reliably rendered cross/“miss” label or vector mark, without dependence on a missing glyph; retain correct/wrong/abstain encodings and the any-hit meaning. Check both main and print views of these three pages at full size.
- **Why:** the picture currently contains broken symbols where its outcomes should be legible.

### F09 — Use content recalls and clean citation slots
- **Type:** design rule; **blocking:** yes; wording/layout **[judgment]**.
- **Where / precise changes:**
  1. `courses/privacy/lectures/06-agent-privacy/w14-agent-privacy.html`, S46–S50/pp46–50 lines1036,1059,1079,1096–1097,1113: remove W1/W3/W7/W11/W12/W13/W10 pointers from main. Keep the actual recall statements; use “convex setting” and “LLM benchmarks” instead of week labels. Notes/OUTLINE cross-references may stay.
  2. Same file, S24/p24 line583: separate the bibliographic attribution from the useful benchmark-context sentence; put attribution in the bottom cite slot, omit the arXiv identifier on main, and preserve the October2026 preprint/version context in the note/citation as appropriate.
  3. Same file, S12/p12 line376 and S32/p32 line766: use concise figure/table citations at the bottom, no main-slide arXiv ID and no mid-title wrapping. Retain the crop/right-panel-omission disclosure for Figure3. Keep the selected-row/model/prompt qualification visible; move extended sampling detail to the note if needed, where it must say **eligible protected cells**, not imply all 98×10 combinations were scored.
  4. `courses/privacy/lectures/06-agent-privacy/w14-problems.html`, S06/p6 line161: replace “Week13 lecture, S18” with the primary Zhang et al., COLM2024, Eq.3 citation; give the historical exam its own citation line rather than combining both sources into one line. The source equation has been independently verified.
- **Why:** DS §6 names the recalled content, not a deck pointer, and keeps each attribution in its dedicated readable slot. No source or prerequisite is being removed.

### F10 — Remove the math + table + highlight combination
- **Type:** design rule; **blocking:** yes; presentation **[judgment]**.
- **Where:** `courses/privacy/lectures/06-agent-privacy/w14-problems.html`, S32/p32 lines494–504; paired note S32/p32 lines330–335 if split.
- **Current:** displayed math + a two-row “Covers / Not claimed” comparison grid + highlight. The grid is a table semantically even though implemented with divs.
- **Fix:** remove the redundant comparison grid and carry its scope in one concise qualifier/highlight (one forget pair under the stated premises; no training-stability or deletion guarantee), or split the scope discussion into a distinct step. Keep the formula and all qualifications; no time added.
- **Why:** DS §1 explicitly rules out the math-block + table + highlight combination; changing the table's markup does not avoid the capacity rule.

## Nonblocking findings — slides decides

### F11 — Clarify the adaptation count without expanding S04
- **Type:** preference; **blocking:** no; wording **[judgment]**.
- **Where:** `courses/privacy/lectures/06-agent-privacy/w14-problems.html`, S04/p4 lines120–132; paired note S04/p4 lines64–75.
- **Suggested change:** “Two wording repairs” → **“Two headline wording repairs.”** In the note, replace “The third adaptation…” with a short list naming the two other clarifications: part(c)'s inequality holds at every positive pθ, and the exam's g is half the loss-term gradient.
- **Why:** this answers the report's count question without turning the provenance slide into another dense list. The substantive clarifications already appear correctly on S24–S25.

### F12 — Narrow the description of what the checks establish
- **Type:** fact; **blocking:** no.
- **Where:** `courses/privacy/lectures/06-agent-privacy/w14-agent-privacy-note.html`, introductory line35; `courses/privacy/lectures/06-agent-privacy/OUTLINE.md`, check-description bullets around lines33–39.
- **Current:** “Every toy number and every quoted source number is asserted”; the leaf implies each script checks all displayed identities exactly with Fraction.
- **Suggested change:** describe the **listed selected numbers/identities and structural checks**, distinguishing exact toy arithmetic from finite-difference samples and manual source/render review. The lecture note's 950,94.5% and36 are not all asserted by its script. No extra check code is required solely to support an overbroad documentation sentence.
- **Why:** passing tests should not be described as exhaustive factual or proof validation.

### F13 — A stated claim is not necessarily an observation
- **Type:** preference; **blocking:** no; wording **[judgment]**.
- **Where:** `courses/privacy/lectures/06-agent-privacy/w14-agent-privacy.html`, S18/p18 line484; paired note S18/p18 lines265–275.
- **Suggested change:** under “Source-supported observation,” replace “a cited source states it” with **“the cited evidence supports this observation.”** Keep the explicit caveat that a source's existence does not prove its claim.
- **Why:** mere repetition by a source is too close to the adjacent attributed-claim category; the later claim-entailment slides make the intended distinction well.

## Decisions on the five plan issues

1. S04: no new slide-level plan is needed. The two headline repairs are the planned title/pointwise changes; S24–S25 already carry the additional valid clarifications. F11 is optional editorial clarification, not a content expansion.
2. S46: accepted W1/W3 do teach pure ε-DP. Retain that scope, but state release-law/neighboring relation and the post-processing premise on main (F04/F09). No approximate-DP detour.
3. S06: checked Zhang et al. Eq.3 in the primary NPO paper; the 2/β softplus form is correct. Fix only the main citation form (F09).
4. S32 note: the β-regime reading is our calculation and is correct for fixed positive reference and the stated nonnegative bound G (the growing-envelope description presumes G>0). It does **not** prove actual divergence for β<1. Preserve that distinction; no extra assigned part.
5. ρ: matches the exam solution; accepted.

**Plan changes:** none. These are source/implementation corrections under the existing plan and DS. Do not alter frozen plan-v1 or work-r1. No scope, argument, source-selection or teaching-time change is authorized.

## Next work order

Fix F01–F10; take or decline F11–F13 explicitly. Maintain stable IDs; if splitting, report old-ID → new-ID/page mappings and sum split minutes to the original row. Keep all section/total budgets. Refresh corresponding notes, local checks as needed, and the four authorized outlines. Recheck changed pages and neighbors; shared-style changes require checking every affected page. Report all new commits/push states and the exact work-r2 SHA, plus finding-by-finding dispositions and honest check coverage.

Only this child may change. No accepted teaching/leaf, exam/archive, shared reference/scripts, parent record, F09, integration, PR, main or merge work. Parent stays at `260bfc0` until approved child closeout and a separate integration pointer.
