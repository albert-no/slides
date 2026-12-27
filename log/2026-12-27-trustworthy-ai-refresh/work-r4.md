# Parent integration — work report r4 (plan-v13; for final-course review 2 of 3)

Branch `2026-12-27-trustworthy-ai-refresh`, continued from reviewed `3e44c20`. No reset, rebase or force push. Single writer; no subagents.

## Commits

- `8c97099` — content: F01–F05 (three files).
- Record commit (this file) — review-r3 and plan-v13 copied unchanged; `job.md`, `requests.md`, `evidence.md` refreshed from the working folder. Frozen records (plans v1–v12, reviews r1–r2, work-r1–r3) and all child records untouched.

## Exact path diff vs `3e44c20` (non-log)

`OUTLINE.md`, `courses/trustworthy-ai/OUTLINE.md`, `courses/trustworthy-ai/lec02-privacy-dp-note.html`. Nothing else. Line count of every file unchanged (course OUTLINE hunks `:56–58`, `:196–198`, `:908`, `:1026`), so no catalogue pointer shifted.

## Finding dispositions

| ID | Disposition |
|---|---|
| F01 | **Fixed.** `lec02-privacy-dp-note.html:24` `(57 slides` → `(58 slides`. `cmp -l` vs `3e44c20`: exactly one byte differs (`7`→`8`). All 58 articles, IDs, titles, minute budgets, CSS and scripts identical. |
| F02 | **Fixed.** Course OUTLINE `:1026` now reads "fictional authorized task versus attempted task change S05a/S05b pp3–4 · jailbreak/prompt-injection source-authority distinction S06 p5"; rest of the row unchanged. Checked against L13 main: S05a "The user asked for a summary", S05b "The note tries to change the task", S06 "Source authority distinguishes the problem". |
| F03 | **Fixed.** `:56–58`: each entry carries its minute budget (budgets sum to the lecture length), then Message → Explanation → Details and sources; no claim that minutes are always in Message. L01 clause `:196–198`: each entry carries a budget (in Explanation for S32, S34–S36, S38, S04); the 26 budgets total 35.0 minutes. Verified by script on `lec01-introduction-note.html`: exactly those six entries put the first budget under Explanation (1.5, 1.5, 1.5, 1.25, 1.75, 1.5 min). No note body edited. |
| F04 | **Taken.** `:908` L11 checker description → "minute budgets, local linked-file existence, required figure use and retired-content scope". Checker unchanged; fresh run: structure, titles, time, fixtures, provenance, figures, links, usage, retired — 9/9 pass. |
| F05 | **Taken.** Root `OUTLINE.md:214` endpoint → `courses/trustworthy-ai/lec14tech.html`. 14-supplement count and archival discovery unchanged; root now lints `ok` (its warning is gone). |
| F06 | Errata below. work-r3 not edited. |

## Errata to work-r3 (F06)

- (a) The three-outline `outline-lint.py` run at `3e44c20` had **27 errors and 3 warnings** (course `:183`, `:392`, and root `:214`), not only the two course warnings listed.
- (b) L11 Liang row labels and RAID role wording were verified in child review-r2 and kept at its final review; "S80 RAID wording unchecked" was stale and is withdrawn.
- (c) EN L14 S61a addition at `lec14-agentic-threats-note.html:203` is in **Details**, not Message. All P3 additions are plain-text filename/ID/page/title locators, not new hyperlinks; existing links were unchanged.
- (d) The browser smoke did not show a console-error-free session overall: inherited font-decoding/font-load warnings appear on deck and backlink loads (unchanged font files). No demo-control error was seen. Not repaired (out of scope).

Owner decisions on work-r3 plan issues accepted: L12/L14 note headers unchanged; `outline-lint.py` unchanged.

## Checks (fresh on `8c97099`)

- `lint-deck.py lec02-privacy-dp-note.html`: ok.
- Pairing: main==note True, 58/58, minutes 80.0. The checker's S01 title-normalisation mismatch ("Privacy &Differential Privacy" vs "Privacy & Differential Privacy", a whitespace artefact of the check script) is unchanged from `3e44c20`; bytes outside the header are identical.
- Browser: headless Chrome at 1200 px and 430 px, header plus first two articles: header reads "58 slides, 80 minutes"; clean wrap, no clipping. `note-narrow.sh … 430`: 0 unclipped overflows (the script reports document scroll width 1185 at 430 px; not separately measured at `3e44c20`, but only the header digit differs).
- `outline-lint.py` on the three scoped outlines: root `ok`, talk `ok`, course **27 errors / 2 warnings**; overall exit 2. The 27 are the same known parser false positives (23 `.json` → `.js`, 4 `https://` URLs); targets unchanged. Warnings `:183`, `:392` are valid directory-qualified commands, left as is.
- Course OUTLINE tables: hunks keep column structure; no heading changed.
- Byte-preserved (not re-tested): 707 main / 707 EN notes / 186 tech / 1075 minutes, all main/tech decks, L14 companions, demos, assets, scripts, archives and child logs. No new whole-course visual pass.

## Unresolved

None.
