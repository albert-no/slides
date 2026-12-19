# krafton270108/ — KRAFTON invited talk, 2027-01-08

"Beyond Refusal: Small Interventions, Large Alignment Effects." English,
concept-first technical talk for LLM engineers at KRAFTON who are not alignment
specialists. Argument: refusing harmful prompts is an incomplete alignment test;
small, cheap training interventions (8 supervised tokens, 10 harmless preference
pairs) move safety a lot in both directions; so the training setup is what has to
be evaluated, and re-evaluated after every fine-tune, tool or environment change.
Five chapters: 01 Beyond Refusal, 02 SafePath, 03 Truly Benign DPO (own work, the
core), 04 Hidden Behavior, Inherited Traits, 05 Designing the Training Ecosystem.
No consciousness premise: chapter 05 separates the speaker's personal position from
the engineering question. Built by job `2026-12-16-krafton270108-alignment`
(plan-v3, tracked record `log/2026-12-16-krafton270108-alignment/`); chapters 04–05
expanded by follow-up job `2026-12-19-krafton270108-vector-ecosystem` (plan-v2,
tracked record `log/2026-12-19-krafton270108-vector-ecosystem/`).

Related decks: `talks/postech260821/` (earlier SafePath and benign-DPO slides,
content reference only; this deck re-sources every number from the papers),
`talks/261202YonseifutureAI/` (executive framing context only; the Hugging Face case is sourced from the primary OpenAI/METR reports, not from that deck),
`courses/trustworthy-ai/lec10-jailbreak.html` and `lec14-agentic-threats.html`.

## Files

- `krafton270108.html` — the deck (59 slides; 49 core + 10 optional-module slides)
- `krafton270108-note.html` — paired speaker notes: intro with pacing table and
  module list (`:24-46`), then one `<article data-slide-id>` per slide, numbered 1–59
  (message, reading the slide, script, setup and evidence, limits)
- `figs/` — 35 paper crops, page renders and generated SVG charts; regeneration scripts in
  `figs/src/` (dependency-free `python3` for SVGs; `p1-crops.py` documents the crop
  commands); provenance per package in `figs/PROVENANCE-P1.md` … `PROVENANCE-P4.md`
  (source, version, figure/table, crop or redraw, command). The follow-up job's five
  `ve-*.png` captures (Anthropic Figure 4 left/right plot crops from the narrow layout, Betley Figure 1 training and evaluation crops, Cloud Figure 2)
  are in `figs/PROVENANCE-VE-P2.md`; its other new slides are inline HTML/SVG.
- `figs/authors/` — Sangyeon Yoon and Wonje Jeung portraits for the 02/03 dividers

## krafton270108.html

Every slide and note article carries a stable `data-slide-id`. IDs follow the
plan; suffixed IDs are splits (S14a → S14a1/S14a2, S30 → S30a/S30b). S53 was added in review round 2; S65 and S66 come from splitting S34a in round 3. The follow-up job restored S28, S31, S32, S37, S40, S41, added S35 (05 divider), S67 and S68, split S29 → S29a/S29b, and moved S36–S39 into chapter 05.

### Sections (59 slides)

| Pages | Lines | Section | Slides (ID — title) |
|---|---|---|---|
| 1–2 | 347-404 | Title, Contents (five chapters) | S01, S02 |
| 3–14 | 407-641 | **01 Beyond Refusal** (divider S03) | S04 From Answers to Interactions · S08 Agents Crossed the Evaluation Boundary (OpenAI HF incident) · S11 Alignment Has Multiple Entry Points · *M1:* S14a1 Midtraining Test: Three Arms, One Pipeline · S14a2 Midtraining Gains Can Fail to Generalize · S53 A Second Recipe: Self-Generated, Judge-Filtered (Zhao et al. schematic) · S14b A Different Recipe Retains Safety Gains · S15 Safety Can Be Shallow (Qi et al., ICLR 2025) · *M2:* S17 A Refusal Direction, Not All Alignment · S18 Steering Changes Behavior, Not Just Scores (Arditi et al.) · S44 Eight Tokens; Ten Benign Pairs (bridge) |
| 15–24 | 645-793 | **02 SafePath** (divider S19, authors) | S45 Reasoning Safety Has a Cost · S21a The Eight-Token Primer · S21b Train the Start, Retain Reasoning · S22a SafePath Reduces Measured Harm · S22b Reasoning Loss Is Smaller, Not Zero · S46 Initiate, Do Not Terminate · S47 The Primer Can Reappear · S48 Short Supervision Cuts Training Cost · S23 Eight Tokens, Measured Boundaries |
| 25–35 | 798-954 | **03 Truly Benign DPO** (divider S24a, author + cite) | S49 Fine-Tuning Changes Safety Too · S13 Preferences Are Relative (DPO) · S24b Every Pair Looks Benign · S25a Ten Pairs Weaken Tested Models · S25b Even One Pair Can Matter · S50 Utility Can Hide Safety Loss · S26a Refusal Suppression Transfers · S51 The Preference Contrast Matters · S26b A Legitimate Fix Can Backfire · S52 Hard to Audit, Not Undetectable |
| 36–50 | 959-1220 | **04 Hidden Behavior, Inherited Traits** (divider S27) | S28 Actions and Reports Can Diverge · S29a CoT Helps, but Is Not a Complete Audit · S29b Which Channel Helps Depends on the Setting (Anthropic concealment report, Figure 4) · S30a Narrow Fine-tuning Can Change Broad Behavior · S31 Same Code, Different Stated Purpose · S30b Training Context Changes Generalization (Betley et al.) · S32 Traits Can Travel Through Unrelated Data · S33 Code Filtering Can Miss Trait Transfer (Cloud et al.) · S67 From Runtime Steering to Learned Behavior (synthesis) · *M3:* S34a Traits Can Transfer as Directions · S65 Training on Numbers Installs a Direction · S66 The Two Directions Match (Blank et al. Figure 1 crops) · S34b Transfer Depends on Shared Context (Nief et al.) · S68 Trait Transfer Is Not a Safety Guarantee |
| 51–57 | 1223-1380 | **05 Designing the Training Ecosystem** (divider S35) | S36 Today's Models Help Train Tomorrow's · S37 Alien Mind: A Generalization Problem · S38 This Is Not an AI-Rights Argument (personal position vs engineering question) · S39 Train the Behavior, Not Its Appearance · S40 Test the Whole Agent Trajectory (hypothetical) · S41 Recheck After Every Training Transition |
| 58 | 1386-1408 | Closing | S42 Robust Alignment Must Survive Change |
| 59 | 1413-1416 | Closer | S43 Discussion |

### Optional modules (removable; core slides do not depend on them)

| Module | Slides | Pages | Content | Time |
|---|---|---|---|---|
| M1 | S14a1, S14a2, S53, S14b | 7–10 | Competing midtraining studies (OpenAI midtraining; Zhao et al.) | ≈5 min |
| M2 | S17, S18 | 12–13 | Activation steering / refusal direction (Arditi et al.) | ≈2 min |
| M3 | S34a, S65, S66, S34b | 46–49 | Recent transfer mechanism and context dependence (Blank et al.; Nief et al.) | ≈3.75 min |

Removal: delete a module's slide blocks and note articles together, then update `1 / N`, note heading numbers, this table and the note's pacing table. Without M2, S44 follows S15; without M3, S68 follows S67 (S67 defines steering on-slide, so it does not need M2).

Pacing (from the note intro): core ≈54 min, ≈65 min with all modules.

### Deck-local CSS

Package-scoped classes in the `<style>` block, between `/* Pn:css:start/end */`
markers: `k1-` (01), `k2-` (02), `k3-` (03), `k4-` (04), `k5-` (closing), `kx-`
(shared: divider author row); follow-up blocks `v2-` (04 hidden behavior), `v2f-` (S29a/S29b/S30a figure layouts), `v3-` (S67/S68), `v4-` (05) after `/* P5:css:end */`. Content regions are bracketed by
`<!-- Pn:start/end -->` comments.

### Key sources

SafePath (Jeung et al., NeurIPS 2025); Few-Shot Truly Benign DPO Attack
(Yoon*, Jeung*, Cho, Jeon, No, NeurIPS 2026); Qi et al., ICLR 2025 (shallow
alignment); Arditi et al. (refusal direction); OpenAI midtraining post; Zhao et al.
(arXiv 2610.26809v1); OpenAI and METR Hugging Face incident reports; Anthropic
active-concealment report; Betley et al. (emergent misalignment); Cloud et al.
(subliminal learning, arXiv v1); Blank et al. (arXiv v4); Nief et al. (arXiv v3);
OpenAI "An Alien Mind". Versions, locations and limits: `log/2026-12-16-krafton270108-alignment/evidence.md`, `log/2026-12-19-krafton270108-vector-ecosystem/evidence.md` and the
note's "Setup and evidence" sections.
