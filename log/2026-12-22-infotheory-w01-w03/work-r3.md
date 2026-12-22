# work-r3 — 2026-12-22-infotheory-w01-w03 (folder 1: 01-entropy-lossless)

Answers `review-r2.md` (revise, F21–F22). No slide added or removed; slide IDs, page maps, pacing (90/40) and argument unchanged.

## Commits (after `1322fad`)

| Step | Commit |
|---|---|
| **Revision commit** (F21, F22, outline repoint) | `72fd4ef` |
| This report + review-r2 recorded + refreshed job/requests/evidence | the commit in the pointer |

Content diff: `git diff 1322fad 72fd4ef`.

## F21 — atypical-error qualifier (fixed as specified)

- L2 S33/p35 (deck line 660): "Only atypical inputs can be decoded wrongly; their total mass vanishes".
- L2 note S33 (line 547): the "which is not that block" sentence is replaced with the reviewer's three sentences. I also dropped the paragraph's opening "Every typical block is recovered exactly.", because the new text repeats it one sentence later. Displayed inclusion and error bound unchanged. The note's message line already read "Only atypical blocks can be decoded wrongly".

## F22 — citations under the live page counter (fixed)

**Cause.** The engine's entry animation (`reference/deck.css:375–376`, `fadeIn` with fill `both`) sets `transform: translateY(…)` on every direct child of the active slide. That replaces `.cite`'s own `transform: translateX(-50%)`, so in the live deck every cite starts at the slide centre (x 640) instead of being centred. Long cites then run under the fixed `#slideNum`. Print disables the animation, so PDFs show the cites centred, which is why PDF checks were clean.

**Scope found.** My live probe (below) at 1280×720, stepping through every slide with the keyboard handler and measuring after the animation, found the three pages in the finding plus others with the same cause: L1 S32/p34; L3 S33a/p35, S33b/p36; L2 S11/p13, S31/p33; P1 S08/p8; P2 S02b/p3. Several more ended within 10–40 px of the counter (e.g. P3 S09 at x 1190, counter at x 1205).

**Fix (local, no engine change).**
1. Each of the six decks' local `<style>` gets a 4-line rule (`l1-`/`l2-`/`l3-`/`q1-`/`q2-`/`q3-citeIn` keyframes; `.slide.active > .cite { animation-name: … }`). It keeps the same fade and rise and includes `translate(-50%, …)`, so the cite stays centred as the design intends. Only the six decks in this folder are touched. I applied it to all six because the same defect class was live on their pages; the reviewer's "check all affected footers" covers this. No content or layout change beyond the cite position.
2. Shortened the three named cites (detail stays in the notes):
   - L1 S31a: "Pachocki, OpenAI, 22 Nov 2026, opening chart; re-rendered (notes)".
   - L3 S27a / S27b: "Delétang et al., ICLR 2024, Fig. 1 (p. 2): steps 1–2, cropped (notes)" / "… steps 3–4, cropped (notes)". The omitted input/output rows and caption are stated in the S27a/S27b note articles.

Citation type, figures and keys unchanged; slide-number indicator unchanged.

**Result (live, after animation).** In all 162 slides of the six decks, the widest cite right edge is x 921 (two-line cites on L1 S32, L3 S33a, L2 S11, P1 S08, P2 S02b), versus the counter's left edge at x 1194–1205. That leaves about 270 px, so the reviewer's ~14 % wider fonts still fit. The three named pages: L1 S31a x 461–819; L3 S27a, S27b x 461–819.

**Shared-engine issue (not fixed here, for your decision).** The same `fadeIn` vs `.cite` transform conflict exists in `reference/deck.css` for every deck in the repo. A one-line engine fix would remove the need for local rules, but it is outside this job and the review said not to change the shared engine.

## Outline

The 4-line CSS block shifts every deck line by +4. I repointed all 51 deck pointers in the leaf `OUTLINE.md` and the three root lookup rows. I spot-checked six boundaries (P1 S01 :70, P2 S01 :76, P3 S13 :285, L1 S31a :843, L2 S40 :760, L3 S27a :543) and the root rows (L1 :528 S16, L2 :248 S08, L3 :501 S24a). Notes did not shift.

## Checks run (at `72fd4ef`)

- `lint-deck.py`, all 12 files: ok.
- `outline-lint.py`: 0 stale/missing pointers; the 7 warnings are pre-existing ambiguous basenames in other courses. The trustworthy-ai absolute path is unchanged and outside the job.
- Live footer probe on all six decks (`/workspace/extra/slides-wt/it1-tools/live-footer.sh`, untracked: Chromium 1280×720, keyboard navigation through `deck.js`, measures each `.cite` box against `#slideNum` after the animation): 0 overlaps.
- Live screenshots with the counter visible and animations finished: L1 p31, L3 p28–29, L2 p35. PDF render at -r 60: L1 p30–32, L3 p27–30, L2 p34–36. All clean, cites centred and clear of the counter.
- L2 note at 430 px: 0 overflows.
- Numerical checks: no number changed this round, so I did not re-run them. They passed at `9f18d4e`.

## Unverified (carried over)

Same as work-r2: Kraft/McMillan/Shannon citation years from the archive; Howard & Vitter via Delétang et al.; OpenAI chart colours approximated.
