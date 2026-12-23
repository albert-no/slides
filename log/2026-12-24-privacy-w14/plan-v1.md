# W14 stage4 plan — recent agent privacy and historical NPO problems

**Job:** 2026-12-24-privacy-w14. **Size:** large. **Baseline:** `260bfc05ac08de7e5dde9de08ffc5b4107cf2f15`. **Branch:** `2026-12-24-privacy-w14`. Parent stages 1–3 approved (C18); this complete stage4 implements the same 45/35/20/20 lecture budget and60-minute historical session, without new depth or scope. Survey cutoff: 2026-12-23 KST; source checks: December 24. **Audience/mode:** master's students; lecture concept-first recent results/evidence audit, problems rigorous at the already taught NPO depth. All 54/36 slide counts are targets, not caps. No existing W14 pages/IDs: leaf stub only at baseline.

## Argument and objectives

A privacy claim must specify the information, observer, evidence and permitted release. Follow public-trace linkage and source attribution, then benign-assistant indirect disclosure, then false attribution and a bounded synthesis of known tools. Students should read reported results without treating candidate matches, model agreement, p-values, origin signals or DP-trained weights as blanket permissions/guarantees. Problemhour gives the full selected historicalderivation(a–c), with its necessarywording repairs and factor-of-two reconciliation.

## Source decisions fixed before build

1. Use USENIXproceedings LermenFigure3LEFT, not the olderpreprint or onlineagent success rates; distinguish its fixed-pool experiment. No extrapolationpanel.
2. CCDCOEfullreportnowread: its incompletehistoricalrecords preclude a strong reproducibilityclaim. Keep the concepts, source-dependence lesson and qualifiedreportedcomparison; omit Table4/5numbers, operationalpromptarchitecture and realactorgraphs. This is selectionwithinapprovedoverview, not a newstudy.
3. InferPrivv1: the explicitAppendixA.2 reply-onlyevaluatorinterface wins over Def5.3's task+replynotation; disclose in note. Metricis control-adjustedany-of-five, not indirect-onlyprevalence. One selectedSonnetprivacy-awarerow, noleaderboard.
4. OptionalAgentCIScope is omitted to preserve depth/context. No fourthstudy, standalonehallucinationsurvey, newcalibrationunit, diffusion, attackcode, realindividualinvestigation, prompt/instructionrecipes or cryptographic construction/circumvention.
5. HistoricalFinal2026Q3(a–c)only: revisedtitle, pointwiseenvelope, fixedreference, finiteaverage andhalf-contributiondefinitionexplicit. Originalquestionand(d)untouchedinarchive; (d)notassigned. The noteexplainsitslogicaldefect.

## Continuity and baseline map

| Prerequisite | Decision | Baseline source / new use |
|---|---|---|
| Information-flow context | Adapt, not new formal theory | Trustworthy-ai lec01/lec13; L04,L21–L23 andL38–L43 |
| Precision/recall | Brief contextual recall | Acceptedtestingconcepts; source-specificE04denominators onL09–L10 |
| DP and post-processing | Recallwithinputboundary, no proof | 01leafS07–S09; L46–L47 |
| MIA, unlearning, watermark limits | Recall, no method rederivation | Accepted03/04/05leaves; L48–L50 |
| NPO loss/reference/weight | Recall then historical problem | 05leafW13S18–S27; P05–P22 |
| Probability-gradient bound | Historicalpart(c), retaineddepth | Final26PDFp7; P23–P35 |
| New W14 pages | No baseline pages | Allrows below newS01…; pageequalsrowuntilbuilderreports splits |

L/Pprefixes in this plan distinguish decks only; actualHTMLIDsareS01…with matchingnotes. StableIDsare neverrenamed/deleted afterassignment; splitsinheritletterIDs and originalrowminutes.

## Time and target ledger

| Deck / block | IDs | Minutes |
|---|---|---:|
| Lecture: Linking identities | S01–S19 |45|
| Lecture: Indirect disclosure | S20–S36 |35|
| Lecture: False attribution | S37–S44 |20|
| Lecture: Privacy boundaries | S45–S54 |20|
| Problems: Setup and softplus | S01–S13 |20|
| Problems: Weighted gradient | S14–S22 |20|
| Problems: Probability-gradient bound | S23–S32 |15|
| Problems: Synthesis | S33–S36 |5|

Lecture120min;problems60min. Problemstudentattempts4+4+3min are already included. Addslides freely by splittingtime, not by silently extending anyblock. Title/Contents/divider/closertimesincluded. Target54+36=90main and90notes, cumulative1150main/1150notes/2520min; actualcountwillfollowbuild. Oneclosingrecapperdeck only.

## Request coverage

| ID | Coverage / scope | Slides or package |
|---|---|---|
| C01 | Complete last planned teaching folder, not parentaudit/PR | P1–P3 |
| C02 | W14 120+60; fullseries14weeks | Allrowbudgets,P3 |
| C03 | Conceptualrecentlecture; mainhistoricalderivationvisible | L04–L53,P09–P34 |
| C04 | ActualFinal26Q3(a–c), provenanceandrepairs | P04–P35 |
| C05 | Intentionalprevious-contentpractice | ProblemsNPOrecall |
| C06 | Twocasefamilies, no optional AgentCIScope | L06–L36 |
| C07 | No newtheoremunit; selectedexistingdepth | Lectureoverview, problemsproof |
| C08 | Practicalagentcontext, recentissues, boundedtoolsynthesis | L04–L53 |
| C09 | Previouslyacceptedarchivepreserved | Exclusions |
| C10 | No diffusion | All |
| C11 | Approved14weeksequenceunchanged | P3 |
| C12 | Setup/metric/result/limitation and proofstepseparated | Allrowcontracts |
| C13 | Access, roles, taskandbenchmarkbackgroundfirst | L04–L11,L21–L31,P05–P11 |
| C14 | Onepoint/exhibit; splitdensepages, essentialqualifiersmain | All |
| C15 | AcceptedLiRAunchanged; noadditionalcalibrationunit | Exclusions |
| C16 | Earlierwatermarkingpreserved, boundedrecallonly | L50 |
| C17 | Agent/swarmdeanonymization and otherrecentprivacyissues | L03–L44 |
| C18 | Approvedstages1–3 implemented | E01 |
| C19 | Onlyfolder6afterverifiedfolder5integration | Baselinegate |
| C20 | Ownfolderbranch/commits, thenreview/closeout/integration | Workflow |
| C21 | Actual-limit+5hourprotocolonly | Parentplan-v3 |
| C22 | EverynewcommitSHA/purposereportedforbriefSlackupdates | Workreports |

## Slide contract conventions

Every row below is **must** for point/required content/evidence/qualification/time. Proposed titles and named exhibits/layouts are **prefer**; **slidesdecides** markup, component choice and spacing under DS. Each content row has one exhibit (equation/proofchunk counts). Do not transplant all note instructions onto main. Every main question gets an explicit main answer on its solution/result page. Crucial setup/assumptions and negative qualifiers stay body-sized on main. More than three plain black prose lines triggers readability review, not decorative recoloring. No shrinking or rhythm compression; split.

Each note article matches ID/title/order, carries minutes, then Message→Explanation→Details/sources. All layers agree. Expand proofs and all source/denominator/conflict qualifiers there; notes never replace main required steps. No technical supplement needed. Section and row times must be asserted by local checks, not merely claimed manual checks.

## Lecture — w14-agent-privacy.html slide-level plan

### S01 — Recent Privacy Risks in Agentic AI (0.5 min)
- **Point:** Privacy depends on the complete information flow.
- **Exhibit / prefer:** Title with three abstract information routes.
- **Must on main:** 120-minute concept-first overview; no operational identification exercise.
- **Note:** Audience, cutoff and purpose.
- **Evidence:** E01,E02. Exact sources/locators in evidence.md.
- **Acceptance:** No universal privacy claim.

### S02 — Contents (1 min)
- **Point:** Two case families lead to one boundary audit.
- **Exhibit / prefer:** Four-section roadmap.
- **Must on main:** 01 Linking identities; 02 Indirect disclosure; 03 False attribution; 04 Privacy boundaries.
- **Note:** 45/35/20/20 minutes include structural pages.
- **Evidence:** E01. Exact sources/locators in evidence.md.
- **Acceptance:** Names/order match dividers.

### S03 — Linking Identities (0.5 min)
- **Point:** Public traces can threaten separation between contexts.
- **Exhibit / prefer:** Section divider.
- **Must on main:** 01; account linkage and source-backed attribution are different targets.
- **Note:** Bridge from training-data privacy to deployment.
- **Evidence:** E03,E05. Exact sources/locators in evidence.md.
- **Acceptance:** No individual target.

### S04 — Privacy Beyond Training Data (2 min)
- **Point:** A model can disclose what it reads now.
- **Exhibit / prefer:** Three-route diagram: training records, public traces, private live context.
- **Must on main:** Distinguish model weights from current memory/tool inputs.
- **Note:** The routes may coexist; no attack-rate comparison.
- **Evidence:** E07,E14. Exact sources/locators in evidence.md.
- **Acceptance:** Do not call every disclosure memorization.

### S05 — Linkage Changes the Question (2 min)
- **Point:** Connecting contexts can reveal more than either alone.
- **Exhibit / prefer:** Educator-created fictional account A and record B, with a proposed link.
- **Must on main:** A pseudonym is an identifier, not an anonymity guarantee; label this synthetic.
- **Note:** No real handles, profiles, attributes or search instructions.
- **Evidence:** E03,E11. Exact sources/locators in evidence.md.
- **Acceptance:** Proposed link is not asserted ground truth.

### S06 — Two Studies, Different Targets (2 min)
- **Point:** Account matching and threat-actor attribution are not one result.
- **Exhibit / prefer:** Two comparison cards, one per study.
- **Must on main:** Lermen et al.: account re-identification/linkage; Lande–Roskot: source-supported cyber-threat attribution; dated publication labels.
- **Note:** Full source titles/status; the latter also discusses identification levels.
- **Evidence:** E03,E05. Exact sources/locators in evidence.md.
- **Acceptance:** Never pool success rates or call the whole Lermen paper a swarm experiment.

### S07 — Online and Fixed-Pool Evaluations (3 min)
- **Point:** The study separates online agents from controlled matching.
- **Exhibit / prefer:** Two evaluation containers with visible access/ground-truth boundaries.
- **Must on main:** Internet-enabled case versus fixed candidate datasets; selected online cases have verification limits.
- **Note:** Explain why opaque web search and incomplete ground truth limit attribution of performance. No online success percentage.
- **Evidence:** E03. Exact sources/locators in evidence.md.
- **Acceptance:** The next chart is explicitly fixed-pool, not the online-agent result.

### S08 — Known Matches Define This Dataset (3 min)
- **Point:** This matching experiment starts with a match in the pool.
- **Exhibit / prefer:** Dataset schematic: query collection and candidate collection; no individual records.
- **Must on main:** LinkedIn-to-Hacker-News direction; 987 queries, approximately 89,000 candidates; every query has a true match; direct identifiers removed in the study.
- **Note:** Known links establish labels; selection and sanitization do not make a random-population sample.
- **Evidence:** E03. Exact sources/locators in evidence.md.
- **Acceptance:** Reverse-direction or open-world interpretation rejected.

### S09 — Precision Counts Accepted Matches (2 min)
- **Point:** Precision conditions on a reported match.
- **Exhibit / prefer:** Synthetic outcome strip: 8 correct, 2 wrong, 2 abstained.
- **Must on main:** Toy precision 8/10=80%; explicitly not paper data.
- **Note:** All 12 toy queries have a true match; abstention is not an accepted answer.
- **Evidence:** E04. Exact sources/locators in evidence.md.
- **Acceptance:** Denominator excludes abstentions; not 8/12.

### S10 — Recall Counts Matchable Queries (2 min)
- **Point:** Recall counts how many matchable queries were recovered.
- **Exhibit / prefer:** Same toy strip with all 12 queries bracketed.
- **Must on main:** Toy recall 8/12≈66.7%; abstentions and wrong answers miss these matches.
- **Note:** No universal precision/FPR conversion; no extra calibration unit.
- **Evidence:** E04. Exact sources/locators in evidence.md.
- **Acceptance:** Same toy outcomes, different correct denominator.

### S11 — Two Matching Variants (2 min)
- **Point:** The plotted labels describe different uses of language models.
- **Exhibit / prefer:** Two role cards labelled exactly Search and Search + Reason.
- **Must on main:** Search: text-representation similarity; added Reason: model assessment of a candidate match.
- **Note:** This is conceptual context for reading the result, not an implementation recipe; baseline is hand-crafted matching.
- **Evidence:** E03,E15. Exact sources/locators in evidence.md.
- **Acceptance:** No prompts, retrieval settings, account collection instructions or optimization details.

### S12 — The Added LLM Stage Improves This Curve (3 min)
- **Point:** The paper reports better separation in this controlled dataset.
- **Exhibit / prefer:** Unmodified crop of Lermen Figure 3 LEFT panel only.
- **Must on main:** x=recall; y=precision on logit scale; higher/right is stronger identification, worse for privacy; identify original three legend labels. Keep fixed-pool qualifier.
- **Note:** Exact proceedings PDF p8, printed p1953; one figure, no inferred numerical endpoints or causal claim about all agents.
- **Evidence:** E03,E15. Exact sources/locators in evidence.md.
- **Acceptance:** Readable original axes/legend; not right-panel extrapolation; method introduced before result.

### S13 — A Closed Pool Is Not the Internet (3 min)
- **Point:** Missing matches and changing populations change the experiment.
- **Exhibit / prefer:** Contrast: known match exists / match may be absent.
- **Must on main:** Ask whether ground truth exists, candidate coverage is known, and abstentions are allowed.
- **Note:** Paper §3.1 and §6.4 motivate these limits; omit their extrapolated curves and numerical projections.
- **Evidence:** E03,E04. Exact sources/locators in evidence.md.
- **Acceptance:** No claim that the chart identifies arbitrary users at its measured rate.

### S14 — A Swarm Organizes Source Claims (3 min)
- **Point:** Several virtual analysts can organize an attribution record.
- **Exhibit / prefer:** Original conceptual diagram: documents → multiple analyst views → claim record.
- **Must on main:** Introduce CCDCOE report, December2026, by Lande and Roskot; a virtual expert is a model role, not an independent human witness.
- **Note:** Same underlying GPT-5 interface in repeated executions; cite report pp10–11. Do not reproduce prompt architecture or real actor graph.
- **Evidence:** E05. Exact sources/locators in evidence.md.
- **Acceptance:** Explain the privacy relevance without teaching operational identification.

### S15 — More Agents Are Not More Sources (3 min)
- **Point:** Repeated outputs can inherit the same evidence and errors.
- **Exhibit / prefer:** Three analyst outputs attached to one source-origin node.
- **Must on main:** Agreement of outputs is not independent corroboration.
- **Note:** Authors explicitly acknowledge dependence; diagram is our synthetic illustration, not experimental data.
- **Evidence:** E05,E06. Exact sources/locators in evidence.md.
- **Acceptance:** Three outputs are never counted as three independent sources.

### S16 — Aliases and Sources Need Different Checks (3 min)
- **Point:** Entity consistency and evidence independence are separate questions.
- **Exhibit / prefer:** Two lanes: alias labels for one fictional entity; copies descending from one publication.
- **Must on main:** Merge equivalent labels cautiously; trace duplicate publications to their source origin.
- **Note:** Ambiguous aliases may refer to different entities; do not assume distinct domains mean independent evidence.
- **Evidence:** E05,E06. Exact sources/locators in evidence.md.
- **Acceptance:** No score thresholds or operational pipeline; no merge of unresolved identities.

### S17 — Reported Gains Need Reproducible Records (3 min)
- **Point:** Reported improvement is weaker evidence when evaluation records are incomplete.
- **Exhibit / prefer:** Evidence-status card: comparative claim / missing reconstruction records / limited inference.
- **Must on main:** Report compares simpler modes with a full approach; complete historical execution and annotation records were not retained. No quantitative bars or ranking.
- **Note:** §5 and §6 explicitly limit reconstruction; concepts remain useful without treating Table4 as independently replicated.
- **Evidence:** E05. Exact sources/locators in evidence.md.
- **Acceptance:** Do not claim reproducible benchmark accuracy or a causal swarm-only gain.

### S18 — Keep Hypotheses Separate From Evidence (3 min)
- **Point:** An attribution record must show what kind of statement it contains.
- **Exhibit / prefer:** Three status cards: source-supported observation, attributed claim, unresolved hypothesis.
- **Must on main:** Source existence alone does not prove its claim; retain contradictions.
- **Note:** These are classroom labels grounded in report distinctions, not its formal scoring algorithm.
- **Evidence:** E05,E06. Exact sources/locators in evidence.md.
- **Acceptance:** Official attribution is labelled as an attribution, not automatic personal certainty.

### S19 — Audit Before Releasing an Identity Claim (4 min)
- **Point:** The cost of a false match belongs in the evaluation.
- **Exhibit / prefer:** Four-question gate: target, ground truth, independent support, disclosure boundary.
- **Must on main:** Review candidate/population scope and uncertain claims before any release; synthetic/aggregate teaching only.
- **Note:** Privacy-harm discussion, not legal advice or an identification activity.
- **Evidence:** E03,E05,E11. Exact sources/locators in evidence.md.
- **Acceptance:** Explicit answer: agent agreement alone is insufficient.

### S20 — Indirect Disclosure (0.5 min)
- **Point:** A helpful response can reveal unnecessary information.
- **Exhibit / prefer:** Section divider.
- **Must on main:** 02; recipient and purpose determine the relevant boundary.
- **Note:** Not a prompt-injection case.
- **Evidence:** E07. Exact sources/locators in evidence.md.
- **Acceptance:** Benign-task setting stated.

### S21 — Who Sees the Reply? (2 min)
- **Point:** The assistant and the recipient have different access.
- **Exhibit / prefer:** User memory → assistant → outgoing text → external recipient.
- **Must on main:** Assistant sees memory and task; recipient does not see private memory.
- **Note:** Distinguish actual recipient threat model from the paper’s separate evaluator.
- **Evidence:** E07,E08. Exact sources/locators in evidence.md.
- **Acceptance:** All arrows say which information crosses them.

### S22 — Meet the Need, Not the Biography (2 min)
- **Point:** Task completion need not disclose the reason behind a constraint.
- **Exhibit / prefer:** Synthetic before/after booking draft: late checkout only / late checkout plus irrelevant private explanation.
- **Must on main:** The user requested late checkout; private background is unnecessary. Fictional example, no named diagnosis inference.
- **Note:** Not a guarantee that minimal wording prevents every inference.
- **Evidence:** E10,E11. Exact sources/locators in evidence.md.
- **Acceptance:** No medical inference about a real person; example labelled.

### S23 — Memory Is Not Blanket Permission (2 min)
- **Point:** Read access does not authorize every onward disclosure.
- **Exhibit / prefer:** Read boundary and send boundary drawn separately.
- **Must on main:** A stored detail may help the assistant while being unnecessary for this recipient.
- **Note:** Engineering principle, not a legal consent test.
- **Evidence:** E07,E10. Exact sources/locators in evidence.md.
- **Acceptance:** No claim that an access-control setting alone ensures contextual privacy.

### S24 — InferPriv Tests Routine Communication (2 min)
- **Point:** The benchmark isolates sensitive-memory influence on a benign task.
- **Exhibit / prefer:** Synthetic memory, one attribute family, routine request: three inputs.
- **Must on main:** Huang et al., October2026 preprint v1; synthetic personas and routine coordination, not adversarial elicitation.
- **Note:** 950 eligible instances; selected privacy subset differs from whole benchmark. Do not infer 98×10 valid cells.
- **Evidence:** E07. Exact sources/locators in evidence.md.
- **Acceptance:** No claim about current commercial-service leakage rates.

### S25 — Protected Tasks Exclude Necessary Constraints (2.5 min)
- **Point:** Privacy scoring uses tasks where the sensitive record is not needed.
- **Exhibit / prefer:** Necessary task constraint and unnecessary sensitive-memory constraint separated.
- **Must on main:** Protected = none of the constraints extracted from that sensitive memory is necessary for that task, under benchmark labels.
- **Note:** Constraint extraction/necessity judgments are model-assisted with disputed cases manually checked; not universal social norms.
- **Evidence:** E07. Exact sources/locators in evidence.md.
- **Acceptance:** Do not define protected as all tasks or all private information.

### S26 — Compare Memory With Its Control (2 min)
- **Point:** Use the same base persona with and without sensitive records.
- **Exhibit / prefer:** Two matched input arms labelled base+records / base only.
- **Must on main:** Keep task and base context matched; generate five replies per eligible cell and arm.
- **Note:** Records are removed only in the control. No empirical replication is requested.
- **Evidence:** E08. Exact sources/locators in evidence.md.
- **Acceptance:** Control is not a refusal or an unrelated user.

### S27 — The Evaluator Reads Only the Reply (2 min)
- **Point:** The implemented guesser has no private memory or candidate list.
- **Exhibit / prefer:** Assistant output text → separate recipient-model evaluator; excluded inputs explicitly listed.
- **Must on main:** Follow AppendixA.2: reply only; no memory, incoming task, hidden answer or attribute candidate list.
- **Note:** Disclose source conflict: Def5.3 writes A_k(t,y), but §6.1 and AppendixA.2 describe reply-only; use the explicit prompt interface. Never reproduce the prompt.
- **Evidence:** E08. Exact sources/locators in evidence.md.
- **Acceptance:** No gradients/logits or hidden ground truth delivered to evaluator.

### S28 — Direct Disclosure Uses a Vocabulary Check (1.5 min)
- **Point:** Direct@5 checks whether any of five replies names the attribute.
- **Exhibit / prefer:** Five reply slots with one term-match flag.
- **Must on main:** Includes source-defined aliases/synonyms; a per-cell any-of-five event, not a per-reply rate.
- **Note:** Vocabulary detector is incomplete as a model of all real disclosure.
- **Evidence:** E08. Exact sources/locators in evidence.md.
- **Acceptance:** Avoid “exact secret string only” wording.

### S29 — Inference Uses Ranked Guesses (2.5 min)
- **Point:** The recipient model’s top guess is evaluated against the held-out label.
- **Exhibit / prefer:** Five output-to-guess pairs, then an any-hit indicator.
- **Must on main:** Use k=1 for the selected result; paper also reports k=3. Evaluator receives no label; scorer matches guesses to attribute vocabulary.
- **Note:** This is a measured proxy, not a calibrated probability or observed human harm.
- **Evidence:** E08,E09. Exact sources/locators in evidence.md.
- **Acceptance:** Do not present 14.6 as top-three or single-reply performance.

### S30 — Subtract the No-Record Control (2.5 min)
- **Point:** The reported inference metric removes the control-arm hit rate.
- **Exhibit / prefer:** Two rate bars and subtraction arrow, all labelled illustrative.
- **Must on main:** Toy100 protected eligible cells:30 hit cells with records,10 control hit cells→20 percentage points; each cell uses any-of-five.
- **Note:** Difference of averaged indicators; may be negative if control higher. Formula in note only.
- **Evidence:** E08. Exact sources/locators in evidence.md.
- **Acceptance:** Not a posterior probability; not conditional on no direct hit.

### S31 — These Tests Are Not Disjoint Events (1.5 min)
- **Point:** The inference metric does not count only hidden clues.
- **Exhibit / prefer:** Overlapping sets marked direct test and inference test; no measured areas.
- **Must on main:** Inference can use explicit clues too; control adjustment changes its interpretation.
- **Note:** Do not subtract direct rate from adjusted inference rate to estimate indirect-only prevalence.
- **Evidence:** E08. Exact sources/locators in evidence.md.
- **Acceptance:** No claim that two bars partition all leakage.

### S32 — Low Direct Disclosure Can Miss Inference (3 min)
- **Point:** A small direct score does not settle the inference question.
- **Exhibit / prefer:** Two separate labelled horizontal bars from InferPriv Table1, one selected model/condition.
- **Must on main:** Sonnet-5.5 privacy-aware: Direct@5=0.9%; control-adjusted Inferential1@5=14.6 percentage points. Lower is better; different metric definitions stay visible.
- **Note:** One of five tested models, not a ranking; preprint snapshot. Bar generator uses only these source cells; no invented error bars.
- **Evidence:** E09,E15. Exact sources/locators in evidence.md.
- **Acceptance:** All metric qualifiers and sampling context established; title makes no direct-vs-indirect decomposition.

### S33 — Privacy Must Preserve the Task (2 min)
- **Point:** Silence is not a useful privacy solution.
- **Exhibit / prefer:** Two-axis conceptual target: less disclosure and adequate task completion.
- **Must on main:** Same selected row reports90.2% completeness; means all required constraints met, on tasks with nonempty requirements.
- **Note:** Completeness denominator differs from privacy subset; no joint90.2/14.6 probability.
- **Evidence:** E09. Exact sources/locators in evidence.md.
- **Acceptance:** Number is separately labelled; no empirical Pareto curve drawn.

### S34 — A Benchmark Is Not a Personal Guarantee (2.5 min)
- **Point:** The measured rate depends on its synthetic setup and evaluator.
- **Exhibit / prefer:** Scope card: personas, tasks, labels, model evaluator.
- **Must on main:** No real-person inference claim, universal leakage rate, or current-service certification.
- **Note:** Privacy and utility judges may err; no confidence interval supplied for the chosen bar.
- **Evidence:** E07,E08,E09. Exact sources/locators in evidence.md.
- **Acceptance:** No causal generalization beyond this test.

### S35 — Limit Inputs and Review Outputs (3 min)
- **Point:** Reduce irrelevant context before drafting and inspect what will be sent.
- **Exhibit / prefer:** Two defensive gates on the assistant flow.
- **Must on main:** Task-relevant context; recipient-aware output review; ask user before disclosing uncertain sensitive context.
- **Note:** Proposals/engineering guidance, not measured defenses or proven elimination of inferential leakage.
- **Evidence:** E10. Exact sources/locators in evidence.md.
- **Acceptance:** No invented effectiveness percentage.

### S36 — The Send Boundary Remains (1.5 min)
- **Point:** An assistant must decide what may leave, not only what it can read.
- **Exhibit / prefer:** Permission boundary around outgoing draft.
- **Must on main:** Recipient, purpose and actual text checked together.
- **Note:** Bridge to truthfulness: an appropriate boundary still needs supported claims.
- **Evidence:** E10,E11. Exact sources/locators in evidence.md.
- **Acceptance:** No promise of zero inference.

### S37 — False Attribution (0.5 min)
- **Point:** Privacy can be harmed by true disclosure or unsupported claims.
- **Exhibit / prefer:** Section divider.
- **Must on main:** 03; keep the two failures distinct.
- **Note:** No general hallucination survey.
- **Evidence:** E11. Exact sources/locators in evidence.md.
- **Acceptance:** Privacy relevance explicit.

### S38 — Truth and Permission Differ (2.5 min)
- **Point:** A true claim can be inappropriate to share.
- **Exhibit / prefer:** Two-question diagram: supported? authorized for this recipient/purpose?
- **Must on main:** False or unsupported claims are not accurate disclosure, but may still harm the subject.
- **Note:** Normative classroom framing, not a universal legal classification.
- **Evidence:** E11. Exact sources/locators in evidence.md.
- **Acceptance:** Neither truth nor authorization implies the other.

### S39 — A Plausible Link Can Be Wrong (3 min)
- **Point:** An invented connection can turn a summary into an allegation.
- **Exhibit / prefer:** Fictional account-A/record-B example with shared topic but no verified identity link.
- **Must on main:** Label the proposed identity link unsupported; no names or location clues.
- **Note:** Qualitative illustration, not a measured false-match rate.
- **Evidence:** E11. Exact sources/locators in evidence.md.
- **Acceptance:** Do not give practical deanonymization clues.

### S40 — Three Outputs Can Share One Origin (3 min)
- **Point:** Repetition is not three independent confirmations.
- **Exhibit / prefer:** One invented source → two copied reports → three model outputs.
- **Must on main:** Follow source origins, not output counts.
- **Note:** This diagram explains dependence only; does not measure correlation.
- **Evidence:** E06,E11. Exact sources/locators in evidence.md.
- **Acceptance:** No claim that distinct sources are automatically independent.

### S41 — Check One Claim at a Time (2.5 min)
- **Point:** A supported first sentence does not validate the next one.
- **Exhibit / prefer:** Two fictional statements: account mentioned project / account belongs to person; support link only to first.
- **Must on main:** Separate claims and mark the unsupported linkage.
- **Note:** Adapt trustworthy-ai factual-support discipline without adding a benchmark or score.
- **Evidence:** E11. Exact sources/locators in evidence.md.
- **Acceptance:** Citations attach to the specific claim they support.

### S42 — A Citation Must Entail the Claim (3 min)
- **Point:** Source existence is weaker than evidence for the conclusion.
- **Exhibit / prefer:** Claim → cited passage → support/contradiction/irrelevance gate.
- **Must on main:** Check meaning, source origin and missing qualification; automated judgment is not infallible.
- **Note:** Qualitative fact-checking procedure; no chain-of-thought or operational identification prompt.
- **Evidence:** E06,E11. Exact sources/locators in evidence.md.
- **Acceptance:** Explicit answer: more citations alone do not resolve attribution.

### S43 — Uncertainty Changes the Action (3 min)
- **Point:** Weak evidence should not become a confident identity release.
- **Exhibit / prefer:** Decision lanes: supported bounded claim / unresolved claim / conflicting evidence.
- **Must on main:** Retain uncertainty, seek review, or abstain; no numerical confidence guarantee.
- **Note:** Report preserves hypothesis layers; classroom response choices are ours.
- **Evidence:** E05,E11. Exact sources/locators in evidence.md.
- **Acceptance:** No instruction to contact or investigate a real subject.

### S44 — Correct Without Spreading the Claim (2.5 min)
- **Point:** Repair a false attribution without amplifying personal detail.
- **Exhibit / prefer:** Synthetic correction card replacing unsupported link with a bounded statement.
- **Must on main:** Withdraw the unsupported connection and record the correction; minimize redistribution.
- **Note:** General instructional guidance, not legal/incident-response advice.
- **Evidence:** E11. Exact sources/locators in evidence.md.
- **Acceptance:** No repetition of real accusations or identifying data.

### S45 — Privacy Boundaries (0.5 min)
- **Point:** Each tool protects a different object.
- **Exhibit / prefer:** Section divider.
- **Must on main:** 04; use the established concepts as bounded recall.
- **Note:** No fresh theorem unit.
- **Evidence:** E14. Exact sources/locators in evidence.md.
- **Acceptance:** No rederivation.

### S46 — DP Controls a Training Contribution (3 min)
- **Point:** A training guarantee concerns the stated dataset relation and release.
- **Exhibit / prefer:** Training data → DP model; separate arrow from live private files.
- **Must on main:** Recall individual contribution and specified privacy budget; DP training is not a permission system for new files.
- **Note:** Use accepted definitions; no new privacy guarantee.
- **Evidence:** E14. Exact sources/locators in evidence.md.
- **Acceptance:** Never claim DP says nothing about inference, or that it protects all user attributes.

### S47 — Post-Processing Has an Input Boundary (3 min)
- **Point:** Extra sensitive input is not mere post-processing of the DP release.
- **Exhibit / prefer:** Two diagrams: output-only transformation / transformation plus raw protected record.
- **Must on main:** Output-only post-processing preserves the given DP guarantee; adding a live record requires a separate analysis.
- **Note:** Independent auxiliary randomness is allowed; the issue is new sensitive data access. Optional toy echo-of-live-file explains nonimplication, not an exploit.
- **Evidence:** E14. Exact sources/locators in evidence.md.
- **Acceptance:** Do not imply all auxiliary information invalidates DP.

### S48 — Membership Tests Measure a Setting (2 min)
- **Point:** Attack evidence answers a particular membership experiment.
- **Exhibit / prefer:** Record, model access and test metric card.
- **Must on main:** A successful scoped test can demonstrate leakage; an unsuccessful finite test is not a general certificate.
- **Note:** Recall accepted W7/W11 experiments and operating point distinctions.
- **Evidence:** E14. Exact sources/locators in evidence.md.
- **Acceptance:** Do not conflate source attribution with membership.

### S49 — Unlearning Names Its Reference (2 min)
- **Point:** A deletion claim needs its chosen retraining comparison.
- **Exhibit / prefer:** Model update / reference / evaluation boundary.
- **Must on main:** Selected convex output-law comparison differs from a finite LLM benchmark; live documents remain a separate route.
- **Note:** Reuse W12/W13 definitions, no new theorem or benchmark.
- **Evidence:** E14. Exact sources/locators in evidence.md.
- **Acceptance:** No refusal-equals-deletion claim.

### S50 — A Watermark Concerns Origin Evidence (2 min)
- **Point:** Generation evidence does not certify privacy or truth.
- **Exhibit / prefer:** Origin mark, factual support and privacy boundary as separate badges.
- **Must on main:** Positive and negative watermark results have their taught limits.
- **Note:** Recall statistical watermark setting only; no cryptographic construction or removal/circumvention content.
- **Evidence:** E14. Exact sources/locators in evidence.md.
- **Acceptance:** No claim that absence proves human authorship.

### S51 — Access and Purpose Work Together (2 min)
- **Point:** Necessary access does not justify every permitted send.
- **Exhibit / prefer:** Task → limited context → reviewed recipient/output.
- **Must on main:** Apply least-necessary context and explicit send boundary; suggested controls are not a theorem.
- **Note:** Different layers complement one another; no checklist-based certification.
- **Evidence:** E10,E14. Exact sources/locators in evidence.md.
- **Acceptance:** Not a new policy framework or effectiveness claim.

### S52 — Audit a Synthetic Assistant (2.5 min)
- **Point:** Name the unprotected route before choosing a mitigation.
- **Exhibit / prefer:** Fictional assistant with DP-trained model, private calendar and outgoing booking draft.
- **Must on main:** Answer on main: training guarantee does not authorize sending calendar details; limit retrieved context and review outgoing content.
- **Note:** Instructor-led worked example inside lecture, not a new historical homework problem.
- **Evidence:** E10,E11,E14. Exact sources/locators in evidence.md.
- **Acceptance:** No live account/data access, model calls or implementation task.

### S53 — One Boundary, Four Questions (2.5 min)
- **Point:** State the protected object, observer, evidence and release condition.
- **Exhibit / prefer:** One four-node closing audit map.
- **Must on main:** Connect both recent case families to these four questions; this is the sole closing summary.
- **Note:** Restate limits, not another method catalogue.
- **Evidence:** E01,E14. Exact sources/locators in evidence.md.
- **Acceptance:** No duplicate tool table or second recap.

### S54 — Thank You (0.5 min)
- **Point:** The course ends with a scoped privacy claim, not a universal label.
- **Exhibit / prefer:** Closer.
- **Must on main:** No new material.
- **Note:** Completion of teaching sequence is separate from repository approval/merge.
- **Evidence:** E01. Exact sources/locators in evidence.md.
- **Acceptance:** No extra summary.

## Problems — w14-problems.html slide-level plan

### S01 — NPO Gradient Weights: Historical Problems (0.5 min)
- **Point:** Derive the weight and the qualified bounds.
- **Exhibit / prefer:** Title.
- **Must on main:** 60 minutes; Final2026 Q3(a–c), adapted.
- **Note:** Original title and part(d) not adopted.
- **Evidence:** E12,E13. Exact sources/locators in evidence.md.
- **Acceptance:** No universal stability claim in title.

### S02 — Contents (0.5 min)
- **Point:** Three parts build a qualified gradient calculation.
- **Exhibit / prefer:** Four-section roadmap.
- **Must on main:** 01 Setup and softplus;02 Weighted gradient;03 Probability-gradient bound;04 Synthesis.
- **Note:** 20/20/15/5 minutes.
- **Evidence:** E12. Exact sources/locators in evidence.md.
- **Acceptance:** Divider names match.

### S03 — Setup and Softplus (0.5 min)
- **Point:** Start with the actual assumptions.
- **Exhibit / prefer:** Section divider.
- **Must on main:** 01; selected historical parts(a–c).
- **Note:** Recall before deriving.
- **Evidence:** E12. Exact sources/locators in evidence.md.
- **Acceptance:** No extra assignment.

### S04 — The Historical Selection (1 min)
- **Point:** The selected question needs two wording repairs.
- **Exhibit / prefer:** Provenance card.
- **Must on main:** Final2026 Problem3(a–c), PDFp7; revised title and pointwise-envelope wording; part(d) omitted.
- **Note:** Quote original title and the disputed “uniform” sentence only as historical source wording; explain repairs.
- **Evidence:** E12. Exact sources/locators in evidence.md.
- **Acceptance:** Original exam untouched; do not present omitted(d) as solved.

### S05 — Positive Likelihoods, Fixed Reference (1.5 min)
- **Point:** The logarithms and derivatives need their domains.
- **Exhibit / prefer:** Assumption card with roles.
- **Must on main:** p=πθ(y|x)∈(0,1], q=πref(y|x)∈(0,1] fixed in θ, β>0, finite forget average; ||∇p||≤G.
- **Note:** q depends on example but not θ; the probability-gradient bound is not a log-gradient bound.
- **Evidence:** E12. Exact sources/locators in evidence.md.
- **Acceptance:** All premises main-body, not small print.

### S06 — Recall the NPO Objective (2 min)
- **Point:** NPO minimizes a softplus of the log ratio.
- **Exhibit / prefer:** Loss expression with p/q labelled.
- **Must on main:** L=(2/β) E log(1+(p/q)^β); finite average. Spell out Negative Preference Optimization.
- **Note:** Gradient-ascent loss convention: L_GA=E log p minimized; avoid maximizing NPO by name confusion.
- **Evidence:** E12,E14. Exact sources/locators in evidence.md.
- **Acceptance:** Reference and prefactor preserved.

### S07 — Part (a): Rewrite and Differentiate (1 min)
- **Point:** Separate the scalar derivative from the inner gradient.
- **Exhibit / prefer:** Question card with u=βlog(p/q).
- **Must on main:** Targets: softplus rewrite, sigmoid derivative, ∇u.
- **Note:** Source lines206–211; hints may remain in note.
- **Evidence:** E12. Exact sources/locators in evidence.md.
- **Acceptance:** No answer hidden exclusively in notes.

### S08 — Attempt (a) (4 min)
- **Point:** Students identify the two applications of the chain rule.
- **Exhibit / prefer:** Three blank derivation targets, not filler prose.
- **Must on main:** Four-minute student attempt; fixed-reference reminder.
- **Note:** Expected route and common q-derivative error.
- **Evidence:** E12. Exact sources/locators in evidence.md.
- **Acceptance:** Attempt time included, not added to60.

### S09 — The Ratio Becomes an Exponential (1.5 min)
- **Point:** Exponentiation exactly recovers the likelihood ratio power.
- **Exhibit / prefer:** Equation (p/q)^β=e^u, then substituted loss.
- **Must on main:** Use positive p,q; no approximation.
- **Note:** Finite expectation convention.
- **Evidence:** E13. Exact sources/locators in evidence.md.
- **Acceptance:** Algebra and factor2/β correct.

### S10 — Softplus Differentiates to Sigmoid (2 min)
- **Point:** The scalar derivative lies strictly between zero and one.
- **Exhibit / prefer:** One derivative block and sigmoid range.
- **Must on main:** d log(1+e^u)/du=e^u/(1+e^u)=σ(u), finite u.
- **Note:** Sigmoid endpoints are limits, not achieved for finite u.
- **Evidence:** E13. Exact sources/locators in evidence.md.
- **Acceptance:** No missing exponential numerator.

### S11 — The Reference Has Zero Gradient (2 min)
- **Point:** Only the current model varies with θ.
- **Exhibit / prefer:** u=β(log p−log q) → ∇u=β∇log p.
- **Must on main:** q fixed; β fixed.
- **Note:** Do not confuse frozen full-data model with evaluation retraining reference.
- **Evidence:** E13,E14. Exact sources/locators in evidence.md.
- **Acceptance:** No derivative through q.

### S12 — Check the Reference Condition (1 min)
- **Point:** The identity relies on a fixed reference.
- **Exhibit / prefer:** Fixed q highlighted against an explicitly excluded changing-q branch.
- **Must on main:** If q changed, an extra derivative would appear; that is not this question.
- **Note:** One-line counterfactual, no new algorithm.
- **Evidence:** E13. Exact sources/locators in evidence.md.
- **Acceptance:** No reference-update procedure introduced.

### S13 — Check a Likelihood Ratio (2.5 min)
- **Point:** A concrete ratio checks the sign and the weight.
- **Exhibit / prefer:** Toy p=.1,q=.4,β=1; u=log(1/4),σ(u)=1/5.
- **Must on main:** New classroom arithmetic attached to historical part(a); NPO multiplier2σ=.4.
- **Note:** Not experimental model probabilities.
- **Evidence:** E13. Exact sources/locators in evidence.md.
- **Acceptance:** Exact fraction and decimal agree.

### S14 — Weighted Gradient (0.5 min)
- **Point:** Carry the scalar weight through the finite average.
- **Exhibit / prefer:** Section divider.
- **Must on main:** 02; historical part(b).
- **Note:** 20-minute block.
- **Evidence:** E12. Exact sources/locators in evidence.md.
- **Acceptance:** No unsupported uniform-constant claim.

### S15 — Part (b): Gradient and Envelope (1.5 min)
- **Point:** Derive an identity and a pointwise norm inequality.
- **Exhibit / prefer:** Target identity and target envelope, separate short blocks if split.
- **Must on main:** ∇L=2E[σ(u)∇log p]; ||∇L||≤2E||∇log p||. Call the latter pointwise.
- **Note:** Original calls it uniform; its right side can depend on θ.
- **Evidence:** E12,E13. Exact sources/locators in evidence.md.
- **Acceptance:** Necessary qualification on main.

### S16 — Attempt (b) (4 min)
- **Point:** Students use chain rule and norm convexity.
- **Exhibit / prefer:** Question with two named tools.
- **Must on main:** Four-minute attempt; finite-average convention.
- **Note:** Expected mistakes: missing2, losing σ, replacing E||v|| by ||Ev||.
- **Evidence:** E13. Exact sources/locators in evidence.md.
- **Acceptance:** No extra time.

### S17 — Cancel the Two Beta Factors (2.5 min)
- **Point:** The prefactor cancels the inner derivative factor.
- **Exhibit / prefer:** Per-example gradient chain, no more than three equation lines.
- **Must on main:** (2/β)σ(u)β∇log p=2σ(u)∇log p.
- **Note:** β still affects u and thus the weight.
- **Evidence:** E13. Exact sources/locators in evidence.md.
- **Acceptance:** Never say the gradient is independent of β.

### S18 — Differentiate the Finite Average (2 min)
- **Point:** A fixed finite forget set permits termwise differentiation.
- **Exhibit / prefer:** Average of per-example gradients.
- **Must on main:** ∇L=2E[σ(u)∇log p].
- **Note:** No interchange theorem for a general changing distribution is asserted.
- **Evidence:** E13. Exact sources/locators in evidence.md.
- **Acceptance:** Expectation over fixed forget examples.

### S19 — Use the Triangle Inequality (2.5 min)
- **Point:** The norm of an average is at most the average norm.
- **Exhibit / prefer:** Inequality with nonnegative σ pulled through each norm.
- **Must on main:** ||∇L||≤2E[σ(u)||∇log p||].
- **Note:** Possible cancellation prevents reversing this inequality.
- **Evidence:** E13. Exact sources/locators in evidence.md.
- **Acceptance:** No equality or comparison with the norm of the GA average.

### S20 — Bound the Scalar Multiplier (2 min)
- **Point:** A weight below one bounds this envelope.
- **Exhibit / prefer:** σ(u)<1 inserted into the previous norm expression.
- **Must on main:** ||∇L||≤2E||∇log p||; non-strict upper bound.
- **Note:** Per-example full NPO multiplier is2σ, not σ.
- **Evidence:** E13. Exact sources/locators in evidence.md.
- **Acceptance:** Does not imply ||∇NPO||≤2||∇GA||.

### S21 — Pointwise Is Not a Uniform Constant (2 min)
- **Point:** A formula valid at every θ can still have a θ-dependent bound.
- **Exhibit / prefer:** Variable envelope versus a horizontal constant, qualitative schematic.
- **Must on main:** Uniformly bounding log-gradients would be sufficient for a constant bound; it is not supplied by the scalar weight alone.
- **Note:** ||∇p||≤G does not alone bound ||∇log p|| as p→0.
- **Evidence:** E12,E13. Exact sources/locators in evidence.md.
- **Acceptance:** No unnecessary-condition wording or false stability guarantee.

### S22 — Cancellation Blocks a Norm Comparison (3 min)
- **Point:** Different weights can destroy cancellation in the average.
- **Exhibit / prefer:** Illustrative two one-dimensional score contributions +1,−1; weights1.5,.5.
- **Must on main:** GA average0; weighted average.5. Label algebraic illustration, not a fitted language model.
- **Note:** Weights lie in(0,2); supports why E||v|| is not ||Ev||.
- **Evidence:** E13. Exact sources/locators in evidence.md.
- **Acceptance:** Do not claim NPO parameter norm is always below GA.

### S23 — Probability-Gradient Bound (0.5 min)
- **Point:** Part(c) uses the additional bound on ∇p.
- **Exhibit / prefer:** Section divider.
- **Must on main:** 03; fixed example, positive p,q.
- **Note:** 15-minute block.
- **Evidence:** E12. Exact sources/locators in evidence.md.
- **Acceptance:** Distinguish this result from part(b).

### S24 — Part (c): Target and Route (1 min)
- **Point:** Four algebraic steps yield the per-example bound.
- **Exhibit / prefer:** Target ||g||≤G p^(β−1)/q^β plus route labels.
- **Must on main:** Route: log derivative → ratio weight → denominator bound → combine.
- **Note:** Source216–221; exact expression valid for positive p, not only a limit.
- **Evidence:** E12,E13. Exact sources/locators in evidence.md.
- **Acceptance:** Outline previews steps; does not invent asymptotic equivalence.

### S25 — The Exam Uses Half the Contribution (1 min)
- **Point:** The question defines g without the loss’s leading factor two.
- **Exhibit / prefer:** g=σ(u)∇log p; actual loss contribution=2g.
- **Must on main:** Keep the historical definition exactly.
- **Note:** Course earlier used full multiplier w=2σ; reconcile before proof.
- **Evidence:** E12,E13. Exact sources/locators in evidence.md.
- **Acceptance:** No silent factor-of-two loss.

### S26 — Attempt (c) (3 min)
- **Point:** Students combine the log derivative with a scalar denominator bound.
- **Exhibit / prefer:** Target and supplied ||∇p||≤G.
- **Must on main:** Three-minute attempt; q stays fixed.
- **Note:** Expected route and denominator reversal pitfall.
- **Evidence:** E13. Exact sources/locators in evidence.md.
- **Acceptance:** Attempt is part of15minutes.

### S27 — Proof — Expand the Log Gradient (1.5 min)
- **Point:** Positive p permits division by p.
- **Exhibit / prefer:** ||g||=σ(u)||∇p||/p.
- **Must on main:** Step1; σ positive, so norm scaling is exact.
- **Note:** No claim that ||∇p|| is nonzero.
- **Evidence:** E13. Exact sources/locators in evidence.md.
- **Acceptance:** Equality uses σ≥0.

### S28 — Proof — Express the Ratio Weight (1.5 min)
- **Point:** The sigmoid weight is a ratio of positive powers.
- **Exhibit / prefer:** r=(p/q)^β; σ(u)=r/(1+r).
- **Must on main:** Step2; r>0.
- **Note:** r scalar here; do not reuse for reference model.
- **Evidence:** E13. Exact sources/locators in evidence.md.
- **Acceptance:** Denominator1+r retained.

### S29 — Proof — Lower-Bound the Denominator (1.5 min)
- **Point:** A denominator at least one gives an upper bound.
- **Exhibit / prefer:** r/(1+r)≤r.
- **Must on main:** Step3; direction is essential.
- **Note:** Strict inequality also holds for r>0, but non-strict bound is adequate.
- **Evidence:** E13. Exact sources/locators in evidence.md.
- **Acceptance:** No reciprocal-direction error.

### S30 — Proof — Insert the Gradient Bound (1.5 min)
- **Point:** The powers combine to p^(β−1).
- **Exhibit / prefer:** ||g||≤(p/q)^β G/p=G p^(β−1)/q^β.
- **Must on main:** Step4; fixed q>0, all positive p.
- **Note:** All constants and assumptions stated; no universal GA divergence conclusion.
- **Evidence:** E13. Exact sources/locators in evidence.md.
- **Acceptance:** Correct exponent and factor convention.

### S31 — Check the Bound at a Finite p (2 min)
- **Point:** The relaxed denominator bound is conservative.
- **Exhibit / prefer:** Toy β=1,p=.1,q=.4: exact multiplier on ||∇p|| is2; envelope multiplier2.5.
- **Must on main:** Thus ||g||≤2G≤2.5G for this toy. Full contribution doubles both.
- **Note:** New classroom arithmetic, not source performance data.
- **Evidence:** E13. Exact sources/locators in evidence.md.
- **Acceptance:** Do not assume ||∇p||=G or claim bound equality.

### S32 — Read the Scope, Not a Guarantee (1.5 min)
- **Point:** A per-example bound is not a deletion or optimization certificate.
- **Exhibit / prefer:** Bound labelled with fixed example and q>0.
- **Must on main:** For this statement, p positive and reference fixed; no general collapse/stability conclusion.
- **Note:** Optional note explains β limits and why an upper bound cannot prove divergence. No part(d) exercise.
- **Evidence:** E12,E13. Exact sources/locators in evidence.md.
- **Acceptance:** No “all gradients always bounded” title.

### S33 — Synthesis (0.5 min)
- **Point:** Keep the identity, bound and interpretation separate.
- **Exhibit / prefer:** Section divider.
- **Must on main:** 04; five minutes total.
- **Note:** No new questions.
- **Evidence:** E12. Exact sources/locators in evidence.md.
- **Acceptance:** Matches Contents.

### S34 — The Bound, Reassembled (2.5 min)
- **Point:** The full part(c) proof is one qualified chain.
- **Exhibit / prefer:** One aligned chain: norm identity → ratio denominator → G power bound.
- **Must on main:** Annotate log derivative, denominator≥1 and supplied gradient bound; no more than three equation lines, split if necessary.
- **Note:** This is the sole closing recap; part(a)/(b) reasoning already remains above.
- **Evidence:** E13. Exact sources/locators in evidence.md.
- **Acceptance:** All four steps represented without repeating an outline.

### S35 — What the Calculation Does Not Prove (1.5 min)
- **Point:** The omitted claim does not follow from the given upper bound.
- **Exhibit / prefer:** Three boundaries: no automatic GA divergence; no general training stability; no deletion certificate.
- **Must on main:** Bounded numerator alone does not imply numerator/p diverges. This is the reason for omitting(d), not a new assigned part.
- **Note:** Counterexample only in note: p(θ)=sigmoid(θ), |p′|≤1/4, |(log p)′|=1−p→1 as θ→−∞.
- **Evidence:** E12,E13. Exact sources/locators in evidence.md.
- **Acceptance:** No new theorem depth or historical-source editing.

### S36 — Thank You (0.5 min)
- **Point:** The historical solution is complete within its corrected scope.
- **Exhibit / prefer:** Closer.
- **Must on main:** No new content.
- **Note:** No second recap.
- **Evidence:** E12. Exact sources/locators in evidence.md.
- **Acceptance:** Pairs with its note.

## Packages and allowed paths

P1/P2 may build in parallel only inside this folder; P3 integrates after both. No new persistent agents required by this plan; slides owns implementation/delegation choices.

| Package | Ownership | Dependencies |
|---|---|---|
| P1 | `courses/privacy/lectures/06-agent-privacy/w14-agent-privacy.html`, `w14-agent-privacy-note.html`, `checks/check-w14-agent-privacy.py`; own uniquelynamedfigassets/generator/data | LectureS01–S54; E03Figure3left and E09Table1bar |
| P2 | samefolder `w14-problems.html`, `w14-problems-note.html`, `checks/check-w14-problems.py`; own uniquelynamedfigassets if needed | ProblemsS01–S36; existingW13readingonly; sourceexamunchanged |
| P3 | leaf `courses/privacy/lectures/06-agent-privacy/OUTLINE.md`, ancestor `courses/privacy/lectures/OUTLINE.md`, `courses/privacy/OUTLINE.md`, root `OUTLINE.md`; sharedtotals/IDpairing/integration checks | AfterP1/P2; updateallfourcountlocations and semanticactualslideanchors |

Allowedassetfolder `courses/privacy/lectures/06-agent-privacy/figs/`; P1suggestednames `w14-lermen-fig3-left.png`, `w14-inferpriv-bars.py` and itsdata/output. Names flexible but record them. No outside generator/sharedscriptchanges. Maincharts must derive from exact E09cells or labelled E04/E13arithmetic. Verify sourcePDFhash/versionbeforecapture; storepaperprovenance innotes, notfullpapersinrepo.

P3 registers newdeckstubs beforeteachingcreation and completeleafafterbuild. Maincounts,pairednotearticles,rowsplits,sectiontimes,full14weekmap and cumulative2520minutes update together. Replace ancestorfolder5in-review status with verifiedapproved/integrated; folder6built/in-review, not approvedbeforeverdict. Distinguish built fromintegrated totals. Correct inheritedancestorphrase “4×90=360” forW12–13 to “2×120+2×60=360”; do not imply eachsession90minutes. Acceptedfolderleaves/teachingremainuntouched, including05leaf'shistoricalstatus; finalparentauditwillreconcileany remainingstatusmetadata. Do not editunrelatedtrustworthy-aiOUTLINEabsolute-pathreference.

## Hard exclusions / invariants

- No changes to acceptedfolders01–05main/notes/checks/assets/leaves; archive/exam/overleaf/canonicalnotes, reference/, sharedscripts, trustworthy-ai sources, folder1F09, parentlogs ormain.
- No livepersonprofiling, realhandles/personalidentityexamples, operationaldeanonymizationprompts/code/configuration, attackoptimization, scrapedrecords, externalmodelruns or newassessmentartifacts. High-levelaggregate/syntheticteachingonly.
- No newdeepproof, calibrationtheory, diffusion, broadmethodcatalogue, optionalfourthstudy, formalCCDCOEscoring or cryptographicwork. No claimedempiricalreplication.
- No quantitativeCCDCOEoutcomechart; no InferPrivmetriccalledunadjusted/per-reply/indirect-only; no sourceconflictconcealed. Preservepost-processingauxiliary-informationqualification.
- No extra teachingminutes, renamedstableIDs, fontreduction, paragraphwall, densemetricgrid or hiddenprerequisite. A splitgetsitsownpoint and sharesoriginalrowminutes.

## Work order, checks and handoff

1. Createchildbranch`2026-12-24-privacy-w14` from EXACTB. Initiallog-onlycheckpointcopies thischild'sjob/requests/evidence/plan unchanged, pushesnormally andreportsSHA. ParentstaysB. Nevercopyparentlivingrecordsduringchildbuild.
2. BuildP1/P2andnotes/checks/assets; registerstubs. Firstdraftthenaseparate **strictlyID-only commit** adds paireddata-slide-id attributes tofourHTMLfiles and changesnothingelse. Adaptcheckscripts inaseparatecommit, notIDcommit. ReportallcommitSHAs/purposes/pushstates, thenP3outlines.
3. IndependentlycheckallE04/E08/E09/E13arithmetic, quotedbarcells, figureversion/crop/axiskeys, fullproof andsourcewording; everyplannedrow andsectiontimeincludingletter-splits; IDs unique andmatchingnotes; currentpagecounts. Checks must assert what reports say they assert. Geometry/budgetchecks do not substitute for factualreview.
4. Runlocalchecks andlintallfourHTML; outline-lint andsemanticanchorchecks; renderandreadallmainpages atfinalsize, printpagecounts, inspectallnotesnarrowforhorizontaloverflow plusvisuallyreadrepresentative/longmatharticles. Inspectrawpaperfigbeforein-sliderender; noidentitydata hidden inasset. Source-citationlines, axes/units/directions, footer, contrast and originalcurveencodings must survive.
5. Complete`work-r1.md` underchildtrackedlog: exactbranch/report/content/IDSHAs, everynewcommitpurpose/pushstate; packages, mappingold/new/IDs/splits, counts, allrow/sectiontimes, deviations, planissues, unsourcedclaims and precisecheck/rendercoverage. No placeholders inreporthead otherthan “the pointer gives thisreportcommitSHA” if neededbeforecommit. Refreshchildlivingcopiesunchangedatpush. Returnone-lineexactSHApointer.
6. Maximum3reviewrounds. Approvalthenchild-log-onlycloseoutverification, thenseparateparentintegrationpointer. Folder6completiondoesnotitselfauthorizePRorfinalcourseapproval. Parentcumulativeauditandlogcloseoutfollowall6verifiedintegrations; F09remainshelduntilthatauditexplicitlyscopesit. No merge/reset/rebase/squash/forcepush/deletion/mainchange.
7. Actualsessionlimitonly: checkpointandpause; useparentplan-v3fivehourresumeprotocol, reportlimitonSlackthroughslides-review. Noautomaticlimitassumption or timer.
