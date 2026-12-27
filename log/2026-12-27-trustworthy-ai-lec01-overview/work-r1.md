# Work report — round 1

job: 2026-12-27-trustworthy-ai-lec01-overview · plans: plan-v1.md + plan-v2.md (P6)

## Branch and commits

Branch `2026-12-27-trustworthy-ai-lec01-overview`, from baseline `cb0133b`.

| Commit | Content |
|---|---|
| `9410d74` | Log copies: parent job/requests/evidence/plan-v1/plan-v2; child job/requests/evidence/plan-v1 |
| `e12836f` | **ID-only:** `lec01tech.html` slide IDs S01–S07. Nothing else changed. The main deck and note already had S01–S46. |
| `f3c987b` | **P6 archive:** `backup/2026-12-27-trustworthy-ai/` only (285 files) |
| `ddeb5e0` | **L01 content:** main deck, note, tech repairs, `figs/lec01-overview/`, OUTLINEs, log copies (parent plan-v3, child plan-v2, refreshed living files) |
| next commit | this report; SHA in the pointer |

## Per package

All five packages ran as subagents writing fragment files (P1–P4) or the tech file (P5). I assembled, wrote the shared surfaces (S46, note head, OUTLINEs) and checked every package against its renders and sources myself.

- **P1 (S01, S05, S28a, S28b, S06):** new title subtitle "Why useful AI still needs evidence"; human-decision-point workflow; the Arup call split into the flow (S28a) and the missing-check counterfactual (S28b); "Capability Is Not Assurance" answers the title question. The S01 note carries the 35-minute pacing and the optional tech pointer.
- **P2 (S14, S17, S09a, S09b, S11, S13, S18):** Mata v. Avianca flow; GPT-4o sycophancy timeline; Gender Shades setup plus a new IBM bar chart; GPT-2 extraction schematic; prompts as data (labelled fictional scenario); panda→gibbon from the original Fig. 1 images. Dropped: Deloitte, Sharma numbers, Samsung/Garante and the old S09 extras.
- **P3 (S21a, S21b, S48, S49, S50, S23, S47):** retrieval trust boundary; EchoLeak, labelled a research demonstration; Project Vend in three frames (shop, selling below cost, phase-two net worth); July 2026 evaluation boundary; METR's December 2026 assessment as tested vs not established.
- **P4 (S32, S34, S35, S36, S38, S04):** one test vs three trust questions; training vs use; answers vs actions; data, goals and deployment; same model, different permissions; benchmark vs work guarantee, drawn as a schematic curve with no METR numbers.
- **Shared (S46):** a single ending, "Trust needs evidence for a specific use." / "Data, goals and permissions shape the risk." No checklist, course map or boardroom slide. Baseline main-deck CSS pruned to the two classes still used (`.muted`, `.cite-left`).
- **Note:** 26 articles. Each has an h2 equal to the slide title, **Message** with minutes, **Explanation**, and **Details and sources**. The head and intro were rewritten (26 slides, about 35 minutes; tech optional and outside the 35). Narrow-screen CSS added; checked at 430 px with no horizontal overflow.
- **P5 (lec01tech, S01–S07):** "Threat Models: One Useful Notation" (optional); "Same Test, Different Meaning"; "Shorthand: Goal, Knowledge, Actions"; "State the Test-Access Assumption"; "Three Separate Assumption Questions" (NIST AI 100-2e2025, E22); "One Common Image-Input Model: The ε-Ball"; and a closing "Assumptions first". Kerckhoffs claims and the exclusive 2×2 removed; unused `.demo-card` CSS removed.
- **P6:** see below.

Minutes: P1 5.25 + P2 10.5 + P3 9.75 + P4 9.0 + S46 0.5 = **35.0** (summed from the note's Message lines).

## Slide mapping

Baseline IDs are sequential, so baseline page N = S(N).

| Slide ID | Old page | New page | Split or moved |
|---|---|---|---|
| S01 | 1 | 1 | rewritten |
| S05 | 5 | 2 | moved |
| S28a | 28 | 3 | split |
| S28b | 28 | 4 | split |
| S06 | 6 | 5 | rewritten |
| S14 | 14 | 6 | moved |
| S17 | 17 | 7 | moved |
| S09a | 9 | 8 | split |
| S09b | 9 | 9 | split |
| S11 | 11 | 10 | moved |
| S13 | 13 | 11 | moved |
| S18 | 18 | 12 | moved |
| S21a | 21 | 13 | split |
| S21b | 21 | 14 | split |
| S48 | — | 15 | new |
| S49 | — | 16 | new |
| S50 | — | 17 | new |
| S23 | 23 | 18 | moved; replaces the old S23/S24 pair |
| S47 | — | 19 | new |
| S32 | 32 | 20 | rewritten |
| S34 | 34 | 21 | rewritten |
| S35 | 35 | 22 | rewritten |
| S36 | 36 | 23 | rewritten |
| S38 | 38 | 24 | rewritten |
| S04 | 4 | 25 | moved |
| S46 | 46 | 26 | rewritten |

Retired (27): S02, S03, S07, S08, S10, S12, S15, S16, S19, S20, S22, S24, S25, S26, S27, S29, S30, S31, S33, S37, S39, S40, S41, S42, S43, S44, S45. Each original survives unchanged in `backup/2026-12-27-trustworthy-ai/lec01-introduction.html` (and in its note) at its baseline page. Retained 19 + retired 27 = 46.

lec01tech: same 7 pages, IDs S01–S07; page order unchanged.

## Deviations from the plan

1. **S49 title:** used the plan's alternative, "A Sale Can Still Lose Money".
2. **S17 label (my correction to P2's draft):** the timeline label "judged far too agreeable" paraphrased beyond the source. It now reads "not meeting expectations", following OpenAI's post ("By Sunday, it was clear the model's behavior wasn't meeting our expectations"). The aria-label was changed to match.
3. **S50 marker names:** the dashed-line labels in Anthropic's original chart (CRM, Claude Sonnet 4, …) are about 10 px at slide size and won't read from the room. Axes and ticks do read. I kept the original chart (no repaint, CSS crop only), with the key line outside it, and the note names every marker. Widening the image would break the vertical budget. If you want an enlarged outside marker key, that is a round-2 item.
4. **S47 empty space:** the two boxes leave the bottom third of the slide empty. I accepted this rather than add a visual without a source. Preference item.
5. **S04 figure:** a schematic logistic curve labelled "Illustrative curve, not METR data", rather than the old METR plot.
6. **CSS:** each package used its own scoped prefix (`p1-`…`p4-`, `sh-`). Unused baseline CSS was removed (no visual change; all 26 frames re-rendered afterwards).

## Plan issues (need a decision from slides-review)

1. **S28a/S28b (E10):** the plan's "senior colleagues" has no source; the slide says "apparent CFO". "Employee" is inferred from the source's "informant". Five accounts is supported.
2. **S13:** cites E02 loosely; there is no dedicated source for the retention/training questions, and no vendor policy was checked. The slide labels it a fictional scenario.
3. **S14 note:** uses the court's bad-faith finding from ECF 54, p. 2, which goes beyond E05/E16. Add it to evidence or I drop it.
4. **S04 new source:** METR, "Measuring AI Ability to Complete Long Tasks", 19 Mar 2025, Summary section (logistic fit, 50% horizon, multi-step software and reasoning tasks, depends on the task suite and the human baseline). I fetched it and checked it. It is not in evidence.md; please add it or point me to a replacement.
5. **S32:** adds a third row, "Fairness: not tested", so the slide carries the required fairness point. Confirm.
6. **S38 note:** the example controls (approval step, send permission) are illustrative, not sourced.
7. **EchoLeak (S21b):** "2025" comes only from the Cato page's publication metadata (2025-05-31). No CVE, no CVSS and no mechanics are on the slide; Microsoft's advisory was not inspected.
8. **L14 cross-references, outside this job's files:** `lec14-agentic-threats-note.html:71` and `lec14-agentic-threats-note-ko.html:270` point to "`lec01-introduction.html` p32 and p38–40", pages that no longer exist in that form. Nearest new pages: p20 (S32, trust questions) and the optional `lec01tech.html` (threat-model notation). Fix in the L14 child.
9. **Orphaned figures:** six figures are now used by no live deck: `canaries-22-25.png`, `eykholt-stopsign.png`, `metr-task-length.png`, `panda-gibbon.png`, `uber-tempe-ntsb.jpg`, `wei-jailbroken.png`. The archive has its own copies. I left them in `figs/` (deletion is outside scope). Decide at course closeout.

## Unsourced facts

None on the slides. Plan issues 1, 2, 3, 6 and 7 cover the borderline note and slide statements. Every slide cite names a source with a section, page or figure locator; illustrations are labelled as such.

## Figures

`courses/trustworthy-ai/figs/lec01-overview/`. Regenerate with `cd courses/trustworthy-ai/figs/lec01-overview && python3 generate-figures.py`. I re-ran it after commit and it reproduced byte-identical output.
- `gender-shades-ibm.svg`: IBM darker female 34.7% vs lighter male 0.3% error, Buolamwini & Gebru 2018, Table 4, p. 9.
- `p2-goodfellow-fig1-original.png`, `p2-goodfellow-fig1-adversarial.png`: embedded images extracted with pdfimages from arXiv 1412.6572v3, p. 3, unmodified.
- Reused read-only from lec14: `figs/lec14-finale-refresh/p1-vend1-shop.png`, `p1-vend2-networth.png` (CSS crop only).

## P6 — frozen archive

- **Path:** `backup/2026-12-27-trustworthy-ai/`, commit `f3c987b`.
- **Contents:** 283 copied files read with `git show` from `cb0133b` (never the worktree): the 42 core HTML files (14 main + 14 note + 14 tech, original names; the original 46-frame L01 and the pre-ID tech), `demos/rr-simulator.html`, and 240 figure files. Plus `README.md` and `INVENTORY.tsv`.
- **Closure:** the transitive closure of course-local `src`/`href`/`url()` references, plus figure paths the notes name in `<code>figs/…</code>`. Korean files, `backup-*` decks and OUTLINEs are excluded.
- **README:** source SHA and date (`cb0133b`, merge of PR #87, 2026-12-25); historical, not maintained or refreshed, external links not re-checked; clickable main/note/tech entry points for all 14 lectures; the exact-copy check command.
- **Inventory:** `INVENTORY.tsv` has the source path, archive path and sha256 for all 283 files.
- **Exact copy:** for every row, `git rev-parse cb0133b:<src>` = `git hash-object <dst>`. 283/283 match, 0 mismatches; re-run after commit. No path adjustments were needed; every file is byte-identical.
- **Dependencies:** 0 unresolved local refs. The 7 shared refs (`reference/colors_and_type.css`, `deck.css`, `deck.js`, KaTeX css/js/auto-render, `kor-eng2.png`) resolve through `../../reference/` at the same depth. No reference duplicate.
- **Renders:**
  - Archived L01: title (p. 1), figure frame (p. 4) and final frame (p. 46) render with fonts, logo and images. The note opens (79 PDF pages, 46 entries) and the tech opens (7 pages).
  - Page counts for the 14 archived main decks match the baseline OUTLINE: 46, 69, 70, 65, 68, 75, 75, 101, 91, 88, 74, 87, 65, 59.
  - One figure-bearing frame per deck rendered with its image loaded (lec01 p4, 02 p7, 03 p27, 04 p11, 05 p12, 06 p14, 07 p17, 08 p7, 09 p6, 10 p7, 11 p4, 12 p5, 13 p9, 14 p7).
- **Other backups:** `backup/2026-08-23-pre-docs-slim/` has no diff against `cb0133b`. Revised files stay in `courses/trustworthy-ai/`.
- **Discovery:** a pointer in the course OUTLINE's Backup section and in the L01 History paragraph.
- **Linter side effect:** the duplicate basenames made `outline-lint` flag ambiguous names. I qualified those paths in the root OUTLINE (lec02 rows), the course OUTLINE (lec14 provenance files) and `talks/krafton270108/OUTLINE.md` (one lec14 path). Path text only.

## OUTLINE

- **Course OUTLINE:**
  - Header: audience, mode and pacing (L01 35 min revised; L02–14 target 80 min, unrevised baseline).
  - Rows rewritten: L01 index row, lec01tech row, and the full L01 section (sections table with line pointers, figures, citations, note structure, history, retired IDs, orphaned figures).
  - Note-structure paragraph: now says L01 differs.
  - Two stale "lec01" figure mentions in the L10 and L11 sections.
  - Archive pointer added; "Reading this file" count updated.
- **Root OUTLINE:** Trustworthy AI bullet; threat-model lookup row now points to `lec01tech.html:55` and `lec01-introduction.html:612`.

## Checks run

- `lint-deck.py`: ok for main, note and tech.
- `find-wordy.py` (main): no flags.
- `find-dense.py` (main): 7 flags (78–93 words) on SVG-diagram slides. The counts include SVG labels and cite lines; body prose is within limits, and renders show no crowding.
- IDs: main and note one-to-one and in the same order (26/26); all h2 texts match; minutes total 35.0.
- **Renders:**
  - Every package preview at `-r 60`, all frames read.
  - After final assembly and CSS pruning, all 26 frames re-rendered at `-r 60` and checked together; no overflow, overlap or footer collision.
  - S50 at 150 dpi (by P3).
  - lec01tech: all 7 rendered, pages 2–6 read.
  - Note at 430 px.
- `outline-lint.py`: 0 stale/missing pointers; 5 warnings, all pre-existing (infotheory, privacy). Baseline had 7.
- Figure generator: reproduced byte-identical.
- Archive: 283/283 hash match.
