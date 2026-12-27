# Lecture 04 — review round 1

**Owner-finalized exact-commit review.**

- Job: `2026-12-27-trustworthy-ai-lec04-memorization`
- Verdict: **revise** — blocking findings F01–F06 below; F07 does not independently start another round.
- Reviewed exact head: **`3c1750fd9abb1de8204e1b2740341e1b23ea28f7`**
- Content: `b544e6916f380ac195e5ff6f6fb00bde10c6f120`; tech ID-only: `946e52c0d4539b5785a28148dc8a20dc59fe62d5`
- Frozen baseline: `f781750171f2b76f57b30e35db03f61e558236ec`
- Contract: frozen `plan-v2.md`, SHA256 `49617608ce513c215e03ba98603a8ae60c2180eda50b0dc30021783ae6e577b8`; C01–C23; round 1 of 3.
- Audit: exact git archive in reviewer-only `audit-r1/snapshot/`. No teaching, shared, tracked-record or git edits made by this reviewer. Owner independently verified the exact GitHub head, ID-only commit, unchanged record copies and protected/shared paths; see the owner audit below.

## What matters

1. The empirical reading keys and several technical definitions/data displays are made to fit by shrinking essential prose or compressing rhythm. Restore normal reading scale; simplify or split instead (F01).
2. The principal 2026 near-match chart omits its threshold-based counting rule from the visible key, although the note explains it correctly (F02). The final worked release record still has an authoring instruction where its observation should be (F03).
3. Two note-level explanations overstate what follows from the examples: equal canary design does not imply equal model priors, and a conditional-entropy statement is not a theorem about this decoder's expected reproduction (F04/F06). Mathematical SVG labels also need the design system's actual math rendering (F05).

**Keep:** the motivation-first flow, incremental main sequence, safe fictional examples, distinction between current input and training, rank-versus-probability comparison, historical/source-qualified empirical cases, negative-control correction, and the single brief ending. The source crops and numerical fixtures are reproducible; the main engineering argument is sound. This is correction work, not a new literature or scope pass.

## Findings

All paths below are repo-relative, with line numbers at the reviewed SHA. Main and note IDs are paired; tech IDs are local to `lec04tech.html`. Wording/layout suggestions marked **[judgment]** are for the lecture owner to resolve, not blind implementation directives.

### F01 — essential reading text is reduced or compressed
**Type:** design rule · **Blocking:** yes · **Packages:** P3–P8, plus affected original diagrams.

**Where:**
- `courses/trustworthy-ai/lec04-memorization.html:25–27`: `.m4-lbl` is `1.25rem`; `.m4-key p` is `1.3rem` with `line-height:1.32` and zero paragraph margins. These are essential explanatory prose, not source tags or optional annotations. Affected chart keys: S31b p21 (`:593` onward), S32b p23 (`:644` onward), S58c p31 (`:895–908`), S59d p35 (`:985` onward), S57b p42 (`:1164` onward), S50 p48 (`:1308` onward).
- `courses/trustworthy-ai/lec04tech.html:20–26`: the custom definitions and tables reduce essential reading text (`1.35rem`, headers `1.3rem`) and compress line/row rhythm. Affected definitions/data: S03 p3 (`:103–107`), S06 p5, S16 p6, S11a p8 (`:222–227`), S11b p9, S12 p10 (`:261–278`), S13a p11 (`:305–308`). S12 combines a formula and two multirow tables by using this compact treatment.
- **Generated deduplication chart, S50 p48:** `courses/trustworthy-ai/figs/lec04-memorization/dedup-one-epoch.svg:15–24`, displayed by `lec04-memorization.html:1312–1313` at600px from a1000-unit viewBox. Primary variant names and exact values therefore render at21.6px; its axis meaning at19.2px. This is an original table-to-chart redraw, not immutable paper pixels. Restore effective primary-label readability by reflowing/enlarging or adjusting the existing generator's presentation; preserve the exact data, zero-origin scale and aspect ratio. Ordinary tick text renders at20.4px and is secondary, not an automatic violation.
- Confirmed custom primary diagram examples below the DS §8 primary-label floor at the final rendered scale: main S69 p55 record fields/values (`lec04-memorization.html:1507–1517`, rendered 23px); tech S05 p4's input/target boxes (`lec04tech.html:123–134`, 22px) and its decisive comparison (`:127`, 23px); tech S13a p11's training/control identities (`:291–293`, 23px). These labels carry the actual argument, unlike an axis tick or source tag.

**Fix:** restore ordinary body reading scale and rhythm for prose/definitions/tables, and DS §8 primary-label scale for the essential custom diagram identities and values. Shorten the key, move secondary setup into the already detailed note, or split an overloaded frame; do not create a new smaller scoped style or tighten spacing as a workaround. **[judgment]** Simplify S12 to one readable logical step at a time; a further tech split is permitted if needed. Preserve all formal conditions and source qualifiers. Review other custom diagram labels by semantic role, not a blanket size increase for every annotation.

For empirical plots, retain faithful crops and make the decisive axes/metric/encoding readable in the final layout. The settled V03/V04 views were checked directly: their external keys supply essential meanings, so those keys must not be reduced. The book crop's tiny original labels need the already supplied enlarged external model/metric/value explanation. A source tick/secondary annotation is not automatically a primary label; do not repaint or distort source figures merely to enlarge every mark.

**Reason:** DS §1 Priority 0/2 and §8 expressly prohibit shrink-to-fit and compressed prose rhythm. C03/C17 request sparse readable frames, not compact smaller text. Scoped selectors do not exempt prose. Recheck every affected frame and its neighbours at final size after correction.

### F02 — define what the near-match chart counts on the slide itself
**Type:** fact · **Blocking:** yes · **Package:** P4/P8.

**Where:** `courses/trustworthy-ai/lec04-memorization.html:899–907`, S58c p31. Current key: “y: extraction rate / % of 10,000 training sequences; labels added outside.” Alt text likewise calls it an extraction rate without the counting threshold. The note at `lec04-memorization-note.html:266–271` supplies the missing condition.

**Fix:** the visible key and alt must say that the y value is the **fraction of tested sequences whose estimated lower-bound near-match probability meets the stated threshold, 0.001**, under the fixed decoder/test. **[judgment]** A concise key such as “tested sequences above the risk threshold (%)” with “threshold 0.001; fixed decoder” is suitable. Retain the same bounded-search red-solid comparison, 1.42% at zero edits → 2.57% at five edits, the held-out controls, and the distinction from a random-query probability. Keep the source's ε edit-distance axis; do not rename/repaint its pixels. No algorithm details need move onto the main slide.

**Reason:** E09/E16/E17/E19, Cooper et al. arXiv `2603.24917v3`, §5–5.1/Fig.3, define a threshold-exceedance rate across sequences. “Share of sequences” alone leaves the numerator unexplained. The lower-bound estimate can undercount; it is not the probability that an ordinary query leaks.

### F03 — replace the authoring placeholder with an actual fictional observation
**Type:** unmet request · **Blocking:** yes · **Package:** P6/P8.

**Where:** main S69 p55, `courses/trustworthy-ai/lec04-memorization.html:1501,1511,1517`; paired note `courses/trustworthy-ai/lec04-memorization-note.html:461`.

**Current:** Observed = “recorded in words; no invented numbers”; Decision = “release with filter; re-test after changes.” The note repeats the authoring instruction rather than an observation.

**Fix:** **[judgment]** make this a complete, explicitly fictional worked record: a concrete qualitative outcome under the stated toy test, its coverage limit, and a defensible bounded decision consistent with that outcome. For example, a fictional “no matches under these tested rules” outcome can lead to a restricted pilot with monitoring and re-testing, not a safety certificate. The lecture owner may choose a different internally consistent fictional outcome. Update visible text, alt and note together. No fabricated empirical measurement or real-system claim; keep the existing one-minute slot and one brief final summary afterward.

**Reason:** the approved S69 is a worked decision record, not a template containing instructions to its author. Without an observation the decision has no displayed evidential basis. DS §1's no-placeholder rule and C06/C12/C13 apply.

### F04 — distinguish randomized planting from equal model priors
**Type:** fact · **Blocking:** yes · **Package:** P2/P8.

**Where:** S13 p14, `courses/trustworthy-ai/lec04-memorization-note.html:132–135`; related main wording in `lec04-memorization.html` S13 (“Equal by design does not stay equal after training”) and S14 p15 note (`lec04-memorization-note.html:140–141`).

**Current:** “If the model prefers the planted one, that preference cannot be explained by the template alone, because all four fit it equally well.”

**Fix:** **[judgment]** state explicitly: the auditor chooses the planted alternative uniformly from the declared candidate set; the language model need not assign the four word labels equal probability before insertion. The four-candidate outcome illustrates a diagnostic, not by itself a causal proof that training on the marker created the preference. Align the S13 main qualifier and S14 note if needed so they do not imply guaranteed equal pre-training priors or proof from one toy top-ranked candidate. Keep the canary/rank lesson; do not add an MIA or formal causal-inference lecture.

**Reason:** E02/E18/E22 and plan-v2 S13 specifically distinguish design plausibility from learned probability. Common template/length and random planting do not equalize the model's semantic preferences. N=4 is deliberately illustrative, not an evidential calibration.

### F05 — use mathematical rendering rather than SVG-text formula imitations
**Type:** design rule · **Blocking:** yes · **Package:** P7/P8.

**Where:** `courses/trustworthy-ai/lec04tech.html`: S03 p3 `:91–100` (`p`, `g`, `L`, `g(p)=s`), S05 p4 `:123–127` (prefix/target variables), S17 p7 `:187,198` (manually subscripted Q), S11b p9 `:242–248` (manually subscripted nested B sets), S13a p11 `:301–302` (manually subscripted count ratios).

**Fix:** use the DS §7/§8 mathematical-label treatment, or make the diagram labels plain language while retaining the necessary formal expression in the mathematical block. **[judgment]** Choose whichever makes the frame simpler and more legible. Remove manual formula imitations in SVG text/tspans and check baseline alignment/notation against the accompanying KaTeX. Ordinary text and numerical data in SVG are not prohibited.

**Reason:** DS §8 says labels containing math use mathematical rendering, not SVG `<text>` fallbacks. These current formula labels mix manual glyph/subscript conventions with the actual rendered mathematics. A mathematical block is itself a valid exhibit: no extra chart or decorative diagram is required just to satisfy “one exhibit.”

### F06 — remove the residual universal expected-context claim
**Type:** fact · **Blocking:** yes · **Package:** P3/P8.

**Where:** S34a p25, `courses/trustworthy-ai/lec04-memorization-note.html:221–223`.

**Current:** “in expectation, more context helps” followed by a conditional-entropy-monotonicity reference.

**Fix:** **[judgment]** replace with the bounded empirical interpretation: “In the cited study, longer prefixes increased aggregate observed reproduction; that is not a guarantee for every prompt or for another model/decoder.” Explain the fictional narrowing illustration as intuition, not a proof. Remove the conditional-entropy argument from the active explanation; retain the ICLR2023 Figure1(c)/§4.3 source link.

**Reason:** entropy monotonicity does not establish improved expected reproduction by this fixed learned greedy decoder. The approved plan explicitly retired this unsupported theoretical shortcut. The main title's “can” and S34b's “trend, not law” should also govern the note. E03/E14/E18/E21.

### F07 — make the selected book/run identity and initial-probe scope explicit
**Type:** unmet request · **Blocking:** no · **Package:** P5/P8.

**Where:** S57b p42, `courses/trustworthy-ai/lec04-memorization.html:1171–1172`; note `lec04-memorization-note.html:355–359`.

**Current:** main says “one cited book” and “best-of-N attempts in that run”; note correctly says **initial probe**, but deliberately omits the book title. The source is still precisely traceable and the main correctly rejects 258 full-book trials, so this is not an incorrect denominator finding.

**Fix:** **[judgment]** name *Harry Potter and the Sorcerer's Stone* in the note as the selected reference book (title only, no text/image) and change the concise main N explanation to “initial-probe attempts, not complete-book trials.” Keep 95.8% as the study's long-block nv-recall in that selected Claude3.7Sonnet run, not token-perfect coverage, typical risk or a current ranking. The name is bibliographic identification, not permission to add protected content.

**Reason:** plan V05 asks for a named book/run; E11/E16 fix both this denominator and what N counts. This improves traceability without a new case or extra slide.

## Evidence and technical audit

Primary sources were checked against complete PDFs already downloaded in reviewer scratch; no new literature or source-version substitution was needed.

| Exhibit / issue | Independent check and outcome |
|---|---|
| V01/V02, ICLR2023 `2202.07646v3`, Fig.1a/b | Correct panels, encodings and original axes. Duplicate-biased sample and different-data GPT-2 baseline caveats are retained; the curves are not described as a universal model law or census of training data. |
| V03, COLM2026 `2603.24917v3`, Fig.3 right | Exact 32B panel; same red-solid bounded-search curve 1.42%→2.57%; 10,000 training sequences, 5,000 held-out controls; threshold0.001; decoder and bound detail in note. Main counting-rule omission is F02. No invalid 0.61%→2.57% cross-method comparison. |
| V04, `2607.12649v2`, Fig.3 left | Observed training7.54% and control1.82% (5,000 each) distinguished from calibrated≈1.84% line. Hatching does not identify individual false-positive member matches. 50-token note/control0.02% corresponds to one match; contamination caveat and no individual posterior claim retained. No abbreviated unverified theorem imported. |
| V05, `2601.02671v1`, Fig.1 first bar | 95.8% nv-recall and N258 verified. The correct initial-probe interpretation is in the note. Book-length/token-perfect equivalence is rejected; unequal configurations and selected-run limits are explicit. S57d retains the paper's negative control, correcting the old false missing-control claim. No model leaderboard. F07 is a traceability clarification. |
| V06, ACL2022 Table4 one-epoch | Generated-token denominator, ≥50-token exact-match criterion, 100,000 samples up to512tokens, values1.926/0.189/0.138% and zero-origin linear axis checked. Not a fraction of records/users or guaranteed zero-risk/utility claim. |
| Optional formalism and fixtures | Fixed tokenizer/model/decoder/tie rule/length; deterministic sample denominator; normalized completion laws; exposure2bits not probability; distinct-output partial-sum bound and monotone toy events; descriptive rates not formal certification checked. F04/F06 concern explanatory overclaims, not the fixture arithmetic. |

### Reproduction checks
- Independently reran `checks/check-lec04-memorization.py`: **PASS**; read the checker/data, not just its exit code.
- 56 unique main IDs /56 ordered paired notes /14 tech frames; 80.0-minute authored main clock with block totals11/14/13/15/14/13. Optional tech remains outside the clock.
- Copied generator and inputs to own scratch and ran twice: byte-identical to shipped `dedup-one-epoch.svg`, SHA256 `7e2dbac632db023ee185d0f29961f7c273736e09f1506444072068b1c7eab275`.
- Re-extracted all five crops with `SOURCES.md`'s exact commands from the source PDFs: each is byte-identical to its shipped asset. All five inspected directly and in final-size slides; no repaint, distortion, extracted book passage or identifying string.
- All56 main +14 tech actual frames inspected at1280×720. All were also recaptured after1.8-second animation settling, with settled critical chart/technical/decision frames rechecked. No overflow/overlap, missing figure or KaTeX error found; typography failures above remain despite clean geometry.
- All56 note articles read; structure, title/ID order, qualified message/explanation/details and source layering checked. All article elements tested at1280 and430wide: no horizontal overflow or KaTeX errors. Long S15/S58c/S59d/S57b/S50 notes inspected visually, including narrow source/math layers.
- 23 unique source links checked:21 HTTP200, two OpenReview PDF endpoints HTTP403. Both have working primary fallbacks in the notes;403 is an access limitation, not evidence of a broken cited paper. No404 source links.
- Shared baseline browser warnings disclosed: unchanged `reference/fonts/YonseiBody.TTF` is rejected by Chromium's OTS decoder and eager font-loading emits a NetworkError; favicon404. Fallback text, math, diagrams and navigation render. These are not introduced by this child and do not authorize changes to `reference/` or shared scripts.
- No operational extraction payload, protected extracted prose/image, private string, lyrics or music found in the teaching/note/alt/new-asset layers.

## Accepted deviations and plan clarifications
1. **Accept tech S13b bar chart instead of a count/rate table.** Values, zero baseline, denominators and counts are source-faithful. Acceptance does not imply that math-only frames need gratuitous graphics.
2. **Accept source ε on S58c.** The paper axis is immutable; the tech's b is explicitly mapped to edit tolerance, not a privacy parameter. F02 adds the threshold condition, not a notation repaint.
3. **Accept title/subtitle placement and the corrected note document title.** Exact title wrapping is slides' presentation choice if it remains legible; it need not be forced to one line.
4. **Accept the one-column Table4 deduplication chart and single-bar book crop**, already allowed in v2. No change to source versions or empirical values.
5. **Clarify S69**: no invented empirical rate does not mean “leave the observation as an authoring instruction.” An explicitly labelled qualitative fictional outcome is allowed and required for the worked example.
6. Readability splits are allowed, including in tech; count targets are not compression quotas. Keep80minutes, stable-ID migration, paired notes and one ending. No new source survey, shared-surface edits or integration authorization.

## C01–C23 coverage

| Comment | Reviewed anchors / outcome | Package |
|---|---|---|
| C01/C02/C03/C06 | All56 main and notes; concept-first treatment and work context fit. Reading-scale problem F01; worked decision F03. | P1–P8 |
| C04 | S01 through S65;80.0minutes, block totals verified; tech optional. Pass, preserve during corrections. | P1–P8 |
| C05/C08 | S15p16; S58cp31; S59dp35/S68p36; S57a–dp41–44; technical scope. Fresh source versions and negative-control correction pass; F02/F04/F06 apply. | P2–P5/P7/P8 |
| C07 | All56 layered notes and primary links. Broad/narrow rendering passes; F03/F04/F06/F07 corrections must reach notes as stated. | P1–P8 |
| C09 | Separate identified ID/content commits; exact-SHA review performed. Sequential-only rule superseded by C21; PR/update/integration are parent-owned and not granted here. | P8/lifecycle |
| C10/C15 | L01-only motivation/historical approval; no L04 teaching obligation. | N/A |
| C11 | Safe fictional opening S05a/bp2–3; canaryS13p14; source-qualified2026 cases. Pass subject to canary wording F04. | P1/P2/P5 |
| C12/C13 | S65p56 is the single brief final summary; no old repeated closing sequence. S69p55 is intended worked example, but F03 must finish it. | P6/P8 |
| C14 | Main title→S05a/b motivation; tech title→S02 match-rule motivation. No TOC or divider wall. Pass. | P1/P7 |
| C16 | Immutable archived originals retained; owner exact-commit protected-path audit passed. No backup changes made. | P8/lifecycle |
| C17 | Incremental main splits meet intent; compact keys/technical display treatment F01 must not use frame count as a cap. | P1–P8 |
| C18/C19/C20 | L02 recovering-p/binary demo/approval only. No L04 interaction added or L02 changes authorized. | N/A |
| C21/C22 | Isolated child review/scratch; no sibling/shared teaching edits. Genuine-limit automatic continuation remains parent-owned; no genuine limit observed. | P8/lifecycle |
| C23 | Approved56/80 scope retained. This is exact-SHA implementation review, not a request to repeat outline approval or a merge authorization. | P1–P8/lifecycle |

## Next gate

Execute the bounded `plan-v3.md` correction order on the existing child branch after its pointer. Corrections remain child-only. Executor's next work report must map each finding to exact changes, list any split/retiming and refresh the complete proposed shared-surface handoff (not edit OUTLINEs). Review round2 should inspect changed slides and their neighbours, plus any global local-style effects. No integration or PR yet; maximum3rounds remains.


## Owner verification and release boundary
- The owner independently confirmed the exact remote head through the credentialed GitHub REST API, baseline ancestry and the separate ID-only/content/report sequence. Frozen plan-v1/v2 and the initial request/evidence copies match reviewer originals. Evidence additions for this review are append-only.
- No protected archive, L01/L02, sibling teaching/log, shared OUTLINE/script/reference or parent-record changes. The sole post-content commit is the child work-r1 report. L03's extra lecture-local SOURCES.md is explicitly accepted in its v3.
- Root independently inspected settled critical frames, verified source/correction anchors and reviewed the complete delegated findings. Source crops and regenerated-data claims above are the documented checks, not inferred from lint. All review browsers/servers have been stopped.
- Verdict remains revise. Execute this child's complete plan-v3 on its existing branch, copy this review/plan unchanged and refresh only child living files at the correction push. Return work-r2 with the exact pushed head. Parent stays at f781750171f2b76f57b30e35db03f61e558236ec; no parent checkpoint, integration, PR or merge is authorized.
