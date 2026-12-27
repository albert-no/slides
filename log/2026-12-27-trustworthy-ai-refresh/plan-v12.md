# Trustworthy AI refresh — plan v12: final course integration

## Changes since plan-v11 and authority

**This is the parent integration work order.** Albert's C24–C26 authorize continued completion without another routine outline-approval question. L13's single C26 extra pass is complete: review-r4 approves exact `6adfaa12bdcae5b70d9fd38215d2b38ecf6ffa28`, and owner independently verified own-log-only closeout **`ee26e609a91a2e50816a2b36a086f7fa09c1c9da`**. Its final technical supplement has12 frames, not11. All14 lectures now have approved teaching; all remaining child closeouts are eligible.

Continue **`2026-12-27-trustworthy-ai-refresh`** from frozen **`f781750171f2b76f57b30e35db03f61e558236ec`**, independently reverified remotely at this release's preparation. Preserve the original course baseline **`cb0133b7946147170060e7d581e9c3068ce5b5b5`**, all original archives and the separate lecture commit history. No child teaching rebuild, new source survey, new experiment, general design pass or new lecture is requested.

Audience remains mixed-background graduate working students, including nontechnical students. The14-topic sequence, concept-first engineering argument, motivation-first openings, one short ending, layered lecturer notes and essential qualified technical ideas are already approved. Integration makes those materials discoverable as one consistent course. L01 remains35 minutes; L02–L14 remain80 each. Optional supplements and historical material add no core minutes.

**Stages1–4 and slide-level specifications remain the approved child plans, final reviews and exact teaching artifacts below.** This plan supplies the formerly deferred shared package, resolves handoff alternatives, and defines final verification. No approval of the unseen integrated result or PR merge is implied.

## P1 — Adopt the exact approved histories

Slides alone performs git integration. Integrate these **exact tips**, not moving branch names, preserving ancestry and individual lecture commits. First adopt unchanged child trees; make the bounded parent edits in a separately identifiable commit afterwards. No squash, reset, force push, main update, branch deletion or PR merge. Unexpected conflicts or a different parent starting head are a plan issue: do not resolve by inventing teaching edits.

Prefix every child job below with `2026-12-27-trustworthy-ai-`. Records live at `log/<full-job-id>/` at the exact tip.

| Lecture / job suffix | Exact approved closeout to integrate | Final child review | Main / EN notes / optional tech |
|---|---|---|---:|
| L03 `lec03-membership` | `550f946472226912ece5155b7b6346d3edddb765` | review-r2 | 57 /57 /15 |
| L04 `lec04-memorization` | `03a6200825ab77c63dc98ea653b3c3fd3dc8f959` | review-r3 | 56 /56 /16 |
| L05 `lec05-unlearning` | `22aee5f823b2116e00a54c788c341f415d83c6a6` | review-r2 | 51 /51 /9 |
| L06 `lec06-hallucination` | `bd452c08c8cfd7d23ef48ccd55bb1f05323809c3` | review-r3 | 54 /54 /18 |
| L07 `lec07-alignment-failures` | `623dfff59e89f02f629ccb1a7cd703ef2db3f88c` | review-r3 | 49 /49 /9 |
| L08 `lec08-adversarial` | `7bccd95b58fc10703b9ae501f0937a879dc07523` | review-r3 | 50 /50 /13 |
| L09 `lec09-poisoning` | `4ea0a7eb0eebb33a24b7f0d62ba8c87ec236351f` | review-r3 | 52 /52 /14 |
| L10 `lec10-jailbreak` | `3090520c56a1861ff82a7bb7923813df6dc8346d` | review-r2 | 50 /50 /9 |
| L11 `lec11-synthetic-media` | `f3bea4c9815a4aaaabaabad25dee6f6eb0e25425` | review-r3 | 49 /49 /8 |
| L12 `lec12-fairness` | `0d8994482c29d10aa8442944cf51f89000fe0f15` | review-r3 | 58 /58 /23 |
| L13 `lec13-prompt-injection` | `ee26e609a91a2e50816a2b36a086f7fa09c1c9da` | review-r4, C26 exception | 49 /49 /12 |
| L14 `lec14-agentic-threats` | `0e0edcb5208765522a566ed300348048f6cfe92b` | review-r3 | 48 /48 /11 |

L01/L02 already present in f781750 remain byte-identical: **26/26/7 at35 minutes**, **58/58/22 at80 minutes**, respectively. Final course counts: **707 main frames,707 EN paired articles,186 optional tech frames across14 active supplements,1075 core minutes**. L14 additionally has48 current Korean articles plus52 explicitly historical articles and its Korean guide; these are not extra core frames. L07 historical Korean handouts retain their accepted notices/original backups.

**Exact adoption allowlist:** for each row, the complete path/status/blob delta returned by `git diff f781750171f2b76f57b30e35db03f61e558236ec <exact-tip>` is the authorized import, including that child's own tracked records. The12 non-log path sets are disjoint (217 distinct paths), with no foreign child logs. This is an exact finite set defined by immutable git objects, **not** authority to make arbitrary changes under those directories. Every adopted blob must equal its listed tip before P2/P3. Keep all frozen child plans/reviews/work reports unchanged; do not refresh child logs merely for parent bookkeeping.

## P2 — Compose the shared catalogue once

One coordinator owns the overlapping OUTLINE edits. Read the **complete** handoff chains in Appendix A, not just the last work report or an old target count. References below are repo-relative and pinned to the frozen parent **f781750**; apply by heading/meaning, not blind line slices after insertion. Regenerate the resulting maps from actual files.

### P2a: root `OUTLINE.md`

1. **Course entry:37.** [judgment] Replace the transitional “L03–L14 … unrevised baseline” clause with the completed14-lecture refresh and actual35/80 pacing. Summarize the approved course argument/scopes coherently rather than concatenating12 child paragraphs. Preserve the mixed-background graduate audience,14 topics, concept-first core and optional technical discovery. Say the active lectures were reviewed; remove the blanket new-audit/lint claim covering untouched backups. Do not invent compulsory coding, activities, new prerequisites or a new figure survey. Preserve archive discovery and the separate rigorous-course counterpart.
2. **Homer lookup:109.** Replace the old undergraduate/power-table entry with L03's complete accepted concept-first released-averages/known-genome/NIH-access description; destination `courses/trustworthy-ai/lec03-mia.html:229`, S13/p8. Do not alter the adjacent rigorous privacy-course entries.
3. **Selected additional lookups.** Adopt the complete L03 error/base-rate, L04 extraction and L05 separated-unlearning rows from Appendix A. These formerly optional catalogue entries are selected here. Use L03 main:766 / tech:191–228; L04 main **:744** / tech:216–353; L05 main:275/:697/:842/:1049 / tech:112–159. The row labels must retain each source scope, not imply an operational procedure or a full technical treatment absent from the approved course.
4. Add exactly one L08 allowed-change/evaluation/certificate row; all **six L09** semantic rows and **seven L11** semantic rows in Appendix B. Locate these in the relevant Trustworthy-AI lookup area, not the unrelated information-theory “Lecture9” row. Preserve existing L01/L02 entries:193–196.
5. **Supplement row:197.** Current catalogue = **14 active `lec01tech.html`–`lec14tech.html` supplements**; historical backup supplements are separate. Replace “15 supplements.” Describe them as optional technical definitions/measurement checks/derivations within their actual scopes, not a promise that retired algorithms remain taught.
6. **Governance row:198.** Keep explicitly archival/optional and dated, not current legal guidance. No legal-policy update or historical backup rewrite is authorized.

### P2b: `courses/trustworthy-ai/OUTLINE.md`

1. **Opening:8–11 and module row:33.** [judgment] State the final35/80-minute course and remove unrevised-child status. Keep L02's three3-minute browser demonstrations within80; no required student activity. L14 is the finale **“bounded delegation with evidence,”** not a course-wide checklist ending. Retain module order/topics. Update the reading-guide line count if retained; prefer a truthful heading-navigation instruction over an obsolete total.
2. **Lecture index:42–53 and technical index:77–88.** Replace every L03–L14 row from the complete handoffs with the exact final counts above and accepted scope. Keep L01/L02. All current index/header/section-range/counter descriptions must agree; approved HTML counters already do and are not edited by this package.
3. **Notes/IDs:55–62 and L01 note-status clause:181.** Current lectures use Message → Explanation → Details/sources, preserving qualifiers and minutes. State stable retained/new/split/retired IDs and actual page order, not S01…SNN. Keep the November15/27 descriptions and “no split in that pass” as **dated history**, clearly separated from current guidance. Replace the stale sentence claiming L03–L14 still use the old note template. Do not falsify or globally rewrite historical IDs.
4. **Insert complete L03–L07 detailed leaves**, in lecture order after L02 and before old L08:241. These sections do not currently exist. Each needs the accepted argument/audience, full block table and actual file-start locators, count/budget, source/figure/provenance/checker scope, layered-note description, complete optional-tech map and retained/retired lineage. The whole inherited handoff is required—not only a new count or topic paragraph.
5. **Replace complete existing active leaves**, preserving literal `## lecNN-….html` headings: L08:241–303; L09:304–372; L10:373–469; L11 heading:470/body:471–552; L12:553–628; L13:630–699; L14:700–765. Stop before the next named heading. Appendix A's complete proposals, final maps and substitutions control. Do not leave old source/figure/current-tech catalogues or competing October rebuild descriptions after a partial replacement. Concise dated history may point to the exact frozen pre-refresh section; it must not remain active lesson guidance.
6. **Source inventory bullets:117–123.** Apply complete L03/L06/L08/L09/L10/L12 replacements from Appendix A, including **all** of L12:121 (not just its opening). Current crops/charts and provenance must match the actual child assets; retired assets stay stored but are not advertised as current. Label the section as dated history plus explicit current selections as appropriate rather than implying refreshed bullets were all selected in July. L10's13-image old inventory stays historical, current six crops separately named. L12's former-fairness GenderShades/Bianchi tail must not identify the current agentic-threats lecture as that old fairness deck. L06 retired Vectara HHEM is not current content.
7. **L02 provenance:220.** Replace bare `SOURCES.md` with unambiguous `figs/lec02-privacy/SOURCES.md` (or full repo-relative path). This is a shared metadata-path correction only. Qualify new child ledger basenames similarly.
8. **History/discovery:94,103,106–107 and backup opening:769–774.** Keep original archive discovery. L07 handouts are historical optional October2026 texts with pre-refresh body-page references; point current study discovery to the accepted note IDs, not old numeric ranges. L14's52-frame backup is historical provenance/outside80, **not current optional technical coverage**; current supplement is `lec14tech.html`. Preserve backup section/body inventory, Korean historical appendix and existing provenance notices. No change to backup teaching files.
9. **Whole-leaf safeguards.** Use L06's explicit18-tech map and nonconsecutive IDs; L09 **14**, L12 **23**, L13 **12**, L14 **11** everywhere. L11 has per-frame budgets plus five-block pacing, not elapsed-boundary clocks. L09 has17 optional filename-plus-ID/page/title locators, not frame-jump links or elapsed clocks. L12 has36 destination-bearing note entries/64 ID-page mentions plus generic header, not37 entries. L13's active originalS13 descendants are S13a/S13b/S13ca/S13cb; intermediateS13c split in R4. L14 current48 versus historical52 must stay distinct. L08 invalid-certificate probability is **at most alpha**, not the reverse.
10. Final link/map checks must confirm the **meaning** of every changed topic locator, not only existence/in-range lines. Section Location columns point to frame openings; preserve valid inline conventions. Refresh any note/guide line maps affected by P3, even if only a prose link was added.

### P2c: one historical-prerequisite clarification

**`talks/261128yonseimath/OUTLINE.md:79–82` only.** [judgment] Keep the separate rigorous privacy-course pointer and the talk's own lunch/coin-example description. Clarify that the conceptual L11 S15–S20 reference is **historical reuse from `95df062f8f980c686f0ef45974ebd3f626ff79d2`**, not a prerequisite promise about current refreshed L11. Do not retarget it to new L11 IDs, restore excluded mechanisms, edit the talk body or remove unrelated course text. The accepted L11 review supersedes the earlier simple “drop clause” alternative.

## P3 — Bounded current L14 navigation only

The current lecture is self-contained. These are instructor-note/guide locators, **not new slides, recall content, source studies or core minutes**. Preserve Message/explanation/claims and all unchanged source links. Name the topic and supply filename plus actual ID/page/title; do not invent a fragment that promises a direct frame jump. Korean wording should be natural and preserve the same distinction.

Authorized files: `courses/trustworthy-ai/lec14-agentic-threats-note.html`, `lec14-agentic-threats-note-ko.html`, `lec14-agentic-threats-guide-ko.html`, only the current spans specified below. All locators are at approved L14 tip0e0edcb; update final maps if physical lines move. No L14 main/tech/figure/checker edit.

**Selected navigation policy [judgment]:** the existing L05 topic-only prose is already correct; this package deliberately makes its destination easier to find, not repairs a false claim. The English privacy addition is **only a topic locator** beside its accepted “not automatically private” sentence: do not import a new explicit DP claim from the Korean explanation. Keep the existing Korean privacy statement unchanged apart from its vague course locator.

| # | Current exact consumer at L14 closeout | Required narrow replacement / addition |
|---:|---|---|
| 1 | `lec14-agentic-threats-note.html`, S96/p5:78 | Preserve both existing claims; append a course locator to **Lecture13 S06/p5, “Source authority distinguishes the problem,” and S47b/p44, “Reduce unnecessary authority first,” in `lec13-prompt-injection.html`**. These are two distinct topics: source authority and limited tool grant. |
| 2 | `lec14-agentic-threats-note-ko.html`, S96/p5:267 | Expand only the existing `지난 강의(lec13-prompt-injection.html, 프롬프트 주입)` locator to the same **13강/file/S06·5쪽/S47b·44쪽/exact titles**. Preserve its explanation and the preceding least-authority definition:266. |
| 3 | `lec14-agentic-threats-guide-ko.html`, G1:143 | Expand the existing previous-lecture parenthetical to the same final **L13 file/two IDs/pages/titles**. Preserve G1:142's definition and current limits; this is not measured prevention evidence. |
| 4 | `lec14-agentic-threats-note.html`, S61a/p17 Details:203 | Between the existing sentences add only: **“For the privacy counterpart, see Lecture02, S61b (p.55), ‘Synthetic Data Still Needs Privacy Protection’ (`lec02-privacy-dp.html`).”** Keep the controlled-study sentence and source citation. Do not attribute the privacy recall to the Cloud learning paper or add a new DP assertion. |
| 5 | `lec14-agentic-threats-note-ko.html`, S61a/p17:428 | Replace vague `앞선 강좌 내용` with a grammatically natural locator to **02강 S61b(55쪽), “Synthetic Data Still Needs Privacy Protection”, `lec02-privacy-dp.html`**. Preserve the existing privacy/learning distinction. Current L14 article remains S61a; S61b is the target's ID. |
| 6 | `lec14-agentic-threats-guide-ko.html`, G3:202 | Replace vague `앞선 강좌의 요점` with the same **L02 file/S61b/p55/title**. Preserve the parameter-update versus potentially lasting runtime-effects distinction. |
| 7 | `lec14-agentic-threats-note.html`, S71/p25 Details:273 | Preserve citation/current contrast; append **Lecture05 S14c(p.7), “Filter the Released Answer”, `lec05-unlearning.html`** as the course locator. Do not duplicate it in the self-contained Explanation:271. |
| 8 | `lec14-agentic-threats-note-ko.html`, S71/p25 Explanation:520 | Expand its existing unlearning-file parenthetical to **05강/file/S14c·7쪽/“Filter the Released Answer”**. Keep training/runtime and unchanged-model wording. |
| 9 | Same KO article, Details:522 | Because #8 now states a page, remove only **`쪽 번호 없이 `** from the sentence describing the recall; retain **`…언러닝 강의의 요점을 내용으로 이어받은 것입니다.`** No learning claim changes. |
| 10 | `lec14-agentic-threats-guide-ko.html`, G3:236 | Expand its unlearning parenthetical to the same **L05 file/S14c·7쪽/exact title**. Preserve local training/runtime distinction and the existing G1 reference; no extra L13 tutorial. |

Exact target checks: L02 atf781750 **S61b/p55:1835**; L05 atitsP1tip **S14c/p7:206**; L13 atitsP1tip **S06/p5:131 and S47b/p44:956**. Target titles are given above. The first is the synthetic-curation/privacy discussion, not neighbouringS61a; L05 is output filtering with weights unchanged, not weight removal or locating copies. No current L01 page/ID consumer survives, so no L01 navigation insertion is needed. These locators are instructor-document navigation only; all main slides remain self-contained.

Retired baseline L14 references are **not tasks to recreate**. L03 audit/rate and L05 weight/copy-map paragraphs that no longer exist remain retired. Current L07–L10 and L11/L12 old wrap-up references were removed with the approved rewrite; do not insert a recap to host them. Existing topic-only L10 note scope distinctions pointing toward L13 remain valid and need no new page locators. Preserve self-contained current statements that do not need navigation.

## P4 — Preservation, verification and records

### Scope boundary

Beyond the exact P1 adoption union, new non-log modifications are restricted to these **six** paths and their specified spans:

- `OUTLINE.md`
- `courses/trustworthy-ai/OUTLINE.md`
- `talks/261128yonseimath/OUTLINE.md`
- `courses/trustworthy-ai/lec14-agentic-threats-note.html`
- `courses/trustworthy-ai/lec14-agentic-threats-note-ko.html`
- `courses/trustworthy-ai/lec14-agentic-threats-guide-ko.html`

No new asset, source ledger, generator, checker, script, reference/CSS, main/tech slide, sibling teaching, talk body or backup body change. Read-only audits may run in scratch. If the integrated result exposes a genuine problem beyond this allowlist, report the exact issue rather than changing accepted teaching opportunistically.

**Must preserve:** `backup/2026-12-27-trustworthy-ai/` with **283 original payloads plus README.md/INVENTORY.tsv =285 tracked paths**; L07's two additive originals in `backup/2026-12-27-trustworthy-ai-handouts/`; L14's39-path additive archive (37 originals plus two manifests) in `backup/2026-12-27-trustworthy-ai-lec14-korean/`. Preserve L01's intentional read-only old Vend-image reuse. Leave historical future-AI talk EN/KO clauses at fixed provenance **`467cf0630d25ec9929c9e1e87cea901224637487`**, with no redundant current notices. All historical L14 b01–b52/guide#ba bodies and links remain history, not current page consumers.

**Explicit owner choices:** leave `backup-governance-note.html:72` and all other governance/fairness historical bodies unchanged; they are archival, not a current rigorous-treatment promise. Former fairness `lec13tech` references do not become current prompt-injection links. Preserve dated DESIGN_SYSTEM examples and unrelated other-course “Lecture9” references. Current discovery should distinguish these histories; no blind number/filename replacement. Optional earlier child preferences not taken at approval remain deferred, not integration blockers to “fix.”

### Required checks before work-r3

1. Prove frozen-parent ancestry and inclusion of all12 exact child tips. Compare the adopted union against the actual final tree: all differences beyond exact child blobs must be the scoped six-file patch and permitted parent records. Confirm every imported child's own records/frozen files are unchanged.
2. Prove all original/additive archive blobs and historical bodies are unchanged (original course archive:283 payloads,285 tracked paths including metadata). Verify current L01/L02 main/notes/tech/demos/assets byte identity to f781750, including the three core recovery demos and their dependencies. No “updated backup” substitution.
3. Extract actual IDs/headings/page order/counts/minutes from all14 main/note pairs and14 supplements. Verify707/707/186, all paired titles/order,35+13×80=1075 and local counters; check current Korean48 plus historical52 separately. Preserve inherited lineages and final tech splits. Recompute all new OUTLINE section and topic locations, not just numerical range validity.
4. Run the existing applicable HTML lints and lecture-local fixture/data/chart checks without modifying them. Distinguish a check designed for an isolated child branch or git context from a true integrated content check; use a separately reported exact-union audit for the former. Do not weaken scripts, replace expected values or claim a deliberately inapplicable git-boundary group passed. Appendix C specifies the known integration caveats.
5. Run `scripts/outline-lint.py` as applicable and check the scoped results. Inspect Markdown tables for escaped vertical bars, proper row structure and duplicate/missing leaf headings. Any unrelated pre-existing global lint issue should be recorded with comparison, not fixed outside scope or silently hidden.
6. Read **all layers** of each P3 changed article and immediate neighbours in EN/KO, plus complete affected guide sections. Verify the target ID/page/title and semantic fit in the exact approved destination. Inspect actual browser renders at normal and430px widths covering entire changed articles/sections, not only the first screen. Check wrapping, complete links/targets, article IDs, guide anchors and historical boundary. No shrink or compressed rhythm. Main/tech need no new whole-course visual pass when byte-preserved; inherited approved visual checks must not be represented as freshly repeated.
7. Check all changed current cross-lecture/file/asset references in the composed tree and distinguish current, retired, historical and unrelated uses. Smoke-open the preserved L02 core demo links and confirm local dependencies; run the existing deterministic math check. Do not add a live collection of sensitive answers, new demo, or compulsory activity.
8. Inspect the final root/course/related-talk metadata for obsolete active counts,90-minute targets, undergraduate/current-old-template status, competing active histories and checklist endings. Historical statements may remain when clearly dated; a blind “no90anywhere” test is invalid.

### Records and report

At this authorized parent checkpoint, copy held parent **plan-v7 through plan-v11**, this **plan-v12**, held **review-r2**, and current parent `job.md`, `requests.md`, `evidence.md` unchanged. Preserve all existing frozen parent files. Import child logs only through their approved tips; no additional child-record edits are requested for owner receipt bookkeeping. Never copy `jobs/`, audit scratch, integration-planning drafts, runtime checkpoints or rendered audit artifacts into tracked logs.

Return **parent `work-r3.md` with exact pushed head**. Name the child integration commits/tips, separate bounded shared-content commit(s) and record/report commit. Include:
- all P1–P4 dispositions and deviations/plan issues;
- each six-file edit location and meaning, and its unchanged historical boundary;
- the final14-lecture count/budget table, final section and tech maps, all changed note/guide opening-line substitutions, and the complete incorporated handoff coverage;
- actual validation commands/results and exact rendered/narrow-article coverage, with inherited checks clearly distinguished from fresh checks;
- source/asset/archive/child-record equality and per-commit boundaries;
- any unresolved source/fact/request issue (do not guess).

The next filenames continue parent **work-r3/review-r3**, but this is **final-course review1of3**. Earlier parent review-r1/r2 were administrative L01/L02 integration checks, recorded as final-course round0of3. Child round counts stay unchanged; C26 does not create a fifth L13 round.

After owner approves the exact integrated head and verifies the permitted parent-log-only closeout, owner opens the **single course PR against main**. Albert remains the final check and must directly order that named PR's merge. This plan authorizes branch integration, not a main/PR merge.

## Request coverage

| Requests | Integration acceptance |
|---|---|
| C01–C08,C11 | Preserve approved audience/content/evidence/notes; current catalogue accurately exposes the reviewed high-level course and technical supplements. No new unsupported claim or silently stale active map. |
| C09 | Preserve per-lecture commits, finish one coordinated course PR after final review, report milestones/actual limits. Sequential-only execution superseded by C21/C24. |
| C10,C15 | Approved35-minute motivational L01 remains unchanged. |
| C12–C14,C17 | Preserve incremental sparse slides, motivation-first openings and single short endings; remove stale shared checklist/agenda promises. |
| C16 | Original and additive backups remain exact and discoverable. |
| C18–C20 | L02's binary recovery and three requested interactive pages remain in80minutes; dependencies/routes verified. |
| C21–C25 | Parallel independent checks permitted; one shared coordinator; automatic genuine-limit continuation retained; no routine approval stop or duplicate child build. |
| C26 | Authorized L13 extra pass and closeout completed; integrate the approved12-tech result and continue remaining parent work without another go-ahead. |

## Appendix A — Complete accepted handoffs incorporated by immutable record

All paths in this table are relative to `log/<child-job>/` **at the exact P1 tip**. Read/apply complete sections, including full original-to-final map/retirement/source/semantic dispositions. Later substitutions override only their named rows; they do not discard inherited whole-leaf text. This incorporation is part of this work order, not a request to infer absent content from scratch reports.

| L | Complete chain | Final substitutions / traps |
|---|---|---|
|03|work-r2:54–144 entirely replaces work-r1 shared section; review-r2:62 confirms; work-r1:25–45 supplies inherited ID/time map.|57/57/15; main block starts45/359/766/1390/1730;15/17/18/18.5/11.5min. Retain Gaussian likelihood ratio; do not revive old claim that it was retired.|
|04|work-r1:75–151 → work-r2:58–109 → work-r3:39–55; review-r3.|56/56/16; main38/247/513/744/1036/1276;11/14/13/15/14/13min. Final tech splits/anchors; optional lookup uses744, not old745. Backup-governance choice resolved above as no edit.|
|05|work-r2:53–128 **plus review-r2:51–117 owner-derived supplement** including the complete51-row map and explicit note-status text.|51/51/9; main45/261/645/842/1049/1165;12/17/14/18/10/9min. Do not omit the supplement by citing only work-r2. Keep separated removal/suppression/filtering/revocation and qualified MUSE interpretation.|
|06|work-r2:350–460 **plus review-r2:63–72 Appendix A**, incorporated by work-r3:28–66.|54/54/18; final six-block table work-r3:36–45, main57/393/753/1069/1326/1421;17/19.5/16.5/14/5/8min. R2 main p22–54 +1; note/tech unchanged. Include full18-tech anchors (work-r2:219–238), explicit nonconsecutive ID lists; escape ECE table bars. Historical-talk retarget alternatives superseded.|
|07|work-r2:189–255 complete proposal and plan-v3 Appendices A/B → work-r3:24–129; review-r3.|49/49/9; main92/493/832/1156/1436;23.5/19.5/20/16.5/0.5min. New leaf before L08; reward study S46:1023 to S55:1132. Historical handouts, S44 alias and nine-tech map as accepted.|
|08|work-r2:116–247 complete Appendix A and50/13 maps, incorporated by work-r3:28; review-r3.|50/50/13; main79/435/737/1302/1479;20/16/24/11/9min. R3 no line move. Invalid-certificate probability≤alpha. L09 whole-leaf order supersedes old “leave L09 paragraphs” ownership notes; no F16/F20 preference work.|
|09|**review-r1:256–424 Appendix A**, fully incorporated by work-r2:75–136, then work-r3/review-r3.|52/52/14, replacing every frozen12-tech literal; main74/184/271/398/497/559;14/13.5/18.5/14/9.5/10.5min. Final14-tech map/17optional note locators, no elapsed clocks. Souly degradation uses perplexity increase; LockStep median geometric-mean token score, not sequence-generation probability. Fictional18/20correct routes implies target-route success≤2/20, not equality.|
|10|**plan-v2:79–186 Appendix A**, fully incorporated by work-r2:43–200 incl.21-original-tech disposition; review-r2.|50/50/9; main59/481/758/911/1047/1160;23.5/19/10/15.5/11.5/0.5min. Whole leaf through469. StrongREJECT§2.2/PDF4–5; streaming screen can halt further output, not full-prebuffer claim. Preserve trial/evaluation/demo distinctions and allowed-versus-used budget.|
|11|work-r1:179–283 → review-r1:93–102 → work-r2:138–198 → work-r3:20,23–41/review-r3; full49 map work-r2:45–100; eight-tech map:102–104.|49/49/8; p29–49 main anchors−1 fromR2, earlier main/notes unchanged. Main63/294/478/926/1306;12/14/24/20/10min. Include **both** retirement paragraphs plan-v1:712–714. Eight tech starts30/53/81/112/142/176/186/221.|
|12|work-r1:221–304 → **review-r1:166–192 Appendix A** → work-r2:97–115 → work-r3:23–27/review-r3:32–38.|58/58/23; all main anchors+10 fromwork-r1 map:32–99, notes unchanged. Main80/203/385/522/880/1056;11.5/18.5/15/15/8.5/11.5min. S94/p56 “Equal allocations, unequal completion”; final23-tech map work-r2:46–70; full figure bullet replacement.|
|13|**review-r1:201–309 Appendix A** → work-r2:154–235 → review-r2:72–77 → work-r3:28–55 → **work-r4:40–58 / review-r4 final handoff**.|49/49/**12**; full49 mapwork-r1:23–71, main−2pp2–15/−1others; S27/S51/S52 retitles. Main83/239/348/726/956/1111;21/14.5/23/13.5/7.5/0.5min. Tech S01/S02/S04/S06/S08/S09/S11/S13a/S13b/S13ca/S13cb/S15 starts57/68/80/92/104/118/133/144/158/172/186/203. R4note lines unchanged. Full leaf630–699, not partial669.|
|14|work-r1:186–246 → **review-r1:96–110 Appendix A and48-rowKOmap** → work-r2:107–121 and complete48/11 tables → work-r3:23–43/review-r3:49–57.|48/48EN/48currentKO+52historical/**11**. R2main p1–25−1,p26–48−2; alltech−1; notes/guide initially unchanged. Main188/353/612/869/1142;8/17/17/20/18min. S66a/p20 titles “Keep Number-Only Completions” / “숫자만 있는 이어 쓰기만 남긴다”. Apply P3 then regenerate affected final note/guide anchors.|

## Appendix B — Selected root lookup rows

Use the approved topic wording/scopes with these **final destinations**, all filenames under `courses/trustworthy-ai/`. These are catalogue entries, not additions to the lectures.

| Topic | Destination |
|---|---|
| L08: allowed test-time changes, tested-survivor upper bounds, scoped smoothing certificates | `lec08-adversarial.html`; optional `lec08tech.html`; full exact section/ID map in leaf |
| L09: training-time integrity versus test-time changes | `lec09-poisoning.html` S13/p6:125 and S18/p8:145 |
| L09: clean utility versus target-conditioned success | main S38/p14:205 and S39/p15:215 |
| L09: trusted byte identity is not content truth | main S79/p23:301 and S112/p24:311 |
| L09: detector recall/precision/false-positive cost | main S113/p38:470, S114/p39:479; `lec09tech.html` S125/p10:449, S126/p11:477 |
| L09: dated code-model defense evidence/limitations | main S116/p41:497, S117/p42:506, S118/p43:523, S119/p44:532, S120/p45:541 |
| L09: optional count/projection/outcome-denominator checks | tech S95/p3:183, S100/p4:208, S102/p5:245, S103a/p6:332, S103b/p7:347, S104/p8:387, S127a/p12:503, S127b/p13:529 |
| L11: evidence routes; origin versus truth | `lec11-synthetic-media.html` S10/p5:183, S11/p4:154 |
| L11: marking coverage/reader compatibility | main S09/p10:318, S15/p11:348, S44/p16:451 |
| L11: cutoff/false-alarm denominator | main S20/p13:396, S77/p18:486; `lec11tech.html` S15/p3:81 |
| L11: base rates/reliability among flags | main S50a/p19:532 throughS50c/p21:687, S51/p22:696, S78/p23:725; tech S10a/p5:142, S10b/p6:176 |
| L11: historical population/generator evaluation | main S52a/p25:770, S52b1/p26:797, S52b2/p27:811, S80/p28:825, S81/p29:859 |
| L11: record validation versus trust/context | main S61a/p33:971,S61b/p34:986,S63a/p36:1059,S63b/p37:1090; tech S17/p7:186 |
| L11: completed editorial decision | main S85/p44:1306 throughS89/p48:1422; sole ending S73/p49:1452 |

## Appendix C — Integration-aware validation

The owner statically inspected the accepted validation code and independently checked the exact input union; this is **not** a claim of future integrated check results. Preserve the existing checker bytes. In particular:

1. **Three child git-scope checks cannot pass on the parent.** `courses/trustworthy-ai/checks/check-lec06-refresh.py` checks all changes sincef781750 against an L06-only list and calls `git status`; final **DATA/FIXTURES/GENERATOR/ASSEMBLY** must pass, but **PATHS** is inapplicable to a valid combined course. `check-lec09-refresh.py`: require **fixtures/lockstep/svg/assets/deck**, record expected **allowlist** failure separately. `check-lec14-agentic-threats.py`: require all **ten nonscope groups**, record the eleventh **scope** failure separately. An archive also lacks git metadata. Run unchanged scripts in the executor's suitable worktree or complete export and report their actual status/groups; separately enforce the exact P1 union plus scoped six-file exception. Do not claim an overall zero exit or all-group pass when these scope groups fail. Any other failing group needs investigation. The reviewer must not run status-writing checks on its read-only mount.
2. **No test weakening or partial assembly substitute.** Do not edit ALLOWED, spoof git context, suppress unexplained failures, use L06 `--skip-assembly`, use L12 `--assets-only`, or change expected titles/IDs merely to make integration pass. The isolated-child boundary results already exist; they do not validate a new parent delta.
3. **Applicable archive-safe checks**, relative to `courses/trustworthy-ai/`: default `checks/check-lec03-membership.py`, `checks/check-lec04-memorization.py`, `checks/check-lec05-unlearning.py`, `checks/check-lec08-adversarial.py`, `checks/check-lec11-synthetic-media.py` (or its documented `--course`), `checks/check-lec12-refresh.py`; `figs/refresh-lec07/check-fixtures.py`, `figs/refresh-lec10/check-fixtures.py`, `figs/refresh-lec13/check-fixtures.py`. Fixture-only scripts do not establish deck counts/geometry. Preserve L03's exact G01–G15 comparison and **never use its `--write`**. L13 has48 fixture checks and two SVG checks but needs the separate12-tech map/count gate.
4. **Reproduction without changing approved bytes.** Existing nonwriting switches include L02 `figs/lec02-privacy/generate-utility.py --check`, L08/L09/L11 generators' `--check`, and L13 `figs/refresh-lec13/make-selected-charts.py --check`. Other builders write in place: use a complete temporary copy with exact inputs if a separate reproduction is required; never regenerate directly in accepted assets or archives. L05/L12/L14 checkers already isolate generator runs, L06 supplies a temporary output path. Use `python3 -B` where applicable; keep generated scratch/bytecode outside the worktree's teaching namespaces. No PNG recropping or new source download is required.
5. **Actual counts and pointers.** L01's six late time budgets are in Explanation labels rather than Message; count those accepted budgets, do not change its notes. All14 core clocks and all28 main/tech counters are checked from actual HTML. Source/ID/heading expectations remain unchanged; no absolute HTML-line assertion was found that requires a checker edit for P3. OUTLINE and handoff line pointers are a distinct contract and must be refreshed if note lines move.
6. **Lint scope.** Run `scripts/lint-deck.py` on explicit current main/note/tech files and changed companions, not a blanket `--all` claim about historical backups. Run unchanged `scripts/outline-lint.py` with **all three modified OUTLINE paths**. It checks existence/line bounds, not topic semantics; manually verify changed locators. An unrelated baseline error is reported with evidence and boundary, not silently fixed or hidden.
7. **Archive counts are not aliases.** The original285-path tree includes283 copied payloads and two metadata files; compare every blob/mode to f781750 and original payloads tocb0133b/INVENTORY. L07 contributes two original copies; L14 contributes37 copies plus two manifests. These41 additive archive paths are already included in the217-path adoption union. The expected final non-log changed-path set againstf781750 is that union plus the three newly modified OUTLINE paths (**220 distinct paths**); the three P3 HTML files were already members of the union and require their separate bounded diff against0e0edcb.

Evidence for these repository-only assertions is parent **E32**. No model run, external-source reevaluation or new technical demonstration is part of integration validation.
