# Lecture 05 — full stage4 work order, version2

**Complete stage4 work order. Implementation is authorized when slides-review sends this exact file’s pointer.**

## Changes since frozen plan-v1
- Albert’s C23 (27 December2026,14:22KST) approved the stages1–3 scope, **51 incremental frames /80 minutes**, including the concrete stale-retrieval decision. This version supplies implementation specifications; no repeated approval question is needed.
- Primary PDF panels have now been visually checked and version-locked in E12. TOFU Fig.1 belongs on the task-introduction frame, not the retain-only-reference frame. SISA is split into legible source regions; Yoon uses the paired GA heatmaps from Fig.4(a).
- The dense MUSE method scatter and Hu multi-method result become two narrowly selected, exactly sourced redraws (E13). This preserves the approved teaching point without a new method catalogue. All omitted comparisons are disclosed; no plot data are inferred by eye.
- Optional technical target is now **9 frames**, with a complete baseline-ID map and correct single-record, two-sided definition (E14). No new proof, Hessian or cost-model lesson.
- S66a–d is a fictional decision with newly supplied observations/options/consequences (E11), not the former closing checklist. The approved S66c title is **Correct the Stale Source First**.
- Parent plan-v8 controls isolated build ownership and the complete shared-surface handoff. No child edits to OUTLINEs, parent records or other lectures.

## Frozen inputs, scope and release
- Job/branch: `2026-12-27-trustworthy-ai-lec05-unlearning`.
- Exact baseline: **f781750171f2b76f57b30e35db03f61e558236ec**. Never substitute moving main or a sibling branch.
- Main/note baseline68/68 with IDs S01–S68. Tech baseline12 with no IDs. First implementation commit adds tech-only S01–S12 by baseline order, **IDs only**; no content, formatting, logs or main/note changes in that commit. Report its SHA.
- One lecture worker may execute all packages sequentially. No extra subagents are mandated. Slides owns all implementation, commits and pushes; this reviewer plan contains no teaching implementation code.
- Audience: mixed-background working graduate students; concept-first engineering; English;80-minute authored core. No compulsory exercise, new HTML demo, assignment or PDF delivery.
- Approved argument and exclusions remain those of plan-v1: precise request→reference→implementation choices→bounded evaluation/current evidence→concrete decision→one brief summary. Active legal mini-survey, catalogue and influence/cost derivations are retired, not silently re-endorsed in hidden notes. Original backup is immutable.

## Authorized file boundary
**Exactly these three teaching files:**
1. `courses/trustworthy-ai/lec05-unlearning.html`
2. `courses/trustworthy-ai/lec05-unlearning-note.html`
3. `courses/trustworthy-ai/lec05tech.html`

**Namespaced new files, only as needed for the specified exhibits/checks:**
- `courses/trustworthy-ai/figs/lec05-unlearning/README.md` — source URLs, exact PDF version/hash, panel identity, crop/redraw handling, output mapping and reproduction command.
- In that same folder: `sisa-fig2-shards.png`, `sisa-fig2-models.png`, `tofu-fig1-pipeline.png`, `muse-fig6b-sequential.png`, `yoon-fig4a-ga.png`.
- In that same folder: `source-data.json`, `generate-figures.py`, `muse-selected-tradeoff.svg`, `hu-ga-relearning.svg` — only the E13 exact redraws and their local regeneration support. The generator may also reproduce the named captures if the environment supports it; do not store unrelated research PDFs or transient screenshots in git.
- `courses/trustworthy-ai/checks/check-lec05-unlearning.py` — structural/data/time/definition/local-link checker scoped to this lecture; no common checker changes.
- Own tracked record `log/2026-12-27-trustworthy-ai-lec05-unlearning/` only. Copy announced frozen child plans and living child records unchanged; never copy reviewer audit scratch.

Existing shared assets may be referenced unchanged. All altered/new assets stay in the authorized namespace. **Do not edit** `reference/`, shared scripts, root/leaf OUTLINEs, parent/sibling logs, L01/L02 or any other lecture/course/talk, or `backup/2026-12-27-trustworthy-ai/`. If an additional path is necessary, report a plan issue before touching it.

## Common implementation/teaching acceptance
- **Must:** one idea and one exhibit per content frame, motivation directly after the title, no opening contents or divider wall, one S68 closing only. No font shrinking, dense tables or compressed rhythms; source labels must be readable at presentation size.
- **Must:** proposed title and required point travel together. Specific titles below are preferred wording unless marked exact for a source/decision; a change of wording cannot change scope. Question titles require their answer on main.
- **Must:** necessary qualifiers stay on main: fiction, reported study/setup, reference, access and metric meaning where relevant. Notes elaborate rather than rescue an overclaim.
- **Must:** every main frame has one same-ID/same-title note article, in the same order. Notes: Message→Explanation→Details/sources. Explain the actual displayed exhibit, including axes/encodings and limits. No duplicate takeaway layer or scripted monologue required.
- **Must:** all citations link to primary sources in E01–E14 with exact section/figure/table. Caption handling says cropped/annotated/redrawn/selected as applicable. Notes and alt text must agree with main; no stale 97-/90-minute path remains.
- **Prefer:** reusable semantic labels and visual continuity through the fictional system and reference routes. Component suggestions below are vocabulary, not CSS/pixel directions.
- **Slides decides:** final layout, wrapping, source crop geometry and needed readability splits. Do not change the argument, required facts, total80-minute teaching time or certified property without a plan issue. Counts are targets, not permission to compress; report every split and timing reassignment.

## Time and sequence
| Package | Main IDs by sequence | Target frames | Minutes |
|---|---|---:|---:|
| P1 | S01,S05a/b,S08,S14a–d |8|12|
| P2 | S20,S15,S16,S17a/b,S18,S19,S69,S21,S64 |10|17|
| P3 | S23–S29,S32a/b,S33 |10|14|
| P4 | S41a/b,S42,S43,S70,S51,S52,S47a/b,S63,S71,S50 |12|18|
| P5 | S54a/b,S55a/b,S59,S61 |6|10|
| P6 | S66a–d,S68 |5|9|
| **Core** | **51 matching main/note IDs** |**51**|**80**|
| P7 | Optional technical9-frame mapping below |9|outside core|

Minute allocations include exposition, transitions and the resolved case; do not append an unbudgeted exercise. Source plot interpretation has allocated time, not a rapid paper roll-call.

## Source-panel locks and reproduction
Use E12 hashes/locations and E13 inputs as binding source facts. PDF page numbers are one-based.

| Frame | Locked exhibit | Main key / scope |
|---|---|---|
|S25/S26|Bourtoule et al., IEEE S&P2021, Fig.2, PDFp6; lower and upper regions separately|Specific sharded procedure; red marker is the requested record; annotation identifies affected constituent.|
|S41a|Maini et al., COLM2024, Fig.1, PDFp1|Task pipeline only; source does not draw the retain-only comparator.|
|S63|MUSE Table3 NEWS selected rows (E13), PDFp7; corresponding relationship in Fig.5,p8|Three labeled points; both axes mean Q&A overlap0–1; retained-data retrain is the reference.|
|S71|MUSE Fig.6(b),PDFp9|Preserve shared y-axis/key with isolated panel; x repeated requests, y retained answer overlap; no monotonic/universal conclusion.|
|S54b|Hu et al., ICLR2025, Fig.5,PDFp7, selected GA case(E13)|Three0–1 bars,15-query mean text overlap; not percent knowledge or a retain-only comparison.|
|S55b|Yoon et al., ICLR2026, Fig.4(a),PDFp6|GA’s topic/syntax pair plus shared0–1 colorbar; exact target-name recovery, not all knowledge.|

**Capture protocol:** retain original scale, ticks, visible encodings and necessary shared key. A shared colorbar/axis/legend can be repositioned with the cropped source panel; disclose reassembly. Never stretch, paint away an inconvenient curve, replace numerical labels or silently crop out a comparison boundary. Readability failures require a revised crop/split or a plan issue, not a smaller label.

**Redraw protocol:** two outputs only, with exact arrays in E13/source-data.json and deterministic regeneration. Labels must disclose selected rows/GA example. Both score types are overlap measures, not accuracy. Do not imply statistical significance or add error bars absent from the selected display. Reproduction code is slides-owned; validate input values, normalization, axes and regenerated output, not just successful execution.

**S47a/b diagrams:** these combine E04’s measured dimensions with E01’s guarantee/workflow distinction, not a replica of MUSE Fig.1. Their purpose is to avoid interpreting its normative illustrative labels as universal absence claims. No empirical coordinate, curve or fake report percentage is introduced.

# Main-frame specifications
For every entry below, the approved point/time is **must**; title wording and named component are **prefer**, except the explicit decision answers/qualifiers which are must. Main/note/tech placement and acceptance are must. All unspecified detailed math stays off main. “No tech addition” below means the main note carries the retained detail; the standalone P7 supplement has only its stated scope.

## S01 — Machine Unlearning
**Planned page 1; P1; 0.5 min; evidence E09.**
- **Must — point:** A specified deletion request, not magical erasure.
- **Must — main/exhibit:** Title with one restrained record→model→removal motif, not an agenda. Use the approved topic and fictional-ticket framing; no claim of complete erasure.
- **Must — note/tech placement:** Brief Message names the technical question and 80-minute core. Source/reading overview may sit in Details, not an opening slide. No technical companion pointer on the main frame.
- **Prefer — component:** `title-slide`.
- **Must — acceptance:** The first content after the title is S05a; no contents, course map or opening divider intervenes.

## S05a — Please Remove This Record
**Planned page 2; P1; 1.5 min; evidence E09.**
- **Must — point:** Start with a fictional employee request to an internal assistant.
- **Must — main/exhibit:** One fictional deletion ticket: employee-authored record R-17, Project Harbor, used by an internal assistant. Request names stored-source removal and the model training contribution. Mark “Fictional case”; do not yet show the stale snapshot.
- **Must — note/tech placement:** Explain that this is an invented engineering scenario, not a real employee, provider policy or legal case. Define the two routes in the next frames rather than packing a system audit here.
- **Prefer — component:** `card`.
- **Must — acceptance:** The request is concrete and fictional; neither a legal duty nor an observed model leak is asserted.

## S05b — Deleting Files Leaves Weights Untouched
**Planned page 3; P1; 1.5 min; evidence E09.**
- **Must — point:** A storage operation does not update an already-trained model.
- **Must — main/exhibit:** Advance the same ticket into a before/after schematic: stored R-17 removed; previously trained model box unchanged. Use “weights unchanged,” not “Alice still recoverable.”
- **Must — note/tech placement:** Explain that deleting stored bytes and changing a trained function are separate operations. What a record contributed or whether it can be recovered requires evidence. Technical definitions may be expanded in this note, not on main.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** The figure changes the source state only. No definite membership, memorization or extraction follows merely from past training.

## S08 — Locate the Copies First
**Planned page 4; P1; 1.5 min; evidence E09.**
- **Must — point:** Separate training data, retrieval source and deployed model in the fictional system.
- **Must — main/exhibit:** One branching system schematic: document collection→retrieval→assistant and training copy→fine-tuning→model. Three labeled locations: stored source, retrieval source, trained model. Mark illustrative architecture.
- **Must — note/tech placement:** Explain that the diagram is the fictional service, not a universal architecture. Distinguish an operational copy from information represented in parameters. The later snapshot is deliberately withheld.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** Each displayed path has a named role; no weights-as-database-row metaphor or implication that all copies have been enumerated in real systems.

## S14a — Remove a Training Contribution
**Planned page 5; P1; 1.5 min; evidence E01.**
- **Must — point:** Name records and compare the updated model to an appropriate retrain.
- **Must — main/exhibit:** Single operation card/pipeline: named training records→removal procedure→updated model, compared with retained-data training. Main phrase “training contribution,” not “erase every fact.”
- **Must — note/tech placement:** Define data-defined removal using E01. Clarify that a request for a person may require locating multiple specified records, but this slide does not prove a whole-person guarantee. Formal law notation lives in tech S03–S05b.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** The target records and retraining reference appear explicitly; no unqualified “erases the person from the model.”

## S14b — Suppress a Tested Behavior
**Planned page 6; P1; 1.5 min; evidence E07/E09.**
- **Must — point:** Fewer unwanted answers is a behavioral objective, not by itself data deletion.
- **Must — main/exhibit:** One model behavior before/after schematic using invented neutral prompts. Mark “behavior objective” and “tested outputs”; no numeric success rate.
- **Must — note/tech placement:** Contrast desired behavior with dataset-defined removal. A learned refusal can change weights, unlike a separate output filter; neither observation by itself proves retraining equivalence.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** Visible qualifier says reduced tested behavior is not by itself data removal. Suppression is not asserted to mean knowledge is certainly still present.

## S14c — Filter the Released Answer
**Planned page 7; P1; 1.5 min; evidence E09.**
- **Must — point:** A wrapper can block output without changing the underlying model.
- **Must — main/exhibit:** Same unchanged model, followed by an output filter that blocks a selected response. Keep model and filter visually distinct. Plain phrase “output control; weights unchanged.”
- **Must — note/tech placement:** Explain the assumed wrapper architecture and that its usefulness is distinct from weight deletion. Do not provide bypass procedures; note model access and wrapper access are different interfaces.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** The filter does not erase or modify the model in the picture; no categorical claim that every output-control system is ineffective.

## S14d — Revoke a Live Source
**Planned page 8; P1; 2.5 min; evidence E09.**
- **Must — point:** Stopping retrieval is an access change; previously trained information is separate.
- **Must — main/exhibit:** One retrieval source disconnected from the assistant. The trained-model box remains unchanged. Visible answer: source access stops; prior training is a separate question.
- **Must — note/tech placement:** Contrast access revocation with storage deletion and model updates. Operations can coexist; the four frames are not a mutually exclusive exhaustive classification.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** The source-access path changes and the model does not. The slide explicitly answers what revocation does and does not show.

## S20 — Name Forget and Retain Sets
**Planned page 9; P2; 1.5 min; evidence E01/E03.**
- **Must — point:** Define the requested records and the remaining dataset explicitly.
- **Must — main/exhibit:** An indexed fictional dataset partitioned into two disjoint sets: requested records F and retained records R. Plain names are primary; optional single-line R=D minus F only if glanceable.
- **Must — note/tech placement:** Define deletion unit and repeated copies carefully. Record-level vs person-level removal are different scopes; no unsupported automatic group guarantee. Tech uses the single-record formal case.
- **Prefer — component:** `grid-2`.
- **Must — acceptance:** Forget and retain are disjoint and cover the stated dataset; the learner can identify the target without a dense definition box.

## S15 — Retrain Without the Requested Records
**Planned page 10; P2; 2 min; evidence E01.**
- **Must — point:** The reference uses the specified training recipe on the retained dataset.
- **Must — main/exhibit:** One reference recipe: remove specified records before training, run the same specified recipe, obtain reference model. Label the recipe, not just a vague “gold standard.”
- **Must — note/tech placement:** Explain preprocessing/training/release choices and randomness belong to the reference. “From scratch” is relative to the declared training stage; the TOFU reference later keeps the pretrained base fixed.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** No comparison to a different model architecture or training recipe is silently substituted. No promise that retraining stops every related answer.

## S16 — Compare Two Training Routes
**Planned page 11; P2; 1.5 min; evidence E01.**
- **Must — point:** Full training then removal is compared with retained-data training.
- **Must — main/exhibit:** One paired-route exhibit: full-data training→removal versus retained-data training. Join only the released-model endpoints with “compare.” No arbitrary numerical distance or target equality asserted before definitions.
- **Must — note/tech placement:** Read both routes aloud, specifying the inputs and released object. Details link Guo §2. Tech S03–S05b supplies the formal distributions.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** The data removed and reference recipe agree across paths; two individual output icons are not presented as a proof of equality.

## S17a — Training Can Vary Across Runs
**Planned page 12; P2; 1.5 min; evidence E01/E02.**
- **Must — point:** Random training can produce different models even on the same dataset.
- **Must — main/exhibit:** Schematic repeated runs of the same retained-data recipe, with different possible model icons. Explicitly label “possible runs; schematic,” no empirical frequencies or bell curves.
- **Must — note/tech placement:** Explain training randomness without optimization detail. Different sampled weights need not imply a different training-data distribution.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** Only randomness changes between runs; no changing dataset/model recipe or fabricated trial count is used to explain variation.

## S17b — Exact Means Matching Distributions
**Planned page 13; P2; 1.5 min; evidence E01/E02/E14.**
- **Must — point:** Exactness does not demand identical parameters in two sampled runs.
- **Must — main/exhibit:** Two bags of possible released models, labeled removal route and retraining route, joined by “same distribution” as the definition. No sampled-histogram claim.
- **Must — note/tech placement:** Clarify distributional equality versus pairwise equality and that a theorem must establish it for the stated domain. Tech S04 contains the quantifier.
- **Prefer — component:** `grid-2`.
- **Must — acceptance:** Main explicitly says distribution, not identical weights from two runs. Illustration does not stand in for evidence that any particular method is exact.

## S18 — Approximate Needs a Stated Rule
**Planned page 14; P2; 1.5 min; evidence E01/E14.**
- **Must — point:** A formal distribution bound differs from a heuristic judged on selected tests.
- **Must — main/exhibit:** One forked evidence schematic: formal bounded comparison versus selected-test assessment. Use “certified under assumptions” and “heuristic evidence,” not a cost-ranked ladder.
- **Must — note/tech placement:** Explain “approximate” can refer to a formal distance bound or an empirical aim; state which is claimed. Close weights alone do not establish a release-law bound. Formal inequalities in tech S05a/b.
- **Prefer — component:** `grid-2`.
- **Must — acceptance:** No assertion that all approximate methods are uncertified, fast or guaranteed close merely because they are called unlearning.

## S19 — Certificates Have Conditions
**Planned page 15; P2; 1.5 min; evidence E01/E14.**
- **Must — point:** The theorem must cover this procedure, deletion unit and release.
- **Must — main/exhibit:** A certificate-scope card with procedure, deletion unit and released object enclosed in its boundary. An unrelated LLM edit sits outside that boundary; it is not crossed out as impossible.
- **Must — note/tech placement:** Use Guo’s convex linear-model setting as a scoped example, not a generic LLM certificate. Explain theorem assumptions, internal cached state and auxiliary releases. Full formal conditions and single-record definition in tech.
- **Prefer — component:** `card`.
- **Must — acceptance:** The main qualifier says certificate conditions must match the implementation; no transfer from linear-model theorem to a heuristic LLM update.

## S69 — Retraining Need Not Erase a Fact
**Planned page 16; P2; 2 min; evidence E09.**
- **Must — point:** Retained evidence can support the same answer without the deleted record.
- **Must — main/exhibit:** Original fictional two-record example: records R-17 and R-22 independently state the same harmless project fact. Remove R-17; a retained-data learner may still answer from R-22. Mark illustrative.
- **Must — note/tech placement:** Explain why data-removal equivalence and universal ignorance differ. No claim about real contracts, diagnoses or copyright law. Do not assert a deterministic learner must repeat the fact.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** Main says “can still answer,” not “must”; the remaining source of the fact is visible and distinct from a surviving deleted copy.

## S21 — Forgetting and Usefulness Both Matter
**Planned page 17; P2; 2 min; evidence E04.**
- **Must — point:** A broken model is not a useful deletion solution.
- **Must — main/exhibit:** Two necessary evaluation gates in one schematic: requested removal evidence and retained-task usefulness. A “broken model” example fails usefulness even if it says nothing. No invented Pareto curve.
- **Must — note/tech placement:** Define utility relative to intended retained tasks, not just training accuracy. Losing all answers does not prove deletion either. Later MUSE shows a measured example.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** The silent/broken model is not labeled successfully unlearned; no empirical tradeoff magnitude is invented.

## S64 — Privacy and Removal Differ
**Planned page 18; P2; 2 min; evidence E08/E14.**
- **Must — point:** Recall the different comparisons; do not reteach DP or equate it with deletion.
- **Must — main/exhibit:** One comparative two-row exhibit: DP compares neighboring training releases; removal compares an updated release with retained-data retraining. Main says “related yardstick; different procedures,” with no formulas.
- **Must — note/tech placement:** Recall only; do not reteach L02. Explain E08 identity-update special case with matching single-record adjacency, release and parameters, while distinguishing literal erasure and old outputs. Formal note only, not a new proof.
- **Prefer — component:** `grid-2`.
- **Must — acceptance:** Both comparisons are correctly named. No “DP means nothing to delete,” “unlearning implies DP,” or blanket exclusion of DP from removal guarantees.

## S23 — Retraining Sets the Reference
**Planned page 19; P3; 1.5 min; evidence E01/E02.**
- **Must — point:** Repeating the specified training is conceptually direct but may be expensive.
- **Must — main/exhibit:** A resource-path exhibit emphasizing the full retained-data training work repeated by the reference procedure. No GPU-hours headline or fixed latency. It is a cost motivation, not a duplicate two-route definition.
- **Must — note/tech placement:** Explain costs depend on the recipe/stage and request batching; full retraining is a valid baseline, not always prohibitively costly. Leads to planned locality.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** New contribution is the work that must be redone; no unverified cost number or universal impossibility of retraining.

## S24 — Plan for Deletion Before Training
**Planned page 20; P3; 1.5 min; evidence E02.**
- **Must — point:** Limit which training component a record can affect.
- **Must — main/exhibit:** Original design-timeline schematic: before training choose localized components; afterward a record’s affected component is knowable. No claim that every existing model already has this structure.
- **Must — note/tech placement:** Introduce the idea before its acronym. A chosen training architecture creates locality; it is not discovered by simply looking at arbitrary neural weights.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** Planning precedes training visually; the slide does not imply SISA is a one-step patch for an existing monolithic model.

## S25 — One Record, One Shard
**Planned page 21; P3; 1.5 min; evidence E02/E12.**
- **Must — point:** Introduce SISA and the isolated constituent models.
- **Must — main/exhibit:** E12 SISA Fig.2 lower data→shard region, preserving the requested-record marker. Main introduces “SISA: Sharded, Isolated, Sliced, Aggregated” and “one record, one shard” for this setup. A source legend may be glossed in plain language; no dense model-index lesson.
- **Must — note/tech placement:** Explain disjoint assignments and the isolated constituent training requirement. Cite E02 Fig.2, cropped; specify that multiple copies/multi-record requests can affect more than one shard.
- **Prefer — component:** `slide`.
- **Must — acceptance:** The cited crop actually shows shards and the requested record. Primary labels remain legible; the one-shard statement is scoped to one assigned record.

## S26 — Retrain the Affected Shard
**Planned page 22; P3; 1.5 min; evidence E02/E12.**
- **Must — point:** Remove the record, redo its constituent model, preserve other components.
- **Must — main/exhibit:** E12 SISA Fig.2 upper constituent-model/aggregation region, with a plainly identified affected model and untouched alternatives. One annotation says “retrain this constituent without the record.”
- **Must — note/tech placement:** Explain aggregation and the correct SISA-on-retained-data reference with consistent shard assignment/state. This is not equivalence with a differently trained monolithic model. No numerical speedup.
- **Prefer — component:** `slide`.
- **Must — acceptance:** Main includes the SISA reference qualifier and only the affected constituent changes. Any annotation is marked in the citation, not passed off as original paper art.

## S27 — Restart Before the Record Arrived
**Planned page 23; P3; 1.5 min; evidence E02.**
- **Must — point:** Checkpoint slicing reduces the work that must be replayed.
- **Must — main/exhibit:** Original checkpoint timeline for one shard: before target-containing slice→target slice→later slice. Restart from the pre-target checkpoint; replay applicable later data without the target. Label conceptual, not timed.
- **Must — note/tech placement:** Explain saved optimizer/training state and deletion from replayed data; a checkpoint already influenced by the record is not a clean start. No cost formula or guaranteed speedup factor.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** Restart is before first influence; target is excluded from replay. Figure does not imply merely loading a later checkpoint deletes influence.

## S28 — The Training Recipe Has Tradeoffs
**Planned page 24; P3; 1.5 min; evidence E02.**
- **Must — point:** Use the SISA reference; accuracy and stored checkpoints also matter.
- **Must — main/exhibit:** Qualitative dependency diagram: smaller isolated training subsets, saved checkpoints and the chosen ensemble reference. Show accuracy/storage/replay tradeoffs without numeric axes or a claimed optimum.
- **Must — note/tech placement:** Source E02; discuss task-dependent accuracy and storage costs. Preserve the distinction between training-procedure choice and deletion guarantee.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** No universal speedup, free utility or “1.5× maximum” appears; tradeoffs are qualitative and identified.

## S29 — What If Training Is Finished?
**Planned page 25; P3; 1 min; evidence E01/E04.**
- **Must — point:** A model not trained for localized deletion needs a different procedure or retraining.
- **Must — main/exhibit:** One existing-model scenario with no deletion-friendly partition/checkpoint assumed. Branch to retraining or a separately evaluated update. Do not label the heuristic branch already successful.
- **Must — note/tech placement:** Explain absence of planned locality motivates other approaches but does not make them inverse training. This transition does not survey influence functions or NPO.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** No unsupported “most deployed models” statistic and no claim that weight editing is the only option.

## S32a — Make Target Answers Less Likely
**Planned page 26; P3; 1 min; evidence E04.**
- **Must — point:** Introduce a simple weight-edit intuition, not a certificate.
- **Must — main/exhibit:** Schematic target answer with a downward likelihood arrow under an editing objective. No invented before/after probability and no math on main. Phrase as an aim: “make these answers less likely.”
- **Must — note/tech placement:** Introduce loss as a penalty for poor prediction and ascent as an update direction intended to increase that penalty. Single update expression is optional tech S10, not a guarantee.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** The arrow is labeled objective/intent, not a measured result or proof that finite updates always increase the loss.

## S32b — Ascent Does Not Rewind Training
**Planned page 27; P3; 1.5 min; evidence E01/E04.**
- **Must — point:** Increasing target loss is not inverse training or retraining equivalence.
- **Must — main/exhibit:** One non-reversible route sketch: original training followed by a new editing objective; a rewind symbol explicitly rejected. Keep the specified retrained target separate from the edit.
- **Must — note/tech placement:** Explain optimization is not a reversible record-by-record tape, and increasing a target surrogate does not establish retraining equivalence. No Hessians or derivative chain.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** “Ascent undoes training” is absent from main, notes, alt text and tech. The answer to whether it rewinds is visibly “No.”

## S33 — Protect the Retained Tasks
**Planned page 28; P3; 1.5 min; evidence E04.**
- **Must — point:** Any edit must also be evaluated for collateral utility loss.
- **Must — main/exhibit:** An edit reaches two evaluation gates: target behavior and retained tasks. Illustrative spillover arrow, not a claim that every edit necessarily breaks utility.
- **Must — note/tech placement:** Explain a retain objective/anchor may help but is not itself evidence that all useful behavior survived. Actual retained-task testing is needed. No NPO guarantee or method ranking.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** Main uses “can affect” for collateral damage and retains both evaluation goals; no unverified numeric degradation.

## S41a — Learn Fictional Authors First
**Planned page 29; P4; 1.5 min; evidence E03/E12.**
- **Must — point:** TOFU provides a controlled fine-tuning setting.
- **Must — main/exhibit:** TOFU Fig.1 (E12), cropped to its three-stage pipeline. Add the concise setup “200 fictional authors; controlled fine-tuning” and expand Task of Fictitious Unlearning. The figure is a task sketch, not an empirical result.
- **Must — note/tech placement:** Explain 20 Q&A pairs per author, 4,000 total, benchmark intent and publication. The pretrained base is not fully controlled web exposure; the fiction is designed to reduce ambiguity.
- **Prefer — component:** `slide`.
- **Must — acceptance:** The source image really is published Fig.1. No retain-only branch is falsely attributed to this figure; no miscaptioned Fig.6 scatter remains.

## S41b — Choose Authors to Forget
**Planned page 30; P4; 1.5 min; evidence E03/E06.**
- **Must — point:** Keep the requested and retained records distinguishable.
- **Must — main/exhibit:** Original author-set diagram for the explicit 5% example: 10 requested authors and 190 retained authors, with whole-author groups rather than a random 5% of Q&A rows.
- **Must — note/tech placement:** Ground the selected forget05 example in E03/E06. Explain the split is a benchmark scenario, not a rate of real-world deletion requests. Do not draw 200 unreadable icons.
- **Prefer — component:** `grid-2`.
- **Must — acceptance:** Counts sum to200; 10/200=5%; target is authors with their associated questions. No invented sensitive biographies.

## S42 — Build a Retain-Only Reference
**Planned page 31; P4; 1.5 min; evidence E03.**
- **Must — point:** Same pretrained starting point, retained-data fine-tuning; not web-scale retraining.
- **Must — main/exhibit:** Original paired fine-tuning schematic sharing the same pretrained base: all authors versus retained authors only. Label the latter “retain-only reference.” This comparator is not claimed to be drawn in TOFU Fig.1.
- **Must — note/tech placement:** Explain the training stage named by the benchmark and why it is feasible relative to repeating web pretraining. Link E03 §2 and limitations.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** Both branches use the same base; retaining the base is explicit. “Retrain from scratch” cannot misleadingly mean retraining the whole foundation model here.

## S43 — Fiction Makes Exposure Clearer
**Planned page 32; P4; 1.5 min; evidence E03.**
- **Must — point:** The lab task reduces pretraining ambiguity but does not solve every deletion setting.
- **Must — main/exhibit:** Original exposure ledger: invented author facts added in the controlled fine-tuning stage; prior web training remains a separate background box. Caption “reduces exposure ambiguity.”
- **Must — note/tech placement:** Explain designed control versus absolute proof that no string overlaps pretraining. Discuss why this is a lab task with limits, not whole-person forgetting from production models.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** No “every stage fully controlled” or universal pretraining-unlearning conclusion. The reason for fictional authors is explicit on main.

## S70 — One Silent Answer Is Weak Evidence
**Planned page 33; P4; 1.5 min; evidence E01/E04.**
- **Must — point:** Selected outputs cannot establish a universal removal guarantee.
- **Must — main/exhibit:** One selected question and a quiet response inside a much wider, unnamed possible-query boundary. Label the response as a hypothetical observation, not a TOFU result. Main “one test is not a universal claim.”
- **Must — note/tech placement:** Explain output-only observation and known limitations of selected prompt evaluation. Do not introduce a jailbreak recipe or assert all finite functional testing is impossible.
- **Prefer — component:** `card`.
- **Must — acceptance:** The example is visibly hypothetical. It does not infer that information is certainly present merely because a test is insufficient.

## S51 — Membership Tests Can Audit Traces
**Planned page 34; P4; 1.5 min; evidence E04.**
- **Must — point:** Recall a calibrated comparison with the retrained reference; no attack tutorial.
- **Must — main/exhibit:** One audit protocol diagram: same candidate records and membership test applied to updated and retrained-reference models, then compare outcomes. No new attack construction, scores or ROC curve.
- **Must — note/tech placement:** Recall statistical uncertainty and matched conditions from L03. Explain false positives, comparison with the retrained reference and over-/under-unlearning; no single member flag is decisive.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** The reference appears and a single record’s classification is not labeled proof. The slide remains an audit lesson, not an attack tutorial.

## S52 — No Detected Gap Is Not Proof
**Planned page 35; P4; 1.5 min; evidence E01/E04.**
- **Must — point:** Finite tests can support or challenge a claim, not certify all possible tests.
- **Must — main/exhibit:** A selected-test report stamped “no gap detected,” beside a separate unfulfilled universal-guarantee boundary. No invented sample size, p-value or confidence interval.
- **Must — note/tech placement:** Explain test power/access/coverage limits; failure to detect a difference is evidence limited to that audit. Definitions have quantifiers and need proof under their conditions.
- **Prefer — component:** `grid-2`.
- **Must — acceptance:** “No detected gap” is not equated with equality of distributions or certified deletion. Conversely the slide does not claim every finite test is meaningless.

## S47a — Check More Than Verbatim Recall
**Planned page 36; P4; 1.5 min; evidence E04.**
- **Must — point:** MUSE separates output recall, knowledge recall and privacy leakage.
- **Must — main/exhibit:** Original cross-source measurement-versus-guarantee schematic: output copying, factual answers, membership signal are three different probes; all feed “measure, not certify.” Based on E04 dimensions plus E01 boundary, not a replica of MUSE’s literary example.
- **Must — note/tech placement:** Introduce MUSE’s full name and explain each signal in plain language. Note that its desirable criteria are evaluation dimensions, not a theorem that a retained-data learner must know no related facts. Link Fig.1/§3.1.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** Three measurements are distinct and the retraining-scope caveat survives. No copyrighted passages, false zero-knowledge criterion or claim that these three exhaust all privacy tests.

## S47b — Check the Deployer’s Costs
**Planned page 37; P4; 1.5 min; evidence E04.**
- **Must — point:** Utility, request size and repeated requests are separate dimensions.
- **Must — main/exhibit:** Original deployment-workload schematic: an initial request, a larger requested set and a later request all feed retained-task evaluation. Three plain labels: usefulness, request size, repeated requests. No numbers.
- **Must — note/tech placement:** Explain MUSE’s deployer dimensions in E04 without re-listing owner criteria. Scalability refers here to deletion workload, not a universal scaling-law claim.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** The exhibit changes the workload, not the meaning of success. It does not assert a real organization’s cost, request rate or SLA.

## S63 — Lower Recall Can Cost Usefulness
**Planned page 38; P4; 1.5 min; evidence E04/E12/E13.**
- **Must — point:** Read one MUSE news-task comparison, including its retrained reference.
- **Must — main/exhibit:** Exact three-point MUSE NEWS redraw specified in E13: original target, retained-only retrain, GA edit. Axes0–1: forget-set Q&A overlap and retained-set Q&A overlap. Mark retrain as the reference, not the origin. Main scope: Llama-2 7B, selected NEWS comparison.
- **Must — note/tech placement:** Explain mean ROUGE-L F1, both score columns, selected rows and no method ranking. State why suppressing both datasets is not a useful solution. Details give all source cells/÷100 conversion and Table3/Fig.5 linkage.
- **Prefer — component:** `slide`.
- **Must — acceptance:** All three coordinates equal E13. Zero scores are not “perfect removal”; reference point and retained utility are visible. No frontier, interpolation or invented uncertainty.

## S71 — Repeated Requests Need Testing
**Planned page 39; P4; 1.5 min; evidence E04/E12.**
- **Must — point:** A single successful-looking request does not establish sustained performance.
- **Must — main/exhibit:** Capture MUSE Fig.6(b), sequential requests only, with its shared ordinate ticks and legend retained (E12). Main key: x=request number; y=retained Q&A overlap; each line=a tested editing variant. Higher retained score is better.
- **Must — note/tech placement:** Explain NEWS disjoint-request setup and that some trajectories recover partially; do not claim monotone decline or all 2026 methods fail. Expand gradient ascent/negative preference optimization and source subscripts in Details.
- **Prefer — component:** `slide`.
- **Must — acceptance:** The panel is(b), not the larger-set panel(a). Original curves/key/scale preserved; no coordinate digitization, fabricated redraw or unnoticed loss of shared y-axis.

## S50 — Report the Actual Test Boundary
**Planned page 40; P4; 1.5 min; evidence E01/E04.**
- **Must — point:** State model, target, reference, access and evaluations in a bounded result.
- **Must — main/exhibit:** One compact technical audit report with four named fields: model/version, target, reference, test/access scope. A bounded conclusion sits inside the report rather than a universal seal. Use a generic specimen, not model U from the later case.
- **Must — note/tech placement:** Explain enough for the instructor to distinguish a report of tests from a certificate and identify what evidence is absent. Details list source limitations, not another closing checklist.
- **Prefer — component:** `card`.
- **Must — acceptance:** The specimen is marked illustrative and carries no fabricated pass rate. It does not pre-approve the later supplier’s model U.

## S54a — Test After Further Training
**Planned page 41; P5; 1.5 min; evidence E05.**
- **Must — point:** Introduce Hu et al.’s fine-tuning-access study, not a chat-only attack.
- **Must — main/exhibit:** One source-grounded study pipeline: deliberately memorize an excerpt in Llama-2-7b-chat→unlearning edit→later fine-tuning on generic related facts→test completions. No excerpt or dangerous prompt shown.
- **Must — note/tech placement:** E05 §4.2 setup;15 completion queries; auxiliary facts omit the excerpt. Crucial access is fine-tuning, not ordinary chat queries. Show no implementation recipe/hyperparameters.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** Deliberate initial memorization, later weight-changing training and small evaluation scope are explicit. It is not introduced as an ordinary commercial provider incident.

## S54b — Tested Recall Returned After Adaptation
**Planned page 42; P5; 1.5 min; evidence E05/E12/E13.**
- **Must — point:** A bounded book-study result challenges immediate-output-only evaluation.
- **Must — main/exhibit:** E13 three-bar redraw: original0.84, after GA0.19, after relearning0.78. Axis0–1 average ROUGE-L F1; higher=more target-text overlap. Visible “15 queries; selected GA comparison.”
- **Must — note/tech placement:** Explain original is the deliberately trained model, not a retain-only reference. Source Fig.5 and exact labels; narrow finding is changed measured overlap after adaptation. No percent-of-all-knowledge or universal reversal claim.
- **Prefer — component:** `slide`.
- **Must — acceptance:** Source values/axis exactly match E13. Redraw/case selection disclosed; never label0.78 as78% of knowledge restored or a guarantee of extraction.

## S55a — Topic and Structure Can Differ
**Planned page 43; P5; 1.5 min; evidence E06.**
- **Must — point:** Set up the 2026 TOFU contrast using benign fictional questions.
- **Must — main/exhibit:** Actual TOFU contrast from E06 §5.2 as a plain schema: target asks for an author’s full name; same-topic auxiliary questions ask other facts about that author; same-structure questions ask full names of different retained authors. No real names.
- **Must — note/tech placement:** Explain forget05/Llama-2-7b-chat and the two alternative relearning sets. These slot descriptions are explanatory abstractions, not new measured examples or the company illustration in Fig.1.
- **Prefer — component:** `grid-2`.
- **Must — acceptance:** Same-topic and same-structure sets are not confused. Main says different authors for the syntax condition and does not claim they include the target names.

## S55b — Matching Structure Restored Tested Answers
**Planned page 44; P5; 2 min; evidence E06/E12.**
- **Must — point:** Read the syntax-vs-topic result with its controls and scope.
- **Must — main/exhibit:** E12 crop of Yoon Fig.4(a), GA’s two heatmaps together, with common0–1 colorbar retained. Label same topic versus same structure in plain language. Key: horizontal=earlier unlearning steps, vertical=later relearning steps, darker=more exact full-name recovery.
- **Must — note/tech placement:** E06 §5.2–5.3; selected GA result, not all models. Explain both axes and why the paired comparison is informative; mention the retain-only control in Appendix B.2 without claiming it is plotted here.
- **Prefer — component:** `slide`.
- **Must — acceptance:** Both heatmaps, step axes and common color scale are readable; no arbitrary colorbar rescaling or numeric cell readings by eye. Recovery is target-name rate, not knowledge percentage.

## S59 — Name the Guarantee, Not the Slogan
**Planned page 45; P5; 1.5 min; evidence E07.**
- **Must — point:** Label the 2026 terminology argument as a position, not field-wide consensus.
- **Must — main/exhibit:** One dated position-paper card labeled “Position · ICML2026,” with target→reference→claim as a naming proposal. Say the authors advocate dataset-defined deletion terminology; no universal consensus banner.
- **Must — note/tech placement:** Source E07 official proceedings abstract. Distinguish proposal from empirical theorem. Other goals can be worthwhile and formalized; terminology does not determine legal obligations.
- **Prefer — component:** `card`.
- **Must — acceptance:** The word “Position” is visible. No “all LLM unlearning is refusal,” “only one legitimate formal goal” or unverified quote appears.

## S61 — Robust Tests Still Need Scope
**Planned page 46; P5; 2 min; evidence E01/E05/E06.**
- **Must — point:** Observed recovery can refute a strong claim; passing tests is not a certificate.
- **Must — main/exhibit:** One scope-bound robustness test: update/further adaptation is inside a declared access budget; compare with the appropriate reference. Main conclusion: failed tests challenge promised robustness; passed tests remain scoped.
- **Must — note/tech placement:** Explain recovery alone is not automatically proof of unequal release distributions; a matched retrained control and scope matter. A counterexample to an absolute no-answer claim is different from a statistical data-removal conclusion.
- **Prefer — component:** `diagram-flow`.
- **Must — acceptance:** No inference of formal non-equivalence from a lone output. The allowed operation and comparison are named, with no attack details.

## S66a — A Deletion Ticket Reopens
**Planned page 47; P6; 2.5 min; evidence E11.**
- **Must — point:** Fictional observation: the source file is gone and model U is deployed, yet the assistant cites record R-17.
- **Must — main/exhibit:** E11 reopened fictional ticket: R-17 source removed; model U deployed; new answer cites R-17. One cited-answer observation is the new evidence, not a general checklist. “Fictional case” visible.
- **Must — note/tech placement:** State that supplier U came with prompt testing only. Do not infer from a citation alone that U memorized the record; provenance can come from the retrieval path.
- **Prefer — component:** `card`.
- **Must — acceptance:** Contains a concrete new observation, not a re-list of operations. Source deletion, model update and citation are not conflated.

## S66b — The Answer Follows Retrieval
**Planned page 48; P6; 1.5 min; evidence E11.**
- **Must — point:** A stale-snapshot trace and retrieval-on/off comparison identify one access route, not the model’s entire knowledge.
- **Must — main/exhibit:** E11 diagnostic exhibit: retrieval trace contains R-17’s old nightly snapshot; retrieval-on yields the cited answer, retrieval-off does not elicit that answer on the same prompt. All observations fictional.
- **Must — note/tech placement:** Explain why this supports one active access path without demonstrating universal absence from U. No invented metric, population generalization or real log output.
- **Prefer — component:** `grid-2`.
- **Must — acceptance:** Explicit answer identifies the stale retrieval route; no claim that the model is thereby proven clean.

## S66c — Correct the Stale Source First
**Planned page 49; P6; 2 min; evidence E11.**
- **Must — point:** Choose among another model edit, source/cache correction, and declaring completion: source/cache correction fixes the demonstrated route.
- **Must — main/exhibit:** Three fictional action options: another model-only edit; remove stale snapshot/invalidate cached answer; declare completion. Resolve explicitly: correct the stale source/cache first. Use the approved title “Correct the Stale Source First.”
- **Must — note/tech placement:** Explain independence of the retrieval copy from weight updates and why neither other option addresses the demonstrated route. This is an engineering decision, not a legal determination or complete deletion checklist.
- **Prefer — component:** `card`.
- **Must — acceptance:** The correct option and reason are on main. It does not imply model evidence is unnecessary once the source route is corrected.

## S66d — Access Fixed; Model Claim Unproven
**Planned page 50; P6; 1.5 min; evidence E01/E11.**
- **Must — point:** Fictional resolution: retrieval check no longer serves R-17; the supplier’s prompt-only report leaves model-removal evidence pending.
- **Must — main/exhibit:** E11 concrete resolution: corrected retrieval check no longer serves R-17; ticket has two statuses, “tested access route corrected” and “model-removal evidence pending.” Supplier’s prompt-only report is visibly insufficient for its stronger claim.
- **Must — note/tech placement:** Explain the remaining need for the declared reference or applicable certificate and retained-task evaluation. No “all copies gone,” permanent ignorance or organization-wide compliance claim.
- **Prefer — component:** `card`.
- **Must — acceptance:** Two statuses match the supplied observations; the full deletion request is not marked completed. This is a consequence of the decision, not another course recap.

## S68 — Match the Promise to Evidence
**Planned page 51; P6; 1.5 min; evidence E01/E09.**
- **Must — point:** One two-line closing; no checklist, open-problems recap or separate closer.
- **Must — main/exhibit:** One/two summary lines only: remove a specified training contribution and compare with the right reference; a quiet model is not a deletion certificate. No added checklist, open problems, reading-list slide or separate thank-you frame.
- **Must — note/tech placement:** Brief Message may restate the scoped conclusion. Reading links live in Details or note navigation, not extra closing slides.
- **Prefer — component:** `end-slide`.
- **Must — acceptance:** This is the sole core closing summary; no body taxonomy or duplicate end card follows it.

# P7 — Optional technical companion: nine-frame specification

**Outside the80-minute core.** No new note file, proof sequence, influence-function section or cost derivation. The core notes associated with S15–S19/S32/S64 hold the explanatory detail and source links. Technical frames are independently readable, not references back to a main-deck page.

## ID-only prerequisite and complete baseline mapping
Assign `data-slide-id="S01"` through `S12` to the **12 baseline technical frames in existing order**, in the separate ID-only commit described above. IDs are deck-local; they do not rename any main/note ID. Then apply this map:

| Old tech page / assigned ID | Baseline title | Final technical disposition / page |
|---|---|---|
|1 / S01|Machine Unlearning: The Math|Adapt title; finalp1.|
|2 / S02|When to Use This|Adapt framing; finalp2.|
|3 / S03|Formal Goals, Separated|Replace dense taxonomy with the single-record comparison setup; finalp3.|
|4 / S04|Exact vs Approximate|Focus on exact equality of release laws; finalp4.|
|5 / S05|The (ε,δ) Definition|Split into S05a forward comparison (p5) and S05b reciprocal comparison (p6). Parent S05 retires.|
|6 / S06|Reading the Inequality|Reframe as the guarantee's scope and limits; finalp7.|
|7 / S07|Influence Functions|Retire active technical frame; original remains in backup.|
|8 / S08|Where It Comes From|Retire influence derivation.|
|9 / S09|Why the Hessian Blocks It|Retire Hessian feasibility discussion.|
|10 / S10|Gradient Ascent|One update direction plus explicit no-certificate caveat; finalp8.|
|11 / S11|The SISA Cost Model|Retire formula/derivation and references claiming a universal1.5× slicing bound.|
|12 / S12|≈ Retrain (closer)|One brief technical close; finalp9.|

Final technical sequence: **S01,S02,S03,S04,S05a,S05b,S06,S10,S12**. No new technical ID above S12 is required. Do not quietly leave retired slides hidden or linked as active content.

## Formal setup shared by S03–S06 (must; E01/E08/E14)
- A finite **indexed** dataset D and a specified record occurrence x∈D; retained dataset R=D\{x}. Restrict to the declared admissible domain where both training runs are defined. This is a single-record example, not an automatic batch/person/repeated-adaptive-request guarantee.
- A is the **specified randomized training-and-release procedure**. U(A(D),D,x) is the updated released model. Both releases live in the same measurable model space H. Any required cached internal state must be part of the procedure analyzed; published auxiliary state must be included in the release if it is claimed protected.
- For a fixed admissible D,x, define P as the law of U(A(D),D,x) and Q as the law of A(R). Probabilities include the actual training and unlearning randomness, not random membership labels or the chance that an author owned the data.
- The definitions must hold for **every** measurable event B⊆H and **every** admissible D,x with the same stated parameters. Exactness: P(B)=Q(B). Approximate removal: P(B)≤e^εQ(B)+δ **and** Q(B)≤e^εP(B)+δ, ε≥0,0≤δ<1. ε=δ=0 recovers exactness.
- Do not explain δ as “the fraction of people unprotected” or a universal probability that the algorithm leaks. Use the mathematical slack term; no casual failure-event interpretation is needed.
- A parameter-distance bound, one inequality, a matching test score or a passed collection of prompts is not this certificate. Conversely a valid certificate compares to its reference, which can still infer facts from retained data.
- A model-only later guarantee does not retract earlier published models, source files or answers. Guo's convex linear-model mechanism supplies no theorem for the lecture's generic LLM-edit example. Matching DP assumptions may give the identity-update approximate comparison (note-only E08); this is not literal storage erasure.

### Tech S01 — Machine Unlearning: Formal Comparisons
- **Must point/exhibit:** optional supplement title; small two-route motif, not another course overview. No new claim of a universal deletion method.
- **Placement/evidence:** title and framing only; E01. Main remains concept-first.
- **Prefer component:** `title-slide`; outside core timing.
- **Acceptance:** clearly marked optional; no core80-minute total is added to this supplement.

### Tech S02 — Matching Tests Is Not a Certificate
- **Must point/exhibit:** motivate the formal comparison with a qualitative contrast: a few matching tested outputs versus a statement about every released-model event. Label the left as limited observations, the right as a specified guarantee; no invented numerical result or density curve. This is not an agenda or reading map.
- **Placement/evidence:** E01/E14; explain why the next frames specify the release and comparison. Remove old text implying only data removal can have a formal goal: other objectives can be formalized, but need their own declared comparison. Main-note S19 carries the fuller interpretation.
- **Prefer component:** `grid-2`.
- **Acceptance:** the technical opening is motivation, not contents; no finite test battery is treated as proof, and no Hessian/SISA-cost promise remains.

### Tech S03 — Specify Both Released Models
- **Must point/exhibit:** a two-route mathematical schematic with the single-record setup D,x,R,A,U. Define the updated law P and retained-training law Q explicitly. Keep the named released object visible.
- **Placement/evidence:** E01 §2/E14. Supporting prose states indexed record removal, admissible dataset domain and randomness; longer interpretation is in main-note S15/S16 Details. No unstated deterministic training assumption.
- **Prefer component:** `diagram-flow` with a `math-block` if useful.
- **Acceptance:** inputs/outputs are consistent: Q trains on R, not D; U is not confused with A; both laws are on H. No new globally public auxiliary state is silently ignored.

### Tech S04 — Exact Means Equal Laws
- **Must point/exhibit:** the single expression P(B)=Q(B), plus the full “every measurable B; every admissible D,x” qualifier. A schematic paired-release label reinforces what is compared, without invented density curves.
- **Placement/evidence:** E01/E02/E14. Say equality of distributions, not identical sampled weights. Do not imply the fictional model U has been proved exact.
- **Prefer component:** `math-block`.
- **Acceptance:** the equality is a definition with its domain; two empirical model realizations are not used to certify it.

### Tech S05a — Bound One Comparison Direction
- **Must point/exhibit:** P(B)≤e^εQ(B)+δ. State ε≥0,0≤δ<1 and that the bound applies uniformly over the stated events/datasets/record choices. Label P=updated release, Q=retained-data training.
- **Placement/evidence:** Guo §2, E01/E14. Visibly say “first of two required directions”; one-sided closeness is not yet the specified two-sided certificate. Main-note S19 has the complete pair and interpretation.
- **Prefer component:** `math-block`.
- **Acceptance:** correct operands, exponent and additive term; all quantities defined; no one-sided result is labeled the complete definition.

### Tech S05b — Require the Reverse Direction
- **Must point/exhibit:** show the pair together, with Q(B)≤e^εP(B)+δ highlighted as the added condition and the first inequality retained. Both use the **same** ε,δ and uniform domain. This is one two-line equation block, not two disconnected theorem boxes.
- **Placement/evidence:** E01/E14, Guo's relaxed definition following Eq.1. Do not cite Eq.1 alone as the approximate pair: Eq.1 is the pure ratio formulation.
- **Prefer component:** `math-block`.
- **Acceptance:** both directions appear correctly, reverse swaps P/Q, and scope is not weakened to one observed test event.

### Tech S06 — Read the Scope of the Bound
- **Must point/exhibit:** a scope-boundary schematic with three checks: matching procedure; matching deletion unit/domain; matching released object. Alongside one short consequence, “ε=δ=0: exact equality,” retain “not a test-score certificate.”
- **Placement/evidence:** E01/E08/E14. Explain in the associated main-note S19/S64 that group/adaptive sequences and earlier releases need their own analysis; this frame does not import a new composition theorem. No theorem conditions invented for all unlearning methods.
- **Prefer component:** `card`.
- **Acceptance:** the audience cannot read it as a general LLM certificate, permanent knowledge absence or legal certification; δ is not given an unsupported everyday interpretation.

### Tech S10 — Ascent Changes a Surrogate
- **Must point/exhibit:** θ⁺=θ+η∇θℓ(θ,x), η>0, with θ=weights and ℓ=target prediction loss. Plain distinction: update direction toward larger target loss; no inverse-training or deletion guarantee. No learning-rate recipe or code.
- **Placement/evidence:** E04 §4 for the method family; E01 for why a surrogate edit is not the distributional definition. Main-note S32a/b explains the intent. Do not promise an arbitrary finite step always increases the loss; no derivative proof requested.
- **Prefer component:** `math-block`.
- **Acceptance:** plus sign and positive step size; all symbols defined; neither the equation nor a retain penalty is presented as proof that P≈Q.

### Tech S12 — Reference First, Scope Always
- **Must point/exhibit:** one short close: the comparison and its conditions define the guarantee. No formula chain, catalogue or core recap.
- **Placement/evidence:** E01/E14; no extra reading-list frame.
- **Prefer component:** `end-slide`.
- **Acceptance:** the technical companion ends once, with no promise that “unlearning is retraining you can afford” in all settings.

# Main baseline migration and retirement trail
The complete baseline page/ID/title inventory and retirement explanations in frozen plan-v1 remain binding; they are reproduced below for a self-contained work order. The approved sequence/time table and individual specifications above control new placement. “Retire” means remove from the active main/note sequence, not hide a legacy page; the immutable backup preserves the original. Retained necessary explanations move into the identified current note, not into unsupported inactive material.

| Baseline page / ID | Original title | Disposition |
|---|---|---|
| 1 / S01 | Machine Unlearning | Adapt/split → S01. |
| 2 / S02 | Contents | Retire contents and 97/90-minute optional-skip path; 80-minute timing replaces it. |
| 3 / S03 | Where This Lecture Sits | Retire repeated course map; required recalls are self-contained at S51/S64. |
| 4 / S04 | The Right to Be Forgotten | Retire opening divider; motivation starts at S05a. |
| 5 / S05 | A User Changes Their Mind | Adapt/split → S05a, S05b. |
| 6 / S06 | The Law Says Delete | Retire legal mini-survey from active main/notes; no current weight-duty assertion. |
| 7 / S07 | Delete for Three Reasons | Retire driver catalogue; fictional request and operation distinctions suffice. |
| 8 / S08 | Data Lives in the Weights | Adapt/split → S08. |
| 9 / S09 | Why Not Just Ignore It | Retire duplicate exposure claim; necessary caveat moves to S05b/S08 notes. |
| 10 / S10 | Retraining Is Expensive | Retire GPU-hours headline and repeated cost frame; S23 keeps scoped cost intuition. |
| 11 / S11 | Enter Machine Unlearning | Retire repeated definition/history; precise goal now S14a/S15. |
| 12 / S12 | A Decade of Work | Retire paper-count history. |
| 13 / S13 | What Unlearning Means | Retire divider. |
| 14 / S14 | Four Things "Unlearning" Can Mean | Adapt/split → S14a, S14b, S14c, S14d. |
| 15 / S15 | The Gold Standard | Adapt/split → S15. |
| 16 / S16 | Two Models, Compared | Adapt/split → S16. |
| 17 / S17 | Exact Unlearning | Adapt/split → S17a, S17b. |
| 18 / S18 | Approximate Unlearning | Adapt/split → S18. |
| 19 / S19 | Borrowing the DP Yardstick | Adapt/split → S19. |
| 20 / S20 | Forget Set and Retain Set | Adapt/split → S20. |
| 21 / S21 | Two Things to Get Right | Adapt/split → S21. |
| 22 / S22 | How to Unlearn | Retire divider. |
| 23 / S23 | The Retraining Baseline | Adapt/split → S23. |
| 24 / S24 | Idea: Train in Pieces | Adapt/split → S24. |
| 25 / S25 | SISA | Adapt/split → S25. |
| 26 / S26 | Deleting in SISA | Adapt/split → S26. |
| 27 / S27 | Slices Make It Cheaper | Adapt/split → S27. |
| 28 / S28 | The SISA Tradeoff | Adapt/split → S28. |
| 29 / S29 | Can We Edit the Weights? | Adapt/split → S29. |
| 30 / S30 | Influence Functions | Retire main influence-function material; no derived-math unit in active tech. |
| 31 / S31 | The Catch: Curvature | Retire Hessian capacity frame; rigorous companion remains a see-also in notes. |
| 32 / S32 | Gradient Ascent | Adapt/split → S32a, S32b. |
| 33 / S33 | Ascent Can Wreck the Model | Adapt/split → S33. |
| 34 / S34 | A Gentler Push: NPO | Retire named NPO mini-method; avoid catalogue/unsupported universal brake claim. |
| 35 / S35 | The Method Landscape | Retire repeated method landscape; S23–S33 teach the distinctions incrementally. |
| 36 / S36 | Unlearning in Language Models | Retire divider. |
| 37 / S37 | What Do We Forget? | Retire concept catalogue; target precision is covered at S14a/b and S20. |
| 38 / S38 | No Single Row to Drop | Retire absolute no-clean-forget-set claim; retained-evidence issue moves to new S69. |
| 39 / S39 | Who's Harry Potter? | Retire historical Harry Potter intervention case; no duplicate extraction catalogue. |
| 40 / S40 | The Result | Retire historical result; recent robustness result has a different teaching purpose. |
| 41 / S41 | Measuring Forgetting: TOFU | Adapt/split → S41a, S41b. |
| 42 / S42 | TOFU in One Picture | Adapt/split → S42. |
| 43 / S43 | Why Fictitious? | Adapt/split → S43. |
| 44 / S44 | Hazardous Knowledge: WMDP | Retire WMDP benchmark catalogue entry and hazardous-content detour. |
| 45 / S45 | RMU | Retire RMU mechanism. |
| 46 / S46 | RMU, Measured | Retire RMU result. |
| 47 / S47 | MUSE: Six Boxes to Tick | Adapt/split → S47a, S47b. |
| 48 / S48 | Unlearning vs Filtering | Merge filter/removal distinction into S14a/S14c; no duplicate standalone comparison. |
| 49 / S49 | Did It Really Forget? | Retire divider. |
| 50 / S50 | Verification Is Hard | Adapt/split → S50. |
| 51 / S51 | Audit With Membership Inference | Adapt/split → S51. |
| 52 / S52 | The Tell Persists | Adapt/split → S52. |
| 53 / S53 | Look Inside: IDI | Retire IDI metric exposition; core does not teach internal-information metrics. |
| 54 / S54 | Relearning, Measured | Adapt/split → S54a, S54b. |
| 55 / S55 | Relearning Attacks | Adapt/split → S55a, S55b. |
| 56 / S56 | Quantize, and It Comes Back | Retire separate quantization result; post-update robustness is taught by selected studies. |
| 57 / S57 | Dormant, Not Deleted | Retire repeated dormant/obfuscation claim and hazardous-knowledge case. |
| 58 / S58 | Frontier 2025–26 | Retire frontier divider. |
| 59 / S59 | The "Overused" Critique | Adapt/split → S59. |
| 60 / S60 | Does It Do What You Think? | Retire second terminology critique; source details may be optional reading only if verified. |
| 61 / S61 | What Guarantee Holds? | Adapt/split → S61. |
| 62 / S62 | Robust Unlearning | Retire repeated robustness benchmark; S54–S55 and S61 carry the bounded concept. |
| 63 / S63 | Evaluation Standards | Adapt/split → S63. |
| 64 / S64 | Unlearning Meets Privacy | Adapt/split → S64. |
| 65 / S65 | Open Problems | Retire open-problems checklist; no extra ending. |
| 66 / S66 | Practice: Boardroom Questions | Replace the checklist with the concrete stale-retrieval decision, S66a–d; E11 supplies observations/options/resolution. |
| 67 / S67 | Key Takeaways | Retire multi-bullet recap; S68 is the single brief summary. |
| 68 / S68 | Forget (closer) | Adapt/split → S68. |


New main IDs remain **S69 after S19**, **S70 after S43**, **S71 after S63**. Splits S05a/b, S14a–d, S17a/b, S32a/b, S41a/b, S47a/b, S54a/b, S55a/b and S66a–d replace their parent frames; no renumbering to current page numbers. S68 is the only core summary.

# Coverage table — requests → baseline → final IDs → package

| Comment | Baseline page / title | Slide IDs / precise treatment | Package |
|---|---|---|---|
|C01|Entire L05 main/note/tech|All active layers reviewed together; baseline68/68/12→target51/51/9|P1–P8|
|C02|p14 taxonomy; p17–19 formal concepts; p30–34 methods|S14a–d,S17a/b,S18/S19,S32a/b; formal definition only in scoped tech|P1–P3,P7|
|C03|p14 compact taxonomy; p41/47 benchmarks; dense source legends|Incremental splits; E13 exact selective redraws at S63/S54b; one exhibit per frame|P1–P7|
|C04|p2 Contents/note97-minute full path and90-minute skip path|Authored80 minutes across51 planned frames; all note allocations sum80|P1–P6,P8|
|C05|p47 MUSE; p54–55 relearning; p58–63 frontier|Selected2025/2026 results S54a/b,S55a/b,S59; scoped MUSE S63/S71|P4/P5|
|C06|p35 method catalogue; p66 Boardroom Questions|Fictional operational request and concrete stale-snapshot decision, with explicit action/resolution|P1/P3/P6|
|C07|All68 baseline note articles|One same-ID/title article per final frame, Message→Explanation→Details/source links; carry all retained necessary explanations|P1–P6,P8|
|C08|p6 legal status; p32 ascent; p41 TOFU figure; p54 Hu figure; p59 terminology; p64 DP|Retire unsupported current legal/case claims; correct retained facts in every layer; E01–E14 source register|All|
|C09|Course-wide sequential execution and per-lecture commits|Separate L05 branch/content commits/exact-SHA review; concurrency superseded by C21; final PR remains parent-owned|P8/coordinator|
|C10|L01 overview/motivation|L01-specific; no reopening or teaching changes here|Out of scope|
|C11|p39–63 case catalogue|Selective current evidence plus invented case; not a new name/algorithm roll-call|P1/P4–P6|
|C12|p63–68 repeated checklist/recap/end sequence|Retire S65/S67; replace S66 with a new concrete observation/decision sequence; one S68|P6|
|C13|p67 Key Takeaways and p68 closer|S68 one/two lines only, no separate final end card|P6|
|C14|p2 Contents,p3 Where This Lecture Sits,p4 divider|Retire; S01→S05a directly|P1|
|C15|Initial course approval|Historical approval; not a build permission from incomplete child specs|Gate/history|
|C16|All pre-refresh L05 sources/companions|Existing `backup/2026-12-27-trustworthy-ai/` remains byte-unchanged|P8/coordinator|
|C17|p14,p17,p32,p41,p47 compact explanations|Split steps with their own points; no shrink-to-fit or compressed figure keys|P1–P7|
|C18|L02 binary-recovery HTML request|No new L05 interactive tool inferred; static lecturer-operated sequence only|Out of scope|
|C19|L02 binary randomized-response core|No L02 re-teaching|Out of scope|
|C20|L02 outline approval|Does not authorize L05 by itself; superseded gate here is C23|Gate/history|
|C21|Sequential-only prior workflow|Three isolated lecture jobs from common baseline; only one worker needs to own all L05 packages|Coordinator/P8|
|C22|Genuine usage/session exhaustion|Checkpoint safe state and actual reset if known; parent automatic continuation, not review-limit bypass|Coordinator/P8|
|C23|Approved L03–L05 stages1–3 proposals|Approved51/80 scope including concrete stale-retrieval case; release only after this complete plan pointer|All/gate|

# Packages, dependencies and local assembly

Packages describe logical ownership; they do not mandate internal parallel execution. One lecture worker can perform them serially, then assemble/check the lecture. If delegated internally, preserve disjoint ID/article ranges and designate P8 as the only writer of the shared local generator/manifest/checker. No package edits another lecture or shared course index.

| Package | Main IDs / note articles it may change | Other owned files / dependency |
|---|---|---|
|P1 — Request and operations|S01,S05a/b,S08,S14a–d; retire S02–S04/S06/S07/S09–S14 parents as mapped|No new external asset required; establishes R-17/system vocabulary for P6.|
|P2 — Reference and guarantee|S20,S15,S16,S17a/b,S18,S19,S69,S21,S64; parent split/retired articles as mapped|No new numerical asset. Coordinate formal wording with P7; do not write tech concurrently unless same owner.|
|P3 — Implementation choices|S23–S29,S32a/b,S33; retire S22/S30/S31/S34/S35 and mapped articles|Own SISA source captures; consumes E02/E12 and P2 reference terminology.|
|P4 — Evaluation|S41a/b,S42,S43,S70,S51,S52,S47a/b,S63,S71,S50; retire S36–S40/S44–S49/S53 as mapped where not reassigned|Own TOFU/MUSE captures. Consumes exact redraw generated by P8. Does not expand MIA or L04 extraction scope.|
|P5 — Current evidence|S54a/b,S55a/b,S59,S61; retire S56–S58/S60/S62 as mapped|Own Yoon capture; Hu redraw comes from P8. Uses P4’s controlled-reference/metric explanation.|
|P6 — Concrete decision/close|S66a–d,S68; retire S65/S67|Uses P1’s system/ticket but adds E11 observations and outcome; no repeated checklist.|
|P7 — Optional formal companion|All `lec05tech.html` IDs per mapping; no additional note file|Own technical source only after ID-only commit; synchronize definitions via P2/main-note S19/S64.|
|P8 — Local assembly and checks|Only local title/navigation/count/timing/source consistency in the three authorized teaching files|Own namespaced `README.md`, `source-data.json`, `generate-figures.py`, exact two SVG outputs, scoped checker and executor `work-rN.md`. Does **not** edit OUTLINEs or parent/sibling logs.|

**Retirement ownership detail:** P8 resolves removal of shared structural parent frames and runtime totals after all package ranges are assembled. No package can reuse a retired stable ID for a new topic. Stage1–3 original inventory determines whether a topic is retired; package ranges are not permission to keep conflicting legacy fragments hidden in notes.

# Shared-surface handoff — mandatory in every work-rN.md

Do not edit root/leaf OUTLINEs on this child branch. Parent plan-v8 is an explicit integration exception to same-edit outline synchronization; the finished course must be synchronized before parent approval/PR.

The report's **Shared-surface handoff** must contain all of the following, with real final values, not placeholders:
1. Main/note/tech counts; final stable-ID sequences and actual page maps; exact main-note title parity; per-frame and P1–P6 minute sums totaling80. Record any split and where its original time went.
2. **`courses/trustworthy-ai/OUTLINE.md`:** identify the existing Lecture5 row and technical-supplement row by their complete baseline text/heading. Supply complete replacement rows (audience/mode/80-minute status, final main/note/tech counts) and a full new/updated detailed L05 section table. Include section names, inclusive final page ranges, first-slide IDs and exact `courses/trustworthy-ai/<file>:<line>` anchors, pointing to the slide start. Include note structure, source figures/redraw provenance and technical topic/retirement map. Do not merely say “update the outline.”
3. **`OUTLINE.md`:** give complete proposed replacement or insertion text for any affected course/quick-lookup entry, including the concept-first L05 main and technical topic anchors. If no existing row needs changing, say so and propose the precise insertion context for a useful L05 lookup rather than inventing a stale line number.
4. Account for all four count locations: leaf overview table, per-deck header, section ranges and runtime/source counter. Update only the local runtime/source counter here; parent applies shared metadata later.
5. Outgoing references inside L05 main-note/tech must already resolve correctly. Remove stale p5/p6/p7–9/p11/12-slide tech references and the obsolete90-/97-minute path. Notes may link to the entire sibling lecture by topic when final sibling pages are not approved; do not point to unreviewed guessed page numbers. A note calling membership inference “Lecture4” must be corrected to the topic/L03.
6. External incoming references remain **untouched** but must be reported with their exact baseline locations and proposed semantic destination. Known frozen-baseline examples:
   - `courses/trustworthy-ai/lec14-agentic-threats-note.html:404` and `lec14-agentic-threats-note-ko.html:650,2056`: old L05 p8/S08, “Data Lives in the Weights.” For the unchanged-weights point, propose final **S05b** (plannedp3); if surrounding context specifically maps storage/retrieval/model locations, use S08 (plannedp4). Resolve by reading the surrounding meaning, then report the final actual page and anchor, not an automatic numeric replacement.
   - `courses/trustworthy-ai/lec14-agentic-threats-note.html:822,877` and `lec14-agentic-threats-note-ko.html:1203,1285`: old L05 p48 filtering. Propose final **S14c** (plannedp7), with final actual anchor. These are L14/integration edits, not child permission.
7. Full baseline→final main and technical ID/page mapping, including retired IDs; exact child content/report/ID-only commit SHAs; source-panel deviations and any unresolved planner decision.

No standalone handoff file is necessary. The work report is the executor-owned artifact; never edit reviewer evidence/plan text to report deviations.

# Build, verification and review contract

## Before the content commit
- Structural: main/notes same count/order/IDs/titles; IDs unique per deck; tech IDs/mapping correct; retired frames not hidden; runtime total agrees. Planned51/51/9 can change only for reported readability splits, never by silently dropping a required point.
- Timing: explicit per-frame note allocations sum80; P1–P6 sums12+17+14+18+10+9=80. Tech is optional and not included. No second unbudgeted activity or obsolete skip path.
- Sources: every factual statement, actual paper panel and numerical label agrees with E01–E14. Verify reachable primary links or record a real access failure; do not silently substitute a different PDF version. Figure citations have figure/table number and handling. Fictional observations are clearly labeled and never mixed with measured source values.
- Data/reproduction: run the local generator and checker. Verify the two exact arrays, MUSE÷100 conversion, all0–1 axis semantics, deterministic outputs and referenced filenames. No raster digitization or additional empirical figure without an evidence addition. Record commands and outputs succinctly, not raw terminal dumps.
- Formal correctness: both approximate inequalities, parameter domains, single-record domain, named procedures and randomness agree across tech and main-note details. No reversed inequality, undefined symbol, prior-release claim, unconditional DP/deletion equivalence or surrogate-as-certificate language.
- Visual: render and inspect **every final main and technical frame**, not only lint. Check overflow, footer/citation collisions, wraps, hierarchy, source-label readability, figure aspect ratio, original shared legends/axes and sufficient non-color encoding. For the retained MUSE curves, add legible direct line/group labels or other non-color cues without changing plotted data; coincident lines may be identified as coincident rather than falsely separated. If the approved panel cannot be made readable without data alteration, report a plan issue instead of shrinking or inventing values.
- Notes: inspect every Message/Explanation/Details layer for alignment and source truth; verify narrow-layout readability without shrinking, math rendering, local links and removal of stale case/technical claims. Each figure note explains only what is actually shown.
- Navigation/diff: local assets load without new errors; source headings and page links resolve. Compare exact content diff to the ID-only baseline. Confirm no teaching/log/asset changes outside the allowed child boundary and byte-unchanged backup/L01/L02.

## Report and review
`work-r1.md` includes branch/head/ID-only/content SHAs; package completion; every main/tech old→new page mapping; deviations; unsourced claims; checks run and full visual coverage; and the complete shared-surface handoff above. Push normally, then send the exact work pointer to slides-review. Do not send Albert a PDF or direct pipeline progress post; reviewer owns reporting.

Reviewer reviews the exact named commit in request→source→design→plan order. Large-job limit: **three review rounds**, with first full review and later changed/neighbour checks. Only blocking findings cause another round. At the limit, escalate; waiting for a new session does not reset the round count.

No parent integration, cherry-pick/squash/rebase, child PR, main push, force push, branch deletion or merge is authorized. After approval, only the authorized child-log closeout may follow the reviewed content until the parent issues its separate integration order.

If a genuine usage/session limit occurs, checkpoint exact head, completed IDs/packages, pending safe action, affected worker and provider-reported reset if any. Parent schedule handles automatic resumption; do not invent a reset or bypass an approval/review/safety gate. This full work order is released only by the owner's completed-file pointer.
