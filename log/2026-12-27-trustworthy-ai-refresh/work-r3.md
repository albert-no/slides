# Parent integration — work report r3 (plan-v12; final-course review 1 of 3)

Branch `2026-12-27-trustworthy-ai-refresh`, from frozen parent `f781750`. No reset, rebase or force push. Earlier parent review-r1/r2 were administrative L01/L02 checks (final-course round 0 of 3); child round counts unchanged.

## Commits (first-parent, oldest first)

**P1 — child adoption (12 merges, exact approved closeout tips, no content edits):**

| Merge | Child job | Tip |
|---|---|---|
| `ec9b8f1` | lec03-membership | `550f946` |
| `12d1f20` | lec04-memorization | `03a6200` |
| `241aa92` | lec05-unlearning | `22aee5f` |
| `c8e4a0f` | lec06-hallucination | `bd452c0` |
| `5e13582` | lec07-alignment-failures | `623dfff` |
| `444e808` | lec08-adversarial | `7bccd95` |
| `c31f419` | lec09-poisoning | `4ea0a7e` |
| `d0f4d81` | lec10-jailbreak | `3090520` |
| `1df6ec4` | lec11-synthetic-media | `f3bea4c` |
| `5c5824d` | lec12-fairness | `0d89944` |
| `2980766` | lec13-prompt-injection | `ee26e60` |
| `29e7839` | lec14-agentic-threats | `0e0edcb` |

**Bounded shared-content commits (the six-file scope):**
- `eecb913` — P3: L14 EN note, KO note, KO guide course locators.
- `10c1506` — P2a root `OUTLINE.md`; P2c `talks/261128yonseimath/OUTLINE.md`.
- `bfb01ef` — P2b `courses/trustworthy-ai/OUTLINE.md`.

**Record commit (this file):** plan-v7 … plan-v12 and review-r2 copied unchanged; `job.md`, `requests.md`, `evidence.md` refreshed (all `cmp`-identical to the working folder at commit time). Frozen parent files (plan-v1…v6, review-r1, work-r1/r2) untouched. Not copied (plan line 125): JSON checkpoints, `setup-c24.py`, `audit-batch-l03-l05-r1/`, `integration-planning/`, renders.

**Scope proof:** `git diff --name-only 29e7839 HEAD` (before this record commit) = exactly the six allowlisted paths. No asset, ledger, generator, checker, script, `reference/`, main/tech slide, sibling teaching, talk body or backup body changed after P1.

## P3 — six-file edits: L14 notes/guide (`eecb913`, 10 lines)

| File:line | Layer | Added locator (meaning) |
|---|---|---|
| `lec14-agentic-threats-note.html:78` | S96 Explanation | L13 S06 p5 "Source authority distinguishes the problem" (source authority) · S47b p44 "Reduce unnecessary authority first" (limited tool grants) |
| `…-note.html:203` | S61a Message | L02 S61b p55 "Synthetic Data Still Needs Privacy Protection" (privacy counterpart of "synthetic ≠ clean") |
| `…-note.html:273` | S71 Details | L05 S14c p7 "Filter the Released Answer" (output screening is not retraining) |
| `…-note-ko.html:267`, `:428`, `:520`, `:522` | S96, S61a, S71 (Explanation/Details) | same three targets, Korean wording |
| `…-guide-ko.html:143`, `:202`, `:236` | g1, g3 sections | same targets (L13 S06/S47b; L02 S61b; L05 S14c) |

Historical boundary unchanged: KO note `#backup` appendix (from `:796`, incl. L10 pointers `:1142`, `:1170`), guide `#ba`, b01–b52 bodies and `backup-lec14-agentic-threats-note.html:404/:427` are historical and untouched. Targets verified against current main decks (ID, page, title).

## P2a/P2c — root and talk OUTLINE (`10c1506`)

Root `OUTLINE.md`: course entry (line 37), Homer row (`:109`), 17 topic-lookup rows, supplements and governance rows now point at current L01–L14 content/counts; historical rows dated. `talks/261128yonseimath/OUTLINE.md:79–82`: historical-prerequisite clarification only (sourced to the archived deck; no new fact).

## P2b — course OUTLINE (`bfb01ef`)

| Item | Location (post-commit) | Disposition |
|---|---|---|
| 1 opening/module row | `:3–13`, `:19–22`, `:32` | 35 + 13×80 pacing; L02 three 3-min demos inside 80, no required activity; L14 finale "bounded delegation with evidence"; reading guide is heading-navigation (obsolete line/token totals removed); module order/topics kept. |
| 2 index rows | `:41–52`; tech `:92–103` | L03–L14 rows from handoffs; L01/L02 unchanged. Counts agree with decks (table below). |
| 3 notes/IDs | `:56–77`; L01 clause `:198` | Current Message → Explanation → Details/sources; stable retained/split/new/retired IDs, ID order ≠ page order. Nov 15/27 text kept as *Dated history (not current guidance)*, past tense. Stale "L03–L14 still old template" sentence removed. |
| 4 new leaves L03–L07 | `:258`, `:288`, `:319`, `:406`, `:495` | Complete handoff leaves inserted after L02, before L08. |
| 5 replaced leaves L08–L14 | `:570`, `:656`, `:764`, `:854`, `:965`, `:1001`, `:1035` (each to the next `## `) | Whole sections replaced; literal headings preserved; no old catalogue left active; pre-refresh state as a dated **History** line pointing to the frozen archive. |
| 6 source inventory | `:130–141` (`:124` *Draft note* left as dated history) | Relabelled "2026-07-15 real-figure pass (dated history) and current selections". L03 old 16 figs historical + current 2 crops/G01–G15; L06 Vectara HHEM marked retired + current `figs/lec06-refresh/` set; L08 old pair historical + current `figs/lec08-adversarial/` set; L09, L10 (13-image inventory historical, six current crops named), L12 (whole bullet; former-fairness Bianchi/Gender Shades tail labelled archival, explicitly not L14). |
| 7 provenance paths | L02 `figs/lec02-privacy/SOURCES.md`; new ledgers/generators qualified (`:134`, `:140`, `:442`, `:605–606`, `:1018`) | Path-only. |
| 8 history/discovery | archive note `:109`; L07 handout rows `:121–122`; backup-lec14 row `:118`; backup section status `:1072–1073` | L07 handouts: historical optional Oct 2026, pre-refresh page refs behind notice; current discovery Study 1 → note S41, S43, S44a, S44b, S45; Study 2 → S46, S48, S49, S53, S55; originals in `backup/2026-12-27-trustworthy-ai-handouts/`. backup-lec14: historical provenance, outside the 80 min, **not current optional technical coverage**; current supplement `lec14tech.html`. Backup inventory, KO appendix and notices preserved. |
| 9 safeguards | in leaves | L06 explicit 18-frame tech map with nonconsecutive IDs; L09 14 tech, 17 filename+ID/page/title locators; L11 per-frame budgets + five-block pacing (no elapsed clocks); L12 23 tech, 36 destination-bearing note entries / 64 ID-page mentions; L13 12 tech, S13a/S13b/S13ca/S13cb (S13c split in R4); L14 current 48 vs historical 52 distinct; L08 invalid-certificate probability **at most α**. |
| 10 locator meaning | all leaves | Each L03–L14 leaf anchor checked by script (start-of-frame / note article / range-end conventions) plus manual title spot-checks (e.g. lec09tech:183 S95, lec11:696 S51, lec10-note:539 S87, L13 note pointer lines, KO note `:210/:785/:796`, guide g0–g7/terms/reading/map/ba). |

Full section and tech maps are in each leaf (`courses/trustworthy-ai/OUTLINE.md`, headings above); they are not duplicated here.

## Count / budget table (fresh, on `bfb01ef`)

| L | main | note | tech | min |
|---|---|---|---|---|
| 01 | 26 | 26 | 7 | 35 |
| 02 | 58 | 58 | 22 | 80 |
| 03 | 57 | 57 | 15 | 80 |
| 04 | 56 | 56 | 16 | 80 |
| 05 | 51 | 51 | 9 | 80 |
| 06 | 54 | 54 | 18 | 80 |
| 07 | 49 | 49 | 9 | 80 |
| 08 | 50 | 50 | 13 | 80 |
| 09 | 52 | 52 | 14 | 80 |
| 10 | 50 | 50 | 9 | 80 |
| 11 | 49 | 49 | 8 | 80 |
| 12 | 58 | 58 | 23 | 80 |
| 13 | 49 | 49 | 12 | 80 |
| 14 | 48 | 48 | 11 | 80 |
| **Σ** | **707** | **707** | **186** | **1075** |

Main==note ID sequence True for all 14; no duplicate IDs; local `1 / N` counters equal the counts; note minutes sum to 35/80. L14 Korean note: 48 current + 52 historical, checked separately. Index and tech rows in the course OUTLINE carry the same numbers.

## Checks

**Fresh on the integrated head:**
- `lint-deck.py` on `courses/trustworthy-ai/*.html`: 62 ok, 4 warn — `lec07-backup-korean-note-for-study{1,2}.html` (identical to the approved L07 tip), `backup-lec14-agentic-threats.html` and `backup-model-stealing.html` (unchanged since `f781750`; pre-existing).
- Lecture checkers: lec03, lec04, lec05 (0 failures), lec08, lec11 (9/9), lec12 (92/92) pass; fixture checks refresh-lec07 34/34, refresh-lec10 ok, refresh-lec13 48/48; generator `--check` runs (lec02 utility, lec06 `generate.py`, lec08 `generate-figures.py`, lec13 `make-selected-charts.py`) match fresh builds.
- **Expected git-boundary failures (not content failures, Appendix C):** lec06 `PATHS`, lec09 `allowlist`, lec14 `scope`. Each fails only because it diffs the whole integrated tree against `f781750` and sees the other children's paths. All their content groups pass. The exact-union audit replaces them: the only post-P1 paths are the six allowlisted files.
- `outline-lint.py`: 0 stale line pointers in the course OUTLINE. 27 errors are false positives in the linter's file regex: 23 `*.json` cites truncated to `*.js` (every cited `.json` exists; checked) and 4 `https://…pdf/html` URLs parsed from `//` (lines 800, 884, 886, 887). Remaining warnings: `:183` (L01, pre-existing) and `:392` (L05 `cd figs/lec05-unlearning && python3 generate-figures.py` command). Tables: column counts consistent; no unescaped `|` inside code/math cells; 23 `## ` headings, no duplicates, L01–L14 in order.
- Archive: `backup/2026-12-27-trustworthy-ai/` 285 tracked paths, all 283 payloads equal to `cb0133b` sources via `INVENTORY.tsv`; `…-handouts/` 2 files and `…-lec14-korean/` 39 paths unchanged from the child tips. L01/L02 main/note/tech/demos/assets byte-identical to `f781750`.
- P3 renders: EN/KO note articles S96, S61a, S71 (all layers) and guide g1/g3 at 1200 px and 430 px — clean wrap, no clipping, links complete. `note-narrow.sh … 430`: 0 overflows on all three files.
- L02 demos: three core links open, local dependencies present, no console errors; `figs/lec02-privacy/generate-utility.py --check` ok (fresh). No new demo or activity.

**Inherited (not repeated here):** per-child main/tech visual audits at their approved tips (bytes unchanged).

## Findings and plan issues (not edited; outside scope)

1. **Stale note header wording.** `lec12-fairness-note.html:23` and `lec14-agentic-threats-note.html:25` still describe "how to read the slide"; their articles actually use Message/Explanation/Details. One-line fix each; needs a scope grant (L12 file is outside the six; L14 note line is outside the P3 spans).
2. **`outline-lint.py` regex.** No word boundary after the extension (`.json` → `.js`) and schemeless `//host/…` not skipped. Not fixed (scripts out of scope); suggest a follow-up tooling change.
3. Old folders `figs/lec14-focused-overview/` and `figs/lec14-finale-refresh/` are used by `backup-lec14` and `lec01` only (L01's read-only Vend-image reuse preserved), not by the current L14 main deck.
4. `backup-governance-note.html:72`, `:112`, `:750` and other governance/fairness bodies: historical, unchanged (owner choice).

## Carried caveats from child handoffs (unchanged, no fact corrected)

- L09 retired-ID lists inferred from the archive.
- L11 S52b1/S52b2 detector names read from the figure; S80 RAID wording unchecked (inherited).
- L12 old "26 crops" count not recounted (historical line).
- L14 Cloud et al. cited as arXiv v1.
- L03 S72a–d listed as new, not split; L06 S102 split listed.
- L08 α wording follows the F19 erratum.

No new fact introduced; no unsourced item.

## Next

Ready for final-course review 1 of 3. No PR opened, nothing merged.
