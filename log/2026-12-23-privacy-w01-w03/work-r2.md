# work-r2 — 2026-12-23-privacy-w01-w03

**Branch** `2026-12-23-privacy-w01-w03`. **Reviewed head** `cf63f22`. **Review head for r2**: the commit that adds this file (SHA in the pointer message). It is log-only on top of content head `ebdb89d`. `work-r1.md` and `review-r1.md` are unchanged.

All findings F01–F07 are accepted and fixed as specified. Both F08 wordings are taken. I do not disagree with any finding.

## Commits since cf63f22

| SHA | Kind | Purpose |
|---|---|---|
| `d4d8872` | log | Copy of review-r1; job.md/evidence.md refreshed (E13–E15); parent job.md refreshed |
| `b92b097` | content | F08b, W2 problems S07 |
| `c65e2c3` | content | Package B: F01, F05 5.14–5.18, F07 (`.w1p-ask li`) |
| `0928f7e` | content | Package C: F02, F05 5.19–5.21, F06.2–3, F07 (`.w3l-tag`) |
| `e62aa9b` | content | Package D: F03, F04, F05 5.22–5.23, F07 (`.w3p-solve li`) |
| `f311e7a` | content fix | Integrator: W3 lecture S20 induction chain (see F06.2) |
| `19e6333` | content | Package A: F05 5.1–5.13, F06.1 |
| `f585fbe` | content | F08a, W1 lecture S20 |
| `2a22b52` | content | Integrator: W1 problems S12/S13 element budget (not in review; see below) |
| `ebdb89d` | outlines | Leaf, lectures and root OUTLINE counts, page ranges and line pointers |

The four packages ran in separate worktrees from `cf63f22`, each with its own class prefix (`r2a-`, `r2c-`, `r2d-`; package B needed none). I merged them by cherry-pick and checked every changed page myself.

## Findings

Pages are new pages at `ebdb89d`. Old pages refer to `cf63f22`.

### F01 — ε/k (W1 problems S14, old p16 → p16)
The excluding line is now "ε/2 suffices: only two bits change, each factor ≤ e^{ε/2}". The separate warning stays as the muted line "Not ε per changed bit: two factors e^ε give e^{2ε}". The note now accepts ε/k: it is valid, conservative for k>2 and identical at k=2 (E13), and no optimality claim is made. `p2_check` gained an exact check (n = 1, k = 2, 3, 4): the per-bit ε/k worst ratio e^{2ε/k} ≤ e^ε, with equality only at k = 2.

### F02 — freshness premise (W3 lecture)
S06 p6, S07 p7, S09 p10 and recap S41 p45 now state "fresh coins, independent of D and M's coins". F receives only Y on p6 and p7. The note messages and theorem explanation carry the same wording. The S09 note explains both uses: conditioning on U leaves M's law unchanged, and the seed weights ν(u) are the same in both worlds.

### F03 — approximation vs error (W3 problems)
- **S17a p22.** The card reads "Leading-order approximation: 1/(nε²), not an exact finite-ε formula". The central exact factor 2 is kept. The strict-inequality detour is removed from the card.
- **Labels.** Source labels on S01 p1, S18a p24 and S18b p25 say "clarification", not "correction". S17a's cite is "As in the original small-ε solution".
- **Note and outline.** The S01 and S17a notes were updated to match. Leaf OUTLINE line 95 is replaced with the wording the review asked for. It also records the S05a/S05b adaptation.
- **Correcting work-r1.** work-r1 ("Historical corrections" and "Plan issues") called the midterm's part (c) intermediate an error with a missing factor 2. That characterization is withdrawn. The original keeps the 2 in the variance equality. Its intermediate 1/(nε²) is a valid leading-order approximation. The only real distinction is approximate versus exact finite-ε equality (E15).

### F04 — historical stem (W3 problems S05a p5, S05b p6)
- **S05a**, "Adapted Prompt: One Fraction, Two Trust Models": setting and bit meaning → target fraction → central vs local trust diagram.
- **S05b**, "Adapted Prompt (a): Central Setup, Two Tasks": central setup (fixed data, public n, replace-one) followed by two separate cards, "Task 1 · Noise law" and "Task 2 · Variance".
- **Wording and labels.** The original wording, with its source, is now only in the S05a/S05b notes. Cites read "Adapted from Midterm 2026 Q1"; no "verbatim" label remains.
- The slide count is unchanged; the stem fitted on the two existing pages.

### F05 — element budget
Split rule: the existing ID stays on the first page and the new page gets a new ID (`S05` → `S05b`, `S24a` → `S24a2`).

| Item | Old | New | Change |
|---|---|---|---|
| 5.1 | W1L S04 p4 | S04 p4 | Table transposed to two rows (five synthetic records, count 2 kept); use of the count shown as a flow (`.r2a-flow`) |
| 5.2 | W1L S05 p5 | S05 p5 + **S05b** p6 | Two-count table / subtraction and conclusion |
| 5.3 | W1L S13 p14 | S13 p15 | Duplicate explanation removed; takeaway title "e^ε caps a ratio, not a disclosure probability" |
| 5.4 | W1L S14 p15 | S14 p16 + **S14b** p17 | Zero-event reasoning / product-vs-ratio comparison |
| 5.5 | W1L S15 p16 | S15 p18 | Duplicate prose removed; both neighbour counts and the event kept |
| 5.6 | W1L S17 p18 | S17 p20 | Setup moved into the title "Four parts of a guarantee, for one randomized bit" |
| 5.7 | W1L S22 p23 | S22 p25 + **S22b** p26 | Calibration / truth-to-flip check; illustrative ε = ln 3 stated on both |
| 5.8 | W1L S24a p25 | S24a p28 + **S24a2** p29 | Output-probability table / ordered-pair ratios |
| 5.9 | W1L S28c p32 | S28c p36 + **S28c2** p37 | Shared-factor table / C(y) defined and used, positivity kept |
| 5.10 | W1L S32 p38 | S32 p43 | Redundant prose removed; fixed-D qualifier kept |
| 5.11 | W1L S35b p44 | S35b p49 | Substitution table replaced by a short substitution statement (`.r2a-after`) |
| 5.12 | W1L S37 p46 | S37 p51 + **S37b** p52 | Parameter table / sample-size calculation; "sufficient, not optimal" kept |
| 5.13 | W1L S38 p47 | S38 p53 | Trade-off line moved into the title "Recap — smaller γ: smaller ε, larger required n" |
| 5.14 | W1P S02b p3 | S02b p3 | Point line removed; title "Recall: Binary RR Keeps the Truth With Probability ρ" |
| 5.15 | W1P S07 p9 | S07 p9 | Title "Solution: One Report's Largest Ratio Is e^ε"; one setup line with the ordered a ≠ b scope |
| 5.16 | W1P S09 p11 | S09 p11 | Title "Three Symbols: Largest Ratio Is 3 = e^ε"; the k = 3, ε = ln 3 illustration line is kept; duplicate check line removed |
| 5.17 | W1P S16 p18 | S16 p18 | Title "Numerical Check: Only (1,0) Reaches 9 = e^ε"; worst-case description moved to the note |
| 5.18 | W2L S21 p21 | S21 p21 + **S21b** p22 | Calibration (b = 0.001 is a scale, not an error bound) / 95% threshold 0.002996 |
| 5.19 | W3L S13 p14 | S13 p14 | Step label removed (F07); title "Proof Step 1/3: Factor the Transcript" |
| 5.20 | W3L S30a p31 | S30a p31 + **S30a2** p32 | General preimage-count uniformity proof / n = 4, m = 2 table |
| 5.21 | W3L S35 p38 | S35 p39 | Duplicate commentary (the q = 1 line) moved to the note; small-ε scope and numbers kept |
| 5.22 | W3P S10 p13 | S10 p13 | Attempt instruction and work time merged into one line; fixed-bit table and recall kept; title "Student Attempt: Does the Bit Change the Variance?" |
| 5.23 | W3P S18b p25 | S18b p25 | The approximate-500,000 comparison is in the title "Exact Need Falls Just Below 500,000" and the note; the integer-ceiling line is kept |

**Extra (not in review).** My element counter flagged two more slides at 6 elements: W1 problems S12 p14 and S13 p15. On each, the "Point" line was moved into the title. The new titles are "Student Attempt: Find the Changed Bits, Then the Parameter" and "Two Bits Change: Old Position Drops, New One Rises". The counter was run over all six decks at `ebdb89d` and flags no slide.

### F06 — three-row math ceiling
1. **W1L S29c, old p35 → p40.** The recap is now three labelled rows. The rows carry outline-step labels (1,2,4), (3) and (1,2,4), and the final event inequality is preserved. The full chain is in the note. The ∎ moved out of the cite on S29c, and on S25 p31.
2. **W3L S20 p21, three rows.**
   - The display has three rows: the hop-i bound, the induction-on-i bound, and the final i = s row ending ≤ e^{tε}Pr[M(D′)∈T] with "ε ≥ 0" as its annotation. The setup line keeps s ≤ t.
   - Package C's first version chained the rows with an invalid ≤ between rows 2 and 3, and its annotations overflowed. I corrected both in `f311e7a`.
   - The note now derives row 2 from row 1 and the (i−1)-hop bound, then takes i = s with D₀ = D and D_s = D′.
3. **W3L S33, old p36 → p37.** Three rows: condition, blend, and align with the final equality c P′ folded in. The reverse-world argument is kept in the highlight ("Swap D and D′").

### F07 — canonical typography
- **List line-height.** `.w1p-ask li` (W1P) and `.w3p-solve li` (W3P) no longer override line-height.
- **W3L proof stages.** The `.w3l-tag` rule and its 12 stage paragraphs are removed. The step sequence now lives in the titles ("Proof Step k/3" on pp14–16, "Proof Step k/4" on pp28–37).
- No type size or line-height was reduced anywhere. Pressure was relieved only by splits and by moving content to titles or notes.

### F08 — taken
- a. W1L S20 p23 title: "The endpoints sacrifice utility or privacy" (deck and note).
- b. W2P S07 p7 muted line: "Failure holds for every ε > 0, including ε > 6 (noise narrower than one count)".

## Preferences and judgment calls
- W3P S16 title "Student Attempt: Keep the Factor Two" is kept. The factor 2 is in the central variance, which F03 says to keep.
- W3P S18a's κ(ε) < 1/2 line is kept. It is the content of the exact finite-ε clarification, and the slide is within budget.
- Table headers keep their native component size (F07 scope note).

## Counts, IDs and sections

| Deck | Slides r1 → r2 | Time | Sections (min) | New IDs |
|---|---|---|---|---|
| `w01-dp-randomized-response` | 49 → 55 | 120 | pp1–10 / 11–20 / 21–41 / 42–52 / 53–55 = 20/30/40/20/10 | S05b, S14b, S22b, S24a2, S28c2, S37b |
| `w01-problems` | 20 | 60 | unchanged | — |
| `w02-private-mechanisms` | 49 → 50 | 120 | 10/40/40/20/10; Numerical releases now pp5–22 | S21b |
| `w02-problems` | 21 | 60 | unchanged | — |
| `w03-privacy-properties` | 46 → 47 | 120 | 10/50/35/15/10; Hidden subsampling now pp23–39 | S30a2 |
| `w03-problems` | 27 | 60 | unchanged | — |

There are 220 pages in total. No ID was renamed, deleted or merged. In every deck, the deck ID sequence, the note article ID sequence and the comment IDs are identical and unique. `1 / N` and the note `<h2>` numbers run 1…N. Note elapsed time ends at 120/60. Contents ranges and in-deck page cross-references were renumbered. The full page/ID/line/title tables are reproducible with `pv1-scratch/p7/leaf.py` and are reflected in the leaf OUTLINE section rows.

**Outlines (`ebdb89d`).**
- **Leaf.** Updated: file-table counts, every section's page and line range, the theorem line pointers, the split-ID convention, the W1 problems correction locus (S14–S15), and the line-95 replacement.
- **`lectures/OUTLINE.md`.** Weekly counts updated.
- **Root topic lookup.** Line pointers updated.
- **Course `OUTLINE.md`.** Carries no counts; unchanged.

`outline-lint`: 0 stale pointers. Its 7 warnings are pre-existing ambiguous basenames in other folders.

## Checks (at `ebdb89d`)
- `lint-deck.py`: all 12 files ok.
- `checks/p1…p6_check.py` (`python3 -I`): all PASS, 0 FAIL lines (p1 "ALL 29 CHECKS PASS").
- Element-budget counter (stdlib parser, applies the review's table-row rule): no slide over 5. Run on `cf63f22`, it flags exactly the review's 23 F05 items and 3 F06 displays, plus W1P S12/S13.
- `live-footer.sh`: 0 OVERLAP in all six decks. `print-scale.py`: 960 × 540 pts in all six decks.
- Notes at 415 px: `note-narrow` reports 0 unclipped overflows in all six; `note-scroll` shows 0 `ox=auto|scroll` outside KaTeX MathML.

## Render check (`-r 60`, read by me)
- **W1 lecture.** pp4–6, 15–18, 20, 23, 25, 26, 28, 29, 31, 36, 37, 40, 43, 50–53.
- **W1 problems.** pp3, 9, 11, 14–16, 18.
- **W2 lecture.** pp21–22.
- **W2 problems.** p7.
- **W3 lecture.** pp6, 7, 10, 14–16, 21, 28–37, 39, 45.
- **W3 problems.** pp1, 5, 6, 13, 22, 24, 25.

No overflow, overlap, raw KaTeX, cite/counter collision or 4+-line prose block.

## Unverified items
- The midterm solution page locators ("printed pp. 1–2"; "midterm26.pdf p. 2, part (c)") come from the r1 build and E15. I did not re-open the PDF this round.
