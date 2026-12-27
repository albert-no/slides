#!/usr/bin/env node
/* verify-math.js — deterministic checks for rr-math.js (and the generated data, if present).
 * Usage: node verify-math.js     Exit code 0 = all checks passed, 1 = a failure.
 * Analytic cases from the work order (E15/E21) plus input validation and seeded
 * sampling invariants. No check asserts that a single random draw is close to the truth.
 */
'use strict';
var fs = require('fs');
var path = require('path');
var M = require('./rr-math.js');
var P = require('./rr-plot.js');

var pass = 0, fail = 0;
function ok(cond, msg) { if (cond) { pass++; console.log('PASS ' + msg); } else { fail++; console.log('FAIL ' + msg); } }
function near(a, b, tol) { return Math.abs(a - b) <= (tol == null ? 1e-12 : tol); }
function throws(f) { try { f(); return false; } catch (e) { return e instanceof RangeError; } }

// 1. Forward: expected report rate r = p/2 + 1/4
[[0, 0.25], [0.5, 0.5], [0.9, 0.7], [1, 0.75]].forEach(function (c) {
  var con = M.contributions(c[0]);
  ok(near(M.expectedReportRate(c[0]), c[1]), 'p = ' + c[0] + ' -> expected r = ' + c[1] + ' (got ' + M.expectedReportRate(c[0]) + ')');
  ok(near(con.truthful, c[0] / 2) && con.randomYes === 0.25, '  contributions p/2 = ' + con.truthful + ', random yes = 0.25');
});
ok(M.pct(M.contributions(0.9).truthful) === '45%' && M.pct(M.expectedReportRate(0.9)) === '70%', 'p = 0.9 displays 45% + 25% = 70%');

// 2. Inverse: raw estimate = 2 * observed - 0.5, never clipped
[[0, -0.5], [0.25, 0], [0.5, 0.5], [0.7, 0.9], [0.75, 1], [1, 1.5]].forEach(function (c) {
  ok(near(M.rawEstimate(c[0]), c[1]), 'observed ' + c[0] + ' -> raw estimate ' + c[1] + ' (got ' + M.rawEstimate(c[0]) + ')');
});
var st = M.recoverySteps(0.7);
ok(near(st.afterSubtract, 0.45) && near(st.estimate, 0.9) && !st.outsideRange, '70% -> 45% -> 90% two-step recovery');
var hi = M.recoverySteps(0.9);
ok(near(hi.estimate, 1.3) && hi.outsideRange && M.pct(hi.estimate) === '130%', '90% observed -> 130% raw estimate, flagged outside 0-100%, not clipped');
ok(M.pct(M.rawEstimate(0)) === '−50%', '0% observed displays −50% raw estimate');
for (var k = 0; k <= 100; k++) {   // inverse undoes forward for every exact expected rate
  var pp = k / 100;
  if (!near(M.rawEstimate(M.expectedReportRate(pp)), pp)) { ok(false, 'inverse(forward(' + pp + '))'); }
}
ok(true, 'inverse(forward(p)) = p for p = 0, 0.01, ..., 1');

// 3. Invalid inputs
ok(throws(function () { M.expectedReportRate(-0.1); }) && throws(function () { M.expectedReportRate(1.1); }) &&
   throws(function () { M.expectedReportRate(NaN); }) && throws(function () { M.expectedReportRate('0.5'); }),
   'expectedReportRate rejects p outside [0,1], NaN and non-numbers');
ok(throws(function () { M.rawEstimate(-0.01); }) && throws(function () { M.rawEstimate(1.01); }) &&
   throws(function () { M.rawEstimate(Infinity); }), 'rawEstimate rejects observed shares outside [0,1] and Infinity');
var good = ['70', ' 70 ', '0', '100', '72.5', '70%', '.5'];
good.forEach(function (t) { ok(M.parsePercent(t).ok, 'parsePercent accepts "' + t + '"'); });
ok(M.parsePercent('70').fraction === 0.7, 'parsePercent("70").fraction = 0.7');
var bad = ['', '   ', 'abc', '7O', '-1', '100.5', '1e2', 'NaN', 'Infinity', '50 60'];
bad.forEach(function (t) { var r = M.parsePercent(t); ok(!r.ok && typeof r.error === 'string' && r.error.length > 10, 'parsePercent rejects "' + t + '" with message: ' + (r.error || '')); });
ok(M.parseSampleSize(1).ok && M.parseSampleSize(M.MAX_N).ok && M.parseSampleSize('250').ok, 'n = 1, n = ' + M.MAX_N + ' (upper limit) and "250" accepted');
[0, -5, 1.5, M.MAX_N + 1, 'abc', '', NaN, '10.0'].forEach(function (v) {
  ok(!M.parseSampleSize(v).ok, 'n = ' + JSON.stringify(v) + ' rejected');
});
ok(M.parseSeed('20261227').ok && M.parseSeed('0').ok && !M.parseSeed('-1').ok && !M.parseSeed('4294967296').ok && !M.parseSeed('1.5').ok,
   'seed accepts 0..4294967295 integers only');
ok(throws(function () { M.simulateSurvey(0.9, 0, M.mulberry32(1)); }) && throws(function () { M.simulateSurvey(1.2, 10, M.mulberry32(1)); }),
   'simulateSurvey rejects n = 0 and p = 1.2');

// 4. Seeded sampling invariants
var a = M.mulberry32(20261227), b = M.mulberry32(20261227), c = M.mulberry32(20261228);
var sa = [], sb = [], sc = [], inUnit = true;
for (var i = 0; i < 1000; i++) { var x = a(); sa.push(x); sb.push(b()); sc.push(c()); if (!(x >= 0 && x < 1)) { inUnit = false; } }
ok(inUnit, 'mulberry32 outputs lie in [0,1)');
ok(sa.join() === sb.join(), 'same seed -> identical stream');
ok(sa.join() !== sc.join(), 'different seed -> different stream');
var one = M.simulateSurvey(0.9, 1, M.mulberry32(7));
ok(one.n === 1 && (one.reportedYes === 0 || one.reportedYes === 1) && [-0.5, 1.5].indexOf(one.estimate) >= 0, 'n = 1 survey gives estimate -50% or 150%');
var big = M.simulateSurvey(0.9, M.MAX_N, M.mulberry32(9));
ok(big.n === M.MAX_N && big.reportedYes >= 0 && big.reportedYes <= M.MAX_N, 'n = ' + M.MAX_N + ' survey runs; counts within [0, n]');
var allOk = true;
[0, 0.5, 0.9, 1].forEach(function (p) {
  M.runSurveys(p, 50, 200, M.mulberry32(11)).forEach(function (s) {
    if (s.reportedYes !== s.truthfulYes + s.randomYes || s.truthfulYes > s.trueYes || s.truthfulYes > s.truthfulBranch ||
        s.randomYes > s.n - s.truthfulBranch || s.reportedYes < 0 || s.reportedYes > s.n || !isFinite(s.estimate) ||
        !near(s.estimate, 2 * s.reportedYes / s.n - 0.5)) { allOk = false; }
    if (p === 0 && s.trueYes !== 0) { allOk = false; }
    if (p === 1 && s.trueYes !== s.n) { allOk = false; }
  });
});
ok(allOk, 'every survey: reported yes = truthful yes + random yes; counts within bounds; estimate = 2k/n - 0.5 (p = 0, .5, .9, 1)');
var r1 = M.compareSampleSizes(0.9, [100, 1000], 50, 20261227), r2 = M.compareSampleSizes(0.9, [100, 1000], 50, 20261227);
ok(JSON.stringify(r1) === JSON.stringify(r2), 'compareSampleSizes replays identically for the same seed');
// Law-of-large-numbers check on a fixed seed: deterministic, generous bound (6 SE of the mean).
var big2 = M.runSurveys(0.9, 100, 2000, M.mulberry32(20261227));
var mean = big2.reduce(function (s, v) { return s + v.estimate; }, 0) / big2.length;
ok(Math.abs(mean - 0.9) < 6 * 0.0916515 / Math.sqrt(2000), 'fixed-seed mean of 2000 raw estimates (n = 100) within 6 SE of p: ' + mean.toFixed(4));
ok(near(2 * Math.sqrt(0.7 * 0.3 / 100), 0.0916515, 1e-7) && near(2 * Math.sqrt(0.7 * 0.3 / 1000), 0.0289828, 1e-7),
   'analytic SE at p = 0.9: n = 100 -> 0.0916515, n = 1000 -> 0.0289828');

// 5. Histogram bins
var edges = M.binEdges();
ok(edges.length === 101 && edges[0] === -0.5 && edges[100] === 1.5 && edges[25] === 0 && edges[75] === 1, 'bin edges -0.5..1.5, width 0.02, 0 and 1 are edges');
var binOk = true;
[1, 3, 7, 100, 999, 1000, 4000].forEach(function (n) {
  for (var k = 0; k <= n; k++) {
    var j = M.binIndex(k, n), e = M.estimateFromCount(k, n);
    if (j < 0 || j > 99) { binOk = false; continue; }
    var lo = edges[j] - 1e-9, hiE = edges[j + 1] + 1e-9;
    if (e < lo || e > hiE) { binOk = false; }
    if (e > 1 + 1e-12 && j < 75) { binOk = false; }
    if (e < -1e-12 && j >= 25) { binOk = false; }
    if (e >= -1e-12 && e < 1 - 1e-12 && (j < 25 || j > 74)) { binOk = false; }
    if (near(e, 1) && j !== 75) { binOk = false; }
    if (n === 100 && j !== Math.min(k, 99)) { binOk = false; }
  }
});
ok(binOk, 'every count k = 0..n lands in a bin containing its raw estimate; out-of-range estimates only in bins 0-24 and 75-99; exactly 1 in bin 75; n = 100 has one estimate per bin');
var hc = M.histogram(r1[0].reportedYes, 100);
ok(hc.reduce(function (s, v) { return s + v; }, 0) === 50, 'histogram keeps every survey (sum = runs)');

// 6. Generated files (if present): consistent with a fresh regeneration of the inputs
var gdir = path.join(__dirname, 'generated');
if (fs.existsSync(path.join(gdir, 'uncertainty-data.json'))) {
  var inp = JSON.parse(fs.readFileSync(path.join(__dirname, 'figure-inputs.json'), 'utf8'));
  var d = JSON.parse(fs.readFileSync(path.join(gdir, 'uncertainty-data.json'), 'utf8'));
  var fresh = M.compareSampleSizes(inp.p, inp.sampleSizes, inp.repetitions, inp.seed);
  ok(inp.p === 0.9 && inp.sampleSizes.join() === '100,1000' && inp.repetitions === 1000 && inp.seed === 20261227, 'figure-inputs.json holds E21 inputs (p 0.9; n 100, 1000; 1000 reps; seed 20261227)');
  ok(d.series.every(function (s, i) { return s.reportedYes.join() === fresh[i].reportedYes.join() && s.reportedYes.length === inp.repetitions; }),
     'generated data replays from the seed (all ' + inp.repetitions + ' outcomes per series retained)');
  ok(d.series.every(function (s) { return s.histogramCounts.reduce(function (t, v) { return t + v; }, 0) === inp.repetitions; }), 'generated histograms keep all outcomes');
  var svg = fs.readFileSync(path.join(gdir, 'uncertainty-comparison.svg'), 'utf8');
  ok(svg.indexOf('true p = 90%') >= 0 && svg.indexOf('n = 100') >= 0 && svg.indexOf('n = 1000') >= 0, 'generated SVG labels both sample sizes and the true-p marker');
} else {
  console.log('NOTE generated/ not found; run node generate-figures.js first to check generated files');
}

console.log('\n' + pass + ' passed, ' + fail + ' failed');
process.exit(fail ? 1 : 0);
