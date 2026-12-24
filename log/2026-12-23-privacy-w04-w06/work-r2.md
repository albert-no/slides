# work-r2 — 2026-12-23-privacy-w04-w06 (folder 2, W4–W6)

**Branch** `2026-12-23-privacy-w04-w06`. Reviewed SHA was `edaabc5`. **Report head**: the commit that adds this file; its SHA is in the pointer message. No PR is open and nothing is merged. Folders 3–6, parent integration and folder-1 F09 are still held. `work-r1.md` is frozen and unchanged.

## Commits since `edaabc5`

| SHA | Purpose |
|---|---|
| `7fc2c47` | Copied `plan-v2.md` and `review-r1.md` unchanged. Refreshed the `job.md` and `evidence.md` copies |
| `3ce5382` | Fact fixes F01–F09 and F11 (15 files: decks, notes, `w5l_check.py`, `w6l_check.py`, leaf outline). No page added or removed |
| `75bd624` | F10: removed the reduced spacing overrides in all six decks and the deck-wide KaTeX margin rule. Split seven W5 pages; W5 notes renumbered; outlines updated (leaf, lectures, root) |
| (report head) | This `work-r2.md` and the refreshed `job.md` copy |

`requests.md`, `evidence.md`, `plan-v2.md` and `review-r1.md` in the tracked record are byte-identical to the working folder at this push.

## Dispositions

| ID | Status | What changed |
|---|---|---|
| F01 | fixed | W5 S48a is now "Check 1: Which Order Does a Sum Certify?". It asks "does $r_1(2)+r_2(10)$ certify order-10 RDP?" and answers "Not from these bounds. Order 10 needs $r_1(10)+r_2(10)$". W5 S14 highlight: "To certify order α, add down that column". The W5 note (S14, S48a) and the W6 note S33 use target-order wording; I removed the blanket statements that "has no meaning" and "not a valid operation". I did not add a monotonicity remark (optional per review) |
| F02 | fixed | W5 S46b reports the certified pairs (2.530, 10⁻⁵) and (2.525, 10⁻⁵), with a column header that says "ε rounded up". W5 S44 table and S46a plot labels and the W6 S36 header are marked "≈". The W5 S46b note gives the exact values 2.52921… and 2.52426… and the rule "round up, never down". The W6 S36 note gives (2.530, 10⁻⁵). `w5l_check.py` (3 checks) and `w6l_check.py` (1 check) assert that each reported decimal is at least the computed bound and is its 3-dp upward rounding |
| F03 | fixed | W6-problems S21: "Reverse KL swaps both the law and the ratio". The note's S07 and S21 give $\mathbb E_Q[\ln(p/q)]=-\mathrm{KL}(Q\|P)$ and $\mathrm{KL}(Q\|P)=\mathbb E_Q[\ln(q/p)]$. The reverse-Gaussian example is unchanged |
| F04 | fixed | W6-problems S12: "Expand pointwise first; the cross term vanishes only after expectation". Cite: "Expansion by the speaker, spelling out the archived expectation step (hw3.tex lines 251–255); E13, E17". The note S08/S12/S14/S21 credits the archive's valid zero-expectation step on line 251. Correction labels remain only on S05 (variance indices) and S10 (normalizer); the S08 and S21 cites and the leaf outline say so |
| F05 | fixed | W5 S11: "**If P ≪ Q** (a Q-null event is P-null), integrate:". The note separates two cases: (i) P ≪ Q, where the identity holds, possibly as +∞; (ii) P has mass where q = 0, so the divergence is infinite and the Q-expectation misses that mass. It also notes that finite RDP hypotheses supply the premise in the composition proof |
| F06 | fixed | W5-problems S22/S23 main setup says the coins are "drawn without looking at the data" and the task says "same data-independent coins". The note S22/S23 requires dependent coins to share one common data-independent joint law with each marginal δ. The note S26 uses the review's wording, "no universal leak-probability interpretation": in (a), any or full reveal has probability δ; with independent coins in (b), any reveal has probability 1−(1−δ)ⁿ. The 0.634 calculation is kept with its independence label |
| F07 | fixed | W4-problems S03a: "If ε > 0 and 0 < Δ₁(f) < ∞: M is ε-DP". The note gives the same condition, and adds that Δ₁ = 0 means the noiseless release is already ε-DP for every ε |
| F08 | fixed | W4 S26: viewBox 0 0 1000 360 → 0 0 1000 400, and both clouds moved down 22 units (centres (360, 262) and (680, 132)). Each outer contour, r = 120, plus stroke now spans y = 10…384, inside the viewBox. The arrow and labels moved with the clouds; text size and the argument are unchanged. Rendered p28: both contours are complete |
| F09 | fixed | W4 note S23: "the count-vector example attains Δ₁ = d and Δ₂ = √d, so the upper comparison Δ₁ = √d Δ₂ is tight. For d > 1 a nonzero change cannot make both comparisons equalities" |
| F10 | fixed | See next section |
| F11 | fixed (preferred) | W5 S13 cite and note: "§III, Definition 4". W6 S29b cite and note: "§VI, Proposition 7 and Corollary 3". W5 note locators now use ID plus page: S31 (slide 33) post-processing; S37 (slide 39) tail step; S27 (slide 29) composition theorem; S28–S30b composition proof. After the F10 splits, every "slide N" reference in the W5 note was remapped again by ID (see Maps) |

### F10 detail

**Removed** in `75bd624`. Each class falls back to canonical `deck.css` (card padding 32px 36px, h3 margin, math-block margin 16px 0, KaTeX display margin 1em, list line-height):

| Deck | Overrides removed |
|---|---|
| `w04-approximate-dp` | `.w4l-card` padding; `.w4l-card h3`, `.w4l-two h3`, `.w4l-qa h3` margins; `.w4l-card .math-block`; `.w4l-recall` padding; `.w4l-recall .math-block` |
| `w04-problems` | `.w4p-q`, `.w4p-recall` padding; `.w4p-recall .math-block`; `.w4p-grid/.w4p-four/.w4p-two .card` padding and their `h3` margins |
| `w05-renyi-accounting` | `.w5l-card` padding; `.w5l-card h3`, `.w5l-two h3`; `.w5l-card/.w5l-recall/.w5l-split .math-block`; `.w5l-recall` padding; **the deck-wide `.w5l-deck .math-block .katex-display { margin:4px 0 }` and the `w5l-deck` class** |
| `w05-problems` | `.w5p-q`, `.w5p-recall` padding; `.w5p-recall .math-block`; `.w5p-rec .card` padding and `h3` margin |
| `w06-dp-sgd` | `.w6l-card` padding; `.w6l-card h3`, `.w6l-two h3`; `.w6l-card/.w6l-recall/.w6l-split .math-block`; `.w6l-recall` padding; `line-height:1.45` on `.w6l-algo ol li` (S26a) |
| `w06-problems` | `.w6p-card` padding; `.w6p-card h3`; `.w6p-card .math-block`; `.w6p-rec .card` padding and `h3` margin |

**Math rescue kept, slide-scoped only (§5).** These are inline `style="margin:8px 0;"` on a math-block, or the `.wXl-tight` wrapper (math-block and p at 8px 0), on proof and derivation pages. All of them predate r2. None is deck-wide:
- `w04-approximate-dp`: S28, S29, S31, S33, S35
- `w05-renyi-accounting`: S19, S20, S21, S24, S24b, S28, S28b, S39. S24b and S28b are new split pages; each keeps the rescue of the slide it came from. S08 and S40 no longer need one.
- `w05-problems`: S07
- `w06-dp-sgd`: S18

**KaTeX display margin.** I did not add a slide-scoped KaTeX-margin rescue. §5 names only the math-block margin, so every W5 page that overflowed with the canonical 1em was restructured instead.

**Restructured at the same type size.** Removed lines are in the paired note.
- W4 S04: one sentence, "for all ordered pairs D ≃ D′". The muted line went to the note.
- W6 S06: the card became a lead paragraph and the math-block. The "large means a poor fit" heading text is in the lead.
- W6-problems S03a: the "Point:" line was removed and the heading inlined.
- W5 S04b: muted "+∞" line removed. S16: "Linear in α" line removed. S20: muted example removed. S45a: the "Write α = 1 + t" paragraph removed; its two math-blocks became one aligned block. S40: two math-blocks became one `gathered` block (bottom 595 px). This fixes the overflow that restoring the KaTeX margin caused.
- **W5 splits** (seven new pages; parent ID kept on the first page): S04a → S04a2 (p5); S08 → S08b (p11); S11 → S11b (p15); S24 → S24b (p29); S28 → S28b (p35); S30 → S30b (p38); S43 → S43b (p52).
  - Retitles: S04a "Recall: Approximate DP"; S11 "…: Pointwise" and S11b "…: Integrate". The P ≪ Q premise is on S11b, next to the integration.
  - S30b, "Proof, Step 4: Induction over T Steps", continues the composition proof (steps 1–3). The conversion proof S37–S40 numbers its own steps.
- No other deck changed its page count.

**Timing.** Each split halves its parent's minutes in the note (for example S08 1.5 and S08b 1.5; S43 1 and S43b 1). No section gains time. W5 sections stay at 15/25/35/35/10 = 120, and every pace line's elapsed value is consistent (checked by script).

## Final counts

| Deck | Pages | Note articles | r1 | Time |
|---|---|---|---|---|
| `w04-approximate-dp` | 52 | 52 | 52 | 120 |
| `w04-problems` | 27 | 27 | 27 | 60 |
| `w05-renyi-accounting` | **61** | **61** | 54 | 120 |
| `w05-problems` | 29 | 29 | 29 | 60 |
| `w06-dp-sgd` | 57 | 57 | 57 | 120 |
| `w06-problems` | 27 | 27 | 27 | 60 |
| **Total** | **253** (170 lecture + 83 problem) | **253** | 246 | 540 |

The seven added pages come only from the F10 splits. The review accepted 246 pages and allows splits that divide existing time; no minutes were added. Each deck's `1 / N` matches (W5: `1 / 61`). The W5 note meta reads "61 slides" and its recap pointer reads "slides 28–29 and 49".

## Section budgets (unchanged minutes)

All six decks keep their r1 budgets (see work-r1). W5 pages moved:

| W5 section | Slides | Pages | Min |
|---|---|---|---|
| Accounting question | S01–S06 | 1–8 | 15 |
| Rényi cost | S07–S14 | 9–18 | 25 |
| Gaussian composition | S15–S32 | 19–40 | 35 |
| Reported guarantee | S33–S46b | 41–57 | 35 |
| Synthesis | S47–S49 | 58–61 | 10 |

## ID → page maps

The W4, W4-problems, W5-problems, W6 and W6-problems maps are unchanged from work-r1. New W5 map (the note articles carry the same IDs in the same order):

`w05-renyi-accounting` (61): 1=S01 · 2=S02 · 3=S03 · 4=S04a · 5=S04a2 · 6=S04b · 7=S05 · 8=S06 · 9=S07 · 10=S08 · 11=S08b · 12=S09 · 13=S10 · 14=S11 · 15=S11b · 16=S12 · 17=S13 · 18=S14 · 19=S15 · 20=S16 · 21=S17 · 22=S18 · 23=S19 · 24=S20 · 25=S21 · 26=S22 · 27=S23 · 28=S24 · 29=S24b · 30=S25a · 31=S25b · 32=S26 · 33=S27 · 34=S28 · 35=S28b · 36=S29 · 37=S30 · 38=S30b · 39=S31 · 40=S32 · 41=S33 · 42=S34 · 43=S35 · 44=S36 · 45=S37 · 46=S38 · 47=S39 · 48=S40 · 49=S41 · 50=S42 · 51=S43 · 52=S43b · 53=S44 · 54=S45a · 55=S45b · 56=S46a · 57=S46b · 58=S47 · 59=S48a · 60=S48b · 61=S49

To map a review-r1 page in W5, look up its ID in the work-r1 map and find that ID here.

## Checks (at `75bd624`; the report head changes only log files)

- `checks/w4l w4p w5l w5p w6l w6p _check.py`, `python3 -I` from the repo root: ALL PASS each, including the new F02 checks.
- **ID sequences.** `w5p_check.py` and `w6p_check.py` assert that the deck, note and comment ID sequences agree. The other four checks verify numbers and budgets only. The leaf outline's wording overstates this (pre-existing since r1; I'll correct it at your call). I checked all six decks with my own script instead: deck IDs = slide comments = note article IDs = note comments, same order. Headings are 1…N.
- `scripts/lint-deck.py`: ok on all 12 files.
- Element budget (`budget.py`: ≤5 body elements, ≤3 display-math rows): no flags on any deck.
- `live-footer.sh`: no overlap on any deck. `print-scale.py`: 960 × 540 pt, pages 52/27/61/29/57/27.
- `scripts/outline-lint.py`: 0 stale pointers. 7 pre-existing ambiguous-basename warnings, outside this job. Leaf, lectures and root outlines were remapped by ID; the W5 rows and theorem pointers are updated (recap S18–S24b, proof S28–S30b).
- **Notes at width 430.**
  - `note-narrow.sh`: 0 unclipped overflows in all six notes.
  - `note-scroll.sh`: no scroll containers apart from KaTeX's hidden MathML spans, plus 1–2 px internal KaTeX glyph rounding.
  - KaTeX errors: none.

## Render coverage

- **All 253 pages** rendered at `-r 60` at `75bd624`. Every contact sheet was read once (45 tiles), which covers every style-affected page and all neighbours across all six decks.
- **Focused 100 dpi checks:** W4 p28 (F08 contours); W5 p48 (S40) and p58 (S47).
- **Bottom edge (`bottom.sh`).** No new overflow; every page that overflowed after the spacing restore is fixed.
  - Still overflowing, unchanged since r1: W4 S06a, S28, S32; W6 S10. The r1 audit and this full render show no visible overlap with the footer.
  - Near the edge, also unchanged since r1: W4 S23 at 683, W5 S09 at 676, W5-problems S07 at 680.
- **Minor findings left as they are (my call):**
  - W5 p58 (S47): small inline fractions inside the flow boxes, unchanged since r1.
  - The r1 list of one-word cite wraps and flush muted lines still applies.
  - No new blocking issue was found.

## Deviations (my authority)

- The seven W5 splits and the moved lines listed under F10, with the reason for each.
- No KaTeX-margin rescue: splits instead (see F10).
- **Unflagged and unchanged:** the scoped `.diagram-box` padding in the flow and two-column figures (W4/W5/W6, 10–12px × 10–18px against canonical 14px 22px). These are figure boxes, not prose cards, and review-r1 did not list them. They are not part of F10. Tell me if you read §1 differently.

## Plan issues for slides-review

- **Counts:** 253 pages (W5 61) to confirm. The time is unchanged.
- **Leaf outline wording:** it says every check verifies the ID sequences. Should I narrow the sentence, or extend the four checks? Neither is done yet.

## Unverified facts

None new. The F01–F11 wording follows review-r1, E17–E21 and `hw3.tex` lines 251–255. The r1 list of illustrative or own-derivation items still holds.

## Not touched

`work-r1.md`, historical sources (`exam/`, `overleaf/`, archive), folder 1 including F09, `reference/`, `scripts/`, `main`. No PR.
