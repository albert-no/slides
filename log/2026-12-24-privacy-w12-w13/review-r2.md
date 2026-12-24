# Review r2 — W12–W13

**Reviewed:** `866d789728d7e5690f47ae1bdbc094a1662fb026`, content head `bd76a6e3292ed889df335020f9a73346e2ddf026`; comparison `55ae905a499515a26b1fa664fed09b6a9350f08c`. **Verdict: revise.** Round2 of3; one review round remains. Plan-v2 remains active.

The major corrections landed: TOFU context, the measured-outcome schematic, model-update versus deletion, primary labels, clean citations and both useful splits. Five small, localized issues remain: calibration qualification, the new harmonic mean's zero case, one historical-Hessian sentence, a six-element recall, and shifted outline anchors. No new proof unit or extra time is needed.

## Prior finding disposition

| ID | Result |
|---|---|
| F01 | Closed: training-objective reduction separated from reference-score agreement; S39 is a fixed-threshold schematic, not a deletion scale. |
| F02 | Closed: update is an attempt; refusal is not proof; note keeps law→score implication. |
| F03 | Closed: correct benchmark scope; proposed held-out protocol clearly distinguished. |
| F04 | Partially closed: assumptions/attribution repaired, but the rewrite dropped the sufficient-noise qualification; fix below. |
| F05 | Closed: additional per-example gradient bound described as sufficient, not necessary. |
| F06 | Closed: names expanded and 3×3 metrics/ROUGE-L explained on main. New aggregation formula has F16 below. |
| F07 | Requested changes closed. A retained source sentence on the changed S16 note was missed in r1; new F17 below. |
| F08 | Closed: Gaussian/point-mass scope correct. |
| F09 | Closed: given/choose/then recap correct. |
| F10 | Partially closed: assumptions now main-body and W13 headers body-sized; new S18a still exceeds the element budget. |
| F11 | Closed: source artifacts removed; local checks added. |
| F12 | Closed: figure title, utility direction and caption-scoped shading uncertainty repaired. |
| F13 | Closed: separate paper-citation lines render cleanly. |
| F14 | Partially closed: figure ID/attribution/counts fixed, but inline anchors changed from slide starts to preceding comments. |
| F15 | Closed: honest IDs+checks accounting; W13 per-row timing assertions now present and independently checked. No history rewrite. |

## Remaining blocking fixes

### F04 — Restore the sufficient-noise qualification
**Type:** fact. **Blocking:** yes. **[judgment]**
- `courses/privacy/lectures/05-data-removal/w13-llm-unlearning.html`, S07/p8, line285: “Same-scale Gaussian noise on both outputs: release laws (ε,δ)-close” → **“Common Gaussian noise calibrated to the residual bound: release laws (ε,δ)-close.”** Equivalent concise wording must say the scale is sufficiently large, not merely equal.
- Matching `w13-llm-unlearning-note.html`, S07/p8, line132: qualify the public common scale as satisfying the previously taught sufficient Gaussian bound for the residual, on its stated parameter range. No new proof or formula on main is needed.
**Reason:** equal variances alone do not imply the claimed closeness. E07/E19 already supply the missing condition; the original “calibrated” qualification was lost in this rewrite.

### F16 — Define the harmonic mean when a metric is zero
**Type:** fact. **Blocking:** yes. **[judgment; new split content]**
- `courses/privacy/lectures/05-data-removal/w13-llm-unlearning.html`, S32b/p35, lines1024–1025: the formula `9 / Σ(1/m_k)` is paired with `m_k ∈ [0,1]` but divides by zero at an allowed endpoint. State the formula for **all m_k>0**, then replace the near-zero sentence with **“Any zero component gives Model Utility zero (continuous extension).”** Retain the positive-component near-zero intuition in the note if useful.
- Matching `w13-llm-unlearning-note.html`, S32b/p35, lines473–485: explicitly state the positive-domain formula and zero-component convention. Keep total time1.5min.
**Reason:** the utility metrics can actually be zero, including the transformed truth ratio. This is an elementary definition repair, not an empirical claim or a new metric implementation. E21.

### F17 — The historical full-Hessian formula is θI, not θN
**Type:** fact. **Blocking:** yes. **[judgment; missed in first pass, on changed note]**
`courses/privacy/lectures/05-data-removal/w12-problems-note.html`, S16/p17, lines236–240:
- “In course notation that formula is θN, with HR” → **“The original displayed formula uses the full-data Hessian, so it is θI in our notation; the retained-Hessian Newton step θN is different.”** Keep the historical quote clearly labelled.
- Message “it is not equal to it” → **“it need not equal it.”** The approximation is not an identity, but equality is not universally impossible.
**Reason:** original `courses/privacy/exam/hw4.tex:275–279` explicitly uses the full-data Hessian. The retained sentence contradicts the session's central distinction; I missed it in r1. Original source remains untouched. E04/E22.

### F10 — Remove the sixth body element from the new recall
**Type:** design rule. **Blocking:** yes. **[judgment]**
`courses/privacy/lectures/05-data-removal/w12-problems.html`, S18a/p20, lines414–426: five table-like rows (Update, three Premises, Conclusion) **plus** the highlight = six body elements. The grid implementation does not exempt table rows from counting. **Remove the redundant highlight at line424**; the title, conclusion row and S18b already establish its point. Keep all five rows and the readable premises. Note may retain the explanation.
**Reason:** DS§1 Priority2 caps this at five. No font/spacing reduction or extra split is necessary. My r1 reference to “two minutes” was wrong: plan-v1/v2 assign S18 one minute, correctly divided0.5+0.5 by the builder. Preserve that allocation.

### F14 — Restore slide-start outline anchors
**Type:** design rule. **Blocking:** yes.
- `courses/privacy/lectures/05-data-removal/OUTLINE.md`, lines55,67,79, and the two new-data-removal topic rows in root `OUTLINE.md` around177–178: refreshed inline anchors now land on the preceding HTML comment, unlike their established `<div class="slide">` convention.
- Examples at this head: W12 theorem **622→623**, Gaussian recall **933→934**; W12 problems S18a **413→414**; W13 weighted gradient **567→568**, TOFU Figure1 **958→959**, S32a **999→1000**, forget quality **1065→1066**, figures **1145/1161→1146/1162**, S45 **1319→1320**.
- Recompute **all changed inline starting anchors** against their actual slide tags after these fixes, preserving the established range-end convention. Do not blindly increment section-table locations: those currently point correctly. Refresh any affected authorized ancestor locations; do not edit unrelated outlines.
**Reason:** DS§10 explicitly rejects this off-by-one change. Range lint accepts existing comments, so semantic spot-checking is required. Counts, status and the corrected S30 identity are otherwise right.

## Source decision and plan corrections

**Accept work-r2's TOFU normalization choice.** The pinned PDF's §2.2.2 prose and Table1 differ exactly as reported. Keep the note's explicit conflict disclosure and follow the prose; no main formula or replication claim is needed. E21 records this. No new plan version: this follows plan-v2/E18 and DS§6.

Accept S18a/b and S32a/b with their existing1 and3 minute totals. E22 corrects my r1 timing wording; frozen records remain unchanged. No scope, argument, depth or teaching-time change is authorized.

## Request coverage

| Request | Status |
|---|---|
| C01 | This folder built; overall course still incomplete. |
| C02 | Done: two120-minute lectures and two60-minute sessions. |
| C03 | Main proof/example depth retained; F04/F16/F17 qualifiers remain. |
| C04 | Historical source/attempt/solution structure retained; F17 source sentence remains. |
| C05 | Done: earlier Gaussian material used appropriately. |
| C06 | Done: narrow selection, one LLM benchmark. |
| C07 | Depth unchanged; no new theorem unit. |
| C08 | Practical application/context present; remaining qualification F04/F16. |
| C09 | Accepted archive untouched. |
| C10 | No diffusion. |
| C11 | Approved sequence unchanged. |
| C12 | Useful splits retained; F10 capacity correction remains. |
| C13 | Method names, benchmark context and metric explanation now done. |
| C14 | Readable primary text; only F10's redundant sixth element remains. |
| C15 | Earlier LiRA content untouched; no calibration unit added. |
| C16 | Earlier watermarking content untouched. |
| C17 | Folder6/W14 still held, not completed here. |
| C18 | Approved objectives/budgets unchanged. |
| C19 | Sequential folder5 only; parent not integrated. |
| C20 | Six new child commits verified pushed. |
| C21 | No actual session limit or recovery timer. |
| C22 | Brief consolidated commit update supplied; no separate round chatter. |

## Verification

Exact git extraction; six new commits628b0b7/cc49f48/dc0cfa1/45465b3/bd76a6e/866d789 limited to authorized files. REST child866d789 and parent4de9483 match. Frozen reviewer copies byte-identical; work-r1 unchanged. No accepted teaching/archive/exam/reference/shared script/parent-log changes.

Counts and printed PDFs **56/32/57/28 =173**, paired notes173, total360min. Independent split aggregation matches every original row and every section budget. All four check scripts and eight lints pass. All-deck scroll checks and all-note415px checks show no overflow. Seventy changed/paired/neighbour main pages rendered/read (8 W12 lecture,16 W12 problems,37 W13 lecture,9 W13 problems); changed notes text-read and representative narrow notes visually checked. No new clipping, footer collision, KaTeX error or sub-body essential table heading found. F10 is a manual element-count finding, not an overflow claim.

Scoped range lint passes; the one inherited environment-only absolute-path error at unchanged `courses/trustworthy-ai/OUTLINE.md:333` and seven warnings remain. F14 is a semantic-anchor issue invisible to range lint. No empirical replication; raw paper crops unchanged.

## Round-3 handoff

Fix only F04/F10/F14/F16/F17 and necessary paired notes/checks/outlines. Keep plan-v2, all times and stable IDs; no broad rewrite. Recheck changed pages plus neighbours; rerun local checks/eight lints/narrow notes and verify actual outline anchors. Copy this review unchanged, refresh child living records and return work-r3 with exact pushed SHA and five finding dispositions. Round3 is the final routine round; unresolved blocking findings then escalate to Albert. Parent integration, folder6, F09, PR and merge remain held.
