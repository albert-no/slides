# Plan v3 — W5–W8 documentation-only locator correction

## Changes since v2
Exact307171fe8f8d89228698ef8a5b0bd4a342272f30 closes every F01–F17 teaching/companion finding. Review-r2 identifies one new consistency issue, **F18**: six P06 proof-list references were not shifted after a body line was removed. This amendment authorizes only that documentation correction and the required record copies. Plan-v1/v2 teaching, scope, sources and timings remain unchanged.

- Job/branch: `2026-12-23-infotheory-w05-w08-clarity`; baseline494dec7; continue after reviewed307171f.
- State: **in-work**, round3 under Albert C27's as-needed review authorization.
- No teaching changes:413paired pages, same IDs/order and pace lines, all248 baseline groups, lectures90/problem40, all student-work pauses. Current accepted main/note bytes are fixed at307171f for this round.

## Sole work item — F18, must
**File:** `courses/infotheory/lectures/03-lossy-quantization/OUTLINE.md`, line118, P06 subsection of the sessions proof list.

| Target concept / slide IDs | Reviewed pages | Old → new locator |
|---|---|---|
| Exponential entropy answer, S06a–S06c | 8–10 | `:147-182` → `:147-181` |
| Scaling-rule calculation, S09 | 13 | `:215` → `:214` |
| Arbitrary competitor/KL expansion, S14a–S14b | 19–20 | `:279-299` → `:278-298` |
| Linear log-reference / matched mean, S15a–S15b | 21–22 | `:302-317` → `:301-316` |
| Maximum-entropy upper bound, S16 | 23 | `:320` → `:319` |
| Equality and comparison illustration, S17a–S17b | 24–25 | `:330-353` → `:329-352` |

All targets are in `courses/infotheory/lectures/03-lossy-quantization/problems06-continuous-maxent.html`. Evidence: existing E14/E21 and current E24; no new source. Acceptance: each start is the named slide div, each range end the last named slide's closing div. The corrected section ranges already present in the same leaf remain unchanged. Other problem/lecture references remain unchanged. No on-slide/note/tech content, layout or time amendment.

## Ownership, checks and handoff
- Integrator owns this one leaf-doc edit; no slide packages or further worker drafting needed.
- Copy frozen review-r2/plan-v3 plus current child job/requests/evidence and current parent job/evidence unchanged into the next normal child record. Parent requests is unchanged. Do not copy scratch.
- Verify all139 leaf proof/section boundary entries, scoped outline-lint and byte identity of every teaching/check/figure file to307171f. No new render or numerical rerun is necessary if teaching/check/asset bytes stay identical. Report unchanged413page/90–40 map and F18 closure in exact pushed **work-r3.md**.
- Report each commit with local/pushed status. Parent/PR86 stays494dec7; later folders held. Do not add approval labels yet. No parent fast-forward, main push, new PR, force push, branch deletion or merge authorized. After review approval, the usual child-log-only closeout and separately authorized integration gate apply.
- No actual usage-limit event; no five-hour timer. C27 authorizes this bounded third round without another routine Albert approval.
