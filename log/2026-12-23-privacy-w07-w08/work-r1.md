# work-r1 — 2026-12-23-privacy-w07-w08 (folder 3, W7–W8)

**Branch** `2026-12-23-privacy-w07-w08`, from baseline `5417ca5`. **Report head** is the commit that adds this file; the pointer message gives its SHA. Content head: `e077702`. ID-only commit: `18f7991`. No PR has been opened, nothing has been merged, and the parent branch is unchanged. Folders 4–6 remain held.

## Commits

| SHA | Purpose |
|---|---|
| `6927bef` | Log only: copies `job.md`, `plan-v1.md`, `requests.md`, `evidence.md` unchanged (pushed earlier). |
| `6dd6430` | Leaf `OUTLINE.md` stub: registers the four decks with status "in build". |
| `a830701` | P1: W7 lecture, note, `checks/check-w07-membership-testing.py`. |
| `adb49c3` | P2: W7 problems, note, `checks/check-w07-problems.py`. |
| `02356ac` | P3: W8 lecture, note, `checks/check-w08-loss-lira.py`, two paper figures. |
| `fb1df5e` | P4: W8 problems, note, `checks/check-w08-problems.py`. |
| `8b478bc`, `b59f0d2`, `feb0f1e`, `b08b2c6` | Merges of P1, P2, P3, P4 (no conflicts; disjoint files). |
| `18f7991` | **ID-only.** Adds `data-slide-id` to every slide `div` and note `article`, copied from the preceding `<!-- Sxx — Title -->` comment. Removing the attribute reproduces all eight files byte-for-byte. |
| `406c4c2` | The four check scripts: they had asserted "no `data-slide-id` yet". They now assert that the deck's and the note's `data-slide-id` sequences equal the comment IDs. `check-w08-problems.py` also counts `<article ` with attributes. At `18f7991` these four structure assertions fail by design; all pass from `406c4c2`. |
| `6d22635` | Leaf `OUTLINE.md` filled in. The three ancestor outlines are updated for folder 3 only (see Shared surfaces). |
| `e077702` | Render-audit fixes: three figure labels moved off curves (W8 S05 tick labels, W8 S31 OUT label, W7 S17b `(0.5, 0.8)`). Positions only; no text, ID or line count changed. |
| (report head) | Adds this report and refreshes the `job.md` copy. |

The packages were built in parallel in separate worktrees, each with its own CSS prefix (`w7l-`, `w7p-`, `w8l-`, `w8p-`).

## Paths

All files are in `courses/privacy/lectures/03-membership-inference/`:
- `w07-membership-testing.html`, `w07-membership-testing-note.html`
- `w07-problems.html`, `w07-problems-note.html`
- `w08-loss-lira.html`, `w08-loss-lira-note.html`
- `w08-problems.html`, `w08-problems-note.html`
- `checks/check-w07-membership-testing.py`, `check-w07-problems.py`, `check-w08-loss-lira.py`, `check-w08-problems.py`
- `figs/lira-per-example-hardness.png` (Carlini et al. Fig. 3, uncropped), `figs/lira-logit-scaling.png` (Fig. 4, uncropped)
- `OUTLINE.md`

Ancestor outlines: `courses/privacy/lectures/OUTLINE.md`, `courses/privacy/OUTLINE.md`, root `OUTLINE.md`.

## Counts and times

| Deck | Pages (target) | Articles | Min | Sections (min) |
|---|---|---|---|---|
| W7 lecture | 52 (51) | 52 | 120 | Membership experiments 20 · Optimal tests 40 · DP limits 35 · Reading errors 15 · Synthesis 10 |
| W7 problems | 29 (29) | 29 | 60 | Deriving the bounds 20 · Vacuous guarantee 10 · Finite mechanism 25 · Solution checks 5 |
| W8 lecture | 54 (54) | 54 | 120 | Loss attacks 15 · A limited gap theorem 25 · Reference intuition 10 · LiRA derivation 40 · ROC example 20 · Synthesis 10 |
| W8 problems | 31 (29) | 31 | 60 | Supplied experiment 10 · Optimality 25 · Uniqueness 20 · Solution checks 5 |
| **Total** | **166 (163)** | 166 | 360 | |

The section minutes equal the plan budgets. Each note's pace lines carry per-ID minutes and their running sums end at 120/60/120/60; the check scripts assert this.

## ID → page

- **W7 lecture:** S01–S16 → pp. 1–16; **S17a, S17b → pp. 17–18**; S18–S51 → pp. 19–52. The theorem is on p. 19 (S18, the NP lemma in randomized form). The proof is on pp. 20–27 (S19 setup, S20 route, S21–S25 steps, S26 recap).
- **W7 problems:** Sk → p. k (S01–S29). Student attempts are on pp. 5, 11, 17, 19 and 21.
- **W8 lecture:** Sk → p. k (S01–S54). The gap theorem is on p. 13 with its proof on pp. 14–16. The Gaussian log-ratio runs pp. 33–37.
- **W8 problems:** S01–S06 → pp. 1–6; **S07a, S07b → pp. 7–8**; S08–S23 → pp. 9–24; **S24a, S24b → pp. 25–26**; S25–S29 → pp. 27–31. Student attempts are on pp. 11 and 21.

## Splits

All splits are layout decisions under DESIGN_SYSTEM: vertical budget and display math of at most 3 rows. Each split keeps the ID stem and the parent's minutes.
- **W7 S17** (3 min): S17a bracket and coin at α₀ = 0.35 (1.5); S17b size 0.35, power 0.65 with the mixture figure (1.5).
- **W8p S07** (3 min): S07a Gaussian example equations (1.5); S07b the figure (1.5).
- **W8p S24** (3.5 min): S24a the region table (1.5); S24b the size equation on the boundary (2).

## Source → ID

**W7 lecture** (`backup/04-mia/mia1-foundations.html`):
- p49 → S04, S05; p50 → S05, S06; p51 → S05, S07; pp52–53 → S09 (corrected, see below).
- p61 → S11, S12; p62 → S13, S18; p63 → S20; p64 → S14; p65 → S19, S21–S23; p66 → S24; p67 → S25, S15; p68 → S26.
- p73 → S29; p76 → S30; p77 → S31, S32; p78 → S33.
- pp83–85 → S39; pp83–84 → S46; p86 → S40.
- **Omitted:** pp54–57 (TV distance, Prop 3), pp58–60 (testing dictionary, loss statistic), pp69–71 (rejection region, Corollary 2), p72 (divider), pp74–75 (folded into S30–S33 without citing those pages), pp79–82 (DP wedge, Cor 4, numerics, large ε), pp87–98 (ROC/AUC evaluation, Props 4–5). S08 and S44 draw a theoretical Gaussian ROC instead.

**W7 problems** (Midterm 2026 Q2, `exam/midterm26.pdf` pp. 2–4; TeX `overleaf/hw_exam/midterm26.tex` lines 155–246):
- Intro and error definitions → S04.
- (a) prompt → S05. The original (a) solution is corrected on S06, S07 and S09.
- (b) prompt → S11; its solution → S12 (kept, with the permitted/guaranteed distinction added). S13 is the speaker's example.
- (c) prompt → S15–S17; its solution → S18.
- (d) prompt → S19; its solution → S20.
- (e) prompt → S21. Its solution → S22 (same witnesses); S23–S24 are our full proof over all 8 events; S25 checks both bounds (the original checks only the first).
- **Omissions:** none from Q2. The TeX comment says "Problem 3"; the printed exam says Q2 (S28 notes this).

**W8 lecture**:
- `mia3-theory.html`:
  - p7 → S04, S09; p8 → S09; p9 → S12–S13; p10 → S09.
  - pp11–12 → S10; pp13–14 → S07; p15 → S11; pp16–17 → S12.
  - p18 → S13; pp19–23 → S14–S16; p24 → S17; pp27–28 → S17 and the note; pp29–30 → S18.
  - **Omitted:** the TV corollary (pp25–26) and Counterexample B onward (pp31+).
- `mia4-modern.html`:
  - p15 → S02, S41; p16 → S20, S24–S25; p17 → S24; pp18–20 → S27–S28; p21 → S29 (Fig. 4).
  - p22 → S30–S31; p23 → S32, S40; p24 → S33–S36; pp25–29 → S33–S37.
  - pp30–33 → S22, S38 (the z-score corollary is not used); p43 → S21 (Fig. 3); p44 → S30; p45 → S41.
  - **Omitted:** calibration (pp34–42) and offline LiRA (pp46+).
- **New (no baseline page):** S05–S06, S39, S42–S49, S51–S53.

The W8 baseline map is approximate. It was built by matching titles and content and then cited on the slides.

**W8 problems** (`exam/hw4.tex`, Problem 1):
- l.19 (due date) → S01, S28.
- ll.36–44 (premise and notation) → S04, S05.
- ll.46–51, part (a) → S06 (excluded).
- ll.53–54, part (b) with its hint → S09, S10.
- ll.56–57, part (c) with its hint → S19, S20.
- Solution ll.73–83 → S11–S16; ll.85–89 → S21–S23.
- The original wording is quoted in the notes.

## Source corrections (labelled on the slides and in the notes)

1. **M26 Q2(a)** (W7p S06, S07, S09, S28). The printed solution starts from an inequality that does not give the claimed bound. The repaired version uses DP on Sᶜ in order (D, D′) and on S in order (D′, D). The script gives a counterexample to the printed step (q = p = 0, e^ε = 2, δ = 0).
2. **M26 Q2(b, e)** (W7p S12, S25). These are additions, not corrections: S12 adds "permitted, not guaranteed"; S25 adds the second bound check.
3. **hw4.tex l.83** (W8p S16). The text "the second term on the right is non-negative" is corrected: the subtracted quantity τ*(α₀ − α(φ)) is the non-negative one. The original is quoted in the note.
4. **hw4 premise** (W8p S05, S21). The original allows τ* ≥ 0, but the exact-size step in (c) needs τ* > 0, so τ* > 0 is supplied as part of the adaptation.
5. **W7 baseline:**
   - p52–53 absolute → signed advantage (S09).
   - p64 threshold choice (S14).
   - p67 "only for discrete data" corrected: the coin is needed only when Λ has an atom at τ (S15).
   - p86 plug-in audit wording (S40).

## Deviations

- **Page count:** 166 against a target of 163, from the three splits above. Minutes are unchanged.
- **W7 S37:** the plan asked for a post-processing diagram. The slide uses an integral derivation with U ~ Unif[0,1] independent of the output: y = ∫P₁(φ(Y) ≥ u)du ≤ e^ε x + δ, cited to Kairouz–Oh–Viswanath §2. It is correct and checked on a toy mechanism. **Please confirm it does not pre-empt the W11 layer-cake material (guardrail 5).** HW4 Q3 is not used.
- **W7 S27** cites "Scope note by the speaker" instead of plan guardrails, because plan text is not a source.
- **W7p S13** title shortened to "A Vacuous Guarantee Predicts Nothing" to fit one line.
- **W7p S22** visible title is "The Singleton {2} Forces δ ≥ 0.5"; the comment keeps the plan title.
- **W7p S08** uses illustrative ε = ln 2, δ = 0.2, labelled as such.
- **W8 S13** proof route and **S34** natural-log convention moved to the note to clear overflow.
- **W8 S06** cites Yeom et al. and Carlini §III-B for the LOSS rule.

## Plan issues (not decided by me)

1. **W8 problems, boundary freedom.** Under the supplied premise P₀(Λ > τ*) = α₀, an equally powerful test has no real freedom on B = {Λ = τ*}: ∫_B φ p₀ = α₀ − P₀(Λ > τ*) = 0, and with p₀ > 0 this gives φ = 0 a.e. on B. Page 26 (S24b) states the general size equation and notes that its right side is 0 here. Page 27 (S25) states only what (c) proves. If the plan wants boundary freedom taught as real slack, that needs a randomized-boundary premise outside the homework. I have left the content as is.
2. **W7 S37 vs guardrail 5:** see Deviations.

## Unverified facts (flagged, not corrected)

- **Section locators taken from evidence and not re-checked against the papers:** Kairouz–Oh–Viswanath §2 / Thm 2.1 (W7 S37, S39; W7p note), and Carlini et al. §III–§VI (from E02/E05/E10/E14).
- **Fig. 3:** the paper text says models are trained "hundreds of times"; the caption says 1,024 models. The slides use the caption.
- **Fig. 4:** the caption does not name its colours, so the S29 key says so instead of assigning IN/OUT.
- **W7 S15 tie example (note):** arithmetic checked by hand only, not by the script.
- **Neyman–Pearson:** the original publication is not cited (E16). The randomized statement is attributed to the baseline and labelled as made explicit by the speaker.

## Shared surfaces

- **Contents and dividers:** each deck's Contents entries match its divider titles and order: 5, 4, 6 and 4 sections. `1 / N` is 52, 29, 54 and 31, equal to the slide counts.
- **In-deck page references** were checked against the ID → page map: W7p S06 "page 9"; W8p S24a/S24b "pages 22–24"; S25 "pages 22–26". There are no cross-deck references on main slides.
- **Leaf `OUTLINE.md`:** status, notation, ID rules, checks, figures, per-deck section tables with line pointers, and theorem/proof anchors.
- **`lectures/OUTLINE.md`:** folder-3 status row; W7/W8 weekly-map rows; "Built so far" is now weeks 1–8, 639 pages (428 + 211), 1440 min, with folders 1–2 numbers kept.
- **`courses/privacy/OUTLINE.md`:** the folder-3 status row only. Its folder-map sentence "Weeks 1–3 are built; weeks 4–14 are planned stubs" was already stale before this job, for folder 2. I left it unchanged because guardrail P5.1 keeps folder 1/2 text; flagged here.
- **Root `OUTLINE.md`:** "weeks 1–8 built", plus a folder-3 entry; the planned-stub line now covers `04-llm-privacy/` … `06-agent-privacy/`.

## Checks (at `e077702`, integrated branch)

- **Check scripts:** `python3 -I courses/privacy/lectures/03-membership-inference/checks/check-*.py` from the repo root gives ALL PASS for each of the four. They cover:
  - the slide numbers and SVG coordinates
  - section sums and elapsed times
  - the deck/note comment-ID and `data-slide-id` agreement
  - P1: finite NP size and power, the DP ceiling and the Bayes counts
  - P2: all 8 events in both orders, and δ_min = 1/2 exact
  - P3: the normal-density ratio against the closed form, the quantile, TPR 0.137805 and P(no FP) ≈ 0.368
  - P4: the Gaussian premise (α₀ = 1 − Φ(1) ≈ 0.158655, power 0.5) and four competitor tests for the sign and equality identities
- **`scripts/lint-deck.py`** on all 8 HTML files: ok.
- **`scripts/outline-lint.py`:** 0 stale or missing pointers; 7 warnings, all ambiguous basenames that predate this job.
- **Vertical budget** (`budget.py`, 4 decks): no flags.
- **Overflow** (`bottom.sh`, 4 decks): 0 SCROLL; minimum bottom slack is 29, 32, 28 and 34 px.
- **Footer overlap** (`live-footer.sh`): 0.
- **Print scale** (`print-scale.py`): 52, 29, 54 and 31 pages at 960 × 540 pt.
- **Notes at 415 px:**
  - `note-narrow.sh` finds 0 unclipped overflows in all 4 notes.
  - `note-scroll.sh` finds no internally scrolling containers apart from KaTeX MathML.
- **Package-level checks:** before the merge, each package author rendered every page of their deck at -r 60 and re-rendered the pages they fixed. P3 also checked pp. 21 and 29 at -r 150. The fixes are listed in the package reports.
- **find-wordy / find-dense:** the flags are review prompts, kept as bounded exceptions:
  - verbatim exam prompts: W7p pp. 5, 11, 19, 21
  - plot keys: W8 S21, S29, S46
  - three-card checks: W7p p27, W8p p29
  - W8 S09 figure labels

## Renders

- All 166 pages were rendered at -r 60 on the integrated branch (at `6d22635`) and read as 28 six-page tiles by a review subagent. Single pages were then checked at -r 150 (W8 pp. 21, 29, 31; W7 p. 18) and -r 100 (W8 p. 5, W7 p. 45). I viewed every reported finding myself.
- **No blocking defects.** Figures 3 and 4 (S21, S29) are readable at -r 150.
- **Three minor label collisions, fixed in `e077702`:**
  - W8 S31 (p. 31): the $\hat f_{\mathrm{OUT}}(s_{\mathrm{obs}})$ label was struck through by the IN curve. It now sits below the axis, under the $s_{\mathrm{obs}}$ mark.
  - W7 S17b (p. 18): the $(0.5, 0.8)$ label touched the plot frame and met the ROC line. It now sits inside the frame, left of its point.
  - W8 S05 (p. 5): the tick label 1 overlapped the curve end and the axis. The three tick labels moved below the axis.
  - I re-rendered pp. W8 5, 31 and W7 18 at -r 100 and viewed them: all labels are clear. The checks, lint and `bottom.sh` (0 SCROLL) were re-run on both decks.
- **Rejected:** the subagent reported inconsistent divider heights in W7 problems. A side-by-side check of pp. 10, 14 and 26 shows them at the same height.

## Not touched

Archive (`backup/`), `exam/`, `overleaf/`, folders 1–2 decks (including folder-1 F09), `reference/`, `scripts/`, the parent branch and `main`. No PR.
