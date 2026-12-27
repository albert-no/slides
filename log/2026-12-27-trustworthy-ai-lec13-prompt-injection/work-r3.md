# work-r3 — 2026-12-27-trustworthy-ai-lec13-prompt-injection

## Branch and commits

Branch `2026-12-27-trustworthy-ai-lec13-prompt-injection`, continuing from work-r2 head `dbc7af7` (no reset). Controlling files: `plan-v3.md` and `review-r2.md`. Baseline `f781750` and the tech ID-only commit `d420787` are unchanged.

- `a8a444d` — content: F13/F14 (tech S13c worked comparison), residual F05 (JSON fingerprint), optional P08 (note S34c).
- The commit that adds this report also records `review-r2.md` and `plan-v3.md` (copied unchanged) and refreshes `job.md` and `evidence.md`. `requests.md`, plan-v1, plan-v2 and review-r1 were already identical.

## Files changed in `a8a444d`

- `courses/trustworthy-ai/lec13tech.html`: S13c body recomposed, plus one scoped `<style data-pkg="m13c">` block in the head (14 lines). Nothing else changed.
- `courses/trustworthy-ai/figs/refresh-lec13/sources.md:36`: JSON fingerprint only.
- `courses/trustworthy-ai/lec13-prompt-injection-note.html:291`: one sentence (P08).

No main, source-crop, fixture, numeric, generator, shared, script, reference, sibling or backup file is touched.

## Per-finding disposition

| ID | Disposition |
|---|---|
| F13 | **Fixed.** The exclusive "only … separates them" claim is gone. S13c now shows B and block-all with the same 0/10 attacker success, user-task completion under attack of 6/10 vs 0/10, and states "Clean completion also differs: 7/10 vs 0/10." |
| F14 | **Fixed.** The four paragraphs are now one two-panel worked comparison, built in HTML with the `m13c-` prefix. The lead reads "Same fictional table, read two ways (10 clean and 10 attacked tasks per configuration)." **Left panel, "A: failure is not attack success":** two bars, "User task failed under attack 4/10" and "Attacker goal met 3/10", with the note "Two distinct counts; which trials overlap is not shown." **Right panel, "B vs block-all: same zero":** attacker goal met 0 · 0; user task done under attack, B 6/10 and block-all 0/10; the clean-completion line. A closing muted line keeps "Zero is not a guarantee." and the AgentDojo published-event qualification. The cite line is unchanged: fictional, not measured; AgentDojo §3.4 (p6). No counts, cohorts or overlap/joint counts were added. Row labels and values are 1.55rem body size; only the two panel notes are 1.25rem secondary. No split was needed: still 11 tech frames. |
| F05 | **Fixed.** `sources.md:36` now records JSON sha256 `0e84fce61a099c854cda7db40eed3a2efdadb90b6b7db8247f71b105e3332603`, matching `sha256sum` of the committed `nasr-table7-selected.json`. JSON, selected cells, SVG and PDF fingerprints are unchanged. |
| F12 | Closed by review-r2 Appendix A. That record is incorporated below. |
| P08 | **Taken.** Note S34c/p25:291: "Only the three numbers together separate the two." → "Read task-completion numbers alongside attacker success to see the difference." |

## Final sequences and mapping (incorporates review-r2 Appendix A)

**Counts:** 49 main / 49 note / 11 tech; 80.0 core minutes. Block sums are 21 / 14.5 / 23 / 13.5 / 7.5 / 0.5.

**Main and note.** These are unchanged since `dbc7af7`, so every main and note line anchor in work-r2 §handoff still holds. P08 replaces text inside one line. Review-r2 Appendix A item 1 is incorporated as written:
- The complete 49-row mapping is frozen `work-r1.md:23–71`, keeping every old-page disposition, final page, stable ID, duration and note-opening line.
- Main-opening lines are the work-r1 main lines minus 2 for pages 2–15, and minus 1 for page 1 and pages 16–49.
- Only three titles change: S27/p17 "The authority question carries across cases"; S51/p48 "An authorized action can still carry bad content"; S52/p49 "Information is not authority."

**Tech (11; optional, 0 core minutes).** These refreshed anchors replace work-r2's handoff item 3 tech list. Pages, IDs and titles are unchanged. The 14-line scoped style block moves every frame start down by 14; S15 moves by 29.
- p1 S01 title `:55`
- p2 S02 zero attacks versus usefulness `:66`
- p3 S04 control roles `:78`
- p4 S06 per-field influence `:90`
- p5 S08 allowed actions and least privilege (Allow(a)) `:102`
- p6 S09 provenance labels `:116`
- p7 S11 conditional guarantee `:131`
- p8 S13a metric denominators (clean user-task completion, user-task completion under attack, attacker success) `:142`
- p9 S13b fictional calculation `:156`
- p10 S13c reading the fictional case (worked comparison: user failure ≠ attacker success; same zero attacker rate, different completion; zero ≠ guarantee; AgentDojo published event also requires no adversarial side effects) `:170`
- p11 S15 scope ending ("A guarantee protects its stated boundary.") `:196`

These are frame-start lines; title lines are +1 (+3 for S01). The closing sentence stays: "S03, S05, S07, S10, S12, S14 are retired; S13 is replaced by S13a/S13b/S13c." The original S13 is a split parent, not a retired topic. The note's tech pointers are plain links to `lec13tech.html` with no line anchors, so none need changing.

**Shared-surface handoff.** Work-r2 §handoff stands unchanged, apart from the tech anchors above and the S13c gloss in the leaf tech list. That covers the leaf section rows, the index row, the ID paragraph, the tech row, the root entry, the semantic ledger and the parent-only proposal. Review-r2 Appendix A items 3 and 4 are incorporated:
- **Talk provenance:** English `talks/261202YonseifutureAI/261202YonseifutureAI-note.html:81,390,402,414` and Korean `…-ko-note.html:82,391,403,415` stay unchanged as provenance at `467cf0630d25ec9929c9e1e87cea901224637487`. No notice is added and nothing is retargeted; this supersedes work-r2's optional notice recommendation.
- **L14:** work-r2's frozen Appendix A incorporation and the accepted-L14-scope guard stand. Korean 2032/2573 and backup-note 405/999 remain historical bodies.
- **Parent:** the parent alone reconciles the shared root, index, the entire leaf 630–699, tech and figure changes. No shared edit is made in this child. The parent stays at `f781750`.

## Preference findings

P08 taken. No other preference findings.

## Plan issues

None.

## Unsourced items

None. S13c re-presents existing fictional counts. The AgentDojo qualification keeps its existing locator.

## Checks (run on `a8a444d`)

- `lint-deck.py`: ok ×3 (main, note, tech).
- `find-wordy.py` on tech: L107, L134 and L137 (S08/S11, already accepted) are flagged. The former S13c flag is gone.
- `check.py`: `main==note True … 49 49` / `minutes 80.0` / `dup ids []`.
- `note-narrow.sh … 430`: `W=430 … (n=0 unclipped overflows)`. The note S34c change is a one-sentence swap; the article renders unclipped at 430.
- `check-fixtures.py`: `48/48 checks passed`.
- `make-selected-charts.py --check`: ok for `nasr-table7-selected.svg` and `camel-v2-table2-selected.svg` (unchanged charts).
- `sha256sum figs/refresh-lec13/nasr-table7-selected.json` = `0e84fce6…3332603`, matching `sources.md:36`.
- Renders:
  - Tech: full render. S13c/p10 viewed at -r 110 and neighbours p9 (S13b) and p11 (S15) at -r 60. Both panels fit with no clipping or overlap. Body-size row labels; one row label wraps to two lines by design. The closing qualification and the cite line are clear of the footer.
  - Main: unchanged, not re-rendered.

## Blockers

None. Ready for review round 3 of 3.
