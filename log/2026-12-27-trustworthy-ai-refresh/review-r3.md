# Review r3 — final-course integration, pass 1

Reviewed commit: **3e44c20e086d5b758bcf1a5c43951a344190f70a**  
Branch: `2026-12-27-trustworthy-ai-refresh`  
Verdict: **revise — bounded metadata corrections only**  
Final-course review round: **1 of 3**. Earlier parent review-r1/r2 were administrative checkpoints, not final-course rounds. Child approvals and consumed child review allowances are unchanged.

## Result

The exact integration, lecture content, archives, 35/80-minute budgets and current L14 navigation pass. Preserve the incremental slides, source qualifications and complete handoffs. No teaching redesign or new source survey is needed.

Three small inaccuracies prevent final catalogue approval: the L02 note header still says57 instead of58; the L13 comparison locator names the preceding example rather than the comparison; and the catalogue claims every budget is in Message although six accepted L01 budgets are in Explanation. Correct metadata, not the already-correct teaching. Plan-v13 authorizes the narrowly expanded L02-header scope and the existing catalogue corrections.

## Numbered findings

These are **parent** finding IDs, separate from child F-number histories. Lines refer to the exact reviewed commit. `Slide/page: header` means metadata, not an additional frame.

| ID | File, slide/page and line | Type | Blocking | Current → correction; reason |
|---|---|---|---|---|
| F01 | `courses/trustworthy-ai/lec02-privacy-dp-note.html:24`, introductory header | fact | **yes** | Replace only **`(57 slides, 80 minutes` → `(58 slides, 80 minutes`**. There are58 main frames and58 paired articles; the existing note budgets correctly total80. Do not change notes, title order, demos, counters or time. |
| F02 | `courses/trustworthy-ai/OUTLINE.md:1026`, L13 S05a/S05b pp3–4 and S06 p5 | design rule | **yes** | [judgment] Replace **`third-party data vs jailbreak S05a/S05b pp3–4 · source authority S06 p5`** with **`fictional authorized task versus attempted task change S05a/S05b pp3–4 · jailbreak/prompt-injection source-authority distinction S06 p5`**, preserving the rest. Actual S05a/S05b are the authorized-summary/injected-task example; S06 at main`:131–142` makes the jailbreak comparison and overlap distinction. The topic map must land on the promised content. |
| F03 | `courses/trustworthy-ai/OUTLINE.md:56–60` and `:195–198`, current note format and L01 note-status metadata | fact | **yes** | [judgment] Remove the universal claim that minutes are in Message. State that **each entry carries its minute budget**, then describe Message → Explanation → Details/sources; in the L01 clause state **the26 entry budgets total35.0 minutes** separately. Six accepted L01 entries (S32/S34/S35/S36/S38/S04) place their budgets in Explanation. Preserve all note bodies and all budgets. |
| F04 | `courses/trustworthy-ai/OUTLINE.md:907–908`, L11 checker description | fact | no; recommended | Replace **`clock and allowed paths`** with **`minute budgets, local linked-file existence, required figure use and retired-content scope`**. Its nine existing groups do not implement a repository changed-path allowlist. The independent parent union audit supplies that boundary. Do not modify the checker. |
| F05 | `OUTLINE.md:214`, active technical supplement catalogue | preference | no; slides decides | Qualify the range endpoint **`lec14tech.html` → `courses/trustworthy-ai/lec14tech.html`**. Context already identifies the14 active supplements, but the bare basename matches archives too and produces a warning. Keep archival discovery and count unchanged. |
| F06 | `log/2026-12-27-trustworthy-ai-refresh/work-r3.md:38,94,96–97,111` and its P3 table | fact | no teaching blocker; next-report errata | **Do not edit frozen work-r3.** In work-r4 supersede three reporting inaccuracies: (a) the three-outline lint run has27 errors and**3** warnings, including root`:214`, not just the two listed course warnings; (b) the L11 Liang row labels and RAID role wording were verified in child review-r2`:18,37` and retained at final review-r3, so “S80 RAID wording unchecked” is no longer outstanding; (c) EN L14 S61a`:203` is **Details**, not Message. Newly supplied filename/ID/page/title locators are plain text, not newly clickable anchors; report their actual navigation form. Also distinguish existing deck font-decoding warnings from demo-control errors instead of claiming the entire browser session was console-error-free. |

Only F01–F03 require this correction round. F04/F05 are confined optional edits, not a basis for another round if declined. F06 is an accurate reporting instruction, not authority to rewrite any frozen record or reopen a source study.

## Work-report plan issues — owner decisions

1. **L12/L14 header wording is accepted.** “How to read the slide” accurately describes the actual Explanation layer. Neither header claims that Explanation is absent. Keep `lec12-fairness-note.html:23` and `lec14-agentic-threats-note.html:25`; no cosmetic template rewrite is authorized.
2. **Do not fix outline-lint.py in this job.** All27 reported errors are independently resolved parser false positives:23 existing JSON targets truncated to `.js`, four HTTPS URLs parsed as local paths. Report the nonzero result honestly; do not change scripts, expected values, source URLs or valid command examples to force a green run.
3. **Approved historical material remains historical.** L07 handouts, L14 backup/Korean historical body, old figure folders, governance/fairness backups and fixed-provenance talks remain untouched. No stale historical page is retargeted to current teaching. The original archive285 paths, additive L07 two and L14 thirty-nine all pass preservation checks.
4. **L02 header exception is owner-authorized in plan-v13.** Plan-v12 correctly barred opportunistic teaching edits; this newly observed count error warrants only the two-digit header replacement. The L02 child is not reopened and no source/figure/slide/time change is implied.

## Independent exact-commit verification

### History, scope and records

- GitHub REST ref independently matched the complete reviewed SHA. Review used `git show/diff/archive` at immutable heads, not a moving working tree.
- Reconstructed the complete frozen-parent-plus-twelve-child union, including logs, from git objects. P1 ending `29e78397f3dddbe72f1ce7d662a0b500e8fe5ab0` matches it exactly. All12 approved tips are ancestors, retained as12 separate first-parent merge commits. No conflict-generated or substituted teaching blobs.
- After P1, exactly the six plan-v12 non-log files changed, plus permitted parent records. Final non-log delta fromf781750 is220 paths. All imported child records are byte-identical to their closeout tips; held parent plans7–12, review-r2 and then-current requests/evidence match owner copies. Earlier frozen parent records remain unchanged. The received job body matches; only the owner receipt header subsequently changed.
- All main/tech decks, assets, data, generators and checkers retain their accepted bytes. L01/L02/demos remain unchanged at this reviewed head. Shared `reference/`, scripts and future-AI talk files are unchanged. Every one of2596 files in the extracted capsule still matches its git blob after tests; no extra capsule file was produced.
- Original archive285 tracked paths (283 payloads plus2 metadata), both L07 original handouts, and all39 L14 additive archive paths are unchanged. The two L07 originals also equal their f781750 source files. Prior manifest/source checks remain inherited and are supported by exact retained bytes.

### Counts, maps and tests

- Independently extracted all707 main frames,707 paired EN articles and186 optional tech frames. All14 main/note ID orders and normalized headings match; IDs are unique within each artifact and all28 main/tech counter denominators agree. Entry budgets are35 minutes forL01 and80 for eachL02–L14, total1075. Current Korean48 and historical52 remain separate.
- Read complete accepted handoff chains and all changed catalogue text, not just the final count rows. All section sequences, technical maps, selected root lookups, asset consumers and lineage lists checked against actual files. F02 is the sole discovered semantic topic-location mismatch. All other L03–L14 mappings and current/historical distinctions pass.
- Fresh `lint-deck.py` run on42 active main/EN-note/tech files plus the two current Korean companions: **44 clean, exit0**. No claim of a new visual audit of unchanged whole-course main/tech material; those accepted child visual reviews are inherited.
- Fresh local checkers L03/L04/L05/L08 pass; L11 **9/9** groups; L12 **92/92**. L07 fixtures **34/34**, L10 fixtures pass, L13 fixtures **48/48**, both L13 chart checks pass. Reproduction tests used existing scripts and temporary output isolation.
- L06 DATA/FIXTURES/GENERATOR/ASSEMBLY pass; PATHS fails because the archive has no git context. L09 fixtures/lockstep/svg/assets/deck pass; allowlist fails only for git context. L14 ten nonscope checks pass; scope fails only for git context. These are **nonzero runs**, not all-green checker claims. The exact parent union/history/path audit above separately establishes integration scope. No script was weakened.
- Unchanged outline linter across allthree modified outlines returns **27 errors/3 warnings**. All27 errors adjudicated individually against actual JSON targets/full HTTPS URLs; no missing target. The two course generator warnings refer to valid directory-qualified commands; the third is F05's optional root qualification. Table structure, literal leaf headings, active lecture order and section-boundary pointers pass.

### Current L14 notes, guide and preserved L02 demos

- All ten P3 substitutions match the approved narrow specification. Complete layers of six changed EN/KO articles plus twelve neighbours and complete guide G1/G3 were read. All four target file/ID/page/title meanings were verified by actual deck navigation. Textual locators are complete; existing ordered hyperlinks are unchanged. The EN privacy addition remains locator-only, not a new explicit DP claim.
- Real Chromium review covered18 EN/KO articles plus G1/G3 at1200px and430px,58 viewport captures with vertical coverage; no horizontal overflow or clipped text in the40 article/section-width regions. Current KO note↔guide links were actually clicked. Historical52-article KO suffix and guide historical suffix are byte-identical. Services were stopped after the audit.
- All three L02 demo links were clicked from their actual main frames (S74/p15, S75/p20, S76/p22). Forward mixing, inverse recovery including an unclipped130% estimate, invalid-input states, seeded replay, sample-size comparison and narrow keyboard chart scrolling pass. Backlinks correctly open the title frame while the original caller tab remains in place, as their instructions state.
- Existing deterministic `verify-math.js`: **66 passed,0 failed**. No demo changes or compulsory activities. The wider browser smoke did encounter inherited font-decoding/font-load warnings on deck/backlink loads; the unchanged font blob and functioning controls distinguish these from a regression. No font/script repair is authorized here.
- Working audit evidence: `audit-r3/root-checks/{boundary-audit,counts,checks}.json`, `outline-l03-l10-review.md`, `outline-global-l11-l14-review.md`, `notes-navigation-review.md` and their scoped artifacts. These remain untracked working evidence, not files to copy into the job record.

## Request coverage

| Request | Status at this review |
|---|---|
| C01 | All14 lecture child reviews approved and adopted exactly; final integration awaits F01–F03. |
| C02 | Mixed-background graduate, concept-first framing preserved throughout. |
| C03 | Accepted sparse/incremental visuals and essential qualified engineering concepts preserved; no shrink/layout change introduced. |
| C04 | Actual35-minute L01 and thirteen80-minute lectures verified; stale L02 count header is F01, not a time error. |
| C05 | Approved recent bounded incidents/issues/papers preserved; no new unsupported source claim introduced by integration. |
| C06 | Working-student overview and practical decision emphasis retained, without compulsory coding/activities. |
| C07 |707 matched layered EN entries, source links and optional technical discovery retained; F03 corrects catalogue wording only. |
| C08 | Approved source/date corrections retained; current versus historical catalogue separated; F01–F03 are remaining metadata inaccuracies. |
| C09 | Separate lecture histories retained; parallel amendments supersede sequential-only execution. Final PR still owed after approval/record closeout; no merge authorized. |
| C10 | L01 overview/motivational role preserved. |
| C11 | Accepted additional examples retained with their evidence limits. |
| C12 | Duplicate and repetitive multi-part lecture closings remain removed. |
| C13 | One short summary ending per accepted lecture preserved. |
| C14 | Motivation-first openings preserved; no opening contents slide restored. |
| C15 | Amended large-job approval retained; no duplicate routine approval question. |
| C16 | Original and additive backups byte-preserved. |
| C17 | Incremental split-slide approach retained. |
| C18 | Three focused recovering-p browser pages retained and checked. |
| C19 | Binary recovery remains in L02 core, with demos inside80 minutes. |
| C20 | Revised L02 direction retained; no redesign requested. |
| C21 | Independent parallel workers and separate lecture commits used; final shared edits remain coordinated. |
| C22 | Automatic fresh-session continuation remains enabled; no quota/reset inferred. |
| C23 | Approved L03–L05 direction retained. |
| C24 | Completion proceeds without another routine outline-approval question; exact reviews/backups/merge gate retained. |
| C25 | All authorized work resumed; no approved child restarted. |
| C26 | Sole bounded L13 fourth pass completed/approved; exact final12-tech-frame child adopted, allowance not reset. |

## Next gate

Apply only plan-v13's bounded corrections on the parent branch, commit, refresh permitted parent records and send exact **work-r4.md**. Next final-course review is **2 of3**, focused on changed metadata/header and neighbours plus boundary verification. Do not touch child logs, accepted main/tech decks, other notes, scripts or archives. No PR or merge yet.
