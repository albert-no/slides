# Review r2 — W1–W3 clarity

- Reviewed commit: **97e211d2eaa65a17981d98f2d6338969e58c9b88**, pushed; local/origin/GitHub REST agree.
- Revision comparison: b3309d0b021ab506ca04019064e7428cc3ffb5eb → 97e211d2eaa65a17981d98f2d6338969e58c9b88. Original baseline remains ff3811240862e7e55bfc891e2c5e21ab26ddf673.
- Verdict: **revise**. Round **2 of 2**; job state **escalated**. This is the review-round cap, not a Codex/Claude usage limit. No further implementation/review round is authorized pending Albert's decision.

## What matters
1. The revised cross-entropy proof and training/evaluation separation are clear. The price annotation and LLM expansion are correct; keep these changes. No loss of proof depth or student-work time.
2. Two table pages still exceed the explicit five-body-element ceiling. They render without clipping, but a clean render does not waive this rule. Both can be fixed by removing already-redundant narration, not by another wholesale expansion.
3. Three lecture-1 note articles retain pre-split page references. Correct these before accepting the instructor notes as synchronized.

## Request coverage
| Request | Result |
|---|---|
| C24 — more friendly, step-by-step pages | Substantially done:254 main pages, including three additional L01 splits. F02/F05 capacity remnants remain. |
| C25 — application background, especially LLM after old L01 p24 | Content done. S38/S39/S40a/S40b follow S24, now pp39–42; tokens, prefix, fixed neural predictor, observed targets and training versus held-out evaluation are explicit. The bridge remains5min. F05 is a design issue, not missing background. |
| C26 — improve undifferentiated black prose | Semantic emphasis and step separation work. Remaining table-plus-narration capacity defects are specified below; no claim of clipping or unreadable typography. |
| C01–C22 — existing course/depth/problems/archive/time/sequence | Preserved within this folder. All three lectures90min and three sessions40min; source answers, original group totals and work pauses unchanged. Other folders remain protected/held. |
| C23 — each commit / actual limit update | Local25a28d2 and caf70f9 pointers arrived separately; the pushed97e211d handoff and included commits were reported. No actual usage limit, hence no five-hour recovery timer. |

## Dispositions
| Finding | Result |
|---|---|
| F01 | **Closed:** L01 S13a p18 braces the whole negative log-probability; note agrees. |
| F02 | **Partially fixed, still blocking:** S13b2 p20 correctly separates averaging; S13b1 p19 still has6 body elements. |
| F03 | **Closed:** S16b1/S16b2 pp24–25 use2/3 aligned rows, retain positive-q algebra, source-zero convention and extended-value case. |
| F04 | **Closed:** S39 p40 names large language model (LLM), with autoregressive scope and fixed-parameter/changing-context distinction. |
| F05 | **Partially fixed, still blocking:** S40b p42 correctly separates fitting/evaluation and restores normal card-prose spacing; S40a p41 still has7 body elements. |
| F06 | **Closed:** L02 S04b p5 and L03 S20b/S30a pp30/50 each meet the five-element limit; proof obligations and mismatch trace remain. |
| F07 | **Closed:** P01 S04/S05a/S05b pp5–7 meet the limit; S04 retains the blank scaffold and6min work allocation; nonuniformity warning is beside the p8 comparison. |

## Remaining findings and proposed narrow fixes
These are self-contained proposals for Albert's decision, **not a new work order**. Paths and line numbers refer to97e211d. Retain every current ID, page count and time if using the proposals below. No type/spacing reductions or new wrappers to evade capacity counting.

### 1. F02 — Remove redundant table narration [judgment]
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/lecture01-entropy-loss.html`, **S13b1 p19, divL587, bodyL590–597**; paired note articleS13b1 atL279.
- **Type / blocking:** design rule / **yes** (persistent).
- **What remains:** four table rows + two independent prose elements = **6**, above DESIGN_SYSTEM §1 Priority2's maximum5. Splitting off the average was correct; the new extra narration reinstates the capacity violation.
- **Precise proposal:** remove the two lines atL596–597 beginning “Weight…” and “Price…”. Keep the table's source/model/price labels and all values; retain their explanation in the paired note, where it is already present. Keep S13b2 unchanged. S13b1 remains0.75min.
- **Reason:** the table itself distinguishes the roles; narration can be spoken without adding a second reading pass.

### 2. F05 — Let the prefix/target table stand alone [judgment]
- **Where:** same main file, **S40a p41, divL1038, bodyL1041–1049**; paired note articleS40a atL565.
- **Type / blocking:** design rule / **yes** (persistent).
- **What remains:** five table rows + two prose elements = **7**, above the same maximum. The intended separation from training/evaluation is successful, but the replacement prose consumes the space released by the split.
- **Precise proposal:** remove the two post-table lines atL1048–1049 (“Every prefix…” and “Score is small…”); retain both explanations in the paired note, where they already occur. Keep the full table, title and toy-source citation. Keep S40b unchanged and S40a at1min.
- **Reason:** the title/table already show where prefix/target pairs come from; the log-loss interpretation has already been introduced. No application context, caveat or training/evaluation distinction is lost.

### 3. F08 — Finish the note page-reference migration
- **Where:** `courses/infotheory/lectures/01-entropy-lossless/lecture01-entropy-loss-note.html`, **S02 p2 L62; S36 p65 L883; S37 p66 L894**.
- **Type / blocking:** design rule / **yes** (new integration finding; DS §9 layer consistency and the plan's explicit cross-reference requirement).
- **Precise replacements:**
  1. L62: Mismatch **16–35 →16–37**; Prediction Metrics **36–62 →38–65**. Leave Uncertainty5–15 unchanged.
  2. L883: CE=H+D **22–23 →23–25**; Gibbs with equality **28–33 →30–35**; H≤log m **34–35 →36–37**; E[hat h]=CE **41 →44**. Leave H≥0 and additivity pointers unchanged.
  3. L894: **Slides22–23 →Slides23–25**; **Slides48–49 →Slides51–52**.
- **Reason:** the current pointers land on different topics or omit the proof/equality steps after the new splits. The note's updated overview already uses the correct ranges, so its closing/contents references must agree. These are within this child, unlike the explicitly deferred W4/W9–W10 source locators.

## Independent verification
- Read all revised main/note source blocks and their neighbours, the full revision diff and affected note locators; no new source claim or mathematical result. The existing finite-alphabet/support/log-base conventions and prior source checks remain applicable. Source figures/data, historical questions and protected files are unchanged.
- Read **32 changed/adjacent pages in both live1280×720 and print**: L01 pp17–26,37–43; L02 pp4–6; L03 pp29–31,49–51; P01 pp4–9. Correct navigation IDs/footers, no visible clipping/overlap/footer collision or KaTeX errors. Raw geometry probes flagged only hidden MathML/oversized underbrace paths, not visible overflow. No full254-page reread is claimed in round2.
- Four PDFs have66/60/61/20 pages. P02/P03 are byte-identical to the first reviewed handoff and retain their prior render verification.
- Four changed notes at430px viewport/415px content width: document width415, no overflowing math or KaTeX errors. L03's unchanged S27a source-figure paragraph still has the previously accepted2px border-only width excess, not a new regression.
- All254 main/note IDs are unique and match in order; note page headings and elapsed totals match. Every r1 ID's time is unchanged, or exactly preserved across its new split. Totals90/90/90/40/40/40; bridge5min; work pauses preserved. Course inventory943=638lecture+305problem pages.
- Independently reran four numerical suites and12HTML lints: pass. Scoped root/series/leaf outline-lint:0 stale pointers/0 warnings; all52 leaf boundaries independently land on slide div starts/closing ends. Root L01 proof pointers269/681/833 remain correct.
- Exact frozen plan-v1/plan-v2/review-r1 and current requests/evidence copies verified. Diff limited to authorized topic files/local metadata/scoped outlines/logs; no later-topic teaching, archive, canonical source, shared reference or root-script changes.
- Parent PR86 is open/unmerged atff3811240862e7e55bfc891e2c5e21ab26ddf673, unchanged. No parent integration or merge authorization.

## Escalation and record-only action
Ask Albert to authorize **one narrowly scoped additional correction/recheck** for persistentF02/F05 and newF08. No further round is inferred from the original build order. Do not implement the proposals or advance to W4 while awaiting his decision.

For the record only, slides may copy this frozen review and refresh the current **child** job/requests/evidence in **one child-log-only normal commit/push**, announcing its exact SHA. This is an escalation record, not an approved closeout. Do not refresh the parent record in that commit; the reviewer-owned parent header/evidence will be copied with the next authorized work record. No teaching/outline edit, parent fast-forward, new PR, merge, main push or force push. Keep the existing PR unchanged.
