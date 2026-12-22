# Plan v2 — W1–W3 clarity completion

## Changes from v1
Baseline remains `ff3811240862e7e55bfc891e2c5e21ab26ddf673`; revision input is exact `b3309d0b021ab506ca04019064e7428cc3ffb5eb`. This version changes only the groups below, in response to review-r1 F01–F07. **All other v1 slide specifications, sources, required content, group time budgets, scope/protection rules and acceptance checks are incorporated unchanged.** This delta takes precedence over the corresponding v1 output counts/IDs. No new literature, mathematical depth or topic.

## Slide-level amendments (all must; [judgment])
Repo folder: `courses/infotheory/lectures/01-entropy-lossless/`. Paired notes inherit each output ID and its point/time. E02/E04/E07 ground the theory/design changes; E03 grounds the already-present LLM bridge; E06 grounds the unchanged problems.

| File / input ID | Output / time | Main-slide point and exhibit; note requirement | Acceptance |
|---|---|---|---|
| `lecture01-entropy-loss.html` S13a | S13a; same1.5min | Source weights the **negative** model log-probability. Correct the price brace to cover `−log q`, with Σp[−logq]=E[-logq]. Align note explanation. | Annotation equals the price in the flow and following table. |
| L01 S13b (v1 item5) | **S13b1 — Read the Weights and Prices /0.75min** | Read p, q and −logq separately in the existing four-row table. Note explains frequency versus price. | One table-reading task; no averaging yet. |
| same | **S13b2 — Average the Model Prices /0.75min** | Existing weighted1-bit calculation, matched-model CE(p,p)=H, expected-loss/not-rounded-length qualifier. Carry actual weights/prices into the calculation. | One averaging task, no full repeated table; group remains1.5min. |
| L01 S16b (v1 item6) | **S16b1 — Proof: Insert the Source Log-Probability /0.75min** | CE definition→insert ±logp; finite positive-q-on-source-support algebra. Note expands the same trick. | At most3 aligned rows; main proof retained. |
| same | **S16b2 — Proof: Recognize Entropy and Mismatch /0.75min** | Brief carry-forward expression→two sums→H+D. Preserve zero-source-mass convention and q=0<p extended-value identity. | No proof/qualifier deletion; group remains1.5min. |
| L01 S39 | S39; same1.5min | Expand “large language model (LLM)” on main while retaining autoregressive-in-this-application scope and prefix→trained neural model→distribution. | Novice knows what acronym names; no architecture detour. |
| L01 S40 (new bridge) | **S40a — One Text Supplies Prefix–Target Pairs /1min** | Existing toy observed-token/score table. Note walks through prefixes and actual targets; no sampling. | One reading task; synthetic provenance preserved. |
| same | **S40b — Fit Parameters, Then Freeze Them /1min** | Recall observed-token log-loss; training lowers its sum by adjusting θ on training text; held-out evaluation freezes θ and scores unseen text. Note distinguishes fitting/evaluation. | Two uses of same score, normal prose rhythm; S38–S40b still5min. |
| `lecture02-lossless-limits.html` S04b | same ID/time | Keep expected-length definition/units/contract. Remove redundant Point sentence; title/equation carry it. | At most5 body elements, no qualification loss. |
| `lecture03-arithmetic-llm.html` S20b | same ID/time | Construction table plus codeword/cell statement. Proof-to-do sentence moves to note; obligations still proved next. | At most5 body elements; no construction/proof loss. |
| L03 S30a | same ID/time; title **Wrong Probabilities Turn ABA Into AAB** | Mismatched conditional and full trace stay. Outcome moves into takeaway title, duplicate result highlight removed. | At most5 body elements; exact fractions intact. |
| `problems01-entropy.html` S04 | same ID/6min; title **Fill the Two Missing Rows** | Blank four-row scaffold and entropy Recall stay. Extra instruction sentence moves to speech/note. | No answer before the unchanged6min pause. |
| P01 S05a | same ID/time | Surprisal table stage and power-of-one-half observation. Remove redundant standalone definition already in table/title. | At most5 body elements. |
| P01 S05b | same ID/time | Completed contribution table and sum; omit redundant introductory sentence. Move nonuniform/log₂6 warning to S06. | At most5 body elements, all numerical contributions retained. |
| P01 S06 | same ID/time | Existing result/comparison/finite-maximum Recall plus relocated nonuniformity warning. | Warning next to log₂6 comparison, no extra time. |

These changes imply66/60/61 lecture pages and20/24/23 problem pages =254, **not a cap**. The only required new splits are S13b1/2, S16b1/2, S40a/b. L01 S38/S39/S40a/S40b stay immediately after S24 and before S25a; group budgets outside these splits do not change. More separation may be proposed if needed, never paid for by cutting student work or proof depth.

## Integration and evidence
1. Update affected main/note pairs as needed (do not gratuitously edit unaffected decks), page counters, note page references, pacing, local metadata/checks and the scoped outlines/counts. Required claims stay main; only the explicitly redundant/to-do sentences above move to notes.
2. External source locators in later-folder notes are deferred to their respective W4 and W9–W10 clarity jobs, exactly as specified in review-r1 and parent E45. They are not permission to edit protected later teaching now. Cumulative audit must resolve them.
3. Accept all other work-r1 deviations listed in review-r1. No new source or argument issue requires Albert's decision.
4. Revised pages/neighbours must pass live+print visual review, normal typography/prose rhythm, narrow notes, four numerical suites,12HTML lints, ordered-ID/group-budget and outline-boundary checks. Record actual mappings/counts and all F01–F07 resolutions in work-r2.
5. Medium-job limit: next review is round2 of2. Send a one-line pointer for every future commit (local versus pushed). Keep parent integration/later folders held until exact child approval/closeout verification; no new PR or merge order.
