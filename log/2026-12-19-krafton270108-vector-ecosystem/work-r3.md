# work-r3 — 2026-12-19-krafton270108-vector-ecosystem

## Branch and commits

- Branch `2026-12-16-krafton270108-alignment` (PR85), on top of `bc3f2c6`.
- `3531ddd`: F08–F10 in the deck and notes. Also adds an unchanged copy of review-r2.md and refreshes job.md and evidence.md. requests.md was already byte-identical, so it is unchanged.
- Review head: the commit that adds this file (SHA in the pointer). The deck and notes are unchanged from `3531ddd`.

## Dispositions

| ID | Status | What changed |
|---|---|---|
| F08 | Fixed | **S68 left card:** the second line is now "Model- and context-dependent transfer in tested settings".<br>**Note, Reading the slide:** the evidence is bounded to the tested models and contexts, and it is not a necessary-condition result. Nief finds transfer strongest with matched prompts and weaker (sometimes eliminated) when prompts do not match, with some mismatched cells above baseline (§4.1, Table 1). Cross-model transfer was not observed in Blank's tested settings, and Cloud reports the GPT-4.1/GPT-4o exception (§5.1).<br>**Note, Setup:** "transfer between different models was not observed in the tested cross-model settings (abstract, §4.2, §8)".<br>**Note, Script:** "observed when teacher and student share a base model". |
| F09 | Fixed | **S29a:** the blue line is now "Readouts add coverage, not certainty". The gray prevalence qualifier "Selected episodes, not deployment prevalence" is kept.<br>**Note, Reading the slide:** names the caveat. Readouts add coverage but are fallible evidence, not certainty; the gray line says the episodes are selected. |
| F10 | Fixed | The cites on S29b (p39), S30a (p40) and S37 (p53) are split onto two lines with `<br>` (source; then the crop or synthesis remark). This narrows each cite. Wording is unchanged, and no type or engine change was made.<br>A live probe of all 59 slides found two more cites with the same problem: S28 (p37) and S21a (p17). They got the same two-line split. S21a is a baseline slide; the change is layout only. |

## Live-navigation check (F10)

- I used a temp copy of the deck with transitions and animations disabled by injected CSS, so slides do not sit mid-fade. The copy was deleted after the check.
- Headless Chromium with the viewport at exactly 1280×720 (`innerWidth`×`innerHeight` reported 1280×720).
- The script steps through every slide by dispatching `ArrowRight` and measures the active slide's `.cite` box against the fixed `#slideNum` box.
- **Result:** 0 collisions on 59 slides. The smallest horizontal gap between a cite and the counter is 180 px (S11). On the pages in question the cites end at S29b 852 px, S30a 781 px, S37 815 px, S28 930 px and S21a 904 px. The counter starts at 1194 px.
- Live screenshots of p39, p40 and p53 at 1280×720 show the two-line cites clear of "39 / 59", "40 / 59" and "53 / 59".
- **Note on method:** when transitions were left on, a probe caught mid-transition geometry, with cites reaching 1203 px. This may be how the overlap appeared at review time. The transition-free measurements above are the stable layout.

## Mapping and count

- No splits, merges, new IDs or removed IDs. **59 slides (49 core + 10 module)**, `1 / 59`.
- Changed blocks compared with `bc3f2c6`:
  - Slides: S21a, S28, S29a, S29b, S30a, S37, S68.
  - Notes: S29a, S68.
- Every edit replaces a single line, so the OUTLINE line pointers are unchanged.
- Pacing is unchanged.

## Unsourced facts

None added. The F08 note text cites Nief §4.1/Table 1, Blank abstract/§4.2/§8 and Cloud §5.1, as named in review-r2.

## Checks

- `lint-deck.py`: ok.
- `outline-lint.py`: 0 stale pointers. The 7 warnings are in other folders.
- Note at 430px: no overflow (`docW=1185 vw=1200`).
- Entity-corruption scan: none.
- Print at `-r 60`: **59 pages**. I read pp17, 37, 38, 39, 40, 50 and 53: no overflow or collision, and the two-line cites sit clear of the footer and the content. No type was shrunk.
- Job-file copies (job.md, requests.md, evidence.md, review-r2.md) are byte-identical to the job folder.
