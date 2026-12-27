# Lecture 05 — Machine Unlearning: stages 1–3 proposal, version 1

**Stages1–3 proposal: awaiting Albert's approval. Not an implementation work order.**

- Job: `2026-12-27-trustworthy-ai-lec05-unlearning`; size **large**.
- Frozen baseline: `f781750171f2b76f57b30e35db03f61e558236ec`.
- Teaching sources: `courses/trustworthy-ai/lec05-unlearning.html`, `lec05-unlearning-note.html`, `lec05tech.html`.
- Baseline: **68 main frames, 68 matching note articles, 12 technical frames**. Main/note already carry S01–S68; technical frames have no IDs. A distinct ID-only implementation commit must precede tech changes, after authorization.
- Duration target: **80 minutes**, including transitions and the lecturer-led fictional case. Frame target: **51 incremental frames**, not a cap or quota. The reduction from 68 removes divider/recap walls and a paper catalogue; no retained explanation is compressed to save pages.
- Shared leaf/root OUTLINEs are parent-integration-owned under plan-v7. Children supply a proposed delta and exact anchors in the eventual work report; no concurrent edits to shared files.

## Summary
Start with an ordinary deletion ticket, then distinguish four operations people call “forgetting.” Establish the retrained reference before discussing implementations. Teach planned local retraining and heuristic editing as distinct approaches, then use one controlled benchmark story and bounded 2025–26 results to show what an evaluation can—and cannot—establish. End with a concrete decision: a removed document still appears through a stale retrieval snapshot despite a claimed model update. Diagnose that newly supplied evidence, choose the appropriate immediate action, and state what remains unproven; then close in two lines.

This replaces a 97-minute full deck / 90-minute optional-skip path with an authored 80-minute core. It removes the opening contents and course-map wall, duplicated summary/checklist endings, heavy influence-function math, and overlapping case catalogues. More complex ideas become successive sparse frames. The teaching focus is engineering judgment, not compliance advice or a survey of algorithms.

# Stage 1 — Scope, audience and objectives

## Audience / mode
Mixed-background graduate students with daily jobs; no optimization, statistical hypothesis-testing or legal background assumed. **Concept-first engineering:** everyday example → visual mechanism → precise scope. Preserve English. No compulsory activity, assignment, coding, new interactive tool, or PDF delivery is implied.

By the end, students should be able to:
1. Translate a request to “forget” into a specified operation and deletion target.
2. Explain why a data-removal claim needs a training recipe and retained-data reference, and why exactness concerns distributions rather than one pair of weight vectors.
3. Contrast deletion-friendly training with later heuristic edits without mistaking reduced likelihood for an inverse training operation.
4. Read a result in terms of forgetting, retained utility, access assumptions and robustness checks; identify what was not tested.
5. Ask for a bounded technical report rather than treating a benchmark score as universal deletion or legal compliance.

## Included
- Fictional workplace assistant with independently specified retrieval and fine-tuning routes.
- Four operations, introduced separately: training-data removal, behavior suppression, output filtering, source-access revocation. They can be combined; this is a teaching decomposition, not an exhaustive taxonomy.
- Specified retraining reference, training randomness, exact vs certified approximate vs empirical evidence, and retained usefulness.
- SISA as planned structural locality; a simple loss-increasing edit as a heuristic illustration, without derivatives or an algorithm competition.
- TOFU as a controlled fine-tuning test, a focused MUSE evaluation/result, and bounded 2025/2026 relearning evidence.
- Brief course-continuity recalls only: membership audit and DP/removal comparison.
- A final fictional stale-retrieval incident with supplied observations, competing actions and an explicit answer; no invented empirical metric or provider commitment.

## Excluded / consciously retired
- Current jurisdictional interpretation, blanket “the law requires weights to change” or “no weight-level duty” claims, provider deletion/retention promises, lawsuit outcomes, compliance advice. Baseline S06's legal mini-survey is removed from the active core and notes rather than updated from memory.
- Publication-count history, a new method catalogue, all the original Harry Potter/WMDP/RMU/IDI/quantization/onion-effect case sequences. TOFU and the relearning papers are retained only for their teaching jobs below.
- Gradients/Hessians/influence-function derivations, NPO optimization, SISA expected-cost arithmetic, formal proof sequences and p-value derivations. The rigorous privacy-course W12/W13 material is not imported into this mixed-background course.
- Repeating L03's attack construction or L04's extraction catalogue. No dangerous prompts, extraction recipes, literary passages, sensitive personal data, or bypass implementation.
- New demo HTML: C18–C20 were L02-specific. Simple lecturer-led diagrams suffice here; a future request can scope a new tool separately.

## Continuity decisions
| Prerequisite / nearby topic | Decision for L05 |
|---|---|
| L02: differential privacy and release boundary | One short comparison (S64), no definition derivation. Guo's identity-update relationship is note-only and precisely scoped (E08). |
| L03: uncertain membership inference | Recall only at S51–S52: audit against a reference with false-positive awareness; no shadows/LiRA/ROC lesson. |
| L04: observed extraction / memorization evidence | One sentence in the note where required. The Hu study teaches a post-update robustness boundary, not a second extraction case catalogue. |
| Privacy W12/W13 data removal | Adapt the retraining-reference discipline; defer all formal proof/influence/NPO content. It is a scope map, not evidence. |
| ICML 2026 position talk | Scope/terminology reference only; factual support is the published primary source E07. |

## Survey boundary
Primary literature verified through **27 December 2026**. This proposal selects foundational definitions/SISA, a controlled 2024 benchmark, a 2025 evaluation paper and robustness study, and a 2026 controlled follow-up/position. It does not assert a comprehensive state-of-the-art ranking. Evidence entries E01–E11 record scope and unresolved omissions. No omitted old case is silently treated as verified current information.

# Stage 2 — Evidence map and factual repairs

| Teaching claim | Evidence | Main placement | Detail boundary |
|---|---|---|---|
| Dataset deletion is not automatically a trained-model update | E09; E01 | S05a–S08 | Explicit fictional system, no claim that every record is recoverable. |
| Four operations need different evidence | E07/E09 | S14a–S14d | No strict hierarchy; filters can help without proving removal. |
| Counterfactual retraining is the data-removal reference | E01/E02 | S15–S19 | Same specified procedure, distribution not one deterministic weight vector. |
| Retained data may support the same fact | E09 | new S69 | Deletion is not universal ignorance; no universal legal inference. |
| SISA localizes replay but changes the training recipe | E02 | S24–S28 | Reference is SISA-on-retained-data, not arbitrary monolithic training. |
| Editing likelihood is not reversing training | E01/E04 | S32a–S33 | A lower answer score is a measured behavior, not an unlearning certificate. |
| Controlled fine-tuning gives an attainable reference | E03 | S41a–S43 | Pretrained base fixed; not full pretraining deletion. |
| Success has multiple measured dimensions | E04 | S47a/b, S63, new S71 | One news-task result and repeated-request panel; scoped to evaluated models/methods. |
| Later fine-tuning can expose a weak claim | E05/E06 | S54a–S55b | Setup before result, access requirements visible, tested cases only. |
| Terminology is a substantive current debate | E07 | S59 | “Position” visible; no consensus claim or caricature that all LLM unlearning is refusal. |
| DP and unlearning are not interchangeable | E08 | S64 | Notes distinguish the compared procedures; no re-teaching L02. |

**Mandatory baseline corrections in the retained layers:**
1. S05/S08/S09: “Alice trace remains” / “risk ... is not [open]” must not imply every trained record is identifiable. Say that deleting a stored record leaves the model unchanged; the remaining exposure needs testing.
2. S15–S19/S23: name the retraining algorithm, randomness and release. A parameter-space nudge or a passing test is not a distributional certificate. Approximate need not mean uncertified, and speed is not a universal guarantee ladder.
3. S25–S28: preserve SISA's precise reference and dependency assumptions on the main slide; do not leave them only in the note.
4. S32: replace “descent learns; ascent undoes” with an explicit heuristic likelihood change. Do not imply the optimizer can simply be run backward.
5. S37/S38 taxonomy: no categorical “LLMs have no clean forget set”; TOFU itself supplies one. A concept-only request may lack a specified training forget set; this is a scope choice, not an impossibility theorem.
6. S41: published TOFU figure numbering differs from the baseline caption. Use verified Fig.1 for the pipeline; do not reuse the old Fig.6-as-scatter attribution.
7. S51–S52: no member flag or non-detection proves success/failure by itself. The retrained reference and calibrated comparison matter; over-unlearning may also be detectable.
8. S54: baseline Fig.2 is a pipeline, not the book-result figure. The retained empirical display is published Fig.5 with its 15-query, ROUGE-L and fine-tuning-access scope.
9. S55/S59: separate the 2026 empirical syntax study from the terminology position; avoid “any unrelated text works” and “only this branch deserves the word” as neutral fact.
10. S64: remove “DP ... so little to delete” and the onion-effect detour. Compare two technical questions without asserting either solves storage deletion, historical releases or legal obligations.
11. Tech pp.2–3: do not say only data removal has any formal goal, or that every concept-level task can never have a retrained reference. Other objectives can be formalized; what is absent from an unspecified concept request is a declared dataset-defined counterfactual. Distinguish the target instead of asserting an impossibility.

# Stage 3 — Argument, title sequence and time

**Argument:** A defensible removal promise names the target and reference, uses a procedure suited to that target, and reports evidence with its limits. Silence on a prompt is not a deletion certificate.

| Block | Role in the argument | Frames (target) | Minutes |
|---|---|---:|---:|
| A | Turn the deletion request into a precise operation | 8 | 12 |
| B | Establish the reference and what a guarantee means | 10 | 17 |
| C | Compare planned locality with heuristic editing | 10 | 14 |
| D | Evaluate a controlled task, not just a quiet answer | 12 | 18 |
| E | Use current results to test robustness and claims | 6 | 10 |
| F | Diagnose a new stale-retrieval observation, choose the fix and resolve the ticket; close once | 5 | 9 |
| **Total** | **Transitions, figures and case teaching included** | **51** | **80** |

Blocks are planning units, **not six mandatory divider slides**. No opening contents or course-map slide. Title → fictional request directly. Students are not required to answer live questions; the lecturer supplies the example and its resolution.

## Proposed title sequence
**Targets, not final markup/layout instructions.** Splits preserve their parent ID and get suffixes. New IDs are S69–S71. The table's points are the required communication intent, not mandatory body copy. Each retained content slide needs one readable exhibit; stage4 will specify figure handling and exact acceptance checks after approval.

| New page | Block | Stable ID | Proposed title | Min | Point | Evidence |
|---:|:---:|---|---|---:|---|---|
| 1 | A | S01 | Machine Unlearning | 0.5 | A specified deletion request, not magical erasure. | E09 |
| 2 | A | S05a | Please Remove This Record | 1.5 | Start with a fictional employee request to an internal assistant. | E09 |
| 3 | A | S05b | Deleting Files Leaves Weights Untouched | 1.5 | A storage operation does not update an already-trained model. | E09 |
| 4 | A | S08 | Locate the Copies First | 1.5 | Separate training data, retrieval source and deployed model in the fictional system. | E09 |
| 5 | A | S14a | Remove a Training Contribution | 1.5 | Name records and compare the updated model to an appropriate retrain. | E01 |
| 6 | A | S14b | Suppress a Tested Behavior | 1.5 | Fewer unwanted answers is a behavioral objective, not by itself data deletion. | E07/E09 |
| 7 | A | S14c | Filter the Released Answer | 1.5 | A wrapper can block output without changing the underlying model. | E09 |
| 8 | A | S14d | Revoke a Live Source | 2.5 | Stopping retrieval is an access change; previously trained information is separate. | E09 |
| 9 | B | S20 | Name Forget and Retain Sets | 1.5 | Define the requested records and the remaining dataset explicitly. | E01/E03 |
| 10 | B | S15 | Retrain Without the Requested Records | 2 | The reference uses the specified training recipe on the retained dataset. | E01 |
| 11 | B | S16 | Compare Two Training Routes | 1.5 | Full training then removal is compared with retained-data training. | E01 |
| 12 | B | S17a | Training Can Vary Across Runs | 1.5 | Random training can produce different models even on the same dataset. | E01/E02 |
| 13 | B | S17b | Exact Means Matching Distributions | 1.5 | Exactness does not demand identical parameters in two sampled runs. | E01/E02 |
| 14 | B | S18 | Approximate Needs a Stated Rule | 1.5 | A formal distribution bound differs from a heuristic judged on selected tests. | E01 |
| 15 | B | S19 | Certificates Have Conditions | 1.5 | The theorem must cover this procedure, deletion unit and release. | E01 |
| 16 | B | S69 | Retraining Need Not Erase a Fact | 2 | Retained evidence can support the same answer without the deleted record. | E09 |
| 17 | B | S21 | Forgetting and Usefulness Both Matter | 2 | A broken model is not a useful deletion solution. | E04 |
| 18 | B | S64 | Privacy and Removal Differ | 2 | Recall the different comparisons; do not reteach DP or equate it with deletion. | E08 |
| 19 | C | S23 | Retraining Sets the Reference | 1.5 | Repeating the specified training is conceptually direct but may be expensive. | E01/E02 |
| 20 | C | S24 | Plan for Deletion Before Training | 1.5 | Limit which training component a record can affect. | E02 |
| 21 | C | S25 | One Record, One Shard | 1.5 | Introduce SISA and the isolated constituent models. | E02 |
| 22 | C | S26 | Retrain the Affected Shard | 1.5 | Remove the record, redo its constituent model, preserve other components. | E02 |
| 23 | C | S27 | Restart Before the Record Arrived | 1.5 | Checkpoint slicing reduces the work that must be replayed. | E02 |
| 24 | C | S28 | The Training Recipe Has Tradeoffs | 1.5 | Use the SISA reference; accuracy and stored checkpoints also matter. | E02 |
| 25 | C | S29 | What If Training Is Finished? | 1 | A model not trained for localized deletion needs a different procedure or retraining. | E01/E04 |
| 26 | C | S32a | Make Target Answers Less Likely | 1 | Introduce a simple weight-edit intuition, not a certificate. | E04 |
| 27 | C | S32b | Ascent Does Not Rewind Training | 1.5 | Increasing target loss is not inverse training or retraining equivalence. | E01/E04 |
| 28 | C | S33 | Protect the Retained Tasks | 1.5 | Any edit must also be evaluated for collateral utility loss. | E04 |
| 29 | D | S41a | Learn Fictional Authors First | 1.5 | TOFU provides a controlled fine-tuning setting. | E03 |
| 30 | D | S41b | Choose Authors to Forget | 1.5 | Keep the requested and retained records distinguishable. | E03 |
| 31 | D | S42 | Build a Retain-Only Reference | 1.5 | Same pretrained starting point, retained-data fine-tuning; not web-scale retraining. | E03 |
| 32 | D | S43 | Fiction Makes Exposure Clearer | 1.5 | The lab task reduces pretraining ambiguity but does not solve every deletion setting. | E03 |
| 33 | D | S70 | One Silent Answer Is Weak Evidence | 1.5 | Selected outputs cannot establish a universal removal guarantee. | E01/E04 |
| 34 | D | S51 | Membership Tests Can Audit Traces | 1.5 | Recall a calibrated comparison with the retrained reference; no attack tutorial. | E04 |
| 35 | D | S52 | No Detected Gap Is Not Proof | 1.5 | Finite tests can support or challenge a claim, not certify all possible tests. | E01/E04 |
| 36 | D | S47a | Check More Than Verbatim Recall | 1.5 | MUSE separates output recall, knowledge recall and privacy leakage. | E04 |
| 37 | D | S47b | Check the Deployer’s Costs | 1.5 | Utility, request size and repeated requests are separate dimensions. | E04 |
| 38 | D | S63 | Lower Recall Can Cost Usefulness | 1.5 | Read one MUSE news-task comparison, including its retrained reference. | E04 |
| 39 | D | S71 | Repeated Requests Need Testing | 1.5 | A single successful-looking request does not establish sustained performance. | E04 |
| 40 | D | S50 | Report the Actual Test Boundary | 1.5 | State model, target, reference, access and evaluations in a bounded result. | E01/E04 |
| 41 | E | S54a | Test After Further Training | 1.5 | Introduce Hu et al.’s fine-tuning-access study, not a chat-only attack. | E05 |
| 42 | E | S54b | Tested Recall Returned After Adaptation | 1.5 | A bounded book-study result challenges immediate-output-only evaluation. | E05 |
| 43 | E | S55a | Topic and Structure Can Differ | 1.5 | Set up the 2026 TOFU contrast using benign fictional questions. | E06 |
| 44 | E | S55b | Matching Structure Restored Tested Answers | 2 | Read the syntax-vs-topic result with its controls and scope. | E06 |
| 45 | E | S59 | Name the Guarantee, Not the Slogan | 1.5 | Label the 2026 terminology argument as a position, not field-wide consensus. | E07 |
| 46 | E | S61 | Robust Tests Still Need Scope | 2 | Observed recovery can refute a strong claim; passing tests is not a certificate. | E01/E05/E06 |
| 47 | F | S66a | A Deletion Ticket Reopens | 2.5 | Fictional observation: the source file is gone and model U is deployed, yet the assistant cites record R-17. | E11 |
| 48 | F | S66b | The Answer Follows Retrieval | 1.5 | A stale-snapshot trace and retrieval-on/off comparison identify one access route, not the model’s entire knowledge. | E11 |
| 49 | F | S66c | Correct the Stale Source First | 2 | Choose among another model edit, source/cache correction, and declaring completion: source/cache correction fixes the demonstrated route. | E11 |
| 50 | F | S66d | Access Fixed; Model Claim Unproven | 1.5 | Fictional resolution: retrieval check no longer serves R-17; the supplier’s prompt-only report leaves model-removal evidence pending. | E01/E11 |
| 51 | F | S68 | Match the Promise to Evidence | 1.5 | One two-line closing; no checklist, open-problems recap or separate closer. | E01/E09 |

## Exhibit strategy (for stage4 elaboration)
- **Opening case:** introduce the fictional retrieval-plus-fine-tuning assistant simply. Do not reveal the later stale-snapshot failure yet.
- **Final decision case:** show new evidence through four concrete artifacts, not a re-listing of principles: reopened ticket/cited answer → retrieval trace and controlled on/off comparison → three action choices with the answer supplied → two-field ticket resolution. Every artifact is marked “Fictional case.” Keep record R-17 and model U consistent. No invented deletion-success bars.
- **Reference:** two routes drawn progressively. A generic collection of possible models, not an unexplained pair of normal curves, illustrates randomness. The formal distribution comparison belongs in notes/tech.
- **SISA:** use the source Fig.2, introduced one component at a time when legible. If a source panel is too dense, split the teaching step rather than shrink labels. Explain comparison and checkpoint boundary; do not manufacture a universal speedup.
- **TOFU:** source Fig.1 for the pipeline, with a preceding simple fictional-author set diagram. No false claim that pretraining exposure is fully controlled.
- **MUSE:** owner/deployer groups on separate frames, then Fig.5 (BBC task) and a separate Fig.6 repeated-request panel. Main preserves axes, reference, model/task scope and direction of desirable change. Dense method legends may need selected clearly identified comparisons; no unlabeled omission or ranking invented by cropping.
- **2025/2026 results:** method/setup frame before each result. Hu Fig.5 has a text-overlap axis, not “percent knowledge restored.” Yoon's controlled syntax-vs-topic comparison should use a readable Fig.4 panel after the benign setup; details of optimization, representations and gradients stay in notes. No output excerpts or hazardous tasks are needed.
- **Final frame:** S68 contains only one/two summary lines; suggested meaning: “Remove a specified training contribution; compare with the right reference. A quiet model is not a deletion certificate.” No extra end card.

## Final case specification: a decision, not a recap
**All observations below are fictional teaching inputs (E11), not a study or provider incident.** The lecturer gives the answer; no compulsory student participation is required.

1. **S66a — New problem:** The deletion ticket named R-17, a Project Harbor note, for removal from both the live source and model training contribution. The file was deleted and supplier model U deployed. Nevertheless, a new answer cites R-17. Exhibit: the ticket alongside that single cited-answer observation, not a list of questions. Do not conclude from the citation alone that the model retained the training record.
2. **S66b — New diagnostic evidence:** The retrieval trace contains an old nightly snapshot of R-17. In the supplied comparison, enabling retrieval elicits the cited answer; disabling it does not elicit that answer on the same prompt. Exhibit: that concrete trace/comparison. Explicit answer: this identifies a working retrieval route; it does not prove that model U contains no related information.
3. **S66c — Competing actions resolved:** Present only three options: another model-only edit; remove the stale snapshot and invalidate its cached response; declare completion because the file is gone. Explicit answer: correct the source/cache route now. A weight update cannot remove the independently stored snapshot. This answer addresses the demonstrated engineering failure, not the entire deletion request.
4. **S66d — Consequence, not another checklist:** In the fictional resolution, the same retrieval check no longer serves R-17 after the correction. The supplier's report still contains only prompt testing, with no named retained-data reference or applicable certificate. Exhibit: a two-status ticket, “tested retrieval route corrected” / “model-removal evidence pending.” Do not mark the entire request complete or promise permanent ignorance. The stronger model claim still requires appropriate evidence; retained usefulness remains part of that evaluation.

**Acceptance boundary:** Each of these four frames contributes a newly supplied observation, a decision or its concrete consequence. None restates the four-operation taxonomy, course outline or general boardroom questions. If it cannot meet this test, replace/split the case artifact rather than adding a checklist. S68 remains the sole summary frame. The 9-minute block and total 80 minutes are unchanged.

## Instructor notes and optional technical companion
**All retained notes:** Message → Explanation → Details/sources, in slide order, one article per final main frame. Message immediately states the qualified point; explanation makes the exhibit teachable; details include source link and precise location, benchmark/access conditions and important omitted scope. Remove 97-/90-minute skip instructions. Note timing sums to 80 minutes. No duplicated “key takeaway” layer or speaking transcript is needed.

Retain the depth necessary for the new argument, not every retired case essay. Deliberately excluded material remains in the immutable original backup, with the retirement trail below. Do not silently preserve outdated broad claims in hidden notes, alt text or old references.

**Technical companion target: 8–10 optional frames, outside the 80 minutes.** Stage4 may adjust after checking legibility. Assign baseline technical IDs S01–S12 in a separate ID-only commit before edits; main and tech IDs are separate namespaces. Retain title/framing, a compact formal target distinction, exact vs approximate definitions, the two-sided release inequalities and their reading. Repurpose the generic ascent page to explain that the equation changes a surrogate, not the guarantee. Retire baseline tech pages7–9 influence/Hessian derivation and page11 cost-model formula rather than expanding the optional course into a second lecture. Keep a short ending without a second core recap. The full source/inputs and two-sided conditions go in the supplement; no new proofs are requested.

## Original slide inventory and planned disposition
Numbers below refer to **f781750**, not the planned pages. IDs are never renumbered. A retired ID remains retired; do not assign it to a different topic. “Retire” means omit the active frame and its obsolete standalone article; migrate genuinely needed explanation to the destination note. The original remains in backup.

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

**New IDs and positions:** S69 after S19 (retained evidence can support the fact); S70 after S43 (one output is weak evidence); S71 after S63 (repeated-request testing). No other new main IDs proposed. Counts and final page mappings are implementation-report duties, not instructions to renumber IDs.

**Baseline tech inventory:** p1 title; p2 When to Use This; p3 Formal Goals, Separated; p4 Exact vs Approximate; p5 The (ε,δ) Definition; p6 Reading the Inequality; p7 Influence Functions; p8 Where It Comes From; p9 Why the Hessian Blocks It; p10 Gradient Ascent; p11 The SISA Cost Model; p12 ≈ Retrain (closer). Stage4 must explicitly map the retained/retired technical IDs after its ID-only commit. No technical note file exists in the baseline.

# Request coverage and ownership

| Comment | Baseline touchpoints | Planned IDs / treatment | Stage4 package placeholder |
|---|---|---|---|
| C01 | Main/note/tech as a unit | All retained layers; source/time repairs above | All |
| C02 | Proof/algorithm assumptions; large note scripts | Entire concept-first sequence; optional definitions only | A–F + tech |
| C03 | Dense taxonomy, methods and catalogue | S14a–d, S17a/b, S32a/b, S41a/b, S47a/b; visual one-idea frames | A–E |
| C04 | 68 frames / ~97 min; 90-min skip path | 51 target frames / 80 min authored total | All |
| C05 | Baseline frontier/case sequence | MUSE2025, Hu2025, Yoon2026, position2026; bounded results | D–E |
| C06 | Broad method catalogue | Original workplace ticket, implementation choices and evidence report | A/C/F |
| C07 | 68 source-rich but scripted articles | One matching layered note per frame; sources and limitations accessible | All |
| C08 | S06/S32/S41/S54/S59/S64 and stale timing | Explicit corrections/retirements; E01–E11 | All |
| C09 | Course-wide execution/PR | Separate lecture branch/commit/review; final parent PR; concurrency amended by C21 | Coordinator |
| C10 | L01 overview | L01-specific; no L05 content requirement | None |
| C11 | Repeated historic case catalogue | One fictional case plus selected 2025/26 evidence, not more names | A/E/F |
| C12 | S63–S68 repeated ending | Replace S66 with new stale-snapshot evidence → diagnostic comparison → explicit action choice → bounded consequence; retire S65/S67; single S68 | F |
| C13 | S67 + S68 | One two-line summary only on S68 | F |
| C14 | S02–S04 opening wall | Retire; title directly into motivation | A |
| C15 | Course approval | Does not approve this unseen child outline | Gate |
| C16 | Original L05 companions | Existing immutable backup preserved; do not overwrite | Coordinator |
| C17 | Compact S14/S17/S32/S41/S47 | Split steps, no font shrinking or count cap; remove redundant pages rather than compact | All |
| C18 | Binary recovery demo | L02-only; no L05 HTML tool inferred | None |
| C19 | Binary randomized-response core | L02-only; no re-teaching | None |
| C20 | L02 stages1–3 approval | L02-only; L05 approval still required | Gate |
| C21 | Sequential-only old course constraint | L03–L05 parallel planning/build after individual gates, shared baseline and isolated ownership | Coordinator |
| C22 | Genuine usage/session exhaustion | Checkpoint and resume through parent schedule; not an approval/review-limit bypass | Coordinator |

## Provisional packages and shared surfaces
These are **planning groups**, not implementation permission. After Albert's stage1–3 approval, stage4 will specify disjoint editable ranges, note ownership, namespaced assets/generators, individual slide exhibits/acceptance checks and exact dependency ordering.
- A: opening fictional system and operation distinctions.
- B: reference/guarantee concepts and optional technical companion.
- C: implementation choices.
- D: evaluation story and paper figures.
- E: current robustness evidence and terminology.
- F: concrete stale-retrieval decision (E11) and one closing summary; not a generic reporting checklist.
- Child-owned eventual files: only the three L05 teaching files plus explicitly named L05-only assets/checks. Do not touch shared generators or another lecture's figures.
- Parent-only shared surfaces: leaf/root OUTLINEs, cross-lecture references and final integration. The eventual child work report must provide final counts, sections, line anchors, tech migration and any shared-surface delta for the coordinator.
- Immutable: `backup/2026-12-27-trustworthy-ai/`, prior approved L01/L02 teaching files, other courses/talks/reference assets.

## Approval gate and checks before a work order
Root should review this proposal, then ask Albert to approve scope, argument/title sequence and 80-minute budget with the parallel L03/L04 proposals. No teaching edit or ID commit before a full authorized stage4 pointer. No child PR and no merge.

Stage4 must resolve exact source-panel readability, note timing and technical ID mapping. All new claimed empirical numbers require an evidence addition first. Any change of argument, guaranteed property, mandatory content or total time returns to the planner. Layout and extra splits are slides' judgment; needed qualifiers stay visible.
