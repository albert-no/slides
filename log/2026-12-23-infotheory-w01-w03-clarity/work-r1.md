# work-r1 — 2026-12-23-infotheory-w01-w03-clarity (folder 1: 01-entropy-lossless, plan-v1)

This report covers the plan-v1 clarity pass (C24–C26) on branch `2026-12-23-infotheory-w01-w03-clarity`, which starts from baseline `ff38112`. No PR, no merge, and the parent branch is untouched.

## Commits (after `ff38112`)

| Step | Commit | State |
|---|---|---|
| Record: child job/requests/evidence/plan-v1; parent plan-v6 and refreshed job/requests/evidence | `0dca191` | pushed earlier (pointer sent) |
| P1 lecture 1: items 1–19 and bridge S38–S40 | `1bf9a9a` | pushed with this report |
| P2 lecture 2: items 20–34 (package `ff831a6`, merge `1609bb3`) | `1609bb3` | pushed with this report |
| P3 lecture 3: items 35–52 and the S28a move (package `b0447e0`, merge `463b397`) | `463b397` | pushed with this report |
| P4 problem sessions: items 53–75 (package `6636607`, merge `573d829`) | `573d829` | pushed with this report |
| Leaf, series and root outline pointers, counts and status | `b89438a` | pushed with this report |
| This report; child `job.md` refreshed | the commit in the pointer | pushed, in review |

Content diff: `git diff ff38112 b89438a -- courses OUTLINE.md`. It covers the six decks, the six notes, four local check files (`checks/l3-check.py`, `checks/l3-slides-meta.json`, `checks/l3-figs.py`, `checks/problems-check.py`) and the three outlines. No other topic's files, and no `reference/`, scripts, backup or overleaf files, changed. The package commits were local until this push, so this report lists them here instead of sending one pointer per commit.

## Item dispositions

All 75 numbered items were done as specified. Each listed parent ID was replaced by exactly the child IDs in the plan, 161 outputs in total, and every output has the plan's target time (checked by script: 161/161 exact). Every child has its own note article with Message, explanation, Details, Sources and pace. No additional splits beyond the plan were made, so all other baseline IDs keep their IDs and content. The C24/C26 sweep of the unsplit pages added semantic labels where four or more plain prose lines remained (L02 S06, S09, S39).

- **L01 items 1–19:** done. Item 1 title deviation: S03b is "The Observed Word Sets the Cost", not "…Token…", because tokens are defined only on page 37 (S38). The slide shows the same sofa/mat calculation.
- **L01 bridge (C25):** S38 "Text Becomes Model Symbols" (1.5), S39 "An LLM Predicts the Next Token" (1.5) and S40 "Training Rewards the Observed Token" (2) are pages 37–39, right after the S24 divider. They use a toy segmentation strip with no one-token-per-word claim; prefix → fixed-parameter model → next-token distribution; and prefix/target pairs scored by negative log, with fitting versus frozen held-out evaluation. There is no sampling, no transformer internals and no optimizer. Source: Delétang et al., ICLR 2024 (§3.3 tokens, §2 next-token prediction, §2 Eq. 2 training loss). S25–S29 groups are now 2, 2, 3, 2, 2 min as planned.
- **L02 items 20–34:** done. S38a keeps the baseline block-mismatch bound E[ℓ(Xⁿ)] < CE(pₙ,qₙ) + 1 = H + D + 1, which is baseline content, not a new claim.
- **L03 items 35–52:** done. S28a "Recall: An LLM Is the Predictor" moved to page 43, after the S26 divider and before S27a/S27b. S28b/S28c follow the two figure pages (46–47).
- **Problems items 53–75:** done. Verbatim stems stay verbatim, and continuations are marked. Work pauses keep their baseline minutes (P01 S04 6, S09 8; P02 S04 9; P03 S04 5, S07 7). No later solution appears during a pause. P03 S10b has a muted structural hint ("Two totals: expected code bits and expected source symbols") that does not give an answer.

## Old → new page map

Format: baseline ID, baseline page → new ID(s), new page(s). "=" means same ID and page.

- `lecture01-entropy-loss` (39 → 63): S01 p1=; S02 p2=; S03 p3→S03a/S03b p3–4; S04 p4→p5; S05 p5→p6; S06 p6→S06a/S06b p7–8; S07 p7→p9; S08 p8→p10; S09 p9→S09a/S09b p11–12; S10 p10→S10a/S10b/S10c p13–15; S11 p11→p16; S12 p12→p17; S13 p13→S13a/S13b p18–19; S14 p14→p20; S15 p15→p21; S16 p16→S16a/S16b p22–23; S17 p17→p24; S18 p18→p25; S19 p19→S19a/S19b p26–27; S20 p20→p28; S21 p21→S21a/S21b/S21c p29–31; S22 p22→S22a/S22b p32–33; S23 p23→S23a/S23b p34–35; S24 p24→p36; new S38/S39/S40 p37–39; S25 p25→S25a/S25b p40–41; S26 p26→S26a/S26b p42–43; S27 p27→S27a/S27b p44–45; S28 p28→S28a/S28b p46–47; S29 p29→S29a/S29b p48–49; S30 p30→S30a/S30b p50–51; S31a p31→p52; S31b p32→p53; S31c p33→p54; S32 p34→S32a/S32b p55–56; S33 p35→p57; S34 p36→S34a/S34b p58–59; S35 p37→S35a/S35b p60–61; S36 p38→p62; S37 p39→p63.
- `lecture02-lossless-limits` (42 → 60): S01 p1=; S02 p2=; S03 p3=; S04 p4→S04a/S04b p4–5; S05 p5→p6; S06 p6→p7; S07 p7→p8; S08 p8→S08a/S08b p9–10; S09 p9→p11; S10a p10→S10a1/S10a2/S10a3 p12–14; S10b1 p11→p15; S10b2 p12→p16; S11 p13→p17; S12 p14→S12a/S12b p18–19; S13 p15→p20; S14 p16→p21; S15 p17→S15a/S15b p22–23; S16 p18→S16a/S16b/S16c p24–26; S17 p19→S17a/S17b p27–28; S18 p20→p29; S19 p21→p30; S20 p22→S20a/S20b p31–32; S21 p23→p33; S22 p24→p34; S23 p25→p35; S24 p26→S24a/S24b p36–37; S25 p27→p38; S26 p28→p39; S27 p29→p40; S28 p30→p41; S29 p31→p42; S30 p32→p43; S31 p33→S31a/S31b p44–45; S32 p34→p46; S33 p35→S33a/S33b p47–48; S34 p36→S34a/S34b p49–50; S35 p37→S35a/S35b p51–52; S36 p38→p53; S37 p39→S37a/S37b/S37c p54–56; S38 p40→S38a/S38b p57–58; S39 p41→p59; S40 p42→p60.
- `lecture03-arithmetic-llm` (39 → 61): S01 p1=; S02 p2=; S03 p3→S03a/S03b p3–4; S04 p4→p5; S05 p5→p6; S06 p6→S06a/S06b p7–8; S07 p7→p9; S08 p8→p10; S09 p9→S09a/S09b/S09c p11–13; S10 p10→S10a/S10b p14–15; S11 p11→p16; S12 p12→p17; S13 p13→p18; S14 p14→p19; S15 p15→S15a/S15b/S15c p20–22; S16 p16→p23; S17 p17→S17a/S17b p24–25; S18 p18→S18a/S18b p26–27; S19 p19→p28; S20 p20→S20a/S20b p29–30; S21 p21→S21a/S21b p31–32; S22 p22→S22a/S22b/S22c p33–35; S23 p23→S23a/S23b p36–37; S24a p24→S24a1/S24a2 p38–39; S24b p25→p40; S25 p26→p41; S26 p27→p42; S27a p28→p44; S27b p29→p45; S28 p30→S28a/S28b/S28c p43,46,47; S29 p31→S29a/S29b p48–49; S30 p32→S30a/S30b p50–51; S31 p33→S31a/S31b p52–53; S32 p34→S32a/S32b p54–55; S33a p35→p56; S33b p36→S33b1/S33b2 p57–58; S34 p37→p59; S35 p38→p60; S36 p39→p61.
- `problems01-entropy` (14 → 20): S01 p1=; S02 p2=; S03 p3→S03a/S03b p3–4; S04 p4→p5; S05 p5→S05a/S05b p6–7; S06 p6→p8; S07 p7→p9; S08 p8→S08a/S08b p10–11; S09 p9→p12; S10 p10→S10a/S10b p13–14; S11 p11→S11a/S11b p15–16; S12 p12→p17; S13 p13→S13a/S13b p18–19; S14 p14→p20.
- `problems02-stopped-sequences` (14 → 24): S01 p1=; S02a p2→S02a1/S02a2 p2–3; S02b p3→S02b1/S02b2 p4–5; S03 p4→S03a/S03b p6–7; S04 p5→p8; S05 p6→S05a/S05b p9–10; S06 p7→S06a/S06b p11–12; S07 p8→S07a/S07b p13–14; S08 p9→S08a/S08b p15–16; S09 p10→S09a/S09b p17–18; S10 p11→p19; S11 p12→S11a/S11b/S11c p20–22; S12 p13→p23; S13 p14→p24.
- `problems03-run-length-coding` (14 → 23): S01 p1=; S02 p2→S02a/S02b p2–3; S03 p3→S03a/S03b p4–5; S04 p4→p6; S05 p5→S05a/S05b p7–8; S06 p6→S06a/S06b p9–10; S07 p7→p11; S08 p8→S08a/S08b p12–13; S09 p9→S09a/S09b p14–15; S10 p10→S10a/S10b p16–17; S11a p11→p18; S11b p12→p19; S12 p13→S12a/S12b/S12c p20–22; S13 p14→p23.

## Counts and timing

| Deck | Pages (baseline → new) | Plan target | Sections (min) | Total |
|---|---|---|---|---|
| L01 | 39 → 63 | 63 | opening 4.5 · uncertainty 16 · mismatch 33.5 · prediction metrics 35.5 · closing 0.5 | 90 |
| L02 | 42 → 60 | 60 | opening 1.5 · prefix codes 27.5 · entropy bounds 17.5 · typicality 16.5 · coding theorem 26.5 · closing 0.5 | 90 |
| L03 | 39 → 61 | 61 | opening 3.5 · conditional intervals 33.5 · finite bits 26.5 · LM compression 24 · closing (S35–S36) 2.5 | 90 |
| P01 | 14 → 20 | 20 | title 0.5 · finite source 13.5 · run 22.5 · wrap-up 3.5 | 40 |
| P02 | 14 → 24 | 24 | question 15.5 · solution 19 · interpretation 5.5 | 40 |
| P03 | 14 → 23 | 23 | one run 12.5 · ten runs 16 · compression 11.5 | 40 |

The folder now has 251 main pages (baseline 162). Section minutes are sums of the note pace lines. Old section totals are unchanged; in L01 the bridge's 5 minutes come from S25–S29, as planned.

Series inventory (recounted): 940 main pages = 635 lecture + 305 problem (before: 851 = 571 + 280).

## Checks (at `b89438a`; teaching unchanged since `573d829`)

- Numerical suites: `figures/l1-check-numbers.py` ALL OK; `checks/l2-check.py` exit 0 and `checks/l2-s22-bars.py` exit 0; `checks/l3-check.py` "note pace and deck IDs match meta: 61 slides"; `checks/problems-check.py` ALL CHECKS PASSED. No math assertion was weakened. `l3-check.py` reads the new standard pace format and adds asserts for numbering, elapsed time and article count. `l3-slides-meta.json` has the new IDs. `l3-figs.py` gains figure modes for the split pages. `problems-check.py` changed in comment labels only.
- `lint-deck.py`: ok on all 12 files.
- Structure: for each deck, deck IDs equal note IDs in order, IDs are unique, and the ID set equals baseline − split parents + plan outputs (+ S38–S40 for L01).
- Live `1 / N` footers: 63/60/61/20/24/23 checked, all ok. Notes at 415 px: 0 overflows on all six.
- Outlines: all 52 leaf pointers were checked. Every start is a `<div class="slide…">` line, and every range end is the closing `</div>` of the range's last slide. Root W1–W3 pointers were remapped to the same slides (L01 S06a/S16a/S20, L02 S08a/S15a/S23/S31a, L03 S08/S20a/S26). `outline-lint.py`: 0 stale/missing pointers, 7 pre-existing warnings in other folders.
- Render inspection: all 251 pages were rendered (headless Chrome print, `-r 60`) and inspected as contact sheets by an independent read-only audit, with single pages opened where a sheet was unclear. I checked package spot pages and re-opened the flagged pages myself. There is no overflow, overlap, footer collision, raw LaTeX, empty page, near-duplicate page or 4+ line plain-prose block. Tight but clean: L03 p19 and p40 (last line just above the footer caption), as in the baseline layouts. L03 p44/45 show the existing Delétang crops, which are unchanged assets with slight edge slivers.

## Deviations

1. L01 S03b title uses "Word" instead of "Token" (see above).
2. L01 S25b adds one line from the baseline S32 note: "A single sample can fall below H: no sample-wise bound". This puts the plan's "not a deterministic sample lower bound" on screen.
3. L03 proof titles read "Proof: The …" rather than "Proof — …", because lint flags an em dash in headings. L01 keeps the plan's "Proof &mdash;" form, which lints clean there.
4. The L03 note pace lines changed from "X min" to the folder's standard "Section · ≈X min · elapsed ≈Y min", and `l3-check.py` was updated to read them.
5. L02 note S28 pointed to "slide 35", meaning the S34 bound; it now reads slide 50 (S34b).
6. P03 note midterm25.tex line cites corrected against the tex: (c) line 79, (d) 81–82, (e) 84, (f) 86.

## Plan issues and notes

- **Cross-folder ID references (outside the allowed files, not changed):** `02-mutual-information/lecture04-mutual-information-note.html` lines 97, 377 and 396 cite "lecture01 S16", which is now S16a/S16b (line 344's "lecture01 S20" is still valid). `04-variational-contrastive/problems10-mi-information-density-note.html` lines 42, 305 and 324 cite "Lecture 2 S24", which is now S24a/S24b. These still point to the right content group. Retargeting them needs a release of those folders.
- No timing, scope or argument issues. No unsourced facts.
