# work-r2 — 2026-12-22-infotheory-w01-w03 (folder 1: 01-entropy-lossless)

Answers `review-r1.md` (revise). All six plan-issue decisions applied; lecture 90 / problem 40 totals unchanged.

## Commits (after `d0231c4`)

| Step | Commit |
|---|---|
| Record review-r1; refresh job.md, evidence.md (requests.md, plan-v1.md unchanged) | `49b9a0c` |
| Package q2, lecture 2 (F01 F06 F07 F08 F13 F18) | `d092e58`, merged `3508bf9` |
| Package q3, lecture 3 (F02 F09 F14 + S33a cite) | `2dfc703`, merged `bd7baa1` |
| Package q4, problem sessions (F03 F10 F16 F17 F18 F19 F20) | `6c54ebc`, merged `8ff1f69` |
| Package q1, lecture 1 + chart (F04 F05 F11 F12 F15) | `0854278`, merged `b780b1f` |
| **Revision commit** (integration: leaf/root OUTLINE, L3 S33a note, L2 S08 wording) | `9f18d4e` |
| This report + refreshed record | the commit in the pointer |

Content diff for review: `git diff d0231c4 9f18d4e`.

## Findings → disposition

| ID | Disposition | Where |
|---|---|---|
| F01 | Fixed. Theorem and recap say: rates > H achievable, rates < H impossible (strong converse), R = H not addressed. Note adds the uniform-binary example for the boundary. | L2 S31 (p33), S39 recap (p41), note |
| F02 | Fixed. S25 claims only termination overhead < 2/n; no statement about how H(pₙ)/n or D(pₙ‖qₙ)/n move with n. Note gives a first-symbol-only mismatch example in which D(pₙ‖qₙ)/n does vanish, so the slide makes no general claim either way (checked in `checks/l3-check.py`). | L3 S25 (p26), note |
| F03 | Fixed. "21 expected code bits for 20 expected source symbols"; tuple entropy = string entropy = 21 (bijection), not 20 × 1. Exam quote keeps "souce [*sic*]". Asserts added to `checks/problems-check.py`. | P3 S11a, S11b, S12, S13 (p11–14), note |
| F04 | Fixed as decided. S32 has Measured / Not measured cards: "Theory, one source and one unit: CE = H + D with H fixed"; "A finite-sample estimate: identifies neither H nor D". | L1 S32 (p34), note |
| F05 | Fixed. S29 ("Compare the Same Evaluation Task") leads with "Fix the evaluation; convert only the units", adds "Common unit: exact bits per byte of the same text" and "Converting units never equates two protocols"; the later summary line reads "Fix data and protocol; convert units before comparing". | L1 S29 and its summary line |
| F06 | Fixed. Achievability uses an integer index count with the floor chain shown; unused indices map to a fixed string; note gives the n = 1 counterexample to the un-floored count. Check line in `checks/l2-check.py`. | L2 S32–S33 (p34–35), note |
| F07 | Fixed with block notation: E[ℓ(Xⁿ)] < CE(pₙ, qₙ) + 1 for Shannon lengths from qₙ. | L2 S38 (p40), note |
| F08 | Fixed. Support ≥ 2 outcomes stated where the bounds need it. On S08 (Kraft, no p in the statement) I wrote "Source symbols: m ≥ 2. Positive integers ℓ₁,…,ℓₘ, one each." — my wording, see judgment calls. | L2 S08, S17, S18, S39 |
| F09 | Fixed. Pinned PDF (pdftotext line 181) prints −⌈log ρ(x₁:ₙ)⌉ + 1; our construction is named the contained-cell construction and is not attributed to the paper. | L3 S20–S22 cite/notes |
| F10 | Fixed: "Decoder reads X₁, then ten unary terminators". | P3 S09 (p9) |
| F11 | Fixed. Equation reflowed into a two-line sum (no type change). | L1 S10 |
| F12 | Fixed. Three-row block plus a one-line mass step. | L1 S21 |
| F13 | Fixed by split: S10b → S10b1 / S10b2 (1.5 + 1.5 min). | L2 p11–12 |
| F14 | Fixed by split: S27 → S27a (steps 1–2) / S27b (steps 3–4), crop-only panels of Delétang Fig. 1 (`figures/l3-deletang-fig1-steps12.png`, `-steps34.png`; boxes in `figures/PROVENANCE-l3.md`); full figure stays in the note. 2 + 2 min. | L3 p28–29 |
| F15 | Fixed by split: S31 → S31a overview (no model names), S31b early-window zoom, S31c recent-window zoom, all re-rendered from the source spec; chart type 26 px axis titles / 21 px ticks and milestones. 4 min → 2 + 1 + 1. | L1 p31–33; L3 S33a uses the overview |
| F16 | Fixed: table transposed to fit the 430 px note. | P1 note S05 |
| F17 | Fixed: `&times;`. | P2 S03 |
| F18 | Fixed: no scratch paths; all references point to tracked `checks/l2-check.py`, `checks/l2-s22-bars.py`, `checks/problems-check.py`. | L2, P1–P3 notes |
| F19 | Fixed by split: S02 → S02a / S02b, quote verbatim (midterm26.tex lines 76–80), 1.5 + 1.5 min. | P2 p2–3 |
| F20 | Fixed: "Every run ends almost surely". | P1 S08 (p8) |

## Slide mapping changes (ID → page)

| Deck | Slides | Mapping |
|---|---|---|
| lecture01 | 37 → 39 | S01–S30 p1–30; S31a p31, S31b p32, S31c p33; S32–S37 p34–39 |
| lecture02 | 41 → 42 | S01–S10a p1–10; S10b1 p11, S10b2 p12; S11–S40 p13–42 |
| lecture03 | 38 → 39 | S01–S24b p1–25; S25 p26; S26 p27; S27a p28, S27b p29; S28–S33a p30–35; S33b p36; S34–S36 p37–39 |
| problems01 | 14 | unchanged |
| problems02 | 13 → 14 | S01 p1; S02a p2, S02b p3; S03–S13 p4–14 |
| problems03 | 14 | unchanged |

Every split slide's note article carries the same ID, same order. Pace lines redistribute the original minutes; section subtotals in each note intro unchanged (L1 Prediction metrics 35.5, L2 Prefix codes 27.5, L3 LM compression 24, P2 Question and sample space 15.5).

## Judgment calls (my authority, reported)

- L2 S08: the reviewer's "support ≥ 2" reads awkwardly in Kraft's statement, which has no p; I state it as m ≥ 2 source symbols with one positive integer length each.
- F14 crop labels render at about 20–21 px at display size: they meet the 1.25 rem floor but sit below body size. Cropping the paper's figure is the most we can do without redrawing it.
- L3 S33a note: the old "native 12–14 px" sentence was stale after the chart rebuild; it now says the slide uses the overview (model names omitted; lecture 1 shows them in two zoomed panels), with 26 / 21 px chart type. The cite says "model-name labels omitted in this overview".

## For confirmation

- L1 S31b / S31c titles are read off the spec data (checked by `figures/l1-check-numbers.py`); please confirm the wording is acceptable as a data claim.
- L1 S31a: the "?" band label comes from the source spec and appears in the original capture; kept as published.

## Checks run (at `9f18d4e`)

- `lint-deck.py` on all 12 files: ok.
- `outline-lint.py`: 0 stale/missing pointers across 43 OUTLINE files, 7 warnings (ambiguous basenames in other courses, pre-existing). Scope note: the missing absolute path the reviewer saw in `courses/trustworthy-ai/OUTLINE.md:333` (`/workspace/agent/lec09/r4/build_deck.py`) exists in my environment, so it does not fail here; it is pre-existing, outside this job, and unchanged.
- Exact checks, all pass: `figures/l1-check-numbers.py` (ALL OK), `checks/l2-check.py` (exit 0), `checks/l3-check.py` (pacing and IDs match meta, 39 slides), `checks/problems-check.py` (ALL CHECKS PASSED).
- Render at -r 60 of every page of all six decks after merge; L2 p8 re-rendered after the S08 edit. No overflow, overlap, broken KaTeX or cite collisions.
- Narrow notes: new checker reporting any unclipped element whose right edge passes a 430 px page. All six notes: 0 overflows. Why r1 missed F16: the r1 check looked only at scrollWidth of KaTeX/pre/table at a wider window, so a wide table inside a scrolling parent passed. The new checker reproduces the reviewer's 554 px on the old problems01 note.
- Grep: no scratch paths, no "boundary open".

## Unverified (carried over from r1)

- Kraft (1949), McMillan (1956), Shannon (1948) venue/year citations taken from the archive, not re-verified.
- Howard & Vitter finite-precision claim reported only as cited by Delétang et al.
- OpenAI chart colours approximated.
