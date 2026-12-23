# work-r2 — 2026-12-23-infotheory-w11-w12-clarity (plan-v2)

Branch `2026-12-23-infotheory-w11-w12-clarity`, reviewed head `aa43e23`, baseline `6a7fd44`. There is no PR and no merge. The parent and PR 86 stay at `6a7fd44`. W13–W14 are untouched.

## Commits (after `aa43e23`)

| Step | Commit | State |
|---|---|---|
| F01–F07 explanation corrections (8 topic HTML files) | `4474a77` | pushed with this report |
| Record: review-r1 and plan-v2 (frozen copies); refreshed child job/requests/evidence; refreshed parent job/evidence; this report | the commit in the pointer | pushed, in review |

Teaching diff: `git diff aa43e23 4474a77 -- courses OUTLINE.md` changes 8 files, +16/−16, all one-for-one line replacements. No line was added or removed, so every outline pointer, section range and the ID → page map are unchanged.

## Findings

| Finding | Disposition | Final text (main / note) |
|---|---|---|
| F01 must | done | L11 S19b main: «No guarantee of recovering $X$ or preserving other tasks». Note Message: the review wording. The explanation keeps the support-qualified $Y-T-X$ argument and now ends: «By itself it neither guarantees nor rules out recovering $X$ or sufficiency for another task: $T=X$ also has zero relevance loss and keeps everything.» |
| F02 must | done | L11 S32b note Message: «Row normalization fixes the multiplicative factor from slide 56 to $1/Z(x)$.» The explanation names $Z(x)=\sum_t m(t)e^{-\beta d_q(x,t)}$ as the sum of the unnormalized weights. It names the slide-56 factor $e^{\beta D(p(Y\mid x)\|p(Y))-c(x)}$ as its reciprocal $1/Z(x)$, keeps the per-$x$ scope, and leaves the main equations unchanged. This agrees with S32b main, where $e^{c(x)-\beta D}=Z(x)$. |
| F03 must | done | L12 S06a note: «taking the log of a Monte Carlo estimate of the mixture is generally biased; unbiasedness is not automatic.» The «not available in closed form in general» and Gaussian caveats are kept. |
| F04 must | done | P11 S12b main: «The extra mixture entropy equals information $X$ carries about the component label». Note: the review wording, $I(X;Z)$, not $H(Z\mid X)$. The title, identity and posterior example are unchanged. |
| F05 must | done | P12 S11b main «Read it as»: «Sum of output entropies $\le$ sum of input entropies». Note: the review wording, the sum of marginal entropies, not necessarily the joint entropy. The historical quote is untouched. |
| F06 preference | **taken** | L11 S39 main: «Next: variational substitutes for $m$ and $b$ make the neural objective trainable». In the S39 note, the universal «a trainable objective replaces them … and must account for the gap» now reads «The next method makes the neural objective trainable with variational substitutes, a classifier for $b$ and a fixed prior for $m$, and accounts for the resulting gap.» The three recap facts are kept. |
| F07 preference | **taken** | L12 S33b main: «This recipe evaluates a sampled surrogate, not the two exact MI values». S33c main: «Not required by this recipe: $I_\phi(X;T)$, $I_\phi(T;Y)$, $m_\phi$, $b_\phi$». The S33b and S33c note Messages are aligned («This recipe evaluates a sampled surrogate in steps 3–4 …»; «… this recipe does not require …»). The five steps, both parameter paths and the no-population-guarantee caveat are kept. |

No split was needed and no type was changed. Every replacement fits on one line at the existing size.

## P11 order clarification

work-r1 said the P11 cards keep the exam fragments «in source order». More precisely: the cards keep the **baseline teaching order**, not the exam's overall source order. The P11 note already records the reordering at L107–108. The cards and the frozen work-r1 are unchanged.

## Checks (at `4474a77`)

- **Check suites:** check-ib, check-vib, check-problems11 and check-problems12 all print ALL CHECKS PASSED. No check script was edited; none asserted a replaced sentence.
- **`lint-deck.py`:** ok on all 8 HTML files.
- **`outline-lint.py`:** 0 stale or missing pointers. The 7 warnings are the same pre-existing ones in other folders. The semantic pointer check gives the same result as r1: 58 automatic passes, plus the 2 forms checked by hand, which are unchanged because no line moved.
- **IDs and timing:** deck = note = plan IDs on all 4 pairs (69/65/33/32). Totals 90/90/40/40. All 123 baseline groups are within budget. Section minutes and the five work pauses are unchanged, and so are the footer counts.
- **Render set** (Chrome print PDF, `-r 60`): L11 pp30–32 and 67–69, L12 pp55–58, P11 pp20–22, P12 pp15–17. Each replaced line renders on one line. I found no overflow, overlap, raw math or footer collision. The live 1280×720 per-slide probe found 0 elements outside their slide on all 4 decks. With print CSS forced on, the document scroll width is 1280 on all 4.
- **Print scale:** unchanged from `5efc9ff` and the baseline. L11/L12 are 960×540 pt with p1_yMax 439.69 and median_minX 43.44. P11/P12 are 411.08 / 43.44. Page counts are 69/65/33/32.
- **Notes:** I reread the changed articles against their slides: L11 S19b, S32b (with S32a) and S39; L12 S06a, S33b and S33c; P11 S12b; P12 S11b. The 415 px narrow check found 0 unclipped overflows in all 4 notes. The scroll probe found 0 visible inner scrollers in all 4. KaTeX shows no raw source in the changed articles.
- **Protected diff:** relative to `aa43e23`, nothing outside the topic folder changed except the log record. Relative to `6a7fd44`, the only changes outside the topic and log are the same as in r1: root pointers, series status and inventory, and the W9 leaf status line.

## Record

- `review-r1.md` and `plan-v2.md` are byte-identical frozen copies.
- Child `job.md`, `requests.md` and `evidence.md` are refreshed; requests is unchanged.
- Parent `log/2026-12-22-infotheory-14week-refactor/job.md` and `evidence.md` are refreshed. Parent `requests.md` was already identical. The parent branch was not moved.
- `audit-plan/` and `audit-r1/` are not copied, per plan-v2 §6.

## Unsourced claims

None. Every new wording is the review's replacement text or a direct rephrasing of it. The only addition is the F01 note example: $T=X$ gives zero relevance loss. That is the review's stated reason and follows from $D_q=I(X;Y)-I(T;Y)$.

## Plan issues

None.
