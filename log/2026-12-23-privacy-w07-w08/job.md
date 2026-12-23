job: 2026-12-23-privacy-w07-w08
size: large
deck: courses/privacy/lectures/03-membership-inference/ (four new main decks and four paired instructor notes)
audience / mode / duration: master's students; rigorous selected theory with explicit supervised-learning background; W7–W8 each120-minute lecture+60-minute historical problem session (360min total)
baseline: 5417ca56742d8a942b6279d742cfb02a2c472c72
id commit: 18f7991da135a53dec279358572414af765090bf (pushed, attribute-only verified)
branch: 2026-12-23-privacy-w07-w08 (created and pushed; initial log-only checkpoint 6927bef83250e7b9289b2ede26506646cfba85b0)
pr: none; child of 2026-12-23-privacy-14week-refactor, no separate PR
state: in-work
round: 1 of 3
albert decisions:
  - 2026-12-23 20:15KST C18 approves parentplan-v2 stages1–3; C19–C22 authorize sequential folders, per-folder commits, actual-limit five-hour recovery and brief Slack commit/limit updates. This stage4 plan implements that approval, without new curriculum/time/depth decisions.
  - Parent integration checkpoint5417ca56742d8a942b6279d742cfb02a2c472c72 independently verified as direct child of approved folder2 closeoutcb0b50567ffa6f01f03f3ecc365953e894feeaa7. Only parent job/evidence/work-r0-folder2 logs changed; frozenwork-r0 unchanged; remoteREST parenthead matches. Folders1–2 are integrated, courseincomplete2/6. All reviewed teaching content/history preserved.
  - Complete plan-v1.md releases ONLY folder3. Four pairs target51/29/54/29=163main and163notearticles,120/60/120/60min. IDs/counts/layouts are targets; necessary splits preserve minutes and required content. Source/figure/numerical/solution evidenceE01–E16; unchanged original requestsC01–C22.
  - Keep W7 Neyman–Pearson proof and DP testing bounds. W8 retains one bounded-loss gap theorem and scalar onlineLiRA with Gaussian derivation, only10min per-record reference intuition, no standalone calibration. M26Q2(a–e) and adaptedHW4Q1(b–c) fill historical hours; no invented historical questions.
  - Corrections: M26Q2(a) solution must use the correct DP event/direction; both error inequalities and all-event delta bound are proved. HW4Q1(a) remains omitted; provide a positive exact-size threshold for(b–c). Explicitly distinguish fixed-neighbor, population-draw and reference-training experiments, signed advantage, power/FNR notation, boundedloss versus rawcrossentropy, fittedmodel versus trueGaussian guarantees.
  - Teaching scope only03-membership-inference plus scoped ancestor OUTLINE updates and folder-local assets/checks. Preserve acceptedfolders1–2, allbackup content, exam/overleaf/canonicalnotes, reference/sharedscripts; F09 remains deferred. Laterfolders4–6 held. Parentbranch unchanged during this child build; initial log copy onlythischild's four reviewerrecords.
  - Work order: create/push child branch from exactbaseline, copy records unchanged, build/commit thisfolder and report every newcommitSHA/purpose. Return completework-r1.md and exactpushedSHA for fullreview. No parentintegration until separate approvedcloseout gate; no childPR, mainupdate, merge, forcepush, rebase, squash or deletion.
  - No actual Claude/Codex sessionlimit detected, no recoverytimer. On an actual limit, checkpoint exactstate and follow parentplan-v3's +5hour protocol. Albert has not authorized any merge.

  - 2026-12-23 23:40KST: branch checkpoint6927bef83250e7b9289b2ede26506646cfba85b0 independently verified as direct child ofbaseline5417ca56742d8a942b6279d742cfb02a2c472c72. Exactly four added childlogrecords, byte-identical before this header update; REST childhead matches. No teaching changes or content review yet. Build reported starting; remainin-work round0/3 awaiting completework-r1 with exactpushedSHA. Laterfoldersheld; no actualsessionlimit/timer.

  - 2026-12-24 00:06KST local checkpoint: four package drafts and merges throughb08b2c6cfdd029054943ab33b4f5a46f7d5539c8, then ID-only18f7991da135a53dec279358572414af765090bf, independently checked structurally. All changed paths since6927bef are within03-membership-inference. Removing only newdata-slide-id attributes reproduces all eight priorHTML files byte-for-byte. Paired unique main/note ID sequences match52/29/54/31=166each. This is not content/visual approval or finaltiming verification.
  - New local commits:6dd64303a0a102bd3cae56b1b00fdc8b8c23a07e leafregistration; a8307010c4e2d3a5299c410fd6dee39ae2595c06 P1W7lecture; adb49c3b193ec337647b8f77bb64df58496d1cf5 P2W7problems; 02356aca946155f65108afef1ab98c21419645e1 P3W8lecture; fb1df5e36aafa34e2b4300e5c644604fed557017 P4W8problems;8b478bc00c1166a5a6c8fece6ffafd33177fe985/b59f0d2108b660def9764b575bc6f895f583ffe6/feb0f1e6726b8e34e82de3cca67a3b53e28ee203/b08b2c6cfdd029054943ab33b4f5a46f7d5539c8 mergeP1/P2/P3/P4;18f7991 IDs only.
  - Builder reports packagechecks pass; outlines/fullrender/work-r1 still pending. Nothing new pushed since6927bef, explicitly reported; no new push claimed or verified. Remainin-workround0/3, awaitcompletework-r1exactpushedSHA before fullreview. Laterfoldersheld; no actualsessionlimit/timer. Refresh thischildlivingheader atnextpush; do not copyparentlivingrecord.

  - 2026-12-24 00:13KST: fullwork-r1 received at77b1c0cc6e373813287c3986d0aaebb576dcda07, content e0777029747dafe86f21dee2d56633c2f37c6934. RESTchildheadmatches; allfourreviewerrecords byte-identicalbeforethisupdate. In-reviewround1/3; independentfullsource/note/visualreviewnowrequired. Builderflags boundaryfreedom andW7S37proofscope; decisionspendingreview. Newchecks406c4c2,outlines6d22635,figurelabelse077702,report77b1c0c; precedinglocalcommitsnowpushed. No parentintegration/laterfolder/F09/PR/limit/timer.


  - 2026-12-24 round1 completed: exactreview77b1c0cc6e373813287c3986d0aaebb576dcda07 (contente0777029747dafe86f21dee2d56633c2f37c6934), verdictrevise. Complete plan-v2 supersedesv1; E17–E21 appended, requestsunchanged. review-r1 lists blockingF01–F09 and nonblockingF10–F12. Repair rate/threshold/DP qualifications, HWboundaryconclusion, NP/AUCnotes, table budgets/rhythm and duplicate recap. Own planner boundary/recap corrections. Accept W7S37's3min independent-coin integral; HW4Q3staysW11.
  - Independentlyverified52/29/54/31=166main+166notes,360min; fourchecks/eightHTMLlintpass. All166mainpages rendered/visuallyread, allnotesread and widthtested430/1280; scopedoutlinelint0stale/2existingambiguitywarnings. Paperfiguresbyte-identical; M26PDFpp3–4reopened. No source edits byreviewer. No approval/integration yet.
  - Current work order: copy plan-v2/review-r1 and refreshed child living records unchanged, implement blockers and report all findings in work-r2 at exactpushedSHA. PreserveexistingIDs/time, allowcompliantsplits, re-renderchanged/neighbor/styleaffectedpages. P5explicitlyauthorizes stale cumulativeancestorstatusrepair; acceptedfolder1/2teaching/leafs remainuntouched. Do notcopyparentlivingrecords. Parentstill5417ca5,2/6integrated; folders4–6/F09/PR/mergeheld. No actualsessionlimit/timer.

## Sizing and records
Large because this is a new structural folder with two rigorous lectures and two historical-problem sessions. The approved parent audience/objectives/exclusions/evidence/argument/timebudgets supply stages1–3; plan-v1 is the complete stage4 work order. Maximumthree childreviewrounds; onlyblockingfindings cause another round. Reviewer never changes teaching sources or commits.

- requests.md: unchangedC01–C22 from parent, append-only.
- evidence.md: E01–E21, append-only; inspected local sources atbaseline and primarypapers with exactversions/locators, complete correctedsolution contracts and numerical inputs.
- plan-v1.md: frozen and superseded. plan-v2.md is the complete current plan; review-r1.md supplies the exact-commit findings.
- job.md: livingheader; next expected pointer is completework-r2.md at an exactpushedSHA. Final childapproval must be followed by verified child-log-only closeout before parentintegration.
