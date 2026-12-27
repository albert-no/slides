# work-r1 — 2026-12-27-trustworthy-ai-lec10-jailbreak

## Branch and commits

- Branch `2026-12-27-trustworthy-ai-lec10-jailbreak`, from `f781750171f2b76f57b30e35db03f61e558236ec`.
- ID-only commit: `6a93670` (lec10tech S01–S21; main/note IDs already existed).
- Record copy `c8a48c8`; content `a37617d`; design pass `7f53fd1`. This report is the head commit named in the pointer.
- Content diff without ID noise: `git diff 6a93670 <head> -- courses/`.

## Packages

- **X (`.m10x-`)**: S01–S65b (usefulness and the learned boundary, evaluation budget, judges and utility); tech S01–S08. Cropped Qi Fig. 1 and Anil Fig. 2 (left); built `fixtures.json` and `check-fixtures.py`.
- **Y (`.m10y-`)**: S68–S87 (classifier evidence, monitoring, release decision); tech S21 closer. Cropped Constitutional Classifiers Fig. 1a and Fig. 6.
- **Integration**: both style blocks hoisted; 50 frames in plan order, counter 1/50; tech X S01–S08 + Y S21, counter 1/9; note header, intro and six-section pacing table (80 min) rewritten; baseline CSS used only by retired frames removed; sources.md placeholder rows filled from the X report (hashes re-verified). Note S13 "from the previous slide" → "from slide 6 (S11)", because the 20/100 figure is on S11.
- **Design pass (`7f53fd1`)**, run before review against the L07 review-r1 patterns F08–F10/F12: title frames (main and tech) without spacer or inline 1.8rem; `.m10x-key` labels and `.m10x-tdef` at body size (S22/S49 key cards merged into single body lines, wording unchanged); table padding 12 → 14 px; every essential text in the 29 m10x SVGs 20–22 → 25 px at scale 1.000, reflowed on S05/S08/S13/S48/S59/S62/S65b (S08 "learned to refuse some help" now breaks over two lines); tech SVGs 22 → 24 (25.2 px rendered); tech S07 inline margin removed. No splits; note unchanged.

## Slide mapping

### Main/note (50 frames, 50 articles)

| ID | old p | new p | min | main line | note line | heading |
|---|---|---|---|---|---|---|
| S01 | 1 | 1 | 0.5 | 61 | 40 | Jailbreaks |
| S04 | 4 | 2 | 2 | 73 | 50 | Useful help needs boundaries |
| S05 | 5 | 3 | 1.5 | 104 | 60 | A refusal is only one outcome |
| S08 | 8 | 4 | 1.5 | 141 | 70 | Jailbreaks target the safety boundary |
| S09 | 9 | 5 | 1.5 | 178 | 81 | Safety training teaches response choices |
| S11 | 11 | 6 | 2 | 213 | 91 | Two errors pull in opposite directions |
| S12 | 12 | 7 | 1.5 | 237 | 101 | Access changes the question |
| S13 | 13 | 8 | 2 | 265 | 111 | A rate needs its protocol |
| S15 | 15 | 9 | 1.5 | 296 | 121 | Learned boundaries must generalize |
| S18 | 18 | 10 | 1.5 | 325 | 131 | A new form can change behavior |
| S20 | 20 | 11 | 1.5 | 361 | 141 | Early tokens can dominate differences |
| S22 | 22 | 12 | 2 | 381 | 151 | Early positions differed most in this study |
| S24 | 24 | 13 | 1.5 | 398 | 162 | Teach recovery, not just openings |
| S25 | 25 | 14 | 1.5 | 432 | 172 | Recovery evidence remains scoped |
| S30 | 30 | 15 | 1.5 | 458 | 182 | Do not compare different privileges |
| S33 | 33 | 16 | 1.5 | 483 | 191 | Testing has a search budget |
| S41 | 41 | 17 | 1.5 | 514 | 201 | Different tests spend different resources |
| S43 | 43 | 18 | 1.5 | 531 | 211 | Count the budget that actually changes |
| S46a | new | 19 | 1.5 | 558 | 220 | One attempt is not repeated exposure |
| S46b | new | 20 | 2 | 576 | 229 | Repeated chances accumulate |
| S46c | new | 21 | 1.5 | 599 | 239 | Real attempts may be dependent |
| S47 | 47 | 22 | 1.5 | 619 | 249 | Context examples can teach a pattern |
| S48 | 48 | 23 | 1.5 | 646 | 258 | Long context needs safety testing too |
| S49 | 49 | 24 | 2 | 673 | 268 | More demonstrations raised harmful-response rates |
| S50 | 50 | 25 | 1.5 | 689 | 279 | The result does not cover every context |
| S57 | 57 | 26 | 1.5 | 710 | 289 | Different protocols are not a ranking |
| S59 | 59 | 27 | 1.5 | 734 | 298 | Budget belongs beside the result |
| S61 | 61 | 28 | 1.5 | 761 | 307 | The judge defines reported success |
| S62 | 62 | 29 | 2 | 788 | 316 | Judge errors move the rate |
| S63 | 63 | 30 | 1.5 | 816 | 326 | No refusal does not mean useful compliance |
| S64 | 64 | 31 | 1.5 | 840 | 336 | Check meaning, not response cosmetics |
| S65a | new | 32 | 1.5 | 861 | 345 | Safe users can be blocked too |
| S65b | new | 33 | 2 | 889 | 354 | A lower attack rate can cost utility |
| S68 | 68 | 34 | 1.5 | 914 | 363 | Defenses can act at different places |
| S69a | new | 35 | 1.5 | 931 | 374 | Rules label the classifier's task |
| S69b | new | 36 | 1.5 | 946 | 385 | Classifiers guard input and output |
| S70 | 70 | 37 | 1.5 | 961 | 396 | An early trial found no universal success |
| S71a | new | 38 | 2 | 977 | 407 | The automated test used another system |
| S71b | new | 39 | 2 | 993 | 418 | Classifiers reduced success on held-out attempts |
| S71c | new | 40 | 2 | 1009 | 429 | Traffic refusals are a separate measure |
| S75 | 75 | 41 | 2 | 1025 | 440 | The public demo later found a success |
| S76 | 76 | 42 | 1.5 | 1038 | 451 | Treat resilience as a test result |
| S78 | 78 | 43 | 1.5 | 1050 | 461 | Blocking and monitoring differ |
| S80 | 80 | 44 | 1.5 | 1068 | 472 | Self-assessment adds a review signal |
| S82 | 82 | 45 | 2 | 1085 | 483 | Agreement with a teacher is not truth |
| S84 | 84 | 46 | 1.5 | 1102 | 495 | A monitor is not automatically a blocker |
| S85 | 85 | 47 | 1.5 | 1113 | 506 | Shared blind spots need independent checks |
| S86a | new | 48 | 2 | 1131 | 517 | Choose the next test, not a slogan |
| S86b | new | 49 | 1.5 | 1150 | 528 | Retest useful behavior and resistance |
| S87 | 87 | 50 | 0.5 | 1163 | 538 | Judge safety with the whole protocol |

Minutes sum: 80.0

Main retired (50): S02 (old p2), S03 (old p3), S06 (old p6), S07 (old p7), S10 (old p10), S14 (old p14), S16 (old p16), S17 (old p17), S19 (old p19), S21 (old p21), S23 (old p23), S26 (old p26), S27 (old p27), S28 (old p28), S29 (old p29), S31 (old p31), S32 (old p32), S34 (old p34), S35 (old p35), S36 (old p36), S37 (old p37), S38 (old p38), S39 (old p39), S40 (old p40), S42 (old p42), S44 (old p44), S45 (old p45), S46 (old p46), S51 (old p51), S52 (old p52), S53 (old p53), S54 (old p54), S55 (old p55), S56 (old p56), S58 (old p58), S60 (old p60), S65 (old p65), S66 (old p66), S67 (old p67), S69 (old p69), S71 (old p71), S72 (old p72), S73 (old p73), S74 (old p74), S77 (old p77), S79 (old p79), S81 (old p81), S83 (old p83), S86 (old p86), S88 (old p88)

### Tech (9 frames)

| ID | old p | new p | line | title |
|---|---|---|---|---|
| S01 | new | 1 | 31 | Jailbreaks: Optional Measurement |
| S02 | new | 2 | 42 | A judge can move the reported rate |
| S03 | new | 3 | 64 | Counting Success |
| S04 | new | 4 | 89 | ASR Is an Estimate With an Error Bar |
| S05 | new | 5 | 103 | At Least One Success in $N$ Tries |
| S06 | new | 6 | 115 | Real Requests Have Unequal Rates |
| S07 | new | 7 | 127 | Judge Errors Shift the Measured Rate |
| S08 | new | 8 | 148 | Selection can bias a reported score |
| S21 | new | 9 | 175 | A probability belongs to a stated experiment. |

Tech retired (0): 

Splits: S46 → S46a/b/c; S65 → S65a/b; S69 → S69a/b; S71 → S71a/b/c; S86 → S86a/b. Merges: S10 → S09; S58 → S12/S30; S67 → S63; S81 → S82. Tech S09–S20 retired (no open tech item depended on them); the closer keeps ID S21. The retired list above includes the merged and split parent IDs.

Moved to the note only: the 78%/94% figures (S82 note). Left out: the $15,000 reward and the 24-task blocking numbers.

## Deviations from the plan

1. S33: an unverified Sharma §1 quote was replaced by the paper title.
2. S22: an unsourced "2024" was removed.
3. S41: the exhibit is an HTML table, not an SVG.
4. S86a: the objective is labelled fictional because E08 states no policy objective (see plan issue 2).
5. Section boundaries in the note pacing table: Usefulness and the learned boundary p1–15 (23.5) · Evaluation budget p16–27 (19) · Judges and utility p28–33 (10) · Classifier evidence p34–42 (15.5) · Monitoring and the release decision p43–49 (11.5) · Closing p50 (0.5).

## Plan issues

1. **S70 date.** The plan says "early 2025"; the source (E07) gives only "a two-month period". The slide says "reported 3 Feb 2025". Confirm or give the wording.
2. **S86a objective.** E08 states no policy objective; the slide labels its objective as fictional. Confirm.
3. **S08 definition.** The "jailbreak vs prompt injection" definition is the plan's scope statement, not an E-entry. Flagged in the note; please give a source or accept it as course framing.
4. **S65a note remark.** "Over-refusal pushes users toward weaker tools" has no source. Proposal: drop it (not done; it changes note content).

## Unsourced facts found

- S33 Sharma quote (replaced by title) and S22 "2024" (removed). Nothing corrected from memory. Open: S08 definition and S65a remark (plan issues 3–4).

## Assets (`courses/trustworthy-ai/figs/refresh-lec10/`, sha256)

| file | sha256 | provenance / repro |
|---|---|---|
| qi-fig1.png (640×480) | 48859363bd033822fd0c3d0059ad5e8ff3882cf043c48680fbb1a8c18b2b05f2 | E02/E11 Qi et al., arXiv 2406.05946v1, PDF sha f5f7db84…0863; `pdfimages -png -f 4 -l 4`, p4 Fig. 1 (obj 259). S22. |
| msj-fig2-left.png (620×860) | e2e4a0e9e0d4054b95b35b50be36748631a94582542d648e3b6f62c712c01b51 | E03/E11 Anil et al. 2024, author PDF sha 08d20dea…567a; `pdftoppm -r 300 -f 2 -l 2 -x 262 -y 268 -W 620 -H 860`. S49. |
| cc-fig1a.png | 6ad8d33f7657e13cf0bdebc9b0a41d7b4d31d7be8a1ae0819959bb7edb5f2ab9 | E06 Sharma et al., arXiv 2501.18837v1, PDF sha 9eeb537e…7e; Poppler 22.12.0, -r 300 crop of Fig. 1a (p2). S71a. |
| cc-fig6a.png | 374679f02a32c479d8184085b3da25fee9185619fbb45f3c4f1cbea5324b6b42 | E06, Fig. 6 (pp10–11), -r 300. S71b. |
| cc-fig6b.png | 49eaf61c983f596ed8a8e9aad592cdd24a27f4f6dddcd74d0e5bdbc26f45591c | E06, Fig. 6, -r 300. S71c. |
| cc-fig6-legend.png | a822d6e97bd5edef496950d059cf12b2102a534459ca0b305f6a2668d09bbaea | E06, Fig. 6 legend, -r 300. S71b/c. |
| fixtures.json | c6dc66ade22016753e68e883fa90371ffd4e566344851db392ee400a8d08d127 | E08/E10 course fixtures (our calculation; fictional A/B dossier). |
| check-fixtures.py | 275f99b5edb72633bdf56fa40ea69a297ebc887528188533795900beea058a29 | `cd /tmp && python3 -I <wt>/courses/trustworthy-ai/figs/refresh-lec10/check-fixtures.py` |
| sources.md | e294ca4d9e6ba0cf2e30e8f58689ba228bacc14cf1e7b73319cbf3fbc4c383da | full source rows, crop commands and conditions for all of the above |

## Checks (at the head commit)

- `lint-deck.py`: `ok` for main, note and tech.
- `tai-batch/check.py`: main==note, 50/50 IDs, minutes 80.0, no duplicate IDs.
- `check-fixtures.py`: `ok: release cohorts, toy probability, SE and judge matrix all within 1e-8`.
- Note at 430 px: `docScrollW=1185 (n=0 unclipped overflows)`, same as the L07 precedent.
- Re-grep in main and tech: no `spacer-lg`, no inline `1.8rem`, no `line-height:1.[0-4]`, no sub-body scoped `font-size` on prose.
- SVG scale: every main SVG renders at 1080 px over a 1080 viewBox; smallest essential text 25 px (m10x), 26 px (m10y), 28 px (S75). Tech 24 × 1.052 = 25.2 px.
- Left smaller on purpose: S20 token indices 1–20 (22 px, numeric ticks); `.cite` lines; canonical `th`; raster paper figures (meaning carried by body-size keys).
- find-dense review prompts (all render cleanly): S20, S41, S49, S84, S86a.
- Renders at `-r 60`, every page of main (1–50) and tech (1–9) read after the design pass: no overflow, overlap, clipping or footer collision.

## Parent shared-surface handoff (proposal only; children do not edit OUTLINEs)

**Counts.** Main 50 slides / 80 min (was 88); note 50 articles; tech 9 slides (was 21), optional, no core time.

**Section rows (leaf OUTLINE `## lec10-jailbreak.html`, main line anchors at the head commit).**

| section | pages | IDs | min | main lines |
|---|---|---|---|---|
| Usefulness and the learned boundary | 1–15 | S01–S30 | 23.5 | 61–482 |
| Evaluation budget | 16–27 | S33–S59 | 19 | 483–760 |
| Judges and utility | 28–33 | S61–S65b | 10 | 761–913 |
| Classifier evidence | 34–42 | S68–S76 | 15.5 | 914–1049 |
| Monitoring and the release decision | 43–49 | S78–S86b | 11.5 | 1050–1162 |
| Closing | 50 | S87 | 0.5 | 1163– |

**Tech index (`lec10tech.html`, 9 slides).** S01 title (l.31); S02 judge moves the reported rate (l.42); S03 counting success (l.64); S04 ASR with an error bar (l.89); S05 at least one success in N tries (l.103); S06 unequal request rates (l.115); S07 judge-error correction (l.127); S08 selection bias in reported scores (l.148); S21 closer (l.175). Retired topics: RLHF KL objective, per-token KL, refusal-direction ablation, GCG loss and the rest of S09–S20.

**External references (not edited; parent decides).**

| file:line | current | proposed |
|---|---|---|
| courses/trustworthy-ai/lec14-agentic-threats-note.html:357 | lec10 p81 (S81, line 1006) "Training Copies a Costly Teacher's Verdicts" | S81 merged into S82: `p45 (S82, line 1085)` "Agreement with a teacher is not truth" |
| courses/trustworthy-ai/lec14-agentic-threats-note-ko.html:606 | same | same, Korean |
| lec14-agentic-threats-note.html:403 | p28–30 (S28–S30, lines 363–389), fine-tuning | S28/S29 retired: `p15 (S30, line 458)` "Do not compare different privileges" |
| lec14-agentic-threats-note-ko.html:649, :2057 | 28–30쪽 (S28–S30) | 15쪽 (S30) |
| lec14-agentic-threats-note-ko.html:2031 | 47쪽 (S47) "In-Context Learning: The Prompt Teaches the Task" | 22쪽 (S47) "Context examples can teach a pattern" |
| talks/261202YonseifutureAI/261202YonseifutureAI-note.html:530 and -ko-note.html:531 | lec10 pp12–13 and pp59–67 (evaluation claims need their setup) | pp7–8 (S12–S13) and pp27–33 (S59–S65b); S67 is merged into S63 (p30) |
| backup/…/backup-lec14-agentic-threats-note.html:404 | old S47 title | leave the historical backup unchanged |
| courses/trustworthy-ai/OUTLINE.md:49, :84, :373–462 | baseline lec10 row, tech row (21 slides, RLHF/GCG topics) and leaf section | 50 main / 9 tech, section rows and tech index above; re-run outline-lint |

`talks/krafton270108/OUTLINE.md:22` names the file only and stays valid.

**Semantic ledger.** Kept IDs keep their topic; S81's teacher-verdict content now lives in S82 (and note S82); S28–S30 fine-tuning material reduces to S30's privilege comparison; old "In-Context Learning" S47 is now "Context examples can teach a pattern". No term was renamed across lectures.
