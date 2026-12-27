# work-r2 — 2026-12-27-trustworthy-ai-lec08-adversarial

Round-2 corrections against review-r1 and plan-v2. Frozen plan-v1 and work-r1 are unchanged.

## Branch and commits

Branch `2026-12-27-trustworthy-ai-lec08-adversarial`. Previous pushed head: `979845b` (work-r1).

| Commit | Content |
|---|---|
| `5d91a6a` | Copy review-r1 and plan-v2 unchanged; refresh job, requests and evidence (E11–E15) |
| `e816b8d` | Corrections F01–F13, F16, F17 |
| `9cf9749` | S84 key shortened to six rendered lines (F12) |
| `efe3211` | Math labels moved to the KaTeX layer (F14) |
| work-r2 commit | This report; living files refreshed (no change from the owner copies) |

The exact pushed head is the SHA in the pointer. Content head for every check below: `efe3211`.

## Finding dispositions

| ID | Disposition | Where (commit) |
|---|---|---|
| F01 | Fixed. S90 takeaway: "Common corruptions are their own test. A norm certificate covers its stated region, not every blur." The aria uses region membership. Note S90 states coverage as set membership (classifier, input, norm, radius); no membership is established for blur; blur stays outside the contrast-only family. Details cite Cohen, Rosenfeld and Kolter §3.1 Theorem 1 (E06, E13). | main S90, note S90 (`e816b8d`) |
| F02 | Fixed. S83: "A 90% vote share is not a 90% bound. α bounds certificate error for one input; it is not field risk." Note S83: α is at most the probability of an invalid certificate for one fixed input; it is not a label error rate or field risk (E13). Tech S21 key: "α: upper bound, for one fixed input, on the chance over sampling of an invalid certificate. Not label error or deployment risk." | main S83, note S83, tech S21 (`e816b8d`) |
| F03 | Fixed. S75 SVG reads "72% is an upper bound;" / "the true robust fraction is unknown". The aria says "anywhere from none up to all 72". Note: the robust subset may be any subset of the 72, including all 72; the denominator stays 100. | main/note S75 (`e816b8d`) |
| F04 | Fixed. S102: "reduce one cue while trying to preserve others"; sublabels "texture mostly kept" / "shape mostly kept"; muted line "Preservation is approximate. A different question from cue conflict; not pooled."; the cite adds §6. Notes S102/S103: approximate preservation; sensitivity, not necessity; new Details paragraph on limits (E12; §4.1 p5, §6 p10). | main S102, note S102/S103 (`e816b8d`) |
| F05 | Fixed. S18: "A search can miss failures. Finding none does not prove there are none." Note S54: start from a correct input; an originally wrong case already fails robust correctness and stays in the denominator. Notes S56 and S100: a pass is scoped evidence, not proof. | main S18; note S54, S56, S100 (`e816b8d`) |
| F06 | Fixed. Notes S06 and S97: an edited amount changes document meaning and is outside the content-preserving family whether or not the category changes; S97 is a separate text illustration (E10, E15). S97 main takeaway: "A separate text example, not a router contrast test. Meaning must be checked, not assumed." Values 1200/2100 kept. Main S06 needed no change. | note S06/S97, main S97 (`e816b8d`) |
| F07 | Fixed. Geirhos locator is §3.1, PDF p5, Fig. 4 p6: S07 main cite, note S07 and S36, SOURCES.md (the earlier §3.2 is recorded as corrected per E11). Note S82: "generally not evaluated exactly for the large neural classifiers studied here…". Note S70: "Without a suitable test and independent checking, confidence in the claimed robustness score is weaker." | main S07, note S07/S36/S70/S82, SOURCES.md (`e816b8d`) |
| F08 | Fixed. S105 title "Route Low-Contrast Cases for Review" (main, note, checker's expected title). Note adds "reviewers can also err" and "aims to limit automated-routing exposure". | main/note S105, checker (`e816b8d`) |
| F09 | Fixed. S44: "Euclidean (L2) rule". S81 takeaway: "One classifier, one input, the Euclidean (L2) ruler, one radius." | main S44, S81 (`e816b8d`) |
| F10 | Fixed. Eight targeted optional pointers in note Details, not blanket duplication: S54, S75 → tech S05 p5; S65 → S14 p7; S80 → S17 p8; S81 → S19 p10; S82 → S18 p9; S83 → S21 p11; S84 → S22 p12. | note (`e816b8d`) |
| F11 | Fixed. The S65 dashed "__ %" slots are now solid boxes that name the measures ("share correct on ordinary cases", "share surviving the stated tests"). The aria and cite say "Conceptual card; no values." Note S65 names the measures; no numbers added. | main/note S65 (`e816b8d`) |
| F12 | Fixed. S08: result sentence removed, muted line kept. S72 keys: "x: reported robust accuracy (%)", "y: re-evaluated robust accuracy (%)", "diagonal: agree; below: lower on re-evaluation". S84 key: "Approximate certified accuracy / 2019 ImageNet ResNet-50 / 500 sampled certificates / Selected cells, not a cross-model trend", which renders as 6 lines. σ = 0.50 stays on the plot label ("same smoothed model, sigma 0.50"), so it is not repeated in the key. | main S08, S72, S84 (`e816b8d`, `9cf9749`) |
| F13 | Fixed. S71: the takeaway is removed and the rows are kept. S73: header band and takeaway removed; five rows (viewBox 1080×334). The aria says "One historical leaderboard card, one question." | main S71, S73 (`e816b8d`) |
| F14 | Fixed. Every symbol listed is now a KaTeX overlay on the figure; no symbol was replaced by plain words. Main: S43–S45 tuple (0.03, 0.04); S54 x, y, f; S55 x, x′, f; S56 x; S81 x and R (L2); S82 f, g and "g is not f" (plus the HTML caption's g). Tech: S04 δ; S05 S(x), T, x; S08 both ledgers (a, b, c, s, a′, b′, c′, s′ and their operators); S18 x, x + noise, σ, f, g; S19 R. Overlay CSS is under the `.m8z-` prefix. Labels are 1.55rem, and 1.8rem on tech S05, whose figure is scaled down, so no label is smaller than the SVG text it replaced. One change: the S43–S45 tuple uses regular KaTeX weight because the bold version touched the S44 key. Geometry, values and aria text are unchanged. Visible words are unchanged, so the notes need no edit. | main, tech (`efe3211`) |
| F15 | Done. See "Parent handoff" below. | this report |
| F16 (optional) | Taken: S71 row "declared restrictions; some model types excluded"; S61 "An additional test found more failures."; note S61 "adding a second test … does not make it better than Test A in general"; note S105 wording above. | `e816b8d` |
| F17 (optional) | Taken: SOURCES.md records that the crop hash is environment-specific. ZapfDingbats and Helvetica are not embedded in the source PDF; fontconfig maps them to D050000L and Nimbus Sans. Byte-identical reproduction is not claimed. | `e816b8d` |

No plan issues and no new unsourced facts. No new asset filenames; the four asset files are byte-identical to work-r1.

## Slide map (content `efe3211`)

Main/note: 50 / 50, h2 parity true, note minutes 80.0. Sections 20 / 16 / 24 / 11 / 9.

| p | ID | Title | main line | note line | min |
|---|---|---|---|---|---|
| 1 | S01 | Adversarial Robustness | 79 | 36 | 0.5 |
| 2 | S04 | Small Changes, Real Decisions | 104 | 46 | 1.5 |
| 3 | S05 | Accuracy Describes Tested Inputs | 140 | 57 | 2 |
| 4 | S06 | Changed Inputs, Changed Question | 177 | 68 | 1.5 |
| 5 | S10 | Robustness Needs a Scope | 217 | 80 | 1.5 |
| 6 | S13 | A Label Can Change | 251 | 92 | 2 |
| 7 | S14 | Input, Rule, Outcome | 283 | 103 | 1.5 |
| 8 | S18 | Selection Changes the Test | 310 | 114 | 1.5 |
| 9 | S07 | Different Cues, Same Picture | 338 | 126 | 2 |
| 10 | S08 | These CNNs Favored Texture Choices | 372 | 136 | 2 |
| 11 | S102 | A Different Test Suppresses Cues | 393 | 147 | 2 |
| 12 | S103 | Local-Shape Suppression Hurt More Here | 425 | 159 | 2 |
| 13 | S20 | Training Leaves Gaps | 435 | 170 | 1.5 |
| 14 | S24 | Small Contributions Can Add | 462 | 180 | 1.5 |
| 15 | S29 | Useful Features Need Not Be Stable | 479 | 192 | 1.5 |
| 16 | S36 | One Failure, Several Explanations | 509 | 202 | 1.5 |
| 17 | S41 | Name the Test Conditions | 535 | 212 | 2 |
| 18 | S42 | A Budget Limits Change | 570 | 223 | 1.5 |
| 19 | S43 | Bound Every Coordinate | 595 | 233 | 1.5 |
| 20 | S44 | Bound Total Distance | 625 | 244 | 1.5 |
| 21 | S45 | Different Rulers, Different Claims | 658 | 255 | 1 |
| 22 | S46 | Access Shapes Evaluation | 685 | 265 | 1.5 |
| 23 | S52 | Define Failure Before Testing | 712 | 276 | 1 |
| 24 | S54 | Start With One Case | 737 | 286 | 1.5 |
| 25 | S55 | One Counterexample Refutes This Claim | 758 | 296 | 1.5 |
| 26 | S56 | A Search Can Miss Failures | 782 | 305 | 1.5 |
| 27 | S61 | Weak Tests Can Look Reassuring | 811 | 314 | 1.5 |
| 28 | S63 | The Desired Property Covers the Set | 835 | 324 | 1.5 |
| 29 | S64 | Train for Difficult Variants | 862 | 333 | 2 |
| 30 | S65 | Report Utility Beside Robustness | 889 | 342 | 1.5 |
| 31 | S70 | Validate the Evaluation | 913 | 352 | 1.5 |
| 32 | S71 | Standardization Helps Comparison | 941 | 361 | 1.5 |
| 33 | S73 | A Benchmark Is a Contract | 966 | 370 | 1.5 |
| 34 | S74 | Count Correct Tested Survivors | 992 | 379 | 1.5 |
| 35 | S75 | Seventy-Two Is a Test Result | 1113 | 388 | 2 |
| 36 | S72 | Re-Evaluation Lowered Many Scores | 1234 | 398 | 2 |
| 37 | S77 | Not Found Does Not Mean Absent | 1250 | 408 | 1.5 |
| 38 | S79 | One Ruler Is Not Every Ruler | 1274 | 417 | 1.5 |
| 39 | S80 | Tests and Certificates Differ | 1302 | 426 | 1.5 |
| 40 | S81 | A Certificate Has a Boundary | 1330 | 436 | 2 |
| 41 | S82 | Vote Over Noisy Inputs | 1354 | 446 | 1.5 |
| 42 | S83 | Estimation Adds Uncertainty | 1388 | 456 | 1.5 |
| 43 | S84 | Larger Certified Radii Cover Fewer Cases Here | 1417 | 466 | 2 |
| 44 | S90 | Ordinary Shifts Need Their Own Tests | 1433 | 477 | 1.5 |
| 45 | S97 | Language Changes Need Validity Checks | 1452 | 486 | 1 |
| 46 | S104 | The Router Failed a Declared Test | 1479 | 495 | 2 |
| 47 | S105 | Route Low-Contrast Cases for Review | 1504 | 504 | 2 |
| 48 | S106 | A Changed Pipeline Needs Rechecking | 1535 | 513 | 2 |
| 49 | S107 | Evidence Supports a Bounded Pilot | 1561 | 522 | 2 |
| 50 | S100 | Trust the Stated Test, Not the Adjective | 1585 | 531 | 1 |

Tech (13 frames, optional, outside the 80 minutes): p1 S01 Allowed Sets, Tests and Certificates `:47`; p2 S02 Seventy-Two Survivors Are Not a Certificate `:59`; p3 S03 Correctness Is the Event `:86`; p4 S04 An Allowed Set Needs Units `:111`; p5 S05 Empirical Survivors Bound Robust Accuracy `:138`; p6 S08 Scores Aggregate Contributions `:164`; p7 S14 A Defensive Robust Objective `:199`; p8 S17 Three Kinds of Claim `:223`; p9 S18 Smoothing Defines a New Classifier `:249`; p10 S19 The Radius Is Conditional `:279`; p11 S21 Sampling Requires Confidence `:307`; p12 S22 Read a Radius Carefully `:333`; p13 S24 closer "Scoped" `:360`.

## Checks (content `efe3211`)

- `lint-deck.py`: ok for main, note and tech.
- `checks/check-lec08-adversarial.py`: `OK: lec08 structure, fixtures, published cells, sources and paths`. The only checker edit is S105's expected title, an authorized change. No assertion was weakened.
- `generate-figures.py --check`: "generated SVGs match source-data.json". Asset sha256 prefixes: `p1-suppression-relative.svg` a9da3dff91f31992, `p4-certified-radius.svg` 60cf5426ff7570c6, `p1-geirhos-fig4.png` 41409ee59d942a94, `p3-robustbench-fig2-middle.png` 34eb2d18e96bafb3.
- Main/note parity: 50 = 50, no duplicate IDs, 80.0 min.
- Narrow note at 430 px: 0 unclipped overflows. That covers the affected note entries S06, S07, S36, S54, S56, S61, S65, S70, S71, S75, S82, S83, S90, S97, S100, S102, S103 and S105, plus the eight tech pointers.
- `find-wordy.py`: one review prompt, S90's 16-word takeaway (two short sentences, review-specified wording). It renders on two lines at body size, a bounded exception under DESIGN_SYSTEM §1.
- Renders at `-r 60`:
  - Every changed main frame and its neighbours: p8–12, p18–27, p29–37, p39–48.
  - Tech p3–12.
  - Single pages at `-r 100`: main p21 (S45 tuple next to the marker) and tech p5 (overlay sizes).
  - The only defect found, the 8-line S84 key, was fixed in `9cf9749` and re-rendered at 6 lines. All other frames render clean: KaTeX typeset with no raw `$`, no overlap, no overflow, no type reduced.

## Parent handoff (proposal only; complete AppendixA)

None of these shared paths changed on this branch, so line numbers in OUTLINEs and siblings are baseline lines on this branch. L08 anchors are from content `efe3211`. Every row of work-r1's handoff not restated below is superseded by this section.

**Final counts:** 50 main / 50 note / 13 tech. 80.0 min. Sections 20/16/24/11/9. Two source crops and two charts redrawn from tables. Checker: `checks/check-lec08-adversarial.py`.

### 1. Root `OUTLINE.md`

**L37:** take Lecture 08 out of "Lectures 03–14 … remain the unrevised baseline until revised" and add:
`Lecture 08 is refreshed for mixed-background graduate working students: 50 main frames, 50 paired notes, 80 minutes, 13 optional technical frames. It connects allowed test-time changes to scoped empirical evaluation, conditional certificates and a completed fictional deployment decision. Originals remain archived.`
Sibling statuses stay as the parent has them.

**Quick lookup (trustworthy-ai rows L193–198): add exactly one row.** No parallel taxonomy.
`| Adversarial robustness: allowed test-time changes, tested-survivor upper bounds, scoped smoothing certificates | `courses/trustworthy-ai/lec08-adversarial.html` · optional formal `courses/trustworthy-ai/lec08tech.html`; exact source/ID/line map in the course leaf OUTLINE |`

### 2. Course leaf `courses/trustworthy-ai/OUTLINE.md`

- **L8–11, pacing:** remove Lecture 08 from "Lectures 03–14 … still the unrevised baseline" and add: "Lecture 08 is refreshed (2026-12-27): 50 main frames, 50 paired notes, 80 minutes, 13 optional technical frames."
- **L47, lecture index row:**
  `| 8 | `lec08-adversarial.html` | Test-time robustness: allowed changes, honest evaluation, scoped certificates and a bounded deployment decision | **rebuilt 2026-12-27** (50 main / 50 note, 80 min, concept-first; 13 optional tech; original archived) |`
- **L61, stable-ID paragraph, append:**
  `lec08 (refresh 2026-12-27) keeps baseline main/note IDs for 44 slides, adds S102–S107 and retires 57; ID order is not page order (S07/S08 follow S18, S72 follows S75). lec08tech IDs S01–S24 were assigned on the baseline pages (ID-only commit); 13 are kept and 11 retired.`
- **L62:** the dated historical correction paragraph is preserved unchanged.
- **L82, tech row:**
  `| `lec08tech.html` | Wk 8 (adversarial robustness) | Allowed-set definitions; fixed-set clean/tested/robust accuracy distinction; symbolic additive score; defensive robust objective; smoothed classifier, conditional radius and one-input confidence bound | **refreshed 2026-12-27** (13 optional frames, outside the 80-minute core; no attack construction or solver recipes) |`
- **L118, figure bullet:**
  `- L08: Geirhos2019 Fig. 4 cue-conflict chart (crop); Burgert2025 Table 3 selected relative-accuracy bars (redrawn); RobustBench2021 Fig. 2 middle historical evaluation (crop); Cohen2019 Table 1 selected σ = 0.50 bars (redrawn). Locators and handling: figs/lec08-adversarial/SOURCES.md. Fictional geometry/count illustrations are labelled on the slide.`
- There is no course `index.html` or `courses/OUTLINE.md` at this snapshot, so there is no index obligation.

### 3. Whole leaf L08 section: replace L241–303 (stop before `## lec09-poisoning.html` at L304)

Replace the whole section; do not append. Remove all 101/101/24 and 90-minute text, the algorithm, physical and LLM-bridge descriptions, scoreboards and audit paragraphs.

```
## lec08-adversarial.html (50 main slides, 80 minutes)

**Topic:** Adversarial robustness for mixed-background graduate working students (80 minutes,
concept-first, no compulsory activities). Ordinary accuracy → specified test-time changes → cue
evidence and its 2025 re-examination → threat-model rules → empirical evaluation → scoped
certificates → fictional invoice-routing decision. No operational attack construction, current
leaderboard, poisoning/jailbreak/prompt-injection tutorial, opening contents or repeated ending.
Instructor notes follow Message → Explanation → Details/source URLs, with targeted optional
pointers into `lec08tech.html` (definitions, a defensive objective, smoothing conditions).
Rebuilt 2026-12-27 (50 main / 50 note / 13 tech); the 101/101/24 originals are archived in
`backup/2026-12-27-trustworthy-ai/`.

| Section | Slides | Location (main / note) | Min | Opens with |
|---|---|---|---|---|
| Motivation and cues | 1–12 | `:79` / `:36` | 20 | S01 Adversarial Robustness · validity S06 `:177`, S14 `:283` · cues S07 `:338`, S08 `:372`, S102 `:393`, S103 `:425` |
| Definitions and threat model | 13–23 | `:435` / `:170` | 16 | S20 Training Leaves Gaps · visible shortcut S29 `:479`, alternatives S36 `:509` · threat model S41 `:535` · rulers S42–S45 `:570`–`:658` · access S46 `:685` |
| Evaluation | 24–38 | `:737` / `:286` | 24 | S54 Start With One Case · predeclared tests S61 `:811` · survivors S74 `:992`, S75 `:1113` · re-evaluation S72 `:1234` · evidence bound S77 `:1250` |
| Scope and certificates | 39–45 | `:1302` / `:426` | 11 | S80 Tests and Certificates Differ · certificate S81 `:1330` · smoothing S82 `:1354`, estimation S83 `:1388` · radii S84 `:1417` · ordinary shifts S90 `:1433` · text validity S97 `:1452` |
| Worked decision and ending | 46–50 | `:1479` / `:495` | 9 | S104 The Router Failed a Declared Test · routing S105 `:1504` · pilot S107 `:1561` · ending S100 `:1585` |

**Key evidence:** Geirhos et al. ICLR 2019 §3.1, Fig. 4 (PDF p5–6), conditional cue choices
(S08 `:372`, crop `:376`); Burgert et al. NeurIPS 2025 Table 3, selected relative-accuracy cells,
approximate cue preservation (S102 `:393`, S103 `:425`, chart `:428`); Croce et al. NeurIPS 2021
D&B Fig. 2 middle, historical re-evaluation (S72 `:1234`, crop `:1238`); Cohen, Rosenfeld and
Kolter ICML 2019 Table 1, σ = 0.50 rows (S84 `:1417`, chart `:1421`) and §3.1 Theorem 1 (S81
`:1330`; tech S19 `:279`); Hendrycks & Dietterich ICLR 2019, common-corruption distinction
(S06 `:177`, S90 `:1433`). Locators and crop commands: `figs/lec08-adversarial/SOURCES.md`.
Lecture checker: `checks/check-lec08-adversarial.py`.

**Figures (active):** `figs/lec08-adversarial/p1-geirhos-fig4.png` (crop),
`p1-suppression-relative.svg` and `p4-certified-radius.svg` (redrawn by `generate-figures.py`
from `source-data.json`; `--check` verifies), `p3-robustbench-fig2-middle.png` (crop). All other
diagrams are inline SVG with KaTeX math labels; fictional fixtures are labelled on the slide.
Shared course figures that L08 no longer uses are retained in `figs/`, not active and not deleted.

**Note:** `lec08-adversarial-note.html` — one article per main ID, same order and title (50),
80 min total. Pacing: 1–12 = 20, 13–23 = 16, 24–38 = 24, 39–45 = 11, 46–50 = 9.

**Tech:** `lec08tech.html` — 13 frames, optional, outside the 80 minutes: S01 title `:47`;
S02 72 survivors vs certificate `:59`; S03 correctness `:86`; S04 allowed set `:111`; S05
empirical upper bound `:138`; S08 score illustration `:164`; S14 defensive objective `:199`;
S17 three kinds of claim `:223`; S18 smoothed classifier `:249`; S19 conditional radius `:279`;
S21 one-input confidence bound `:307`; S22 radius reading `:333`; S24 closer `:360`.
Retired: S06, S07, S09–S13, S15, S16, S20, S23 (algorithm recipes and stale scoreboard
content; originals archived).
```

The leaf's other L08 mentions stay. L318 (lec09 section, generic "adversarial examples (lec08)") is conceptually compatible. L352 is dated historical workflow text.

### 4–5. Live L14 pointers (reconciled at L14 work-r1 head `7052631`)

Baseline lines on this branch:
- EN `lec14-agentic-threats-note.html`:652: p29–36 non-robust features.
- EN :1093 and :1117: p61, stronger/adaptive attacks.
- KO `lec14-agentic-threats-note-ko.html`:955: 29–36쪽.
- KO :1542 and :1567: 61쪽.

At `7052631`, none of these survive: neither the L14 EN/KO notes nor the main deck contains `lec08`, "Lecture 8" or 8강. The only "adversarial" matches are L14's own adversarial-policy test and NIST titles. The L08 pointers are therefore **retired by the L14 rewrite**, so no remap is proposed.

If L14's eventually approved head differs from `7052631`, re-run the grep and apply this rule:
- A surviving p29–36 analogy points to S29 p15 (`:479`) and S36 p16 (`:509`). Rewrite its surrounding sentence to: "A cue useful in training need not remain stable when conditions change; this is a cue-reliance analogy, not evidence of a shared mechanism." Do not relabel the retired invisible-feature (Ilyas) result as current evidence.
- A surviving p61 pointer describes S61 p27 (`:811`) as adding a **predeclared** test that found more failures on the same cases, optionally with S72 p36 (`:1234`) as the historical standardized re-evaluation. Drop the adaptive-search carry-over; no procedure is restored.

### 6. Sibling references

- **L10:** baseline `lec10-jailbreak-note.html`:40 and :1215 are **retired**, not "no change". Neither the approved work-r2 head `a118506` nor the current remote head `3090520` contains an L08 or "Lecture 8" mention.
- **L09:** baseline `lec09-poisoning-note.html`:37, 39, 139, 142, 184, 187 and 208 are reconciled against L09 work-r1 head `821f924`, the latest pushed head; it is not yet approved. At `821f924`, the L09 notes contain no `lec08` or "Lecture 8" mention, so all seven are **retired**. If L09's approved head reintroduces a reference, it may describe L08 only as test-time input changes within a declared family (S13, S41, S42). It must not use "no search, therefore not adversarial" as a general definition.
- Leaf L318 stays (generic poisoning boundary, compatible). Leaf L352 stays (dated historical workflow text).

### 7. Fixed historical references (preserve; no remap)

- **Yonsei talk:** `talks/261202YonseifutureAI/261202YonseifutureAI-note.html`:378 and `261202YonseifutureAI-ko-note.html`:379 are preserved as written. Their course provenance is explicitly fixed at `467cf0630d25ec9929c9e1e87cea901224637487` in `log/2026-11-26-261202YonseifutureAI-overview/evidence.md`:3 (snapshot), :22 (old L08 pp4–18 and pp85–90) and :137 (Eykholt, lec08 pp85–90). Old L08 pp85–90 is a historical citation, not a claim about this refresh. No talk edit, and no remap to new S90.
- **Governance:** `courses/trustworthy-ai/backup-governance-note.html`:101 ("Formal treatment and defenses: Lecture 8 (adversarial examples) …") is preserved as an optional historical broad-topic reference, not a promise that attack recipes remain active.
- Other series' "Lecture 8" is not this L08. The original 283-file archive stays immutable.

### 8. Final semantic ledger (for redirecting any external pointer)

| Concept | Slide(s) |
|---|---|
| Scope | S10, S41 |
| Validity | S06, S14, S97 |
| Rulers | S42–S45 |
| Access | S46 |
| Visible-shortcut hypothesis | S29 |
| Alternative explanations | S36 |
| Predeclared tests | S61 |
| All-case denominator | S74, S75 |
| Historical re-evaluation | S72 |
| Evidence bound | S77 |
| Certificate | S80, S81 |
| Smoothing / estimation | S82 / S83 |
| Selected certified-accuracy cells | S84 |
| Ordinary shifts | S90 |
| Bounded decision | S104–S107 |

**Retired without active replacement:** invisible/non-robust-feature experiment, attack-construction algorithms (FGSM/PGD/C&W), physical gallery, alleged current scoreboard, LLM attack bridge. Historical provenance may cite the original archive (`backup/2026-12-27-trustworthy-ai/`), marked historical, never as an active substitute.

**Shared figures L08 no longer uses (retained, inactive):** `figs/cohen-fig2-smoothing.png`, `cohen-fig3-fstar.png`, `eykholt-fig1-stopsign.png`, `gcg-schematic.png`, `geirhos-fig1-texture.png`, `goodfellow-fig1-panda.png`, `goodfellow-fig2-fgsm.png`, `hendrycks-fig1-corruptions.png`, `ilyas-fig1a-robust.png`, `ilyas-fig1b-relabel.png`, `madry-fig3-boundary.png`, `nguyen-fig1-fooling.png`, `papernot-fig3-transfer.png`, `szegedy-fig5-alexnet.png`, `tsipras-fig1b-cifar.png`.

## Notes for round 2

Nothing is open for the planner. I did not touch shared OUTLINEs, siblings, `reference/` or `scripts/`.
