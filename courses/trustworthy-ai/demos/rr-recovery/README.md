# rr-recovery: binary randomized-response teaching pages (Trustworthy AI, Lecture 2)

Three offline pages that go with `../../lec02-privacy-dp.html`. Open any page directly from disk
(double-click or `file://`). No server, build step, network or ES modules are needed. They use
classic `<script src>` tags only.

| File | Role | Deck slide |
|---|---|---|
| `01-mixing.html` | From p to expected reported yes: p/2 + 25% | 15, "From p to Reported Yes" |
| `02-recovery.html` | From an observed share back to a raw estimate: 2 × (observed − 25%) | 20, "Recover p from the Reports" |
| `03-uncertainty.html` | Repeated simulated surveys; n = 100 vs n = 1000 comparison | 22, "Larger Samples Usually Look Steadier" |
| `rr-math.js` | Shared calculations, input parsing, seeded PRNG, exact survey sampler, binning, summaries | all |
| `rr-plot.js` | Histogram SVG builder shared by the live page and the static figure | 03, generator |
| `rr-pages.css` | Shared page styles (falls back to plain values if `reference/` is missing) | all |
| `figure-inputs.json` | Inputs of the static figure: p = 0.9, n = 100 and 1000, 1000 surveys each, seed 20261227 | generator |
| `generate-figures.js` | Writes `generated/uncertainty-comparison.svg` and `generated/uncertainty-data.json` | — |
| `verify-math.js` | Checks the formulas, input handling, sampler, binning and generated files | — |

## Commands

Run from this folder (Node 18 or later; no packages to install):

```sh
node verify-math.js        # prints each check; exits 1 if any fails
node generate-figures.js   # rewrites generated/ deterministically
sha256sum generated/*      # run generate twice: checksums must match
```

Node 22 may print an `UNDICI-EHPA` experimental warning on stderr; it is harmless.

## Model

- Two fair coins. Coin 1 heads (1/2): report the true answer. Tails: coin 2 reports yes (1/2) or no.
- p = true share of yes (simulation input). Expected reported yes r = p/2 + 1/4.
- Raw estimate = 2 × observed share − 0.5. It is never clipped: a single survey can give a value
  below 0% or above 100% even though the true share lies in 0–100%.
- Sampler: each fictional respondent is drawn exactly with three uniform draws (true answer, coin 1,
  coin 2). No normal approximation at any n.
- PRNG: mulberry32, one stream per seed. The comparison runs all n = 100 surveys first, then all
  n = 1000 surveys. Page 3 at its defaults reproduces the static figure exactly, and its first
  single runs match `firstRuns` in `generated/uncertainty-data.json`.
- Histogram bins: width 2 percentage points over −50% to 150% (raw estimates for any count lie in
  this range). Bins are [lo, hi), the last closed. The bin starting at 100% holds an estimate of
  exactly 100% (in range, drawn blue) and estimates just above it (hatched red).

## Limits

- Fictional teaching model, not a production survey or privacy library.
- Seeded numbers are reproducible for teaching. They are not secure randomness.
- Each simulated survey uses fresh respondents. Repeating a query on the same real people is
  a different situation (each answer spends privacy); these pages do not model that.
- Page 3 keeps at most 5000 surveys and allows n from 1 to 10000.
