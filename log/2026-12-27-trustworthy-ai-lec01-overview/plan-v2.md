# Lecture 01 — additive pre-refresh backup, version 2

## Changes since plan-v1
C16 requires previous slides in the backup folder. Add P6 below; otherwise all 26 target main-frame specifications, paired notes, 35-minute budget, P1–P5, retirement ledger and review gates in plan-v1 remain in force. Parent plan-v3.md records the course-wide preservation requirement. This changes archival scope, not the teaching argument or review-round budget.

The retirement ledger's “original preserved in the baseline” now also means a copy in the new archive. “Backups untouched” is superseded **only** for creating this new archive; existing backups remain untouched. Do not wait for another approval.

## P6 — frozen course archive (integrator-owned)
- **Comment:** C16. **Evidence:** E24. **Priority:** must.
- **Files allowed:** new backup/2026-12-27-trustworthy-ai/ only, plus one scoped archive-discovery pointer in the existing Trustworthy AI outline entry if helpful. No shared reference/ or scripts edits.
- **Dependency:** none on P1–P5 output. Read all source material from **cb0133b7946147170060e7d581e9c3068ce5b5b5**, never the edited worktree. Archive source can therefore be recovered even if implementation has already begun.
- **Core inventory:** the active lec01–lec14 English main HTML, matching -note.html and lec01tech.html through lec14tech.html, retaining their original filenames: 42 core HTML files. This includes the original 46-frame Lecture 01 and pre-ID-only tech. Do not replace these with revised/split slides or new notes.
- **Dependencies:** preserve local figures and other course-local dependencies needed by these files, retaining relative paths. Copy additional linked companion/demo files when needed for usable local navigation; do not copy unrelated whole courses. Reuse ../../reference/ at its existing location, no reference duplicate. This archive is repository-relative, not promised standalone.
- **Record:** add a brief README/index with the source SHA/date, historical/not-refreshed status, clickable main/note/tech entry points and source-to-backup inventory. Include content hashes or another reproducible exact-copy check in the archive record/work report. No claim that archived outdated statements are newly endorsed.
- **Integrity:** prefer byte-identical original HTML/assets. If an unforeseen relative-link fix is essential, retain the exact original and record the path-only adjustment and reason; no teaching edits. Do not alter or delete other backups.
- **Commit boundary:** create now as part of Lecture 01's work or a separate archival commit on its branch, with exact SHA reported. This cannot be folded into a later log-only closeout. No main push or merge authorization.

## Acceptance / report additions
1. Verify 14 main + 14 note + 14 tech core files are present and match the exact source baseline. Report paths/hashes, not “copied from current files.”
2. Check all local src/href/CSS asset dependencies; resolve archive-induced breaks without altering teaching content, and distinguish pre-existing problems. Confirm shared reference paths still resolve.
3. Render the archived Lecture 01 title, one image-heavy case and final frame, and open its paired notes and optional tech. For the other archived decks, verify dependency closure and smoke-render at least one figure-bearing frame per main deck. A new substantive factual review of historical content is not required.
4. Ensure revised active files stay in courses/trustworthy-ai/, unchanged baseline files stay in backup/2026-12-27-trustworthy-ai/, and existing backups are unaffected.
5. Include P6 results in work-r1.md with any extra commit SHA and the archive path. Copy this frozen plan and parent plan-v3 into the tracked records unchanged; refresh living request/evidence/job files. All prior handoff requirements still apply.

| Comment | Baseline pages | IDs | Package | Acceptance |
|---|---|---|---|---|
| C16 | All original lectures; L01 pp1–46 and tech pp1–7 | Preserve baseline IDs as-is; no archival renumbering | P6 | Readable baseline archive, exact-copy inventory and checks |
