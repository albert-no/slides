# W9–W10 — review round 1

- Reviewed commit: **921aaec11cb9cadacb8bb1cd52fb79ba7cd7e65a**, pushed on `2026-12-22-infotheory-w09-w10`; local/origin refs matched at handoff.
- Baseline: **6e8a9ee389fd6d7cb9077697cbb448e5ca4f3b95**.
- ID-only commit: **4da6ef3ee4e8a1839989949fff6ae646f9866559**; independently verified against pre-ID **ebe7fb246817bc2db7c0be954232a3f5c0523351**: all eight HTML files are byte-identical after stripping only `data-slide-id` attributes.
- Verdict: **revise**. Round **1 of 3**. F01–F10 below block approval; no escalation. Revised work order: **plan-v2.md**, evidence E16–E17.

## What matters

1. Correct the logical qualifications: uniform priors are sufficient, not necessary, for ratio/MAP decision agreement; state the full candidate sampling law on the InfoNCE theorem; do not equate empirical training with a rising population bound.
2. Keep the strong proof/application structure. The two-KL InfoNCE proof, its finite-candidate example, the row/column CLIP reduction, and both historical problem solutions are sound at the stated working scopes. The RD endpoint repairs and original-question provenance are particularly good. No new theory unit is needed.
3. Repair the local usability misses: reduced-size CLIP captions/status prose, two horizontally scrolling note equations, numeric-header alignment and outline pointers. Main-page geometry otherwise renders cleanly.

## Request coverage

“Done” means the requested component is present within this child's scope, not approval of the entire course. The findings below remain the completion gate.

| Request | Done? / result |
|---|---|
| C01 | Done for folder 4: new active topic, protected earlier folders |
| C02 | Done: two weekly lecture/problem pairs, scheduled 120/60 with authored 90/40 |
| C03 | Present; not yet fully accepted: examples and main proofs retained, qualifications F01–F06 pending |
| C04 | Done: Final24 P2(a–c), Midterm24 P1(1)/(3), original questions and worked solutions |
| C05 | Done: selected BA/DV/InfoNCE/CLIP core, no extra survey |
| C06 | Done in scope/depth: selected proofs remain on main; bounded corrections do not add theory units |
| C07 | Done: prediction/representation, neural critics, CLIP and zero-shot applications; F01/F03/F06 qualify claims |
| C08 | Already done in earlier child; archive untouched |
| C09 | Approved parent plan-v4 preserved |
| C10 | Done: not generative-model-heavy |
| C11 | Done: BA→prediction, DV→critic, InfoNCE→CLIP→prompt scoring |
| C12 | Already done in W1–W3; protected and not duplicated |
| C13 | Already done in W5–W8; cumulative RD practice here is appropriate |
| C14 | Retained for W13–W14; that folder remains held, not falsely marked complete |
| C15 | Done: both sessions explicitly use earlier-week material |
| C16 | Done in draft: four main decks and four paired notes |
| C17 | Done: exact fourth topic folder; no later-folder build |
| C18 | Done: both weeks have lecture/problem decks and notes |
| C19 | Done: independently recomputed 90/90/40/40, including 13/10 minutes of student work |
| C20 | In progress: previous gate verified; this child requires revision before closeout/integration |
| C21 | In progress: full content/source and rendered-usability passes completed; round 2 required |
| C22 | No actual quota limit reported or observed; no five-hour timer active |
| C23 | Done through the handoff: commit/status updates reported, including pushed work report 1af3ff7 and header 921aaec; continue every-commit/actual-limit reporting |

## Blocking findings

All paths and line numbers below refer to the reviewed commit. Preserve immutable IDs and original time allocations; synchronize main, note, outline, checks and any changed page mapping. `[judgment]` marks wording/content decisions for slides, not a context-free replacement worker.

### F01 — Sufficient is not necessary for MAP agreement
- **Type:** fact · **Blocking:** yes · **Where:** `courses/infotheory/lectures/04-variational-contrastive/lecture10-infonce-clip.html`, S38, p41, L811–817; paired `courses/infotheory/lectures/04-variational-contrastive/lecture10-infonce-clip-note.html`, S38, article41, L524–528.
- **Wrong:** the argmax equality says “only if p_C is uniform”; “MAP needs … equal priors” repeats the necessity claim. Nonuniform priors can still give exactly the same decisions. The planner's E10/plan-v1 wording also overstates this; E16 and plan-v2 correct it.
- **Fix:** change the equality annotation to **“if p_C is uniform”**. `[judgment]` Recast the highlight as **“A sufficient route to MAP: correct label ratio · matching label variable · uniform priors.”** In the note, distinguish decision agreement from equality of the full posterior, and say nonuniform priors can agree but need not. Remove the unqualified “only” from the softmax-posterior paragraph, or explicitly give the strictly-positive conditional-support assumption before a necessity assertion. Keep the warning that arbitrary prompt scores are not calibrated posteriors.
- **Reason:** a sufficient Bayes-model condition must not become a false necessity theorem. E16 supplies a finite positive counterexample; no extra slide is required.

### F02 — Put the candidate independence assumptions on the theorem
- **Type:** fact · **Blocking:** yes · **Where:** `courses/infotheory/lectures/04-variational-contrastive/lecture10-infonce-clip.html`, S12, p12, L259–264; paired `courses/infotheory/lectures/04-variational-contrastive/lecture10-infonce-clip-note.html`, S12, article12, L176–177.
- **Wrong:** the theorem omits J independent of X and conditional independence of all candidate draws given (X,J). The note incorrectly says these are all on the slide. Marginal laws alone do not specify the experiment used in the proof.
- **Fix:** include **K≥2; J uniform and independent of X; given (X,J), candidates are mutually independent, with Y_J drawn from p(.|X) and each other candidate from p_Y**. Retain finite positive alphabets, any real critic and population expected CE. Keep the note consistent. `[judgment]` Compress or split the theorem semantically if necessary; never remove hypotheses or shrink type.
- **Reason:** the theorem must be self-contained and match E07/E08 and the correct S06 experiment.

### F03 — Qualify the representation-training claim as population loss
- **Type:** fact · **Blocking:** yes · **Where:** `courses/infotheory/lectures/04-variational-contrastive/lecture09-variational-mi.html`, S19, p19, L435; paired `courses/infotheory/lectures/04-variational-contrastive/lecture09-variational-mi-note.html`, S19, article19, L210–213.
- **Wrong:** “log-loss training raises a lower bound” and the note message promise progress from training, while the displayed bound contains population expectation.
- **Fix:** `[judgment]` Point → **“Reducing population log-loss raises this MI lower bound.”** State the same condition in the note message and explanation; empirical loss reduction alone gives no such guarantee. Keep the existing separate warning that even raising the population bound need not raise the true MI when the encoder changes.
- **Reason:** this is the central population-versus-estimate distinction, not an optimization guarantee (E03/E16).

### F04 — Qualify the shuffle exception and index sampling
- **Type:** fact · **Blocking:** yes · **Where:** `courses/infotheory/lectures/04-variational-contrastive/lecture09-variational-mi.html`, S32, p32, L680/696–698; paired `courses/infotheory/lectures/04-variational-contrastive/lecture09-variational-mi-note.html`, S32, article32, L320–321. Related dependence wording: same main file S06 p6 L198 and same note S06 article6 L89–92.
- **Wrong:** the mixture is asserted to be “not p_X p_Y” without an exception, although it equals that product when P=Q (including the immediately preceding independent example). Independence of the permutation/index choice from the data is unstated. “Pairs … stay dependent” is stronger than the required non-independence guarantee.
- **Fix:** introduce **iid pairs and a uniform permutation independent of the data**; change “not p_X p_Y” to **“generally not p_X p_Y”**, with the P=Q equality exception in the note. State that the distinct-index repair chooses indices independently of observed values. `[judgment]` Use **“Reusing examples does not guarantee independent pairs”** for the general caveat on S32 and align S06's general message; retain the checked dependent toy example.
- **Reason:** the exact mixture calculation is good; its interpretation needs the same hypotheses and exceptions. E16 corrects E05's earlier shorthand.

### F05 — Do not identify the joint law with its batch marginal
- **Type:** fact · **Blocking:** yes · **Where:** `courses/infotheory/lectures/04-variational-contrastive/lecture10-infonce-clip-note.html`, S14, article14/p14, L200.
- **Wrong:** the message calls Q0 and P “two laws on the same tuple Z.” P is on (J,Z); its Z-marginal is M. The main formula and subsequent explanation are correct.
- **Fix:** message → **“Q0 is an independent reference law on Z; P is the actual joint law of (J,Z), with one positive slot.”** Keep M as the marginal introduced on S15, not an alias for P.
- **Reason:** the proof's two KL terms depend on keeping the sample spaces and expectation laws distinct (E08/E16).

### F06 — State the free-score gradient interpretation accurately
- **Type:** fact · **Blocking:** yes · **Where:** `courses/infotheory/lectures/04-variational-contrastive/lecture10-infonce-clip.html`, S31, p33, L706–707; paired note S31 for consistency.
- **Wrong:** “lowers each S_ij” includes the positive entry; “Score coordinates held fixed” contradicts the asserted score update. The derivative itself and paired note's partial-derivative explanation are correct.
- **Fix:** `[judgment]` use **“Free-score descent: raises S_ii; lowers S_ij for j≠i”** and **“Shared encoder parameters couple the score changes.”** Keep the note distinction: other entries are fixed when taking a partial derivative, not every entry fixed during a gradient step.
- **Reason:** separate the coordinate derivative from actual shared-parameter training (E10/E16).

### F07 — Restore body-size CLIP keys and status prose
- **Type:** design rule · **Blocking:** yes · **Where:** `courses/infotheory/lectures/04-variational-contrastive/lecture10-infonce-clip.html`, reduced-size rules L48/L52; S24a/b p24–25 L472/481, S34 p36 L750/755, S36a/b p38–39 L775/784, S39 p42 L825–828.
- **Wrong:** `.v10-key` and `.v10-tag` reduce ordinary caption/card paragraphs below canonical body size. These include essential figure-reading keys and “proof applies / bound not inherited,” not non-crucial diagram sub-labels or native component tokens.
- **Fix:** restore canonical body type for these paragraphs. `[judgment]` Shorten the keys or split if needed, preserve the diagram interpretation and theorem/application status, and de-emphasize by color rather than size. Recheck every listed slide in live and print views.
- **Reason:** DS §1 Priority0 applies to captions and card prose; a custom class name does not create a font-size exception.

### F08 — Break two note equations at narrow width
- **Type:** design rule · **Blocking:** yes.
- **Where/fix 1:** `courses/infotheory/lectures/04-variational-contrastive/lecture09-variational-mi-note.html`, S08, article8/p8, L109: split the Bayes posterior and ratio simplification into separate displayed steps, keeping all equalities.
- **Where/fix 2:** `courses/infotheory/lectures/04-variational-contrastive/problems10-mi-information-density-note.html`, S02, article2/p2, L70: split the conditional-MI/KL identity into short aligned steps or define the conditional KL term separately.
- **Wrong/reason:** at a 430-wide viewport the actual KaTeX displays have horizontal scrollbars, respectively scroll/client widths 377/367 and 345/332; the second loses its closing portion without scrolling. Screenshots independently confirm both. DS §9 requires no horizontal article overflow, not merely no document-level overflow. Do not shrink type. Recheck these and adjacent articles after reflow.

### F09 — Repair section pointers and the authorized series status
- **Type:** design rule · **Blocking:** yes · **Slide/page:** outline mapping for all four decks; no standalone slide.
- **Where/fix 1:** `courses/infotheory/lectures/04-variational-contrastive/OUTLINE.md`, section tables L37–41, L55–59, L75–79, L91–94: every range starts at the preceding ID comment rather than the first slide element (e.g. L09 :53 should start at current :54). The closing ranges also include the progress-bar element after the deck. Recompute against the revised source: first slide opening element through last slide closing element. Refresh affected proof/source pointers and page counts in the same revision; do not blindly add one after editing.
- **Where/fix 2:** `courses/infotheory/lectures/OUTLINE.md`, L13: **“drafted, in review” → “approved; closeout 6e8a9ee”** for W5–W8, retaining its deck count/job link. This series outline was already authorized; plan-v2 makes the status correction explicit. Do not alter W5–W8 teaching files or frozen reviews.
- **Reason:** DS §10 requires accurate slide-element section starts and current continuity records. This also resolves work-r1 plan issue9.

### F10 — Align numeric headers with their right-aligned columns
- **Type:** design rule · **Blocking:** yes · **Where:** `courses/infotheory/lectures/04-variational-contrastive/lecture10-infonce-clip.html`, S08 p8 L208–211 (loss), S11 p11 L248–250 (π1), S32 p34 L715–717 (τ and p1); alignment rule L41.
- **Wrong:** numeric data cells are right-aligned while their headers remain left-aligned. The rule is applied only to `td.num`.
- **Fix:** apply matching numeric-column alignment to the corresponding headers as well as values. Keep the other label columns unchanged; inspect the three tables after the change.
- **Reason:** DS §7's table rule explicitly requires headers to sit over their numeric columns. This is not a request to restyle the default table-header font.

## Plan issues and accepted deviations

All nine work-r1 issues have a disposition:
1. **Accept finite-positive S29a/b corollary.** Explicitly adopted in plan-v2/E17. Do not broaden to a general continuous proof.
2. **Accept precise Radford locators** §2.2/Fig3 p3, §2.5 p4 and Fig1 p2.
3. **Accept b(x)** for the score shift. F01 concerns the necessity claim, not the symbol.
4. **Accept P09 endpoint/key repairs** and labelled σ²>0 working scope.
5. **Accept P10 labelled working scopes**, n≥2 and finite alphabets, separate from verbatim questions.
6. **Accept check-script post-ID repair** at 984f9ef; it is scoped and validates the new immutable IDs.
7. **Accept verbatim questions/necessary hypotheses as bounded density exceptions** where rendered cleanly. This does not excuse the omitted assumptions in F02.
8. **Accept L09 S34's native table-header style.** No local type reduction or forced restyle requested there.
9. **Authorize stale series-status correction**, F09. Earlier teaching content remains protected.

All six semantic splits and reported retitles are accepted. Source flags BA2003/DV1983 are resolved by Poole's exposition and bibliography (E17); no claim of direct original-paper inspection. Optional source-note wording can be upgraded accordingly, with the leaf summary refreshed if changed. Existing exact crop provenance plus linked full PDF is sufficient; no duplicate full-figure artifact required.

## Independent checks and review coverage

- **Scope:** baseline→reviewed diff contains 31 files, confined to the fourth topic, authorized root/series outlines and child/parent/completed-topic records. Earlier teaching files, archive, canonical sources, shared reference/scripts and future-topic stubs are unchanged.
- **Content/source pass:** all 123 main slides and all 123 paired note articles read. Compared selected theorems/claims with primary source locators (Poole, CPC, Radford), source questions/keys and the established active prerequisites. Independently checked the finite gap calculations and RD/coin/information-density solutions. E16 records the qualification corrections; plan is not used as evidence.
- **Structure/timing:** 36/43/24/20 main/note pairs; bijective ordered IDs; each cumulative note time independently recomputed, totals 90/90/40/40. Section totals match work-r1. Body-element budget scan reports no violations. Cumulative session pauses are included, not added to totals.
- **Numerical checks:** all four scoped scripts pass in extracted scratch. P09's three regenerated SVGs are byte-identical to the reviewed assets. Nothing in the exact source snapshot was edited for review.
- **Lint:** all eight HTML files pass. Topic paths exist. Full-repo outline lint in this review environment has one unrelated pre-existing absolute-path error at `courses/trustworthy-ai/OUTLINE.md:333` (`/workspace/agent/lec09/r4/build_deck.py` absent), plus seven existing warnings. No new-topic missing/range error; semantic start-pointer misses are F09 and are not detected by that lint.
- **Live visual pass:** all 123 main pages inspected after transition completion at 1280×720, plus full-size checks of proof, source-crop and quoted-question pages. No clipping, overlap, math-render errors or footer collisions observed; the type/alignment violations above remain despite clean geometry.
- **Print:** full PDFs generated with 36/43/24/20 pages. Independently inspected L09 p13/34; L10 p20/25/30/41; P09 p6/21; P10 p4/16. These match the live content and show no print-specific breakage. This is a selected print-page audit, not a claim to have visually inspected every PDF page.
- **Narrow notes:** all 123 articles probed at 430 width; selected theorem/proof/endpoint articles visually read at that width. F08 identifies two real display scrollers missed by the executor's reported clean probe. No KaTeX errors. Scratch evidence: `render-r1/` in the reviewer working folder; do not copy scratch into tracked records.

## Revision handoff

Apply F01–F10 under plan-v2, preserve the successful argument and all authored time totals. Update outlines/paired notes in the same change, run numerical/HTML/ID/timing checks, and report changed IDs, neighbours inspected and each finding's disposition in **work-r2.md**. Next reviewer pass is changed slides plus neighbours, not a new full-deck rewrite. Copy plan-v2/review-r1 unchanged and refresh living child/parent job/evidence/requests records at the next push. Continue commit/actual-limit pointers. Do not close out, integrate the parent or start W11–W12 yet.
