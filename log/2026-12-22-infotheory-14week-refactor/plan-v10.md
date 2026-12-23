# Plan v10 — Final audit enumeration correction (record only)

## What changed since v9

work-r2 correctly identifies two additional Python programs under folder01 `figures/`, outside the `checks/` directory enumerated for v9. The complete active-folder inventory is **26 Python programs: 23 numerical/structural suites and three figure/SVG helpers**, not24. All26 have now been independently executed successfully at exact reviewed commit `d90eb75bf5bd9689f6460ca617eaa37e37391f3d`; no generated file differs from the committed version. This corrects v9 item8 and the partial enumeration in parentE77/E79. EvidenceE81 and review-r2 record the full check.

The additions are:
- `courses/infotheory/lectures/01-entropy-lossless/figures/l1-check-numbers.py`
- `courses/infotheory/lectures/01-entropy-lossless/figures/l1-curves.py`

All other v9 requirements stand and are satisfied. No teaching, source, timing, page, ID, outline or branch change is requested by v10. The existing root lookup convention is accepted: five singles point into the intended heading/divider, and three ranges end at the opening of their last named slide. These are lookup locations, not the leaf section-table coverage ranges. All131leaf section entries retain the verified exact boundary convention. No normalization work is needed.

## Record and closeout

This is a record-only correction, not another implementation/review round. The final verdict is in **review-r2.md**, pinned to d90eb75. Copy this frozen plan-v10 alongside that frozen review and current parent job/requests/evidence in the separately authorized **parent-log-only closeout**. The closeout may change only `log/2026-12-22-infotheory-14week-refactor/` after d90eb75; do not refresh child records or touch teaching/outlines.

Send the exact pushed closeout SHA for verification. Keep PR86 open and unmerged; Albert's direct merge order is still required. Prior plans/reviews/reports stay frozen.
