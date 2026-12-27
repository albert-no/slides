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
tracked record `log/2026-12-19-krafton270108-vector-ecosystem/`); simplified to a
visual-first deck (detail moved to the notes) by `2026-12-22-krafton270108-visual-simplification`
(plan-v1, tracked record `log/2026-12-22-krafton270108-visual-simplification/`).

Related decks: `talks/postech260821/` (earlier SafePath and benign-DPO slides,
content reference only; this deck re-sources every number from the papers),
`talks/261202YonseifutureAI/` (executive framing context only; the Hugging Face case is sourced from the primary OpenAI/METR reports, not from that deck),
`courses/trustworthy-ai/lec10-jailbreak.html` and `courses/trustworthy-ai/lec14-agentic-threats.html`.

## Files

- `krafton270108.html` — the deck (48 slides; 42 core + 6 optional-module slides)
- `krafton270108-note.html` — paired speaker notes: intro with pacing table and
  module list (`:24-47`), then one `<article data-slide-id>` per slide, numbered 1–48
  (message, reading the slide, script, setup and evidence, limits). Retired slides'
  notes, figures and locators survive as `<h3>Detail: … (formerly slide N, ID)</h3>`
  sub-sections in the article that absorbed them (N = page in the 59-slide version, 1df2cd9)
- `figs/` — 35 paper crops, page renders and generated SVG charts; regeneration scripts in
  `figs/src/` (dependency-free `python3` for SVGs; `p1-crops.py` documents the crop
  commands); provenance per package in `figs/PROVENANCE-P1.md` … `PROVENANCE-P4.md`
  (source, version, figure/table, crop or redraw, command). The follow-up job's five
  `ve-*.png` captures (Anthropic Figure 4 left/right plot crops from the narrow layout, Betley Figure 1 training and evaluation crops, Cloud Figure 2)
  are in `figs/PROVENANCE-VE-P2.md`; its other new slides are inline HTML/SVG. Figures of
  retired slides stay in `figs/` and are embedded in the notes.
- `figs/authors/` — Wonje Jeung portrait (02 divider); Sangyeon Yoon and Wonje Jeung portraits (03 divider)

## krafton270108.html

Every slide and note article carries a stable `data-slide-id`. IDs follow the
plan; suffixed IDs are splits (S14a → S14a1/S14a2, S30 → S30a/S30b). S53 was added in review round 2; S65 and S66 come from splitting S34a in round 3. The follow-up job restored S28, S31, S32, S37, S40, S41, added S35 (05 divider), S67 and S68, split S29 → S29a/S29b, and moved S36–S39 into chapter 05. The visual-simplification job removed S02 (Contents),
split S21b → S21b1 (method diagram) / S21b2 (setup), added S69 (DPO recap, before S13), and retired
S29a, S29b, S31, S33, S34a, S65, S66, S34b, S68, S37, S39, S40 (notes merged into S28, S30b, S32,
S67, S36, S41).

### Sections (48 slides)

| Pages | Lines | Section | Slides (ID — title) |
|---|---|---|---|
| 1 | 427-437 | Title | S01 |
| 2–13 | 439-786 | **01 Beyond Refusal** (divider S03) | S04 From Answers to Interactions · S08 Agents Crossed the Evaluation Boundary (OpenAI HF incident) · S11 Alignment Has Multiple Entry Points · *M1:* S14a1 Midtraining Test: Three Arms, One Pipeline · S14a2 Midtraining Gains Can Fail to Generalize · S53 A Second Recipe: Self-Generated, Judge-Filtered (Zhao et al. schematic) · S14b A Different Recipe Retains Safety Gains · S15 Safety Can Be Shallow (Qi et al., ICLR 2025) · *M2:* S17 A Refusal Direction, Not All Alignment · S18 More Refusal Is Not Always Better (Arditi et al.) · S44 Eight Tokens; Ten Benign Pairs (bridge) |
| 14–24 | 788-954 | **02 SafePath** (divider S19, Wonje Jeung portrait) | S45 Reasoning Safety Has a Cost · S21a The Eight-Token Primer · S21b1 Train the Start, Retain Reasoning (method diagram) · S21b2 Two Models, Two Training Setups (R-7B, R-8B) · S22a SafePath Reduces Measured Harm · S22b Reasoning Loss Is Smaller, Not Zero · S46 Initiate, Do Not Terminate · S47 The Primer Can Reappear · S48 Short Supervision Cuts Training Cost · S23 Eight Tokens, Measured Boundaries |
| 25–36 | 956-1143 | **03 Truly Benign DPO** (divider S24a, Sangyeon Yoon and Wonje Jeung portraits + cite) | S49 Fine-Tuning Changes Safety Too · S69 DPO: Learning from Preferences (recap) · S13 Preferences Are Relative · S24b Every Pair Looks Benign · S25a Ten Pairs Weaken Tested Models · S25b Even One Pair Can Matter · S50 Utility Can Hide Safety Loss · S26a Refusal Suppression Transfers · S51 The Preference Contrast Matters · S26b A Legitimate Fix Can Backfire · S52 Hard to Audit, Not Undetectable |
| 37–42 | 1145-1237 | **04 Hidden Behavior, Inherited Traits** (divider S27; takeaways only) | S28 Actions and Reports Can Diverge · S30a Narrow Training, Broad Misalignment · S30b Training Context Changes Generalization (Betley et al.) · S32 Traits Can Travel Through Unrelated Data · S67 From Runtime Steering to Learned Behavior (synthesis) |
| 43–46 | 1239-1331 | **05 Designing the Training Ecosystem** (divider S35) | S36 Training Conditions Shape Generalization · S38 This Is Not an AI-Rights Argument (personal position vs engineering question) · S41 Recheck After Every Training Transition |
| 47 | 1333-1359 | Closing | S42 Robust Alignment Must Survive Change |
| 48 | 1361-1366 | Closer | S43 Discussion |

### Optional modules (removable; core slides do not depend on them)

| Module | Slides | Pages | Content | Time |
|---|---|---|---|---|
| M1 | S14a1, S14a2, S53, S14b | 6–9 | Competing midtraining studies (OpenAI midtraining; Zhao et al.) | ≈5 min |
| M2 | S17, S18 | 11–12 | Activation steering / refusal direction (Arditi et al.) | ≈2 min |

The former M3 (S34a, S65, S66, S34b; Blank et al., Nief et al.) is no longer projected; its
figures and evidence are in the S67 note article. Removal: delete a module's slide blocks and
note articles together, then update `1 / N`, note heading numbers, this table and the note's
pacing table. Without M2, S44 follows S15; S67 defines steering on-slide, so it does not need M2.

Pacing (from the note intro): core ≈47 min, ≈54 min with both modules.

### Deck-local CSS

Package-scoped classes in the `<style>` block, between `/* Pn:css:start/end */`
markers: `k1-` (01), `k2-` (02), `k3-` (03), `k4-` (04), `k5-` (closing), `kx-`
(shared: divider author row); follow-up blocks `v2-` (04 hidden behavior), `v2f-` (S29a/S29b/S30a figure layouts), `v3-` (S67/S68), `v4-` (05) after `/* P5:css:end */`; visual-simplification blocks `q1-` (01), `q2-` (02),
`q3-` (03) after `/* v4:css:end */` (05/04 package added none). Several older classes are now
unused (retired slides); left in place. Content regions are bracketed by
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
