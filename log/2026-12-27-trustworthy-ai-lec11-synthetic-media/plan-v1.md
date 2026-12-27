# Lecture 11 — complete owner-approved plan-v1

**Status:** stages1–4 owner-verified. This full work order authorizes the defined implementation under C24. Exact-commit result review remains required; no parent integration, PR or merge is authorized.

## Stage 1 — audience, scope and objectives
- Large job `2026-12-27-trustworthy-ai-lec11-synthetic-media`, exact baseline `f781750171f2b76f57b30e35db03f61e558236ec`, round0of3. Files `courses/trustworthy-ai/lec11-synthetic-media.html`, `lec11-synthetic-media-note.html`, `lec11tech.html`.
- Mixed-background working graduate students, including nontechnical students; concept-first engineering;80minutes, no compulsory activity or coding. Argument: **synthetic-media tools provide different kinds of evidence; read their scope and errors, verify provenance correctly, then decide using context.**
- Objectives: distinguish marking/detection/provenance; interpret error denominators/base rates; separate validation from signer trust and factual truth; complete a responsible editorial decision.
- Cutoff2026-12-27. Bounded sources: NIST2024, RAID2024 untreated generator comparisons, Liang2023 historical population example,2025 C2PA2.2 and conformance program, historical2024 SynthID deployment statement. No latest-model ranking or unsupported2026 market/legal assertion.
- **Safety exclusion is binding:** no cryptanalysis, cryptographic evasion/construction/hardness/undetectability analysis or distribution-distance proof used to advance such an objective. Retire those baseline sections, including active technical companions, rather than moving them into notes. Established signature/credential validation semantics and benign detector statistics remain. No operational watermark removal, forged record, malicious payload, real-person synthetic depiction, extracted protected text, music/audio/video fetching or generation.
- No labelling-law lesson, copyright lesson, model-weight watermarking, compulsory app or live detector. Fictional cases only; source papers' generated passages and transformed essays are not teaching assets.
- Continuity: reuse denominator reasoning as self-contained recall, not a repeat of membership inference. L08 owns adversarial robustness; L10/L13 own user/untrusted-input security; L12 owns full fairness tradeoffs. Population-specific detector testing is one local example, not a second fairness lecture.
- C14: motivation immediately after title, no contents/divider wall. C12/C13: exactly one one/two-line ending.48frames are a target, not a density quota.

## Stage 2 — evidence and visual selections
E01 is inventory only. E02–E11 in evidence.md carry primary URLs/version/locator, exact setups, selected cells and limitations. Read/inspect results are recorded there; reviewer planning-scratch is not tracked-record content.

|Visual|Exact content/readout|Allowed asset|
|---|---|---|
|V1|E08 fixed20-score toy;threshold≥.5 yieldsTP6/8,FP4/12;≥.7 givesTP4/8,FP1/12. Dot strips not fitted empirical density;roles labelled. Change cutoff only.|`figs/lec11-synthetic-media/p3-threshold-toy.svg`|
|V2|E06 Fig1a PDFp6 only,all seven historical detector rows and both original group bars/legend/axes;crop out b–d and caption. Key human-written misclassified%,lower better,91TOEFL versus88US8th-grade;not current causal language effect.|`figs/lec11-synthetic-media/p3-liang-fig1a.png`|
|V3|E05 Table15 PDFp27 GPTZero row,Mistral base28.9/chat95.6,MPT base24.8/chat85.9. Four bars zero-to100;generated-output detection%,target5%humanFPR;2024 snapshot,per-domain calibration. No Table16 or source generated passages.|`figs/lec11-synthetic-media/p3-raid-generator-bars.svg`|
|V4|E03 official2.2 §1.3 Fig1 source vector unchanged,entire manifest with claim signature/claim/assertions;external plain-English key. Canonical figure,not hand-redrawn.|`figs/lec11-synthetic-media/p4-c2pa-manifest.svg`|
|V5A/B|E08 full population and flagged subset counts from fixturesA/B;zero-origin counts,denominators visible;not a measured detector.|`figs/lec11-synthetic-media/p3-base-rate-a.svg`, `p3-base-rate-b.svg`|

Generator inputs are exact E05/E08 cells; no fabricated fitted curve,probability calibration or current vendor claim. **Data provenance (E11 clarification):** `source-data.json` separates published E05 RAID measurements from illustrative E08 fixtures. Only the E08 sections are labelled fictional. The E05 section is labelled published measurement and preserves the final ACL2024 paper URL/version,Table15/PDFp27,four selected GPTZero cells,non-adversarial generated-output cohorts and per-domain target5%human-FPR condition (Table13/PDFp26;corrected procedure locators E10). Do not assign a file-wide fictional label or pool these provenance classes. The independent checker verifies both labels and those provenance fields alongside the numerical invariants. Keep source panels unmodified except cropping; no repainting labels/data. Original diagram/plot primary labels and essential external keys use normal body treatment. Citations disclose cropped/selected/redrawn and historical versions. Scheme mechanics stop at supported-marking path; no algorithm needs implementation.

## Stage 3 — title sequence /80-minute budget
48main/48notes target;optional8tech outside80minutes. This is the full presentation order and time budget,not an opening contents slide. Timing includes explanation and transitions; if frames split,retain80minutes and report mapping.

|Target page|ID|Title|Minutes|Package|
|---|---|---|---|---|
|1|S01|Synthetic Media, Different Evidence|0.5|P1|
|2|S04|A Plausible Image Is Not Enough|1.5|P1|
|3|S06|A Wrong Attribution Changes Decisions|1.5|P1|
|4|S11|Origin Is Not Truth|2|P1|
|5|S10|Three Evidence Routes|2|P1|
|6|S13|The Object Is an Output|1.5|P1|
|7|S75|Mixed Content Complicates Labels|1.5|P1|
|8|S76|Ask What the Evidence Covers|1.5|P1|
|9|S08|A Visible Label Communicates|1.5|P2|
|10|S09|An Embedded Signal Needs a Reader|2|P2|
|11|S15|Generation Is the Marking Opportunity|1.5|P2|
|12|S18|Detection Returns Evidence|2|P2|
|13|S20|A Cutoff Changes Mistakes|2|P2|
|14|S21|More Text Is Not Every Answer|1.5|P2|
|15|S39|SynthID Entered Gemini in2024|1.5|P2|
|16|S44|No Mark Does Not Mean Human|2|P2|
|17|S49|Scores Overlap|1.5|P3|
|18|S77|False Alarms Use Human Denominators|1.5|P3|
|19|S50a|Start With the Population|2|P3|
|20|S50b|Apply Two Different Rates|1.5|P3|
|21|S50c|Most Flags Are Human Here|2|P3|
|22|S51|One Percent Is Not One Percent|2|P3|
|23|S78|Change Prevalence, Keep Rates|2|P3|
|24|S79|Deployment Rates Need Evidence|1.5|P3|
|25|S52a|Compare Relevant Human Writers|2|P3|
|26|S52b|False Alarms Differed Across These Corpora|2|P3|
|27|S80|RAID Tests Generator Variation|1.5|P3|
|28|S81|Generator Choice Changed Detection Here|2|P3|
|29|S58|A Flag Is a Lead|1|P3|
|30|S82|An Inconclusive Result Can Be Honest|1.5|P3|
|31|S60|Record History Before Guessing|1.5|P4|
|32|S61a|A Manifest Groups Assertions|2|P4|
|33|S61b|Validation Checks the Record|1.5|P4|
|34|S62|Edits Can Add Recorded Steps|2|P4|
|35|S63a|Valid Is Not Trusted Automatically|1.5|P4|
|36|S63b|Missing Is Not Invalid|1.5|P4|
|37|S64|Preservation Is a Workflow Property|1.5|P4|
|38|S47|A Standard Is Not a Deployment|1.5|P4|
|39|S83|Conformance Adds Implementation Evidence|2|P4|
|40|S66|Labels Should State Their Claim|1.5|P4|
|41|S84|Keep the Evidence With the Decision|1.5|P4|
|42|S71|Decide Which Fact Must Be Current|2|P4|
|43|S85|The First Flag Was Inconclusive|2|P5|
|44|S86|Request the Original and Context|1.5|P5|
|45|S87|The Date Changes the Story|1.5|P5|
|46|S88|Verify the Operational Fact|2|P5|
|47|S89|Publish the Supported Claim|2|P5|
|48|S73|Match the Claim to the Evidence|1|P5|

Block totals P1=12,P2=14,P3=24,P4=20,P5=10; total80.0.

## Request-coverage table

C01–C24 retain their verbatim text in `requests.md`. Grouped rows below record coverage, not new instructions. Baseline page/title/ID references use the frozen74/74/14 files; target IDs and packages use the stage3 sequence. Topic retirement is explicit in the full disposition map, with immutable originals preserved.

|Comment|Baseline page/title → target IDs|Package / resolution|
|---|---|---|
|C01|All74main/notes and14tech frames → complete maps/specs|P1–P6: full course-note review scope for this lecture,not main-only editing|
|C02,C06|Old90-minute undergraduate framing → S01/S76 and all layered notes|P1–P6: mixed-background working graduate audience;self-contained high-level engineering|
|C03|Oldp14–47 watermark mechanics/robustness and heavy tech → S09/S15/S18/S20;benign optional rates|P2/P3/P6: reduce technical/text density while retaining coverage,error denominators and functional validation|
|C04|Old90-minute note clock →48target main frames and paired notes|P1–P6:12+14+24+20+10=80minutes;8optional tech frames add0core minutes|
|C05,C08,C11|Oldp39–47 deployment,p65–68 legal/vendor assertions → S39/S47/S83;oldp52 → S52a/b;new S80/S81|P2–P4: verified dated2024deployment/2025program and bounded historical studies;retire unverified current claims,not invent a2026ranking|
|C07|Every baseline note article → every retained/split/new mainID|P1–P6: actual heading/order parity;Message→Explanation→Details with exact primary links,scope and optional tech destinations|
|C09|Lecture-level branch/content commit → exact-SHA work report|P6/root: separate lecture commit and brief owner reporting;sequential-only constraint superseded byC21/C24;one coordinated final PR|
|C10|L01 motivational-overview requirement|Not an additional L11 scope request;L11 independently opens with motivation underC14|
|C12,C13|Oldp69–74 synthesis/checklist/takeaways/second closer → S85–S89 completed case,S73 sole ending|P5: one chronological observation-to-decision case and one one/two-line summary;no repeated global recap|
|C14|Oldp2Contents/S03opening divider → S04motivation immediately after S01title|P1: retire opening agenda/divider wall;blocks are planning groups,not extra section slides|
|C15|Prior course stages1–3 approval withC10–C14|Do not repeat that approval;C24 controls remaining-course autonomy and owner release|
|C16|All74main/74note/14tech originals|P6/root: preserve immutable `backup/2026-12-27-trustworthy-ai/lec11-synthetic-media.html`, `lec11-synthetic-media-note.html` and `lec11tech.html` in that same directory;no archive overwrite,shared-asset deletion or silent historical rewrite|
|C17|Oldcompact p50base-rate/p52population/p61manifest/p63deployment frames → S50a/b/c,S52a/b,S61a/b,S63a/b|P3/P4: incremental frames;count is target,not density cap;readability splits keep total80minutes|
|C18,C19,C20|L02 randomized-response interaction/binary-case request and approval|No L11 app,interactive watermark/detector,compulsory activity or additional approval inferred|
|C21|Parallel lecture planning/implementation amendment|P1–P6/root: isolated child files/packages;parent-only shared surfaces and exact reviews remain|
|C22|Automatic continuation after genuine service limits|Root lifecycle: checkpoint actual action/head/reset if supplied;never invent a reset or waive review|
|C23|L03–L05 batch approval|No L11-specific implementation approval inferred;C24 removes routine outline stop|
|C24|All remaining lecture workstreams without further Albert outline approval|Full four-stage plan verified/released by root;only root changes lifecycle state;no merge or final-PR authority transferred|

## Stage 4 — main/note specifications
**Must:** each point,exhibit meaning,data,scope,source,note/tech destination and acceptance below. **Prefer [judgment]:** titles/component suggestions. **Slides decides:** compliant visual arrangement,faithful cropping and pacing-preserving splits. Changes to argument,required content,facts,scope or total time return to owner.

Every paired article uses actual main title/stableID/order. Message carries the point and essential qualifications; Explanation teaches the row's exhibit and the note instruction below; Details provides exact E-entry URL/locator/setup/limitations and the named optional tech reference. No stale stronger conclusion may survive in any layer/alt/caption. Main qualifiers cannot be moved off the slide. Timing and elapsed totals follow the table. “none” means paired note holds details,not an unwritten tech destination.

### S01 · target p1 · 0.5 min · P1
- **Prefer title:** Synthetic Media, Different Evidence
- **Must point/main:** Origin claims need evidence, not visual confidence.
- **Must exhibit/readout:** One fictional incoming-image card with three unanswered fields:origin,record,context.
- **Evidence:** E02 E08. **Layered note obligation:** Frame content verification for working students; no agenda wall. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** title-slide; slides decides compliant alternative.
- **Acceptance:** No source photo, real person or false current event.

### S04 · target p2 · 1.5 min · P1
- **Prefer title:** A Plausible Image Is Not Enough
- **Must point/main:** Appearance alone does not establish where or when content originated.
- **Must exhibit/readout:** Fictional harbor notice represented by an original silent icon, caption “closed today” as fictional claim.
- **Evidence:** E02 E08. **Layered note obligation:** Separate plausibility from evidence; never present invented scene as real. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** Explicit fictional label and no realism-as-proof assertion.

### S06 · target p3 · 1.5 min · P1
- **Prefer title:** A Wrong Attribution Changes Decisions
- **Must point/main:** Both believing a false item and wrongly accusing an author cause harm.
- **Must exhibit/readout:** One decision fork:publish warning / investigate source; name consequence without statistics.
- **Evidence:** E02 E08. **Layered note obligation:** Explain false acceptance and false accusation, not a sensational case montage. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** Risks tied to a concrete workflow.

### S11 · target p4 · 2 min · P1
- **Prefer title:** Origin Is Not Truth
- **Must point/main:** How an asset was made and whether its message is true are different questions.
- **Must exhibit/readout:** Two-axis conceptual matrix:generated/human-produced and true/misleading, four fictional descriptions.
- **Evidence:** E02 E03. **Layered note obligation:** Explain authentic old image with false current caption; avoid automatic authenticity verdict. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** All four combinations possible; not a measured table.

### S10 · target p5 · 2 min · P1
- **Prefer title:** Three Evidence Routes
- **Must point/main:** Marking, statistical inference and recorded provenance answer different questions.
- **Must exhibit/readout:** Three labelled routes to one content item:embedded signal / detector score / signed record.
- **Evidence:** E02 E03. **Layered note obligation:** Define watermark,post-hoc detector and provenance in ordinary words. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** No route labelled perfect or interchangeable.

### S13 · target p6 · 1.5 min · P1
- **Prefer title:** The Object Is an Output
- **Must point/main:** This lecture checks content, not ownership of model weights.
- **Must exhibit/readout:** Lifecycle diagram:creation→editing→distribution→decision, focus on asset record.
- **Evidence:** E02. **Layered note obligation:** Clarify excludes model-watermark ownership,copyright and legal compliance advice. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** Output versus model distinction explicit.

### S75 · target p7 · 1.5 min · P1
- **Prefer title:** Mixed Content Complicates Labels
- **Must point/main:** One asset can combine human and generated contributions.
- **Must exhibit/readout:** Fictional document with human draft and AI-edited illustration labelled by region, no source text.
- **Evidence:** E02. **Layered note obligation:** Explain why whole-document binary label may discard distinctions. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** No detector claimed to locate all contributions.

### S76 · target p8 · 1.5 min · P1
- **Prefer title:** Ask What the Evidence Covers
- **Must point/main:** A result applies to a claim, scope and uncertainty.
- **Must exhibit/readout:** One completed claim card:compatible-mark detected / supported generator / statistical error possible.
- **Evidence:** E02 E07. **Layered note obligation:** Define evidence scope before each route is taught; do not start a repeated checklist ritual. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** Concrete card, no authoring placeholder.

### S08 · target p9 · 1.5 min · P2
- **Prefer title:** A Visible Label Communicates
- **Must point/main:** A visible label is a disclosure people can see, not proof by itself.
- **Must exhibit/readout:** Fictional “AI-edited illustration” badge beside an original icon; no vendor logo or music.
- **Evidence:** E02. **Layered note obligation:** Explain human-facing disclosure versus backend evidence. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** No label-implies-verified leap.

### S09 · target p10 · 2 min · P2
- **Prefer title:** An Embedded Signal Needs a Reader
- **Must point/main:** A watermark records information in content for a compatible detector.
- **Must exhibit/readout:** Generation→marked output→compatible reader; arrows identify content and detector output only.
- **Evidence:** E02 E07. **Layered note obligation:** Mechanism at system level; no keys, sampling recipe, security proof or evasion. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** No generic detector assumed to read every scheme.

### S15 · target p11 · 1.5 min · P2
- **Prefer title:** Generation Is the Marking Opportunity
- **Must point/main:** Generation-time marking requires the marking process to be in that path.
- **Must exhibit/readout:** Two producer paths:participating marked generator / other source; only first guaranteed to attempt marking.
- **Evidence:** E02 E07. **Layered note obligation:** Explain coverage rather than cryptographic construction. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** No mark absent therefore human inference.

### S18 · target p12 · 2 min · P2
- **Prefer title:** Detection Returns Evidence
- **Must point/main:** A mark detector returns a scoped result, not a universal authorship verdict.
- **Must exhibit/readout:** Three output states:detected/not detected/inconclusive, each bound to supported scheme.
- **Evidence:** E02 E07. **Layered note obligation:** State detector errors and coverage; no production probability invented. Message→Explanation→Details/source URLs applies.
- **Tech:** tech S16. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** Unknown and negative remain different.

### S20 · target p13 · 2 min · P2
- **Prefer title:** A Cutoff Changes Mistakes
- **Must point/main:** A threshold trades detections against false alarms on the same scores.
- **Must exhibit/readout:** V1 toy20-score strip at.5 then.7; scores fixed, rule≥, visible counts.
- **Evidence:** E08. **Layered note obligation:** Teach threshold by moving only cutoff; source is fictional, not watermark test statistic. Message→Explanation→Details/source URLs applies.
- **Tech:** tech S15. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** At.5 FP4/12,TP6/8;at.7 FP1/12,TP4/8.

### S21 · target p14 · 1.5 min · P2
- **Prefer title:** More Text Is Not Every Answer
- **Must point/main:** Detection evidence depends on supported content conditions, including amount and type.
- **Must exhibit/readout:** Scope card with short factual answer versus longer free-form output; no empirical curves.
- **Evidence:** E02 E07. **Layered note obligation:** Vendor says longer/diverse text suits its approach; no universal length guarantee. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** No invented minimum length,success rate or mathematical growth law.

### S39 · target p15 · 1.5 min · P2
- **Prefer title:** SynthID Entered Gemini in2024
- **Must point/main:** Provider deployment is evidence of use, not universal coverage.
- **Must exhibit/readout:** Dated historical deployment card14May2024,provider statement,marked path only.
- **Evidence:** E07. **Layered note obligation:** Use exact historical announcement; no claim about current all-vendor coverage. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** Date/provider status and limited scope visible.

### S44 · target p16 · 2 min · P2
- **Prefer title:** No Mark Does Not Mean Human
- **Must point/main:** Failure to detect a supported mark does not identify human authorship.
- **Must exhibit/readout:** Decision tree leaves unsupported/not-detected cases unresolved.
- **Evidence:** E02 E07. **Layered note obligation:** No watermark-removal methods; absence can reflect coverage or uncertain detection. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** No evasion construction,negative-to-human shortcut or universal guarantee.

### S49 · target p17 · 1.5 min · P3
- **Prefer title:** Scores Overlap
- **Must point/main:** A statistical detector can assign overlapping scores to human and generated texts.
- **Must exhibit/readout:** V1 toy20-score strip with known source labels; no natural text passages.
- **Evidence:** E05 E08. **Layered note obligation:** Define post-hoc detector and score direction; note arbitrary score not calibrated probability. Message→Explanation→Details/source URLs applies.
- **Tech:** tech S16. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** Same score fixture as S20; no normal-curve empirical pretence.

### S77 · target p18 · 1.5 min · P3
- **Prefer title:** False Alarms Use Human Denominators
- **Must point/main:** A false-positive rate counts human texts flagged among human texts.
- **Must exhibit/readout:** Twelve toy human scores, four flagged at.5; explicitly small illustrative sample.
- **Evidence:** E08. **Layered note obligation:** Recall denominator reasoning self-contained; no full MIA lecture. Message→Explanation→Details/source URLs applies.
- **Tech:** tech S15. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** 4/12 not4/20;term spelled out.

### S50a · target p19 · 2 min · P3
- **Prefer title:** Start With the Population
- **Must point/main:** The prevalence of generated content changes how many flags to expect.
- **Must exhibit/readout:** FixtureA10000 documents split100 generated/9900 human.
- **Evidence:** E08. **Layered note obligation:** Assumed1% prevalence,not estimated deployment fact; explain why supplied prior matters. Message→Explanation→Details/source URLs applies.
- **Tech:** tech S10a. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** Population totals and provenance label explicit.

### S50b · target p20 · 1.5 min · P3
- **Prefer title:** Apply Two Different Rates
- **Must point/main:** Sensitivity and false-positive rate apply to different groups.
- **Must exhibit/readout:** FixtureA branches80/100 generated flagged and99/9900 human flagged.
- **Evidence:** E08. **Layered note obligation:** 80% sensitivity and1%FPR are hypothetical; don't multiply one rate into wrong group. Message→Explanation→Details/source URLs applies.
- **Tech:** tech S10a. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** 80+20=100 and99+9801=9900.

### S50c · target p21 · 2 min · P3
- **Prefer title:** Most Flags Are Human Here
- **Must point/main:** In this fictional rare-source setting,99 of179 flags are false positives.
- **Must exhibit/readout:** Flagged-only bars80 true/99 false; denominator179 visible.
- **Evidence:** E08. **Layered note obligation:** Explain55.3% human among flags,not99% or1%;no real-system accusation. Message→Explanation→Details/source URLs applies.
- **Tech:** tech S10b. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** Precision80/179≈44.7%;rounding labelled.

### S51 · target p22 · 2 min · P3
- **Prefer title:** One Percent Is Not One Percent
- **Must point/main:** False-positive rate and false-discovery share condition on different groups.
- **Must exhibit/readout:** Two fraction exhibits99/9900 versus99/179 with denominator names.
- **Evidence:** E08. **Layered note obligation:** Both use same false-positive numerator; small formal conditional notation only tech. Message→Explanation→Details/source URLs applies.
- **Tech:** tech S02 (denominator motivation),tech S10b (formal conditional formula). **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** No posterior interpretation of nominal FPR.

### S78 · target p23 · 2 min · P3
- **Prefer title:** Change Prevalence, Keep Rates
- **Must point/main:** The same assumed test rates imply different flag reliability in a different population.
- **Must exhibit/readout:** FixtureB2000 generated/8000 human;1600TP/80FP;1680 total flags.
- **Evidence:** E08. **Layered note obligation:** Keep assumed80%/1%;changed20% prevalence alone yields95.2%precision. Message→Explanation→Details/source URLs applies.
- **Tech:** tech S10b. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** All four categories sum10000;not a test improvement.

### S79 · target p24 · 1.5 min · P3
- **Prefer title:** Deployment Rates Need Evidence
- **Must point/main:** The toy calculation is useful only if its rates fit the deployment population.
- **Must exhibit/readout:** Case-to-deployment gap diagram:language,length,generator and domain boundary.
- **Evidence:** E05 E06 E08. **Layered note obligation:** Warn that maintaining sensitivity/FPR is an assumption; do not infer base rate from score. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** No numeric toy value becomes a vendor claim.

### S52a · target p25 · 2 min · P3
- **Prefer title:** Compare Relevant Human Writers
- **Must point/main:** The2023 study tested two different human-essay corpora.
- **Must exhibit/readout:** Setup card:91TOEFL versus88US8th-grade essays,seven historical detectors.
- **Evidence:** E06. **Layered note obligation:** Explain group/source/age differences and why not a randomized language experiment. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** Study conditions before result;TOEFL expanded.

### S52b · target p26 · 2 min · P3
- **Prefer title:** False Alarms Differed Across These Corpora
- **Must point/main:** These historical detectors flagged the TOEFL corpus more often.
- **Must exhibit/readout:** V2 Fig1a only;human-text false-positive percentage axis,maroon/gray group key.
- **Evidence:** E06. **Layered note obligation:** Read axis first,then comparison;keep old vendor versions contextualized. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** cols; slides decides compliant alternative.
- **Acceptance:** No current universal bias claim or causal nativeness conclusion.

### S80 · target p27 · 1.5 min · P3
- **Prefer title:** RAID Tests Generator Variation
- **Must point/main:** Detector evaluation should vary generators under stated false-alarm conditions.
- **Must exhibit/readout:** ACL2024 method card:non-adversarial outputs,Mistral/MPT base/chat,one historical GPTZero snapshot,target5%humanFPR.
- **Evidence:** E05. **Layered note obligation:** Explain per-domain thresholds and aggregated detection recall,not overall accuracy. Use E10's corrected final-paper locators:AppendixC “Per-Domain Threshold Tuning,” PDFpp15–16;AppendixF.2 “Thresholds,” PDFp23;never copy the superseded E05 F.11 locator. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** No attack examples,prompts or copyrighted outputs.

### S81 · target p28 · 2 min · P3
- **Prefer title:** Generator Choice Changed Detection Here
- **Must point/main:** The selected2024 GPTZero scores differ sharply across base/chat outputs.
- **Must exhibit/readout:** V3 barsMistral28.9/95.6,MPT24.8/85.9;0–100generated-text detection%,target5%humanFPR.
- **Evidence:** E05. **Layered note obligation:** Exact Table15 cells;not causal proof,not current product ranking. Table15 PDFp27 and Table13 PDFp26 remain correct;E10 corrects the calibration-procedure locator,not these values. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** cols; slides decides compliant alternative.
- **Acceptance:** Four source cells,base/chat labels and denominator readable.

### S58 · target p29 · 1 min · P3
- **Prefer title:** A Flag Is a Lead
- **Must point/main:** A statistical flag supports investigation,not an automatic accusation.
- **Must exhibit/readout:** Fictional editorial workflow:flag→review original/source/context→decision.
- **Evidence:** E02 E05 E06. **Layered note obligation:** Explain high-stakes false accusations without declaring every detector useless. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** Human review is a decision process,not magic certainty.

### S82 · target p30 · 1.5 min · P3
- **Prefer title:** An Inconclusive Result Can Be Honest
- **Must point/main:** Limited evidence may justify abstention rather than a forced origin label.
- **Must exhibit/readout:** Three outcome branches:enough supporting evidence / contrary evidence / unresolved.
- **Evidence:** E02 E08. **Layered note obligation:** Define abstention as bounded reporting,not evidence of human origin. Message→Explanation→Details/source URLs applies.
- **Tech:** tech S16. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** No forced binary verdict on unsupported content.

### S60 · target p31 · 1.5 min · P4
- **Prefer title:** Record History Before Guessing
- **Must point/main:** Provenance records make specific origin/edit assertions available to inspect.
- **Must exhibit/readout:** Fictional asset→creation record→editor record→reader,records alongside content.
- **Evidence:** E02 E03. **Layered note obligation:** Distinguish recorded history from post-hoc statistical classification. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** No inference that history is exhaustive.

### S61a · target p32 · 2 min · P4
- **Prefer title:** A Manifest Groups Assertions
- **Must point/main:** C2PA packages assertions,claim and claim signature associated with an asset.
- **Must exhibit/readout:** V4 official2.2Fig1 unchanged;external key in same reading order identifies all three parts.
- **Evidence:** E03. **Layered note obligation:** Explain a manifest without algorithms/keys/hardness;Coalition for Content Provenance and Authenticity expanded. Message→Explanation→Details/source URLs applies.
- **Tech:** tech S17. **Prefer component:** cols; slides decides compliant alternative.
- **Acceptance:** Source vector readable,not a hand-redrawn replacement.

### S61b · target p33 · 1.5 min · P4
- **Prefer title:** Validation Checks the Record
- **Must point/main:** Established verification checks whether record and asset satisfy the stated validation rules.
- **Must exhibit/readout:** Functional validator diagram inputs asset+record+trust policy;outputs statuses.
- **Evidence:** E03. **Layered note obligation:** Explain signature/credential checks as existing-library functions,not cryptographic proof or weakness research. Message→Explanation→Details/source URLs applies.
- **Tech:** tech S17. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** No algorithm construction or validity→truth conclusion.

### S62 · target p34 · 2 min · P4
- **Prefer title:** Edits Can Add Recorded Steps
- **Must point/main:** A participating editor can record a new asset and its ingredients/history.
- **Must exhibit/readout:** Fictional original→crop→published version,each linked record;missing earlier record marked unknown.
- **Evidence:** E03. **Layered note obligation:** Not every edit automatically records itself;ingredients require available data for full verification. Message→Explanation→Details/source URLs applies.
- **Tech:** tech S17. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** No “each edit always adds” overclaim.

### S63a · target p35 · 1.5 min · P4
- **Prefer title:** Valid Is Not Trusted Automatically
- **Must point/main:** Validation and trust-policy acceptance are separate decisions.
- **Must exhibit/readout:** Two gates:record validation / accepted signer policy,then evidence display.
- **Evidence:** E03. **Layered note obligation:** Explain signer identity may name implementation;do not promise human identity or honesty. Message→Explanation→Details/source URLs applies.
- **Tech:** tech S17. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** No invalid state labelled fake and no blind badge trust.

### S63b · target p36 · 1.5 min · P4
- **Prefer title:** Missing Is Not Invalid
- **Must point/main:** A record not available differs from one that fails validation.
- **Must exhibit/readout:** Three status cards:valid under policy / unavailable / validation failed.
- **Evidence:** E03. **Layered note obligation:** Explain what each status permits a viewer to conclude;no origin verdict beyond evidence. Message→Explanation→Details/source URLs applies.
- **Tech:** tech S17. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** Missing record does not become forged or synthetic.

### S64 · target p37 · 1.5 min · P4
- **Prefer title:** Preservation Is a Workflow Property
- **Must point/main:** Availability at the viewer depends on what the publication path preserves.
- **Must exhibit/readout:** Original file with record→platform rendition→viewer;record availability explicitly checked,not assumed.
- **Evidence:** E02 E03. **Layered note obligation:** No metadata-stripping/evasion recipe or recovery algorithm;discuss retaining originals responsibly. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** Support,default use and preservation remain distinct.

### S47 · target p38 · 1.5 min · P4
- **Prefer title:** A Standard Is Not a Deployment
- **Must point/main:** A specification,conforming product and working pipeline are different levels.
- **Must exhibit/readout:** Three labelled layers with a separate evidence question for each.
- **Evidence:** E03 E04. **Layered note obligation:** Teach difference using standards body's2025 program,not live product counts. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** No universal-adoption or automatic-preservation claim.

### S83 · target p39 · 2 min · P4
- **Prefer title:** Conformance Adds Implementation Evidence
- **Must point/main:** C2PA's2025 program evaluates implementations rather than the truth of scenes.
- **Must exhibit/readout:** Dated2025 program card→conforming-product list→specific file validation,distinct objects.
- **Evidence:** E04. **Layered note obligation:** State historical program opening,source snapshot;do not call pinned2.2 latest. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** Program status not a factual-content certificate.

### S66 · target p40 · 1.5 min · P4
- **Prefer title:** Labels Should State Their Claim
- **Must point/main:** A useful disclosure says what was verified or asserted.
- **Must exhibit/readout:** Fictional UI“record validated;capture date shown”versus bare“authentic”,bounded statement emphasized.
- **Evidence:** E02 E03. **Layered note obligation:** Explain label ambiguity and source context;no new legal compliance claim. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** Wording does not overstate evidence.

### S84 · target p41 · 1.5 min · P4
- **Prefer title:** Keep the Evidence With the Decision
- **Must point/main:** Retaining the supplied file, validation result and decision record makes an editorial conclusion auditable.
- **Must exhibit/readout:** Qualitative workflow with three separately labelled objects:received original / validation result under stated policy / editorial decision and reason. This is an engineering recommendation, not a guarantee of truth or a claim of complete history.
- **Evidence:** E02 E03 E08. **Layered note obligation:** Distinguish preserving available evidence from proving the depicted event; no new retention-law requirement, forensic procedure, credential construction or cryptographic weakness claim. Do not reveal the harbor image's later date finding here. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** Conceptual labels and bounded recommendation;no invented validation or date result before the case.

### S71 · target p42 · 2 min · P4
- **Prefer title:** Decide Which Fact Must Be Current
- **Must point/main:** The harbor notice needs evidence about today's access status, not only the image's origin.
- **Must exhibit/readout:** Completed fictional decision question:“Should the workplace publish a closure notice today?” Two evidence needs:origin/context of the received image;current facilities status. Both remain unresolved at this point.
- **Evidence:** E08. **Layered note obligation:** Set the operational question before the intake-to-decision sequence. Do not reveal record validity or capture date yet;S85–S89 introduce observations in chronological order. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** This adds the decision's evidence requirements,not a recap or premature case resolution.

### S85 · target p43 · 2 min · P5
- **Prefer title:** The First Flag Was Inconclusive
- **Must point/main:** A detector flag plus absent credentials does not establish synthesis.
- **Must exhibit/readout:** Completed fictional intake record:flagged;no available record;no publication decision yet.
- **Evidence:** E08. **Layered note obligation:** Explain both observations and why they do not combine into certainty. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** No invented calibrated probability or real media.

### S86 · target p44 · 1.5 min · P5
- **Prefer title:** Request the Original and Context
- **Must point/main:** An original file and source context can change the available evidence.
- **Must exhibit/readout:** New observation:sender supplies original;record validates under organization's policy.
- **Evidence:** E03 E08. **Layered note obligation:** Explain this is a fictional existing-validator result,not a cryptographic demo. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** Record result alone does not approve caption.

### S87 · target p45 · 1.5 min · P5
- **Prefer title:** The Date Changes the Story
- **Must point/main:** The provided record supports last year's capture,not today's closure.
- **Must exhibit/readout:** Date comparison:claimed today / recorded last year;no fabricated real date.
- **Evidence:** E08. **Layered note obligation:** Explain conflict between scene provenance and proposed news claim. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** Observation→reason displayed,not hidden in note.

### S88 · target p46 · 2 min · P5
- **Prefer title:** Verify the Operational Fact
- **Must point/main:** The communications decision needs current facilities confirmation.
- **Must exhibit/readout:** Completed fictional confirmation from “facilities coordinator (fictional)”:the walkway is closed today. The old image remains withheld;this role label is the named contact in the case,no personal name or external call is required.
- **Evidence:** E08. **Layered note obligation:** Separate confirmation of closure from origin proof of image;no external call performed. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** No user account contact or real-world action implied.

### S89 · target p47 · 2 min · P5
- **Prefer title:** Publish the Supported Claim
- **Must point/main:** A bounded text notice fits the evidence better than the miscontextualized image.
- **Must exhibit/readout:** Completed decision:publish confirmed text notice;do not present old image as today;retain review record.
- **Evidence:** E08. **Layered note obligation:** Explain useful outcome,remaining uncertainty and evidence custody;not a universal checklist. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** diagram-flow; slides decides compliant alternative.
- **Acceptance:** Actual decision based on observations;no authoring placeholder.

### S73 · target p48 · 1 min · P5
- **Prefer title:** Match the Claim to the Evidence
- **Must point/main:** Origin signals guide verification;they do not replace it.
- **Must exhibit/readout:** One/two-line ending:“Verify the record. Check the context before acting.”
- **Evidence:** E02 E03. **Layered note obligation:** Short Message/Details only as appropriate;no repeated recap or second closer. Message→Explanation→Details/source URLs applies.
- **Tech:** none. **Prefer component:** end-slide; slides decides compliant alternative.
- **Acceptance:** Actual main/note heading parity and sole ending.

## Optional tech full contract
Slides first assigns baseline tech p1–14 stable IDs S01–S14 in a separate ID-only commit and reportsSHA. After that preserve IDs,split S10→S10a/S10b;new IDs S15–S17 are next free. All8target frames are optional,zero main time. Expanded explanations/URLs land in the named main-note Details,while tech remains self-contained. Every formal equation is itself an exhibit.

|ID / oldp→targetp|Title / point|Required exhibit and acceptance|Evidence / note destination|Component,time|
|---|---|---|---|---|
|S01 / 1→1|Lecture 11 · Technical Supplement: Only benign detector statistics and validation semantics.|A three-topic title exhibit,not a cryptographic supplement. All assumptions/math glyphs checked.|E02 E03 E08;main note S01|math-block for formulas,diagram-flow otherwise(prefer);0core/optional|
|S02 / 2→2|When the Denominator Matters: The same99false flags give different rates when the denominator changes.|FixtureA motivation only:99false flags among9900human texts =1%FPR;the same99among179flags ≈55.3%false-discovery share. Label both conditioning groups and the fictional fixture;no three-topic scope/contents card. All assumptions/math glyphs checked.|E08;main note S51|math-block for formulas,diagram-flow otherwise(prefer);0core/optional|
|S15 / new→3|Two Conditional Error Rates: Sensitivity conditions on generated items;FPR conditions on human items.|One confusion table from the20-score toy,then definitions;split rather than crowd. All assumptions/math glyphs checked.|E08;main note S20 S77|math-block for formulas,diagram-flow otherwise(prefer);0core/optional|
|S16 / new→4|A Score Is Not a Posterior: An arbitrary score requires calibration before a probability interpretation.|Toy score.8 versus separate calibration question;abstention defined without invented rate. All assumptions/math glyphs checked.|E05 E08;main note S18 S49 S82|math-block for formulas,diagram-flow otherwise(prefer);0core/optional|
|S10a / 10→5|Count Both Flag Sources: Total flags = prevalence-weighted true positives plus false positives.|FixtureA four cells80,20,99,9801;explicit group sizes;source percentages hypothetical. All assumptions/math glyphs checked.|E08;main note S50a S50b|math-block for formulas,diagram-flow otherwise(prefer);0core/optional|
|S10b / 10→6|Bayes Uses the Population: Precision = sensitivity×prevalence / [sensitivity×prevalence+FPR×(1−prevalence)].|Formula and one substitution at a time;A44.7%,B95.2%;never turn nominalFPR into posterior. All assumptions/math glyphs checked.|E08;main note S50c S51 S78|math-block for formulas,diagram-flow otherwise(prefer);0core/optional|
|S17 / new→7|Validation States Are Not Truth Labels: Established validation status,trust policy and factual context are separate.|Three-state functional table:valid/unavailable/failed;no cryptographic equations or research. All assumptions/math glyphs checked.|E03;main note S61b S62 S63a S63b|math-block for formulas,diagram-flow otherwise(prefer);0core/optional|
|S14 / 14→8|Evidence Has Conditions: A defensible conclusion retains its denominator and scope.|One-line closer,optional outside core. All assumptions/math glyphs checked.|E02 E03 E08;main note S73|math-block for formulas,diagram-flow otherwise(prefer);0core/optional|

## Complete original main/note disposition map
Both baseline files have74entries,paired by stableID. The following actual original headings preserve page/title/ID trail. A retained/split entry moves its matching note; retired topics are intentionally excluded from active companions,not silently preserved as essays. The immutable original archive retains their history. New IDs S75–S89 do not reuse retired numbers; proposed positions are above.

|Original page/ID|Actual main title|Actual note title|Disposition / target / package|
|---|---|---|---|
|1/S01|Synthetic Media|1. Synthetic Media: Watermarks, Detection and Provenance|Retain/rewrite→S01 p1/P1|
|2/S02|Contents|2. Contents|Retire contents(C14)|
|3/S03|The Provenance Problem|3. Section 01 — The Provenance Problem|Retire opening divider|
|4/S04|Generated Images and Video Now Look Like Photos|4. Generated Images and Video Now Look Like Photos|Retain/rewrite→S04 p2/P1|
|5/S05|People Spot Generated Faces About as Well as a Coin Flip|5. People Spot Generated Faces About as Well as a Coin Flip|Retire human-face judgement study;no uninspected image use|
|6/S06|Fakes Have Real-World Consequences|6. Fakes Have Real-World Consequences|Retain/rewrite→S06 p3/P1|
|7/S07|A Faked Video Call Moved US$25 Million|7. A Faked Video Call Moved US$25 Million|Retire real deepfake fraud case;fictional editorial case replaces|
|8/S08|A Visible Watermark: The Gemini Sparkle|8. A Visible Watermark: The Gemini Sparkle|Retain/rewrite→S08 p9/P2|
|9/S09|An Invisible Watermark: Same Picture, Hidden Signal|9. An Invisible Watermark: Same Picture, Hidden Signal|Retain/rewrite→S09 p10/P2|
|10/S10|Three Ways to Ask "Where Did This Come From?"|10. Three Ways to Ask "Where Did This Come From?"|Retain/rewrite→S10 p5/P1|
|11/S11|Origin Is Not Truth|11. Origin Is Not Truth|Retain/rewrite→S11 p4/P1|
|12/S12|Three Questions for Every Method Today|12. Three Questions for Every Method Today|Retire recurring question checklist;S76 is one concrete scope card|
|13/S13|Today: Marks on Outputs, Not on Models|13. Today: Marks on Outputs, Not on Models|Retain/rewrite→S13 p6/P1|
|14/S14|Text Watermarking|14. Section 02 — Text Watermarking|Retire divider|
|15/S15|A Model Writes One Token at a Time|15. A Model Writes One Token at a Time|Retain/rewrite→S15 p11/P2|
|16/S16|Step 1: A Secret Key Splits the Vocabulary|16. Step 1: A Secret Key Splits the Vocabulary|Retire keyed vocabulary construction;no active migration|
|17/S17|Step 2: Give Green Words a Small Boost δ|17. Step 2: Give Green Words a Small Boost δ|Retire keyed generation recipe;no active migration|
|18/S18|Reading Back: Count the Green Words|18. Reading Back: Count the Green Words|Retain/rewrite→S18 p12/P2|
|19/S19|By Chance, About γ of Words Are Green|19. By Chance, About γ of Words Are Green|Retire watermark null setup;benign detector counts replace|
|20/S20|The Threshold Sets the False-Alarm Rate|20. The Threshold Sets the False-Alarm Rate|Retain/rewrite→S20 p13/P2|
|21/S21|Longer Text, Stronger Evidence|21. Longer Text, Stronger Evidence|Retain/rewrite→S21 p14/P2|
|22/S22|A Repeated Phrase Counts the Same Coin Flip Again|22. A Repeated Phrase Counts the Same Coin Flip Again|Retire watermark repeat mechanism|
|23/S23|Scoring Each Pair Once Brings the Threshold Back to Theory|23. Scoring Each Pair Once Brings the Threshold Back to Theory|Retire watermark threshold study;no cryptographic/evasion expansion|
|24/S24|A Bigger Boost Is Easier to Detect, but Less Fluent|24. A Bigger Boost Is Easier to Detect, but Less Fluent|Retire mark-strength technical comparison|
|25/S25|Some Marks Leave the Output Distribution Unchanged|25. Some Marks Leave the Output Distribution Unchanged|Retire distribution-preservation guarantee|
|26/S26|Distortion-Free: A Secret List of Random Numbers Picks Each Word|26. Distortion-Free: A Secret List of Random Numbers Picks Each Word|Retire secret-randomness construction|
|27/S27|Undetectable: Secret Pseudorandom Coins Replace the Model's Coins|27. Undetectable: Secret Pseudorandom Coins Replace the Model's Coins|Retire cryptographic undetectability discussion;not moved to tech/notes|
|28/S28|Robustness and Production|28. Section 03 — Robustness and Production|Retire divider|
|29/S29|Edits Range From Word Swaps to Full Rewrites|29. Edits Range From Word Swaps to Full Rewrites|Retire manipulation/attack ladder|
|30/S30|Random Word Swaps: Some Marks Held Longer|30. Random Word Swaps: Some Marks Held Longer|Retire watermark-evasion comparison|
|31/S31|A Paraphrasing Model Cut Detection to About Half|31. A Paraphrasing Model Cut Detection to About Half|Retire paraphrase attack result|
|32/S32|Paraphrasing Five Times Pushed Detection Lower|32. Paraphrasing Five Times Pushed Detection Lower|Retire repeated attack result|
|33/S33|TV Measures How Far Apart AI and Human Text Are|33. TV Measures How Far Apart AI and Human Text Are|Retire distribution-distance theory from active scope|
|34/S34|Small Full-Text Distribution Distance Limits Detection|34. Small Full-Text Distribution Distance Limits Detection|Retire detector impossibility/cryptographic-adjacent theory|
|35/S35|In This Study, Human Rewrites Were Caught Given Enough Text|35. In This Study, Human Rewrites Were Caught Given Enough Text|Retire watermark rewrite robustness study|
|36/S36|Mixed Into Human Text, the Mark Fades|36. Mixed Into Human Text, the Mark Fades|Retire watermark dilution measurement|
|37/S37|A Robustness Number Means Nothing Without Its Setup|37. A Robustness Number Means Nothing Without Its Setup|Replace repeated robustness table with S79/evidence conditions|
|38/S38|"Impossible" and "Robust" Answer Different Questions|38. "Impossible" and "Robust" Answer Different Questions|Retire impossible-versus-robust debate|
|39/S39|SynthID: One Name for Google's Marks on Every Media Type|39. SynthID: One Name for Google's Marks on Every Media Type|Retain/rewrite→S39 p15/P2|
|40/S40|SynthID-Text: A Key Steers Sampling; the Detector Needs Only the Key|40. SynthID-Text: A Key Steers Sampling; the Detector Needs Only the Key|Retire keyed SynthID internal pipeline|
|41/S41|Tournament Sampling: Candidates Compete on the Key's Scores|41. Tournament Sampling: Candidates Compete on the Key's Scores|Retire tournament sampling construction|
|42/S42|Detection: Average the Scores; Marked Text Sits Above ½|42. Detection: Average the Scores; Marked Text Sits Above ½|Retire mean-g-score construction|
|43/S43|SynthID-Text Runs in Gemini Without Hurting Ratings|43. SynthID-Text Runs in Gemini Without Hurting Ratings|Retire uninspected deployment-statistics panel;S39 historical statement only|
|44/S44|SynthID-Text Helps Only Where the Mark Was Applied|44. SynthID-Text Helps Only Where the Mark Was Applied|Retain/rewrite→S44 p16/P2|
|45/S45|Image Marks: It Depends on the Method and the Edit|45. Image Marks: It Depends on the Method and the Edit|Retire image watermark method/attack comparison|
|46/S46|A Detector Finds Only Marks It Supports|46. A Detector Finds Only Marks It Supports|Merge compatibility principle into S09/S44 notes|
|47/S47|"Standard" Can Mean Three Different Things|47. "Standard" Can Mean Three Different Things|Retain/rewrite→S47 p38/P4|
|48/S48|Detecting Without a Watermark|48. Section 04 — Detecting Without a Watermark|Retire divider|
|49/S49|A Detector Draws One Line Through Overlapping Scores|49. A Detector Draws One Line Through Overlapping Scores|Retain/rewrite→S49 p17/P3|
|50/S50|Worked Example: Rare AI Text, Many False Accusations|50. Worked Example: Rare AI Text, Many False Accusations|Split→S50a p19/P3, S50b p20/P3, S50c p21/P3|
|51/S51|"1% False Alarms" Is Not "1% of Flags Are Wrong"|51. "1% False Alarms" Is Not "1% of Flags Are Wrong"|Retain/rewrite→S51 p22/P3|
|52/S52|2023 Detectors Flagged Non-Native Writers Most|52. 2023 Detectors Flagged Non-Native Writers Most|Split→S52a p25/P3, S52b p26/P3|
|53/S53|Detectors Flag the US Constitution as AI-Written|53. Detectors Flag the US Constitution as AI-Written|Retire Constitution detector anecdote/protected passage|
|54/S54|Memorized Human Text Can Trigger AI Detectors|54. Memorized Human Text Can Trigger AI Detectors|Retire unverified memorization/perplexity causal story|
|55/S55|OpenAI Withdrew Its Own Classifier in 2023|55. OpenAI Withdrew Its Own Classifier in 2023|Retire withdrawn product anecdote|
|56/S56|Deepfake Detectors Were Tested on Videos They Never Saw|56. Deepfake Detectors Were Tested on Videos They Never Saw|Retire extra video-detection study setup|
|57/S57|Top Teams' Log Loss Worsened Sharply on Internet Clips|57. Top Teams' Log Loss Worsened Sharply on Internet Clips|Retire extra video log-loss comparison|
|58/S58|A Detector Score Is a Lead, Not a Verdict|58. A Detector Score Is a Lead, Not a Verdict|Retain/rewrite→S58 p29/P3|
|59/S59|Provenance and Policy|59. Section 05 — Provenance and Policy|Retire divider|
|60/S60|Flip the Question: Record Origin Instead of Spotting Fakes|60. Flip the Question: Record Origin Instead of Spotting Fakes|Retain/rewrite→S60 p31/P4|
|61/S61|A C2PA Manifest: Signed Claims Locked to the File|61. A C2PA Manifest: Signed Claims Locked to the File|Split→S61a p32/P4, S61b p33/P4|
|62/S62|Each Edit Adds a Signed Step, So Viewers See the History|62. Each Edit Adds a Signed Step, So Viewers See the History|Retain/rewrite→S62 p34/P4|
|63/S63|Supported, On by Default, Preserved: Three Separate Facts|63. Supported, On by Default, Preserved: Three Separate Facts|Split→S63a p35/P4, S63b p36/P4|
|64/S64|When the Record Is Stripped, a Watermark Can Find It Again|64. When the Record Is Stripped, a Watermark Can Find It Again|Retain/rewrite→S64 p37/P4|
|65/S65|Labelling Laws Arrived in 2025–2026|65. Labelling Laws Arrived in 2025–2026|Retire legal-status timeline;no legal advice|
|66/S66|Two Kinds of Label: For People and for Machines|66. Two Kinds of Label: For People and for Machines|Retain/rewrite→S66 p40/P4|
|67/S67|EU Law Now Expects a Watermark in Chatbot Text|67. EU Law Now Expects a Watermark in Chatbot Text|Retire unverified2026 legal interpretation|
|68/S68|ChatGPT and Claude Now Watermark Their Text|68. ChatGPT and Claude Now Watermark Their Text|Retire unverified current ChatGPT/Claude watermark claim|
|69/S69|Synthesis|69. Section 06 — Synthesis|Retire synthesis divider|
|70/S70|Embed, Guess, Sign: Side by Side|70. Embed, Guess, Sign: Side by Side|Retire duplicate side-by-side recap;S10 establishes routes|
|71/S71|Origin Is Not Truth: Three Cases|71. Origin Is Not Truth: Three Cases|Retain/rewrite→S71 p42/P4|
|72/S72|Checklist for Any "We Can Detect It" Claim|72. Checklist for Any "We Can Detect It" Claim|Retire closing checklist;completed case replaces|
|73/S73|Takeaways|73. Takeaways|Retain/rewrite→S73 p48/P5|
|74/S74|(no heading)|74. Questions?|Retire second closer(C12/C13)|

|Tech original page/assignedID|Actual original title|Disposition|
|---|---|---|
|1/S01|Synthetic Media: The Math|Retain/rewrite→S01 p1|
|2/S02|When to Use This|Retain/rewrite→S02 p2|
|3/S03|Watermark Statistics|Retire watermark construction/cryptographic-adjacent theory or unneeded formal detail;no active note migration|
|4/S04|The Green-List Rule|Retire watermark construction/cryptographic-adjacent theory or unneeded formal detail;no active note migration|
|5/S05|An Idealized Null: A Binomial Count|Retire watermark construction/cryptographic-adjacent theory or unneeded formal detail;no active note migration|
|6/S06|The z-Statistic and Its Threshold|Retire watermark construction/cryptographic-adjacent theory or unneeded formal detail;no active note migration|
|7/S07|Why Evidence Grows Like √T|Retire watermark construction/cryptographic-adjacent theory or unneeded formal detail;no active note migration|
|8/S08|Repeated Pairs: Nominal vs Measured False Alarms|Retire watermark construction/cryptographic-adjacent theory or unneeded formal detail;no active note migration|
|9/S09|Limits of Detection|Retire watermark construction/cryptographic-adjacent theory or unneeded formal detail;no active note migration|
|10/S10|Base Rates: Who Is Behind a Flag?|Split→S10a p5/S10b p6;preserve benign base-rate concept|
|11/S11|The TV Bound on Any Detector|Retire watermark construction/cryptographic-adjacent theory or unneeded formal detail;no active note migration|
|12/S12|Distortion-Free: Unchanged on Average Over Keys|Retire watermark construction/cryptographic-adjacent theory or unneeded formal detail;no active note migration|
|13/S13|SynthID-Text: Seed, Tournament, Mean g-Score|Retire watermark construction/cryptographic-adjacent theory or unneeded formal detail;no active note migration|
|14/S14|(no heading)|Retain/rewrite→S14 p8|

## Disjoint packages and exact allowed paths
Paths relative to `courses/trustworthy-ai/`. Every package owns only its listed new-order main/note stable-ID sections,not whole-file rewrites; coordinator merges once. P6 alone owns shared local head/styles/page counters,tech,data/generator/checker. Existing shared figures may be reused unchanged; no shared mutation.

|Package|Main/note IDs|Extra paths|Dependencies|
|---|---|---|---|
|P1 motivation|S01,S04,S06,S11,S10,S13,S75,S76|None;inline fictional diagrams|E02/E08|
|P2 marking boundary|S08,S09,S15,S18,S20,S21,S39,S44|No write to numerical assets;references P6 V1|E07 historical source;P6 toy fixture|
|P3 detector evidence|S49,S77,S50a,S50b,S50c,S51,S78,S79,S52a,S52b,S80,S81,S58,S82|`figs/lec11-synthetic-media/p3-liang-fig1a.png` only;numeric outputs P6-owned|E05/E06 inspected;E08 counts|
|P4 provenance|S60,S61a,S61b,S62,S63a,S63b,S64,S47,S83,S66,S84,S71|`figs/lec11-synthetic-media/p4-c2pa-manifest.svg` unchanged source copy|E03/E04;no cryptographic research|
|P5 editorial case/ending|S85,S86,S87,S88,S89,S73|None;inline fictional case only|P3/P4 distinctions|
|P6 lecture integrator|Local head/style/counts;all optional tech IDs;no independent argument edits|`lec11tech.html`;`figs/lec11-synthetic-media/source-data.json`,`generate-figures.py`,`SOURCES.md`,`p3-threshold-toy.svg`,`p3-base-rate-a.svg`,`p3-base-rate-b.svg`,`p3-raid-generator-bars.svg`;`checks/check-lec11-synthetic-media.py`|All packages;only writer of data/generator and numerical output|

All bare names after the asset namespace mean the same complete directory `courses/trustworthy-ai/figs/lec11-synthetic-media/`. No unlisted demo/reference/global script or assets. Generator is arithmetic/graphics only,no watermarking/detection system,credential tooling,attack or network. Checker verifies unique IDs/order,actual h1/h2 main-note parity,counts/time,numerical invariants,threshold ties,exact source cells/scale,local links and exclusion of retired active cryptographic/attack/legal assertions. Demonstrate temporary scratch heading and denominator mutations fail;restore before final run.

## Review acceptance and source handling
Inspect every main/tech render at final size and every note layer;normal body treatment for essential prose/primary labels,full semantic keys/captions,valid math glyphs,no scoped shrinking/rhythm workaround. At narrow note viewport ensure no horizontal overflow. Source figure aspect ratio/crops correct and data unchanged;V2 omits all nonselected panels and prose;V4 original vector retains constituent labels. Toy data and published results clearly separate. Notes contain URLs,not only citation strings. Actual visible main/note titles must agree including the sole closing. The checker cannot replace visual review. No attack execution,real-media examples,protected text/music,or cryptanalysis is authorized even in muted/embedded/optional content.

## Full proposed parent-owned shared-surface handoff

Child does not edit root/leaf OUTLINE, shared navigation, sibling references, parent log or backup archive. The following is the **complete proposed L11-owned replacement content**, not authorization to apply it. Parent combines approved sibling handoffs once. Targets remain48main/48notes/8optional tech and80minutes; the accepted work report supplies actual final slide-start line anchors and any owner-approved split/count adjustments. Stable IDs are semantic locators until then,not guessed future line numbers.

### Root `OUTLINE.md` — course clause and lookup replacements

Insert this complete L11 clause in the `courses/trustworthy-ai/` course entry while preserving independently approved sibling content:

> Lecture11 is an80-minute synthetic-media evidence lecture for mixed-background graduate working students (48main frames,48paired notes,8optional technical frames). Marking coverage, detector error denominators and historical population/generator comparisons lead to established C2PA record validation, signer trust and contextual decisions. A completed fictional editorial case distinguishes an old image's provenance from today's operational fact. Formal detail is limited to benign detector statistics and functional validation states. See `courses/trustworthy-ai/OUTLINE.md` for the full map and sources.

Remove L11 from any root statement that Lectures03–14 remain unrevised; retain each other lecture's actual status. Replace obsolete L11 law/cryptographic-topic pointers with these complete semantic lookup rows; parent adds actual accepted-commit line anchors later:

|Topic|Location and semantic destination|
|---|---|
|Synthetic-media evidence routes and origin versus truth|`courses/trustworthy-ai/lec11-synthetic-media.html` — S10 p5,S11 p4|
|Marking coverage and detector compatibility|`courses/trustworthy-ai/lec11-synthetic-media.html` — S09 p10,S15 p11,S44 p16|
|Detector threshold and false-alarm denominator|`courses/trustworthy-ai/lec11-synthetic-media.html` — S20 p13,S77 p18;`lec11tech.html` S15 p3|
|Base rates and reliability among flags|`courses/trustworthy-ai/lec11-synthetic-media.html` — S50a/b/c pp19–21,S51 p22,S78 p23;`lec11tech.html` S10a/b pp5–6|
|Historical population and generator evaluation|`courses/trustworthy-ai/lec11-synthetic-media.html` — S52a/b pp25–26,S80/S81 pp27–28|
|Established C2PA record validation versus trust and context|`courses/trustworthy-ai/lec11-synthetic-media.html` — S61a/b pp32–33,S63a/b pp35–36;`lec11tech.html` S17 p7|
|Completed editorial evidence-to-decision case|`courses/trustworthy-ai/lec11-synthetic-media.html` — S85–S89 pp43–47;S73 p48 sole ending|

### Leaf `courses/trustworthy-ai/OUTLINE.md` — index replacements

Replace the L11 lecture-index row with:

|11|`lec11-synthetic-media.html`|Synthetic-media evidence: marking coverage, qualified detector statistics, provenance validation and contextual decisions|**refreshed2026-12-27** (48main frames,48paired notes,80min;8optional tech frames;concept-first mixed-background graduate working students;no compulsory activity). Five blocks:motivation1–8 · marking9–16 · detector evidence17–30 · provenance31–42 · editorial decision43–48. Motivation-first and one brief ending; original74/74/14 version preserved in the pre-refresh archive.|

Replace the L11 technical-index row with:

|`lec11tech.html`|Wk11 (synthetic-media evidence)|Conditional sensitivity/FPR;score versus posterior;prevalence-weighted flag counts and Bayes formula;functional validation status versus trust/context|**refreshed2026-12-27** (8optional frames,outside80-minute core;no watermark construction,undetectability/hardness theory,evasion or distribution-distance proof)|

### Leaf — complete replacement for `## lec11-synthetic-media.html`

Retain the literal heading `## lec11-synthetic-media.html`. Replace everything beneath it up to,but not including,`## lec12-fairness.html` with the following content:

#### Topic and argument

**Topic:** Synthetic-media evidence (80minutes; mixed-background graduate working students; concept-first engineering, no proofs or compulsory activity). Plausible appearance, a visible label, a detector score and a validated provenance record are different kinds of evidence. Marking covers participating content paths; statistical flags require correct error denominators and relevant evaluation conditions. Established C2PA validation checks recorded claims under defined rules, not the truth of a depicted event. Keep the evidence and decision together, then verify the current fact required by the real workflow.

The48-frame target begins with a fictional harbor notice, not contents or a divider wall. The final case proceeds once through intake, original-file validation, an old-date observation, current facilities confirmation and a supported text notice, followed by one short ending. No duplicate date reveal or global closing checklist. Original74-slide/90-minute undergraduate framing is superseded for the active lecture; original files remain unchanged in the pre-refresh archive. Source cutoff2026-12-27 is bounded,not a claim to exhaustive current detector coverage.

#### Sections —48main frames,80minutes

|Section|Pages|Minutes|Stable IDs in order|Key destinations|
|---|---|---:|---|---|
|Motivation and evidence routes|1–8|12|S01,S04,S06,S11,S10,S13,S75,S76|Fictional incoming notice;origin not truth;marking/detection/provenance;scope and mixed content|
|Marking boundary|9–16|14|S08,S09,S15,S18,S20,S21,S39,S44|Visible disclosure versus embedded signal;compatible reader;toy cutoff;historical2024SynthID statement;absence is not human authorship|
|Detector evidence|17–30|24|S49,S77,S50a,S50b,S50c,S51,S78,S79,S52a,S52b,S80,S81,S58,S82|Fixed toy scores;FPR/base rates;Liang2023population scope;RAID2024generator variation;inconclusive is not accusation|
|Provenance and decision requirements|31–42|20|S60,S61a,S61b,S62,S63a,S63b,S64,S47,S83,S66,S84,S71|Manifest/validation/trust;missing versus failed;preservation/conformance;auditable evidence record;current operational question|
|Editorial decision and brief ending|43–48|10|S85,S86,S87,S88,S89,S73|Flag/absent record→supplied original→old capture date→fictional facilities confirmation→text notice;one/two-line ending|
|**Total**|**1–48**|**80**|**48unique main IDs and paired notes**|**Match the claim to the evidence**|

Blocks are teaching groups,not required divider slides. Parent records actual accepted-commit start lines for S01,S08,S49,S60,S85 and final semantic destinations; do not copy old divider-line anchors.

#### Key primary evidence

- NIST AI100-4 (November2024), transparency overview and context-sensitive evaluation: `https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-4.pdf`.
- Liang et al.,Patterns2023, author manuscript2304.02819v3,Results/PDFp2 and Figure1a/PDFp6: `https://arxiv.org/pdf/2304.02819v3`. Historical91TOEFL versus88US8th-grade essays and seven detector versions,not a causal/current-universal language effect.
- Dugan et al.,ACL2024,Table15/PDFp27 selected GPTZero untreated-generator cells;Table13/PDFp26 humanFPR conditions;§5.2 metric;AppendixC “Per-Domain Threshold Tuning”/PDFpp15–16 and AppendixF.2 “Thresholds”/PDFp23: `https://aclanthology.org/2024.acl-long.674.pdf`. Historical detection rate under calibrated FPR,not posterior probability or current product ranking.
- C2PA2.2 (May2025),§1.3 Figure1 and established validation/trust semantics: `https://spec.c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification.html`. Pinned teaching version,not asserted latest. Official conformance program openingJune2025: `https://c2pa.org/conformance/`; implementation evidence is not scene truth.
- Google DeepMind14May2024 historical Gemini app/web SynthID text-marking announcement: `https://deepmind.google/blog/watermarking-ai-generated-text-and-video-with-synthid/`. Provider statement only;no uninspected paper panel,current universal-coverage claim or protected media demo.

#### Active visual and data inventory

Exactly these six active visual files under `figs/lec11-synthetic-media/` are selected; source-pixel crops remain faithful and all derived charts disclose their transformation:

|Asset|Source/fixture and reading key|Main destination|
|---|---|---|
|`p3-threshold-toy.svg`|Explicitly fictional fixed12human/8generated scores;rule≥cutoff;at.5 FP4/12 andTP6/8,at.7 FP1/12 andTP4/8;dot strips,not fitted densities|S20 p13,S49 p17,S77 p18|
|`p3-base-rate-a.svg`|Fictional10000items:100generated/9900human;80TP,20FN,99FP,9801TN;179flags,precision≈44.7%|S50a/b/c pp19–21,S51 p22|
|`p3-base-rate-b.svg`|Same assumed80%sensitivity/1%FPR,20%prevalence:1600TP,400FN,80FP,7920TN;1680flags,precision≈95.2%|S78 p23|
|`p3-liang-fig1a.png`|Liangv3 Figure1a only;all seven historical detector rows,both original corpus bars/legend;human texts misclassified%,lower better;no panelsb–d or source essays|S52b p26|
|`p3-raid-generator-bars.svg`|RAIDTable15 GPTZero:Mistralbase28.9/chat95.6,MPTbase24.8/chat85.9;zero-to100%generated-output detection;target5%humanFPR;four exact source cells only|S81 p28|
|`p4-c2pa-manifest.svg`|Unchanged official2.2 Figure1 vector:manifest groupsclaimsignature,claim,assertions;external plain-English key;no cryptographic mechanism|S61a p32|

`source-data.json` stores the exact published cells and labelled fictional inputs separately. `generate-figures.py` produces only the four named numerical SVGs. `SOURCES.md` records exact primary versions/locators,source handling and reproducibility. `checks/check-lec11-synthetic-media.py` independently checks source cells,category totals,denominators,threshold ties,headings,IDs,clock and allowed paths. Original in-file conceptual diagrams are illustrative,not source figures or fitted empirical curves. No new app,watermark implementation,credential tooling,networked detector or unlisted asset is authorized.

#### Paired notes and optional technical companion

**Notes:** `lec11-synthetic-media-note.html` has48articles in actual main-ID/title/order parity,with frame budgets/elapsed80-minute clock and Message→Explanation→Details/source links. Every layer retains source date,cohort,metric,scope and limits. Notes do not resurrect retired techniques,legal timelines or vendor assertions. E05's superseded F.11 locator is replaced in teaching citations by the append-only E10 correction.

**Tech:** `lec11tech.html` has8optional frames outside the core: S01 p1 “Lecture11 · Technical Supplement”; S02 p2 “When the Denominator Matters”; S15 p3 “Two Conditional Error Rates”; S16 p4 “A Score Is Not a Posterior”; S10a p5 “Count Both Flag Sources”; S10b p6 “Bayes Uses the Population”; S17 p7 “Validation States Are Not Truth Labels”; S14 p8 “Evidence Has Conditions.” These are deck-qualified tech IDs. Original techp1–14 receiveS01–S14 in a separate ID-only commit before content;S10splits andS15–S17are new. Main/note Details point to the specified tech destinations,not an absent companion file.

#### Retired active surfaces and preserved history

This entire-section replacement removes the old74-slide/90-minute section table,16-crop active figure list,22-source description,14-frame technical summary,old rebuild-history paragraphs and current-sounding law/vendor statements from active L11 navigation. Do not preserve those paragraphs beside the new specification as competing descriptions. Their originals remain in the immutable pre-refresh archive and git history; no source-asset deletion,shared-file mutation or archive rewrite is authorized.

Retired from all active main/notes/tech: real deepfake fraud/face-judgment montages and media demos; keyed watermark constructions and internal sampling recipes;undetectability/hardness/distribution-distance proofs;watermark removal/evasion/robustness-attack instructions;uninspected SynthID statistical panels;extra video-detection studies;Constitution/memorization detector anecdotes;unverified2026law/product rollout claims. Historical archived topics are not automatically recommended as active prerequisite reading. The old “rigorous treatment” link to the separate watermark collection is removed from active L11 guidance;the parent leaves that collection itself untouched.

#### External semantic-reference ledger

|Old or incoming topic|Current L11 destination|Parent-only action|
|---|---|---|
|Detector threshold|MainS20 p13/S49 p17;techS15 p3|Use benign fixed-score example,no watermark test construction|
|FPR versus reliability among flags|MainS77 p18/S51 p22;techS10a/b pp5–6|Preserve exact conditioning groups;self-contained recall,not duplicate membership-inference lesson|
|Population-specific evaluation|MainS52a/b pp25–26|Historical study only;full fairness tradeoffs remainL12|
|Origin versus contextual truth|MainS11 p4;caseS87 p45|S84 now concerns retaining evidence,not a premature old-date reveal|
|Manifest validation/trust|MainS61a/b pp32–33,S63a/b pp35–36;techS17 p7|Functional established semantics only,no cryptoattack/hardness/evasion expansion|
|Former active watermark theory/attack topics|Retired mainS16/S17/S19/S22–S38/S40–S43/S45;retired techS03–S09/S11–S13|Remove active prerequisite/lookup pointers;label archival/out-of-core only where historical reference is genuinely required,no automatic redirection into excluded material|
|Former legal/vendor-current claims|Retired mainS65/S67/S68|Remove active current-status pointers;do not preserve as current fact or invent replacements|
|Closing summary|MainS73 p48|One brief ending;old second closerS74retired|
|L08 robustness,L10user-origin jailbreak,L13untrusted runtime input|No expansion inL11|Parent preserves sibling ownership and links by accepted semantic destination only,no guessed page numbers|

Parent alone applies shared edits after exact child review and fills actual line anchors from the accepted work report. No child edits a referring sibling or changes the backup archive.

## Release and closeout
Slides owns separate tech ID-only commit then identifiable lecture-content commit/branch from exact baseline. No child PR,main push,force push,branch deletion,reset or merge. Unexpected existing branch heads return to root. Only announced child files and refreshed living records copied unchanged to `log/<job>/`;never planning-scratch,parent or sibling files. work-r1 reports exact pushedSHA,ID commit,actual ID/page/title/time/line mapping,all dispositions,package changes,checks/renders,deviations and full shared handoff. Root reviews exact commit and alone opens final parent PR when all gates pass.
