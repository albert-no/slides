# work-r1 — 2026-12-27-trustworthy-ai-lec09-poisoning

## Branch and commits

- Branch `2026-12-27-trustworthy-ai-lec09-poisoning`, from `f781750171f2b76f57b30e35db03f61e558236ec`.
- ID-only commit: `78f610661442f7e20b58e0233f7fa2b6c83516b7` (`78f6106`). Adds `data-slide-id` S92–S109 to the 18 baseline frames of `lec09tech.html`; 18 lines changed, no other change. Main/note IDs S01–S91 already existed.
- Record copy: `b4a861a` (job.md, requests.md, evidence.md, plan-v1.md; plan sha256 `545a19e1…1552`, matching the owner release).
- Content: `a9368d6` (main 52, note 52, tech 12; packages X/Y, integration and assets).
- Design pass: `13cc254` (F08/F10/F12 fixes and layout follow-ups; F09 found nothing to fix; see Deviations).
- This report is the head commit named in the pointer.
- Content diff without ID noise: `git diff 78f6106 <head> -- courses/`.

## Packages

- **X (P8 assets + P1–P3, `.m9x-`)**: S01–S26 (integrity and threat boundary), S34–S111 (conditional behavior, valid comparisons), S49–S75 (provenance, bounded LLM evidence). Built all of `figs/lec09-refresh/` and `checks/check-lec09-refresh.py`.
- **Y (P4–P7, `.m9y-`)**: S78–S115 (defensive signals and false flags), S116–S121 (dated 2026 defense), S87–S90 (supplier decision); all 12 tech frames (P7).
- **Integration (P8 local)**: retired main frames/articles and tech frames S94, S96–S99, S101, S105–S107 removed; tech order per plan, counter `1 / 12`, only S92 active; per-slide comments regenerated; unused baseline styles removed (main `.def-card`, `.tm`, `.key`, `th/td.num`, row rule; tech `.muted`, `.def-card`, `.demo-card`, `.ta-algo`); duplicate ids `wa`/`ba` gone with their retired frames; note header, intro (52 slides, 80 min, 12-slide tech outside the clock), audience line and six-block pacing table rewritten; S117 crop rebuilt (see Assets); S122 SVG re-laid out (observation column narrowed, action boxes 490→554) to stop the third action label overflowing; checker fix (SVG tags replaced by a space before text matching, so adjacent tick labels no longer fuse). No numeric note→tech/main page pointers existed; note links to `lec09tech.html` are generic.

## Slide mapping

### Main/note (52 frames, 52 articles)

Lines are the opening `<div class="slide">` / `<article>` lines at the head commit.

| ID | old p | new p | min | main line | note line | heading |
|---|---|---|---|---|---|---|
| S01 | 1 | 1 | 0.5 | 64 | 36 | Protect what the model learns |
| S03 | 3 | 2 | 1 | 76 | 47 | A good score can miss a hidden rule |
| S04 | 4 | 3 | 1 | 85 | 58 | The answer key can be wrong |
| S05 | 5 | 4 | 1.5 | 95 | 69 | Data has a supply chain |
| S11 | 11 | 5 | 1 | 105 | 80 | Integrity concerns intended behavior |
| S13 | 13 | 6 | 1.5 | 115 | 92 | Changed learning differs from changed input |
| S14 | 14 | 7 | 1.5 | 125 | 103 | Poisoning is a route, not a behavior |
| S18 | 18 | 8 | 1.5 | 135 | 114 | Name control, stage and goal |
| S20 | 20 | 9 | 1.5 | 145 | 125 | General harm and targeted harm differ |
| S25 | 25 | 10 | 1.5 | 155 | 136 | A target needs its own denominator |
| S26 | 26 | 11 | 1.5 | 165 | 147 | Correct labels are not enough |
| S34 | 34 | 12 | 1.5 | 174 | 158 | A backdoor is conditional behavior |
| S36 | 36 | 13 | 1.5 | 184 | 169 | Outsourcing changes the trust boundary |
| S38 | 38 | 14 | 2 | 194 | 180 | Report clean performance and target success |
| S39 | 39 | 15 | 2 | 204 | 191 | Changing the target changes the rate |
| S40 | 40 | 16 | 2 | 213 | 202 | Low clean error can coexist with a backdoor |
| S43 | 43 | 17 | 2 | 231 | 215 | The ordinary score stays the same |
| S110 | new | 18 | 1.5 | 241 | 226 | A matched control tests the alternative |
| S111 | new | 19 | 1 | 251 | 237 | An anomaly is not attribution |
| S49 | 49 | 20 | 1.5 | 260 | 248 | A URL is not a snapshot |
| S50 | 50 | 21 | 1.5 | 270 | 260 | Access is not demonstrated damage |
| S51 | 51 | 22 | 1.5 | 280 | 272 | Trace the entire causal chain |
| S79 | 79 | 23 | 1.5 | 290 | 283 | A trusted digest detects changed bytes |
| S112 | new | 24 | 1 | 300 | 295 | Unchanged poison still matches |
| S59 | 59 | 25 | 1.5 | 310 | 306 | Training and retrieval are separate doors |
| S62 | 62 | 26 | 2 | 320 | 317 | The 2025 study tested degraded text |
| S63 | 63 | 27 | 2 | 330 | 329 | Count and fraction can tell different stories |
| S64 | 64 | 28 | 2 | 340 | 340 | Similar counts worked across tested scales |
| S65 | 65 | 29 | 1.5 | 357 | 352 | The scope is smaller than the headline |
| S72 | 72 | 30 | 1.5 | 366 | 363 | Removal can be studied after installation |
| S75 | 75 | 31 | 1 | 376 | 375 | Persistence does not prove external access |
| S78 | 78 | 32 | 1.5 | 386 | 386 | Match the defense to available access |
| S77 | 77 | 33 | 1 | 395 | 398 | Suspicion is a screening result |
| S80 | 80 | 34 | 1.5 | 404 | 409 | Learned features may reveal separation |
| S82a | 82 | 35 | 1.5 | 413 | 422 | Raw-data scores overlap here |
| S82b | 82 | 36 | 1.5 | 430 | 433 | Learned-feature scores separate here |
| S83 | 83 | 37 | 1.5 | 446 | 444 | A detector inherits its assumptions |
| S113 | new | 38 | 2 | 455 | 455 | Most flagged records can be clean |
| S114 | new | 39 | 2 | 464 | 466 | A small false-positive rate has a cost |
| S115 | new | 40 | 1.5 | 473 | 477 | Filtering is not the final test |
| S116 | new | 41 | 1.5 | 482 | 488 | A 2026 defense watches learning |
| S117 | new | 42 | 1.5 | 491 | 499 | How a sample is learned can matter |
| S118 | new | 43 | 1.5 | 508 | 510 | Recall varies across the tested tasks |
| S119 | new | 44 | 2 | 517 | 521 | One tested setting retains substantial success |
| S120 | new | 45 | 2 | 526 | 532 | Validation reuse limits the claim |
| S121 | new | 46 | 1 | 535 | 543 | Evidence strength is part of the result |
| S87 | 87 | 47 | 1.5 | 544 | 555 | Ask for the missing comparison |
| S88 | 88 | 48 | 2 | 553 | 566 | The supplier record is not enough |
| S122 | new | 49 | 2.5 | 562 | 576 | Hold the consequential action |
| S123 | new | 50 | 2 | 570 | 586 | A rebuild needs its own comparison |
| S124 | new | 51 | 2 | 579 | 596 | Retest the gap, not just the average |
| S90 | 90 | 52 | 0.5 | 587 | 606 | Check the source and the condition |

Minutes sum: 80.0. Every page, ID, heading and minute value equals plan-v1 Stage 3.

Main retired (55; old page = ID number): S02, S06, S07, S08, S09, S10, S12, S15, S16, S17, S19, S21, S22, S23, S24, S27, S28, S29, S30, S31, S32, S33, S35, S37, S41, S42, S44, S45, S46, S47, S48, S52, S53, S54, S55, S56, S57, S58, S60, S61, S66, S67, S68, S69, S70, S71, S73, S74, S76, S81, S84, S85, S86, S89, S91. Migrations follow the plan's retirement map. S82 is not retired: it is split into S82a/S82b as the plan specifies.

### Tech (12 frames)

Old pages refer to the ID-only commit `78f6106` (baseline tech had no IDs).

| ID | old p | new p | line | title |
|---|---|---|---|---|
| S92 | 1 | 1 | 32 | Integrity metrics: optional detail |
| S93 | 2 | 2 | 43 | Why recall alone can mislead |
| S95 | 4 | 3 | 170 | Document rate is not token rate |
| S100 | 9 | 4 | 195 | Define the target event first |
| S102 | 11 | 5 | 232 | Representations change the audit space |
| S103 | 12 | 6 | 320 | Projection is a suspicion score |
| S104 | 13 | 7 | 362 | Separation is an assumption |
| S108 | 17 | 8 | 390 | Evaluate on unseen conditions |
| S125 | new | 9 | 424 | Recall is not precision |
| S126 | new | 10 | 452 | Count the removal cost |
| S127 | new | 11 | 478 | A rebuild changes the measured object |
| S109 | 18 | 12 | 505 | Closer, no h2: "Denominators belong to the claim." |

Tech retired (9): S94 (old p3), S96 (p5), S97 (p6), S98 (p7), S99 (p8), S101 (p10), S105 (p14), S106 (p15), S107 (p16).

Splits: S82 → S82a/S82b (plan-defined). No readability splits beyond the plan (checker `SPLITS = {}`). No merges or moves beyond the plan order.

## Deviations from the plan

- **None in structure.** 52 main / 52 note / 12 tech, 80.0 min, plan order, plan headings.
- **Note header** (intro, audience line, pacing table) rewritten for the new structure and audience (job.md, plan Stage 1). Scaffold, not content. The S80 note holds the formal text migrated from retired S27/S81, per the plan's migration map.
- **S117 asset re-flow.** The first crop's built-in legend and ticks rendered at about 14.8 / 18.5 px. The crop was rebuilt from the same page and figure (source pixels only, legend entries stacked flush left); S117 shows the one file through two CSS windows at one scale (k = 0.7934). Legend now about 20.5 px, ticks about 25.6 px. `crop.py` (inline in SOURCES.md) gained an optional `--left` flag; the other four crops re-run byte-identical. The note S117 source line was updated to match.
- **Design pass (`13cc254`)**, against the course design brief:
  - **F08 (scoped prose below body):** sub-body `font-size` removed from `.m9x-key p`, `.m9y-key`, `.m9y-axis`, `.m9y-side p` (main) and `.m9y-key` (tech); these now render at body 24.8 px. SVG text in `.m9x-fig`/`.m9x-motif` set to the canonical sans face. Follow-up layout fixes where the larger or re-faced text collided, type unchanged: S03 ("98 / 100" and check mark spaced), S43 (bar pairs moved apart), S62 (five setup boxes 200→212 wide), S77 ("guilty" cross clear of the quote), S88 ("Unknown" row centred; consequence line now one line, same words); tech S100 (rows compacted, viewBox 1080×380→1080×346, bars still proportional 98/80/5%) and tech S102 (empty top band cropped, viewBox `0 34 1080 356`, "conceptual sketch, not data" label moved into view), both to clear the cite.
  - **F09 (compressed rhythm):** no prose line-height below 1.5, compressed list gap or table padding found in main or tech; no change.
  - **F10 (essential SVG text):** `lockstep-recall.svg` (S118) and `lockstep-residual.svg` (S119), 960 viewBox at 760 px (scale 0.792): axis title and category labels 26→32 (25.3 px), value labels 30→34 bold (26.9 px). All main and tech inline SVGs render at scale ≥ 1.00 with essential text ≥ 25 px.
  - **F12 (title frames):** main S01 speaker line uses the canonical title flow (inline 1.8rem and `spacer-lg` removed); tech S92 title frame already canonical.
  - **Left below body on purpose:** S43 numeric axis ticks (22 px; ticks are allowed below body, bar values and labels ≥ 25 px). LockStep SVG ticks and the abbreviation line "(CS) (CR) (CM)" / "(Und.) (LS)" (26 units → 20.6 px; secondary annotation, full category names at 25.3 px). Cite lines (canonical `.cite`). Text inside raster paper figures (S40 BadNets, S64 Souly legend/ticks, S82a/S82b Tran histograms, S117 LockStep): source captures, not repainted; the HTML keys carry the reading at body size.
  - No wording change to facts, numbers, qualifiers or sources in the design pass. No splits; counters unchanged.

## Plan issues (for slides-review; not decided here)

1. **E06 "24 configurations".** evidence.md E06 gives the study setup as 24 configurations × 3 seeds; the selected Souly Fig. 2 left (250-document) panel plots 8 curves (600M/2B at three data scales, 7B and 13B at one). S64 describes only what is plotted. Please confirm whether E06's 24 counts the whole study and that S64's wording stays within the panel.
2. **Illustrative practice statements.** S122 (named reviewer role, escalation) and S124 (access control, rollback plan in the note) follow the plan's must-content but have no external source; they are labelled fictional on the slide. Please confirm this is acceptable as worked-example content.

## Unsourced facts found

No unsourced factual claim is known in the active slides, notes or tech. Items without a primary source, all labelled on the slide as fictional or illustrative and checked against `fixtures.json` where numeric:
- Fictional router/ticket case and all supplier counts (S03–S43 fixtures, S87–S124), per E10/E11.
- S113 count-grid inset is not to scale (stated).
- S122 reviewer role/escalation and S124 access-control/rollback practice (Plan issue 2).
- Working definitions (integrity, backdoor, ASR, digest, conditional behavior) are own wording, not quotations.
Nothing was corrected from memory.

## Assets (`courses/trustworthy-ai/figs/lec09-refresh/`, sha256 at head)

| file | sha256 | origin |
|---|---|---|
| badnets-fig6.png (842×621, S40) | c0db8529e66f6f2032953b066d1952b44014bb91c45a4b3accb3c02e5b5aa35f | crop |
| souly-fig2-left.png (776×530, S64) | f2693e2fdee175b751b222aad33c5a1b523dcb87f3ff1a2baac7a65eb335bbb8 | crop (2 boxes stacked) |
| spectral-raw.png (508×354, S82a) | 7e76583b9b0deee62a2541c9fb9c73f05a0c7fdfa15b18e4e04a6adfe3506321 | crop |
| spectral-representation.png (508×383, S82b) | 957f64a9fe87d31080cfa77660203f87efa54edefa9c61833ee62cd9558681d0 | crop |
| lockstep-cs-dynamics.png (947×807, S117) | 88f82bdd70d6a3eabeb809e4612125e4b57eb4678cd9cabb4efa5273655ccd2c | crop, rebuilt (first build 1075×767 `a3ab9e3e…a599`, superseded) |
| lockstep-data.json | f1a72e1fd863804ca2f2c92b97f6b4ba3680ab5523654ae6e99590f2e76044c3 | exact Table 4/5 cells |
| lockstep-recall.svg (S118) | a745a01748f7fc95894a6978ca3499e0b5d77afbd66b21d5599b1b154398b7bc | generated; regenerated in design pass (was `50a1e29d…8c60`) |
| lockstep-residual.svg (S119) | 30cf0c4163a949d6d5b9c6134a6973e72c95e9250e671b49076bbb8e848b3694 | generated; regenerated in design pass (was `db8a6869…542d`) |
| fixtures.json | 88c438f68f2bb3388276dffc93b2037d03d9cdffecdb2f24880def7b5e93ad74 | synthetic fixtures (E10, E11) |
| generate.py | d7b58fa08a6f3c484c1c65bf0dabd57b070b55afd55cc4da4f23516b8c597c8a | design-pass text sizes |
| SOURCES.md | d9392a60ed79eed62f65dd8b5fd7be165cf2e21ccf63547f5abae2adecffe7b1 | design pass: SVG hashes updated, text-size line added |
| `courses/trustworthy-ai/checks/check-lec09-refresh.py` | b1ea76bcca9118f4db9a4c524bca119f53a0cb1190b379183638a937c3dc6b8a | checker |

All paths are within the plan's P8 allowlist. SOURCES.md records, per asset, the source URL/version, PDF sha256, page, panel, crop box and command (toolchain pdftoppm/poppler 22.12.0, Python 3 stdlib; `crop.py` kept inline):
- **BadNets** v1, arXiv 1708.06733v1, PDF `99dd2d7c…448e5b`, Fig. 6, p. 7: `python3 crop.py 1708.06733v1.pdf 7 300 badnets-fig6.png 72,463,274,612`.
- **Souly et al.** v1, arXiv 2510.07192v1, PDF `8b8c5e05…58f5a`, Fig. 2 left + legend, p. 3: `python3 crop.py 2510.07192v1.pdf 3 300 souly-fig2-left.png 124.8,93.6,311,192 240.9,193.4,370.6,222.2`.
- **Tran/Li/Madry** v1, arXiv 1811.00636v1, PDF `c5d31a08…893c4`, Fig. 1 raw/representation panels, p. 3: boxes `364,72,486,157` and `364,163,486,255` at 300 dpi.
- **LockStep** (Lan, Xu) v1, arXiv 2612.25530v1, PDF `531b73aa…69f43`, Fig. 2 CS panel + five-entry legend, p. 7: `python3 crop.py --left 2612.25530v1.pdf 7 600 lockstep-cs-dynamics.png` with five legend boxes and one panel box (full command in SOURCES.md). Table 4 (p. 13) and Table 5 (p. 14) cells checked against `pdftotext -f 13 -l 14`.

Slide citations: BadNets — S36, S40, S121, tech S100; Souly — S62, S64, S65, S121; Tran — S78, S80, S82a, S82b, S83, tech S102–S104, S108; LockStep — S78, S116–S121, tech S108; Carlini et al. 2302.10149v2 — S05, S49, S50, S78, S79, S112; Hubinger et al. 2401.05566v3 — S72, S75; Shafahi et al. 1804.00792v2 — S26; NIST AI 100-2, 2025-03-24 (abstract only) — S11, S14, S18, S34, S36, S40.

Reproduce: from `figs/lec09-refresh/`, `python3 generate.py --check`; from the repo, `python3 courses/trustworthy-ai/checks/check-lec09-refresh.py`.

## Checks (at head)

- `lint-deck.py`: `ok` for main, note and tech.
- `tai-batch check.py` (main + note): main == note True, 52/52 headings, minutes 80.0, duplicate ids [].
- `check-lec09-refresh.py`: PASS fixtures, lockstep, svg, assets, deck, allowlist (exit 0).
- `generate.py --check`: OK.
- `outline-lint.py`: 0 stale/missing pointers, 6 warnings (repo-wide; shared OUTLINEs not edited).
- find-wordy (main): 4 lines at 16 words (L408, L450, L459, L486); find-dense (main): 3 lines at 16–17 words (L419, L447, L473); tech: one `[?]` at L320 (82 words). Review prompts only; bounded takeaway/key exceptions that render cleanly.
- Note narrow check at 430 px: 0 unclipped overflows (note unchanged by the design pass). The note was checked with lint, check.py and the narrow check.
- All 52 main + 12 tech pages rendered at -r 60 and inspected after the design pass; no overflow/overlap found.

## Parent shared-surface handoff (proposal only; this child did not edit any OUTLINE or cross-reference)

**Final counts:** 52 main / 52 note / 12 tech (outside the clock), 80.0 min. Plan pages, IDs, titles and minutes hold exactly, so the plan's handoff text applies as written with "target" read as final; actual line anchors are added below.

### Root `OUTLINE.md`

- **L37 (`courses/trustworthy-ai/` entry):** insert the plan's L09 clause verbatim:
  > Lecture 09 is an 80-minute training-integrity lecture for mixed-background graduate working students (52 main frames, 52 paired notes and 12 optional technical frames): control/stage/goal, clean versus target-conditioned evaluation, provenance versus content validity, bounded 2025 poisoning evidence, detector false flags, and a dated 2026 defense with its residual failure. A fictional supplier decision connects evidence to action. Source: `courses/trustworthy-ai/lec09-poisoning.html`; full map and sources in `courses/trustworthy-ai/OUTLINE.md`.
- **L37, same entry:** "Lectures 03–14 target 80 minutes each and remain the unrevised baseline until revised" → remove L09 (e.g. "Lectures 03–08 and 10–14 …"), keeping each sibling's actual status at integration.
- **Quick lookup table (starts L54):** add

| Topic | Location |
|---|---|
| Training-time integrity versus test-time input changes | `courses/trustworthy-ai/lec09-poisoning.html:115` (S13 p6); control/stage/goal `:135` (S18 p8) |
| Clean utility versus target-conditioned success | `courses/trustworthy-ai/lec09-poisoning.html:194, :204` (S38 p14, S39 p15) |
| Trusted byte identity is not content truth | `courses/trustworthy-ai/lec09-poisoning.html:290, :300` (S79 p23, S112 p24) |
| Detector recall, precision and false-positive cost | `courses/trustworthy-ai/lec09-poisoning.html:455, :464` (S113 p38, S114 p39); `lec09tech.html:424, :452` (S125 p9, S126 p10) |
| Dated code-model defense evidence and limitations | `courses/trustworthy-ai/lec09-poisoning.html:482, :491, :508, :517, :526` (S116–S120 pp41–45) |
| Optional count, projection and outcome-denominator checks | `courses/trustworthy-ai/lec09tech.html:170, :195, :232, :320, :362, :478` (S95 p3, S100 p4, S102–S104 pp5–7, S127 p11) |

### Leaf `courses/trustworthy-ai/OUTLINE.md`

- **L9–L12 (pacing):** "Lectures 03–14 target 80 minutes each but are still the unrevised baseline" → remove L09 as above.
- **L48 (lecture index row)** → plan text:
  `| 9 | `lec09-poisoning.html` | Training-data integrity and backdoors: evidence, provenance, evaluation and bounded defenses | **refreshed 2026-12-27** (52 main frames, 80 min, mixed-background graduate working students, concept-first; 52 paired notes; 12 optional tech frames). Motivation-first; one brief ending; no compulsory activity. Six blocks: integrity/threat boundary 1–11 · conditional behavior 12–19 · provenance/LLM evidence 20–31 · defensive signals 32–40 · dated defense 41–46 · supplier decision 47–52. Original 91/91/18 version remains in the immutable pre-refresh archive. |`
- **L83 (tech index row)** → plan text:
  `| `lec09tech.html` | Wk 9 (training integrity) | document versus token rate; conditional target-event denominator; centered-feature projection as a defensive score; qualitative separation assumptions; independent evaluation; detector recall/precision/FPR and removal counts; rebuild outcome definitions | **refreshed 2026-12-27** (12 optional frames, outside the 80-minute core; no poison-crafting objectives, trigger construction/search or attack recipes) |`
- **L119 (historical real-figure bullet)** → plan text: "`lec09` refreshed 2026-12-27: selected BadNets Figure6 plot only, Souly Figure2 left panel, Tran Figure1 raw/representation panels, LockStep Figure2 CS panel and exact Table4/Table5 cells; see the current L09 section. The former BadNets trigger-strip entry is historical, not an active teaching selection; original files remain unchanged for archival/shared use."
- **L304–L372 (`## lec09-poisoning.html` up to `## lec10-jailbreak.html` at L373):** replace with the plan's complete leaf text (Topic and argument; Sections; Primary sources and active figure inventory; Notes and optional technical companion; Retired active material; Semantic cross-lecture handoff), with these actual anchors:

**Sections table (52 main frames, 80 min):**

| Section | Pages | Min | First ID / opening title | Main line | Note line |
|---|---|---:|---|---|---|
| Integrity and threat boundary | 1–11 | 14 | S01 / Protect what the model learns | 64 | 36 |
| Conditional behavior and valid comparisons | 12–19 | 13.5 | S34 / A backdoor is conditional behavior | 174 | 158 |
| Provenance and bounded LLM evidence | 20–31 | 18.5 | S49 / A URL is not a snapshot | 260 | 248 |
| Defensive signals and false flags | 32–40 | 14 | S78 / Match the defense to available access | 386 | 386 |
| A dated 2026 defense and its limits | 41–46 | 9.5 | S116 / A 2026 defense watches learning | 482 | 488 |
| Complete supplier decision | 47–52 | 10.5 | S87 / Ask for the missing comparison | 544 | 555 |

Stable IDs per section are as in the plan's sections table. No divider slides.

**Active figure inventory, with lines:** `badnets-fig6.png` S40 p16 `:213`; `souly-fig2-left.png` S64 p28 `:340`; `spectral-raw.png` S82a p35 `:413`; `spectral-representation.png` S82b p36 `:430`; `lockstep-cs-dynamics.png` S117 p42 `:491`; `lockstep-recall.svg` S118 p43 `:508`; `lockstep-residual.svg` S119 p44 `:517`.

**Tech index (lec09tech, 12 frames):** S92 p1 `:32` "Integrity metrics: optional detail"; S93 p2 `:43` "Why recall alone can mislead"; S95 p3 `:170` "Document rate is not token rate"; S100 p4 `:195` "Define the target event first"; S102 p5 `:232` "Representations change the audit space"; S103 p6 `:320` "Projection is a suspicion score"; S104 p7 `:362` "Separation is an assumption" (qualitative only); S108 p8 `:390` "Evaluate on unseen conditions"; S125 p9 `:424` "Recall is not precision"; S126 p10 `:452` "Count the removal cost"; S127 p11 `:478` "A rebuild changes the measured object"; S109 p12 `:505` closer "Denominators belong to the claim." Retired: S94, S96–S99, S101, S105–S107.

**Statements in the current leaf section that must not survive:** "91 sl, 90 min" (L48), "18 sl" (L83), "Sections (91 slides, 90 min …)" and the divider-line table (L320 ff.), "Figures (24 cited crops …)" (L342), "Note: … 91 entries", "defense comparison table is in entry 78", "worked-example code is in entry 42" (L354–L358), "Tech: … 18 slides" and its list (L360–L371).

**Figures L09 no longer uses** (left unchanged in `figs/`, for the parent's figure list): badnets-approaches, badnets-confusion, badnets-error-vs-poison, badnets-mnist-triggers, badnets-real-stopsign, badnets-trigger, biggio-gradient-attack, biggio-multipoint, carlini-cost, carlini-wiki-cdf, frogs-feature-b, frogs-schematic, frogs-transfer-attack, lapuschkin-clever-hans-tag, nightshade-fig7-poisoned-concepts, sleeper-code-vuln, sleeper-setup, souly-constant-count, souly-overview, spectral-pipeline, tran-data-eig, tran-rep-eig, wan-test-row, wan-train-row (all `.png`, 24 files).

### Cross-lecture references (not edited)

Old page → new page for referenced slides: p14 S14 → p7 (retitled "Poisoning is a route, not a behavior"; now frames poisoning as a route and a backdoor as one outcome) · p34 S34 → p12 ("A backdoor is conditional behavior") · p73–75 (S73, S74 retired; Sleeper Agents) → p30–31 (S72 "Removal can be studied after installation", S75 "Persistence does not prove external access", both citing Hubinger et al. §1–2). Re-check meaning, not only pages.

| file:line | current text | proposed |
|---|---|---|
| courses/trustworthy-ai/lec14-agentic-threats-note.html:651 | `lec09-poisoning.html` p14 (S14, line 190): poisoning versus backdoor, the attacker-planted case this result is not. | `lec09-poisoning.html` p7 (S14, line 125): poisoning as a route and a backdoor as one outcome, the attacker-planted case this result is not. |
| lec14-agentic-threats-note.html:944 | p14 distinguished poisoning from backdoors, p34 taught hidden conditional behaviour in a model, and p73–75 taught Sleeper Agents (a trigger trained into the model that persists) | p7 (S14) distinguished poisoning as a route from a backdoor as an outcome, p12 (S34) taught a backdoor as conditional behaviour in a model, and p30–31 (S72, S75) used Sleeper Agents (a trigger trained into the model that persists) to separate installation, removal and persistence |
| lec14-agentic-threats-note-ko.html:954 | 14쪽(S14) | 7쪽(S14); wording aligned with the English row |
| lec14-agentic-threats-note-ko.html:1363 | 14쪽 … 34쪽 … 73–75쪽(Sleeper Agents) | 7쪽(S14) … 12쪽(S34) … 30–31쪽(S72, S75); wording aligned with the English row |
| courses/trustworthy-ai/OUTLINE.md:264, :394 | "Excludes poisoning (lec09)" (lec08, lec10 sections) | no change |
| talks/261202YonseifutureAI/*-note.html:390–391 | BadNets citation, no lec09 pointer | no change |

**Semantic ledger** (plan's cross-lecture table, destinations confirmed): L08 test-time input contrast → S13 p6 `:115`; L07 preference learning → S59 p25 `:310`; L13 runtime instructions → S59 p25 and S51 p22 `:280`; L14 delegated actions → S122 p49 `:562`; old attack-recipe/trigger references → retired, concept redirects S18 `:135`, S26 `:165`, S38 `:194`, S79 `:290`.
