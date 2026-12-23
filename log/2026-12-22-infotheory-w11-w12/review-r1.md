# W11–W12 — review round 1

- Reviewed commit: **58e5e4d34ac03ce404a5a1ae0eee4347f8748080**, pushed on `2026-12-22-infotheory-w11-w12`; local/origin refs independently matched.
- Baseline: **5cfbecf873ff4fc09154391eb0f2f26cf49aa8c9**.
- ID-only commit: **52ce1977a3df8bb0bc082c1b727a7a97372080b6**, independently stripped-byte-identical across all eight HTML files to pre-ID **219f5bd866b882eebaf4594023745b5d844159c9**.
- Verdict: **revise**. Round **1 of 3**. F01–F08 block approval; no escalation. Continue under **plan-v2.md** and appended evidence E17–E19.

## What matters

1. Preserve the proof/application structure: the coupled IB derivatives, endogenous-distortion warning, exact VIB gaps, fixed-encoder examples and historical solutions are strong. No new theory unit is needed.
2. Repair a few logical statements: a function of a pair need not require both inputs; the Gibbs equation is an interior stationarity condition, not merely an insufficient test for stationarity; bound tightness is not the same as the decomposition identity.
3. Finish the source/render audit: archive locators currently misidentify a correct formula as the sign error, two note beta commands contain control characters, and two proof-end markers render as missing-glyph boxes. Most layout and narrow-note geometry is clean.

## Request coverage

“Done” means present within this child's scope. Findings below remain the acceptance gate.

| Request | Done? / result |
|---|---|
| C01 | Done for folder 5: new active topic; previous teaching files protected |
| C02 | Done: two weekly lecture/problem pairs, scheduled 120/60 and authored 90/40 |
| C03 | Present: examples and full selected main proofs; F01–F05 require local corrections |
| C04 | Done: Midterm26 P3(a–c), Midterm25 P3(a–b), original tasks and worked solutions |
| C05 | Done: selected IB/VIB core rather than a broad survey |
| C06 | Done in depth/scope: main derivations preserved, no new optimization/generalization unit |
| C07 | Done: supervised stochastic classifier, training objective and inference mechanism |
| C08 | Already done; backup remains unchanged |
| C09 | Approved parent plan-v4 preserved |
| C10 | Done: label prediction, not another generative-model unit |
| C11 | Done: relevance/finite classification, rate bound/reference mismatch, surrogate/two-gap toy, neural mechanism |
| C12 | Already completed in W1–W3; not duplicated or altered |
| C13 | Already completed in W5–W8; not duplicated or altered |
| C14 | Retained for W13–W14; folder 6 remains held |
| C15 | Done: both historical sessions explicitly use earlier-week material |
| C16 | Done in draft: four main decks and four paired notes |
| C17 | Done: correct fifth topic folder, no later-folder build |
| C18 | Done: L11/P11 and L12/P12, all paired notes |
| C19 | Done: 42/38/22/21 main/note pairs; 90/90/40/40 minutes, student work 11/10 minutes |
| C20 | In progress: earlier gate verified; this child needs revision before closeout/integration |
| C21 | In progress: full substantive and rendered-usability passes complete; round 2 required |
| C22 | No actual usage-limit event reported or observed; no five-hour timer |
| C23 | Done through handoff: all new package/integration/ID/report commits reported with local/pushed status; continue reporting every new commit or actual limit |

## Blocking findings

All paths/lines refer to the reviewed commit. Preserve IDs and teaching time; synchronize affected notes, checks and outlines. `[judgment]` marks wording/content choices for slides, not a context-free replacement worker.

### F01 — A pair function need not require both inputs
- **Type:** fact · **Blocking:** yes.
- **Where:** `courses/infotheory/lectures/05-information-bottleneck/problems12-processing-representations.html`, S12/p12, L224; paired `courses/infotheory/lectures/05-information-bottleneck/problems12-processing-representations-note.html`, S12/article12, L242.
- **Wrong:** “only the pair gives X12” / “computable only from the pair” adds a false hypothesis. R may ignore one argument, or be constant.
- **Fix:** main → **“Either variable alone gives X0; the pair is sufficient to compute X12.”** Note → **“X0 is computable from either side alone; X12 is a function of the pair, but may also be computable from one side.”** Preserve the diagram and the existing no-independence warning.
- **Reason:** the original exam assumes functional dependence, not indispensable use of both inputs (E14/E17).

### F02 — Keep L11's note summaries consistent with its derivation
- **Type:** fact · **Blocking:** yes.
- **Where:** `courses/infotheory/lectures/05-information-bottleneck/lecture11-information-bottleneck-note.html`, S26/article26/p26, L248; S39/article41/p41, L367–368.
- **Wrong:** S26 calls the self-consistent equation necessary “for interior stationary points … not a sufficient one.” Under the stated finite-positive scope the equation is the interior first-order condition; it is not sufficient for a minimum. S39 then says choosing the label “fixes the distortion,” contradicting S21's encoder-dependent distortion, and says m,b “cannot be computed” without the neural-tractability qualification.
- **Fix:** S26 → **“This implicit equation is an interior stationarity condition. Stationarity is necessary, not sufficient, for an interior minimum; it gives no global-minimum certificate.”** Keep m,b induced by the same q and the omitted-boundary warning. `[judgment]` S39 message → **“The label defines relevance; the encoder induces predictive distortion, and interior stationarity gives soft assignment.”** In its explanation replace “Necessary only” with **“Stationarity, not global optimality”**, and “m,b cannot be computed” with **“for neural encoders, m and b are typically intractable.”** Do not add a new sufficiency/convergence theorem.
- **Reason:** the summary must retain the exact distinctions established on the main proof slides (E04/E06/E17).

### F03 — Attach equality to the bound, not to the identity
- **Type:** fact · **Blocking:** yes.
- **Where:** `courses/infotheory/lectures/05-information-bottleneck/lecture12-supervised-vib.html`, S14/p14, L323; paired `courses/infotheory/lectures/05-information-bottleneck/lecture12-supervised-vib-note.html`, S38/article38/p38, L407.
- **Wrong:** the highlight writes `R_r = I + D` followed by “equality iff r=m.” The decomposition is always an equality under the theorem's assumptions. The final note asks which gap “vanishes” at λ=0; D(m||r) need not vanish, only its weighted contribution disappears.
- **Fix:** highlight → **“R_r ≥ Iφ(X;T), with equality iff r=mφ (Gibbs).”** Keep the decomposition in the preceding proof. Final question → **“Which gap contribution drops out of the loss when λ=0?”** Explain that λD(m||r)=0 regardless of the unweighted mismatch; Gψ still determines tightness.
- **Reason:** identity, bound tightness and zero weighting are different statements. E17 also clarifies E08's compressed equality wording.

### F04 — Define the counterexample used on the main slide
- **Type:** unmet request · **Blocking:** yes.
- **Where:** `courses/infotheory/lectures/05-information-bottleneck/lecture11-information-bottleneck.html`, S36/p38, L663–669; paired note S36/article38, L343–345.
- **Wrong:** “at β=4 soft-A costs less” invokes an undefined encoder and gives neither comparison value on the main slide. Its definition appears only in the note.
- **Fix:** `[judgment]` Replace that unexplained name with the actual short comparison: **“At β=4: uniform independent T gives B4=0; q(T=A|X)=0.99 gives B4≈−0.7662.”** Keep the self-consistent-fixed-point explanation and the table's distinction between one update, stationarity and global minimization. Reflow or split semantically if needed, sharing the current 1.5 minutes; do not shrink type or add a separate optimization unit. The note already supplies the calculation.
- **Reason:** the example is the evidence for the slide's takeaway and must be understandable without a hidden definition (DS §§1/5/8; E18).

### F05 — Repair corrupted math and unsupported proof-end glyphs
- **Type:** design rule · **Blocking:** yes.
- **Where/fix 1:** `courses/infotheory/lectures/05-information-bottleneck/lecture11-information-bottleneck-note.html`, S30/article32/p32 L297 and S36/article38/p38 L345: actual U+0008 backspace precedes `eta`, where literal `\beta` is intended. Replace both with valid beta commands; scan all eight HTML files for other unexpected C0 control characters. On S36 also make the stated checked set match `checks/check-ib.py`: {0,0.5,1,2,4,10}, not {0,…,10}.
- **Where/fix 2:** `courses/infotheory/lectures/05-information-bottleneck/lecture11-information-bottleneck.html`, S18/p18 L395 and S32/p34 L605: `&#8718;` renders as a narrow missing-glyph box in both live and print. Use a supported mathematical proof-end symbol, such as the existing math-rendered square used by L12, and inspect the final output.
- **Reason:** the checks currently report no KaTeX errors despite corrupted symbols; source validity and visual output both matter. This is not a preference between filled and open squares.

### F06 — Correct the archive/source locators
- **Type:** fact · **Blocking:** yes.
- **Where:** `courses/infotheory/lectures/05-information-bottleneck/lecture12-supervised-vib-note.html`, Sources for S04/p4 L75, S12/p12 L159, S18/p18 L220, S21/p21 L249, S27/p27 L308, S31/p31 L345, S36/p36 L390; `courses/infotheory/lectures/05-information-bottleneck/OUTLINE.md`, L65.
- **Wrong:** the notes/outline identify archive L319–325 as the sign error, although that is the correct maximization objective. Other locators miss the claimed BA/architecture/VAE passages. work-r1 issue2's proposed correction is rejected after checking the frozen archive.
- **Fix:** use `courses/infotheory/lectures/backup/08-ib/ib2-deep-learning.html` at the unchanged baseline: **rate lemma p21 L286–295; proof p22 L297–303; BA p23 L305–314; correct objective p24 L316–325 (formula L321); architecture p25 L327–333 (sign error L330, isotropic wording L329); VAE comparison p26 L335–363**. Apply the relevant range to each cited note and the outline. Distinguish “correct objective” from “bad Gaussian expansion.” Do not edit the archive or frozen work-r1.
- **Primary-source clarification:** S04 is an original equation-faithful diagram, supported by Alemi et al. v4 §3, Eq5/Eq17; Figure1 is MNIST results, not its architecture source. Use that attribution. Replace scratch `research/vib.txt` line locators with portable primary locators (versioned paper, PDF p3–4 §3/Eq numbers; p5 §4.1 for diagonal Gaussian). The scratch text is not shipped; do not copy it into the repo.
- **Reason:** readers must reach the claimed source, particularly when the deck says a source is wrong (E19).

### F07 — Finish reproducible provenance for the density plot
- **Type:** unmet request · **Blocking:** yes.
- **Where:** `courses/infotheory/lectures/05-information-bottleneck/lecture12-supervised-vib.html`, S11/p11 L259–281; paired note S11/article11 L146–148; `courses/infotheory/lectures/05-information-bottleneck/checks/check-vib.py`, SVG coverage section beginning L239; target `OUTLINE.md` L18/L63.
- **Wrong:** the note calls the Gaussian-mixture figure exact, but the committed check covers the bar plots, not these four density paths. No committed regeneration routine is identified for them; the outline/work report overstate the coverage.
- **Fix:** extend the existing local check or add an authorized local generator so the specified two N(±1.5,0.7²) conditionals, their equal mixture and N(0,1) reference regenerate the displayed paths. Verify the actual path coordinates against the stated domain and transform, not just a disconnected calculation; record the runnable command in the note/outline. Label the plot as **our illustrative law**, not a figure or experimental result from Alemi et al. Keep the existing geometry if it passes; no cosmetic redraw needed.
- **Reason:** E15 and the contract require a repo-local reproduction path. Independent review recomputed all 4×81 points and found them correct to the stated one-decimal coordinate precision; this is a provenance/check-coverage gap, not a wrong curve (E19).

### F08 — Close the authorized outline housekeeping
- **Type:** design rule · **Blocking:** yes · **Slide/page:** outline mapping/status, no standalone slide.
- **Where/fix 1:** `courses/infotheory/lectures/04-variational-contrastive/OUTLINE.md`, L3 only: **“Status: drafted, in review” → “Status: approved (reviewed 339d04a; closeout 5cfbecf)”**, retaining the job/parent links. plan-v2 explicitly adds this status-only exception to the prior-folder protection; no previous teaching, asset, proof-pointer or other leaf edits are authorized.
- **Where/fix 2:** `courses/infotheory/lectures/05-information-bottleneck/OUTLINE.md`, L63: do not write the rounded `0.115110 = 0.043190 + 0.071921` as an exact decimal equality. Use “total gap≈0.115110; rounded components 0.043190 and 0.071921” or the unrounded sum. The existing note's rounding explanation is accepted.
- **Where/fix 3:** after F01–F07, refresh affected target/root/series ranges, proof locators and any changed page map. Current target section ranges already point to the correct slide-div starts and ends; retain that precision.
- **Reason:** close work-r1 issue11 without silently expanding scope; keep the exact record consistent with the accepted arithmetic and revised files.

## Plan decisions

- Accept the three semantic splits: L11 S28a/b and S29a/b; P11 S05a/b. Actual 123 pairs replace the initial 120-page target. No renumbering or time change.
- Accept bφ for the induced label conditional (already allowed), diagonal-Gaussian mechanism stated only (already allowed by E11), inline RD recall, qualified attribution of the independently derived relevance identity, original-question/added-illustration labels, and the check-vib ID assertion repair.
- Accept the reported dense L11 S26 and L12 S32/S35 after final-size visual inspection: hypotheses and mechanism are readable without reduced prose type. No forced split there.
- Accept rounding conventions when marked approximate; F08 removes the one false rounded equality in the outline. S34's 0.56 averaged probability and 0.560522 averaged-logit result are different calculations, not two roundings of one result; the actual note/check distinguish them correctly.
- The uncommitted note-generation script is not required: the committed note is source. In contrast, a claimed generated numerical plot needs the reproduction coverage in F07.
- Archive locator decision and glyph observation resolved by F05/F06, not accepted as reported. W9–W10 status-only exception is explicit in plan-v2.

## Independent review evidence

- Read all **123 main slides and 123 paired note articles**, checking the original requests, archived sources/historical questions, selected primary sources and design rules before plan compliance. The main relevance identity, derivative chain, VIB identities/signs and both historical solutions are sound at their stated scopes apart from the local statements above.
- Rendered exact git archive, not the working tree. Read all main pages: L11 1–42, L12 1–38, P11 1–22, P12 1–21. Full-size checks included the dense rate/BA cards, proof steps and mechanism figures. PDF exports have **42/38/22/21** pages. P12 15–21 were additionally read from print after a background-tab animation capture artifact; the printed slides are clean. L11's missing proof-end glyph was confirmed in print, not inferred from source.
- Probed every note article at 430-wide viewport / **415 content width including scrollbar**: no horizontal article/display overflow and no KaTeX error elements. Visually read representative narrow articles from all four files. F05 remains because control characters need not trigger a KaTeX error.
- All four numerical check scripts and eight HTML lint checks pass independently. Paired IDs/order/counts and authored totals match. L12 S11's 324 plotted points were independently recomputed: maximum coordinate error <0.05, consistent with one-decimal rounding.
- Target outline's 18 section ranges independently checked against actual first/last slide divs. Full-repo outline lint has the pre-existing unrelated absolute-path error at `courses/trustworthy-ai/OUTLINE.md:333` in this scratch environment and seven pre-existing warnings; do not edit those surfaces for this job.
- Baseline-to-target diff is confined to authorized topic/shared outlines and records. Earlier teaching files, archive, source exams, canonical reference/shared scripts and future topic stubs are unchanged.

## Next handoff

Copy plan-v2/review-r1 unchanged; refresh the living child records and parent job header in the next authorized revision record. Apply F01–F08, rerun scoped checks, and render changed pages plus neighbours at final size and affected notes at narrow width. Report per-finding disposition, source corrections, reproduction command and any split/page mapping in work-r2. Send the exact pushed SHA. Continue C23 commit/limit updates. No closeout, parent integration, W13–W14 build, PR or merge action yet.
