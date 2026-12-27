# Lecture 11 — review round 1 of 3

- **Reviewed:** `2df9b72b3008ce31df3d651258119232ee2e6b2b`, remote exact head verified; baseline `f781750171f2b76f57b30e35db03f61e558236ec`.
- **Verdict: revise.** Ten bounded blocking groups, F01–F10. F11 handoff is resolved by owner Appendix A; F12 is nonblocking precision. Next review is round2of3, not a reset.
- 48 main / 48 paired notes / 8 optional tech; 80 minutes. Keep the incremental base-rate reasoning, dated historical evidence, record-versus-truth distinction, and completed fictional editorial decision. The main issues are short-layer overclaims, missing novice definitions, and legibility—not the overall argument.

## Coverage and independent checks

| Requests | Result |
|---|---|
| C01,C02,C03,C06,C07 | Full source/note/design review completed; coherent concept-first engineering argument and three-layer notes. F01–F10 remain before acceptance. |
| C04 | 80.0 minutes; all48 exact ID/title/time pairs and8-tech map verified. |
| C05,C08,C11 | Dated SynthID2024, Liang2023, RAID2024 and C2PA2.2/2025 teaching pins accurately historical; no latest-product claim. F05/F07 narrow attribution. |
| C09,C21,C22,C24 | Separate child commits; independent exact review and parallel lanes; no limit observed. One final parent PR later. |
| C12,C13,C14,C17 | Motivation immediately after title; incremental examples, no opening contents; one brief ending. F10 restores canonical ending treatment. |
| C16 | Original immutable backup/shared/sibling surfaces unchanged. |
| C10,C15,C18–C20,C23 | Earlier lecture-specific scope/approvals, not new L11 requirements; preserved. |

Independent lanes read all48 main, all48 complete note articles, all8 tech, sources and final handoff. All56 frames directly viewed at1280×720; all48 narrow-note descendant geometries checked, header and12 complete430px articles viewed. Root additionally inspected main24/26/32/48 andtech4. No clipping/broken math found. Source-cell arithmetic, source hashes, Liang crop reproduction and official C2PA vector fidelity pass. Three lints,9/9 checker groups and four generated SVG byte reproductions pass. Exact boundary/tech-ID-only/frozen records and16 rendered-file byte checks pass. Root did not independently rerun mutation tests. Cell publisher page was inaccessible; the pinned arXivv3 manuscript is the verified Liang source. No claim of live credential validation, facilities contact or media generation.

Source review uses NIST AI100-4 selected general sections; RAID final ACL2024; Liang arXiv2304.02819v3; dated14May2024 DeepMind announcement; C2PA2.2 functional specification and conformance page. Excluded cryptographic constructions, hardness/undetectability/evasion analyses and protected media remain outside current teaching and this audit.

## Blocking findings — exact reviewed locations

Each fix applies to title/body/key/accessible text and paired note layers where affected. `[judgment]` marks wording/composition owned by slides, not a context-free subagent.

### F01 — Old capture does not disprove today's closure
**Fact; blocking.** Main `courses/trustworthy-ai/lec11-synthetic-media.html`, S87/p45:1355,1359–1370; note `courses/trustworthy-ai/lec11-synthetic-media-note.html`, S87/p45:436–437.

Current “still contradict today's claim” confuses the established caption “Harbor walkway, closed today” with a claim the image was captured today. S88 then confirms today's closure. **Fix [judgment]:** key → “Last year's capture cannot document today's scene. Check today's closure separately.” Make the comparison/alt text about presenting the image as today's photograph. Explanation → “The old capture date rules out presenting this as a photograph taken today. It does not establish whether the walkway is closed today; that operational fact still needs separate confirmation.” Preserve the fictional case and final decision. Reason: teach provenance and current context as distinct questions. E08 and NIST§1 support this; owner narrows the original plan's ambiguous “conflict” wording.

### F02 — Overlap is not both errors at every cutoff
**Fact; blocking.** Note S49/p17:184, same note path.

“so any cutoff produces both false alarms and misses” → **“so no single cutoff perfectly separates these fictional human and generated texts.”** Keep fixed-score cohorts and the two correct cutoff comparisons. Reason: all-positive/all-negative rules have one zero error component; the fixture still has no perfect separation.

### F03 — Unknown probability calibration is not automatic abstention
**Fact; blocking.** `courses/trustworthy-ai/lec11tech.html`, S16/p4:118,131–136; note S18:142,S49:187,S82:303.

**Fix [judgment]:** “Unknown: abstain” → “Unknown: not an 80% probability”; align alt text. Retain the separate lower rule about reporting inconclusive when neither conclusion is supported. Named note Details must distinguish a raw score's evaluated threshold/error-rate use from its unsupported posterior-probability interpretation. No new method or study. Reason: RAID§5.2 itself uses evaluated thresholds without assuming scores are posteriors.

### F04 — Conformance is not a universal necessity chain
**Fact; blocking.** Note S47/p38:374.

“Each level is necessary for the next but does not guarantee it” → **“These answer different questions: a specification or an evaluated product does not by itself show that the record reaches our viewers.”** Keep the three questions. Reason: the conformance program establishes evaluation evidence, not mandatory participation for every functioning publication path. Main S47 already has the correct non-equivalence.

### F05 — Separate measured comparisons from evaluation questions
**Fact; blocking.** Main S79/p24:732,744–759; note S79/p24:247–250.

**Fix [judgment]:** retain Length as an evaluation question, not an attributed study result. Message → “Do not assume the toy rates transfer to the texts you will check; measure relevant deployment groups.” Explanation → “The chips identify evaluation considerations. The cited studies report corpus, generator and domain differences; length is an additional evaluation question here, not a result attributed to those studies.” Main “must match” → “needs deployment validation”, including accessible text. Reason: selected Liang/RAID results do not establish the current four-factor assertion; exact matching is not shown necessary/sufficient. Do not import SynthID's different mechanism's length statement as evidence for these detectors.

### F06 — Define generator roles and variants before the bars
**Unmet audience request; blocking.** Main S80/p27:808,823–824 andS81/p28:840–847; note S80:274–277,S81:283–286.

**Fix [judgment]:** identify RAID as a generated-text-detector evaluation benchmark, Mistral/MPT as generator families, and base versus chat as non-chat versus chat/instruction-adapted variants in this comparison. A compact role explanation before the result and fuller note explanation suffice; no taxonomy slide. RAID§3.4/Table10 supports this wording. Keep exact cells, GPTZero detector role,2024 date, human-FPR target and non-causal caveat; do not invent a training-recipe or causal tuning explanation.

### F07 — Scope the marking example, not every watermark
**Fact; blocking.** Main S09/p10:315–337,S15/p11:342–360; note S10/p5:77,S09/p10:121–122,S15/p11:130–133.

**Fix [judgment]:** label the mechanism “Example: generation-time text marking”; generic note definition → “In this example, the generator adds a signal while creating text.” S15 → “This marking path adds this scheme's signal”; other path → “This scheme's mark not added” / “Origin remains open.” Match accessible descriptions. Reason: NIST§3/§3.1 covers synthetic and non-synthetic marking; the dated SynthID example supports this narrower generation-time case, not a universal definition or guarantee. No new mechanism/construction/evasion detail is requested.

### F08 — Liang row labels remain unreadable at lecture size
**Design rule; blocking.** Main S52b/p26:790–803, image:794; `courses/trustworthy-ai/figs/lec11-synthetic-media/p3-liang-fig1a.png`.

1112×630 source crop appears about830×470; seven detector names/values are approximately16px while the external key is body size. That key does not repeat row identities/values. **Fix [judgment]:** faithful enlarged crop/split and/or body-size row key, preserving all7 rows and both cohorts across the sequence, percentage/lower-is-better meaning,2023 qualification and source integrity. No dropping rows, repainting source labels or notes-only repair. If split, stable child IDs and complete paired notes/time/map update required. Higher raster resolution alone does not fix rendered label size. **S61a passes:** all3 argument-bearing source labels have a body-size external gloss; keep its canonical vector unchanged.

### F09 — Primary diagram labels inherit light weight
**Design rule; blocking.** Both teaching decks. Representative main S09/p10:321–335,S79/p24:737–739,752–754,S63a/p35:1049–1056; tech S17/p7:205–211.

Essential box text (e.g. “Compatible detector”, assumed sensitivity, validation question and outcome meanings) inherits weight300. Existing body-scale size passes, but DS§8 requires bold primary diagram text. **Fix [judgment]:** bold argument-bearing questions/conditions/outcomes/denominators at existing body treatment; preserve semantic color and recheck wraps. Do not indiscriminately bold all prose, secondary ticks/source tags or captured figures.

Affected **primary box/table-label** scope, not an order to restyle every string on each frame:
- Main p/ID:1/S01,2/S04,3/S06,4/S11,5/S10,6/S13,7/S75,8/S76,9/S08,10/S09,11/S15,12/S18,14/S21,15/S39,16/S44,18/S77,20/S50b,22/S51,24/S79,25/S52a,27/S80,29/S58,30/S82,31/S60,33/S61b,34/S62,35/S63a,36/S63b,37/S64,38/S47,39/S83,40/S66,41/S84,42/S71,43/S85,44/S86,46/S88,47/S89.
- Tech:2/S02,3/S15,4/S16,5/S10a,7/S17.

### F10 — Restore canonical main ending
**Design rule; blocking.** Main S73/p48:1433–1435 and localCSS43–44.

Custom closer typography (54.4/32px) replaces canonical closer treatment. **Fix [judgment]:** use the existing canonical closer components, keeping one claim/evidence summary and one subordinate line. Shorten wording or use a semantic two-line break if necessary, not a reduced prose size. Synchronize paired note heading if changed. Reason: Priority0 and the established closer pattern apply even when the reduced text fits.

## F11 — Parent handoff: owner-resolved, not another content blocker
**Unmet handoff request; closed by Appendix A below.** Incorporate that appendix into work-r2 with refreshed final anchors/counts/split mapping. It supersedes conflicting work-r1 details without editing frozen records. Shared integration remains parent-only. Full work-r1 maps otherwise pass.

## F12 — Nonblocking precision, grouped
These do not start another round. Slides may take them while revising.
1. Note S75:97/S82:303 mixed-origin labels → NIST§3.3.1.3, printedp31/PDFp37; S08:115 direct disclosure → §3.3, printedpp29–30/PDFpp35–36; S66:394 label interpretation → §3.3.1.1–4, printedpp30–31/PDFpp36–37. Corresponding main S75:263/S08:308 may align; remove production caveat that locator is unavailable. Claims supported, no new survey.
2. Note S52a:257–259: “ASAP dataset” → “Automated Student Assessment Prize (ASAP) dataset”; Liangv3 PDFp2 Results supplies the expansion. Remove the unavailable-expansion comment. Main may use plain “US school-essay dataset.”
3. `figs/lec11-synthetic-media/SOURCES.md:44`: every fictionalSVG visibly says fictional → accurate distinction: thresholdSVG visibly labels it; base-rateSVGs use descriptions plus visible main captions. No unlabeled empirical claim exists.
4. Tech S17/p7:189–216 and mainS61b/S63b: optional “Simplified workflow outcomes”, cite C2PA2.2§14.3 alongside§15.1–3; these are understandable grouped workflow outcomes, not a verbatim state taxonomy.
5. Note S04:49 “says nothing reliable” → “Appearance alone does not establish who made it or when.” S51:230 → “If ‘1%’ means false positive rate, it refers to the left denominator; ask the report to state its denominator.” [judgment]
6. Note S62:339 optional destination → `lec11tech.html`,S17,p7of8 (refresh if split). Header table:28–34 may add elapsed0–12/12–26/26–50/50–70/70–80, or accurately call it a block budget. Current80min sum passes.

## Appendix A — complete owner handoff correction

Keep work-r1's full48-row main/note map,8-tech map, five section rows, assets, actual titles, ID dispositions and complete leaf replacement471–552 (heading470 preserved; L12starts553), root/index proposals and frozen-plan incorporation, with these explicit corrections:
1. The two retirement paragraphs incorporated from plan-v1 are **712–714**, not711–713. Include both; remove obsolete active rigorous-treatment navigation, leave the separate collection untouched. No active path into excluded material.
2. Leaf `courses/trustworthy-ai/OUTLINE.md:9–11` removes approvedL11 from unrevised baseline;57–60 records Message/Explanation/Details-and-sources for currentL11. Preserve dated historical statements at61–62 as history/current exception rather than falsifying history; merge with accepted sibling metadata once.
3. `courses/trustworthy-ai/backup-governance-note.html:101,112,750` are historical/out-of-current-scope (older numbering/retired topics), not currentL11 prerequisites. Preserve bodies and immutable archive; do not retarget to unrelated newIDs or restore excluded content. Any later expressly authorized notice is metadata only.
4. `talks/261128yonseimath/OUTLINE.md:79–82` combines a current lookup with historical reuse. Preserve dated reuse at frozen`95df062f8f980c686f0ef45974ebd3f626ff79d2`, established in that talk job/evidence. Parent removes the current-L11-prerequisite implication without replacing historical provenance by newS15/S18/S20. Talk bodies and other-course references stay unchanged; no new active excluded-material path.
5. L14Englishnote baseline1195 and Korean1670 are topic-only counterparts, no new page/ID retargeting. Apply acceptedL14 active/historical/archive scope; do not recreate retired clauses or edit additive archives to preserve a ledger row.
6. Replace work-r1's broad numeric semantic ranges with explicit IDs: markingS08,S09,S15,S18,S20,S21,S39,S44; population/generator evaluationS52a,S52b,S80,S81; provenanceS60,S61a,S61b,S62,S63a,S63b,S64,S47,S83. Update S52b descendants if split. Existing5section rows can stand instead of a redundant broad-range line.
7. Work-r2 gives all final main/note/tech anchors and any split/time substitutions; explicit incorporation of frozen complete maps plus deterministic changed rows is acceptable. Child must not apply these shared edits.

## Next gate

Complete plan-v2 is the bounded correction order. Slides owns teaching changes and separate content/record commits; return exact pushed work-r2. Root rechecks changed frames/neighbours, sources affected by wording and record completeness. Parent remains frozen; no childPR/integration/merge authorized.
