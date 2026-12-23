# work-r1 — 2026-12-23-privacy-w04-w06 (folder 2, W4–W6)

**Branch** `2026-12-23-privacy-w04-w06`, started at baseline `5fa47e3`. **Report head**: the commit that adds this file; its SHA is in the pointer message. No PR is open, nothing is merged and nothing outside folder 2 was built. Folders 3–6 are held.

## Commits

| SHA | Purpose |
|---|---|
| `33ba875` | Copied the job files (`job.md`, `plan-v1.md`, `requests.md`, `evidence.md`) unchanged into `log/2026-12-23-privacy-w04-w06/` |
| `a70cf8e` | Leaf `OUTLINE.md` stub registering the six planned decks; refreshed `job.md` copy |
| `66ed854` | Draft: six decks, six paired notes and seven check/figure scripts from packages P1–P6, with no slide IDs |
| `7dfcf89` | ID-only. Adds `data-slide-id` to 246 slides and 246 note articles. It changes nothing else: the removed lines equal the added lines once the attribute is stripped |
| `68f23d9` | Checks `w5p_check.py` and `w6p_check.py` now assert deck = note = comment ID sequences instead of asserting that no IDs exist |
| `7862fec` | Render-audit fixes (details under "Render coverage") |
| `e1af30b` | P7 outlines: full leaf; lecture, course and root outlines |
| (report head) | This `work-r1.md` and the refreshed `job.md` copy |

The deck pages, IDs and section budgets were the same before and after `7862fec`: no slide was split, merged or renamed.

## Packages

| Package | Files | Built by | Package commit (merged into `66ed854`) |
|---|---|---|---|
| P1 | `w04-approximate-dp` + note, `checks/w4l_check.py` | worker, worktree `pw2-p1` | `e20a7fd` |
| P2 | `w04-problems` + note, `checks/w4p_check.py` | worker, `pw2-p2` | `86cd069` |
| P3 | `w05-renyi-accounting` + note, `checks/w5l_check.py` | worker, `pw2-p3` | `9bcc7d1` |
| P4 | `w05-problems` + note, `checks/w5p_check.py` | worker, `pw2-p4` | `c0ade3a` |
| P5 | `w06-dp-sgd` + note, `checks/w6l_check.py` | worker, `pw2-p5` | `e4fa065` |
| P6 | `w06-problems` + note, `checks/w6p_check.py`, `checks/w6p_fig.py` | worker, `pw2-p6` | `3d41579` |
| P7 | outlines, Contents/divider reconciliation, final checks | slides (integrator) | `7862fec`, `e1af30b` |

All decks and notes are in `courses/privacy/lectures/02-private-learning/`. Scoped CSS prefixes are `w4l- w4p- w5l- w5p- w6l- w6p-`.

## Final counts

| Deck | Pages | Note articles | Plan target | Time |
|---|---|---|---|---|
| `w04-approximate-dp` | 52 | 52 | 47 | 120 |
| `w04-problems` | 27 | 27 | 25 | 60 |
| `w05-renyi-accounting` | 54 | 54 | 49 | 120 |
| `w05-problems` | 29 | 29 | 28 | 60 |
| `w06-dp-sgd` | 57 | 57 | 49 | 120 |
| `w06-problems` | 27 | 27 | 22 | 60 |
| **Total** | **246** (163 lecture + 83 problem) | **246** | 220 | 540 |

The pages exceed the targets because of splits that keep the type size: Recall cards, proof steps, and worked examples that would not fit the element budget otherwise. Each split keeps its plan ID on the first page and adds a suffix. Section time is unchanged.

## Section budgets (exact; from the note `pace` lines)

| Deck | Sections (min) | Total |
|---|---|---|
| `w04-approximate-dp` | Additive slack 20 · Privacy loss 30 · Gaussian noise 45 · Vector releases 15 · Recap 10 | 120 |
| `w04-problems` | Recall 5 · Unstable slope 15 · Private statistics 15 · Total algorithm 20 · Check 5 | 60 |
| `w05-renyi-accounting` | Accounting question 15 · Rényi cost 25 · Gaussian composition 35 · Reported guarantee 35 · Synthesis 10 | 120 |
| `w05-problems` | Recall 5 · Pure-DP failure 15 · Slack and utility 25 · Disclosure patterns 10 · Check 5 | 60 |
| `w06-dp-sgd` | Learning task 25 · Private update 35 · Privacy accounting 30 · Release boundary 20 · Recap 10 | 120 |
| `w06-problems` | Recall 5 · Historical task 15 · Density calculation 25 · Sanity checks 10 · Check and close 5 | 60 |

Slide ranges and line pointers per section are in the leaf `OUTLINE.md`.

## ID → page maps (main deck; note articles have the same IDs in the same order)

- `w04-approximate-dp` (52 pages; note articles identical): 1=S01 · 2=S02 · 3=S03 · 4=S04 · 5=S05 · 6=S06a · 7=S06b · 8=S07 · 9=S08 · 10=S09a · 11=S09b · 12=S10 · 13=S11 · 14=S12 · 15=S13 · 16=S14 · 17=S15 · 18=S16 · 19=S17 · 20=S18 · 21=S19 · 22=S20 · 23=S21 · 24=S22 · 25=S23 · 26=S24 · 27=S25 · 28=S26 · 29=S27 · 30=S28 · 31=S29 · 32=S30 · 33=S31 · 34=S32 · 35=S33 · 36=S34a · 37=S34b · 38=S35 · 39=S36 · 40=S37a · 41=S37b · 42=S38 · 43=S39 · 44=S40 · 45=S41 · 46=S42 · 47=S43 · 48=S44 · 49=S45 · 50=S46a · 51=S46b · 52=S47
- `w04-problems` (27 pages; note articles identical): 1=S01 · 2=S02 · 3=S03a · 4=S03b · 5=S03c · 6=S04 · 7=S05 · 8=S06 · 9=S07 · 10=S08 · 11=S09 · 12=S10 · 13=S11 · 14=S12 · 15=S13 · 16=S14 · 17=S15 · 18=S16 · 19=S17 · 20=S18 · 21=S19 · 22=S20 · 23=S21 · 24=S22 · 25=S23 · 26=S24 · 27=S25
- `w05-renyi-accounting` (54 pages; note articles identical): 1=S01 · 2=S02 · 3=S03 · 4=S04a · 5=S04b · 6=S05 · 7=S06 · 8=S07 · 9=S08 · 10=S09 · 11=S10 · 12=S11 · 13=S12 · 14=S13 · 15=S14 · 16=S15 · 17=S16 · 18=S17 · 19=S18 · 20=S19 · 21=S20 · 22=S21 · 23=S22 · 24=S23 · 25=S24 · 26=S25a · 27=S25b · 28=S26 · 29=S27 · 30=S28 · 31=S29 · 32=S30 · 33=S31 · 34=S32 · 35=S33 · 36=S34 · 37=S35 · 38=S36 · 39=S37 · 40=S38 · 41=S39 · 42=S40 · 43=S41 · 44=S42 · 45=S43 · 46=S44 · 47=S45a · 48=S45b · 49=S46a · 50=S46b · 51=S47 · 52=S48a · 53=S48b · 54=S49
- `w05-problems` (29 pages; note articles identical): 1=S01 · 2=S02 · 3=S03a · 4=S03b · 5=S04 · 6=S05 · 7=S06 · 8=S07 · 9=S08 · 10=S09 · 11=S10 · 12=S11 · 13=S12 · 14=S13 · 15=S14 · 16=S15 · 17=S16 · 18=S17 · 19=S18 · 20=S19 · 21=S20 · 22=S21 · 23=S22 · 24=S23 · 25=S24 · 26=S25 · 27=S26 · 28=S27 · 29=S28
- `w06-dp-sgd` (57 pages; note articles identical): 1=S01 · 2=S02 · 3=S03 · 4=S04 · 5=S05 · 6=S06 · 7=S07 · 8=S08 · 9=S09 · 10=S10 · 11=S11 · 12=S12 · 13=S13 · 14=S14 · 15=S15 · 16=S16 · 17=S17 · 18=S18 · 19=S19 · 20=S20 · 21=S21 · 22=S22 · 23=S23 · 24=S24a · 25=S24b · 26=S25 · 27=S26a · 28=S26b · 29=S27 · 30=S28 · 31=S29a · 32=S29b · 33=S29c · 34=S30 · 35=S31 · 36=S32a · 37=S32b · 38=S33 · 39=S34a · 40=S34b · 41=S35 · 42=S36 · 43=S37 · 44=S38 · 45=S39 · 46=S40 · 47=S41 · 48=S42 · 49=S43 · 50=S44 · 51=S45 · 52=S46a · 53=S46b · 54=S47 · 55=S48a · 56=S48b · 57=S49
- `w06-problems` (27 pages; note articles identical): 1=S01 · 2=S02 · 3=S03a · 4=S03b · 5=S04 · 6=S05 · 7=S06 · 8=S07 · 9=S08 · 10=S09 · 11=S10 · 12=S11 · 13=S12 · 14=S13 · 15=S14 · 16=S15a · 17=S15b · 18=S16 · 19=S17 · 20=S18a · 21=S18b · 22=S19a · 23=S19b · 24=S20a · 25=S20b · 26=S21 · 27=S22

## Baseline source → ID

**P1, `backup/01-dp/dp4-approximate-dp.html` → `w04-approximate-dp`**
- p4 → S04; p5 → S05, S06a, S06b; p6 → S07; p7 → S08.
- pp8–10 → S09a, S09b. The interpretation is corrected: δ is slack in the event bound, not always a leak probability.
- p11 is omitted: its safe-δ recommendation is not supported by the evidence.
- p12 → S10; p13 → S11, S12; p14 → S13 (now "almost surely", not "for all y"); p15 → S15; p16 → S14 (sufficient direction only); pp17–19 → S16–S19; p20 → S20.
- p28 → S22; p29 → S23 and S41/S42 (the norm-comparison detour is omitted); p30 → S24, S25; p31 → S26; p32 → S27.
- p33 → S28; p34 → S29; p35 → S30, S31; p36 → S34a–S35 (the signed division is repaired); p37 → S36–S37b (keeps the −ε correction); p38 → S38.
- p39/p41 → S32; p40 → S33; p42 → S41–S43 (query range fixed to {0..n}^d); p43 → S44 (the "Gaussian wins" claim is omitted).
- New pages with no baseline: S21, S39, S45, S46a, S46b.

**P2, `exam/hw2.tex` Q3 → `w04-problems`**
- Setup (lines 148–157) → S05.
- (a) line 160 → S05 prompt, S06 attempt, S07–S08 solution. The original solution (lines 173–175) is corrected and labelled on S07: its row (1,0) leaves [−b,b] when b<1, and its (u,v) was unconstrained.
- (b) line 161 → S11 prompt, S12 attempt, S13–S14 solution. The original's 2b² and b² match.
- (c) lines 162–165 → S17 (adapted), S18 attempt, S19–S22 solution. The scale correction for line 179, 2b²/((1−α)ε), is labelled on S20.
- Added convention: the public floor τ, with β̃ = Ã/max{B̃, τ}. Original line 180 has no rule for a non-positive denominator.
- Omitted: "discuss the best α" (line 184). The note marks it out of scope (E11).

**P3, `backup/01-dp/dp6-rdp.html` → `w05-renyi-accounting`**
- p14 → S10; p15 → S11, S12; p22 → S07/S08 (motivation); p23 → S13.
- pp25–27 → S31 (proof in the note only); p28 → S27 ("losses add" restated as an upper bound); p29 → S28; p30 → S29, S30.
- p31 → S34; p32 → S36; p33 → S37; p34 → S38, S39; p35 → S40, S41.
- p43 → S15 ("exactly" corrected); p44 → S25a (classical calibration omitted); p45 → S16, S25b.
- p47 → S17, S19; p48 → S20; p49 → S21; p50 → S22, S23; p51 → S24, S25b.
- p52 → S42, S45a/b, S46a/b; p54 → S42–S44, motivation only. The advanced-composition table and the 8× claim are omitted.
- Omitted: p16 (anchor table), p24 (α spectrum and KL-DP taxonomy), p46 (MGF intuition), p53 (comparison).

**P4 → `w05-problems`.** No source branch is omitted.
- Midterm 2025, printed p. 2/5 (`overleaf/hw_exam/midterm25.tex` lines 128–158): Q2(a) → S05–S09; Q2(b) → S11–S14; Q2(c) → S15–S19.
- `exam/hw1.tex` Q4 (prompt lines 175–198; solutions (a) 202–221 and (b) 223–239): (a) → S21, S24; (b) → S22, S25. S23 and S26 compare the two parts.

**P5, `backup/01-dp/dp5-erm.html` and `dp7-ml-paradigms.html` → `w06-dp-sgd`**
- dp5 pp4–7 → S04–S07 (pp8–9 used as context only).
- dp5 pp33–35 → S08–S09 (the p36 convergence theorem is cut); pp37–38 → S10; pp39–40 → S12 (context).
- dp5 p41 → S13; p42 → S14; p43 → S16; p44 → S26a.
- dp5 pp45–52, the archive noise theorem, are not kept; S28–S36 replace them.
- dp5 pp53–57, the utility theorem, are cut; S45 states that no utility theorem is proved. dp5 p58 → S44.
- dp7 pp16–21 → S40–S41; p22 → S37; p23 → S46a/b.

**P6, `exam/hw3.tex` Q4 → `w06-problems`**
- Prompt (lines 235–241) → S05, S06.
- Solution (lines 243–259) → S08, then S10 (line 248), S11 (247–249), S12 (251–255), S13 (257), S14 (251) and S15b.
- Corrections, each labelled on its slide:
  - line 241 "σ1,σ2>0" should read σ0,σ1>0 (S05);
  - the line 248 normalizer should be (2πσ_j²)^(−d/2) (S10);
  - line 255 drops the cross term before averaging (S12).
- Line 249 already states the correct d·ln(σ1/σ0), so line 248 is a typo that the next line does not carry.

## Evidence-driven corrections

- **E03:** the tail-bound sufficiency proof is derived on slides; Dwork & Roth Thm 3.22 is cited for the Gaussian mechanism.
- **E09:** the MTZ Theorem 4 sign issue is backed by E09 and is not restated from memory.
- **E11:** the HW2 Q3(c) scale correction is applied.
- **E13:** the HW3 Q4 corrections are applied.
- **E14:** the folder-1 map is corrected to 220 = 152 + 68 pages in `lectures/OUTLINE.md`.
- **E15:** no HW3 date appears anywhere.

## Checks (all at `e1af30b`, run by slides)

- `scripts/lint-deck.py`: ok on all 12 files (6 decks, 6 notes).
- `checks/w4l w4p w5l w5p w6l w6p _check.py` with `python3 -I` from the repo root: ALL PASS each. Each also asserts that the deck, note and comment ID sequences agree.
- Element budget (`budget.py`, ≤5 body elements, table rows counted, ≤3 display-math rows, no math+table+highlight): no flags on any of the six decks.
- `live-footer.sh`: no OVERLAP on any deck. `print-scale.py`: 960 × 540 pt on all six, page counts 52/27/54/29/57/27.
- Notes: at width 415, `note-narrow.sh` finds 0 unclipped overflows and `note-scroll.sh` finds no scroll containers outside KaTeX.
- `scripts/outline-lint.py`: 0 stale pointers. The 7 warnings are pre-existing ambiguous-basename warnings in the infotheory and privacy course outlines, outside this job. I also checked every leaf theorem and section pointer against its slide's `data-slide-id` line: 0 mismatches.
- Text checks: no `\epsilon`; no next-week or previous-lecture references; "Week N" appears only in titles and pills.

## Render coverage

- **Packages.** Each worker rendered its full deck at `-r 60`, fixed the issues it found and re-rendered the changed pages.
- **Integrated audit.** A separate audit read all 246 pages at `-r 60` on the integrated branch, with 150 dpi crops where legibility was in doubt. It found two blocking defects, both fixed in `7862fec`:
  - `w04-approximate-dp` p6 (S06a): the highlight ran into the footer band. Fixed by narrowing the figure from 820 to 700 px; the type size is unchanged.
  - `w06-dp-sgd` p6 (S06): the example math block ran into the footer. The three aligned rows became one row with underbrace labels, and the redundant "Point" line moved into the card heading ("large means a poor fit"). The note already states it.
- **Minor audit findings also fixed in `7862fec`:**
  - The Contents subtitles in five decks now match their section-divider subtitles (13 lines).
  - `w05-renyi-accounting` p49 (S46a): an axis-break mark is added on the y-axis, which starts at 1.5.
  - `w06-problems` p18 (S16): the step labels above the three "=" signs overlapped them. They are now short (1), (2,3), (4) markers, with a muted key line beneath.
- **Re-rendered after the fixes** at `-r 60`: w04 p6; w04-problems p2; w05 p2, p49; w05-problems p2; w06 p2, p5–7; w06-problems p2, p18. All clean.
- **Minor findings left unchanged (my call):**
  - Cite lines that wrap with one word left alone on the second line: w04-problems p7, p19, p22; w06-problems p7, p9, p23, p25.
  - Points or muted lines that sit flush under a card with no overlap: w04 p30, p36; w04-problems p3, p7, p8; w06 p5, p16, p24, p26, p31, p32, p34, p36, p39.
  - Small bar-chart row labels on w04 p48, and two flow-box wraps on w05 p7.
  - One highlight that leaves its last word alone on a line: w05 p31.
  - Two unconfirmed positional nits: w05 p18 (label at the circle crossing) and w05-problems p14 (first math row near the box edge).

## Deviations from the plan (my authority; no plan decision needed)

- **Page counts:** 246 against the 220 target (see Final counts). The minutes are exact.
- **Check-script names:** `checks/w4l_check.py` … `w6p_check.py` per the package prefixes. E04 and E07 name `checks/p1_check.py` and `p3_check.py`; these are the same checks under different names.
- **S02 heading:** each deck's S02 is headed "Contents", as in folder 1, instead of the plan titles ("Track, add, convert", "From prediction to protection", …). The plan's section names are kept.
- **Notation, W4:** u = f(D), u′ = f(D′), v = u − u′, a = ‖v‖₂/σ.
- **Notation, W5:** λ = ln(1/δ) where the plan writes L, because L is the privacy-loss symbol.
- **W4 S09b:** E02 marks the two-output counterexample as an optional note. It is on the main slide because it carries the corrected meaning of δ.
- **W5:** the Gaussian-mechanism recall is its own page (S25a).
- **W5 problems:**
  - P4 read `overleaf/hw_exam/midterm25.tex` (read-only) for locators. Line 17 confirms the year: "April 24, 2025".
  - HW1 Q4 proofs use a coupling instead of the original conditioning; this is labelled.
  - The derivation for Q2(b) is labelled as ours, because the original gives only "(0,1/n)-DP".
- **W6 S36:** the table shows α = 5, 10, 20. The α = 2 value, 11.763, appears only in the source line, to respect the three-row limit.
- **W4 problems:** the S08 qualifier is in the note.

## Plan issues for slides-review

- None blocking.
- One judgment to confirm: is 246 pages, against the 220 target with exact minutes, acceptable?
- Labelled adaptations in `w05-problems`:
  - HW1 Q4(b) does not say whether the coins are independent; we read them as independent. That reading affects only the Binomial count and the 0.634 figure. The privacy proof holds for any joint law, and the note says so.
  - n = 100 and δ = 0.01 are our illustrative values, labelled as such.

## Unverified or illustrative facts (flagged, not decided)

- **Mironov 2017 numbering:** E06 lists Props 1, 3, 7 and Cor 3 without saying which result is which. W5 and W6 therefore cite Mironov by section or by result name, not by proposition number.
- **Illustrative values, labelled on the slides:**
  - W6: B = 100 (p26) and B = 2 (p28).
  - W6 problems: μ0 = (0,0) and μ1 = (1,2) on S18b; the N(1,1)/N(0,1) pair on S20a.
  - W4 problems: the E11 example draw on p25.
- **Standard results used in the notes without a source re-check:**
  - KL ≥ 0 (Gibbs) and ln t ≤ t − 1 (the second is checked numerically).
  - The conditional-Jensen sketch for post-processing.
  - The plain-language Gaussian-mechanism recall on W5 S25a (cites Dwork & Roth App. A).
- **Own derivations, labelled:**
  - The W4 tail-lemma proof, per E03.
  - The note remark in W6 that |I_t| is binomial.

## Not touched

Folder-1 teaching files, F09 (deferred), `reference/`, `scripts/`, the archive, `exam/`, `overleaf/` and `main`.
