# Lecture02 — round-1 correction work order, version4

## Changes since plan-v3
The full first review at **6208899fa6d3f8a6c8177f56134c325a8183c0f9** requests a bounded correction pass, not another rebuild. Preserve the strong incremental binary sequence, all three demos, the scoped evidence examples and the single short ending. Correct the probability/guarantee/study wording, split the overpacked S36 explanation, repair the desktop uncertainty-chart view and missing glyphs, and synchronize the records.

This version **inherits every unchanged per-ID spec, package boundary, migration decision and acceptance requirement in frozen plan-v3**. The replacements below take precedence where they differ. It is a complete work order for this revision in conjunction with review-r1; it does not authorize later lectures or shared-framework changes. E22–E25 resolve the reported plan issues and clarify sources. No new literature survey, main topic, approval gate or teaching time.

- Job/branch: `2026-12-27-trustworthy-ai-lec02-privacy`.
- Original baseline: `831222472a93aeaa8d46bee4ca6206fda6c49b3f`.
- Revision base / reviewed head: `6208899fa6d3f8a6c8177f56134c325a8183c0f9`; existing content commit `111ed9e748ef65f11e04e0490a93d9f150da8ad8`.
- State on release: in-work, round 1 of 3 completed. Next handoff is work-r2 with the exact committed head and each F-ID disposition.
- Audience/objectives/argument stay as Albert approved in C20: mixed-background graduate working students; useful aggregate patterns survive randomization, but privacy belongs to a scoped mechanism/release process, not a product label.
- **Target 58 main/paired-note entries /80 minutes** after the S36 split. Optional tech 22 currently; further readability splits remain permitted outside the core80. Counts remain targets, never a reason to shrink or pack.
- Budget unchanged: A8 + B24 + C16 + D15 + E16 + close1 =80. Demos remain three 3-minute slots inside B. S36's existing 1.5 minutes becomes two 0.75-minute teaching steps.

## Request coverage and packages
C01–C20 remain covered by plan-v3's table. This pass particularly closes C02/C03/C07/C08/C17 (clarity, accuracy and layered notes) and C18 (functional demo presentation). C09/C15/C16 retain the exact sequential and backup gates. Files remain only L02 main/note/tech, the two L02 asset/demo folders, directly affected root/course OUTLINE entries and this child record. P1–P7 ownership is unchanged; the assignments below refer to those packages. Do not reopen already good frames for taste.

## Replacement and clarified specs
1. **P2/P3, S45a/S73/S46c/S38a wording and Demo1/2 — must, E22.** A respondent chooses the truthful branch with 50% probability; a report matches the truth75% of the time. Do not say exactly half the respondents answered truthfully. Keep the expected mixing relation distinct from the observed residual. Demo2's middle box is the baseline-subtracted signal, not an identified truthful-yes count. Proposed wording is [judgment]; review-r1 F01 gives exact anchors and concrete replacements. Existing exhibits, arithmetic and timing stay.
2. **P1, S07b — must, E23.** State604 **unique memorized examples** found among 1,800 selected candidates. Keep the historical/selected-candidate/non-general-rate qualifier. Exhibit unchanged; synchronize Message/Explanation/Details.
3. **P4, S59 — must, E23.** State the scope of the fine-tuning guarantee and absence of a pretraining erasure guarantee, not impossibility of any forgetting. Exhibit and1.5-minute slot stay.
4. **P5, S60c — must, E23.** Describe a50-token prefix/50-token continuation test on about 1M sampled training examples. Remove “each split into two halves”; do not conflate those test spans with the1,024-token protected unit. Procedure source is §8/p. 5; Figure 1 remains p.6. Keep the exact/near-match qualification and the fact that this tests sampled prompts only.
5. **P3, replace main/note S36 with S36a/S36b — must; layout/title wording [judgment], E02/E03/E22.**
   - **S36a, targetp32, “Epsilon Is Not a Leak Percentage,”0.75min.** One correction of the misconception, using the toy's probability multiplier as the visual anchor. Main: epsilon is not a percentage/probability of a leak. Keep the scope label minimal; explanatory scope details already taught or belonging in notes should not become a second list. No approximate-DP definition here. Note: fast message, explain the misconception and scope, precise source links.
   - **S36b, targetp33, “Approximate DP Also Specifies Delta,”0.75min.** One separate introduction: delta is an additive allowance in the probability bound; it is not generally a leak probability. A plain-language comparison/key or equally simple exhibit is sufficient. The exact event inequality and its conditions belong in the notes and existing tech S06/S08, not a second dense definition in main. Note: define pure DP asdelta0 and retain the formal statement/interpretation for the lecturer. No analogy implying that a fraction of users is allowed to leak.
   - Acceptance: two clear teaching steps at the existing combined1.5min; no shrink/compaction; paired note IDs/titles/minutes; oldS36 mapped as a split, not reused as a third frame. Main final counts/pointers shift by one only after this location.
6. **P2, Demo3 — must.** Preserve the tested math, raw out-of-range values, seed/replay and shared generator. At classroom desktop width the live histogram must show its full axis and out-of-range tail without an undisclosed horizontal scroll. Choose a layout giving the plot enough width; do not shrink essential labels. Narrow screens may keep the explicit scroll affordance and equivalent text. Browser-check the sampled state, not just the empty panel. No need for a new page or new lesson.
7. **P3/P6, rendered symbols — must.** Replace unsupported cross/subscript glyphs identified in F07 with robust local diagram/text treatments. Do not modify `reference/` or globally substitute fonts. Preserve labels' meaning and size.
8. **P6/note S43, Gaussian condition — must, E22.** State positive c as well as the existing squared lower bound, epsilon/delta ranges and sufficient-only limitation. This corrects plan-v3/E20's omitted sign, not a demand to implement an attack or new analysis. All other technical proof content stays.
9. **P7, OUTLINE/time/map synchronization — must.** Derive sections from actual note minutes/IDs, not stale line numbers. A is S01…S14 (p1–7), B begins S21 (p8). Refresh all L02 line anchors and shifted downstream pages. Gaussian Theorem A.1 is Dwork–Roth, not “NIST A.1.” Describe the demo return behavior truthfully: opening a new tab and closing it preserves the original deck; the generic deck backlink currently loads the title. A better direct-context backlink is optional (F11), not a requirement to modify shared navigation.

## Decisions on work-r1 deviations and plan issues
- Accept the extra tech S15/S18 splits and22-frame optional supplement. They improve readability without changing the80-minute core.
- Accept `rr-plot.js` and `rr-pages.css` local helpers. E24 records exact generators, data and reproducibility; no shared script change is authorized.
- Accept replacing underbrace labels with an ordinary key. Visual inspection finds no displayed equation overflow in the reported tech pages; hidden MathML/KaTeX SVG bounds are not visible overflow. The reported compact padding is on mathematical blocks rather than prose; no finding demands reversing it.
- Accept provider-attributed “popular prompts and patterns.” E25 corrects the report's premise: Apple does mention fragments, but a less technical gloss is fine. Noise is described in the article. No new Apple claim is needed.
- Accept the NIST-supported non-quantitative audit schematic. Replace plan-v3's implication that §2.7 itself supplies a fixed-delta/statistical-confidence procedure with E25's narrower source boundary. No numeric empiricalepsilon is introduced.
- Accept both documented paper-image crops and external reading keys. Apple's displayed crop is S61b, not S61a; no recrop is required for the tiny arrow remnant. Preserve exact source/figure labels.
- TechS16a's general-q expression is already supported as an elementary derivation in E20; adding a short attribution is nonblocking F10. TechS21's PLD expansion is already in note S54c; expand or avoid the acronym on the optional frame if helpful, but no new reference search is needed.

## Final target sequence and time
All unchanged plan-v3 per-ID content obligations remain in force. This table supersedes its target page map; slides reports actual final pages after implementation.
| Target page | Block | ID | Proposed title [judgment] | Minutes | Evidence |
|---:|---|---|---|---:|---|
| 1 | A | S01 | Privacy & Differential Privacy | 0.25 | E01 |
| 2 | A | S05a | Useful Trends, Private Records | 1 | E02/E11 |
| 3 | A | S05b | The Output Is a Release | 1 | E02/E04 |
| 4 | A | S07a | A Language Model Was Tested | 1 | E04 |
| 5 | A | S07b | Training Text Reappeared | 1 | E04 |
| 6 | A | S12 | Names Are Not the Whole Identity | 1.5 | E05/E13 |
| 7 | A | S14 | Movie Ratings Linked Two Profiles | 2.25 | E05/E13 |
| 8 | B | S21 | A Guarantee Needs a Mechanism | 1 | E02/E03 |
| 9 | B | S44a | The Unknown Is a Fraction | 1 | E15 |
| 10 | B | S44b | Only Reports Leave the Respondent | 1 | E03/E15 |
| 11 | B | S45a | A 50% Chance of Truth | 1 | E03/E15 |
| 12 | B | S45b | Otherwise, Let a Coin Answer | 1 | E03/E15 |
| 13 | B | S45c | Yes Can Come from Either Truth | 2 | E03/E15 |
| 14 | B | S73 | Two Sources of Reported Yes | 1 | E15 |
| 15 | B | S74 | From p to Reported Yes | 3 | E15/E17 |
| 16 | B | S46a | The Collector Sees 70% Yes | 1 | E15 |
| 17 | B | S46b | Subtract the Random Yes Baseline | 1 | E15 |
| 18 | B | S46c | Undo the Half-Strength Signal | 1 | E15 |
| 19 | B | S46d | 90% Is an Estimate, Not Certainty | 1 | E15 |
| 20 | B | S75 | Recover p from the Reports | 3 | E15/E17 |
| 21 | B | S47a | Another Survey, Another Estimate | 1 | E16 |
| 22 | B | S76 | Larger Samples Usually Look Steadier | 3 | E16/E17 |
| 23 | B | S47b | Privacy Costs Statistical Precision | 1 | E03/E16 |
| 24 | B | S41 | Population Patterns Can Remain Visible | 1 | E02/E03 |
| 25 | C | S25 | Limit What Your Contribution Adds | 1 | E02/E03 |
| 26 | C | S26a | Choose the Protected Unit | 1 | E02/E03 |
| 27 | C | S26b | Change Just That Unit | 1 | E02/E03 |
| 28 | C | S38a | Randomized Outputs Have a Distribution | 1 | E03/E15 |
| 29 | C | S38b | Compare Distributions, Not Two Draws | 1 | E03/E15 |
| 30 | C | S33a | Epsilon Sets a Probability Bound | 1 | E02/E03 |
| 31 | C | S33b | Smaller Epsilon, a Tighter Bound | 1 | E02/E03 |
| 32 | C | S36a | Epsilon Is Not a Leak Percentage | 0.75 | E02/E03/E22 |
| 33 | C | S36b | Approximate DP Also Specifies Delta | 0.75 | E02/E03/E22 |
| 34 | C | S70 | One Record Is Not One Person | 1.5 | E02/E11 |
| 35 | C | S71 | Repeated Releases Need a Combined Budget | 2 | E03 |
| 36 | C | S37 | Reuse Private Outputs, Not Raw Data | 2 | E03 |
| 37 | C | S40 | DP Does Not Erase Prior Knowledge | 2 | E02 |
| 38 | D | S22 | Different Controls Protect Different Things | 1.5 | E02 |
| 39 | D | S72a | Central DP: The Collector Adds Noise | 1.5 | E02 |
| 40 | D | S72b | Local DP: The Device Randomizes First | 1.5 | E02/E15 |
| 41 | D | S49 | Bound One Contribution First | 1.5 | E03/E06 |
| 42 | D | S43 | Match the Noise to the Bound | 1.5 | E03 |
| 43 | D | S52 | Training Aggregates Small Updates | 1.5 | E06 |
| 44 | D | S54a | Clip Each Example’s Update | 1.5 | E06 |
| 45 | D | S54b | Noise Protects the Bounded Aggregate | 1.5 | E06 |
| 46 | D | S54c | Account for the Whole Training Run | 1.5 | E06 |
| 47 | D | S59 | Private Fine-Tuning Has a Boundary | 1.5 | E07/E09 |
| 48 | E | S60a | VaultGemma Pretrained with DP | 2 | E07 |
| 49 | E | S60b | A Sequence Is Not a Person | 1.5 | E07 |
| 50 | E | S60c | The Test Checked Model Continuations | 1.5 | E07 |
| 51 | E | S60d | No Memorization Detected in This Test | 1.5 | E07 |
| 52 | E | S56a | Utility Needs a Defined Task | 1 | E07 |
| 53 | E | S56b | VaultGemma Scored Lower on BoolQ | 1.5 | E07 |
| 54 | E | S61a | Apple Learns Aggregate Usage Trends | 2 | E08 |
| 55 | E | S61b | Synthetic Data Still Needs Privacy Protection | 1.5 | E08 |
| 56 | E | S62a | An Audit Can Challenge a Claimed Bound | 2 | E02 |
| 57 | E | S62b | An Unsuccessful Attack Is Not a Proof | 1.5 | E02 |
| 58 | Close | S69 | Useful Patterns, Limited Individual Influence | 1 | E02/E03 |

## Verification and handoff
- Implement blocking F01–F09; nonblocking F10–F11 are slides' call. Report every disposition in work-r2; do not edit frozen work-r1.
- Run the scoped structural/lint/note-parity checks, both generators and66 math tests. Render changed main/tech frames and their neighbours at final size, checking symbol glyphs and clear footer margins. Browser-test changed demo states at1280×900,768×1024 and390×844; confirm keyboard controls, invalid-input handling, out-of-range display and reset/replay still work. No claim of completing an integration-wide test merely because a worker previously ran it.
- Refresh main/note counts, IDs/titles/minutes, all directly affected outline pointers, source labels and demo instructions. Total stays80. Parent/other-lecture records remain deferred; archive unchanged.
- Commit the correction content, copy plan-v4/review-r1 and current child living records unchanged, push and return work-r2 with the exact head/content SHAs. The reviewer will recheck changed slides and neighbours, not restart the entire accepted argument.
- No parent integration, L03 work, PR, deployment, main merge, force push or branch deletion. After approval, the separate parent integration gate remains mandatory.
