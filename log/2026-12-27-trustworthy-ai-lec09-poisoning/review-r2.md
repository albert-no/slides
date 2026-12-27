# L09 — review-r2

- **Reviewed commit:** `de315d614c42918b9dc38f9aa78730d4e14abd7f`; content `fae65153183de6ada8b668da017ddc5303231e69`. Compared with exact R1 `821f924c4a4f17b96a93beaa3ef4d25e932a1dfb`; baseline remains `f781750171f2b76f57b30e35db03f61e558236ec`.
- **Verdict: revise. Round 2 of 3.** F01–F16 are closed. One newly introduced primary-label weight defect, **F20**, requires a tiny final correction. No scientific, narrative, note-routing, mapping or handoff blocker remains. `plan-v3.md` authorizes only that completion; next exact review is **final round 3 of 3**.
- Review order: Albert's requests, primary evidence, design rules, then owner plan. Only changed material and its neighbours were rechecked; untouched teaching inherits the full R1 review.

## What matters

The cohort, control, metric and source-scope repairs are sound. Keep the explicit unknown supplier measurements, the main-level feature explanation, the readable technical splits and the complete historical/live handoff. Only the newly added primary box-label prose needs its required bold weight; do not reopen the lecture or redesign its figures.

## Request coverage

| Request | Result |
|---|---|
| C01–C03, C06: review and accessible graduate engineering | Pass in the focused scope: source-role eligibility, same-marker control, selected-result interpretation and plain-language bridge now agree across teaching layers. |
| C04: duration | Pass: 52 main / 52 notes, exactly 80.0 minutes; blocks 14 / 13.5 / 18.5 / 14 / 9.5 / 10.5. 14 optional tech frames carry no core minutes. |
| C05, C08: interesting current evidence and outdated information | Pass: dated selected 2025 experiment and 2026 defense retain source limitations; no whole-paper or full-output-probability overclaim. |
| C07: fast message plus detailed sourced lecturer notes | Pass: layered notes retained; 17 routing groups with 24 correct optional destinations and clickable primary technical citations. See explicit navigation adjudication below. |
| C09: separate commits / final PR / updates | Child history and pushed head verified. Final parent PR remains pending, not opened or merged by this review. |
| C11, C17: more incremental slides | Pass: two local technical splits give 14 frames without extra main time or smaller type. |
| C12–C14: brief ending and motivation-first opening | Retained unchanged; no new contents wall or duplicate closing sequence. |
| C16: preserve old slides | Pass: original archive, historical companions and shared assets unchanged. |
| C15, C20–C25: authorization and parallel continuation | Existing C24/C25 authorization continues; owner review gates and round ceiling remain. |
| C10, C18–C19 and L02-specific aspects of C20 | Not applicable to L09; no new interactive application inferred. |
| Clean native-type design | Substantive repairs pass; **F20** is the only remaining blocker. |

## Findings closed

Paths below are under `courses/trustworthy-ai/`. Locations refer to this reviewed commit.

| ID | Verified completion |
|---|---|
| F01 | Main S39 p15, note S39 and tech S100/S127a/b consistently define all 20 source-A/correct-A records before predictions. All target-B events are errors; rebuilt correct routes only bound the unmeasured target rate. |
| F02 | Main/note S110 and all repeated fixture descriptions use unrelated correct-C records with the same marker. Counts stay 1/20 versus 3/20. Largest contrast, not only contrast; no universal causal claim. |
| F03 | S62/S64/S65 and full notes scope the selected from-scratch result and explain perplexity as surprise/degradation here. Reference data budget, half/double variants and all original series remain. |
| F04 | S117 and its note distinguish median geometric-mean token scores from full-output probability, correctness and certainty for every sample. IQR is not CI. |
| F05 | General poisoning no longer requires a marker; the backdoor definition specifies unwanted conditional behaviour. BadNets supports the definition, NIST abstract the taxonomy only. |
| F06 | Note S04 allows generalization and memorization; S05/S111 ask ownership/snapshot questions rather than asserting unsupported prevalence. |
| F07 | Note S77/S113 and tech S93/S125 condition precision on prevalence, recall and FPR. Stipulated truth labels are not called impossible in real settings; forward locator correctly names S113 p38. |
| F08 | Main S80 explains internal numerical features and a leading direction before the histograms; adjacent notes retain the limitations. |
| F09 | All 17 note groups name the actual final file, ID, page, title and useful topic; all 24 destinations verified. Relevant BadNets/Tran/LockStep citations are clickable. Manual page navigation is explicitly accepted below. |
| F10 | Tech S103a p6 defines all displayed symbols; S103b p7 separates the ranking explanation. Epsilon correctly bounds poisoned-record count in the whole dataset, with the removal budget applied within each class. |
| F11 | Complete frozen review-r1 Appendix A plus work-r2 final substitutions supplies the whole leaf, indexes, figures, final maps and live/historical/retired ledger. No shared files edited. |
| F12 | Main S40 p16 and S64 p28 keys each occupy seven rendered prose lines without losing decisive conditions or shrinking type. |
| F13 | Main S80/S82a/b and tech S102 include self-contained clean/poison keys, sample counts and histogram scale/cap qualifications. |
| F14 | Main S87 is five record rows only. Tech S127a p12 carries the comparison; S127b p13 separately explains the correct-route upper bound. |
| F15 | Requested symbolic labels render in anchored HTML/KaTeX. The new primary label's prose weight is the separate F20 below, not a failed math migration. |
| F16 | Scoped 1.12em math reduction is removed; actual native KaTeX is 32.912px in the affected formula blocks. Splits fit without another reduction. |
| F17–F18 | Optional choices taken: delivered-model access is not equated to black-box-only, and the BadNets 0.5% value is correctly the lowest labelled tick. |
| F19 | Partly taken, still nonblocking: epsilon gloss moved out of the citation; elapsed clocks not added or falsely claimed. Tech-title motif remains waived. |

## One numbered blocking change

### F20 — Make the new primary box-label prose bold

- **Where:** `courses/trustworthy-ai/lec09tech.html`, **S102, tech p5, line 326**, the newly added `features R(x)` HTML overlay.
- **Type:** design rule; **blocking**. This is not a subjective preference or a request to bold ordinary mathematical glyphs.
- **Current:** the prose label inside the third process box computes to body-size 24.8px but weight 300. `DESIGN_SYSTEM.md` §8, line 359, explicitly requires primary HTML-overlay labels at body size **and bold**; a box label is primary.
- **Precise fix [judgment]:** give the prose of **“features R(x)”** the required bold primary-label treatment, preserving the current body size, position, diagram geometry and native KaTeX `R(x)`. Do not impose bold on the ordinary KaTeX mathematical glyphs merely to match prose. No content rewrite or new split.
- **Why:** this newly migrated label is a step the audience must read to follow the representation pipeline, not a secondary tick or source annotation. It should retain the prescribed primary-label emphasis.
- **Acceptance:** inspect tech p5 and neighbours p4/p6 after the change; confirm the prose weight is bold, native mathematical rendering intact, and no overlap/clipping. All other teaching content, data and assets should remain byte-identical to this reviewed head. If the local correction unexpectedly moves line anchors, report only the resulting final substitutions.
- **Evidence:** actual browser `audit-r2/c-visual/weight-check.json` and `render/tech-05.png`; normal KaTeX R/x glyphs are 30.008px / weight 400 and are accepted. No broader re-audit of pre-existing SVG prose is requested.

## Explicit plan/report adjudications

1. **F09 manual navigation accepted.** The filename links open `lec09tech.html` at its initial frame. Accurate visible ID/page/title/topic locators then support manual page navigation; they are **not** automatic frame-jump links. This meets the lecturer-discovery intent without adding a shared-engine feature. Parent wording must say filename links plus locators, not direct frame jumps. No new engine/fragment work is authorized.
2. **Technical splits accepted.** S103 → S103a/S103b and S127 → S127a/S127b fit their concepts and preserve the alias trail. Final count is 14, not the R1 target of 12. Main order, IDs and clock remain unchanged; S62's corrected title is the only main/paired heading change.
3. **Complete handoff accepted.** Use frozen review-r1 Appendix A with work-r2 final substitutions: 52/52/14, final ID/page/line tables, section starts, seven asset anchors and source-metric qualifiers. Preserve the Yonsei fixed snapshot `467cf0630d25ec9929c9e1e87cea901224637487`, historical governance and original archive. Removed baseline sibling pointers are not reinserted. Recheck final accepted siblings once at parent integration. L09's complete leaf supersedes sibling handoff notes that merely say L08 does not edit L09.
4. **No further scientific expansion.** The dataset-wide epsilon convention is source-correct. No different-marker control, inferred rebuild target count, new attack procedure or literature extension is needed.

## Evidence and independent checks

- Exact remote branch response HTTP200 matched the named head. Baseline and R1 ancestry pass. R1→R2 changes only the three L09 teaching files, fixture descriptions, fixture manifest hash, expected S62 heading/two tech splits in the checker, and this child's own log. Content-to-report changes only this child log. Frozen owner plans/review/requests/evidence match.
- Three lints pass. Lecture checker groups fixtures/lockstep/svg/assets/deck pass. The archive has no `.git`, so its worktree-only allowlist check cannot run there; independent exact git diff verifies the authorized boundary. No valid checker invariant was weakened.
- Numeric/event/null fixture values are unchanged; only five descriptions change. All five PNGs, both generated SVGs, generator and LockStep JSON are byte-identical to R1. Prior exact source-PDF/crop/generator reproductions therefore carry forward. Updated fixture hash matches the manifest.
- Full changed-layer reads and neighbours: 33 changed notes plus neighbours, all relevant main text/alt/keys, and 14 tech frames after split/font ripple. All 52 main/note IDs/headings/anchors and 80.0-minute total independently checked.
- Actual visual inspection: 33 main and 14 tech screenshots individually inspected; 33 changed-note opening viewports at 430px, with complete-width geometry for all 52 articles. Document width 415px, no horizontal offenders, missing images, KaTeX errors, clipping or footer collisions in covered material. Root also inspected the key/feature/split/bound frames directly. Complete long-note content reading is separate from the first-viewport screenshot check.

## Next gate

Apply only F20 under plan-v3, record its disposition and bounded checks in work-r3, push and send the exact head. **Final round 3 of 3**; no review-count reset. No child PR, parent integration, merge or shared-surface edit authorized. Approval of L09 remains pending this tiny design completion.
