# work-r2 — 2026-12-27-trustworthy-ai-lec09-poisoning

## Branch and commits

Branch `2026-12-27-trustworthy-ai-lec09-poisoning`, continuing from work-r1 head `821f924` (no reset). The controlling files are `plan-v2.md` and `review-r1.md`.

- `fae6515` — content: F01–F10 and F12–F16, with optional F17, F18 and part of F19.
- The commit that adds this report also records `review-r1.md` and `plan-v2.md` (copied unchanged) and refreshes `job.md` and `evidence.md`. `requests.md` and `plan-v1.md` were already identical.

## Files changed in `fae6515`

All paths are under `courses/trustworthy-ai/`.

- `lec09-poisoning.html`, `lec09-poisoning-note.html`, `lec09tech.html`.
- `figs/lec09-refresh/fixtures.json`: **description fields only**, as authorized by plan-v2 E14. All integers are unchanged. New sha256 `0ad30153d311c787dac6811ad4e7d4a8b53abb8f58c0abb50b873203157c2896` is recorded at `figs/lec09-refresh/SOURCES.md:86`.
- `checks/check-lec09-refresh.py`: the S62 expected heading and `TECH_SEQUENCE` for the two tech splits. No invariant is removed or weakened, and `SPLITS = {}` is unchanged.

No source PNG pixels, generator, generated SVG, shared OUTLINE, reference, script, sibling, talk or archive file is touched.

## Per-finding disposition

Line numbers are at `fae6515`. M = main, N = note, T = tech.

| ID | Disposition |
|---|---|
| F01 | **Fixed.** M S39/p15:215: the eligible box reads "source-role A tickets, correct route A"; aria-label matches. N S39:193: Message rewritten, and the review's Explanation sentence is used verbatim. Excluding true target-class inputs is presented as an optional evaluation-protocol convention ("an evaluation protocol may also exclude…"). T S100/p4:208: "20 source-role A, marked / event: Route B (correct: A)". T S127a/S127b use the same cohort, and S127b states the bound needs Route B to be wrong for every eligible ticket. |
| F02 | **Fixed.** M S110/p18:252: label "Unrelated tickets, same marker"; aria-label names source role C / correct route C; readout "The largest contrast is in the marked source-role cohort." N S110:231 carries the review's "These tested contrasts narrow…" sentence, and N S43:219 has the Message ending. The repeated fixture sentence now reads "unrelated source-role C tickets (correct route C) with the same marker" in all 7 Details occurrences, with S87, S88 and S123 aligned. M S123/p50:584: SVG label "Marked source-role A tickets: correct route A"; aria-label matches. The fixture descriptions are as listed above. |
| F03 | **Fixed.** M S62/p26:331: title "This 2025 result tested degraded text"; key "Perplexity: a model-based measure of text surprise." / "Here, its increase measures output degradation." M S64/p28:352: key gives the y-axis as "rise in output perplexity with the trigger (degradation measure here)" and glosses Opt, /2 and 2x. M S65/p29:369: centre box "Selected result tested: degraded text, 600M–13B, from scratch"; caption "dashed = not tested in this result"; readout "Selected result, not a general recipe." N S62:322, S64:346 and S65:358 scope the claim to the selected from-scratch experiment. They say perplexity is neither a universal text-quality score nor an attack-success percentage. |
| F04 | **Fixed.** M S117/p42:506: key "Lines: median token-probability score (geometric mean)"; readout "Poison-group medians approach 1 early in this experiment." N S117:512: the review's Message, plus an Explanation that the score is not the probability of the whole output and not correctness. The source crop's own y-axis label ("output probability (geometric mean)") is source pixels and stays unchanged; the slide key and the note give the corrected reading. |
| F05 | **Fixed.** N S13:92: the review's sentence. M S34/p12:184: "Backdoor: unwanted behavior tied to a trigger condition, while ordinary behavior can look normal." / "Here the condition is a fictional marker." The cite points to BadNets intro and §2–3, with NIST for the taxonomy. N S34:159 mirrors this. |
| F06 | **Fixed.** The review's three sentences are in N S04:58, S05:69 and S111:242. The S04 Message is softened to agree: "A model trained on data with a wrong answer can be influenced by it." |
| F07 | **Fixed.** N S77:404 uses the false-positive-rate wording and points to the worked example at S113 (p38). N S113:465 has the review's two sentences. T S93 and T S125: "Truth labels are stipulated for this illustrative evaluation." |
| F08 | **Fixed.** M S80/p34:417: clean/poisoned legend inside the SVG. Keys: "Features: the model's internal numerical description of an input." and "Spectral signatures: after training, score each record of a class along a leading direction of variation, *v*." N S80:416 explains both for nontechnical readers. While editing, a Details sentence that treated ε as a per-label count was corrected to Tran Algorithm 1's dataset-wide bound, per the review's source adjudication 5. Removal of the top 1.5·ε scores remains within each class. |
| F09 | **Fixed.** Seventeen note Details sections end with an "Optional technical detail" pointer. Each is a plain link to `lec09tech.html` (no fragment) giving the frame ID, final page, title and topic, using the final tech pages below. The S80 locator is corrected, and the note header says 14-slide supplement. BadNets, Tran and LockStep citations on T S100, S102, S103a/b, S104 and S108 are now links. |
| F10 | **Fixed by split.** Old T S103 → **S103a** "The score is a squared projection" (p6:332): a two-row aligned formula and a key for *x*, *R(x)*, *R̂*, *M*, *n* and *v*. → **S103b** "Projection is a suspicion score" (p7:347): the ε key plus "The removal rule runs within each class; bars are illustrative." |
| F11 | **Fixed in this report.** See the parent handoff below: Appendix A is incorporated, the false rows are corrected, and the pacing and link features are described as implemented. No shared surface is edited. |
| F12 | **Fixed.** M S40/p16:224: key shortened to "Low orange = backdoor works." M S64 is covered under F03 (the key's scope is kept; nothing is deleted). |
| F13 | **Fixed.** M S82a/p35:427: x key "score along the leading direction, raw pixels". M S82b/p36:444: blue = 5,000 clean, green = 500 poisoned, x on learned features, "y: image count, capped at 30", and the 0–140 vs 0–14,000 scale line. The duplicate readout is removed. T S102/p5:245: clean/poisoned legend added. |
| F14 | **Fixed.** M S87/p47:559: the "98% on ordinary tickets…" line moved to the N S87:571 Explanation. Old T S127 → **S127a** "A rebuild changes the measured object" (p12:503), table only. → **S127b** "A correct-route count only bounds the target rate" (p13:529). |
| F15 | **Fixed.** KaTeX overlays at 1.55rem (`.l09r2-` scoped classes) carry the symbolic labels: M S80 (*v*, "far along *v*"); T S102 ("features *R(x)*", *v*, "far along *v*"); T S103b (τ and 1.5ε). |
| F16 | **Fixed.** The scoped `.m9y-math .katex { font-size: 1.12em }` reduction is removed from the tech deck. |
| F17 | **Taken.** M S78 key and N S78:392 Message use the review's wording. The Explanation notes that a delivered model may expose weights or features. |
| F18 | **Taken.** N S40:206 uses the review's sentence about the lowest labelled BadNets tick. |
| F19 | **Partly taken.** The ε gloss moved out of the M S83 cite into the N S83:453 Explanation; the cite is now a source locator only. Cumulative elapsed markers are **not** added (see pacing in the handoff). The tech title motif was waived by the owner. |

## Splits and budgets

There are no main splits, so main stays 52 frames at 80.0 minutes, and every page, ID and minute value is unchanged from work-r1. Tech goes from 12 to 14 optional frames with no core minutes: S103 → S103a + S103b, and S127 → S127a + S127b. These are stable suffixes, no IDs are renumbered, and there is no ID-only commit. Note pointers use the final tech pages.

## Final maps

**Main / note (52 / 52; page: ID main-line / note-line).** Titles are unchanged from work-r1's frozen 52-row map (`work-r1.md:21–83`) except p26 S62, now "This 2025 result tested degraded text". Minutes are unchanged.

p1 S01 74/36 · p2 S03 86/47 · p3 S04 95/58 · p4 S05 105/69 · p5 S11 115/80 · p6 S13 125/92 · p7 S14 135/103 · p8 S18 145/114 · p9 S20 155/125 · p10 S25 165/136 · p11 S26 175/148 · p12 S34 184/159 · p13 S36 195/170 · p14 S38 205/181 · p15 S39 215/193 · p16 S40 224/206 · p17 S43 242/219 · p18 S110 252/231 · p19 S111 262/242 · p20 S49 271/253 · p21 S50 281/265 · p22 S51 291/277 · p23 S79 301/288 · p24 S112 311/300 · p25 S59 321/311 · p26 S62 331/322 · p27 S63 342/334 · p28 S64 352/346 · p29 S65 369/358 · p30 S72 378/369 · p31 S75 388/381 · p32 S78 398/392 · p33 S77 408/404 · p34 S80 417/416 · p35 S82a 427/430 · p36 S82b 444/441 · p37 S83 461/453 · p38 S113 470/465 · p39 S114 479/477 · p40 S115 488/489 · p41 S116 497/501 · p42 S117 506/512 · p43 S118 523/524 · p44 S119 532/536 · p45 S120 541/547 · p46 S121 550/559 · p47 S87 559/571 · p48 S88 567/583 · p49 S122 576/593 · p50 S123 584/603 · p51 S124 593/614 · p52 S90 601/625.

**Tech (14; page ID line title):**

| p | ID | Line | Title |
|---:|---|---:|---|
| 1 | S92 | 45 | Integrity metrics: optional detail |
| 2 | S93 | 56 | Why recall alone can mislead |
| 3 | S95 | 183 | Document rate is not token rate |
| 4 | S100 | 208 | Define the target event first |
| 5 | S102 | 245 | Representations change the audit space |
| 6 | S103a | 332 | The score is a squared projection |
| 7 | S103b | 347 | Projection is a suspicion score |
| 8 | S104 | 387 | Separation is an assumption |
| 9 | S108 | 415 | Evaluate on unseen conditions |
| 10 | S125 | 449 | Recall is not precision |
| 11 | S126 | 477 | Count the removal cost |
| 12 | S127a | 503 | A rebuild changes the measured object |
| 13 | S127b | 529 | A correct-route count only bounds the target rate |
| 14 | S109 | 540 | $N$ / "Denominators belong to the claim." |

## Parent handoff (F11; incorporates review-r1 Appendix A)

Review-r1 Appendix A is incorporated in full as the parent-only proposal: the root clause and six lookup rows, the course index rows (lines 9–12, 48, 83), the figure bullet (line 119), the whole leaf replacement under `## lec09-poisoning.html`, and the 9-item ledger. This child edits none of these surfaces. The final substitutions are:

1. **Leaf section table:** unchanged (pages, minutes and IDs). The opening lines are:

| Section | Pages | Minutes | Main opening | Note opening |
|---|---|---:|---|---|
| Integrity and threat boundary | 1–11 | 14 | S01:74 | S01:36 |
| Conditional behavior and valid comparisons | 12–19 | 13.5 | S34:184 | S34:159 |
| Provenance and bounded LLM evidence | 20–31 | 18.5 | S49:271 | S49:253 |
| Defensive signals and false flags | 32–40 | 14 | S78:398 | S78:392 |
| A dated 2026 defense and its limits | 41–46 | 9.5 | S116:497 | S116:501 |
| Complete supplier decision | 47–52 | 10.5 | S87:559 | S87:571 |

2. **Root semantic rows (final anchors):**
   - Training vs test-time input: S13 p6:125; S18 p8:145.
   - Clean utility vs target-conditioned success: S38 p14:205; S39 p15:215.
   - Trusted byte identity vs truth: S79 p23:301; S112 p24:311.
   - Detector denominators: S113 p38:470; S114 p39:479; tech S125 p10:449; S126 p11:477.
   - Dated defense and limits: S116 p41:497; S117 p42:506; S118 p43:523; S119 p44:532; S120 p45:541.
   - Optional denominator/projection checks: tech S95 p3:183; S100 p4:208; S102 p5:245; S103a p6:332; S103b p7:347; S104 p8:387; S127a p12:503; S127b p13:529.
3. **Active figures (main ID/page/frame start):**
   - badnets-fig6.png: S40/p16/224.
   - souly-fig2-left.png: S64/p28/352.
   - spectral-raw.png: S82a/p35/427.
   - spectral-representation.png: S82b/p36/444.
   - lockstep-cs-dynamics.png: S117/p42/506.
   - lockstep-recall.svg: S118/p43/523.
   - lockstep-residual.svg: S119/p44/532.

   Selections are unchanged. Replace the leaf inventory's S64 scope wording with "perplexity increase as a degradation measure in the selected result". Replace the S117 wording with "median geometric-mean token-probability score", per F03/F04.
4. **Leaf tech paragraph:** "14 optional frames, no core minutes", using the table above. Name S103a/S103b and S127a/S127b as splits of the original S103 and S127. Original tech IDs S92–S109 were assigned in the separate ID-only commit; S125–S127b do not collide with main.
5. **Leaf notes paragraph (corrects the pacing and link claims):**
   - Each of the 52 articles carries its **frame budget** (minutes in the Message line); the section table carries block pacing. There are **no per-frame elapsed clocks**, so the leaf must not claim them (F19 not taken).
   - Seventeen articles end with an optional technical pointer: a plain `lec09tech.html` link with ID, page and title. The leaf may describe these links as present.
   - The rebuild sentence stays: 18/20 correct routes bound target-route success at ≤2/20; they do not imply it.
6. **Semantic cross-lecture rows (final pages/lines):**
   - L08: S13 p6:125.
   - L07: S59 p25:321.
   - L13: S59 p25:321 and S51 p22:291.
   - L14: S122 p49:576.
   - Old recipe redirects: S18 p8:145, S26 p11:175, S38 p14:205, S79 p23:301.
7. **Ledger corrections (replace work-r1:225–236):**
   - Yonsei EN `talks/261202YonseifutureAI/261202YonseifutureAI-note.html:390` and KO `261202YonseifutureAI-ko-note.html:391`: historical fixed-B course provenance at `467cf0630d25ec9929c9e1e87cea901224637487`. Preserve unchanged; no remap. This corrects work-r1's false "no lec09 pointer".
   - L14: the baseline `lec14-agentic-threats-note.html:651,944` / `-note-ko.html:954,1363` pointers are absent at pending L14 `70526310efcbb9b3649cc4a9326908b6a0b866fa`. Parent scans the final accepted L14: if absent, record the retirement and do not reinsert. If live, map by meaning: S14 p7:135; S34 p12:184; S72 p30:378; S75 p31:388. S73/S74 stay retired.
   - `backup-governance-note.html:101`: historical (header 18–19); preserve.
   - L10 `lec10-jailbreak-note.html:163`: the pointer is absent at approved L10 `a118506fd86101bf009143300c924d2da831c39a`; recorded as removed, no reinsertion.
   - L08 pending `136cef7283955ba6bcd040993edf9103a76d8262`, L07 approved `cde9b58a11c049fd7355a84bdd26b0b18953ed40` and L13 `dbc7af75e50eb40a05d1a2f00b0deb30ffb8fa3b` have no explicit L09 pointer. Parent rechecks the final accepted snapshots.
   - Root `OUTLINE.md:84` (information theory "Lecture 9") is unrelated; do not change it. The archive `backup/2026-12-27-trustworthy-ai/` and old assets are preserved.

## Preference findings

F17 and F18 are taken. F19 is taken only for the ε cite. No elapsed clocks are added, because the budgets and block pacing already pass and are described accurately above.

## Plan issues

None.

## Unsourced items

- N S39:193's sentence on excluding true target-class inputs comes from plan wording, not a paper. It is phrased as an optional protocol convention ("an evaluation protocol may also exclude…") and makes no empirical claim.
- Everything else re-presents existing sourced or fictional material.

## Checks (on `fae6515`)

- `lint-deck.py`: `ok` ×3 (main, note, tech).
- `check-lec09-refresh.py`: PASS for fixtures, lockstep, svg, assets, deck and allowlist.
- `check.py`: `main==note True … 52 52` / `minutes 80.0` / `dup ids []`.
- `note-narrow.sh … 430`: `W=430 docScrollW=1185 (n=0 unclipped overflows)`.
- `sha256sum figs/lec09-refresh/fixtures.json` = `0ad30153…2896`, which matches `SOURCES.md:86`.
- Renders at -r 60 (editor pass plus my independent re-render):
  - Main: p12, 15–18, 26, 28, 29, 32, 34–38, 42, 47, 50.
  - Tech: p3, 5, 6, 7, 10, 12, 13.
  - Result: no clipping or overlap, labels are at body scale, and the KaTeX overlays are aligned.
  - Residual cosmetic note: the HTML "features *R(x)*" label on T p5 uses a lighter weight than the SVG box labels beside it.

## Blockers

None. Ready for review round 2 of 3.
