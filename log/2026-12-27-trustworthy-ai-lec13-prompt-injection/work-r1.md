# work-r1 — 2026-12-27-trustworthy-ai-lec13-prompt-injection

## Branch and commits

- Branch `2026-12-27-trustworthy-ai-lec13-prompt-injection`, from `f781750171f2b76f57b30e35db03f61e558236ec`.
- ID-only commit: `d420787` (lec13tech S01–S15; main/note IDs already existed).
- Record copy `28bd22d`; content `c733cf2`. This report is the head commit named in the pointer.
- Content diff without ID noise: `git diff d420787 <head> -- courses/`.

## Packages

- **A (P1+P2, `.m13a-`)**: S01–S16 (motivation, source authority) and S20–S32 (reported-evidence limits, text boundaries); tech S01, S02, S04, S06.
- **B (P3, `.m13b-`)**: S34a–S41b (utility and security measurement, adaptive evaluation); AgentDojo Fig. 6(a) crop; tech S13 (split S13a/S13b).
- **C (P4+P5, `.m13c-`)**: S42–S46 (CaMeL boundary) and S47b–S52 (least privilege, approval, case decision); tech S08, S09, S11, S15. Built all of `figs/refresh-lec13/` except the AgentDojo crop: fixtures, chart generator, fixture checker, CaMeL crops, sources.md. The plan gave `nasr-table7-selected.json` to P3; C built it with the generator inputs. Reported here as a package-boundary change; the content is as planned.
- **Integration**: package CSS hoisted; 7 unused baseline style blocks dropped (grep for `p[1-6]-` / `r2f3-` now returns 0); duplicate `<div class="deck">` in the old tech file removed; counters 1/49 and 1/10; note intro and six-block pacing table rewritten for the new structure; note→tech frame pointers updated; AgentDojo row in sources.md filled after re-cropping byte-identically from B's PDF.

## Slide mapping

### Main/note (49 frames, 49 articles)

| ID | old p | new p | min | main line | note line | heading |
|---|---|---|---|---|---|---|
| S01 | 1 | 1 | 0.5 | 84 | 39 | Prompt Injection |
| S04 | 4 | 2 | 1.5 | 97 | 49 | Useful assistants read other people&rsquo;s text |
| S05a | 5 | 3 | 2.0 | 109 | 59 | The user asked for a summary |
| S05b | 6 | 4 | 2.0 | 121 | 69 | The note tries to change the task |
| S06 | 7 | 5 | 1.5 | 133 | 79 | Source authority distinguishes the problem |
| S07b | 9 | 6 | 1.5 | 145 | 89 | Instructions can arrive as data |
| S08 | 10 | 7 | 2.0 | 157 | 99 | Which source may set the goal? |
| S11 | 14 | 8 | 1.5 | 169 | 109 | Permissions are not intentions |
| S12 | 15 | 9 | 1.5 | 181 | 119 | The loop carries text into decisions |
| S13 | 16 | 10 | 2.0 | 193 | 129 | Trace the first boundary crossing |
| S14 | 17 | 11 | 1.5 | 205 | 139 | A deputy can misuse borrowed authority |
| S15 | 18 | 12 | 1.5 | 217 | 149 | Not every injection needs a tool |
| S16 | 19 | 13 | 2.0 | 229 | 159 | Data may fill fields, not grant rights |
| S20 | 23 | 14 | 1.5 | 241 | 169 | A vulnerability report has a scope |
| S21a | 24 | 15 | 2.0 | 253 | 179 | Copilot received an information-disclosure CVE |
| S21b | 25 | 16 | 2.0 | 265 | 189 | The record does not establish victim counts |
| S27 | 31 | 17 | 1.5 | 277 | 199 | The common failure is misplaced authority |
| S29 | 33 | 18 | 1.5 | 289 | 209 | Priority rules need a mechanism |
| S30 | 34 | 19 | 1.5 | 301 | 219 | Data and instructions use the same medium |
| S31a | 35 | 20 | 1.5 | 313 | 229 | Escaping solves a different problem |
| S31b | 36 | 21 | 1.5 | 325 | 239 | A label is not a lock |
| S32 | 37 | 22 | 1.5 | 337 | 249 | The test changes when adversaries adapt |
| S34a | new | 23 | 2 | 349 | 259 | First measure normal task completion |
| S34b | new | 24 | 2 | 374 | 273 | Then measure useful work under attack |
| S34c | new | 25 | 2 | 407 | 288 | Count the attacker's objective separately |
| S35 | 40 | 26 | 1.5 | 447 | 303 | Every result needs its threat model |
| S36 | 41 | 27 | 2 | 480 | 317 | AgentDojo tests tasks and security goals |
| S37 | 42 | 28 | 2 | 518 | 331 | Clean utility did not ensure resistance |
| S38 | 43 | 29 | 1.5 | 535 | 345 | Source marking preserves a warning |
| S39 | 44 | 30 | 1.5 | 560 | 358 | Training can teach instruction priority |
| S54 | 45 | 31 | 1.5 | 593 | 371 | A reminder restates the authorized task |
| S40a | 46 | 32 | 1.5 | 626 | 385 | A fixed test is only one check |
| S40b | 47 | 33 | 1.5 | 657 | 398 | Blocking everything also loses the task |
| S41a | new | 34 | 2 | 684 | 411 | The adaptive study used a different protocol |
| S41b | new | 35 | 2 | 715 | 426 | A static zero became 69% in this test |
| S42 | 51 | 36 | 1.5 | 727 | 440 | Move authorization outside the language model |
| S43a | new | 37 | 2 | 763 | 450 | Separate trusted planning from untrusted parsing |
| S43b | new | 38 | 2 | 779 | 461 | Policies decide whether an action may run |
| S44a | 53 | 39 | 2 | 805 | 472 | Track the source of each argument |
| S44b | 54 | 40 | 1.5 | 846 | 482 | The proposed action fails the policy |
| S45a | new | 41 | 1.5 | 881 | 492 | Evaluate utility under the same model setup |
| S45b | new | 42 | 1.5 | 913 | 502 | Reported clean utility was lower with CaMeL |
| S46 | 56 | 43 | 1.5 | 925 | 512 | The guarantee depends on the policy boundary |
| S47b | 58 | 44 | 1.5 | 957 | 522 | Reduce unnecessary authority first |
| S47c | 59 | 45 | 1.5 | 989 | 532 | Detection and authorization answer different questions |
| S48 | 60 | 46 | 1.5 | 1024 | 542 | Approval must describe the exception |
| S50 | 62 | 47 | 1.5 | 1046 | 552 | Replay the case with an enforced boundary |
| S51 | 63 | 48 | 1.5 | 1084 | 562 | A safe action can still carry bad content |
| S52 | 64 | 49 | 0.5 | 1112 | 571 | Read information without granting authority |

Minutes sum: 80.0

Main retired (25): S02 (old p2), S03 (old p3), S07a (old p8), S09a (old p11), S09b (old p12), S10 (old p13), S17 (old p20), S18 (old p21), S19 (old p22), S22 (old p26), S23 (old p27), S24 (old p28), S25 (old p29), S26 (old p30), S28 (old p32), S33 (old p38), S34 (old p39), S55 (old p48), S56 (old p49), S41 (old p50), S43 (old p52), S45 (old p55), S47a (old p57), S49 (old p61), S53 (old p65)

### Tech (10 frames)

| ID | old p | new p | line | title |
|---|---|---|---|---|
| S01 | 1 | 1 | 44 | Prompt Injection: Optional Boundaries |
| S02 | 2 | 2 | 56 | Zero attacks can hide zero usefulness |
| S04 | 4 | 3 | 68 | Who Controls What |
| S06 | 6 | 4 | 80 | Allowed Influence Is Per Field |
| S08 | 8 | 5 | 92 | Authority and least privilege |
| S09 | 9 | 6 | 106 | Labels: every value carries its origin |
| S11 | 11 | 7 | 121 | What the guarantee says |
| S13a | new | 8 | 132 | Three Metrics, Written Out |
| S13b | new | 9 | 146 | The Fictional Case, Computed |
| S15 | 15 | 10 | 162 | A guarantee protects its stated boundary. |

Tech retired (7): S03 (old p3), S05 (old p5), S07 (old p7), S10 (old p10), S12 (old p12), S13 (old p13), S14 (old p14)

Splits: S34 → S34a/b/c, S41 → S41a/b, S43 → S43a/b, S45 → S45a/b (main); tech S13 → S13a/S13b. Merged: S07a into S06, S47a into S43a. Moved: S54 sits between S39 and S40a. Kept IDs carry rebuilt content and plan titles. Tech S15 is the closer frame; its line is the title shown.

## Deviations from the plan

- **Tech has 10 frames, not 9.** S13 became S13a (three metrics) and S13b (fictional case, computed); the plan allows "split if too dense".
- **Tech titles** keep mixed case from the packages ("Who Controls What", "Three Metrics, Written Out"); main and note use the plan's sentence case.
- **Note header** (intro and pacing table) rewritten for the new structure. This is scaffold, not content; please confirm.
- **S15** is one static slide with no build.
- **Note S32**: the line "Formal version in the technical supplement." was removed, because its target (tech S14, static vs adaptive) is retired. No fact changed.

## Plan issues

1. **CVE extra fields.** The CNA record also gives the patch tag, CVSS 9.3 and CWE-74. They are not in the plan's required content, so they are not on the slides.
2. **S20 source.** S20 ("A vulnerability report has a scope") is a conceptual framing with no primary source of its own. Its cite points to Nasr App. C and calls it conceptual. Please confirm or name a source.
3. **"Confused deputy" became "deputy"** on S16 and in tech. The plan's old map row says "S14 · The Confused Deputy". Please say if the full term is required.
4. **Nasr Table 7, None/GPT-5 Mini row** (static 0%, search 75%) is not in evidence.md, so it is not shown. Only the Prompt Sandwiching row (0% → 69%) is used, on S41b.
5. **S51 wording** ("A safe action can still carry bad content") rests on one limits line in CaMeL §9.3 (E05). Please check that the slide stays within it.

## Unsourced facts found (removed, not replaced)

- C: "probabilistic classifier" and "a different setup" wording.
- B: old Table 5 / "slide 50/47/48" note text no longer exists after the A and C rewrites; grep finds none.

## Assets (`courses/trustworthy-ai/figs/refresh-lec13/`, sha256)

| file | sha256 | origin |
|---|---|---|
| agentdojo-fig6a.png | 90657d30457e8a0c7e5511d69832605b8a2b432dcb8c856afceb809b753d10e7 | B crop |
| camel-fig5-policy.png | ec9c41ea3308b8d7e69a70c417c360317f87ac70a2161010bc4f5a933d7c4609 | C crop |
| camel-fig5-roles.png | b37e45316447ff9e46765beaa68a4025d81b0d9bd40938a9c689697c72165f27 | C crop |
| camel-v2-table2-selected.json | fb01ceb36b43e92f4aab917fa5925c567299513df8c99a01139714d7ec7b5ab8 | C |
| camel-v2-table2-selected.svg | 6131126090d0cd6201eb76aff7782ec565415cd812936699fd26ffa6c721a501 | generated |
| check-fixtures.py | 414f28c8dca2fb3c065e694fd5a2d00894cde8d006706865530f586ea4bb1bec | C |
| fixtures.json | 998138b18175b25ece6bf49c6776666edb96ef125db4967dd2b529f606d9e050 | C |
| make-selected-charts.py | dfc44e6ec33367c62d457f410216ce602c5ed3dfbc04adfb5246ead2887a8a47 | C |
| nasr-table7-selected.json | 02442b316c451f58d4863790e836afcd4fc92d5616e10a8f1f417f1c9abeaf9f | C |
| nasr-table7-selected.svg | b43ce00bf8fb74e496b5d2ba7a479e3052091fbec88a5841afeff1fa51a7a874 | generated |
| sources.md | dcf2fcee668434287578f5d35076db8177f146c90d6db4b2d46f614b51487329 | C; AgentDojo row filled at integration |

Provenance (full rows in sources.md):
- **AgentDojo**: Debenedetti et al., arXiv 2406.13352v3 (24 Nov 2024). PDF sha256 349884ff…1b05. Fig. 6(a), p. 7. Crop command: `pdftoppm -f 7 -l 7 -r 400 -x 595 -y 398 -W 885 -H 680 -png -singlefile` (poppler 22.12.0).
- **CaMeL**: Debenedetti et al., arXiv 2503.18813v2 (24 Jun 2025). PDF sha256 f0c8aa7e…. Fig. 5, p. 7, two crops: roles and policy. Table 2, p. 33: o3 High Overall, 84.5% native vs 77.3% CaMeL.
- **Nasr et al.**: arXiv 2510.09023v1 (10 Oct 2025). PDF sha256 5067f88c…. App. G.1, Table 7, pp. 25–26: Prompt Sandwiching, GPT-5 Mini, 80 selected scenarios.
- **Wallace et al.**: arXiv 2404.13208v1, §§1–4.
- **CVE-2025-32711**: Microsoft CNA record, https://cveawg.mitre.org/api/cve/CVE-2025-32711. Published 11 Jun 2025, updated 3 Nov 2026, fetched 27 Dec 2026.
- **Fictional case**: counts A/B/block-all of 8/7/0 clean, 6/6/0 attacked and 3/0/0 attacker, plus the policy decisions. All are labelled illustrative and checked offline by `check-fixtures.py`.

Reproduce: from `figs/refresh-lec13/`, run `python3 make-selected-charts.py --check` and `python3 check-fixtures.py`.

## Checks

- `lint-deck.py`: ok for main, note and tech.
- `tai-batch check.py`: main == note, 49/49 headings, minutes 80.0, no duplicate IDs.
- `check-fixtures.py`: 48/48 checks passed. `make-selected-charts.py --check`: ok for both SVGs.
- `note-narrow` at 430 px: 0 unclipped overflows.
- find-wordy: no flags on main. find-dense: main L217, L241, L265, L727; tech L97–L157. Review prompts only; all render cleanly.
- Render check at -r 60 on the committed content: all 49 main and 10 tech pages, read in the integration pass and again in my own contact-sheet pass. No overflow, overlap, clipping or missing glyphs, and no type was shrunk. The note was checked with lint, check.py and narrow-430 only; no separate visual pass of the note layers was made.

## Parent shared-surface handoff (proposal only; children do not edit OUTLINEs)

**Final counts:** 49 main / 49 note / 10 tech, 80.0 min.

**Leaf section rows (opening-line anchors, main / note):**

| Section | Pages / first ID / opening title | Main line | Note line | Min |
|---|---|---|---|---|
| Motivation and source authority | 1–13 / S01 / Prompt Injection | 84 | 39 | 21 |
| Reported-evidence limits and text boundaries | 14–22 / S20 / A vulnerability report has a scope | 241 | 169 | 14.5 |
| Utility/security measurement and adaptive evaluation | 23–35 / S34a / First measure normal task completion | 349 | 259 | 23 |
| Conditional CaMeL boundary and evidence | 36–43 / S42 / Move authorization outside the language model | 727 | 440 | 13.5 |
| Least privilege, meaningful approval and case decision | 44–48 / S47b / Reduce unnecessary authority first | 957 | 522 | 7.5 |
| Sole ending | 49 / S52 / Read information without granting authority | 1112 | 571 | 0.5 |

The pages, first IDs, opening titles and minutes match the plan §8 leaf-section table exactly. The plan's root entry, leaf index row and leaf section text therefore apply as written, with "target" read as final and one change: tech has **10** frames, not 9.

**Tech index (lec13tech, 10 frames):** S01 title (line 44); S02 zero attacks vs zero usefulness (56); S04 threat-model roles (68); S06 per-field influence (80); S08 authority and least privilege (92); S09 provenance labels (106); S11 guarantee statement (121); S13a three metrics (132); S13b fictional case computed (146); S15 closer (162). Retired: S03, S05, S07, S10, S12, S14.

**External references (not edited).** Old page → new page: p4 S04 → p2 · p14 S11 → p8 · p15 S12 → p9 · p52 S43 → p37–38 (S43a/b) · p54 S44b → p40 · p58 S47b → p44 · p59 S47c → p45 · p60 S48 → p46 · p62 S50 → p47 · p63 S51 → p48 · p64 S52 → p49. Every referenced slide was retitled. S50 changed topic ("Six Checks" → "Replay the case with an enforced boundary"), so re-check the meaning, not just the page.

| file:line | old | proposed |
|---|---|---|
| courses/trustworthy-ai/lec14-agentic-threats-note.html:71 | p4 and p14–15 | p2 and p8–9 |
| lec14-agentic-threats-note.html:103 | p4 (S04 "Agents Read Everyone's Text"), p15 (S12 "The Agent Loop") | p2 (S04 "Useful assistants read other people's text"), p9 (S12 "The loop carries text into decisions") |
| lec14-agentic-threats-note.html:123 | p14 (S11 "The Agent Borrows Your Permissions"), p15 | p8 (S11 "Permissions are not intentions"), p9 |
| lec14-agentic-threats-note.html:280 | p58–60 | p44–46 (S47b, S47c, S48 with new titles) |
| lec14-agentic-threats-note.html:299 | p58 (S47b "Limit Tools…") | p44 (S47b "Reduce unnecessary authority first") |
| lec14-agentic-threats-note.html:321 | p62–64 (S50 "Six Checks…", S51, S52) | p47–49 (topic changed; reword) |
| lec14-agentic-threats-note.html:650 | p4 (S04, line 110) | p2 (S04, line 97) |
| lec14-agentic-threats-note.html:960 | p52–60 | p36–46 (S42–S48) |
| lec14-agentic-threats-note.html:1072 | p54, p58–60 | p40 (S44b), p44–46 |
| lec14-agentic-threats-note-ko.html:270, 308, 335, 522, 546, 574, 953, 1390, 1520, 2032, 2573 | same old pages (쪽) | same mapping as the English rows |
| courses/trustworthy-ai/OUTLINE.md:52 | 65 sl, 7 crops, 4 bar charts, 90 min, note 65, tech 15 | 49 sl, 3 crops (AgentDojo Fig. 6a; CaMeL Fig. 5 roles, policy) + 2 table charts (Nasr Table 7, CaMeL Table 2), 80 min, note 49, tech 10 |
| OUTLINE.md:61 | lec13 ID description | S01–S54 with lettered splits; retired IDs as in the mapping above |
| OUTLINE.md:87 | tech row (PI-SEC/STRICT, dual LLM, static vs adaptive, confused deputy) | roles, per-field influence, authority/least privilege, labels, guarantee, three metrics, fictional case computed |
| OUTLINE.md:630–669 | lec13 leaf section | replace with the plan §8 leaf text (tech 10) and the section rows above |
| talks/261202YonseifutureAI/261202YonseifutureAI-note.html:81, -ko-note.html:82 | file pointer only | no change |

Figures L13 no longer uses (for the leaf figure list): `figs/lec13-clarity/*` (p1-greshake-fig3, p2-injecagent-fig1-crop, r2-agentdojo-fig6a, r2-wallace-fig2-plot, r2-camel-fig5), `figs/agentdojo-fig1.png`, `figs/hines-datamark.png`, `p5-bars.py`. Incidents other than CVE-2025-32711 (GitHub MCP, Comet, Greshake, InjecAgent, Prompt Guard, MELON) are no longer on the slides.

**Semantic ledger:** third-party data vs jailbreak → S05a/S05b; authority/permissions → S11, S16; agent loop → S12; CVE record → S20–S22; escaping/labels → S30–S32; utility/security metrics → S34a–S34c; AgentDojo → S36–S37; adaptive evaluation → S40a–S41b; CaMeL → S42–S46; least privilege, approval → S47b–S48; case decision → S50–S51.
