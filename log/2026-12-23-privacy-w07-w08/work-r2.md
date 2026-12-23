# work-r2 — 2026-12-23-privacy-w07-w08 (folder 3, W7–W8)

**Branch** `2026-12-23-privacy-w07-w08`. Reviewed SHA: `77b1c0c`. **Report head** is the commit that adds this file; the pointer message gives its SHA. No PR has been opened, nothing has been merged and nothing was force-pushed. Parent integration, folders 4–6 and folder-1 F09 remain held. `work-r1.md` is frozen and unchanged.

## Commits since `77b1c0c`

| SHA | Purpose |
|---|---|
| `8949a74` | Content: F01–F09 and F12 in the eight deck/note files, plus the F11 wording in the W8 lecture note. Also covers the W8 S39 title shortening and the W7 S46 wording described below. |
| `7a95930` | Outlines and check docs: F10 (privacy, lectures and root `OUTLINE.md` status), F11 (leaf `OUTLINE.md` check paragraph and `check-w08-loss-lira.py` docstring), and leaf line pointers shifted by the content commit. |
| (report head) | This file. `plan-v2.md` and `review-r1.md` are copied unchanged. The child's `job.md`, `requests.md` and `evidence.md` are refreshed. No parent record was copied. |

All five copied files are byte-identical to `log/jobs/2026-12-23-privacy-w07-w08/` at this push.

## Dispositions

| ID | Status | Change |
|---|---|---|
| F01 | fixed | W8 S47 (p47) highlight: "Observed FPR is $0$; population FPR need not be $0$." The binomial calculation is unchanged. The note (S47) now states the empirical/population distinction explicitly (E20). For consistency, the parallel W7 S45 (p46) highlight now reads "…does not mean population FPR $0$". |
| F02 | fixed | W8 S39 (p39): "For $0<a<1$ and distinct Gaussian laws with $\sigma_I,\sigma_O>0$, some $k$ attains $a$ exactly" / "Choose $k$ from the OUT law; $k$ is not automatically $0$". The note (S39) adds the same qualification and the identical-law case: $\log\Lambda\equiv0$, so an independent IN coin of probability $a$ attains interior size and a deterministic strict threshold cannot (E19). No counterexample was added to the main slide. The added line made p39 scroll by 14 px, so the title is shortened to one line: "Set the Threshold $k$ for the Target False-Positive Rate". The note h2 and both comments match. |
| F03 | fixed | W7 S40 (p41): an intro line "First the pair must match the claim (here add/remove neighbours)", then two cards. **Exact rates**: "True $(x,y)$ above the ceiling for that pair: the claim is false". **Empirical audit**: "Valid confidence bounds above the ceiling: rejected at that stated confidence". The plug-in warning stays as the highlight. No CI derivation was added. The note (S40) is rewritten to match (E20). S49 is recast under F09. |
| F04 | fixed | W8p S24b (p26) is retitled "The Supplied Size Forces Zero on the Boundary". The display now ends in $\int_B\phi p_0\,dt=\alpha_0-P_0(\Lambda>\tau^*)=0$ (supplied premise), followed by "Since $\phi\ge0$ and $p_0>0$: $\phi=0$ almost everywhere on $B$". A muted line adds "The sign argument alone was silent here; exact size decides". S25 (p27) is retitled "Here Uniqueness Holds Almost Everywhere". It keeps the historical (i)/(ii) box and adds "Our supplied premise adds: $\phi=0$ a.e. on $B$, so $\phi=\phi^*$ $P_0$-a.e. on the whole space". A muted line says the result is not pointwise and that the boundary step is a consequence of the premise, not a historical question. The cite is updated. The S18 section subtitle reads "Where can an equally powerful test differ? Here, only on a $P_0$-null set". All three note articles are aligned with these slides, and the "freedom … limited" wording is gone. The task and the 20-minute block are unchanged. |
| F05 | fixed | W7 note. (1) S24: the example is now $\pi-\alpha=0.3(\varphi(2)-\varphi(0))\le0.3$, hence $\pi\le\alpha+0.3\le0.65$. The note also records why the old bound on $I$ was false: $\varphi=(0.7,0,0)$ gives $\int I=0.51$. (2) S14: the left-limit argument is restricted to $\tau>0$; $\tau=0$ uses $P_0(\Lambda\ge0)=1\ge\alpha_0$. The Message now says the tail "first falls at or below $\alpha_0$, not necessarily to equality". (3) S27: the Message now uses the review wording (true laws of a chosen observation, including a score; fitted laws have no automatic guarantee). (4) S13: baseline p62 is credited with the randomized statement, and the S15 discrete-only correction is kept. The S24 example is not added to the check script; its three numbers are verified by hand in the note. |
| F06 | fixed | W7 S44 (p45) highlight: "Report TPR at a stated low FPR; full AUC can hide that corner". The note now says ROC AUC integrates TPR over FPR, so a narrow low-FPR interval adds little area. The domination claim is removed. |
| F07 | fixed | W8p, each slide now within 5 body elements. **S04 (p4):** the Hypotheses row is removed (header + Size/Power/FNR = 4 rows) and the muted paragraph is dropped. The test line carries the hypotheses: "probability of rejecting $H_0$ (OUT), i.e. deciding IN ($H_1$)". The FNR cell reads "$1-\pi(\phi)$, the course's $\beta$", so β/power/FNR stays on main. **S10 (p11):** the separate $I(t)$ display is merged into the task line: "Task (7 min): sign both factors of $I(t)=…$; is $I\ge0$? Then integrate over $t$", followed by the 4-row sign table with ? cells. This reveals no answers, and the 7 minutes are unchanged. **S24a (p25):** the "sets, not intervals" line is dropped from main; the note already carries it. |
| F08 | fixed | `.w7l-tab` and `.w8l-tab` `th,td` padding is restored to the canonical `14px 22px`, and `line-height:1.45` is removed from `.w8l-algo ol li` (back to 1.5). No split was needed. `bottom.sh` shows 0 scrolling slides in all four decks; the tightest affected slides are W7 S12 (slack 48 px) and W8 S09 (88 px). |
| F09 | fixed | W7 S48 stays the only global recap. S49 (p50) is now "One Fitted ROC Is Not a Certificate". It has two cards: **Hypothetical report** ("This fitted attack's ROC lies below the DP ceiling; therefore the model is DP.") and **Correction** ("No: one tested score and pair do not establish every-event, every-pair privacy"). Highlight: "One tested ROC below the ceiling cannot certify DP". Cite: Kairouz–Oh–Viswanath, ICML 2015, §2, Thm 2.1. The note is retitled to match (3 min unchanged; sources E04, E20, KOV). |
| F10 | taken | `courses/privacy/OUTLINE.md` line 10 now reads "Weeks 1–6 are built, approved and integrated; weeks 7–8 are built, in review; weeks 9–14 are planned stubs". In the status table, folders 1 and 2 read "built, approved, integrated". In `lectures/OUTLINE.md`, the folder-2 row reads "built, approved (job …, review-r3) and integrated on the course branch". In root `OUTLINE.md`, W4–W6 reads "(active, approved)". Counts and holds are unchanged. No folder-1/2 leaf or teaching file was touched. |
| F11 | taken (narrowed docs) | The leaf `OUTLINE.md` check paragraph now says which SVG coordinates are asserted against the deck: the W7 lecture S08/S17b/S34 polylines and the W7 problems S08 polygon. It also says the W8 lecture script only generates its coordinates with `--plots` and does not compare them with the HTML. The `check-w08-loss-lira.py` docstring adds the same statement; the code is unchanged. In the W8 lecture note, the header says this too, and the S05 source line reads "Curve coordinates generated by … `--plots`". |
| F12 | taken, all three | W7 S26 (p27) and its note: "Each step names the hypothesis it uses". W7 S31 (p32): "The complement bounds the missed-member rate". W7p S23 (p23): "Singleton checks alone do not establish sufficiency: positive entries could add up". |

## IDs, pages, counts, time

No slide was added, removed, split or reordered, and every ID → page mapping is as in work-r1. Counts are 52/29/54/31 = 166 main pages and 166 note articles, with 120/60/120/60 = 360 minutes. All section budgets and pace lines are unchanged.

## Checks (at `7a95930`)

- The four `checks/check-*.py` scripts, run with `python3 -I` from the repo root, each print ALL PASS.
- `scripts/lint-deck.py` reports `ok` on all 8 HTML files.
- `scripts/outline-lint.py` reports 0 stale or missing pointers, plus the 7 ambiguous-basename warnings that predate this job. Shifted leaf pointers were remapped by line diff, and spot checks show each one lands on its slide's `<div>`.
- `bottom.sh` reports 0 SCROLL in all four decks.
- `note-narrow.sh` at 415 px reports 0 unclipped overflows in all four notes.

## Render coverage (`-r 60`, each page read)

The style-wide F08 change covers every page that uses the affected classes, each read with its neighbours:

- **W7 lecture:** pp 7, 12, 16 (table, F08); 26, 27, 28 (F12 S26 and neighbours); 32 (F12 S31); 36, 37 (table, F08); 40, 41, 42 (F03 and neighbours); 44, 45, 46 (table/F06/S45 wording); 48, 49, 50, 51 (F09 and neighbours).
- **W7 problems:** pp 22, 23, 24 (F12).
- **W8 lecture:** p 9 and p 41 (`w8l-algo`, F08); pp 37, 38, 45, 52 (table, F08); 39 (rendered again after the title change), 40 (F02); 46, 47, 48 (F01).
- **W8 problems:** pp 3, 4, 5 (F07 S04); 10, 11, 12 (F07 S10); 19 (S18 subtitle); 24, 25, 26, 27, 28 (F07 S24a, F04).

None shows overflow, overlap, clipping or a KaTeX error. Type sizes are unchanged.

## Plan issues

None. plan-v2 controls. F04 follows the review's planner correction.

## Unverified facts

None new. New statements cite E19 and E20 (plan-v2) or Kairouz–Oh–Viswanath Thm 2.1 (already E04), as the review directs.

## Not touched

Folders 1–2 (including folder-1 F09), parent logs, `reference/`, `scripts/`, the archive, exams and `main`. No PR.
