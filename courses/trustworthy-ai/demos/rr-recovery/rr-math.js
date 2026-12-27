/* rr-math.js — shared calculations for the binary randomized-response teaching pages.
 *
 * Protocol (two fair coins, fictional survey):
 *   coin 1 heads (chance 1/2)  -> report the true answer;
 *   coin 1 tails               -> flip coin 2: heads -> report "yes", tails -> report "no".
 * p  = true share of "yes" in the population (a simulation input, unknown to a real collector)
 * r  = expected (long-run) share of reported "yes" = p/2 + 1/4
 * observed share = reported-yes count / n in one survey
 * raw estimate   = 2 * observed share - 0.5   (never clipped; may fall outside 0..1)
 *
 * Works as a classic browser script (defines window.RRMath) and as a Node module
 * (require('./rr-math.js')). No modules, no fetch, no network.
 * The seeded generator is for reproducible teaching runs only; it is not
 * cryptographically secure and is not production privacy randomness.
 */
(function (root, factory) {
  var api = factory();
  if (typeof module === 'object' && module.exports) { module.exports = api; }
  else { root.RRMath = api; }
}(this, function () {
  'use strict';

  var TRUTH_BRANCH = 0.5;   // chance coin 1 sends a respondent to the truthful branch
  var COIN_YES = 0.5;       // chance coin 2 says "yes" in the random branch
  var BASELINE = (1 - TRUTH_BRANCH) * COIN_YES;   // 0.25: expected random-yes share, for every p
  var MAX_N = 10000;        // classroom limit for respondents per survey (page 3)
  var MAX_RUNS = 5000;      // classroom limit for stored surveys (page 3)
  var BATCH = 100;          // surveys per "repeat" click (page 3)
  var BIN_COUNT = 100;      // histogram bins over the full raw-estimate support [-0.5, 1.5]
  var BIN_WIDTH = 0.02;     // 2 percentage points

  function isProbability(x) {
    return typeof x === 'number' && isFinite(x) && x >= 0 && x <= 1;
  }
  function requireProbability(x, name) {
    if (!isProbability(x)) { throw new RangeError(name + ' must be a number from 0 to 1'); }
  }

  /* Forward: the expected report rate and its two contributions. */
  function contributions(p) {
    requireProbability(p, 'p');
    var truthful = TRUTH_BRANCH * p;
    return { truthful: truthful, randomYes: BASELINE, total: truthful + BASELINE };
  }
  function expectedReportRate(p) { return contributions(p).total; }

  /* Inverse: raw estimate from an observed share (0..1). Valid inputs outside
     the expected interval [0.25, 0.75] give raw estimates outside [0, 1]. */
  function rawEstimate(observed) {
    requireProbability(observed, 'observed share');
    return (observed - BASELINE) / TRUTH_BRANCH;   // = 2*observed - 0.5
  }
  function recoverySteps(observed) {
    requireProbability(observed, 'observed share');
    var afterSubtract = observed - BASELINE;
    var estimate = afterSubtract / TRUTH_BRANCH;
    return { observed: observed, afterSubtract: afterSubtract, estimate: estimate,
             outsideRange: estimate < 0 || estimate > 1 };
  }

  /* Text input of a percentage, e.g. "70" or "72.5". */
  var NUMBER_RE = /^[+-]?(\d+(\.\d*)?|\.\d+)$/;
  function parsePercent(text) {
    var s = String(text == null ? '' : text).trim().replace(/%$/, '').trim();
    if (s === '') { return { ok: false, error: 'Enter the observed share of "yes" reports as a number from 0 to 100.' }; }
    if (!NUMBER_RE.test(s)) { return { ok: false, error: '"' + String(text).trim() + '" is not a number. Enter a number from 0 to 100.' }; }
    var v = Number(s);
    if (!isFinite(v) || v < 0 || v > 100) {
      return { ok: false, error: 'An observed share must lie from 0% to 100% (a share of reports cannot be ' + s + '%).' };
    }
    return { ok: true, percent: v, fraction: v / 100 };
  }

  /* Positive whole numbers within [1, max]. Accepts numbers or digit strings. */
  function parseCount(value, max, label) {
    var s = String(value == null ? '' : value).trim();
    label = label || 'Value';
    if (!/^\d+$/.test(s)) { return { ok: false, error: label + ' must be a whole number from 1 to ' + max + '.' }; }
    var v = Number(s);
    if (v < 1 || v > max) { return { ok: false, error: label + ' must be from 1 to ' + max + '.' }; }
    return { ok: true, value: v };
  }
  function parseSampleSize(value) { return parseCount(value, MAX_N, 'Respondents per survey (n)'); }
  function parseSeed(value) {
    var s = String(value == null ? '' : value).trim();
    if (!/^\d+$/.test(s) || Number(s) > 4294967295) {
      return { ok: false, error: 'Seed must be a whole number from 0 to 4294967295.' };
    }
    return { ok: true, value: Number(s) };
  }

  /* Mulberry32: small seeded 32-bit PRNG, returns floats in [0, 1).
     Reproducibility only; not cryptographic. */
  function mulberry32(seed) {
    var a = seed >>> 0;
    return function () {
      a = (a + 0x6D2B79F5) >>> 0;
      var t = a;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  /* One fictional respondent, exact individual sampling with three uniform draws:
     u1 < p -> true answer yes (fresh Bernoulli-p respondent);
     u2 < 1/2 -> truthful branch; otherwise u3 < 1/2 -> random "yes". */
  function respondent(p, rng) {
    var truth = rng() < p;
    var truthful = rng() < TRUTH_BRANCH;
    var coin = rng() < COIN_YES;
    return { truth: truth, truthful: truthful, report: truthful ? truth : coin };
  }

  /* One survey of n fresh respondents. Counts are exact; nothing is approximated. */
  function simulateSurvey(p, n, rng) {
    requireProbability(p, 'p');
    var c = parseSampleSize(n);
    if (!c.ok) { throw new RangeError(c.error); }
    var trueYes = 0, truthfulBranch = 0, truthfulYes = 0, randomYes = 0;
    for (var i = 0; i < n; i++) {
      var r = respondent(p, rng);
      if (r.truth) { trueYes++; }
      if (r.truthful) { truthfulBranch++; if (r.truth) { truthfulYes++; } }
      else if (r.report) { randomYes++; }
    }
    var reportedYes = truthfulYes + randomYes;
    return { n: n, trueYes: trueYes, truthfulBranch: truthfulBranch, truthfulYes: truthfulYes,
             randomYes: randomYes, reportedYes: reportedYes,
             observed: reportedYes / n, estimate: estimateFromCount(reportedYes, n) };
  }
  function estimateFromCount(k, n) { return 2 * k / n - 0.5; }

  /* Repeated surveys from one seeded stream. Returns the per-survey results. */
  function runSurveys(p, n, reps, rng) {
    var out = [];
    for (var i = 0; i < reps; i++) { out.push(simulateSurvey(p, n, rng)); }
    return out;
  }

  /* Prepared comparison: one stream seeded once; all surveys for sizes[0] first, then sizes[1], ... */
  function compareSampleSizes(p, sizes, reps, seed) {
    var rng = mulberry32(seed);
    return sizes.map(function (n) {
      var runs = runSurveys(p, n, reps, rng);
      return { n: n, reportedYes: runs.map(function (s) { return s.reportedYes; }),
               trueYes: runs.map(function (s) { return s.trueYes; }) };
    });
  }

  /* Histogram bins over [-0.5, 1.5], width 0.02, edges at -0.5 + 0.02 j (j = 0..100),
     so 0 and 1 (j = 25, 75) are bin edges. Every bin is [lo, hi), the last one [1.48, 1.50]
     closed. Integer arithmetic on the count k (bin = floor(100 k / n)) avoids rounding drift,
     and for n = 100 each bin holds exactly one possible estimate (no comb artifacts).
     Bins 0..24 hold only estimates below 0; bins 25..74 only estimates in [0, 1);
     bin 75 holds an estimate of exactly 1 (in range) plus estimates just above 1;
     bins 76..99 only estimates above 1. Every raw estimate is binned; none is clipped. */
  function binIndex(k, n) {
    var x = 100 * k;                       // (estimate + 0.5) / 0.02 = 100 k / n
    var fl = (x - (x % n)) / n;            // floor(100 k / n), exact integer
    return Math.min(fl, BIN_COUNT - 1);
  }
  function binEdges() {
    var e = [];
    for (var j = 0; j <= BIN_COUNT; j++) { e.push((2 * j - 50) / 100); }
    return e;
  }
  function histogram(counts, n) {
    var bins = [];
    for (var j = 0; j < BIN_COUNT; j++) { bins.push(0); }
    counts.forEach(function (k) { bins[binIndex(k, n)]++; });
    return bins;
  }
  /* How many surveys in bin 75 have an estimate of exactly 1 (in range). */
  function exactOneCount(counts, n) {
    return counts.filter(function (k) { return 4 * k === 3 * n; }).length;
  }

  /* Summary of raw estimates from reported-yes counts. */
  function summarize(counts, n, p) {
    var est = counts.map(function (k) { return estimateFromCount(k, n); }).sort(function (a, b) { return a - b; });
    var m = est.length;
    var mean = est.reduce(function (s, v) { return s + v; }, 0) / m;
    var below = counts.filter(function (k) { return 4 * k < n; }).length;
    var above = counts.filter(function (k) { return 4 * k > 3 * n; }).length;
    function q(f) { return est[Math.min(m - 1, Math.max(0, Math.ceil(f * m) - 1))]; } // nearest rank
    var r = isProbability(p) ? expectedReportRate(p) : null;
    return { runs: m, mean: mean, min: est[0], max: est[m - 1], q05: q(0.05), q95: q(0.95),
             shareBelow0: below / m, shareAbove1: above / m, shareOutside: (below + above) / m,
             standardError: r === null ? null : 2 * Math.sqrt(r * (1 - r) / n) };
  }

  /* Display helpers: percent strings with a true minus sign. */
  function pct(x, digits) {
    var d = digits == null ? 0 : digits;
    var v = Math.round(x * 100 * Math.pow(10, d)) / Math.pow(10, d);
    if (Object.is(v, -0)) { v = 0; }
    var s = Math.abs(v).toFixed(d) + '%';
    return v < 0 ? '−' + s : s;
  }

  return {
    TRUTH_BRANCH: TRUTH_BRANCH, COIN_YES: COIN_YES, BASELINE: BASELINE,
    MAX_N: MAX_N, MAX_RUNS: MAX_RUNS, BATCH: BATCH, BIN_COUNT: BIN_COUNT, BIN_WIDTH: BIN_WIDTH,
    isProbability: isProbability, contributions: contributions, expectedReportRate: expectedReportRate,
    rawEstimate: rawEstimate, recoverySteps: recoverySteps, parsePercent: parsePercent,
    parseCount: parseCount, parseSampleSize: parseSampleSize, parseSeed: parseSeed,
    mulberry32: mulberry32, respondent: respondent, simulateSurvey: simulateSurvey,
    estimateFromCount: estimateFromCount, runSurveys: runSurveys, compareSampleSizes: compareSampleSizes,
    binIndex: binIndex, binEdges: binEdges, histogram: histogram, exactOneCount: exactOneCount, summarize: summarize, pct: pct
  };
}));
