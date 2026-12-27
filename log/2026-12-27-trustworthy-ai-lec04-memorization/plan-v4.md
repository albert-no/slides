# Lecture04 — bounded round3 work order

## Changes from plan-v3

Only round2 finding **F08** remains: simplify the body framing of optional-tech S12b/S12c to comply with the explicit table-row element budget. All F01–F07 corrections pass; no main content, note explanation, empirical source, numerical fixture or80-minute timing change is requested. E23 resolves the work-r2 book-title query; retain the correct note title without another edit.

- Exact correction baseline: `174334b13a13c3fb927ece477c14c7c132bb93ad` on existing branch `2026-12-27-trustworthy-ai-lec04-memorization`.
- Review: complete `review-r2.md`, round2of3; next report is `work-r3.md` for final round3.
- Inherits all unaffected audience, evidence, IDs, migration,56main/80minute teaching argument, optional technical scope and parent-only shared integration from frozen plansv2/v3. Count is a target, never a reason to shrink.

## Complete limited specifications

### P7 — optional technical explanation

1. **S12b, current techp11:** point: a search may find only some valid outputs. Keep one exact four-outcome table with target `A B C D`, probabilities .40/.30/.20/.10, distances0/1/2/4 and foundyes/no/yes/no. Preserve illustrative status. **Must:** remove/reorganize redundant outside framing so table rows plus remaining body elements total at mostfive; no smaller type/tighter rhythm. **Prefer [judgment]:** mark the target in the table, remove the two framing paragraphs, keep toy/source attribution. **Slides decides:** the clear presentation within those constraints. No new fact, mathematical claim or operational search algorithm. Evidence E20.
2. **S12c, current techp12:** point: found probability is a lower bound. Preserve the table with b0/1/2, true.40/.70/.90, found.40/.40/.60 and the important zero-found-mass-not-an-upper-bound qualifier. **Must:** table rows plus body elements at mostfive. **Prefer [judgment]:** remove only the redundant introductory instruction; the existing title/table/qualifier explain the step. Evidence E18/E20. No new formula or changed example.
3. Preserve neighbour S12's formal distinct-output/subset/normalized-law conditions and S13a's distinction between descriptive rates and guarantees. No unrelated cosmetic pass, empirical recropping or typography changes.

### P8 — local validation and records

Allowed teaching change: `courses/trustworthy-ai/lec04tech.html` only. The existing scoped `courses/trustworthy-ai/checks/check-lec04-memorization.py` may change only if a genuine wording/ID/count assertion must follow the two-frame correction; do not weaken numeric or parity tests. Other teaching/assets/generator/data unchanged.

- Render changed tech pages and their immediate neighbours at final size; check table-row body-element counts, target identity, unchanged arithmetic, ordinary reading scale and full qualifier visibility. Run existing lecture checker and relevant lint; preserve main56/note56/80.0min and tech16 unless an explicitly reported readability split is truly needed.
- Report F08 with exact changed lines and current ID/page map. Keep the corrected main and note untouched. Update complete proposed OUTLINE/cross-reference handoff for any shifted tech line anchors; do not edit shared OUTLINEs.
- Copy review-r2 and this plan unchanged, refresh this child's living job/requests/evidence only, then commit/report work-r3. E23 is the source answer; it does not request a book-related teaching change.
- No parent/sibling log refresh, shared path, original backup, reference/script edit, integration, PR or merge. Parent remains `f781750171f2b76f57b30e35db03f61e558236ec`.
- Any blocker remaining at round3 is escalated. C24 waives an additional outline approval question, not the review ceiling.
