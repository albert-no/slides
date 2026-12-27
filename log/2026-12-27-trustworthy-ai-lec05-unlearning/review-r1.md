# Lecture 05 — round-1 review

**Owner-finalized exact-commit review.**

- **Reviewed commit:** `2ccb0e5687890319c97e06eaa0d28b8c5e1853a4`.
- **Content:** `b208a897963ccb202328a7508943a2ebe54de1cd`; **tech ID-only:** `6d29d735999538d64a28a18287dd1e0ec5aa2e1e`.
- **Frozen baseline:** `f781750171f2b76f57b30e35db03f61e558236ec`.
- **Branch/job:** `2026-12-27-trustworthy-ai-lec05-unlearning`.
- **Verdict:** **revise** — seven blocking findings below (F01–F06 and F08). Round **1 of 3**; no integration or PR approval.
- Review order: Albert's requests → primary sources → design rules → frozen plan-v2. Findings concern this exact snapshot, not a working tree.

## What matters
1. Restore essential reading-key and original-diagram and generated-chart text to normal body readability. The source panels remain useful; do not replace or split them merely because a preferred layout differs.
2. Correct S61's result routing and bound S63's interpretation to the measured NEWS Q&A task. Repair two visibly missing mathematical glyphs in the supplement.
3. Make the closing note title match the actual main title, and test actual headings rather than comments.

**Keep:** the motivation-first operational story, incremental operation/reference/method sequence, controlled TOFU introduction, exact selective MUSE/Hu redraws, qualified 2026 example, and concrete stale-retrieval decision. S66a–d adds observations, alternatives and a bounded outcome rather than repeating a closing checklist. There is one brief S68 ending. The 51-frame/80-minute core and 9-frame optional supplement are appropriate targets; no general rewrite is requested.

## Coverage of Albert's requests

“Done” here is request coverage, not blanket approval of every slide. Where a blocker affects fulfillment, the row says “not complete.”

| Comment | Status | Coverage / remaining work |
|---|---|---|
|C01|Not complete|All51 main/51 note/9 tech frames reviewed; F01–F06/F08 remain.|
|C02|Done|Concept-first explanations; formal definitions confined to optional tech and instructor detail.|
|C03|Not complete|Incremental, mostly clean exhibits; essential key/diagram text needs F01/F02 and math rendering F03.|
|C04|Done|Per-note allocations total80.0; package totals12+17+14+18+10+9.|
|C05|Done|Bounded MUSE/Hu2025 and Yoon2026 evidence; no technical paper catalogue.|
|C06|Done|Operational request and concrete retrieval decision serve working students.|
|C07|Not complete|All51 layered notes and primary links present; S63 scope and S68 actual title require F05/F06.|
|C08|Not complete|Retired legal/provider/cost claims stay retired; retained sources verified. F04/F05/F08 address remaining accuracy issues; F07 is a nonblocking locator correction.|
|C09|Done for this child stage|Separate lecture content commit and exact-SHA review; parent owns updates/final PR. Sequential-only restriction superseded by C21.|
|C10|Not applicable|L01-specific; no reopening.|
|C11|Done|Selected contemporary examples and clearly fictional R-17 case; no invented empirical metric.|
|C12|Done|Repeated old checklists retired; final case genuinely advances the argument.|
|C13|Done|One brief S68 summary, no extra closer. Keep this while fixing title parity.|
|C14|Done|Title directly into motivation; no contents/opening-divider wall.|
|C15|Done / historical gate|Initial approval respected; actual L05 release rests on C23 and full v2.|
|C16|Done for this child stage|No backup change in exact teaching diff; preservation/integration audit remains owner-controlled.|
|C17|Not complete|Incremental frames retained; F01/F02 correct shrink-to-fit remnants. Counts are not a compression quota.|
|C18|Not applicable|L02-specific interactive recovery pages; no new L05 tool inferred.|
|C19|Not applicable|L02 binary case; no repetition here.|
|C20|Not applicable / historical gate|L02 approval is not L05 build authority.|
|C21|Done|Child isolated from shared surfaces; parent coordinates three lectures.|
|C22|Done / standing condition|No actual usage/session limit in this audit. Automatic-resume handling remains parent-owned; no review-limit reset.|
|C23|Done|Approved51/80 argument preserved; implementation remains subject to exact-commit review.|

## Blocking findings

All paths below are repository-relative; page numbers refer to the reviewed commit. `[judgment]` labels the interpretation or suggested wording, not an exemption from an explicit rule.

### F01 — Restore essential source-figure reading keys
**Type:** design rule · **Blocking:** yes · **IDs/pages:** main S25/p21, S26/p22, S71/p39, S55b/p44.

- **Where:** `courses/trustworthy-ai/lec05-unlearning.html:25` and the key content at `:691–713`, `:1023`, `:1112`. The same unused key override is copied into `courses/trustworthy-ai/lec05tech.html:25`.
- **Problem:** `.m5-key p` explicitly reduces font size and line height. At1280×720 its essential reading prose renders at20.8px versus normal body24.8px. These are the axes/directions/interpretations students must read, not incidental source tags. A scoped selector is not a DS§1 Priority0 exemption.
- **Fix:** remove the essential-prose reduction and restore normal body rhythm; shorten/reflow the supporting text or move genuinely extra explanation to notes. If a split is actually necessary, give each step a point and reassign the existing time. Keep the correct source panels, axes, scales, shared legends/colorbar and source qualification.
- **Acceptance/reason:** projector-readable keys at the normal body treatment, settled full-size render, no new collision or squeezed essential figure labels. S71's curve comparison must remain identifiable beyond color alone (its distinctive dip/recovery is currently described); preserve the disclosure of coincident lines. The settled S71/S55b panels plus keys are interpretable, so this finding does **not** impose a separate full-width-only or automatic-split requirement.

### F02 — Restore primary diagram/chart labels; simplify the report's redundant framing
**Type:** design rule · **Blocking:** yes · **IDs/pages:** grouped original-label issue; examples and full audit scope below.

- **Where:** `courses/trustworthy-ai/lec05-unlearning.html:77–103` (S05b/p3), `:676–680` (S24/p20), `:1036–1039` (S50/p40), `:1052–1062` (S54a/p41), `:1181–1184` (S66b/p48), `:1198` (S66c/p49); `courses/trustworthy-ai/lec05tech.html:90–102` (tech S03/p3). Other affected primary-label locations are indexed below.
- **Problem:** original diagram bodies—not just secondary tags—use smaller text. Measured at the rendered wrapper scale: S05b's focal “weights unchanged” and S54a's step bodies are22px; many primary box labels are24px; S50's core field values are24px and its decisive conclusion is21px. Normal prose is24.8px. DS§8 explicitly puts primary box labels at body weight; de-emphasis cannot be achieved by shrinking a claim.
- **Generated-chart extension, confirmed at final scale:** main S63/p38 `courses/trustworthy-ai/figs/lec05-unlearning/muse-selected-tradeoff.svg:25–26,30–34` has23px axis meanings and24px model identities; main S54b/p42 `courses/trustworthy-ai/figs/lec05-unlearning/hu-ga-relearning.svg:15,18,21,24` likewise has23px axis meaning and24px state identities at its1080-wide render. The generating labels are in `courses/trustworthy-ai/figs/lec05-unlearning/generate-figures.py:45–62,86–93`. These essential labels need the same repair. Ordinary22px ticks are secondary and excluded from this finding.
- **Fix:** audit the original diagrams throughout both decks and restore their primary labels/conclusions to normal body treatment. The existing generator may change presentation only and regenerate the same two outputs; preserve source-data values,0–1 scales and data-coordinate semantics. Keep truly secondary source tags, ticks and non-crucial annotations distinct; this is **not** a request to enlarge every tag. The fictional case's evidence/status text still has to communicate the observation or decision without relying on the note.
- **S50 [judgment]:** retain one report exhibit. There is no fifth DS “bounded specimen” exception. The final render carries roughly eight body rows across framing/header/fields/conclusion/outer qualifier, and the core fields/conclusion are reduced. Remove redundant outer framing (the exhibit already says illustrative), retain model/version, target, reference, tests/access and the bounded conclusion, and fit the real line/capacity limits at proper size. A concise possible conclusion is “No gap under these tests/access; not a certificate.” Do not require a split solely because the mechanical count is84 words; necessary qualifiers remain.
- **Acceptance/reason:** measure effective label size after scaling and visually inspect the full affected sequence. Primary labels support back-row reading; essential qualifications stay on main. No argument/time change and no extra technical detail.

**Other primary-label audit anchors (same grouped finding):**

| File | ID / reviewed page | Lines |
|---|---|---|
|`courses/trustworthy-ai/lec05-unlearning.html`|S01/p1; S14b/p6; S20/p9; S18/p14|47–48;182–183;261;542|
|same|S69/p16; S21/p17; S27/p23; S28/p24|588–592;607–608;723;739–749|
|same|S29/p25; S32a/p26; S70/p33; S51/p34|767;787;915–916;932–933|
|same|S47a/p36; S47b/p37; S55a/p43; S59/p45|968–972;992–996;1092–1097;1125–1128|
|same|S61/p46; S66a/p47; S66d/p50 essential status explanations|1144–1152;1166;1212|
|`courses/trustworthy-ai/lec05tech.html`|S01/p1; S04/p4; S05a/p5; S06/p7; S10/p8|48–53;120–122;138–140;166–176;190–194|

These anchors identify content to inspect, not a requirement to promote each source/status tag to primary. The clearly primary box bodies and focal conclusions are the floor violations.

### F03 — Repair missing math glyphs and mathematical labels
**Type:** design rule · **Blocking:** yes · **IDs/pages:** tech S03/p3, S04/p4; related label audit S06/p7, S10/p8.

- **Where:** `courses/trustworthy-ai/lec05tech.html:98,122`; related SVG math at `:90–102,120,176,190`.
- **Problem:** the set-difference symbol in `R = D ∖ {x}` and `A(D ∖ {x})` visibly renders as a missing-glyph box. Mathematical expressions are being written into SVG text, contrary to DS§8; zero KaTeX errors does not detect this failure.
- **Fix:** use properly rendered mathematical labels, or plain-word labels linked to the correctly rendered definition, rather than Unicode/ASCII substitutes inside SVG text. Check all affected formal labels, including epsilon/delta and the ascent symbol key. Preserve E14's actual objects, both inequalities, parameter/domain quantifiers, single-record scope and released-object conditions.
- **Acceptance/reason:** no missing or literal fallback symbol in the final render; P and Q refer to the correct releases. The existing equation blocks are already valid exhibits: **do not add a second decorative diagram** merely to satisfy the exhibit rule.

### F04 — Compare the two tested models before assigning outcomes
**Type:** fact · **Blocking:** yes · **ID/page:** main S61/p46.

- **Where:** `courses/trustworthy-ai/lec05-unlearning.html:1141–1152`, especially the independent arrows at`:1148`; matching note at`courses/trustworthy-ai/lec05-unlearning-note.html:596–606`.
- **Problem:** the visible diagram routes “updated model” straight to FAILED and “reference” straight to PASSED. That assigns the outcome by model identity. The intended protocol in its own alt text and note is matched testing followed by a comparison; pass/fail are alternative results of that assessment.
- **Fix [judgment, exhibit realization]:** make both tested-model outputs feed one explicit comparison/assessment, then distinguish the alternative failed/passed interpretations, or use an equivalently unambiguous single exhibit. Preserve declared access, matched control and the asymmetry of evidence. Align alt text and note with the corrected picture; invent no empirical result.
- **Acceptance/reason:** neither model is predetermined to pass/fail. A failed promised test challenges that scoped claim; passing tested conditions is not a certificate, and a lone recovered output is not proof of unequal release distributions.

### F05 — Bound the NEWS result and restore its supported model identity
**Type:** fact · **Blocking:** yes for the overclaim; precise model restoration is part of the same bounded fix · **ID/page:** main S63/p38.

- **Where:** `courses/trustworthy-ai/lec05-unlearning.html:1010–1013`; `courses/trustworthy-ai/lec05-unlearning-note.html:487–499`, especially`:492`.
- **Problem:** “no recall, but no retained usefulness either” and “lost all retained usefulness” extend two measured Q&A-overlap scores to all recall/capabilities. The main says only “7B-parameter model” although the primary source explicitly names the NEWS base model and frozen v2 required it. The report's unsupported-model rationale is therefore not correct.
- **Fix:** identify the selected comparison as **LLaMA-2 7B fine-tuned on NEWS**. Replace the unqualified conclusion with, for example, **“GA scored zero on both tested Q&A-overlap measures.”** Keep the retrained reference rather than the origin as the target. Qualify every note layer to these measured forget/retain Q&A scores. Remove or clearly label the speculative explanation of where a retrained answer came from; the nonzero score alone does not identify its cause.
- **Source/acceptance:** E15 clarifies MUSE §5.1 “Experimental Setup,” PDFp7, and AppendixB.3, PDFp19. E13/Table3 coordinates, scale, source cells and generator data stay **unchanged**. Zero tested overlap is not complete knowledge erasure or loss of every retained capability.

### F06 — Check actual title parity, including the one brief ending
**Type:** unmet request · **Blocking:** yes · **ID/page:** main/note S68/p51; scoped checker.

- **Where:** `courses/trustworthy-ai/lec05-unlearning.html:1219–1222`; `courses/trustworthy-ai/lec05-unlearning-note.html:658–660`; `courses/trustworthy-ai/checks/check-lec05-unlearning.py:69–82`.
- **Problem:** actual main h2 is “Remove a specified contribution; compare with the right reference.” but the note h2 is “Match the Promise to Evidence.” The checker compares the note with an HTML comment and exempts S68 from the actual-title check, so it reports a false pass. Comments are not title authority.
- **Fix [judgment, minimal wording solution]:** keep the brief visible summary, make the note heading (and stale comment) match its actual heading, and validate the real main h1/h2 against the real note h2. Normalize whitespace and intentional line breaks, not semantic differences. No S68 semantic exemption. Do not add a heading/second summary just to preserve the old comment.
- **Acceptance/reason:** all51 actual title pairs match. Demonstrate the checker rejects a temporary S68 note-title mismatch in scratch, then run it on the clean final files. S01's line break is harmless whitespace, not an excuse to skip actual heading comparison.

## Nonblocking corrections

### F07 — Correct the inherited TOFU locator
**Type:** fact · **Blocking:** no · **IDs/pages:** S42/p31 note; S43/p32 main/note.

- **Where:** `courses/trustworthy-ai/lec05-unlearning.html:903`; `courses/trustworthy-ai/lec05-unlearning-note.html:408,420`.
- **Current → correction:** `§4 “Limitations”, pp.8–9` → **`§4 “Discussion”, “Limitations” paragraph, PDF p.9`**. The erroneous locator was inherited from the planner; E16 records the correction without rewriting E03. Keep §2 where it supports the task/reference setup.
- **Reason:** accurate instructor lookup; no change to the displayed claim or benchmark. This alone would not start another round.

## Additional blocking finding

### F08 — Keep “can,” not impossibility, in the retained-fact note
**Type:** fact · **Blocking:** yes · **ID/page:** S69/p16 note.

- **Where:** `courses/trustworthy-ai/lec05-unlearning-note.html:221`.
- **Current → correction:** `it cannot be met by deleting one record when another record supports it` → **`it is not guaranteed by deleting one record when retained data can still support the fact`**.
- **Reason:** agrees with the preceding “can, not must” explanation and E09/E14. This is the central deletion-versus-fact distinction, so the qualification is required; no main-slide change or new theory is needed.

## Verification and source outcomes
- Exact git archive extracted into reviewer-only `audit-r1/snapshot/`. No teaching/shared/tracked files edited. Root handles the independent GitHub/branch/tracked-record audit.
- **Visual first pass:** every main page1–51 and every tech page1–9 rendered and visually inspected at1280×720. Critical main S05b,S24,S25,S26,S63,S71,S50,S54a,S55b,S61,S68 and tech S03,S04,S05a,S05b,S06,S10 were additionally captured after1.85s settling. No clipping/overflow/citation collision found; font/glyph/meaning findings are above. Counter text in the extra direct-activation scratch captures is a reviewer harness artifact; normal sequential navigation was separately checked.
- **All note layers:** all51 Message/Explanation/Details/source layers read, not merely searched. At430px:51 articles,0 horizontal overflows,0 KaTeX errors; document width415px. Source/claim exceptions are listed above.
- **Links/assets:**12 unique primary HTTPS links returnedHTTP200 in bounded checks; referenced local assets load. Existing source-PDF versions in `audit-stage4/` were reused rather than needlessly refetched.
- **Source figures:** all five published crops inspected directly, including shared MUSE key/ordinate and Yoon colorbar. TOFU Fig.1 is correctly a pipeline, not a retrain branch. SISA regions/affected-model annotation agree with Fig.2. Hu15-query scope, Yoon TOFUforget05/model/axes/target-name metric/control distinction and position-paper attribution are correct.
- **Numerical assets:** exact MUSE and Hu values/conversion match E13 and primary source cells; both SVG outputs regenerate byte-identically on repeated runs. No numeric data correction requested; F02 permits presentation-only generator changes followed by fresh deterministic regeneration.
- **Formal content:** the two approximate inequalities, same parameters, domain, single-record scope and guarantee-versus-test distinction are substantively correct. Cached state/earlier releases, scoped convex-model certificate and DP identity-update qualification are retained; no unlearning/DP equivalence overclaim. F03 is a real rendering failure, not a missing theorem.
- **Checks:** shipped `python3 courses/trustworthy-ai/checks/check-lec05-unlearning.py` reports0 failures. Its title-parity false pass is F06; passing lint does not override visual failures. ID/order/count and the80-minute arithmetic independently agree.

## Plan issues and owner decisions
- Accept the overall51/80/9 implementation and source selections. No need to re-open Albert's approved argument.
- Reject the claimed “specimen exception”; accept S50 as one legitimate report exhibit, with readability/density fixed proportionately rather than by raw word-count verdict.
- Reject semantic title mismatch as an expected closer exemption; actual visible title parity is required.
- Restore the explicitly sourced NEWS model and bound the score interpretation (E15). Correct the planner's TOFU locator (E16).
- **Placement clarification [judgment]:** accept the complete formal pair in tech S05a/b with clear main-note S18/S19 pointers, instead of duplicating it inside S19's detail layer. The notes already explain the conditions. This keeps the concept-first note readable without removing formal material; draft v3 makes that placement explicit.
- Completed `plan-v3.md` contains these bounded changes and inherits all unchanged v2 content, ownership and acceptance. Execute only after its owner pointer; return work-r2 at the exact pushed head. No parent integration is authorized.


## Owner verification and release boundary
- The owner independently confirmed the exact remote head through the credentialed GitHub REST API, baseline ancestry and the separate ID-only/content/report sequence. Frozen plan-v1/v2 and the initial request/evidence copies match reviewer originals. Evidence additions for this review are append-only.
- No protected archive, L01/L02, sibling teaching/log, shared OUTLINE/script/reference or parent-record changes. The sole post-content commit is the child work-r1 report. L03's extra lecture-local SOURCES.md is explicitly accepted in its v3.
- Root independently inspected settled critical frames, verified source/correction anchors and reviewed the complete delegated findings. Source crops and regenerated-data claims above are the documented checks, not inferred from lint. All review browsers/servers have been stopped.
- Verdict remains revise. Execute this child's complete plan-v3 on its existing branch, copy this review/plan unchanged and refresh only child living files at the correction push. Return work-r2 with the exact pushed head. Parent stays at f781750171f2b76f57b30e35db03f61e558236ec; no parent checkpoint, integration, PR or merge is authorized.
