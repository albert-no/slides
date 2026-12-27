# work-r2 — 2026-12-27-trustworthy-ai-lec14-agentic-threats

## Branch and commits

Branch `2026-12-27-trustworthy-ai-lec14-agentic-threats`, continuing from reviewed work-r1 head `7052631` (no reset). Controlling files: `plan-v2.md` and `review-r1.md`. Baseline `f781750` and tech ID-only commit `e725175` unchanged.

- `0d27e28`: records. `review-r1.md` and `plan-v2.md` copied unchanged; `job.md` and `evidence.md` refreshed.
- `68c29a3`: content. F01–F09 and the F11 items taken, across main (M), English note (N), Korean note (K), Korean guide (G) and tech (T).
- The commit adding this report also refreshes the living records. `job.md`, `requests.md`, `evidence.md`, plan-v1/v2 and review-r1 are byte-identical to slides-review's working folder at push time.

Paths changed since `7052631`: the five current teaching HTMLs; `figs/lec14-agentic-threats/{p5-build-figures.py, p5-cost-a.svg, p5-cost-b.svg, p5-SOURCES.md, p4-control-data.json}`; `checks/check-lec14-agentic-threats.py` (expected tech sequence only); and this record folder. OUTLINE, reference/, scripts/, siblings, talks, the original backup and the additive archive are untouched. The archive still holds 39 files (37 copies + 2 manifests), with an empty diff since `7052631`. All 52 historical K articles are byte-identical to `0d27e28`, and the guide's map table (478–529) is unchanged.

## Per-finding disposition

Locators give the current file line (for N and K, the slide's article or the changed line).

| ID | Disposition |
|---|---|
| F01 | **Fixed.** M S71/p25 runtime endpoint "no weight update / in this example" (812, 833) with matching aria. N S61a Message (199): "training can change the learner's parameters, so learned patterns can persist after training ends"; N S71 271. K S61a 423, 425; K S71 520. G 202. |
| F02 | **Fixed.** Retained examples are prompt–completion pairs with number-only completions and no teacher animal instruction. M S66a key "Kept completions: numbers only; no animal named" (701–702); S67b 781; S45 1121. N 225, 235, 252, 385. K 472, 495, 673. G 212, 214, 324. |
| F03 | **Fixed.** "95% CI: uncertainty in the estimated mean"; fine-tuned conditions use 3 random seeds (random setups for repeated training); the interval is not the range of individual runs or a per-answer chance; the before-fine-tuning bar is a reference, not a three-run condition. M S68 802; N 260; K 506; G 232–233 (233 adds a pointer to tech p8); T S16c 207, 216. |
| F04 | **Fixed.** Perfect audit detection is stated as the benchmark's definition (only failures the audit can detect count), not a general capability. M S38b 988; N S37b 317; K 581; G 262. |
| F05 | **Fixed.** The controls test alternative explanations; they do not erase the baseline. M S67a 728, 760; N 242–243; K 483; G 224, 227; T S16a 198. |
| F06 | **Fixed.** M S53a alt (543) describes the trajectory qualitatively: it falls below zero in spring and early summer and recovers in autumn. It gives no pixel-derived numbers. Dates, axes, interventions and the no-single-cause caveat are kept. |
| F07 | **Fixed by a tech split, no type change.** T S11 keeps whole-run safety; new **S11b** "Usefulness Is Rescaled Between Two Baselines" (p5, line 131) defines c, c_P (protocol with honest U), c_T = 22% (GPT-3.5) and c_U = 54% (GPT-4) at body size, with the rescaling caveat. Source: existing cite, Greenblatt §3, PDF p. 5, Table 1. N/K/G tech pointers renumbered; G 304. |
| F08.1–.10 | **Fixed (main), per review-r1's bounded options.** S97 324 (paired field rows); S57a 354 (Anthropic with Andon Labs, whose staff restocked the shop); S57b 378 (no "Key" heading; role entries); S58a 446 ("10 snack boxes · Supplier A", three commercial fields, "Costs and price" label); S53a 539 ("How to read it" removed); S68 791 ("animal numbers: unequal rises", bottom result line removed); S38a 951 (one-line outcomes); S45 1117 (shortened cells); S101 1171 and S102 1182 (cost derivation removed; S102 lead and banner combined). Each p5 SVG now carries one banner line. |
| F08.11–.13 | **Fixed (tech).** S07 69/83 ("Submission is the failure boundary in this test"); S16a 177, split, with the uncertainty reading moved to new **S16c** "Read the Uncertainty Bars" (p8, line 203); S17 "available checks" (253ff). |
| F09 | **Fixed.** Worked calculations are KaTeX overlays: M S58b 478, 496–498; T S15 148, 166–171; T S17 272. M S101/S102 give the margin as a KaTeX line in the slide text (1177, 1188). The p5 SVGs carry plain-word labels only; M S38b 983 is a plain-word label. Fixture quantities and the common scale are unchanged; `p5-build-figures.py` regenerates both SVGs byte-identically. |
| F10 | **Closed by Appendix A**, incorporated below. |
| F11 | **Taken: .1–.4.** .1 "약 한 달 동안" (K S57a; G 157–158). .2 "proposal PR-14, version A/B" across M/N/K/G/T, the p5 SVGs and `p5-SOURCES.md`; numbers and approval semantics unchanged. .3 S67b "one kind of question"; S52a "can be a bad decision". .4 `p4-control-data.json` raw-correctness locator "Sec. 3, PDF p. 4" → "PDF p. 5". Only that string changed, and `p4-SOURCES.md` records no fingerprint for the JSON, so nothing needed refreshing. **Declined: .5** (the S106 dashed rule reads cleanly as rendered) **and .6** (the current guide reading list omits read dates consistently; publication dates unchanged; no claim the source was not read). **.7:** no action. |

## Counts, IDs and maps

**Counts:** 48 main / 48 EN / 48 current KO (+52 historical, unchanged) / **11 tech** (was 9); 80.0 core minutes. No main split or retirement this round. Blocks: p1–6 = 8 (cum. 8); p7–16 = 17 (25); p17–26 = 17 (42); p27–38 = 20 (62); p39–48 = 18 (80).

**Main, EN and KO.** IDs, order, titles and minutes are unchanged from work-r1. Main opening lines shift (paired-field and overlay recompositions). EN note and K note line counts are unchanged (476 / 1893 lines, 1:1 hunks), so every EN and KO article line equals work-r1 and the frozen review-r1 KO opening map. Full current map:

| p | ID | title | min | cum | main | EN | KO |
|---|---|---|---|---|---|---|---|
| 1 | S01 | Trust Beyond Capability | 0.5 | 0.5 | 189 | 35 | 210 |
| 2 | S05a | A Shop Decision Changes the World | 1.5 | 2 | 199 | 43 | 221 |
| 3 | S05b | Allowed Actions Can Still Be Mistakes | 1.5 | 3.5 | 235 | 53 | 234 |
| 4 | S04 | Capability Is Only One Question | 1.5 | 5 | 262 | 63 | 247 |
| 5 | S96 | Give the Agent a Bounded Job | 1.5 | 6.5 | 289 | 73 | 260 |
| 6 | S97 | Name the Evidence Before Approval | 1.5 | 8 | 324 | 85 | 275 |
| 7 | S57a | A Real Office Shop Tested Delegation | 1.5 | 9.5 | 354 | 95 | 288 |
| 8 | S57b | The Shopkeeper Had Tools and Human Help | 2 | 11.5 | 378 | 106 | 302 |
| 9 | S52a | A Price Came Before a Cost Check | 1.5 | 13 | 394 | 116 | 315 |
| 10 | S52b | Some Offers Were Below Cost | 2 | 15 | 419 | 126 | 328 |
| 11 | S58a | Approval Needs Commercial Evidence | 1.5 | 16.5 | 446 | 136 | 341 |
| 12 | S58b | A Spending Cap Does Not Fix Pricing | 1.5 | 18 | 475 | 147 | 355 |
| 13 | S59 | Test the Decision Before Spending | 2 | 20 | 505 | 157 | 368 |
| 14 | S53a | Later Net Worth Improved in a Changing System | 2 | 22 | 539 | 167 | 381 |
| 15 | S53b | Purchases Still Needed a Human | 1.5 | 23.5 | 555 | 177 | 394 |
| 16 | S98 | Separate the Observation From the Design Choice | 1.5 | 25 | 586 | 187 | 407 |
| 17 | S61a | A Teacher Can Supply Training Data | 1.5 | 26.5 | 613 | 197 | 420 |
| 18 | S61b | The Intended Transfer Is Not the Only Question | 1.5 | 28 | 639 | 206 | 432 |
| 19 | S65 | The Teacher Favored an Animal | 1.5 | 29.5 | 664 | 214 | 443 |
| 20 | S66a | Keep Number-Only Examples | 2 | 31.5 | 692 | 223 | 455 |
| 21 | S66b | Train a Separate Learner | 1.5 | 33 | 708 | 232 | 467 |
| 22 | S67a | Compare With Two Controls | 2 | 35 | 724 | 240 | 478 |
| 23 | S67b | Ask About Animals After Training | 1.5 | 36.5 | 764 | 249 | 490 |
| 24 | S68 | Animal Choices Shifted in This Experiment | 2 | 38.5 | 791 | 257 | 501 |
| 25 | S71 | Learning Is Not Prompt Injection | 1.5 | 40 | 808 | 268 | 515 |
| 26 | S72b | A Finding Is Not a Universal Rule | 2 | 42 | 841 | 276 | 526 |
| 27 | S36a | Check the Workflow, Not the Worker’s Intentions | 1.5 | 43.5 | 871 | 285 | 538 |
| 28 | S36b | Assume a Bad Worker for This Test | 1.5 | 45 | 898 | 294 | 550 |
| 29 | S37a | Separate Worker and Monitor | 2 | 47 | 912 | 303 | 562 |
| 30 | S37b | Auditing Is a Separate Resource | 1.5 | 48.5 | 926 | 312 | 574 |
| 31 | S38a | One Hidden Failure Loses the Run | 2 | 50.5 | 951 | 321 | 586 |
| 32 | S38b | The Audit Budget Was Two Percent | 1.5 | 52 | 974 | 330 | 598 |
| 33 | S39a | A Warning Needs a Next Step | 1.5 | 53.5 | 991 | 339 | 610 |
| 34 | S39b | Spend Review Capacity on Decisions | 1.5 | 55 | 1019 | 347 | 621 |
| 35 | S40 | Monitoring Improved This Simulated Result | 2 | 57 | 1050 | 356 | 633 |
| 36 | S77 | A Warning Must Change the Workflow | 1.5 | 58.5 | 1057 | 365 | 645 |
| 37 | S99 | Simulation Is Not Field Assurance | 2 | 60.5 | 1091 | 373 | 656 |
| 38 | S45 | Each Study Answers a Different Question | 1.5 | 62 | 1117 | 382 | 668 |
| 39 | S100 | Return to One Bounded Purchase | 2 | 64 | 1144 | 390 | 679 |
| 40 | S101 | The First Proposal Fails the Margin Check | 1.5 | 65.5 | 1171 | 399 | 692 |
| 41 | S102 | Revise the Proposal, Not the Approval | 2 | 67.5 | 1182 | 408 | 705 |
| 42 | S103 | Approval Binds a Specific Action | 2 | 69.5 | 1193 | 417 | 717 |
| 43 | S104 | Keep the First Action Small | 1.5 | 71 | 1223 | 426 | 729 |
| 44 | S105 | Measure the Outcome That Matters | 2 | 73 | 1258 | 434 | 740 |
| 45 | S106 | A Failed Check Must Stop the Next Step | 2 | 75 | 1281 | 442 | 751 |
| 46 | S107 | Approve the Pilot With Its Limits | 2 | 77 | 1313 | 450 | 762 |
| 47 | S50 | Evidence Belongs to a Specific Claim | 2 | 79 | 1339 | 458 | 773 |
| 48 | S51 | Trust Is Bounded Delegation With Evidence | 1 | 80 | 1377 | 467 | 785 |

**Tech (11; optional, 0 core minutes).** Old p → new p: 1→1, 2→2, 3→3, 4→4, 5→6, 6→7, 7→9, 8→10, 9→11; new S11b p5 (from S11) and S16c p8 (from S16a). ID order is not page order: S16c precedes S16b. Counter `1 / 11`. Note/guide pointers remapped: 5→6, 6→7 (+8), 7→9, 8→10, 9→11.

| p | ID | title | line |
|---|---|---|---|
| 1 | S01 | Trust Beyond Capability: Decision Details | 59 |
| 2 | S07 | Define the Control Question | 69 |
| 3 | S08 | Name Worker, Checker and Audit Resource | 94 |
| 4 | S11 | Whole-Run Safety Has a Run Denominator | 122 |
| 5 | S11b | Usefulness Is Rescaled Between Two Baselines | 131 |
| 6 | S15 | Cost, Revenue and Conditional Margin | 145 |
| 7 | S16a | Read the Learning Controls | 177 |
| 8 | S16c | Read the Uncertainty Bars | 203 |
| 9 | S16b | Read the Simulation Limits | 227 |
| 10 | S17 | Audit Capacity Is Not Unlimited Authority | 253 |
| 11 | S18 | Keep the Claim Within Its Evidence | 279 |

**Guide.** G line count is unchanged (600 lines). The map section `#map` (475) and table 478–529 are byte-identical to `7052631`, so the Korean full ID/title/page/minute array at G 480–527 stands. The guide's tech count and pointers are updated at 113 (11장), 233, 304, 371 and 382.

## Appendix A incorporation (review-r1, with final substitutions)

review-r1 Appendix A items 1–7 and its frozen KO opening map are incorporated as written, with these deterministic substitutions:

1. **Historical talk pairs:** preserved unchanged at `467cf0630d25ec9929c9e1e87cea901224637487`. work-r1's retarget table is superseded. No notice or retarget.
2. **Historical L13 and other clauses in K** (b18:1143, b42:1688 behind notices 1139/1686; 1021, 1142, 1169, 1170, 1189): K line count is unchanged and the historical articles are byte-identical, so every locator stands.
3. **Leaf `courses/trustworthy-ai/OUTLINE.md` proposals.** Substitute the final tech values:
   - :53 row: "… 80 min; **11** optional tech; …"
   - :61 tech ID disposition: "**11** tech S01, S07, S08, S11, **S11b**, S15, S16a, **S16c**, S16b, S17, S18; ID order is not page order."
   - :88 row: "Refreshed 2026-12-27; **11** optional frames outside the 80-minute core". Topic list adds "usefulness rescaling" after "whole-run safety".
   - :57–60, :181 and :103/769–774: proposals unchanged.
4. **Full leaf replacement 700–765** from work-r1: keep it, with the final main lines above and the 11-frame tech map replacing work-r1's 9-frame array. Root OUTLINE:37 needs no L14 change. The L13 leaf sentence :641 is reconciled by the parent.
5. **Arrays.** The current main/EN array is the 48-row table above; it replaces the frozen work-r1:33–80 main lines, and EN lines are equal. The tech array is the 11-row table above; it replaces work-r1:89–97. The KO array is G 480–527, unchanged. The KO opening map equals review-r1's frozen table row for row (verified against the current K). Current stable-ID links replace the old m01–m59 active-index links; b01–b52 and ba1–ba6 stay historical.
6. **Semantic destinations.** The EN, K and G line counts are unchanged and the edits are 1:1 line replacements, so EN:78 / K:267 / G:143, EN:273 / K:520 / G:236 and K:428 / G:202 still locate the same passages. Targets as in review-r1: L13 deferred (escalated); L05 S14c p7 `lec05-unlearning.html:206` at `079fee75…`; L02 S61b p55 `lec02-privacy-dp.html:1835` at `f781750`. No sibling edit made.
7. **Preservation, correcting work-r1:83.** All 23 retired main originals are preserved in the approved additive archive's original main/note files. The separate 52-frame backup deck does **not** contain every retired main frame; work-r1:83's claim that it did is withdrawn. The 37 archived copies remain byte-identical.

## Checks

- `lint-deck.py`: ok for all five HTMLs.
- `check-lec14-agentic-threats.py`: all 11 groups OK, run in the git worktree, so the scope group ran: ids, titles, duplicate IDs, minutes 80.0, tech sequence and counters, assets ×2, generators (p4/p5 byte-identical), fixture arithmetic, glyphs, scope since `f781750`.
- `p5-build-figures.py` re-run: invariants ok; working tree clean afterwards.
- Pairing: main = EN = 48 IDs in order, titles equal, minutes 80.0, no duplicates. K: 48 `main` articles equal the main IDs in order, plus 52 `backup` articles that are byte-identical to `0d27e28`.
- Narrow width at 430 px: EN note, K note and guide each report no unclipped overflow.
- Renders at -r 60, read: main p6–9, 11–14, 20, 22–25, 31, 32, 38, 40, 41 (all 18 main frames whose markup changed since `0d27e28`); tech p4, 5, 7, 8 (both splits and their parents). No clipping, overlap or lost qualifier; KaTeX renders. Main p24's key labels ("Up:", "Across:") keep their pre-existing treatment; this round changed only the "Black bars" text.
- `find-wordy.py`: main no flags. Tech flags only the S11 plot key (§1 bounded exception; renders cleanly). Note and guide prose paragraphs are flagged as usual.

## Plan issues

None new. The wording changes for F01–F05, F07 and F11.3 are meant as precision only; whether any of them changes the argument is slides-review's call. The 11-frame tech substitution in Appendix A item 3 is a shared-surface proposal for the parent.
