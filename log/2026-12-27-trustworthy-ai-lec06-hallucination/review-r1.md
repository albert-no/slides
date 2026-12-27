# Lecture 06 — review round 1

- Reviewed commit: `aa9fc0674d573ba53454ee8e1247f1a28f6f8ecb`, exact work-r1 pointer.
- Baseline: `f781750171f2b76f57b30e35db03f61e558236ec`; tech-ID-only: `cccd587c4e8f746cf7afc3a2b801271fe993ccf8`; content: `ca2f2d333c8634868a2e1d35e4e2ab2863971408`.
- Verdict: **revise**. Round 1 of 3. Accompanying plan-v2 is the bounded correction work order; no integration/PR approval.

## What to keep and what to fix

Keep the running policy case, the distinction between confidence and evidence, the conditional set-coverage lesson, and the completed restricted-pilot decision followed by one short ending. The 53-frame, 80-minute narrative is coherent. Corrections concern truthful quick-layer wording, usable source links and novice context, plus actual rendered readability. Formal derivations remain optional; no new literature or larger technical core is requested.

## Source, note and boundary checks

All 53 main frames, 53 complete note articles and 18 technical frames were read at the named commit. Main/note actual headings, IDs and order match. Per-article clock independently sums to80.0minutes (17/19.5/16.5/14/5/8); tech adds no hidden core time. All 28 independent scientific arithmetic checks pass. The primary source/table/method audit supports the six SimpleQA values, four SciFact values, conditional theorem assumptions and fixed fictional counts.

All four crop commands independently reproduce the committed PNG bytes from matching pinned PDF hashes; all three generated SVGs regenerate byte-identically. Main/note/tech lint passes. The checker reports DATA/FIXTURES/GENERATOR/ASSEMBLY OK; its PATHS check cannot run inside a git archive without `.git`. The owner separately verified the exact baseline→head path boundary through git, rather than treating that archive limitation as a teaching failure. Remote branch head, ancestry, ID-only diff and frozen owner copies at receipt pass. Shared files, siblings and the original archive are unchanged. Post-content commits touch only this child log. Owner E18 has since been appended to clarify primary sources.

## Required findings

Repo-relative paths and page/line references below identify the reviewed commit, not future numbering. `[judgment]` marks wording/composition decisions for slides. Recompute mappings after any split. All F-items are blocking; optional refinements are separately labelled below.

### F01 — Restore the source-verified ChatGPT connection
**Type:** unmet request / fact. **Where:** `courses/trustworthy-ai/lec06-hallucination.html`, S06/p5:164,166; paired `courses/trustworthy-ai/lec06-hallucination-note.html`, S06/p5:77–81.

“lawyers filed court opinions that did not exist” → **“lawyers submitted nonexistent judicial opinions generated with ChatGPT.”** Match the Message, Explanation and accessible description. Preserve the gatekeeping point, historical limitation and no sole-software-causation disclaimer. No amounts/quotes/new case needed.

**Why:** [Mata v. Avianca, ECF54, 22 June2023, PDFp1](https://storage.courtlistener.com/recap/gov.uscourts.nysd.575368/gov.uscourts.nysd.575368.54.0.pdf) expressly names ChatGPT and the Southern District of New York. E02's summary was incomplete, not evidence against attribution; E18 completes it. Without the tool connection the motivational case looks like generic citation misconduct.

### F02 — A finite observed match is not established calibration
**Type:** fact. **Where:** `courses/trustworthy-ai/lec06-hallucination.html`, S25/p14:442,446; paired note S25/p14:178–182.

“Match: calibrated at60%” → **“Observed match:12/20=60%.”** Qualifier → **“Synthetic sample; a match does not establish calibration.”** Keep the population definition. Note “a perfectly calibrated60% answer is still wrong four times in ten” → **“Among cases assigned60% by a calibrated system, the long-run error frequency is40%.”** Keep the conditional-frequency equation and sampling/binning caveats.

**Why:** [Guo et al., ICML2017, §2 Eq1/PDFp2](https://proceedings.mlr.press/v70/guo17a/guo17a.pdf) distinguishes population calibration from finite estimates. E11 counts are unchanged; E18 clarifies interpretation.

### F03 — Consistency does not certify truth; it is not necessarily uninformative
**Type:** fact. **Where:** `courses/trustworthy-ai/lec06-hallucination-note.html`, S55/p36:408.

“so consistent answers are not evidence of truth” → **“so consistency alone does not establish truth or rule out a systematic error.”** Keep the main/Message's correct “agreement is not proof.”

**Why:** [Farquhar et al., Nature2024, printedp625 and Methods](https://sebastianfarquhar.com/assets/papers/farquharDetecting2024.pdf) evaluates semantic uncertainty as a useful signal but does not certify consistently wrong outputs. E18.

### F04 — Make each article's cited source directly accessible
**Type:** unmet C07 / design rule (DS §9). **File:** `courses/trustworthy-ai/lec06-hallucination-note.html`.

The following citations are text without an actual link. Wrap the existing paper citation in a hyperlink to the verified target, retaining version/section/page locators; a link elsewhere or an `E06` label does not replace the promised article-local route.

| ID / page / line | Citation / target |
|---|---|
| S19/p10:137 | Kalai et al., retained incentive discussion only: `https://arxiv.org/pdf/2509.04664v1` |
| S26/p15:193; S96/p20:249 | Guo §2: `https://proceedings.mlr.press/v70/guo17a/guo17a.pdf` |
| S39/p26:313; S42/p27:324; S43/p28:335; S40/p29:345; S41/p30:355 | Angelopoulos–Bates recipe/assumptions: `https://arxiv.org/pdf/2107.07511v6` |
| S46/p31:365; S44/p32:374; S49/p33:383; S48/p34:392 | Same conformal URL; S46 lower-bound proof locator is **AppendixD, TheoremD.1 and proof, pp50–51**, not D.2. |
| S57/p38:432 | Farquhar Methods: `https://www.nature.com/articles/s41586-024-07421-0` |
| S59/p40:453; S60/p41:462 | Lewis §2/§4: `https://arxiv.org/pdf/2005.11401v4` |
| S99/p43:482 | Min §2: `https://aclanthology.org/2023.emnlp-main.741.pdf` |

Also add already-selected primary support/links to S04/p3:55–60 (E07/E09 for the literature's definition distinctions) and S13/p7:100–105 (E08 §2 for parametric generation versus retrieved evidence). Label the lecture's working definition/diagram as synthesis; do not cite the plan or reconstruct excluded theoretical material. Purely fictional-only articles need no invented external source.

### F05 — Keep the ownership Message a workflow proposal
**Type:** fact. **Where:** `courses/trustworthy-ai/lec06-hallucination-note.html`, S11/p6:89.

“A check only happens if a named person owns it…” → **“For this workflow, assign an accountable reviewer before a consequential external send.”**

**Why:** The main and longer note correctly describe a design proposal, not a universal necessity for all checks. Keep the useful approval workflow unchanged.

### F06 — Explain conformal terms and retain conditions on the main claims
**Type:** unmet audience request / design rule. **[judgment]** All main locations are `courses/trustworthy-ai/lec06-hallucination.html`, paired notes in its `-note.html`.

1. S43/p28:853, note:330–334: introduce **“target miss rate α=20%”**; a miss means the true label is outside the set. Keep n9/k8/cutoff. Do not imply exactly two misses per ten or an individual-case guarantee.
2. S41/p30:920–923, note:352–355: retain “exchangeable” but add a plain meaning, e.g. **“the sampling scheme treats every case position alike.”** Keep the exact joint-distribution meaning in notes. Move i.i.d. to Details and expand it as independent draws from the same distribution; no glossary slide.
3. S40/p29:890–907 and S46/p31:944–966: put concise **fixed-score/exchangeability conditions** on the prominent coverage/rank statements. Keep S46's distinct-score qualification. Conditions in adjacent S41 or long notes do not make an isolated theorem-like claim self-contained.
4. S46 main citation:966 and note:365: use the D.1 lower-bound proof locator in F04/E18. D.2 is the upper bound, with proof referred elsewhere.

**Why:** The source mathematics passes. The gap is essential novice context and visible hypothesis scope, not a need for more core formulas or a new theorem.

### F07 — Introduce model roles and what the metric scores mean
**Type:** unmet audience request / design rule. **[judgment] Where:** `courses/trustworthy-ai/lec06-hallucination.html`, S101/p45:1311–1337, S102a/p46:1343–1347, S102b/p47:1355–1357; note S101/p45:498 and S102a/b:507/517; generated metric-key consumers in `courses/trustworthy-ai/figs/lec06-refresh/`.

Before the result, identify **Llama-3.1-8B-Instruct: general-purpose instruction model** and **OpenScholar-8B: science-focused model**, retaining same closed-book task scope. Expand **OpenFActScore (OFS)** on first use. Describe VeriScore accessibly as balancing supported claims with claim coverage alongside its F1@K label. Exact gamma/K definitions remain in notes; note gamma10 discourages short responses.

Replace a reading such as “higher means more claims supported” with **“Higher is better under this penalized support-precision score”** for OFS and **“higher F1@K under this evidence and scoring rule”** for VeriScore. If the generated key/input text changes, update `scifact-pair.json`/`generate.py` and regenerate the SVGs together, not just emitted text. Keep exact central values, separate axes, reported-average/spread-omitted key, raw± only in notes/data, and no significance/causal/global-ranking claim.

**Why:** E17/E18 and the existing detailed note support these roles/definitions. The comparison changes evidence and aggregation, not simply a raw count of true claims. Rebalance/split rather than shrink; no extra model taxonomy or formula is requested.

### F08 — Render the cutoff symbol rather than a missing-glyph box
**Type:** design rule / mathematical legibility. **Where:** `courses/trustworthy-ai/lec06tech.html`, S89b/p10:228; S90/p11:259,264; S91/p12:286; S93/p14:318,324.

**[judgment]** Six literal q-plus-combining-hat SVG labels render as q plus a missing-glyph box. Use the established reliable math-rendering/overlay workflow for the intended cutoff notation, preserving meanings and alignment; a plain “cutoff” label is also acceptable where symbolic notation is not needed. Do not put raw TeX into SVG text or substitute an unrelated character. Check all six at final scale. Other correctly rendered R-prime/inequality glyphs need no blanket replacement.

**Why:** The cutoff variable connects the example and proof. Zero KaTeX errors does not detect this visible SVG-font failure. Owner independently inspected the broken S89b render.

### F09 — Essential authored diagram text must meet the body floor
**Type:** design rule (DS §§1/8). **[judgment] Files:** `courses/trustworthy-ai/lec06-hallucination.html` and `courses/trustworthy-ai/lec06tech.html`.

Primary text in the following diagrams renders at20–24px versus canonical24.8px body, at1:1 SVG scale. Restore ordinary body-equivalent treatment for the mechanism, primary readings, assumptions, instructions and decision reasons. Recompose/shorten/split rather than tightening rhythm. This is not a demand to enlarge every tick, ordinal, redundant category label or secondary annotation.

| Main ID / page / opening line | Primary semantic content to repair |
|---|---|
| S03/p2:79; S04/p3:107; S09/p4:131 | Provisional verdict, repeated claim, source/world questions. |
| S11/p6:197 | Assigned roles/recipient, sending consequence, checking instruction. |
| S31/p19:556; S96/p20:583; S50/p21:614 | Softening condition T>1; evidence-type distinctions; unsupported-answer qualification. |
| S97/p23:680; S98/p24:715 | Worked utility/tie/action readings; missing-source/return-to-employee instructions. |
| S38/p25:748; S39/p26:788 | Candidate meanings, selected-set and out-of-list interpretations. |
| S42/p27:817; S43/p28:850 | Procedure/held-out role; essential cutoff/candidate values and kept/dropped result. |
| S40/p29:887; S41/p30:912; S44/p32:970; S48/p34:1031 | What is redrawn; assumptions/shift; probability versus coverage; selection/scope limits. |
| S54/p35:1063; S57/p38:1139; S59/p40:1183; S60/p41:1212 | Process/failure descriptions; repeated false response and evidence verdict; policy/version/content/contradiction readings. |
| S99/p43:1251; S100/p44:1282 | Semantic column headings and claim/evidence cells; keep/correct/route actions. |
| S101/p45:1308; S103/p48:1362 | Audit setup/metric definitions; evaluator stages and failure questions. |
| S61/p49:1403; S62/p50:1437; S104/p51:1556; S105/p52:1583 | Case replies, one-square/one-question key, decision record and approval actions. |

| Tech ID / page / opening line | Primary semantic content to repair |
|---|---|
| S77/p2:52; S82/p3:83 | Confidence/observed counts, bin gaps/interpretations. |
| S85/p6:137; S86/p7:162 | Data/fit/test roles and restrictions, fitting objective, temperature conditions/principal values. |
| S89b/p10:216; S90/p11:245; S91/p12:274 | Example/cutoff/candidate readings, fixed-score/data roles, rank/coverage outcomes. |
| S93/p14:312; S93b/p15:333; S94/p17:363 | Tie outcomes, full-set interpretation, entropy/counts and low-entropy-but-false point. |

Generated SciFact labels already exceed the body floor at their actual rendered scaling; do not “fix” them just from nominal SVG font values. Source-paper raster labels are separately judged by what the learning task requires (F10), not swept into this custom-diagram finding. Preserve all real qualifications and numerical inputs.

### F10 — Make the required FActScore reading legible
**Type:** unmet request / design rule. **Where:** `courses/trustworthy-ai/lec06-hallucination.html`, S72/p42:1242–1246; local crop sizing:39; asset `courses/trustworthy-ai/figs/lec06-refresh/factscore-fig1-top.png`.

**[judgment]** The intact source paragraph/nine facts render around18–20px. Its readable66.7% and external6/9 key do not make the decomposition exercise readable. Use the already-authorized successive S72a/S72b source-reading steps: legible paragraph→atomic-facts setup, then legible original fact-list/support-count view. Retain all nine facts across the steps and final6/9, Wikipedia and the single2023-example limitation. Preserve original pixels/support marks; do not repaint/transcribe the source figure. A different arrangement is fine if it genuinely makes all required source text readable. Pair notes and redistribute the existing2minutes rather than adding time.

**Why:** The teaching task is to see independently checked claims, not just a percentage. This is already plan-v1's explicit split allowance, not a new argument.

### F11 — Identify the temperature bars as probabilities on a common scale
**Type:** fact / design rule. **Where:** `courses/trustworthy-ai/lec06tech.html`, S86/p7:166–181,187; related main S31/p19:559–579.

**[judgment]** Footer “Bars: illustrative logits…” → **“Bars: softmax probabilities from illustrative logits; our calculation.”** Give the three panels a visible common probability0–1 key and common zero/full-scale reference. Preserve correct heights, temperatures, classes and no-sampling/no-calibration-guarantee limitation. No new numbers.

On main S31, identify before/after bars as illustrative class probabilities and clarify that temperature rescales underlying scores **before** conversion to probabilities, not direct division of the probability bars. The correct note explanation already supplies this distinction; a short key is enough.

**Why:** Input logits and plotted probabilities are different quantities; hidden alt text does not fix a misleading visible label/scale.

### F12 — Use canonical title and closing treatment
**Type:** design rule. **Where:** main S01/p1:73–74 and S74/p53:1618–1619 with local rules:47–48 in `courses/trustworthy-ai/lec06-hallucination.html`; tech S76/p1:46–47 in `courses/trustworthy-ai/lec06tech.html`.

**[judgment]** Remove rewritten-title `.spacer-lg` and inline author font overrides. Replace the main closer's bespoke typography/line-height override with canonical end-slide treatment, retaining the same brief closing point and main/note title parity. No global `reference/` changes or extra ending. Tech S95 already uses canonical closer components.

**Why:** These rewritten frames are in scope for DS §1 typography/spacing rules even though they do not overflow. Do not interpret this as a blanket prohibition on legitimate math-block margin adjustment; no such additional finding is made.

### F13 — State the diagonal's meaning on the empirical calibration plot
**Type:** unmet required key / design rule. **Where:** `courses/trustworthy-ai/lec06-hallucination.html`, S30/p18:545–548.

**[judgment]** Add **“Diagonal: perfect calibration.”** at ordinary body treatment. Keep the correct original panels and existing model/error/color keys; there is space for this semantic key without shrinking/tightening.

**Why:** Earlier synthetic slides and notes explain it, but the source panel needs its own reference-line interpretation. Plan-v1 explicitly requires it.

### F14 — Supply a complete, accurate parent handoff and reproduction record
**Type:** unmet request (handoff). **Where:** `log/2026-12-27-trustworthy-ai-lec06-hallucination/work-r1.md:149,175–198`; `courses/trustworthy-ai/figs/lec06-refresh/SOURCES.md` crop-command rows. Metadata affects all revised frames; not permission to edit shared files.

In **work-r2**, not by editing frozen work-r1:
1. Root `OUTLINE.md` has a course entry at:37, not a standalone L06 entry. Supply a bounded proposal preserving that course context and parent authority to reconcile sibling statuses; do not replace it with an L06-only paragraph or claim unreviewed siblings are done.
2. Supply complete `courses/trustworthy-ai/OUTLINE.md` lecture-index row and **new** L06 detailed section: audience/mode, actual counts/80minutes, six final section opening-line rows, paired-note path/layers, optional-tech summary/anchors, selected sources and retired scope. Supply complete tech-index/figure-inventory replacements with fully repo-relative paths. Remove retired active HHEM figure entry. No “use plan labels if different” ambiguity.
3. Keep historical leaf revision prose and DESIGN_SYSTEM examples unchanged; record that decision, not “leave or add.” `backup-governance-note.html:85` needs no change.
4. Distinguish historical provenance from active navigation in the two Yonsei-talk notes. Exact English note locations:203/229; Korean:204/230 under `talks/261202YonseifutureAI/`. Abstention provenance explicitly pinned to467cf06 remains unchanged. Court rows203/204 do not themselves repeat that pin: identify whether they are historical provenance or active navigation; if active, current S06 is p5 before any additional split. Parent resolves the shared edit; no child modification.
5. Replace the blanket `-r300` claim with **“per-asset extraction commands and resolutions are recorded in SOURCES.md.”** Guo300, semantic250, RAG250, FActScore430 are the verified resolutions. Complete the three currently abbreviated extraction commands in SOURCES.md with source input/output-prefix handling (and deterministic output naming). Record new crops similarly if F10 splits the source reading; do not alter existing crops just to standardize DPI.
6. Recompute complete old→new page/ID/title/line/time and tech-retirement mappings after repairs. Keep semantic destinations as the integration key rather than blindly updating page ranges.

**Why:** Shared integration must have unambiguous final replacements and reproducible asset provenance. Actual counts/maps/clock and protected-path checks already pass; this finding concerns record completeness and misleading proposed navigation.

## Full visual coverage and request disposition

All53 main and18 tech pages were individually inspected at1280×720, not just on contact sheets. No observed clipping/footer collision/broken images or KaTeX error nodes; F08 is a separate visible missing-glyph failure. All53 note widths checked at430px, opening plus ten selected articles visually inspected; no visible horizontal overflow. Root independently inspected S72, S43 and techS89b. Correct Guo/semantic/RAG source context and the clear separate SciFact charts should be preserved.

| Comments | Disposition |
|---|---|
| C01,C02,C03,C06,C17 | Main argument/incremental approach and optional technical separation met; F06–F13 fix novice context/readability. |
| C04 |80.0minutes met; keep after any split. |
| C05,C08,C11 | Dated court/provider/research examples and2026 pair included; F01–F03/F07 retain exact source scope. |
| C07 |53 complete article layers/headings/IDs met; direct links and quick-layer accuracy need F01–F06. |
| C09,C15,C21–C24 | Disjoint branch/review workflow met through this checkpoint; F14 handoff pending. C24 waives routine outline approval, not review or named-PR merge authorization. |
| C10,C18–C20 | L01/L02-specific; no L06 interaction inferred. |
| C12,C13,C14 | Motivation first, no contents/divider wall, one brief ending met. Keep the substantive case decision, not mistaken for duplicate recap. |
| C16 | Original archive/protected/shared/sibling paths untouched. |

## Plan-issue decisions and optional refinements

Plan-v2 incorporates E18 and the corrections above. Accept omission of an invented P0 date, “can give uninformative sets,” note/data-only raw± convention,18-frame optional-tech splitting and removal of an unsourced S31 memory-cost equation that released plan-v1 never required. No new pilot agreement number is needed. Preserve exact source values, fixtures, meaningful qualifiers and retired-scope boundary.

Nonblocking, slides' call unless needed for a required repair:
- **S43/p28:866–870,879 [preference]:** ordered-score labels on one baseline are easier to follow than alternating rows. No actual overlap or order-statistic error was found; the essential type repair is F09.
- **Note S56/p37:417 [precision]:** “Paris and It's Paris count once” → “enter one meaning cluster whose probability includes both answers.” Existing explanation/formula already correctly retain mass/multiplicity.
- **Note S52/p22:268 [precision]:**35 deferrals are35 **questions needing an answer**, not necessarily35 distinct people.
- **Note header:30 [preference]:** describe Message→exhibit explanation→details/limits/primary links, with formal derivations in optional tech, rather than the inherited proof-heavy script description.
- **Main S04/p3:126 / note S03/p2:45 [precision]:** “Passing the style check does not establish claim support” is clearer than “tells us nothing.”

## Return gate

Return exact work-r2 with F01–F14 disposition, changed-frame and neighbor renders, narrow-note/source-link checks, fixture/generator/crop checks, stable mapping/clock and complete parent proposals. Copy frozen review-r1/plan-v2 unchanged and refresh living files at the child push. Keep all original path/backup boundaries. Next review is round2of3; no child PR, parent integration or merge is authorized.
