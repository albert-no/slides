# Work report: round 1

job: 2026-12-27-trustworthy-ai-lec02-privacy · plan: plan-v3.md

## Branch and commits

Branch `2026-12-27-trustworthy-ai-lec02-privacy`, started from baseline `831222472a93aeaa8d46bee4ca6206fda6c49b3f`.

| Commit | Content |
|---|---|
| `e295853` | ID-only. Adds `data-slide-id` S01–S23 to the 23 frames of `lec02tech.html`; nothing else changes. The main deck and the note already had IDs S01–S69. |
| `b6f1c5e` | Copies job.md, requests.md, evidence.md, plan-v1.md, plan-v2.md and plan-v3.md unchanged. |
| `111ed9e` | Content: main deck, note, tech supplement, `demos/rr-recovery/`, `figs/lec02-privacy/`, course and root OUTLINE. |
| next commit | This report and the refreshed job.md. The pointer gives its SHA. |

Paths changed by `111ed9e`: `OUTLINE.md`, `courses/trustworthy-ai/OUTLINE.md`, `lec02-privacy-dp.html`, `lec02-privacy-dp-note.html`, `lec02tech.html`, plus the new folders `demos/rr-recovery/` and `figs/lec02-privacy/`. `git diff --stat 8312224` is empty for `backup/`, `reference/`, `scripts/` and `demos/rr-simulator.html`. No other lecture was edited.

## Packages

P1 motivation (S01–S21), P2 randomized response and demos (S44a–S41), P3 what DP promises (S25–S40), P4 deployment and training (S22–S59), P5 evidence and figures (S60a–S62b), and P6 tech supplement. Each package was run by one subagent in its own scratch folder with a unique CSS prefix (`.p1-` to `.p5-`). I wrote S69 and the shared head, then assembled, integrated and checked the deck.

## Count and time

57 frames, 80.0 min. These are the note's Message minutes.

| Block | Pages | IDs | Minutes |
|---|---|---|---|
| A Motivation | 1–8 | S01 S05a S05b S07a S07b S12 S14 S21 | 8 |
| B Randomized response | 9–24 | S44a S44b S45a S45b S45c S73 S74 S46a S46b S46c S46d S75 S47a S76 S47b S41 | 24 (includes the three 3-min demos at p15, p20, p22) |
| C What DP promises | 25–36 | S25 S26a S26b S38a S38b S33a S33b S36 S70 S71 S37 S40 | 16 |
| D Deployment and training | 37–46 | S22 S72a S72b S49 S43 S52 S54a S54b S54c S59 | 15 |
| E Evidence | 47–56 | S60a S60b S60c S60d S56a S56b S61a S61b S62a S62b | 16 |
| Close | 57 | S69 | 1 |

## Main ID map

The plan §8 ledger is implemented exactly. A script compared all 49 "ID / page" targets in the ledger with the final deck and found 0 mismatches. In summary:

- **Kept or split, in baseline order:**
  - S01 p1; S05 → S05a p2, S05b p3; S07 → S07a p4, S07b p5; S12 p6; S14 p7; S21 p8; S22 p37; S25 p25; S26 → S26a p26, S26b p27.
  - S33 → S33a p30, S33b p31; S36 p32; S37 p35; S38 → S38a p28, S38b p29; S40 p36; S41 p24; S43 p41; S44 → S44a p9, S44b p10; S45 → S45a–c p11–13.
  - S46 → S46a–d p16–19; S47 → S47a p21, S47b p23; S49 p40; S52 p42; S54 → S54a–c p43–45; S56 → S56a p51, S56b p52; S59 p46.
  - S60 → S60a–d p47–50; S61 → S61a p53, S61b p54; S62 → S62a p55, S62b p56; S69 p57.
- **New IDs:** S70 p33, S71 p34, S72a p38, S72b p39, S73 p14, S74 p15, S75 p20, S76 p22.
- **Retired, with destinations as in the §8 ledger:** S02–S04, S06, S08–S11, S13, S15–S20, S23, S24, S27–S32, S34, S35, S39, S42, S48, S50, S51, S53, S55, S57, S58, S63–S68. Note destinations as reported by the packages and spot-checked in the note:
  - S06 → S07a/b; S27 → S33a; S28 → S40 (qualified, no "future-proof"); S30 → S38a; S31 → S38b, S36.
  - S32, S34 → S36; S48, S50 → S43 and tech; S53 → S52; S55 → S54a/b; S57 → S47b, S56b; S64 → S22; S66 → S46d (old simulator, optional).
  - Also: group privacy kε → S70; add/remove vs replace → S26b.

## Tech map

22 frames: S01 p1, S02 p2, S04 p3, S05 p4, S06 p5, S07 p6, S08 p7, S09 p8, S11 p9, S12 p10, S13 p11, S14 p12, S15a p13, S15b p14, S16a p15, S16b p16, S18a p17, S18b p18, S19 p19, S20 p20, S21 p21, S23 p22. S03, S10, S17 and S22 are retired and their IDs are not reused. S16a/b is the plan's split. **S15a/b and S18a/b are my own readability splits**: neither fitted on one frame without smaller type. The content is unchanged.

## Deviations (my authority)

- The S15 and S18 tech splits above.
- The main S01 subtitle ("What a model leaks, and a math definition of 'private'") was dropped, so the title slide matches L01's structural title.
- `demos/rr-recovery/rr-plot.js` and `rr-pages.css` are not in the E21 asset list. The live pages and the generated static figure share them.
- Main S36: the KaTeX underbrace labels rendered below the 1.25rem label floor (DESIGN_SYSTEM §1). I replaced them with a key line under the formula: "$e^{\varepsilon}$: ratio bound · $\delta$: additive slack". The same fix was applied to tech S08.
- Tech S15a: the "1/4" labels moved off the lines. Tech S09, S15a and S16b: math-block padding reduced so the bottom lines clear the cite.
- Raw estimates are deliberately not clipped: an observed 90% gives 130% (S75 and Demo 2 say so).

## Plan issues (for slides-review)

1. **"Genmoji fragments" (S61a).** E08's article does not use this wording; it says "prompts and prompt patterns". The slide says "prompts".
2. **"Fixed δ / confidence" (S62a).** NIST §2.7 gives no such specifics. The slide says "unless its conditions are stated", plus the source's point that average-case results can understate risk to unusual records.
3. **VaultGemma crop (S60d, E19 "preserving all data and labels").** All bars, the legend, the y label and ticks, and the model labels are kept. The chart title "Total Memorization Rate", the x-axis title "Model" and the caption are cropped out so the plot can be larger. The external key and the cite line cover them. If "labels" is meant to include the titles, this needs a ruling.
4. **Apple crop (S61a).** A few pixels of an arrowhead from the omitted panel show at the top centre. Cropping lower would cut the card's rounded top. Nothing was repainted.

## Unsourced or flagged items

- S61a Genmoji gloss ("custom emoji a user requests with a typed prompt") paraphrases the article; the article gives no formal definition.
- S61a "noise added": the Genmoji section does not say this. The synthetic-data section says the same systems "determine the appropriate amount of noise".
- S61b note: "repeated curation needs combined accounting" is labelled as the lecture's own reading.
- S60a "from the first training step" rests on the report's "from its inception". The word "largest" was left out, as the plan requires.
- Tech S21 uses "PLD" without expanding it; no source in evidence.md gives the expansion, so I did not add it.
- Tech S16a (general $q$) has no cite line. The formulas are elementary algebra from the shared notation; no evidence locator was assigned.
- S38a note: "deterministic releases tell neighbors apart" is labelled as intuition, not a sourced theorem.
- S72b note: trusting device software, randomness and transport metadata rests on E02's "other disclosures remain relevant", not a direct NIST locator.
- Illustrative numbers are labelled on the slide and in the note: S41 grid (14 of 20), S49 (25 h entry, 10 h cap), S75 inputs, S47a runs (seed 20261227), S47b sketch ("not to scale").
- Left out for lack of evidence: S24 history citations, the δ ≪ 1/n heuristic, product ε values, advanced composition, any ε for Apple's workflows, and any blanket central-vs-local accuracy claim.

## Sources and figures

- `figs/lec02-privacy/SOURCES.md` records each asset's URL, locator, fetch date and crop command.
  - `vaultgemma-figure1.png`: arXiv 2510.15001v1 §8 Figure 1, p. 6, rendered at 300 dpi and cropped.
  - `apple-figure1.jpg`: unmodified download; shown full-size in the note.
  - `apple-aggregate-crop.png`: frame-only crop of `apple-figure1.jpg`.
  - `boolq-comparison.svg`: Table 2 values 62.04 and 68.75; regenerate with `python3 generate-utility.py`; `--check` passes.
- `demos/rr-recovery/`:
  - `node verify-math.js`: 66 passed, 0 failed.
  - `node generate-figures.js`: re-run output is byte-identical.
  - Each demo returns to slide 15, 20 or 22; the back link resolves.
- Every note link comes from evidence.md. The plan is not cited.

## Checks

- `lint-deck.py`: ok on the main deck, note and tech. `find-wordy.py` on the main deck: no flags.
- `outline-lint.py`: 0 stale or missing pointers. The 5 warnings are ambiguous basenames in the infotheory and privacy OUTLINEs, outside this job.
- `check.py`, a scratch tool: main and note ID order equals the plan; 57 = 57. Every h2 equals its slide title except S01, where the only difference is the `<br>` in the title. The minutes total 80.0. No duplicate IDs.
- Renders at `-r 60`:
  - I read all 57 main pages and all 22 tech pages, then re-rendered and read every page I changed: main p32; tech p4, p7, p8, p13, p16.
  - Known tight spot: on p54 the main line sits close to the cite, but there is no overlap.
- The note at 430 px has 0 unclipped horizontal overflows.
- Demos: I took static Chromium screenshots of all three pages at 1280×900 and 390×1400, and all render cleanly. The P2 worker tested the interactions; I did not repeat those tests.
- No `_preview*` files remain. `audit-plan/` was not copied.

## OUTLINE

- Course OUTLINE:
  - Header pacing now lists L02 as revised and records the in-session demo exception.
  - The Wk 2 index row and the `lec02tech` row are rewritten. The note-structure sentences (index and lec01 section) are updated.
  - New `## lec02-privacy-dp.html` section with blocks, line pointers, demos, figures with their regeneration commands, key citations, note, tech, and history with retired IDs.
- Root OUTLINE:
  - The trustworthy-ai summary line marks L02 as revised.
  - The three L02 lookup rows are re-pointed: (ε,δ) `:1047`; randomized response `:523` plus demos, replacing the retired heights example; DP-SGD `:1433`.

## Incoming references (report only, not edited)

- `lec14-agentic-threats-note.html:358` and `-note-ko.html:607` cite lec02 p61 (old S61). The new targets are S61a p53 and S61b p54. Deferred to the L14 child.
- `DESIGN_SYSTEM.md:140,141,148,153,310` cite lec02 and lec02tech as size or exemplar references; their counts were already stale before this job. This is a global doc and out of scope.
- `lec03-mia-note.html:56–62`: generic "Lecture 2" topic mentions, still true. No action.
- `backup-governance-note.html:72,760`: "DP lower bounds in the Lecture 2 companion notes" was already unsupported at the baseline. Backup deck; report only.
