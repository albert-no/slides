job: 2027-01-01-phd-ai-presentation
size: large
deck: talks/20270111AIgrad/20270111AIgrad.html + 20270111AIgrad-note.html (new)
audience / mode / duration: AI graduate students / concept-first, candid professor-led talk / 25 minutes
baseline: 684a8812e0c8f388cc6d9930a28d3c31833a2bfd
id commit: not applicable yet; new deck, not an existing deck entering IDs
branch: 2027-01-01-phd-ai-presentation (creation from baseline confirmed by slides, 2027-01-01 20:12 KST)
pr: none
state: approved
round: 2 of 3
albert decisions:
- 2027-01-01: Requested complete presentation following the attached production brief. Brief fixes the intended 13 slides, 25-minute default, English projection except S11, Korean speaker notes, editable PowerPoint and matching slide-only PDF. Optional exercise not requested.
- 2027-01-01 20:09 KST, C21: Albert directly instructs using the established repository style, reviewing flow/content rather than detailed attachment layout, generating usual HTML slides in 20270111AIgrad, and opening a PR. This authorizes implementation of the supplied argument with the revised medium/style; stages 1–3 are released without another approval loop. PR creation remains after review, not a merge order.
- Active work order: plan-v2.md, superseding plan-v1.md in full. Main and Korean note HTML under talks/20270111AIgrad/. No PPTX/PDF export work is required by the revised order. Approximately 13 slides/25 minutes remain narrative targets, not rigid layout constraints.
- Work order sent to slides: plan-v2.md. On 2027-01-01 20:12 KST slides confirmed the branch created from baseline 684a881 in a new worktree and main/note HTML implementation started. Await exact work-r1 commit pointer before review.

- 2027-01-01 20:17 KST: slides reports 13 main slides and Korean notes drafted with clean lint; render check, outlines, tracked record and push remain. This is a progress report, not a review handoff or independent validation. State remains in-work; await work-r1 and exact commit.

- 2027-01-01 20:21 KST: work-r1 handoff received at exact head 03f985b6bc3ec6c14c62b2d2182311b430d8ef79; content eec0299ee7b20fd33a52f08287a57da138fc7141. Review round 1/3 started, approval not yet issued.

- Round 1 review of 03f985b6bc3ec6c14c62b2d2182311b430d8ef79: revise, F01 only (S06 negative marker is missing-glyph tofu in live/print Chromium). review-r1.md releases the bounded fix; state returned to in-work for correction. Narrative/content otherwise pass. Recheck S05–S07 and S06 note only. No PR/merge.

- 2027-01-01 20:26 KST: slides reports F01 fixed and S05–S07 rendered clean in print/live; commit and work-r2 still pending. This is not an exact-commit handoff or independent closure. State stays in-work, round 1/3 until work-r2 arrives.

- 2027-01-01 20:26 KST: exact work-r2 handoff received at 1b794736e6892df4571b510faa06733a299ad395. Round 2/3 review started; F01 not closed until independently checked.

- Round 2 approved at exact head 1b794736e6892df4571b510faa06733a299ad395, content 373c348c4ea8a1d14eeb35e9132126a8794d2395. F01 closed after independent live/print S05–S07 recheck; no open findings. review-r2.md authorizes log-only closeout/push, then slides-review opens the PR after verifying all post-review commits are job-log-only. No merge authorization.

## Current scope and source decision
C21 governs: use DESIGN_SYSTEM.md and shared assets, not the attachment's custom font/color/positioning prescriptions. Preserve content and the score-to-judgment argument. Check sources with transparent provenance, but do not stall implementation for an unavailable social-post permalink. Keep the supplied exact quote if used, credit the author, identify the supplied brief/indexed corroboration in the source note, and invent no metadata. No new factual claims. See evidence E08 and plan-v2.

## Historical planning record below
The initial deliverable and approval descriptions below record plan-v1 before C21. They are superseded by the current header and plan-v2, and are not active work requirements.

## Sizing and scope
Large because this is a new deck. The author supplies full copy, notes, visual direction and timing; the research pass is bounded to verifying the three cited sources, not expanding into a literature survey. Do not treat this as an open-ended content-development job.

## Access and baseline
On 2027-01-01 findmnt verified /workspace/extra/slides read-only and /workspace/extra/slides-log read-write. The working folder is log/jobs/2027-01-01-phd-ai-presentation/ only. GitHub REST GET /repos/albert-no/slides/commits/main independently returned the frozen baseline above; the read-only mount's checked-out HEAD is an unrelated old job and must not be used as baseline.

Read PLANNER_BRIEF.md, log/PIPELINE.md, DESIGN_SYSTEM.md §§1,2,4,5,6,8,9,10 and the research-talk exemplar title sequence. Baseline has no target leaf OUTLINE.md because the deck is new; slides will create it and add the root map entry. No earlier-course prerequisite is assumed.

## Deliverables
- PhD_in_the_Age_of_AI.pptx: editable projection text and geometry, Korean notes embedded on all 13 slides, widescreen.
- PhD_in_the_Age_of_AI.pdf: same 13 projection pages, no speaker notes.
- Reproducible deck-local source and leaf OUTLINE.md on the job branch. A separate numbered Korean notes file is a fallback only if embedding is genuinely unavailable, with that limitation disclosed.
- The PDF is explicitly requested in the attachment, overriding the usual no-PDF-unless-requested default for this job.

## Decisions and open items
1. Proposed deck-specific exception: follow Albert's supplied projection copy, sparse typography, fonts/palette, exact sequence, unanswered audience prompts and absence of stock visuals/headers/footers rather than inserting generic repository template elements. Preserve the design system's legibility/no-auto-shrink, integrity and visual-review requirements. No change to reference/ or the design system itself.
2. Source check: the first LeCun post is identified and its opening confirmed using the publisher's oEmbed response. The follow-up's exact supplied quote and six conditions are corroborated in indexed mirrors, but its original permalink remains unresolved. Osmani's original post is identified; a linked transcription supports the spectrum and habits, while direct original article-body access remains unavailable. See E02–E04.
3. Approval request: confirm stages 1–3 as summarized in plan-v1.md, including the unchanged 13-slide arc and bounded evidence handling; request the original LeCun follow-up link or source capture for final verification. Do not manufacture a post date or original URL.
4. No implementation, branch creation, review approval, PR, file delivery or merge has occurred.
