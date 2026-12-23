# Review r2 — W5–W8 clarity

- Reviewed commit: **307171fe8f8d89228698ef8a5b0bd4a342272f30**, exact pushed child head; content **c72671059a06897b26bcb8d19b2c457a84791ba5**.
- Prior reviewed commit: **8f33cfaf22c1cb6c170d2cbe2ccb81389a9067a3**. Original baseline remains494dec7ca9b08d104fd11100c8145c92f6570ecd.
- Verdict: **revise — one documentation-only finding, F18**. All prior F01–F17 are closed, including optional F15 taken. Teaching/notes need no further edit in this correction order.
- Next order: **plan-v3.md**, bounded to the missed P06 proof locators in the leaf OUTLINE and required job records. C27 authorizes this further round; no escalation/approval pause is needed.

## What matters
1. **The requested teaching repairs are complete.** Proof scopes, note interpretations, table capacity and both width failures are corrected. Keep the current413-page teaching content and timing.
2. **One line of the leaf outline was missed.** Removing a P06 body line shifted its later proof locations. Section ranges were updated, but the separate P06 proof list at line118 still uses six old locators. This is a locator correction, not another slide revision.

## Request and finding coverage
The per-comment coverage in review-r1 remains in force. C03/C06 precision fixes and C24/C26 readability fixes now pass; C25 application context remains accepted. Historical questions, main proof coverage,90/40 budgets and student pauses are unchanged. C20/C21/C27 remain in progress only for F18 and the subsequent closeout/integration gates. C22 not triggered; C23 content/handoff commit update sent to Albert. Other-folder preservation claims are unchanged, not a new full review of their content.

| Findings | Result at307171f |
|---|---|
| F01 | Closed: finite conditions described as sufficient; P08 singular-law caution replaces invalid same-sign-infinity reasoning; original hint and MI proof retained. |
| F02 | Closed: main/note recap explicitly requires a≠0, with finite difference terms retained. |
| F03 | Closed: fixed-index sampling distinguished from selection; no unselected-candidate independence claim. |
| F04 | Closed: lower retained-mass meaning agrees with the inequality. |
| F05 | Closed: doubly-exponential claim conditional on good source block with δ<R−I. |
| F06 | Closed: total failure bounded using bad-source contribution, not false event containment. |
| F07 | Closed: data-obliviousness is the method's choice suited to online use, not a universal necessity. |
| F08 | Closed: signed inner products shrink toward zero in expectation. |
| F09 | Closed:4^{-b} describes upper bounds, not exact error ratios. |
| F10 | Closed: Jensen remains pointwise for same random weights; conditional unbiasedness is separate. |
| F11 | Closed: P06S06c now costs5 body elements; full table and clear unit/storage takeaway retained. |
| F12 | Closed: P07S06b now costs4; no prohibited table/equation/highlight combination. |
| F13 | Closed: shortened annotation fits its panel in live and print; full explanation stays in note. |
| F14 | Closed: split note equality retains terms and no longer scrolls at actual415 content width. |
| F15 | Taken and closed: clearer input-second-moment title synchronized in main/note. |
| F16 | Closed: parity table correctly located at S07a,p10. |
| F17 | Closed: root W5 references237/299/924 land on S06b/S08/S30 respectively. |

## F18 — Refresh the separate P06 proof-list locators
- **File:** `courses/infotheory/lectures/03-lossy-quantization/OUTLINE.md`, **line118**, the **P06** portion of “Proofs on slides (sessions)”.
- **Target file:** `courses/infotheory/lectures/03-lossy-quantization/problems06-continuous-maxent.html` at307171f.
- **Type:** unmet request (outline consistency; DS§10). **Blocking:** yes.
- **Current → required:**

| Slide IDs / pages | Current locator | Correct locator |
|---|---|---|
| S06a–S06c / pp8–10 | `:147-182` | **`:147-181`** |
| S09 / p13 | `:215` | **`:214`** |
| S14a–S14b / pp19–20 | `:279-299` | **`:278-298`** |
| S15a–S15b / pp21–22 | `:302-317` | **`:301-316`** |
| S16 / p23 | `:320` | **`:319`** |
| S17a–S17b / pp24–25 | `:330-353` | **`:329-352`** |

- **Precise instruction:** change only these six P06 locators in the proof-list line. Keep the already-correct section table, P05/P07/P08 proof entries and all teaching files unchanged. Verify starts at the named slide div and range ends at the final named slide's closing div.
- **Reason:** the P06S06c edit removed one line. The old pointers now land on headings, blanks or interior lines; being within the file's bounds is insufficient.133 of139 leaf pointer entries pass the semantic boundary check; these six do not.

## Independent recheck
- Child local/origin/GitHub REST head verified307171f. Nine reviewer record copies matched byte-for-byte before the living header update. Parent/PR86 independently remains494dec7, open/unmerged, base/main0f511326363c1080354ebb4b16b13ce89b329de5.
- Read the exact content diff and changed notes with adjacent context. No new source/scope/number/time change. All16 style blocks are byte-identical to r1; checks/figures/reference/shared scripts and other teaching unchanged. Diff is12 scoped HTML files,2 authorized outlines and records.
- Independently inspected **27 live main pages**, changed pages plus neighbours: L05pp35–37,63–65; L06pp41–43,57–59,64–66; L07pp60–62; L08pp20–22; P06pp9–11; P07pp8–10. A contact-sheet edge artifact on L06p66 was resolved against its complete individual image. No slide overflow, math errors or footer collision. L08p21 additionally inspected in print. This is not a new full413-page visual audit.
- All eight note files probed at430 viewport, naturally415 actual content width, covering413 articles: no horizontal math scrollers or KaTeX errors. L05S32b narrow screenshot visually confirms the split equation. The report's382-wide article test was not used as a substitute for this narrower367-wide article check.
- Six PDFs regenerated for changed-main decks:65/74/66/81/27/32 pages. Ordered unique main/note IDs and all per-page pace lines match r1 on all eight pairs; therefore all248 baseline-group/section/work budgets remain intact. Course28pairs remain1152=791lecture+361problem pages.
- All six numerical suites rerun/pass; generated P07 SVG intercepted in memory and byte-identical. All16HTML lints pass. Scoped outline-lint reports0 stale/missing and3 pre-existing ambiguous-basename warnings in the unchanged course outline. The separate semantic check finds F18 despite that lint result.

## Next handoff
Apply plan-v3's documentation-only fix, copy review-r2/plan-v3 and current child living files plus current parent job/evidence, then deliver exact pushed work-r3. No further HTML, note, check, figure or timing edit is authorized/needed. Verify teaching byte identity to307171f and all139 leaf boundaries. After approval, closeout remains child-log-only; parent integration requires a separate exact order. No parent/main push, new PR, force push, branch deletion or merge.
