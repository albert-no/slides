# work-r1 — 2026-12-22-krafton270108-visual-simplification

## Branch and commits

- Branch `2026-12-16-krafton270108-alignment` (PR85, existing; no new PR), from baseline `1df2cd9`.
- `7a008f4` — log only: vector-ecosystem review-r3 archive and closure; this job's job/plan-v1/requests/evidence copies (the retry's starting point).
- `92bb8df` — all deck, note and OUTLINE changes (single content commit).
- This file and refreshed living copies (`job.md`, `requests.md`, `evidence.md`) are in the head commit named in the pointer.
- Slide IDs already existed (`data-slide-id` on every slide and note article), so no separate ID commit was needed.
- Retry: the earlier run stopped before handoff. Package work was preserved in local worktrees and integrated here. Nothing was redone from scratch.

## Packages

Four parallel packages ran in separate worktrees from `1df2cd9`: P1 (S01–S44), P2 (02 SafePath), P3 (03 benign DPO) and P4 (S27 onward). Their CSS prefixes are `q1-`, `q2-` and `q3-`. P4 added no CSS. Integration merged them by `<!-- Pn:start/end -->` region. A script checked that every owned slide block and note article equals its package version. I then did the shared surfaces myself: Contents removal, dividers S19/S24a, `1 / 48`, note intro/pacing/module tables, note heading renumbering 1–48, and the leaf and root OUTLINE.

## Page and ID map (baseline 59 → 48)

| Old p. | ID | New p. | Change |
|---|---|---|---|
| 1 | S01 | 1 | unchanged |
| 2 | S02 Contents | — | **retired** (C01); no replacement contents. The dividers carry the five chapters |
| 3 | S03 | 2 | divider |
| 4 | S04 | 3 | LLM → LRM → agent diagram; prose to note |
| 5 | S08 | 4 | HF incident timeline diagram; "cybersecurity" scope wording and narrative to note |
| 6 | S11 | 5 | entry-point pipeline diagram; RLHF/DPO definitions to note (DPO now recapped at S69) |
| 7–10 | S14a1, S14a2, S53, S14b (M1) | 6–9 | diagram / OpenAI Fig. 1 / Zhao schematic / Zhao Fig. 1b; setup text to notes |
| 11 | S15 | 10 | Qi Fig. 1 only, one qualifier |
| 12 | S17 (M2) | 11 | refusal-direction schematic; new steering arrow (Arditi §2.4) |
| 13 | S18 (M2) | 12 | retitled "More Refusal Is Not Always Better"; Arditi Fig. 3 |
| 14 | S44 | 13 | two-card bridge |
| 15 | S19 | 14 | divider; **Wonje Jeung portrait only** (C04); full author credit in note |
| 16 | S45 | 15 | target-comparison diagram; **cite split to two lines, now clear of the counter** |
| 17 | S21a | 16 | 8-token strip |
| 18 | S21b | 17 / 18 | **split** (C05): **S21b1** "Train the Start, Retain Reasoning" (SafePath Fig. 2); **S21b2** "Two Models, Two Training Setups": R-7B = DeepSeek-R1-Distill-Qwen-7B (Safety Trigger only), R-8B = DeepSeek-R1-Distill-Llama-8B (Safety Trigger + Reasoning Retain) |
| 19–24 | S22a, S22b, S46, S47, S48, S23 | 19–24 | figure-first; result prose and numbers to notes |
| 25 | S24a | 25 | divider; **Sangyeon Yoon\* and Wonje Jeung\* portraits** (C06) |
| 26 | S49 | 26 | threat-model flow diagram (C07: Albert's p. 26) |
| — | **S69** (new) | 27 | **DPO recap** before S13 (C08): preference pair → objective diagram |
| 27 | S13 | 28 | relative-preference diagram; detail to note |
| 28–35 | S24b, S25a, S25b, S50, S26a, S51, S26b, S52 | 29–36 | existing figures with keys only; S52's implication box removed (in note script) |
| 36 | S27 | 37 | divider |
| 37 | S28 | 38 | four-step action/report case + one qualifier; S29a/S29b merged into note |
| 38, 39 | S29a, S29b | — | **retired** → S28 note (`Detail: … formerly slide 38/39`), both Anthropic Fig. 4 plots embedded |
| 40 | S30a | 39 | retitled "Narrow Training, Broad Misalignment"; Betley Fig. 1 crops |
| 41 | S31 | — | **retired** → S30b note (Betley Fig. 3 embedded) |
| 42 | S30b | 40 | Betley Fig. 4 context-control plot + one key |
| 43 | S32 | 41 | Cloud Fig. 2 pipeline; subliminal learning named |
| 44 | S33 | — | **retired** → S32 note (Cloud Fig. 5 embedded; code result kept separate from harmful-trait experiments) |
| 45 | S67 | 42 | two-route steering vs learned-transfer diagram; "Trait transfer ≠ proven safety transfer" |
| 46–50 | S34a, S65, S66, S34b, S68 | — | **retired** (former M3 + bridge) → S67 note (Blank Fig. 1 crops, Nief Table 1, evidence boundary) |
| 51 | S35 | 43 | divider |
| 52 | S36 | 44 | retitled "Training Conditions Shape Generalization"; successor loop diagram |
| 53 | S37 | — | **retired** → S36 note (Alien Mind framing, perspective status) |
| 54 | S38 | 45 | personal position vs engineering question; both sentences kept |
| 55 | S39 | — | **retired** → S36 note (training incentives, mitigations) |
| 56 | S40 | — | **retired** → S41 note (hypothetical KRAFTON scenario and criteria) |
| 57 | S41 | 46 | checkpoint pipeline; "Proposed checks, not a measured result" |
| 58 | S42 | 47 | synthesis + re-test chain |
| 59 | S43 | 48 | one discussion question |

Counts: 48 slides (plan "about 48"). Core is 42 and the optional modules have 6 (M1 4, M2 2). M3 is no longer projected. On-slide words (excluding cites and SVG labels): 2873 → 1517. For old pages 1–14 (C02): 929 → 427.

## Comment coverage

- **C01**: S02 and its article removed. Note intro says "no Contents slide".
- **C02/C03**: every slide is now a takeaway title, one exhibit, and only keys, qualifiers and the cite. Removed prose is in the note articles (Script / Setup and evidence / What this does not show).
- **C04**: S19 shows only Wonje's portrait.
- **C05**: S21b split into S21b1 (diagram) and S21b2 (setup); R-7B and R-8B are named in full.
- **C06**: S24a shows Sangyeon's and Wonje's portraits.
- **C07**: Albert's p. 26 (59-slide numbering) is S49 "Fine-Tuning Changes Safety Too". It is now a four-box flow diagram plus one scope line.
- **C08**: S69 DPO recap now sits directly before S13.
- **C09**: The ending is 04 = S27 + 5 slides and 05 = S35 + 3 slides, then closing and discussion. Two result plots remain in the ending (Betley Fig. 4 on S30b, Cloud Fig. 2 pipeline on S32). Everything else is a diagram.
- **C10**: review requested after this handoff.
- **C11**: handled by slides-review; title unchanged.

## Note migration

- Every removed sentence went into the same slide's article, or into the named surviving article for a retired slide.
- Retired articles appear as `<h3>Detail: <title> (formerly slide N, ID)</h3>`. Here N is the page in the 59-slide version:
  - S28 ← S29a, S29b
  - S30b ← S31
  - S32 ← S33
  - S67 ← S34a, S65, S66, S34b, S68
  - S36 ← S37, S39
  - S41 ← S40
- A script confirmed that every figure embedded in the baseline deck or note is still embedded in the deck or note.
- Figures now only in the notes:
  - Betley Fig. 3
  - Blank Fig. 1 crops (6)
  - Cloud Fig. 5
  - Nief Table 1
  - Anthropic Fig. 4 left/right
- The note intro now has: a Structure paragraph; a new pacing table (core ≈47 min, +≈7 optional, ≈54 with both); and a module list (M1 slides 6–9, M2 slides 11–12; former M3 now in the S67 article).

## Figures and provenance

No figure file was added, recropped or regenerated. Only display sizes and slide placement changed. The provenance files are unchanged. The original diagrams are inline HTML/SVG, cited as "diagram by the speaker" or "Speaker synthesis".

## Facts checked

- **S69 objective**: taken from Yoon et al. §6.1, with β = 0.1 from App. C. The pinned Rafailov source is the abstract only, so the general DPO objective was not written from memory. It follows the benign-DPO paper's statement.
- **Retain dataset name**: P2 flagged "OpenR1-Math-220k" vs the PDF's "Math220K". The PDF's footnote 2 links huggingface `open-r1/OpenR1-Math-220k`, so the existing wording is source-supported. The spelling variant is recorded in the S21b2 note.
- **S08 "0-days" sentence** (note): verified verbatim in the pinned OpenAI HF incident page. That page gives no mechanics, so none are claimed.
- **S21b2 model/retain assignment**: matches the baseline S21b table ("R-7B, R-8B" for the trigger; "R-8B only" for retain).

## Unsourced facts

None added.

## Deviations and plan issues

- S17 has a new schematic steering arrow (Arditi §2.4). This is a schematic element, not a data change.
- S18 is retitled, and so are S30a and S36 (per plan proposals).
- The ending slides keep their existing pace lines in the notes. The tail totals ≈10 min, within the plan guide.
- Some older deck-local classes (`k1-`, `k4-`, `k5-`, `v2-`, `v2f-`, `v3-`, `v4-`, `k2-tbl`) are now unused because their slides were retired. I left them in place to keep the diff to content; they can be deleted in a later cleanup.
- No plan issues: argument, required content, facts and scope are unchanged.

## Checks

- **Lint**: `lint-deck.py` OK on the deck and the note. `outline-lint.py`: 0 stale pointers; the 7 warnings are pre-existing and in other folders.
- **find-dense** flags S28, S67 and S36. These are diagram labels, and the slides render clean.
- **find-wordy** flags 3 plot keys (S26a, S51, S52). These are §1 bounded exceptions.
- **Print**: Chrome print-to-PDF gives 48 pages. All 48 were rendered at r60 and viewed. No overflow, overlap or clipped labels.
- **Live view**:
  - Setup: headless Chromium, 1280×720, shipped animations **enabled**, keyboard navigation, 4 s settle per slide, all 48 slides.
  - No `.cite` intersects `#slideNum` or the brand footer.
  - No other leaf element intersects the counter.
  - S45 cite spans x 640–961, with the counter at 1194.
- **Narrow notes**:
  - `optc-ovf.sh` at 430 px: no overflowing display math, pre or table.
  - A second pass at a real narrow window (430 px requested; Chromium's minimum is 500) found no page-level horizontal overflow (docW 485 < vw 500). The only flagged spans are KaTeX's internal struts in S69/S13.
- **OUTLINE**:
  - Leaf: 48-slide section table with line ranges taken from the slide-start lines, the module table (M3 removed), and the retired/split IDs.
  - Root: the krafton entry and four lookup rows updated.
- No PDF sent, nothing merged, no force push.
