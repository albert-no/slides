# L08 — review-r3

- **Reviewed commit:** `f48a7d45fcb96a35968d7bbebcc6673d55d80f6b`; teaching content `2909f8ad21d6d780ee8a3711cf3015fe74db7812`.
- **Comparison:** reviewed R2 `136cef7283955ba6bcd040993edf9103a76d8262`; original baseline `f781750171f2b76f57b30e35db03f61e558236ec` and tech ID-only commit `5ea0bcc7463e02c88e1e4f3e4199aedddbd4dc3e` unchanged.
- **Verdict: approved. Final round 3 of 3.** F18 and F19 close. No blocking finding remains. F16 and F20 remain expressly nonblocking/deferred; no further teaching edit requested.

## Result

The final pass adds the missing same-article source link and corrects the report's reversed inequality. The substantive teaching, 50-frame argument, 80-minute clock and all approved source qualifications are unchanged. Keep the complete notes and bounded empirical claims; no extra closing recap or technical expansion is needed.

## Findings disposition

| Finding | Exact verified result |
|---|---|
| **F18 — linked source** | `courses/trustworthy-ai/lec08-adversarial-note.html`, S90 / main p44, line482 now includes the primary [Cohen, Rosenfeld and Kolter PDF](https://proceedings.mlr.press/v97/cohen19c/cohen19c.pdf), retaining §3.1 Theorem1 and the correct region-membership interpretation. The exact URL returns HTTP200 `application/pdf`; it is an actual same-article hyperlink. Closed. |
| **F19 — report erratum** | `log/2026-12-27-trustworthy-ai-lec08-adversarial/work-r3.md`, finding row at line21, explicitly corrects frozen work-r2:24: for one fixed input, probability over certification sampling of an invalid certificate is at most alpha. Existing correct note S83:459/461 and tech S21:327 remain unchanged. Frozen work-r2 is not rewritten. Closed. |
| F01–F15, F17 | Closed in R2; their teaching/asset bytes are unchanged by this final pass. |
| F16 | Optional workflow-wording preference remains nonblocking, as decided in R2/plan-v3. Not reopened. |
| F20 | Old incidental tech S03:98 symbolic label remains deferred/nonblocking, exactly as plan-v3 required. Not a condition of approval. |

## Request coverage

The complete original-request coverage in review-r1/r2 remains in force, with no newly unmet request:

- **C01–C03, C06:** accessible concept-first graduate engineering and completed review; the changed article retains its clear immediate message and explanatory layers.
- **C04:** 50 main / 50 notes / 13 optional tech; exactly80.0 core minutes, blocks20/16/24/11/9. No new IDs, splits, page or line changes.
- **C05, C08:** approved current/dated source selection and limitations retained; no new factual claim or source expansion.
- **C07:** the missing primary link is now usable within the relevant Details; full notes remain intact.
- **C09:** separate child history verified; final course PR is still pending parent integration. This approval is not a PR or merge.
- **C11, C17:** sparse incremental frame structure unchanged; no new compaction.
- **C12–C14:** motivation-first opening and one short ending unchanged.
- **C16:** backup/archive and historical references preserved.
- **C15, C20–C25:** existing continuation authorization applies; owner review and parent integration gates remain. L01/L02-specific C10/C18–C20 demo requests were not transplanted into L08.

## Exact checks

1. Remote branch HTTP200 equals the named reviewed head. R2 ancestry passes. R2→R3 has **one teaching change**, the hyperlink insertion in note line482; both versions have540 lines. Main, tech, all assets/data/generator/checker and every sibling/shared/reference/archive path are byte-identical. Post-content commits touch only `log/2026-12-27-trustworthy-ai-lec08-adversarial/`.
2. Frozen owner plans1–3, reviews1–2, requests and evidence match the pushed record. Work-r3 explicitly preserves frozen earlier reports and the existing final map/handoff. No checker invariant was changed.
3. All three lints pass. Independent lecture checker passes50/50 pairing, exact80 minutes, published/fictional cells, sources and local paths. The unchanged full-deck validation/source/crop/render evidence from R2 carries forward; no redundant full-deck render is claimed.
4. Read the changed S90 article and its immediate neighbours S84/S97 in full. Independently checked430px browser viewports for those articles and S90 Details: linked citation readable, no text overflow, document width415px, fonts loaded, zero KaTeX errors. The geometry probe's sole offscreen SVG path is decorative, not text/document overflow. Only the added source-link text changes wrapping; the note remains readable. Own scratch services stopped.

## Parent handoff and closeout

Work-r2's complete Appendix A and final50-row/13-tech map are retained, as expressly incorporated by work-r3. No anchors moved. The final accepted **L09 whole-leaf replacement controls L09**, including its retired rebuild-history paragraphs; L08's baseline “stay” notes mean only that L08 performs no sibling edit. Pending sibling scans are not approvals. Parent rechecks the final accepted siblings once, preserving historical Yonsei snapshot `467cf0630d25ec9929c9e1e87cea901224637487`, archival governance and the original course backup.

**Authorized closeout only:** copy this review unchanged and refresh this child's living records, then push and send the exact closeout head. No teaching, script, asset, sibling or shared-file change. Owner will verify that every commit after the reviewed head changes only this child's tracked log. Hold L08 for the separately authorized parent integration and final course PR. No child PR, merge, branch deletion or additional correction pass is authorized.
