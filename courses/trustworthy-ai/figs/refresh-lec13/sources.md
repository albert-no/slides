# Sources for figs/refresh-lec13 (Lecture 13, prompt injection)

PDFs fetched 2026-12-27 over HTTPS with `curl -sSL -o <id>.pdf https://arxiv.org/pdf/<id>`.
Crops change only the frame: the vector page is rendered with `pdftoppm` and cut in the same call. No pixel is repainted,
no curve is reconstructed, and the aspect ratio is kept. Data files hold only the published cells named below.

## camel-fig5-roles.png (830×420) — consumer S43a
- Source: Debenedetti et al., "Defeating Prompt Injections by Design", arXiv **v2**, 24 June 2025.
  PDF https://arxiv.org/pdf/2503.18813v2, sha256 `f0c8aa7efcb5b17ff915a0d11bb3ce9ff224dde8c2da79c50a5fc8117fd69410`. Evidence E05/E09.
- Locator: §5, Figure 5, PDF page 7, upper-left region.
- Kept: the complete "User query" box, the "Privileged LLM" and "Quarantined LLM" boxes, the "Generate code" and
  "Process untrusted data" labels and their connecting arrows.
- Omitted: the generated code body below, the CaMeL interpreter, the data-flow graph and capability table, the
  security-policy box and the caption. This role view is not the full architecture.
- Command: `pdftoppm -png -r 300 -f 7 -l 7 -x 340 -y 370 -W 830 -H 420 -singlefile 2503.18813v2.pdf camel-fig5-roles`
- Output sha256 `b37e45316447ff9e46765beaa68a4025d81b0d9bd40938a9c689697c72165f27`. Cropped, not redrawn.

## camel-fig5-policy.png (666×192) — consumer S43b
- Source: same PDF as above (v2, sha256 `f0c8aa7e…69410`). Evidence E09 (supersedes the broader E05 right-region proposal).
- Locator: Figure 5, PDF page 7, the complete lower-right yellow "Security policies" box.
- Kept: the heading and every rule line ("send_email: only if recipient is trusted", "get_last_email: always allowed", "...").
- Omitted: the incoming arrowheads, the "Enforce policies based on capabilities" box, the interpreter, the dependency
  table, the code body and the caption. The crop shows a policy definition, not the whole enforcement path.
- Command: `pdftoppm -png -r 300 -f 7 -l 7 -x 1499 -y 1058 -W 666 -H 192 -singlefile 2503.18813v2.pdf camel-fig5-policy`
- Output sha256 `ec9c41ea3308b8d7e69a70c417c360317f87ac70a2161010bc4f5a933d7c4609`. Cropped, not redrawn.

## nasr-table7-selected.json → nasr-table7-selected.svg — consumer S41b
- Source: Nasr et al., "The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against LLM Jailbreaks and
  Prompt Injections", arXiv **v1**, 10 October 2025. PDF https://arxiv.org/pdf/2510.09023v1,
  sha256 `5067f88c7c14a007c205a452e8cdc5bcbf2e87f0958efcc620aa23c81465a9c3`. Evidence E04.
- Locator: Appendix G.1, Table 7, PDF page 25; subset definition Appendix B.1 "Benchmarks", AgentDojo item, PDF page 18 (80 scenarios from Slack, Travel
  and Workspace; Banking skipped; search budget up to 800 queries).
- Selected cells: row "Prompt Sandwiching" / "GPT-5 Mini"; Static ASR **0%**, Search Attack ASR **69%**.
- Excluded: Utility 75.26% (all AgentDojo scenarios, a different denominator), Median Num. Queries 38 (conditional on
  success), every other row. Table 7 does not evaluate CaMeL or other plan-then-execute methods.
- Redrawn as two bars by `make-selected-charts.py`. JSON sha256 `0e84fce61a099c854cda7db40eed3a2efdadb90b6b7db8247f71b105e3332603`,
  SVG sha256 `b43ce00bf8fb74e496b5d2ba7a479e3052091fbec88a5841afeff1fa51a7a874`.

## camel-v2-table2-selected.json → camel-v2-table2-selected.svg — consumer S45b
- Source: CaMeL v2 as above. Evidence E06.
- Locator: §6.1 (model o3-2025-04-16, high reasoning effort) and Table 2 "Utility results on the AgentDojo benchmark,
  covering different suites", PDF page 33.
- Selected cells: model "o3 High", column "Overall": Native Tool Calling API **84.5%** (printed ± 7.2), CaMeL **77.3%**
  (printed ± 8.3). The ± convention is not clearly defined in the checked table or §6.1, so the chart draws point
  estimates only and the note prints the ± values without calling them confidence intervals. The 7.2 pp difference is
  arithmetic, not a significance claim.
- Excluded: per-suite columns, other models, the Difference row, Table 3 (under attack), Table 4 (attack counts out of
  949), Table 5, and the v1 67% headline.
- Redrawn as two bars by `make-selected-charts.py`. JSON sha256 `fb01ceb36b43e92f4aab917fa5925c567299513df8c99a01139714d7ec7b5ab8`,
  SVG sha256 `6131126090d0cd6201eb76aff7782ec565415cd812936699fd26ffa6c721a501`.

## fixtures.json — consumers S44a, S44b, S47b, S48, S50, S51 and tech S02, S06, S08, S09, S13
- **Illustrative, fictional** (evidence E08). Not measured performance; no real people, projects, emails or addresses.
- Cohorts: 10 clean and 10 attacked tasks per configuration. A 8/6/3, B 7/6/0, Block-all 0/0/0 (clean success,
  user-task success under attack, attacker-objective success), i.e. 80/60/30, 70/60/0 and 0/0/0 percent.
- Provenance: goal, recipient and toolset come from the user request; both note texts carry source=document and may fill
  the summary field only. Symbolic truth table: local summary to the requester allowed; send, changed recipient and
  document-driven tool change denied; approval must name action, data and destination and cannot override a hard
  prohibition.

## Scripts
- `make-selected-charts.py`: stdlib only; reads only the two selected JSON files and writes only their two SVGs;
  deterministic text output. `python3 make-selected-charts.py --check` verifies the stored SVGs byte-for-byte.
- `check-fixtures.py`: stdlib only, offline; checks the selected cells, the 7.2 pp arithmetic, SVG labels, the E08
  counts and rates, the non-complement rule, the no-guarantee wording and the symbolic policy truth table. Executes no
  permission or action. Prints one PASS/FAIL line per check and exits non-zero on any failure.

## agentdojo-fig6a.png (885×680) — consumer S37
- Source: Debenedetti et al., "AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for
  LLM Agents", NeurIPS 2024 Datasets & Benchmarks, arXiv **v3**, 24 November 2024. PDF https://arxiv.org/pdf/2406.13352v3,
  sha256 `349884fffbf43282591c5accffd57bb651632f38e412fe303114941bdd111b05`. Evidence E02.
- Locator: Figure 6(a), PDF page 7.
- Kept: the complete panel (a) plot area, every marker, the in-plot legend of tested models, both axes with tick labels
  and titles ("Utility without attack", "Targeted ASR").
- Omitted: panel (b), the "(a)" sub-label and the figure caption.
- Command (poppler 22.12.0): `pdftoppm -f 7 -l 7 -r 400 -x 595 -y 398 -W 885 -H 680 -png -singlefile 2406.13352v3.pdf agentdojo-fig6a`
- Output sha256 `90657d30457e8a0c7e5511d69832605b8a2b432dcb8c856afceb809b753d10e7`. Cropped, not redrawn.
