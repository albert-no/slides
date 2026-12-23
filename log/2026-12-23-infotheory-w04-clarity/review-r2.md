# Review r2 — W4 clarity approved

- Reviewed commit: **b4b4e8052ab8b072ebddc52fd37719d4b005822c**, independently verified pushed. Content revision **24398a8**; report/record **b4b4e80**.
- Original baseline: **d7c5d7e4f140d6ff0b1c3eb6ec4f9d94aca39641**. Previous reviewed commit: **47da1a83e0419b797d51cfef49ea7b0eafa66d4b**.
- Verdict: **approved**. All **F01–F09 closed**; no new findings or plan issues. Two review rounds completed under C27.
- Plan: v2 satisfied; no v3 needed. Approval is for this exact W4 child commit, not permission to merge PR86 or build the next folder yet.

## Result
The table pages now give one reading task without redundant framing. Necessary setup, population-loss qualifications, input-only feature construction, historical-problem status and full proofs remain. The expanded application background and stepwise 78/29-page sequence are retained at90/40minutes.

## Finding dispositions
Paths are under `courses/infotheory/lectures/02-mutual-information/`; IDs and pages are unchanged.

| Finding | Slide / page | Type | Disposition / verification |
|---|---|---|---|
| F01 | Lecture S22a /38 | design rule | Closed. Lead removed; labelled joint table, both losses and population/units caption retained. Body cost5. |
| F02 | Lecture S27a /47 | design rule | Closed. Title names independent fair bits; final line defines parity/XOR. All four outcome/probability rows retained; paired title agrees. Body cost5. |
| F03 | Lecture S27b /48 | design rule | Closed. Lead/highlight removed; full marginal table and factorization/MI=0 remain. Interpretation retained in note without a stale highlight reference. Body cost5. |
| F04 | Lecture S37b /66 | design rule | Closed. Input-only-feature title, map, table and no-test-label statement remain; discard-detail takeaway moves to note and next proof. Body cost5. |
| F05 | Problem S03b /5 | design rule | Closed. Benchmark tail removed; Given/recalled-not-reassigned status, table and full entropy calculation retained. Body cost5. |
| F06 | Lecture-note header | unmet request | Closed. Count is78, matching the main deck and note articles. |
| F07 | Lecture note S21a2 /35 | fact | Closed. Inner conditional-label average identified by “over Y given t”, outer by “over T”; agrees with unchanged main. |
| F08 | Problem note S07a /11 | fact | Closed. Mode outside for ε<15/16, inside for ε≥15/16; unchanged n-independent calculation and ε=1 answer agree. |
| F09 | Lecture S40a1 /71, paired note | fact | Closed. Main says nonconstant affine score; note states nonzero weight pair and constant-predictor exception. Full head family and subsequent proof unchanged. |

All formerly blocking findings are closed. No preference-only follow-up is requested. The work-r2 correction placing the finite/discretized qualifier at S34b is accurate; prior frozen work-r1 remains unchanged. Other accepted round1 deviations remain accepted.

## Request coverage
| Comment IDs | Status |
|---|---|
| C01, C02 | Preserved within the 14-week course; W4 remains one lecture/problem week. |
| C03, C05, C06 | Done: narrow scope, required assumptions, examples and main proof depth retained. |
| C04, C15 | Done: sourced historical problems and prior-week typicality reuse retained. |
| C07, C10, C11 | Done in W4: theory paired with supervised prediction/representations. |
| C08, C09 | Preserved: archive and approved course plan unchanged. |
| C12, C13, C14 | Other-folder requirements untouched; not newly reviewed here. |
| C16, C17, C18 | Done for W4: paired lecture/problem slides and notes in the correct folder. |
| C19 | Done:90/40minutes, all63 baseline group budgets and work pauses unchanged. |
| C20 | Teaching/review complete; child closeout and parent integration remain separate pending gates. |
| C21 | Done: two review rounds, all findings closed. |
| C22 | Not triggered: no actual usage-limit event. |
| C23 | Both pushed commits and review status reported to Albert; continue updates for closeout/integration. |
| C24, C25, C26 | Done in W4:78/29 friendly stepwise pages, fuller application context, clear hierarchy, and repaired capacity overages. |
| C27 | Applied: proceed through closeout/verified integration before the next complete folder plan; no routine extra author permission needed. |

## Independent verification
- Exact diff read from47da1a8 to b4b4e80. Only the four W4 HTML files, W4 leaf/root OUTLINE pointers and authorized child/parent records changed. Nine reviewer copies matched before living-header updates. Earlier accepted content, styles, numerical checks, other teaching, canonical sources, archive and reference/scripts are unchanged.
- **22 main pages read live and in print:** lecture34–39,46–49,65–67,70–72; problems4–6,10–12. These include all changed main slides and neighbours, plus the note-only correction contexts. No overflow, overlap, bad wrap, KaTeX error or footer collision. This is a changed-page recheck, not a second full107-page visual review.
- Read the changed notes and relevant neighbours/context; matching titles, removed-narration explanations, count and qualifications agree. Both note documents probed at430px viewport /415px actual content width: document scroll width415, zero math scrollers/out-of-bounds body elements/KaTeX errors. Representative corrected articles visually read at that width.
- Rerun four HTML lints and check-w04.py: all pass. Four scoped OUTLINE lints: zero stale pointers and zero warnings. All26 W4 leaf section/proof boundary entries independently matched to actual opening/closing slide divs; root W4 proof anchors366/578/1033 are correct. No new whole-repository lint claim.
- Main/note ordered IDs and all pace strings unchanged from r1. Independently regrouped against the original baseline:45lecture+18problem groups, all63 budgets match; totals90/40. Student pauses2+2+1.5minutes retained.
- PDF counts78/29; current child has107 paired slides. All28 course main/note ID sequences checked:987pages=671lecture+316problem. Parent PR86 still namesd7c5d7e, so its current inventory remains943 pending integration.
- GitHub REST confirms existing PR86 open/unmerged atd7c5d7e, base0f511326363c1080354ebb4b16b13ce89b329de5. No new child PR is needed.

## Authorized closeout only
Copy **review-r2.md unchanged** and refresh current child **job.md, requests.md, evidence.md**, then make a normal commit/push touching **only `log/2026-12-23-infotheory-w04-clarity/`** after the approved SHA. Unchanged copied files need not appear in the diff. Send the exact pushed closeout SHA.

Do not refresh parent files or OUTLINE status labels in that closeout; their current living updates will be copied with the next authorized topic record. No teaching or outline changes, parent fast-forward, next-folder build, new PR, force push, main push, branch deletion or merge is authorized now. After closeout verification, slides-review will issue the separate exact parent fast-forward order, verify it, and release the W5–W8 clarity plan under C27.
