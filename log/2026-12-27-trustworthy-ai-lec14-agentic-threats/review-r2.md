# Lecture 14 — independent review round 2 of 3

- **Reviewed exact pushed head:** `f68b184b1e91c13a5cb398a36db497843279d215`; GitHub ref matched, HTTP200.
- Prior reviewed head `70526310efcbb9b3649cc4a9326908b6a0b866fa`; baseline `f781750171f2b76f57b30e35db03f61e558236ec`. Content `68c29a3e06b902298a7195e06105d6b74e0b287f`; separate own-record/report commits verified.
- **Verdict: revise.** Three new bounded design blockers F12–F14 remain. The prior factual, bilingual, metric-definition, thirteen density-site and math-layer repairs pass; preserve them. Next exact review is **FINAL round3of3**. C24/C25 do not waive that ceiling.
- Actual scope: **48 main /48 EN /48 current KO +52 historical KO /11 optional tech;80 minutes**. The two technical splits explain raw correctness and uncertainty separately without changing the core argument.

## Coverage and independent checks

The R1 complete request/source/note audit remains the unchanged baseline. R2 rechecked changed frames and their neighbours, all24 changed complete EN articles and all24 matching KO articles, current guide context and all actual maps. C01–C08/C11/C17 remain covered, with final design acceptance pending F12–F14; C12–C14 motivation/incremental story/single ending remain satisfied. C16 preservation passes. C09/C21/C22/C24/C25 separate branches, parallel review and automatic eligible continuation are honored; no actual usage limit is established. C10/C15/C18–C20/C23 remain earlier-lecture-specific requests/decisions, not new L14 work.

- Independent content, bilingual/handoff and visual lanes completed. Root additionally viewed main12/25/40 and tech5/8. Visual coverage:29 main+11 tech settled1280×720 frames,48 complete affected EN/KO articles,7 complete guide sections and headers at430px, plus4 selected PDF pages. No missing image, math failure, horizontal overflow, clipping or footer collision observed in that scope. All37 rendered dependency paths match exact git bytes before/after; reviewer services stopped. Unchanged historical material was not substantively re-audited.
- Five HTML lints pass. Ten nongit checker groups pass; its git-only scope group cannot execute inside a nongit archive. The equivalent exact baseline-to-head path audit independently passes (70 paths, zero outside the authorized set); **no claim that all11 groups ran successfully**. Three generated SVGs reproduce byte-for-byte in scratch; fixture arithmetic and common scale remain unchanged. No checker invariant was weakened: only the actual tech sequence changed.
- Only11 authorized course paths and own logs changed in R2. Frozen plan/review/request copies match at receipt; prior frozen reports remain unchanged. The p4 JSON edit is solely the raw-correctness source locator PDFp4→p5. Canonical source assets remain unchanged. Original backup and all39 additive-archive paths (37 original copies+2 manifests) are unchanged; all37 copies still match baseline bytes/hashes. All52 historical KO blocks and the guide historical appendix are byte-identical to R1.
- All48 main/EN/KO IDs, literal English headings/subtitles, page/start-line/minute rows and guide map rows verified; total80.0, blocks8/17/17/20/18. All11 tech rows and20 EN/20 KO/9 guide destination passages resolve to their intended final technical topic. All489 local href occurrences resolve; this is not a claim of external access.
- Primary evidence remains the pinned Cloud v1, official ICML2024 control paper and dated2025 Vend reports; R2 selectively reread the relevant local primary passages and reused unchanged verified crops. No new empirical measurement, full literature re-audit, historical endorsement or operational/cryptanalytic work.

## Prior finding dispositions

| ID | R2 disposition |
|---|---|
| F01 | **Closed semantically.** Parameter updates, possible learned persistence and lasting runtime consequences are distinguished in all current layers. New S71 density is separately F14. |
| F02 | **Closed.** Worded-prompt/numeric-completion pairs and absence of the teacher animal instruction are explicit. Residual title shorthand is optional F15.1, not a false whole-input assertion in context. |
| F03 | **Closed.** Mean confidence interval, three seeds for fine-tuned conditions, not individual-run range/per-answer chance, and separate pre-training reference agree across layers. |
| F04 | **Closed.** Perfect detection is explicitly bounded by the benchmark's detectable-failure definition, not general GPT-4 capability. |
| F05 | **Closed.** Controls measure/test alternatives rather than eliminate prior preference. |
| F06 | **Closed.** Net-worth alt is qualitative, with axes/interventions/noncausal limits intact; no new pixel-derived values. |
| F07 | **Closed.** S11/p4 and new S11b/p5 separate safety/usefulness; all correctness variables and22%/54% roles are readable body keys. |
| F08.1–F08.13 | **All13 closed.** The specified reading counts fit without losing necessary scope/role/axis/conditional-revenue meaning. New S71 is a distinct changed consumer, F14. |
| F09 | **Math-layer repair closed.** Worked expressions now use HTML/KaTeX, redundant SVG arithmetic became actual plain words. New native-size reduction is separately F12. |
| F10 | **Closed by complete incorporation.** Work-r2 incorporates all of review-r1 Appendix A and supplies deterministic final maps/substitutions; see carry-forward below. |
| F11 | Taken items1–4 pass. Optional dashed-line/read-date/gloss polish may remain declined. No extra round for preferences. |

## Remaining blocking findings

Paths are repo-relative. Each `[judgment]` choice belongs to slides; preserve the required meaning rather than blindly copying wording.

### F12 — Keep native math size in the new overlays
**Design rule; blocking.** `courses/trustworthy-ai/lec14-agentic-threats.html:168`, S58b/mainp12, overlays:496–498; `courses/trustworthy-ai/lec14tech.html:46`, S15/techp6:166–171 and S17/techp10:272.

**Current → fix [judgment]:** remove the scoped `.l14r2-lab .katex { font-size:1em; }` reduction. Keep the existing normal-size overlay container and the successful HTML math conversion; allow bundled KaTeX its native treatment. Reposition/recompose if needed, never shrink essential math to fit.

**Why:** ten rendered calculations are24.8px instead of the native30.008px at that same container. DS§1 Priority0 preserves component-native type. Reviewer-only DOM removal restored native size on allthree consumers; their diagnostic renders fit without collisions. Those diagnostics are not submitted implementation. No change to expressions, fixture quantities or source figures is requested.

### F13 — New uncertainty explanations need primary-label weight
**Design rule; blocking.** `courses/trustworthy-ai/lec14tech.html`, **S16c/techp8:203–224**, primary explanations:214–216,219.

**Current → fix [judgment]:** the complete explanations following “Fine-tuned bar:” and “Black bar:”, the seeds definition, and the text inside “It is not” must receive the established bold primary-diagram-label treatment, not inherited weight300. Keep their body-size floor, semantic colors, mean/seed qualifications and six-line reading count.

**Why:** these labels carry the argument, especially the warning-box text; they are not ticks or source annotations (DS§8). A reviewer-only bold diagnostic fits without collision. This is scoped to newly authored S16c, **not a blanket restyle of unchanged diagrams or source panels**.

### F14 — S71's precision repair adds an eighth reading line
**Design rule; blocking.** `courses/trustworthy-ai/lec14-agentic-threats.html`, **S71/mainp25:808–839**, runtime heading:824, endpoint:832–834.

Current training heading1 + upper row2 + runtime heading1 + lower row3 + bottom qualifier1 = **8 lines**, counting parallel columns by their longest column, excluding title/citation. The endpoint is “Action now / no weight update / in this example.”

**Fix [judgment]:** move the scope into the heading: “RUN TIME” → **“RUN TIME IN THIS EXAMPLE”**; endpoint → **“Action now / no weight update”**. Equivalent two-line recomposition is acceptable. Preserve the explicit example restriction, parameter-update distinction, bottom screening qualifier and notes' lasting-effects explanation. Align accessible text if wording changes its meaning. Do not turn this into a universal claim that runtime never updates weights. This recovers seven lines without shrinking or compressing prose.

## F15 — Optional wording harmonization; nonblocking

1. `courses/trustworthy-ai/lec14-agentic-threats.html:693`, S66a/mainp20: “Keep Number-Only Examples” → preferably **“Keep Number-Only Completions”** `[judgment]`. Synchronize EN heading:224, KO heading/English subtitle:456 and current guide map if adopted. The full frame, alt and notes already qualify the examples correctly, so this alone does not reopen F02.
2. `courses/trustworthy-ai/lec14-agentic-threats-note.html:254`, S67b/mainp23, paired KO:497: “three random seeds per condition” → **“three random seeds per fine-tuned condition”**; Korean equivalent “미세조정한 조건마다 무작위 시드(seed) 3개”. This harmonizes a short summary with the explicit next article/tech frame; no substantive unresolved F03 claim in context.

The new calc/definition paragraph spacing was tested against the actual cascade: it **adds**, not compresses, spacing relative to the reset. No prose-rhythm finding is issued merely from its source values. Ordinary inline math on S101/S102 is not affected by F12.

## Parent-only handoff retained

Work-r2:109–120 explicitly incorporates **all** frozen review-r1 Appendix A, full work-r1 leaf proposal and final48-row main/EN/KO plus11-row tech arrays. Apply final11-tech counts throughout the composed leaf, including old opening count literals. Leaf:33/module description, :53, :57–61, :88, :181, complete:700–765, historical discovery:103/:769–774 and L13:641 reconciliation remain parent-owned. No metadata-only child round.

Keep seven historical talk pairs unchanged at fixed provenance `467cf0630d25ec9929c9e1e87cea901224637487`; preserve historical KO/backup clauses and23 retired main originals in the additive archive. Active L05 target remains approved S14c/p7:206 at`079fee75b57c3e41a2a4fed5d9918caa19cf2e90`; L02 target remains S61b/p55:1835 at baseline. Parent must explicitly choose the already-authorized bounded EN counterpart versus intentional KO-only privacy link. L13 remains escalated/deferred, not approved. Any R3 split/line change supplies deterministic substitutions; do not edit frozen reports.

## Next gate

Plan-v3 authorizes only F12–F14 and optional F15 with necessary paired maps. Return exact pushed work-r3 for **FINAL review3of3**. Parent remains`f781750` until a separate owner integration order after eligible approvals. No child PR, shared integration or merge authorization; unresolved final blockers are escalated to Albert, never an automatic fourth round.
