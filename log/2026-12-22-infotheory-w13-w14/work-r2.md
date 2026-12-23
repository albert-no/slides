# work-r2 — 2026-12-22-infotheory-w13-w14 (folder 6: 06-vae-diffusion)

This report answers `review-r1.md` (verdict revise, round 1 of 3) under `plan-v2.md`. Branch `2026-12-22-infotheory-w13-w14`, on top of work-r1 `35c623e`. No PR and no merge.

## Commits (after `35c623e`)

| Step | Commit | State |
|---|---|---|
| Record: plan-v2 and review-r1 copied unchanged; child `job.md`, `evidence.md` and parent `job.md` refreshed | `fe80dee` | pushed with this report |
| Revision F01–F11 (decks, notes, outlines) | `cf77a83` | pushed with this report |
| This report; `job.md`, `requests.md`, `evidence.md` refreshed | the commit in the pointer | pushed, in review |

Content diff: `git diff fe80dee cf77a83 -- courses OUTLINE.md` (10 files, +106 / −123). No check script changed.

## Per-finding disposition

| ID | Taken | Change |
|---|---|---|
| F01 | yes | L14 S14 display now ends `(\mu \ne c)`. Note S14: $\partial_\mu F=2(\mu-c)$ "is nonzero whenever $\mu\ne c$. At $\mu=c$ the two derivatives happen to agree (both 0)". |
| F02 | yes | L14 S19 retitled "One Draw Can Reverse a Component"; point "opposite $\rho$ sign: a $\rho$-only update moves uphill, with $\mu$ fixed"; table kept. Note S19: the $\rho$-only direction has derivative $+0.25$, while the joint negative sampled direction descends here; no samplewise descent guarantee is stated only as a general remark. S41 prompt: "Why can one draw give the $\rho$ component the wrong sign?"; note S41 answer and Message rewritten to match. Leaf OUTLINE argument and S19 title updated. |
| F03 | yes | (1) L13 S25 muted line and note S25: "Fixed-variance Gaussian decoder: negative log-likelihood is scaled squared error plus a constant". (2) L14 S40 labels on four rows: "exact: $K$" / "$C$: const $+\;\mathbb E\,\|x-f_\theta(Z)\|^2/2\tau^2$" / "estimated: $\hat J$, one $\varepsilon$" / "gradients: pathwise + direct", normal size; note S40 names the constant $\tfrac m2\ln(2\pi\tau^2)$. (3) L14 S02 toc-sub: "Analytic prior KL; Gaussian reconstruction loss". |
| F04 | yes | L13 note S22, L14 note S04a and S41: the posterior/gap "is generally intractable for neural latent models … not needed to evaluate the trainable surrogate"; each keeps that the finite toy (L13) and scalar VAE (L14) compute it exactly. L14 note S11: "with a nonlinear $f_\theta$ there is generally no tractable closed-form expectation". |
| F05 | yes | (1) P13 note S04: "The random variables need not be equal; $U=V$ is allowed." (2) P13 note S23 Message: "the chain is tight when $Z$ is independent of $V$ and $H(Z)=\varphi(D)$". (3) P14 S08b muted line (one line): "$K_{\text{prior}}$, $K_N$: distinct definitions, values may coincide; in $K_n$, $\cdot$ is $x^{(n-1)}$"; note S08b: "distinct definitions; their values may coincide". |
| F06 | yes | P13 S04, S05b, S17 are concise adaptations with cites "Adapted from Final 2025 (June 12, 2025), P3(a) …", "… P3(a), last request …", "… P3(b) …; full wording in notes". S04 keeps memoryless source, any $P_U$, both alphabets {0,1,2}, Hamming loss ("uniform $U$ only in part (b)"); S05b keeps the task $R(D)\ge H(U)-\varphi(D)$ and its name; S17 keeps the uniform source, equality for $0\le D\le1$ and a construction hint. S05a stays verbatim. Note S04 says the card is an adaptation and the exam's full wording is quoted below, separate from our solution. No subpart added or dropped; no split; minutes unchanged. |
| F07 | yes | See "F07 interpretation" below. |
| F08 | yes | Short tier on figure cites: "Kingma & Welling, ICLR 2014 — Figure 1 (cropped; external key)" (L13 S05); "Ho, Jain & Abbeel, NeurIPS 2020 — Figure 2 (cropped; external key)" (L14 S28). Full tier with title and locator elsewhere: L13 S06 §2.1, S16 §2.2 Eq. (1), S23 §2.2 Eq. (3), S36 §3 Eq. (9); L14 S05 Appendix B, S22 Eqs. (7), (10), Alg. 1, S36b §3.4 Eq. (14). S23 keeps "Original diagram after Kingma & Welling, ICLR 2014, Eq. (10)". Pinned arXiv URLs and capture commands stay in notes and the leaf outline. |
| F09 | yes | L13 S14 point: "the evidence lower bound (ELBO) $\mathcal E_{\theta,\phi}(x)$ is an expectation of logs under $q_\phi$". L14 S01 subtitle "Gaussian variational autoencoders (VAEs) make training concrete"; note S01 "Gaussian variational autoencoder (VAE)". No new slide. |
| F10 | yes | (1) P13 note: every E15 replaced — task/solution lines → E12 (140, 192, 230, 322), exhibit lines → E14 (152, 282, 374), lines citing both → "E12, E14" (166, 218, 243, 256, 269, 335, 348, 361); intro meta line lists (E01, E12, E14). 0 E15 remain; locators unchanged. (2) Leaf section ranges recomputed from the revised source; each final section now ends at the closing slide's `</div>`: L13 `:536-729`, L14 `:700-779`, P13 `:314-399`, P14 `:291-363` (the review's 733/781/404/369 were at the old SHA). All leaf and root pointers remapped and checked to land on their slide starts. P13 source line now: "S04, S05b, S17 adapted (full exam wording in the notes); S05a verbatim". |
| F11 | yes (optional) | P14 S12 expansion is an aligned two-row display, broken before $+\underbrace{\log p_\theta(X^{(N)})}_{\text{prior}}$. S21b label shortened to "direct average". All factors and numbers kept; type unchanged. |

## F07 interpretation

Removed every scoped prose-compression rule: `.vi13-recall p`, `.vi13-pair h3/p`, `.vi13-src p` (L13); `.gv14-recall p`, `.gv14-pair h3/p` (L14); `.tr13-q` padding, `.tr13-q p`, `.tr13-recall` padding and `p` (P13); `.sv14-q` padding, `.sv14-q p`, `.sv14-recall` padding and `p`, `.sv14-law h3/p` (P14). The recall containers keep only `margin: 8px 0`. Cards are back to the engine padding (32 px × 36 px), and paragraphs to the engine baseline (the reset at `reference/deck.css:9` sets p margins to 0, so removing the scoped p rules restores the default rather than adding space). The reduced padding was the actual compression. Math-display spacing, tabular, source-grid and diagram rules were kept, as the review allows. No type was shrunk.

Three slides overflowed after the padding came back. Each was fixed by rephrasing, not by tightening:
- L14 S04a: the recall conditions are now one line, "Fixed $x$, $0<p_\theta(x)<\infty$, densities positive on one support, finite logs:".
- P13 S08: "Equality iff $Z$, $V$ independent" was merged into the recall line.
- P14 S08b: the two muted lines became one line (the F05 wording).

Also: the `sv14-law` class was removed from P14 line 318 once its CSS was gone, since lint flagged it as unknown.

## Page map and plan issues

Unchanged: 132 pages (L13 38, L14 43, P13 26, P14 25), the same splits, minutes 90 / 90 / 40 / 40. The only retitle is L14 S19 (F02). No new splits. Plan-issue decisions in review-r1 are accepted as given; issue 9 is handled through F06. No new plan issues. No unsourced facts.

## Checks (at `cf77a83`)

- `check-elbo.py`, `check-gaussian-diffusion.py` (25 checks), `check-problems13.py`, `check-problems14.py`: ALL CHECKS PASSED each.
- `lint-deck.py`: ok on all 8 files. `outline-lint.py`: 0 stale/missing pointers. The 7 warnings are pre-existing ambiguous-basename warnings in other folders.
- Structure: every slide has its matching note article, same IDs, same order. The live `1 / N` footers are correct on all four decks.
- Notes at 415 px: 0 overflows, 0 displays too wide.
- Rendered at `-r 60` after the final edits, checking changed slides and their neighbours: L13 p4–7, 13–15, 17, 23–26, 36–37; L14 p1–2, 4–6, 14–15, 20, 22–24, 29, 34–35, 38, 40–43; P13 p4–6, 9–12, 19–20; P14 p4, 6–9, 13, 21–23. All clean: no overflow, no overlap, no footer collision.
