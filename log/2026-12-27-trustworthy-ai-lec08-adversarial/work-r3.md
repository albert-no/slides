# work-r3 — 2026-12-27-trustworthy-ai-lec08-adversarial

Final correction pass against `review-r2.md` and `plan-v3.md`. Frozen plan-v1/v2, work-r1 and work-r2 are unchanged.

## Branch and commits

Branch `2026-12-27-trustworthy-ai-lec08-adversarial`, continuing from reviewed head `136cef7` (no reset). Baseline `f781750` unchanged; no new IDs.

| Commit | Content |
|---|---|
| `2909f8a` | F18: Cohen primary link in note S90 Details (one line) |
| work-r3 commit | This report; `review-r2.md` and `plan-v3.md` copied unchanged; `job.md` and `evidence.md` refreshed from the owner copies (`requests.md`, plan-v1/v2 and review-r1 already identical) |

The exact pushed head is the SHA in the pointer. Content head for every check below: `2909f8a`.

## Finding dispositions

| ID | Disposition |
|---|---|
| F18 | **Fixed.** `lec08-adversarial-note.html:482` (S90 "Ordinary Shifts Need Their Own Tests", Details): "Cohen, Rosenfeld and Kolter, ICML 2019, <a href="https://proceedings.mlr.press/v97/cohen19c/cohen19c.pdf">PMLR v97</a>, §3.1 Theorem 1 (E06, E13)". Same URL and link text as the note's six existing Cohen links; locator and region-membership wording unchanged. URL returns HTTP 200 `application/pdf`. |
| F19 | **Erratum to frozen work-r2.md:24 (F02 disposition).** Replace "α is at most the probability of an invalid certificate for one fixed input" with: **"For one fixed input, the probability over certification sampling of returning an invalid certificate is at most α."** (Cohen, Rosenfeld and Kolter, §3.2.2 Proposition 2, PDF p.6.) The teaching bound in note S83:459/461 and tech S21:327 was already correct and is not changed. |
| F16 | Optional; unchanged from work-r2 (not upgraded, per plan-v3). |
| F17 | Closed by review-r2; no change. |
| F20 | Deferred (nonblocking, per plan-v3). Tech S03:98 "one chosen label t" left as is. |

No other teaching, asset, checker or source-ledger change.

## Map and handoff

The F18 edit replaces text inside one note line, so no main, note or tech line anchor moves. work-r2's 50-row map, 13 tech anchors and Appendix A stand unchanged and are incorporated here. Per review-r2's parent clarification, the final accepted L09 whole-leaf replacement controls L09's own section (including retirement of old rebuild-history paragraphs) over work-r2 Appendix A's baseline L09 leaf 318/352 "stay" notes, which mean only that L08 makes no sibling-leaf edit. Historical Yonsei snapshot `467cf0630d25ec9929c9e1e87cea901224637487` and archival governance references remain unchanged. Pending L09/L14 scans are not sibling approvals; the parent rechecks accepted heads at integration.

**Counts:** 50 main / 50 note / 13 tech; 80.0 minutes (20/16/24/11/9).

## Preference findings

F16 and F20 not taken (plan-v3 keeps both nonblocking/deferred).

## Plan issues

None.

## Unsourced items

None.

## Checks (on `2909f8a`)

- `lint-deck.py` note: ok.
- `check-lec08-adversarial.py`: "main frames 50 / target 50; note articles 50 / target 50; note minutes 80 / 80" / "OK: lec08 structure, fixtures, published cells, sources and paths".
- `check.py`: `main==note True … 50 50` / `minutes 80.0` / `dup ids []`.
- `note-narrow.sh … 430`: `n=0 unclipped overflows`.
- `git diff 136cef7 2909f8a --stat`: one note file, 1 line.
- No renders: hyperlink-only teaching change, per plan-v3.

## Blockers

None. Ready for final review round 3 of 3.
