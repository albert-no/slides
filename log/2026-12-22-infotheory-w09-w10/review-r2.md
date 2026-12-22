# W9–W10 — review round 2

- Reviewed commit: **339d04ac9c6654c525e95776b145b2e43390dc91**, pushed; child local/origin refs match.
- Content revision: **fdb61a2cef9319904ce8c1da5f470f9b56c33449**. Comparison: round-1 **921aaec11cb9cadacb8bb1cd52fb79ba7cd7e65a** → reviewed commit.
- Verdict: **approved**. Round **2 of 3**. **F01–F10 closed; no new findings.** Approval is pinned to this exact commit, not subsequent working-tree edits.
- Work order remains **plan-v2.md**; no new plan or scope/depth/time change.

## Result

The corrected qualifications now agree across main slides and notes. The full candidate law is on the theorem, MAP sufficiency is distinguished from necessity/calibration, and representation training is stated in population terms. The proof/application sequence and historical solutions remain intact. Body-size CLIP keys/status text fits, numeric headers align, and both narrow-note equations are readable without horizontal scrolling.

## Finding dispositions

| ID | Location / page | Result |
|---|---|---|
| F01 | L10 S38 p41, paired note | Closed: uniform priors are sufficient for MAP decision agreement; note separates decision agreement from posterior equality and states the positivity condition for the latter necessity claim |
| F02 | L10 S12 p12, paired note | Closed: K≥2, J independent of X and conditional candidate independence are explicit; population scope retained |
| F03 | L09 S19 p19, paired note | Closed: decreasing population loss raises the bound; empirical loss reduction is not claimed sufficient |
| F04 | L09 S06 p6 / S32 p32, paired notes | Closed: iid pairs, data-independent permutation/index choice, generally-not-product qualification, P=Q exception and non-guaranteed pair independence are consistent |
| F05 | L10 note S14 article14 | Closed: P is joint on (J,Z), Q0 is reference on Z, M remains the marginal |
| F06 | L10 S31 p33, paired note | Closed: free-score descent distinguishes positive and j≠i entries; shared-parameter caveat and partial-derivative interpretation retained |
| F07 | L10 S24a/b p24–25, S34 p36, S36a/b p38–39, S39 p42 | Closed: all affected keys/tags inherit canonical body size; no overflow after restoration |
| F08 | L09 note S08 article8; P10 note S02 article2 | Closed: algebra preserved in shorter displays; actual 430-wide viewport with 415-wide body has no display scrollers |
| F09 | Topic/series/root outlines | Closed: all 19 section ranges begin/end on the correct slide elements; proof pointers refreshed; W5–W8 series status is approved at closeout 6e8a9ee |
| F10 | L10 S08 p8, S11 p11, S32 p34 | Closed: corresponding numeric headers and values both right-align |

## Request coverage

Earlier-child and future-folder items keep their prior disposition; this is folder-4 content approval, not a declaration that all 14 weeks are built.

| Request | Status |
|---|---|
| C01 | Done for this topic |
| C02 | Done: two weekly lecture/problem pairs |
| C03 | Done: concepts, examples and main proofs; qualification blockers closed |
| C04 | Done: sourced historical exam problems and solutions |
| C05 | Done: selected core only |
| C06 | Done: existing depth retained; no broader theory unit |
| C07 | Done: prediction, critics, CLIP and zero-shot applications |
| C08 | Previously done; archive unchanged |
| C09 | Approved parent plan retained |
| C10 | Done: no generative-heavy application block |
| C11 | Done: repeated theory/application pairs |
| C12 | Previously done in W1–W3; protected |
| C13 | Previously done in W5–W8; cumulative RD practice retained |
| C14 | Retained for W13–W14; later folder not yet built |
| C15 | Done: earlier-week cumulative sessions |
| C16 | Done: eight active HTML files |
| C17 | Done: exact fourth topic folder |
| C18 | Done: lecture/problem pair plus notes for both weeks |
| C19 | Done: 90/90/40/40, student pauses included |
| C20 | Content gate passed; pushed child-log-only closeout and verified parent integration still required |
| C21 | Done: two review rounds, content and rendered-usability passes |
| C22 | No actual limit; no recovery timer |
| C23 | Updates current through pushed 339d04a; continue commit/actual-limit reporting |

## Independent verification

- Read the exact content/outline diff and every changed note passage. Main content changes are L09 S06/S19/S32 and L10 S08/S11/S12/S31/S32/S38, plus the six slides affected by the key/tag styles. Note changes are L09 S06/S08/S19/S32, L10 S12/S14/S31/S38 and P10 S02. Other slide/article content is byte-identical to round 1; IDs and order are unchanged.
- Live visual inspection at 1280×720: **39 changed/adjacent pages** — L09 p5–9, p18–20, p31–33; L10 p7–15, p23–26, p32–43; P10 p1–3. Settled renders and full-size checks show no clipping, overlap or math error. Restored keys/tags compute to the canonical body size; numeric header/value alignment verified.
- Generated current lecture/P10 PDFs. Print pages inspected: L09 p32–33; L10 p12, p25, p41–42. No print-specific defect. P09 teaching files are unchanged from round 1’s full inspection.
- All four notes probed at an actual **430-pixel viewport / 415-pixel body**; zero horizontally scrolling display equations and zero KaTeX errors. Changed note messages/equations visually inspected, including both repaired F08 displays. The executor's corrected scrollbar-aware test matches this independent result.
- All four numerical scripts and all eight HTML lints pass. P09 regenerated SVGs remain byte-identical. Independently recomputed cumulative timings: **36/43/24/20 matched pairs; 90/90/40/40 minutes**. No split, ID, page-map or timing change.
- All **19 outline section ranges** independently parsed against actual slide opening/closing elements. Root/leaf theorem pointers and series status checked. The unrelated baseline full-repo outline-lint environment issue recorded in review-r1 is not new work and is not a blocker.
- Tracked plan-v2, review-r1, evidence and requests are exact copies of the reviewer files. Changes after the prior target stay within authorized topic/outline/record scope. No earlier teaching/source/shared-script changes.

## Accepted decisions and closeout gate

The finite-positive CLIP corollary, six original semantic splits, historical-question scope/endpoint repairs, precise source locators and E17 attribution resolution remain accepted. Leaving the cautious archive-attribution wording unchanged is acceptable; no original-paper inspection is claimed. No new plan issue remains.

**Next action:** copy this frozen review and refresh this child's living records, then push a **log-only closeout touching only `log/2026-12-22-infotheory-w09-w10/`**. Do not change approved teaching files, outlines, parent records or earlier-topic records in that closeout. Defer the updated parent living header to the next authorized topic record. Send the exact closeout SHA for verification; parent integration remains held until that verification, and W11–W12 building remains held until exact parent integration is verified. No child PR and no merge authorization; Albert remains final check.
