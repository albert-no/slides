# 20270111AIgrad/ — "Is a PhD Still Worth It in the Age of AI?" (January 2027)

One 25-minute English deck for AI graduate students, with Korean speaker notes. The speaker is
Albert No as their professor. **Concept-first** (DESIGN_SYSTEM §5): no math, no tech supplement.
One question is answered twice. An agent reports 80 → 90 (S05). The advisor asks for 95 (S13).
By then students can argue for testing what the score means first. Every number in the talk is
hypothetical, and the notes say so (evidence E05).

| Deck | Slides | Companion |
|---|---|---|
| `20270111AIgrad.html` | 13 | `20270111AIgrad-note.html` (Korean speaker notes, 13 articles, pacing table, stage cues in [brackets]) |

Built by pipeline job `2027-01-01-phd-ai-presentation` (plan-v2). It uses the repository's
own style rather than the brief's PPTX production spec (Albert, requests C21). Slide IDs are
`data-slide-id` on each slide div and note article, with display order equal to ID order
(S01–S13). Deck-local CSS uses the `.ag-*` prefix. S05 and S13 share the `.ag-score`
composition, and S08 and S12 share the `.ag-week` weekday row, so Tuesday on S12 picks up
the empty week from S08. The optional 30-minute CALIF exercise (requests C19) is not built.

## Sections

| # | Arc | Slides | IDs | Lines | Time |
|---|---|---|---|---|---|
| 1 | My research problem could disappear | 1–2 | S01–S02 | `20270111AIgrad.html:80-103` | 0:00–3:00 |
| 2 | Everyone has outstanding help: what is still mine? | 3–5 | S03–S05 | `20270111AIgrad.html:105-156` | 3:00–8:30 |
| 3 | Time and practice to question the measure | 6–8 | S06–S08 | `20270111AIgrad.html:158-208` | 8:30–15:00 |
| 4 | Delegating until you cannot check | 9–10 | S09–S10 | `20270111AIgrad.html:210-232` | 15:00–19:00 |
| 5 | Proposing a better question | 11–13 | S11–S13 | `20270111AIgrad.html:234-274` | 19:00–25:00 |

## Slide pointers

| ID | Title | Lines | Sources (evidence) |
|---|---|---|---|
| S01 | Is a PhD Still Worth It in the Age of AI? (title) | `:80-89` | E01 |
| S02 | A Five-Year PhD, a Changing Field | `:92-103` | E05 (rhetorical contrast) |
| S03 | 1,000 Agents for Everyone | `:105-118` | E05 (thought experiment) |
| S04 | You’re the CEO. What Comes First? (SVG: ten researchers → empty assignment) | `:120-145` | E05 |
| S05 | An Agent Reports a Better Score (80 → 90) | `:147-156` | E05 |
| S06 | A Higher Score, or Better Answers? | `:158-172` | E02 LeCun X post, 30 Dec 2026; invented proof example |
| S07 | Time to Think, Room to Question (quote + horizon SVG) | `:174-194` | E03 LeCun follow-up reply (permalink and date unresolved); E02 |
| S08 | Who Gets the Time AI Saves? (weekday row) | `:196-208` | E03 conditions in the note; E05 |
| S09 | Delegate Tasks, Keep Ownership | `:210-222` | E04 Osmani, X, 3 Nov 2026 |
| S10 | How Do You Learn What to Check? (`.bg-accent` interlude) | `:224-232` | E05 (speaker's concern) |
| S11 | A Definition of a PhD (Korean definition) | `:234-244` | E01 |
| S12 | Tuesday: Test What the Score Means (four-step check) | `:246-264` | E04 (adapted), E06, E08 |
| S13 | Next Meeting: Your Advisor Asks for 95 (90 → 95?) | `:266-274` | E01, E05 |

## Notes

`20270111AIgrad-note.html`: one `<article data-slide-id>` per slide. Each article has a time
window, a 핵심 line, a 화면 읽기 line, and a detail block with 말할 거리 (the supplied Korean
script, with Delivery instructions as bracketed cues) and 출처와 한계. LeCun's six conditions
are spread across the S07 and S08 notes. The S12 note says "채점기 기준으로 실패에서 통과로
바뀐 사례" and gives the selected-sample limit (E06, E08).

## Cross-deck

- `talks/researchintro2609/` covers choosing a project for first-year graduate students
  (reproduce, then find the gap). This talk is the motivational companion: why independent
  problem choice still matters when AI help is everywhere.
- `courses/trustworthy-ai/lec14-agentic-threats.html` (delegation) covers bounded delegation for a general
  audience. S09 here is the research-training version (offloading → surrender).
