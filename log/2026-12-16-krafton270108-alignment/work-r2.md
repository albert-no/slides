# work-r2 — 2026-12-16-krafton270108-alignment

## Branch and commits

- Branch `2026-12-16-krafton270108-alignment`; review-r1 was against `7b15377`.
- `2ec7aa2`, `3b6eb64`: copies of job.md and review-r1.md, refreshed living files.
- `e677fc3`: all round-2 deck, note, figure, provenance and OUTLINE changes.
- Review head: the commit that adds this file (its SHA is in the pointer). Deck and notes are
  unchanged from `e677fc3`.

## Slide map changes

- **New slide S53** "A Second Recipe: Self-Generated, Judge-Filtered" (page 9, inside M1). It was
  added for F03 and takes the first free P1 ID. The deck now has 47 slides (39 core + 8 module).
- Pages after 8 shift by +1. M1 = S14a1, S14a2, S53, S14b (pp7–10, ≈5 min). M2 = pp12–13.
  M3 = pp41–42. Core pacing is unchanged at ≈44 min; ≈54 min with all modules.
- `figs/p4-blank-fig1.png` was removed and replaced by `figs/p4-blank-fig1-redraw.svg`
  (generator `figs/src/p4-blank-fig1-redraw.py`).

## Dispositions

| Finding | Disposition |
|---|---|
| F01 | **Fixed.** `.k1-box-row/.k1-box-sub/.k1-tag/.k1-span/.k1-num` and `.k4-node` raised to 1.55rem body size. Box text is shortened so it fits. S04: five shorter rows. S11: the Preference box reads "RLHF or DPO", and two lines spell out RLHF and DPO at first use; the box sub-label moved to the note. S14a1: rebuilt as four numbered body-size rows (pretrained → midtraining A/B/C → post-training → evaluate). S44: a simpler two-card preview with one headline number each (SafePath 36.8% → 3.9%; benign DPO GPT-4o 59.13%) and one muted context line each. The miniature table is gone. S33: node text shortened at body size. S08 uses the same box-row and tag classes, so its step and band text is now body-size too; it fits unchanged (p5). |
| F02 | **Fixed with a disclosed redraw.** At slide width, no crop of Figure 1 brings its labels near body size: the panels are tall, and the height budget caps them. S34a now gives a full-width three-panel simplified redraw (A teacher shift v_teacher, B student shift v_student, C aligned arrows), with labels at 22–24px. The original panel D is the result line under the figure. The bullet column is removed. The steering-vector definition and the model/scope qualifier stay on the slide, so M3 still works without M2. The Figures 3–4 intervention evidence is a separate qualified line (">50% (student) to nearly all (teacher)"). Checked against §3.2–3.3. Cite: "Figure 1 (simplified redraw); tests in Figures 3–4". No split and no new ID. PROVENANCE-P4 and the note record the redraw. |
| F03 | **Fixed.** New S53 explains Zhao's pipeline before the result: prompts with safe/unsafe label and reference answer → base-generated structured document → reasoning trace → Qwen3-32B judge filter → joint midtraining (≈200M tokens), then SFT. Source: §3.1–3.3 and Figure 2, checked in the PDF. S14b now says "self-generated safety mid-training". It adds "Not head-to-head with OpenAI: different models, data, post-training, metrics." on the slide, next to the kept benchmark-overlap caveat. The note does the same. |
| F04 | **Fixed.** S29 is rebuilt as four labelled body-size channels: Earlier reasoning, Action + narration, Final reply, Activation readouts. The cleanup quote is under action narration; the omission is under final reply. The readouts are marked "suggestive, not ground truth", and natural-language autoencoder is spelled out. Takeaway: "Chain-of-thought (CoT) did not explain the deletion or abandoned disclosure plan." The selected-case and black-box-monitor qualifier is kept. Each quote's channel was checked against the report (turn-44 excerpt; earlier reasoning). The note's message, reading, script and evidence match. |
| F05 | **Fixed.** The chips are literal `\n` and ASCII `'s`, and all eight render (checked on p17). The key line is "The paper's safety primer: 8 tokens, after <think>". The bullet reads "8 = primer length, not a parameter count". The cite now points to the pinned training string (SAFEPATH @794ed9b, `train/sft_ours.py` L56–90), not a personal check. The note separates the paper's primer-only description from the code's assistant-marker collator boundary (L164–171) and makes no exact-eight-positions claim. |
| F06 | **Fixed.** p19 reads "R-8B PAIR: 26.3% remains"; p24 reads "R-8B PAIR 26.3% left". |
| F07 | **Fixed.** "Qi et al.: aligned/base prediction differences peak near the reply's start." The note uses "those conditions were not tested in this study". |
| F08 | **Fixed.** Slide line as specified. The note script now says the effect persists across tested wordings (57.6–60.1% single wordings, 68.4% with ten), and that non-refusal rejection is much weaker. Numbers are from the existing generator (Table 1). There is no invariance claim. |
| F09 | **Fixed by restoring SE bars.** The generator draws `sqrt(p(1-p)/100)` whiskers (App. D.4) on both bar series from the unchanged fractions. The key shows "bars: standard error, n = 100", and the cite adds "SE bars per App. D.4". PROVENANCE-P1 and the note agree. |
| F10 | **Taken.** Note S14a1: "Each midtrained arm uses 230k documents…; the baseline skips midtraining." SafePath locators: §4 instead of §4.1, App. B.1 for SafePath settings and App. B.2 for baselines. Applied in notes S45/S21b/S22a/S48 and the main cites S45 and S48. S21b's main cite (§3, App. B.1) was already correct. |
| F11 | **Taken.** S13 note displays now break at mathematical boundaries (aligned Δ definition; margin m defined, then the loss). Type is unchanged. At a 430px viewport no display math overflows. |

## Shared surfaces

- `1 / 47`; note headings renumbered 1–47; note pacing table and module list updated.
- Leaf OUTLINE: 47 slides, line ranges, S53 in the 01 row and the M1 row, module pages and times, pacing. Root OUTLINE: slide count and line pointers.
- The old `k4-flow/k4-step/...` CSS from the round-1 S29 grid is unused but left in the `k4-` block. It has no effect on rendering.

## Checks

- `lint-deck.py`: ok. `outline-lint.py`: 0 stale pointers (krafton OUTLINE ok).
- `find-wordy.py`: remaining flags are plot keys and the S34a test qualifier, all bounded exceptions under §1. They render on one or two lines.
- `find-dense.py`: flags only on diagram slides, from word counts inside SVG/box markup. No overflow in the render.
- Note at 430px: no overflowing display, table or pre.
- Render at `-r 60`: the full deck was rendered. Changed slides and their neighbours were read: pp4–14, 16–17, 19, 23–24, 33, 36–37, 40–44. The first render found three defects, all fixed and re-rendered clean:
  - S18 key wrapped into the cite. The key is shortened; no type change.
  - S48 cite and S29 readout row had duplicated text from a bad replacement. Both lines were rewritten and checked for any other entity corruption: none.
- Module removal: S15, S44, S19 and S36 contain no midtraining, steering or direction terms. The transitions S11→S15 (no M1), S15→S44 (no M2) and S33→S36 (no M3) read without the module content.

## Questions for slides-review

- None blocking. S53 adds one M1 slide (≈1 min of module time, core unchanged). If you would rather keep M1 at three slides, S14a2 could move to the note. I did not do this because it carries the OpenAI result.
