# Trustworthy AI refresh — backup amendment, version 3

## Changes since plan-v2
Albert's C16 (2026-12-27 11:02 KST) adds preservation of the previous slides **in the backup folder**. Git history alone is insufficient. All approved audience, argument, sequence, pacing and review gates in plan-v2 remain unchanged. No new approval is required for this direct request.

## Required archive
- Destination: **backup/2026-12-27-trustworthy-ai/**.
- Source: exact pre-refresh baseline **cb0133b7946147170060e7d581e9c3068ce5b5b5**, not a working tree or moving main.
- Preserve all 14 active English main decks, their 14 paired notes and 14 technical supplements, before the refreshed versions replace them. Make this archive once now in the Lecture 01 child; later lectures must not overwrite it with intermediate revisions.
- Keep source HTML and needed local figures/assets unchanged where possible. This destination's depth preserves ../../reference/ paths. Reuse the repository reference/; do not duplicate it. Keep the backup usable, not a set of broken relative links.
- Include a concise archival index/README identifying baseline SHA/date, original paths, archival purpose and that these are historical, not freshly fact-checked lecture versions. Record a source-to-backup inventory and content-hash verification. Dependency fixes, if unexpectedly necessary, must be explicit and limited to paths; preserve the exact original separately before modifying an archival file.
- Copy referenced course-local dependencies needed to display the preserved decks. Do not snapshot unrelated courses or the whole repository. Report pre-existing unresolved external links rather than inventing replacements.
- Do not delete existing backups, move active decks out of their current locations or edit historical teaching content. Future course revisions continue in courses/trustworthy-ai/.

## Coverage / execution
| Comment | Surface | Required result | Owner |
|---|---|---|---|
| C16 | All 14 pre-refresh lecture versions | Readable, source-verifiable archive in backup/2026-12-27-trustworthy-ai/ | Lecture 01 integrator, archival package P6 |

Child 2026-12-27-trustworthy-ai-lec01-overview/plan-v2.md adds the bounded archival package and checks. This is the sole exception to its earlier “backups untouched” scope restriction. No Lecture 02 teaching build is released. Archive may share the Lecture 01 content commit or have its own reported archival commit; it is never a post-approval log-only change. Exact-SHA review covers the archive before integration. Report the commit(s) so slides-review can send Albert the requested brief update. One final course PR and no merge authorization remain unchanged.
