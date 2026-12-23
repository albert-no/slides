# W11–W12 — review round 2

- Reviewed commit: **107b311e1235fa5901128de2bd474c625255ac16**, pushed on `2026-12-22-infotheory-w11-w12`; local/origin refs independently matched.
- Previous reviewed commit: **58e5e4d34ac03ce404a5a1ae0eee4347f8748080**. Revision: **9ba1fa1e8b551ee271344fc2dcc22447e5f32126**; record: **51a394506af3bf33d5738db7e9b0e27ab2bc9e75**.
- Verdict: **revise**. Round **2 of 3**. **F01–F08 are closed; F09 is the sole remaining blocker.** Continue under plan-v2; no new plan, argument, time or scope change.

## What matters

The substantive revisions are sound: stationarity, bound tightness and pair-function qualifications now agree with the proofs; the counterexample is self-contained; the plot is reproducible and the repaired symbols render correctly. Preserve these changes.

One source-history sentence in the revised L12 source neighbourhood still contradicts the archive. It is a small, note-only correction, not a request for more theory or a redesign. This sentence was missed in round 1; the incorrect claim is not introduced by this revision.

## Prior findings

| Finding | Result |
|---|---|
| F01 | Closed. P12 S12 says the pair is sufficient, not indispensable; note S10/S12 agrees. |
| F02 | Closed. L11 S26 distinguishes stationarity from minimization; S39 retains encoder-dependent distortion and qualified neural intractability. |
| F03 | Closed. L12 S14 attaches equality to the bound; S38 distinguishes the weighted term from its unweighted KL. |
| F04 | Closed. L11 S36 defines q(T=A given X)=0.99 and compares B4≈−0.7662 against 0; check and note agree. |
| F05 | Closed. Both beta commands and checked-set wording repaired; C0 scan clean across all eight HTML files. Both proof-end squares render correctly in live and print output. |
| F06 | Closed as requested. Portable primary locators, correct objective versus erroneous expansion, and original architecture attribution are repaired. F09 below corrects a separate surrounding sentence. |
| F07 | Closed. The committed check regenerates and compares all 324 actual density-path vertices; note/main identify an original illustrative law and give the runnable command. |
| F08 | Closed. Prior-folder status-only edit is confined to line 3; rounded totals are marked approximate; affected outline pointers are accurate. |

## Blocking finding

### F09 — The archive already contains the exact rate gap
- **Type:** fact · **Blocking:** yes.
- **Where:** `courses/infotheory/lectures/05-information-bottleneck/lecture12-supervised-vib-note.html`, **S12 / article 12 / p12**, **L158–159** at the reviewed commit.
- **Current → new, L158:** “The archive proved the inequality only; the exact gap is what makes the later two-gap identity possible.” → **“The archived proof already exposes the exact gap; we carry it forward into the two-gap identity.”**
- **Source correction, L159:** retain the rate-lemma locator and append **“and p22 lines 297–303 (proof with the exact gap)”** to the archive citation.
- **Reason:** `courses/infotheory/lectures/backup/08-ib/ib2-deep-learning.html`, p22, L300–302, explicitly derives `E KL = I(X;T) + KL(p(t)||r(t)) ≥ I(X;T)`. The present sentence falsely understates the archived depth and conflicts with S13's corrected proof citation. E19/E20 record the source; no new mathematical result is needed.
- **Scope:** change only this note paragraph/citation and required records. Preserve all main slides, IDs, timing, numerical checks, archive and earlier-topic content. No outline change is needed merely for this wording correction.

## Request coverage

“Done” means satisfied in this child's scope; F09 remains the acceptance gate.

| Request | Done? / result |
|---|---|
| C01 | Done: folder-5 refactor; previous teaching content protected. |
| C02 | Done: two weekly lecture/problem pairs, scheduled 120/60 and authored 90/40. |
| C03 | Done: selected main proofs and examples; F01–F05 corrections verified. |
| C04 | Done: authentic Midterm26 P3(a–c) and Midterm25 P3(a–b), with worked solutions. |
| C05 | Done: selected IB/VIB core, not a survey. |
| C06 | Depth/scope retained; F09 must correct the description of what the archive already proves. |
| C07 | Done: supervised stochastic classifier, objective, training and inference. |
| C08 | Previously completed; backup unchanged. |
| C09 | Approved parent plan-v4 preserved. |
| C10 | Done: supervised label prediction, not another generative unit. |
| C11 | Done: recurring theory/application pairs retained. |
| C12 | Previously completed in W1–W3; not altered. |
| C13 | Previously completed in W5–W8; not altered. |
| C14 | Reserved for W13–W14; folder 6 remains held. |
| C15 | Done: historical sessions explicitly use earlier-week material. |
| C16 | Done: four main decks and four paired notes. |
| C17 | Done: correct fifth topic folder; no later-folder build. |
| C18 | Done: L11/P11 and L12/P12 with paired notes. |
| C19 | Done: 42/38/22/21 pairs, 90/90/40/40 minutes; student work 11/10 minutes. |
| C20 | In progress: this child awaits F09, final review and verified closeout/integration. |
| C21 | In progress: second independent content/render review complete; bounded final round required. |
| C22 | No actual usage-limit event reported or observed; no five-hour timer. |
| C23 | Done through this handoff: 51a3945, 9ba1fa1 and 107b311 verified pushed and reported to Albert; continue commit/limit updates. |

## Independent checks and accepted deviations

- Reviewed the exact git archive, not a working tree. Read the complete revision diff and changed-note neighbourhoods (L11 12 articles, L12 30, P12 8); retained the round-1 full-content review for unchanged material.
- Visually read all **18 changed/neighbour main pages**: L11 p17–19, p33–35, p37–39; L12 p10–15; P12 p11–13. Clean: no overflow, overlap or broken math. Also read six selected print pages: L11 p18/p34/p38, L12 p11/p14, P12 p12. Full PDF exports contain 42/38/21 pages respectively.
- Probed all **101 articles** in the three changed note files at 430 viewport / **415 content width**: no article/display overflow, no KaTeX error elements. Representative narrow-note visual checks include L11 S26/S30, L12 S12/S38 and P12 S12; corrected math and prose wrap cleanly.
- All **four numerical check scripts and eight HTML lints pass** independently. The S11 generator/check matches all 4×81 displayed vertices exactly. Paired IDs/order/counts are unchanged; authored timing is unchanged. All eight HTML files pass the unexpected-C0 scan.
- All **18 target-outline section ranges** match actual first/last slide-div boundaries. Root L12 proof-pointer shifts are accurate. Prior-folder04 outline changed only its authorized status line. The unrelated pre-existing full-repo outline-lint absolute-path error at `courses/trustworthy-ai/OUTLINE.md:333` and seven warnings remain outside scope.
- Accept the additional P12 note rounding clarification: total and components are separately rounded, not asserted as an exact printed decimal equality. No splits, ID changes or teaching-time changes this round.
- Record51a3945's five authorized copies were byte-identical to the working records before living-header updates. Revision9ba1fa1 touches eleven authorized topic/root/status files; report107b311 adds only work-r2. Earlier teaching files, archive, exams, canonical reference/shared scripts and future topic stubs remain unchanged.

## Next handoff

Copy this review unchanged and refresh child job/evidence plus the parent job header in the next authorized revision record. Apply F09 only; check S12 and neighbours S11/S13 in the note at narrow width, confirm no main/ID/time changes, and report the exact pushed work-r3 SHA. No plan-v3 is required. Round 3 is the final allowed review round; unresolved blockers then go to Albert. No closeout, parent integration, W13–W14 build, PR or merge action yet.
