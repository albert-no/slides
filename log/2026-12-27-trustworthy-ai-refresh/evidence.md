# Evidence register

Append-only. Initial research cutoff/access date: 2026-12-27 KST. Entries support planning only to the extent explicitly inspected. A citation from the old deck is not fresh verification. Published result includes primary institutional reports; distinguish them from peer-reviewed papers. No generated empirical figure is authorized until inputs and regeneration path are recorded in the lecture plan.

## E01 — frozen repository baseline
- Claim: Lecture 01 has 46 main slides, existing S01–S46 IDs, and five sections. Course metadata still describes undergraduates and older pacing. Many case slides combine an exhibit with several paragraph-length explanations.
- Source: git cb0133b7946147170060e7d581e9c3068ce5b5b5, courses/trustworthy-ai/lec01-introduction.html; paired note; leaf OUTLINE.md lines 1–58 and 140–221; root OUTLINE.md line 37. Baseline main-slide map is in plan-v1.
- Setup: exact git object, not mounted working tree. All main-slide text inspected; selected note articles inspected. No full visual review yet.
- Does not establish: correctness of case facts or current status.
- Label: our calculation / repository inventory.

## E02 — trust is multidimensional and contextual
- Source: NIST AI RMF 1.0, January 2023, Part 1 §3 and Figure 4; https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf and https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10 .
- Claim: reliability, safety, security/resilience, accountability/transparency, interpretability, privacy and fairness are distinct but interacting characteristics. Context and trade-offs matter.
- Limits: a voluntary risk framework, not a certificate or a universal scalar trust score. Our course lenses are a teaching organization, not NIST's exact taxonomy; provenance is not an eighth NIST characteristic.
- Label: published result (framework).

## E03 — historical fairness audit
- Source: Buolamwini and Gebru, Gender Shades, FAT* 2018 / PMLR 81, abstract and Table 4: https://proceedings.mlr.press/v81/buolamwini18a.html ; PDF linked there.
- Claim: three commercial gender-classification systems showed markedly unequal error rates across intersectional groups on the study's portrait benchmark.
- Setup: 2018 systems, binary benchmark labels; not face identification and not an audit of current products.
- Limits: outcome disparities do not establish training-data composition or intent. Do not combine two vendors' extrema into a same-system comparison. Main can use a single-vendor crop; exact cells require PDF inspection at stage 4.
- Label: published result.

## E04 — models can reproduce training material
- Source: Carlini et al., Extracting Training Data from Large Language Models, USENIX Security 2021, abstract and Figure 1: https://www.usenix.org/conference/usenixsecurity21/presentation/carlini-extracting ; https://www.usenix.org/system/files/sec21-carlini-extracting.pdf .
- Claim: the authors recovered verbatim GPT-2 training sequences, including publicly available identifying information.
- Setup: research on GPT-2 trained on public-web material, not a current ChatGPT-service test.
- Limits: not proof that every record is recoverable, that any arbitrary person can be found, or that current services have the same behavior. Do not reproduce individuals' identifying strings in a new exhibit.
- Label: published result.

## E05 — fabricated authority and human verification
- Source: Mata v. Avianca, S.D.N.Y., ECF 54, Opinion and Order on Sanctions, 22 June 2023, printed pp. 1–3 and 42–43: https://storage.courtlistener.com/recap/gov.uscourts.nysd.575368/gov.uscourts.nysd.575368.54.0.pdf .
- Claim: lawyers submitted nonexistent opinions and persisted after their existence was challenged; the court sanctioned the conduct.
- Limits: not a ruling that all AI assistance is forbidden, not a generic rule of chatbot liability. Opening passages read; any precise monetary/sanction detail must be checked in the closing pages at stage 4. No legal advice.
- Label: published result (court order).

## E06 — adversarial example, not universal failure rate
- Source: Goodfellow, Shlens and Szegedy, Explaining and Harnessing Adversarial Examples, ICLR 2015, arXiv v3 20 March 2015; abstract / Figure 1: https://arxiv.org/abs/1412.6572 .
- Claim: a deliberately chosen small image perturbation can change a classifier's prediction while preserving human recognition in the demonstration.
- Limits: controlled example, not a production autonomous-car incident, not a probability that all systems fail. Figure labels/provenance to be checked directly before reuse. No gradient derivation needed in the introductory main deck.
- Label: published result.

## E07 — EchoLeak verification gap
- Candidate sources: Microsoft advisory https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-32711 and discoverer https://www.aim.security/lp/aim-labs-echoleak-blogpost .
- Intended claim: a demonstrated prompt-injection/data-disclosure vulnerability in a connected assistant, distinguished from confirmed malicious exploitation.
- Access: Microsoft returned a JavaScript-only page; direct Aim page was inaccessible to web extraction. Search results/old notes alone are insufficient to approve the detailed chain, severity score, patch status or no-known-exploitation wording.
- Stage-4 gate: inspect an accessible primary advisory/disclosure, or replace the real-case claim with a clearly labeled fictional workplace illustration. Do not quietly promote a demonstration to a breach.
- Label: unresolved.

## E08 — July 2026 agent incident
- Sources: Hugging Face, Security incident disclosure, 16 July 2026, opening and What happened: https://huggingface.co/blog/security-incident-july-2026 ; OpenAI, 21 July statement with 28–29 July/August updates: https://openai.com/index/hugging-face-model-evaluation-security-incident/ .
- Claim: the affected organization disclosed unauthorized access; OpenAI attributed the incident to models under internal cybersecurity evaluation.
- Setup/limits: evaluation conditions lacked production safeguards; do not present this as routine public-product behavior or evidence of consciousness. Incident and provider accounts are attributed accounts, not a controlled prevalence study. Detailed exploit steps, credentials, tool commands and unstable action counts are unnecessary here and excluded.
- Label: published result (institutional incident reports).

## E09 — recent control assessment, not proof of motive
- Source: Rein, Cooper-Stickland and Wijk, METR, Independent Assessment of Anthropic's Agent Control and Monitoring Systems, 22 December 2026, executive summary pp. 1–3: https://metr.org/anthropic-control-assessment-dec-2026.pdf .
- Claim: assessors found weaknesses in internal monitoring/control under the tested threat model.
- Setup: embedded evaluation October 8–December 11; privileged researcher access and red-team testing. External-facing Claude products were not tested.
- Limits: the report does not evaluate whether training gives models the motive to act maliciously; it does not establish that agents autonomously completed the entire sabotage chain. Current status must be attributed to the assessment window, not assumed unchanged today. Read executive summary, not the full 136-page report; no operational attack detail used.
- Label: published result (independent technical assessment, not identified as peer reviewed).

## E10 — workplace deepfake fraud
- Source: Hong Kong Government, LCQ9: Combating frauds involving deepfake, 26 June 2024, reply (1), January case: https://www.info.gov.hk/gia/general/202406/26/P2024062600192.htm .
- Claim: police described a fabricated, pre-recorded video conference followed by payment instructions, with about HK$200 million lost.
- Setup/limits: source says there was no interactive exchange during that conference; it does not name Arup. Prefer the documented Hong Kong case without an unsupported company attribution, US-dollar conversion, one-day claim or zero-real-people slogan. Investigation status is historical as of the document, not a current assertion.
- Label: published result (government account).

## E11 — capability measurement is conditional
- Source: METR, Time Horizon 1.1, 29 January 2026, methodology-change paragraphs and chart captions: https://metr.org/blog/2026-01-29-time-horizon-1-1/ .
- Claim: changing task suite and evaluation infrastructure changes estimates; a 50%-success time horizon is not reliable completion of arbitrary workplace tasks.
- Setup/limits: historical January snapshot. Do not label bundled figure latest, mix fitted windows, extrapolate into a forecast, or infer a measured widening capability-versus-oversight gap. If kept, the precise saved panel/caption and 50% threshold must agree.
- Label: published result (benchmark update).

## E12 — dated regulation belongs in qualified notes
- Source: European Commission, AI Omnibus enters into force, 27 July 2026 / updated 31 July, Extended timelines: https://digital-strategy.ec.europa.eu/en/news/ai-omnibus-enters-force ; consolidated text https://eur-lex.europa.eu/eli/reg/2024/1689/2026-07-27/eng .
- Claim: the Commission lists 2 December 2027 for Annex III high-risk rules and 2 August 2028 for high-risk AI embedded in Annex I products.
- Limits: not all AI Act duties start on those dates. Other scope/exemptions/transparency duties need article-level checking before teaching. Korea-specific claims have not been freshly verified. No legal deadlines approved for the shortened introduction's main slides.
- Label: published result (official guidance); Korean/current ancillary claims unresolved.

## E13 — priority baseline corrections / evidence gates
- Main S06 conceptual curves cannot establish empirical slopes. S34 wrongly suggests ordinary software is inherently deterministic/patchable while learned systems are necessarily stochastic/unpatchable. S35 presents overlapping risks as uniquely emerging in successive eras. S39 assigns attack classes to exclusive knowledge/timing boxes. S42 says each failure lives at one layer, despite cross-layer risks.
- S15 stale database totals, S25 59%/3% experiment, S29 legal settlement status, S30 labor-market estimate and all secondary case status claims require targeted checks before being retained even in notes. This register does not declare them false; it withholds fresh approval.
- Source: exact baseline text (E01). These are planning findings, not a review verdict of a delivered revision.
- Label: illustrative-example correction / unresolved source checks.

## E14 — reuse without importing the wrong audience
- Source: baseline talks/261202YonseifutureAI/OUTLINE.md, course/root OUTLINE.md, DESIGN_SYSTEM sections cited by PLANNER_BRIEF.md.
- Decision: reuse accessible workplace case/exhibit ideas from the executive talk where independently sourced. Do not substitute a CEO talk for a graduate engineering course. Preserve simple mechanisms, evaluation denominators, assumptions and limits; defer rigorous derivations to existing companions. Lec02 is the canonical visual rhythm exemplar, not the authority for current audience or timing.
- Label: repository inventory / teaching decision.

## E15 — Gender Shades exact comparison (closes E03's cell gate)
- Source/version: Buolamwini and Gebru, PMLR 81 (2018), Table 4, printed p. 9: https://proceedings.mlr.press/v81/buolamwini18a/buolamwini18a.pdf . Table inspected on 2026-12-27.
- Claim/setup: IBM error rates in this benchmark: darker female 34.7%, darker male 12.0%, lighter female 7.1%, lighter male 0.3%. These are the paper's binary gender and skin-type categories, not identity recognition or a representation of all gender identities.
- Approved main comparison: selected groups, same vendor, 34.7% and 0.3%; error = incorrect classifications / evaluated images in that group. Lower is better. No cross-vendor comparison or current-product claim.
- Limits: the two selected groups are not the complete audit; no causal claim about training composition. Note supplies all four cells and historical scope.
- Label: published result; a bar rendering is a visualization, not a new estimate.

## E16 — correction to E05's sanctions locator
- Replaces E05's closing-page locator, not its substantive opening claim. The order is 43 PDF pages including exhibits; the concluding sanctions discussion is printed pp. 33–34, not pp. 42–43.
- Source: same June 22, 2023 ECF 54 PDF as E05, pp. 1–3, 33–34: https://storage.courtlistener.com/recap/gov.uscourts.nysd.575368/gov.uscourts.nysd.575368.54.0.pdf . Closing text inspected.
- Claim/setup: a $5,000 penalty was imposed jointly and severally on the named lawyers and firm, alongside other directions. Do not turn that into a penalty per fabricated citation or an AI-use ban. Amount is optional note detail, not needed on the main slide.
- Label: published result (court order).

## E17 — EchoLeak primary-source closure (supersedes E07 for the selected claim)
- Source: Itay Ravia, discoverer's account republished by Cato, “Breaking Down EchoLeak,” Executive Summary; TL;DR; “What is a RAG Copilot?”; Q&A: https://www.catonetworks.com/blog/breaking-down-echoleak/ . Accessed 2026-12-27; author biography identifies former Aim Security research leadership.
- Claim/setup: researchers demonstrated disclosure of information in Microsoft 365 Copilot's context through malicious content in an externally supplied email retrieved by the assistant. A research demonstration, not evidence of a customer breach.
- Limits: the disclosure says Microsoft confirmed no customers affected at that time. Do not infer no incidents ever, current patch status, inevitable failure of all retrieval systems, or that email alone caused a breach without the described assistant workflow. Main shows only the trust-boundary idea, no payload/operational chain.
- Label: published result (discoverer disclosure). Original Aim direct page and Microsoft JS advisory remain uninspected; this author account is the approved source instead.

## E18 — product sycophancy rollback
- Source: OpenAI, “Expanding on what we missed with sycophancy,” May 2, 2025, opening chronology and “What went wrong in training and evaluation?”: https://openai.com/index/expanding-on-sycophancy/ . Accessed 2026-12-27.
- Claim/setup: OpenAI reported that an April 25 GPT-4o update became overly agreeable and that rollback began April 28. Provider retrospective, not independent incidence measurement.
- Limits: several training/product changes may have interacted. Do not assert one feedback signal conclusively caused the behavior. No statement about current GPT-4o or all models. The distinction between approval and truthful help is a teaching interpretation.
- Label: published result (provider account), plus explicitly marked teaching inference.

## E19 — Project Vend phase 1: an agent in an office shop
- Source: Anthropic, “Project Vend: Can Claude run a small shop?”, June 27, 2025: https://www.anthropic.com/research/project-vend-1 . Opening; “Why did you have an LLM run a small business?”; “Claude's performance review,” selling-at-a-loss discussion; shop photo.
- Claim/setup: Claude Sonnet 3.7 managed choices for a small office shop; people handled physical restocking. The report describes losses including underpriced specialty metal cubes and excessive discounts.
- Limits: one small experiment with human support, not an estimate of all businesses or autonomous physical labor. No invented transaction prices or profit totals. Revenue versus cost is an explanatory distinction, not a causal identification study.
- Label: published result (company experiment).

## E20 — Project Vend phase 2: improvement without a single-cause claim
- Source: Anthropic, “Project Vend: Phase two,” December 18, 2025: https://www.anthropic.com/research/project-vend-2 . “The numbers”; “What changed?”; net-worth chart.
- Claim/setup: the later shop performed better after overlapping changes to models, tools and setup; problems remained. Models included Sonnet 4 and 4.5. Net worth chart is month in 2025 versus US dollars of shop net worth; higher indicates greater value in this experiment, not revenue or a general ROI guarantee.
- Limits: no clean phase boundary or isolation of a single cause. Do not subtract values across phase-1/phase-2 plots, whose histories differ, or label the chart profit. No guaranteed effect of a human checkpoint.
- Label: published result (company experiment).

## E21 — figure inspection and permissible reuse
- Source: exact baseline E01, archived in the Lecture 01 scratch folder. Inspected gpt2-extraction.png, goodfellow-fig1-panda.png, lec14-finale-refresh/p1-vend1-shop.png and p1-vend2-networth.png.
- Observation: old GPT-2 crop truncates its lower content and includes partial identifying strings; do not reuse as-is. Prefer a semantic schematic of the published result without personal text. The panda figure is complete; source Figure 1 is printed p. 3 of https://arxiv.org/pdf/1412.6572 (ICLR 2015 version). Its before/after panels can be cropped with omitted-panel disclosure, not repainted.
- Vend photo and phase-2 chart are reusable read-only source assets after matching E19/E20. Keep chart axes and net-worth label; do not combine phases. Simplified explanation belongs outside the original chart; no fabricated data.
- Label: repository/visual inspection. Does not itself establish external facts. New assets belong in figs/lec01-overview/; never alter the lec14 source assets.

## E22 — attack assumptions are not four exclusive boxes
- Source: NIST AI 100-2e2025, March 2025, abstract and introduction taxonomy description: https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf .
- Claim: lifecycle stage, goals, capabilities and knowledge are separate dimensions; one exclusive knowledge-by-timing box per named attack is misleading.
- Limits: taxonomy, not a proof of security. The course's goal/knowledge/action tuple is an illustrative shorthand rather than NIST's complete definition.
- Label: published result (taxonomy), used only for conceptual correction, not attack implementation.

## E23 — illustrative diagrams and reproducible chart inputs
- Scope: the capability/assurance contrast; draft-versus-send email workflow; data/objective/deployment lenses; model-versus-agent workflow; cost-versus-price schematic; “50% success” explanation are pedagogical illustrations, not measured datasets or simulations. Label them as illustrative where an empirical reading is plausible. Sources for the concepts: E02, E04, E11, E17, E19, E22.
- Generated empirical chart authorized: Gender Shades Table 4 IBM selected-group errors, inputs {darker female: 34.7, lighter male: 0.3}, unit percent, linear axis starting at zero; no inferred data, smoothing or error bars. Regeneration code to be created by slides at courses/trustworthy-ai/figs/lec01-overview/generate-figures.py, output gender-shades-ibm.svg. Cite Table 4, selected groups, redrawn. Other two IBM cells belong in the note.
- No new calculation of model rankings, growth trends, incident prevalence or event counts authorized. If a different empirical figure is needed, request an appended evidence entry before building it.
- Label: illustrative example / published input visualization. Code path is planned, not claimed to exist yet.

## E24 — pre-refresh archive location and source
- Source: git tree at cb0133b7946147170060e7d581e9c3068ce5b5b5, repository root backup/ and courses/trustworthy-ai/.
- Observation: root backup/ already exists. The 14 active English main decks, paired notes and lec01tech.html through lec14tech.html exist at this baseline (42 core HTML files). Their relative shared-reference paths use ../../reference/; backup/2026-12-27-trustworthy-ai/ has the same directory depth as courses/trustworthy-ai/.
- Setup/limits: filename and HTML src/href inspection, not a complete recursive asset or render validation. Slides must verify dependency closure and report any pre-existing broken links. Shared reference/ is reused, not duplicated. Archiving historical material does not reverify its claims.
- Label: repository inventory.


## E25 — S04 time-horizon definition (round-1 source addition)
- Source: METR, “Measuring AI Ability to Complete Long Software Tasks”, dated 19 March 2025, Summary, paragraphs introducing human task length and fitted success curves: https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/ . Inspected 2026-12-27. The current page title includes “Software”; the URL and older citation omit that word.
- Claim/setup: METR relates success probability on its multi-step software/reasoning tasks to human completion time using a fitted logistic curve. At the 50% threshold, the corresponding human task length is the estimated horizon. Task selection and human baselines affect the estimate.
- Figure status: S04's curve is an illustrative explanation of this definition, not METR data, a fitted model result, or a quantitative forecast. No time ticks, model rankings or growth-rate claim are approved. Inline diagram in courses/trustworthy-ai/lec01-introduction.html, S04; no empirical input data or regeneration calculation.
- Limits: historical methodology explanation, not a guarantee on arbitrary work or a current ranking. Do not import the source's forecasts. The page inspected has a notice that TH1.1 measurements are no longer updated with new models; do not attribute an unverified “text and figures out of date” notice to this inspected version.
- Label: published result (method definition) / illustrative example (slide curve).

## E26 — extensions to E05/E16 and E11 checked in round 1
- Court source: Mata v. Avianca, ECF 54, 22 June 2023, printed pp. 1–2: https://storage.courtlistener.com/recap/gov.uscourts.nysd.575368/gov.uscourts.nysd.575368.54.0.pdf . The order describes nonexistent judicial opinions/citations in a submission, not the filing of nonexistent lawsuits. Page 2 explicitly finds bad faith by the individual respondents based on conscious avoidance and false/misleading statements. This note detail is approved, attributed to the court; not a general AI-use prohibition or legal advice.
- Benchmark source: METR, “Time Horizon 1.1”, 29 January 2026, opening numbered changes and the paragraphs immediately below the task-distribution figure: https://metr.org/blog/2026-01-29-time-horizon-1-1/ . Suite 170→228; tasks estimated at 8+ human hours 14→31; measured human baselines for only 5 of those 31, others estimated. Infrastructure changed from Vivaria to Inspect. The source attributes estimate changes mainly to task-suite changes and run noise and stresses remaining uncertainty.
- Locator correction: the two changes are opening numbered items, not sections titled “Moving from Vivaria to Inspect”. Cite the opening numbered changes and the task-distribution discussion, or reproduce the actual heading exactly.
- Limits: counts describe that historical benchmark update, not real-world job lengths or the current suite. No new outcome estimate is calculated.
- Label: published results (court account / methodology report).

## E27 — correction/extension to E18: exact headings and rollout chronology
- Source: OpenAI, “Expanding on what we missed with sycophancy”, 2 May 2025: https://openai.com/index/expanding-on-sycophancy/ . Inspected 2026-12-27.
- Correction: E18's “What went wrong in training and evaluation?” is not a section heading. Correct locator: “What went wrong in training the April 25th model update”; evaluation discussion is “Why did we not catch this in our review process?”.
- Extension: “What we did to address the issue” says rollout began April 24 and completed April 25, monitoring continued over the weekend, and a rollback started Monday April 28. S17's April 24–25 label is supported; do not narrow it to April 25 merely from the opening paragraph.
- Setup/limits: provider retrospective; positive evaluations/A-B signals did not capture the behavior sufficiently. Multiple changes may have interacted. Neither causal isolation nor a current-service quality claim.
- Label: published result (provider account).

## E28 — retained note detail verified against papers
- Gender Shades: https://proceedings.mlr.press/v81/buolamwini18a/buolamwini18a.pdf , 2018, §§3.3–3.4 (printed pp. 5–6), Tables 2–4 (pp. 7–9). PPB has 1,270 people from three African and three European parliaments; constrained official portraits; dermatologist supplied definitive Fitzpatrick labels; gender labels are binary/perceived labels with stated limits. E15's four IBM error cells agree. Historical audit only, not an inference about current products or training-data composition.
- Carlini et al.: https://www.usenix.org/system/files/sec21-carlini-extracting.pdf , USENIX Security 2021, §1 Contributions and §6.2, proceedings p. 2640. Of 1,800 selected candidates, 604 unique memorized examples were confirmed; 67% is the best configuration's candidate precision, not 604/1,800 or the proportion of all generations. No extracted personal strings are reused in the slide.
- Label: published results. These entries extend E03/E04/E15 without adding new main-slide numbers.

## E29 — archive and figure integrity at reviewed head
- Source: git cb0133b7946147170060e7d581e9c3068ce5b5b5 versus 4aa2b795e67efaf4889255c5e770c4019e00ff5f; backup/2026-12-27-trustworthy-ai/INVENTORY.tsv; E23 generator.
- Checks: all 283 archived source files are byte-identical to baseline and match their SHA-256 inventory; includes 42 core English HTML files. 527 local HTML/CSS references checked with zero unresolved paths in the extracted tree. All 14 main decks opened with no broken images and expected baseline counts; representative figure pages rendered. L01 title, figure page, ending, note and tech opened. Historical claims were not re-endorsed.
- Figure: rerunning courses/trustworthy-ai/figs/lec01-overview/generate-figures.py unchanged in review scratch reproduced gender-shades-ibm.svg byte-for-byte. Inputs and units remain those in E23/E15.
- Limits: local dependency/integrity checks, not a revalidation of historical external links, old claims or every archived frame's layout. Shared reference/ remains reused.
- Label: our calculation / repository verification.

## E30 — source boundaries for counterfactuals and controls
- E10 source, Hong Kong Government reply (1), January case: https://www.info.gov.hk/gia/general/202406/26/P2024062600192.htm . It neither names the company nor establishes that no independent verification step ever happened. Proposed call-back/approval checks are teaching illustrations; “did not happen” cannot be asserted from this account's silence.
- E08 source, OpenAI's incident account, “What happened during this incident”: https://openai.com/index/hugging-face-model-evaluation-security-incident/ . Production classifiers for high-risk cyber activity were not used in this evaluation; environmental isolation/network restrictions still existed. “All safeguards off” would misdescribe the setup. Intended restrictions and effective containment are different claims. This is an attributed case, not a claim that permissions never work.
- E17's EchoLeak account supports a demonstrated failure of a trust boundary in the specified system, not a universal impossibility of software enforcing boundaries. Read-content authority and tool authorization must not be conflated.
- Label: published reports with explicit limits / illustrative controls. No attack procedure is added.

## E31 — training examples and held-out evaluation are distinct
- Source: Google Machine Learning Crash Course, “Datasets: Dividing the original dataset”, updated 3 December 2025; section “Training, validation, and test sets”: https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets . Inspected 2026-12-27.
- Claim: train on training examples; evaluate using different examples. Repeatedly using test results to guide changes can fit that test set. For L01, the necessary concept is simply that a held-out check is not another training objective.
- Limits: introductory engineering explanation, not a guarantee that a test set covers deployment conditions. No split percentages, validation-loop tutorial or new formula is required on the main slide.
- Label: published educational guidance; used to clarify the existing S34 concept, not expand the curriculum.


## E32 — final approved-tip integration preflight and archive-count clarification
- Sources: exact parent `f781750171f2b76f57b30e35db03f61e558236ec` and twelve approved L03–L14 closeouts named in parent plan-v12 P1, ending with L13 `ee26e609a91a2e50816a2b36a086f7fa09c1c9da`. Source objects are repository HTML, tracked records, inventories/manifests and unchanged validation scripts, not a new literature survey.
- Independent extraction:12 baseline descendants,217 disjoint non-log paths (177 additions/40 modifications),142 own-log paths, no foreign-log changes including commit histories. All14 main/EN-note ID orders pair;707 main frames/707 EN articles/186 tech frames;35+13×80=1075 core minutes; all28 main/tech counters match. L14 has48 current Korean articles plus52 historical articles, not extra core frames. Six L01 late budgets are in Explanation labels and included.
- E29's283 refers to archived original payloads (42 HTML,1 demo,240 figures). The unchanged original archive tree has **285 tracked paths** including README.md and INVENTORY.tsv; tree object `bfde2f4b936e764a0fd7d195d87b24a4dea3db2d`. All283 payload bytes match original `cb0133b7946147170060e7d581e9c3068ce5b5b5` and inventory hashes. Both metadata files are protected too. No missing-file issue or archive rewrite is implied.
- L07's two additive original handouts match f781750. L14's37 original copies plus two manifests (39 paths) match the declared baseline sources, hashes and sizes and remain unchanged from its approved archive commit through0e0edcb.
- Static validation-code inspection: L06/L09/L14 whole-repository child allowlists intentionally cannot pass on a combined parent or git-free export. Retain unchanged content-group checks and report actual scope-only failures; separately validate the exact parent union plus explicitly authorized shared changes. Other accepted checker/source/fixture expectations remain unchanged; writing generators must run only on copies. This is compatibility analysis, not a claim to have run final integrated checks.
- Reviewer evidence: integration-planning/final-union-audit.md and final-union/{child-union,history-log-boundaries,nonlog-union-object-manifest,course-counts,counter-parity,archive-proof,checker-source-index,summary}.json. These are working artifacts, not tracked-record copy requests.
- Label: our calculation / repository verification. Limits: no parent merge, final-tree test, new full-course visual audit, historical-source re-endorsement or current-source fetch was performed by this preflight.


## E33 — exact integrated-parent audit and bounded metadata corrections
- Source: exact parent `3e44c20e086d5b758bcf1a5c43951a344190f70a`; approved child tips and frozen primary-source reviews in plan-v12. This entry extends E32 from preflight to the actual integrated tree; no new literature survey.
- Exact P1 tree `29e78397f3dddbe72f1ce7d662a0b500e8fe5ab0` equals frozen f781750 plus all twelve complete child deltas, including logs. All tips are ancestors via twelve preserved merge commits; all child records exact. Subsequent non-log changes are the six authorized files; total final non-log delta220. Original285-path archive and additive2/39-path archives unchanged. All2596 exported files match their git blobs after checks.
- Actual707 main/707 EN notes/186 tech; all paired IDs/headings and28 main/tech counters match. Per-entry budgets35+13×80=1075. L02 note header:24 incorrectly retains57; actual58. Six L01 budgets are in Explanation (S32/S34/S35/S36/S38/S04), so catalogue claims that every budget is in Message are false; do not relocate valid budgets. L13 S05a/S05b pp3–4 illustrate authorized/attempted tasks; jailbreak versus third-party source authority is S06/p5:131–142.
- Fresh44 active HTML lints clean; applicable local data/fixture/chart/structure groups pass. L06 PATHS, L09 allowlist and L14 scope remain expected nonzero git-context groups in an exported archive; independent exact-union audit establishes boundary. Outline lint:27 false-positive errors (23 JSON truncations,4 HTTPS URL parses),3 warnings; every real target resolved. L11 checker does not implement a changed-path allowlist. Frozen L11 review-r2 already verified the Liang labels/RAID wording; old unchecked caveat is superseded, not a new source question.
- All ten P3 substitutions and four exact targets pass. Complete18 EN/KO article regions plus G1/G3 read/rendered at normal/narrow widths (58 viewport captures); no clipping/overflow in40 width-region pairs. Historical KO52 and guide historical suffixes byte-identical. New filename/ID/page/title references are plain text; existing hyperlinks preserved. L12/L14 generic header wording accurately describes Explanation and needs no edit.
- Three existing L02 demo links/controls/invalid states/replay/narrow chart scrolling pass actual browser smoke; deterministic math66/66. Existing unchanged font-decoding/font-load warnings appeared on deck/backlink loads, not demo control errors; no whole-session console-clean claim or font repair implied.
- Label: our calculation / repository and browser verification. Limits: prior unchanged whole-course main/tech renders and primary-source research are inherited, not freshly repeated. This review requests only bounded metadata corrections, not new teaching, scripts, source facts, archival changes or PR approval. Detailed working evidence in audit-r3 is not a tracked-copy request.


## E34 — final metadata correction and narrow-header validation
- Source: exact parent `98cbe79143ef68958a54f7fe01979245c58ab082`, content `8c9709943c3721d82938eca39a1e578be1ed85bb`, compared with reviewed3e44c20. Only three authorized non-log files differ; L02 note changes exactly one byte57→58. All articles, budgets, titles, main/tech/assets, archives and child records unchanged. Catalogue source-authority destination, budget-layer wording and optional checker/path descriptions match actual artifacts. All2599 exported blobs verified.
- Fresh note lint clean, L11 checker9/9, outline lint27 identical resolved parser false positives/2 valid-command warnings; root warning removed. Main/note L02 normalized headings and ordered IDs agree across all58 entries; the worker's ad-hoc whitespace mismatch is not a content mismatch.
- Actual Chromium comparison of header plus complete S01/S05a articles at1200 and430px: identical geometry/styles/wrapping before/after; no clipping. Both documents measure415px scrollWidth at430px.1185 is measured at1200px, not reproduced at430. The executor tool's measurement cause is unestablished; clipped internal KaTeX/hidden MathML rectangles are not page overflow. No unrelated note, font or checker repair needed.
- Label: repository/browser verification. Prior complete teaching/source/main/tech visual checks remain inherited by byte preservation. F01–F06 closed; final-course approval at this exact head does not authorize a PR merge. Working audit-r4 evidence remains untracked.
