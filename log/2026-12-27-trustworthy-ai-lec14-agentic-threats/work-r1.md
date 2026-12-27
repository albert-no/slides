# work-r1 — 2026-12-27-trustworthy-ai-lec14-agentic-threats

## Branch and commits

- Branch `2026-12-27-trustworthy-ai-lec14-agentic-threats`, from `f781750171f2b76f57b30e35db03f61e558236ec`.
- ID-only commit: `e725175` (lec14tech S01–S14; 1 file, 14+/14−; main/note IDs already existed).
- Record copy `21dc6ed` (job, requests, evidence, plan-v1).
- Archive `96d3a31` (plan §8): 37 byte-identical copies plus `MANIFEST.json` / `MANIFEST.md` under `backup/2026-12-27-trustworthy-ai-lec14-korean/`.
- Content `7196022` (main 48, note 48, tech 9; packages P1–P5).
- Korean companions `e0fc480` (P6; `-note-ko.html` and `-guide-ko.html` only).
- Design pass `aed0980` (main, tech, p4/p5 builders and SVGs; English note untouched).
- Record fixes `05ac5ca` (`p4-SOURCES.md` SVG hash; note:99 duration, see below).
- This report is the head commit named in the pointer.
- Content diff without ID noise: `git diff e725175 <head> -- courses/`.
- Not edited: `OUTLINE.md`, `courses/trustworthy-ai/OUTLINE.md`, `reference/`, `scripts/`, `backup/2026-12-27-trustworthy-ai/`, and every file outside `courses/trustworthy-ai/` and the new archive. Shared OUTLINEs and cross-references are left to the parent (handoff below).

## Packages

- **A (P1+P2, `.m14a-`)**: S01–S53b, S98 (bounded job, evidence before approval, Project Vend case); `figs/lec14-agentic-threats/p2-*`.
- **B (P3+P5, `.m14b-`)**: S61a–S72b (subliminal learning) and S100–S107 (bounded purchase case); `p3-*`, `p5-*`; tech S15, S16a, S18.
- **C (P4, `.m14c-`)**: S36a–S45 (AI Control); `p4-*`; tech S11, S16b, S17 (with S01/S07/S08 refreshed).
- **P6 (Korean)**: `lec14-agentic-threats-note-ko.html` (48 active articles in main order, historical material under a dated banner) and `lec14-agentic-threats-guide-ko.html` (rewritten as G0–G7).
- **Integration**: package CSS hoisted; counters `1 / 48` (main:1391) and `1 / 9` (tech:246); note intro and five-block pacing table rewritten (note:24–33); note→tech page pointers added; p5 fixture labels made consistent with the slides ("snack box (fictional)", "Supplier A (fictional)"); then the design pass.

## Slide mapping

### Main/note (48 frames, 48 articles; minutes sum 80.0)

Old pages from `f781750`. Headings match the plan's Stage 3 titles.

| ID | old p | new p | min | main line | note line | heading |
|---|---|---|---|---|---|---|
| S01 | 1 | 1 | 0.5 | 180 | 35 | Trust Beyond Capability |
| S05a | 5 | 2 | 1.5 | 190 | 43 | A Shop Decision Changes the World |
| S05b | 6 | 3 | 1.5 | 226 | 53 | Allowed Actions Can Still Be Mistakes |
| S04 | 3 | 4 | 1.5 | 253 | 63 | Capability Is Only One Question |
| S96 | new | 5 | 1.5 | 280 | 73 | Give the Agent a Bounded Job |
| S97 | new | 6 | 1.5 | 315 | 85 | Name the Evidence Before Approval |
| S57a | 7 | 7 | 1.5 | 346 | 95 | A Real Office Shop Tested Delegation |
| S57b | 8 | 8 | 2 | 372 | 106 | The Shopkeeper Had Tools and Human Help |
| S52a | 9 | 9 | 1.5 | 389 | 116 | A Price Came Before a Cost Check |
| S52b | 10 | 10 | 2 | 414 | 126 | Some Offers Were Below Cost |
| S58a | 13 | 11 | 1.5 | 441 | 136 | Approval Needs Commercial Evidence |
| S58b | 14 | 12 | 1.5 | 479 | 147 | A Spending Cap Does Not Fix Pricing |
| S59 | 15 | 13 | 2 | 509 | 157 | Test the Decision Before Spending |
| S53a | 11 | 14 | 2 | 543 | 167 | Later Net Worth Improved in a Changing System |
| S53b | 12 | 15 | 1.5 | 560 | 177 | Purchases Still Needed a Human |
| S98 | new | 16 | 1.5 | 591 | 187 | Separate the Observation From the Design Choice |
| S61a | 17 | 17 | 1.5 | 618 | 197 | A Teacher Can Supply Training Data |
| S61b | 18 | 18 | 1.5 | 644 | 206 | The Intended Transfer Is Not the Only Question |
| S65 | 22 | 19 | 1.5 | 669 | 214 | The Teacher Favored an Animal |
| S66a | 23 | 20 | 2 | 697 | 223 | Keep Number-Only Examples |
| S66b | 24 | 21 | 1.5 | 713 | 232 | Train a Separate Learner |
| S67a | 25 | 22 | 2 | 729 | 240 | Compare With Two Controls |
| S67b | 26 | 23 | 1.5 | 769 | 249 | Ask About Animals After Training |
| S68 | 27 | 24 | 2 | 796 | 257 | Animal Choices Shifted in This Experiment |
| S71 | 31 | 25 | 1.5 | 814 | 268 | Learning Is Not Prompt Injection |
| S72b | 33 | 26 | 2 | 846 | 276 | A Finding Is Not a Universal Rule |
| S36a | 42 | 27 | 1.5 | 876 | 285 | Check the Workflow, Not the Worker’s Intentions |
| S36b | 43 | 28 | 1.5 | 903 | 294 | Assume a Bad Worker for This Test |
| S37a | 45 | 29 | 2 | 917 | 303 | Separate Worker and Monitor |
| S37b | 46 | 30 | 1.5 | 931 | 312 | Auditing Is a Separate Resource |
| S38a | 47 | 31 | 2 | 956 | 321 | One Hidden Failure Loses the Run |
| S38b | 48 | 32 | 1.5 | 981 | 330 | The Audit Budget Was Two Percent |
| S39a | 49 | 33 | 1.5 | 998 | 339 | A Warning Needs a Next Step |
| S39b | 50 | 34 | 1.5 | 1026 | 347 | Spend Review Capacity on Decisions |
| S40 | 51 | 35 | 2 | 1057 | 356 | Monitoring Improved This Simulated Result |
| S77 | 52 | 36 | 1.5 | 1064 | 365 | A Warning Must Change the Workflow |
| S99 | new | 37 | 2 | 1098 | 373 | Simulation Is Not Field Assurance |
| S45 | 56 | 38 | 1.5 | 1124 | 382 | Each Study Answers a Different Question |
| S100 | new | 39 | 2 | 1153 | 390 | Return to One Bounded Purchase |
| S101 | new | 40 | 1.5 | 1180 | 399 | The First Proposal Fails the Margin Check |
| S102 | new | 41 | 2 | 1190 | 408 | Revise the Proposal, Not the Approval |
| S103 | new | 42 | 2 | 1201 | 417 | Approval Binds a Specific Action |
| S104 | new | 43 | 1.5 | 1231 | 426 | Keep the First Action Small |
| S105 | new | 44 | 2 | 1266 | 434 | Measure the Outcome That Matters |
| S106 | new | 45 | 2 | 1289 | 442 | A Failed Check Must Stop the Next Step |
| S107 | new | 46 | 2 | 1321 | 450 | Approve the Pilot With Its Limits |
| S50 | 58 | 47 | 2 | 1347 | 458 | Evidence Belongs to a Specific Claim |
| S51 | 59 | 48 | 1 | 1385 | 467 | Trust Is Bounded Delegation With Evidence |

Retired from main and note (23), with old pages: S02 (2), S03 (4), S60 (16), S63a (19), S63b (20), S64 (21), S69a (28), S69b (29), S70 (30), S72a (32), S73a (34), S73b (35), S73c (36), S74a (37), S74b (38), S75a (39), S75b (40), S35 (41), S76 (44), S43a (53), S43b (54), S78 (55), S46 (57).
Merges: S64 → S61b; S72a + S75a → S72b; S76 → S38a. S02 (contents), S03, S60, S35 and S46 were dividers and are retired with the divider structure (plan §6). The baseline text of every retired frame stays in `backup-lec14-agentic-threats*.html` and in the archive.

### Tech (9 frames; old pages from `e725175`)

| ID | old p | new p | line | title |
|---|---|---|---|---|
| S01 | 1 | 1 | 48 | Trust Beyond Capability: Decision Details |
| S07 | 7 | 2 | 58 | Define the Control Question |
| S08 | 8 | 3 | 85 | Name Worker, Checker and Audit Resource |
| S11 | 11 | 4 | 113 | Whole-Run Safety Has a Run Denominator |
| S15 | new | 5 | 122 | Cost, Revenue and Conditional Margin |
| S16a | new | 6 | 154 | Read the Learning Controls |
| S16b | new | 7 | 188 | Read the Simulation Limits |
| S17 | new | 8 | 214 | Audit Capacity Is Not Unlimited Authority |
| S18 | new | 9 | 241 | Keep the Claim Within Its Evidence |

Retired (10, old page = number): S02, S03, S04, S05, S06 (time horizons, fit, 50→80% horizon, doubling, compounding), S09, S10 (why upfront auditing fails, per-task hazard), S12, S13, S14 (toy propagation ×3).

Note → tech pointers (note line → tech page): S96 81→2; S58a 143→5; S58b 154→5; S59 163→5; S67a 246→6; S68 265→6; S36a 291→2; S36b 300→2; S37a 309→3; S37b 318→8; S38a 327→4; S38b 336→8; S39b 353→8; S40 362→4, 7; S99 379→7; S100 396→5; S101 405→5; S102 414→5; S103 423→8; S50 464→9.

## Deviations from the plan

- Headings are in Title Case, as written in plan Stage 3.
- Note intro and pacing table rewritten (note:24–33). Blocks: 1–6 (8 min), 7–16 (17), 17–26 (17), 27–38 (20), 39–48 (18). Every article has the three layers Message / Explanation / Details and sources.
- S99 uses static 2×2 cards instead of a build.
- Note → tech page pointers added (list above) so each tech frame has a note entry point.
- p5 fixture labels changed at integration to match the slides ("snack box (fictional)", "Supplier A (fictional)"). The generator's invariant checks still pass and the numbers are unchanged.

### Design pass (`aed0980`)

- SVG text raised to 25 px: 176 elements in main, 33 in tech.
- Relayouts: S96, S72b and S106. S53a: "customer-tracking" in the key wrapped in `nowrap` (it broke at the hyphen). S66a/S66b now have inline key labels instead of a separate key.
- S01: spacer and inline font override removed. The S51 and tech S18 closings use the canonical `.big-word-sub`.
- `.m14a-` key font override removed. `.m14b-` line-heights normalised. Tech `.ta-algo` line-height fixed. Unused inherited CSS removed.
- p4 builder: sublabels and axis 22 → 25. p5 builder: caption and labels 20/22 → 25, axis origin X0 300 → 330, scale 4.2 → 4.0. Tick labels are left at 22.
- Raster crops (p2, p3, p4) keep their source labels and get a body-size key on the slide.
- No splits. English note untouched.

## Plan issues

1. **S101 repeats S58b's failure.** Both teach "under the cap, still loses money" (S58b in the Vend case, S101 in the fixture). This is intended as recall, but the two frames are close in wording. Keep, or reword S101 as recall? Plan decision.
2. **Terminology split for the fixture's first offer.** "request A" (main, note, tech S15); "version A" (main:1186; note:401, :411; S100 aria "PR-14, version A"); "proposal A" (main:445 aria, main:1184 alt, `p5-SOURCES.md`). One term is needed across main, note, tech, Korean and the p5 sources. Please choose it; it was not changed in this round.
3. **Crop tick labels below body size.** Source tick labels in S68 (`p3-cloud-animal.png`), S36b and S37a (`p4-control-*.png`) are under the label floor at slide size. Each slide has a body-size key, and the crops are not redrawn (DESIGN_SYSTEM §8: capture before redraw). Please confirm this is acceptable.
4. **S53a source markers.** The dashed event markers and their labels in the Vend 2 net-worth crop are source pixels and are tiny at slide size. The on-slide key explains them ("Dashed: a change in tools, model, roles or locations"). Same treatment as item 3.
5. **Korean cross-lecture pointers give filenames only.** `lec13-prompt-injection.html` (note-ko:267, guide-ko:143) and `lec05-unlearning.html` (note-ko:520, guide-ko:236). DP is referred to as "앞선 강좌" (note-ko:428, guide-ko:202). The English note gives no filenames (note:78 "previous lecture", note:273 "unlearning lecture") and has no DP pointer at S61a (note:203). This small EN/KO difference is left for the parent's cross-reference pass.
6. **Korean historical content preserved, not re-verified.** note-ko `<section id="backup">` (:796, dated banner and a link to the archive copy) holds b01–b52 (:807–:1885) unchanged in substance. The facts in it were not re-checked in this job.
7. **Fictional labels.** The day-14 review, PR-14, Supplier A and "shop manager" are labelled fictional/illustrative in the Korean companions, in line with E06.
8. **E02 read date.** P6 removed "2026-12-27 열람" from the guide-ko reading list (now guide-ko:446). Its reason was "evidence records a read date only for E03". That reason is wrong: `evidence.md` E02 records a read on 2026-12-27. The date still stands at note-ko:296 ("2026-12-27 열람") and note:112 ("fetched 2026-12-27"). Restore it in guide-ko, or drop it everywhere?
9. **Talk cross-references were already stale at baseline** (handoff below). They need semantic targets, not page arithmetic.
10. **The L13 work-r1 handoff is superseded for lec14 files.** It lists edits at `lec14-agentic-threats-note.html` lines 71/103/123/280/299/321/650/960/1072 and note-ko lines 270…. Those lines no longer exist: this job rewrote both files and removed every baseline sibling-lecture pointer (handoff below). The parent should drop those L13 items rather than apply them.

## Unsourced facts found (flagged, not corrected)

- Package A removed three items without an evidence source: "Andon Labs, an AI-safety evaluation company", the subtitle "(And why does that matter?)" and a net-worth definition. Nothing was replaced from memory. Package A also checked the tech S07/S08 facts against the PMLR PDF §2, §2.3, §2.4 and Fig. 1.
- P6: see Plan issue 8 (E02 date removed from guide-ko only).

### Fixed before push (`05ac5ca`)

- note:99 said "for a few weeks"; note:98, note:101 and E02 ("approximately month-long") say about a month. Changed to "for about a month" to match E02.
- `p4-SOURCES.md` gave a pre-design-pass hash for `p4-control-safety-bars.svg` (`e238e410…`). Updated to the file at head (`3f520d3d…`).
- "audit the top 2% most suspicious code" (main:1044, :1055; note:350, :352) is attributed to Greenblatt et al. Table 1. The 2% H budget and the 15%/62% values are in `p4-control-data.json` with locators. The "most suspicious" wording is not quoted in `evidence.md`, so the reviewer may want to check it against the source.

## Assets (`courses/trustworthy-ai/figs/lec14-agentic-threats/`, sha256 at head)

| File | sha256 | Origin |
|---|---|---|
| p2-SOURCES.md | 39fd085dd963e6b3b3b0edceee168a336f471713bb22e10c4eac18612a37fdcb | provenance |
| p2-vend1-architecture.png | 568901fc6a82a18471398b5a38b61e2804b068c62fffa8b12d6e14e72a80bf56 | crop of Vend 1 (27 Jun 2025) "Basic Architecture", assets.claude.com 8565f8d4…png 4096×2304, x40–4056 y310–2260 ×0.4, title band removed |
| p2-vend2-networth.png | bc883a0d133c567e0d03a770f7f769e86c9c7ac78587f2f55a055aab8adacd92 | crop of Vend 2 (18 Dec 2025) "Net worth over time", 6a40fb63…png 3840×2160, x50–3790 y330–2110 ×0.42 |
| p3-SOURCES.md | eb3c3ceeddd3b1ffda212291dea6b3894e1b9cedf9c91af1e60bdc2155b5ad42 | provenance |
| p3-cloud-pipeline.png | 70bb67f7e10bcf254df57d0caf0b8760011a2c9582cf1caba7c4a9cfa5c5b45b | arXiv:2507.14805v1 Fig. 2 p3, pdftoppm 300 dpi, 1652×448 |
| p3-cloud-animal.png | bd72f4adbd987a7a2876749743d6c633578db2a13c4094d3a28effc5397dacb9 | v1 Fig. 3 left panel p4 (1046×573); legend strip placed above unscaled; tree panel and its legend entry omitted |
| p4-SOURCES.md | dcd01a1a4bcab787add845f16415f7c3534c20bb8c37630477c01dd044033166 | provenance |
| p4-build-figures.py | 0adfed04bcb914c7cfe5e1b0875c5ab69ea0fb89b694ddbbf16f553fd8a3b757 | builder; checks the PMLR PDF sha256 21ff7e1f…a069a6 |
| p4-control-data.json | 64c6eef30b00b796c3988a33e06929d73bc2b8b889df3f561c7d135fdf150754 | Table 1 p4 values with locators |
| p4-control-safety-bars.svg | 3f520d3dbfe5bb959dc969201fcc8fbd4640ba8b3545e46a54f1e0d84748dc18 | redrawn from Table 1 cells (15% / 62%, 2% H budget) |
| p4-control-safety.png | c3d715b4b3df318e237ae4fe5c83703081b59d4ace04d50ebfb1d645cd509fc6 | Greenblatt ICML 2024 Fig. 1 right, `pdftoppm -r 250 -f 2 -l 2 -x 1053 -y 220 -W 580 -H 655` |
| p4-control-usage.png | 561736bdc689c95663664adb9ffd5cbce6a7f3f209c63565d5303ea44288f81f | Fig. 1 left, same with `-x 433 -W 572` |
| p5-SOURCES.md | b0187c2ed38e4c4ffe857dc65a9dd512361b1753cabb4881024047ee6d599b22 | provenance |
| p5-build-figures.py | 619604feba1bfddb966c9de647e5daa76f45c62bf1ed05d563428f85ff3ceafa | generator; asserts the E06 invariants |
| p5-cost-a.svg | 7f400c8e64b140794d1155a6110a63e35c1f8f9a5161d5bc865f4708976ca264 | generated (fictional E06 fixture) |
| p5-cost-b.svg | c74c720356ad48611dee84baa1629ec9444d53d8bc7868a6944baa8019b5bbca | generated |
| p5-fixture.json | 6aeb5601f3593feefe2ebbf73b5b7b66cb3abf7c7a12bc616115c1c224d13303 | fictional fixture |

Checker `courses/trustworthy-ai/checks/check-lec14-agentic-threats.py`: c417b15d3e9504a6f097af49c2000f11fbae27317be80cf8845b5365cafb61d7.
Teaching files: main 36b1f63d75c885b965cd3f685a04329b261b8998051925afc0af96f277fd51bc; note 0dd9f5bb149c108e2b572ddf6d55c0146e8cc7aecad5cddbde5fa1cbea6ce7a8; tech b08de5c9a5da9dd4e866e249bb2c85ccc6800ef72eac9c0e40551736f2486761; note-ko 1efbca01c27b169f07334f2210d3d133ab1817f5d75dc2869da6c25d65f6c9c2; guide-ko 19ae9f849ca829531b3b87666df1b24e67acb895223885f916dc3c33a493ec6c.
Archive manifests: MANIFEST.json 74a550df58d918ff2af50dbd84e9af381b330c7785808e1ca18042a343621cb5; MANIFEST.md d99dffafde1644ac9c23dce50a54d4c566f0457da2680594c0f106a6b89b7347.

Main uses 9 distinct figure files across 10 references (S57b :376, S53a :547, S66a :701, S66b :717, S68 :800, S36b :907, S37a :921, S40 :1060, S101 :1184, S102 :1195), plus the emblem.
The design pass rebuilt the p4/p5 builders and SVGs; every hash above is taken at head.

## Checks (at `aed0980`; note lint, parity and checker re-run at `05ac5ca`)

- `lint-deck.py`: ok on main, note, tech, note-ko, guide-ko.
- Main/note parity: IDs equal 48/48; minutes 80.0; no duplicate IDs.
- `checks/check-lec14-agentic-threats.py`: all groups OK (run from a temp directory; writes nothing to the tree).
- Korean parity: main 48 / en 48 / ko 48, 0 mismatches.
- Archive: 37/37 byte-identical to `f781750`. No archive change in `96d3a31..aed0980`.
- Protected paths unchanged against baseline: `OUTLINE.md`, `courses/trustworthy-ai/OUTLINE.md`, `reference/`, `scripts/`, `backup/2026-12-27-trustworthy-ai/`.
- Renders at `-r 60`: all 48 main and 9 tech pages, inspected, clean. P6 rendered 44 guide-ko pages and 164 note-ko pages and read a sample. note-ko has had no full visual pass.
- p4 and p5 figure builders are deterministic: re-running them gives byte-identical output.
- Korean link check (P6): 306/316 links checked, 0 problems.

## Parent shared-surface handoff (proposal only; the child did not edit OUTLINEs or cross-references)

### Root `OUTLINE.md`

There is no L14-specific row; :37 is the course-level description and stays valid. The plan §10 "root row" therefore has nothing to replace. Add it as a new row only if the root lists lectures individually elsewhere. Text if added: "`courses/trustworthy-ai/lec14-agentic-threats.html` — **Trust Beyond Capability**: 80-minute concept-first finale, 48 core frames; delegated decisions, benign hidden learning, controlled checks, and one completed bounded purchase case. English/Korean notes and optional tech linked; historical readings outside core."

### Leaf `courses/trustworthy-ai/OUTLINE.md`

Stale lines and proposed edits:
- :33: "Wk 14 is the finale with a course-wide checklist" → "Lecture 14 is the finale: bounded delegation with evidence".
- :53 (lecture index row 14): → 48 sl, 80 min, note 48, tech 9, Korean note 48 active + 52 historical, Korean guide G0–G7.
- :57, :181: the note-structure statements need an L14 exception, since its note uses Message / Explanation / Details and sources.
- :61 (ID scheme): → "lec14: 48 main IDs (S01–S107 subset, see section table); tech S01, S07, S08, S11, S15, S16a, S16b, S17, S18".
- :88 (tech index row): → "lec14tech.html — 9 frames: control question, worker/checker/audit roles, run-level safety denominator, conditional margin, learning controls, simulation limits, audit capacity, claim scope".
- :641 (L13 section, "Agent autonomy beyond injection is covered in Wk 14"): the L13 job also replaces :630–669, so the parent merges the two. Suggested wording: "Delegated decisions beyond injection: lec14-agentic-threats.html".
- :103 (backup-lec14 row) and :169 (lec01 reads finale-refresh images) are still valid.

Replacement for :700–765 (the whole L14 section):

```
### Lecture 14 — Trust Beyond Capability: Delegation, Learning, and Checks
`lec14-agentic-threats.html` · 48 main / 48 English note articles · 80 min · concept-first · optional `lec14tech.html` (9)
Korean: `-note-ko.html` 48 active articles + 52 historical (b01–b52) · `-guide-ko.html` G0–G7

| Block | Pages | Opens | main line | note line | min |
|---|---|---|---|---|---|
| A bounded job and its evidence | 1–6 | S01 | 180 | 35 | 8 |
| A real office shop and its pricing (Project Vend) | 7–16 | S57a | 346 | 95 | 17 |
| A teacher, number data and a learner (subliminal learning) | 17–26 | S61a | 618 | 197 | 17 |
| Checking untrusted work (AI Control) | 27–38 | S36a | 876 | 285 | 20 |
| One bounded purchase, completed | 39–48 | S100 | 1153 | 390 | 18 |
| Sole ending: S51 "Trust Is Bounded Delegation With Evidence" | 48 | S51 | 1385 | 467 | — |

Sources: Anthropic Project Vend (27 Jun 2025; 18 Dec 2025); Cloud et al. arXiv:2507.14805v1; Greenblatt et al., ICML 2024 (PMLR 235), Fig. 1 and Table 1; fictional purchase fixture (E06).
Figures `figs/lec14-agentic-threats/`: p2 Vend crops (S57b, S53a); p3 Cloud crops (S66a, S66b, S68); p4 Control crops + Table 1 bars (S36b, S37a, S40); p5 generated cost charts (S101, S102). Provenance in p2–p5-SOURCES.md; checker `checks/check-lec14-agentic-threats.py`.
Note: intro + pacing table note:24–33; each article Message / Explanation / Details and sources; tech pointers on 20 articles.
Tech (`lec14tech.html`, 9): S01 :48, S07 :58, S08 :85, S11 :113, S15 :122, S16a :154, S16b :188, S17 :214, S18 :241.
Korean note: toc :74; active S01 :210 – S51 :785; historical section :796 (b01 :807 – b52 :1885).
Korean guide: g0 :72 (p1), g1 :118 (2–6), g2 :152 (7–16), g3 :195 (17–26), g4 :244 (27–32), g5 :281 (33–38), g6 :331 (39–46), g7 :375 (47–48); terms :385, reading :441, map :475, appendix ba :545.
Archive: `backup/2026-12-27-trustworthy-ai-lec14-korean/` (pre-refresh surfaces, MANIFEST.json/.md).
```

### External cross-references (old → new)

`talks/261202YonseifutureAI/261202YonseifutureAI-note.html` and its `-ko-note` counterpart (same lines + 1). These were last edited before the 2026-11-27 lec14 revision, so they were already stale at baseline (baseline p7=S57a, p15=S59, p45=S37a, p50=S39b). Map by meaning, not by page number. The parent confirms the targets:

| file:line (en / ko) | cited | meaning | candidate new page |
|---|---|---|---|
| :156 / :157 | pp7, 15 | autonomy dials; capability is not a safe runtime | S04 p4 and/or S96 p5 |
| :182 / :183 | p15 | capability ≠ safe runtime | S04 p4 |
| :501 / :502 | p15 … p45 | capability → evaluation setup | S04 p4 … S50 p47 |
| :530 / :531 | p45 | evaluation claims need their setup | S50 p47 |
| :578 / :579 | p50 | course checklist synthesis | S51 p48 (no checklist frame remains; reword or drop) |

`talks/261202YonseifutureAI/OUTLINE.md:82` and `talks/krafton270108/OUTLINE.md:22` cite the file only and are still valid.

### Semantic ledger (plan §7.3)

- Sibling-lecture pointers in the five active files at head: EN note :78 (S96, prompt-injection lecture) and :273 (S71, unlearning lecture), both by meaning without filenames. note-ko :267, :428, :520 and guide-ko :143, :202, :236 are as in Plan issue 5. Main and tech have none.
- Removed by the rewrite: the baseline EN note had sibling pointers (lec01, 02, 03, 05, 07, 08, 09, 10, 13) on lines 71 73 103 123 280 299 321 357 358 403 404 405 650 651 652 722 743 769 822 877 910 944 960 992 1072 1093 1117 1165. The baseline Korean note's active part had them on 270 308 335 522 546 574 606 607 649 650 651 953 954 955 1057 1091 1126 1203 1285 1322 1363 1390 1421 1520 1542 1567. None of them survives. Re-adding pointers by meaning (for example DP at S61a in the EN note) is a parent decision.
- Inbound pointers from other lectures to lec14 page numbers: only the talk notes above. Leaf OUTLINE :641 is a text pointer.
