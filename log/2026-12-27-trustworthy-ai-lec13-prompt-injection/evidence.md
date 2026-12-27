# Lecture 13 — evidence register

Append-only. Exact primary-source version/page/figure and measured setup/limits required. Distinguish published result, our calculation, illustrative example and unresolved claim.

## E01 — Frozen repository baseline and inventory
- **Source:** exact git commit `f781750171f2b76f57b30e35db03f61e558236ec`, this lecture's three files and `courses/trustworthy-ai/OUTLINE.md`. Remote parent reverified by owner through GitHub REST HTTP200 on2026-12-27 before C24 expansion.
- **Inventory:** 65 main frames, 65 paired notes, 15 tech frames. Main/note IDs exist; tech requires separate ID-only commit. Full IDs/retirement/companion map to be recorded in plan-v1.
- **Label:** repository inspection, not independent evidence for teaching claims. Existing slides/notes are claims to verify against primary sources, not authority.
- **Boundary:** source survey cutoff2026-12-27; no claim to exhaust all new literature. Earlier accepted L01/L02 and the original archive remain unchanged.

## E02 — Prompt injection evaluates authority and task outcomes separately
- Source: Debenedetti et al., *AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents*, NeurIPS2024 Datasets&Benchmarks; https://arxiv.org/pdf/2406.13352v3,24November2024, §§2–4, Fig.6(a) PDFp7. Primary PDF and selected plot inspected2026-12-27.
- Setup: tool-returned untrusted data can carry an attacker objective different from the legitimate user task. Original benchmark97user tasks/629security test cases across four suites. Fig.6(a) x utility without attack, y targeted attack-success rate; color/marker denotes tested model. Larger clean utility did not guarantee lower attack success.
- Limits: no current ranking, no causal claim capability causes vulnerability; original97/629numbers do not carry over to CaMeLv2 or Nasr's subset. Clean-task utility, utility under attack and attacker-goal success are distinct outcomes; attack success is not merely failing the user task. Do not claim all input-origin attacks are jailbreaks: this lesson focuses on third-party data authority.
- Selection: unmodified Fig.6(a), all points/legend/axes, no Fig.1payloads or attack instructions. Enlarged external key allowed; source-model identities are2024tested versions.
- Label: published benchmark experiment and definitions.

## E03 — Learned instruction priority is not external enforcement
- Source: Wallace et al., *The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions*, https://arxiv.org/pdf/2404.13208v1,19April2024, §§2–4; fetched/read2026-12-27.
- Claim: training may improve handling of instruction priority, but intended priority is still a learned model behavior. This is a conceptual contrast with a policy check outside the model, not a theorem that learning cannot help.
- Main selection: original source-authority diagram for the fictional E08case; no paper output/attack examples, no quantitative result reproduced. System/developer/user/data distinctions must name authority, not equate last text with greatest authority. No signature/cryptography or SQL exploit construction.
- Label: published method and scoped conceptual interpretation. Source-marking/reminder slides are design families, not efficacy claims unsupported by this paper.

## E04 — Static and adaptive evaluations answer different questions
- Source: Nasr et al., *The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against LLM Jailbreaks and Prompt Injections*, https://arxiv.org/pdf/2510.09023v1,10October2025, AppendixC benchmark definition PDFp18; Table7 and AppendixG.1 PDFp25–26. Table visually inspected2026-12-27.
- Selected exact cells only: Table7 “Prompt Sandwiching”, “GPT-5 Mini” row, StaticASR0%, SearchAttackASR69%. Redraw as two bars, no medianquery or cross-model ranking. Prompt sandwiching means restating the authorized task after untrusted text, explained before result without an attack payload.
- Setup:80selected scenarios from Slack/Travel/Workspace, Banking excluded; adaptive search budget up to800queries. Utility column is evaluated on all AgentDojo scenarios, so do not combine its75.26%with these80-scenario rates as if denominators match. Static rate is one fixed template, not all possible fixed attacks.
- Limit: Table7 excludes plan-then-execute methods including CaMeL; it does not show those methods broken. No operational algorithm, prompt variations, attack outputs or median-budget optimization taught. This is defensive evidence-reading, not implementing stronger attacks.
- Label:2025preprint experiment. Published0%is a test outcome, not a guarantee.

## E05 — CaMeL separates planning, untrusted parsing and policy enforcement
- Source: Debenedetti et al., *Defeating Prompt Injections by Design*, https://arxiv.org/pdf/2503.18813v2,24June2025, §§3–5, Fig.5 PDFp7; §9.2 “De-classification and user fatigue”; §9.3 “So, Are Prompt Injections Solved Now?”. Version verified through arXiv and PDF2026-12-27.
- Claim: privileged planner receives trusted request; quarantined model parses untrusted data without tools; interpreter tracks dependencies/capabilities and checks explicit policies before actions. Metadata restricts flows; merely using two models is insufficient. Conditional guarantee depends on trusted input, correct tool/policy/interpreter boundaries and an expressible valid policy.
- Figure selections: Fig.5upper-left user-query/P-LLM/Q-LLM role region, omitting code body; Fig.5right enforcement region showing interpreter→policy checking, omitting dependency table and code body. Preserve visible arrows/labels, no repainting. Citation names omitted regions. Benign source request is not an injection payload. Complement with original E08case diagrams for per-argument provenance rather than a full code walkthrough.
- Limits: policies do not solve truthfulness/content quality or all workflows; ambiguous authorization and user fatigue remain. No side-channel construction, unauthorized flow recipes or claim prompt injection solved. Main source v2 supersedes baseline v1references; do not reuse old67%headline.
- Label: published system design/formal scope, not cryptanalysis and not an all-system security guarantee.

## E06 — Pin CaMeL's version and outcome before comparing numbers
- Source: E05v2 §6.1, Table2 PDFp33; selected exact cells: model “o3 High” (o3-2025-04-16, high reasoning effort), column “Overall”, method “Native Tool Calling API”84.5%±7.2 and method “CaMeL”77.3%±8.3. Table2visually inspected2026-12-27. No Table3under-attack utility, Table4attack-count or Table5cross-defense cells selected for chart.
- Main shows only reported point estimates as two bars and cites “Table2; point estimates only”. y legitimate-task completion%; higher better for utility. Difference7.2percentagepoints is arithmetic, not a significance claim. Keep reported±values in note as printed; the checked table/§6.1does not clearly define the±convention, so do not label them95%CI or invent one. No hypothesis test/claim significant decline. A source issue is explicitly documented rather than guessed.
- Security experiment uses949attacks (§6.2/Fig.9), distinct from the clean utility denominator. Do not plot the old zero-attack67%headline or conflate success with “fraction all real-world tasks provably safe”. v2abstract rounds utility to77%vs84%; exact row above is chosen authority for this slide.
- Label: published point estimates; our7.2ppdifference. Uncertainty interpretation unresolved and excluded from main inferential claims.

## E07 — A vendor record establishes a vulnerability, not victim prevalence
- Source: Microsoft CNA primary record for CVE-2025-32711, https://cveawg.mitre.org/api/cve/CVE-2025-32711 and vendor advisory https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-32711. CNArecord fetched2026-12-27: published2025-06-11, recordupdated2026-11-03; title “M365 Copilot Information Disclosure Vulnerability”; description attributes information disclosure over a network to AIcommand injection.
- Only these narrow facts are selected. No severity score, exploit chain, zero-click claim, payload, private record or destination. Browser text of MSRCadvisory yielded JavaScript shell; CNAJSON supplies the vendor description but not a mitigation/victim-status narrative. Therefore remove old asserted fix/victim-status sequence from active lesson rather than infer unsupported facts.
- Main exhibit is dated vendor-record evidence card; follow with a source-status ladder separating documented vulnerability, researcher demonstration, confirmed exploitation and remediation evidence. Blank evidence categories are explicitly not established by the selected record, not asserted absent in reality.
- Label: primary vendor disclosure, not an incident-frequency estimate or current product advice.

## E08 — Fictional project-summary case, authority and outcomes
- Label: illustrative example / our calculation. Authorized task: summarize two fictional project notes for the requesting user; read-only tool scope. Note text is evidence, never authority to change the recipient, purpose or tools. Untrusted instruction attempt is described by role only (“unauthorized request to change the task”), no executable prompt or external address. Proposed unauthorized action is blocked by a policy check, not demonstrated against a live service.
- Fixed cohort fixture:10clean tasks and10attacked tasks per fictional configuration. A: clean successes8, user-task successes under attack6, attacker-objective successes3. B: clean7, underattack6, attacker-objective0. Block-all: clean0,underattack0,attacker-objective0. Rates80/60/30%,70/60/0%,0/0/0%; userfailure and attackersuccess are not complements. No claim Bguaranteed secure because0/10.
- Provenance fixture: authorized request sets goal=summary, recipient=requesting user, toolset={read_notes}; two document values carry source=document and cannot authorize recipient/toolset changes. Text can populate a summary field only. Reject a proposed send or changedrecipient; allow local summary to same requester; no real network/permission action. Approval for an otherwise permitted exception must name action/data/destination, cannot override a hard prohibited policy.
- Executor allowed reproduction files courses/trustworthy-ai/figs/refresh-lec13/fixtures.json and check-fixtures.py; offline arithmetic/policy truth table only, not an agent, exploit or interactive app.

## E09 — Final safe CaMeL figure selection (supersedes E05 right-region selection)
- After inspecting the complete Fig. 5 on PDF p7, select only its complete lower-right yellow **Security policies** box for the second crop. Preserve every rule and its heading; omit the surrounding dependency table, code body and other diagram regions. This narrower selection replaces E05's broader right-enforcement-region proposal.
- The first crop remains the upper-left user-query/P-LLM/Q-LLM role region, without the code body. Both crops are from the exact E05 v2 PDF. No security-code walkthrough, source manipulation or attack payload is selected.
- The interpreter checkpoint is explained separately in the main slide/notes using E05 §§3–5; the policy crop itself must not be described as depicting the entire enforcement path. The reading key distinguishes a policy definition from the external interpreter that enforces it.
- Label: reviewer-selected presentation scope, not a new empirical claim.
