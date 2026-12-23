# work-r2 — 2026-12-24-privacy-w09-w11 (folder 4, W9–W11)

**Branch** `2026-12-24-privacy-w09-w11`. Reviewed SHA: `8faf628`. **Report head** is the commit that adds this file; the pointer message gives its SHA. No PR has been opened, nothing has been merged and nothing was force-pushed. Parent integration, folders 5–6 and folder-1 F09 remain held. `work-r1.md` is frozen and unchanged.

## Commits since `8faf628`

| SHA | Purpose |
|---|---|
| `6bb5969` | Log only: `plan-v2.md` and `review-r1.md` copied unchanged when their ready pointers arrived; `job.md`, `requests.md` and `evidence.md` refreshed. |
| `fc5faba` | Content: F01–F12 and F14 in the 12 deck/note files (W9 and W10 lecture pairs prepared by two subagents, each limited to its own deck/note pair; the integrator checked both diffs line by line; the rest done inline). Includes the W10 S40 title change below. |
| `af5c86f` | Outlines: F13 (leaf check-coverage paragraph), F06 terminology in the leaf W10 row, and the leaf and root `OUTLINE.md` line pointers shifted by `fc5faba`. |
| (report head) | This file, plus a refresh of the child's `job.md`, `requests.md` and `evidence.md`. No parent record was copied. |

All five copied files (`job.md`, `requests.md`, `evidence.md`, `plan-v2.md`, `review-r1.md`) are byte-identical to `log/jobs/2026-12-24-privacy-w09-w11/` at this push.

## Dispositions

| ID | Status | Change |
|---|---|---|
| F01 | fixed | W9 S45 (p48): the flow is now "model + prefix + target + decoder → single-draw $q$", followed by "The budget of $m$ draws then gives the repeated-match $1-(1-q)^m$". Highlight: "Changing the setup may change $q$; with $q$ fixed, changing $m$ changes $1-(1-q)^m$". The note separates the single-draw probability from the repeated-match probability. |
| F02 | fixed | W9 S13b (p14) is retitled "Pretraining Aims to Lower Average Loss" (title, both comments and note h2). Body: "The objective is a corpus average; one update need not help every target"; the note explains the distinction. W9 S15 (p16): "can persist in later answers", "available in this inference context", and highlight "Prompt text alone neither updates $\theta$ nor establishes training membership". The note adds that this does not imply the text was absent from training. |
| F03 | fixed | (1) W9 S23b (p25): $\mathrm{PPL}=\exp(\ln 16/3)=16^{1/3}\approx2.5198$ and $1/\mathrm{PPL}=(0.5\cdot0.25\cdot0.5)^{1/3}\approx0.3969$ (exact first, then the approximation). (2) S47 (p50): "ordinal rank $r$; $E$ in bits". (3) S49 (p52): "exposure shows where the inserted code ranks among the fixed candidates"; box "unknown string near the top of the ranking". (4) S50 (p53): "$L_{\mathrm{sum}}$ in nats, $L_{\mathrm{mean}}$ in nats/token, PPL unitless". Notes match. W11 S11 (p11): "natural log: losses in nats, PPL unitless" (formula unchanged); note matches. |
| F04 | fixed | W9p S11 (p12): new line "**Boundary:** strict region $\ell<c$; $\ell\le c$ is rate-equivalent (continuous Gaussian laws)", outside the quoted task card, which is unchanged. The note's Message and Explanation give the strict half-line and label $\ell\le c$ as rate-equivalent; the exam quotation is kept verbatim and the Selection line names the clarification. |
| F05 | fixed | (1) W10 S31 (p33): "context *and* continuation repeat" → "repeated indicators $Y_s,Y_t$" → "iid premise can fail"; line "Same list alone is not enough; distinct contexts do not prove independence"; highlight "Repetition/context dependence can invalidate the iid premise: check it". The note says list reuse alone is insufficient. (2) W10 S51 (p53): rows labelled mechanism / statistic / separate null, with "The null is a different, unwatermarked iid toy model; these moments are not claims about promoted text". It is still the only closing recap. |
| F06 | fixed | W10 S40 (p42) is retitled "Question: Does a Positive Detection Certify Truth?" (title, comments, note h2), following plan-v2. Box "detection: $z\ge z_0$, with $z_0$ prespecified"; line "Assumed: configured watermark, stated null, $z_0$ fixed first; $z>0$ alone is not a detection"; the answer is still "No". W10 S43 (p45) rows now carry their inputs: "one step: $g=0.5$, $b=e^\eta=3$"; "iid toy null: $C=65$, $n=100$, $\gamma=0.5$"; "separate iid alternative: $q=0.75$, $\gamma=0.5$". The leaf W10 row reads "positive detection ≠ truth". |
| F07 | fixed | (1) W9p S24 (p27) highlight: "Low modelled power, or a failed attack, does not establish privacy". The note gives the scoped statement: for each fixed neighbouring pair of training sets, DP constrains every binary test on the released output, and this Gaussian test's failure does not establish it. (2) W10 S49 (p51): the column is "record-level DP training", with the cell "$(\varepsilon,\delta)$ bound on the released model, datasets differing in one record". The note calls this one DP instance and says DP is not confined to training. (3) W11 S44 (p44): the evaluation card reads "Estimates benchmark $(x,y)$ over a record population". The DP card reads "For each fixed neighbouring release pair: every test obeys $y\le e^\varepsilon x+\delta$, with $(x,y)$ its rates on that pair". Highlight: "A weak attack gives no upper-bound privacy certificate". The note says that Duan rates are not automatically pair rates and that a valid successful test is lower-bound evidence only within its declared experiment. (4) W11p S29b (p33): "Different games: do not transfer either bound without matching the games and assumptions". Note S29b and S03 match; no bridge is claimed. |
| F08 | fixed | W11 S48 (p48): "Easy, predictable nonmembers can score highly". The note explains the direction: low-probability tokens lower $S$/$S_K$, OUT composition can change apparent separation, and changing the OUT set does not change a fixed record's score. Note S19: "Holding the record fixed accounts for its record-specific baseline under the matched IN/OUT setup. It does not guarantee that difficulty translates both laws equally, and it does not remove every confound." Main S19 is unchanged. |
| F09 | fixed | W11 S42 (p42): "**Reusing the test** to pick the score or $\kappa$ (by AUC) or $t$ (by FPR, TPR) inflates the report" plus "For a fixed score, moving $t$ does not change its AUC". The diagram and units are unchanged. W11 S43 (p43): "Illustrative: fixed test, $n_0=1000$ iid OUT records, none flagged: observed $x=0$", with the display "common FPR 0.001: $P(\text{no false positives})=(1-0.001)^{1000}\approx0.368$". The note mirrors both. The observed-vs-population conclusion is kept. |
| F10 | fixed | W10p note S16: "does not cover the $\varepsilon=0$ case, including $\delta>0$, where performance need not be at chance." Note S20: "There is no uniquely distinguished intersection corner; the coincident ceiling yields $J\le\delta$. Every feasible point on the segment $y=x+\delta$, $0\le x\le1-\delta$, attains that gap", explicitly a statement about the feasible region, not about every fixed mechanism. Main S20 and the additive proof are unchanged. |
| F11 | fixed | W9 lecture: `&lang;end&rang;` → `&lt;end&gt;` on S06 (p6), S14 (p15), S38 (p40); `&lang;XY&rang;` → `&lt;XY&gt;` on S27 (p29); the `&#8635;` loop glyph on S12 (p12) and S13b (p14) is replaced by an inline SVG loop arrow (`.w9r-loop`, `aria-label="repeat"`, arrow colour). The note had no such glyphs. No angle-bracket or loop glyph remains in any W9 file; `pdftotext` shows `<end>`/`<XY>`, and `pdffonts` lists only LiberationSans and KaTeX. Type sizes and `reference/` are unchanged. |
| F12 | fixed | (1) W9 S48 (p51): the four lines are now a two-column audit table `table.w9r-audit` ("Field \| Fixed before scoring": setup, scored record, candidate convention, sampling budget), with the same content and takeaway. Cite: "Audit table by the speaker". (2) W10 S41 (p43): a detector-outcome flow (text, $n$ scored tokens → $z$ vs prespecified $z_0$ → detected / not detected) and three limit cards: configured watermark only; "short text: small $n$, small $\mathbb E[z]$ under the fixed-$q$ iid alternative"; "a strict $z_0$ for a low FPR can miss watermarked text". "Answer: No." is kept and the note matches. |
| F13 | taken (narrowed docs) | The leaf `OUTLINE.md` no longer lists the W9 lecture among the decks whose SVG is re-parsed and compared. It now says that with `--plots` the W9 lecture script only generates the coordinates of its S07/S11, S20, S22, S31 and S42 figures, which were pasted into the deck; the script does not compare them with the deck's SVG, and those figures were checked on renders only. The script's docstring already said so and is unchanged. **This supersedes the blanket statement in work-r1 "Checks / Script coverage"** (work-r1 left unedited). I confirmed that the other five scripts do assert against the deck HTML: W9p, W10 lecture (`check_bars`), W10p, W11 lecture (verbatim fragments) and W11p. No checker was strengthened. |
| F14 | taken, all five | (1) W11 S35 (p35): the stray "1 FAILED" text is removed from the SVG. (2) W11 S36 (p36) and its note: "truncated to at most 200 words", locator "§3 (pp3–4)". (3) W9p note S26: "a Gaussian fit can miss the tails; IN and OUT variances may differ". (4) W9 note S05: "consumes token IDs from a fixed vocabulary $V$ rather than the displayed raw text". (5) W11 S15 (p15): "Toy negative log-likelihood (NLL) arrays". |

## IDs, pages, counts, time

No slide was added, removed, split or reordered, and every ID → page mapping is as in work-r1. Two titles changed: W9 S13b "Pretraining Aims to Lower Average Loss" and W10 S40 "Question: Does a Positive Detection Certify Truth?". Counts are 54/29/54/27/50/34 = 248 main pages and 248 note articles, with 120/60/120/60/120/60 = 540 minutes. All section budgets and pace lines are unchanged.

## Checks (at `af5c86f`)

- The six `checks/check-*.py` scripts, run with `python3 -I` from the repo root, each print ALL PASS. No script was changed.
- `scripts/lint-deck.py` reports `ok` on all 12 HTML files.
- `scripts/outline-lint.py` reports 0 stale or missing pointers, plus the 7 ambiguous-basename warnings that predate this job. I remapped shifted pointers (leaf W9/W9p/W10/W11 sections; root rows for W9, W10, W11) by line diff against `fc5faba^`, with no unmatched pointer. Spot checks show each one lands on its slide's `<div>` (e.g. W9 S18 `:504`, S41 `:1000`, S51 `:1205`; W10 S10 `:329`, S30 `:669`, S43 `:881`; W11 S36 `:918`, S41 `:1047`).
- `bottom.sh` reports 0 SCROLL in all six decks. The tightest changed slides are W10 S51 (slack 30 px), W11 S11 (43), W9 S23b (44) and W9 S13b (48).
- `note-narrow.sh` at 415 px reports 0 unclipped overflows in all six notes.

## Render coverage (`-r 60`, each page read by the integrator)

- **W9 lecture:** pp 6, 12, 14, 15, 16, 25, 29, 40, 48, 50, 51, 52, 53, which covers every changed page. p6 was also read at `-r 110` for the `<end>` chip. The subagent read pp 6, 15, 29 and 40 at `-r 150`.
- **W9 problems:** p12 (F04, re-rendered after the final edit) and p27 (F07.1).
- **W10 lecture:** pp 33, 42 (re-rendered after the spacing fix), 43, 45, 51 and 53. The subagent also read the neighbouring p44.
- **W11 lecture:** pp 11, 15, 35, 36, 42, 43 (re-rendered after the final edit), 44 and 48.
- **W11 problems:** p33.
- W10 problems has note-only changes, so there are no slide pages to render.

None shows overflow, overlap, clipping, a missing glyph or a KaTeX error. Type sizes are unchanged. Unchanged neighbours were not re-rendered beyond those listed; `bottom.sh` covers every slide.

## Plan issues

None. plan-v2 controls. The W10 S40 wording ("positive detection") is plan-v2's correction of plan-v1.

## Unverified facts

None new. The Duan locator pp3–4 and the "at most 200 words" wording follow review-r1 F14.2 (Duan et al., COLM 2024, E13/E15 in `evidence.md`). All other changes are scope or wording qualifications of claims already sourced in plan-v2 (E02–E23).

## Not touched

Folders 1–3 (including folder-1 F09), folders 5–6, parent logs, `reference/`, `scripts/`, the check scripts, the archive, exams and `main`. No PR.
