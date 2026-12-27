# Work report: round 2

job: 2026-12-27-trustworthy-ai-lec04-memorization · plan: plan-v3.md (inherits plan-v2.md) · review: review-r1.md

## Commits

| Commit | Content |
|---|---|
| `d6ae270` | Log copy: `review-r1.md`, `plan-v3.md`, unchanged. |
| `f36302f` | Round-2 content: main, note, tech, `checks/check-lec04-memorization.py`, `figs/lec04-memorization/{generate-charts.py,dedup-one-epoch.svg,SOURCES.md}`. |
| next commit | This report plus refreshed `job.md`, `requests.md`, `evidence.md`. The pointer gives its SHA. |

No OUTLINE, `reference/`, `scripts/`, `backup/`, other lecture, shared figure or parent record changed. The chart data in `chart-data.json` is unchanged.

## Findings

| Finding | Fix (current lines) |
|---|---|
| F01 reading scale | Main `.m4-key` (`lec04-memorization.html:23`) no longer overrides size or line height. Each key entry is one ordinary body-size paragraph with a bold label: S31b `:592`, S32b `:643`, S58c `:894`, S59d `:984`, S57b `:1163`, S50 `:1307`. The S50 generator draws labels at 40 (was 36) and has a wider label column; the data and the zero-based linear scale are unchanged. The SVG was regenerated (two runs byte-identical) and its hash updated in `SOURCES.md`. Tech: the shrink and tight-rhythm overrides for `.m4-math`, `.m4-defs` and `.m4-tab` are removed (`lec04tech.html:18–27`). Definitions and fixture tables use the deck's ordinary body treatment, and the primary diagram labels on S02, S03, S05, S17, S11b, S13a, S13b and S14 were enlarged. Tech S12 was split so that each step reads at normal scale (below). |
| F02 S58c counting rule | The y key reads "% of 10,000 tested sequences whose estimated near-match probability is ≥ 0.001". The qualifier reads "Same method and fixed decoder, wider rule: a lower bound, not a per-query chance." The alt text matches. The note (`-note.html:266`) states the numerator, the denominator, the threshold, the fixed decoder and why incomplete search undercounts. The red-solid 1.42% → 2.57% comparison and the source ε axis are unchanged. |
| F03 S69 worked record | Rebuilt as a fictional release record (S69, `lec04-memorization.html:1494`). Tested: chat interface, notes prefixes, greedy, exact + 1-edit. Observed: no matches under these rules. Not tested: other decoders, larger budgets, other data. Decision: restricted pilot, monitor, re-test after changes. It is marked fictional in a pill, in the qualifier and in the cite line. The note (`-note.html:458`) matches and keeps 1 min. S65 remains the only closer. |
| F04 canary priors | S13 qualifier: "Chosen at random by the auditor; the model's probabilities need not start equal." S14 intro: "a warning sign, not proof". Notes S13 (`:130`) and S14 (`:138`) separate the auditor's random planting from the model's prior probabilities and call the rank a diagnostic, not causal proof. |
| F05 math labels | Plain-language diagram labels instead of formula imitations, as plan-v3 allows. No SVG subscript tspans remain in tech. Formal symbols stay in the KaTeX blocks and definitions: S03 prefix / greedy decoder / output / "equals the target?"; S05 true prefix / known target; S17 law A / law B; S11b only the target / up to 1 edit / up to 2 edits, plus "Each larger $b$ adds outputs, so $p_b$ cannot fall"; S13a matches / tested. |
| F06 S34a | The note's "in expectation" and conditional-entropy sentences are removed. The diagram is called intuition, and the evidence is called an aggregate trend in the cited study, not a guarantee for every prompt, model or decoder. |
| F07 S57b (preference, taken) | The key reads "N = 258 initial-probe attempts, not complete-book trials". The note names the reference book by title only (*Harry Potter and the Sorcerer's Stone*), as plan-v3 allows. No book text or procedure. |

Other preference items taken: primary labels enlarged on tech S02, S13b and S14 beyond the cited frames. Accepted choices kept as plan-v3 §7 says: the two-bar tech S13b and the source ε axis on S58c.

## Splits and sequences

Main: no splits. 56 frames, 80.0 min; blocks A 11 · B 14 · C 13 · D 15 · E 14 · F 13. Per-slide minutes unchanged from round 1.

Tech: S12 split into three frames, with toy values unchanged:
- **S12** "A Partial Sum Is a Lower Bound" (`lec04tech.html:253`): formula, $A$ and $\hat p_b$, "Missed outputs only lower the sum".
- **S12b** "A Toy Search Misses Outputs" (`:267`): output, probability, edits from target, found in $A$.
- **S12c** "The Found Sum Stays Below" (`:283`): $b$, $p_b$, $\hat p_b$; "$\hat p_b = 0$ is no upper bound".

Tech order (16 frames, `1 / 16`): S01 p1 · S02 p2 · S03 p3 · S05 p4 · S06 p5 · S16 p6 · S17 p7 · S11a p8 · S11b p9 · S12 p10 · S12b p11 · S12c p12 · S13a p13 · S13b p14 · S14 p15 · S15 p16. No further retirements; the retired list stays S04, S07–S10.

## Fact flagged for evidence

The book title in the S57b note is not in `evidence.md`. The worker read it from the source itself (arXiv 2601.02671v1, Figure 1 and caption, PDF p. 2, "BoN N = 258, nv-recall = 95.8%"). I have not verified the title independently. Please confirm it and add it to the evidence register, or I remove it in round 3.

## Plan issues

None.

## Checks

- `lint-deck.py`: ok on main, note and tech.
- `find-wordy.py` (main): one flag, `:1314`, the S50 x-axis key (16 words), kept as a §1 plot-key exception. It renders on three clean lines.
- `find-dense.py`: main `:643`, `:894`, `:1494` (keyed figures and the record, 84–107 words including SVG text) and tech S12b and S13b. These are review prompts only; the renders have no overflow.
- Parity script: main == note, 56/56, 80.0 min, no duplicate IDs, no title mismatch.
- `check-lec04-memorization.py`: `OK: lec04 data, toy fixtures, subset bound, main/note parity (56 frames, 80.0 min), tech IDs, distinctions`.
- Note at 430 px: 0 unclipped overflows.
- Renders at `-r 60`: the worker rendered both decks and read main p14, 15, 21, 23, 31, 35, 42, 48, 55 and tech p2–15. It fixed an S11b overflow, uppercased KaTeX in table headers ($p_b$ rendering as P_B) and a broken "≥50-token" wrap. I re-rendered both decks and read main p14, p31, p48, p55 and tech p9, p11. All are at body scale, with no overflow, overlap or missing glyph.

## Shared-surface handoff (replaces the work-r1 section where values changed)

Proposal only. No OUTLINE, navigation or cross-lecture file was edited.

### Section locations (first `<div class="slide"` line)

| Block | Pages | First → last slide line |
|---|---|---|
| A Why it matters; what counts as a match | 1–8 | `:38`–`:246` |
| B Extraction tests and canaries | 9–17 | `:247`–`:512` |
| C What drives memorization | 18–26 | `:513`–`:743` |
| D Denominators, near-matches and controls | 27–36 | `:744`–`:1035` |
| E Case evidence | 37–46 | `:1036`–`:1275` |
| F Controls and close | 47–56 | `:1276`–`:1528` |

### Course `OUTLINE.md`

Line 43: unchanged from work-r1 except that the tech count becomes 16:
```
| 4 | `lec04-memorization.html` | Memorization & training-data extraction | **rebuilt 2026-12-27 (job `2026-12-27-trustworthy-ai-lec04-memorization`), 80 min, concept-first** (56 sl; note 56 entries, Message/Explanation/Details and sources; 5 cited paper-figure crops + 1 generated Table 4 chart in `figs/lec04-memorization/`; tech 16 sl) |
```

Line 78:
```
| `lec04tech.html` | Wk 4 (memorization) | **Memorization, formally**: a match depends on the test; fixed-continuation (prefix → hidden suffix) test; auditor vs outsider information; a rate needs its test set; canary rank and exposure; same rank, different probability; near-match event within $b$ token edits and its summed probability $p_b$; a partial sum is a lower bound (toy fixture over three frames); training vs control rates, short-match comparison (Cooper et al. 10-token rates, counts our conversion); what controls contain; a match describes a specified test. Scaling-law frames retired | **rebuilt 2026-12-27** (16 sl; IDs S01–S03, S05, S06, S16, S17, S11a, S11b, S12, S12b, S12c, S13a, S13b, S14, S15; S04, S07–S10 retired) |
```

Lines 181 and 220 and the root line 37 and lookup row: as in work-r1. In the lookup row, the formal range becomes `courses/trustworthy-ai/lec04tech.html:216-356`.

New leaf section, before `## lec08-adversarial.html` (line 241), after the L03 section. The topic paragraph is as in work-r1; the header and table are:
```
### Sections (56 slides, 80 min: why and what counts 11 · tests and canaries 14 · drivers 13 · denominators and controls 15 · case evidence 14 · controls and close 13)

| Section | Slides (IDs) | Lines | Notable visuals |
|---|---|---|---|
| Why it matters; what counts as a match | 1–8 (S01 S05a S05b S66 S06 S07a S07b S16) | `:38`–`:246` | exact vs small edits `:153`, `:185` · facts vs quoted records `:221` |
| Extraction tests and canaries | 9–17 (S08a S08b S09a S09b S12 S13 S14 S15 S67) | `:247`–`:512` | prefix → hidden continuation `:247` · canary rank vs leak probability `:445` · no match is limited `:480` |
| What drives memorization | 18–26 (S10 S30 S31a S31b S32a S32b S33 S34a S34b) | `:513`–`:743` | Carlini 2023 Fig. 1(a) crop `:592` · Fig. 1(b) duplication crop `:643` · context `:691` |
| Denominators, near-matches and controls | 27–36 (S29a S29b S58a S58b S58c S59a S59b S59c S59d S68) | `:744`–`:1035` | near-verbatim Fig. 3 crop `:894` · matched-controls Fig. 3 crop `:984` |
| Case evidence | 37–46 (S19a S19b S23 S26 S57a S57b S57c S57d S40a S40b) | `:1036`–`:1275` | production books Fig. 1 first bar `:1163` · negative control `:1212` · near-copy images `:1254` |
| Controls and close | 47–56 (S49 S50 S51 S52a S52b S53 S54 S55 S69 S65) | `:1276`–`:1528` | Table 4 dedup chart `:1307` · test vs guarantee `:1468` · worked release record `:1494` · close `:1522` |

**Note:** one article per slide (Message with minutes → Explanation → Details and sources); 56 entries, 80.0 min. **Figures:** `figs/lec04-memorization/SOURCES.md`; chart values and source constants checked by `checks/check-lec04-memorization.py`. **Tech map:** S01 p1, S02 p2, S03 p3, S05 p4, S06 p5, S16 p6, S17 p7, S11a p8, S11b p9, S12 p10, S12b p11, S12c p12, S13a p13, S13b p14, S14 p15, S15 p16; retired S04, S07–S10.
```

### Count locations

Main `1 / 56` (`lec04-memorization.html:1529`), tech `1 / 16` (`lec04tech.html:395`), note intro "56 slides, 80 minutes" (`lec04-memorization-note.html:24`). The course rows and the leaf header are above.

### External references

Unchanged from work-r1. `backup-governance-note.html:72` still needs a parent decision.
