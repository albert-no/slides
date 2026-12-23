# Review r2 — W11–W12 clarity approved

- **Reviewed commit:** `c6cf3854015cc2775f5901d6d759d59ac4cdedfc` (pushed work-r2); content `4474a7720349adaca8ae03386d24875d3b696b3a`.
- **Previous reviewed commit:** `aa43e23e999631297b1f0c71b0ffb88432f8aae7`.
- **Frozen baseline:** `6a7fd4404d05c74f5cb66094ce7851b63e198395`.
- **Verdict: approved. All F01–F07 closed.** No new finding or plan version.

## Outcome

The five required explanation corrections are accurate and readable; both optional scope preferences were taken. The expanded structure and background remain intact. All 16 changed/main-neighbour pages were visually rechecked, with no new layout defect. The first review's full 199-page/content audit remains applicable to unchanged material; this is not a second full-deck visual claim.

## Finding dispositions

All files below are in `courses/infotheory/lectures/05-information-bottleneck/`; line positions are unchanged from review-r1.

| ID | Slide / page | Result |
|---|---|---|
| F01 | L11 S19b p31, main L542; note L287–288 | **Closed.** No-guarantee wording replaces the exclusion. The support-qualified sufficiency chain remains; the note's T=X counterexample is valid and was already the review's stated reason. |
| F02 | L11 S32b p57, note L495–496 | **Closed.** The note explicitly identifies the sum Z and the preceding multiplicative factor 1/Z. The stated exponential is the correct reciprocal; the per-x scope and correct main equations remain. |
| F03 | L12 S06a p8, note L113 | **Closed.** “Generally biased; unbiasedness is not automatic” restored, with the existing tractable-case caveat. |
| F04 | P11 S12b p21, main L392; note L356 | **Closed.** Extra mixture entropy is I(X;Z), not residual H(Z|X). Title, identity and endpoint/posterior examples preserved. |
| F05 | P12 S11b p16, main/note L290 | **Closed.** Both explanations identify sums of entropies, and the note explicitly distinguishes marginal sum from joint input entropy. Historical quotation unchanged. |
| F06 | L11 S39 p68, main L1042; note L584 | **Closed; preference taken.** Bridge is specific to the next variational method; three recap facts remain. |
| F07 | L12 S33b–S33c pp56–57, main L1132/L1151; note L567/L576 | **Closed; preference taken.** Exact MI/m/b are not required by this recipe; five steps, both parameter paths and the no-population-guarantee caveat remain. |

## Request coverage

The comment-by-comment C01–C27 coverage in review-r1 remains valid. Its open qualification on C03 is now resolved by F01–F05. In particular:
- C03/C05/C06: selected proof depth and historical solutions preserved, explanatory errors corrected; no added theorem or research scope.
- C07/C10/C11/C24/C25/C26: fuller supervised-learning background, stepwise proofs and readable main pages retained.
- C04/C15: authentic earlier-week exam questions remain; their quoted wording, dates/points and labelled instructor assumptions are untouched in this revision.
- C02/C18/C19: 69/65/33/32 pages, 90/90/40/40 minutes, all123 baseline group budgets and all five work pauses unchanged.
- C08/C12/C13/C14/C17/C20: other folders and backup protected; sequential integration/next-folder gate remains.
- C21/C27: two clarity rounds complete. C23 commit reporting fulfilled. C22 has not been triggered by an actual limit.

## Independent checks

1. Local/origin/GitHub REST child refs match the exact reviewed SHA. Nine reviewer record copies, including frozen review-r1 and plan-v2, matched byte-for-byte before living updates. Parent/PR86 remains `6a7fd4404d05c74f5cb66094ce7851b63e198395`, open/unmerged; remote main/base `0f511326363c1080354ebb4b16b13ce89b329de5` unchanged.
2. Exact teaching diff is **16 one-for-one line replacements in eight HTML files**, confined to F01–F07. Every file's line count, slide-ID position, ID order, pace line and style block is unchanged. Check scripts, outlines, assets, historical sources, reference and shared scripts are unchanged from r1. Only authorized log records change outside the topic.
3. All **four numerical suites** and **eight HTML lints** pass. The unchanged pace/ID maps preserve all123 group budgets and section totals, including P11 work2/5/4 and P12 work5/5. Candidate inventory remains **28 pairs, 1310 pages = 905 lecture + 405 problem**; parent still has1234 integrated pages.
4. Visually read **16 main pages** from exact-commit Chromium PDFs: L11pp30–32 and67–69; L12pp55–58; P11pp20–22; P12pp15–17. Replacements fit at unchanged type; no clipping, overlap, raw math or footer defect. Live1280×720 probes across all four decks find no visible content outside a slide or cite/counter collision; KaTeX, image and font loads are clean.
5. Read changed note explanations against the main pages and neighbouring derivation. All four notes have actual root/scroll width **415/415** at430viewport, no visible inner scroller and no KaTeX error. Visually checked narrow F02 and F03 note views; reciprocal notation and expanded qualifier remain readable.
6. Regenerated all four candidate PDFs and independently compared title-page text extents to the frozen baseline PDFs. Page size960×540 and text extents match exactly, including yMax439.691583 for lectures and411.077326 for problems. Print-scale fix remains effective.
7. Target leaf, series and root outline lint each clean, **0 stale/missing, 0 warnings**. Outlines and all slide boundary line positions are identical to r1, preserving its verified18 section ranges and42 named proof/example pointers and current prerequisite locators.
8. Work-r2 correctly clarifies P11's **baseline teaching order**, not full exam source order; the cards and frozen report remain untouched. No reviewer audit directory is tracked. No plan issue remains.

## Authorized closeout — child log only

After the reviewed `c6cf3854015cc2775f5901d6d759d59ac4cdedfc`, make one normal pushed closeout commit that copies:
- this frozen `review-r2.md`;
- current child `job.md`, `requests.md`, `evidence.md` unchanged (omit byte-identical files from the actual diff).

**Every changed path must be under `log/2026-12-23-infotheory-w11-w12-clarity/`.** Do not copy the newly refreshed parent files in this closeout; defer them and completion-status labels to the next authorized topic record. Do not edit teaching, checks, outlines, other child records or frozen earlier reports.

Send the exact pushed closeout SHA. Approval here is not a parent fast-forward order: wait for closeout verification and a separate exact integration order. W13–W14 clarity remains held until that integration is independently verified and its complete plan is released. Do not open another PR or merge PR86; Albert remains the final check and has issued no merge order.
