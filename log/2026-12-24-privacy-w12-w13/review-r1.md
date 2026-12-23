# Review r1 — W12–W13

- **Reviewed commit:** `55ae905a499515a26b1fa664fed09b6a9350f08c` (content05cb3fe; IDs/checksbf9f1be; outlinesea065bc).
- **Baseline:** `4de94830001d4374458fc999c4bdd4bfa26a865d`.
- **Verdict: revise.** Round1 of3. F01–F14 block; F15 does not. Active correction order: **plan-v2.md**. All page/line locations below refer to this exact reviewed tree.

## What matters

1. Keep the strong stepwise proof/objective arc, but remove claims that an objective decrease, model update or benchmark score establishes deletion. The main and notes must tell the same qualified story.
2. Correct TOFU's evaluation/data scope and preserve the precise assumptions in the convex recall. Two errors originated in my plan; plan-v2 fixes them rather than demanding compliance with a bad specification.
3. Restore essential context/assumptions to readable main-body text, and remove the source-generation/citation artifacts. No overflow was found; this is not an invitation to squeeze more content into existing pages.

**Keep:** six useful splits, the fully visible Newton proof, distinct full/retained Hessians and two reference models, fresh pinned paper panels, historical task/attempt/solution rhythm. All four total and section budgets are correct; every original row allocation also matches after split aggregation. 171 main pages and171 paired articles,360min. More splits are allowed without more time.

## Coverage of Albert's requests

| Request | Status at this head |
|---|---|
| C01 | This folder built; overall course remains incomplete. |
| C02 | Done for W12–W13:120+60 each. |
| C03 | Main concepts/examples/proofs retained; factual qualifications F01–F10 remain. |
| C04 | Historical HW4Q4(a–c),Q5(b–c) selected with provenance; F07/F09/F11 corrections remain. |
| C05 | Done: earlier Gaussian material used in the historical hour. |
| C06 | Done: narrow selection, one LLM benchmark. |
| C07 | Existing depth retained, no new theory unit; qualification fixes remain. |
| C08 | Application present; claims/context need F01–F06. W14 remains separate. |
| C09 | Previously accepted archive preserved unchanged. |
| C10 | Done: no diffusion content. |
| C11 | Approved course sequence preserved. |
| C12 | Stepwise splits effective; F06/F10/F12 still needed. |
| C13 | Better background overall; first-use names/metric reading and source scope need F03/F06. |
| C14 | No broad walls of plain-black main prose; essential small text/citation allocation needs F10/F13. |
| C15 | Earlier LiRA content preserved; no standalone calibration unit added. |
| C16 | Earlier watermarking folder preserved; no watermark work here. |
| C17 | Not part of this child: folder6 still held, not completed. |
| C18 | Approved audience/argument/budgets unchanged. |
| C19 | Only folder5 built after verified folder4 integration. |
| C20 | Pushed child commits verified; no parent integration yet. |
| C21 | No actual session limit; no recovery timer. |
| C22 | Brief pushed-commit update delivered to Slack; no duplicate round update. |

## Findings

All paths below are repo-relative. `[judgment]` marks a content/design/wording decision for slides to handle with context. Equivalent precise wording is fine. Pair every main change with its note, and refresh dependent outlines/checks; do not edit historical originals.

### F01 — Likelihood reduction is not passing the forget benchmark
**Type:** fact. **Blocking:** yes. **[judgment]**
- `courses/privacy/lectures/05-data-removal/w13-llm-unlearning-note.html`, S05/p6, lines101–113: “assigns low likelihood to every answer passes the forget half trivially” → “can reduce the forget-answer training objective while destroying utility; that alone does not establish agreement with the retain-only reference.”
- `courses/privacy/lectures/05-data-removal/w13-llm-unlearning.html`, S39/p42, lines1171–1199, and matching note559–570: replace “A lower forget loss alone…” with “Low likelihood on forget answers alone establishes neither benchmark goal.” Describe the upper-right region as a desired **measured outcome**, not deletion success. Label the horizontal quantity as the reported test p-value, not a continuous degree of “no difference found”; if showing reject/non-reject regions, explicitly make them a schematic decision at a fixed threshold rather than a calibrated success scale.
- Note message “success needs both no difference found and utility kept” → “Read the reported reference-score comparison together with retained utility; neither supplies a deletion certificate.”
**Why:** training objectives and truth-ratio/KS comparison are different objects; “lower loss” also has an ambiguous sign here. E11/E18/E19.

### F02 — Model update is an attempt, not deletion established
**Type:** fact. **Blocking:** yes. **[judgment]**
- `courses/privacy/lectures/05-data-removal/w13-llm-unlearning.html`, S42/p45, lines1241–1266, and note595–606: “Deletion: model update” → “Unlearning attempt: model update”; “the model no longer gives it” → “refuses this tested prompt.” Highlight: “Neither route nor the refusal proves agreement with retraining.” Keep the two synthetic routes and no operational bypass material.
- `courses/privacy/lectures/05-data-removal/w13-llm-unlearning-note.html`, S52/p55, lines715–726: replace “Deletion is … more weakly … scores” and “None of these three objects determines the others” with: “A small weight alone establishes neither retraining-law closeness nor forget/retain benchmark performance. A certificate constrains laws of fixed scores, but finite scores do not establish the certificate.”
**Why:** changing weights is not proof of deleting information; the current note also contradicts the valid post-processing direction on S45. E03/E19.

### F03 — Correct TOFU protocol and dataset scope
**Type:** fact. **Blocking:** yes. **[judgment; planner correction]**
- `courses/privacy/lectures/05-data-removal/w13-llm-unlearning.html`, S10/p11, lines342–365, and note166–177: “held-out evaluation” → “forget/retain evaluation.” In the note explain that the reported benchmark includes fine-tuning questions; paraphrased answers do not imply an independent held-out training split. My plan-v1 supplied this inaccurate wording; plan-v2 repairs it.
- Same note, S29/p31, lines417–429: “No fact in the benchmark is about a real person” → “The forget/retain author corpus is synthetic; utility also includes real-author and world-fact questions.” Keep the limitation about arbitrary pretraining deletion.
- Same pair, S46/p49: label development/report separation as the **instructor's proposed evaluation protocol**, not TOFU's reported procedure; note sources must make that distinction.
**Why:** the primary paper §2.2 explicitly includes retained fine-tuning data and real-author utility sets. E18.

### F04 — Keep the convex recall's actual assumptions and attribution
**Type:** fact. **Blocking:** yes. **[judgment]**
`courses/privacy/lectures/05-data-removal/w13-llm-unlearning.html`, S07/p8, lines278–294, and note127–139:
- “Certificate needs” → “This convex argument uses.” Recall a strongly convex **retained objective**, with the stated segment-Hessian/local-gradient assumptions, then the common-noise comparison with a noisy retraining reference.
- Remove “regularised objective” from the note: this classroom construction deliberately has no inserted regularizer.
- Identify the output-noise argument as the classroom derivation, related to Guo et al., not Guo's published objective-perturbation mechanism. Keep the “not an impossibility proof” conclusion.
**Why:** neither strong convexity nor this mechanism is necessary for every conceivable certificate, and the note currently changes the established setup. E02/E05/E07.

### F05 — A sufficient extra gradient bound is not necessary
**Type:** fact. **Blocking:** yes. **[judgment]**
`courses/privacy/lectures/05-data-removal/w13-llm-unlearning.html`, S26/p28, lines688–706, and note380–392:
“A constant bound needs a separate bound on ‖∇log pθ‖ for all θ” → “The weight bound alone gives no uniform gradient bound.” Note: uniformly bounded per-example log-gradients are **one sufficient additional condition**, not a necessary condition for a bounded weighted sum. Keep the current norm inequality; no additional theorem/counterexample unit.
**Why:** weight dependence and cancellation can matter; the displayed upper bound does not prove necessity. E09/E19.

### F06 — Explain the method names and the nine utility measurements on main
**Type:** unmet request. **Blocking:** yes. **[judgment]**
`courses/privacy/lectures/05-data-removal/w13-llm-unlearning.html` and paired note:
- S06/p7 (lines252–275), first substantive NPO use: expand **Negative Preference Optimization (NPO)**. At benchmark entry S28–S29/pp30–31 expand **Task of Fictitious Unlearning (TOFU)**. Preserve meaning in note introductions too; no DPO detour.
- S32/p34, lines998–1022: show that **each of the three sets receives all three metrics**; the current three aligned columns visually suggest one metric per set despite the “3×3” caption. Add a readable main-body definition: “ROUGE-L recall: longest-common-subsequence overlap with the reference answer.” Do not leave its explanation only in the cite as “word overlap.” Keep detailed transformations in the note, and split the three-minute allocation if needed.
**Why:** C13 asks for context, and students must understand the metric before reading its result. DS§1 rule8/§8; E18.

### F07 — Distinguish supplied assumptions from their consequences
**Type:** fact. **Blocking:** yes. **[judgment]**
- `courses/privacy/lectures/05-data-removal/w12-problems.html`, S03/p3, lines112–125: “The original premises do not supply these” → “Path supplied; global gradient bound weakened; update name corrected.” Original smooth strong convexity/global Lipschitzness already imply corresponding pointwise Hessian/gradient bounds; the missing path is a different issue.
- `courses/privacy/lectures/05-data-removal/w12-convex-unlearning.html`, S25/p26, lines604–622, and note: “Local assumptions on Rz” → distinguish **strong convexity of Rz** from the **local gradient and segment-curvature bounds**. Keep absence of a hidden regularizer/global loss-gradient bound.
- `courses/privacy/lectures/05-data-removal/w12-problems-note.html`, S16/p17 line237: “second-order remainder” → “tangent-extrapolation remainder; differentiability alone supplies no order or magnitude bound.” S18/p20 line272: “first-order term” → “additional Hessian-mismatch term,” with no rate claimed.
- `courses/privacy/lectures/05-data-removal/w13-problems-note.html`, S03/p3, lines59–71: “specific Newton form” → “historical influence form; only the supplied valid uniform residual is used here.”
**Why:** the selected proof deliberately separates influence/Newton and local/global assumptions; these phrases undo that care. E04/E05/E19.

### F08 — Scope the point-mass obstruction to the noise law actually proved
**Type:** fact. **Blocking:** yes.
`courses/privacy/lectures/05-data-removal/w12-convex-unlearning-note.html`, S07/p7 line100 and S09/p9 line118:
- “both outputs need noise” → “this Gaussian construction adds the same-scale noise to both outputs.”
- “no noisy update can match it with δ<1” → “a nondegenerate Gaussian update cannot match that deterministic point mass with δ<1.”
**Why:** the singleton argument establishes the Gaussian/atomless case, not a universal impossibility for every randomized mechanism. Main S43 already has the right scope. E07/E19.

### F09 — The Gaussian scale is chosen, not implied by the residual alone
**Type:** fact. **Blocking:** yes. **[judgment]**
`courses/privacy/lectures/05-data-removal/w13-problems.html`, S27/p27, lines455–464, and note338–345:
Replace the first implication in the recap with explicit stages: **given** the uniform residual bound; **choose** a common public σ satisfying the sufficient Gaussian inequality; **then** conclude the two event bounds. Do not write the residual premise ⇒ σ≥… as a logical implication. Keep all parameter/uniformity qualifications and the fixed-constant scaling comparison.
**Why:** an error estimate cannot force an algorithm to add enough noise; this is a conditional construction. E08/E19.

### F10 — Required prerequisites and table labels must not be sub-body text
**Type:** design rule. **Blocking:** yes. **[judgment]**
- `courses/privacy/lectures/05-data-removal/w12-problems.html`, S18/p20, lines414–425: the Newton definition and every prerequisite of its displayed bound are in `.cite`. Move them into a readable main-body recall; the existing four-row comparison plus highlight is already at the five-element ceiling, so split into a premise recall and comparison if needed. Pair the note and divide the existing two minutes. No smaller type/spacing.
- `courses/privacy/lectures/05-data-removal/w13-llm-unlearning.html`, S27/p29, lines707–717; local header override at line70: essential table headings render20px. Restore body-sized headings; split rather than compress if required.
**Why:** DS§1 Priority0/2 and §9 keep required assumptions and primary labels readable, not citation-sized. The absence of overflow does not make small essential text acceptable.

### F11 — Remove leaked generation output and malformed citations
**Type:** design rule. **Blocking:** yes.
- `courses/privacy/lectures/05-data-removal/w13-llm-unlearning.html`, S29/p31 line943: delete stray **`1 FAILED`** inside the SVG. It is source contamination, not a claimed visible render failure.
- `courses/privacy/lectures/05-data-removal/w13-problems-note.html`, source introduction line40 and S09/p9 line140: replace both corrupted `slide slide … ldquo; … rdquo;` fragments with the clean reference **`w04-approximate-dp.html`, S25, “The Gaussian Mechanism Theorem”**. Keep the valid Dwork–Roth theorem citation and range explanation.
- Check these four pairs for analogous leaked check stdout/orphan entity fragments; extend the responsible local check or disclose a manual check in work-r2. Do not touch shared scripts.
**Why:** instructor documents must be clean and source references usable. Passing numerical/ID checks did not catch these artifacts.

### F12 — Make the figure takeaway and reading keys precise
**Type:** design rule. **Blocking:** yes. **[judgment; planner title correction]**
`courses/privacy/lectures/05-data-removal/w13-llm-unlearning.html`, S37–S38/pp40–41, lines1138–1170, and paired notes:
- S37 y-key: add **higher = better retained utility**.
- S38 title “The Reported Forget-Quality Test Changes Too” → **“NPO's Reported P-Value Rises Here”** (or an equally source-specific finding title). Keep the p-value-not-deletion-probability reminder.
- “shading: not defined” → **“shading coverage: not defined in caption”**. The checked source supports that narrower uncertainty.
**Why:** DS§8 requires a takeaway title/axis direction; the key must distinguish an unreported caption detail from a claim about the whole literature. Raw crops need no change. E12/E16.

### F13 — Separate distinct paper citations
**Type:** design rule. **Blocking:** yes.
`courses/privacy/lectures/05-data-removal/w13-llm-unlearning.html`: S06/p7 line274; S35/p38 line1115; S40/p43 line1222; S45/p48 lines1312–1329; S47/p50 line1358; S51/p54 line1441; S52/p55 lines1445–1460.
Put each cited paper on its own dedicated line, rather than multiple works in a semicolon string. Short citations are fine; keep complete provenance in the notes. Re-render these pages and neighbours for footer/figure clearance; do not reduce citation type or essential content.
**Why:** DS§6 explicitly requires one line per citation. This does not require longer bibliographic titles on main.

### F14 — Correct semantic outline pointers and attribution
**Type:** design rule. **Blocking:** yes.
`courses/privacy/lectures/05-data-removal/OUTLINE.md`:
- W13 “One TOFU benchmark” section row currently says **Figure1 on S29** → **S30** (currentlyp32). S29 is the custom dataset grid.
- File-table W12 topic “Gaussian release comparison (Guo et al.2020)” → identify **classroom Gaussian output-noise comparison; distinguish Guo's objective perturbation**. Do not imply the classroom mechanism is his.
- Add actual slide counts to the four per-deck headers while refreshing all final ranges/line pointers and authorized ancestor totals after any split. Keep built versus parent-integrated totals separate.
**Why:** range lint cannot detect a pointer to the wrong content; DS§10 requires semantic pointers and synchronized counts. Do not repair unrelated outline debt.

### F15 — Record the ID-commit exception and actual check scope accurately
**Type:** preference (process/documentation). **Blocking:** no; no history rewrite.
`bf9f1be` is IDs **plus four check-script adaptations**, not strictly ID-only. Independent removal of data-slide-id attributes confirms all eight HTML files otherwise match05cb3fe. Record “IDs+checks” in work-r2/job accounting; future ID-only commits must change only paired attributes. Leave frozen work-r1 unchanged.
Work-r1 line29 overstates per-row timing assertions: the W13 lecture check asserts section/cumulative budgets, not each original row's minutes. Independent review verified every row allocation. Either add the scoped assertions or accurately describe manual versus automated coverage in work-r2.
Reviewer global outline-lint has one inherited environment-only missing absolute scratch-path pointer at unchanged `courses/trustworthy-ai/OUTLINE.md:333`, plus seven inherited warnings. Authorized child/ancestor range checks pass. Do not edit that unrelated file or claim our environment returned global zero.

## Plan decisions and acceptance of deviations

- Accept W12 problems S25's omitted historical-solution claim; quote/explanation in the note is the right repair. No reintroduction on main.
- Accept Dwork–Roth AppendixA.1; both it and accepted W4's3.22/AppA are legitimate. Only the corrupted note text needs repair.
- Accept all six splits and their minutes, fresh pinned crops, preprint2024 TOFU citation, and scoped omission of undefined Figure2 settings.
- Plan-v2 corrects my held-out-evaluation wording, implication direction on P3S45 (builder already right), ambiguous forget-loss wording and non-finding S38 title. No changes to approved scope, depth or teaching time.

## Independent verification

Reviewed exact git tree, not the working branch. All171 main pages rendered/read; all171 note articles text-read, representative narrow note renders inspected from every pair. All four check scripts pass, all eight HTML files lint, print counts56/31/56/28. Independent main DOM checks show no page/scroll/footer overflow or KaTeX errors; all note articles/display math fit at415px. The measured essential-table type exception is F10. Independent original-row timing aggregation and section totals all match;360min.

Primary PDFs and historical TeX were checked; fresh NPO/TOFU crops visually compared with pinned source pages. Newton proof, Gaussian comparison, scalar examples and NPO derivative/weight calculations checked. These are correctness/source checks, not empirical reproduction. requests/evidence/plan-v1 tracked copies matched the working copies before this append/version. Child head55ae905 and parent4de9483 were independently checked through GitHub REST. No unauthorized teaching/archive/exam/shared-script/parent-log path changed.

## Round-2 handoff

Resolve F01–F14, pairing notes and refreshing authorized outlines/checks; handle F15 in the report. More splits are allowed with stable IDs and divided existing minutes. Read/render changed pages plus neighbours and their notes, rerun four checks/eight lints/narrow-note/all-deck geometry and exact timing checks. Return complete work-r2 with exact pushed SHA, commit purposes and every finding's disposition. Only blocking findings require another round; two rounds remain. No parent integration, folder6/F09 work, PR or merge.
