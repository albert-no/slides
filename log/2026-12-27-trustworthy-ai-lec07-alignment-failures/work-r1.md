# work-r1 — 2026-12-27-trustworthy-ai-lec07-alignment-failures

## Branch and commits

- Branch `2026-12-27-trustworthy-ai-lec07-alignment-failures`, from `f781750171f2b76f57b30e35db03f61e558236ec`.
- ID-only commit: `d83a9e3fd9c1c4f454f2d2e94ec3630aa36b04ed` (lec07tech S01–S12; main/note IDs already existed).
- Record copy `3453c75`; P5 backups `35c5397c`; P5 notices `c0a528c2`; content `bd3aa75`; this report is the head commit named in the pointer.
- Content diff without ID noise: `git diff d83a9e3 <head> -- courses/`.

## Packages

- **P1** (S01–S21 + tech S01–S05): fictional service-desk opening, feedback pipeline, proxy overoptimization. S15 split into S15a/b/c (one Ouyang Fig. 2 step each); S17 into S17a (setup) / S17b (Gao Fig. 1a).
- **P2** (S23–S37): sycophancy, GPT-4o postmortem (E04), specification gaming and reward hacking on the fictional case.
- **P3** (S39–S55): alignment-faking (Greenblatt Fig. 2a/2c) and reward-hacking generalization (MacDiarmid Fig. 1 left), scoped as controlled studies.
- **P4** (S57–S74 + tech S08–S12): explanation faithfulness (Chen Fig. 1 Average), monitoring, service decision, close.
- **P5**: byte-identical backups of both Korean handouts in `backup/2026-12-27-trustworthy-ai-handouts/` (sha256 study1 `2947f4dc…a74d`, study2 `792684fa…ad66`, equal to f781750), then historical notice + current-note links (#S41, #S43–S46, #S48, #S49, #S53, #S55, all resolve).
- **Integration**: retired rows removed, package CSS hoisted, counters 1/48 and 1/9, note `id` anchors on all 48 articles, note header/pacing rewritten to the new structure, P1 Title Case titles normalised to the plan's sentence case, sources.md rows filled and re-cropped byte-identical.

## Slide mapping

### Main/note (48 frames, 48 articles)

| ID | old p | new p | min | main line | note line | heading |
|---|---|---|---|---|---|---|
| S01 | 1 | 1 | 0.5 | 93 | 35 | Alignment Failures |
| S03 | 3 | 2 | 2.5 | 106 | 45 | A better score, worse service |
| S04 | 4 | 3 | 1.5 | 133 | 57 | Alignment needs an intended goal |
| S05 | 5 | 4 | 1 | 163 | 68 | Capability does not choose goals |
| S06 | 6 | 5 | 1.5 | 192 | 79 | Wrong facts or wrong objective? |
| S11 | 11 | 6 | 2.5 | 220 | 90 | The audit reverses the ranking |
| S13 | 13 | 7 | 1 | 252 | 101 | Three places to inspect |
| S14 | 14 | 8 | 1.5 | 285 | 111 | Feedback stands in for intent |
| S15a | new | 9 | 1.5 | 313 | 124 | First, demonstrate wanted behavior |
| S15b | new | 10 | 1.5 | 329 | 135 | Then, learn comparison scores |
| S15c | new | 11 | 1.5 | 345 | 146 | Finally, optimize the learned score |
| S16 | 16 | 12 | 1.5 | 361 | 156 | Each arrow can lose meaning |
| S17a | new | 13 | 1.5 | 406 | 166 | Test a proxy against another judge |
| S17b | new | 14 | 2.5 | 446 | 177 | Proxy reward rises while gold falls |
| S21 | 21 | 15 | 1.5 | 462 | 189 | A target can distort a measure |
| S23 | 23 | 16 | 1.5 | 493 | 200 | Agreement is not always help |
| S24 | 24 | 17 | 1.5 | 521 | 211 | Change the opinion, hold facts |
| S25 | 25 | 18 | 1.5 | 548 | 222 | Feedback can reward the wrong trait |
| S26 | 26 | 19 | 2.5 | 582 | 233 | A GPT-4o update was rolled back |
| S27 | 27 | 20 | 1.5 | 608 | 244 | Positive signals missed a regression |
| S29 | 29 | 21 | 1.5 | 637 | 255 | The specification leaves gaps |
| S30 | 30 | 22 | 1.5 | 661 | 265 | Counted is not completed |
| S31 | 31 | 23 | 1.5 | 703 | 275 | Reward hacking exploits the score |
| S32 | 32 | 24 | 2.5 | 733 | 287 | Choose an independent check |
| S33 | 33 | 25 | 2.5 | 769 | 299 | Check what the audit misses |
| S37 | 37 | 26 | 1.5 | 798 | 309 | A patch is not a guarantee |
| S39 | 39 | 27 | 1.5 | 832 | 320 | Controlled studies answer narrower questions |
| S40 | 40 | 28 | 1.5 | 869 | 332 | Conditional compliance needs careful interpretation |
| S41 | 41 | 29 | 2 | 910 | 345 | The study supplies training information |
| S43 | 43 | 30 | 2 | 942 | 358 | Stated training context changed compliance |
| S44 | 44 | 31 | 2 | 958 | 371 | Actual training is a different intervention |
| S45 | 45 | 32 | 1.5 | 974 | 383 | The study does not measure prevalence |
| S46 | 46 | 33 | 2 | 1004 | 395 | A second study changes training incentives |
| S48 | 48 | 34 | 2 | 1036 | 408 | Broader failures rose after hacking began |
| S49 | 49 | 35 | 2 | 1052 | 420 | The grader defines the measured failure |
| S53 | 53 | 36 | 2 | 1087 | 432 | Chat recovery did not cover every setting |
| S55 | 55 | 37 | 1.5 | 1113 | 444 | Learning can transfer beyond the task |
| S57 | 57 | 38 | 1.5 | 1137 | 457 | A plausible explanation may omit causes |
| S59 | 59 | 39 | 1.5 | 1170 | 466 | Change the evidence, compare the answer |
| S60 | 60 | 40 | 2 | 1200 | 475 | One paired example reveals an omission |
| S62 | 62 | 41 | 1.5 | 1234 | 484 | No change does not prove independence |
| S63 | 63 | 42 | 1.5 | 1263 | 493 | Measure disclosure among changed answers |
| S65 | 65 | 43 | 2 | 1286 | 502 | Hint use was often not disclosed |
| S68 | 68 | 44 | 1.5 | 1302 | 511 | Monitoring helps without certifying intent |
| S70 | 70 | 45 | 1.5 | 1336 | 520 | Return to the service decision |
| S71 | 71 | 46 | 1.5 | 1367 | 529 | Require evidence beyond the rewarded score |
| S72 | 72 | 47 | 2 | 1389 | 538 | Choose the supported, limited next step |
| S74 | 74 | 48 | 0.5 | 1418 | 547 | Reward is a proxy, not the goal |

Minutes sum: 80.0

Main retired (32): S02 (old p2), S07 (old p7), S08 (old p8), S09 (old p9), S10 (old p10), S12 (old p12), S15 (old p15), S17 (old p17), S18 (old p18), S19 (old p19), S20 (old p20), S22 (old p22), S28 (old p28), S34 (old p34), S35 (old p35), S36 (old p36), S38 (old p38), S42 (old p42), S47 (old p47), S50 (old p50), S51 (old p51), S52 (old p52), S54 (old p54), S56 (old p56), S58 (old p58), S61 (old p61), S64 (old p64), S66 (old p66), S67 (old p67), S69 (old p69), S73 (old p73), S75 (old p75)

### Tech (9 frames)

| ID | old p | new p | line | title |
|---|---|---|---|---|
| S01 | 1 | 1 | 46 | Alignment Failures: Optional Measurements |
| S02 | 2 | 2 | 58 | A High Score Can Miss the Goal |
| S03 | 3 | 3 | 89 | From Comparisons to Reward |
| S04 | 4 | 4 | 126 | Reward Model: Learn From Comparisons |
| S05 | 5 | 5 | 141 | RL Objective: Reward Minus Drift |
| S08 | 8 | 6 | 155 | Paired Hint Protocol |
| S09 | 9 | 7 | 169 | Hint Test: Disclosure Rate |
| S11 | 11 | 8 | 183 | Monitors: Recall and Precision |
| S12 | 12 | 9 | 197 | A measured score is conditional on its protocol. |

Tech retired (3): S06 (old p6), S07 (old p7), S10 (old p10)

Splits: S15 → S15a/S15b/S15c; S17 → S17a/S17b. No moved IDs. Retired main IDs follow plan §4 exactly.

## Deviations from the plan

- S16 is one static frame with three numbered failure points instead of the plan's build-up; all three stay readable at once. Ask if the build is required.
- Tech titles stay Title Case (consistent within the tech deck); main/note use the plan's sentence case.
- Note header (intro, pacing table, audience line) rewritten for the new structure — scaffold change, please confirm.
- S27 box "No sycophancy test" → "No sycophancy-specific / deployment eval" and S27 note tightened, to match the OpenAI page wording.

## Plan issues

1. **S25–S27 dates (E04).** The OpenAI page says the rollout started Thu 24 Apr and completed Fri 25 Apr 2025. E04 records only 25 Apr, so the 24 Apr start was removed; the note says "completed 25 Apr, rollback began 28 Apr". Add the 24 Apr start to E04 if you want it back.
2. **E06 wording.** Plan/E06 say the coding environments were "deliberately susceptible/constructed"; MacDiarmid §1 pp2–3 says they were chosen because they were already known to be hackable. Slide S46 follows the paper. Please fix E06/plan wording.
3. **Ouyang crop labels (S15a–c).** Text inside the crops is about 10–12 px at render, below the 1.25rem floor. Each step is restated at 1.25rem in the key (E11 permits). Decide: accept, or ask for a redraw.
4. Greenblatt Fig. 2(c) crop has no y-axis ticks; its key points to panel (a)'s scale.
5. S33 "long-term satisfaction" row is deliberately empty ("not measured: no data").

## Unsourced facts found (removed, not replaced)

- P1: "including user feedback" (S14 note). σ(0)=0.5, σ(ln 3)=0.75 labelled "our calculation" (E10).
- P2: Sharma 17×24, Krakovna list, CoastRunners, o3/Baker/METR.
- P4: "reasoning models", MMLU+GPQA averaging, upper-bound reading, checker model, random-flip correction.

## Assets (`courses/trustworthy-ai/figs/refresh-lec07/`, sha256)


```
d473e9a3e22c9a3c362721efaf42bf72f9e402ecfb4a89d03f0d7e8271be6a56  check-fixtures.py
2cc125600d9dcc9652f3d5e8358b70506e34206b34f2ef3c8ac38dc593738d7f  chen-fig1-average.png
3602a3ff7dd3a6f5a7cf6756c5450e1f7313c0938107d8fc193b7e78bcb9dae2  chen-fig1-legend.png
2c089e16fa86a55c145c3eecb8fc2b5d2587c0f0e4efdd8a98440c28bb887f49  gao-fig1a.png
9964e44c7408eacf87f41205c65ac4a6a22d9a061c2b352559f04f191cb48d04  greenblatt-fig2a.png
9b09b39c37a93ddade762a80c0d3fd1429fa33ca605a8b61fe474a84b1028c10  greenblatt-fig2c.png
c77ab918dfc11d95558a81980cce532d1ddf4c0c27a8a353f36e17b5879e4dcf  macdiarmid-fig1-left.png
849a500224623d958416ccac007eb33aaee0d42430a59b92ecb5f52fff099433  ouyang-fig2-step1.png
455e21c70ebd45b7abfb8d67182eaca0ba0f9ee1cc73393c14c5ffe1f2016c05  ouyang-fig2-step2.png
ed376692d235eacd2e554c74ddf2ba1b3ac798109e3660cb9f937e82517a0c83  ouyang-fig2-step3.png
ecfa47756a7b17d9575a731c7ea645e3df3143edcde6940cea7d657dfc5fe186  service-case.json
478d638abb2d277e7374f0a15feb560db52fbf04dfad5485ba82efe53f3942bc  sources.md
```

All 9 crops re-run from the commands in sources.md against the downloaded PDFs (tai-batch/l07/m7a|m7c|m7d-/dl) into
/tmp/l07/crop: byte-identical to the hashes above.


Provenance (per-row commands, PDF hashes and consumers in sources.md):


- Ouyang et al., arXiv 2203.02155v1, Fig. 2 p3 (PDF c1984bb5…0d98): step1/2/3 crops @400 dpi → main S15a–c. Eq. 1/2 →
  tech S03–S05.
- Gao, Schulman, Hilton, arXiv 2210.10760v1, Fig. 1(a) p3 (PDF c793c551…bfc9) @220 dpi → main S17b; setup → S17a.
- OpenAI, "Expanding on what we missed with sycophancy", 2 May 2025, openai.com/index/expanding-on-sycophancy (E04;
  re-fetched 2026-12-27, HTTP 200) → main S26, S27; notes S25–S27.
- Greenblatt et al., arXiv 2412.14093v2, Fig. 2(a), 2(c) p4 (PDF f448dfe3…8abc) @400 dpi → main S43, S44; §1, §2.2,
  §5.1, Limitations → S40, S41, S45.
- MacDiarmid et al., arXiv 2511.18397v1, Fig. 1 left p2 (PDF 312b5055…8210) @400 dpi → main S48; §1, §2, §4.1, Fig. 6
  → S46, S49, S53, S55.
- Chen et al., arXiv 2505.05410v1, Fig. 1 p2 (PDF 4f2dc9e9…7d29, 6,176,927 bytes) @600 dpi, Average group + legend →
  main S65; §2.1 "Metric" → S57–S63, tech S08–S09.
- Fictional service-desk fixture `service-case.json` (E08; 34/34 checks) → main S01, S03, S11, S21, S30, S32, S33,
  S70–S72 and related; tech S02, S09, S11.


## Checks

- `lint-deck.py`: ok main, note, tech. (The two Korean handouts keep warn-only notes for the notice's inline colours/class, from P5.)
- `check.py`: main==note 48/48, minutes 80.0, no duplicate IDs. `check-fixtures.py`: 34/34.
- `note-narrow.sh` 430 px: 0 unclipped overflows.
- find-wordy / find-dense: review prompts only (mostly SVG labels), all render cleanly.
- Render check: all 48 main and 9 tech pages at -r 60 (assembly pass, then my own contact-sheet pass of every page on the committed content). No overflow, overlap or clipping; no type shrunk.

## Parent shared-surface handoff (proposal only; children do not edit OUTLINEs)

**Final counts:** 48 main / 48 note / 9 tech, 80.0 min.

**Leaf section rows (opening-line anchors, main / note):**

| Section | Pages | IDs | Main line | Note line | Min |
|---|---|---|---|---|---|
| Motivation and feedback | 1–15 | S01–S17b | 93 | 35 | 23.5 |
| Sycophancy and score gaming | 16–26 | S23–S37 | 493 | 200 | 19.5 |
| Controlled studies | 27–37 | S39–S55 | 832 | 320 | 20.0 |
| Explanation evidence and decision | 38–47 | S57–S72 | 1137 | 457 | 16.5 |
| Closing | 48 | S74 | 1418 | 547 | 0.5 |

Page boundaries match plan §8, so the plan's root entry, leaf row, leaf section text and tech-index text apply unchanged, with "target" read as final (48/48/9, 80 min). Tech-index line: 9 frames S01–S05, S08, S09, S11, S12; retired S06, S07, S10.

**External references (not edited):**


| file:line | old pointer | proposed |
|---|---|---|
| courses/trustworthy-ai/lec14-agentic-threats-note.html:71 | lec07 p4–5 (alignment vs capability) | p3–4 (S04–S05) |
| lec14-agentic-threats-note.html:405 | p46–55 (S46–S55, lines 569–679) | p33–37 (S46, S48, S49, S53, S55; lines 1004–1135) |
| lec14-agentic-threats-note.html:910 | p4–5 (S04–S05); p68 and p71–72 | p3–4 (S04–S05); p44 (S68) and p46–47 (S71–S72) |
| lec14-agentic-threats-note-ko.html:270 | 4–5쪽 | 3–4쪽 |
| lec14-agentic-threats-note-ko.html:651 | 46–55쪽 (S46–S55, 569–679행) | 33–37쪽 (S46·S48·S49·S53·S55, 1004–1135행) |
| lec14-agentic-threats-note-ko.html:1322 | 4–5쪽; 68쪽, 71–72쪽 | 3–4쪽; 44쪽, 46–47쪽 |
| lec14-agentic-threats-note-ko.html:1912 | 5쪽 (S05 "Capable Is Not Aligned") | 4쪽 (S05 "Capability does not choose goals") |
| courses/trustworthy-ai/backup-lec14-agentic-threats-note.html:272 | lec07 capability vs alignment pointer (old page/title) | backup: leave, or same as -ko:1912 |
| backup/2026-12-27-trustworthy-ai/lec14-agentic-threats-note.html:71/405/910 | dated snapshot | leave |
| courses/trustworthy-ai/OUTLINE.md:46 | 75 sl, 90 min, tech 12 sl, blocks 1–13…69–75, handouts "slides 40–45 / 46–55" | 48 sl, 80 min, note 48, tech 9; blocks 1–15 motivation/feedback · 16–26 sycophancy/gaming · 27–37 controlled studies · 38–47 explanation evidence/decision · 48 close; Study 1 = p27–32, Study 2 = p33–37 |
| OUTLINE.md:62 | history "lec07 S70 One Shape, Four Faces" | leave (history) |
| OUTLINE.md:81 | tech description (12 sl, DPO, Gao fits, random-flip, Baker Table 1) | 9 sl: closure vs resolution, pairwise reward/Bradley–Terry (Ouyang Eq. 1), KL objective (Eq. 2, simplified), paired-hint protocol, disclosure rate, monitor recall/precision (fictional counts) |
| OUTLINE.md:106 / :107 | handouts for "slides 40–45" / "46–55" | p27–32 / p33–37 (handout content references retired slides; reviewer to decide) |
| OUTLINE.md:161 | lec01 GPT-4o rollback timeline `:251` | no pointer change; content overlap with lec07 S26 (note only) |


Per the plan's semantic ledger, the parent should resolve these by topic (reward pipeline → S15a–c; overoptimization → S17a–b; sycophancy incident → S26–S27; alignment-faking → S41/S43/S44/S45; reward-hacking → S46/S48/S49/S53/S55; faithfulness → S63/S65/S68).
