# work-r1 — 2026-12-23-infotheory-w11-w12-clarity (plan-v1)

Branch `2026-12-23-infotheory-w11-w12-clarity`, baseline `6a7fd44`. There is no PR and no merge. The parent branch and PR 86 stay at `6a7fd44`; W13–W14 are untouched.

## Commits (after `6a7fd44`)

| Step | Commit | State |
|---|---|---|
| Record: plan-v1, child job/requests/evidence, parent living files, W9–W10 job.md | `78574d6` | pushed earlier |
| P1 lecture11 42 → 69 | `b888f19` | pushed with this report |
| P2 lecture12 38 → 65 | `73f9853` | pushed with this report |
| P3 problems11 22 → 33 | `4c0ee32` | pushed with this report |
| P4 problems12 21 → 32 | `9daf48c` | pushed with this report |
| Merges of P1–P4 | `dd0ebf3`, `f983c99`, `3a785b1`, `0cf03fa` | pushed with this report |
| Integration fix: L11 S19b premise, S36a limitations | `e75f437` | pushed with this report |
| Print-scale fix: L12 S04a label | `5efc9ff` | pushed with this report |
| Integration: outlines, note wording and title fixes | `bc7c3e0` | pushed with this report |
| Record: this report, refreshed job.md | the commit in the pointer | pushed, in review |

Content diff: `git diff 6a7fd44 bc7c3e0 -- courses OUTLINE.md` (16 files, +3203/−1269). Inside the target folder: the 8 W11–W12 HTML files, the 4 local check scripts and the leaf `OUTLINE.md`. Outside it: see "Protected diff".

## Packages

Four parallel workers, one per deck/note pair, each in its own worktree with its own CSS prefix (`ib11`, `c11b`, `p11`, `p12`). I merged them and did the shared surfaces and the cross-package reconciliation myself.

Every plan §5 row is implemented with its listed child IDs, order and minutes, including the nested splits (L11 S28a1–S29b2; P11 S05a1–S05b2). No extra split was needed. Deck IDs = note IDs = plan §5 IDs, in order, on all four pairs.

**Title differences from the plan's proposed titles** (deck comment, h2, note comment and note h2 agree, apart from `&ndash;` written as an entity in two L11 deck comments):

- L12 S13b, S14a, S14b and P11 S11a: «Proof: …» → «Proof (continued) — …». These pages continue the proof begun on the previous page; the prefix says so.
- P11 S19b: «This Overlap Leaves …» → «Overlap Leaves About 0.189 Bits of Source Information» (fits one line).
- P12 S12b: «X12» typeset as `$X_{12}$`; math letters in L11 titles typeset as math (S05a, S07a, S08a, S10a/b, S17a/b, S22a, S25a, S38a).
- Dividers, title and closing slides keep the baseline titles.

**Package notes and my corrections at integration:**

- **P1 (L11).** P1 dropped the Y–X–T premise from S19b and moved the S36a limitations line to the note. Both are required main content (plan rows S19b, S36a), so I restored them in `e75f437`, with matching note text. P1 moved three explanations from the main slides to the note, and each one is in the note: the E24 ratio nuance (frozen m in the ratio versus in m ln m) to the S28b2 note; the full joint table to the S06b note (S06b still shows all joint probabilities on main); the I(X;Y|T) equivalence to the S15 and S18 notes. The S08b SVG viewBox was cropped to the drawn content; no coordinates changed.
- **P2 (L12).** New muted line on S22a, «All quantities finite; λ ≥ 0» (the scope of the identity, as in the note). Other main-slide additions: S33b sampled-surrogate panel, S35a ln 4 example, the S16 bar-axis label, and new original illustrative SVGs, among them S09b and S11a/b. `check-vib.py` now also checks the S09b bars, regenerates the S11a paths, and checks per-slide minutes against the plan. E23 locators are in the notes, and the Alemi heading reads «§3 Method» (E26).
- **P3 (P11).** The exam question fragments stay in source order across the split cards (S04a/b, S05a1–S05b2, S06, S09, S15). Joined in order, they are token-identical to the baseline quotation.
- **P4 (P12).** P4 restored two «(10 points)» fragments and the «:» after «Prove that». I verified them against `courses/infotheory/overleaf/hwexam/midterm25.tex` L274–286. `check-problems12.py` Part E now checks the deck/note structure and that the quoted P3(a)/(b) fragments, joined in slide order, reproduce the source. It includes a reordering mutation that must fail.
- **Check scripts:** the edits widen the ID regexes, follow the renames, and add assertions. None are removed or loosened. The `check-ib.py` docstring and comments still use baseline group IDs (S07, S10, S22, S36); these are comments only.

## Print-scale regression and fix (`5efc9ff`)

In the print render at `e75f437`, every L12 page was shrunk. Bisection showed it needs S04a and S04b together. The cause is S04a's right-hand label `.fl-r` at `left:99.8%` with `translate(-100%)`. Its untransformed box overflowed the page, and Chrome shrank the whole printed document to about 94% to fit it. Fix: right-anchor the label (`right:0.2%; transform:translate(0,-50%)`), L12 line 163. Same position on screen.

Verification with `print-scale.py` (Chrome print → PDF; page size, title-page text yMax, median left text edge):

| Deck | `6a7fd44` | `e75f437` | `5efc9ff` |
|---|---|---|---|
| L11 | 42 pp 960×540, yMax 439.69, minX 43.44 | 69 pp, same values | 69 pp, same values |
| L12 | 38 pp 960×540, 439.69 / 43.44 | 65 pp, **414.20 / 40.92** | 65 pp, 439.69 / 43.44 |
| P11 | 22 pp 960×540, 411.08 / 43.44 | 33 pp, same values | 33 pp, same values |
| P12 | 21 pp 960×540, 411.08 / 43.44 | 32 pp, same values | 32 pp, same values |

All four decks now print at baseline scale.

## Mapping, counts and times

| Deck | Baseline | Final | Minutes | Section minutes |
|---|---|---|---|---|
| L11 | 42 | 69 | 90 | 2 / 22 / 24 / 34 / 8 |
| L12 | 38 | 65 | 90 | 2 / 14 / 24 / 25 / 25 |
| P11 | 22 | 33 | 40 | 1 / 8.5 / 14.5 / 16 |
| P12 | 21 | 32 | 40 | 1 / 14 / 15 / 10 |

Total 123 → 199 pages, the plan targets. Series inventory 1234 → 1310 (905 lecture + 405 problem), 28 pairs. Every baseline group's child minutes sum to the baseline minutes (plancheck: 0 bad groups on all four decks). Work pauses unchanged: P11 S06 2, S09 5, S15 4; P12 S06 5, S13 5. Footer `1 / N` equals the slide count on all four decks.

The full final ID → page map is in the leaf `OUTLINE.md`, «ID → page map».

## Outlines (`bc7c3e0`)

- **Leaf:**
  - status and page counts;
  - an ID → page map for all 199 pages;
  - section tables with every slide title and line ranges (start = first slide's opening `div`, end = last slide's closing `div`);
  - every theorem/proof/example/answer pointer recomputed;
  - Prerequisites rewritten with the E23 current locators (L01, L04, L05, L06, L09 IDs and pages);
  - a new «Scope by result» paragraph replacing the blanket «finite-positive laws» sentence: the finite relevance identity allows zeros on unused pairs; the strictly positive interior encoder is for the derivative; the qualified continuous VIB rate identity assumes a shared r, domination and finite R_r; the BA recall assumes finite Y and finite C;
  - archive attribution E19 kept, E20 stated (the archived proof p22 L297–303 already shows the exact gap);
  - «§3 Method» (E26);
  - historical mapping with the new ID ranges.
- **Series `lectures/OUTLINE.md`:** W9–W10 now reads «clarity approved at fd9475e, closeout/integrated 6a7fd44»; W11–W12 reads «clarity revision in review»; inventory 1234 → 1310 (851 → 905 lecture, 383 → 405 problem).
- **W9–W10 leaf:** status line only, same wording.
- **Root:** L80 → `lecture11-information-bottleneck.html:456, :468-518, :558, :669, :700-842, :939`; L81 → `lecture12-supervised-vib.html:467, :482-520, :694, :718, :870`; L82 → `problems11-js-information.html:346-371, :462, :472`. I checked each line against its slide `div` (S15, S16a–S18, S20b, S26, S28a1–S32b, S36b; S12b, S13a–S14b, S21a, S22a, S27b; S10b–S11b, S16b, S17).
- **`courses/infotheory/OUTLINE.md`:** unchanged; it carries neither the inventory nor line pointers.

Semantic pointer check (each pointer starts at the named slide's `div` and ends at the last named slide's closing `div`): 58 of 60 pass automatically. The other 2 (`S31a–c :955-1025`, `S19a/b … :494-516`) use a form the checker does not parse; I checked them by hand against the ID table, and both are correct.

## Checks (at `bc7c3e0`)

- **Check suites:** check-ib, check-vib, check-problems11 and check-problems12 all print ALL CHECKS PASSED.
- **`lint-deck.py`:** ok on all 8 HTML files.
- **`outline-lint.py`:** 0 stale or missing pointers. The 7 warnings are pre-existing and in other folders (`courses/infotheory/OUTLINE.md`, privacy, trustworthy-ai).
- **IDs:** deck = note = plan, in order, on all 4 pairs (69/65/33/32). Note h2 numbers equal the final pages.
- **Live probe (1280×720):** no cite/counter overlap on all 4 decks.
- **Main pages:** I read all 199 pages (L11 69, L12 65, P11 33, P12 32) from the Chrome print PDF at `-r 60` (tiles, 800×450 per page), the repo's audit resolution, not native projector size. I found no overflow, overlap, footer or cite collision, raw LaTeX, or clipped figure. L11 p61 and L12 p63 have two-line titles that fit. Main slides are unchanged since `5efc9ff`; `bc7c3e0` touches notes and outlines only.
- **Paired notes:** all 199 articles read against their slides (one pass per note).
  - Counts, h2 numbers, pace lines, cumulative times and section totals agree.
  - Every page/slide cross-reference resolves.
  - Displayed numbers re-derived: L11 h(0.1), β*, 0.8 ln 9; L12 rate, R_r, C, G, L_λ, J_λ+H(Y), 0.560522; P11 0.188722; P12 1.904456 = 1.719361 + 0.185096.
  - Fixed in `bc7c3e0`:
    - L12 S08 note: «can only lower the chosen rate» → «cannot raise», which is what the exchange argument proves.
    - L12 S27b note: the archive sign-error pointer «pages 34–35» → «page 35», where the discussion is.
    - P12 S19b note: a baseline raw `<` inside display math → `\lt`, kept as two displays.
    - L11 note titles now carry the deck's math typesetting.
  - Not changed: the P12 note cites `midterm25.tex` L267–272 (quoted preamble text) and L264–273 (the whole block with its comment header and `\begin{enumerate}`). Both are correct for what they cite.
- **Narrow notes at 415 px:** `note-narrow.sh` finds 0 unclipped overflows on all 4 notes. The scroll probe finds no visible inner scroller (`overflow-x: auto/scroll`) in any of the 4 notes. The one I introduced while fixing the P12 S19b display was caught and removed before commit.
- **Historical questions:** the P11 quotation is token-identical to baseline. P12 differs only by the restored «(10 points)» ×2 and «:», both verified against the source and now machine-checked (Part E).

## Protected diff

`git diff --stat 6a7fd44 bc7c3e0 -- . ':!courses/infotheory/lectures/05-information-bottleneck'`:

- `OUTLINE.md` (root): the three W11/W12/P11 pointer rows only.
- `courses/infotheory/lectures/OUTLINE.md`: the W9–W10 and W11–W12 status cells and the inventory sentence.
- `courses/infotheory/lectures/04-variational-contrastive/OUTLINE.md`: status line only.
- `log/2026-12-23-infotheory-w11-w12-clarity/*`: this job's tracked record.
- `log/2026-12-22-infotheory-14week-refactor/{job,evidence}.md` and `log/2026-12-23-infotheory-w09-w10-clarity/job.md`: byte-identical copies of slides-review's living files, made in record `78574d6`. They still match the working folder.

Nothing under `reference/`, `scripts/`, backup, exam/Overleaf sources, other folders or other courses changed.

## Unsourced claims

None added. New main-slide text restates facts already in the baseline notes or evidence (E23/E24 qualifiers, the scope of the identities). The new SVGs are original illustrations of the stated toy laws or mechanisms; their numbers are checked by the suites. S11a is labelled «illustrative law; not a figure from Alemi et al.» (E19).

## Deviations

- The title differences listed above.
- P1's three note moves (each is in the note) and the S08b viewBox crop.
- The `check-ib.py` comments still use baseline group IDs.
- I did not copy `log/jobs/<job>/audit-plan/` (slides-review's JSON working maps) into the record; tell me if you want it tracked.

## Plan issues

None. No argument, scope, source, number, theorem or time changed.
