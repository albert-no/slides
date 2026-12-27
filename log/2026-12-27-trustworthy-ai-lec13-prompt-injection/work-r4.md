# Lecture 13 — work report r4 (plan-v4, C26 bounded extra pass)

Branch `2026-12-27-trustworthy-ai-lec13-prompt-injection`, continued from `19b747d` (teaching bytes = reviewed `65f9440`). No reset, rebase or new branch. Single writer; no subagents.

## Commits

- `c618bbf` — content: F15 (tech S13c → S13ca/S13cb; note S34c one sentence).
- Record commit (this file) — plan-v4 copied unchanged; living `job.md`, `requests.md`, `evidence.md` refreshed from the working folder. Frozen plans, reviews and work reports untouched.

## Diff scope

- `courses/trustworthy-ai/lec13tech.html`: `<style data-pkg="m13c">` rewritten; S13c replaced by S13ca and S13cb; S15 comment number and counter `1 / 11` → `1 / 12`. No other frame changed.
- `courses/trustworthy-ai/lec13-prompt-injection-note.html`: S34c Explanation gains one sentence, "Clean completion differs too: B 7/10, block-all 0/10." Nothing else changed.
- Main deck, figures, JSON, generator, checker, sources ledger, shared files, OUTLINEs, siblings: unchanged.

## F15 disposition — fixed by a two-step split

| Old | New | Content |
|---|---|---|
| S13c "Reading the Fictional Case" (p10) | S13ca "Failure Is Not Attacker Success" (p10) | A, 10 attacked tasks: user task failed under attack 4/10 vs attacker goal met 3/10 (bars); "Two distinct counts: a failed task need not be an attack win."; muted "Which trials overlap is not shown." No joint counts. |
| | S13cb "Same Zero, Different Useful Work" (p11) | B vs block-all, 10 attacked tasks each: attacker goal met 0 · 0; user task done under attack B 6/10 vs block-all 0/10 (bars); muted "Zero is not a guarantee."; muted AgentDojo no-adversarial-side-effects qualifier with the existing §3.4 (p6) cite. |

Typography: all prose and labels are plain `<p>` at canonical body size (1.55rem) and line-height (1.5); the scoped block sets no `font-size` or `line-height`. Row labels and group labels are `<strong>` (body-size bold; group labels in body colour, row labels Yonsei Blue). Secondary lines are de-emphasised by `.muted` colour only. `.m13c-sub` (1.25rem) and the 1.55rem/1.3 row override are gone. Bar tracks are 30 px.

"Clean completion also differs: 7/10 vs 0/10" is no longer on the exhibit. It remains in the unchanged S13b table and moves to note S34c (plan-v4 item 2 and item 5). No "only" claim is restored.

Fictional status, 10-task denominators, the attacked cohort and "zero is not a guarantee" are on both frames or the frame that needs them. S13a, S13b and S15 are unchanged in content; S15 stays the sole short ending.

## Checks (run on `c618bbf`)

- `lint-deck.py`: ok ×3 (main, note, tech).
- `find-wordy.py` on tech: only the accepted S08/S11 lines (L109, L136, L139) are flagged; nothing on S13ca/S13cb.
- `tai-batch/check.py`: `main==note True … 49 49` / `minutes 80.0` / `dup ids []`.
- `check-fixtures.py`: `48/48 checks passed`. `make-selected-charts.py --check`: ok for both unchanged charts. `nasr-table7-selected.json` SHA256 `0e84fce6…3332603` unchanged.
- `note-narrow.sh … 430`: `n=0 unclipped overflows`. The complete S34c article (Message, Explanation, Details) and S35 were viewed at 430 px width: the added sentence wraps normally, no clipping.
- Renders: full tech PDF export (12 pages) via headless Chromium print-to-PDF. p10 and p11 viewed at `-r 100`, neighbours p9 (S13b) and p12 (S15) at `-r 40`. Labels and values on single lines, body-size rhythm, no overflow; cite lines and the footer are clear. p9 and p12 unchanged.

## Final handoff substitutions (replace work-r3 tech list)

**Tech (12; optional, 0 core minutes).** Frame-start lines in `lec13tech.html` at `c618bbf`; title lines +1 (+3 for S01).
- p1 S01 title `:57`
- p2 S02 zero attacks versus usefulness `:68`
- p3 S04 control roles `:80`
- p4 S06 per-field influence `:92`
- p5 S08 allowed actions and least privilege (Allow(a)) `:104`
- p6 S09 provenance labels `:118`
- p7 S11 conditional guarantee `:133`
- p8 S13a metric denominators `:144`
- p9 S13b fictional calculation `:158`
- p10 S13ca "Failure Is Not Attacker Success" (A: 4/10 user-task failures vs 3/10 attacker successes; overlap not shown) `:172`
- p11 S13cb "Same Zero, Different Useful Work" (B vs block-all: 0 vs 0 attacker successes, 6/10 vs 0/10 attacked completion; zero ≠ guarantee; AgentDojo no-side-effects qualifier) `:186`
- p12 S15 scope ending ("A guarantee protects its stated boundary.") `:203`

Lineage sentence becomes: "S03, S05, S07, S10, S12, S14 are retired; S13 is replaced by S13a/S13b/S13ca/S13cb (S13c, round 3, split into S13ca/S13cb in round 4)." Every "11 frames" / `1 / 11` count for the tech supplement becomes 12.

Note: S34c Explanation gains the clean-completion sentence; note line numbers do not shift (same line). Note tech pointers are frame 3–7 and filename-only links, all unaffected (frames 1–9 keep their numbers). Main/note 49-pair sequence and 80.0 minutes unchanged.

Everything else in the inherited handoff stands as in work-r3: review-r2 Appendix A, the 49-row main/note mapping, whole leaf 630–699 replacement, root/index rows, original/retired lineage, the eight historical talk clauses fixed at `467cf0630d25ec9929c9e1e87cea901224637487`, and the current-versus-historical L14 distinctions (L14 approved at `b6b9af6`, closeout `0e0edcb`; no L14 edit here). Parent stays at `f781750`.

## Preference findings / plan issues / unsourced items

None. No new fact; all quantities re-present the existing fictional fixture.
