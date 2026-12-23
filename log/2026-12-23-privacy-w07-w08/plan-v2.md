# Third-folder stage4: membership inference, W7–W8 — plan-v2


## Changes since plan-v1
This complete plan supersedes v1 after review of77b1c0cc6e373813287c3986d0aaebb576dcda07. Original requests, approved argument, scope, source selection, section budgets and120/60/120/60minutes are unchanged. Use this with review-r1's self-contained corrections.
- **Planner correction:** under the supplied HW4 premise, exact size forces φ=0 almost everywhere on the boundary too (E17). Preserve the original off-boundary question, then finish the consequence explicitly on main; no new theorem/unit or exercise.
- Accept W7 S37's existing independent-coin conditional integral within3min (E20). HW4Q3 and the bounded-loss layer-cake application remain W11.
- Qualify exact/empirical DP claims, Gaussian threshold attainment and zero-FP language; repair NP and AUC note explanations (E18–E20). No new confidence-interval or calibration theory.
- Keep W7 S48 as the sole global recap. Recast S49 as a single hypothetical overclaim and its correction, rather than a second global summary. The signed-advantage discussion remains S09.
- Accept the initial splits/IDs and166-page structure: W7 S17a/S17b; W8 problems S07a/S07b andS24a/S24b. Existing IDs stay fixed; further splits may add suffix IDs while preserving teaching time.
- Restore native prose/component rhythm where review-r1 identifies actual reductions; satisfy the five-element budget for table-like grids. Added positive paragraph margins are not compression. Layout choices and necessary splits remain slides' responsibility.
- P5 may correct the stale cumulative ancestor status: W1–W6 built/approved/integrated, W7–W8 built/in review, W9–W14 planned. Do not alter accepted folder1/2 teaching/leaf files, parent branch, F09 or later folders.

## Authority, audience and argument
Albert approved parentplan-v2 stages1–3 on2026-12-23 at20:15KST; parentplan-v3 governs sequential execution. Folders1–2 have passed exact-commit review, log-only closeout and parent integration. Baseline B=`5417ca56742d8a942b6279d742cfb02a2c472c72`. This is a complete work order for **only folder3**. Sizelarge, rigorous master's audience; probability, expectations, Gaussian densities and prior DP concepts are prerequisites. Recall those locally; explain supervised classification before using losses or confidence. No additional mathematics beyond selected archival depth.

Argument: **define the membership experiment → derive its strongest ideal test → understand DP's limit on that test → approximate a useful score test with LiRA.** The limited generalization-gap result explains why loss can carry information without claiming that good generalization certifies privacy. Per-record reference intuition occupies exactly10minutes inside W8, not a separate calibration unit. W7/W8 each retain120-minute lecture+60-minute historical problems. All essential assumptions/proofs stay onmain; notes expand them. W10watermarking andW14recent issues remain in their approved later positions, held until their own plans. No diffusion material.

## Scope, packages and baseline map
New teaching paths are under `courses/privacy/lectures/03-membership-inference/`:

| Package | Main and paired note | Dependencies |
|---|---|---|
| P1 | w07-membership-testing.html; w07-membership-testing-note.html | local recall of DP definition/post-processing |
| P2 | w07-problems.html; w07-problems-note.html | P1 testing notation; historical M26Q2(a–e) |
| P3 | w08-loss-lira.html; w08-loss-lira-note.html | P1 NP/ROC, locally recalled; bounded loss introduced separately |
| P4 | w08-problems.html; w08-problems-note.html | P1 NP; historical HW4Q1(b–c) with supplied premise |
| P5 | leaf/ancestor outlines, contents/dividers/totals/check integration | after P1–P4 assembled |

Each P1–P4 owns all slides and note articles in its pair, its corresponding localnumericcheck and unique localassets. Only P3 copies the two paperfigureassets into newfigs. P5 coordinates shared surfaces after assembly. No tech companion. No first/second-folder teaching/note changes, F09repair, backup edits, exam/overleaf/canonicalnotes changes, sharedscripts/ or reference/ work. P5 may update the leaf, `courses/privacy/lectures/OUTLINE.md`, `courses/privacy/OUTLINE.md`, root`OUTLINE.md` only for this folder's pointers/status/counts and the cumulative accepted map. Parent branch is not changed during this child build. Laterfolders remain planned, not complete.

| Exact source at B, under courses/privacy/ | Selected pages/title landmarks | Adaptation |
|---|---|---|
| lectures/backup/04-mia/mia1-foundations.html + note | pp49–53 membership experiment/advantage;61–70 NP;73–86 DP/testing; selected ROC/prior material | P1; explicit probability spaces, complete sign proof, corrected advantage orientation |
| lectures/backup/04-mia/mia3-theory.html + note | pp7–30 generalization/Yeom bounded-loss attack | P3; one theorem only, no implication that small gap upper-bounds privacy risk |
| lectures/backup/04-mia/mia4-modern.html + note | pp15–33 per-example reference/GaussianLiRA;43–45 method | P3; no calibration-dominance proof or method catalogue |
| exam/midterm26.pdf; overleaf/hw_exam/midterm26.tex | Q2statementPDFpp2–3,solutionpp3–4;TeX155–246 | P2; correct proof direction, preserveprompt; two-inputdomain explicit |
| exam/hw4.tex | Q1(b–c), lines35–91 | P4; suppliedpositiveexact-sizethreshold, omit(a)existence |
| exam/final26.tex | Q2LiRA | remainsW9problem; no reassignment or new source edit |

IDs restartS01 per newdeck; qualify IDs byfilename. Draft first; a separate ID-onlycommit adds matching slide/articleIDs, including structuralpages. Later splits retain IDs and add suffixes, never renumber IDs. Report sourcepage/title→newID/page, omissions and splits. Counts/layouts below are targets, not caps; necessary splits divide existing minutes, never shrink canonical type or prose spacing.

## Request coverage
| Comments | Baseline / interpretation | New IDs / packages |
|---|---|---|
| C01–C03,C07 | selected rigorous W7–W8 argument and complete proofs at existing depth | P1/P3all |
| C04–C05 | actualM26Q2(a–e), HW4Q1(b–c), including studentattempts | P2/P4all |
| C06,C10 | cut broad MIA catalogue, all diffusion, advanced calibration | all; omitted material stays archival |
| C08,C13 | supervised context, model/query access, scores, reference assumptions before LiRA | P1experiment;P3loss/reference/method sections |
| C09 | archive already accepted | preservebackup; no newmove |
| C11,C18 | implement approvedW7–W8; update active map truthfully | P5 |
| C12,C14 | stepwise proofs and exhibit-led slides; no dense blacktext or fitting compression | everypair |
| C15 | keepLiRA;10minreferenceintuition only, no standalonecalibration | P3reference/method; E09–E11 |
| C16–C17 | keepW10watermarking/W14recent topics approved but held | P5maponly |
| C19–C20 | commit/review/closeout/integratefolder3 beforefolder4 | all; parentv3 |
| C21–C22 | actualsessionlimit→checkpoint/+5h; reporteachnewcommitforSlack | workreport; parentv3 |

## Common slide and note contract
**Must:** everyrow's point, required exhibit/content, qualifications, source and acceptance test. **Prefer:** proposedtitle andcomponent. **Slides decides:** compliant presentation and necessarysplits. Title before the semicolon is proposed; the rest states point andexhibit. A generic contenttitle still requires a visiblePointline. Everycontentpage has one exhibit; an equation, probabilitymodel or annotatedproofstep counts. One idea perpage, no all-blackprosewall. Respect DESIGN_SYSTEM budgets including tableheader/rows and equationline limits. Keep all essential premises onmain; do not cure density by hiding them in notes.

Suggestedcomponents: Title=title-slide; TOC=toc-list; Sec=section-slide; M=math-block; C=card; D=diagram-flow; Fig=figure; End=end-slide. Vocabulary only, not markup/style instructions. Four-or-more-step proofs need setup→outline→single-step pages→labelled recapchain; recap may split rather than become an overfull derivation. Shorter proofs do not need ceremonial extra outline/recap. A question must have its answer onmain, possibly a dedicated solutionpage immediately after a timed attempt. No unsupported 'as we saw/next week' navigation: make each recall/cross-reference self-contained.

Everyrow has a paired notearticle with matchingID/title/order, Message→Explanation→Details/sources and its teaching minutes. Expand algebra and verbal transitions, define the randomness/conditioning, describe figures in readingorder, and give exact source locator. Historical task notes preserve originalselectedwording, explicitly label all adaptations/corrections and include completecheckedsolutions and likely errors. No excluded proofunit or compulsory extraactivity hidden in notes. Notes may be longer but must remain readable without horizontalarticleoverflow at normal and narrow widths.

Section budgets below are exactly the approved budgets; structuralpages count within them. All numerical examples and theoreticalplots are labelled as such. Use original paperfigures E09/E11 with correctauthor/venue/year/Figure citation, axes/legend/readoutkey and disclosedcrop. Do not replace empirical data by an invented redraw. If full4-panelFigure3 is illegible, split or use disclosedlegiblecrops retaining meaningful axes/legend; stay within its10minreferenceblock.

## Mathematical and scope guardrails
1. UseIN=1, OUT=0, sizeα orFPRx, powerπ orTPRy, FNRβ=1−y. SignedJ=y−x. Historicalp/q andβ(power) are explicitly remapped; do not silently reuseβwith anothermeaning.
2. W7fixedrecord add/remove neighbors are for the DP comparison. W8Yeom's trainingdraw versusfreshpopulation and LiRA's randomizedreference experiment are declared separately. No unsupported automatic DPtransfer between these games. Hypothesis testing over scorelaws is not automatically an optimal test over all modelinformation.
3. NP exact-size threshold permits boundaryrandomization, includingτ0. Continuous observations can still have likelihood-ratio ties. Zero-support observations use densitycomparisons, never divisionbyzero. W8problem suppliesτ*>0; it does NOT attempt originalHW4Q1(a).
4. DPproof usesP1(S) andP0(Sᶜ) withcorrectdirections. UpperROCceiling isnecessary, not fullattainability by a fixedmechanism. Any empirical claim needs uncertainty/held-outvalidation; absence of a successful attack is notDPcertification.
5. Generalization result is the single bounded-loss randomized-coin theoremJ=Δ/B, averaged overtrainingdatasets andmodelrandomness. Rawcross-entropy is unbounded. Freshpopulationdraw may collidewithtrainingdata. Layer-cakeHW4Q3 remainsW11; the short W7S37 independent-coin extension is allowed, not a new gap-theorem lesson.
6. LiRA uses true-labelconfidencep, logit scores, positiveSDs; normality is a modelassumption/empiricalapproximation, not guaranteed bylogit. General Gaussianlogratio isderived; equalvariance reduction isproved. Direction depends on meanordering. No fullunequalvarianceintervaltaxonomy, offlineUMPproof, RMIA, Ye'shierarchy, whitebox/labelonly/LOGAN/genomics/reconstructioncatalogue, calibrationtheory, LLM/diffusionextension or newDPtheory.
7. Historical corrections are visible but sourceoriginals stay untouched. E06/E13 as corrected byE17 are complete solutioncontracts, not optional hints. The M26minimumδ is for its stipulatedtwo-inputexperiment.


# P1 — w07-membership-testing.html

## A. Membership experiments — 20min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S01 | Membership inference as testing; frame inference about training participation, not recovery of the entire dataset. | E01–E02 | Title;0.5 | 120min rigorous lecture. |
| S02 | From a question to a test; contents: Membership experiments / Optimal tests / DP limits / Reading errors / Synthesis. | E01–E05 | TOC;0.5 | Five matching dividers. |
| S03 | Membership experiments; section01 asks what changes between worlds. | E02 | Sec;0.5 | Explicit experiment before rates. |
| S04 | A prediction can reveal training participation; generic supervised pipeline dataset→training→releasedmodel→query. | E02,E07 | D;2.5 | Explain input/label/model, not a real person's sensitivecase. |
| S05 | Only one record changes; fixedD,z∉D, D0=D,D1=D∪{z}; mechanismreleaseY from the chosenworld. | E02 | D;3.5 | Declare add/remove adjacency and mechanismrandomness; fixedtargetz isknown. |
| S06 | The attack sees a defined observation; show releasedmodel or queryscores→decisionφ, distinct from directdataaccess. | E02 | D;2.5 | Score-only restriction is a choice, not universalaccess. |
| S07 | Two conditional rates describe a test; compact world-by-decision diagram definesx=FPR,y=TPR,β=1−y. | E02 | D;3 | Condition on world; do not confuse posteriorprecision withTPR. |
| S08 | Thresholds trace a receiver operating characteristic curve; thresholdt→testφ_t→point(FPR(t),TPR(t)) onROCaxes. | E02,E05 | D;3 | Spell outROC; horizontalFPR,verticalTPR, comparepoweratfixedFPR; no invented empiricalcurve. |
| S09 | Balanced accuracy follows the signed gap; J=y−x and accuracy=(1+J)/2, withbalancedworldprior. | E02 | M;4 | Do not replaceJbyabsolutevalue without reorientingtest; note algebra. |

## B. Optimal tests — 40min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S10 | Optimal tests; section02 fixes a false-positive budget before maximizingpower. | E03 | Sec;0.5 | One constrained objective. |
| S11 | Power is maximized at a chosen size; displaymax E1φ subjectE0φ≤α0,0≤φ≤1,0<α0<1. | E03 | M;3 | Define randomizedtest; no defaultthreshold1. |
| S12 | Compare two laws at the same observation; showp0(t),p1(t), commonmeasure andΛ=p1/p0 wherep0>0. | E03 | M;2.5 | Separate densityfrompointprobability; singularsupport rule visiblebriefly. |
| S13 | A likelihood-ratio test favors IN evidence; φτ,γ is1aboveτ,0below,γatboundary. | E03 | M;3 | Equivalentp1 versusτp0 handleszeros; τfinite≥0. |
| S14 | Choose a threshold that brackets the size; P0(Λ>τ)≤α0≤P0(Λ≥τ). Tail/threshold diagram. | E03 | D;2.5 | Includeτ0 possibility; note quantileexistence rather than falsecontinuityclaim. |
| S15 | A boundary coin fills the remaining size; displayγ timesboundarymass equalsα0−tailmass. | E03 | M;2.5 | γ∈[0,1]; zero boundarymass needs no coin; continuousdata may haveLRties. |
| S16 | Three outputs make the rule concrete; P0(.5,.3,.2),P1(.2,.3,.5), ratios(.4,1,2.5), one compact probabilitytable. | E03 | C;3 | Table budget includesheader; syntheticexample, notM26data. Put ratio interpretation innotes if needed. |
| S17a | Bracket and coin at α0=.35; use τ1 and γ.5 for the three-point example. | E03 | M;1.5 | Preserve current ID; show bracket and boundary mass. |
| S17b | Size .35, power .65; φ=(0,.5,1), compute both rates and show the ROC point. | E03 | Fig;1.5 | Same example; not empirical data. |
| S18 | The threshold test is most powerful; theoremwithτ≥0, exactsizeα0, common densities and anycompetitorofsize≤α0. | E03 | C;2.5 | Allassumptionsmain; resultπ*≥π, notglobaloptimalityofestimatedLiRA. |
| S19 | Compare the candidate with an arbitrary test; defineI(t)=(φ*−φ)(p1−τp0), α=E0φ,π=E1φ. | E03 | M;2 | Proofsetup, no hiddennotation. |
| S20 | The proof turns signs into power; outline: above/below/boundary signs→integrate→use sizebudget. | E03 | D;1 | Matchesfollowingproofsteps. |
| S21 | Above the threshold both factors are nonnegative; φ*=1 andp1−τp0>0 implyI≥0. | E03 | M;2 | Show bothfactor signs;φ≤1. |
| S22 | Below the threshold both factors are nonpositive; φ*=0 andp1−τp0<0 implyI≥0. | E03 | M;2 | φ≥0 suppliesfirstsign. |
| S23 | At a tie the density difference vanishes; I=0 regardless oftheboundarycoin. | E03 | M;1 | CoversLRties andnullcommonzeros. |
| S24 | Integration exposes the size penalty; ∫I=π*−π−τ(α0−α)≥0. | E03 | M;3 | Expand integral innotes; mainone derivationstep, correctminus sign. |
| S25 | The size constraint makes the penalty nonnegative; π*−π≥τ(α0−α)≥0. | E03 | M;2 | Usebothτ≥0 andα≤α0explicitly. |
| S26 | Proof recap: signs become an optimality guarantee; labelledchainI≥0→integrateddifference≥0→π*≥π. | E03 | M;2.5 | No four-line crammeddisplay; recaplabels followproof. |
| S27 | Optimality depends on the experiment and known laws; diagramfullmodel→chosenstatistic→fittedlaw identifies two possible approximations. | E03,E10 | D;2 | Do not assert loss sufficiency or fitted-lawuniversaloptimality. |

## C. DP limits — 35min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S28 | DP limits; section03 asks what privacy permits any test to achieve. | E04 | Sec;0.5 | Recall, not a newDPnotion. |
| S29 | DP compares every event in both directions; recallorderedneighbors andP1(A)≤e^εP0(A)+δ,reverse likewise. | E04 | C;2.5 | ε≥0,0≤δ<1; stipulatedadd/removepair. |
| S30 | Apply DP to the rejection event; y=P1(S)≤e^εx+δ. | E04 | M;3 | EventS anddirection shown alongsideexpression. |
| S31 | Apply reverse DP to the acceptance event; 1−x=P0(Sᶜ)≤e^ε(1−y)+δ. | E04 | M;3 | Complementanddirection explicit; not a false rearrangement. |
| S32 | Both kinds of error cannot be arbitrarily small; β+e^εx≥1−δ andx+e^εβ≥1−δ. | E04 | M;2 | β=FNR; twoinequalitiesderivedfromprevioussteps, no extraoutline. |
| S33 | The two inequalities form a ROC ceiling; solvefor y andinclude probabilitycap1. | E04 | M;3 | Fullminformula; necessaryupperbound, notguaranteedachievability. |
| S34 | Read the allowed ceiling, not a measured attack; plotεln2,δ.01 envelope withFPRhorizontal,TPRvertical. | E04,E15 | Fig;3 | Axesandmathematicalstatus visible; lowerareanotclaimedfullfeasibleROCregion. |
| S35 | At low FPR the direct event bound is decisive; x=.001 yieldsy≤.012 forεln2,δ.01. | E04 | M;3 | Valuefromminformula; theoretical bound not empiricalperformance. |
| S36 | Near the right edge the complement bound matters; x=.9 yieldsy≤.955 underthesameparameters. | E04 | M;3 | Showwhichtermwins; no identicalboundmislabel. |
| S37 | Randomized tests obey the same bounds; independent U~Unif[0,1], say IN iff U≤φ(Y), condition on U and apply event DP before integrating. | E04,E20 | M;3 | Keep the existing short proof; apply the same argument to1−φ for the complement. No separate layer-cake unit or HW4Q3. |
| S38 | Delta is event slack, not a universal leak coin; compareδ0ceilingwithδ.01atx0. | E04 | Fig;3 | Atδ0FPR0forcesTPR0;δ>0permitsbutdoesnotrequirepositiveTPR. |
| S39 | One ROC curve cannot certify all neighboring worlds; fixedpair/oneattack versusallpairs/alltests diagram. | E04,E14 | D;3 | Not an attainabilitytheorem or proof that failedattack impliesprivacy. |
| S40 | Exact violations and empirical audits differ; one valid adjacent pair and true rates above the ceiling refute a claim; empirical rates require valid uncertainty bounds. | E04,E14,E20 | C;3 | State the confidence level for statistical conclusions; no claim that exact analytic violations also require confidence intervals. |

## D. Reading errors — 15min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S41 | Reading errors; section04 separates conditionaltestperformance from what a positivepredictionmeans. | E05 | Sec;0.5 | No standalonecalibrationtopic. |
| S42 | Precision also depends on prevalence; Bayesformulaρy/[ρy+(1−ρ)x]. | E05 | M;3 | ρdefined; positivedenominator; balancedbenchmarknotdeploymentprior. |
| S43 | Rare members can be outnumbered by false positives; synthetic100members/9900nonmembers gives80TP/99FP. | E05 | D;3 | Show80/179≈44.7%; distinguishratesandcounts, no realdatasetclaim. |
| S44 | A useful operating point may occupy a tiny ROC corner; schematicthresholds moveTPR/FPR, highlightlowFPRregion. | E05,E14 | Fig;3 | Labelschematic; no invented empiricalcurve orAUCidentity. |
| S45 | A threshold needs independent evaluation; referencefit→thresholdselection→heldoutevaluation workflow. | E14 | D;3 | Separatedata roles; reportingzeroFPdoesnotmeanpopulationFPR0. |
| S46 | An unsuccessful attack is inconclusive; evidence ladder empiricalfailure versusprovedguarantee. | E04,E14 | C;2.5 | Answerexplicitly: failuredoesnotcertifyDP. |

## E. Synthesis — 10min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S47 | Synthesis; section05 connects experiment, idealtest andprivacyconstraint. | E02–E05 | Sec;0.5 | FinalsectionmatchesTOC. |
| S48 | The experiment determines what the theorem means; compact chainworlds→observation→rates→test/DPbound. | E02–E04 | D;3 | Keepfixedneighborversuspopulationdistinction; no newcontent. |
| S49 | One fitted ROC is not a privacy certificate; a labelled hypothetical report claims that a fitted attack below the ceiling proves DP, followed by the explicit correction. | E04,E20 | C;3 | Single application of the quantifier distinction, not a second global recap; preserve one exhibit. No invented study/data or added student-attempt block. |
| S50 | Practical attacks must estimate the relevant score laws; model→score→referencecomparison schematic introduces the applicationquestion locally. | E07,E10 | D;2.5 | No 'nextweek' dependency or newLiRAdetails here. |
| S51 | Questions; close with theexperiment/testing/guarantee distinction. | E01 | End;1 | Noadditionaltheorems. |

# P2 — w07-problems.html

## A. Deriving the bounds — 20min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S01 | Testing and approximate DP: historical problems; M26Q2(a–e),60min. | E06 | Title;0.5 | Labelhistoricalsource anddateaccurately. |
| S02 | From two inequalities to one finite example; contents: Deriving the bounds / Vacuous guarantee / Finite mechanism / Solution checks. | E06 | TOC;0.5 | Fourmatchingdividers. |
| S03 | Deriving the bounds; section01 focuses on event and direction. | E06 | Sec;0.5 | Do not copy erroneous sourcealgebra. |
| S04 | Map the exam's errors to events; q=P0(S),p=P1(Sᶜ),H0D,H1D′. | E06 | D;3 | Examnotationpreserved; noteROCtranslationx=q,y=1−p. |
| S05 | Part(a): choose the two DP comparisons; originaltask withtimedstudentattempt. | E06 | C;5 | Askderivebothbounds; fullanswersfollowonmain. |
| S06 | The complement yields the first lower bound; 1−q≤e^εp+δ→q+e^εp≥1−δ. | E06 | M;3 | ShowP0(Sᶜ)→P1(Sᶜ)direction; notq≤e^ε(1−p)+δ. |
| S07 | The rejection event yields the other lower bound; 1−p≤e^εq+δ→p+e^εq≥1−δ. | E06 | M;3 | ShowP1(S)→P0(S)direction. |
| S08 | Read both inequalities in error coordinates; plotorannotatedpairshowsp/qcannotbothbesmall. | E06 | D;3 | Necessarycondition; no fulldomainclaim. |
| S09 | Check the algebra before interpreting it; substitutingε0,δ0recoversp+q≥1. | E06 | M;1.5 | Noteslabeloriginalsolution'sdirectionerror; sourcefileunchanged. |

## B. Vacuous guarantee — 10min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S10 | Vacuous guarantee; section02 examines an edge case, not a usefulprivacysetting. | E06 | Sec;0.5 | δ1explicitboundaryextension. |
| S11 | Part(b): substitute epsilon zero and delta one; originaltask andstudentattempt. | E06 | C;4 | Askwhatp=q=0beingallowedmeans. |
| S12 | The constraints reduce to nonnegativity; p+q≥0imposesnoprivacyrestriction. | E06 | M;3 | Bothboundscoincide; perfecttestspermittednotuniversallyexistent. |
| S13 | A vacuous guarantee makes no prediction about a particular mechanism; compareidenticaloutputlawsanddisjointlaws,bothallowed. | E06 | D;2.5 | Schematicexamples, answeronthemain;noaddedhistoricalpart. |

## C. Finite mechanism — 25min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S14 | Finite mechanism; section03 uses the exam's two output laws. | E06 | Sec;0.5 | Twodatasetsformthestipulateddomain. |
| S15 | Three outputs specify the entire experiment; tablez0/1/2, P0(.5,.5,0),P1(0,.5,.5). | E06 | C;2 | Originalnumbers; compacttablefitsbudget. |
| S16 | Part(c): compute the errors for S={1,2}; highlightrejectionandacceptanceregions. | E06 | D;2 | Originaltask,p/qorientationvisible. |
| S17 | Try the two probability sums; studentattemptwithsamefiniteexperiment. | E06 | C;2 | Noanswerhiddenonlyinnote; solutionfollows. |
| S18 | The test has q=.5 and p=0; showonecalculationpererror. | E06 | M;2 | TPR1doesnotmeanFPR0. |
| S19 | Part(d): find an event that rules out pure DP; originaltask andstudentattempt. | E06 | C;3 | Finiteεqualifierpresent. |
| S20 | A zero-probability counterpart defeats every finite epsilon; event{2}requires.5≤e^ε·0. | E06 | M;2 | Probabilityofevent, notundefinedratio. |
| S21 | Part(e): find the smallest delta at epsilon ln2; originaltaskandstudentattempt,requirelowerandupperbounds. | E06 | C;4 | Onewitnessgivesonlynecessity; all-eventproofneeded. |
| S22 | The singleton forces delta at least one half; {2}givesδ≥.5. | E06 | M;1.5 | Also{0}inreverseinnotes. |
| S23 | No event exceeds one half in the forward direction; per-outputexcessP1−2P0=(−1,−.5,.5). | E06 | M;2 | Any subsetsum≤sumpositiveentries=.5; explainwhynotjustchecksingletons. |
| S24 | The reverse direction has the same maximum; P0−2P1=(.5,−.5,−1),soδmin=.5. | E06 | M;2 | Bothdirectionsprovedforentiretwo-inputdomain. |
| S25 | The computed test satisfies both bounds; q+2p=.5≥.5 andp+2q=1≥.5. | E06 | M;2 | Showboth, notonlytightone; no newexercise. |

## D. Solution checks — 5min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S26 | Solution checks; section04 identifies reusable proof checks. | E06 | Sec;0.5 | Foursectionscomplete. |
| S27 | Direction, complement and quantifier carry the proof; threecheckmarks tiedtoparts(a),(d),(e). | E06 | C;2 | Distinguishnecessarywitnessfromsufficientall-eventbound. |
| S28 | The historical prompt is preserved, its proof step repaired; sourcemapQ2PDFpp2–4andadaptationnote. | E06 | C;1.5 | Do not labelTeXcommentProblem3astheexamnumber. |
| S29 | Questions; close thehistoricalhour. | E06 | End;1 | Noextraassignment. |

# P3 — w08-loss-lira.html

## A. Loss attacks — 15min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S01 | From loss attacks to LiRA; use reference scorelaws to interpret membership evidence. | E07–E12 | Title;0.5 | 120minrigorouslecture;LiRAexpandedonmain. |
| S02 | From a useful score to a fitted test; contents: Loss attacks / A limited gap theorem / Reference intuition / LiRA derivation / ROC example / Synthesis. | E07–E14 | TOC;0.5 | Sixmatchingdividers. |
| S03 | Loss attacks; section01 motivates whytrainingmaychangea score. | E07 | Sec;0.5 | Noassumeddeep-learningexpertise. |
| S04 | A classifier assigns probability to each label; x→model→probabilityvector,knowntrueyselectsoneentry. | E07 | D;3 | Define supervisedtrainingversusprediction; confidenceistrue-labelnotmaxclass. |
| S05 | Cross-entropy turns true-label confidence into loss; ℓ=−lnp,0<p<1, withtwoillustrativeprobabilities. | E07 | M;3 | Lowerlossmeanshighertrue-labelprobability; no boundednessclaim. |
| S06 | A simple membership rule thresholds loss; predictINifℓ≤t,displaythescore/decisionworkflow. | E07 | D;3 | Stateorientationandoperatingthreshold; not universaloptimality. |
| S07 | Low loss alone is not proof of training participation; overlappingIN/OUTloss schematicwithsame-low-lossregion. | E07 | Fig;4.5 | Schematicnotpaperdata; examplescanbeeasyevenwhenunseen. |

## B. A limited gap theorem — 25min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S08 | A limited gap theorem; section02 states exactlywhat one loss-based attack guarantees. | E08 | Sec;0.5 | Not anupperboundonallattacks. |
| S09 | This experiment samples a training record or a fresh population record; S∼P^n,h=A(S),thenzfromSorfreshP. | E08 | D;3 | FreshdrawnotconditionedoutsideS;IN=1relabellingdeclared. |
| S10 | The generalization gap averages two risks; Rtrain andRpop withouterexpectationoverS/modelrandomness,Δ=Rpop−Rtrain. | E08 | M;3 | Notfixedtrainingsetrisk; defineuniformindexifduplicates. |
| S11 | The theorem needs bounded loss; require0≤ℓ≤B,0<B<∞,contrast0–1losswithrawcross-entropy. | E08 | C;2 | Clippedlossisadifferentscore; notboundedbywishfulassumption. |
| S12 | Turn bounded loss into an IN probability; independentcoinacceptswithφ=1−ℓ/B. | E08 | D;2 | Showφ∈[0,1]; notdeterministicthresholdattack. |
| S13 | This attack's signed advantage equals the normalized gap; theoremJ=Δ/Bunderthestatedexperimentandbound. | E08 | C;2 | Noabsolutegap/nouniversalmaximizerclaim. |
| S14 | Training draws give power one minus training risk; E[1−ℓ/B]=1−Rtrain/B. | E08 | M;2 | Firstshortproofstep,conditionandlinearityclear. |
| S15 | Fresh draws give size one minus population risk; E[1−ℓ/B]=1−Rpop/B. | E08 | M;2 | Secondshortproofstep,correctexperiment. |
| S16 | Subtracting the rates proves the theorem; J=(Rpop−Rtrain)/B. | E08 | M;2 | Thirdstep,noextraoutlineceremony; exactsignedidentity. |
| S17 | A positive gap supplies one successful attack; gap→constructedadvantage implicationdiagram. | E08 | D;3 | Doesnotreverseintoprivacyguarantee;smallgaponlyweakens thisattack. |
| S18 | Equal means need not imply equal score laws; syntheticINloss0/1equiprobable,OUTloss.5haveequalmeansbutdifferentdistributions. | E08 | Fig;3.5 | Labelabstractscore-lawcounterexample,notconstructed iidlearner; notanothergeneralizationtheorem. |

## C. Reference intuition — 10min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S19 | Reference intuition; section03 asks how this same example behaves when excluded. | E09 | Sec;0.5 | Entireblock10min,noabstractcalibrationunit. |
| S20 | Repeat training to measure a record's two score laws; sample random half-dataset subsets, train1,024models, group each record's losses byIN/OUT. | E09 | D;2.5 | ExplainFigure3studyprocedurebeforeitsresult; this is not yet theLiRAfittingalgorithm. |
| S21 | Difficulty and membership separation are different; readCarliniFigure3'sfourCIFAR-10lossdistributions. | E09 | Fig;4 | Paperfigure,keyloss/logscale/counts/redINblueOUT;1,024modelssetup innotes/captionasneeded. |
| S22 | The same observed score can carry different evidence; two syntheticrecord-specificIN/OUTreferenceplotsmarkthesames3. | E09,E12 | Fig;3 | Parameters(μO,μI)=(0,2)and(3,5),σ1; schematictheoretical, notFigure3data. |

## D. LiRA derivation — 40min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S23 | LiRA derivation; section04 turns reference comparisons into a fitted likelihood ratio. | E10–E12 | Sec;0.5 | Methodbeforeanymethodresult. |
| S24 | Reference models approximate repeated training worlds; define shadowmodel andknowntrainingrecipe/distribution assumptions. | E10 | D;2 | Notaccesstoactualprivatetrainingset; mismatchisknownlimitation. |
| S25 | Include or exclude the target while training references; Algorithm1schematicDattack∪{z}versusDattack\{z}. | E10 | D;2 | Do not falselyclaimidenticalsizes; batchingalternativeonlyinnotesifneeded. |
| S26 | Collect two score samples for this record; INmodelstoonecollection,OUTmodelstoanother. | E10 | D;2.5 | Same(x,y)throughout; trainingrandomnessanddatasetsvary. |
| S27 | The relevant confidence is the true-label probability; p=fθ(x)y fromtargetandreferencemodels. | E07,E10 | M;2.5 | Notmaxpredictedprobability; knownlabelandqueryaccessassumptions. |
| S28 | Logit scaling changes the score coordinates; s=ln[p/(1−p)],0<p<1. | E11 | M;3 | Useℓforloss,sforlogit; monotonictransformdoesnotprovenormality. |
| S29 | The paper motivates Gaussian fitting empirically; readFigure4confidence,lossandlogitpanels. | E11 | Fig;2 | Fullkeyencodings/axes; exampleonly,notuniversalGaussianguarantee. |
| S30 | Fitted parameters are estimates, not known laws; sampleclouds→μhatI/σhatI,μhatO/σhatO. | E10–E11 | D;2 | Positivevariance required; degeneratefitneedsdiagnosis, notdivisionbyzero. |
| S31 | Query the target model after fitting the reference laws; mark its singleobservedscores_obsagainstthetwofitted densities. | E10 | D;2 | Targetobservationisnotareferencefitparameter; sameexample/transformandaccess. |
| S32 | Analyze an exact Gaussian toy before trusting a fit; sOUT∼N(μO,σO²),sIN∼N(μI,σI²),positiveSDs. | E12 | C;2.5 | Switchfromestimatedmethodtoexactillustrativemodelexplicit. |
| S33 | Write the two normal densities at one score; densityformulaandIN/OUTparametersidentified. | E12 | M;2 | No extra unrelatedformula; normalizerandvariancecorrect. |
| S34 | Taking the ratio yields a quadratic log score; displaylogΛ=ln(σO/σI)+(s−μO)²/(2σO²)−(s−μI)²/(2σI²). | E12 | M;3 | Allterms/signscorrect; unequalvarianceonlystatedquadratic,notintervaltaxonomy. |
| S35 | Equal variances cancel the normalization term; setσI=σO=σ>0andshowdifferenceofsquares. | E12 | M;2.5 | Firstequalvariancealgebrastep,meansmaydiffer. |
| S36 | Expanding the squares makes the score linear; logΛ=(μI−μO)[s−(μI+μO)/2]/σ². | E12 | M;2 | Secondalgebrastepfullyexpandedinnotes. |
| S37 | Higher scores favor IN only under a mean-order assumption; μI>μOincreasing,μI<μOdecreasing,equalitynodiscrimination. | E12 | D;2 | Threecasesinonecleanlinear-coefficientexhibit; nofalseuniversalsign. |
| S38 | The same confidence yields different likelihood ratios; ats3firstrecordlogΛ4,secondlogΛ−2. | E12 | M;2 | Syntheticparametersrecalled; ratiosnotposteriorprobabilities. |
| S39 | Choose the decision threshold for the desired false-positive rate; logΛ>k, k set by the OUT tail, for0<a<1 and distinct nondegenerate Gaussian laws. | E10,E12,E19 | D;2 | State the nonidentical-law premise on main; note identical laws need a coin to attain interior size. k is not automatically0; no universal positive-k claim. Keep ratio/posterior distinction. |
| S40 | The fitted test is only as faithful as its reference laws; fittedGaussian→prediction→independentcheck. | E10,E14 | D;2 | No exactNPoptimality claimunderfitting/mismatch. |
| S41 | LiRA's method is a five-stage chain; referenceworlds→scores→fit→ratio→threshold. | E10 | D;1.5 | Onealgorithmrecap,notanewcalibrationlesson. |

## E. ROC example — 20min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S42 | ROC example; section05 follows one exact Gaussian toy to a low-FPR operating point. | E12 | Sec;0.5 | Not a reportedbenchmarkresult. |
| S43 | Fix the two laws before choosing a threshold; μO0,μI2,σ1,logΛ=2s−2. | E12 | M;2.5 | Samefirstrecordtoy; higher-scoretestvalidbymeanorder. |
| S44 | A target FPR determines an OUT quantile; a=.001,c=Φ^−1(.999)≈3.090232. | E12 | M;3 | Rejects>c; defineΦstandardnormalCDF,approximationlabel. |
| S45 | The IN tail gives power at that threshold; TPR=1−Φ(c−2)≈.137805. | E12 | M;3 | Differentiate0.1%FPRfrom13.78%TPR; theoreticalnotempirical. |
| S46 | Varying the threshold traces a theoretical ROC; plotexactE12curve,marka=.001point. | E12,E15 | Fig;3 | FPR/TPRaxes,low-FPRviewandchancekey; no fabricatedpaperperformance. |
| S47 | Zero observed false positives can still occur at nonzero FPR; independent m1000,a.001 givesP(noFP)=.999^1000≈.368. | E14,E20 | M;3 | Empirical FPR is0, population FPR need not be0. No confidence-interval proof. |
| S48 | Keep fitting, threshold selection and final evaluation distinct; workflowannotatesdatarolesandreportedoperatingpoint. | E14 | D;3 | Per-recordtoyversuspooledempiricalROCclearlydistinguished. |
| S49 | Gaussian tail estimates still require validation; contrastmodel-impliedFPRandheld-outobservedrate. | E10,E14 | C;2 | NeitheronitsownprovesDP; referencecostandmismatchinnotes. |

## F. Synthesis — 10min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S50 | Synthesis; section06 returns to what the score comparison establishes. | E07–E14 | Sec;0.5 | Sixsectionscomplete. |
| S51 | The practical chain preserves three separate claims; lossissignal, gapgivesoneattack, LiRAfitsreferenceevidence. | E07–E12 | D;3 | Do not combineintooneprivacycertificate. |
| S52 | A defensible report states the experiment and operating point; compactreportcardaccess/referenceassumptions/FPR/TPR/uncertainty. | E10,E14 | C;3 | Atmostfivebodyelements; nounsupportedperformancepromise. |
| S53 | Reference comparison is enough here; retainIN/OUTmodelingandfalse-positivevalidation,excludeprobability-calibrationtheory. | E09–E14 | D;2.5 | AnswersC15withoutremovingmethodsubstance; no newtopic. |
| S54 | Questions; close theloss-to-LiRAargument. | E01 | End;1 | No newbenchmark/extension. |

# P4 — w08-problems.html

## A. Supplied experiment — 10min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S01 | Proving the likelihood-ratio test; historicalHW4Q1(b–c),60min. | E13 | Title;0.5 | Originaltaskandadaptationclearlyidentified. |
| S02 | From a sign argument to uniqueness; contents: Supplied experiment / Optimality / Uniqueness / Solution checks. | E13 | TOC;0.5 | Fourmatchingdividers. |
| S03 | Supplied experiment; section01 fixes hypotheses and the thresholdpremise. | E13 | Sec;0.5 | Noexistenceexercise. |
| S04 | Translate the homework's notation; originalα=size,β=power; hereα=size,π=powerandFNR=1−π. | E13 | D;2.5 | Explicitβcollisionresolvedonmain. |
| S05 | A positive exact-size threshold is supplied; continuousp0,p1,p0>0,α0∈(0,1),τ*>0,P0(Λ>τ*)=α0. | E13 | C;2 | Mainassumptionsallvisible;splitifneededwithoutfontrescue. |
| S06 | We solve parts b and c, not the original existence claim; adaptedpremise→optimality/uniquenesstaskmap. | E13 | D;1 | NotesexplainG0rangeissue; do notteachfalsepart(a). |
| S07a | A Gaussian example satisfies the supplied premise; N(0,1) versusN(1,1), Λ=e^(T−.5), τ*=e^.5, α0≈.158655, power.5. | E13 | M;1.5 | Preserve current ID; illustration not original HW data. |
| S07b | The Gaussian test rejects above t=1; density figure labels size and power regions. | E13 | Fig;1.5 | Same laws/threshold as S07a; keep correct axes and encoding. |

## B. Optimality — 25min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S08 | Optimality; section02 compares against every test within the sizebudget. | E13 | Sec;0.5 | No restrictiontothresholdcompetitors. |
| S09 | Part(b): prove the supplied test has maximal power; originaltaskwithφ∈[0,1],α(φ)≤α0. | E13 | C;3 | φ*definitionandgoalavailable; suppliedτ*>0. |
| S10 | Try the pointwise sign argument; timedstudentattemptwithI=(φ*−φ)(p1−τ*p0)hint. | E13 | M;7 | Solutiononfollowingmainpages; canpausehere. |
| S11 | Signs first, integration second; proofoutlineabove/below/tie→integrate→sizeconstraint. | E13 | D;1 | Five-step proofoutlinematchessteps. |
| S12 | Above the threshold the product is nonnegative; φ*=1,φ≤1,p1−τ*p0>0. | E13 | M;2 | Eachfactor'ssignexplicit. |
| S13 | Below the threshold the product is nonnegative; φ*=0,φ≥0,p1−τ*p0<0. | E13 | M;2 | Negative×negative,notwronginequalitydirection. |
| S14 | At equality the product is zero; densitydifferencevanishes. | E13 | M;1 | Includesallboundarypoints. |
| S15 | Integration separates power from size; Iintegral=π*−π−τ*(α0−α)≥0. | E13 | M;3 | Correctminussign; expandfullalgebrainnotes. |
| S16 | The size budget proves maximal power; π*−π≥τ*(α0−α)≥0. | E13 | M;3 | Explicitτ*>0,α≤α0; secondtermwordingcorrect. |
| S17 | Proof recap: pointwise signs control global power; labelledthree-stagechainfromsignstoconclusion. | E13 | M;2.5 | Recapfitsmathbudget, notrepeatedparagraph. |

## C. Uniqueness — 20min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S18 | Uniqueness; section03 asks where an equallypowerful test can differ. | E13 | Sec;0.5 | Almost-everywherequalificationessential. |
| S19 | Part(c): characterize another most-powerful test; originaltaskπ=π*,α≤α0,showagreementoffboundarya.e. | E13 | C;2 | Do notaskpointwiseuniquenesstakingallpoints. |
| S20 | Try the equality case of the same integral; timedstudentattempt. | E13 | M;6 | Hintnonnegativeintegrandandzero-integral; solutionfollows. |
| S21 | Equal power forces zero integral and exact size; 0≤∫I=−τ*(α0−α)≤0,thus∫I0andα=α0. | E13 | M;2 | Positiveτusedfortheexactsizeconclusion. |
| S22 | A nonnegative integrand with zero integral vanishes almost everywhere; connectintegralzerotopointwisea.e. | E13 | M;2 | Explainzero-measureexception,notpointwiseeverywhere. |
| S23 | Off the threshold the other factor is nonzero; I0forcesφ=φ*whereΛ≠τ*,a.e. | E13 | M;2 | p0>0supportsratioandP0-nullinterpretation. |
| S24a | The sign argument alone is silent on the boundary; contrast its three cases without yet claiming freedom for a feasible optimizer. | E13,E17 | D;1.5 | Count table-like rows in the body budget; distinguish a pointwise sign check from full constraints. |
| S24b | The supplied size forces zero on the boundary; ∫Bφp0=α0−P0(Λ>τ*)=0, henceφ=0 a.e.onB. | E17 | M;2 | Explicit conclusion on main, not only the note; φ≥0,p0>0. No residual positive-mass boundary freedom under this premise. |
| S25 | Here uniqueness holds almost everywhere; summarize the original off-boundary result and the boundary consequence of the supplied premise. | E13,E17 | C;2 | φ=φ* P0-a.e.on the whole space; not every point. Distinguish the original task from this immediate consequence; no general boundary theorem. |

## D. Solution checks — 5min
| ID | Proposed title; point and required exhibit | Evidence | Component; min | Acceptance / note emphasis |
|---|---|---|---|---|
| S26 | Solution checks; section04 isolates the assumptions that carried the proof. | E13 | Sec;0.5 | Foursectionscomplete. |
| S27 | Check signs, exact size and almost-everywhere language; threeproofcheckswiththeirequations. | E13 | C;1.5 | Nooverfullrecapchain;alreadyprovedratherthannewtask. |
| S28 | The supplied premise is an explicit adaptation; sourceQ1(b–c),dueJune8,2026,part(a)excluded. | E13 | C;2 | Historicalpromptandcorrectedpremisenotescomplete. |
| S29 | Questions; close thehistoricalhour. | E13 | End;1 | Noaddedassessment. |

# P5 — Shared surfaces and verification

1. Register the new decks in the leaf before drafting; no broken links to unbuilt files. After P1–P4 assembly and ID-only commit, refresh the leaf's argument/sections/page and IDmap, proof/prerequisite boundaries, historical provenance, exacttiming and figure/checkpaths. Refresh ancestoroutlines only for thisfolder and cumulativeacceptedcounts. Preserve existingfolder1/2numbers and all laterfolderstatuses; correct cumulative ancestor status to W1–W6 approved/integrated, W7–W8 in review, W9–W14 planned. Course OUTLINE line10 is explicitly in scope despite predating this child. Do not claim checks beyond what their actualcode verifies.
2. Reconcile Contents/dividernames and pagecounts, pairednoteorder/titles/IDs, footer/pagecounters, elapsedsectiontimes and recapnavigation. Mainpages must be self-contained; any namedcross-deckreference uses actualfile/title/ID and correctpage afterassembly. F09infirstfolder staysdeferred.
3. Create/run localnumericchecks E15. P1 verifiesfiniteNPsize/power,DPceilingexamples andBayescounts; P2enumeratesall8events/bothdirectionsandδmin; P3checksnormal-densityratioagainstclosedforms,correctquantile/TPR andzeroFPprobability; P4checksGaussianprovidedpremise andsign/equalityexamples. Includeassertionswithtoleranceswhereappropriate. Numericalverification supplements, not replaces, the completeproofs.
4. Render every mainpage. Inspect paperfigurelabels/crops, proofpageequationwraps, longqualifiedtheorems andtableelementcounts. Check allpairednotes atnormal/narrowwidth, includinglongsource/URL andderivationblocks. Lint is not evidenceagainstvisualoverflow. Recordcommands/actualpageschecked, not 'allpass'withoutscope.
5. Workreport must list everynewcommitSHA/purpose, exacthead/content/IDcommit, allpaths, per-packagecompletion, actualcounts/times, sourcepage→ID/page mappings, omissions/splits, sourcecorrections, deviations, checks/renderfindings and any unresolvedpremise/planissue. A changed argument/requiredcontent/fact/scope/teachingtime needs reviewerdecision before implementation, not a silent 'layoutchoice'.

## Targets and release gate
| Package | Main slides / paired articles target | Teaching minutes |
|---|---|---|
| P1 | 52 / 52 (current, before further fixes) | 120 |
| P2 | 29 / 29 | 60 |
| P3 | 54 / 54 | 120 |
| P4 | 31 / 31 (current, before further fixes) | 60 |
| Total | 166 / 166 (current, not a cap) | 360 |

These are targets, not caps. Necessary splits retain stableIDs, preserveproof/assumptions anddivideexistingminutes. No shrinkingfonts, equationlabels or canonicalproserhythm. The note/outline timing totals mustmatch120/60/120/60 evenafteradditionalpages.

Continue the existing childbranch `2026-12-23-privacy-w07-w08`, whose baseline remainsexactB; copy only thischild's reviewerrecords unchanged. Parentlivingupdates remain reviewer-side until the separately authorized parentintegrationcheckpoint. Do not rewrite acceptedhistory or changeparentbranch. Implement review-r1, commit thisfolder, then return completework-r2.md with exactpushedSHA and finding-by-finding dispositions. Review round1of3 is complete; two rounds remain. At mostthreechildreviewrounds. No childPR, parentintegration, folder4build, branchdeletion, mainupdate ormergeauthorized here. Afterapproval, a separatelyverifiedchild-log-onlycloseout andexplicitparentintegrationorder are required. Parentcourse remainsincomplete2/6integrated until thatgate.

ActualClaude/Codexsessionlimit only: checkpoint exactSHA/pendingwork/detectionUTC, stopthisfolder, arrangeparentv3'sone-shot+5hrecovery and reportthelimit; no busyretry. No actualsessionlimit orrecoverytimer exists atrelease. Everynewcommitpurpose/SHA must be reported toslides-review for Albert'sbriefSlackupdates.
