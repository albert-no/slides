# W4 review — round1

- Reviewed commit: **a471786d4da805e452f49d63966c67bd5dae3675**.
- Baseline: **eb1f58b960685d44f1726c8fc0f37007e30b59cc**.
- Draft head: d2d60f3; verified ID-only commit **119f4f1d9a76b4272656264f781c3c0164def4f5**.
- Verdict: **revise**. Round1 of3; F01–F08 below block approval. No preference-only revision requests.

## What matters
1. The mathematical core and application sequence are strong: retain the conditional log-loss derivation, two-order DPI proof, and parity/affine-head comparison. The archived sufficiency and strict-typicality defects are correctly repaired. A few statements/notes still overstate their hypotheses or conclusions (F01–F04).
2. Eight displayed equations still require horizontal scrolling in narrow notes. Keeping the document width fixed by a scroll container is not the DS §9 acceptance criterion (F05).
3. Several table/equation combinations and two four-row displays exceed DS §1's explicit budgets even though they fit inside the slide rectangle. Remove redundant repetition or reorganize the proof; do not shrink type (F06–F08).

## Review coverage
**PassA complete:** Albert's C01–C22, pinned original source/questions, all45 lecture slides/notes and18 problem slides/notes, main proof dependency order, qualifier/provenance checks, worked numbers and90/40-minute scope. The two historical problem sources and quoted dates/subparts were checked directly at the pinned commit.

**PassB complete:** all63 live pages navigated with actual ArrowRight events and inspected as rendered contacts; every page captured at1280×720 after entry animation. All45/18 page IDs visited uniquely. No content rectangle overflow, KaTeX error or citation/counter overlap detected. Both complete PDFs rendered; representative equation/table/recap print pages checked against the live render. Notes checked at430px, including visual inspection of the flagged math and a clean control article. The8 scrollable displays in F05 are actual visible horizontal scrollbars, not hidden MathML bounds.

Artifacts are reviewer scratch under `jobs/2026-12-22-infotheory-w04/render-r1/`: exact git-archive snapshot, live/PDF renders, contacts, `live-check.json`, `note-width-check.json`. Do not copy scratch into tracked logs.

Mechanical results:
-4 targeted deck/note lint passes;63 exact slide/article ID pairs, no duplicates.
- `d2d60f3..119f4f1`: stripping only the added data-slide-id attributes reproduces each of the4 draft files exactly; ID-only commit verified.
- Pinned `checks/check-w04.py` passes; main derivations also independently read, not accepted from numerical checks alone.
- Outline lint in this mount reports1 pre-existing out-of-scope trustworthy-ai absolute-path failure and7 existing warnings; no new W4 pointer failure. This differs from the executor's0-error environment result and is not a W4 blocker.
- Diff is within authorized topic/outlines/log surfaces. Folder1 content, archive, canonical notes/exams/overleaf, shared reference and scripts are unchanged; folder1 OUTLINE changed only its status line. Baseline is an ancestor of the review target.
- Tracked plan-v1, requests and evidence matched reviewer working copies before appending E13 during this review.

## Request coverage
| Request | Result at this commit |
|---|---|
| C01 | W4 refactor implemented; final approval pending findings |
| C02 | one lecture/session, scheduled120/60 with authored90/40 |
| C03 | concepts/examples/main proofs present; preserve them through layout repairs |
| C04 | M24 P1(2)(b–c), M26 P1(5) with verified source/adaptation; solutions present |
| C05 | selected core only; peripheral units omitted |
| C06 | rigorous depth retained, no deeper theory added |
| C07 | conditional classifier loss and finite representation/affine head application present |
| C08 | inherited archive preserved unchanged |
| C09 | approved course plan implemented within current W4 scope |
| C10 | no generative-model emphasis in this folder |
| C11 | theory/application repeated within the lecture |
| C12 | fulfilled in approved folder1, preserved; no redundant chart here |
| C13 | reserved for folder3; not claimed complete |
| C14 | reserved for folder6; not claimed complete |
| C15 | cumulative typicality session uses earlier taught material plus supplied definition |
| C16 | actual slide work completed for review |
| C17 | correct second topic folder; later folders untouched |
| C18 | separate lecture/problem decks, each paired with notes |
| C19 |90/40-minute totals preserved; keep totals on revision |
| C20 | sequential child branch from approved checkpoint; no early later-folder work |
| C21 | independent full content and presentation passes completed; revision required |
| C22 | no usage-limit event reported or observed; no recovery timer needed |

## Findings and self-contained changes
Paths below are repository-relative. Line numbers refer only to the reviewed SHA. Each numbered finding is one tracking ID; preserve IDs and report its disposition in work-r2. `[judgment]` marks explanation/layout choices for slides to handle directly.

### F01 — Restore the Markov hypothesis to the exact-gap statement
- **Where:** `courses/infotheory/lectures/02-mutual-information/lecture04-mutual-information.html`, **S33 / p34**, lines704–721; matching note **S33**, lines568–584.
- **Type:** fact / unmet self-contained-claim requirement. **Blocking: yes.**
- **Wrong:** the standalone slide asserts `I(A;B)−I(A;C)=I(A;B|C)` and labels equality for “any processing” without displaying the Markov condition. This identity is not true for an arbitrary triple; the dropped term is zero specifically under A→B→C.
- **Fix:** replace “Rearrange the two expansions: the exact gap” with **“Assume A→B→C. The exact information loss:”** (equivalent short wording is fine). Scope the left heading to **“Equality under the Markov condition”** rather than unrestricted “any processing”. Add the same hypothesis to the note's message/first statement. Keep the correct posterior/sufficiency direction unchanged.
- **Reason:** the condition is part of the theorem, not a detail readers should reconstruct from a preceding slide.

### F02 — Qualify finite-n typicality and the mode's exclusion
- **Where:** `courses/infotheory/lectures/02-mutual-information/problems04-typicality.html`, **S08 / p8**, line169; `problems04-typicality-note.html`, **S08**, line140, and **S17 / p17**, line254.
- **Type:** fact. **Blocking: yes.**
- **Wrong:** “at fixed n it is below1” is a universal strict claim not supplied by AEP. A wide enough window can include the entire source support. The S17 note likewise says the mode “misses the weak window by15/16 at every n”, despite S07 correctly showing membership at ε=1.
- **Fix:** main S08 → **“AEP: mass tends to1 for fixed ε>0; finite-n mass need not be1.”** In its note state that finite-n mass may equal1 or be below1 depending on source/tolerance. S17 note → **“Its information deviation from H is15/16 at every n; it is excluded exactly when ε<15/16 under the ≤ definition.”** Keep the correct0.1/1 answers and the illustrative type-count values.
- **Reason:** distinguish deviation from the entropy center, membership in a chosen window, and an asymptotic mass statement.

### F03 — Correct the average in the conditioning note
- **Where:** `courses/infotheory/lectures/02-mutual-information/lecture04-mutual-information-note.html`, **S13 / p13**, line236.
- **Type:** fact. **Blocking: yes.**
- **Wrong:** “The event B=0 (probability1/2) pulls the average down to0” contradicts both the displayed average and the immediately preceding sentence.
- **Fix:** that clause → **“The event B=0 contributes zero conditional entropy with weight1/2, making the average (1/2)·0+(1/2)·1=0.5.”**
- **Reason:**0 is one branch's entropy, not the weighted average.

### F04 — Do not call fresh-test independence necessary for a fixed map's Markov property
- **Where:** `courses/infotheory/lectures/02-mutual-information/lecture04-mutual-information-note.html`, **S34 / p35**, line591; main slide's fresh-test setup can stay.
- **Type:** fact. **Blocking: yes.**
- **Wrong:** “both are needed for the Markov property” mixes the fixed-θ statement with a random learned-parameter law. Once θ is fixed, T=fθ(X) is a function of X for any joint distribution of(X,Y); an independent fresh draw is a sufficient evaluation setup, not a necessary mathematical hypothesis for that fixed-map result.
- **Fix [judgment, explanation]:** replace the paragraph with this distinction: **“For any fixed θ, T=fθ(X) is a function of X, so Y→X→T. The independent fresh draw specifies our held-out evaluation setup. If θ is instead treated as random and may depend on the evaluated pair, the unconditioned law need not be Markov; the statement conditional on a fixed θ still holds. Giving the encoder Y directly can also invalidate the chain.”** No training/generalization unit needs to be added.
- **Reason:** preserve the clean application without turning convenient sufficient assumptions into a false necessity claim.

### F05 — Break the eight scrolling note displays into readable steps
- **Where/type:** design rule, DS §9. **Blocking: yes.**
  - `courses/infotheory/lectures/02-mutual-information/lecture04-mutual-information-note.html`: **S06 / p6** lines102–119 (two displays); **S08 / p8** lines139–159; **S10 / p10** lines176–194; **S32 / p33** lines549–566.
  - `courses/infotheory/lectures/02-mutual-information/problems04-typicality-note.html`: **S12 / p12** lines184–196; **S13 / p13** lines198–210; **S16 / p16** lines240–247.
- **Wrong:** at430px, rendered display widths exceed their available widths: lecture433/651/501/531/504 versus367/367/367/367/332; problems457/632/709 versus367. Scrollers conceal ends of equations; “0 unclipped overflows” does not establish narrow-note readability.
- **Fix [judgment]:** split each display at actual algebraic steps, using named quantities where helpful; place long support conditions/relation labels in surrounding prose. For S06 separate definition, expectation form and cell arithmetic; S08 separate sum from expectation; S10 separate the entropy equality from the expectation sum; S32 put the two chain expansions on separate lines. Problem S12 separate grouped-count and empirical-frequency forms, S13 separate subtraction from the triangle bound, S16 use a short deviation symbol and separately explained relations. Preserve all mathematics. **Do not fix by shrinking, clipping or relying on horizontal scrolling.**
- **Reason/acceptance:** every visible mathematical line must be readable within the article at430px; verify the corrected displays and neighbouring paragraphs after rendering, including displays inside the indented details block.

### F06 — Remove repeated material from three over-budget table slides
- **Where:** `courses/infotheory/lectures/02-mutual-information/lecture04-mutual-information.html`:
  1. **S06 / p6**, lines196–214.
  2. **S12 / p12**, lines321–338.
  3. **S22 / p23**, lines504–523.
- **Type:** design rule, DS §1 element budget (table rows count individually). **Blocking: yes.**
- **Wrong:** these count substantially more body elements than their outer wrapper count suggests. S22 additionally contains the expressly over-budget table+math-block+highlight combination. The PDF is clean, but fitting the rectangle does not waive the content budget.
- **Fix [judgment]:**
  1. S06: retain the joint-entropy definition, probability table and point, with H(A,B)=1.5 as a short result inside the existing mathematical exhibit. Move the right-hand term-by-term numerical expansion/zero-cell commentary to its note (already taught conventions).
  2. S12: keep the weighted conditional-entropy calculation and its table. Move the separate “Check with the chain rule” paragraph/display into the note; they repeat the same result.
  3. S22: keep the table, three-line optimal-loss calculation and population/all-predictors qualifier. Remove/move the extra “T=0 pins…” line and repeated highlight; the title and calculation already deliver the saving.
- **Reason/acceptance:** retain rigorous examples without duplicate exhibits/explanations. Count actual table rows; stay within five body elements at canonical type. Main qualifiers and90-minute total must remain.

### F07 — Simplify the XOR calculation without losing its justification
- **Where:** `courses/infotheory/lectures/02-mutual-information/lecture04-mutual-information.html`, **S27 / p28**, lines588–610; matching note S27.
- **Type:** design rule, DS §1. **Blocking: yes.**
- **Wrong:** four aligned equation rows, a three-row table, framing/explanation and a highlight; this violates both the math-row limit and table+math+highlight budget. Accepting the density flag because nothing overflows is insufficient.
- **Fix [judgment]:** retain the fair-bit/parity setup and the truth table. Condense the calculation to two rows, e.g. `I(U;V)=0` and `I(U;V|Y)=H(V|Y)−H(V|U,Y)=1−0=1`, with short “fair”/“determined” annotations if needed. Remove the repeated highlight and prose, carrying the fuller conditional-law explanation in the already detailed note. Alternatively split setup and calculation into two meaningful pages, keeping the total3-minute allocation and mapping.
- **Reason:** students should read the dependence example, not a redundant stack of its conclusion. Main still explains why the two conditional entropies are1 and0.

### F08 — Shorten the proof recap to the permitted math budget
- **Where:** `courses/infotheory/lectures/02-mutual-information/problems04-typicality.html`, **S16 / p16**, lines253–259; matching note S16 is also covered by F05.
- **Type:** design rule, DS §1 maximum three-row aligned block plus one single-line formula. **Blocking: yes.**
- **Wrong:** the recap has a four-row aligned block. It is legible and mathematically right, but exceeds the explicit structural limit.
- **Fix [judgment]:** define a short deviation symbol Δ in one line. Use a three-row recap: `Δ=|Σ(qhat−p)w|≤Σ|qhat−p|w`, then `<εΣw`, then `≤εH/p_min`, with short relation labels. The first line combines the already-proved grouping and triangle steps. Preserve strictness, hypotheses and the complete expanded proof in the note. If that first row is too wide, use a different clear split; do not shrink.
- **Reason:** a recap should make the established chain easier to scan, not repeat its longest left-hand expression on the crowded line.

## Executor plan issues and accepted deviations
1. `plan-v1.md`'s “split S07 into mapped sub-IDs” is a generic ID example, not an instruction to split that particular slide. Actual S21a/b and S40a/b are accepted; both splits advance the explanation and preserve time.
2. A multi-commit content draft before the separate ID-only commit is accepted. The requirement is attribute-only ID assignment, not a squash; verified above. Do not squash reviewed ancestry.
3. The original8→4→12 bottleneck and n=32 type-count illustration are correct bounded elaborations, accepted under E13. The finite-n overclaim must still be fixed (F02). No new plan version, argument change, extra teaching time or additional historical problem is needed.

## Next handoff
Revise only the listed findings and their dependent notes/outlines/counters; preserve unrelated approved content. Recheck changed slides and neighbours plus every corrected narrow-note display; rerun IDs/pacing/lint and source checks as relevant. Refresh living records, including newly appended E13, and submit **work-r2.md with an exact pushed SHA and F01–F08 dispositions**. No parent integration or W5–W8 work yet. No quota event detected.
