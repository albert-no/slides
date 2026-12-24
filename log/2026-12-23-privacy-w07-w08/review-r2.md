# Review r2 — W7–W8 membership inference

- **Reviewed commit:** `385f0ccfe9fe0f598256c404cc8ded80bd7deb43`
- **Teaching-content commit:** `8949a74423f50e0b6eb70e78bdef0b68222e4522`
- **Outline/check-documentation commit:** `7a9593073756fe4d01304d18e94b0e2d49024807`
- **Previous review:** `77b1c0cc6e373813287c3986d0aaebb576dcda07`
- **Baseline:** `5417ca56742d8a942b6279d742cfb02a2c472c72`
- **ID-only commit:** `18f7991da135a53dec279358572414af765090bf`
- **Verdict: approved.** Round 2 of 3. All blocking findings are closed; no new blocking findings. Approval is for this exact commit, not a moving branch or the full course.

## Outcome
1. The empirical/population, exact/statistical, and fitted/ideal distinctions now agree across the main slides and notes. The supplied homework premise now leads explicitly to whole-space almost-everywhere agreement.
2. The table budgets and component spacing are repaired without shrinking type, adding teaching time or changing IDs. Keep the staged proofs and the supervised-learning/reference-model background.
3. Counts remain **52/29/54/31 = 166 main pages and 166 paired note articles**, with **120/60/120/60 = 360 minutes**. This approves folder 3; parent integration and folders 4–6 remain held until the administrative gates below.

## Request coverage
| Comment | Disposition |
|---|---|
| C01 | Done for folder 3; full 14-week course remains incomplete. |
| C02 | Done: all four durations and section budgets verified, unchanged. |
| C03 | Done: selected concepts, examples and main proofs; r1 factual repairs closed. |
| C04 | Done: historical M26 Q2(a–e) and adapted HW4 Q1(b–c), with solutions. |
| C05 | Done: exercises use covered testing/DP material and retain student-attempt time. |
| C06 | Done: selected core, no broad attack catalogue. |
| C07 | Done for this folder: narrow scope and archival depth, corrected explanations. |
| C08 | Done for this folder: practical score/reference context; later overviews remain planned. |
| C09 | Preserved: previously approved archive unchanged. |
| C10 | Done: no diffusion content. |
| C11 | Done for W7–W8; approved map preserved and stale cumulative status repaired. |
| C12 | Done: stepwise proofs, compliant table budgets and restored spacing. |
| C13 | Done: classification, true labels, confidence, loss, access and references precede LiRA. |
| C14 | Done: emphasis/exhibits remain readable on the revised pages. |
| C15 | Done: LiRA retained with 10-minute reference intuition, no standalone calibration unit. |
| C16 | Preserved: W10 watermarking remains in the approved later folder. |
| C17 | Preserved: W14 recent agent/privacy overview remains planned, not built here. |
| C18 | Done: approved stages 1–3 and plan-v2 scope/time retained. |
| C19 | Done: only folder 3 built; later folders remain held. |
| C20 | Done for the folder build and review; log-only closeout/integration still pending. |
| C21 | Conditional instruction active; no actual session limit or recovery timer. |
| C22 | New pushed commits verified: 8949a74 content, 7a95930 outlines/check descriptions, 385f0cc report/records; grouped brief Slack update accompanies this verdict. |

## Finding closure
Paths below are under `courses/privacy/lectures/03-membership-inference/` unless stated otherwise. Original types and locations remain in frozen review-r1; these are dispositions, not new change requests.

| ID | Slide / page or file | Disposition and verification |
|---|---|---|
| F01 | `w08-loss-lira.html` S47/p47 + note | Closed. Empirical FPR is explicitly zero; population FPR need not be. The independent-binomial example is unchanged and correct. W7 S45/p46's parallel population qualifier is accepted. |
| F02 | `w08-loss-lira.html` S39/p39 + note | Closed. Interior target, distinct Gaussian laws and positive standard deviations qualify attainment. Identical laws and the independent coin are explained in the note. The unsupported positive-k generalization is gone. |
| F03 | `w07-membership-testing.html` S40/p41, S49/p50 + notes | Closed. Exact-rate violations refute the claim; empirical audits require valid uncertainty and a stated confidence. A single tested ROC is distinguished from every pair/event. Rechecked against KOV Theorem 2.1. |
| F04 | `w08-problems.html` S18/p19, S24b/p26, S25/p27 + notes | Closed. Main explicitly derives the zero boundary integral and almost-everywhere zero test there, then gives whole-space P0-a.e. agreement. Historical off-boundary task, non-pointwise limit and adaptation label remain. |
| F05 | `w07-membership-testing-note.html` S13/p13, S14/p14, S24/p25, S27/p28 | Closed. Correct power-minus-size calculation, zero-threshold bracket, score-law optimality and randomized-source provenance. See verification variance below. |
| F06 | W7 lecture S44/p45 + note | Closed. Main recommends low-FPR reporting; note explains AUC as integration over FPR and removes the false threshold-average/domination claims. |
| F07 | `w08-problems.html` S04/p4, S10/p11, S24a/p25 | Closed. Each has four table rows plus one paragraph: five body elements. Notation mapping, usable sign-task definition and full attempt time remain; the secondary sets/intervals explanation remains in the note. |
| F08 | W7/W8 lecture table classes; W8 algorithm lists | Closed. Native table spacing and prose line-height restored. All affected pages and neighbours visually checked; no resulting overflow or split. |
| F09 | W7 lecture S48/p49, S49/p50 + notes | Closed. One global recap followed by one labelled hypothetical claim/correction, not another multi-topic summary. Three-minute application budget unchanged. |
| F10 | Root, privacy and lectures ancestor OUTLINEs | Taken. W1–W6 approval/integration status corrected; W7–W8 accurately says in review at the submitted checkpoint. No accepted leaf/teaching file changed. |
| F11 | Leaf OUTLINE, W8 lecture note and local check docstring | Taken by narrowing documentation. Generated P3 coordinates are not claimed to be assertions against the HTML; check logic is unchanged. |
| F12 | W7 lecture S26/p27, S31/p32; W7 problems S23/p23 | All three wordings taken and render cleanly. |

**F05 verification variance accepted:** work-r2 transparently states that the retained numerical note example was hand-checked, not added to the repository script. I independently rechecked it with exact rational arithmetic: size 7/20, power 7/50, integral 51/100, and the corrected identity gives the 13/20 power cap. This is sufficient for this local note repair; I waive the requested additional repository regression check. Do not claim that the existing script tests this new note example. No further teaching/check edit is required.

**New findings:** none requiring action. No content/design changes are authorized by this approval.

## Independent checks and review scope
- REST branch head matched the reviewed SHA. All six reviewer-owned record copies matched before the living-header update. The three new commits form a straight chain from the prior reviewed SHA. Frozen requests, plan-v1 and work-r1 are unchanged.
- Read the complete r1→r2 source/note/outline/check-description diff; rechecked changed explanations and their local context against the original requests, exact sources/evidence E17–E20, design rules and active plan-v2. This is a focused second pass, not a claim to have repeated the entire r1 source survey.
- All four folder-local check scripts print ALL PASS. All eight HTML files lint clean. Paired ordered IDs, page counts and every pace line are unchanged. Scoped outline lint: zero stale/missing pointers, two pre-existing ambiguous-basename warnings. The builder's seven warnings refer to a broader scan, not seven new failures.
- Independently rendered all 166 main pages at 1280×720; PDF page counts are 52/29/54/31. All-page metrics show no slide scroll, bounding overflow or KaTeX errors. Visually inspected the 73-page changed/adjacent/style-affected union listed below, including changes to matching notes. No new clipping, overlap or footer collision observed in that review set.
- All four notes tested at 415 and 1280 px: no article/display-math horizontal overflow. The renderer also checked 430 px and found no KaTeX errors. Focused narrow screenshots inspected for nine corrected articles (W7 S13/S14/S24/S40/S49; W8 lecture S39/S47; W8 problems S24b/S25). This does not claim a fresh screenshot-by-screenshot audit of every note.
- Baseline→target scope remains only the new folder, three authorized ancestor OUTLINEs and this child log. Accepted folders 1–2, archive, exam/Overleaf sources, reference/, shared scripts, parent logs and first-folder F09 are unchanged. Paper figure assets are unchanged from r1.

### Visual recheck pages
- **W7 lecture (35):** 6–8, 11–17, 24–29, 31–33, 35–38, 40–51.
- **W7 problems (3):** 22–24.
- **W8 lecture (21):** 4–6, 8–10, 36–42, 44–48, 51–53.
- **W8 problems (14):** 3–5, 10–12, 18–20, 24–28.

## Plan decisions and closeout gate
- plan-v2 remains active; no plan-v3 needed. Its planner corrections and the accepted short W7 S37 proof remain in force. No new lesson or assessment is added.
- Accept the shortened W8 S39 title and W7 S45 population-FPR wording. Neither changes the argument, scope, IDs or teaching time. The work-r2 commit-summary reference to W7 S46 is a locator typo; its disposition and actual diff identify S45/p46. No amendment of the frozen work report is required.
- **Next work order is log-only closeout:** copy this review-r2.md unchanged and refresh this child's job.md, requests.md and evidence.md copies. Preserve all frozen files. Commit and push only under `log/2026-12-23-privacy-w07-w08/`, directly after the reviewed SHA; report the exact pushed closeout SHA and changed paths.
- **Do not change teaching files, checks, outlines (including their in-review status), parent logs, or first-folder F09 during closeout.** Do not integrate into the parent yet. The reviewer must first verify that every post-review commit is child-log-only. Parent integration then requires its own separate pointer.
- Parent remains at 5417ca5 with folders 1–2 integrated; course incomplete. Folders 4–6 stay held. No child PR, parent PR, merge, rebase, squash, force push, deletion or main update. No actual session limit or timer.
