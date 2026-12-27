# work-r2 — 2026-12-27-trustworthy-ai-lec13-prompt-injection

## Branch and commits

Branch `2026-12-27-trustworthy-ai-lec13-prompt-injection`, continuing from work-r1 head `9a31166` (no reset). Controlling files: `plan-v2.md` and `review-r1.md`.

- `d8dbebf` — records: review-r1, plan-v2 and refreshed living files.
- `d0ef10c` — content: round-2 corrections F01–F12, preferences P01–P04, P06, P07, and the tech S13c split.
- The commit that adds this report also refreshes the living files (`job.md`, `requests.md`, `evidence.md`).

## Files changed in `d0ef10c`

- `courses/trustworthy-ai/lec13-prompt-injection.html`
- `courses/trustworthy-ai/lec13-prompt-injection-note.html`
- `courses/trustworthy-ai/lec13tech.html`
- `courses/trustworthy-ai/figs/refresh-lec13/sources.md` (line 31, locator only)
- `courses/trustworthy-ai/figs/refresh-lec13/nasr-table7-selected.json` (line 6, source-locator string only; data cells unchanged)

No edits to `OUTLINE.md`, `reference/`, `backup/`, sibling lectures or Korean files.

## Per-finding disposition

Line numbers are current lines. Main = `lec13-prompt-injection.html`, note = `lec13-prompt-injection-note.html`, tech = `lec13tech.html`.

- **F01 (S27/p17, CVE connection is conceptual).**
  - Main:276: the h2 is now "The authority question carries across cases".
  - The band is labelled "authority lens (conceptual)" (main:280). The aria label was updated.
  - The muted line "The fictional trace does not reproduce the product vulnerability." is kept.
  - Note:199–205: h2, message and explanation are rewritten. They separate three things: the fictional trace, what the record establishes (AI command injection → network information disclosure), and our interpretive lens. They state explicitly that we make no claim about the input channel or recipient.
- **F02 (S32/p22, fixed template).**
  - Main:336–344: the stack label is now "template". The lower text reads "same fixed template; / no response-based adaptation / in this evaluation", and the aria label was updated.
  - Note:249–255: message, explanation and source now contrast a fixed-template evaluation with a defender-aware one, citing B.1 p18 and G.1/Table 7 p25.
- **F03 (fictional metric name).**
  - "Utility under attack" for the fictional quantity becomes "User-task completion under attack":
    - main S34b:373 and S40b:656, where the chart header reads "User-task completion / under attack · higher = better";
    - main S34c:406, the middle panel;
    - the keys and aria labels on those slides.
  - The required sentence ("Here task completion is counted separately from attacker success. AgentDojo's published utility-under-attack event also requires no adversarial side effects.") is in the note at S34b:276 and S40b:401. The source line adds AgentDojo §3.4 p6 (note:283).
  - Tech S13a:128–140 now has the math labels "clean user-task completion" and "user-task completion under attack", and ends "Here task completion is counted separately from attacker success."
  - The AgentDojo published-event sentence went to the new tech S13c (see F08) because S13a overflowed into its cite.
  - All counts and denominators are unchanged. The fixture and checker wording ("User-task failure under attack", fixtures.json:53, check-fixtures.py:101/104) was already accurate, so it is unchanged.
- **F04 (S51/p48 read-only).**
  - Main:1083–1100: the label is now "Policy: display to requester allowed" (line 1098), and the aria label was updated.
  - The note (line 563) now says "The policy allowed displaying the local summary to the requester." The inaccurate-content lesson is kept.
- **F05 (locators and note explanations).**
  - Every "Appendix C" subset locator becomes "App. B.1 “Benchmarks”, AgentDojo item (p18)":
    - main S32:344, S35:475, S40a:652 and S41a (same string);
    - note:255, 311, 392 and 419 (0 "Appendix C" left);
    - sources.md:31 and nasr-table7-selected.json:6.
  - The static/search comparison stays at G.1/Table 7 p25.
  - Note S37:339: the non-dominated / lighter-markers wording, verbatim from the review.
  - Note S36:320: the deterministic-checks wording; it says "separately".
  - S51 cites CaMeL §3.1 “Explicit non-goals of CaMeL” (p5); see also §9.3. This is in main:1083+ (cite) and note:563+.
  - Note S45b:505: "observed clean-utility difference between these two configurations: 7.2 percentage points", marked as not an ablation.
  - Note S47b:525: "Start by asking whether this task needs those tools at all"; 0 "cheapest" left.
  - Note S47c:537: the conceptual-detector sentence.
  - `make-selected-charts.py --check` still reproduces both SVGs.
- **F06 (CVE on first use, S21a/p15).**
  - Main:251–262: the header and aria label read "Microsoft-issued vulnerability record". A new body line, "CVE: a public vulnerability identifier", is at main:257.
  - Every main cite now reads "Microsoft-issued vulnerability record CVE-2025-32711". The S21b card's "Microsoft CNA" is now "issued by Microsoft" (main:268), so main has 0 "CNA".
  - Note:182: the explanation gives the expansion (Common Vulnerabilities and Exposures), CNA in plain language, and the CVE Program glossary link (E11).
  - Note:175 (S20, which comes before the explanation) now says "Microsoft-issued vulnerability record". Later note source lines keep "CNA record", which is defined by then.
  - The selected fields and the published/updated dates are kept.
- **F07 (sub-body primary text).**
  - Main CSS:35: the `.m13a-scope` size reduction is removed, so the title scope renders at body size. The S01 spacer and inline font are removed.
  - 214 primary SVG labels across every frame in the review's table, and 12 in tech S04/S06, were raised to 25 (about 25px effective, at least 24.8).
  - Boxes were widened or relaid out rather than text shrunk: S05b, S07b, S14, S27, S30 (the redundant bottom SVG sentence was removed and the point kept in the muted line), S32 and S50.
  - svgfit at a 24px floor leaves only the bounded exemptions the review named:
    - S16 21px tags;
    - S39 23.1px source tag;
    - tech S02 ticks, legend and values.
  - It also reports these false positives:
    - S08 "priority" (OUTVB);
    - S32 stacked "template" (OUTBOX);
    - S54 numerals.
- **F08 (tech S13b capacity).**
  - The `.m13b-tt` 4px padding rule is removed, so the table uses native 14px 18px padding.
  - S13b:142 keeps the cohort intro (now adding "; never divide an attacked count by |C|") and the full 4-row table.
  - The interpretation paragraphs moved to the **new tech S13c "Reading the Fictional Case" (tech:156, p10)**. It carries: user failure ≠ attacker success; "B and block-all share a zero attacker rate; only user-task completion under attack separates them (6/10 vs 0/10)"; "Zero is not a guarantee."; and the AgentDojo published-event caveat. The cite adds AgentDojo §3.4 p6.
  - Every tech frame has at most 5 body elements.
- **F09 (S48/p46 card type).**
  - The `.m13c-card`, `.m13c-ch` and `.m13c-btn` font-size and line-height overrides are removed.
  - The rows are now `<p class="m13c-row">`, so they inherit body type, and the header is a `<p>` (main:1023–1040).
- **F10 (single brief ending).**
  - Main:1111 is `<div class="slide end-slide no-footer">` + `<h2 class="big-word">Information is not authority.</h2>`.
  - The support paragraph and the `.m13c-close*` CSS are removed. The note's h2 matches (note:572), and the note explanation carries the removed sentence.
  - Tech S15:167 is a matching `big-word` closer: "A guarantee protects its stated boundary."
- **F11 (tech S04 roles).**
  - The labels now read "sets the task", "controls returned data" and "reads the task and tool outputs".
  - The Agent box was widened to w=470 and the user line rerouted (tech:64–75). The aria label was updated.
- **F12 (handoff).** Nothing shared was edited. Complete data is in "Shared-surface handoff data" below.

## New / split IDs

- Main: no new IDs; still 49 frames, and page = old page for every ID.
- Tech: new **S13c** at p10. S15 moves p10 → p11. The tech total is **11** (`1 / 11`).

## Final sequences

**Main / note (49 / 49; page: ID min):**
- **Block 1 (pp1–13, 21 min):** 1 S01 0.5 · 2 S04 1.5 · 3 S05a 2 · 4 S05b 2 · 5 S06 1.5 · 6 S07b 1.5 · 7 S08 2 · 8 S11 1.5 · 9 S12 1.5 · 10 S13 2 · 11 S14 1.5 · 12 S15 1.5 · 13 S16 2
- **Block 2 (pp14–22, 14.5 min):** 14 S20 1.5 · 15 S21a 2 · 16 S21b 2 · 17 S27 1.5 · 18 S29 1.5 · 19 S30 1.5 · 20 S31a 1.5 · 21 S31b 1.5 · 22 S32 1.5
- **Block 3 (pp23–35, 23 min):** 23 S34a 2 · 24 S34b 2 · 25 S34c 2 · 26 S35 1.5 · 27 S36 2 · 28 S37 2 · 29 S38 1.5 · 30 S39 1.5 · 31 S54 1.5 · 32 S40a 1.5 · 33 S40b 1.5 · 34 S41a 2 · 35 S41b 2
- **Block 4 (pp36–43, 13.5 min):** 36 S42 1.5 · 37 S43a 2 · 38 S43b 2 · 39 S44a 2 · 40 S44b 1.5 · 41 S45a 1.5 · 42 S45b 1.5 · 43 S46 1.5
- **Block 5 (pp44–48, 7.5 min):** 44 S47b 1.5 · 45 S47c 1.5 · 46 S48 1.5 · 47 S50 1.5 · 48 S51 1.5
- **Block 6 (p49, 0.5 min):** 49 S52 0.5

Block sums are 21 / 14.5 / 23 / 13.5 / 7.5 / 0.5 = **80.0**. No minutes changed. The note's pacing table (note:30–37) is unchanged and correct.

**Tech (11; optional, 0 core minutes):** p1 S01 · p2 S02 · p3 S04 · p4 S06 · p5 S08 · p6 S09 · p7 S11 · p8 S13a · p9 S13b · p10 S13c · p11 S15.

## Preference findings

- **Taken:**
  - **P01:** the S48 card is headed "Separate sharing request (fictional)". Note:545 says a different trusted user request permits the exception.
  - **P02:** the S34a note wording, verbatim.
  - **P03:** 7 "technical supplement" mentions and 4 `<code>lec13tech.html</code>` mentions are linked to `lec13tech.html`. No deep anchors were added. The frame numbers cited (3–7) are unchanged.
  - **P04:** the S01 note now gives the lecture scope plus the AgentDojo §3 link; the plan metadata is removed.
  - **P06:** `Allow(a)` replaces `Run(a)` (tech S08).
  - **P07:** the S51 heading is "An authorized action can still carry bad content" in both main and note.
- **Declined: P05.** S43a already keeps raw-untrusted-return isolation and the enforcement assumptions. Adding the generated-code/exception-feedback design detail is optional and would add depth without a teaching need.

## Plan issues

- None blocking.
- One extra edit beyond the findings: the note overclaim sweep softened note:535. "a policy cannot be argued with" became "a correctly enforced policy is not persuaded by wording". It is not a change of argument.
- The rest of the sweep was checked and left as is: "never/always/guarantee" hits are within fictional framing, the CaMeL design statement, or quoted policy text.

## Unsourced items

None new. "CVE: a public vulnerability identifier", the CVE expansion and the plain-language CNA role rest on E11 (CVE Program glossary). "updated 3 November 2026" rests on E07 (evidence.md:45).

## Checks (run on `d0ef10c` content)

- `lint-deck.py`: `ok courses/trustworthy-ai/lec13-prompt-injection.html`, `ok …-note.html`, `ok …lec13tech.html`.
- `find-wordy.py`:
  - Main: no flags.
  - Tech: L123 (17w, S11 "Not covered: …") and L160 (18w, S13c B/block-all sentence). Both render cleanly within a bounded qualifier exception.
- `find-dense.py`: main L264, L336, L726, L1023 `[?]`; tech L117 `[?]`. These are review prompts only, and all render cleanly.
- Parity/minutes check (`check.py`): `main==note True main==plan n/a 49 49` / `minutes 80.0` / `dup ids []`.
- Frames:
  - Main: 49 slides, 1 active, `1 / 49`.
  - Tech: 11 slides, 1 active, `1 / 11`.
- `note-narrow.sh … 430`: `W=430 docScrollW=1185 (n=0 unclipped overflows)`.
- `check-fixtures.py`: `48/48 checks passed`.
- `make-selected-charts.py --check`: `check ok: nasr-table7-selected.svg`, `check ok: camel-v2-table2-selected.svg`.
- Renders at -r 60:
  - Main: full render (49 pages). Changed frames and neighbours viewed: pp1, 4, 6, 11, 15, 16, 17, 19, 22, 24, 25, 33, 46, 47, 48, 49.
  - Tech: full render (11 pages). Viewed pp3, 4, 5, 8, 9, 10, 11.
  - No overflow, clipping, overlap or KaTeX errors, and no type was shrunk.

Integrator re-verification on the committed content: lint ok ×3; `check.py` 49/49, 80.0, no duplicate IDs; `check-fixtures.py` 48/48; `make-selected-charts.py --check` ok for both SVGs; 0 "Appendix C"; full main (49) and tech (11) contact sheets at -r 60 viewed — clean.

## Shared-surface handoff data (integrator only; supersedes work-r1 §handoff and refreshes review Appendix A)

**Counts:** 49 main / 49 note / **11 tech**, 80.0 min. Main pages and IDs are identical to r1. Only line anchors moved, plus these retitles: S27 p17 "The authority question carries across cases"; S51 p48 "An authorized action can still carry bad content"; S52 p49 "Information is not authority."

**Leaf section rows (`courses/trustworthy-ai/OUTLINE.md`).** The main pointer is the frame-start line, with the title line in brackets.

| Section | Pages / first ID | Main | Note | Min |
|---|---|---|---|---|
| Motivation and source authority | 1–13 / S01 | `lec13-prompt-injection.html:83` [86] | `lec13-prompt-injection-note.html:39` | 21 |
| Reported-evidence limits and text boundaries | 14–22 / S20 | `:239` [240] | `:169` | 14.5 |
| Utility/security measurement and adaptive evaluation | 23–35 / S34a | `:348` [349] | `:259` | 23 |
| Conditional CaMeL boundary and evidence | 36–43 / S42 | `:726` [727] | `:440` | 13.5 |
| Least privilege, meaningful approval and case decision | 44–48 / S47b | `:956` [957] | `:522` | 7.5 |
| Sole ending | 49 / S52 | `:1111` [1112] | `:571` | 0.5 |
| Total | 49 main / 49 notes | | | 80 |

**Entire L13 leaf section, `courses/trustworthy-ai/OUTLINE.md:630–699` (all of it up to the `## lec14-agentic-threats.html` line at 700).** Use review-r1 Appendix A "Entire leaf L13 section" verbatim, with these substitutions:

1. Section table: use the anchors above.
2. Evidence clause: "Microsoft CNA CVE-2025-32711" → "Microsoft-issued vulnerability record CVE-2025-32711 (CVE = public vulnerability identifier)". The dates are unchanged.
3. Tech paragraph → "**Tech:** `lec13tech.html`, 11 optional frames, not extra core time:" followed by:
   - p1 S01 title `:41`; p2 S02 zero attacks versus usefulness `:52`;
   - p3 S04 control roles `:64`; p4 S06 per-field influence `:76`;
   - p5 S08 allowed actions and least privilege (Allow(a)) `:88`; p6 S09 provenance labels `:102`;
   - p7 S11 conditional guarantee `:117`; p8 S13a metric denominators (clean user-task completion, user-task completion under attack, attacker success) `:128`;
   - p9 S13b fictional calculation `:142`; p10 S13c reading the fictional case (user failure ≠ attacker success; zero ≠ guarantee; AgentDojo published event also requires no adversarial side effects) `:156`;
   - p11 S15 scope ending ("A guarantee protects its stated boundary.") `:167`.

   Close the paragraph with: "S03, S05, S07, S10, S12, S14 are retired; S13 is replaced by S13a/S13b/S13c."

   These are frame-start lines; title lines are +1, or +3 for S01.
4. The rest of Appendix A's section text applies as written: audience, notes, figures/data and retirement paragraph.

**Leaf index row (`OUTLINE.md:52`).** Use the Appendix A row, with "10 optional tech" → "**11** optional tech".

**Leaf ID paragraph (`OUTLINE.md:61`).** Use the Appendix A text as is. The main IDs are unchanged.

**Leaf tech row (`OUTLINE.md:87`).** Use the Appendix A row with these changes:
- "raw completion under attack" → "user-task completion under attack";
- "10 frames" → "11 frames";
- active list "…S13a, S13b, S13c, S15";
- "original S13 split into S13a/S13b/S13c".

**Root entry (`OUTLINE.md:37`).** Use the Appendix A text, with "10 optional tech" → "11 optional tech".

**Semantic ledger (replaces the work-r1 ledger):**
- third-party data vs jailbreak → S05a/S05b (outcome contrast);
- source-authority distinction → S06/p5;
- authority/permissions → S11, S16;
- proposal/check loop → S12/p9;
- deputy → S14/p11;
- CVE: evidence-reading S20/p14, record/limits S21a/p15 and S21b/p16, conceptual cross-case lens S27/p17 (S22 retired);
- escaping/labels → S30–S32;
- metrics → S34a–S34c;
- AgentDojo → S36–S37;
- adaptive evaluation → S40a–S41b;
- CaMeL → S42–S46;
- least privilege/approval → S47b–S48;
- case replay plus authorization/content-quality distinction → S50–S51 (p47–48);
- ending → S52/p49.

**External clauses.**
- **English L14** (`courses/trustworthy-ai/lec14-agentic-threats-note.html` :71, 103, 123, 280, 299, 321, 650, 960, 1072): use review Appendix A.2 as written, with two refinements:
  - :650 — "S04, line 97" → "S04, line 95" (frame start; title at 96).
  - :321 — you may add the S51 title "An authorized action can still carry bad content".
  - :73 mentions "lec13 permissions and prompt injection" without a page. No change is needed.
- **Korean L14** (`…-note-ko.html` :270, 308, 335, 522, 546, 574, 953, 1390, 1520, 2032, 2573): use Appendix A.2 Korean clauses as written. Main pages are unchanged in r2. The disposition (current versus historical notice) is the parent/L14 owner's call, reconciled against the L14 P6 Korean refresh.
- **Backup** (`courses/trustworthy-ai/backup-lec14-agentic-threats-note.html:405`, `:999`). Current text:
  - :405 = "p4 (S04, line 110) and p14–15 (S11–S12, lines 275–306)";
  - :999 = "p54 and p58–60 taught enforceable boundaries, least privilege and approval".

  Recommended: leave the body as is and add a dated notice that cross-references use the pre-refresh baseline. Current pointers: p2/S04; p8–9/S11–S12; p40/S44b; p44–46/S47b–S48. The parent/L14 owner decides.
- **Talk notes.** `talks/261202YonseifutureAI/261202YonseifutureAI-note.html:81` and `talks/261202YonseifutureAI/261202YonseifutureAI-ko-note.html:82` say "p4 … at baseline 467cf06": keep them unchanged.
- **New, not in review-r1:** the same talk notes also cite L13 by page without a per-line baseline pin:
  - EN :390 "lec13 pp7–9", :402 "lec13 pp7–9", :414 "trustworthy-ai lec13 p29 (S25) and its note";
  - KO :391, :403, :415, by the same pattern.

  S25 is retired in the refresh. Recommended: add "at baseline 467cf06" to these provenance clauses, or a file-level provenance notice, rather than retargeting them. The parent decides.
- **Unrelated old filename.** `courses/trustworthy-ai/backup-fairness-defs-note.html:175` is unrelated (old `lec13tech` filename); preserve it as Appendix A says.
- **Historical mentions.** The leaf mentions at OUTLINE :532 and :797/:896 are historical and must not be retargeted.

**Figures** are unchanged from r1/Appendix A. `sources.md:31` and `nasr-table7-selected.json:6` now carry the B.1 p18 subset locator.

## Blockers

None.
