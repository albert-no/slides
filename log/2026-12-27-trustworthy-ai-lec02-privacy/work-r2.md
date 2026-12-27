# Work report: round 2

job: 2026-12-27-trustworthy-ai-lec02-privacy · plan: plan-v4.md · review: review-r1.md

## Branch and commits

Branch `2026-12-27-trustworthy-ai-lec02-privacy`. The reviewed head was `6208899fa6d3f8a6c8177f56134c325a8183c0f9`.

| Commit | Content |
|---|---|
| `2f5587961b6ca913061a4bf98a6610884070f84f` | Content and log copies. Corrects the main deck, note, tech, the three demos and `rr-pages.css`, and the course and root OUTLINE. Copies `review-r1.md` and `plan-v4.md` unchanged and refreshes `job.md`, `requests.md` and `evidence.md` from the working folder (`requests.md` was already identical). |
| next commit | This report. The pointer gives its SHA. |

Paths changed by `2f55879`: `OUTLINE.md`, `courses/trustworthy-ai/OUTLINE.md`, `lec02-privacy-dp.html`, `lec02-privacy-dp-note.html`, `lec02tech.html`, `demos/rr-recovery/01-mixing.html`, `02-recovery.html`, `03-uncertainty.html`, `rr-pages.css`, and the log files above. No parent record, other lecture, `reference/`, `scripts/` or `backup/` file was changed. No frozen plan, review or work report was edited. `audit-plan/` and `audit-r1/` were not copied.

## Dispositions

| ID | Disposition |
|---|---|
| F01 | Fixed. S46c: "The truthful branch carries half the signal in expectation." S73 label and alt: "50% chance of the truthful branch". S38a: "True yes: ½ from the truthful branch + ¼ from the coin = ¾." The 45% × 2 = 90% estimate is kept. Note Messages and Explanations synced. I also retitled S45a "The First Coin Chooses the Branch" (main and note h2), so the protocol slide uses the same branch wording. |
| F02 | Fixed. S07b: "604 unique memorized examples found among 1,800 selected candidates." The historical, not-a-general-rate qualifier and the visual are kept; the note uses the same unit (E23). |
| F03 | Fixed. S59: "No privacy or erasure guarantee for pretraining data." The note says the fine-tuning guarantee covers the fine-tuning data and does not remove what was learned earlier. |
| F04 | Fixed. S60c: "About 1M training samples; 50-token prompts, 50-token continuations." "Halves" is gone from the slide and the note; the schematic and the exact/near criterion are kept. |
| F05 | Fixed. S36 is split into **S36a** "Epsilon Is Not a Leak Percentage" (p32) and **S36b** "Approximate DP Also Specifies Delta" (p33), with paired notes at 0.75 min each, so block C stays at 16 min. S36a shows the misreading (struck through) next to what ε ≈ 1.10 caps: a 75% / 25% bar with a ×3 bracket. It keeps the scope line "one respondent's answer, one report each". S36b shows a conceptual band for pure DP (δ = 0) and approximate DP: the cap is e^ε × the neighbor's probability, and approximate DP adds a δ sliver. Text: "δ (delta): a small additive allowance on top of the ratio cap" and "Not, in general, the probability that data leaks". The exact event inequality, the "every output set" condition and the point that δ is not a failure probability are in the S36b note Details (Dwork–Roth Def. 2.4, E03/E20; NIST, E02). The S36b highlight "A claim stating (ε, δ): read both numbers, with the unit and release" is my addition; it repeats the checklist already in the note. |
| F06 | Fixed. In `03-uncertainty.html`, "All estimates so far" moves out of the input grid into its own full-width panel below it. A scroll hint, "↔ Chart wider than the screen: scroll it sideways (or focus it and use the arrow keys); the text below gives the same numbers", shows only when the chart is wider than its panel. A script checks this after each run, after Compare and on resize, for both the live chart and the comparison chart. Below 860 px, `rr-pages.css` reduces the page and panel side padding so a 768 px tablet fits the 720 px chart. Plot labels and math are unchanged; `generate-figures.js` output is byte-identical. |
| F07 | Fixed. Tech S20: M₁, M₂ and Mₖ are now drawn as M with an SVG subscript tspan, and the text moved up 3 px so Mₖ clears the box. Main S33b: the ✓ and ✗ glyphs are drawn SVG tick and cross icons. Main S37: the ✗ is a drawn path cross, followed by the text "hidden shortcut to raw data". The old S36 cross marks went with the F05 rebuild; S36a uses drawn icons. No shared font or type size was changed. |
| F08 | Fixed. Tech S14 and note S43: "Choose a constant $c \gt 0$ with $c^2 \gt 2\ln(1.25/\delta)$". The note cites Appendix A, Theorem A.1 (E22). The ranges for ε and δ and the "sufficient, not optimal" wording are kept. |
| F09 | Fixed. See OUTLINE below. |
| F10 | Taken. Tech S16a has a cite line: "Elementary extension of the two-coin calculation (Dwork and Roth 2014, §3.2)." Tech S21 says "privacy loss distribution (PLD) accountant (VaultGemma)". That line now wraps to two lines; there is no overlap (render read). |
| F11 | Partly taken. `reference/deck.js` has no URL-to-slide navigation, so a direct-context return would need a `reference/` change, which is ruled out. Each demo header now states both routes honestly: "Opened from the deck in a new tab? Close this tab: the deck stays on slide N, "…". Opened directly? The deck link loads the title slide; this demo belongs to slide N." The OUTLINE says the same. |

The work-r1 caption fixes are in the same commit: `02-recovery.html` says "after baseline subtraction" and `01-mixing.html` says "can differ by chance".

## Correction to my work-r1 plan issue 1

Plan issue 1 ("Genmoji fragments") was wrong. E25 shows that Apple's article does mention prompt fragments. plan-v4 accepts the provider-attributed prompt wording, and the slide is left as it is.

## Count, time and ID map

58 frames, 80.0 min. Block A in work-r1 was wrong: S21 belongs to B (review-r1). Actual blocks:

| Block | Pages | IDs | Minutes |
|---|---|---|---|
| A Motivation | 1–7 | S01 S05a S05b S07a S07b S12 S14 | 8 |
| B Randomized response | 8–24 | S21 S44a S44b S45a S45b S45c S73 S74 S46a S46b S46c S46d S75 S47a S76 S47b S41 | 24 (three 3-min demos at p15, p20, p22) |
| C What DP promises | 25–37 | S25 S26a S26b S38a S38b S33a S33b S36a S36b S70 S71 S37 S40 | 16 |
| D Deployment and training | 38–47 | S22 S72a S72b S49 S43 S52 S54a S54b S54c S59 | 15 |
| E Evidence | 48–57 | S60a S60b S60c S60d S56a S56b S61a S61b S62a S62b | 16 |
| Close | 58 | S69 | 1 |

Changes from work-r1: S36 (p32) → S36a p32 and S36b p33. Every frame from S70 on moves up one page: S70 p34, S71 p35, S37 p36, S40 p37, S22 p38 … S61a p54, S61b p55 (Apple crop), S62a p56, S62b p57, S69 p58. Pages 1–31 are unchanged. The tech supplement still has 22 frames with the same pages.

## OUTLINE (F09)

- Course OUTLINE, Wk 2 row: 58 slides, note 58 entries. The `lec02tech` row now attributes the Gaussian mechanism to Dwork–Roth Thm A.1.
- `## lec02-privacy-dp.html`:
  - Sections header says 58 slides. The table is rebuilt from the final comment lines: A 1–7, B 8–24 (S21 first), C 25–37 and so on, each with a line range.
  - "Not a leak percentage" points to S36a `:1087`; a new entry, approximate DP / δ, points to S36b `:1118`.
  - "Apple aggregate trends" points to S61a `:1802`. The Apple Figure 1 crop is on S61b `:1833`.
  - The demo text describes the new-tab route and the back link that loads the title slide. Note: 58 articles. History records the S36 split.
- Root OUTLINE: (ε,δ) points to `:1050` (S33a), with δ at `:1118` (S36b); randomized response to `:526` (S73); DP-SGD to `:1459` (S52).
- `outline-lint.py`: 0 stale or missing pointers. The 5 warnings are ambiguous basenames in the infotheory and privacy OUTLINEs, outside this job. I also checked by hand that each lec02 pointer is on the comment line of the slide it names.

## Checks

- `lint-deck.py`: ok on the main deck, note and tech. `find-wordy.py` on the main deck: no flags.
- Parity script: main and note have 58 IDs each, in the same order, with no duplicates. Every h2 equals its slide title except S01 (`<br>` only) and S69 (class attribute only). The Message minutes total 80.0.
- `node verify-math.js`: 66 passed, 0 failed. `node generate-figures.js`: output byte-identical. `python3 generate-utility.py --check`: ok.
- Note at 430 px: 0 unclipped horizontal overflows.
- Renders at `-r 60` of the changed slides and their neighbours, all read with no overflow, overlap or missing glyph:
  - Main: p5, p11, p14, p18, p28, p31, p32, p33, p34, p36, p47, p50, p51.
  - Tech: p12, p15, p20 (also at `-r 150` for the subscripts), p21.
- Demo 3 in agent-browser, in the sampled state (Run 1, then Run 100) and in the comparison state:

  | Viewport | Chart width vs panel | Scroll hint |
  |---|---|---|
  | 1280×900 | 1038 = 1038; full axis to 150% (screenshot read) | hidden |
  | 768×1024 | 722 = 722 | hidden |
  | 390×844 | panel 340, chart 720 | shown; ArrowRight on the focused chart scrolls it (scrollLeft 80) |

  Comparison text: n = 100, 76–104%, 11.3% outside; n = 1000, 85–95%, 0.0%.
- Demo 3 interactions: Enter on Run gives 102.0%. "abc" shows an error, sets aria-invalid and disables the buttons. "10001" shows the range error; "10000" is accepted. Reset by Enter restores the defaults. Replay reproduces 102.0%. No page errors. After the F11 header edit, all three demo pages have no horizontal page overflow at 1280 and 390; the 390 px header was screenshotted and read.
- Browser caveat: the browser console logs font-decode warnings for `YonseiBody.TTF`. They were there before this round, and this round does not touch fonts.

## Incoming references (report only)

Unchanged from review-r1: `lec14-agentic-threats-note.html:358` and `-note-ko.html:607` cite old p61. The new targets are S61a p54 and S61b p55. Deferred to the L14 child.
